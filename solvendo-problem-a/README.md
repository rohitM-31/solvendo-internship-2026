# Problem A — The Reconciler

```
run.sh               ./run.sh register_a.csv register_b.csv matches.csv
SETUP.md             how to run (Python 3 only, no installs)
matches.csv          answer for the provided files (no header)
claims.json          expected precision / recall / F1
src/reconcile.py     the matcher (~170 lines, standard library)
src/evaluate.py      scores matches.csv against data/sample_key.csv
tools/check_format.py  format checker supplied with the problem
data/                register_a.csv, register_b.csv, sample_key.csv (supplied)
```

## Method
1. **Clean names**: lower-case, strip accents and punctuation (`P.L.C.` -> `plc`),
   unify abbreviations (`Intl` -> `international`, `Bros` -> `brothers`),
   drop legal suffixes (`Ltd`, `Limited`, `GmbH`, `LLC`, ...).
2. **Registry numbers**: when both rows have a ref, the digits match for true pairs
   (`A45369286` / `B45369286`), so equal digits -> match.
3. **Blocking**: compare only rows sharing the first/last 4 letters of the first
   word and the same city (3-letter prefix) or country + industry initial.
4. **Score** = difflib name similarity, +/- small adjustments for country, city,
   incorporation date (dd/mm vs mm/dd both accepted) and address.
5. Keep pairs with score >= 0.88, best A for each B.

## Result on sample_key.csv
precision 0.972, recall 0.844, F1 0.904 (runtime ~16 s).

Check it: `python3 src/evaluate.py matches.csv data/sample_key.csv`

## Known limits
Renamed companies (different name, same city/date/address) and rows with empty
names are mostly missed; that is the main source of lost recall.
