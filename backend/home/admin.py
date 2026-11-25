from django.contrib import admin
from django.shortcuts import redirect
from unfold.admin import ModelAdmin

from core.admin import SingletonAdminMixin, CompactOrderMixin
from .models import SiteSettings, HeroSlide, PageHeroHeader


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


@admin.register(HeroSlide)
class HeroSlideAdmin(CompactOrderMixin, ModelAdmin):
    list_display = ("page", "title", "order", "is_active", "created_at")
    list_filter = ("page", "is_active")
    search_fields = ("title", "subtitle")
    list_editable = ("order", "is_active")


@admin.register(PageHeroHeader)
class PageHeroHeaderAdmin(ModelAdmin):
    list_display = ("page", "title", "subtitle", "updated_at")
    list_filter = ("page",)
    search_fields = ("title", "subtitle", "tagline_left", "tagline_right")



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