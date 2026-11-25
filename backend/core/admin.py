from django.contrib import admin
from django.shortcuts import redirect
from django.urls import reverse
from unfold.admin import ModelAdmin


class SingletonAdminMixin:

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


class CompactOrderMixin:
   
    def formfield_for_dbfield(self, db_field, **kwargs):
        formfield = super().formfield_for_dbfield(db_field, **kwargs)
        if db_field and db_field.name == "order" and formfield:
            formfield.widget.attrs.update({
                "style": "width: 58px !important; max-width: 58px !important; text-align: center; height: 30px !important; padding: 2px 4px !important; font-size: 13px; font-weight: 600;",
            })
        return formfield


class OrderedItemAdmin(CompactOrderMixin, ModelAdmin):
   
    list_display = ("__str__", "order", "is_active")
    list_editable = ("order", "is_active")
    ordering = ("order",)
