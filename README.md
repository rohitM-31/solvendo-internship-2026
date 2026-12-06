Problem A: build matches.csv, check its format, and score it against the sample key

cd C:\Users\nagar\Downloads\dataset\dataset\solvendo-problem-a
python src\reconcile.py data\register_a.csv data\register_b.csv matches.csv
python tools\check_format.py matches.csv
python src\evaluate.py matches.csv data\sample_key.csv


Output: 
wrote 28,329 pairs to matches.csv
OK: matches.csv is well-formed — 28,329 unique pairs.
precision 0.972  recall 0.844  F1 0.904


Problem B: check the format of answers.json

cd C:\Users\nagar\Downloads\dataset\dataset\solvendo-problem-b
python check_format.py answers.json claims.json

output: OK: answers.json is well-formed — 30 answers.
