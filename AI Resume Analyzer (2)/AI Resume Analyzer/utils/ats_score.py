def calculate_ats_score(matched_count, total_skills):
    """Calculate a percentage ATS score based on matched skills."""
    if total_skills == 0:
        return 0.0
    return round((matched_count / total_skills) * 100, 2)


def get_score_label(score):
    """Return a simple label for the ATS score band."""
    if score >= 90:
        return 'Excellent'
    if score >= 75:
        return 'Good'
    if score >= 60:
        return 'Average'
    return 'Needs Improvement'
