#!/usr/bin/env python3
"""Match companies between two registers.

    python3 reconcile.py register_a.csv register_b.csv matches.csv

How it works (standard library only):
  1. Clean each name: lower-case, drop punctuation, unify spellings
     (Limited -> ltd, Intl -> international ...) and remove legal suffixes.
  2. Same registry number digits in both files -> match.
  3. Otherwise compare names only inside small groups (same first letters of
     the first word and same country or city), score with difflib, and add
     small bonuses or penalties for city, date and country.
  4. Keep pairs above a threshold, at most one A per B (the best).
"""
import csv
import re
import sys
import unicodedata
from collections import defaultdict
from difflib import SequenceMatcher

THRESHOLD = 0.88

SYNONYMS = {
    "intl": "international", "int": "international", "bros": "brothers",
    "pharma": "pharmaceuticals", "inds": "industries", "grp": "group",
    "mfg": "manufacturing", "ent": "enterprises", "natl": "national",
    "tech": "technologies", "engg": "engineering", "&": "and",
}
LEGAL = {
    "ltd", "limited", "pvt", "private", "corp", "corporation", "inc",
    "incorporated", "co", "company", "kk", "kabushiki", "kaisha", "ag",
    "aktiengesellschaft", "gmbh", "sa", "bv", "nv", "plc", "sarl", "fze",
    "pte", "ltda", "llc", "and", "the",
}
MONTHS = {m: i for i, m in enumerate(
    "jan feb mar apr may jun jul aug sep oct nov dec".split(), 1)}


def clean_name(name):
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    s = s.replace("&", " and ")
    s = re.sub(r"\b(?:[a-z]\.){2,}", lambda m: m.group(0).replace(".", ""), s)  # p.l.c. -> plc
    words = [SYNONYMS.get(w, w) for w in re.findall(r"[a-z0-9]+", s)]
    return " ".join(w for w in words if w not in LEGAL)


def parse_date(s):
    """Return a set of possible (year, month, day); month/day 0 if unknown."""
    s = s.strip()
    if m := re.fullmatch(r"(\d{4})-(\d\d?)-(\d\d?)", s):
        return {(int(m[1]), int(m[2]), int(m[3]))}
    if m := re.fullmatch(r"(\d\d?)/(\d\d?)/(\d{4})", s):  # dd/mm or mm/dd
        a, b, y = int(m[1]), int(m[2]), int(m[3])
        return {(y, b, a), (y, a, b)}
    if m := re.fullmatch(r"(\d\d?) ([A-Za-z]{3})\w* (\d{4})", s):
        return {(int(m[3]), MONTHS.get(m[2].lower(), 0), int(m[1]))}
    if m := re.fullmatch(r"(\d{4})", s):
        return {(int(m[1]), 0, 0)}
    return set()


def load(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            city = (r.get("city") or "").strip().lower()
            addr = (r.get("address_line") or "").strip().lower()
            if not city and "," in addr:          # "241 Tower, Tokyo" -> tokyo
                city = addr.rsplit(",", 1)[1].strip()
            rows.append({
                "id": r["record_id"].strip(),
                "name": clean_name(r.get("name") or ""),
                "jur": (r.get("jurisdiction") or "").strip().upper(),
                "city": city[:3],                 # files shorten cities to 3 letters
                "addr": addr.split(",")[0],
                "date": parse_date(r.get("incorporated") or ""),
                "ref": re.sub(r"\D", "", r.get("registry_ref") or ""),
            })
    return rows


def keys(r):
    words = r["name"].split()
    if not words:
        return set()
    first = words[0]
    out = set()
    # country blocks are big, so also require the same first letter of the
    # last word (usually the industry: "steel", "foods")
    places = {r["city"], r["jur"] + words[-1][0] if r["jur"] else ""}
    for place in places - {""}:
        out.add(first[:4] + "|" + place)          # typo near the end of the word
        out.add(first[-4:] + "|" + place)         # typo near the start
    return out


def score(a, b):
    # truncated names: "yoryer unit" vs "yoryer united seeds"
    short, long_ = sorted((a["name"], b["name"]), key=len)
    truncated = len(short) >= 6 and long_.startswith(short)
    sm = SequenceMatcher(None, a["name"], b["name"])
    # bonuses add at most 0.13, so skip pairs that cannot reach the threshold
    if not truncated and (sm.real_quick_ratio() < THRESHOLD - 0.13
                          or sm.quick_ratio() < THRESHOLD - 0.13):
        return 0.0
    s = sm.ratio()
    if truncated:
        s = max(s, 0.85)
    if a["jur"] and b["jur"] and a["jur"] != b["jur"]:
        s -= 0.15
    if a["city"] and b["city"]:
        s += 0.03 if a["city"] == b["city"] else -0.05
    if a["date"] and b["date"]:
        da = {(y, m, d) for y, m, d in a["date"]}
        db = {(y, m, d) for y, m, d in b["date"]}
        if {y for y, _, _ in da} & {y for y, _, _ in db}:
            s += 0.05 if (da & db and min(da)[1]) else 0.02
        else:
            s -= 0.10
    if a["addr"] and b["addr"] and a["addr"] == b["addr"]:
        s += 0.05
    return s


def match(A, B):
    best = {}                                      # b_id -> (score, a_id)

    def offer(sc, a, b):
        if sc >= THRESHOLD and sc > best.get(b["id"], (0, ""))[0]:
            best[b["id"]] = (sc, a["id"])

    # 1. registry numbers: same digits in both files
    by_ref = {b["ref"]: b for b in B if b["ref"]}
    for a in A:
        if a["ref"] in by_ref:
            offer(2.0, a, by_ref[a["ref"]])

    # 2. fuzzy names inside small blocks
    index = defaultdict(list)
    for b in B:
        for k in keys(b):
            index[k].append(b)
    for a in A:
        seen = set()
        for k in keys(a):
            for b in index.get(k, ()):
                if b["id"] in seen:
                    continue
                seen.add(b["id"])
                offer(score(a, b), a, b)

    return sorted((a_id, b_id) for b_id, (_, a_id) in best.items())


def main(a_path, b_path, out_path):
    pairs = match(load(a_path), load(b_path))
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(pairs)
    print(f"wrote {len(pairs):,} pairs to {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
