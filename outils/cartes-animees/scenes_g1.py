"""Scènes de la carte animée G1 « Maritime Areas and Geopolitics at the Heart of a Globalised World ».

Organisation (demande de Cengiz, 20/12/2026) : le voyage d'un porte-conteneurs, le CMA CGM Notre Dame sur la ligne
FAL 1 de l'étude de documents du site (vers l'Europe par Malacca et Suez, retour par le cap de Bonne-Espérance).
Chaque arrêt porte une idée du thème et son exemple situé ; les idées qui ne sont pas sur la route se voient par des
détours de la caméra, qui revient ensuite au navire. Carte résumé : les 61 idées y sont toutes, avec la plupart de
leurs exemples (contrôle : couverture_g1.py).

Le texte des idées et des exemples est lu dans dnl/index.html (constante G1) : titre de la scène = l'idée, légende =
l'exemple (sans la phrase « This shows » / « Cela montre », pour rester court) et ses lignes « Also » / « Aussi ».
Un exemple « Complementary example » du site reçoit la balise [hors] (affichée « complément »).
Pas de tri chronologique (CHRONO = False) : l'ordre des scènes est celui du voyage.
Caméra : [longitude, latitude, zoom] ; un nombre seul = centrée sur l'escale du navire.
"""
import copy, json, math, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
import geo  # noqa: E402

SITE = os.path.join(ICI, "..", "..", "dnl", "index.html")
CHRONO = False
# régions des gros plans (niveau de détail fin) : côtes chinoises, mer de Chine méridionale, Malacca, Sri Lanka, Golfe,
# Suez et Méditerranée orientale, Méditerranée occidentale et France, Manche à la Baltique, golfe du Mexique, Nouvelle-Calédonie
ZOOMS = geo.unary_union([geo._box(*b) for b in [(108, 15, 125, 33), (110, 5, 122, 14), (95, -3, 106, 8), (76, 4, 84, 11), (46, 22, 60, 31),
                                                 (30, 25, 37, 35), (-10, 35, 20, 52), (-6, 46, 21, 60), (-98, 22, -80, 32), (155, -25, 170, -15)]])


def FIN(pid, f, zooms):
    """Niveau fin seulement pour les pièces surtout vues de près (un grand pays à peine touché par un gros plan s'en passe)."""
    return f.area < 60 or f.intersection(zooms).area > 0.25 * f.area


TITRE = {"fr": "Les espaces maritimes : le voyage d'un porte-conteneurs", "en": "Maritime areas: the voyage of a container ship"}
SOURCES = ("Fonds de carte : Natural Earth 1:50m (pays actuels). ZEE approchées par des bandes et des cercles de 200 milles "
           "autour des côtes et des îles ; tracés des routes, de la « ligne en neuf traits » et du câble simplifiés. "
           "Rendu : d3-geo (licence ISC).")
PARTIES = {
    "1": {"fr": "Le départ : les ports chinois", "en": "Departure: the Chinese ports"},
    "2": {"fr": "La mer de Chine méridionale", "en": "The South China Sea"},
    "3": {"fr": "Singapour et le détroit de Malacca", "en": "Singapore and the Strait of Malacca"},
    "4": {"fr": "L'océan Indien et le golfe Persique", "en": "The Indian Ocean and the Persian Gulf"},
    "5": {"fr": "Bab el-Mandeb, la mer Rouge et Suez", "en": "Bab el-Mandeb, the Red Sea and Suez"},
    "6": {"fr": "La Méditerranée", "en": "The Mediterranean"},
    "7": {"fr": "De Gibraltar à la Baltique", "en": "From Gibraltar to the Baltic"},
    "8": {"fr": "Détour par l'Arctique", "en": "A detour to the Arctic"},
    "9": {"fr": "Le retour par le cap de Bonne-Espérance", "en": "Back round the Cape of Good Hope"},
    "Bilan": {"fr": "Synthèse du thème", "en": "Synthesis of the theme"},
}

# palette (celle de l'atlas du site et des cartes d'histoire)
ROUGE, BLEU, NAVY, OR, VIOLET, VERT = "#8E2F2A", "#2B7FB8", "#1C4F7C", "#B8924F", "#6B3FA0", "#3E6259"
ZEEF, ZEEH = "#CFE2EC", "#3F7FAD"
CENTRE, CHN, USA, RUS, FRA, GBR, QUAD = "#E8D3A0", "#C0675A", "#4F7CA6", "#6F7E99", "#3E6259", "#5F86AD", "#E2C88E"
NSR, NWP, TSR = "#8E2F2A", "#2B6F9E", "#5AA596"

OVERLAY = ["zee_ind", "zee_fra", "zee_gbr", "ccz"]
OCC = None
FRONTS = {}

CLES = {
    "navire": {"c": ["ship", None], "fr": "Le CMA CGM Notre Dame", "en": "The CMA CGM Notre Dame"},
    "fal": {"c": ["dash", NAVY], "fr": "Ligne FAL 1 (aller par Suez, retour par le Cap)", "en": "FAL 1 line (out via Suez, back via the Cape)"},
    "fait": {"c": ["line", NAVY], "fr": "Route parcourue", "en": "Route sailed"},
    "port": {"c": ["port", None], "fr": "Port", "en": "Port"},
    "detroit": {"c": ["detroit", None], "fr": "Détroit, canal (choke point)", "en": "Strait, canal (choke point)"},
    "base": {"c": ["base", None], "fr": "Base navale", "en": "Naval base"},
    "zee": {"c": [ZEEF, ZEEH], "fr": "ZEE (tracé approché)", "en": "EEZ (approximate outline)"},
    "cap": {"c": ["dash", ROUGE], "fr": "Détour par le cap de Bonne-Espérance", "en": "Detour round the Cape of Good Hope"},
    "centres": {"c": [CENTRE, None], "fr": "Les trois centres de l'économie mondiale", "en": "The three centres of the global economy"},
    "minerai": {"c": ["line", OR], "fr": "Minerai de fer", "en": "Iron ore"},
    "chine": {"c": [CHN, None], "fr": "Chine", "en": "China"},
    "neuf": {"c": ["dash", "#B3402F"], "fr": "« Ligne en neuf traits » (tracé approché)", "en": "“Nine-dash line” (approximate)"},
    "quad": {"c": [QUAD, None], "fr": "Le Quad", "en": "The Quad"},
    "usa": {"c": [USA, None], "fr": "États-Unis", "en": "United States"},
    "k_vnm": {"c": [QUAD, None], "fr": "Vietnam", "en": "Vietnam"},
    "k_per": {"c": [QUAD, None], "fr": "Pérou", "en": "Peru"},
    "k_phl": {"c": [QUAD, None], "fr": "Philippines", "en": "Philippines"},
    "k_grl": {"c": [QUAD, None], "fr": "Groenland", "en": "Greenland"},
    "k_can": {"c": [QUAD, None], "fr": "Canada", "en": "Canada"},
    "russie": {"c": [RUS, None], "fr": "Russie", "en": "Russia"},
    "france": {"c": [FRA, None], "fr": "France", "en": "France"},
    "ru": {"c": [GBR, None], "fr": "Royaume-Uni", "en": "United Kingdom"},
    "ligne": {"c": ["line", BLEU], "fr": "Ligne directe", "en": "Direct line"},
    "migr": {"c": ["line", VIOLET], "fr": "Routes des migrants", "en": "Migrant routes"},
    "cable": {"c": ["dash", VIOLET], "fr": "Câble Waterworth (tracé schématique)", "en": "Waterworth cable (schematic)"},
    "nsr": {"c": ["line", NSR], "fr": "Route maritime du Nord", "en": "Northern Sea Route"},
    "nwp": {"c": ["line", NWP], "fr": "Passage du Nord-Ouest", "en": "Northwest Passage"},
    "tsr": {"c": ["dash", TSR], "fr": "Route transpolaire (à venir)", "en": "Transpolar Sea Route (future)"},
    "ccz": {"c": ["#E9D9C4", "#9A6A3A"], "fr": "Zone de Clarion-Clipperton (tracé approché)", "en": "Clarion-Clipperton Zone (approximate)"},
    "flotte": {"c": ["line", ROUGE], "fr": "Déplacement d'une flotte", "en": "Movement of a fleet"},
}

