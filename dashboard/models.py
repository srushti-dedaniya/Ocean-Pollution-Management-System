from django.db import models
from django.contrib.auth.models import User

class SurveyResponse(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    question_1 = models.CharField(max_length=200)
    question_2 = models.CharField(max_length=200)
    question_3 = models.CharField(max_length=200)
    question_4 = models.CharField(max_length=200)
    question_5 = models.CharField(max_length=200)
    question_6 = models.CharField(max_length=200)
    question_7 = models.CharField(max_length=200)
    question_8 = models.CharField(max_length=200)
    question_9 = models.CharField(max_length=200)
    question_10 = models.CharField(max_length=200)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Survey - {self.submitted_at.date()}"


class Resource(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    pdf_file = models.FileField(upload_to='research_papers/', null=True, blank=True)
    external_link = models.URLField(blank=True)
    
    # --- ADD THESE TWO LINES ---
    file_name = models.CharField(max_length=255, blank=True, null=True)
    file_type = models.CharField(max_length=10, blank=True, null=True)
    # ---------------------------

    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title