"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.admin.views.decorators import staff_member_required
from django.conf import settings
from django.conf.urls.static import static

from core.dashboard import (
    dashboard_view,
    about_view,
    site_settings_view,
    business_view,
    projects_view,
    sustainability_view,
)

def admin_index_redirect(request, extra_context=None):
    return redirect("management-dashboard")


admin.site.index = admin_index_redirect

urlpatterns = [
    path(
        "admin/",
        admin.site.urls,
    ),
    path("accounts/", include("django.contrib.auth.urls")),

    path(
        "dashboard/",
        staff_member_required(dashboard_view),
        name="management-dashboard",
    ),
    path(
        "dashboard/site-settings/",
        staff_member_required(site_settings_view),
        name="site-settings-view",
    ),
    path(
        "dashboard/about-us/",
        staff_member_required(about_view),
        name="about-view",
    ),
    path(
        "dashboard/business/",
        staff_member_required(business_view),
        name="business-view",
    ),
    path(
        "dashboard/projects/",
        staff_member_required(projects_view),
        name="projects-view",
    ),
    path(
        "dashboard/sustainability/",
        staff_member_required(sustainability_view),
        name="sustainability-view",
    ),

    path(
        "",
        staff_member_required(lambda request: redirect("/dashboard/")),
    ),

    path("api/", include("media_app.urls")),
    path("api/about/", include("about.urls")),
    path("api/business/", include("business.urls")),
    path("api/sustainability/", include("sustainability.urls")),
    path("api/notices/", include("notices.urls")),
    path("api/", include("home.urls")),
    path("api/", include("projects.urls")),
    path("api/", include("investor.urls")),
    path("api/", include("contact.urls")),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