LABELS = {
    # ports (escales et grands ports)
    "ningbo": {"p": [121.85, 29.93], "fr": "Ningbo-Zhoushan", "en": "Ningbo-Zhoushan", "t": "port", "dx": -9},
    "yangshan": {"p": [122.06, 30.63], "fr": "Yangshan", "en": "Yangshan", "t": "port"},
    "waigaoqiao": {"p": [121.60, 31.35], "fr": "Waigaoqiao", "en": "Waigaoqiao", "t": "port"},
    "yantian": {"p": [114.27, 22.58], "fr": "Yantian", "en": "Yantian", "t": "port"},
    "singapour": {"p": [103.82, 1.29], "fr": "Singapour", "en": "Singapore", "t": "port", "dx": 0, "dy": -14},
    "portklang": {"p": [101.39, 3.0], "fr": "Port Klang", "en": "Port Klang", "t": "port"},
    "tanger": {"p": [-5.50, 35.89], "fr": "Tanger Med", "en": "Tanger Med", "t": "port", "dx": 0, "dy": 13},
    "southampton": {"p": [-1.40, 50.90], "fr": "Southampton", "en": "Southampton", "t": "port"},
    "lehavre": {"p": [0.11, 49.48], "fr": "Le Havre", "en": "Le Havre", "t": "port", "dx": -9},
    "dunkerque": {"p": [2.21, 51.04], "fr": "Dunkerque", "en": "Dunkirk", "t": "port", "dx": -9},
    "gdansk": {"p": [18.66, 54.40], "fr": "Gdansk", "en": "Gdansk", "t": "port"},
    "rotterdam": {"p": [4.05, 51.95], "fr": "Rotterdam", "en": "Rotterdam", "t": "port"},
    "anvers": {"p": [4.40, 51.25], "fr": "Anvers", "en": "Antwerp", "t": "port"},
    "marseille": {"p": [5.37, 43.30], "fr": "Marseille", "en": "Marseille", "t": "port"},
    "fos": {"p": [4.87, 43.42], "fr": "Fos (projet Fos 4XL)", "en": "Fos (Fos 4XL project)", "t": "port", "dx": -9},
    "porthedland": {"p": [118.60, -20.31], "fr": "Port Hedland", "en": "Port Hedland", "t": "port"},
    "chancay": {"p": [-77.27, -11.58], "fr": "Chancay", "en": "Chancay", "t": "port"},
    "newark": {"p": [-74.15, 40.68], "fr": "Newark", "en": "Newark", "t": "port"},
    "houston": {"p": [-95.0, 29.73], "fr": "Houston", "en": "Houston", "t": "port", "dx": -9},
    "boulogne": {"p": [1.60, 50.73], "fr": "Boulogne-sur-Mer", "en": "Boulogne-sur-Mer", "t": "port"},
    "lorient": {"p": [-3.37, 47.75], "fr": "Lorient", "en": "Lorient", "t": "port"},
    # détroits, canaux
    "malacca": {"p": [100.6, 3.3], "fr": "Détroit de Malacca", "en": "Strait of Malacca", "t": "detroit", "dx": -9},
    "bab": {"p": [43.40, 12.60], "fr": "Bab el-Mandeb", "en": "Bab el-Mandeb", "t": "detroit"},
    "suez": {"p": [32.35, 30.55], "fr": "Canal de Suez", "en": "Suez Canal", "t": "detroit"},
    "ormuz": {"p": [56.40, 26.55], "fr": "Détroit d'Ormuz", "en": "Strait of Hormuz", "t": "detroit"},
    "gibraltar": {"p": [-5.60, 35.97], "fr": "Gibraltar", "en": "Gibraltar", "t": "detroit", "dx": 0, "dy": -14},
    "pasdecalais": {"p": [1.45, 51.0], "fr": "Pas de Calais", "en": "Strait of Dover", "t": "detroit"},
    "panama": {"p": [-79.7, 9.1], "fr": "Canal de Panama (1914)", "en": "Panama Canal (1914)", "t": "detroit"},
    "kra": {"p": [99.2, 10.3], "fr": "Isthme de Kra", "en": "Isthmus of Kra", "t": "evt"},
    "capbe": {"p": [18.47, -34.36], "fr": "Cap de Bonne-Espérance", "en": "Cape of Good Hope", "t": "detroit", "dx": 0, "dy": 14},
    # bases navales
    "bahrein": {"p": [50.60, 26.20], "fr": "Bahreïn (5e flotte)", "en": "Bahrain (5th Fleet)", "t": "base", "dx": -9},
    "guam": {"p": [144.8, 13.5], "fr": "Guam", "en": "Guam", "t": "base"},
    "djibouti": {"p": [43.15, 11.6], "fr": "Djibouti", "en": "Djibouti", "t": "base", "dx": -9},
    "toulon": {"p": [5.93, 43.12], "fr": "Toulon", "en": "Toulon", "t": "base"},
    "murmansk": {"p": [33.08, 68.97], "fr": "Murmansk", "en": "Murmansk", "t": "base"},
    "brest": {"p": [-4.49, 48.39], "fr": "Brest", "en": "Brest", "t": "base", "dx": -9},
    "cherbourg": {"p": [-1.62, 49.64], "fr": "Cherbourg", "en": "Cherbourg", "t": "base"},
    # villes
    "shanghai": {"p": [121.47, 31.23], "fr": "Shanghai", "en": "Shanghai", "t": "ville", "dx": -7},
    "shenzhen": {"p": [114.06, 22.54], "fr": "Shenzhen", "en": "Shenzhen", "t": "ville", "dx": -7},
    "hongkong": {"p": [114.17, 22.30], "fr": "Hong Kong", "en": "Hong Kong", "t": "ville", "dx": -7, "dy": 6},
    "colombo": {"p": [79.85, 6.93], "fr": "Colombo", "en": "Colombo", "t": "ville", "dx": -7},
    "copenhague": {"p": [12.57, 55.68], "fr": "Copenhague", "en": "Copenhagen", "t": "ville", "dx": -7},
    "malmo": {"p": [13.0, 55.6], "fr": "Malmö", "en": "Malmö", "t": "ville"},
    "nuuk": {"p": [-51.72, 64.18], "fr": "Nuuk", "en": "Nuuk", "t": "ville", "dx": -7},
    "nice": {"p": [7.27, 43.70], "fr": "Nice", "en": "Nice", "t": "evt"},
    "port_said": {"p": [32.30, 31.26], "fr": "Port-Saïd", "en": "Port Said", "t": "ville", "dx": -7},
    "hammerfest": {"p": [23.68, 70.66], "fr": "Norvège (Hammerfest)", "en": "Norway (Hammerfest)", "t": "ville", "dx": -7},
    "coree": {"p": [126.6, 36.3], "fr": "Corée du Sud", "en": "South Korea", "t": "ville", "dx": -7},
    # lieux d'exemples
    "huizhou": {"p": [115.2, 20.9], "fr": "Huizhou 19-6", "en": "Huizhou 19-6", "t": "evt"},
    "fierycross": {"p": [112.9, 9.55], "fr": "Récif de Fiery Cross", "en": "Fiery Cross Reef", "t": "evt", "dx": -7},
    "whitsun": {"p": [114.33, 9.98], "fr": "Récif de Whitsun (mars 2021)", "en": "Whitsun Reef (March 2021)", "t": "evt"},
    "senkaku": {"p": [123.5, 25.75], "fr": "Diaoyu / Senkaku", "en": "Diaoyu / Senkaku", "t": "evt"},
    "evergiven": {"p": [32.58, 30.02], "fr": "Ever Given (mars 2021)", "en": "Ever Given (March 2021)", "t": "evt"},
    "xpress": {"p": [79.75, 7.05], "fr": "X-Press Pearl (2021)", "en": "X-Press Pearl (2021)", "t": "evt", "dx": -7},
    "karish": {"p": [34.15, 32.95], "fr": "Karish (Israël)", "en": "Karish (Israel)", "t": "evt", "dx": -7},
    "qana": {"p": [34.45, 33.3], "fr": "Qana (bloc 9, Liban)", "en": "Qana (Block 9, Lebanon)", "t": "evt", "dx": -7},
    "houthis": {"p": [42.95, 14.80], "fr": "Attaques houthies", "en": "Houthi attacks", "t": "evt"},
    "jersey": {"p": [-2.13, 49.21], "fr": "Jersey", "en": "Jersey", "t": "evt", "dx": -7},
    "deepwater": {"p": [-88.37, 28.74], "fr": "Deepwater Horizon (2010)", "en": "Deepwater Horizon (2010)", "t": "evt"},
    "scandola": {"p": [8.57, 42.37], "fr": "Réserve de Scandola", "en": "Scandola reserve", "t": "evt", "dx": -7},
    "oresund": {"p": [12.72, 55.62], "fr": "Éoliennes en mer", "en": "Offshore wind turbines", "t": "evt", "dx": 0, "dy": 14},
    "saintnazaire": {"p": [-2.20, 47.28], "fr": "Saint-Nazaire", "en": "Saint-Nazaire", "t": "evt"},
    "libye": {"p": [15.0, 31.5], "fr": "Libye, 2011", "en": "Libya, 2011", "t": "evt"},
    "afungi": {"p": [40.5, -10.8], "fr": "Gaz du Mozambique (TotalEnergies)", "en": "Mozambique gas (TotalEnergies)", "t": "evt", "dx": -7},
    "weiyu": {"p": [-20.0, -32.0], "fr": "Wei-Yu 18", "en": "Wei-Yu 18", "t": "evt"},
    "pirates_ase": {"p": [104.5, 2.5], "fr": "Asie du Sud-Est : env. 90", "en": "South-East Asia: about 90", "t": "evt", "dx": -7},
    "pirates_guinee": {"p": [3.5, 3.0], "fr": "Golfe de Guinée : 21", "en": "Gulf of Guinea: 21", "t": "evt"},
    "pirates_somalie": {"p": [50.5, 4.0], "fr": "Somalie : 8", "en": "Somalia: 8", "t": "evt"},
    "pechechine": {"p": [119.5, 26.5], "fr": "Chine : 75,4 Mt d'élevage", "en": "China: 75.4 Mt farmed", "t": "evt", "dx": -7},
    "pecheperou": {"p": [-79.0, -9.0], "fr": "Pérou : 5,5 Mt de pêche", "en": "Peru: 5.5 Mt caught", "t": "evt"},
    "tubarao": {"p": [-40.25, -20.29], "fr": "Brésil (minerai)", "en": "Brazil (iron ore)", "t": "evt", "dx": -7},
    "aciéries": {"p": [120.3, 36.07], "fr": "Aciéries chinoises", "en": "Chinese steel mills", "t": "evt"},
    "cupertino": {"p": [-122.03, 37.33], "fr": "Conception (États-Unis)", "en": "Design (United States)", "t": "evt"},
    "reunion": {"p": [55.5, -21.1], "fr": "La Réunion", "en": "Réunion", "t": "evt"},
    "mayotte": {"p": [45.15, -12.8], "fr": "Mayotte", "en": "Mayotte", "t": "evt", "dx": -7},
    "eparses": {"p": [42.7, -17.05], "fr": "Îles Éparses", "en": "Scattered Islands", "t": "evt", "dx": -7},
    "kerguelen": {"p": [69.5, -49.3], "fr": "Kerguelen (TAAF)", "en": "Kerguelen (French Southern Lands)", "t": "evt"},
    "tahiti": {"p": [-149.4, -17.6], "fr": "Polynésie française", "en": "French Polynesia", "t": "evt"},
    "nouvcal": {"p": [165.5, -21.3], "fr": "Nouvelle-Calédonie", "en": "New Caledonia", "t": "evt"},
    "malouines": {"p": [-59.5, -51.7], "fr": "Malouines", "en": "Falklands", "t": "evt"},
    "helene": {"p": [-5.7, -15.95], "fr": "Sainte-Hélène", "en": "Saint Helena", "t": "evt"},
    "pitcairn": {"p": [-130.1, -25.07], "fr": "Pitcairn", "en": "Pitcairn", "t": "evt"},
    "kuujjuaq": {"p": [-94.8, 74.6], "fr": "Archipel arctique canadien", "en": "Canadian Arctic archipelago", "t": "mer"},
    # pays et régions
    "l_chine": {"p": [108.0, 31.0], "fr": "Chine", "en": "China", "c": "w"},
    "l_vietnam": {"p": [106.3, 14.5], "fr": "Vietnam", "en": "Vietnam"},
    "l_phil": {"p": [122.6, 13.0], "fr": "Philippines", "en": "Philippines"},
    "l_malaisie": {"p": [102.2, 4.6], "fr": "Malaisie", "en": "Malaysia"},
    "l_indonesie": {"p": [101.8, -0.6], "fr": "Indonésie", "en": "Indonesia"},
    "l_japon": {"p": [138.0, 36.5], "fr": "Japon", "en": "Japan"},
    "l_inde": {"p": [78.5, 21.0], "fr": "Inde", "en": "India"},
    "l_australie": {"p": [134.0, -25.0], "fr": "Australie", "en": "Australia"},
    "l_usa": {"p": [-99.0, 39.5], "fr": "États-Unis", "en": "United States", "c": "w", "s": 14},
    "l_perou": {"p": [-75.0, -9.5], "fr": "Pérou", "en": "Peru"},
    "l_iran": {"p": [54.0, 32.0], "fr": "Iran", "en": "Iran"},
    "l_israel": {"p": [35.0, 31.3], "fr": "Israël", "en": "Israel"},
    "l_liban": {"p": [35.9, 33.9], "fr": "Liban", "en": "Lebanon"},
    "l_russie": {"p": [95.0, 64.0], "fr": "Russie", "en": "Russia", "c": "w", "s": 14},
    "l_groenland": {"p": [-41.0, 74.0], "fr": "Groenland", "en": "Greenland"},
    "l_canada": {"p": [-105.0, 62.0], "fr": "Canada", "en": "Canada"},
    "l_france": {"p": [2.4, 46.9], "fr": "France", "en": "France", "c": "w"},
    "l_ru": {"p": [-1.8, 52.8], "fr": "Royaume-Uni", "en": "United Kingdom"},
    "l_amn": {"p": [-97.0, 42.0], "fr": "Amérique du Nord", "en": "North America"},
    "l_asie": {"p": [112.0, 33.0], "fr": "Asie orientale", "en": "Eastern Asia"},
    "l_europe": {"p": [8.0, 49.0], "fr": "Europe occidentale", "en": "Western Europe"},
    # mers
    "m_mcm": {"p": [114.0, 14.0], "fr": "Mer de Chine\nméridionale", "en": "South China\nSea", "t": "mer"},
    "m_spratly": {"p": [114.3, 10.6], "fr": "Îles Spratleys", "en": "Spratly Islands", "t": "mer"},
    "m_paracels": {"p": [112.0, 16.5], "fr": "Îles Paracels", "en": "Paracel Islands", "t": "mer"},
    "m_palawan": {"p": [118.6, 9.6], "fr": "Palawan", "en": "Palawan", "t": "mer"},
    "m_yangtse": {"p": [120.9, 31.75], "fr": "Yangtsé", "en": "Yangtze", "t": "mer"},
    "m_indien": {"p": [75.0, -12.0], "fr": "Océan Indien", "en": "Indian Ocean", "t": "mer"},
    "m_rouge": {"p": [38.6, 20.0], "fr": "Mer Rouge", "en": "Red Sea", "t": "mer"},
    "m_aden": {"p": [48.0, 13.3], "fr": "Golfe d'Aden", "en": "Gulf of Aden", "t": "mer"},
    "m_med": {"p": [18.0, 34.4], "fr": "Méditerranée", "en": "Mediterranean", "t": "mer"},
    "m_manche": {"p": [-2.6, 50.0], "fr": "Manche", "en": "Channel", "t": "mer"},
    "m_northrange": {"p": [5.0, 53.3], "fr": "Rangée nord-européenne", "en": "Northern Range", "t": "mer"},
    "m_caraibes": {"p": [-72.0, 15.0], "fr": "Caraïbes : 44,2 % des croisiéristes", "en": "Caribbean: 44.2% of cruise passengers", "t": "mer"},
    "m_medcroi": {"p": [17.0, 35.2], "fr": "Méditerranée : 18,5 %", "en": "Mediterranean: 18.5%", "t": "mer"},
    "m_hautemer": {"p": [-28.0, -22.0], "fr": "Haute mer", "en": "High seas", "t": "mer"},
    "m_hautemer2": {"p": [-40.0, 25.0], "fr": "Haute mer", "en": "High seas", "t": "mer"},
    "m_ccz": {"p": [-135.0, 12.5], "fr": "Zone de Clarion-Clipperton", "en": "Clarion-Clipperton Zone", "t": "mer"},
    "m_mozambique": {"p": [41.5, -19.5], "fr": "Canal du\nMozambique", "en": "Mozambique\nChannel", "t": "mer"},
    "m_coral": {"p": [159.0, -17.0], "fr": "Mer de Corail", "en": "Coral Sea", "t": "mer"},
    "m_pacifique": {"p": [-140.0, 5.0], "fr": "Océan Pacifique", "en": "Pacific Ocean", "t": "mer"},
    "m_atlantique": {"p": [-30.0, 30.0], "fr": "Océan Atlantique", "en": "Atlantic Ocean", "t": "mer"},
    "m_oresund": {"p": [12.85, 55.95], "fr": "Øresund", "en": "Øresund", "t": "mer"},
    "m_golfe_mex": {"p": [-90.5, 25.5], "fr": "Golfe du Mexique", "en": "Gulf of Mexico", "t": "mer"},
    "m_arctique": {"p": [0.0, 85.0], "fr": "Océan Arctique", "en": "Arctic Ocean", "t": "mer"},
    "m_nsr": {"p": [100.0, 79.0], "fr": "Route maritime du Nord", "en": "Northern Sea Route", "t": "mer"},
    "m_nwp": {"p": [-100.0, 76.6], "fr": "Passage du Nord-Ouest", "en": "Northwest Passage", "t": "mer"},
}

