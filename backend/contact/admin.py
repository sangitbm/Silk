
from unfold.admin import ModelAdmin
from django.contrib import admin
from core.admin import CompactOrderMixin, SingletonAdminMixin
from .models import (
    ContactSubmission,
    ContactFAQ,
    OfficeLocation,
    ContactOfficeCard,
    ContactPageSettings,
    DepartmentDirectory,
)


@admin.register(ContactSubmission)
class ContactSubmissionAdmin(ModelAdmin):

    list_display = (
        'reference_number',
        'first_name',
        'last_name',
        'email',
        'department',
        'status',
        'submitted_at',
    )

    list_filter = (
        'status',
        'department',
        'submitted_at',
    )

    search_fields = (
        'reference_number',
        'first_name',
        'last_name',
        'email',
        'subject',
        'message',
    )

    readonly_fields = (
        'reference_number',
        'submitted_at',
    )

    ordering = ('-submitted_at',)


@admin.register(ContactFAQ)
class ContactFAQAdmin(CompactOrderMixin, ModelAdmin):
    list_display = ('question', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')


@admin.register(OfficeLocation)
class OfficeLocationAdmin(CompactOrderMixin, ModelAdmin):
    list_display = ('name', 'district', 'coords', 'elevation', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'district', 'access', 'visiting_notes')


@admin.register(ContactOfficeCard)
class ContactOfficeCardAdmin(CompactOrderMixin, ModelAdmin):
    list_display = ('office_type', 'badge', 'phone', 'email', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('office_type', 'badge', 'address', 'phone', 'email')


@admin.register(ContactPageSettings)
class ContactPageSettingsAdmin(SingletonAdminMixin, ModelAdmin):
    list_display = ('directory_title', 'response_badge', 'updated_at')
    readonly_fields = ('updated_at',)


@admin.register(DepartmentDirectory)
class DepartmentDirectoryAdmin(CompactOrderMixin, ModelAdmin):
    list_display = ('name', 'email', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('name', 'email', 'purpose')

