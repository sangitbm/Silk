from django.contrib import admin
from django.shortcuts import redirect
from unfold.admin import ModelAdmin
from core.admin import OrderedItemAdmin, SingletonAdminMixin
from .models import (
    AboutCompany,
    BoardMember,
    CompanyMilestone,
    FoundingPrinciple,
    GovernancePillar,
    LeadershipMember,
)


@admin.register(AboutCompany)
class AboutCompanyAdmin(SingletonAdminMixin, ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("about-view")

    fieldsets = (
        (
            "About Hero",
            {
                "description": "Controls the full-width banner at the top of the About Us page.",
                "fields": (
                    "hero_background_image",
                    "hero_tagline_left",
                    "hero_tagline_right",
                    "hero_subtitle",
                    "hero_project_name",
                    "hero_project_label",
                    "hero_project_location",
                ),
            },
        ),
        (
            "Who We Are",
            {
                "description": "Main company description paragraphs.",
                "fields": (
                    "title",
                    "paragraph_one",
                    "paragraph_two",
                    "paragraph_three",
                    ("image", "image_url"),
                ),
            },
        ),
        (
            "Commitment Block",
            {
                "fields": (
                    "commitment_label",
                    ("commitment_line_one", "commitment_line_two", "commitment_line_three"),
                ),
            },
        ),
        (
            "Vision & Mission",
            {
                "fields": (
                    ("vision_title", "mission_title"),
                    "vision_text",
                    "mission_text",
                ),
            },
        ),
        (
            "Ownership",
            {
                "fields": (
                    ("ownership_promoter_percent", "ownership_public_percent"),
                    "ownership_description",
                ),
            },
        ),
    )


@admin.register(FoundingPrinciple)
class FoundingPrincipleAdmin(OrderedItemAdmin):
    list_display = ("title", "icon", "order", "is_active")
    list_filter = ("icon", "is_active")
    search_fields = ("title", "description")


@admin.register(CompanyMilestone)
class CompanyMilestoneAdmin(OrderedItemAdmin):
    list_display = ("year", "month", "title", "order", "is_active")
    list_filter = ("year", "is_active")
    search_fields = ("title", "year", "month")


@admin.register(BoardMember)
class BoardMemberAdmin(OrderedItemAdmin):
    list_display = ("name", "role", "order", "is_active")
    list_filter = ("role", "is_active")
    search_fields = ("name", "role")


@admin.register(LeadershipMember)
class LeadershipMemberAdmin(OrderedItemAdmin):
    pass


@admin.register(GovernancePillar)
class GovernancePillarAdmin(OrderedItemAdmin):
    pass