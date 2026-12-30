
import os
from datetime import datetime


def generate_student_report(progress):

    report = f"""
========================================
       STUDENT PROGRESS REPORT
========================================

Student ID       : {progress['student_id']}
Student Name     : {progress['name']}

Total Tasks      : {progress['total_tasks']}
Completed        : {progress['completed']}
In Progress      : {progress['in_progress']}
Not Started      : {progress['not_started']}

Average Score    : {progress['average_score']}%
Completion Rate  : {progress['completion_rate']}%

Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

========================================
"""

    os.makedirs("reports", exist_ok=True)

    file_path = f"reports/{progress['student_id']}_report.txt"

    with open(file_path, "w") as file:
        file.write(report)

    return report


def generate_overall_report(stats):

    report = f"""
========================================
       OVERALL INTERNSHIP REPORT
========================================

Total Students       : {stats['total_students']}
Total Tasks          : {stats['total_tasks']}
Total Submissions    : {stats['total_submissions']}

Completed Tasks      : {stats['completed_tasks']}
In Progress Tasks    : {stats['in_progress_tasks']}
Not Started Tasks    : {stats['not_started_tasks']}

Average Completion  : {stats['average_completion_rate']}%
Average Score       : {stats['average_score']}%

Report Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

========================================
"""

    os.makedirs("reports", exist_ok=True)

    file_path = "reports/overall_report.txt"

    with open(file_path, "w") as file:
        file.write(report)

    return report
