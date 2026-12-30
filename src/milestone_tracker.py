def check_milestones(progress):

    milestones = {
        "Beginner": 25,
        "Intermediate": 50,
        "Advanced": 75,
        "Expert": 100
    }

    achieved = []

    for milestone, target in milestones.items():
        if progress["completion_rate"] >= target:
            achieved.append(milestone)

    return achieved