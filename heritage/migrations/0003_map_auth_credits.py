# Third migration: extra state details for the India map, photo credits,
# and links from reviews / suggestions to registered users.
# Existing data is kept: a small Python step fills in the slug of every
# state that is already in the database.

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models
from django.utils.text import slugify


def fill_state_slugs(apps, schema_editor):
    State = apps.get_model('heritage', 'State')
    for state in State.objects.filter(slug__isnull=True):
        state.slug = slugify(state.name)
        state.save(update_fields=['slug'])


class Migration(migrations.Migration):

    dependencies = [
        ('heritage', '0002_views_reviews_quiz'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AddField(
            model_name='state',
            name='slug',
            field=models.SlugField(blank=True, max_length=80, null=True, unique=True),
        ),
        migrations.AddField(
            model_name='state',
            name='state_type',
            field=models.CharField(choices=[('State', 'State'), ('UT', 'Union Territory')], default='State', max_length=10),
        ),
        migrations.AddField(
            model_name='state',
            name='code',
            field=models.CharField(blank=True, help_text='ISO 3166-2 code, e.g. RJ', max_length=5),
        ),
        migrations.AddField(
            model_name='state',
            name='location',
            field=models.CharField(blank=True, help_text='Geographical location', max_length=255),
        ),
        migrations.AddField(
            model_name='state',
            name='history',
            field=models.TextField(blank=True),
        ),
        migrations.AddField(
            model_name='state',
            name='culture',
            field=models.TextField(blank=True, help_text='Cultural identity'),
        ),
        migrations.AddField(
            model_name='state',
            name='dance_forms',
            field=models.CharField(blank=True, help_text='Separate items with commas', max_length=255),
        ),
        migrations.AddField(
            model_name='state',
            name='art_forms',
            field=models.CharField(blank=True, help_text='Separate items with commas', max_length=255),
        ),
        migrations.AddField(
            model_name='state',
            name='attractions',
            field=models.CharField(blank=True, help_text='Famous places, separated by commas', max_length=300),
        ),
        migrations.AddField(
            model_name='state',
            name='image_credit',
            field=models.CharField(blank=True, help_text='Photo credit shown under the image, e.g. "Photo: A. Kumar, CC BY-SA 4.0, via Wikimedia Commons"', max_length=300),
        ),
        migrations.AddField(
            model_name='festival',
            name='image_credit',
            field=models.CharField(blank=True, help_text='Photo credit shown under the image, e.g. "Photo: A. Kumar, CC BY-SA 4.0, via Wikimedia Commons"', max_length=300),
        ),
        migrations.AddField(
            model_name='culturalitem',
            name='image_credit',
            field=models.CharField(blank=True, help_text='Photo credit shown under the image, e.g. "Photo: A. Kumar, CC BY-SA 4.0, via Wikimedia Commons"', max_length=300),
        ),
        migrations.AddField(
            model_name='food',
            name='image_credit',
            field=models.CharField(blank=True, help_text='Photo credit shown under the image, e.g. "Photo: A. Kumar, CC BY-SA 4.0, via Wikimedia Commons"', max_length=300),
        ),
        migrations.AddField(
            model_name='monument',
            name='image_credit',
            field=models.CharField(blank=True, help_text='Photo credit shown under the image, e.g. "Photo: A. Kumar, CC BY-SA 4.0, via Wikimedia Commons"', max_length=300),
        ),
        migrations.AddField(
            model_name='review',
            name='user',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='heritage_reviews', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AddField(
            model_name='suggestion',
            name='user',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='suggestions', to=settings.AUTH_USER_MODEL),
        ),
        migrations.RunPython(fill_state_slugs, migrations.RunPython.noop),
    ]
