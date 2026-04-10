from skills.extractor import extract_skills_from_text
from skills.skill_catalog import ROLES_SKILLS
from skills.roadmap_generator import generate_learning_roadmap

def analyze_skill_gap(resume_text, target_role):

    resume_skills = extract_skills_from_text(resume_text)

    role_key = target_role.lower()

    roles_map = {role.lower(): skills for role, skills in ROLES_SKILLS.items()}

    required_skills = roles_map.get(role_key, [])

    matched_skills = [
        skill for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill for skill in required_skills
        if skill not in resume_skills
    ]

    if required_skills:
        match_score = int((len(matched_skills) / len(required_skills)) * 100)
    else:
        match_score = 0

    learning_roadmap = generate_learning_roadmap(missing_skills)

    return {
        "target_role": target_role,
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "learning_roadmap": learning_roadmap
    }