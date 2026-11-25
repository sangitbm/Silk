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
    investor_view,
    hero_slides_view,
    contact_view,
    notices_view,
)
from core.search import init_admin_settings_search

init_admin_settings_search()


def admin_index_redirect(request, extra_context=None):
    return redirect("management-dashboard")


admin.site.index = admin_index_redirect

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("django.contrib.auth.urls")),

    path("dashboard/", staff_member_required(dashboard_view), name="management-dashboard"),
    path("dashboard/site-settings/", staff_member_required(site_settings_view), name="site-settings-view"),
    path("dashboard/about-us/", staff_member_required(about_view), name="about-view"),
    path("dashboard/business/", staff_member_required(business_view), name="business-view"),
    path("dashboard/projects/", staff_member_required(projects_view), name="projects-view"),
    path("dashboard/sustainability/", staff_member_required(sustainability_view), name="sustainability-view"),
    path("dashboard/investor/", staff_member_required(investor_view), name="investor-view"),
    path("dashboard/hero-slides/", staff_member_required(hero_slides_view), name="hero-slides-view"),
    path("dashboard/contact/", staff_member_required(contact_view), name="contact-view"),
    path("dashboard/notices/", staff_member_required(notices_view), name="notices-view"),

    path("", staff_member_required(lambda request: redirect("/dashboard/"))),

    path("api/", include("home.urls")),
    path("api/", include("media_app.urls")),
    path("api/", include("projects.urls")),
    path("api/", include("investor.urls")),
    path("api/", include("contact.urls")),
    path("api/about/", include("about.urls")),
    path("api/business/", include("business.urls")),
    path("api/sustainability/", include("sustainability.urls")),
    path("api/notices/", include("notices.urls")),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
