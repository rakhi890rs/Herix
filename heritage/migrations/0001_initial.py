# Initial migration for the heritage app.
# It creates all six tables: State, Festival, CulturalItem, Food, Monument, Suggestion.

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='State',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
                ('capital', models.CharField(blank=True, max_length=100)),
                ('region', models.CharField(choices=[('North', 'North India'), ('South', 'South India'), ('East', 'East India'), ('West', 'West India'), ('Northeast', 'Northeast India'), ('Central', 'Central India')], default='North', max_length=20)),
                ('description', models.TextField()),
                ('image', models.ImageField(blank=True, upload_to='states/')),
                ('famous_food', models.CharField(help_text='Separate items with commas', max_length=255)),
                ('famous_festivals', models.CharField(help_text='Separate items with commas', max_length=255)),
                ('traditions', models.TextField(help_text='Separate items with commas')),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Suggestion',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100)),
                ('email', models.EmailField(max_length=254)),
                ('subject', models.CharField(max_length=150)),
                ('message', models.TextField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='CulturalItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
                ('category', models.CharField(choices=[('Dance', 'Dance'), ('Art', 'Art'), ('Music', 'Music'), ('Handicraft', 'Handicraft')], max_length=20)),
                ('description', models.TextField()),
                ('image', models.ImageField(blank=True, upload_to='culture/')),
                ('state', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='cultural_items', to='heritage.state')),
            ],
            options={
                'ordering': ['category', 'name'],
            },
        ),
        migrations.CreateModel(
            name='Festival',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
                ('region', models.CharField(help_text='Where it is celebrated, e.g. "All over India"', max_length=150)),
                ('month', models.CharField(blank=True, help_text='Usual month(s) of celebration', max_length=50)),
                ('description', models.TextField()),
                ('cultural_significance', models.TextField()),
                ('image', models.ImageField(blank=True, upload_to='festivals/')),
                ('state', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='festivals', to='heritage.state')),
            ],
            options={
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Food',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=100, unique=True)),
                ('region', models.CharField(blank=True, help_text='Used when no state is selected', max_length=150)),
                ('is_vegetarian', models.BooleanField(default=True)),
                ('description', models.TextField()),
                ('image', models.ImageField(blank=True, upload_to='food/')),
                ('state', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='foods', to='heritage.state')),
            ],
            options={
                'verbose_name_plural': 'Food items',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='Monument',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=150, unique=True)),
                ('location', models.CharField(max_length=150)),
                ('built_by', models.CharField(blank=True, max_length=150)),
                ('period', models.CharField(blank=True, help_text='e.g. "1632 - 1653"', max_length=100)),
                ('is_unesco_site', models.BooleanField(default=False, verbose_name='UNESCO World Heritage Site')),
                ('description', models.TextField()),
                ('image', models.ImageField(blank=True, upload_to='monuments/')),
                ('state', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='monuments', to='heritage.state')),
            ],
            options={
                'ordering': ['name'],
            },
        ),
    ]
