from src.data_manager import load_all_data
from src.analytics import get_overall_stats

students, tasks, submissions = load_all_data()

stats = get_overall_stats(students, tasks, submissions)

print("\n===== UPDATED INTERNSHIP STATISTICS =====")

for key, value in stats.items():
    print(f"{key}: {value}")