# ---------------------------------------------------------------- la route du navire (ligne FAL 1, tracé simplifié)
ALLER = [
    ("ningbo", 122.00, 29.92), (122.30, 30.15), ("yangshan", 122.10, 30.58), (122.60, 30.30), (122.20, 28.30), (120.60, 25.80),
    (119.40, 24.20), (117.50, 22.90), ("yantian", 114.32, 22.50), (114.60, 22.00), (114.30, 20.00), ("mcm", 112.60, 16.00),
    (110.50, 11.50), (108.60, 7.50), (106.00, 4.00), (104.50, 1.60), (104.10, 1.25), ("singapour", 103.80, 1.20),
    (103.45, 1.15), (102.60, 1.90), ("portklang", 101.25, 2.95), (100.30, 3.70), (98.80, 5.20), (97.30, 6.10), (94.80, 6.20),
    (88.00, 5.80), (82.00, 5.60), ("srilanka", 80.20, 5.60), (76.00, 7.50), ("arabie", 66.00, 11.00), (55.00, 12.80),
    ("aden", 48.00, 12.40), (44.20, 12.35), ("bab", 43.35, 12.55), (42.60, 14.20), (40.00, 18.50), (37.00, 22.50),
    (35.00, 26.00), (33.60, 27.60), (32.60, 29.60), ("suez", 32.36, 30.45), (32.32, 31.27), ("medest", 31.00, 32.20),
    (28.00, 33.40), (23.50, 34.60), ("malte", 15.50, 36.20), (11.80, 37.40), (9.50, 37.60), (5.00, 37.30), (0.00, 36.50),
    (-3.50, 36.00), ("tanger", -5.45, 35.95), (-6.30, 35.95), (-8.80, 36.70), (-9.90, 38.50), (-9.80, 42.50), (-6.00, 47.50),
    (-5.30, 48.60), (-3.50, 49.60), (-1.80, 50.30), ("southampton", -1.30, 50.75), (-0.90, 50.40), ("lehavre", 0.00, 49.52),
    (0.50, 50.00), (1.30, 50.60), ("dunkerque", 2.25, 51.10), (3.00, 51.60), (4.20, 53.00), (6.80, 55.50), (8.00, 57.50),
    (10.80, 58.00), (11.40, 57.20), (11.20, 56.20), (10.95, 55.40), (11.00, 54.80), (12.50, 54.60), (15.00, 55.00),
    (18.00, 54.80), ("gdansk", 18.68, 54.45),
]
RETOUR = [
    (18.00, 54.80), (15.00, 55.00), (12.50, 54.60), (11.00, 54.80), (10.95, 55.40), (11.20, 56.20), (11.40, 57.20), (10.80, 58.00),
    (8.00, 57.50), (6.80, 55.50), (4.20, 53.00), (2.80, 51.50), (1.40, 50.95), (-1.00, 50.30), (-5.00, 49.00), (-7.50, 46.50),
    (-11.00, 42.00), (-13.50, 33.00), (-18.50, 22.00), (-19.50, 12.00), (-15.00, 0.00), ("atlsud", -3.00, -14.00), (8.00, -26.00),
    (16.00, -33.00), ("cap", 18.60, -35.20), (24.00, -36.50), (33.00, -33.50), ("madasud", 45.00, -28.00), ("reunion", 56.00, -23.20),
    (70.00, -13.00), (86.00, -2.00), (94.50, 5.60), (97.30, 6.10), (98.80, 5.20), (100.30, 3.70), (102.60, 1.90), (103.45, 1.15),
    ("fin", 103.80, 1.20),
]


