from django.contrib import admin
from django.utils.html import format_html
from django.utils.safestring import mark_safe
from unfold.admin import ModelAdmin, TabularInline, StackedInline
from unfold.decorators import display
from core.admin import CompactOrderMixin
from .models import (
    MediaArticle,
    ArticleParagraph,
    ArticleHighlight,
    GalleryImage,
    MediaVideo,
    MediaKitAsset,
)


class ArticleParagraphInline(StackedInline):
    model = ArticleParagraph
    extra = 1
    tab = True


class ArticleHighlightInline(TabularInline):
    model = ArticleHighlight
    extra = 1
    tab = True


@admin.register(MediaArticle)
class MediaArticleAdmin(ModelAdmin):
    list_display = (
        "image_preview",
        "title",
        "category",
        "published_date",
        "featured",
        "author",
    )

    list_editable = (
        "featured",
    )

    list_filter = (
        "featured",
        "category",
        "published_date",
    )

    search_fields = (
        "title",
        "excerpt",
        "author",
    )

    prepopulated_fields = {
        "slug": ("title",)
    }

    inlines = [
        ArticleParagraphInline,
        ArticleHighlightInline,
    ]

    fieldsets = (
        (
            "Article Meta",
            {
                "fields": (
                    "title",
                    "slug",
                    "category",
                    "author",
                    "published_date",
                    "read_time",
                    "featured",
                ),
            },
        ),
        (
            "Cover Image & Summary",
            {
                "fields": (
                    "image",
                    "image_url",
                    "excerpt",
                ),
            },
        ),
    )

    @display(description="Cover")
    def image_preview(self, obj):
        url = None
        if obj.image:
            try:
                url = obj.image.url
            except Exception:
                url = None
        if not url and obj.image_url:
            url = obj.image_url
        if url:
            return format_html(
                '<img src="{}" style="width: 52px; height: 36px; object-fit: cover; border-radius: 6px; border: 1px solid #e5e7eb;" />',
                url
            )
        return mark_safe('<span style="color: #9ca3af; font-size: 11px;">No cover</span>')


@admin.register(GalleryImage)
class GalleryImageAdmin(CompactOrderMixin, ModelAdmin):
    list_display = (
        "image_preview",
        "title",
        "category",
        "order",
    )

    list_editable = (
        "order",
    )

    list_filter = ("category",)

    search_fields = (
        "title",
        "caption",
    )

    @display(description="Photo")
    def image_preview(self, obj):
        url = None
        if obj.image:
            try:
                url = obj.image.url
            except Exception:
                url = None
        if not url and obj.image_url:
            url = obj.image_url
        if url:
            return format_html(
                '<img src="{}" style="width: 60px; height: 40px; object-fit: cover; border-radius: 6px; border: 1px solid #e5e7eb;" />',
                url
            )
        return mark_safe('<span style="color: #9ca3af; font-size: 11px;">No photo</span>')


@admin.register(MediaVideo)
class MediaVideoAdmin(CompactOrderMixin, ModelAdmin):
    list_display = (
        "video_preview",
        "title",
        "published_date",
        "duration",
        "order",
    )

    list_editable = (
        "order",
    )

    search_fields = (
        "title",
        "description",
    )

    @display(description="Thumbnail")
    def video_preview(self, obj):
        url = None
        if obj.thumbnail:
            try:
                url = obj.thumbnail.url
            except Exception:
                url = None
        if not url and obj.thumbnail_url:
            url = obj.thumbnail_url
        if url:
            return format_html(
                '<img src="{}" style="width: 60px; height: 38px; object-fit: cover; border-radius: 6px; border: 1px solid #e5e7eb;" />',
                url
            )
        return mark_safe('<span style="color: #9ca3af; font-size: 11px;">No thumb</span>')


@admin.register(MediaKitAsset)
class MediaKitAssetAdmin(CompactOrderMixin, ModelAdmin):
    list_display = (
        "title",
        "file_format",
        "file_size",
        "download_link",
        "order",
        "is_active",
    )
    list_editable = ("order", "is_active")
    search_fields = ("title", "description")

    @display(description="Downloadable")
    def download_link(self, obj):
        url = None
        if obj.file:
            try:
                url = obj.file.url
            except Exception:
                url = None
        if not url and obj.file_url:
            url = obj.file_url
        if url:
            return format_html(
                '<a href="{}" target="_blank" style="display: inline-flex; align-items: center; gap: 4px; color: #7e22ce; font-weight: 500;">'
                '<span class="material-symbols-outlined" style="font-size: 16px;">download</span>'
                'Download</a>',
                url
            )
        return mark_safe('<span style="color: #9ca3af; font-size: 11px;">No file</span>')
