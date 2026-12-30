# TXON_04 — Streamlit Dashboard

**Intern:** Buddha Ravi Teja

**Internship:** TXON Data Science Internship (1–30 December 2026)

**Task 4:** Streamlit Web App / Dashboard

## Objective
Build a simple interactive dashboard on the cleaned diabetes dataset from Task 1 and deploy it free on Streamlit Community Cloud.

## Dataset
Pima Indians Diabetes dataset (cleaned in Task 1) — 768 patients, 9 columns.
Outcome: 1 = diabetic (268 patients, 34.9%), 0 = not diabetic (500 patients, 65.1%).

## What the dashboard shows
- Title and short intro
- Metric cards: Total patients **768**, Diabetic **268**, Average Glucose **121.66**, Average BMI **32.46**
- Outcome dropdown filter: All / Diabetic / Not diabetic
- Dataset preview table (first 20 rows, changes with the filter)
- Average Glucose and BMI by Outcome chart (changes with the filter)
- Glucose distribution chart (changes with the filter)

## Files in this repository
| File | What it is |
| --- | --- |
| `app.py` | Streamlit dashboard code |
| `diabetes-cleaned.csv` | Cleaned dataset from Task 1 |
| `requirements.txt` | streamlit, pandas |
| `README.md` | This file |

## How to run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Live app
Deployed free on Streamlit Community Cloud. Live link is in the LinkedIn post for this task.

## Tools used
Python, Pandas, Streamlit, GitHub
