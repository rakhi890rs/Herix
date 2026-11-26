"""
Reference list of India's 28 states and 8 union territories.

Used by:
  * the map generator (to match map shapes to database records),
  * the chatbot (to recognise state names and common alternative names),
  * the sample data loader (slug, type and ISO code of every state).

Each entry: (slug, official name, type, ISO 3166-2 code, [alternative names])
"""

STATES_AND_UTS = [
    # ---------------- 28 States ----------------
    ('andhra-pradesh', 'Andhra Pradesh', 'State', 'AP', ['andhra']),
    ('arunachal-pradesh', 'Arunachal Pradesh', 'State', 'AR', ['arunachal']),
    ('assam', 'Assam', 'State', 'AS', []),
    ('bihar', 'Bihar', 'State', 'BR', []),
    ('chhattisgarh', 'Chhattisgarh', 'State', 'CT', ['chattisgarh', 'chhatisgarh']),
    ('goa', 'Goa', 'State', 'GA', []),
    ('gujarat', 'Gujarat', 'State', 'GJ', []),
    ('haryana', 'Haryana', 'State', 'HR', []),
    ('himachal-pradesh', 'Himachal Pradesh', 'State', 'HP', ['himachal']),
    ('jharkhand', 'Jharkhand', 'State', 'JH', []),
    ('karnataka', 'Karnataka', 'State', 'KA', []),
    ('kerala', 'Kerala', 'State', 'KL', []),
    ('madhya-pradesh', 'Madhya Pradesh', 'State', 'MP', []),
    ('maharashtra', 'Maharashtra', 'State', 'MH', []),
    ('manipur', 'Manipur', 'State', 'MN', []),
    ('meghalaya', 'Meghalaya', 'State', 'ML', []),
    ('mizoram', 'Mizoram', 'State', 'MZ', []),
    ('nagaland', 'Nagaland', 'State', 'NL', []),
    ('odisha', 'Odisha', 'State', 'OR', ['orissa']),
    ('punjab', 'Punjab', 'State', 'PB', []),
    ('rajasthan', 'Rajasthan', 'State', 'RJ', []),
    ('sikkim', 'Sikkim', 'State', 'SK', []),
    ('tamil-nadu', 'Tamil Nadu', 'State', 'TN', ['tamilnadu']),
    ('telangana', 'Telangana', 'State', 'TG', ['telengana']),
    ('tripura', 'Tripura', 'State', 'TR', []),
    ('uttar-pradesh', 'Uttar Pradesh', 'State', 'UP', []),
    ('uttarakhand', 'Uttarakhand', 'State', 'UK', ['uttaranchal']),
    ('west-bengal', 'West Bengal', 'State', 'WB', ['bengal']),
    # ---------------- 8 Union Territories ----------------
    ('andaman-and-nicobar-islands', 'Andaman and Nicobar Islands', 'UT', 'AN',
     ['andaman and nicobar', 'andaman & nicobar', 'andaman & nicobar islands', 'andaman', 'nicobar']),
    ('chandigarh', 'Chandigarh', 'UT', 'CH', []),
    ('dadra-and-nagar-haveli-and-daman-and-diu', 'Dadra and Nagar Haveli and Daman and Diu', 'UT', 'DH',
     ['dadra & nagar haveli and daman & diu', 'dnh and dd', 'dnhdd', 'dadra and nagar haveli',
      'daman and diu', 'dadra & nagar haveli', 'daman & diu', 'daman', 'diu', 'silvassa']),
    ('delhi', 'Delhi', 'UT', 'DL', ['nct of delhi', 'national capital territory of delhi', 'new delhi']),
    ('jammu-and-kashmir', 'Jammu and Kashmir', 'UT', 'JK', ['jammu & kashmir', 'j&k', 'kashmir', 'jammu']),
    ('ladakh', 'Ladakh', 'UT', 'LA', ['leh']),
    ('lakshadweep', 'Lakshadweep', 'UT', 'LD', ['lakshadweep islands']),
    ('puducherry', 'Puducherry', 'UT', 'PY', ['pondicherry']),
]

STATE_COUNT = sum(1 for s in STATES_AND_UTS if s[2] == 'State')   # 28
UT_COUNT = sum(1 for s in STATES_AND_UTS if s[2] == 'UT')         # 8

BY_SLUG = {s[0]: s for s in STATES_AND_UTS}


def normalise(text):
    """Lower-case, turn '&' into 'and', remove punctuation and extra spaces."""
    text = str(text).lower().replace('&', ' and ')
    cleaned = ''.join(ch if ch.isalnum() or ch.isspace() else ' ' for ch in text)
    return ' '.join(cleaned.split())


def _build_lookup():
    lookup = {}
    for slug, name, _type, code, aliases in STATES_AND_UTS:
        for variant in [name, slug.replace('-', ' '), *aliases]:
            lookup.setdefault(normalise(variant), slug)
    return lookup


NAME_LOOKUP = _build_lookup()


def slug_for_name(name):
    """Return the slug for a state name or alternative name, or None if unknown."""
    return NAME_LOOKUP.get(normalise(name))
