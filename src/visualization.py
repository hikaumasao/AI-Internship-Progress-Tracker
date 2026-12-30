
import matplotlib.pyplot as plt


def generate_student_chart(progress):

    categories = [
        "Completed",
        "In Progress",
        "Not Started"
    ]

    values = [
        progress["completed"],
        progress["in_progress"],
        progress["not_started"]
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(categories, values)

    plt.title(
        f"Task Progress - {progress['name']}"
    )

    plt.xlabel("Task Status")
    plt.ylabel("Number of Tasks")

    plt.tight_layout()

    plt.savefig("reports/student_progress.png")

    plt.show()

    plt.close()


def generate_overall_chart(stats):

    categories = [
        "Completed",
        "In Progress",
        "Not Started"
    ]

    values = [
        stats["completed_tasks"],
        stats["in_progress_tasks"],
        stats["not_started_tasks"]
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(categories, values)

    plt.title("Overall Internship Task Progress")

    plt.xlabel("Task Status")
    plt.ylabel("Number of Submissions")

    plt.tight_layout()

    plt.savefig("reports/overall_progress.png")

    plt.show()

    plt.close()
