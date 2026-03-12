from rest_framework import serializers

class SkillAnalysisSerializer(serializers.Serializer):
    target_role = serializers.CharField()