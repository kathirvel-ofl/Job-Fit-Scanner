# Job Fit Scanner

A small Flask web app that compares a resume with a job description and shows how well they match. It finds the skills in both texts, gives a match percentage, and lists the matched and missing skills so I know what to improve before applying.

## What it does

- Paste a resume and a job description, then click Scan.
- Shows a match score, a short label (apply / improve first / skip), and the matched, missing and extra skills.
- Saves every scan in a SQLite database, so past results can be viewed on the History page.

## How the score works

1. A skills list (`data/skills.json`) holds about 64 skills, each with the other words people use for it. For example, "mysql" counts as SQL.
2. `SkillExtractor` searches the text for these words. It only matches whole words, so "java" is not found inside "javascript".
3. `FitScorer` compares the two sets of skills:
   - matched = skills in both
   - missing = skills the job asks for that the resume does not show
   - score = matched skills divided by job skills, as a percentage

## Built with

Python, Flask, SQLite (sqlite3), pytest, HTML and CSS.

## Project structure

```
app.py                 Flask routes
scanner/skills.py      SkillExtractor: finds skills in text
scanner/scorer.py      FitScorer: calculates the match score
scanner/database.py    ScanHistory: saves and reads scans in SQLite
data/skills.json       Skills and their alternative words
templates/             HTML pages (scanner and history)
tests/                 pytest tests (15)
```

## How to run

```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## Run the tests

```
python -m pytest
```

## API

The scanner also has a small JSON API, so other programs can use it.

`POST /api/scan` with a JSON body:

```json
{"resume": "Python SQL Excel Git", "job": "Python SQL Power BI Tableau"}
```

It returns the score and skills as JSON:

```json
{"percent": 50, "label": "Possible fit - improve first", "matched": ["Python", "SQL"], "missing": ["Power BI", "Tableau"], "extra": ["Excel", "Git"], "job_skill_count": 4}
```

If the resume or the job is empty, it returns an error message with status 400.

## Limitations

- It matches keywords only. It does not understand the meaning of a sentence.
- It only knows the skills in `data/skills.json`. New skills can be added to that file without changing the code.
- It runs locally and is not deployed.
