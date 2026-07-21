from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EmployerViewSet,
    CandidateViewSet,
    JobListingViewSet,
    ResumeViewSet,
    JobApplicationViewSet,
)

router = DefaultRouter()
router.register(r'employers', EmployerViewSet)
router.register(r'candidates', CandidateViewSet)
router.register(r'jobs', JobListingViewSet)
router.register(r'resumes', ResumeViewSet)
router.register(r'applications', JobApplicationViewSet)

urlpatterns = [
    path('', include(router.urls)),
]