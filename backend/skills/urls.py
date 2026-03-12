from django.urls import path
from skills.views import SkillAnalysisView

urlpatterns = [
    path("analyze/", SkillAnalysisView.as_view(), name="skill-analysis"),
]