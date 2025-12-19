from django.shortcuts import render ,get_object_or_404
from .models import Job

# Create your views here.
def Home(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/home.html', {'jobs': jobs})

def job_details(request, jobs_id):
    job_details = get_object_or_404(Job, id=jobs_id)
    return render(request, "jobs/details.html", {'job_details': job_details})
