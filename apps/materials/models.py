from django.db import models
from django.contrib.auth.models import User
import os


def upload_to(instance, filename):
    # Upload files to media/uploads/course_name/
    return f'uploads/{instance.course}/{filename}'


class StudyMaterial(models.Model):
    MATERIAL_TYPES = [
        ('lecture_notes', 'Lecture Notes'),
        ('assignment', 'Assignment'),
        ('study_guide', 'Study Guide'),
        ('past_paper', 'Past Paper'),
        ('reference', 'Reference Material'),
        ('ebook', 'E-Book'),
        ('sample', 'Sample Resource'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    course = models.CharField(max_length=100)
    type = models.CharField(max_length=20, choices=MATERIAL_TYPES)
    file = models.FileField(upload_to=upload_to)
    uploaded_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False, help_text="Show as featured download")
    download_count = models.PositiveIntegerField(default=0)
    
    class Meta:
        ordering = ['-is_featured', '-created_at']
    
    def __str__(self):
        return self.title
    
    def get_file_size(self):
        try:
            return self.file.size
        except:
            return 0
    
    def get_file_extension(self):
        return os.path.splitext(self.file.name)[1].lower()
    
    def increment_download_count(self):
        self.download_count += 1
        self.save(update_fields=['download_count'])