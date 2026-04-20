from django.urls import path
from skills.views import SkillAnalysisView, RoleRecommenderView

urlpatterns = [
    path("analyze/", SkillAnalysisView.as_view(), name="skill-analysis"),
    path("recommend-role/", RoleRecommenderView.as_view(), name="recommend-role"),
]