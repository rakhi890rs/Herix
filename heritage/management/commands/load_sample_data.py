"""
Management command to fill the database with sample cultural data.

Usage:
    python manage.py load_sample_data

It is safe to run more than once: existing records (matched by name) are
updated instead of duplicated.
"""
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils.text import slugify

from heritage import india, sample_data
from heritage.models import CulturalItem, Festival, Food, Monument, QuizQuestion, State


def image_path(folder, name):
    """
    Return the relative image path (e.g. 'states/rajasthan.jpg') if that file
    exists inside the media folder, otherwise an empty string.
    """
    relative = f'{folder}/{slugify(name)}.jpg'
    if (Path(settings.MEDIA_ROOT) / relative).exists():
        return relative
    return ''


def save_record(model, name, data):
    """
    Create or update one record. The image is only set if the record has no
    image yet, so photos uploaded in the admin (or downloaded by
    fetch_heritage_assets) are never replaced.
    """
    image = data.pop('image', '')
    obj, _created = model.objects.update_or_create(name=name, defaults=data)
    if image and not obj.image:
        obj.image = image
        obj.save(update_fields=['image'])
    return obj


class Command(BaseCommand):
    help = 'Loads sample states, festivals, art forms, food, monuments and quiz questions.'

    def handle(self, *args, **options):
        # 1. States (must be created first because other tables link to them)
        for data in sample_data.STATES:
            data = dict(data)
            name = data.pop('name')
            # slug, type (State / UT) and ISO code come from heritage/india.py
            slug = india.slug_for_name(name)
            if slug:
                _slug, _name, state_type, code, _aliases = india.BY_SLUG[slug]
                data.update(slug=slug, state_type=state_type, code=code)
            data['image'] = image_path('states', name)
            save_record(State, name, data)
        self.stdout.write(
            f'  States: {State.objects.filter(state_type="State").count()} states and '
            f'{State.objects.filter(state_type="UT").count()} union territories'
        )

        # Helper to convert a state name into a State object (or None)
        def get_state(state_name):
            if not state_name:
                return None
            return State.objects.get(name=state_name)

        # 2. Festivals
        for data in sample_data.FESTIVALS:
            data = dict(data)
            name = data.pop('name')
            data['state'] = get_state(data['state'])
            data['image'] = image_path('festivals', name)
            save_record(Festival, name, data)
        self.stdout.write(f'  Festivals: {Festival.objects.count()}')

        # 3. Art, dance, music and handicrafts
        for data in sample_data.CULTURAL_ITEMS:
            data = dict(data)
            name = data.pop('name')
            data['state'] = get_state(data['state'])
            data['image'] = image_path('culture', name)
            save_record(CulturalItem, name, data)
        self.stdout.write(f'  Cultural items: {CulturalItem.objects.count()}')

        # 4. Food
        for data in sample_data.FOODS:
            data = dict(data)
            name = data.pop('name')
            data['state'] = get_state(data.get('state'))
            data['image'] = image_path('food', name)
            save_record(Food, name, data)
        self.stdout.write(f'  Food items: {Food.objects.count()}')

        # 5. Monuments
        for data in sample_data.MONUMENTS:
            data = dict(data)
            name = data.pop('name')
            data['state'] = get_state(data['state'])
            data['image'] = image_path('monuments', name)
            save_record(Monument, name, data)
        self.stdout.write(f'  Monuments: {Monument.objects.count()}')

        # 6. Quiz questions
        for category, question, options, correct, explanation in sample_data.QUIZ_QUESTIONS:
            QuizQuestion.objects.update_or_create(
                question=question,
                defaults={
                    'category': category,
                    'option_a': options[0], 'option_b': options[1],
                    'option_c': options[2], 'option_d': options[3],
                    'correct_option': correct, 'explanation': explanation,
                },
            )
        self.stdout.write(f'  Quiz questions: {QuizQuestion.objects.count()}')

        self.stdout.write(self.style.SUCCESS('Sample data loaded successfully!'))
