from django.db import migrations


def remove_seniority_weight(apps, schema_editor):
    search_profile = apps.get_model("profiles", "SearchProfile")
    for profile in search_profile.objects.all().iterator():
        weights = dict(profile.weights or {})
        if "seniority" not in weights:
            continue
        weights.pop("seniority", None)
        profile.weights = weights
        profile.save(update_fields=["weights"])


class Migration(migrations.Migration):
    dependencies = [
        ("profiles", "0005_searchprofile_experience_years"),
    ]

    operations = [
        migrations.RunPython(remove_seniority_weight, migrations.RunPython.noop),
    ]
