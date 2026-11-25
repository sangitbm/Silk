from django.db import migrations


def seed_contact_data(apps, schema_editor):
    ContactOfficeCard = apps.get_model('contact', 'ContactOfficeCard')
    ContactPageSettings = apps.get_model('contact', 'ContactPageSettings')
    DepartmentDirectory = apps.get_model('contact', 'DepartmentDirectory')
    SiteSettings = apps.get_model('home', 'SiteSettings')

    site = SiteSettings.objects.first()
    reg_office = (
        site.registered_office
        if site and site.registered_office
        else 'Madhyapur Thimi Municipality, Ward No. 3, Bhaktapur, Bagmati Province, Nepal'
    )
    proj_site = (
        site.project_site
        if site and site.project_site
        else 'Luja Khola Hydropower Project Site, Khumbu-Pasang Lhamu Rural Municipality, Solukhumbu District, Koshi Province, Nepal'
    )
    contact_phone = (
        site.contact_number
        if site and site.contact_number
        else '+977-1-6638120 / 6638121'
    )
    contact_email = (
        site.contact_email
        if site and site.contact_email
        else 'info@silkpower.com.np'
    )

    if ContactOfficeCard.objects.count() == 0:
        ContactOfficeCard.objects.bulk_create([
            ContactOfficeCard(
                office_type='Registered Corporate Office',
                badge='Headquarters',
                icon='office',
                address=reg_office,
                phone=contact_phone,
                email=contact_email,
                hours='Sunday – Friday: 9:00 AM – 5:00 PM (NPT)',
                order=1,
                is_active=True,
            ),
            ContactOfficeCard(
                office_type='Project Site Office',
                badge='Field Operations',
                icon='location',
                address=proj_site,
                phone='+977-38-540112 / +977-98510XXXXX',
                email='site.luja@silkpower.com.np',
                hours='24/7 On-Site Engineering & Emergency Operations',
                order=2,
                is_active=True,
            ),
            ContactOfficeCard(
                office_type='Shareholder & Liaison Desk',
                badge='Capital Markets',
                icon='people',
                address='Trade & Financial District, New Baneshwor, Kathmandu, Nepal',
                phone='+977-1-4782290',
                email='investor@silkpower.com.np',
                hours='Sunday – Friday: 10:00 AM – 4:00 PM (NPT)',
                order=3,
                is_active=True,
            ),
        ])

    ContactPageSettings.objects.get_or_create(
        pk=1,
        defaults={
            'directory_title': 'Direct Department Directory',
            'directory_subtitle': 'Route your inquiry directly to the right desk for faster response.',
            'response_badge': 'Avg. Response: 24–48 Business Hours',
        },
    )

    if DepartmentDirectory.objects.count() == 0:
        DepartmentDirectory.objects.bulk_create([
            DepartmentDirectory(
                name='Investor Relations & Shares',
                email='investor@silkpower.com.np',
                purpose='Shareholder inquiries, financial queries, corporate governance and AGM matters',
                order=1,
                is_active=True,
            ),
            DepartmentDirectory(
                name='Media & Communications',
                email='media@silkpower.com.np',
                purpose='Press inquiries, interview requests, brand assets, and public relations',
                order=2,
                is_active=True,
            ),
            DepartmentDirectory(
                name='Procurement & Tenders',
                email='procurement@silkpower.com.np',
                purpose='Vendor registration, RFP submissions, and electro-mechanical tenders',
                order=3,
                is_active=True,
            ),
            DepartmentDirectory(
                name='Community & ESG Desk',
                email='community@silkpower.com.np',
                purpose='Local community feedback, stakeholder engagement, and environmental compliance',
                order=4,
                is_active=True,
            ),
            DepartmentDirectory(
                name='Careers & Human Resources',
                email='careers@silkpower.com.np',
                purpose='Job applications, engineering internships, and talent acquisition',
                order=5,
                is_active=True,
            ),
            DepartmentDirectory(
                name='General Information',
                email='info@silkpower.com.np',
                purpose='General correspondence, partnerships, and visitor appointments',
                order=6,
                is_active=True,
            ),
        ])


def noop_reverse(apps, schema_editor):
    pass


class Migration(migrations.Migration):

    dependencies = [
        ('contact', '0003_contactofficecard_contactpagesettings_and_more'),
        ('home', '0002_sitesettings_contact_email_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_contact_data, reverse_code=noop_reverse),
    ]
