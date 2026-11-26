"""
Search terms used to find a real photograph on Wikimedia Commons for each record.

Each record has one or more searches, tried in order. They are chosen so that
different records get different photos (for example, the Rajasthan state photo
is Jaisalmer Fort, because Hawa Mahal already has its own monument record).
Records that are not listed here are searched by their name.
"""

HERO_QUERIES = ['Amer Fort Jaipur', 'Amber Fort Jaipur Rajasthan']

STATES = {
    'Andhra Pradesh': ['Tirumala Venkateswara Temple', 'Araku Valley'],
    'Arunachal Pradesh': ['Tawang Monastery', 'Tawang Arunachal Pradesh'],
    'Assam': ['Kaziranga National Park rhinoceros', 'Assam tea garden'],
    'Bihar': ['Mahabodhi Temple Bodh Gaya', 'Mahabodhi Temple'],
    'Chhattisgarh': ['Chitrakote Falls', 'Chitrakoot waterfall Bastar'],
    'Goa': ['Basilica of Bom Jesus Goa', 'Goa beach'],
    'Gujarat': ['Rann of Kutch white desert', 'Rani ki vav Patan'],
    'Haryana': ['Pinjore Gardens', 'Brahma Sarovar Kurukshetra'],
    'Himachal Pradesh': ['Spiti Valley', 'Key Monastery Spiti'],
    'Jharkhand': ['Hundru Falls', 'Dassam Falls'],
    'Karnataka': ['Mysore Palace', 'Mysore Palace illuminated'],
    'Kerala': ['Kerala backwaters houseboat', 'Alappuzha backwaters'],
    'Madhya Pradesh': ['Khajuraho temple', 'Sanchi Stupa'],
    'Maharashtra': ['Gateway of India Mumbai', 'Chhatrapati Shivaji Terminus'],
    'Manipur': ['Loktak Lake', 'Loktak Lake phumdis'],
    'Meghalaya': ['Living root bridge Meghalaya', 'Double decker root bridge'],
    'Mizoram': ['Aizawl city', 'Mizoram hills'],
    'Nagaland': ['Hornbill Festival Nagaland', 'Kohima Nagaland'],
    'Odisha': ['Jagannath Temple Puri', 'Lingaraj Temple Bhubaneswar'],
    'Punjab': ['Golden Temple Amritsar', 'Harmandir Sahib'],
    'Rajasthan': ['Jaisalmer Fort', 'Mehrangarh Fort'],
    'Sikkim': ['Kangchenjunga Sikkim', 'Rumtek Monastery'],
    'Tamil Nadu': ['Meenakshi Amman Temple gopuram', 'Brihadeeswarar Temple'],
    'Telangana': ['Charminar Hyderabad', 'Golconda Fort'],
    'Tripura': ['Ujjayanta Palace', 'Neermahal Tripura'],
    'Uttar Pradesh': ['Varanasi ghats', 'Dashashwamedh Ghat Varanasi'],
    'Uttarakhand': ['Kedarnath Temple', 'Valley of Flowers National Park'],
    'West Bengal': ['Victoria Memorial Kolkata', 'Howrah Bridge'],
    'Andaman and Nicobar Islands': ['Radhanagar Beach Havelock', 'Cellular Jail Port Blair'],
    'Chandigarh': ['Rock Garden Chandigarh', 'Sukhna Lake Chandigarh'],
    'Dadra and Nagar Haveli and Daman and Diu': ['Diu Fort', 'Moti Daman Fort'],
    'Delhi': ["Humayun's Tomb", 'Humayun Tomb Delhi'],
    'Jammu and Kashmir': ['Dal Lake shikara', 'Dal Lake Srinagar'],
    'Ladakh': ['Pangong Tso', 'Thiksey Monastery'],
    'Lakshadweep': ['Agatti Island Lakshadweep', 'Lakshadweep lagoon'],
    'Puducherry': ['Promenade Beach Puducherry', 'Matrimandir Auroville'],
}

