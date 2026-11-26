"""
Sample data for Bharat Heritage Hub.

This file only contains plain Python lists/dictionaries. The management
command `python manage.py load_sample_data` reads them and saves them into
the database. Feel free to edit or add entries here.

For festivals, cultural items, food and monuments, the "state" value is the
*name* of a State from the STATES list (or None if it is pan-Indian).
"""

STATES = [
    {
        'name': 'Rajasthan',
        'capital': 'Jaipur',
        'region': 'North',
        'description': (
            'The Land of Kings is famous for its golden Thar Desert, majestic forts and '
            'colourful palaces. Rajput valour, vibrant turbans, folk music of the Manganiyars '
            'and camel fairs make Rajasthan one of the most culturally rich states of India.'
        ),
        'famous_food': 'Dal Baati Churma, Gatte ki Sabzi, Laal Maas, Ghevar',
        'famous_festivals': 'Teej, Gangaur, Pushkar Camel Fair, Desert Festival',
        'traditions': 'Ghoomar dance, Puppetry (Kathputli), Block printing, Blue pottery, Folk music',
    },
    {
        'name': 'Kerala',
        'capital': 'Thiruvananthapuram',
        'region': 'South',
        'description': (
            "Known as God's Own Country, Kerala is a land of backwaters, coconut groves and "
            'spice plantations. It is the home of Kathakali, Ayurveda, snake-boat races and '
            'the martial art Kalaripayattu.'
        ),
        'famous_food': 'Appam with Stew, Sadya, Puttu and Kadala, Kerala Fish Curry',
        'famous_festivals': 'Onam, Vishu, Thrissur Pooram',
        'traditions': 'Kathakali, Mohiniyattam, Kalaripayattu, Vallam Kali (boat race), Ayurveda',
    },
    {
        'name': 'West Bengal',
        'capital': 'Kolkata',
        'region': 'East',
        'description': (
            'West Bengal is celebrated as the cultural capital of India, the land of '
            'Rabindranath Tagore, Satyajit Ray and Swami Vivekananda. Literature, music, '
            'theatre and its love for sweets define Bengali life.'
        ),
        'famous_food': 'Rasgulla, Mishti Doi, Machher Jhol, Sandesh',
        'famous_festivals': 'Durga Puja, Kali Puja, Poila Baisakh',
        'traditions': 'Rabindra Sangeet, Baul music, Kantha embroidery, Terracotta art, Jatra theatre',
    },
    {
        'name': 'Punjab',
        'capital': 'Chandigarh',
        'region': 'North',
        'description': (
            'Punjab, the Land of Five Rivers, is known for its fertile fields, warm hospitality '
            'and energetic folk culture. The Golden Temple in Amritsar is the holiest shrine '
            'of Sikhism and its langar feeds thousands every day.'
        ),
        'famous_food': 'Sarson da Saag, Makki di Roti, Amritsari Kulcha, Lassi',
        'famous_festivals': 'Baisakhi, Lohri, Gurpurab',
        'traditions': 'Bhangra, Giddha, Phulkari embroidery, Langar (community kitchen)',
    },
    {
        'name': 'Gujarat',
        'capital': 'Gandhinagar',
        'region': 'West',
        'description': (
            'Gujarat is the birthplace of Mahatma Gandhi and a land of traders, textiles and '
            'colourful festivals. From the white salt desert of Kutch to the Gir lions, it '
            'blends natural wonders with rich handicraft traditions.'
        ),
        'famous_food': 'Dhokla, Thepla, Undhiyu, Khandvi',
        'famous_festivals': 'Navratri, Uttarayan (Kite Festival), Rann Utsav',
        'traditions': 'Garba, Dandiya Raas, Bandhani tie-dye, Patola weaving',
    },
    {
        'name': 'Tamil Nadu',
        'capital': 'Chennai',
        'region': 'South',
        'description': (
            'Tamil Nadu carries one of the oldest living classical languages and a 2,000-year '
            'literary tradition. Towering Dravidian temple gopurams, Carnatic music and '
            'Bharatanatyam are at the heart of its culture.'
        ),
        'famous_food': 'Idli, Dosa, Sambar, Chettinad Chicken, Pongal',
        'famous_festivals': 'Pongal, Tamil New Year (Puthandu), Karthigai Deepam',
        'traditions': 'Bharatanatyam, Carnatic music, Kolam (rangoli), Kanchipuram silk weaving',
    },
    {
        'name': 'Maharashtra',
        'capital': 'Mumbai',
        'region': 'West',
        'description': (
            'Maharashtra combines the energy of Mumbai with the heritage of the Maratha empire '
            'and its hill forts. The Ajanta and Ellora caves, Lavani dance and the grand '
            'Ganesh Chaturthi celebrations are its cultural highlights.'
        ),
        'famous_food': 'Vada Pav, Puran Poli, Misal Pav, Modak',
        'famous_festivals': 'Ganesh Chaturthi, Gudi Padwa, Pandharpur Wari',
        'traditions': 'Lavani dance, Warli painting, Paithani sarees, Wari pilgrimage',
    },
    {
        'name': 'Odisha',
        'capital': 'Bhubaneswar',
        'region': 'East',
        'description': (
            'Odisha is a land of ancient temples, golden beaches and fine craftsmanship. The '
            'Jagannath Temple at Puri, the Konark Sun Temple and the graceful Odissi dance '
            'reflect its deep spiritual and artistic heritage.'
        ),
        'famous_food': 'Dalma, Pakhala Bhata, Chhena Poda, Rasabali',
        'famous_festivals': 'Rath Yatra, Raja Parba, Durga Puja',
        'traditions': 'Odissi dance, Pattachitra painting, Silver filigree, Sambalpuri weaving',
    },
    {
        'name': 'Uttar Pradesh',
        'capital': 'Lucknow',
        'region': 'North',
        'description': (
            'Uttar Pradesh is home to the Taj Mahal, the holy city of Varanasi and the '
            'Braj region of Lord Krishna. Its Ganga-Jamuni tehzeeb, Awadhi cuisine and Kathak '
            'dance represent a rich blend of cultures.'
        ),
        'famous_food': 'Galouti Kebab, Bedmi Puri, Petha, Tehri',
        'famous_festivals': 'Holi of Braj, Kumbh Mela, Dev Deepawali',
        'traditions': 'Kathak, Chikankari embroidery, Banarasi silk, Ganga Aarti',
    },
    {
        'name': 'Assam',
        'capital': 'Dispur',
        'region': 'Northeast',
        'description': (
            'Assam, the gateway to Northeast India, is known for its tea gardens, the mighty '
            'Brahmaputra river and the one-horned rhinoceros of Kaziranga. Its Bihu festivals '
            'and silk weaving are loved across India.'
        ),
        'famous_food': 'Masor Tenga, Pitha, Khar, Assam Tea',
        'famous_festivals': 'Bihu, Ambubachi Mela, Me-Dam-Me-Phi',
        'traditions': 'Bihu dance, Sattriya dance, Muga silk weaving, Gamosa',
    },
    {
        'name': 'Karnataka',
        'capital': 'Bengaluru',
        'region': 'South',
        'description': (
            'Karnataka blends ancient empires with a modern tech hub. The ruins of Hampi, the '
            'Mysore Palace and the Hoysala temples of Belur and Halebidu tell stories of '
            'great dynasties, while Yakshagana keeps folk theatre alive.'
        ),
        'famous_food': 'Masala Dosa, Bisi Bele Bath, Mysore Pak, Ragi Mudde',
        'famous_festivals': 'Mysuru Dasara, Ugadi, Kambala',
        'traditions': 'Yakshagana, Mysore painting, Channapatna toys, Sandalwood carving',
    },
    {
        'name': 'Bihar',
        'capital': 'Patna',
        'region': 'East',
        'description': (
            'Bihar is the land where Buddhism and Jainism flourished and where the ancient '
            'university of Nalanda once stood. Bodh Gaya, Madhubani art and the Chhath '
            'festival make Bihar a treasure of Indian heritage.'
        ),
        'famous_food': 'Litti Chokha, Thekua, Sattu Paratha, Khaja',
        'famous_festivals': 'Chhath Puja, Sonepur Mela, Sama Chakeva',
        'traditions': 'Madhubani painting, Sikki grass craft, Bhojpuri folk songs',
    },
]


