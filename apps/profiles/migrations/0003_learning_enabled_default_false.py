from __future__ import annotations

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("profiles", "0002_ai_scoring_enabled"),
    ]

    operations = [
        migrations.AlterField(
            model_name="searchprofile",
            name="learning_enabled",
            field=models.BooleanField(default=False),
        ),
    ]
