#!/usr/bin/env python3
"""Score matches.csv against sample_key.csv.

    python3 evaluate.py matches.csv sample_key.csv

The key lists every true match for 2,500 A records (blank b = no match), so
we only judge predicted pairs whose A record is in the key.
"""
import csv
import sys


def main(pred_path, key_path):
    truth, key_a = set(), set()
    with open(key_path, newline="", encoding="utf-8") as f:
        for a, b in list(csv.reader(f))[1:]:
            key_a.add(a)
            if b:
                truth.add((a, b))
    with open(pred_path, newline="", encoding="utf-8") as f:
        pred = {(a, b) for a, b in csv.reader(f) if a in key_a}

    tp = len(pred & truth)
    p = tp / len(pred) if pred else 0.0
    r = tp / len(truth) if truth else 0.0
    f1 = 2 * p * r / (p + r) if p + r else 0.0
    print(f"pairs judged {len(pred)}  true pairs {len(truth)}  correct {tp}")
    print(f"precision {p:.3f}  recall {r:.3f}  F1 {f1:.3f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
