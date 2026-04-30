# spaCy Exercises

This repository contains a runnable solution script for the spaCy exercises.

## Python version

The requested dependency pin is `spacy==3.4.0`. That version is not compatible with
Python 3.12, so use Python 3.9, 3.10, or 3.11 to create the virtual environment.

## Setup

```bash
./setup_env.sh
```

Equivalent manual steps:

```bash
python3.11 -m venv .venv-py311
source .venv-py311/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
python -m spacy download en_core_web_sm==3.4.1
python -m spacy download en_core_web_md==3.4.1
```

If `python3.11` is not available on your machine yet, install it first and then run
the commands above.

## Run

```bash
python spacy_exercises.py
```

The heatmap for Exercise 3 is saved to `outputs/exercise_3_heatmap.png`.

## Exercise 6 data file

Exercise 6 expects a local file named `news_amazon.txt` in the repository root.
If the file is present, the script will print every sentence where `Bezos` appears
with POS tag `NNP`.