def _route():
    pts, noms = [], {}
    for w in ALLER + RETOUR:
        if isinstance(w[0], str):
            noms[w[0]] = len(pts)
            pts.append((w[1], w[2]))
        else:
            pts.append(w)
    # abscisse curviligne relative (distances sur la sphère, comme le moteur)
    def dist(a, b):
        la1, la2 = math.radians(a[1]), math.radians(b[1])
        dl = math.radians(b[0] - a[0])
        return math.acos(max(-1, min(1, math.sin(la1) * math.sin(la2) + math.cos(la1) * math.cos(la2) * math.cos(dl))))
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + dist(a, b))
    S = {n: round(L[i] / L[-1], 6) for n, i in noms.items()}
    P = {n: list(pts[i]) for n, i in noms.items()}
    return pts, S, P


PTS, ESC_S, ESC_P = _route()


def ROUTE_DATA():
    return [[round(x * 100), round(y * 100)] for x, y in PTS]


def UI_DATA():
    return {"fr": {"prec": "Étape précédente", "suiv": "Étape suivante", "arret": "Pause à chaque étape"},
            "en": {"prec": "Previous stop", "suiv": "Next stop", "arret": "Pause at each stop"}}


# ---------------------------------------------------------------- pièces : pays actuels et zones
def pieces(dossier):
    ne = geo.charger_ne(dossier)
    P = geo.pays_actuels(ne)
    terre = geo.unary_union([f for g, f in P.values()])
    def t(a3):
        return P["p:" + a3][1]
    fr_metro = geo.unary_union([p for p in geo.polys(t("FRA")) if -6 < p.centroid.x < 10 and 41 < p.centroid.y < 52])
    # ZEE françaises : cercles de 200 milles autour des îles (même liste que la carte du site, outils/cartes-geo/g3.js)
    ILES_FR = [
        (-149.4, -17.6), (-151.7, -16.5), (-139.5, -9.4), (-140.1, -8.9), (-142.0, -16.0), (-145.0, -15.0), (-138.5, -19.0), (-134.9, -23.1),
        (-149.0, -23.4), (-147.7, -23.9), (-144.3, -27.6), (165.5, -21.3), (168.0, -21.5), (163.0, -19.2), (158.7, -19.9), (171.7, -22.3),
        (-176.2, -13.3), (-178.1, -14.3), (-109.2, 10.3), (55.5, -21.1), (45.15, -12.8), (40.4, -22.4), (39.7, -21.5), (42.7, -17.05),
        (47.3, -11.5), (54.5, -15.9), (69.5, -49.3), (51.8, -46.4), (77.55, -37.8), (-61.55, 16.25), (-61.0, 14.65), (-62.95, 17.95),
        (-52.3, 5.6), (-53.8, 6.0), (-56.3, 46.9)]
    zfra = geo.zee([fr_metro], ILES_FR, terre)
    # ZEE britanniques : îles britanniques, Malouines, Sainte-Hélène (avec Ascension et Tristan da Cunha), Pitcairn
    ru = geo.unary_union([p for p in geo.polys(t("GBR")) if 49 < p.centroid.y < 61])
    zgbr = geo.zee([ru], [(-59.5, -51.7), (-58.0, -51.5), (-61.0, -51.8), (-5.7, -15.95), (-14.37, -7.95), (-12.3, -37.1), (-130.1, -25.07)], terre)
    # ZEE de l'Inde, du Sri Lanka et des Maldives (pour la traversée de l'océan Indien)
    zind = geo.zee([t("IND"), t("LKA"), t("MDV")], [], terre)
    # zone de Clarion-Clipperton (contour simplifié, approché)
    ccz = geo.Polygon([(-157, 14), (-150, 18), (-125, 18), (-114, 16), (-114, 10), (-118, 6), (-150, 5), (-157, 8)])
    P.update({"zee_ind": (zind, zind), "zee_fra": (zfra, zfra), "zee_gbr": (zgbr, zgbr), "ccz": (ccz, ccz)})
    return P


