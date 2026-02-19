from django.urls import path
from .views import ResumeUploadView, ResumeStatusView

urlpatterns = [
    path("upload/", ResumeUploadView.as_view(), name="resume-upload"),
    path("status/", ResumeStatusView.as_view(), name="resume-status"),
]