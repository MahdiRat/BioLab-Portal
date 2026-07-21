from django.contrib import admin

from .models import AnalysisProject, Dataset

admin.site.register(AnalysisProject)
admin.site.register(Dataset)
