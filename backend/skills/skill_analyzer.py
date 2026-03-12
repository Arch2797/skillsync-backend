from skills.extractor import extract_skills_from_text
from skills.skill_catalog import ROLES_SKILLS

def analyze_skill_gap(resume_text, target_role):

    resume_skills = extract_skills_from_text(resume_text)

    role_key = target_role.lower()

    roles_map = {role.lower(): skills for role, skills in ROLES_SKILLS.items()}

    required_skills = roles_map.get(role_key, [])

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