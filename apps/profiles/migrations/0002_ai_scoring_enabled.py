from __future__ import annotations

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("profiles", "0001_initial"),
    ]

    operations = [
        migrations.AddField(
            model_name="searchprofile",
            name="ai_scoring_enabled",
            field=models.BooleanField(default=False),
        )
    ]
