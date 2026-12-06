# Setup

Needs only **Python 3.8 or newer** (standard library only, no `pip install`, no internet).
Most Linux systems already have it; otherwise: `sudo apt-get install -y python3`.

```sh
chmod +x run.sh
./run.sh register_a.csv register_b.csv matches.csv
python3 tools/check_format.py matches.csv        # format check
```

Runtime on the provided 50k x 50k files: about 16-25 seconds on one core.
