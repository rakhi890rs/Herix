# Bharat Heritage Hub 🪔 (version 3)

**Theme:** Student Innovation – An Idea to Showcase the Rich Cultural Heritage and Traditions of India

Bharat Heritage Hub is a Django web application for exploring India's cultural heritage. Visitors can
explore all **28 states and 8 union territories** on an **interactive map of India**, read about
festivals, monuments, food, art and dance, ask questions to the **Heritage Assistant chatbot**, take a
quiz, write reviews and send suggestions. Visitors can also **register and log in**, but browsing is
open to everyone. All content is managed through the Django Admin Panel.

**Technologies:** Python · Django 5.1+ · Django Template Language · HTML · CSS · Bootstrap 5 · plain JavaScript (no frameworks) · SVG · SQLite · Pillow

---

## 1. Quick start (Windows + VS Code)

Open the `bharat_heritage` folder (the one with `manage.py`) in VS Code, open a terminal and run:

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt          # Django 5.1+ and Pillow
python manage.py migrate                 # creates / updates db.sqlite3
python manage.py load_sample_data        # 36 states & UTs, festivals, art, food, monuments, quiz
python manage.py fetch_heritage_assets   # downloads the India map + real photos (internet, a few minutes)
python manage.py createsuperuser         # your admin login
python manage.py runserver               # open http://127.0.0.1:8000/
```

Optional:
```bash
python manage.py test heritage accounts  # runs the automated tests
```

Or simply double-click **`run_project.bat`** (it does everything except `createsuperuser`).

> On macOS/Linux use `python3 -m venv venv` and `source venv/bin/activate`.
> If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once.

### Upgrading from version 2
Copy the new files over the old project (your `db.sqlite3` and `media/` can stay), then run
`pip install -r requirements.txt`, `python manage.py migrate`, `python manage.py load_sample_data` and
`python manage.py fetch_heritage_assets`. Your existing reviews, suggestions and records are kept.

---

## 2. The setup command: `fetch_heritage_assets`

This command needs an internet connection and is run **once**. It:

1. **Downloads India's state and union territory boundaries** (TopoJSON from the
   [udit-001/india-maps-data](https://github.com/udit-001/india-maps-data) repository) and converts them
   with `heritage/mapgen.py` into a clickable SVG map saved as `templates/includes/india_map_svg.html`.
   If the data is district-level, district borders inside a state are hidden automatically.
2. **Downloads real photographs** from **Wikimedia Commons** for every state, UT, festival, monument,
   dish and art form, plus the home page hero photo. Only photos with a free licence (CC BY, CC BY-SA,
   CC0, public domain) are accepted; maps, logos and flags are skipped. Photos are resized to at most
   1280×900 px and saved in `media/`.
3. Saves the **photographer and licence** of every photo in the database (shown under each image) and
   writes **`IMAGE_SOURCES.md`**.

Useful options:

| Command | What it does |
|---|---|
| `python manage.py fetch_heritage_assets --skip-photos` | map only |
| `python manage.py fetch_heritage_assets --skip-map` | photos only |
| `python manage.py fetch_heritage_assets --force` | search and download all photos again |
| `python manage.py fetch_heritage_assets --map-file india.json` | use a TopoJSON/GeoJSON file you downloaded yourself (for example an official Survey of India–based file) |

It is safe to run again: photos that already have a credit are kept, and progress is saved after every photo.

**Before you run it:** the website still works. The state list next to the map is fully functional, and
records show simple generated placeholder images.

**About the search results:** photos are picked automatically from Wikimedia Commons search results
(see `heritage/photo_queries.py`). Check the pictures once; if one is not a good match, replace it
in the admin panel (open the record → choose a new image → update the *Image credit* field).

---

## 3. Features

### Interactive India map (home page and `/map/`)
- All 28 states and 8 union territories are individually clickable SVG shapes. Tiny UTs (Chandigarh,
  Delhi, Lakshadweep, Puducherry, Dadra and Nagar Haveli and Daman and Diu) also get round markers so
  they are easy to tap.
- Hover highlight + tooltip, click/tap or keyboard (Tab + Enter) to select, with a highlight animation.
- The information panel is loaded **from the database** through `/api/states/<slug>/` (JSON): name,
  type, capital, region, geographical location, history, cultural identity, festivals, food, famous
  places, dance forms, art and handicrafts, linked records and real photographs, plus an *Explore*
  button to the full state page.
- Search box (press Enter), Reset button, list of all 36 names as an alternative to the map, and
  shareable links such as `/map/#state=kerala`.

### Login and registration (`accounts` app)
- Register (full name, username, email, password, confirm password), log in with **username or
  email**, secure **POST logout**, profile page, edit profile and change password.
- Django's built-in authentication with secure password hashing, validation messages, duplicate
  username/email checks (case-insensitive), and `@login_required` protected pages.
- The navbar shows Login/Register for guests and the user's name with a profile menu after login.
- Logged-in users' reviews and suggestions are linked to their account and listed on their profile.

### Heritage Assistant chatbot
- Floating button (bottom right) opens a chat window with a welcome message, suggested questions,
  message bubbles, typing indicator, Enter-to-send, Clear chat, scrolling history (kept while the tab
  is open) and a mobile-friendly layout.
- `POST /chatbot/` (CSRF protected) → `heritage/chatbot.py` finds the state, monument, festival, art
  form or dish named in the question and the topic (history, food, festivals, places, dance, art,
  capital, location…) and answers **only from the database**. If it cannot find the answer it says so
  instead of guessing. No API key is needed.

