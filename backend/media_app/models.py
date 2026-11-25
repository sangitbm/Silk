
from django.db import models
from django.utils.text import slugify


class MediaArticle(models.Model):
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=350, unique=True, blank=True)
    category = models.CharField(max_length=100)
    published_date = models.DateField()
    read_time = models.CharField(max_length=50, blank=True)
    featured = models.BooleanField(default=False)
    image = models.ImageField(
        upload_to="media/articles/",
        blank=True,
        null=True
    )
    image_url = models.URLField(blank=True)
    excerpt = models.TextField()
    author = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "news_mediaarticle"
        ordering = ["-published_date"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ArticleParagraph(models.Model):
    article = models.ForeignKey(
        MediaArticle,
        on_delete=models.CASCADE,
        related_name="content"
    )
    text = models.TextField()
    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "news_articleparagraph"
        ordering = ["order"]

    def __str__(self):
        return f"{self.article.title} - paragraph {self.order}"


class ArticleHighlight(models.Model):
    article = models.ForeignKey(
        MediaArticle,
        on_delete=models.CASCADE,
        related_name="highlights"
    )
    text = models.CharField(max_length=500)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "news_articlehighlight"
        ordering = ["order"]

    def __str__(self):
        return self.text


class GalleryImage(models.Model):
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=100, blank=True)
    image = models.ImageField(
        upload_to="media/gallery/",
        blank=True,
        null=True
    )
    image_url = models.URLField(blank=True)
    caption = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "news_galleryimage"
        ordering = ["order"]

    def __str__(self):
        return self.title


class MediaVideo(models.Model):
    title = models.CharField(max_length=255)
    duration = models.CharField(max_length=20, blank=True)
    published_date = models.DateField(blank=True, null=True)
    thumbnail = models.ImageField(
        upload_to="media/videos/",
        blank=True,
        null=True
    )
    thumbnail_url = models.URLField(blank=True)
    video_url = models.URLField(blank=True)
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        db_table = "news_mediavideo"
        ordering = ["order"]

    def __str__(self):
        return self.title


class MediaKitAsset(models.Model):
    title = models.CharField(max_length=255)
    file_format = models.CharField(max_length=50, default="PDF Document")
    file_size = models.CharField(max_length=50, blank=True, help_text="e.g. 2.5 MB")
    description = models.TextField()
    file = models.FileField(upload_to="media/kit/", blank=True, null=True)
    file_url = models.URLField(blank=True, help_text="Alternative download URL if not uploading file directly")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "news_mediakitasset"
        ordering = ["order", "id"]
        verbose_name = "Media Kit Asset"
        verbose_name_plural = "Media Kit Assets"

    def __str__(self):
        return self.title