# ---------------------------------------------------------------------------
# Extra details for the 12 states above (used by the state page, map panel
# and chatbot). Keys must match the 'name' of a state in STATES.
# ---------------------------------------------------------------------------
STATE_EXTRAS = {
    'Rajasthan': {
        'location': 'North-western India, on the border with Pakistan; India\'s largest state by area, covering much of the Thar Desert.',
        'history': 'Rajasthan was ruled for centuries by Rajput clans such as the Sisodias of Mewar, the Rathores of Marwar and the Kachwahas of Amber, who built most of its forts and palaces. The princely states were merged after Independence to form Rajasthan in 1949, and its present boundaries were set in 1956.',
        'culture': 'Colourful turbans and lehenga-choli, the desert folk music of the Manganiyars and Langas, puppet shows and grand havelis define Rajasthani culture.',
        'dance_forms': 'Ghoomar, Kalbelia, Bhavai, Chari',
        'art_forms': 'Blue Pottery, Miniature Painting, Block Printing, Bandhani',
        'attractions': 'Amer Fort, Hawa Mahal, Jaisalmer Fort, Mehrangarh Fort, City Palace Udaipur, Pushkar',
    },
    'Kerala': {
        'location': 'South-western coast of India, between the Arabian Sea and the Western Ghats.',
        'history': 'Kerala was home to the Chera dynasty and traded spices with Romans, Arabs and Chinese for over two thousand years. Vasco da Gama landed near Kozhikode in 1498. The state was formed in 1956 by joining Travancore-Cochin with the Malabar region.',
        'culture': 'Kerala is known for Ayurveda, Kalaripayattu, temple festivals with decorated elephants, the Malayalam language and very high literacy.',
        'dance_forms': 'Kathakali, Mohiniyattam, Theyyam, Thiruvathirakali',
        'art_forms': 'Kerala Mural Painting, Coir Craft, Kathakali Masks, Aranmula Kannadi (metal mirror)',
        'attractions': 'Alappuzha Backwaters, Munnar, Fort Kochi, Padmanabhaswamy Temple, Kovalam',
    },
    'West Bengal': {
        'location': 'Eastern India, stretching from the Himalayas in the north to the Bay of Bengal in the south.',
        'history': 'Bengal was ruled by the Pala and Sena dynasties and later by Sultans and Nawabs. Kolkata (Calcutta) was the capital of British India until 1911 and the centre of the Bengal Renaissance. Bengal was partitioned in 1947 and its western part became West Bengal.',
        'culture': 'Bengali culture is famous for literature, music, cinema, theatre, adda (long conversations) and a love of fish and sweets.',
        'dance_forms': 'Gaudiya Nritya, Purulia Chhau, Rabindra Nritya, Baul performance',
        'art_forms': 'Kantha Embroidery, Terracotta Art, Kalighat Painting, Dokra Metal Craft',
        'attractions': 'Victoria Memorial, Howrah Bridge, Darjeeling, Sundarbans, Bishnupur Temples, Shantiniketan',
    },
    'Punjab': {
        'location': 'North-western India, on the border with Pakistan, in the fertile Indus plain.',
        'history': 'Punjab was part of the Indus Valley Civilisation and later the heart of the Sikh Empire under Maharaja Ranjit Singh (1799-1849). The region was divided between India and Pakistan in 1947, and modern Punjab took its present shape in 1966.',
        'culture': 'Punjabi culture is known for warm hospitality, the Sikh tradition of seva and langar, energetic folk music and farming; Punjab is called the granary of India.',
        'dance_forms': 'Bhangra, Giddha, Jhumar, Malwai Giddha',
        'art_forms': 'Phulkari Embroidery, Punjabi Jutti, Wood Inlay Work',
        'attractions': 'Golden Temple (Harmandir Sahib), Jallianwala Bagh, Wagah Border, Anandpur Sahib, Qila Mubarak',
    },
    'Gujarat': {
        'location': 'Western India, with the longest coastline of any Indian state, along the Arabian Sea.',
        'history': 'Gujarat has Indus Valley sites such as Dholavira and Lothal. It was ruled by the Solankis, the Gujarat Sultanate and the Mughals, and was always a major trading region. Gujarat was created in 1960 when Bombay State was divided.',
        'culture': 'Gujarati culture is known for trade and enterprise, vegetarian cuisine, colourful textiles and the nine nights of Navratri Garba.',
        'dance_forms': 'Garba, Dandiya Raas, Tippani, Padhar',
        'art_forms': 'Bandhani, Patola Silk, Rogan Painting, Kutch Embroidery',
        'attractions': 'Rann of Kutch, Somnath Temple, Gir National Park, Rani ki Vav, Statue of Unity, Dholavira',
    },
    'Tamil Nadu': {
        'location': 'South-eastern tip of the Indian peninsula, along the Bay of Bengal.',
        'history': 'Tamil Nadu was ruled by the Chola, Chera and Pandya dynasties and later by the Pallavas, Vijayanagara and the Nayaks. The Cholas built a maritime empire that reached South-East Asia. Madras State was renamed Tamil Nadu in 1969.',
        'culture': 'Tamil culture is known for its ancient language and Sangam literature, grand temples, Carnatic music, Bharatanatyam and Kanchipuram silk.',
        'dance_forms': 'Bharatanatyam, Karakattam, Kummi, Oyilattam',
        'art_forms': 'Tanjore Painting, Kanchipuram Silk Weaving, Bronze Icons, Kolam',
        'attractions': 'Meenakshi Temple, Brihadeeswarar Temple, Mahabalipuram, Ooty, Kanyakumari, Rameswaram',
    },
    'Maharashtra': {
        'location': 'Western and central India, along the Arabian Sea and across the Deccan Plateau.',
        'history': 'Maharashtra was ruled by the Satavahanas, Rashtrakutas and Yadavas. Chhatrapati Shivaji Maharaj founded the Maratha Empire in the 17th century, which became the strongest power in India in the 18th century. The state was formed in 1960.',
        'culture': 'Marathi culture is known for theatre, Lavani and Powada songs, the Wari pilgrimage to Pandharpur and grand Ganesh Chaturthi celebrations.',
        'dance_forms': 'Lavani, Koli Dance, Lezim, Dhangari Gaja',
        'art_forms': 'Warli Painting, Paithani Sarees, Kolhapuri Chappals, Himroo Weaving',
        'attractions': 'Ajanta and Ellora Caves, Gateway of India, Chhatrapati Shivaji Maharaj Terminus, Raigad Fort, Shirdi',
    },
    'Odisha': {
        'location': 'Eastern coast of India, along the Bay of Bengal.',
        'history': 'Odisha was ancient Kalinga, where Emperor Ashoka fought the Kalinga War around 261 BCE before embracing Buddhism. The Eastern Ganga dynasty built the Jagannath Temple and the Konark Sun Temple. Odisha became a separate province in 1936.',
        'culture': 'Odia culture centres on Lord Jagannath, temple architecture, Odissi music and dance, and fine handloom and silver work.',
        'dance_forms': 'Odissi, Gotipua, Mayurbhanj Chhau, Sambalpuri Dance',
        'art_forms': 'Pattachitra, Silver Filigree (Tarakasi), Sambalpuri Ikat, Pipili Applique Work',
        'attractions': 'Konark Sun Temple, Jagannath Temple Puri, Lingaraj Temple, Chilika Lake, Udayagiri and Khandagiri Caves',
    },
    'Uttar Pradesh': {
        'location': 'Northern India, in the fertile Ganga-Yamuna plain; India\'s most populous state.',
        'history': 'The region was the heart of ancient kingdoms such as Kosala and Kashi, and later of the Mughal Empire, with Agra as a capital. Lucknow was the seat of the Nawabs of Awadh. The state received the name Uttar Pradesh in 1950.',
        'culture': 'Uttar Pradesh is known for its Ganga-Jamuni tehzeeb, Hindustani classical music, Awadhi cuisine, the holy cities of Varanasi, Ayodhya and Mathura, and the Kumbh Mela at Prayagraj.',
        'dance_forms': 'Kathak, Raslila, Charkula, Nautanki (folk theatre)',
        'art_forms': 'Chikankari Embroidery, Banarasi Silk, Agra Marble Inlay, Moradabad Brassware',
        'attractions': 'Taj Mahal, Varanasi Ghats, Fatehpur Sikri, Sarnath, Agra Fort, Bara Imambara',
    },
    'Assam': {
        'location': 'North-eastern India, in the Brahmaputra and Barak valleys.',
        'history': 'Assam was ruled by the Ahom dynasty for about six centuries (1228-1826), who resisted Mughal invasions, most famously at the Battle of Saraighat in 1671. It came under British rule after the Treaty of Yandabo in 1826.',
        'culture': 'Assamese culture is known for Bihu, the teachings of Srimanta Sankardev and the Sattras, Muga silk, the gamosa and tea.',
        'dance_forms': 'Bihu, Sattriya, Bagurumba, Jhumur',
        'art_forms': 'Muga Silk Weaving, Bell-metal Craft, Majuli Mask Making, Cane and Bamboo Craft',
        'attractions': 'Kaziranga National Park, Kamakhya Temple, Majuli Island, Manas National Park, Sivasagar',
    },
    'Karnataka': {
        'location': 'South-western India, between the Arabian Sea coast and the Deccan Plateau.',
        'history': 'Karnataka was ruled by the Kadambas, Chalukyas, Rashtrakutas, Hoysalas and the Vijayanagara Empire, and later by the Wodeyars of Mysore and Tipu Sultan. Mysore State was renamed Karnataka in 1973.',
        'culture': 'Kannada culture is known for Yakshagana, Carnatic music, Mysuru Dasara, sandalwood and silk, and the technology hub of Bengaluru.',
        'dance_forms': 'Yakshagana, Dollu Kunitha, Kamsale, Bhuta Kola',
        'art_forms': 'Mysore Painting, Channapatna Toys, Bidriware, Mysore Silk',
        'attractions': 'Hampi, Mysore Palace, Belur and Halebidu, Badami Caves, Coorg, Gol Gumbaz',
    },
    'Bihar': {
        'location': 'Eastern India, in the plains of the river Ganga.',
        'history': 'Bihar was the centre of ancient Magadha, from where the Maurya and Gupta empires ruled much of India. Nalanda and Vikramashila were world-famous universities. The Buddha attained enlightenment at Bodh Gaya, and Mahavira was born near Vaishali.',
        'culture': 'Bihari culture is known for Chhath Puja, Madhubani art, Bhojpuri and Maithili folk songs, and simple, wholesome food such as litti chokha.',
        'dance_forms': 'Jhijhiya, Jat-Jatin, Bidesia (folk theatre), Paika',
        'art_forms': 'Madhubani Painting, Sikki Grass Craft, Manjusha Art, Tikuli Art',
        'attractions': 'Mahabodhi Temple, Nalanda Mahavihara, Rajgir, Vaishali, Patna Sahib Gurudwara',
    },
}