def ordre(P):
    return sorted(k for k in P if k.startswith("p:")) + OVERLAY


# ---------------------------------------------------------------- textes des idées, lus dans le site
def _g1():
    for l in open(SITE, encoding="utf-8"):
        if l.startswith("const G1 = {"):
            return json.loads(l[len("const G1 = "):].rstrip().rstrip(";"))
    raise SystemExit("G1 introuvable dans dnl/index.html")


G = _g1()
IDEES = {}
for _s in G["sections"]:
    if _s["num"] in ("I", "II", "III", "IV", "V"):
        for _k, _i in enumerate(_s["ideas"]):
            IDEES[f"{_s['num']}.{_k + 1}"] = _i


def exemples(iid, lang):
    """Exemples d'une idée : [principal] + lignes « Also » / « Aussi », tels que le site les écrit.
    Le principal perd la phrase « This shows… » / « Cela montre… » ; un exemple complémentaire reçoit [hors]."""
    i = IDEES[iid]
    ex = i["example"] if lang == "en" else i["fr"]["ex"]
    lignes = ex.split("\n")
    m = lignes[0]
    comp = bool(re.match(r"^(Complementary example|Exemple complémentaire) ?: ?", m))
    m = re.sub(r"^(Complementary example|Exemple complémentaire) ?: ?", "", m)
    m = re.split(r" (?:This shows|Cela montre)", m)[0].strip()
    if comp:
        m += " [hors]"
    return [m] + [x.strip() for x in lignes[1:] if x.strip()]


def titre_idee(iid):
    i = IDEES[iid]
    return {"fr": i["fr"]["title"], "en": i["title"]}


def L(fr, en):
    return {"fr": fr, "en": en}


# flèches et lignes
def F(a, b, col=ROUGE, k=0.15, w=3.0, **kw):
    d = {"id": kw.pop("id"), "a": a, "b": b, "k": k, "col": col, "w": w}
    d.update(kw)
    return d


def Ligne(pts, col, w=2.6, **kw):
    d = {"id": kw.pop("id"), "ligne": [tuple(p) for p in pts], "col": col, "w": w}
    d.update(kw)
    return d


CHANCAY = [Ligne([(-77.3, -11.6), (-90, -8), (-110, -2), (-130, 6), (-150, 14), (-170, 22), (170, 28), (150, 31), (135, 31.5), (122.3, 30.7)],
                 BLEU, 2.6, id="chancay_sh", dur=3.0)]
NEUF = [(108.3, 18.0), (109.2, 15.5), (109.6, 12.5), (109.8, 10.0), (109.0, 7.5), (110.6, 5.5), (112.3, 3.9), (113.9, 5.7), (115.2, 7.0),
        (116.3, 8.4), (117.1, 10.2), (118.4, 12.4), (119.1, 15.0), (119.7, 17.8), (120.8, 20.0), (121.8, 21.8)]
NSR_L = [(33, 69.6), (43, 71.5), (58, 70.6), (66, 72.2), (80, 75.8), (104, 77.8), (120, 76.5), (140, 75.5), (160, 70.8), (180, 69.6), (-172, 66.6), (-168.8, 65.8)]
NWP_L = [(-168.8, 65.8), (-166, 68.5), (-156.5, 71.6), (-140, 70.4), (-125, 71.2), (-115, 74.6), (-100, 74.4), (-85, 74.2), (-75, 73.8), (-65, 70.5), (-58, 66), (-52, 62)]
TSR_L = [(-168.8, 65.8), (-172, 72), (-175, 80), (0, 90), (5, 82), (5, 76), (8, 72)]
CAP_L = [(66, 8.8), (58, -2), (53, -12), (45, -24), (37, -30), (28, -35.5), (18.5, -36), (10, -30), (2, -18), (-10, -5), (-19, 8), (-18.5, 18), (-14, 28), (-9, 36.6)]

CENTRES = ["USA", "CAN", "MEX", "CHN", "JPN", "KOR", "TWN", "FRA", "DEU", "GBR", "ITA", "ESP", "NLD", "BEL", "CHE", "AUT", "PRT", "IRL", "LUX", "DNK"]


