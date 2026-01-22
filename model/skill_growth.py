def skill_growth(skills_old, skills_new):
    old = set(skills_old)
    new = set(skills_new)
    added_skills = new - old
    growth_score = len(added_skills) / max(len(new), 1)
    return growth_score, list(added_skills)
