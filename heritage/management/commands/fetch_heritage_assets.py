"""
Downloads the real-world assets the website needs (internet required, run once):

  1. India state boundaries  -> converted into the clickable SVG map
                                 templates/includes/india_map_svg.html
  2. Real photographs from Wikimedia Commons for every state, festival,
     art form, dish and monument, plus the home page hero photo
                              -> media/<folder>/<name>.jpg
  3. IMAGE_SOURCES.md listing the author, licence and source page of every photo.

Usage:
    python manage.py fetch_heritage_assets               # map + photos
    python manage.py fetch_heritage_assets --skip-photos # map only
    python manage.py fetch_heritage_assets --skip-map    # photos only
    python manage.py fetch_heritage_assets --force       # download photos again
    python manage.py fetch_heritage_assets --map-file india.json   # use a map file you downloaded yourself

Run  python manage.py load_sample_data  first, so the records exist.
"""
import json
import time
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.utils.text import slugify

from heritage import photo_queries, photos
from heritage.mapgen import build_svg
from heritage.models import CulturalItem, Festival, Food, Monument, State

MAP_SOURCES = [
    ('https://cdn.jsdelivr.net/gh/udit-001/india-maps-data@2884453/topojson/india.json',
     'udit-001/india-maps-data on GitHub (TopoJSON, all-India)'),
    ('https://cdn.jsdelivr.net/gh/udit-001/india-maps-data@2884453/geojson/india.geojson',
     'udit-001/india-maps-data on GitHub (GeoJSON, all-India)'),
]
MAP_OUTPUT = Path(settings.BASE_DIR) / 'templates' / 'includes' / 'india_map_svg.html'
CREDITS_FILE = Path(settings.MEDIA_ROOT) / 'photo_credits.json'
SOURCES_MD = Path(settings.BASE_DIR) / 'IMAGE_SOURCES.md'
HERO_RELATIVE = 'site/hero.jpg'

CONTENT = [
    ('states', State, 'State'),
    ('monuments', Monument, 'Monument'),
    ('festivals', Festival, 'Festival'),
    ('culture', CulturalItem, 'Art / dance / music / craft'),
    ('food', Food, 'Food'),
]


