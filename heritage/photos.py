"""
Finding and downloading freely-licensed photographs from Wikimedia Commons.

Used by:  python manage.py fetch_heritage_assets

Only photos whose licence allows reuse are accepted (CC BY, CC BY-SA, CC0 or
public domain). The author and licence of every photo are saved, shown under
the image on the website, and listed in IMAGE_SOURCES.md.
"""
import html
import json
import re
import time
import urllib.parse
import urllib.request
from io import BytesIO

API_URL = 'https://commons.wikimedia.org/w/api.php'
# Wikimedia asks every program to identify itself with a descriptive User-Agent.
USER_AGENT = 'BharatHeritageHub/3.0 (B.Tech student project; Django; image credits kept)'

ALLOWED_LICENCES = ('cc by', 'cc-by', 'cc0', 'public domain', 'pd', 'attribution')
REJECT_WORDS = ('map', 'logo', 'flag', 'emblem', 'seal', 'coat of arms', 'stamp', 'locator',
                'diagram', 'chart', 'poster', 'banner', 'signature', 'icon', 'drawing', 'sketch',
                'plan of', 'svg', 'currency', 'banknote', 'coin')


def http_get(url, timeout=60, retries=2):
    """Download a URL and return the bytes (simple retry on network errors)."""
    request = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
    last_error = None
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except Exception as error:            # network problems, HTTP 5xx, timeouts
            last_error = error
            time.sleep(1.5 * (attempt + 1))
    raise last_error


def search_url(query, width=1280, limit=12):
    params = {
        'action': 'query', 'format': 'json', 'formatversion': '1',
        'generator': 'search', 'gsrsearch': f'{query} filetype:bitmap', 'gsrnamespace': '6',
        'gsrlimit': str(limit), 'prop': 'imageinfo',
        'iiprop': 'url|size|mime|extmetadata', 'iiurlwidth': str(width),
    }
    return API_URL + '?' + urllib.parse.urlencode(params)


def strip_html(value):
    text = re.sub(r'<[^>]+>', ' ', value or '')
    return ' '.join(html.unescape(text).split())


def _meta(info, key):
    return strip_html(((info.get('extmetadata') or {}).get(key) or {}).get('value', ''))


def licence_allowed(licence):
    licence = (licence or '').lower()
    return any(licence.startswith(prefix) for prefix in ALLOWED_LICENCES)


def pick_best(api_json, used=()):
    """
    Choose the best photo from a Commons search response.
    Rules: JPEG, at least 900 px wide, a reusable licence, not a map/logo/flag,
    not used already for another record, landscape preferred.
    Returns a dict or None.
    """
    pages = list(((api_json or {}).get('query') or {}).get('pages', {}).values())
    pages.sort(key=lambda p: p.get('index', 999))
    candidates = []
    for page in pages:
        title = page.get('title', '')
        info = (page.get('imageinfo') or [{}])[0]
        if info.get('mime') != 'image/jpeg' or info.get('width', 0) < 900:
            continue
        if any(word in title.lower() for word in REJECT_WORDS):
            continue
        licence = _meta(info, 'LicenseShortName')
        if not licence_allowed(licence):
            continue
        page_url = info.get('descriptionurl', '')
        if page_url in used:
            continue
        author = _meta(info, 'Artist') or 'Unknown author'
        if len(author) > 120:
            author = author[:117] + '...'
        ratio = info.get('width', 1) / max(info.get('height', 1), 1)
        candidates.append({
            'title': title.replace('File:', '', 1),
            'download_url': info.get('thumburl') or info.get('url'),
            'page_url': page_url,
            'author': author,
            'licence': licence,
            'licence_url': _meta(info, 'LicenseUrl'),
            'landscape': 1.15 <= ratio <= 2.4,
        })
    if not candidates:
        return None
    landscape = [c for c in candidates if c['landscape']]
    return (landscape or candidates)[0]


def credit_line(photo):
    return f"Photo: {photo['author']}, {photo['licence']}, via Wikimedia Commons"


def find_photo(queries, used=()):
    """Try each search query in turn and return the first suitable photo (or None)."""
    for query in queries:
        data = json.loads(http_get(search_url(query)).decode('utf-8'))
        photo = pick_best(data, used)
        if photo:
            photo['query'] = query
            return photo
        time.sleep(0.3)
    return None


def save_optimised_jpeg(raw_bytes, destination, max_size=(1280, 900), quality=82):
    """Resize (keeping the aspect ratio) and save as an optimised progressive JPEG."""
    from PIL import Image          # Pillow is already required by ImageField

    image = Image.open(BytesIO(raw_bytes))
    image = image.convert('RGB')
    image.thumbnail(max_size)
    destination.parent.mkdir(parents=True, exist_ok=True)
    image.save(destination, 'JPEG', quality=quality, optimize=True, progressive=True)
    return image.size
