from django.urls import path

from .views import (
    NoticeListAPIView,
    NoticeDetailAPIView,
    NoticePageSettingsAPIView,
    NoticeSubscribeAPIView,
    NoticeCategoryListAPIView,
)


urlpatterns = [
    path(
        "",
        NoticeListAPIView.as_view(),
        name="notice-list",
    ),
    path(
        "categories/",
        NoticeCategoryListAPIView.as_view(),
        name="notice-categories",
    ),
    path(
        "settings/",
        NoticePageSettingsAPIView.as_view(),
        name="notice-settings",
    ),
    path(
        "subscribe/",
        NoticeSubscribeAPIView.as_view(),
        name="notice-subscribe",
    ),
    path(
        "<slug:slug>/",
        NoticeDetailAPIView.as_view(),
        name="notice-detail",
    ),
]
