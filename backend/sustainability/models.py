from django.db import models

# Create your models here.
class SustainabilityInitiative(models.Model):
    ICON_CHOICES = [
        ("environment", "Environmental"),
        ("water", "Water"),
        ("community", "Community"),
        ("energy", "Renewable Energy"),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()

    icon = models.CharField(
        max_length=30,
        choices=ICON_CHOICES,
        default="environment"
    )

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "core_sustainabilityinitiative"
        ordering = ["order"]

    def __str__(self):
        return self.title


class SustainabilityGalleryItem(models.Model):
    title = models.CharField(max_length=200)

    subtitle = models.CharField(
        max_length=200,
        blank=True
    )

    alt_text = models.CharField(
        max_length=200,
        blank=True
    )

    image = models.ImageField(
        upload_to="sustainability/",
        blank=True,
        null=True
    )

    image_url = models.URLField(blank=True)

    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["order"]
        db_table = "core_sustainabilitygalleryitem"


    def __str__(self):
        return self.title


class SustainabilityHero(models.Model):
    title = models.CharField(
        max_length=255,
        default="Sustainability at Silk Power.",
    )
    subtitle = models.CharField(
        max_length=500,
        default="Healthy rivers. Thriving communities.\nA brighter Nepal.",
    )
    tagline = models.CharField(
        max_length=150,
        default="PEOPLE NATURE PROGRESS",
    )
    side_tagline = models.CharField(
        max_length=150,
        default="CLEAN ENERGY STRONGER NEPAL",
    )
    quote_text = models.CharField(
        max_length=500,
        default="Every project we build starts with the river it depends on.",
    )
    background_image = models.ImageField(
        upload_to="sustainability/hero/",
        blank=True,
        null=True,
    )
    background_image_url = models.URLField(
        blank=True,
        default="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop",
    )

    class Meta:
        db_table = "core_sustainabilityhero"
        verbose_name = "Sustainability Hero & Settings"
        verbose_name_plural = "Sustainability Hero & Settings"

    def __str__(self):
        return self.title
