# ============================================
# 🐦 BIRD SPECIES ADVANCED DASHBOARD
# ============================================

import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# --------------------------------------------
# PAGE CONFIG
# --------------------------------------------
st.set_page_config(page_title="Bird Dashboard", layout="wide")

st.title("🐦 Bird Species Observation Dashboard")
st.markdown("""
This dashboard analyzes bird species distribution across **Forest and Grassland ecosystems**.

🔍 You can explore:
- Species diversity
- Environmental impact
- Geographic hotspots
- Seasonal patterns
""")

# --------------------------------------------
# LOAD DATA
# --------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("cleaned_bird_data.csv")
    return df

df = load_data()

# --------------------------------------------
# CLEAN IMPORTANT COLUMNS (SAFE)
# --------------------------------------------
df["Initial_Three_Min_Cnt"] = (
    df["Initial_Three_Min_Cnt"]
    .astype(str)
    .str.extract(r'(\d+)')[0]
)

df["Initial_Three_Min_Cnt"] = pd.to_numeric(
    df["Initial_Three_Min_Cnt"], errors="coerce"
).fillna(1)

# --------------------------------------------
# SIDEBAR FILTERS
# --------------------------------------------
st.sidebar.header("🔍 Filters")

habitat = st.sidebar.multiselect(
    "Select Habitat",
    df["Habitat"].unique(),
    default=df["Habitat"].unique()
)

species = st.sidebar.multiselect(
    "Select Species",
    df["Common_Name"].unique()
)

year_min = int(df["Year"].min())
year_max = int(df["Year"].max())
if year_min == year_max:
    year = (year_min, year_max)
    st.sidebar.write(f"Year range fixed at {year_min}")
else:
    year = st.sidebar.slider(
        "Select Year Range",
        year_min,
        year_max,
        (year_min, year_max)
    )

temp_min = int(df["Temperature"].min())
temp_max = int(df["Temperature"].max())
if temp_min == temp_max:
    temperature = (temp_min, temp_max)
    st.sidebar.write(f"Temperature range fixed at {temp_min}")
else:
    temperature = st.sidebar.slider(
        "Temperature Range",
        temp_min,
        temp_max,
        (temp_min, temp_max)
    )

# --------------------------------------------
# APPLY FILTERS
# --------------------------------------------
filtered_df = df[
    (df["Habitat"].isin(habitat)) &
    (df["Year"].between(year[0], year[1])) &
    (df["Temperature"].between(temperature[0], temperature[1]))
]

if species:
    filtered_df = filtered_df[filtered_df["Common_Name"].isin(species)]

# --------------------------------------------
# KPIs
# --------------------------------------------
st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Observations", len(filtered_df))
col2.metric("Unique Species", filtered_df["Common_Name"].nunique())
col3.metric("Avg Temperature", round(filtered_df["Temperature"].mean(), 2))
col4.metric("At Risk Species", filtered_df["PIF_Watchlist_Status"].eq(True).sum())

# --------------------------------------------
# TOP SPECIES
# --------------------------------------------
st.subheader("🐦 Top 10 Bird Species")

top_species = filtered_df["Common_Name"].value_counts().head(10)

fig1 = px.bar(top_species, title="Top Observed Species")
st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------
# HABITAT DISTRIBUTION
# --------------------------------------------
st.subheader("🌿 Habitat Distribution")

fig2 = px.pie(filtered_df, names="Habitat", title="Habitat Share")
st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------
# SEASONAL ANALYSIS
# --------------------------------------------
st.subheader("📅 Seasonal Trends")

season_data = filtered_df.groupby("Season").size().reset_index(name="Count")

fig3 = px.bar(season_data, x="Season", y="Count",
              title="Observations by Season")
st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------
# TIME ANALYSIS
# --------------------------------------------
st.subheader("⏰ Bird Activity by Hour")

fig4 = px.histogram(filtered_df, x="Hour", title="Activity by Hour")
st.plotly_chart(fig4, use_container_width=True)

# --------------------------------------------
# ENVIRONMENT ANALYSIS
# --------------------------------------------
st.subheader("🌡️ Environmental Impact")

fig5 = px.scatter(
    filtered_df,
    x="Temperature",
    y="Humidity",
    color="Habitat",
    title="Temperature vs Humidity"
)
st.plotly_chart(fig5, use_container_width=True)

# --------------------------------------------
# OBSERVER ANALYSIS
# --------------------------------------------
st.subheader("👤 Observer Analysis")

observer = filtered_df["Observer"].value_counts().head(10)

fig6 = px.bar(observer, title="Top Observers")
st.plotly_chart(fig6, use_container_width=True)

# --------------------------------------------
# 🌍 MAP VISUALIZATION
# --------------------------------------------
st.subheader("📍 Geographic Bird Observations")

map_df = filtered_df.dropna(subset=["Latitude", "Longitude"])

fig_map = px.scatter_map(
    map_df,
    lat="Latitude",
    lon="Longitude",
    color="Habitat",
    size="Initial_Three_Min_Cnt",
    size_max=15,
    hover_name="Common_Name",
    title="Bird Observation Map"
)

st.plotly_chart(fig_map, use_container_width=True)

# --------------------------------------------
# 🔥 HOTSPOT MAP
# --------------------------------------------
st.subheader("🔥 Bird Density Hotspots")

hotspot = map_df.groupby(["Latitude", "Longitude"]).size().reset_index(name="count")

fig_hotspot = px.density_map(
    hotspot,
    lat="Latitude",
    lon="Longitude",
    z="count",
    radius=10,
    title="Bird Density Heatmap"
)

st.plotly_chart(fig_hotspot, use_container_width=True)

# --------------------------------------------
# DATA TABLE
# --------------------------------------------
st.subheader("📄 Raw Data Preview")

st.dataframe(filtered_df.head(100))

# --------------------------------------------
# FOOTER
# --------------------------------------------
st.markdown("""
---
### 📌 Insights:
- Forest habitats show higher biodiversity  
- Bird activity peaks during morning and spring  
- Temperature and humidity influence bird behavior  
- Certain species are at conservation risk  

### 🛠 Tools Used:
- Python (Pandas, Plotly)
- Streamlit Dashboard
- SQL Integration (MySQL)

---
""")