# ---------------------------------------------------------------------------
# The remaining 16 states and 8 union territories, so that every region on
# the India map has a record in the database.
# ---------------------------------------------------------------------------
MORE_STATES = [
    {
        'name': 'Andhra Pradesh', 'capital': 'Amaravati', 'region': 'South',
        'description': 'Andhra Pradesh lies on India\'s south-eastern coast and is famous for the Tirumala Venkateswara Temple, spicy cuisine, Kuchipudi dance and Kalamkari textiles.',
        'famous_food': 'Pesarattu, Gongura Pachadi, Pulihora, Bobbatlu',
        'famous_festivals': 'Sankranti, Ugadi, Tirupati Brahmotsavam',
        'traditions': 'Kuchipudi, Kalamkari, Kondapalli Toys, Burra Katha',
        'location': 'South-eastern India, along the Bay of Bengal.',
        'history': 'The region was ruled by the Satavahanas, the Eastern Chalukyas and the Kakatiyas, and later formed part of the Vijayanagara Empire. Andhra State was the first state formed on a linguistic basis, in 1953. Telangana was separated from it in 2014.',
        'culture': 'Telugu culture is known for Kuchipudi, Carnatic music (the saint-composer Tyagaraja wrote in Telugu), temple traditions and fiery food.',
        'dance_forms': 'Kuchipudi, Dhimsa, Veeranatyam, Burra Katha',
        'art_forms': 'Kalamkari, Kondapalli Toys, Etikoppaka Toys, Mangalagiri Handloom',
        'attractions': 'Tirumala Venkateswara Temple, Araku Valley, Borra Caves, Amaravati Stupa, Lepakshi Temple',
    },
    {
        'name': 'Arunachal Pradesh', 'capital': 'Itanagar', 'region': 'Northeast',
        'description': 'Arunachal Pradesh, the "Land of the Dawn-lit Mountains", is India\'s north-easternmost state, home to many tribal communities, Himalayan valleys and the Tawang Monastery.',
        'famous_food': 'Thukpa, Momos, Zan, Pika Pila',
        'famous_festivals': 'Losar, Solung, Dree, Nyokum',
        'traditions': 'Tribal weaving, Monpa masks, Bamboo and cane craft',
        'location': 'North-eastern India, bordering Bhutan, China and Myanmar.',
        'history': 'The region was home to many tribal societies and Buddhist Monpa communities. It was administered as the North-East Frontier Agency (NEFA), became the union territory of Arunachal Pradesh in 1972 and a full state in 1987.',
        'culture': 'More than 25 major tribes, such as the Adi, Nyishi, Apatani and Monpa, live here, each with its own language, dress and festivals.',
        'dance_forms': 'Aji Lamu, Ponung, Yak Dance, Wancho Dance',
        'art_forms': 'Thangka Painting, Handloom Weaving, Wood Carving, Cane and Bamboo Craft',
        'attractions': 'Tawang Monastery, Ziro Valley, Sela Pass, Namdapha National Park, Bomdila',
    },
    {
        'name': 'Chhattisgarh', 'capital': 'Raipur', 'region': 'Central',
        'description': 'Chhattisgarh in central India is rich in forests, waterfalls and tribal culture, and is known as the "Rice Bowl of India".',
        'famous_food': 'Chila, Fara, Bafauri, Aamat',
        'famous_festivals': 'Bastar Dussehra, Hareli, Pola, Madai',
        'traditions': 'Dhokra metal craft, Pandavani storytelling, Tribal festivals',
        'location': 'Central India, bordered by seven states.',
        'history': 'In ancient times the region was called Dakshina Kosala. It was ruled by the Kalachuris of Ratanpur and later by the Marathas. Chhattisgarh was carved out of Madhya Pradesh in 2000.',
        'culture': 'Chhattisgarh has a strong tribal heritage, the Pandavani style of Mahabharata storytelling made famous by Teejan Bai, and the 75-day Bastar Dussehra.',
        'dance_forms': 'Panthi, Raut Nacha, Karma, Suwa',
        'art_forms': 'Dhokra (Bell Metal), Bastar Wrought Iron, Kosa Silk, Terracotta',
        'attractions': 'Chitrakote Falls, Bhoramdeo Temple, Sirpur, Kanger Valley National Park, Barnawapara Sanctuary',
    },
    {
        'name': 'Goa', 'capital': 'Panaji', 'region': 'West',
        'description': 'Goa, India\'s smallest state by area, is famous for its beaches, Portuguese-era churches, carnival and Konkani culture.',
        'famous_food': 'Fish Curry Rice, Bebinca, Xacuti, Sorpotel',
        'famous_festivals': 'Goa Carnival, Shigmo, Feast of St. Francis Xavier, Sao Joao',
        'traditions': 'Mando music, Azulejo tiles, Konkani tiatr theatre',
        'location': 'Western coast of India, on the Konkan coast of the Arabian Sea.',
        'history': 'Goa was ruled by the Kadambas and later by the Bahmani and Bijapur Sultanates. The Portuguese captured it in 1510 and ruled for 451 years until it became part of India in 1961. Goa became a full state in 1987.',
        'culture': 'Goan culture blends Konkani and Portuguese influences in its music, food, festivals and colourful houses.',
        'dance_forms': 'Fugdi, Dekhni, Corridinho, Ghodemodni',
        'art_forms': 'Azulejo Tile Painting, Terracotta, Coconut Shell Craft, Kunbi Weaving',
        'attractions': 'Basilica of Bom Jesus, Se Cathedral, Fort Aguada, Dudhsagar Falls, Calangute Beach',
    },
    {
        'name': 'Haryana', 'capital': 'Chandigarh', 'region': 'North',
        'description': 'Haryana surrounds Delhi on three sides and is known for its farmers and wrestlers, the battlefield of Kurukshetra and the Surajkund crafts fair.',
        'famous_food': 'Bajra Khichdi, Kadhi Pakora, Besan Masala Roti, Churma',
        'famous_festivals': 'Teej, Baisakhi, Surajkund Crafts Mela, Gita Jayanti',
        'traditions': 'Saang folk theatre, Wrestling (kushti), Pottery',
        'location': 'Northern India, surrounding Delhi on three sides.',
        'history': 'Kurukshetra, the battlefield of the Mahabharata, is in Haryana, as is Panipat, where decisive battles were fought in 1526, 1556 and 1761. Haryana was separated from Punjab in 1966.',
        'culture': 'Haryanvi culture is rural and earthy, known for kushti wrestling, folk songs, Saang theatre and a strong farming tradition.',
        'dance_forms': 'Phag, Loor, Dhamal, Haryanvi Ghoomar',
        'art_forms': 'Phulkari, Pottery, Durrie Weaving',
        'attractions': 'Kurukshetra, Pinjore Gardens, Sultanpur Bird Sanctuary, Panipat, Surajkund',
    },
    {
        'name': 'Himachal Pradesh', 'capital': 'Shimla', 'region': 'North',
        'description': 'Himachal Pradesh, the "Land of the Gods", is a Himalayan state of snowy peaks, apple orchards, ancient temples and Buddhist monasteries.',
        'famous_food': 'Siddu, Chha Gosht, Dham, Madra',
        'famous_festivals': 'Kullu Dussehra, Losar, Minjar Mela, Lohri',
        'traditions': 'Kullu shawls, Pahari painting, Nati dance',
        'location': 'Northern India, in the western Himalayas.',
        'history': 'The hill states were ruled by local chiefs and later came under British influence; Shimla was the summer capital of British India. Himachal Pradesh became a union territory in 1950 and a full state in 1971.',
        'culture': 'Pahari culture is known for village deities (devtas), wooden temples, woollen shawls and caps, and peaceful mountain life.',
        'dance_forms': 'Nati, Chham, Dangi, Jhoori',
        'art_forms': 'Kangra Miniature Painting, Kullu Shawls, Chamba Rumal, Thangka Painting',
        'attractions': 'Shimla, Manali, Dharamshala and McLeod Ganj, Spiti Valley, Hadimba Temple, Key Monastery',
    },
    {
        'name': 'Jharkhand', 'capital': 'Ranchi', 'region': 'East',
        'description': 'Jharkhand, the "Land of Forests", is rich in minerals, waterfalls and the tribal traditions of the Santhal, Munda and Oraon communities.',
        'famous_food': 'Dhuska, Rugra, Thekua, Pittha',
        'famous_festivals': 'Sarhul, Karma, Sohrai, Tusu',
        'traditions': 'Sohrai and Khovar wall painting, Dokra craft, Chhau dance',
        'location': 'Eastern India, on the Chota Nagpur Plateau.',
        'history': 'The region was home to tribal kingdoms such as the Nagvanshis. Birsa Munda led the Ulgulan rebellion against British rule in the 1890s. Jharkhand was formed from southern Bihar in 2000.',
        'culture': 'Jharkhand\'s tribal culture celebrates nature, with festivals such as Sarhul (worship of the sal tree) and Karma.',
        'dance_forms': 'Seraikela Chhau, Paika, Jhumar, Santhali Dance',
        'art_forms': 'Sohrai Painting, Khovar Painting, Paitkar Painting, Dokra Metal Craft',
        'attractions': 'Hundru Falls, Betla National Park, Baidyanath Temple (Deoghar), Parasnath Hill, Netarhat',
    },
    {
        'name': 'Madhya Pradesh', 'capital': 'Bhopal', 'region': 'Central',
        'description': 'Madhya Pradesh, the "Heart of India", is home to the temples of Khajuraho, the Buddhist stupas of Sanchi, tiger reserves and rich tribal art.',
        'famous_food': 'Poha Jalebi, Bhutte ka Kees, Dal Bafla, Mawa Bati',
        'famous_festivals': 'Khajuraho Dance Festival, Bhagoria, Simhastha Kumbh (Ujjain), Lokrang',
        'traditions': 'Gond painting, Chanderi and Maheshwari weaving, Bhil art',
        'location': 'Central India; the second-largest state by area.',
        'history': 'Emperor Ashoka built the Great Stupa at Sanchi in the 3rd century BCE, and the Chandela dynasty built the Khajuraho temples around 950-1050 CE. The region was later ruled by the Paramaras, the Mughals and the Marathas. The present state was formed in 1956.',
        'culture': 'Madhya Pradesh has a rich mix of tribal cultures (Gond, Bhil, Baiga), the classical music tradition of Gwalior, and sacred cities such as Ujjain and Omkareshwar.',
        'dance_forms': 'Gaur Maria, Matki, Grida, Tertali',
        'art_forms': 'Gond Painting, Bhil Painting, Chanderi Silk, Maheshwari Weaving',
        'attractions': 'Khajuraho Temples, Sanchi Stupa, Bhimbetka Rock Shelters, Gwalior Fort, Kanha National Park, Mahakaleshwar Temple',
    },
    {
        'name': 'Manipur', 'capital': 'Imphal', 'region': 'Northeast',
        'description': 'Manipur, the "Jewel of India", is known for the graceful Manipuri dance, the floating islands of Loktak Lake and its love of sports such as polo.',
        'famous_food': 'Eromba, Chak-hao Kheer, Singju, Kangshoi',
        'famous_festivals': 'Yaoshang, Lai Haraoba, Ningol Chakouba, Sangai Festival',
        'traditions': 'Manipuri dance, Thang-Ta martial art, Polo',
        'location': 'North-eastern India, bordering Myanmar.',
        'history': 'Manipur was an independent kingdom for many centuries with its own royal chronicle, the Cheitharol Kumbaba. It merged with India in 1949, became a union territory in 1956 and a full state in 1972.',
        'culture': 'Meitei and many hill-tribe cultures live here; modern polo developed from the Manipuri game Sagol Kangjei, and women run the famous Ima Keithel market.',
        'dance_forms': 'Manipuri (Ras Lila), Pung Cholom, Thang-Ta, Lai Haraoba Dance',
        'art_forms': 'Handloom Weaving (Phanek), Longpi Black Pottery, Kauna Craft',
        'attractions': 'Loktak Lake, Keibul Lamjao National Park, Kangla Fort, Ima Keithel, Shree Govindajee Temple',
    },
    {
        'name': 'Meghalaya', 'capital': 'Shillong', 'region': 'Northeast',
        'description': 'Meghalaya, the "Abode of Clouds", is famous for living root bridges, waterfalls, caves and the matrilineal Khasi and Garo cultures.',
        'famous_food': 'Jadoh, Dohneiiong, Tungrymbai, Pukhlein',
        'famous_festivals': 'Wangala, Shad Suk Mynsiem, Nongkrem Dance Festival, Behdienkhlam',
        'traditions': 'Living root bridges, Matrilineal society, Cane and bamboo craft',
        'location': 'North-eastern India, on the Shillong Plateau, bordering Bangladesh.',
        'history': 'The Khasi, Jaintia and Garo hills had their own chiefdoms before British rule. Meghalaya was carved out of Assam as an autonomous state in 1970 and became a full state in 1972.',
        'culture': 'The Khasi, Jaintia and Garo communities follow a matrilineal system, in which the family name passes through the mother.',
        'dance_forms': 'Shad Suk Mynsiem, Wangala Dance, Nongkrem Dance, Laho',
        'art_forms': 'Cane and Bamboo Weaving, Eri (Ryndia) Silk, Wood Carving',
        'attractions': 'Living Root Bridges (Cherrapunji), Mawlynnong Village, Dawki River, Nohkalikai Falls, Mawsmai Cave',
    },
    {
        'name': 'Mizoram', 'capital': 'Aizawl', 'region': 'Northeast',
        'description': 'Mizoram is a hilly state of bamboo forests and blue hills, known for the Mizo people\'s close-knit community life and the Cheraw bamboo dance.',
        'famous_food': 'Bai, Vawksa Rep, Bamboo Shoot Curry, Sawhchiar',
        'famous_festivals': 'Chapchar Kut, Mim Kut, Pawl Kut, Christmas',
        'traditions': 'Cheraw bamboo dance, Puan weaving, Tlawmngaihna (selfless service)',
        'location': 'North-eastern India, between Bangladesh and Myanmar.',
        'history': 'The Mizo chiefdoms were annexed by the British in the 1890s. After a long insurgency, the Mizo Peace Accord of 1986 led to Mizoram becoming a full state in 1987.',
        'culture': 'Mizo life values tlawmngaihna, a code of selfless service to others; most Mizos are Christian and church choir music is very popular.',
        'dance_forms': 'Cheraw (Bamboo Dance), Khuallam, Chheih Lam, Sarlamkai',
        'art_forms': 'Puan Weaving, Cane and Bamboo Craft',
        'attractions': 'Phawngpui (Blue Mountain), Vantawng Falls, Reiek Peak, Dampa Tiger Reserve, Tam Dil Lake',
    },
    {
        'name': 'Nagaland', 'capital': 'Kohima', 'region': 'Northeast',
        'description': 'Nagaland is home to many Naga tribes and is famous for the Hornbill Festival, colourful shawls and warrior traditions.',
        'famous_food': 'Smoked Pork with Bamboo Shoot, Axone, Galho, Akini Chokibo',
        'famous_festivals': 'Hornbill Festival, Sekrenyi, Moatsu, Tuluni',
        'traditions': 'Naga shawls, Morung (youth dormitory), Wood carving',
        'location': 'North-eastern India, bordering Myanmar.',
        'history': 'The Naga tribes lived in independent village communities. During the Second World War, the Battle of Kohima (1944) stopped the Japanese advance into India. Nagaland became the 16th state of India in 1963.',
        'culture': 'Each Naga tribe, such as the Angami, Ao, Konyak and Sumi, has its own language, festivals and shawl designs.',
        'dance_forms': 'Zeliang Dance, War Dance, Chang Lo, Moyashai',
        'art_forms': 'Naga Shawl Weaving, Wood Carving, Bead Jewellery, Cane Craft',
        'attractions': 'Kohima War Cemetery, Kisama Heritage Village, Dzukou Valley, Khonoma Green Village, Mon',
    },
    {
        'name': 'Sikkim', 'capital': 'Gangtok', 'region': 'Northeast',
        'description': 'Sikkim is a small Himalayan state overlooked by Kangchenjunga, the world\'s third-highest mountain, and is famous for its monasteries and organic farming.',
        'famous_food': 'Momos, Thukpa, Phagshapa, Gundruk',
        'famous_festivals': 'Losar, Saga Dawa, Losoong, Pang Lhabsol',
        'traditions': 'Buddhist monasteries, Thangka painting, Organic farming',
        'location': 'North-eastern India, in the eastern Himalayas, bordering Nepal, Bhutan and China.',
        'history': 'The Namgyal dynasty ruled Sikkim as a Buddhist kingdom from 1642. It was a British and later an Indian protectorate, and became the 22nd state of India in 1975.',
        'culture': 'Sikkim blends Lepcha, Bhutia and Nepali cultures, and became India\'s first fully organic state in 2016.',
        'dance_forms': 'Cham (Mask Dance), Singhi Chham (Snow Lion Dance), Maruni, Tamang Selo',
        'art_forms': 'Thangka Painting, Carpet Weaving, Choktse (carved tables)',
        'attractions': 'Rumtek Monastery, Tsomgo Lake, Nathu La, Pelling, Yumthang Valley, Khangchendzonga National Park',
    },
    {
        'name': 'Telangana', 'capital': 'Hyderabad', 'region': 'South',
        'description': 'Telangana, India\'s youngest state, combines the Kakatiya heritage of Warangal with Hyderabad\'s Nizami culture, biryani and the Charminar.',
        'famous_food': 'Hyderabadi Biryani, Haleem, Sarva Pindi, Qubani ka Meetha',
        'famous_festivals': 'Bathukamma, Bonalu, Sammakka Saralamma Jatara',
        'traditions': 'Pochampally Ikat, Nirmal toys, Perini Shivatandavam',
        'location': 'South-central India, on the Deccan Plateau.',
        'history': 'The Kakatiya dynasty ruled from Warangal in the 12th-14th centuries. The Qutb Shahi dynasty founded Hyderabad in 1591, and the Nizams ruled the region until it joined India in 1948. Telangana became a separate state on 2 June 2014.',
        'culture': 'Telangana culture is known for the flower festival Bathukamma, Telugu and Deccani Urdu, Nizami cuisine and the Kakatiya temples.',
        'dance_forms': 'Perini Shivatandavam, Lambadi Dance, Gusadi, Bathukamma folk dance',
        'art_forms': 'Pochampally Ikat, Nirmal Painting, Cheriyal Scroll Painting, Gadwal Sarees',
        'attractions': 'Charminar, Golconda Fort, Ramappa Temple, Warangal Fort, Thousand Pillar Temple',
    },
    {
        'name': 'Tripura', 'capital': 'Agartala', 'region': 'Northeast',
        'description': 'Tripura is a small state almost surrounded by Bangladesh, known for the Ujjayanta Palace, the water palace Neermahal and fine bamboo craft.',
        'famous_food': 'Mui Borok, Chakhwi, Wahan Mosdeng, Gudok',
        'famous_festivals': 'Kharchi Puja, Garia Puja, Ker Puja, Durga Puja',
        'traditions': 'Bamboo and cane craft, Hojagiri dance, Risa weaving',
        'location': 'North-eastern India, bordered by Bangladesh on three sides.',
        'history': 'Tripura was ruled for centuries by the Manikya dynasty. It merged with India in 1949, became a union territory in 1956 and a full state in 1972.',
        'culture': 'Tripura has a mix of Bengali and indigenous Tripuri cultures; Tripuri women weave the colourful risa cloth.',
        'dance_forms': 'Hojagiri, Garia Dance, Lebang Boomani, Mamita',
        'art_forms': 'Bamboo and Cane Craft, Risa Weaving, Wood Carving',
        'attractions': 'Ujjayanta Palace, Neermahal, Unakoti Rock Carvings, Tripura Sundari Temple, Sepahijala Sanctuary',
    },
    {
        'name': 'Uttarakhand', 'capital': 'Dehradun (winter), Gairsain (summer)', 'region': 'North',
        'description': 'Uttarakhand, "Devbhumi" or the Land of the Gods, is home to the Char Dham pilgrimage, Himalayan peaks, the source of the Ganga and Jim Corbett National Park.',
        'famous_food': 'Aloo ke Gutke, Kafuli, Bal Mithai, Bhatt ki Churkani',
        'famous_festivals': 'Kumbh Mela (Haridwar), Phool Dei, Harela, Nanda Devi Raj Jat',
        'traditions': 'Aipan art, Ringal bamboo craft, Garhwali and Kumaoni folk music',
        'location': 'Northern India, in the central Himalayas, bordering China and Nepal.',
        'history': 'The region was ruled by the Katyuri and Chand dynasties in Kumaon and the Parmar dynasty in Garhwal, and later by the Gorkhas and the British. Uttarakhand was formed from Uttar Pradesh in 2000.',
        'culture': 'Garhwali and Kumaoni cultures centre on mountain deities, the Chipko movement to protect trees, and pilgrim towns such as Haridwar and Rishikesh.',
        'dance_forms': 'Langvir Nritya, Choliya, Jhora, Chhapeli',
        'art_forms': 'Aipan Art, Ringal Craft, Likhai Wood Carving, Tamta Copper Work',
        'attractions': 'Kedarnath Temple, Badrinath Temple, Rishikesh, Har Ki Pauri (Haridwar), Valley of Flowers, Jim Corbett National Park',
    },
    # ---------------- Union Territories ----------------
    {
        'name': 'Andaman and Nicobar Islands', 'capital': 'Sri Vijaya Puram (formerly Port Blair)', 'region': 'South',
        'description': 'The Andaman and Nicobar Islands are a chain of hundreds of islands in the Bay of Bengal, known for coral reefs, white beaches, rainforests and the historic Cellular Jail.',
        'famous_food': 'Fish Curry, Coconut Prawn Curry, Grilled Lobster, Fish Tikka',
        'famous_festivals': 'Island Tourism Festival, Subhash Mela, Beach Festival',
        'traditions': 'Shell craft, Cane craft, Indigenous tribal heritage',
        'location': 'Bay of Bengal, about 1,200 km east of mainland India; India\'s southernmost point, Indira Point, is on Great Nicobar.',
        'history': 'The islands are home to indigenous peoples such as the Great Andamanese, Onge, Jarawa and Sentinelese. The British completed the Cellular Jail at Port Blair in 1906, where many freedom fighters were imprisoned. Netaji Subhas Chandra Bose hoisted the Indian flag here in 1943.',
        'culture': 'Settlers from all over India live alongside protected indigenous tribes; Hindi, Bengali and Tamil are widely spoken.',
        'dance_forms': 'Nicobarese Dance',
        'art_forms': 'Shell Craft, Cane and Bamboo Craft, Wood Craft',
        'attractions': 'Cellular Jail, Radhanagar Beach (Swaraj Dweep), Ross Island, Shaheed Dweep (Neil Island), Mahatma Gandhi Marine National Park',
    },
    {
        'name': 'Chandigarh', 'capital': 'Chandigarh', 'region': 'North',
        'description': 'Chandigarh is a planned city designed by Le Corbusier and the shared capital of Punjab and Haryana; it is famous for its Rock Garden and modern architecture.',
        'famous_food': 'Chole Bhature, Amritsari Kulcha, Butter Chicken, Lassi',
        'famous_festivals': 'Rose Festival, Teej Festival, Chandigarh Carnival, Baisakhi',
        'traditions': 'Modernist architecture, Rock Garden art, Punjabi culture',
        'location': 'Northern India, at the foothills of the Shivalik range, surrounded by Punjab and Haryana.',
        'history': 'After Partition, Lahore went to Pakistan, so a new capital was built for Punjab. Designed by Le Corbusier in the 1950s, Chandigarh became a union territory in 1966. Its Capitol Complex is part of a UNESCO World Heritage Site inscribed in 2016.',
        'culture': 'Chandigarh is known for its orderly sectors and gardens, Punjabi and Haryanvi culture and lively student life.',
        'dance_forms': 'Bhangra, Giddha',
        'art_forms': 'Nek Chand\'s Rock Garden sculptures, Modernist architecture',
        'attractions': 'Rock Garden, Sukhna Lake, Capitol Complex, Rose Garden, Open Hand Monument',
    },
    {
        'name': 'Dadra and Nagar Haveli and Daman and Diu', 'capital': 'Daman', 'region': 'West',
        'description': 'Dadra and Nagar Haveli and Daman and Diu is a union territory formed in 2020 by merging two former Portuguese territories on India\'s west coast, known for forts, churches, beaches and tribal culture.',
        'famous_food': 'Fish Curry, Bebinca, Dhokla, Ubadiyu',
        'famous_festivals': 'Tarpa Festival, Navratri, Diwali, Christmas',
        'traditions': 'Tarpa dance, Warli art, Portuguese architecture',
        'location': 'Western India: Dadra and Nagar Haveli lies between Gujarat and Maharashtra, Daman is on the Gujarat coast, and Diu is an island off the Saurashtra coast.',
        'history': 'Daman, Diu and Dadra and Nagar Haveli were Portuguese possessions for over 400 years. Dadra and Nagar Haveli was freed in 1954 and Daman and Diu in 1961. The two union territories were merged on 26 January 2020.',
        'culture': 'The culture mixes Gujarati, Warli and other tribal traditions with Portuguese influences seen in its churches and forts.',
        'dance_forms': 'Tarpa Dance, Garba',
        'art_forms': 'Warli Painting, Bamboo Craft',
        'attractions': 'Diu Fort, Naida Caves, Moti Daman Fort, Bom Jesus Church (Daman), Vanganga Lake',
    },
    {
        'name': 'Delhi', 'capital': 'New Delhi', 'region': 'North',
        'description': 'Delhi, India\'s capital, has been the seat of many empires; its Mughal monuments, the bustling lanes of Chandni Chowk and the wide avenues of New Delhi tell the story of a thousand years.',
        'famous_food': 'Chole Bhature, Butter Chicken, Parathas, Chaat',
        'famous_festivals': 'Diwali, Holi, Eid, Republic Day Parade, Qutub Festival',
        'traditions': 'Sufi qawwali at Nizamuddin, Mughlai cuisine, Chandni Chowk bazaars',
        'location': 'Northern India, on the banks of the Yamuna, surrounded by Haryana and Uttar Pradesh.',
        'history': 'Delhi has been rebuilt many times: by the Tomars, the Delhi Sultanate and the Mughals, who built Shahjahanabad (Old Delhi). The British moved their capital here in 1911, and New Delhi was inaugurated in 1931.',
        'culture': 'Delhi blends Mughal, Punjabi and pan-Indian influences in its food, language, markets and festivals.',
        'dance_forms': 'Kathak, Qawwali',
        'art_forms': 'Zari-Zardozi Embroidery, Meenakari, Miniature Painting',
        'attractions': 'Red Fort, Qutub Minar, India Gate, Humayun\'s Tomb, Lotus Temple, Jama Masjid, Akshardham',
    },
    {
        'name': 'Jammu and Kashmir', 'capital': 'Srinagar (summer), Jammu (winter)', 'region': 'North',
        'description': 'Jammu and Kashmir is known for Dal Lake, Mughal gardens, snowy valleys, the Vaishno Devi shrine, pashmina shawls and Kashmiri cuisine.',
        'famous_food': 'Rogan Josh, Wazwan, Kahwa, Rajma Chawal',
        'famous_festivals': 'Tulip Festival, Navroz, Lohri, Eid',
        'traditions': 'Pashmina weaving, Papier-mache, Sufi music',
        'location': 'Northern India, in the western Himalayas.',
        'history': 'Kashmir was a centre of Hindu and Buddhist learning, and was later ruled by Sultans, the Mughals, the Afghans and the Sikhs. The Dogra dynasty ruled the princely state from 1846. In 2019 the state was reorganised into the union territories of Jammu and Kashmir, and Ladakh.',
        'culture': 'Kashmiri culture is known for Sufi traditions, the Wazwan feast, houseboats and shikaras, and fine handicrafts.',
        'dance_forms': 'Rouf, Kud, Dumhal, Bhand Pather (folk theatre)',
        'art_forms': 'Pashmina Shawls, Papier-mache, Kashmiri Carpets, Walnut Wood Carving',
        'attractions': 'Dal Lake, Gulmarg, Pahalgam, Shalimar Bagh, Vaishno Devi Temple, Sonamarg',
    },
    {
        'name': 'Ladakh', 'capital': 'Leh', 'region': 'North',
        'description': 'Ladakh, the "Land of High Passes", is a cold desert of dramatic mountains, turquoise lakes and ancient Buddhist monasteries.',
        'famous_food': 'Thukpa, Skyu, Butter Tea, Khambir',
        'famous_festivals': 'Hemis Tsechu, Losar, Sindhu Darshan, Ladakh Festival',
        'traditions': 'Monastic Cham dances, Pashmina, Thangka painting',
        'location': 'Northern India, in the trans-Himalaya between the Karakoram and the Great Himalayan ranges.',
        'history': 'Ladakh was a Buddhist kingdom under the Namgyal dynasty from the 15th century, on the trade routes to Tibet and Central Asia. It became part of the Dogra kingdom in the 1840s and a separate union territory on 31 October 2019.',
        'culture': 'Ladakhi culture is shaped by Tibetan Buddhism, monasteries (gompas), prayer flags and a way of life adapted to high altitude.',
        'dance_forms': 'Cham (Mask Dance), Jabro, Shondol',
        'art_forms': 'Thangka Painting, Pashmina Weaving, Carpet Weaving',
        'attractions': 'Pangong Tso, Hemis Monastery, Thiksey Monastery, Nubra Valley, Khardung La, Leh Palace',
    },
    {
        'name': 'Lakshadweep', 'capital': 'Kavaratti', 'region': 'South',
        'description': 'Lakshadweep is India\'s smallest union territory: a group of coral islands in the Arabian Sea with lagoons, coral reefs and coconut palms.',
        'famous_food': 'Tuna Curry, Mas Podichathu, Kilanji',
        'famous_festivals': 'Eid ul-Fitr, Milad-un-Nabi',
        'traditions': 'Kolkali dance, Coir making, Boat building',
        'location': 'Arabian Sea, roughly 200-440 km off the coast of Kerala.',
        'history': 'The islands were ruled by the Arakkal family (Ali Rajas) of Kannur and later the British. They became a union territory in 1956 and were named Lakshadweep in 1973.',
        'culture': 'Most islanders follow Islam and speak Malayalam (and Mahl on Minicoy); life revolves around fishing and coconut farming.',
        'dance_forms': 'Kolkali, Parichakali, Lava Dance (Minicoy)',
        'art_forms': 'Coir Craft, Boat Building, Coconut Shell Craft',
        'attractions': 'Agatti Island, Bangaram Island, Kavaratti Lagoon, Minicoy Lighthouse',
    },
    {
        'name': 'Puducherry', 'capital': 'Puducherry', 'region': 'South',
        'description': 'Puducherry, a former French territory, is known for its French Quarter, seaside promenade, the Sri Aurobindo Ashram and the international township of Auroville.',
        'famous_food': 'Creole Fish Curry, Kadugu Eral, Baguette and Croissant, Coconut Prawn Curry',
        'famous_festivals': 'Bastille Day, Pongal, Masi Magam, International Yoga Festival',
        'traditions': 'French colonial architecture, Auroville community, Handmade paper',
        'location': 'South-eastern coast of India; made up of four separate districts - Puducherry, Karaikal, Mahe and Yanam.',
        'history': 'Pondicherry was the capital of French India from the 17th century. It was transferred to India de facto in 1954 and formally in 1962, and its name was changed to Puducherry in 2006.',
        'culture': 'Tamil and French influences mix in its streets, food and festivals; Sri Aurobindo and Auroville make it a centre of spirituality.',
        'dance_forms': 'Bharatanatyam, Karagattam',
        'art_forms': 'Handmade Paper, Pottery, Terracotta',
        'attractions': 'Promenade Beach, French Quarter (White Town), Auroville and Matrimandir, Sri Aurobindo Ashram, Paradise Beach',
    },
]

