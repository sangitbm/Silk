
from django.db import models
import uuid


class ContactSubmission(models.Model):

    DEPARTMENT_CHOICES = [
        ('General Inquiries', 'General Inquiries'),
        ('Investor Relations', 'Investor Relations & Shares'),
        ('Media & Press', 'Media & Press Communications'),
        ('Local Community & CSR', 'Local Community & Solukhumbu CSR'),
        ('Tenders & Procurement', 'Procurement & Tenders'),
        ('Careers', 'Careers & Engineering Internships'),
    ]

    STATUS_CHOICES = [
        ('New', 'New'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]

    reference_number = models.CharField(
        max_length=30,
        unique=True,
        editable=False
    )

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)

    department = models.CharField(
        max_length=100,
        choices=DEPARTMENT_CHOICES,
        default='General Inquiries'
    )

    subject = models.CharField(max_length=255, blank=True)
    message = models.TextField()
    agreed_to_terms = models.BooleanField(default=False)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='New'
    )

    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'core_contactsubmission'
        ordering = ['-submitted_at']

    def save(self, *args, **kwargs):
        if not self.reference_number:
            self.reference_number = f"SPL-{uuid.uuid4().hex[:8].upper()}"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference_number} - {self.first_name} {self.last_name}"


class ContactFAQ(models.Model):
    question = models.CharField(max_length=300)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Contact FAQ'
        verbose_name_plural = 'Contact FAQs'

    def __str__(self):
        return self.question


class OfficeLocation(models.Model):
    location_id = models.CharField(
        max_length=50,
        unique=True,
        help_text="Key identifier matching map tabs (e.g. bhaktapur, solukhumbu)."
    )
    name = models.CharField(max_length=200)
    district = models.CharField(max_length=200)
    coords = models.CharField(max_length=100)
    elevation = models.CharField(max_length=150)
    access = models.TextField()
    visiting_notes = models.TextField()
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Office / Project Location'
        verbose_name_plural = 'Office & Project Locations'

    def __str__(self):
        return self.name


class ContactOfficeCard(models.Model):
    ICON_CHOICES = [
        ('office', 'Corporate Office (Building)'),
        ('location', 'Site Office (Map Pin)'),
        ('people', 'Liaison / Capital Markets (People)'),
        ('phone', 'Support / Hotline (Phone)'),
    ]

    office_type = models.CharField(
        max_length=150,
        help_text="Card heading, e.g. Registered Corporate Office."
    )
    badge = models.CharField(
        max_length=80,
        blank=True,
        help_text="Top-right pill label, e.g. Headquarters."
    )
    icon = models.CharField(
        max_length=30,
        choices=ICON_CHOICES,
        default='office'
    )
    address = models.TextField()
    phone = models.CharField(max_length=120, blank=True)
    email = models.EmailField(max_length=150, blank=True)
    hours = models.CharField(
        max_length=200,
        blank=True,
        help_text="Footer line, e.g. Sunday – Friday: 9:00 AM – 5:00 PM (NPT)."
    )
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Contact Office Card'
        verbose_name_plural = 'Contact Office Cards'

    def __str__(self):
        return self.office_type


class ContactPageSettings(models.Model):
    directory_title = models.CharField(
        max_length=200,
        default='Direct Department Directory'
    )
    directory_subtitle = models.CharField(
        max_length=300,
        default='Route your inquiry directly to the right desk for faster response.',
        blank=True
    )
    response_badge = models.CharField(
        max_length=150,
        default='Avg. Response: 24–48 Business Hours',
        blank=True
    )
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Contact Page Settings'
        verbose_name_plural = 'Contact Page Settings'

    def __str__(self):
        return self.directory_title


class DepartmentDirectory(models.Model):
    name = models.CharField(
        max_length=150,
        help_text="Department desk name, e.g. Investor Relations & Shares."
    )
    purpose = models.TextField(
        help_text="Short description of what inquiries this desk handles."
    )
    email = models.EmailField(max_length=150)
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'Department Directory Desk'
        verbose_name_plural = 'Direct Department Directory'

    def __str__(self):
        return self.name

