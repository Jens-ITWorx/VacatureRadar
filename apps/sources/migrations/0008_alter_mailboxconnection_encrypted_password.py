from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [("sources", "0007_alter_mailboxconnection_platform")]

    operations = [
        migrations.AlterField(
            model_name="mailboxconnection",
            name="encrypted_password",
            field=models.TextField(blank=True),
        )
    ]
