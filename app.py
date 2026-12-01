import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Data Jobs Salary Dashboard", layout="wide")

df = pd.read_csv("final_data.csv")

st.title("Data Jobs Salary Dashboard (India)")
st.caption("Average salaries in lakhs per year (₹ LPA), based on self-reported salary data")

# ---------- Sidebar filters ----------
st.sidebar.header("Filters")
all_titles = sorted(df["job_title"].unique())
titles = st.sidebar.multiselect("Job title", all_titles, default=all_titles)
exp = st.sidebar.slider(
    "Minimum experience (years)", 0, int(df["min_experience"].max()),
    (0, int(df["min_experience"].max()))
)
min_reports = st.sidebar.slider("Minimum salary reports per row", 1, 100, 10)

filtered = df[
    (df["job_title"].isin(titles))
    & (df["min_experience"].between(exp[0], exp[1]))
    & (df["num_of_salaries"] >= min_reports)
]

if filtered.empty:
    st.warning("No data for these filters. Try changing them.")
    st.stop()

# ---------- Key numbers ----------
c1, c2, c3 = st.columns(3)
c1.metric("Rows shown", len(filtered))
c2.metric("Average salary (LPA)", round(filtered["avg_salary"].mean(), 1))
c3.metric("Highest average (LPA)", round(filtered["avg_salary"].max(), 1))

# ---------- Charts ----------
left, right = st.columns(2)

by_title = (filtered.groupby("job_title")["avg_salary"].mean().round(2)
            .sort_values().reset_index())
fig1 = px.bar(by_title, x="avg_salary", y="job_title", orientation="h",
              title="Average salary by job title",
              labels={"avg_salary": "Salary (LPA)", "job_title": ""})
left.plotly_chart(fig1)

by_exp = filtered.groupby("min_experience")["avg_salary"].mean().round(2).reset_index()
fig2 = px.line(by_exp, x="min_experience", y="avg_salary", markers=True,
               title="Salary growth with experience",
               labels={"min_experience": "Experience (years)", "avg_salary": "Salary (LPA)"})
right.plotly_chart(fig2)

by_company = (filtered.groupby("company_name")
              .agg(avg_salary=("avg_salary", "mean"), reports=("num_of_salaries", "sum"))
              .round(2).sort_values("avg_salary", ascending=False).head(10).reset_index())
fig3 = px.bar(by_company, x="company_name", y="avg_salary", hover_data=["reports"],
              title="Top 10 companies by average salary",
              labels={"company_name": "", "avg_salary": "Salary (LPA)"})
st.plotly_chart(fig3)

# ---------- Data table ----------
st.subheader("Data")
st.dataframe(filtered.sort_values("avg_salary", ascending=False))