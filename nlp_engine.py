import re

SKILLS_DB = ["Python","Java","SQL","React","Machine Learning","AWS","Docker"]

def extract_skills(text):
    found = []
    for skill in SKILLS_DB:
        if re.search(skill, text, re.IGNORECASE):
            found.append(skill)
    return list(set(found))