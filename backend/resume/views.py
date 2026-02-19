from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Resume
from .serializers import ResumeSerializer

from pypdf import PdfReader

class ResumeUploadView(APIView):

    permission_classes = [IsAuthenticated]

    def post (self,request):

        file = request.FILES.get("file")

        if not file:
            return Response(
                {"error":"No file provided."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if not file.name.lower().endswith(".pdf"):
            return Response(
                {"error":"Only pdf files are allowed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            reader = PdfReader(file)
            full_text = ""

            for page in reader.pages:
                text = page.extract_text()
                if text:
                    full_text += text + "\n"

        except Exception:
            return Response(
                {"error": "Unable to read PDF"},
                status=status.HTTP_400_BAD_REQUEST
            )

        existing_resume = Resume.objects.filter(user=request.user).first()

        if existing_resume and existing_resume.file:
            existing_resume.file.delete(save=False)

        resume, created = Resume.objects.update_or_create(
            user=request.user,
            defaults={
                "file": file,
                "parsed_text": full_text
            }
        )

        serializer = ResumeSerializer(resume)

        return Response(
            {
                "message": "Resume uploaded successfully",
                "resume": serializer.data 
            },
            status=status.HTTP_200_OK
        )

class ResumeStatusView(APIView):
    """
    Returns whether the logged-in user has a resume or not.
    """
    permission_classes = [IsAuthenticated]

    def get(self, request):
        
        has_resume = Resume.objects.filter(user=request.user).exists()

        return Response(
            {"has_resume": has_resume}
        )