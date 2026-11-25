from unfold.admin import ModelAdmin
from django.contrib import admin
from django.shortcuts import redirect
from .models import InvestorStat, InvestorDocument, InvestorFAQ


@admin.register(InvestorStat)
class InvestorStatAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/investor/?tab=stats")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/investor/?tab=stats")

    list_display = (
        'label',
        'value',
        'icon',
        'order',
        'is_active',
    )


@admin.register(InvestorDocument)
class InvestorDocumentAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/investor/?tab=documents")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/investor/?tab=documents")

    list_display = (
        'title',
        'display_date',
        'published_date',
        'order',
        'is_active',
    )


@admin.register(InvestorFAQ)
class InvestorFAQAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/investor/?tab=faqs")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect("/dashboard/investor/?tab=faqs")

    list_display = (
        'question',
        'order',
        'is_active',
    )