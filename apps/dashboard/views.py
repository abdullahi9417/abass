from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView
from django.utils import timezone
from .models import Announcement, Event
from apps.materials.models import StudyMaterial


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/home.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get recent announcements
        context['announcements'] = Announcement.objects.filter(
            is_active=True
        )[:5]
        
        # Get upcoming events
        context['events'] = Event.objects.filter(
            is_active=True,
            event_date__gte=timezone.now()
        )[:5]
        
        # Get recent materials
        context['materials'] = StudyMaterial.objects.all()[:6]
        
        # Get statistics
        context['stats'] = {
            'announcements_count': Announcement.objects.filter(is_active=True).count(),
            'events_count': Event.objects.filter(is_active=True, event_date__gte=timezone.now()).count(),
            'materials_count': StudyMaterial.objects.count(),
            'courses_count': StudyMaterial.objects.values('course').distinct().count(),
        }
        
        return context


def about_company(request):
    """About TriVenta Tech Ltd page"""
    return render(request, 'dashboard/about.html')