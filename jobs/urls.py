from django.urls import path
from .views import job_details

urlpatterns = [
    path('<int:jobs_id>/', job_details, name='job_details'),
]
