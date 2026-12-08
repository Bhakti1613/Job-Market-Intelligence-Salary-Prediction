

import streamlit as st
import pandas as pd
import joblib

# Load dataset and saved model
df = pd.read_csv("ds_salaries_cleane.csv")
saved_model = joblib.load("salary_predictor.pkl")

model = saved_model["model"]
preprocessor = saved_model["preprocessor"]

# Page configuration
st.set_page_config(
    page_title="Job Market Intelligence",
    page_icon="💼",
    layout="wide"
)

# Header
st.header("🤖 Salary Prediction")
st.write("Predict estimated annual salary based on job role, experience, location, and other job attributes.")
st.subheader("Salary Prediction & Job Market Analytics")
st.write(
    "Explore estimated salaries based on job role, "
    "experience, location, and employment details."
)


st.divider()

# Salary Analytics KPI Dashboard
st.header("📊 Salary Market Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Average Salary",
    f"${df['salary_in_usd'].mean():,.0f}"
)

col2.metric(
    "Highest Salary",
    f"${df['salary_in_usd'].max():,.0f}"
)

col3.metric(
    "Lowest Salary",
    f"${df['salary_in_usd'].min():,.0f}"
)

col4.metric(
    "Total Job Records",
    f"{len(df):,}"
)

st.divider()

# Salary Analysis Chart
st.header("📊 Average Salary by Experience Level")

salary_by_experience = (
    df.groupby("experience_level")["salary_in_usd"]
    .mean()
    .sort_values(ascending=False)
)

st.bar_chart(salary_by_experience)


# Top 10 Highest-Paying Job Titles
st.header("🏆 Top 10 Highest-Paying Job Titles")

top_jobs = (
    df.groupby("job_title")["salary_in_usd"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_jobs)


# Salary by Company Location
st.header("🌍 Average Salary by Company Location")

top_locations = (
    df.groupby("company_location")["salary_in_usd"]
    .mean()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_locations)

# Salary Trend by Work Year
st.header("📈 Average Salary Trend by Work Year")

salary_trend = (
    df.groupby("work_year")["salary_in_usd"]
    .mean()
    .sort_index()
)

st.line_chart(salary_trend)
# Input section
st.header("Enter Job Profile")


col1, col2 = st.columns(2)

with col1:
    work_year = st.selectbox(
        "Work Year",
        sorted(df["work_year"].unique(), reverse=True)
    )

    experience_level = st.selectbox(
        "Experience Level",
        ["EN", "MI", "SE", "EX"]
    )

    job_title = st.selectbox(
        "Job Title",
        sorted(df["job_title"].unique())
    )

    company_location = st.selectbox(
        "Company Location",
        sorted(df["company_location"].unique())
    )

with col2:
    employment_type = st.selectbox(
        "Employment Type",
        ["FT", "PT", "CT", "FL"]
    )

    remote_ratio = st.selectbox(
        "Remote Work Ratio",
        [0, 50, 100]
    )

    company_size = st.selectbox(
        "Company Size",
        ["S", "M", "L"]
    )

st.divider()

# Prediction
if st.button("💰 Predict Salary", use_container_width=True):

    sample = pd.DataFrame([{
        "work_year": work_year,
        "experience_level": experience_level,
        "employment_type": employment_type,
        "job_title": job_title,
        "company_location": company_location,
        "remote_ratio": remote_ratio,
        "company_size": company_size
    }])

    X_sample = preprocessor.transform(sample)
    prediction = model.predict(X_sample)

    st.success("Salary Prediction Completed")

    st.metric(
        "Estimated Annual Salary (USD)",
        f"${prediction[0]:,.2f}"
    )

    st.caption(
        "This is a machine learning estimate, "
        "not a guaranteed salary."
    )

st.divider()

st.caption(
    "Built with Python | Pandas | Scikit-learn | Streamlit"
)
st.divider()

st.caption(
    "Note: Salary predictions are estimates based on historical dataset records "
    "from 2020–2023. Actual salaries may vary depending on market conditions "
    "and company policies."
)
