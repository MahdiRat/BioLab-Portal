from django.contrib.auth.models import User
from django.db import models


class AnalysisProject(models.Model):

    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="analysis_projects",
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title


class Dataset(models.Model):

    project = models.ForeignKey(
        AnalysisProject,
        on_delete=models.CASCADE,
        related_name="datasets",
    )

    name = models.CharField(
        max_length=200,
    )

    file = models.FileField(
        upload_to="datasets/",
    )

    file_type = models.CharField(
        max_length=20,
        blank=True,
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return self.name