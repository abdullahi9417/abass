from django.contrib import admin
from .models import StudyMaterial


@admin.register(StudyMaterial)
class StudyMaterialAdmin(admin.ModelAdmin):
    list_display = ['title', 'course', 'type', 'is_featured', 'download_count', 'created_at', 'is_active']
    list_filter = ['course', 'type', 'is_featured', 'is_active', 'created_at']
    search_fields = ['title', 'description', 'course']
    list_editable = ['is_featured', 'is_active']
    readonly_fields = ['download_count', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'course', 'type', 'file')
        }),
        ('Settings', {
            'fields': ('is_featured', 'is_active')
        }),
        ('Metadata', {
            'fields': ('uploaded_by', 'download_count', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def save_model(self, request, obj, form, change):
        if not change:  # If creating new object
            obj.uploaded_by = request.user
        super().save_model(request, obj, form, change)