FESTIVALS = {
    'Diwali': ['Diwali diyas', 'Diwali lamps'],
    'Holi': ['Holi festival colours', 'Holi celebration India'],
    'Durga Puja': ['Durga Puja pandal Kolkata', 'Durga Puja idol'],
    'Onam': ['Onam pookalam', 'Onam sadya'],
    'Pongal': ['Pongal festival pot', 'Pongal Tamil Nadu celebration'],
    'Baisakhi': ['Vaisakhi celebration', 'Baisakhi Punjab'],
    'Eid ul-Fitr': ['Eid prayer Jama Masjid Delhi', 'Eid al-Fitr India prayer'],
    'Christmas': ['Christmas church Goa', 'Christmas star lantern Kerala'],
    'Ganesh Chaturthi': ['Ganesh Chaturthi idol', 'Ganeshotsav Mumbai'],
    'Navratri': ['Navratri garba', 'Navratri celebration Gujarat'],
    'Bihu': ['Bihu dance Assam', 'Rongali Bihu'],
    'Rath Yatra': ['Rath Yatra Puri', 'Puri Ratha Yatra chariot'],
}

CULTURE = {
    'Bharatanatyam': ['Bharatanatyam dancer', 'Bharatanatyam performance'],
    'Kathak': ['Kathak dancer', 'Kathak performance'],
    'Kathakali': ['Kathakali performer', 'Kathakali'],
    'Bhangra': ['Bhangra dance', 'Bhangra performance'],
    'Garba': ['Garba dance', 'Garba Navratri dancers'],
    'Odissi': ['Odissi dancer', 'Odissi dance'],
    'Sattriya': ['Sattriya dance', 'Sattriya dancer'],
    'Madhubani Painting': ['Madhubani painting', 'Mithila painting'],
    'Warli Art': ['Warli painting', 'Warli art'],
    'Pattachitra': ['Pattachitra painting', 'Pattachitra Odisha'],
    'Carnatic Music': ['Carnatic music concert', 'Veena Carnatic'],
    'Baul Music': ['Baul singer', 'Baul ektara'],
    'Indian Handicrafts': ['Indian handicrafts market', 'Dilli Haat handicrafts'],
    'Blue Pottery': ['Jaipur blue pottery', 'Blue pottery Jaipur'],
    'Bandhani': ['Bandhani tie dye', 'Bandhani fabric'],
}

FOOD = {
    'Dal Baati Churma': ['Dal Baati Churma', 'Dal Baati'],
    'Appam with Stew': ['Appam stew', 'Appam Kerala'],
    'Rasgulla': ['Rasgulla', 'Rosogolla'],
    'Sarson da Saag and Makki di Roti': ['Sarson da saag makki di roti', 'Sarson da saag'],
    'Dhokla': ['Dhokla', 'Khaman dhokla'],
    'Idli Sambar': ['Idli sambar', 'Idli'],
    'Vada Pav': ['Vada pav', 'Vada pav Mumbai'],
    'Dalma': ['Dalma Odia food', 'Dalma dish'],
    'Galouti Kebab': ['Galouti kebab', 'Lucknow kebab'],
    'Masor Tenga': ['Masor tenga', 'Assamese fish curry'],
    'Masala Dosa': ['Masala dosa', 'Dosa'],
    'Litti Chokha': ['Litti chokha', 'Litti'],
    'Hyderabadi Biryani': ['Hyderabadi biryani', 'Biryani Hyderabad'],
    'Rogan Josh': ['Rogan josh', 'Kashmiri rogan josh'],
}

MONUMENTS = {
    'Taj Mahal': ['Taj Mahal', 'Taj Mahal Agra'],
    'Red Fort': ['Red Fort Delhi', 'Lal Qila Delhi'],
    'Qutub Minar': ['Qutub Minar', 'Qutb Minar'],
    'Hawa Mahal': ['Hawa Mahal Jaipur', 'Hawa Mahal'],
    'Konark Sun Temple': ['Konark Sun Temple', 'Konark wheel'],
    'India Gate': ['India Gate New Delhi', 'India Gate'],
    'Ajanta and Ellora Caves': ['Kailasa temple Ellora', 'Ajanta caves'],
    'Hampi': ['Vittala Temple Hampi stone chariot', 'Hampi ruins'],
}

BY_FOLDER = {
    'states': STATES,
    'festivals': FESTIVALS,
    'culture': CULTURE,
    'food': FOOD,
    'monuments': MONUMENTS,
}

# Words added when a record has no curated search terms
DEFAULT_SUFFIX = {
    'states': 'India',
    'festivals': 'festival India',
    'culture': 'India',
    'food': 'Indian food',
    'monuments': 'India',
}


def queries_for(folder, name):
    curated = BY_FOLDER.get(folder, {}).get(name)
    if curated:
        return curated
    return [f'{name} {DEFAULT_SUFFIX.get(folder, "India")}', name]
