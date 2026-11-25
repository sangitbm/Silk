from django.db import migrations, models
import django.db.models.deletion

def copy_categories(apps, schema_editor):
    Notice = apps.get_model("notices", "Notice")
    NoticeCategory = apps.get_model("notices", "NoticeCategory")
    database = schema_editor.connection.alias

    default_names = [
        "Corporate & AGM",
        "Financial Results",
        "Procurement & Tenders",
        "Public & Shareholder",
    ]

    for name in default_names:
        NoticeCategory.objects.using(database).get_or_create(name=name)

    for notice in Notice.objects.using(database).all().iterator():
        name = (notice.category or "").strip()
        if not name:
            continue

        category, _ = NoticeCategory.objects.using(database).get_or_create(name=name)
        notice.category_ref_id = category.pk
        notice.save(using=database, update_fields=["category_ref_id"])

class Migration(migrations.Migration):
    dependencies = [
        ("notices", "0005_noticecategory"),
    ]

    operations = [
        migrations.AddField(
            model_name="notice",
            name="category_ref",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="notices",
                to="notices.noticecategory",
            ),
        ),
        migrations.RunPython(copy_categories, reverse_code=migrations.RunPython.noop),
    ]