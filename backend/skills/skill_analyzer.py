from skills.extractor import extract_skills_from_text
from skills.skill_catalog import ROLES_SKILLS

def analyze_skill_gap(resume_text, target_role):

    resume_skills = extract_skills_from_text(resume_text)

    required_skills = ROLES_SKILLS.get(target_role.lower(), [])

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    return {
        "target_role": target_role,
        "resume_skills": resume_skills,
        "required_skills": required_skills,
        "missing_skills": missing_skills
    }