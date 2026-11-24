from unfold.admin import ModelAdmin
from django.contrib import admin
from django.shortcuts import redirect
from .models import (
    SustainabilityInitiative,
    SustainabilityGalleryItem,
    SustainabilityHero,
)


@admin.register(SustainabilityHero)
class SustainabilityHeroAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/sustainability/?tab=hero")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/sustainability/?tab=hero")


@admin.register(SustainabilityInitiative)
class SustainabilityInitiativeAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/sustainability/?tab=initiatives")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/sustainability/?tab=initiatives")

    list_display = (
        "title",
        "icon",
        "order",
        "is_active",
    )

    list_editable = (
        "order",
        "is_active",
    )

    ordering = ("order",)


@admin.register(SustainabilityGalleryItem)
class SustainabilityGalleryItemAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/sustainability/?tab=gallery")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/sustainability/?tab=gallery")

    list_display = (
        "title",
        "subtitle",
        "order",
        "is_active",
    )

    list_editable = (
        "order",
        "is_active",
    )

    ordering = ("order",)
