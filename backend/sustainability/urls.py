from django.urls import path

from .views import (
    SustainabilityInitiativeListAPIView,
    SustainabilityGalleryListAPIView,
    SustainabilityHeroAPIView,
)


urlpatterns = [
    path(
        "hero/",
        SustainabilityHeroAPIView.as_view(),
        name="sustainability-hero",
    ),
    path(
        "initiatives/",
        SustainabilityInitiativeListAPIView.as_view(),
        name="sustainability-initiatives",
    ),
    path(
        "gallery/",
        SustainabilityGalleryListAPIView.as_view(),
        name="sustainability-gallery",
    ),
]