# Final list used by the loader: the 12 original states (with extra details) + 24 more
STATES = [dict(s, **STATE_EXTRAS.get(s['name'], {})) for s in STATES] + MORE_STATES


FESTIVALS = [
    {
        'name': 'Diwali',
        'state': None,
        'region': 'All over India',
        'month': 'October / November',
        'description': (
            'Diwali, the Festival of Lights, is celebrated by lighting diyas, bursting '
            'crackers, drawing rangoli and sharing sweets with family and friends. Homes are '
            'cleaned and decorated and Goddess Lakshmi is worshipped.'
        ),
        'cultural_significance': (
            'Diwali symbolises the victory of light over darkness and good over evil. It marks '
            "Lord Rama's return to Ayodhya, and is also important for Jains, Sikhs (Bandi Chhor "
            'Divas) and many trading communities who begin their new financial year.'
        ),
    },
    {
        'name': 'Holi',
        'state': 'Uttar Pradesh',
        'region': 'North India, especially Mathura and Vrindavan (Braj)',
        'month': 'March',
        'description': (
            'Holi is the joyful Festival of Colours. People play with gulal and coloured water, '
            'sing folk songs and enjoy gujiya and thandai. The night before, a Holika bonfire '
            'is lit.'
        ),
        'cultural_significance': (
            "Holi celebrates the arrival of spring and the story of Prahlad's devotion and "
            "Holika's defeat. In Braj it is linked to the playful love of Radha and Krishna, "
            'and it is a day to forgive and renew friendships.'
        ),
    },
    {
        'name': 'Durga Puja',
        'state': 'West Bengal',
        'region': 'West Bengal, Odisha, Assam, Tripura and Bengali communities everywhere',
        'month': 'September / October',
        'description': (
            'Durga Puja is a grand ten-day celebration in which beautifully crafted idols of '
            'Goddess Durga are worshipped in artistic pandals. Music, dhunuchi dance, food '
            'stalls and cultural programmes fill the streets.'
        ),
        'cultural_significance': (
            "It celebrates Goddess Durga's victory over the demon Mahishasura. Durga Puja in "
            'Kolkata was inscribed on UNESCO\'s list of Intangible Cultural Heritage of '
            'Humanity in 2021.'
        ),
    },
    {
        'name': 'Onam',
        'state': 'Kerala',
        'region': 'Kerala',
        'month': 'August / September',
        'description': (
            'Onam is the harvest festival of Kerala, celebrated with flower carpets called '
            'pookalam, snake-boat races, Pulikali (tiger dance) and the grand vegetarian feast '
            'Onasadya served on banana leaves.'
        ),
        'cultural_significance': (
            'Onam welcomes the legendary King Mahabali, whose reign was a golden age of equality '
            'and prosperity. It is celebrated by all communities in Kerala as a symbol of unity.'
        ),
    },
    {
        'name': 'Pongal',
        'state': 'Tamil Nadu',
        'region': 'Tamil Nadu and Tamil communities worldwide',
        'month': 'January',
        'description': (
            'Pongal is a four-day harvest festival. Rice is boiled with milk and jaggery in new '
            'clay pots until it overflows, while people shout "Pongalo Pongal!". Homes are '
            'decorated with kolam and cattle are honoured on Mattu Pongal.'
        ),
        'cultural_significance': (
            'Pongal is a thanksgiving to the Sun God, nature and farm animals for a good harvest. '
            'It marks the beginning of the auspicious Tamil month of Thai.'
        ),
    },
    {
        'name': 'Baisakhi',
        'state': 'Punjab',
        'region': 'Punjab, Haryana and North India',
        'month': 'April',
        'description': (
            'Baisakhi (Vaisakhi) is celebrated with Bhangra and Giddha, fairs, processions and '
            'prayers at gurudwaras. Farmers celebrate the harvest of the rabi crop.'
        ),
        'cultural_significance': (
            'Baisakhi marks the harvest season and the solar new year. For Sikhs it is '
            'especially important because Guru Gobind Singh founded the Khalsa Panth on '
            'Baisakhi in 1699.'
        ),
    },
    {
        'name': 'Eid ul-Fitr',
        'state': None,
        'region': 'All over India',
        'month': 'Varies (Islamic calendar)',
        'description': (
            'Eid ul-Fitr marks the end of Ramzan, the month of fasting. The day begins with '
            'special prayers, followed by new clothes, visits to friends and family, and '
            'delicious sheer khurma and biryani.'
        ),
        'cultural_significance': (
            'Eid is a celebration of gratitude, charity (Zakat-ul-Fitr) and brotherhood. In '
            'India, neighbours of every faith join in, reflecting the country\'s shared culture.'
        ),
    },
    {
        'name': 'Christmas',
        'state': None,
        'region': 'All over India, especially Goa, Kerala and the Northeast',
        'month': 'December',
        'description': (
            'Christmas is celebrated with midnight mass, carols, decorated stars and trees, plum '
            'cakes and festive meals. Churches in Goa, Kerala and the Northeast light up '
            'beautifully.'
        ),
        'cultural_significance': (
            'Christmas celebrates the birth of Jesus Christ and spreads the message of love, '
            'peace and sharing. Indian Christmas blends local traditions such as Goan kuswar '
            'sweets and Kerala star lanterns.'
        ),
    },
    {
        'name': 'Ganesh Chaturthi',
        'state': 'Maharashtra',
        'region': 'Maharashtra, Goa, Karnataka, Telangana and beyond',
        'month': 'August / September',
        'description': (
            'Idols of Lord Ganesha are installed in homes and public pandals for up to ten days. '
            'Prayers, aarti, modaks and music fill the air, ending with a grand immersion '
            'procession (visarjan).'
        ),
        'cultural_significance': (
            'It celebrates the birth of Lord Ganesha, remover of obstacles. Lokmanya Tilak turned '
            'it into a public festival in the 1890s to unite people during the freedom struggle.'
        ),
    },
    {
        'name': 'Navratri',
        'state': 'Gujarat',
        'region': 'Gujarat and all over India',
        'month': 'September / October',
        'description': (
            'Navratri means "nine nights". Goddess Durga is worshipped in her nine forms, and in '
            'Gujarat people dance Garba and Dandiya Raas all night in colourful traditional '
            'dress.'
        ),
        'cultural_significance': (
            'Navratri celebrates divine feminine power and the victory of good over evil, '
            "ending with Dussehra. Gujarat's Garba was added to UNESCO's Intangible Cultural "
            'Heritage list in 2023.'
        ),
    },
    {
        'name': 'Bihu',
        'state': 'Assam',
        'region': 'Assam',
        'month': 'April (Rongali Bihu)',
        'description': (
            'Rongali Bihu welcomes the Assamese new year with Bihu dance, dhol and pepa music, '
            'feasts of pitha and gifts of the handwoven gamosa.'
        ),
        'cultural_significance': (
            'Bihu is linked to the agricultural cycle of Assam. There are three Bihus in a year '
            '(Rongali, Kongali and Bhogali) marking sowing, growth and harvest.'
        ),
    },
    {
        'name': 'Rath Yatra',
        'state': 'Odisha',
        'region': 'Puri, Odisha',
        'month': 'June / July',
        'description': (
            'Lord Jagannath, Balabhadra and Subhadra are taken out in huge wooden chariots that '
            'are pulled through the streets of Puri by lakhs of devotees.'
        ),
        'cultural_significance': (
            'Rath Yatra is one of the oldest chariot festivals in the world. It shows that God '
            'comes out to meet all devotees, without any distinction of caste or status.'
        ),
    },
]


