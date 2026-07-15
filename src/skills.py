import re

SKILLS_POOL = [
    "python", "java", "c++", "sql", "excel",
    "power bi", "tableau",
    "machine learning", "deep learning",
    "data analysis", "data visualization",
    "tensorflow", "pytorch",
    "django", "flask",
    "aws", "azure", "docker", "kubernetes",
    "nlp", "spark", "hadoop"
]

def extract_skills(text):
    text = text.lower()
    found = []

    for skill in SKILLS_POOL:
        if re.search(re.escape(skill), text):
            found.append(skill)

    return set(found)