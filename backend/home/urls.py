from django.urls import path
from .views import SiteSettingsAPIView, HeroSlideListAPIView, PageHeroHeaderAPIView

urlpatterns = [
    path(
        'site-settings/',
        SiteSettingsAPIView.as_view(),
        name='site-settings'
    ),
    path(
        'hero-slides/',
        HeroSlideListAPIView.as_view(),
        name='hero-slides'
    ),
    path(
        'hero-header/',
        PageHeroHeaderAPIView.as_view(),
        name='hero-header'
    ),
]
