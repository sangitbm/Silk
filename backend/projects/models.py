from django.db import models
from django.utils.text import slugify


class Project(models.Model):
    STATUS_CHOICES = [
        ('Planning', 'Planning'),
        ('Under Construction', 'Under Construction'),
        ('Operational', 'Operational'),
        ('Completed', 'Completed'),
    ]

    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True)

    status = models.CharField(
        max_length=50,
        choices=STATUS_CHOICES,
        default='Under Construction'
    )

    description = models.TextField()

    location = models.CharField(max_length=255, blank=True)
    capacity = models.CharField(max_length=100, blank=True)

    featured_image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True
    )

    featured_image_url = models.URLField(blank=True)

    image_caption = models.CharField(
        max_length=255,
        blank=True
    )

    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class ProjectSpecification(models.Model):
    COLUMN_CHOICES = [
        ('left', 'Left Column'),
        ('right', 'Right Column'),
    ]

    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='specifications'
    )

    parameter = models.CharField(max_length=255)
    details = models.CharField(max_length=500)

    column = models.CharField(
        max_length=10,
        choices=COLUMN_CHOICES,
        default='left'
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['column', 'order']

    def __str__(self):
        return f'{self.project.name} - {self.parameter}'


class ProjectGalleryImage(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name='gallery'
    )

    image = models.ImageField(
        upload_to='projects/gallery/',
        blank=True,
        null=True
    )

    image_url = models.URLField(blank=True)

    caption = models.CharField(
        max_length=255,
        blank=True
    )

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f'{self.project.name} - Gallery {self.order}'


class ProjectHero(models.Model):
    title = models.CharField(max_length=255, default="Our Projects")
    subtitle = models.CharField(
        max_length=500,
        default="Developing sustainable hydropower\nfor a stronger Nepal.",
    )
    background_image = models.ImageField(
        upload_to="projects/hero/",
        blank=True,
        null=True,
    )
    background_image_url = models.URLField(
        blank=True,
        default="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?q=80&w=2070&auto=format&fit=crop",
    )
    tagline = models.CharField(
        max_length=100,
        default="Clean Energy Brighter Nepal",
    )

    class Meta:
        db_table = "core_projecthero"
        verbose_name = "Projects Hero"
        verbose_name_plural = "Projects Hero"

    def __str__(self):
        return self.title


class ProjectFlowStep(models.Model):
    project = models.ForeignKey(
        Project,
        on_delete=models.CASCADE,
        related_name="flow_steps",
    )
    step_number = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=100)
    line_one = models.CharField(max_length=255)
    line_two = models.CharField(max_length=255, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order", "step_number"]
        db_table = "core_projectflowstep"

    def __str__(self):
        return f"{self.project.name} - Step {self.step_number}: {self.title}"