CULTURAL_ITEMS = [
    # ---- Dance ----
    {
        'name': 'Bharatanatyam', 'category': 'Dance', 'state': 'Tamil Nadu',
        'description': (
            'One of the oldest classical dance forms of India, Bharatanatyam combines precise '
            'footwork, expressive hand gestures (mudras) and facial expressions (abhinaya) to '
            'tell stories from Hindu mythology.'
        ),
    },
    {
        'name': 'Kathak', 'category': 'Dance', 'state': 'Uttar Pradesh',
        'description': (
            'Kathak comes from "katha" (story). Known for rapid spins (chakkars), rhythmic '
            'footwork with ankle bells and graceful storytelling, it developed in temples and '
            'later in the Mughal courts.'
        ),
    },
    {
        'name': 'Kathakali', 'category': 'Dance', 'state': 'Kerala',
        'description': (
            'Kathakali is a dance-drama famous for its elaborate make-up, colourful costumes and '
            'large headgear. Performers enact stories from the Ramayana and Mahabharata through '
            'powerful eye and face movements.'
        ),
    },
    {
        'name': 'Bhangra', 'category': 'Dance', 'state': 'Punjab',
        'description': (
            'Bhangra is a high-energy folk dance of Punjab performed to the beat of the dhol. '
            'Originally danced by farmers to celebrate the harvest, it is now popular worldwide.'
        ),
    },
    {
        'name': 'Garba', 'category': 'Dance', 'state': 'Gujarat',
        'description': (
            'Garba is a circular devotional folk dance performed around a lamp or image of the '
            'Goddess during Navratri. Dancers clap and move in rhythmic circles symbolising the '
            'cycle of life.'
        ),
    },
    {
        'name': 'Odissi', 'category': 'Dance', 'state': 'Odisha',
        'description': (
            'Odissi is a classical dance from the temples of Odisha. Its signature tribhangi '
            'posture (three bends of the body) and fluid movements resemble the sculptures of '
            'Konark and Puri.'
        ),
    },
    {
        'name': 'Sattriya', 'category': 'Dance', 'state': 'Assam',
        'description': (
            'Sattriya was introduced in the 15th century by the saint Srimanta Sankardev in the '
            'monasteries (sattras) of Assam. It became one of the recognised classical dances of '
            'India in 2000.'
        ),
    },
    # ---- Art ----
    {
        'name': 'Madhubani Painting', 'category': 'Art', 'state': 'Bihar',
        'description': (
            'Madhubani (Mithila) painting is a folk art from Bihar made with natural colours, '
            'twigs and fingers. Bright patterns show gods, nature and wedding scenes, with no '
            'empty space left on the canvas.'
        ),
    },
    {
        'name': 'Warli Art', 'category': 'Art', 'state': 'Maharashtra',
        'description': (
            'Warli is a tribal art from the Sahyadri region of Maharashtra. Using simple circles, '
            'triangles and lines in white on mud walls, it shows daily life, farming and dance.'
        ),
    },
    {
        'name': 'Pattachitra', 'category': 'Art', 'state': 'Odisha',
        'description': (
            'Pattachitra is a cloth-based scroll painting from Odisha with fine lines and bold '
            'colours. It mainly depicts Lord Jagannath and stories from mythology.'
        ),
    },
    # ---- Music ----
    {
        'name': 'Carnatic Music', 'category': 'Music', 'state': 'Tamil Nadu',
        'description': (
            'Carnatic music is the classical music of South India, based on ragas and talas. '
            'The compositions of Tyagaraja, Muthuswami Dikshitar and Syama Sastri are its '
            'treasures.'
        ),
    },
    {
        'name': 'Baul Music', 'category': 'Music', 'state': 'West Bengal',
        'description': (
            'Bauls are wandering mystic minstrels of Bengal who sing with the ektara. Their '
            "simple songs speak of love, freedom and the divine within. UNESCO lists Baul songs "
            'as Intangible Cultural Heritage.'
        ),
    },
    # ---- Handicraft ----
    {
        'name': 'Indian Handicrafts', 'category': 'Handicraft', 'state': None,
        'description': (
            'India has thousands of handicraft traditions: pottery, brass work, wood carving, '
            'carpets, bamboo craft, jewellery and handloom textiles. They support millions of '
            'artisans and keep age-old skills alive.'
        ),
    },
    {
        'name': 'Blue Pottery', 'category': 'Handicraft', 'state': 'Rajasthan',
        'description': (
            'Jaipur Blue Pottery is made from quartz stone powder rather than clay and is painted '
            'with cobalt blue floral designs. Vases, plates and tiles are its popular products.'
        ),
    },
    {
        'name': 'Bandhani', 'category': 'Handicraft', 'state': 'Gujarat',
        'description': (
            'Bandhani is the tie-and-dye craft of Gujarat and Rajasthan, in which tiny knots are '
            'tied on cloth before dyeing to create beautiful dotted patterns.'
        ),
    },
]


