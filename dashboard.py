
import streamlit as st
import pandas as pd

from src.data_manager import load_all_data
from src.progress_tracker import get_student_progress
from src.analytics import (
    get_overall_stats,
    identify_at_risk_students
)
from src.analytics import get_task_difficulty_analysis
from src.report_generator import (
    generate_student_report,
    generate_overall_report
)
from src.milestone_tracker import check_milestones

# Page configuration
st.set_page_config(
    page_title="AI Internship Progress Tracker",
    page_icon="📊",
    layout="wide"
)

# Dashboard heading
st.title("📊 AI Internship Progress Tracker")
st.write("Monitor student progress and internship performance.")

# Load datasets
students, tasks, submissions = load_all_data()

# Calculate overall statistics
stats = get_overall_stats(students, tasks, submissions)

# Display overall metrics
st.subheader("Overall Internship Statistics")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", stats["total_students"])
col2.metric("Total Tasks", stats["total_tasks"])
col3.metric("Completed Tasks", stats["completed_tasks"])
col4.metric("Average Completion", f'{stats["average_completion_rate"]}%')

# Student selection
st.subheader("Individual Student Progress")

selected_student = st.selectbox(
    "Select a Student",
    students["student_id"]
)

progress = get_student_progress(
    selected_student,
    students,
    submissions
)

if isinstance(progress, dict):

    st.write("Student Name:", progress["name"])

    col1, col2, col3 = st.columns(3)

    col1.metric("Completed", progress["completed"])
    col2.metric("In Progress", progress["in_progress"])
    col3.metric("Not Started", progress["not_started"])

    st.progress(progress["completion_rate"] / 100)

    st.write(
        "Completion Rate:",
        f'{progress["completion_rate"]}%'
    )

    st.write(
        "Average Score:",
        progress["average_score"]
    )

    # Student Milestone Achievement
    st.subheader("🏆 Milestone Achievement")

    achieved = check_milestones(progress)

    if achieved:
        st.success("Milestones Achieved:")
        for milestone in achieved:
            st.write("✅", milestone)
    else:
        st.info("No milestones achieved yet.")

    # Download individual student report
    student_report = generate_student_report(progress)

    st.download_button(
        label="Download Student Report",
        data=student_report,
        file_name=f"{selected_student}_report.txt",
        mime="text/plain"
    )

# Overall task status chart
st.subheader("Overall Task Status")

chart_data = pd.DataFrame({
    "Status": ["Completed", "In Progress", "Not Started"],
    "Count": [
        stats["completed_tasks"],
        stats["in_progress_tasks"],
        stats["not_started_tasks"]
    ]
})

st.bar_chart(
    chart_data.set_index("Status")
)

# At-risk students
st.subheader("⚠️ At-Risk Students")

at_risk = identify_at_risk_students(
    students,
    threshold=50
)

if not at_risk.empty:
    st.dataframe(at_risk, width="stretch")
else:
    st.success("No at-risk students found!")

# Student records
st.subheader("All Student Records")
st.dataframe(students, width="stretch")

# Task Difficulty Analysis
st.subheader("📊 Task Difficulty Analysis")

difficulty_data = get_task_difficulty_analysis(tasks, submissions)

st.bar_chart(difficulty_data)

# Generate overall internship report
overall_report = generate_overall_report(stats)

st.download_button(
    label="Download Overall Report",
    data=overall_report,
    file_name="overall_internship_report.txt",
    mime="text/plain"
)


st.success("Dashboard loaded successfully!")
