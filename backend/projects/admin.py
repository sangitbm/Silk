from unfold.admin import ModelAdmin
from django.contrib import admin
from django.shortcuts import redirect
from .models import Project, ProjectGalleryImage


class ProjectGalleryImageInline(admin.TabularInline):
    model = ProjectGalleryImage
    extra = 1


@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/projects/?tab=details")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        return redirect(f"/dashboard/projects/?project_id={object_id}&tab=details")

    list_display = (
        'name',
        'capacity',
        'location',
        'status',
        'is_active',
        'order',
    )

    list_filter = (
        'status',
        'is_active',
    )

    search_fields = (
        'name',
        'location',
        'description',
    )

    prepopulated_fields = {
        'slug': ('name',),
    }

    inlines = [
        ProjectGalleryImageInline,
    ]


@admin.register(ProjectGalleryImage)
class ProjectGalleryImageAdmin(ModelAdmin):
    def changelist_view(self, request, extra_context=None):
        return redirect("/dashboard/projects/?tab=gallery")

    def change_view(self, request, object_id, form_url="", extra_context=None):
        obj = self.get_object(request, object_id)
        p_id = obj.project_id if obj else ""
        return redirect(f"/dashboard/projects/?project_id={p_id}&tab=gallery")

    list_display = (
        'project',
        'caption',
        'order',
    )

    list_filter = (
        'project',
    )

