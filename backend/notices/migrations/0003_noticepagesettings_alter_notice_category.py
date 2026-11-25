
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('notices', '0002_noticesubscriber'),
    ]

    operations = [
        migrations.CreateModel(
            name='NoticePageSettings',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('alert_eyebrow', models.CharField(blank=True, default='Stay Updated', max_length=100)),
                ('alert_title', models.CharField(default='Notice & Regulatory Alert Service', max_length=200)),
                ('alert_description', models.TextField(blank=True, default='Subscribe to receive automated statutory alerts whenever new Annual General Meeting notices, audited financial disclosures, or procurement tenders are officially gazetted.')),
                ('alert_privacy_note', models.CharField(blank=True, default='We respect your privacy. Unsubscribe at any time with a single click.', max_length=255)),
                ('desk_title', models.CharField(default='Notice Verification Desk', max_length=200)),
                ('desk_subtitle', models.CharField(blank=True, default='Office of the Company Secretary', max_length=200)),
                ('desk_description', models.TextField(blank=True, default='To verify the authenticity of any tender circular or shareholder notice issued under the seal of Silk Power Limited, contact compliance directly:')),
                ('desk_email', models.EmailField(blank=True, default='compliance@silkpower.com.np', max_length=150)),
                ('desk_hotline', models.CharField(blank=True, default='+977-1-6638120 (Ext. 104)', max_length=120)),
                ('desk_location', models.CharField(blank=True, default='Registered Office, Bhaktapur', max_length=200)),
                ('letterhead_company', models.CharField(default='Silk Power Limited', max_length=200)),
                ('letterhead_address', models.CharField(blank=True, default='Madhyapur Thimi Municipality - 3, Bhaktapur, Nepal', max_length=255)),
                ('letterhead_registration', models.CharField(blank=True, default='Reg. No: 284192/078/079 | PAN: 610283912', max_length=255)),
                ('letterhead_email', models.EmailField(blank=True, default='info@silkpower.com.np', max_length=150)),
                ('letterhead_phone', models.CharField(blank=True, default='+977-1-6638120', max_length=120)),
                ('stamp_title', models.CharField(blank=True, default='Silk Power Ltd.', max_length=100)),
                ('stamp_location', models.CharField(blank=True, default='Bhaktapur, Nepal', max_length=100)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'verbose_name': 'Notices Page Settings',
                'verbose_name_plural': 'Notices Page Settings',
            },
        ),
        migrations.AlterField(
            model_name='notice',
            name='category',
            field=models.CharField(choices=[('Corporate & AGM', 'Corporate & AGM'), ('Financial Results', 'Financial Results'), ('Procurement & Tenders', 'Procurement & Tenders'), ('Public & Shareholder', 'Public & Shareholder')], default='Corporate & AGM', max_length=100),
        ),
    ]
