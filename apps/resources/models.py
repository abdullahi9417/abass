from django.db import models
from django.contrib.auth.models import User


class Faculty(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text="Font Awesome icon class")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name_plural = "Faculties"
    
    def __str__(self):
        return self.name


class ExternalResource(models.Model):
    RESOURCE_TYPES = [
        ('website', 'Website'),
        ('tutorial', 'Tutorial'),
        ('documentation', 'Documentation'),
        ('course', 'Online Course'),
        ('tool', 'Tool/Software'),
        ('reference', 'Reference Material'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField()
    url = models.URLField()
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='resources')
    resource_type = models.CharField(max_length=20, choices=RESOURCE_TYPES, default='website')
    is_free = models.BooleanField(default=True)
    rating = models.IntegerField(default=5, help_text="Rating from 1-5 stars")
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_featured = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-is_featured', '-rating', 'title']
    
    def __str__(self):
        return f"{self.title} - {self.faculty.name}"