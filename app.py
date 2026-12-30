import pandas as pd
import streamlit as st

st.set_page_config(page_title="Diabetes Dashboard", layout="wide")

st.title("Diabetes Data Dashboard")
st.write("TXON Task 4 — a simple dashboard on the cleaned Pima Indians Diabetes dataset from Task 1.")

df = pd.read_csv("diabetes-cleaned.csv")

# Metric cards (full dataset)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total patients", len(df))
c2.metric("Diabetic (Outcome = 1)", int((df["Outcome"] == 1).sum()))
c3.metric("Average Glucose", f"{df['Glucose'].mean():.2f}")
c4.metric("Average BMI", f"{df['BMI'].mean():.2f}")

st.subheader("Filter")
choice = st.selectbox("Outcome", ["All", "Diabetic", "Not diabetic"])

if choice == "Diabetic":
    view = df[df["Outcome"] == 1]
elif choice == "Not diabetic":
    view = df[df["Outcome"] == 0]
else:
    view = df

st.write(f"Showing {len(view)} patients")
st.dataframe(view.head(20), use_container_width=True)

st.subheader("Average Glucose and BMI by Outcome")
chart = view.groupby("Outcome")[["Glucose", "BMI"]].mean()
chart.index = ["Not diabetic (0)" if i == 0 else "Diabetic (1)" for i in chart.index]
st.bar_chart(chart)

st.subheader("Glucose distribution")
hist = view["Glucose"].round(-1).value_counts().sort_index()
st.bar_chart(hist)

st.caption("Intern: Buddha Ravi Teja | TXON Data Science Internship (1-30 December 2026) | Task 4: Streamlit Dashboard")