class Command(BaseCommand):
    help = 'Downloads the India map boundaries and real Wikimedia Commons photographs (internet needed).'

    def add_arguments(self, parser):
        parser.add_argument('--skip-map', action='store_true', help='Do not download the map.')
        parser.add_argument('--skip-photos', action='store_true', help='Do not download photographs.')
        parser.add_argument('--force', action='store_true', help='Download photos again even if they already have a credit.')
        parser.add_argument('--map-file', help='Use a local TopoJSON/GeoJSON file instead of downloading.')
        parser.add_argument('--map-url', help='Download the map from this URL instead of the default source.')

    # ------------------------------------------------------------------ main
    def handle(self, *args, **options):
        if not State.objects.exists():
            raise CommandError('No states in the database. Run "python manage.py load_sample_data" first.')

        credits = self.load_credits()
        if not options['skip_map']:
            self.fetch_map(options, credits)
        if not options['skip_photos']:
            self.fetch_photos(options['force'], credits)
        self.save_credits(credits)
        self.write_sources_md(credits)
        self.stdout.write(self.style.SUCCESS(f'Done. Credits written to {SOURCES_MD.name}.'))

    # ------------------------------------------------------------------ map
    def fetch_map(self, options, credits):
        self.stdout.write(self.style.MIGRATE_HEADING('1. India map'))
        if options.get('map_file'):
            sources = [(None, f'local file {options["map_file"]}')]
        elif options.get('map_url'):
            sources = [(options['map_url'], options['map_url'])]
        else:
            sources = MAP_SOURCES

        for url, label in sources:
            try:
                if url is None:
                    raw = Path(options['map_file']).read_bytes()
                else:
                    self.stdout.write(f'  Downloading {url} ...')
                    raw = photos.http_get(url, timeout=120)
                data = json.loads(raw.decode('utf-8'))
                svg, report = build_svg(data, source_note=f'Boundary data: {label}.')
            except Exception as error:
                self.stdout.write(self.style.WARNING(f'  Could not use {label}: {error}'))
                continue

            if len(report['found']) < 30:
                self.stdout.write(self.style.WARNING(
                    f'  {label} only matched {len(report["found"])} states/UTs - trying the next source.'))
                continue

            MAP_OUTPUT.write_text(svg, encoding='utf-8')
            credits['_map'] = {'source': label, 'url': url or options.get('map_file')}
            self.stdout.write(self.style.SUCCESS(
                f'  Map saved: {len(report["found"])} of 36 states/UTs ({MAP_OUTPUT.stat().st_size // 1024} KB).'))
            if report['missing']:
                self.stdout.write(self.style.WARNING(
                    '  Not found in the map data (still selectable from the list): ' + ', '.join(report['missing'])))
            if report['unmatched']:
                self.stdout.write('  Shapes without a matching state (drawn in grey): ' + ', '.join(report['unmatched'][:10]))
            return
        self.stdout.write(self.style.ERROR(
            '  The map could not be created. The site still works and shows the list of states. '
            'You can download a TopoJSON/GeoJSON file yourself and run:  '
            'python manage.py fetch_heritage_assets --skip-photos --map-file <file>'))

    # ------------------------------------------------------------------ photos
    def fetch_photos(self, force, credits):
        self.stdout.write(self.style.MIGRATE_HEADING('2. Photographs from Wikimedia Commons'))
        used = {info['page_url'] for key, info in credits.items() if not key.startswith('_')}
        ok = failed = skipped = 0

        jobs = [('site', None, 'Home page hero', HERO_RELATIVE, photo_queries.HERO_QUERIES)]
        for folder, model, kind in CONTENT:
            for obj in model.objects.all():
                relative = f'{folder}/{slugify(obj.name)}.jpg'
                jobs.append((folder, obj, kind, relative, photo_queries.queries_for(folder, obj.name)))

        for folder, obj, kind, relative, queries in jobs:
            label = obj.name if obj else kind
            already = credits.get(relative)
            if already and not force and (Path(settings.MEDIA_ROOT) / relative).exists():
                if obj and (obj.image.name != relative or not obj.image_credit):
                    self.attach(obj, relative, already)
                skipped += 1
                continue
            try:
                photo = photos.find_photo(queries, used)
                if not photo:
                    failed += 1
                    self.stdout.write(self.style.WARNING(f'  No suitable free photo found for {label}.'))
                    continue
                raw = photos.http_get(photo['download_url'])
                size = photos.save_optimised_jpeg(raw, Path(settings.MEDIA_ROOT) / relative)
            except Exception as error:
                failed += 1
                self.stdout.write(self.style.WARNING(f'  {label}: download failed ({error}).'))
                continue

            info = {key: photo[key] for key in ('title', 'page_url', 'author', 'licence', 'licence_url', 'query')}
            info.update(record=label, kind=kind, size=f'{size[0]}x{size[1]}')
            credits[relative] = info
            used.add(photo['page_url'])
            if obj:
                self.attach(obj, relative, info)
            ok += 1
            self.stdout.write(f'  [{ok}] {label}: {photo["title"]} ({photo["licence"]})')
            self.save_credits(credits)          # save progress after every photo
            time.sleep(0.5)                     # be polite to Wikimedia's servers

        self.stdout.write(self.style.SUCCESS(
            f'  Photos downloaded: {ok}, already present: {skipped}, not found / failed: {failed}'))

    @staticmethod
    def attach(obj, relative, info):
        obj.image = relative
        obj.image_credit = photos.credit_line(info)
        obj.save(update_fields=['image', 'image_credit'])

    # ------------------------------------------------------------------ credits
    @staticmethod
    def load_credits():
        if CREDITS_FILE.exists():
            return json.loads(CREDITS_FILE.read_text(encoding='utf-8'))
        return {}

    @staticmethod
    def save_credits(credits):
        CREDITS_FILE.parent.mkdir(parents=True, exist_ok=True)
        CREDITS_FILE.write_text(json.dumps(credits, indent=1, ensure_ascii=False), encoding='utf-8')

    @staticmethod
    def write_sources_md(credits):
        lines = [
            '# Image and Map Sources',
            '',
            'Generated by `python manage.py fetch_heritage_assets`. Every photograph on the website was',
            'downloaded from **Wikimedia Commons** under a free licence (Creative Commons BY / BY-SA, CC0 or',
            'public domain). The photographer and licence are also shown under each image on the website.',
            'Images were resized to at most 1280 x 900 pixels for faster loading; no other changes were made.',
            '',
        ]
        map_info = credits.get('_map')
        lines += ['## India map boundaries', '']
        if map_info:
            lines += [
                f'- Source: {map_info["source"]}',
                f'- URL: {map_info["url"]}',
                '- The repository states that its data was collected from publicly available sources; check the',
                '  source page before publishing the site, and replace it with an official Survey of India based',
                '  file if your institution requires it (`--map-file`).',
                '',
            ]
        else:
            lines += ['- The map has not been generated yet.', '']

        lines += ['## Photographs', '', '| Image file | Used for | Photo (source page) | Author | Licence |',
                  '|---|---|---|---|---|']
        rows = sorted((k, v) for k, v in credits.items() if not k.startswith('_'))
        for relative, info in rows:
            licence = info['licence']
            if info.get('licence_url'):
                licence = f'[{licence}]({info["licence_url"]})'
            author = info['author'].replace('|', '/')
            lines.append(f'| `media/{relative}` | {info["kind"]}: {info["record"]} | '
                         f'[{info["title"]}]({info["page_url"]}) | {author} | {licence} |')
        if not rows:
            lines.append('| - | Photos not downloaded yet | - | - | - |')
        SOURCES_MD.write_text('\n'.join(lines) + '\n', encoding='utf-8')
