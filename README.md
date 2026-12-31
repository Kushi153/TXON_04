# TXON_04 — Streamlit Dashboard

**Intern:** Buddha Ravi Teja

**Internship:** TXON Data Science Internship (1–30 December 2026)

**Task 4:** Streamlit Web App / Dashboard

**GitHub:** https://github.com/Kushi153/TXON_04

**TXON LinkedIn:** https://www.linkedin.com/company/etxon/posts/

## Objective
Build a simple interactive dashboard on the cleaned diabetes dataset from Task 1 and deploy it free on Streamlit Community Cloud.

## Dataset
Pima Indians Diabetes dataset (cleaned in Task 1) — 768 patients, 9 columns.
Outcome: 1 = diabetic (268 patients, 34.9%), 0 = not diabetic (500 patients, 65.1%).

Note: this dataset contains women patients only (age 21+), so there is no men/women column to filter.

## What the dashboard shows
- Title and short intro, with a 3D animated look: moving gradient background, floating glass metric cards, animated title
- Metric cards (checked from the CSV):
  - Total patients: **768**
  - Diabetic (Outcome = 1): **268**
  - Average Glucose: **121.66**
  - Average BMI: **32.46**
- Two filters:
  - Outcome dropdown: All / Diabetic / Not diabetic
  - Age group dropdown: All ages / 21–35 (498 patients) / 36–50 (189 patients) / 51+ (81 patients)
- Dataset preview table (first 20 rows, changes with the filters)
- Rotatable 3D scatter chart: Glucose, BMI and Age (drag to rotate, changes with the filters)
- Average Glucose and BMI by Outcome chart (changes with the filters)
- Glucose distribution chart in bright yellow (not diabetic) and hot pink (diabetic) on a dark panel (changes with the filters)
- Danger highlight toggle: red cells in the table for Glucose 140+ and BMI 30+ (normal table when off)
- Project Theory button: opens a theory page with the project story in smooth glassy cards plus 3 plots: diabetic % by age group (line), feature correlation (bar), Glucose spread (box plot) in the same colours
- Footer: **TXON DATA SCIENCE INTERN** — clicking it opens TXON's LinkedIn page — with Mail, WhatsApp and GitHub redirect buttons

## Files in this repository
| File | What it is |
| --- | --- |
| `app.py` | Streamlit dashboard code |
| `diabetes-cleaned.csv` | Cleaned dataset from Task 1 |
| `requirements.txt` | streamlit, pandas, plotly |
| `README.md` | This file |

## See the output before deployment (local run)
GitHub shows only the code, it does not run Streamlit. To see the dashboard output on your own laptop before deploying:

```bash
pip install -r requirements.txt
streamlit run app.py
```

Then open the local link Streamlit shows in the terminal (usually http://localhost:8501).
Check the 4 metric numbers above, change both filters once, and drag the 3D chart to rotate it.

## Deployment
Deployed free on Streamlit Community Cloud from this repository:
- Repository: `Kushi153/TXON_04`
- Branch: `main`
- Main file: `app.py`

## Live app
Live Streamlit link: https://txon-diabetes-dashboard.streamlit.app

## Tools used
Python, Pandas, Streamlit, Plotly, GitHub
