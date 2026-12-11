# DRIFTWATCH AI — Evaluation Regression Monitor

A CI-friendly monitor that compares baseline and candidate model-evaluation summaries and flags regressions beyond configured thresholds.

## Features
- Compare aggregate quality metrics across two runs.
- Apply per-metric allowed-drop thresholds.
- Identify improvements, regressions, and stable metrics.
- Exit non-zero when a regression is detected.

## Run
```bash
python -m unittest discover -s tests -v
python main.py compare samples/baseline.json samples/candidate.json --max-drop 0.03
```
Python 3.10+, standard library only. Author: Anike-Moses Melie Jesse. MIT License.
