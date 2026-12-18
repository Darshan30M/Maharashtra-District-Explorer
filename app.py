
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================
st.set_page_config(
    page_title="Maharashtra District Intelligence",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================================================
# 2. CUSTOM DESIGN
# ==================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(circle at 10% 5%, #172554 0%, transparent 30%),
        radial-gradient(circle at 90% 15%, #312e81 0%, transparent 25%),
        #080d1b;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111a30, #090f1e);
    border-right: 1px solid #273653;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    letter-spacing: -1.5px;
    color: #ffffff;
}

.subtitle {
    color: #94a3b8;
    font-size: 14px;
    margin-bottom: 25px;
}

.logo {
    background: linear-gradient(135deg, #8b5cf6, #06b6d4);
    color: white;
    border-radius: 16px;
    padding: 14px 8px;
    text-align: center;
    font-size: 27px;
    font-weight: 800;
    letter-spacing: 1px;
    box-shadow: 0 8px 30px #4f46e566;
    margin-bottom: 12px;
}

.section-title {
    color: #f8fafc;
    font-size: 20px;
    font-weight: 700;
    margin-top: 24px;
    margin-bottom: 13px;
}

.metric-card {
    background: linear-gradient(145deg, #17243d, #10182b);
    border: 1px solid #2b3b5c;
    border-radius: 17px;
    padding: 20px;
    min-height: 125px;
    box-shadow: 0 8px 25px #00000025;
}

.metric-label {
    color: #9aabc7;
    font-size: 12px;
    font-weight: 600;
    margin-bottom: 10px;
}

.metric-value {
    color: #ffffff;
    font-size: 25px;
    font-weight: 800;
}

.metric-icon {
    font-size: 21px;
    margin-bottom: 8px;
}

.info-card {
    background: linear-gradient(120deg, #172554, #17243d);
    border: 1px solid #3b4f7a;
    border-left: 4px solid #8b5cf6;
    border-radius: 13px;
    padding: 17px 20px;
    margin: 18px 0;
    color: #dbeafe;
}

.method-card {
    background: #111b30;
    border: 1px solid #273653;
    border-radius: 15px;
    padding: 18px;
    min-height: 145px;
}

.method-heading {
    color: #c4b5fd;
    font-size: 15px;
    font-weight: 700;
    margin-bottom: 10px;
}

.method-text {
    color: #cbd5e1;
    font-size: 13px;
    line-height: 1.7;
}

.footer {
    border-top: 1px solid #273653;
    margin-top: 45px;
    padding: 20px 0 12px 0;
    color: #8292ad;
    font-size: 12px;
    text-align: left;
}

.footer strong {
    color: #c4b5fd;
    letter-spacing: 1px;
    font-size: 13px;
}

div[data-testid="stDownloadButton"] button {
    background: linear-gradient(90deg, #7c3aed, #0891b2);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 600;
}

.stSelectbox label, .stMultiSelect label {
    color: #cbd5e1 !important;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 3. LOAD DATA
# ==================================================
DATA_PATH = Path("01.Data/processed/maharashtra_districts_2011.csv")

@st.cache_data
def load_data(path):
    return pd.read_csv(path)

if not DATA_PATH.exists():
    st.error("Dataset not found!")
    st.write("Expected location:", str(DATA_PATH))
    st.stop()

df = load_data(DATA_PATH)

required_columns = [
    "District_Name",
    "Population",
    "Male_Population",
    "Female_Population",
    "Literate_Population",
    "Illiterate_Population",
    "Total_Workers",
    "Literacy_Rate",
    "Sex_Ratio"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(f"Missing columns: {missing_columns}")
    st.stop()

numeric_columns = required_columns[1:]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["District_Name", "Population"])
df["District_Name"] = df["District_Name"].astype(str)


# ==================================================
# 4. SIDEBAR
# ==================================================
with st.sidebar:

    st.markdown(
        '<div class="logo">~¿DM</div>',
        unsafe_allow_html=True
    )

    st.markdown("### DISTRICT INTELLIGENCE")
    st.caption("MAHARASHTRA • CENSUS 2011")

    st.divider()

    st.markdown("### 🔎 Dashboard Filters")

    district_list = sorted(df["District_Name"].unique())

    selected_districts = st.multiselect(
        "Select districts",
        options=district_list,
        default=district_list
    )

    if not selected_districts:
        st.warning("Please select at least one district.")
        st.stop()

    filtered_df = df[
        df["District_Name"].isin(selected_districts)
    ].copy()

    st.divider()

    st.markdown("### 📌 Project Information")
    st.caption(
        "An interactive district-level data explorer "
        "built with Python, Pandas, Streamlit and Plotly."
    )

    st.caption("Source: Census of India 2011")

    st.divider()

    st.caption("Developed by Darshan Marathe")


# ==================================================
# 5. MAIN HEADER
# ==================================================
st.markdown(
    '<div class="main-title">'
    'Maharashtra District Intelligence'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Discover population, literacy, gender and workforce '
    'patterns across Maharashtra districts.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<span style="background:#243454;color:#c4b5fd;'
    f'padding:7px 13px;border-radius:20px;font-size:12px;">'
    f'● {len(filtered_df)} DISTRICTS SELECTED</span>',
    unsafe_allow_html=True
)


# ==================================================
# 6. HISTORICAL DATA NOTICE
# ==================================================
st.markdown("""
<div class="info-card">
    <strong>ℹ️ DATA PERIOD & INTERPRETATION</strong><br><br>
    This dashboard uses district-level data from the
    <strong>Census of India 2011</strong>.
    Population and other figures represent the historical
    2011 census, not current population estimates.
    Please interpret the results in their historical context.
</div>
""", unsafe_allow_html=True)


# ==================================================
# 7. KPI CALCULATIONS
# ==================================================
total_population = filtered_df["Population"].sum()
total_male = filtered_df["Male_Population"].sum()
total_female = filtered_df["Female_Population"].sum()
total_workers = filtered_df["Total_Workers"].sum()

total_literate = filtered_df["Literate_Population"].sum()
total_illiterate = filtered_df["Illiterate_Population"].sum()

literacy_denominator = total_literate + total_illiterate

weighted_literacy = (
    total_literate / literacy_denominator * 100
    if literacy_denominator > 0 else 0
)

total_sex_ratio = (
    total_female / total_male * 1000
    if total_male > 0 else 0
)


# ==================================================
# 8. KPI CARDS
# ==================================================
st.markdown(
    '<div class="section-title">📍 Maharashtra at a Glance</div>',
    unsafe_allow_html=True
)

kpis = [
    ("👥", "TOTAL POPULATION", f"{total_population:,.0f}"),
    ("📚", "WEIGHTED LITERACY", f"{weighted_literacy:.2f}%"),
    ("⚖️", "SEX RATIO", f"{total_sex_ratio:.0f}"),
    ("💼", "TOTAL WORKERS", f"{total_workers:,.0f}")
]

cols = st.columns(4)

for col, (icon, label, value) in zip(cols, kpis):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-icon">{icon}</div>
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)


# ==================================================
# 9. CHART STYLE
# ==================================================
chart_layout = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color="#dbeafe", family="Inter"),
    margin=dict(l=15, r=15, t=55, b=15),
    xaxis=dict(showgrid=False, zeroline=False),
    yaxis=dict(gridcolor="#273653", zeroline=False),
    legend=dict(
        bgcolor="rgba(0,0,0,0)",
        font=dict(color="#cbd5e1")
    )
)


# ==================================================
# 10. POPULATION ANALYSIS
# ==================================================
st.markdown(
    '<div class="section-title">📊 Population Analysis</div>',
    unsafe_allow_html=True
)

population_df = filtered_df.sort_values(
    "Population", ascending=False
)

fig_population = px.bar(
    population_df,
    x="District_Name",
    y="Population",
    color="Population",
    color_continuous_scale=[
        "#312e81", "#6366f1", "#22d3ee"
    ],
    title="District-wise Population",
    hover_data={"Population": ":,"}
)

fig_population.update_layout(**chart_layout)
fig_population.update_layout(
    xaxis_title="District",
    yaxis_title="Population",
    coloraxis_showscale=False
)
fig_population.update_xaxes(tickangle=-40)

st.plotly_chart(
    fig_population,
    use_container_width=True
)


# ==================================================
# 11. LITERACY ANALYSIS
# ==================================================
left, right = st.columns(2)

with left:

    st.markdown(
        '<div class="section-title">📚 Literacy Insights</div>',
        unsafe_allow_html=True
    )

    literacy_df = filtered_df.sort_values(
        "Literacy_Rate", ascending=True
    )

    fig_literacy = px.bar(
        literacy_df,
        x="Literacy_Rate",
        y="District_Name",
        orientation="h",
        color="Literacy_Rate",
        color_continuous_scale=[
            "#4338ca", "#8b5cf6", "#22d3ee"
        ],
        title="District Literacy Rate"
    )

    fig_literacy.update_layout(**chart_layout)
    fig_literacy.update_layout(
        xaxis_title="Literacy Rate (%)",
        yaxis_title="",
        coloraxis_showscale=False
    )

    st.plotly_chart(
        fig_literacy,
        use_container_width=True
    )


# ==================================================
# 12. GENDER ANALYSIS
# ==================================================
with right:

    st.markdown(
        '<div class="section-title">👥 Gender Distribution</div>',
        unsafe_allow_html=True
    )

    gender_df = filtered_df[
        [
            "District_Name",
            "Male_Population",
            "Female_Population"
        ]
    ].melt(
        id_vars="District_Name",
        var_name="Gender",
        value_name="Population"
    )

    gender_df["Gender"] = gender_df["Gender"].replace({
        "Male_Population": "Male",
        "Female_Population": "Female"
    })

    fig_gender = px.bar(
        gender_df,
        x="District_Name",
        y="Population",
        color="Gender",
        barmode="group",
        color_discrete_map={
            "Male": "#818cf8",
            "Female": "#22d3ee"
        },
        title="Male vs Female Population"
    )

    fig_gender.update_layout(**chart_layout)
    fig_gender.update_layout(
        xaxis_title="District",
        yaxis_title="Population"
    )
    fig_gender.update_xaxes(tickangle=-40)

    st.plotly_chart(
        fig_gender,
        use_container_width=True
    )


# ==================================================
# 13. WORKFORCE ANALYSIS
# ==================================================
st.markdown(
    '<div class="section-title">💼 Workforce Analysis</div>',
    unsafe_allow_html=True
)

worker_df = filtered_df.copy()

worker_df["Worker_Rate"] = (
    worker_df["Total_Workers"]
    / worker_df["Population"] * 100
)

fig_workers = px.scatter(
    worker_df,
    x="Literacy_Rate",
    y="Worker_Rate",
    size="Population",
    color="District_Name",
    hover_name="District_Name",
    title="Literacy Rate vs Worker-to-Population Ratio",
    labels={
        "Literacy_Rate": "Literacy Rate (%)",
        "Worker_Rate": "Workers as % of Total Population"
    }
)

fig_workers.update_layout(**chart_layout)

st.plotly_chart(
    fig_workers,
    use_container_width=True
)

st.caption(
    "Worker-to-population ratio is calculated as total workers "
    "divided by total population. It is not the same as the "
    "standard labour force participation rate."
)


# ==================================================
# 14. DISTRICT COMPARISON
# ==================================================
st.markdown(
    '<div class="section-title">⚡ Compare Districts</div>',
    unsafe_allow_html=True
)

compare_col1, compare_col2 = st.columns(2)

with compare_col1:
    district_1 = st.selectbox(
        "First district",
        district_list,
        index=0
    )

with compare_col2:
    default_second = min(1, len(district_list) - 1)

    district_2 = st.selectbox(
        "Second district",
        district_list,
        index=default_second
    )

if district_1 == district_2:
    st.info("Choose two different districts for a comparison.")
else:
    comparison_df = df[
        df["District_Name"].isin([district_1, district_2])
    ].copy()

    comparison_metrics = [
        "Population",
        "Literacy_Rate",
        "Sex_Ratio",
        "Total_Workers"
    ]

    comparison_long = comparison_df.melt(
        id_vars="District_Name",
        value_vars=comparison_metrics,
        var_name="Metric",
        value_name="Value"
    )

    fig_compare = px.bar(
        comparison_long,
        x="Metric",
        y="Value",
        color="District_Name",
        barmode="group",
        title="District Comparison"
    )

    fig_compare.update_layout(**chart_layout)

    st.plotly_chart(
        fig_compare,
        use_container_width=True
    )


# ==================================================
# 15. CORRELATION ANALYSIS
# ==================================================
st.markdown(
    '<div class="section-title">🧠 Data Relationships</div>',
    unsafe_allow_html=True
)

correlation_columns = [
    "Population",
    "Male_Population",
    "Female_Population",
    "Literacy_Rate",
    "Sex_Ratio",
    "Total_Workers"
]

correlation = filtered_df[
    correlation_columns
].corr()

fig_corr = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu",
    zmin=-1,
    zmax=1,
    title="Correlation Between Key Indicators"
)

fig_corr.update_layout(**chart_layout)

st.plotly_chart(
    fig_corr,
    use_container_width=True
)


# ==================================================
# 16. DISTRICT DATA TABLE
# ==================================================
st.markdown(
    '<div class="section-title">🗂️ District Data Explorer</div>',
    unsafe_allow_html=True
)

st.dataframe(
    filtered_df.sort_values(
        "Population", ascending=False
    ),
    use_container_width=True,
    hide_index=True
)

csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="⬇️ Download Selected District Data",
    data=csv,
    file_name="maharashtra_district_data.csv",
    mime="text/csv"
)


# ==================================================
# 17. METHODOLOGY AND DATA NOTES
# ==================================================
st.markdown(
    '<div class="section-title">📖 Data Methodology & Notes</div>',
    unsafe_allow_html=True
)

method1, method2, method3 = st.columns(3)

with method1:
    st.markdown("""
    <div class="method-card">
        <div class="method-heading">📅 Data Source</div>
        <div class="method-text">
            Source: Census of India 2011.<br>
            This project uses historical district-level
            population and demographic data.
        </div>
    </div>
    """, unsafe_allow_html=True)

with method2:
    st.markdown("""
    <div class="method-card">
        <div class="method-heading">📚 Literacy Calculation</div>
        <div class="method-text">
            Weighted Literacy Rate =<br>
            Total Literate Population ÷
            (Total Literate + Total Illiterate Population)
            × 100.<br>
            This avoids simply averaging district percentages.
        </div>
    </div>
    """, unsafe_allow_html=True)

with method3:
    st.markdown("""
    <div class="method-card">
        <div class="method-heading">⚖️ Sex Ratio</div>
        <div class="method-text">
            Sex Ratio = Female Population ÷
            Male Population × 1,000.<br>
            It represents females per 1,000 males.
        </div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="info-card">
    <strong>⚠️ IMPORTANT DATA LIMITATIONS</strong><br><br>
    • Census 2011 figures should not be treated as current estimates.<br>
    • Historical district boundaries and names may differ from
      present-day administrative boundaries.<br>
    • Correlation indicates association, not proof of cause and effect.<br>
    • Results change when different districts are selected.
</div>
""", unsafe_allow_html=True)


# ==================================================
# 18. PROFESSIONAL FOOTER
# ==================================================
st.markdown("""
<div class="footer">
    <strong>~¿DM &nbsp; BY DARSHAN MARATHE</strong><br><br>
    Maharashtra District Intelligence Explorer<br>
    Built with Python • Pandas • Streamlit • Plotly
    <br><br>
    DATA SOURCE: CENSUS OF INDIA 2011
    <br><br>
    <span style="color:#64748b;">
        An independent educational data analytics project.
    </span>
</div>
""", unsafe_allow_html=True)


