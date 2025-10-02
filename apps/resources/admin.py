from django.contrib import admin
from .models import Faculty, ExternalResource


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'icon', 'created_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at']


@admin.register(ExternalResource)
class ExternalResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'faculty', 'resource_type', 'is_free', 'rating', 'is_featured', 'created_at']
    search_fields = ['title', 'description', 'faculty__name']
    list_filter = ['faculty', 'resource_type', 'is_free', 'is_featured', 'rating', 'created_at']
    list_editable = ['is_featured', 'rating']
    readonly_fields = ['created_at']
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new object
            obj.created_by = request.user
        super().save_model(request, obj, form, change)