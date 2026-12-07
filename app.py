
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="📊",
    layout="wide"
)

# Load dataset
@st.cache_data
def load_data():
    return pd.read_csv("data/cleaned_dataset.csv")

df = load_data()

# Dashboard title
st.title("📊 Student Study Habits & Academic Performance")
st.markdown(
    "Interactive dashboard exploring study habits, "
    "attendance, AI usage and academic performance."
)

st.divider()

# Sidebar filters
st.sidebar.header("Dashboard Filters")

ai_options = sorted(df["AI_Usage_Purpose"].dropna().unique())

selected_ai = st.sidebar.multiselect(
    "AI Usage Purpose",
    options=ai_options,
    default=ai_options
)

study_range = st.sidebar.slider(
    "Study Hours Per Day",
    float(df["Study_Hours_Per_Day"].min()),
    float(df["Study_Hours_Per_Day"].max()),
    (
        float(df["Study_Hours_Per_Day"].min()),
        float(df["Study_Hours_Per_Day"].max())
    )
)

attendance_range = st.sidebar.slider(
    "Attendance Percentage",
    float(df["Attendance_Percentage"].min()),
    float(df["Attendance_Percentage"].max()),
    (
        float(df["Attendance_Percentage"].min()),
        float(df["Attendance_Percentage"].max())
    )
)

# Apply filters
filtered_df = df[
    (df["AI_Usage_Purpose"].isin(selected_ai)) &
    (df["Study_Hours_Per_Day"].between(*study_range)) &
    (df["Attendance_Percentage"].between(*attendance_range))
]

if filtered_df.empty:
    st.warning("No records match the selected filters.")
    st.stop()

# KPI section
st.subheader("Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Students", f"{len(filtered_df):,}")
col2.metric(
    "Average Exam Score",
    f"{filtered_df['Final_Exam_Score'].mean():.2f}"
)
col3.metric(
    "Average Study Hours",
    f"{filtered_df['Study_Hours_Per_Day'].mean():.2f}"
)
col4.metric(
    "Average Attendance",
    f"{filtered_df['Attendance_Percentage'].mean():.2f}%"
)

st.divider()

# Chart 1: Study hours vs exam score
st.subheader("Study Hours vs Exam Performance")

fig1 = px.scatter(
    filtered_df,
    x="Study_Hours_Per_Day",
    y="Final_Exam_Score",
    color="AI_Usage_Purpose",
    hover_data=["Student_ID"],
    title="Study Hours and Final Exam Scores"
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: AI purpose analysis
st.subheader("Average Exam Score by AI Usage Purpose")

ai_scores = (
    filtered_df.groupby("AI_Usage_Purpose", as_index=False)
    ["Final_Exam_Score"].mean()
)

fig2 = px.bar(
    ai_scores,
    x="AI_Usage_Purpose",
    y="Final_Exam_Score",
    color="AI_Usage_Purpose",
    title="Average Score by AI Usage Purpose"
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Attendance analysis
st.subheader("Attendance vs Exam Performance")

fig3 = px.scatter(
    filtered_df,
    x="Attendance_Percentage",
    y="Final_Exam_Score",
    title="Attendance and Final Exam Scores",
    hover_data=["Student_ID"]
)
st.plotly_chart(fig3, use_container_width=True)

# Chart 4: Exam score distribution
st.subheader("Exam Score Distribution")

fig4 = px.histogram(
    filtered_df,
    x="Final_Exam_Score",
    nbins=20,
    title="Distribution of Final Exam Scores"
)
st.plotly_chart(fig4, use_container_width=True)

# Correlation analysis
st.subheader("Correlation Heatmap")

numeric_df = filtered_df.select_dtypes(include="number")
corr = numeric_df.corr()

fig5 = px.imshow(
    corr,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    title="Correlation Between Numerical Variables"
)
st.plotly_chart(fig5, use_container_width=True)

# Data preview
with st.expander("View Filtered Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

st.caption("SWYNEX Internship – Task 3: Interactive Dashboard")
