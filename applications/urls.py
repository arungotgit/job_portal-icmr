from django.urls import path
from . import views

urlpatterns = [
    path('apply/<int:job_id>/', views.start_application, name='start_application'),
    path('apply/<int:app_id>/step1/', views.step1, name='step1'),
    path('apply/<int:app_id>/step2/', views.step2, name='step2'),
]