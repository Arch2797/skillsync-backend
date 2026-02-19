from django.db import models
from django.contrib.auth.models import User

class Resume(models.Model):
    """
    Stores exactly one resume per user.
    """

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="resume" 
    )

    file = models.FileField(upload_to="resumes/")

    parsed_text = models.TextField(blank=True)

    uploaded_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.email
    
