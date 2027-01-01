
import streamlit as st
import pandas as pd

from src.data_manager import load_all_data
from src.progress_tracker import get_student_progress
from src.analytics import (
    get_overall_stats,
    identify_at_risk_students,
    get_task_difficulty_analysis
)
from src.milestone_tracker import check_milestones
from src.report_generator import (
    generate_student_report,
    generate_overall_report
)

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Internship Progress Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM DARK THEME
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1117;
    color: #F0F2F6;
}

[data-testid="stSidebar"] {
    background-color: #161B22;
    border-right: 1px solid #30363D;
}

[data-testid="stMetric"] {
    background-color: #1C2333;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #30363D;
}

[data-testid="stMetricLabel"] {
    color: #AAB4C3;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF;
}

h1, h2, h3 {
    color: #FFFFFF;
}

.stProgress > div > div > div > div {
    background-color: #3B82F6;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    border-color: #30363D;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD PROJECT DATA
# ==========================================

students, tasks, submissions = load_all_data()

stats = get_overall_stats(students, tasks, submissions)


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.title("📊 AI Tracker")

    st.caption("Internship Management System")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard Overview",
            "Student Progress",
            "Milestone Achievement",
            "At-Risk Students",
            "Analytics & Reports"
        ]
    )

    st.divider()

    st.info("Monitor student performance and internship progress.")

    st.caption("AI Internship Task - AI-SS-009")


# ==========================================
# DASHBOARD OVERVIEW
# ==========================================

if page == "Dashboard Overview":

    st.title("📊 Dashboard Overview")

    st.write(
        "Welcome to the AI Internship Progress Tracker. "
        "Monitor overall internship performance."
    )

    st.divider()

    st.subheader("Overall Internship Statistics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Students",
        stats["total_students"]
    )

    col2.metric(
        "Total Tasks",
        stats["total_tasks"]
    )

    col3.metric(
        "Completed Tasks",
        stats["completed_tasks"]
    )

    col4.metric(
        "Average Completion",
        f'{stats["average_completion_rate"]}%'
    )

    st.divider()

    st.subheader("📈 Overall Task Status")

    chart_data = pd.DataFrame({
        "Status": [
            "Completed",
            "In Progress",
            "Not Started"
        ],
        "Count": [
            stats["completed_tasks"],
            stats["in_progress_tasks"],
            stats["not_started_tasks"]
        ]
    })

    st.bar_chart(
        chart_data.set_index("Status")
    )

    st.divider()

    st.subheader("👥 Student Records")

    st.dataframe(
        students,
        width="stretch",
        hide_index=True
    )


# ==========================================
# INDIVIDUAL STUDENT PROGRESS
# ==========================================

elif page == "Student Progress":

    st.title("👩‍🎓 Individual Student Progress")

    selected_student = st.selectbox(
        "Select Student ID",
        students["student_id"]
    )

    progress = get_student_progress(
        selected_student,
        students,
        submissions
    )

    if isinstance(progress, dict):

        st.subheader(
            f'Welcome, {progress["name"]}!'
        )

        st.divider()

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Completed",
            progress["completed"]
        )

        col2.metric(
            "In Progress",
            progress["in_progress"]
        )

        col3.metric(
            "Not Started",
            progress["not_started"]
        )

        st.write("Completion Progress")

        st.progress(
            progress["completion_rate"] / 100
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Completion Rate",
            f'{progress["completion_rate"]}%'
        )

        col2.metric(
            "Average Score",
            f'{progress["average_score"]}%'
        )

        st.divider()

        st.subheader("📊 Student Task Distribution")

        student_chart = pd.DataFrame({
            "Status": [
                "Completed",
                "In Progress",
                "Not Started"
            ],
            "Tasks": [
                progress["completed"],
                progress["in_progress"],
                progress["not_started"]
            ]
        })

        st.bar_chart(
            student_chart.set_index("Status")
        )

        student_report = generate_student_report(progress)

        st.download_button(
            label="📥 Download Student Report",
            data=student_report,
            file_name=f'{selected_student}_report.txt',
            mime="text/plain"
        )


# ==========================================
# MILESTONE ACHIEVEMENT
# ==========================================

elif page == "Milestone Achievement":

    st.title("🏆 Milestone Achievement")

    selected_student = st.selectbox(
        "Select Student",
        students["student_id"],
        key="milestone_student"
    )

    progress = get_student_progress(
        selected_student,
        students,
        submissions
    )

    if isinstance(progress, dict):

        st.subheader(progress["name"])

        st.metric(
            "Completion Rate",
            f'{progress["completion_rate"]}%'
        )

        achieved = check_milestones(progress)

        milestones = {
            "Beginner": 25,
            "Intermediate": 50,
            "Advanced": 75,
            "Expert": 100
        }

        st.divider()

        for milestone, target in milestones.items():

            if milestone in achieved:

                st.success(
                    f"🏆 {milestone} - Achieved ({target}%)"
                )

            else:

                st.info(
                    f"🔒 {milestone} - Target: {target}%"
                )


# ==========================================
# AT-RISK STUDENTS
# ==========================================

elif page == "At-Risk Students":

    st.title("⚠️ At-Risk Student Detection")

    st.write(
        "Students with a completion rate below 50% "
        "are identified as at-risk students."
    )

    at_risk = identify_at_risk_students(
        students,
        threshold=50
    )

    st.metric(
        "Number of At-Risk Students",
        len(at_risk)
    )

    st.divider()

    if not at_risk.empty:

        st.warning(
            "The following students require additional attention."
        )

        st.dataframe(
            at_risk,
            width="stretch",
            hide_index=True
        )

    else:

        st.success(
            "No at-risk students found!"
        )


# ==========================================
# ANALYTICS AND REPORTS
# ==========================================

elif page == "Analytics & Reports":

    st.title("📈 Analytics & Reports")

    st.subheader("Task Difficulty Analysis")

    difficulty_data = get_task_difficulty_analysis(
        tasks,
        submissions
    )

    st.bar_chart(difficulty_data)

    st.divider()

    st.subheader("Overall Internship Statistics")

    col1, col2 = st.columns(2)

    col1.metric(
        "Average Score",
        f'{stats["average_score"]}%'
    )

    col2.metric(
        "Average Completion",
        f'{stats["average_completion_rate"]}%'
    )

    st.divider()

    st.subheader("📄 Generate Overall Report")

    overall_report = generate_overall_report(stats)

    st.download_button(
        label="📥 Download Overall Report",
        data=overall_report,
        file_name="overall_internship_report.txt",
        mime="text/plain"
    )

    st.success(
        "Your internship analytics are ready!"
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Internship Progress Tracker | "
    "Developed using Python, Pandas and Streamlit"
)
