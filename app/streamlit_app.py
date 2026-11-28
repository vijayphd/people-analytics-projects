"""People analytics demo app: attrition risk and pay equity.

    streamlit run app/streamlit_app.py
"""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
import streamlit as st
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA = Path(__file__).resolve().parent.parent / "data" / "hr_employees.csv"
CATEGORICAL = ["department", "overtime", "gender"]
NUMERIC = ["age", "job_level", "tenure_years", "monthly_income_inr", "job_satisfaction",
           "environment_satisfaction", "work_life_balance", "manager_rating", "engagement_score",
           "distance_from_home_km", "years_since_last_promotion"]

st.set_page_config(page_title="People Analytics Demo", page_icon="📊", layout="wide")


@st.cache_data
def load():
    return pd.read_csv(DATA)


@st.cache_resource
def attrition_model(hr):
    prep = ColumnTransformer([("num", StandardScaler(), NUMERIC), ("cat", OneHotEncoder(drop="first"), CATEGORICAL)])
    model = make_pipeline(prep, LogisticRegression(max_iter=1000, class_weight="balanced"))
    return model.fit(hr[NUMERIC + CATEGORICAL], hr.attrition == "Yes")


hr = load()
st.title("People Analytics Demo")
st.caption("Synthetic data for 2,000 employees · [source and notebooks](https://github.com/vijayphd/people-analytics-projects)")
risk_tab, pay_tab = st.tabs(["Attrition risk", "Pay equity"])

with risk_tab:
    model = attrition_model(hr)
    hr["risk"] = model.predict_proba(hr[NUMERIC + CATEGORICAL])[:, 1]

    st.subheader("Score an employee profile")
    c1, c2, c3 = st.columns(3)
    emp = {
        "department": c1.selectbox("Department", sorted(hr.department.unique())),
        "gender": c1.radio("Gender", ["Female", "Male"], horizontal=True),
        "overtime": c1.radio("Regular overtime", ["No", "Yes"], horizontal=True),
        "age": c1.slider("Age", 22, 59, 30),
        "job_level": c2.slider("Job level", 1, 5, 2),
        "tenure_years": c2.slider("Tenure (years)", 0.0, 20.0, 2.0, 0.5),
        "monthly_income_inr": c2.number_input("Monthly income (₹)", 15_000, 500_000, 45_000, 5_000),
        "years_since_last_promotion": c2.slider("Years since last promotion", 0, 10, 2),
        "job_satisfaction": c3.slider("Job satisfaction (1-4)", 1, 4, 3),
        "environment_satisfaction": c3.slider("Environment satisfaction (1-4)", 1, 4, 3),
        "work_life_balance": c3.slider("Work-life balance (1-4)", 1, 4, 3),
        "manager_rating": c3.slider("Manager rating (1-5)", 1, 5, 4),
        "engagement_score": c3.slider("Engagement (0-100)", 0, 100, 75),
        "distance_from_home_km": c3.slider("Commute (km)", 0.0, 60.0, 8.0, 0.5),
    }
    p = model.predict_proba(pd.DataFrame([emp]))[0, 1]
    pct = (hr.risk < p).mean()
    m1, m2 = st.columns(2)
    m1.metric("Relative risk score", f"{p:.0%}", help="Balanced-class logistic model: use for ranking, not as a literal probability.")
    m2.metric("Riskier than", f"{pct:.0%} of employees")
    st.progress(float(pct))

    st.subheader("Where the risk sits")
    by_dept = hr.groupby("department").agg(employees=("risk", "size"), mean_risk=("risk", "mean"),
                                           actual_attrition=("attrition", lambda s: (s == "Yes").mean()))
    st.dataframe(by_dept.sort_values("mean_risk", ascending=False).style.format(
        {"mean_risk": "{:.0%}", "actual_attrition": "{:.0%}"}), width="stretch")
    st.info("Use risk scores to decide who gets a stay conversation, never for adverse decisions about individuals.")

with pay_tab:
    dept = st.selectbox("Department", ["All"] + sorted(hr.department.unique()))
    d = hr if dept == "All" else hr[hr.department == dept]
    med = d.groupby("gender").monthly_income_inr.median()
    formula = "np.log(monthly_income_inr) ~ C(gender, Treatment('Male')) + C(job_level) + C(education) + tenure_years"
    if dept == "All":
        formula += " + C(department)"
    fit = smf.ols(formula, data=d).fit()
    b = fit.params.iloc[1]
    lo, hi = fit.conf_int().iloc[1]

    k1, k2, k3 = st.columns(3)
    k1.metric("Employees", f"{len(d):,}")
    k2.metric("Raw median gap", f"{1 - med['Female'] / med['Male']:.1%}", help="How much less women earn, on median pay")
    k3.metric("Adjusted gap", f"{1 - np.exp(b):.1%}", help=f"Same level, education, tenure. 95% CI {1 - np.exp(hi):.1%} to {1 - np.exp(lo):.1%}")
    st.caption("The raw gap mixes representation (who holds senior jobs) with unequal pay for comparable work. The adjusted gap isolates the second.")

    st.subheader("Median monthly pay by level")
    st.bar_chart(d.pivot_table(index="job_level", columns="gender", values="monthly_income_inr", aggfunc="median"),
                 stack=False, y_label="₹ per month")
