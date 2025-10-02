from django.urls import path
from . import views

app_name = 'materials'

urlpatterns = [
    path('', views.MaterialListView.as_view(), name='list'),
    path('download/<int:pk>/', views.download_material, name='download'),
    path('course/<str:course>/', views.MaterialListView.as_view(), name='by_course'),
]