from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from resume.models import Resume
from skills.serializers import SkillAnalysisSerializer
from skills.skill_analyzer import analyze_skill_gap
from skills.role_recommender import RoleRecommender
from skills.project_recommender import ProjectRecommender

class SkillAnalysisView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):
        
        serializer = SkillAnalysisSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        target_role = serializer.validated_data["target_role"]

        try:
            resume = request.user.resume
        except Resume.DoesNotExist:
            return Response(
                {"detail": "Resume not uploaded."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        resume_text = resume.parsed_text
        analysis_result = analyze_skill_gap(resume_text, target_role)

        missing_skills = analysis_result["missing_skills"]

        recommender = ProjectRecommender()
        projects = recommender.recommend_projects(missing_skills)

        analysis_result["recommended_projects"] = projects

        return Response(analysis_result)

class RoleRecommenderView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            resume = request.user.resume
        except Resume.DoesNotExist:
            return Response(
                {"detail": "Resume not uploaded"},
                status=status.HTTP_400_BAD_REQUEST
            )

        recommender = RoleRecommender()

        recommendations = recommender.recommend_roles(
            resume.parsed_text
        )

        return Response({
            "recommended_roles": recommendations
        })

class ProjectRecommendationView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = SkillAnalysisSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        target_role = serializer.validated_data["target_role"]

        try:
            resume = request.user.resume
        except Resume.DoesNotExist:
            return Response(
                {"detail": "Resume not uploaded."},
                status=status.HTTP_400_BAD_REQUEST
            )

        analysis = analyze_skill_gap(resume.parsed_text, target_role)
        missing_skills = analysis["missing_skills"]

        recommender = ProjectRecommender()
        projects = recommender.recommend_projects(missing_skills)

        return Response({
            "target_role": target_role,
            "recommended_projects": projects
        })