FOODS = [
    {'name': 'Dal Baati Churma', 'state': 'Rajasthan', 'is_vegetarian': True,
     'description': 'Baked wheat balls (baati) dipped in ghee, served with spicy dal and sweet crushed churma. A perfect desert-friendly meal.'},
    {'name': 'Appam with Stew', 'state': 'Kerala', 'is_vegetarian': True,
     'description': 'Soft, lacy rice pancakes with crisp edges served with a mild coconut milk vegetable stew. A classic Kerala breakfast.'},
    {'name': 'Rasgulla', 'state': 'West Bengal', 'is_vegetarian': True,
     'description': 'Spongy balls of fresh chhena (cottage cheese) cooked in light sugar syrup. Loved across Bengal and Odisha.'},
    {'name': 'Sarson da Saag and Makki di Roti', 'state': 'Punjab', 'is_vegetarian': True,
     'description': 'Slow-cooked mustard greens topped with white butter, eaten with flatbread made of maize flour. A winter favourite.'},
    {'name': 'Dhokla', 'state': 'Gujarat', 'is_vegetarian': True,
     'description': 'A steamed, fluffy snack made from fermented gram-flour batter, tempered with mustard seeds and curry leaves.'},
    {'name': 'Idli Sambar', 'state': 'Tamil Nadu', 'is_vegetarian': True,
     'description': 'Steamed rice-and-lentil cakes served with tangy lentil-vegetable sambar and coconut chutney. Healthy and light.'},
    {'name': 'Vada Pav', 'state': 'Maharashtra', 'is_vegetarian': True,
     'description': "Mumbai's favourite street food: a spicy potato fritter inside a soft bun with garlic and green chutneys."},
    {'name': 'Dalma', 'state': 'Odisha', 'is_vegetarian': True,
     'description': 'A wholesome dish of lentils cooked with vegetables and topped with a tempering of cumin and dry chilli. Also offered in Jagannath temple cuisine.'},
    {'name': 'Galouti Kebab', 'state': 'Uttar Pradesh', 'is_vegetarian': False,
     'description': 'Melt-in-the-mouth minced meat kebabs from Lucknow, flavoured with more than a hundred spices according to legend.'},
    {'name': 'Masor Tenga', 'state': 'Assam', 'is_vegetarian': False,
     'description': 'A light and tangy Assamese fish curry soured with tomatoes or lemon. Perfect with steamed rice.'},
    {'name': 'Masala Dosa', 'state': 'Karnataka', 'is_vegetarian': True,
     'description': 'A thin, crispy fermented rice crepe filled with spiced potato masala, made famous by the eateries of Udupi and Mysuru.'},
    {'name': 'Litti Chokha', 'state': 'Bihar', 'is_vegetarian': True,
     'description': 'Wheat balls stuffed with roasted gram flour (sattu), baked over fire and eaten with mashed brinjal, tomato and potato chokha.'},
    {'name': 'Hyderabadi Biryani', 'state': 'Telangana', 'region': 'Telangana', 'is_vegetarian': False,
     'description': 'Fragrant basmati rice and marinated meat slow-cooked together in the "dum" style of the Nizams of Hyderabad.'},
    {'name': 'Rogan Josh', 'state': 'Jammu and Kashmir', 'region': 'Jammu and Kashmir', 'is_vegetarian': False,
     'description': 'An aromatic Kashmiri curry of tender meat cooked with Kashmiri red chillies, which give a deep red colour without too much heat.'},
]


