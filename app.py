import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    layout="wide"
)

# Title
st.title("📊 Student Performance Analysis Dashboard")

# Load data with caching
@st.cache_data
def load_data():
    df = pd.read_csv("data/students.csv")
    df["total_score"] = (
        df["math_score"] +
        df["science_score"] +
        df["english_score"]
    )
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filters")

gender_filter = st.sidebar.multiselect(
    "Select Gender",
    options=df["gender"].unique(),
    default=df["gender"].unique()
)

filtered_df = df[df["gender"].isin(gender_filter)]

# KPI section
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", filtered_df.shape[0])
col2.metric(
    "Average Total Score",
    round(filtered_df["total_score"].mean(), 2)
)
col3.metric(
    "Average Attendance (%)",
    round(filtered_df["attendance_percentage"].mean(), 2)
)

st.divider()

# Charts section
st.subheader("Performance Insights")

col1, col2 = st.columns(2)

# Average score by gender
with col1:
    st.markdown("**Average Total Score by Gender**")
    fig1, ax1 = plt.subplots()
    filtered_df.groupby("gender")["total_score"].mean().plot(
        kind="bar",
        ax=ax1
    )
    ax1.set_ylabel("Total Score")
    st.pyplot(fig1)

# Attendance vs performance
with col2:
    st.markdown("**Attendance vs Total Score**")
    fig2, ax2 = plt.subplots()
    sns.scatterplot(
        x="attendance_percentage",
        y="total_score",
        data=filtered_df,
        alpha=0.4,
        ax=ax2
    )
    ax2.set_xlabel("Attendance Percentage")
    ax2.set_ylabel("Total Score")
    st.pyplot(fig2)

st.divider()

# Study hours vs performance (FIXED visualization)
st.markdown("### Study Hours vs Academic Performance")

fig3, ax3 = plt.subplots()
sns.regplot(
    x="study_hours",
    y="total_score",
    data=filtered_df,
    scatter_kws={"alpha": 0.3},
    line_kws={"color": "red"},
    ax=ax3
)
ax3.set_xlabel("Study Hours")
ax3.set_ylabel("Total Score")
ax3.set_title("Impact of Study Hours on Performance")
st.pyplot(fig3)

# Insight text
st.info(
    "📌 **Insight:** Study hours show a positive relationship with academic performance. "
    "However, improvements begin to plateau at higher study durations, indicating "
    "diminishing returns."
)