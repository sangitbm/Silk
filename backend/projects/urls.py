from django.urls import path
from .views import (
    ProjectListAPIView,
    ProjectDetailAPIView,
    ProjectHeroAPIView,
)


urlpatterns = [
    path(
        'projects/hero/',
        ProjectHeroAPIView.as_view(),
        name='project-hero'
    ),
    path(
        'projects/',
        ProjectListAPIView.as_view(),
        name='project-list'
    ),
    path(
        'projects/<slug:slug>/',
        ProjectDetailAPIView.as_view(),
        name='project-detail'
    ),
]