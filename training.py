def recommend(skill):
    courses = {
        "python": "Advanced Python Course",
        "machine learning": "Machine Learning Specialization",
        "communication": "Soft Skills Training",
        "data analysis": "Data Analytics Course"
    }

    return courses.get(skill.lower(), "General Training Program")