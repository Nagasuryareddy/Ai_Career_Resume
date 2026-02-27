JOB_DB = {
    "Software Developer": ["Python","SQL","Git"],
    "Data Analyst": ["Python","SQL","Excel"],
    "ML Engineer": ["Python","Machine Learning","Docker"]
}

def match_jobs(user_skills):
    results = {}

    for job, skills in JOB_DB.items():
        match = len(set(user_skills) & set(skills))
        percentage = int((match/len(skills))*100)
        results[job] = percentage

    return results