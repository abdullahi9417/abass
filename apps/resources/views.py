from django.shortcuts import render
from django.db.models import Q
from .models import Faculty, ExternalResource


def resources_list(request):
    """Display all external resources organized by faculty"""
    faculties = Faculty.objects.all().prefetch_related('resources')
    
    # Get search and filter parameters
    search_query = request.GET.get('search', '')
    faculty_filter = request.GET.get('faculty', '')
    resource_type = request.GET.get('type', '')
    
    resources = ExternalResource.objects.all()
    
    # Apply search filter
    if search_query:
        resources = resources.filter(
            Q(title__icontains=search_query) | 
            Q(description__icontains=search_query) |
            Q(faculty__name__icontains=search_query)
        )
    
    # Apply faculty filter
    if faculty_filter:
        resources = resources.filter(faculty__id=faculty_filter)
    
    # Apply resource type filter
    if resource_type:
        resources = resources.filter(resource_type=resource_type)
    
    # Get featured resources
    featured_resources = ExternalResource.objects.filter(is_featured=True)[:6]
    
    context = {
        'faculties': faculties,
        'resources': resources,
        'featured_resources': featured_resources,
        'search_query': search_query,
        'faculty_filter': faculty_filter,
        'resource_type': resource_type,
        'resource_types': ExternalResource.RESOURCE_TYPES,
    }
    
    return render(request, 'resources/resources_list.html', context)


def faculty_resources(request, faculty_id):
    """Display resources for a specific faculty"""
    faculty = Faculty.objects.get(id=faculty_id)
    resources = ExternalResource.objects.filter(faculty=faculty)
    
    context = {
        'faculty': faculty,
        'resources': resources,
    }
    
    return render(request, 'resources/faculty_resources.html', context)