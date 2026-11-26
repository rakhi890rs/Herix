"""
Heritage Assistant - a simple, database-driven chatbot (no API key needed).

How it answers:
  1. build_knowledge_base() reads the states, monuments, festivals, art forms
     and food from the database.
  2. answer() looks for the NAME of a record in the question (for example
     "Punjab" or "Taj Mahal") and for the TOPIC (food, festival, history...).
  3. It replies using only the text stored in the database, with links to
     the matching pages. If nothing matches it says so honestly instead of
     guessing.

answer() does not touch the database itself, so it is easy to test.
"""
import re

from .india import BY_SLUG, STATE_COUNT, UT_COUNT, normalise

MAX_MESSAGE_LENGTH = 300

SUGGESTIONS = [
    'Tell me about Rajasthan',
    'What is the history of the Taj Mahal?',
    'Which festival is celebrated in Punjab?',
    'What is the traditional food of Kerala?',
    'Tell me about Kathak',
    'Which monuments should I visit in Delhi?',
]

# Extra names people commonly use for records
ALIASES = {
    'Taj Mahal': ['taj'],
    'Qutub Minar': ['qutub', 'qutb minar', 'qutab minar'],
    'Red Fort': ['lal qila', 'lal quila'],
    'Ajanta and Ellora Caves': ['ajanta', 'ellora', 'ajanta caves', 'ellora caves', 'kailasa temple'],
    'Konark Sun Temple': ['konark', 'sun temple'],
    'Hawa Mahal': ['palace of winds'],
    'Hampi': ['vijayanagara'],
    'Eid ul-Fitr': ['eid', 'ramzan eid', 'eid al fitr'],
    'Baisakhi': ['vaisakhi'],
    'Ganesh Chaturthi': ['ganeshotsav', 'ganesh festival'],
    'Navratri': ['navaratri'],
    'Diwali': ['deepavali'],
    'Rath Yatra': ['ratha yatra', 'car festival'],
    'Christmas': ['xmas'],
    'Madhubani Painting': ['madhubani', 'mithila painting'],
    'Warli Art': ['warli', 'warli painting'],
    'Carnatic Music': ['carnatic'],
    'Baul Music': ['baul', 'bauls'],
    'Blue Pottery': ['jaipur blue pottery'],
    'Hyderabadi Biryani': ['biryani'],
    'Sarson da Saag and Makki di Roti': ['sarson da saag', 'makki di roti'],
    'Appam with Stew': ['appam'],
    'Idli Sambar': ['idli', 'sambar'],
    'Masala Dosa': ['dosa'],
    'Dal Baati Churma': ['dal baati', 'baati'],
    'Litti Chokha': ['litti'],
}

TOPICS = {
    'capital': ['capital'],
    'food': ['food', 'foods', 'eat', 'dish', 'dishes', 'cuisine', 'cuisines', 'recipe', 'delicacy', 'sweet', 'sweets'],
    'festival': ['festival', 'festivals', 'celebrate', 'celebrated', 'celebration', 'celebrations'],
    'places': ['monument', 'monuments', 'visit', 'places', 'place', 'tourist', 'attraction', 'attractions',
               'sightseeing', 'destination', 'destinations', 'see'],
    'dance': ['dance', 'dances', 'dancing'],
    'art': ['art', 'arts', 'craft', 'crafts', 'handicraft', 'handicrafts', 'painting', 'paintings'],
    'history': ['history', 'historical', 'built', 'origin', 'past', 'dynasty'],
    'culture': ['culture', 'cultural', 'tradition', 'traditions', 'identity'],
    'location': ['where', 'location', 'located', 'situated', 'geography'],
}
GREETINGS = {'hi', 'hello', 'hey', 'namaste', 'namaskar', 'hii', 'vanakkam', 'good morning', 'good evening'}
THANKS = {'thanks', 'thank you', 'thank', 'thankyou', 'dhanyavad', 'shukriya'}
MONTHS = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august',
          'september', 'october', 'november', 'december']
STOP_WORDS = set('''a an the is are was were of in on at to for from by with and or what which who whom
whose when where why how tell me about please can you i we do does did it its this that these those
famous traditional known best should visit india indian state states some any most give show list
name names much many there their they have has be my our your'''.split())


