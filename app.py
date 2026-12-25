
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from src import analysis as an
from src.generate_data import make_data

ROOT = Path(__file__).parent
BROWNS = ["#4A2E1F", "#8B5E3C", "#B8895A", "#D2B48C", "#6F4E37"]

st.set_page_config(page_title="Consumer Behaviour Study", layout="wide")
st.markdown(f"<style>{(ROOT / 'assets/style.css').read_text()}</style>", unsafe_allow_html=True)

def show(fig):
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      font_color="#3B2518", colorway=BROWNS)
    st.plotly_chart(fig, use_container_width=True, theme=None)

st.title("Consumer behaviour and buying patterns")
st.write("Segmentation, targeting, positioning and the AIDA journey, from survey responses.")

file = st.sidebar.file_uploader("Upload your survey CSV", type="csv")
if file:
    df = pd.read_csv(file)
    missing = [c for c in an.REQUIRED if c not in df.columns]
    if missing:
        st.error("Add these columns to your CSV: " + ", ".join(missing))
        st.stop()
    df = df.dropna(subset=an.REQUIRED)
else:
    sample = ROOT / "data/sample_survey.csv"
    df = pd.read_csv(sample) if sample.exists() else make_data()
    st.warning("Showing simulated sample data. Upload your own survey to see real findings.")

for col, label in [("age_group", "Age group"), ("gender", "Gender"), ("city_tier", "City tier")]:
    opts = sorted(df[col].unique())
    df = df[df[col].isin(st.sidebar.multiselect(label, opts, default=opts))]
k = st.sidebar.slider("Number of segments", 2, 5, 3)
if len(df) < 20:
    st.info("Select at least 20 responses to run the analysis.")
    st.stop()
df = an.segment(df, k)
f = an.funnel(df)

a, b, c = st.columns(3)
a.metric("Responses", len(df))
b.metric("Average monthly spend", f"₹{df.monthly_spend.mean():,.0f}")
c.metric("Reach action stage", f"{f.respondents.iloc[-1] / len(df):.0%}")

tabs = st.tabs(["Buying patterns", "STP", "AIDA", "Drivers", "SQL insights", "Recommendations"])
with tabs[0]:
    l, r = st.columns(2)
    with l:
        show(px.histogram(df, x="primary_trigger", color="age_group", barmode="group",
                          title="Purchase triggers by age"))
    with r:
        show(px.pie(df, names="channel", hole=.55, title="Preferred channel",
                    color_discrete_sequence=BROWNS))
    show(px.box(df, x="income_band", y="monthly_spend", title="Spend by income band"))
with tabs[1]:
    st.subheader("Segments and targeting score")
    st.dataframe(an.targeting(df), use_container_width=True)
    st.subheader("Positioning: what each segment values")
    show(px.imshow(an.profile(df), text_auto=True, aspect="auto",
                   color_continuous_scale=["#F3E9DA", "#B8895A", "#4A2E1F"]))
with tabs[2]:
    show(px.funnel(f, x="respondents", y="stage", title="AIDA funnel"))
with tabs[3]:
    d = an.drivers(df)
    show(px.bar(x=d.values, y=d.index, orientation="h", title="Link with purchase action",
                labels={"x": "Spearman correlation", "y": ""}))
    st.caption("Correlation shows association, not cause.")
with tabs[4]:
    for title, table in an.run_sql(df, ROOT / "sql/queries.sql"):
        st.subheader(title)
        st.dataframe(table, hide_index=True, use_container_width=True)
with tabs[5]:
    for rec in an.recommendations(df):
        st.markdown(f"- {rec}")
    st.download_button("Download segmented data", df.to_csv(index=False), "segmented.csv")
