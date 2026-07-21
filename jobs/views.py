from rest_framework import viewsets
from .models import (
    Employer,
    Candidate,
    JobListing,
    Resume,
    JobApplication
)
from .serializers import (
    EmployerSerializer,
    CandidateSerializer,
    JobListingSerializer,
    ResumeSerializer,
    JobApplicationSerializer
)


class EmployerViewSet(viewsets.ModelViewSet):
    queryset = Employer.objects.all()
    serializer_class = EmployerSerializer


class CandidateViewSet(viewsets.ModelViewSet):
    queryset = Candidate.objects.all()
    serializer_class = CandidateSerializer


class JobListingViewSet(viewsets.ModelViewSet):
    queryset = JobListing.objects.all()
    serializer_class = JobListingSerializer

    def get_queryset(self):
        queryset = JobListing.objects.all()

        location = self.request.query_params.get('location')
        job_type = self.request.query_params.get('job_type')
        title = self.request.query_params.get('title')

        if location:
            queryset = queryset.filter(location__icontains=location)

        if job_type:
            queryset = queryset.filter(job_type__icontains=job_type)

        if title:
            queryset = queryset.filter(title__icontains=title)

        return queryset


class ResumeViewSet(viewsets.ModelViewSet):
    queryset = Resume.objects.all()
    serializer_class = ResumeSerializer

class JobApplicationViewSet(viewsets.ModelViewSet):
    queryset = JobApplication.objects.all()
    serializer_class = JobApplicationSerializer

    def perform_create(self, serializer):
        application = serializer.save()

        print(
            f"Notification: New application received for "
            f"'{application.job.title}' "
            f"from {application.candidate.full_name}"
        )