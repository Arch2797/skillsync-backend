from skills.project_catalog import PROJECTS

class ProjectRecommender:

    def __init__(self):
        self.projects = PROJECTS

    def _calculate_score(self, missing_skills, project_skills):
        if not project_skills:
            return 0, []

        matched = [
            skill for skill in project_skills
            if skill in missing_skills
        ]

        score = (len(matched)/ len(project_skills)) * 100

        return round(score, 2), matched
    
    def recommend_projects(self, missing_skills, top_n=3):
        temp_results = []

        for project in self.projects:
            score, matched_skills = self._calculate_score(
                missing_skills,
                project["skills"]
            )

            if score > 0:
                temp_results.append({
                    "project": project["name"],
                    "skills_covered": matched_skills,
                    "score": score
                })

        temp_results.sort(key=lambda x:x["score"], reverse=True)

        final_results = [
            {
                "project": item["project"],
                "skills_covered": item["skills_covered"]
            }
            for item in temp_results[:top_n]
        ]

        return final_results