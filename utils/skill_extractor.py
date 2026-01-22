SKILL_SET = [
    "python", "sql", "excel", "power bi",
    "machine learning", "statistics",
    "tableau", "git"
]

def extract_skills_from_text(text):
    found = []
    for skill in SKILL_SET:
        if skill in text:
            found.append(skill.title())
    return found
