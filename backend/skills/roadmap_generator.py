SKILL_PRIORITY = {
    "django": 1,
    "flask": 1,
    "rest api": 1,

    "postgresql": 2,
    "mysql": 2,
    "mongodb": 2,

    "docker": 3,

    "redis": 4,
    "jwt": 4,
    "authentication": 4,
    "authorization": 4
}

SKILL_REASON = {
    "django": "Backend framework used to build scalable APIs",
    "flask": "Lightweight Python framework for backend services",
    "postgresql": "Production-ready relational database",
    "mysql": "Widely used relational database system",
    "mongodb": "NoSQL database for flexible data models",
    "docker": "Containerization tool used for deployment",
    "redis": "In-memory caching system to improve performance",
    "jwt": "Secure authentication mechanism for APIs",
    "authentication": "Verify user identity in applications",
    "authorization": "Control user access permissions"
}

def generate_learning_roadmap(missing_skills):

    sorted_skills = sorted( 
        missing_skills,
        key=lambda skill: SKILL_PRIORITY.get(skill, 99)
    )

    roadmap = []

    for skill in sorted_skills:

        roadmap.append({
            "skill": skill,
            "reason": SKILL_REASON.get(skill, "Recommended skill for this role")
        })

    return roadmap