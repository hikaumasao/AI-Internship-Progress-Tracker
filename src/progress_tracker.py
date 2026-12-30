
def get_student_progress(student_id, students, submissions):

    # Find the student
    student = students[students["student_id"] == student_id]

    if student.empty:
        return "Student not found!"

    # Get submissions for this student
    student_data = submissions[
        submissions["student_id"] == student_id
    ]

    total_tasks = len(student_data)

    completed = len(
        student_data[student_data["status"] == "Completed"]
    )

    in_progress = len(
        student_data[student_data["status"] == "In Progress"]
    )

    not_started = len(
        student_data[student_data["status"] == "Not Started"]
    )

    # Calculate average score
    average_score = student_data["score"].mean()

    if total_tasks > 0:
        completion_rate = (completed / total_tasks) * 100
    else:
        completion_rate = 0

    return {
        "student_id": student_id,
        "name": student["name"].iloc[0],
        "total_tasks": total_tasks,
        "completed": completed,
        "in_progress": in_progress,
        "not_started": not_started,
        "average_score": round(average_score, 2) if average_score == average_score else 0,
        "completion_rate": round(completion_rate, 2)
    }