def scenes(couverture=False):
    S = []
    etat = {"s": ESC_S["ningbo"], "cam": None}
    gardees = {}          # flèches et lignes gardées d'une scène à l'autre (garde=True), par identifiant
    vus = []              # ports, détroits, bases déjà nommés : ils restent en marques

    def add(part, cam, lieu, idees=(), ex=None, titre=None, texte=None, escale=None, d=None, labels=(), pins=(), arrows=(),
            st=None, cles=(), lacher=(), plus=None, **kw):
        s0 = etat["s"]
        s1 = ESC_S[escale] if escale else s0
        if isinstance(cam, (int, float)):
            p = ESC_P[escale] if escale else [c for n, c in ESC_P.items() if ESC_S[n] == s0][0]
            cam = [p[0], p[1], cam]
        etat["s"] = s1
        # textes : l'idée (titre) et ses exemples (légende) ; ex = étiquettes « I.1:m » (principal) ou « I.1:a0 » (ligne Also)
        ids = list(idees)
        perso = titre is not None   # titre propre à la scène : l'idée n'y sert que pour ses exemples
        tags = list(ex) if ex is not None else ([f"{ids[0]}:m"] + [f"{ids[0]}:a{j}" for j in range(len(exemples(ids[0], "en")) - 1)] if ids else [])
        if titre is None:
            titre = titre_idee(ids[0])
        if texte is None:
            parts = {"fr": [], "en": []}
            for tg in tags:
                iid, q = tg.split(":")
                for lg in ("fr", "en"):
                    e = exemples(iid, lg)
                    parts[lg].append(e[0] if q == "m" else e[1 + int(q[1:])])
            # une ligne « Also » / « Aussi » qui ouvre la légende perd son préfixe
            for lg in ("fr", "en"):
                if parts[lg]:
                    parts[lg][0] = re.sub(r"^(Also|Aussi) ?: ?", "", parts[lg][0])
                    parts[lg][0] = parts[lg][0][:1].upper() + parts[lg][0][1:]
            texte = {lg: "\n".join(parts[lg]) for lg in ("fr", "en")}
        if plus:
            texte = {lg: texte[lg] + "\n" + plus[lg] for lg in ("fr", "en")}
        # flèches gardées
        for i in lacher:
            gardees.pop(i, None)
        fl = [copy.deepcopy(a) for a in gardees.values() if a["id"] not in {b["id"] for b in arrows}]
        for a in arrows:
            a = copy.deepcopy(a)
            if a.pop("garde", False):
                gardees[a["id"]] = copy.deepcopy(a)
            fl.append(a)
        for a in fl:
            a.pop("garde", None)
        nouveaux = [i for i in list(labels) + list(pins) if LABELS[i].get("t") in ("port", "detroit", "base")]
        marques = [i for i in vus if i not in labels and i not in pins]
        for i in nouveaux:
            if i not in vus:
                vus.append(i)
        long = len(titre["fr"]) + len(texte["fr"])
        s = {"part": part, "d": d or round(max(12, min(19, 6.5 + long / 48)), 1), "cam": cam, "date": lieu, "titre": titre,
             "texte": texte, "nav": [s0, s1], "labels": list(labels), "pins": list(pins), "arrows": fl, "marques": marques,
             "st": st or {}, "cles": list(cles)}
        s.update(kw)
        if couverture:
            s["_idees"], s["_ex"] = ([] if perso else ids), tags
        S.append(s)

    def centres(v):
        return {"p:" + a: ([CENTRE, None] if v else None) for a in CENTRES}

    NAV = ["navire", "fait"]

    # ================================================================ 1. le départ : les ports chinois
    add("1", [70, 25, 1.05], L("Ningbo-Zhoushan, Chine · le départ", "Ningbo-Zhoushan, China · departure"), ["I.5"],
        plus=L("La ligne FAL 1 : 15 navires, 11 escales (Ningbo, Shanghai, Yantian, Singapour, Port Klang, Tanger Med, Southampton, Le Havre, "
               "Dunkerque, Gdansk…), une rotation de 105 jours, vers l'Europe par Malacca et Suez, retour vers l'Asie par le cap de Bonne-Espérance "
               "(étude de documents).",
               "The FAL 1 line: 15 ships, 11 ports of call (Ningbo, Shanghai, Yantian, Singapore, Port Klang, Tanger Med, Southampton, Le Havre, "
               "Dunkerque, Gdansk…), a round trip of 105 days, to Europe through Malacca and Suez, back to Asia round the Cape of Good Hope "
               "(document study)."),
        labels=["ningbo", "l_asie", "l_europe"], st=centres(True), cles=["navire", "fal", "centres"], d=19)
    add("1", [40, 2, 0.95], L("Du Brésil à la Chine", "From Brazil to China"), ["I.1"], ex=["I.1:m"],
        pins=["tubarao", "aciéries"], cles=["minerai", "centres", "navire"],
        arrows=[Ligne([(-40.0, -20.6), (-28, -30), (-8, -37.5), (18.5, -38.5), (45, -33), (80, -22), (105, -12), (115.7, -9.2), (119, -2),
                       (124, 10), (124.5, 22), (122.5, 31), (120.6, 35.6)], OR, 3.0, id="valemax", dur=3.2)])
    add("1", 9, L("Ningbo-Zhoushan", "Ningbo-Zhoushan"), ["I.6"], ex=["I.6:m"],
        labels=["ningbo", "shanghai"], st=centres(False), cles=NAV + ["port"])
    add("1", 15, L("Shanghai", "Shanghai"), ["I.7"], ex=["I.7:m"], escale="yangshan",
        labels=["shanghai", "yangshan", "ningbo", "waigaoqiao", "m_yangtse"], cles=NAV + ["port"])
    add("1", [121.95, 30.9, 26], L("Shanghai : Waigaoqiao et Yangshan", "Shanghai: Waigaoqiao and Yangshan"), ["I.8"],
        labels=["shanghai", "waigaoqiao", "yangshan", "m_yangtse"],
        arrows=[Ligne([(121.92, 30.86), (121.98, 30.76), (122.03, 30.66)], NAVY, 2.4, id="donghai", nohead=True)],
        cles=NAV + ["port"])
    add("1", [-84, 33, 3.4], L("Détour · de Newark à Houston, 1956", "Detour · from Newark to Houston, 1956"), ["I.4"],
        labels=["newark", "houston", "l_usa"], cles=["port"],
        arrows=[Ligne([(-74.0, 40.4), (-73.6, 38.5), (-75.2, 35.2), (-79.5, 31.0), (-80.0, 27.0), (-80.2, 24.9), (-83.0, 24.4), (-86.5, 27.5),
                       (-91.0, 28.6), (-94.6, 29.3)], NAVY, 2.8, id="idealx", dur=2.6)])
    add("1", [-150, 8, 1.0], L("Détour · Chancay, Pérou", "Detour · Chancay, Peru"), ["I.10"],
        labels=["chancay", "shanghai", "ningbo", "l_perou", "m_pacifique"], cles=["ligne", "port"],
        arrows=CHANCAY)
    add("1", [-150, 8, 1.0], L("Chine et Pérou, 2022", "China and Peru, 2022"), ["I.11"],
        pins=["pechechine", "pecheperou"], st={"p:CHN": [CHN, None], "p:PER": [QUAD, None]}, cles=["chine", "k_per", "ligne"],
        arrows=CHANCAY)
    add("1", [125, 2, 1.8], L("Détour · Port Hedland, Australie", "Detour · Port Hedland, Western Australia"), ["I.3"],
        labels=["porthedland", "l_australie", "l_chine"], pins=["aciéries"], st={"p:CHN": None, "p:PER": None}, cles=["minerai", "port"],
        arrows=[Ligne([(118.4, -19.8), (116.0, -14.0), (115.5, -8.8), (118.6, -3.0), (123.5, 8.0), (124.0, 22.0), (122.6, 31.0), (120.7, 35.6)],
                      OR, 3.0, id="hedland", dur=2.4)])
    add("1", 11, L("Yantian (Shenzhen)", "Yantian (Shenzhen)"), ["I.9"], escale="yantian",
        labels=["yantian", "shenzhen", "hongkong"], cles=NAV + ["port"])
    add("1", [115.0, 21.8, 8], L("Mer de Chine méridionale, mars 2025", "South China Sea, March 2025"), ["I.12"], ex=["I.12:m"],
        labels=["yantian", "hongkong"], pins=["huizhou"], cles=NAV + ["port"])

    # ================================================================ 2. la mer de Chine méridionale
    add("2", [112.5, 13.5, 3.4], L("Vietnam, 2023", "Vietnam, 2023"), ["I.2"], escale="mcm",
        labels=["l_vietnam", "l_chine", "l_phil", "m_mcm"], st={"p:VNM": [QUAD, None]},
        arrows=[Ligne(NEUF, "#B3402F", 2.8, id="neuf", nohead=True, dash=True, garde=True, dur=2.4)], cles=NAV + ["k_vnm", "neuf"])
    add("2", [116, 14, 2.9], L("Îles Spratleys et mer de Chine orientale", "Spratly Islands and East China Sea"), ["IV.1"],
        labels=["m_spratly", "m_paracels", "l_chine", "l_vietnam", "l_phil", "l_japon"], pins=["fierycross", "senkaku"],
        st={"p:VNM": None, "p:CHN": [CHN, None]}, cles=["chine", "neuf"])
    add("2", [112, 12, 2.6], L("Mer de Chine méridionale", "South China Sea"), ["IV.2"],
        labels=["m_mcm", "malacca", "singapour", "yantian", "shanghai"], pins=["huizhou"], cles=["chine", "neuf", "navire", "detroit"])
    add("2", [116.5, 10.5, 6.5], L("Récif de Whitsun, mars 2021", "Whitsun Reef, March 2021"), ["IV.3"],
        labels=["m_palawan", "m_spratly", "l_phil"], pins=["whitsun"], st={"p:PHL": [QUAD, None]}, cles=["chine", "k_phl", "neuf"])
    add("2", [126, 14, 2.3], L("Mer de Chine méridionale et Pacifique ouest", "South China Sea and western Pacific"), ["IV.8"],
        ex=["IV.8:m", "IV.7:a0"], labels=["guam", "l_chine", "m_mcm"], st={"p:PHL": None}, cles=["chine", "base", "neuf"])
    add("2", [112, 2, 1.12], L("L'Indo-Pacifique", "The Indo-Pacific"), ["IV.4"],
        labels=["l_japon", "l_inde", "l_australie", "l_chine"],
        st={"p:CHN": None, "p:JPN": [QUAD, None], "p:AUS": [QUAD, None], "p:IND": [QUAD, None], "p:USA": [QUAD, None]}, cles=["quad", "neuf"])
    add("2", [-150, 22, 1.0], L("De la Californie au Pacifique ouest", "From California to the western Pacific"), ["IV.6"],
        labels=["l_usa", "guam", "m_pacifique"], st={"p:JPN": None, "p:AUS": None, "p:IND": None, "p:USA": [USA, None]}, cles=["usa", "base", "flotte"],
        arrows=[Ligne([(-117.2, 32.7), (-135, 30), (-157.9, 21.3), (-175, 19), (165, 16), (144.8, 13.5)], ROUGE, 2.6, id="usnavy", dash=True, dur=2.6)])

    # ================================================================ 3. Singapour et le détroit de Malacca
    add("3", 8, L("Singapour et le détroit de Malacca", "Singapore and the Strait of Malacca"), ["II.7"],
        ex=["II.7:m", "I.7:a0", "I.1:a0"], escale="singapour", labels=["singapour", "malacca", "l_malaisie", "l_indonesie"],
        st={"p:USA": None}, cles=NAV + ["port", "detroit"], d=19)
    add("3", 7.5, L("Port Klang, détroit de Malacca", "Port Klang, Strait of Malacca"), ["II.10"], escale="portklang",
        labels=["portklang", "singapour", "malacca", "l_malaisie", "l_indonesie"], pins=["kra"], cles=NAV + ["port", "detroit"])

    # ================================================================ 4. l'océan Indien et le golfe Persique
    add("4", 7, L("Colombo, Sri Lanka, mai-juin 2021", "Colombo, Sri Lanka, May–June 2021"), ["II.12"], escale="srilanka",
        labels=["colombo"], pins=["xpress"], cles=NAV)
    add("4", [71, 8, 2.5], L("L'océan Indien", "The Indian Ocean"), ["II.2"], escale="arabie",
        labels=["l_inde", "m_indien"], st={"zee_ind": [ZEEF, ZEEH]}, cles=NAV + ["zee"])
    add("4", [54.5, 25.5, 6], L("Détour · le détroit d'Ormuz", "Detour · the Strait of Hormuz"), ["II.8"],
        labels=["ormuz", "bahrein", "l_iran"], st={"p:IRN": [CHN, None]}, cles=["detroit", "base"])
    add("4", [51.5, 26.2, 8], L("Bahreïn, golfe Persique", "Bahrain, Persian Gulf"), ["IV.7"], ex=["IV.7:m"],
        labels=["bahrein", "ormuz"], st={"p:IRN": None, "p:BHR": [USA, None]}, cles=["base", "detroit", "usa"])

    # ================================================================ 5. Bab el-Mandeb, la mer Rouge et Suez
    add("5", [55, 6, 1.25], L("Golfe d'Aden, 2025", "Gulf of Aden, 2025"), ["II.11"], ex=["II.11:m", "II.11:a0", "V.4:a0"],
        escale="aden", labels=["djibouti", "m_aden"], pins=["pirates_ase", "pirates_guinee", "pirates_somalie"],
        st={"p:BHR": None}, cles=NAV + ["base"])
    add("5", [38, 0, 1.55], L("Bab el-Mandeb, 2023-2025", "Bab el-Mandeb, 2023–2025"), ["II.9"], ex=["II.9:m"], escale="bab",
        labels=["bab", "m_rouge", "capbe"], pins=["houthis"], cles=NAV + ["cap", "detroit"],
        arrows=[Ligne(CAP_L, ROUGE, 2.6, id="cap", dash=True, garde=True, dur=3.0)])
    add("5", [2, 6, 1.0], L("Le câble Waterworth", "The Waterworth cable"), ["I.16"], labels=["m_rouge", "l_usa", "l_inde"],
        cles=["cable", "cap"],
        arrows=[Ligne([(-75.5, 36.5), (-60, 22), (-42, 5), (-35.0, -7.5)], VIOLET, 2.4, id="ww1", dash=True, nohead=True, dur=1.4),
                Ligne([(-35.0, -7.5), (-15, -22), (5, -33), (18.4, -33.9)], VIOLET, 2.4, id="ww2", dash=True, nohead=True, dur=1.4, dt=0.9),
                Ligne([(18.4, -33.9), (35, -30), (55, -15), (66, 5), (72.8, 18.9)], VIOLET, 2.4, id="ww3", dash=True, nohead=True, dur=1.4, dt=0.9)])
    add("5", 9, L("Canal de Suez, mars 2021", "Suez Canal, March 2021"), ["II.5"], escale="suez",
        labels=["suez", "port_said"], pins=["evergiven"], cles=NAV + ["detroit"])
    add("5", [33.5, 29.5, 5], L("Canal de Suez, 1956", "Suez Canal, 1956"), ["II.6"],
        labels=["suez", "port_said", "m_rouge"], cles=NAV + ["detroit"])

    # ================================================================ 6. la Méditerranée
    add("6", [34.0, 32.8, 9], L("Méditerranée orientale, 2022", "Eastern Mediterranean, 2022"), ["IV.5"], escale="medest",
        labels=["l_israel", "l_liban"], pins=["karish", "qana"], cles=NAV)
    add("6", [19, 35.5, 3.6], L("La Méditerranée centrale", "The central Mediterranean"), ["I.18"], escale="malte",
        labels=["m_med"], cles=NAV + ["migr"],
        arrows=[F((13.2, 32.9), (12.6, 35.4), VIOLET, 0.15, 2.6, id="mig1"), F((10.9, 34.7), (14.2, 36.4), VIOLET, -0.2, 2.6, id="mig2"),
                F((24.0, 21.0), (15.5, 30.8), VIOLET, 0.12, 2.2, id="mig3", dash=True),
                F((27.2, 38.3), (25.3, 37.4), VIOLET, 0.25, 2.2, id="mig4"), F((32.5, 36.4), (33.2, 35.4), VIOLET, -0.3, 2.2, id="mig5")])
    add("6", [11, 37.5, 4.2], L("Libye, 2011", "Libya, 2011"), ["V.3"], labels=["toulon", "cherbourg"], pins=["libye"],
        st={"p:FRA": [FRA, None]}, cles=["france", "base", "flotte"],
        arrows=[F((5.95, 42.9), (13.5, 33.6), ROUGE, -0.12, 2.6, id="cdg", dash=True)])
    add("6", [6.0, 43.0, 16], L("Toulon", "Toulon"), ["V.4"], ex=["V.4:m"], labels=["toulon", "marseille"], cles=["france", "base"])
    add("6", [5.4, 43.3, 22], L("Marseille", "Marseille"), ["V.5"], ex=["V.5:m", "I.6:a0"], labels=["marseille", "fos", "toulon"],
        cles=["france", "port"])
    add("6", [5.0, 43.35, 20], L("Marseille-Fos", "Marseille-Fos"), ["V.8"], labels=["fos", "marseille", "toulon"], cles=["france", "port"])
    add("6", [7.4, 43.6, 14], L("Nice, juin 2025", "Nice, June 2025"), ["II.13"], pins=["nice"], labels=["toulon", "marseille"],
        cles=["france"])
    add("6", [-12, 22, 1.25], L("La haute mer", "The high seas"), ["II.14"], pins=["nice"], labels=["m_hautemer2"],
        st={"p:FRA": None}, cles=["fal"])
    add("6", [-133, 11, 2.4], L("Détour · le Pacifique entre Hawaï et le Mexique", "Detour · the Pacific between Hawaii and Mexico"), ["I.13"],
        labels=["m_ccz"], st={"ccz": ["#E9D9C4", "#9A6A3A"]}, cles=["ccz"])
    add("6", [8.7, 42.3, 14], L("Corse", "Corsica"), ["V.11"], pins=["scandola"], st={"ccz": None, "p:FRA": [FRA, None]}, cles=["france"])
    add("6", [-35, 27, 1.35], L("De la Méditerranée aux Caraïbes", "From the Mediterranean to the Caribbean"), ["I.17"], escale="tanger",
        labels=["m_caraibes", "m_medcroi", "tanger", "gibraltar"], st={"p:FRA": None}, cles=NAV + ["port", "detroit"])

    # ================================================================ 7. de Gibraltar à la Baltique
    add("7", [-89, 27, 6], L("Détour · golfe du Mexique, 2010", "Detour · Gulf of Mexico, 2010"), ["I.15"], ex=["I.15:m"],
        labels=["m_golfe_mex", "houston"], pins=["deepwater"], cles=["port"])
    add("7", [-2.0, 49.9, 13], L("Jersey, mai 2021", "Jersey, May 2021"), ["II.3"], escale="southampton",
        labels=["southampton", "l_ru", "m_manche", "cherbourg"], pins=["jersey"], st={"p:FRA": [FRA, None], "p:GBR": [GBR, None]},
        cles=NAV + ["france", "ru"])
    add("7", [2.2, 50.9, 7.5], L("Le Havre et la rangée nord-européenne", "Le Havre and the Northern Range"), ["V.7"], escale="lehavre",
        labels=["lehavre", "rotterdam", "anvers", "m_northrange", "pasdecalais"], st={"p:GBR": None}, cles=NAV + ["port", "france"])
    add("7", [-2.3, 48.4, 8], L("Saint-Nazaire", "Saint-Nazaire"), ["V.6"], pins=["saintnazaire"], labels=["cherbourg", "brest", "lehavre"],
        cles=["france", "base"])
    add("7", [-0.7, 49.3, 6.5], L("Boulogne-sur-Mer et Lorient", "Boulogne-sur-Mer and Lorient"), ["V.9"], labels=["boulogne", "lorient", "lehavre"],
        cles=["france", "port"])
    add("7", [-168, -15, 1.05], L("Détour · la Polynésie française", "Detour · French Polynesia"), ["V.2"], labels=["tahiti", "nouvcal", "m_pacifique"],
        st={"zee_fra": [ZEEF, ZEEH]}, cles=["zee", "france"])
    add("7", [162, -19.5, 5], L("Nouvelle-Calédonie, mer de Corail", "New Caledonia, Coral Sea"), ["V.12"], labels=["nouvcal", "m_coral"],
        cles=["zee", "france"])
    add("7", 9, L("Dunkerque", "Dunkirk"), ["V.14"], escale="dunkerque", labels=["dunkerque", "lehavre", "marseille", "l_france"],
        cles=NAV + ["france", "port"])
    add("7", [14.5, 55.4, 6], L("L'Øresund, entre le Danemark et la Suède", "The Øresund, between Denmark and Sweden"), ["I.14"], escale="gdansk",
        labels=["copenhague", "malmo", "m_oresund", "gdansk"], pins=["oresund"], st={"p:FRA": None}, cles=NAV + ["port"], lent=1.3)

    # ================================================================ 8. détour par l'Arctique
    add("8", [95, 70, 1.45], L("Route maritime du Nord, août 2017", "Northern Sea Route, August 2017"), ["III.1"],
        labels=["hammerfest", "coree", "m_nsr"], cles=["nsr", "nwp"],
        arrows=[Ligne(NSR_L, NSR, 2.8, id="nsr", nohead=True, garde=True, dur=2.6),
                Ligne([(23.7, 71.2), (33, 71.8), (43, 72.6), (58, 71.6), (66, 73.0), (80, 76.4), (104, 78.4), (120, 77.1), (140, 76.1), (160, 71.4),
                       (180, 70.2), (-172, 67.2), (-169.5, 64.0), (-175, 60.5), (170, 55.0), (156, 48.0), (143, 41.5), (132.5, 36.8), (127.4, 35.8)],
                      ROUGE, 2.2, id="margerie", dash=True, dur=3.2, dt=1.4)])
    add("8", [-72, 70, 2.0], L("Passage du Nord-Ouest, janvier 2025", "Northwest Passage, January 2025"), ["III.2"],
        labels=["l_groenland", "l_canada", "m_nwp"], st={"p:GRL": [QUAD, None]}, cles=["k_grl", "nwp", "nsr"],
        arrows=[Ligne(NWP_L, NWP, 2.8, id="nwp", nohead=True, garde=True, dur=2.6)])
    add("8", [-42, 68, 3.2], L("Groenland", "Greenland"), ["III.3"], labels=["nuuk", "l_groenland"], cles=["k_grl", "nwp"])
    add("8", [-98, 71, 2.6], L("Passage du Nord-Ouest", "Northwest Passage"), ["III.4"], labels=["m_nwp", "kuujjuaq", "l_canada"],
        st={"p:GRL": None}, cles=["nwp"])
    add("8", [10, 88, 1.55], L("L'Arctique, entre puissances", "The Arctic, between powers"), ["III.5"],
        labels=["l_russie", "l_canada", "l_groenland", "m_arctique"],
        st={"p:RUS": [RUS, None], "p:CHN": [CHN, None], "p:USA": [USA, None], "p:CAN": [QUAD, None]}, cles=["russie", "chine", "usa", "k_can", "nsr", "nwp", "tsr"],
        arrows=[Ligne(TSR_L, TSR, 2.4, id="tsr", nohead=True, dash=True, garde=True, dur=2.4)])
    add("8", [50, 72, 2.6], L("Russie, 2026", "Russia, 2026"), ["III.6"], labels=["murmansk", "l_russie"],
        st={"p:CHN": None, "p:USA": None, "p:CAN": None}, cles=["russie", "base", "nsr"])
    add("8", [-48, 67, 3.2], L("Groenland, communautés rurales", "Greenland, rural communities"), ["III.7"], labels=["nuuk", "l_groenland"],
        st={"p:RUS": None}, cles=["nwp"])

    # ================================================================ 9. le retour par le cap de Bonne-Espérance
    add("9", [-12, -20, 1.6], L("Atlantique Sud et large du Pérou, 2018-2019", "South Atlantic and off Peru, 2018–2019"), ["II.4"], escale="atlsud",
        labels=["m_hautemer"], pins=["weiyu"], cles=NAV + ["fal"], lent=1.5)
    add("9", [-40, -32, 1.15], L("Malouines, Sainte-Hélène, Pitcairn", "Falklands, Saint Helena, Pitcairn"), ["II.1"],
        labels=["malouines", "helene"], st={"zee_gbr": [ZEEF, ZEEH], "p:GBR": [GBR, None]}, cles=["zee", "ru", "navire"])
    add("9", [22, -30, 3.0], L("Le cap de Bonne-Espérance, 2023-2026", "The Cape of Good Hope, 2023–2026"), ["II.9"], ex=["II.9:a0"], escale="cap",
        titre=L("Le cap de Bonne-Espérance, route de rechange quand la mer Rouge n'est pas sûre",
                "The Cape of Good Hope, the fallback route when the Red Sea is unsafe"),
        labels=["capbe"], st={"p:GBR": None}, cles=NAV + ["cap"])
    add("9", [42, -19, 3.6], L("Le canal du Mozambique", "The Mozambique Channel"), ["V.10"], escale="madasud",
        labels=["m_mozambique", "eparses"], pins=["afungi"], cles=NAV + ["zee"])
    add("9", [60, -30, 2.2], L("La Réunion, Mayotte, les îles Éparses, les Terres australes", "Réunion, Mayotte, the Scattered Islands, the Southern Lands"),
        ["V.1"], escale="reunion", labels=["reunion", "mayotte", "eparses", "kerguelen"], st={"p:FRA": [FRA, None]}, cles=NAV + ["zee", "france"])

    # ================================================================ synthèse
    add("Bilan", [62, 40, 0.98], L("Retour à Singapour · synthèse", "Back to Singapore · synthesis"), ["V.13"], escale="fin",
        labels=["l_asie", "l_europe", "m_arctique", "m_indien"], st={**centres(True), "p:FRA": None},
        cles=["navire", "fait", "cap", "nsr", "nwp", "tsr", "zee", "detroit", "port", "base", "centres"], d=20, lent=1.4)
    return S