MONUMENTS = [
    {
        'name': 'Taj Mahal',
        'location': 'Agra, Uttar Pradesh',
        'state': 'Uttar Pradesh',
        'built_by': 'Mughal Emperor Shah Jahan',
        'period': '1632 - 1653',
        'is_unesco_site': True,
        'description': (
            'The Taj Mahal is a white marble mausoleum on the banks of the Yamuna, built by '
            'Shah Jahan in memory of his wife Mumtaz Mahal. Its perfect symmetry, inlay work '
            '(pietra dura) and changing colours at sunrise and sunset make it one of the Seven '
            'Wonders of the World. It became a UNESCO World Heritage Site in 1983.'
        ),
    },
    {
        'name': 'Red Fort',
        'location': 'Old Delhi, Delhi',
        'state': 'Delhi',
        'built_by': 'Mughal Emperor Shah Jahan',
        'period': '1639 - 1648',
        'is_unesco_site': True,
        'description': (
            'The Red Fort (Lal Qila) was the main residence of the Mughal emperors in '
            'Shahjahanabad. Built of red sandstone, it has the Diwan-i-Aam, Diwan-i-Khas and '
            'beautiful gardens. Every Independence Day the Prime Minister hoists the national '
            'flag from its ramparts.'
        ),
    },
    {
        'name': 'Qutub Minar',
        'location': 'Mehrauli, Delhi',
        'state': 'Delhi',
        'built_by': 'Qutb-ud-din Aibak, completed by Iltutmish',
        'period': 'Started around 1199 CE',
        'is_unesco_site': True,
        'description': (
            'At about 73 metres, the Qutub Minar is one of the tallest brick minarets in the '
            'world. Its fluted red sandstone storeys carry carved verses, and the complex also '
            'contains the famous Iron Pillar that has resisted rust for over 1,600 years.'
        ),
    },
    {
        'name': 'Hawa Mahal',
        'location': 'Jaipur, Rajasthan',
        'state': 'Rajasthan',
        'built_by': 'Maharaja Sawai Pratap Singh',
        'period': '1799',
        'is_unesco_site': False,
        'description': (
            'The "Palace of Winds" is a five-storey pink sandstone facade with 953 small windows '
            '(jharokhas). It allowed royal women to watch street festivals unseen, while the '
            'windows kept the palace cool with natural breeze.'
        ),
    },
    {
        'name': 'Konark Sun Temple',
        'location': 'Konark, Odisha',
        'state': 'Odisha',
        'built_by': 'King Narasimhadeva I of the Eastern Ganga dynasty',
        'period': '13th century CE',
        'is_unesco_site': True,
        'description': (
            'The Konark Sun Temple is designed as a giant chariot of the Sun God with 24 carved '
            'stone wheels pulled by seven horses. The wheels also work as sundials. It is a '
            'masterpiece of Kalinga architecture.'
        ),
    },
    {
        'name': 'India Gate',
        'location': 'Kartavya Path, New Delhi',
        'state': 'Delhi',
        'built_by': 'Designed by Sir Edwin Lutyens',
        'period': '1921 - 1931',
        'is_unesco_site': False,
        'description': (
            'India Gate is a 42-metre war memorial arch dedicated to the soldiers of the British '
            'Indian Army who died in the First World War and the Third Anglo-Afghan War. Their '
            'names are inscribed on its walls.'
        ),
    },
    {
        'name': 'Ajanta and Ellora Caves',
        'location': 'Chhatrapati Sambhajinagar (Aurangabad), Maharashtra',
        'state': 'Maharashtra',
        'built_by': 'Buddhist monks, and later Hindu and Jain patrons',
        'period': '2nd century BCE - 10th century CE',
        'is_unesco_site': True,
        'description': (
            'Ajanta has rock-cut Buddhist caves with world-famous paintings of the Jataka tales. '
            'Ellora has 34 caves of Buddhist, Hindu and Jain faiths side by side, including the '
            'Kailasa temple (Cave 16), carved out of a single rock from top to bottom.'
        ),
    },
    {
        'name': 'Hampi',
        'location': 'Vijayanagara district, Karnataka',
        'state': 'Karnataka',
        'built_by': 'Vijayanagara Empire',
        'period': '14th - 16th century CE',
        'is_unesco_site': True,
        'description': (
            'Hampi was the capital of the mighty Vijayanagara Empire. Among its boulder-strewn '
            'landscape stand the Virupaksha Temple, the Stone Chariot of the Vittala Temple with '
            'its musical pillars, and grand royal enclosures.'
        ),
    },
]