### Design and animations
- Palette: deep green, warm beige, ivory, terracotta and gold; Playfair Display + Poppins fonts.
- Page transitions (View Transitions API where supported, otherwise a short fade), scroll-reveal and
  slide-up animations (Intersection Observer), image hover zoom, card lift, animated buttons,
  dropdown navigation, smooth scrolling, animated statistic counters, slow "Ken Burns" hero photo,
  loading spinners and a back-to-top button.
- **Accessibility:** if the visitor's system asks for reduced motion, all animations are switched
  off. Skip-to-content link, keyboard-usable map, ARIA labels.

### Everything from earlier versions
States, festivals, art & dance, food and monument pages with search, filters and pagination; detail
pages with large photos, history, cultural significance, related photographs and related records;
Heritage Quiz; reviews with star ratings and admin approval; contact form; site-wide search; About page;
custom admin actions.

---

## 4. Project structure (main files)

```
bharat_heritage/
├── manage.py, requirements.txt, README.md, IMAGE_SOURCES.md, run_project.bat
├── bharat_heritage/settings.py, urls.py
├── accounts/                     ← NEW: registration, login, logout, profile
│   ├── backends.py               (log in with username OR email)
│   ├── forms.py, views.py, urls.py, tests.py
├── heritage/
│   ├── models.py                 State (+ slug, type, history, culture, dance, art, attractions, photo credit) ...
│   ├── views.py, urls.py, forms.py, admin.py
│   ├── india.py                  ← list of the 28 states + 8 UTs and their alternative names
│   ├── mapgen.py                 ← converts map data into the clickable SVG
│   ├── chatbot.py                ← Heritage Assistant (database-driven)
│   ├── photos.py, photo_queries.py ← Wikimedia Commons photo search + licence filter
│   ├── sample_data.py
│   ├── migrations/ 0001, 0002, 0003_map_auth_credits
│   └── management/commands/ load_sample_data.py, fetch_heritage_assets.py
├── templates/
│   ├── base.html, home.html, map.html, states.html, state_detail.html, ...
│   ├── accounts/ register, login, profile, profile_edit, password_change
│   └── includes/ image, photo_credit, gallery, map_section, pagination, reviews
│        (+ india_map_svg.html, created by fetch_heritage_assets)
├── static/css/style.css
├── static/js/main.js, india_map.js, chatbot.js
└── media/                        ← photos (+ photo_credits.json)
```

### URLs
| URL | Page |
|---|---|
| `/` | Home: hero, map, states, monuments, festivals, cuisine, art & dance, statistics |
| `/map/` | Full-page interactive India map |
| `/api/states/<slug>/` | JSON data for one state (used by the map) |
| `/chatbot/` | Chatbot endpoint (POST JSON) |
| `/states/`, `/states/<id>/` | States & UTs list (search, region, State/UT filter) and detail |
| `/festivals/`, `/monuments/`, `/art-and-dance/`, `/food/` | Lists with search/filters, and `<id>/` detail pages |
| `/quiz/`, `/about/`, `/contact/`, `/search/` | Quiz, About, Suggestions, site search |
| `/accounts/register/`, `/accounts/login/`, `/accounts/logout/` (POST) | Authentication |
| `/accounts/profile/`, `/accounts/profile/edit/`, `/accounts/profile/password/` | Profile (login required) |
| `/admin/` | Django admin |

---

## 5. Django concepts demonstrated
Models with choices, validators, slugs, a `CheckConstraint` and ForeignKeys (including to the User
model) · three migrations, one with a data step (`RunPython`) · function-based and class-based views
(`LoginView`, `PasswordChangeView`) · `JsonResponse` endpoints · `require_POST` / `require_GET` ·
`get_object_or_404` · app-level URL routing in two apps · template inheritance, includes, custom
filters (`stars`, `photo_url`) and a context processor · ModelForms, a dynamic Form and auth forms with
custom validation · a custom authentication backend · `login_required` · sessions · messages · CSRF
(including for JavaScript `fetch` requests) · pagination · aggregation and `F()` expressions ·
custom admin (fieldsets, inlines, actions) · custom management commands · automated tests.

---

## 6. Common problems

| Problem | Fix |
|---|---|
| `'python' is not recognized` | Use `py` instead of `python`, or reinstall Python with "Add to PATH" ticked |
| `No module named django` | Activate the venv (`venv\Scripts\activate`), then `pip install -r requirements.txt` |
| `no such table` / `no such column` | `python manage.py migrate` |
| Map area says the shapes are not downloaded | `python manage.py fetch_heritage_assets --skip-photos` (internet needed) |
| Photos are still the coloured placeholders | `python manage.py fetch_heritage_assets --skip-map` |
| `fetch_heritage_assets` reports download errors | Check your internet / firewall and run it again – it continues where it stopped |
| A photo is not a good match | Replace it in the admin panel, or run with `--force` |
| Chatbot says it could not reach the server | Make sure `runserver` is running and refresh the page |
| `Invalid block tag 'querystring'` | Django is older than 5.1: `pip install -r requirements.txt` |
| Page looks unstyled | Bootstrap and fonts load from the internet; check your connection |

---

## 7. Licences and credits
- Photographs: Wikimedia Commons contributors, under the licences listed in `IMAGE_SOURCES.md` and
  under each image. Keep these credits if you publish the site.
- Map boundaries: see `IMAGE_SOURCES.md`. India's official boundaries are published by the Survey of
  India; if your institution requires an official map, download one and use `--map-file`.
- For deployment, set `DEBUG = False`, change `SECRET_KEY`, set `ALLOWED_HOSTS`, run `collectstatic`
  and serve `media/` through your web server.

*Made with ❤ for India's heritage – Vasudhaiva Kutumbakam.*
