import re
from typing import List, Tuple

SKILL_DATABASE = [
    'Python', 'Flask', 'Django', 'FastAPI', 'Java', 'C++', 'SQL', 'MySQL',
    'PostgreSQL', 'MongoDB', 'HTML', 'CSS', 'Bootstrap', 'JavaScript', 'React', 'Git',
    'GitHub', 'REST API', 'Docker', 'Kubernetes', 'Linux', 'AWS', 'Azure',
    'Machine Learning', 'Data Analysis', 'Pandas', 'NumPy', 'OpenCV', 'TensorFlow',
    'Scikit-learn'
]


def extract_skills(text: str) -> List[str]:
    """Extract skills from text using a predefined skill list."""
    text_lower = text.lower()
    matched = []
    for skill in SKILL_DATABASE:
        if skill.lower() in text_lower:
            matched.append(skill)
    return matched


def compare_skills(resume_skills: List[str], job_skills: List[str]) -> Tuple[List[str], List[str]]:
    """Compare resume skills against job description skills."""
    resume_set = set(resume_skills)
    job_set = set(job_skills)
    matched = sorted(resume_set & job_set)
    missing = sorted(job_set - resume_set)
    return matched, missing


def generate_suggestions(missing_skills: List[str]) -> List[str]:
    """Create beginner-friendly suggestions for improving a resume."""
    suggestions = []
    if missing_skills:
        suggestions.append(f"Add missing technical skills such as: {', '.join(missing_skills[:5])}.")
    suggestions.append('Improve project descriptions with measurable outcomes and technologies used.')
    suggestions.append('Mention GitHub repositories and practical implementations of your work.')
    suggestions.append('Include relevant certifications, coursework, or internships.')
    suggestions.append('Quantify achievements with metrics such as performance improvements or project scope.')
    suggestions.append('Use more keywords from the job description throughout your resume.')
    return suggestions
