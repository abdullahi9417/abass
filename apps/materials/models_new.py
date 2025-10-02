from django.db import models
from django.contrib.auth.models import User
import os


def material_upload_path(instance, filename):
    return f'materials/{instance.course}/{filename}'


class StudyMaterial(models.Model):
    MATERIAL_TYPES = [
        ('lecture_notes', 'Lecture Notes'),
        ('assignment', 'Assignment'),
        ('study_guide', 'Study Guide'),
        ('past_paper', 'Past Paper'),
        ('reference', 'Reference Material'),
        ('lab_manual', 'Lab Manual'),
        ('project', 'Project'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    course = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=MATERIAL_TYPES)
    file = models.FileField(upload_to=material_upload_path)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    download_count = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title
    
    @property
    def filename(self):
        return os.path.basename(self.file.name)
    
    @property
    def file_size(self):
        try:
            return self.file.size
        except:
            return 0
    
    def increment_download_count(self):
        self.download_count += 1
        self.save(update_fields=['download_count'])