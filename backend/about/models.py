from django.db import models


class AboutCompany(models.Model):
    # --- Who We Are ---
    title = models.CharField(max_length=200, default='Who We Are')

    paragraph_one = models.TextField()
    paragraph_two = models.TextField(blank=True)
    paragraph_three = models.TextField(blank=True)

    # --- Commitment Block ---
    commitment_label = models.CharField(max_length=100, default='Our Commitment')
    commitment_line_one = models.CharField(max_length=100, default='BUILDING')
    commitment_line_two = models.CharField(max_length=100, default='A SUSTAINABLE')
    commitment_line_three = models.CharField(max_length=100, default='TOMORROW')

    # --- Vision & Mission ---
    vision_title = models.CharField(max_length=200, default='Our Vision')
    vision_text = models.TextField(
        default="To become a premier renewable energy company in Nepal, driving the nation’s transition toward a clean, sustainable, and energy-independent future."
    )
    mission_title = models.CharField(max_length=200, default='Our Mission')
    mission_text = models.TextField(
        default="To harness Nepal's abundant water resources responsibly through engineering excellence, protecting biodiversity and generating enduring value for our communities and shareholders."
    )

    # --- Ownership ---
    ownership_promoter_percent = models.PositiveIntegerField(default=80)
    ownership_public_percent = models.PositiveIntegerField(default=20)
    ownership_description = models.TextField(
        default="Silk Power Limited is founded on broad-based ownership, aligning promoters, institutional partners, and public shareholders."
    )

    image = models.ImageField(upload_to='about/', blank=True, null=True)
    image_url = models.URLField(blank=True)

    # --- About Hero Section ---
    hero_background_image = models.ImageField(
        upload_to='about/hero/',
        blank=True,
        null=True,
        help_text="Background photo shown in the About Us page banner."
    )
    hero_tagline_left = models.CharField(
        max_length=100,
        default='Clean Energy',
        help_text="Small green label on the top-left of the hero (e.g. 'Clean Energy')."
    )
    hero_tagline_right = models.CharField(
        max_length=100,
        default='For a Brighter Nepal',
        help_text="Small white label next to the green tagline (e.g. 'For a Brighter Nepal')."
    )
    hero_subtitle = models.CharField(
        max_length=255,
        default="Harnessing Nepal's rivers for a cleaner, stronger and brighter tomorrow.",
        help_text="Short subtitle shown below the 'About Us' heading."
    )
    hero_project_name = models.CharField(
        max_length=100,
        default='Luja Khola',
        help_text="Project name shown in the bottom-right corner of the hero."
    )
    hero_project_label = models.CharField(
        max_length=100,
        default='Hydropower Project',
        help_text="Project label shown below the project name in the hero."
    )
    hero_project_location = models.CharField(
        max_length=100,
        default='Solukhumbu',
        help_text="Location text shown below the project label in the hero."
    )

    def __str__(self):
        return self.title

    class Meta:
        db_table = "core_aboutcompany"
        verbose_name = 'About Company'
        verbose_name_plural = 'About Company'


class FoundingPrinciple(models.Model):
    ICON_CHOICES = [
        ('shield', 'Shield / Compliance'),
        ('security', 'Security / Revenue'),
        ('community', 'Community / People'),
        ('growth', 'Growth / Long Term'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    icon = models.CharField(max_length=30, choices=ICON_CHOICES, default='shield')
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "core_foundingprinciple"
        ordering = ['order']

    def __str__(self):
        return self.title


class CompanyMilestone(models.Model):
    year = models.CharField(max_length=20)
    month = models.CharField(max_length=50, blank=True)
    date = models.CharField(max_length=50, blank=True)
    title = models.CharField(max_length=255)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']
        db_table = "core_companymilestone"

    def __str__(self):
        return f'{self.year} - {self.title}'


class BoardMember(models.Model):
    name = models.CharField(max_length=200)
    role = models.CharField(max_length=100)
    photo = models.ImageField(upload_to='about/board/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        db_table = "core_boardmember"
        ordering = ['order']

    def __str__(self):
        return f'{self.name} - {self.role}'


class LeadershipMember(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title


class GovernancePillar(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title