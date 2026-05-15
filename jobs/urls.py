from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('job-list/', views.job_list, name='job_list'),
    path('job/<int:id>/', views.job_detail, name='job_detail'),
]