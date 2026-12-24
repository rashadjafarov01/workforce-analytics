[← Portfolio](https://github.com/rashadjafarov01)  /  07  /  SQLite

# Workforce retention

**Where did the largest share of a starting cohort leave?**

Sales had the highest rate, with 68 exits from 298 starting employees.

![Workforce retention results](result.svg)

[Headcount and exits](teams.csv)

## Method and limits

Simulated starting headcount, with no midyear hires. The denominator is the initial team size. This descriptive comparison cannot explain why employees left.

## Reproduce

Use Python 3.12 in a fresh virtual environment. From the cloned repository run

```sh
python -m pip install -r requirements.txt
python analysis.py
```

This regenerates the chart and finding.txt. The summary describes the default sample. This portfolio exercise was developed with AI assistance.

[Analysis](analysis.py) · [Chart code](common.py)
