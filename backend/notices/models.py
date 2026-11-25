from django.db import models
from django.utils.text import slugify


class NoticeCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Notice Categories"

    def __str__(self):
        return self.name


class Notice(models.Model):
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Archived', 'Archived'),
    ]

    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=350, unique=True, blank=True)

    category = models.ForeignKey(
        NoticeCategory,
        on_delete=models.SET_NULL,
        related_name="notices",
        blank=True,
        null=True,
    )
    published_date = models.DateField()

    reference_number = models.CharField(
        max_length=100,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Active'
    )

    urgent = models.BooleanField(default=False)

    summary = models.TextField()

    # Detail modal information
    meeting_time = models.CharField(
        max_length=255,
        blank=True
    )

    venue = models.CharField(
        max_length=500,
        blank=True
    )

    signatory = models.CharField(
        max_length=255,
        blank=True
    )

    officer = models.CharField(
        max_length=255,
        blank=True
    )

    book_closure_note = models.TextField(
        blank=True
    )

    # Actual PDF instead of hardcoded fileSize
    document = models.FileField(
        upload_to='notices/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_date']
        db_table = "news_notice"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)[:330] or "notice"
            slug = base_slug
            counter = 1
            qs = Notice.objects.exclude(pk=self.pk) if self.pk else Notice.objects.all()
            while qs.filter(slug=slug).exists():
                suffix = f"-{counter}"
                slug = f"{base_slug[:350 - len(suffix)]}{suffix}"
                counter += 1
            self.slug = slug

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class NoticeAgenda(models.Model):
    notice = models.ForeignKey(
        Notice,
        on_delete=models.CASCADE,
        related_name='agendas'
    )

    text = models.TextField()

    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']
        db_table = "news_noticeagenda"

    def __str__(self):
        return f"{self.notice.title} - {self.order}"


class NoticeSubscriber(models.Model):
    email = models.EmailField(unique=True)
    is_active = models.BooleanField(default=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-subscribed_at"]
        db_table = "core_noticesubscriber"

    def __str__(self):
        return self.email


class NoticePageSettings(models.Model):
    """Singleton configuration for Notices Alert Service, Verification Desk, and Letterhead."""

    alert_eyebrow = models.CharField(max_length=100, default="Stay Updated", blank=True)
    alert_title = models.CharField(
        max_length=200,
        default="Notice & Regulatory Alert Service",
    )
    alert_description = models.TextField(
        default=(
            "Subscribe to receive automated statutory alerts whenever new Annual General Meeting "
            "notices, audited financial disclosures, or procurement tenders are officially gazetted."
        ),
        blank=True,
    )
    alert_privacy_note = models.CharField(
        max_length=255,
        default="We respect your privacy. Unsubscribe at any time with a single click.",
        blank=True,
    )

    desk_title = models.CharField(max_length=200, default="Notice Verification Desk")
    desk_subtitle = models.CharField(
        max_length=200,
        default="Office of the Company Secretary",
        blank=True,
    )
    desk_description = models.TextField(
        default=(
            "To verify the authenticity of any tender circular or shareholder notice issued under "
            "the seal of Silk Power Limited, contact compliance directly:"
        ),
        blank=True,
    )
    desk_email = models.EmailField(max_length=150, default="compliance@silkpower.com.np", blank=True)
    desk_hotline = models.CharField(
        max_length=120,
        default="+977-1-6638120 (Ext. 104)",
        blank=True,
    )
    desk_location = models.CharField(
        max_length=200,
        default="Registered Office, Bhaktapur",
        blank=True,
    )

    letterhead_company = models.CharField(
        max_length=200,
        default="Silk Power Limited",
    )
    letterhead_address = models.CharField(
        max_length=255,
        default="Madhyapur Thimi Municipality - 3, Bhaktapur, Nepal",
        blank=True,
    )
    letterhead_registration = models.CharField(
        max_length=255,
        default="Reg. No: 284192/078/079 | PAN: 610283912",
        blank=True,
    )
    letterhead_email = models.EmailField(max_length=150, default="info@silkpower.com.np", blank=True)
    letterhead_phone = models.CharField(max_length=120, default="+977-1-6638120", blank=True)
    stamp_title = models.CharField(max_length=100, default="Silk Power Ltd.", blank=True)
    stamp_location = models.CharField(max_length=100, default="Bhaktapur, Nepal", blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Notices Page Settings"
        verbose_name_plural = "Notices Page Settings"

    def __str__(self):
        return self.alert_title
