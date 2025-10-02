from django.urls import path
from . import views

app_name = 'resources'

urlpatterns = [
    path('', views.resources_list, name='list'),
    path('faculty/<int:faculty_id>/', views.faculty_resources, name='faculty'),
]