# ------------------------------------------------------------------ data
def build_knowledge_base():
    """Read the heritage records from the database into plain dictionaries."""
    from django.urls import reverse

    from .models import CulturalItem, Festival, Food, Monument, State

    def url(obj):
        return obj.get_absolute_url()

    states = [{
        'name': s.name, 'url': url(s), 'slug': s.slug or '', 'type': s.get_state_type_display(),
        'capital': s.capital, 'location': s.location, 'description': s.description,
        'history': s.history, 'culture': s.culture, 'famous_food': s.famous_food,
        'famous_festivals': s.famous_festivals, 'traditions': s.traditions,
        'dance_forms': s.dance_forms, 'art_forms': s.art_forms, 'attractions': s.attractions,
    } for s in State.objects.all()]
    monuments = [{
        'name': m.name, 'url': url(m), 'location': m.location, 'state': m.state.name if m.state else '',
        'built_by': m.built_by, 'period': m.period, 'unesco': m.is_unesco_site, 'description': m.description,
    } for m in Monument.objects.select_related('state')]
    festivals = [{
        'name': f.name, 'url': url(f), 'state': f.state.name if f.state else '', 'region': f.region,
        'month': f.month, 'description': f.description, 'significance': f.cultural_significance,
    } for f in Festival.objects.select_related('state')]
    culture = [{
        'name': c.name, 'url': url(c), 'category': c.category, 'state': c.state.name if c.state else '',
        'description': c.description,
    } for c in CulturalItem.objects.select_related('state')]
    foods = [{
        'name': f.name, 'url': url(f), 'state': f.state.name if f.state else '', 'origin': f.origin(),
        'vegetarian': f.is_vegetarian, 'description': f.description,
    } for f in Food.objects.select_related('state')]
    return {
        'states': states, 'monuments': monuments, 'festivals': festivals, 'culture': culture,
        'foods': foods, 'urls': {'festivals': reverse('festival_list'), 'monuments': reverse('monument_list'),
                                  'food': reverse('food_list'), 'art': reverse('art_list'),
                                  'map': reverse('india_map'), 'states': reverse('state_list')},
    }


# ------------------------------------------------------------------ matching helpers
def _contains(text, phrase):
    return f' {phrase} ' in f' {text} '


def _names_for(kind, item):
    names = [normalise(item['name'])]
    names += [normalise(a) for a in ALIASES.get(item['name'], [])]
    if kind == 'states':
        entry = BY_SLUG.get(item.get('slug'))
        if entry:
            names += [normalise(a) for a in entry[4]]
    return [n for n in names if n]


def find_entities(text, kb):
    """Return matches as (kind, item, matched_phrase), longest phrase first."""
    found = []
    for kind in ('monuments', 'festivals', 'culture', 'foods', 'states'):
        for item in kb.get(kind, []):
            for phrase in _names_for(kind, item):
                if _contains(text, phrase):
                    found.append((kind, item, phrase))
                    break
    found.sort(key=lambda match: -len(match[2]))
    # drop matches that are part of a longer match ("jammu" inside "jammu and kashmir")
    result = []
    for kind, item, phrase in found:
        if not any(phrase != other and _contains(other, phrase) for _k, _i, other in result):
            result.append((kind, item, phrase))
    return result


def detect_topics(text):
    return [topic for topic, words in TOPICS.items() if any(_contains(text, w) for w in words)]


def _link(item, label=None):
    return {'label': label or item['name'], 'url': item['url']}


def _join(items):
    items = [i for i in items if i]
    if len(items) <= 1:
        return ''.join(items)
    return ', '.join(items[:-1]) + ' and ' + items[-1]


def _reply(text, links=(), suggestions=None):
    return {'reply': text.strip(), 'links': list(links)[:6], 'suggestions': suggestions or []}


