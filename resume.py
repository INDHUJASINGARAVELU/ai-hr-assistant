def check_resume(text):
    skills = ["python", "machine learning", "data analysis"]

    score = 0
    for skill in skills:
        if skill in text.lower():
            score += 1

    percentage = (score / len(skills)) * 100

    if percentage >= 60:
        result = "Selected"
    else:
        result = "Not Selected"

    return result, percentage