import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Diabetes Dashboard", layout="wide")

# 3D animated look: moving gradient, floating glass cards, hover lift
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(120deg, #0f172a, #1e3a8a, #6d28d9, #0f766e);
        background-size: 300% 300%;
        animation: moveGradient 14s ease infinite;
        color: white;
    }
    @keyframes moveGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    h1 {
        background: linear-gradient(90deg, #38bdf8, #a78bfa, #34d399, #38bdf8);
        background-size: 200% auto;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: shine 4s linear infinite;
        font-size: 3rem !important;
    }
    @keyframes shine { to { background-position: 200% center; } }
    [data-testid="stMetric"] {
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.35);
        border-radius: 18px;
        padding: 18px;
        box-shadow: 0 18px 35px rgba(0,0,0,0.35);
        backdrop-filter: blur(10px);
        transform: perspective(700px) rotateX(4deg);
        transition: transform .35s ease, box-shadow .35s ease;
        animation: floatCard 4s ease-in-out infinite;
    }
    [data-testid="stMetric"]:hover {
        transform: perspective(700px) rotateX(0deg) translateY(-8px) scale(1.03);
        box-shadow: 0 28px 50px rgba(0,0,0,0.45);
    }
    @keyframes floatCard {
        0%,100% { translate: 0 0; }
        50% { translate: 0 -6px; }
    }
    [data-testid="stMetricLabel"], [data-testid="stMetricValue"] { color: white !important; }
    .subtitle { font-size: 1.05rem; line-height: 1.7; color: #e2e8f0; }
    .subtitle .word {
        display: inline-block;
        transition: transform .25s ease, color .25s ease, text-shadow .25s ease;
        cursor: default;
    }
    .subtitle .word:hover {
        transform: translateY(-5px) scale(1.18) rotate(-2deg);
        color: #facc15;
        text-shadow: 0 6px 18px rgba(250,204,21,0.65);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Diabetes Data Dashboard")
st.markdown('<p class="subtitle"><span class="word">A</span> <span class="word">3D</span> <span class="word">animated</span> <span class="word">dashboard</span> <span class="word">on</span> <span class="word">the</span> <span class="word">cleaned</span> <span class="word">Pima</span> <span class="word">Indians</span> <span class="word">Diabetes</span> <span class="word">dataset</span> <span class="word">from</span> <span class="word">Task</span> <span class="word">1.</span> <span class="word">Drag</span> <span class="word">the</span> <span class="word">3D</span> <span class="word">chart</span> <span class="word">to</span> <span class="word">rotate</span> <span class="word">it.</span></p>', unsafe_allow_html=True)

df = pd.read_csv("diabetes-cleaned.csv")
df["Group"] = df["Outcome"].map({0: "Not diabetic", 1: "Diabetic"})

# Metric cards (full dataset)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total patients", len(df))
c2.metric("Diabetic (Outcome = 1)", int((df["Outcome"] == 1).sum()))
c3.metric("Average Glucose", f"{df['Glucose'].mean():.2f}")
c4.metric("Average BMI", f"{df['BMI'].mean():.2f}")

st.subheader("Filters")
st.caption("Note: this Pima Indians Diabetes dataset contains women patients only (age 21+), so there is no men/women column to filter. Use the Age group filter below.")
f1, f2 = st.columns(2)
choice = f1.selectbox("Outcome", ["All", "Diabetic", "Not diabetic"])
age_choice = f2.selectbox("Age group", ["All ages", "21-35", "36-50", "51+"])

view = df
if choice == "Diabetic":
    view = view[view["Outcome"] == 1]
elif choice == "Not diabetic":
    view = view[view["Outcome"] == 0]

if age_choice == "21-35":
    view = view[(view["Age"] >= 21) & (view["Age"] <= 35)]
elif age_choice == "36-50":
    view = view[(view["Age"] >= 36) & (view["Age"] <= 50)]
elif age_choice == "51+":
    view = view[view["Age"] >= 51]

st.write(f"Showing {len(view)} patients")
danger_on = st.toggle("Highlight danger in table (red)", value=False)
table = view.drop(columns=["Group"]).head(20)
if danger_on:
    st.caption("Red = danger level: Glucose 140 or above, BMI 30 or above.")
    def danger_cell(value, limit):
        return "background-color:#dc2626; color:white; font-weight:bold" if value >= limit else ""
    styled = (
        table.style
        .map(lambda v: danger_cell(v, 140), subset=["Glucose"])
        .map(lambda v: danger_cell(v, 30), subset=["BMI"])
    )
    st.dataframe(styled, use_container_width=True)
else:
    st.dataframe(table, use_container_width=True)

st.subheader("3D view — Glucose, BMI and Age (drag to rotate)")
fig3d = px.scatter_3d(
    view, x="Glucose", y="BMI", z="Age", color="Group",
    color_discrete_map={"Not diabetic": "#38bdf8", "Diabetic": "#f472b6"},
    opacity=0.75, height=620,
)
fig3d.update_traces(marker=dict(size=4))
fig3d.update_layout(
    paper_bgcolor="rgba(0,0,0,0)", font_color="white",
    scene=dict(xaxis_title="Glucose", yaxis_title="BMI", zaxis_title="Age"),
    margin=dict(l=0, r=0, t=10, b=0),
)
st.plotly_chart(fig3d, use_container_width=True)

st.subheader("Average Glucose and BMI by Outcome")
chart = view.groupby("Group")[["Glucose", "BMI"]].mean().reset_index().melt(
    id_vars="Group", var_name="Measure", value_name="Average"
)
fig_bar = px.bar(chart, x="Group", y="Average", color="Measure", barmode="group", text_auto=".1f")
fig_bar.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font_color="white")
st.plotly_chart(fig_bar, use_container_width=True)

st.subheader("Glucose distribution")
fig_hist = px.histogram(
    view, x="Glucose", color="Group", nbins=25, barmode="group", opacity=1,
    color_discrete_map={"Not diabetic": "#facc15", "Diabetic": "#ff2e88"},
)
fig_hist.update_traces(marker_line_color="white", marker_line_width=0.8)
fig_hist.update_layout(
    paper_bgcolor="rgba(15,23,42,0.78)", plot_bgcolor="rgba(15,23,42,0.78)",
    font_color="white", xaxis_title="Glucose", yaxis_title="Patients",
    xaxis=dict(gridcolor="rgba(255,255,255,0.25)"),
    yaxis=dict(gridcolor="rgba(255,255,255,0.25)"),
    legend_title_text="Group",
)
st.plotly_chart(fig_hist, use_container_width=True)

st.markdown("---")
st.markdown(
    "<h3 style='text-align:center; letter-spacing:3px;'>"
    "<a href='https://www.linkedin.com/company/etxon/posts/' target='_blank' "
    "style='color:white; text-decoration:none;'>TXON DATA SCIENCE INTERN</a></h3>",
    unsafe_allow_html=True,
)
b1, b2, b3 = st.columns(3)
b1.link_button("Mail", "mailto:bkushirt@gmail.com", use_container_width=True)
b2.link_button("WhatsApp", "https://wa.me/919703504923", use_container_width=True)
b3.link_button("GitHub", "https://github.com/Kushi153", use_container_width=True)
