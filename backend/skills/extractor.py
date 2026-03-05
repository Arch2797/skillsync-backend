from .skill_catalog import ROLES_SKILLS, SKILL_NORMALIZATION, normalize_skill

def _match_key(text: str) -> str:
    return text.lower().replace(".","").replace("-","").replace(" ","")

def build_skill_match_map():
    match_map = {}

    for skills in ROLES_SKILLS.values():
        for skill in skills:
            canonical = normalize_skill(skill)
            match_map[skill] = canonical

    for alias, canonical in SKILL_NORMALIZATION.items():
        match_map[alias] = canonical

    return match_map

def extract_skills_from_text(resume_text: str):
    if not resume_text:
        return []

    text_key = _match_key(resume_text) 

    found_skills = set()

    skill_map = build_skill_match_map()

    for raw_skill, canonical_skill in skill_map.items():
        raw_key = _match_key(raw_skill)

        if raw_key in text_key:
            found_skills.add(canonical_skill)

    return sorted(found_skills)
