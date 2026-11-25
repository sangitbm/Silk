
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('notices', '0003_noticepagesettings_alter_notice_category'),
    ]

    operations = [
        migrations.AlterField(
            model_name='notice',
            name='category',
            field=models.CharField(default='Corporate & AGM', max_length=100),
        ),
    ]
