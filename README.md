<div align="center">

# People Analytics Projects

**Five end-to-end HR analytics projects in Python, each starting from a real business question and ending in a decision, plus a Streamlit app.**

Attrition · Pay equity · Engagement drivers · Workforce planning · Recruitment funnel

[![check](https://github.com/vijayphd/people-analytics-projects/actions/workflows/check.yml/badge.svg)](https://github.com/vijayphd/people-analytics-projects/actions/workflows/check.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB.svg?logo=python&logoColor=white)](requirements.txt)
[![Streamlit](https://img.shields.io/badge/app-Streamlit-FF4B4B.svg?logo=streamlit&logoColor=white)](app/streamlit_app.py)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

</div>

<table>
  <tr>
    <td width="50%" align="center"><a href="projects/01-attrition-prediction/attrition_prediction.ipynb"><img src="docs/gallery/attrition-drivers.png" alt="Top drivers of attrition by permutation importance"></a><br><sub><b>01 · What drives attrition</b></sub></td>
    <td width="50%" align="center"><a href="projects/02-pay-equity-audit/pay_equity_audit.ipynb"><img src="docs/gallery/pay-equity.png" alt="Distribution of actual pay over expected pay for men and women"></a><br><sub><b>02 · Who is underpaid</b></sub></td>
  </tr>
  <tr>
    <td align="center"><a href="projects/03-engagement-drivers/engagement_drivers.ipynb"><img src="docs/gallery/engagement-action-map.png" alt="Engagement action map of importance against current score"></a><br><sub><b>03 · What to fix first</b></sub></td>
    <td align="center"><a href="projects/05-recruitment-funnel/recruitment_funnel.ipynb"><img src="docs/gallery/recruitment-channels.png" alt="Cost per hire against days to offer for each sourcing channel"></a><br><sub><b>05 · Which channel pays off</b></sub></td>
  </tr>
</table>

## The projects

| # | Project | Business question | Methods | Open |
|---|---|---|---|---|
| 01 | [**Attrition prediction**](projects/01-attrition-prediction/attrition_prediction.ipynb) | Who is about to leave, why, and where should the retention budget go? | Logistic regression, random forest, ROC-AUC, permutation importance, expected-cost ranking | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vijayphd/people-analytics-projects/blob/main/projects/01-attrition-prediction/attrition_prediction.ipynb) |
| 02 | [**Pay-equity audit**](projects/02-pay-equity-audit/pay_equity_audit.ipynb) | Are women paid less for comparable work, and what would fixing it cost? | Raw vs adjusted gap, log-pay OLS, department breakdown, individual review list | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vijayphd/people-analytics-projects/blob/main/projects/02-pay-equity-audit/pay_equity_audit.ipynb) |
| 03 | [**Engagement drivers**](projects/03-engagement-drivers/engagement_drivers.ipynb) | Of everything in the survey, what should leadership act on first? | Relative weights (Johnson, 2000), importance × performance action map | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vijayphd/people-analytics-projects/blob/main/projects/03-engagement-drivers/engagement_drivers.ipynb) |
| 04 | [**Workforce planning**](projects/04-workforce-planning/workforce_planning.ipynb) | How many people must we hire at each level to grow 10% a year? | Markov transition matrix, headcount projection, retention what-if | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vijayphd/people-analytics-projects/blob/main/projects/04-workforce-planning/workforce_planning.ipynb) |
| 05 | [**Recruitment funnel**](projects/05-recruitment-funnel/recruitment_funnel.ipynb) | Which sourcing channels produce hires quickly and cheaply? | Stage conversion, time-to-offer, cost-per-hire, chi-square test | [![Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vijayphd/people-analytics-projects/blob/main/projects/05-recruitment-funnel/recruitment_funnel.ipynb) |

Every notebook is saved with its outputs, so you can read the full analysis on GitHub without running anything. Each one ends with **takeaways** for a manager and **try next** extensions for a student.

## Quick start

**In the browser:** click any **Open in Colab** badge. The notebook downloads its data automatically, with nothing to install.

**On your machine:**

```bash
git clone https://github.com/vijayphd/people-analytics-projects.git
cd people-analytics-projects
pip install -r requirements.txt
```

Then open any notebook in `projects/` with `jupyter lab`, or start the interactive demo with `streamlit run app/streamlit_app.py`.

## The app

[`app/streamlit_app.py`](app/streamlit_app.py) turns projects 01 and 02 into a tool an HR business partner could use:

- **Attrition risk:** set an employee profile with sliders and see the risk score, how it ranks against the workforce, and which departments carry the most risk.
- **Pay equity:** pick a department and compare the raw and adjusted gender pay gap, with median pay by level.

Deploy it free on [Streamlit Community Cloud](https://streamlit.io/cloud) by pointing it at `app/streamlit_app.py`. `python app/test_app.py` runs a headless smoke test.

## Data

Two synthetic datasets from [teaching-datasets](https://github.com/vijayphd/teaching-datasets), each with a full data dictionary:

- [`hr_employees.csv`](data/hr_employees.md): 2,000 employees, 22 columns (pay, satisfaction, engagement, overtime, attrition and more)
- [`hr_recruitment.csv`](data/hr_recruitment.md): 3,000 applicants with source, stage reached, timings and cost

They are synthetic, so you can share, publish and teach with them freely, and the effects built into them are documented so instructors know the right answers.

## Who this is for

- **MBA and HR students** building a portfolio: each project is a complete case you can present.
- **Faculty** teaching HR analytics: run a project in a 90-minute session, then set the "try next" items as assignments.
- **HR professionals** moving into analytics: swap in your own HRIS extract (same column names) and the notebooks still run.

The companion textbooks cover the theory: [HR Metrics and Analytics](https://hr-metrics-and-analytics.yuvijen.com/) and [HR Metrics and Dashboards](https://hr-metrics-and-dashboards.yuvijen.com/).

## A note on ethics

People analytics models make predictions about people. Use risk scores to decide **who gets support** (a stay conversation, a pay review), never to make adverse decisions about individuals. Check every model for differences across gender and other groups, and be open with employees about what data is used.

## License

Code is [MIT](LICENSE). The data is [CC BY 4.0](https://github.com/vijayphd/teaching-datasets/blob/main/LICENSE-DATA).

---

<sub>Made by [Dr. Vijayakumar P](https://vijayphd.com) · Ph.D. (Management), MBA, UGC JRF · free open textbooks at [yuvijen.com](https://yuvijen.com) · [YouTube](https://www.youtube.com/@profvijayphd) · [LinkedIn](https://www.linkedin.com/in/vijaymbaphd)</sub>
