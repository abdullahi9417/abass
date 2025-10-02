from django.urls import path
from . import views

app_name = 'admin_panel'

urlpatterns = [
    path('', views.AdminDashboardView.as_view(), name='dashboard'),
    path('materials/', views.AdminMaterialsView.as_view(), name='materials'),
    path('materials/upload/', views.UploadMaterialView.as_view(), name='upload_material'),
    path('announcements/', views.AdminAnnouncementsView.as_view(), name='announcements'),
    path('announcements/create/', views.CreateAnnouncementView.as_view(), name='create_announcement'),
    path('events/', views.AdminEventsView.as_view(), name='events'),
    path('events/create/', views.CreateEventView.as_view(), name='create_event'),
]