# ------------------------------------------------------------------ answers for one record
def about_state(s, topics, kb):
    name = s['name']
    related_monuments = [m for m in kb['monuments'] if m['state'] == name or normalise(name) in normalise(m['location'])]
    related_festivals = [f for f in kb['festivals'] if f['state'] == name]
    related_food = [f for f in kb['foods'] if f['state'] == name]
    related_culture = [c for c in kb['culture'] if c['state'] == name]
    links = [_link(s, f'Explore {name}')]

    if 'capital' in topics:
        return _reply(f"The capital of {name} is {s['capital'] or 'not recorded in our database'}.", links)
    if 'food' in topics:
        text = f"Traditional food of {name}: {s['famous_food']}."
        if related_food:
            text += f" Read more about {_join([f['name'] for f in related_food])} on this website."
        return _reply(text, links + [_link(f) for f in related_food])
    if 'festival' in topics:
        text = f"Popular festivals of {name}: {s['famous_festivals']}."
        if related_festivals:
            text += f" Our festival pages include {_join([f['name'] for f in related_festivals])}."
        return _reply(text, links + [_link(f) for f in related_festivals])
    if 'places' in topics:
        text = f"Famous places to visit in {name}: {s['attractions'] or 'not recorded yet'}."
        if related_monuments:
            text += f" Monuments with full pages here: {_join([m['name'] for m in related_monuments])}."
        return _reply(text, [_link(m) for m in related_monuments] + links)
    if 'dance' in topics:
        text = f"Dance forms of {name}: {s['dance_forms'] or 'not recorded yet'}."
        dances = [c for c in related_culture if c['category'] == 'Dance']
        return _reply(text, [_link(c) for c in dances] + links)
    if 'art' in topics:
        text = f"Art and handicrafts of {name}: {s['art_forms'] or s['traditions']}."
        crafts = [c for c in related_culture if c['category'] != 'Dance']
        return _reply(text, [_link(c) for c in crafts] + links)
    if 'history' in topics and s['history']:
        return _reply(f"History of {name}: {s['history']}", links)
    if 'culture' in topics and s['culture']:
        return _reply(f"Culture of {name}: {s['culture']} Traditions: {s['traditions']}.", links)
    if 'location' in topics and s['location']:
        return _reply(f"{name} is located in {s['location'][0].lower() + s['location'][1:]}", links)

    lines = [f"{name} ({s['type']}) - capital: {s['capital'] or 'not recorded'}.", s['description']]
    if s['famous_festivals']:
        lines.append(f"Festivals: {s['famous_festivals']}.")
    if s['famous_food']:
        lines.append(f"Food: {s['famous_food']}.")
    if s['dance_forms']:
        lines.append(f"Dance: {s['dance_forms']}.")
    if s['attractions']:
        lines.append(f"Places to visit: {s['attractions']}.")
    return _reply('\n'.join(lines), links + [_link(m) for m in related_monuments[:2]])


def about_monument(m):
    text = f"{m['name']} is in {m['location']}. {m['description']}"
    facts = []
    if m['built_by']:
        facts.append(f"Built by: {m['built_by']}")
    if m['period']:
        facts.append(f"Period: {m['period']}")
    if m['unesco']:
        facts.append('It is a UNESCO World Heritage Site')
    if facts:
        text += '\n' + '. '.join(facts) + '.'
    return _reply(text, [_link(m, f"Open {m['name']}")])


def about_festival(f):
    where = f['region'] or f['state'] or 'India'
    if where.lower().startswith('all '):
        text = f"{f['name']} is celebrated {where[0].lower() + where[1:]}."
    else:
        text = f"{f['name']} is celebrated in {where}."
    if f['month']:
        text += f" Time of year: {f['month']}."
    text += f" {f['description']}\nSignificance: {f['significance']}"
    return _reply(text, [_link(f, f"Open {f['name']}")])


def about_culture(c):
    origin = c['state'] or 'many parts of India'
    kind = {'Dance': 'dance form', 'Art': 'art form', 'Music': 'music tradition', 'Handicraft': 'handicraft'}
    text = f"{c['name']} is a {kind.get(c['category'], 'tradition')} from {origin}. {c['description']}"
    return _reply(text, [_link(c, f"Open {c['name']}")])


def about_food(f):
    text = f"{f['name']} comes from {f['origin']} ({'vegetarian' if f['vegetarian'] else 'non-vegetarian'}). {f['description']}"
    return _reply(text, [_link(f, f"Open {f['name']}")])


