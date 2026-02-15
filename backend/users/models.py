from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    """
    Stores career-related metadata for a user.
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    experience_years = models.PositiveIntegerField(default=0)

    has_career_gap = models.BooleanField(default=False)

    career_gap_months = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    target_role = models.CharField(
        max_length=100,
        blank=True
    )

def __str__(self):
    return f"{self.user.username} Profile"
