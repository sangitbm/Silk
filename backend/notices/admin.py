from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin, TabularInline
from unfold.decorators import display
from core.admin import SingletonAdminMixin
from .models import Notice, NoticeAgenda, NoticeSubscriber, NoticePageSettings, NoticeCategory


@admin.register(NoticeCategory)
class NoticeCategoryAdmin(ModelAdmin):
    list_display = ("name", "notices_count")
    search_fields = ("name",)

    @display(description="Linked Notices")
    def notices_count(self, obj):
        return obj.notices.count()



class NoticeAgendaInline(TabularInline):
    model = NoticeAgenda
    extra = 1
    tab = True


@admin.register(Notice)
class NoticeAdmin(ModelAdmin):
    list_display = (
        'title',
        'category',
        'published_date',
        'status',
        'urgent',
        'has_document',
    )

    list_editable = (
        'status',
        'urgent',
    )

    list_filter = (
        'status',
        'urgent',
        'category',
        'published_date',
    )

    search_fields = (
        'title',
        'reference_number',
        'summary',
    )

    prepopulated_fields = {
        'slug': ('title',)
    }

    inlines = [NoticeAgendaInline]

    fieldsets = (
        (
            "Notice Overview",
            {
                "fields": (
                    "title",
                    "slug",
                    "category",
                    "published_date",
                    "reference_number",
                    "status",
                    "urgent",
                ),
            },
        ),
        (
            "Content & Document",
            {
                "fields": (
                    "summary",
                    "document",
                ),
            },
        ),
        (
            "Meeting & Logistics (Optional)",
            {
                "classes": ("collapse",),
                "fields": (
                    "meeting_time",
                    "venue",
                    "book_closure_note",
                ),
            },
        ),
        (
            "Signatories & Officials",
            {
                "classes": ("collapse",),
                "fields": (
                    "signatory",
                    "officer",
                ),
            },
        ),
    )

    @display(description="PDF Attachment")
    def has_document(self, obj):
        if obj.document:
            return format_html(
                '<a href="{}" target="_blank" style="display: inline-flex; align-items: center; gap: 4px; color: #7e22ce; font-weight: 500;">'
                '<span class="material-symbols-outlined" style="font-size: 16px;">picture_as_pdf</span>'
                'View PDF</a>',
                obj.document.url
            )
        return mark_safe('<span style="color: #9ca3af; font-size: 12px;">No PDF</span>')


@admin.register(NoticeSubscriber)
class NoticeSubscriberAdmin(ModelAdmin):
    list_display = (
        "email",
        "is_active",
        "subscribed_at",
    )
    list_editable = ("is_active",)
    list_filter = ("is_active",)
    search_fields = ("email",)
    readonly_fields = ("subscribed_at",)


@admin.register(NoticePageSettings)
class NoticePageSettingsAdmin(SingletonAdminMixin, ModelAdmin):
    list_display = ("alert_title", "desk_email", "desk_hotline", "updated_at")
    readonly_fields = ("updated_at",)
