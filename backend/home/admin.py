from django.contrib import admin
from django.shortcuts import redirect
from unfold.admin import ModelAdmin

from core.admin import SingletonAdminMixin
from .models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(SingletonAdminMixin, ModelAdmin):
    list_display = (
        "company_name",
        "registered_office",
        "project_site",
        "updated_at",
    )
    list_display_links = ("company_name",)
    readonly_fields = ("updated_at",)

    def changelist_view(self, request, extra_context=None):
        return redirect("site-settings-view")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("site-settings-view")

    fieldsets = (
        (
            "Company Information",
            {
                "description": "Core company identity and branding.",
                "fields": ("company_name", "logo"),
            },
        ),
        (
            "Locations",
            {
                "description": "Registered office and primary project site addresses.",
                "fields": ("registered_office", "project_site"),
            },
        ),
        (
            "Metadata",
            {
                "description": "Auto-recorded audit timestamp.",
                "fields": ("updated_at",),
            },
        ),
    )