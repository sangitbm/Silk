from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from unfold.admin import ModelAdmin


class SingletonAdminMixin:
    """
    Reusable mixin for singleton models (only one record allowed).
    Redirects changelist → edit/add form. Blocks Add and Delete.
    """

    def changelist_view(self, request, extra_context=None):
        app = self.model._meta.app_label
        name = self.model._meta.model_name
        obj = self.model.objects.first()
        if obj:
            return redirect(reverse(f"admin:{app}_{name}_change", args=[obj.pk]))
        return redirect(reverse(f"admin:{app}_{name}_add"))

    def has_add_permission(self, request):
        return not self.model.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


class OrderedItemAdmin(ModelAdmin):
    """
    Reusable base admin for list models with `order` and `is_active` fields.
    """
    list_display = ("__str__", "order", "is_active")
    list_editable = ("order", "is_active")
    ordering = ("order",)