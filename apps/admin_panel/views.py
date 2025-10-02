from django.shortcuts import render, redirect
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import TemplateView, ListView, CreateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.utils import timezone
from apps.materials.models import StudyMaterial
from apps.dashboard.models import Announcement, Event
from .forms import MaterialUploadForm, AnnouncementForm, EventForm


class AdminRequiredMixin(UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff or self.request.user.is_superuser
    
    def handle_no_permission(self):
        messages.error(self.request, 'You need administrator privileges to access this page.')
        return redirect('dashboard:home')


class AdminDashboardView(LoginRequiredMixin, AdminRequiredMixin, TemplateView):
    template_name = 'admin_panel/dashboard.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get statistics
        context['stats'] = {
            'total_materials': StudyMaterial.objects.count(),
            'total_announcements': Announcement.objects.count(),
            'total_events': Event.objects.count(),
            'active_events': Event.objects.filter(
                is_active=True,
                event_date__gte=timezone.now()
            ).count(),
        }
        
        # Recent activity
        context['recent_materials'] = StudyMaterial.objects.all()[:5]
        context['recent_announcements'] = Announcement.objects.all()[:5]
        context['upcoming_events'] = Event.objects.filter(
            event_date__gte=timezone.now()
        )[:5]
        
        return context


class AdminMaterialsView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = StudyMaterial
    template_name = 'admin_panel/materials.html'
    context_object_name = 'materials'
    paginate_by = 10


class UploadMaterialView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = StudyMaterial
    form_class = MaterialUploadForm
    template_name = 'admin_panel/upload_material.html'
    success_url = reverse_lazy('admin_panel:materials')
    
    def form_valid(self, form):
        form.instance.uploaded_by = self.request.user
        messages.success(self.request, 'Material uploaded successfully!')
        return super().form_valid(form)


class AdminAnnouncementsView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Announcement
    template_name = 'admin_panel/announcements.html'
    context_object_name = 'announcements'
    paginate_by = 10


class CreateAnnouncementView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Announcement
    form_class = AnnouncementForm
    template_name = 'admin_panel/create_announcement.html'
    success_url = reverse_lazy('admin_panel:announcements')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Announcement created successfully!')
        return super().form_valid(form)


class AdminEventsView(LoginRequiredMixin, AdminRequiredMixin, ListView):
    model = Event
    template_name = 'admin_panel/events.html'
    context_object_name = 'events'
    paginate_by = 10


class CreateEventView(LoginRequiredMixin, AdminRequiredMixin, CreateView):
    model = Event
    form_class = EventForm
    template_name = 'admin_panel/create_event.html'
    success_url = reverse_lazy('admin_panel:events')
    
    def form_valid(self, form):
        form.instance.created_by = self.request.user
        messages.success(self.request, 'Event created successfully!')
        return super().form_valid(form)