# ------------------------------------------------------------------ general questions
def general_topic(text, topics, kb):
    urls = kb.get('urls', {})
    if 'festival' in topics:
        month = next((m for m in MONTHS if _contains(text, m)), None)
        if month:
            matches = [f for f in kb['festivals'] if month in f['month'].lower()]
            if matches:
                return _reply(f"Festivals usually celebrated in {month.title()}: {_join([f['name'] for f in matches])}.",
                              [_link(f) for f in matches])
            return _reply(f"Our database has no festival recorded for {month.title()}.")
        names = [f['name'] for f in kb['festivals']]
        return _reply(f"Our database covers these festivals: {_join(names)}. Ask me about any of them!",
                      [{'label': 'All festivals', 'url': urls.get('festivals', '#')}])
    if 'places' in topics:
        monuments = kb['monuments']
        if _contains(text, 'unesco'):
            monuments = [m for m in monuments if m['unesco']]
        return _reply(f"Monuments in our database: {_join([m['name'] for m in monuments])}.",
                      [_link(m) for m in monuments])
    if 'food' in topics:
        return _reply(f"Some traditional dishes on this site: {_join([f['name'] for f in kb['foods'][:10]])}.",
                      [{'label': 'All dishes', 'url': urls.get('food', '#')}])
    if 'dance' in topics:
        dances = [c for c in kb['culture'] if c['category'] == 'Dance']
        return _reply(f"Dance forms in our database: {_join([c['name'] for c in dances])}.", [_link(c) for c in dances])
    if 'art' in topics:
        arts = [c for c in kb['culture'] if c['category'] != 'Dance']
        return _reply(f"Art, music and crafts in our database: {_join([c['name'] for c in arts])}.", [_link(c) for c in arts])
    return None


def keyword_search(text, kb):
    """Last try: find records whose text mentions the important words of the question."""
    words = [w for w in text.split() if len(w) > 2 and w not in STOP_WORDS and not w.isdigit()]
    if not words:
        return None
    scored = []
    for kind in ('states', 'monuments', 'festivals', 'culture', 'foods'):
        for item in kb.get(kind, []):
            blob = normalise(' '.join(str(v) for k, v in item.items() if k not in ('url', 'slug')))
            score = sum(1 for w in words if _contains(blob, w))
            if score:
                scored.append((score, item))
    if not scored:
        return None
    best = max(score for score, _ in scored)
    if best < max(1, len(words) // 2):
        return None
    top = [item for score, item in sorted(scored, key=lambda x: -x[0]) if score == best][:4]
    return _reply(f"These pages in our database mention \"{' '.join(words)}\": {_join([t['name'] for t in top])}.",
                  [_link(t) for t in top])


# ------------------------------------------------------------------ main entry
def answer(message, kb):
    message = (message or '').strip()[:MAX_MESSAGE_LENGTH]
    text = normalise(message)
    if not text:
        return _reply('Please type a question about Indian heritage.', suggestions=SUGGESTIONS)

    words = set(text.split())
    if text in GREETINGS or (len(words) <= 3 and words & GREETINGS):
        return _reply('Namaste! I am the Heritage Assistant. Ask me about Indian states, monuments, festivals, '
                      'food, dance and art from the Bharat Heritage Hub database.', suggestions=SUGGESTIONS)
    if text in THANKS or (len(words) <= 4 and words & THANKS):
        return _reply('You are welcome! Is there anything else you would like to explore?', suggestions=SUGGESTIONS[:3])
    if text in {'help', 'what can you do', 'what can you answer'}:
        return _reply('I can tell you about the 28 states and 8 union territories, famous monuments, festivals, '
                      'traditional food, dance forms and handicrafts that are stored on this website.',
                      suggestions=SUGGESTIONS)
    if re.search(r'how many (states|union territories)', text):
        return _reply(f'India has {STATE_COUNT} states and {UT_COUNT} union territories. '
                      'You can explore every one of them on our interactive map.',
                      [{'label': 'Open the India map', 'url': kb.get('urls', {}).get('map', '#')}])

    topics = detect_topics(text)
    entities = find_entities(text, kb)
    specific = [e for e in entities if e[0] != 'states']
    states = [e for e in entities if e[0] == 'states']

    # A specific record (monument, festival, art form, dish) is the best answer...
    if specific:
        kind, item, _phrase = specific[0]
        return {'monuments': about_monument, 'festivals': about_festival,
                'culture': about_culture, 'foods': about_food}[kind](item)
    # ...otherwise answer about the state, using the topic of the question
    if states:
        return about_state(states[0][1], topics, kb)

    general = general_topic(text, topics, kb)
    if general:
        return general
    found = keyword_search(text, kb)
    if found:
        return found
    return _reply("Sorry, I couldn't find that in the Bharat Heritage Hub database, so I don't want to guess. "
                  'I can answer questions about the states and union territories, monuments, festivals, food, '
                  'dance and art stored on this website.', suggestions=SUGGESTIONS)
