from django.contrib import admin
from .models import Project, ProjectDoc, ProjectProgress

admin.site.register(Project)
admin.site.register(ProjectDoc)
admin.site.register(ProjectProgress)