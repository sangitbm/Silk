
from django.db import models


class SiteSettings(models.Model):
    company_name = models.CharField(
        max_length=200,
        default="Silk Power Limited"
    )

    logo = models.ImageField(
        upload_to="site/",
        blank=True,
        null=True
    )

    updated_at = models.DateTimeField(auto_now=True)

    registered_office = models.CharField(
        max_length=255,
        default="Madhyapur Thimi Municipality, Ward No. 3, Bhaktapur, Nepal"
    )

    project_site = models.CharField(
        max_length=255,
        default="Khumbu-Pasang Lhamu Rural Municipality, Solukhumbu District, Nepal"
    )

    contact_number = models.CharField(
        max_length=100,
        default="+977-1-6638120 / 6638121",
        blank=True
    )

    contact_email = models.EmailField(
        max_length=100,
        default="info@silkpower.com.np",
        blank=True
    )

    # --- Footer & Social Media ---
    footer_tagline = models.CharField(
        max_length=200,
        default="Clean Energy\nFor a Brighter Nepal",
        blank=True,
        help_text="Tagline shown beside the company logo in the footer."
    )

    copyright_text = models.CharField(
        max_length=255,
        default="© 2025 Silk Power Limited. All rights reserved.",
        blank=True,
        help_text="Copyright notice at the bottom right of the footer."
    )

    linkedin_url = models.URLField(
        max_length=300,
        blank=True,
        default="",
        help_text="Company LinkedIn page URL."
    )

    facebook_url = models.URLField(
        max_length=300,
        blank=True,
        default="",
        help_text="Company Facebook page URL."
    )

    youtube_url = models.URLField(
        max_length=300,
        blank=True,
        default="",
        help_text="Company YouTube channel URL."
    )

    x_twitter_url = models.URLField(
        max_length=300,
        blank=True,
        default="",
        help_text="Company X (Twitter) profile URL."
    )

    # --- Top Navigation Bar ---
    show_navbar_cta = models.BooleanField(
        default=True,
        help_text="Show the right-side CTA button in the top navigation bar."
    )

    navbar_cta_text = models.CharField(
        max_length=80,
        default="Contact Us",
        blank=True,
        help_text="Text displayed on the top-right Navbar button (e.g. Contact Us)."
    )

    navbar_cta_url = models.CharField(
        max_length=255,
        default="/contact",
        blank=True,
        help_text="Page path or external URL for the Navbar button (e.g. /contact)."
    )

    show_navbar_search = models.BooleanField(
        default=True,
        help_text="Show the search icon button beside the Navbar CTA button."
    )

    class Meta:
        db_table = "core_sitesettings"
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.company_name


class HeroSlide(models.Model):
    PAGE_CHOICES = [
        ("home", "Home Page"),
        ("about", "About Us"),
        ("business", "Our Business"),
        ("projects", "Our Projects"),
        ("sustainability", "Sustainability"),
        ("investor", "Investor Relations"),
        ("notices", "Notices"),
        ("media", "Media & Press"),
        ("contact", "Contact Us"),
    ]

    page = models.CharField(
        max_length=50,
        choices=PAGE_CHOICES,
        default="home",
        db_index=True,
        help_text="The page where this hero slide appears.",
    )
    title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional title or caption for this slide.",
    )
    subtitle = models.CharField(
        max_length=500,
        blank=True,
        help_text="Optional subtitle or subtext.",
    )
    image = models.ImageField(
        upload_to="hero_slides/",
        blank=True,
        null=True,
        help_text="Upload high-resolution landscape photo for banner.",
    )
    image_url = models.URLField(
        max_length=500,
        blank=True,
        help_text="Alternative external image URL (e.g. Unsplash).",
    )
    order = models.PositiveIntegerField(
        default=0,
        help_text="Display order (lower numbers appear first).",
    )
    is_active = models.BooleanField(
        default=True,
        help_text="Uncheck to hide this slide from the live website.",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "id"]
        verbose_name = "Hero Slide"
        verbose_name_plural = "Hero Slides"

    @property
    def display_image(self):
        if self.image:
            return self.image.url
        return self.image_url or ""

    def __str__(self):
        return f"{self.get_page_display()} - Slide #{self.order or self.id} ({self.title or 'Photo'})"


class PageHeroHeader(models.Model):
    PAGE_CHOICES = HeroSlide.PAGE_CHOICES

    page = models.CharField(
        max_length=50,
        choices=PAGE_CHOICES,
        unique=True,
        help_text="Page this hero heading applies to.",
    )
    title = models.CharField(
        max_length=255,
        blank=True,
        help_text="Main hero headline (e.g. Our Business, Contact Us).",
    )
    subtitle = models.TextField(
        blank=True,
        help_text="Main hero subtitle or introductory paragraph.",
    )
    tagline_left = models.CharField(
        max_length=100,
        blank=True,
        default="Clean Energy",
        help_text="Top pill tagline left (e.g. Clean Energy, Get In Touch).",
    )
    tagline_right = models.CharField(
        max_length=100,
        blank=True,
        default="For a Brighter Nepal",
        help_text="Top pill tagline right (e.g. For a Brighter Nepal).",
    )
    side_tagline = models.CharField(
        max_length=200,
        blank=True,
        default="Clean\nEnergy\nFor a\nBrighter\nNepal",
        help_text="Vertical side badge text (newline-separated words).",
    )
    extra_note = models.CharField(
        max_length=255,
        blank=True,
        help_text="Optional auxiliary text (e.g. Stats Bar PPA label, badge text).",
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Page Hero Header"
        verbose_name_plural = "Page Hero Headers"

    def __str__(self):
        return f"{self.get_page_display()} Hero Header ({self.title or 'Default'})"

