from django.shortcuts import render, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView
from django.http import HttpResponse, Http404
from django.db.models import Q
from .models import StudyMaterial
import os


class MaterialListView(LoginRequiredMixin, ListView):
    model = StudyMaterial
    template_name = 'materials/list.html'
    context_object_name = 'materials'
    paginate_by = 12
    
    def get_queryset(self):
        queryset = StudyMaterial.objects.filter(is_active=True)
        
        # Filter by course if specified in URL
        course = self.kwargs.get('course')
        if course:
            queryset = queryset.filter(course__iexact=course)
        
        # Search functionality
        search = self.request.GET.get('search')
        if search:
            queryset = queryset.filter(
                Q(title__icontains=search) |
                Q(description__icontains=search) |
                Q(course__icontains=search)
            )
        
        # Filter by type
        material_type = self.request.GET.get('type')
        if material_type:
            queryset = queryset.filter(type=material_type)
        
        # Filter by course
        course_filter = self.request.GET.get('course')
        if course_filter:
            queryset = queryset.filter(course__iexact=course_filter)
        
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get all courses for filter dropdown
        context['courses'] = StudyMaterial.objects.filter(
            is_active=True
        ).values_list('course', flat=True).distinct().order_by('course')
        
        # Get material types
        context['material_types'] = StudyMaterial.MATERIAL_TYPES
        
        # Get featured materials
        context['featured_materials'] = StudyMaterial.objects.filter(
            is_active=True, is_featured=True
        )[:4]
        
        # Pass current filters
        context['current_search'] = self.request.GET.get('search', '')
        context['current_type'] = self.request.GET.get('type', '')
        context['current_course'] = self.request.GET.get('course', '')
        
        return context


@login_required
def download_material(request, pk):
    material = get_object_or_404(StudyMaterial, pk=pk, is_active=True)
    
    try:
        # Increment download count
        material.increment_download_count()
        
        # Get file path
        file_path = material.file.path
        
        if os.path.exists(file_path):
            with open(file_path, 'rb') as f:
                response = HttpResponse(
                    f.read(),
                    content_type='application/octet-stream'
                )
                # Get filename from the file field
                filename = os.path.basename(material.file.name)
                response['Content-Disposition'] = f'attachment; filename="{filename}"'
                return response
        else:
            raise Http404("File not found")
            
    except Exception as e:
        raise Http404("Error downloading file")