# Heritage Quiz questions: (category, question, [A, B, C, D], correct letter, explanation)
QUIZ_QUESTIONS = [
    ('States', 'Which state is known as "God\'s Own Country"?',
     ['Goa', 'Kerala', 'Karnataka', 'Tamil Nadu'], 'B',
     'Kerala is called God\'s Own Country for its backwaters, greenery and culture.'),
    ('States', 'Bodh Gaya, where the Buddha attained enlightenment, is in which state?',
     ['Uttar Pradesh', 'Odisha', 'Bihar', 'Madhya Pradesh'], 'C',
     'Bodh Gaya is in Bihar, the land where Buddhism and Jainism flourished.'),
    ('States', 'Which great river flows through Assam?',
     ['Brahmaputra', 'Godavari', 'Narmada', 'Kaveri'], 'A',
     'The Brahmaputra flows through Assam and shapes its culture and agriculture.'),
    ('States', 'The white salt desert of the Rann of Kutch is in which state?',
     ['Rajasthan', 'Maharashtra', 'Punjab', 'Gujarat'], 'D',
     'The Rann of Kutch is in Gujarat and hosts the Rann Utsav festival.'),
    ('Festivals', 'Onam welcomes the return of which legendary king?',
     ['King Mahabali', 'Emperor Ashoka', 'King Vikramaditya', 'King Harsha'], 'A',
     'Onam celebrates King Mahabali, whose reign is remembered as a golden age.'),
    ('Festivals', 'Guru Gobind Singh founded the Khalsa Panth in 1699 on which festival?',
     ['Lohri', 'Baisakhi', 'Diwali', 'Holi'], 'B',
     'The Khalsa was founded on Baisakhi (Vaisakhi) in 1699 at Anandpur Sahib.'),
    ('Festivals', 'In which year was Durga Puja in Kolkata inscribed on UNESCO\'s Intangible Cultural Heritage list?',
     ['2015', '2018', '2021', '2023'], 'C',
     'Durga Puja in Kolkata was inscribed by UNESCO in 2021.'),
    ('Festivals', 'The famous Rath Yatra of Lord Jagannath takes place in which city?',
     ['Varanasi', 'Madurai', 'Dwarka', 'Puri'], 'D',
     'The Rath Yatra is held every year in Puri, Odisha.'),
    ('Festivals', 'Who turned Ganesh Chaturthi into a public festival in the 1890s?',
     ['Lokmanya Bal Gangadhar Tilak', 'Mahatma Gandhi', 'Gopal Krishna Gokhale', 'Swami Vivekananda'], 'A',
     'Lokmanya Tilak used the public festival to unite people during the freedom struggle.'),
    ('Festivals', 'Pongal, the harvest festival of Tamil Nadu, is celebrated in which month?',
     ['October', 'January', 'April', 'August'], 'B',
     'Pongal is celebrated in January, at the start of the Tamil month of Thai.'),
    ('Art & Dance', 'Kathakali, famous for its elaborate make-up, belongs to which state?',
     ['Karnataka', 'Odisha', 'Kerala', 'Andhra Pradesh'], 'C',
     'Kathakali is the classical dance-drama of Kerala.'),
    ('Art & Dance', 'Which classical dance is known for the "tribhangi" (three-bend) posture?',
     ['Odissi', 'Kathak', 'Bhangra', 'Garba'], 'A',
     'The tribhangi posture is the signature of Odissi from Odisha.'),
    ('Art & Dance', 'Sattriya dance was introduced by which saint?',
     ['Tyagaraja', 'Kabir', 'Rabindranath Tagore', 'Srimanta Sankardev'], 'D',
     'Srimanta Sankardev introduced Sattriya in the monasteries of Assam in the 15th century.'),
    ('Art & Dance', 'Warli tribal art comes from which state?',
     ['Maharashtra', 'Bihar', 'Gujarat', 'West Bengal'], 'A',
     'Warli art comes from the Sahyadri region of Maharashtra.'),
    ('Art & Dance', 'Madhubani (Mithila) painting is a folk art of which state?',
     ['Odisha', 'Bihar', 'Rajasthan', 'Assam'], 'B',
     'Madhubani painting comes from the Mithila region of Bihar.'),
    ('Art & Dance', 'Jaipur Blue Pottery is made mainly from what?',
     ['Red clay', 'Marble dust', 'Quartz stone powder', 'Terracotta'], 'C',
     'Unlike most pottery, Jaipur Blue Pottery uses quartz stone powder instead of clay.'),
    ('Food', 'What is stuffed inside the "litti" of Litti Chokha?',
     ['Potato masala', 'Paneer', 'Coconut', 'Sattu (roasted gram flour)'], 'D',
     'Litti is filled with spiced sattu and baked over fire.'),
    ('Food', 'Vada Pav is the famous street food of which city?',
     ['Mumbai', 'Delhi', 'Kolkata', 'Chennai'], 'A',
     'Vada Pav is often called Mumbai\'s favourite street food.'),
    ('Food', 'Dhokla is made from which batter?',
     ['Rice and coconut', 'Fermented gram-flour batter', 'Wheat flour', 'Semolina and curd only'], 'B',
     'Dhokla is a steamed snack made from fermented gram-flour (besan) batter.'),
    ('Monuments', 'Who built the Taj Mahal?',
     ['Akbar', 'Humayun', 'Shah Jahan', 'Aurangzeb'], 'C',
     'Shah Jahan built the Taj Mahal in memory of his wife Mumtaz Mahal.'),
    ('Monuments', 'About how many small windows (jharokhas) does the Hawa Mahal have?',
     ['365', '500', '1,100', '953'], 'D',
     'The Hawa Mahal in Jaipur has 953 jharokhas.'),
    ('Monuments', 'How many carved stone wheels does the Konark Sun Temple chariot have?',
     ['24', '12', '7', '18'], 'A',
     'The temple is designed as the Sun God\'s chariot with 24 wheels and seven horses.'),
    ('Monuments', 'Hampi was the capital of which empire?',
     ['Maurya Empire', 'Vijayanagara Empire', 'Chola Empire', 'Mughal Empire'], 'B',
     'Hampi was the capital of the Vijayanagara Empire (14th to 16th century).'),
    ('Monuments', 'The Kailasa temple (Cave 16), carved from a single rock, is at which site?',
     ['Ajanta', 'Elephanta', 'Ellora', 'Badami'], 'C',
     'The Kailasa temple is the most famous of the Ellora caves.'),
    ('Monuments', 'Who designed India Gate in New Delhi?',
     ['Herbert Baker', 'Le Corbusier', 'Charles Correa', 'Sir Edwin Lutyens'], 'D',
     'India Gate was designed by Sir Edwin Lutyens and completed in 1931.'),
]
