
from django.urls import path
from .views import (
    ContactSubmissionAPIView,
    ContactFAQListAPIView,
    OfficeLocationListAPIView,
    ContactOfficeCardListAPIView,
    ContactDirectoryAPIView,
)

urlpatterns = [
    path(
        'contact/',
        ContactSubmissionAPIView.as_view(),
        name='contact-submission'
    ),
    path(
        'contact/faqs/',
        ContactFAQListAPIView.as_view(),
        name='contact-faqs'
    ),
    path(
        'contact/locations/',
        OfficeLocationListAPIView.as_view(),
        name='contact-locations'
    ),
    path(
        'contact/offices/',
        ContactOfficeCardListAPIView.as_view(),
        name='contact-offices'
    ),
    path(
        'contact/directory/',
        ContactDirectoryAPIView.as_view(),
        name='contact-directory'
    ),
]
