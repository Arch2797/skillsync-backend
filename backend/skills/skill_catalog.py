ROLES_SKILLS = {
    "Data Scientist": [
        "python", "pandas", "numpy", "scikit-learn", "statistics", "machine learning", "deep learning", "sql", "matplotlib", "data visualization", "feature engineering", "model evaluation", "jupyter", "data cleaning"
    ],

    "Data Analyst": [
        "sql", "excel", "python", "pandas", "power bi", "tableau",
        "data visualization", "statistics", "reporting", "dashboards", "business analysis"
    ],

    "Machine Learning Engineer": [
        "python", "scikit-learn", "tensorflow", "pytorch",
        "model deployment", "ml pipelines", "docker",
        "kubeflow", "feature store", "model serving"
    ],

    "Backend Developer": [
        "python", "django", "flask", "rest api",
        "postgresql", "mysql", "redis",
        "authentication", "authorization",
        "docker", "git", "mongodb", "jwt"
    ],

    "Frontend Developer": [
        "html", "css", "javascript", "react",
        "redux", "responsive design",
        "web performance", "rest api integration", "typescript"
    ],

    "Full Stack Developer": [
        "html", "css", "javascript", "react",
        "python", "django", "nodejs",
        "rest api", "postgresql",
        "docker", "git", "mongodb", "jwt"
    ],

    "DevOps Engineer": [
        "linux", "shell scripting", "docker", "kubernetes",
        "ci/cd", "jenkins", "terraform",
        "monitoring", "logging", "cloud", "aws"
    ],

    "Cloud Engineer": [
        "aws", "azure", "gcp", "linux",
        "networking", "iam", "terraform",
        "docker", "kubernetes", "monitoring"
    ],

    "Cyber Security Engineer": [
        "network security", "vulnerability assessment",
        "penetration testing", "siem",
        "incident response", "cryptography",
        "firewalls", "ids", "ips"
    ],

    "QA / Test Engineer": [
        "manual testing", "test cases",
        "selenium", "api testing",
        "automation testing", "python",
        "bug tracking", "regression testing", "pytest"
    ]
}

SKILL_NORMALIZATION = {
    "js": "javascript",
    "node.js": "nodejs",
    "node": "nodejs",
    "reactjs": "react",
    "postgres": "postgresql",
    "postgre": "postgresql",
    "rest": "rest api",
    "restful api": "rest api",
    "ml": "machine learning",
    "dl": "deep learning",
    "tf": "tensorflow",
    "powerbi": "power bi",
    "ci cd": "ci/cd",
    "cicd": "ci/cd",
    "py": "python",
    "mongo": "mongodb",
    "k8s": "kubernetes",
    "ts": "typescript",
    "jwt token": "jwt",
    "json web token": "jwt"
}

def get_supported_roles():
    return list(ROLES_SKILLS.keys())

def get_skills_for_role(role_name: str):
    return ROLES_SKILLS.get(role_name)

def normalize_skill(skill: str):
    skill = skill.strip().lower()
    return SKILL_NORMALIZATION.get(skill, skill)