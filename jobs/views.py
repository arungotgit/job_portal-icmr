from django.shortcuts import get_object_or_404, render

# Create your views here.
from .models import Job

def home(request):
    return render(request, 'jobs/home.html')

def job_list(request):
    jobs = Job.objects.all().order_by('-created_at')
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

def job_detail(request, id):
    job = get_object_or_404(Job, id=id)
    return render(request, 'jobs/job_detail.html', {'job': job})


