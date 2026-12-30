
def get_overall_stats(students, tasks, submissions):

    total_students = len(students)
    total_tasks = len(tasks)
    total_submissions = len(submissions)

    completed = len(
        submissions[submissions["status"] == "Completed"]
    )

    in_progress = len(
        submissions[submissions["status"] == "In Progress"]
    )

    not_started = len(
        submissions[submissions["status"] == "Not Started"]
    )

    average_completion = students["completion_rate"].mean()

    average_score = submissions["score"].mean()

    return {
        "total_students": total_students,
        "total_tasks": total_tasks,
        "total_submissions": total_submissions,
        "completed_tasks": completed,
        "in_progress_tasks": in_progress,
        "not_started_tasks": not_started,
        "average_completion_rate": round(average_completion, 2),
        "average_score": round(average_score, 2)
    }

def identify_at_risk_students(students, threshold=50):

    at_risk = students[
        students["completion_rate"] < threshold
    ]

    return at_risk[
        ["student_id", "name", "completion_rate"]
    ]

def get_task_difficulty_analysis(tasks, submissions):

    # Combine task and submission data
    merged_data = submissions.merge(
        tasks,
        on="task_id"
    )

    # Calculate completion percentage by difficulty
    analysis = merged_data.groupby("difficulty").apply(
        lambda group: (
            (group["status"] == "Completed").sum()
            / len(group)
        ) * 100,
        include_groups=False
    )

    return analysis.round(2)
