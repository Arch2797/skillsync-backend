from skills.extractor import extract_skills_from_text
from skills.skill_catalog import ROLES_SKILLS
from skills.roadmap_generator import generate_learning_roadmap

def calculate_weighted_score(resume_skills, role_skills):

    CORE_SKILL_COUNT = 5
    CORE_WEIGHT = 2
    SECONDARY_WEIGHT = 1

    core_skills = role_skills[:CORE_SKILL_COUNT]
    secondary_skills = role_skills[CORE_SKILL_COUNT:]

    matched_weight = 0
    total_weight = 0

    for skill in core_skills:
        total_weight += CORE_WEIGHT
        if skill in resume_skills:
            matched_weight += CORE_WEIGHT

    for skill in secondary_skills:
        total_weight += SECONDARY_WEIGHT
        if skill in resume_skills:
            matched_weight += SECONDARY_WEIGHT

    if total_weight == 0:
        return 0

    return round((matched_weight / total_weight) * 100, 2)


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

    match_score = calculate_weighted_score(resume_skills, required_skills)

    learning_roadmap = generate_learning_roadmap(missing_skills)

    return {
        "target_role": target_role,
        "match_score": match_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "learning_roadmap": learning_roadmap
    }