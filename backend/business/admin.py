from django.contrib import admin
from django.shortcuts import redirect
from unfold.admin import ModelAdmin

from core.admin import OrderedItemAdmin, SingletonAdminMixin
from .models import BusinessArea, BusinessOverview, BusinessPillar


@admin.register(BusinessOverview)
class BusinessOverviewAdmin(SingletonAdminMixin, ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/business/?tab=overview")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/business/?tab=overview")

    fieldsets = (
        (
            "Main Overview",
            {
                "description": "The headline and description shown at the top of the Business section.",
                "fields": ("title", "description"),
            },
        ),
        (
            "Core Business Block",
            {
                "description": "The right-side card that highlights your core business activity.",
                "fields": (
                    "core_business_label",
                    "core_business_title",
                    "core_business_description",
                ),
            },
        ),
        (
            "Image",
            {
                "description": "Upload a photo OR paste a URL. An uploaded photo takes priority.",
                "fields": ("image", "image_url"),
            },
        ),
    )


@admin.register(BusinessPillar)
class BusinessPillarAdmin(OrderedItemAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/business/?tab=pillars")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/business/?tab=pillars")


@admin.register(BusinessArea)
class BusinessAreaAdmin(OrderedItemAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/business/?tab=areas")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/business/?tab=areas")
