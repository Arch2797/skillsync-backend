from skills.extractor import extract_skills_from_text
from skills.skill_catalog import ROLES_SKILLS

class RoleRecommender:

    CORE_SKILL_COUNT = 5
    CORE_WEIGHT = 2
    SECONDARY_WEIGHT = 1

    def __init__(self):
        self.roles_map = ROLES_SKILLS

    def _split_skills(self, skills_list):
        core = skills_list[:self.CORE_SKILL_COUNT]
        secondary = skills_list[self.CORE_SKILL_COUNT:]
        return core, secondary

    def _calculate_score(self, user_skills, role_skills):
        core_skills, secondary_skills = self._split_skills(role_skills)

        matched_weight = 0
        total_weight = 0

        for skill in core_skills:
            total_weight += self.CORE_WEIGHT
            if skill in user_skills:
                matched_weight += self.CORE_WEIGHT

        for skill in secondary_skills:
            total_weight += self.SECONDARY_WEIGHT
            if skill in user_skills:
                matched_weight += self.SECONDARY_WEIGHT

        if total_weight == 0:
            return 0

        score = (matched_weight/total_weight) * 100
        return round(score, 2)

    def recommend_roles(self, resume_text, top_n=3):
        user_skills = extract_skills_from_text(resume_text)

        results = []

        for role, role_skills in self.roles_map.items():
            score = self._calculate_score(user_skills, role_skills)

            results.append({
                "role": role,
                "match_score": score
            })

        results.sort(key=lambda x:x["match_score"], reverse=True)

        return results[:top_n]