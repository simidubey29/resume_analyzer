# utils/analyzer.py

def analyze(resume_old, resume_new):
    """
    FINAL simplified analyzer to avoid argument mismatch
    """

    text_old = resume_old.get("raw_text", "")
    text_new = resume_new.get("raw_text", "")

    # Basic similarity score
    old_words = set(text_old.lower().split())
    new_words = set(text_new.lower().split())

    if not old_words or not new_words:
        similarity = 0.0
    else:
        similarity = len(old_words & new_words) / len(old_words | new_words)

    improvement_score = round(similarity * 100, 2)

    added_skills = list(new_words - old_words)[:10]

    return {
        "similarity": similarity,
        "added_skills": added_skills,
        "improvement_score": improvement_score,
        "shortlisting_probability": similarity,
        "missing_skills": []
    }