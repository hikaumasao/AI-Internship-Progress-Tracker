# AI Internship Progress Tracker 📊

## Project Overview

The **AI Internship Progress Tracker** is a Python-based application designed to monitor and analyze the progress of students participating in an internship program.

It helps track task completion, calculate student performance, identify students who may need additional support, and visualize overall internship progress through an interactive Streamlit dashboard.

## Objectives

- Monitor individual student internship progress.
- Track completed, ongoing, and pending tasks.
- Calculate task completion rates and average scores.
- Identify at-risk students based on completion rates.
- Track student milestone achievements.
- Generate individual and overall progress reports.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit

## Key Features

1. **Student Progress Tracking** – Displays individual student task progress and performance.
2. **Task Status Analysis** – Tracks completed, in-progress, and not-started tasks.
3. **At-Risk Student Detection** – Identifies students with completion rates below 50%.
4. **Milestone Tracking** – Recognizes Beginner, Intermediate, Advanced, and Expert milestones.
5. **Task Difficulty Analysis** – Analyzes completion rates across task difficulty levels.
6. **Interactive Dashboard** – Presents internship statistics and visualizations.
7. **Report Generation** – Allows users to download individual student reports and overall internship reports.

## Dashboard Preview

The application includes an interactive Streamlit dashboard with five sections:

- Dashboard Overview
- Student Progress
- Milestone Achievement
- At-Risk Students
- Analytics & Reports

Screenshots of the dashboard are available in the `screenshots/` folder.

## Project Structure

```text
AI_INTERNSHIP_PROGRESS_TRACKER/
│
├── data/
│   ├── students.csv
│   ├── tasks.csv
│   └── submissions.csv
│
├── src/
│   ├── __init__.py
│   ├── data_manager.py
│   ├── progress_tracker.py
│   ├── analytics.py
│   ├── visualization.py
│   ├── report_generator.py
│   └── milestone_tracker.py
│
├── reports/
│
├── screenshots/
│   ├── dashboard_overview.png
│   ├── student_progress.png
│   ├── milestone_achievement.png
│   ├── at_risk_students.png
│   └── analytics_reports.png
│
├── main.py
├── dashboard.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/hikaumasao/AI-Internship-Progress-Tracker.git
```

### 2. Navigate to the project folder

```bash
cd AI-INTERNSHIP-PROGRESS-TRACKER
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run dashboard.py
```

Open the local URL displayed in the terminal to access the dashboard.

## Sample Project Statistics

- Total Students: 10
- Total Tasks: 8
- Total Submissions: 30
- Completed Tasks: 16
- In-Progress Tasks: 8
- Not-Started Tasks: 6
- Average Completion Rate: 53.33%
- Average Score: 87.69%

## Future Enhancements

- Predictive analytics for identifying students at risk.
- Real-time progress updates.
- PDF and Excel report exports.
- Email notifications for pending tasks.
- More advanced performance visualizations.

## Conclusion

The AI Internship Progress Tracker provides a simple and interactive solution for monitoring internship performance. It combines Python-based data processing, analytics, milestone tracking, and visualization to support better internship progress management.

---

**Developed as part of the AI Internship Task – AI-SS-009.**