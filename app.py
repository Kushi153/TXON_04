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
    /* Animated buttons: Project Theory + Back */
    .stButton > button {
        background: linear-gradient(90deg, #2563eb, #7c3aed, #db2777, #2563eb);
        background-size: 300% 100%;
        color: white !important;
        font-weight: bold;
        font-size: 1.05rem;
        border: 2px solid rgba(255,255,255,0.55);
        border-radius: 999px;
        padding: 0.65rem 1.8rem;
        box-shadow: 0 10px 28px rgba(124,58,237,0.55);
        transition: transform .3s ease, box-shadow .3s ease, background-position .6s ease;
        animation: buttonGlow 2.6s ease-in-out infinite;
    }
    .stButton > button:hover {
        transform: translateY(-4px) scale(1.07);
        background-position: 100% 0;
        box-shadow: 0 18px 42px rgba(219,39,119,0.75), 0 0 26px rgba(250,204,21,0.55);
        border-color: #facc15;
        color: white !important;
    }
    .stButton > button:active { transform: scale(0.97); }
    @keyframes buttonGlow {
        0%,100% { box-shadow: 0 10px 28px rgba(124,58,237,0.55); }
        50% { box-shadow: 0 10px 38px rgba(56,189,248,0.85), 0 0 20px rgba(56,189,248,0.5); }
    }
    /* Theory cards: rotating light border on hover */
    .theory-card { position: relative; overflow: hidden; }
    .theory-card::before {
        content: "";
        position: absolute;
        inset: -60%;
        background: conic-gradient(from 0deg, transparent 0deg, rgba(56,189,248,0.55) 60deg, transparent 120deg, rgba(250,204,21,0.5) 200deg, transparent 260deg, rgba(255,46,136,0.5) 320deg, transparent 360deg);
        opacity: 0;
        transition: opacity .45s ease;
        animation: borderSpin 3.2s linear infinite paused;
        pointer-events: none;
    }
    .theory-card:hover::before { opacity: 1; animation-play-state: running; }
    .theory-card:hover {
        transform: translateY(-8px) scale(1.015) rotate(-0.4deg);
        border-color: rgba(250,204,21,0.85);
        box-shadow: 0 30px 55px rgba(0,0,0,0.5), 0 0 30px rgba(56,189,248,0.45);
    }
    @keyframes borderSpin { to { transform: rotate(360deg); } }
    .theory-card h3, .theory-card p { position: relative; z-index: 1; }
    /* Plotly charts: glass frame, smooth hover glow */
    [data-testid="stPlotlyChart"] {
        background: rgba(15,23,42,0.55);
        border: 1px solid rgba(255,255,255,0.35);
        border-radius: 20px;
        padding: 10px;
        transition: transform .4s ease, box-shadow .4s ease, border-color .4s ease;
        animation: fadeUp .8s ease both;
    }
    [data-testid="stPlotlyChart"]:hover {
        transform: translateY(-5px) scale(1.01);
        border-color: rgba(250,204,21,0.9);
        box-shadow: 0 26px 50px rgba(0,0,0,0.5), 0 0 28px rgba(56,189,248,0.5);
    }
    .subtitle { font-size: 1.05rem; line-height: 1.7; color: #e2e8f0; }
    .subtitle .word {
        display: inline-block;
        transition: transform .25s ease, color .25s ease, text-shadow .25s ease;
        cursor: default;
    }
    .block-container { animation: pageIn .7s ease both; }
    @keyframes pageIn {
        from { opacity: 0; transform: translateY(26px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .theory-card {
        background: rgba(255,255,255,0.12);
        border: 1px solid rgba(255,255,255,0.35);
        border-radius: 20px;
        padding: 22px 26px;
        margin: 16px 0;
        box-shadow: 0 18px 35px rgba(0,0,0,0.35);
        backdrop-filter: blur(10px);
        animation: fadeUp .8s ease both;
        transition: transform .35s ease, box-shadow .35s ease;
    }
    .theory-card:hover {
        transform: translateY(-6px) scale(1.01);
        box-shadow: 0 28px 50px rgba(0,0,0,0.45);
    }
    @keyframes fadeUp {
        from { opacity: 0; transform: translateY(34px); }
        to { opacity: 1; transform: translateY(0); }
    }
    .theory-card h3 { color: #7dd3fc; margin-top: 0; }
    .theory-card p { color: #e2e8f0; line-height: 1.75; }
    .subtitle .word:hover {
        transform: translateY(-5px) scale(1.18) rotate(-2deg);
        color: #facc15;
        text-shadow: 0 6px 18px rgba(250,204,21,0.65);
    }
    /* Calm glassy finish: smooth and attractive, no spinning */
    .theory-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.20), rgba(255,255,255,0.07) 55%, rgba(125,211,252,0.12));
        border: 1px solid rgba(255,255,255,0.45);
        border-radius: 24px;
        box-shadow: 0 20px 45px rgba(2,6,23,0.35), inset 0 1px 0 rgba(255,255,255,0.55);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        transition: transform .55s cubic-bezier(.22,1,.36,1), box-shadow .55s ease, border-color .55s ease, background .55s ease;
    }
    .theory-card::before { display: none; }
    .theory-card:hover {
        transform: translateY(-5px);
        border-color: rgba(255,255,255,0.8);
        background: linear-gradient(135deg, rgba(255,255,255,0.27), rgba(255,255,255,0.10) 55%, rgba(167,139,250,0.18));
        box-shadow: 0 30px 60px rgba(2,6,23,0.45), inset 0 1px 0 rgba(255,255,255,0.7), 0 0 24px rgba(125,211,252,0.25);
    }
    .theory-card h3 {
        background: linear-gradient(90deg, #7dd3fc, #c4b5fd, #6ee7b7);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 1.35rem;
        letter-spacing: .02em;
    }
    .theory-card p { color: rgba(241,245,249,0.94); font-size: 1.02rem; }
    .stButton > button {
        background: linear-gradient(135deg, rgba(56,189,248,0.85), rgba(124,58,237,0.85));
        border: 1px solid rgba(255,255,255,0.6);
        box-shadow: 0 12px 30px rgba(2,6,23,0.35), inset 0 1px 0 rgba(255,255,255,0.55);
        backdrop-filter: blur(12px);
        animation: none;
        transition: transform .45s cubic-bezier(.22,1,.36,1), box-shadow .45s ease, filter .45s ease;
    }
    .stButton > button:hover {
        transform: translateY(-3px);
        filter: brightness(1.12);
        border-color: rgba(255,255,255,0.9);
        box-shadow: 0 20px 42px rgba(2,6,23,0.45), inset 0 1px 0 rgba(255,255,255,0.7), 0 0 22px rgba(125,211,252,0.35);
    }
    [data-testid="stPlotlyChart"] {
        background: linear-gradient(135deg, rgba(255,255,255,0.14), rgba(255,255,255,0.05));
        border: 1px solid rgba(255,255,255,0.4);
        box-shadow: 0 20px 45px rgba(2,6,23,0.35), inset 0 1px 0 rgba(255,255,255,0.5);
        backdrop-filter: blur(10px);
        transition: transform .55s cubic-bezier(.22,1,.36,1), box-shadow .55s ease, border-color .55s ease;
    }
    [data-testid="stPlotlyChart"]:hover {
        transform: translateY(-4px);
        border-color: rgba(255,255,255,0.75);
        box-shadow: 0 28px 55px rgba(2,6,23,0.45), 0 0 24px rgba(125,211,252,0.28);
    }
    .subtitle .word:hover {
        transform: translateY(-3px) scale(1.08);
        color: #bae6fd;
        text-shadow: 0 4px 14px rgba(125,211,252,0.55);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("Diabetes Data Dashboard")
st.markdown('<p class="subtitle"><span class="word">A</span> <span class="word">3D</span> <span class="word">animated</span> <span class="word">dashboard</span> <span class="word">on</span> <span class="word">the</span> <span class="word">cleaned</span> <span class="word">Pima</span> <span class="word">Indians</span> <span class="word">Diabetes</span> <span class="word">dataset</span> <span class="word">from</span> <span class="word">Task</span> <span class="word">1.</span> <span class="word">Drag</span> <span class="word">the</span> <span class="word">3D</span> <span class="word">chart</span> <span class="word">to</span> <span class="word">rotate</span> <span class="word">it.</span></p>', unsafe_allow_html=True)

def animated_words(text):
    return " ".join(f'<span class="word">{w}</span>' for w in text.split())

@st.cache_data
def load_data():
    data = pd.read_csv("diabetes-cleaned.csv")
    data["Group"] = data["Outcome"].map({0: "Not diabetic", 1: "Diabetic"})
    return data

if "page" not in st.session_state:
    st.session_state.page = "dashboard"

if st.session_state.page == "theory":
    st.button("← Back to Dashboard", on_click=lambda: st.session_state.update(page="dashboard"))
    st.title("Project Theory")
    st.markdown(
        '<p class="subtitle">' + animated_words("The story behind this dashboard, step by step.") + "</p>",
        unsafe_allow_html=True,
    )
    cards = [
        ("1. The Problem",
         "Diabetes is a long-term disease where blood sugar stays too high. "
         "If it is found early, treatment works better. So the question of this project is simple: "
         "can patient health numbers like Glucose, BMI and Age show who is at higher risk?"),
        ("2. The Dataset",
         "This project uses the Pima Indians Diabetes dataset: 768 women patients, age 21 and above. "
         "Each patient has 8 health measurements — Pregnancies, Glucose, BloodPressure, SkinThickness, "
         "Insulin, BMI, DiabetesPedigreeFunction and Age. The last column, Outcome, tells the answer: "
         "1 means diabetic (268 patients) and 0 means not diabetic (500 patients)."),
        ("3. Cleaning the Data (Task 1)",
         "Some values were hidden missing values written as 0. Glucose cannot be 0 in a living patient. "
         "Insulin had 374 such fake zeros, SkinThickness 227. Dropping those rows would throw away almost "
         "half the data, so each fake zero was replaced with the median of its own column. "
         "Median was chosen over mean because very large values pull the mean, but the median stays stable."),
        ("4. What the Data Said (Task 2)",
         "Glucose is the strongest signal: diabetic patients average 142.1, not diabetic average 110.7. "
         "BMI also matters, 35.4 against 30.9, and diabetic patients are older on average, 37.1 against 31.2 years. "
         "Some features move together, like Pregnancies with Age, so they carry overlapping information."),
        ("5. The Model (Task 3)",
         "A Logistic Regression model was trained on 80 percent of the data and tested on the remaining 20 percent. "
         "It reached about 82.5 percent accuracy. The most important lesson: a false negative is dangerous, "
         "because a diabetic patient is predicted as safe. Accuracy alone is never enough in medical data."),
        ("6. This Dashboard (Task 4)",
         "This dashboard makes the cleaned data easy to explore. Metric cards show the headline numbers, "
         "filters split patients by Outcome and Age group, the 3D chart shows Glucose, BMI and Age together, "
         "and the danger toggle paints risky Glucose and BMI values red in the table."),
        ("7. Conclusion",
         "Glucose, BMI and Age together give a strong early warning for diabetes risk in this dataset. "
         "Clean data first, honest numbers always, and visuals that anyone can understand — "
         "that is the full journey of this project."),
    ]
    theory_df = load_data()
    white = dict(font=dict(color="white", size=14),
                 title=dict(font=dict(color="white", size=19)),
                 legend=dict(font=dict(color="white", size=13)),
                 hoverlabel=dict(bgcolor="#1e3a8a", font=dict(color="white", size=13),
                                 bordercolor="#7dd3fc"))
    for i, (head, body) in enumerate(cards):
        st.markdown(
            f'<div class="theory-card" style="animation-delay:{i * 0.12}s">'
            f"<h3>{head}</h3><p>{body}</p></div>",
            unsafe_allow_html=True,
        )
        if i == 1:
            age_bins = pd.cut(theory_df["Age"], [20, 35, 50, 100],
                              labels=["21-35", "36-50", "51+"])
            rate = (theory_df.groupby(age_bins, observed=True)["Outcome"].mean() * 100).reset_index()
            rate.columns = ["Age group", "Diabetic %"]
            fig = px.line(rate, x="Age group", y="Diabetic %", markers=True,
                          title="Diabetic percentage by age group")
            fig.update_traces(line=dict(color="#38bdf8", width=4),
                              marker=dict(size=12, color="#ff2e88"))
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.45)",
                              xaxis=dict(tickfont=dict(color="white"), title_font=dict(color="white")),
                              yaxis=dict(tickfont=dict(color="white"), title_font=dict(color="white"),
                                         gridcolor="rgba(255,255,255,0.25)"), **white)
            st.plotly_chart(fig, use_container_width=True)
        if i == 3:
            corr = (theory_df.drop(columns=["Group"]).corr()["Outcome"]
                    .drop("Outcome").sort_values().reset_index())
            corr.columns = ["Feature", "Correlation"]
            fig = px.bar(corr, x="Correlation", y="Feature", orientation="h",
                         title="Which feature connects most with diabetes?",
                         color="Correlation", color_continuous_scale=["#38bdf8", "#a78bfa", "#ff2e88"])
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.45)",
                              xaxis=dict(tickfont=dict(color="white"), title_font=dict(color="white"),
                                         gridcolor="rgba(255,255,255,0.25)"),
                              yaxis=dict(tickfont=dict(color="white"), title_font=dict(color="white")),
                              coloraxis_colorbar=dict(tickfont=dict(color="white"),
                                                      title_font=dict(color="white")), **white)
            st.plotly_chart(fig, use_container_width=True)
        if i == 4:
            fig = px.box(theory_df, x="Group", y="Glucose", color="Group",
                         title="Glucose spread: diabetic vs not diabetic",
                         color_discrete_map={"Not diabetic": "#facc15", "Diabetic": "#ff2e88"})
            fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(15,23,42,0.45)",
                              xaxis=dict(tickfont=dict(color="white"), title_font=dict(color="white")),
                              yaxis=dict(tickfont=dict(color="white"), title_font=dict(color="white"),
                                         gridcolor="rgba(255,255,255,0.25)"), **white)
            st.plotly_chart(fig, use_container_width=True)
    st.stop()

st.button("📘 Project Theory →", on_click=lambda: st.session_state.update(page="theory"))

df = load_data()

# Metric cards (full dataset)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total patients", len(df))
c2.metric("Diabetic (Outcome = 1)", int((df["Outcome"] == 1).sum()))
c3.metric("Average Glucose", f"{df['Glucose'].mean():.2f}")
c4.metric("Average BMI", f"{df['BMI'].mean():.2f}")

st.subheader("Filters")
st.markdown(
    '<p class="subtitle" style="font-size:0.95rem">'
    + animated_words("Note: this Pima Indians Diabetes dataset contains women patients only (age 21+), so there is no men/women column to filter. Use the Age group filter below.")
    + "</p>",
    unsafe_allow_html=True,
)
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
