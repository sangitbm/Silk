
import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('notices', '0006_copy_notice_categories'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='notice',
            name='category',
        ),
        migrations.RenameField(
            model_name='notice',
            old_name='category_ref',
            new_name='category',
        ),
        migrations.AlterField(
            model_name='notice',
            name='category',
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name='notices',
                to='notices.noticecategory',
            ),
        ),
    ]
