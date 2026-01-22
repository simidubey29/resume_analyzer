def improvement_score(skill_growth, similarity, structure_score):
    score = (
        0.4 * skill_growth +
        0.4 * similarity +
        0.2 * structure_score
    )
    return round(score * 100, 2)
