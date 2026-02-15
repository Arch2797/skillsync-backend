from django.contrib.auth.models import User
from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from .models import Profile

class SignupSerializer(serializers.ModelSerializer):
    """
    Handles user registration.
    Password is write-only.
    """
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'password')

    def validate_email(self,value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("User with this email already exists.")
        return value

    def create(self, validated_data):
        email = validated_data['email']
        user = User.objects.create_user(
            username=email,
            email=email,
            password=validated_data['password']
        )

        Profile.objects.create(user=user)
        return user

class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    """
    Custom JWT serializer to allow login using email instead of username.
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields.pop("username")
        self.fields["email"] = serializers.EmailField()

    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError("Invalid email or password.")

        user = authenticate(
            username=user.username,
            password=password
        )

        if not user:
            raise serializers.ValidationError("Invalid email or password.")

        data = super().validate({
            "username": user.username,
            "password": password
        })

        return data

class ProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for reading and updating user profile.
    """

    class Meta:
        model = Profile
        fields = (
            'experience_years',
            'has_career_gap',
            'career_gap_months',
            'target_role',
        )

