"""Cartes de H4 (fin de la guerre et début de la guerre froide), en anglais et en français, pour la fiche PDF et pour le site.

Usage : python3 h4.py DOSSIER_DONNEES [--site]
  DOSSIER_DONNEES reçoit les fonds téléchargés (non versionnés) :
  - CShapes 2.0 (ICR, ETH Zurich) : frontières des États à une date (1937 et 1949) ;
  - Natural Earth : terres (50m), Länder allemands (admin 1, 10m) pour les zones d'occupation ;
  - historical-basemaps (aourednik), world_1930 : l'Empire du Japon et la Mandchourie.
Sortie : cartes/H4-<carte>-<en|fr>.svg (fiche ; la grande carte s'appelle H4-<en|fr>.svg) ;
avec --site, un JSON (géométrie commune + textes par langue) sur la sortie standard, que lit outils/dnl-hist/h4/integrer.py.
Approximations signalées dans les légendes : zones d'occupation (limite franco-américaine du Bade-Wurtemberg), secteurs de Berlin,
flèches des offensives (schématiques).
"""
import json, os, re, sys, datetime as dt, urllib.request
from shapely.geometry import shape, box, Point
from shapely.ops import unary_union
from shapely.affinity import translate
from cartes import Carte, SEA, LAND, EDGE, SLATE, WINE, WINE_L, GOLD, GOLD_L, GEO

ICI = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "cshapes.geojson": "https://icr.ethz.ch/data/cshapes/CShapes-2.0.geojson",
    "ne_50m_land.geojson": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_land.geojson",
    "ne_10m_admin_1_states_provinces.geojson": "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_10m_admin_1_states_provinces.geojson",
    "world_1930.geojson": "https://raw.githubusercontent.com/aourednik/historical-basemaps/master/geojson/world_1930.geojson",
}
NATO, MARSHALL, USSR, SAT, YOUGO, AUTRE = "#2F5E8E", "#BCD0E3", "#8E2F2A", "#E3B3AC", "#EBDDB5", "#E3DED2"
US_Z, UK_Z, FR_Z, SU_Z = "#7FA3C6", "#A9C49A", "#D9C27E", "#D79A90"


def charger(dossier):
    os.makedirs(dossier, exist_ok=True)
    out = {}
    for nom, url in SOURCES.items():
        p = os.path.join(dossier, nom)
        if not os.path.exists(p):
            urllib.request.urlretrieve(url, p)
        out[nom] = json.load(open(p, encoding="utf-8"))
    return out


def etats(D, date, tol):
    jour = lambda s: dt.datetime.strptime(s.split()[0], "%d.%m.%Y").date()
    out = {}
    for ft in D["cshapes.geojson"]["features"]:
        p = ft["properties"]
        if jour(p["gwsdate"]) <= date <= jour(p["gwedate"]):
            out[p["cntry_name"]] = shape(ft["geometry"]).buffer(0).simplify(tol, preserve_topology=True)
    return out


def terres(D, tol, cadre):
    g = unary_union([shape(f["geometry"]).buffer(0) for f in D["ne_50m_land.geojson"]["features"]])
    return g.intersection(cadre.buffer(2)).simplify(tol, preserve_topology=True)


L = lambda en, fr: {"en": en, "fr": fr}


class Carte(Carte):
    """Ajoute la pointe de flèche bleue (Alliés occidentaux) et une pointe claire pour le liseré des flèches."""

    def svg(self, motifs=""):
        m = "".join('<marker id="pointe-%s" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0,0L10,5L0,10z" fill="%s"/></marker>' % (c.strip("#"), c) for c in ("#2F5E8E", "#F7F3EA"))
        return super().svg(m + motifs)


# ---------------------------------------------------------------- 1. l'Europe coupée en deux (1949)
def europe49(D, lang):
    c = Carte(-11.5, 42.5, 34.5, 63.5, 1000)
    E = etats(D, dt.date(1949, 12, 31), 0.045)
    c.zone(terres(D, 0.045, c.cadre), LAND, EDGE, 0.5)
    nato = ["United Kingdom", "France", "Belgium", "Netherlands", "Luxembourg", "Norway", "Denmark", "Iceland", "Italy/Sardinia", "Portugal"]
    marshall = ["German Federal Republic", "Austria", "Greece", "Turkey (Ottoman Empire)", "Ireland", "Sweden"]
    sat = ["Poland", "Czechoslovakia", "Hungary", "Rumania", "Bulgaria", "Albania", "German Democratic Republic"]
    col = {n: NATO for n in nato}
    col.update({n: MARSHALL for n in marshall})
    col.update({n: SAT for n in sat})
    col.update({"Russia (Soviet Union)": USSR, "Yugoslavia": YOUGO})
    for n, g in E.items():
        c.zone(g, col.get(n, AUTRE), "#FFFFFF", 0.6)
    est = unary_union([E[n] for n in sat + ["Russia (Soviet Union)", "Yugoslavia"]]).buffer(0.02)
    ouest = unary_union([E[n] for n in ("German Federal Republic", "Austria", "Italy/Sardinia")]).buffer(0.09)
    rideau = est.boundary.intersection(ouest)
    for seg in getattr(rideau, "geoms", [rideau]):
        if seg.length > 0.2 and hasattr(seg, "coords"):
            c.trait(list(seg.coords), "#F7F3EA", 6.5)
            c.trait(list(seg.coords), "#1E1E1E", 3.2)
    F = lang == "fr"
    c.texte(14.55, 54.15, "Stettin", 11.5, 700, SLATE, italique=True)
    c.texte(12.6, 45.35, "Trieste", 11.5, 700, SLATE, italique=True)
    c.texte(10.4, 53.05, "rideau de fer" if F else "iron curtain", 13, 700, "#1E1E1E", ancre="end", italique=True)
    labs = [("URSS" if F else "USSR", 36.0, 57.5, "#fff"), ("RFA" if F else "FRG", 9.3, 50.9, SLATE), ("RDA" if F else "GDR", 12.6, 51.4, SLATE),
            ("POLOGNE" if F else "POLAND", 19.3, 52.4, SLATE), ("FRANCE", 2.3, 46.6, "#fff"), ("ROYAUME-\nUNI" if F else "UNITED\nKINGDOM", -1.9, 53.2, "#fff"),
            ("ITALIE" if F else "ITALY", 12.6, 42.9, "#fff"), ("ESPAGNE" if F else "SPAIN", -3.9, 40.0, SLATE), ("YOUGOSLAVIE" if F else "YUGOSLAVIA", 17.4, 44.6, SLATE),
            ("TURQUIE" if F else "TURKEY", 35.0, 39.3, SLATE), ("GRÈCE" if F else "GREECE", 22.0, 39.6, SLATE), ("SUÈDE" if F else "SWEDEN", 15.3, 62.0, SLATE),
            ("FINLANDE" if F else "FINLAND", 26.5, 62.8, SLATE), ("AUTRICHE" if F else "AUSTRIA", 14.3, 47.75, SLATE), ("ROUMANIE" if F else "ROMANIA", 24.8, 46.2, SLATE),
            ("NORVÈGE" if F else "NORWAY", 8.9, 61.0, "#fff")]
    for t, x, y, co in labs:
        c.texte(x, y, t, 11.5, 700, co, halo=co == SLATE)
    # Kominform : de Belgrade à Bucarest (1948)
    c.fleche((20.6, 44.7), (25.9, 44.45), SLATE, 2.2, -0.35)
    pts = [(34.16, 44.50, 26, 18), (13.06, 52.40, -30, -18), (13.40, 52.52, 28, -22), (11.08, 49.45, -30, 14), (2.35, 48.86, -30, -14),
           (14.42, 50.09, 26, 14), (19.04, 47.50, 30, -4), (20.46, 44.82, 10, 30), (26.10, 44.43, 22, 22), (23.73, 37.98, -28, 6)]
    for n, (x, y, dx, dy) in enumerate(pts, 1):
        c.repere(x, y, n, dx, dy)
    return c


# ---------------------------------------------------------------- 2. l'Allemagne occupée et le blocus de Berlin
def allemagne(D, lang):
    c = Carte(5.0, 16.2, 46.9, 55.3, 760)
    E = etats(D, dt.date(1949, 12, 31), 0.02)
    c.zone(terres(D, 0.02, c.cadre), LAND, EDGE, 0.5)
    for n, g in E.items():
        if n not in ("German Federal Republic", "German Democratic Republic"):
            c.zone(g, "#ECE6D8", EDGE, 0.6)
    lander = {}
    for ft in D["ne_10m_admin_1_states_provinces.geojson"]["features"]:
        p = ft["properties"]
        if p.get("admin") == "Germany":
            lander[p["name"]] = shape(ft["geometry"]).buffer(0).simplify(0.014, preserve_topology=True)
    bw = lander["Baden-Württemberg"]
    nord = box(5, 48.72, 16, 56)
    zones = {
        "us": unary_union([lander["Bayern"], lander["Hessen"], lander["Bremen"], bw.intersection(nord)]),
        "uk": unary_union([lander[n] for n in ("Schleswig-Holstein", "Hamburg", "Niedersachsen", "Nordrhein-Westfalen")]),
        "fr": unary_union([lander["Rheinland-Pfalz"], lander["Saarland"], bw.difference(nord)]),
        "su": unary_union([lander[n] for n in ("Mecklenburg-Vorpommern", "Brandenburg", "Sachsen", "Sachsen-Anhalt", "Thüringen")]),
    }
    for k, coul in (("us", US_Z), ("uk", UK_Z), ("fr", FR_Z), ("su", SU_Z)):
        zones[k] = zones[k].buffer(0.004).buffer(-0.004).simplify(0.012, preserve_topology=True)
        c.zone(zones[k], coul, "#FFFFFF", 0.9)
    berlin = lander["Berlin"]
    ouest_b = berlin.intersection(box(5, 46, 13.43, 56))
    c.zone(berlin.difference(ouest_b), SU_Z, SLATE, 0.8)
    c.zone(ouest_b, "#2F5E8E", SLATE, 0.8)
    # limite entre zones occidentales et zone soviétique (future frontière RFA / RDA)
    lim = zones["su"].buffer(0.01).boundary.intersection(unary_union([zones["us"], zones["uk"]]).buffer(0.06))
    for seg in getattr(lim, "geoms", [lim]):
        if seg.length > 0.1 and hasattr(seg, "coords"):
            c.trait(list(seg.coords), "#1E1E1E", 2.4, 'stroke-dasharray="7 4"')
    # les trois couloirs aériens du pont aérien
    for a in ((10.0, 53.55), (9.05, 52.27), (8.68, 50.11)):
        c.fleche(a, (13.2, 52.5), "#F7F3EA", 5.2, 0.0)
        c.fleche(a, (13.2, 52.5), GOLD, 2.8, 0.0)
    F = lang == "fr"
    labs = [("ZONE\nAMÉRICAINE" if F else "AMERICAN\nZONE", 10.9, 49.0), ("ZONE\nBRITANNIQUE" if F else "BRITISH\nZONE", 8.3, 52.6),
            ("ZONE\nFRANÇAISE" if F else "FRENCH\nZONE", 7.25, 49.55), ("ZONE\nSOVIÉTIQUE" if F else "SOVIET\nZONE", 12.4, 51.3)]
    for t, x, y in labs:
        c.texte(x, y, t, 12, 700, SLATE)
    for t, x, y in [("Hambourg" if F else "Hamburg", 10.0, 53.82), ("Francfort" if F else "Frankfurt", 8.68, 49.88), ("Hanovre" if F else "Hanover", 9.05, 52.05)]:
        c.texte(x, y, t, 11, 600, SLATE, italique=True)
    c.texte(9.6, 51.55, "pont aérien" if F else "airlift", 12, 700, "#8A6A2E", italique=True)
    pts = [(13.40, 52.52, 30, -20), (13.06, 52.40, 26, 22), (11.08, 49.45, 30, 12)]
    for n, (x, y, dx, dy) in enumerate(pts, 1):
        c.repere(x, y, n, dx, dy)
    return c


# ---------------------------------------------------------------- 3. la défaite de l'Allemagne (1944-1945)
def victoire(D, lang):
    c = Carte(-6.5, 31.0, 41.5, 56.5, 1000)
    E = etats(D, dt.date(1937, 12, 31), 0.03)
    c.zone(terres(D, 0.03, c.cadre), LAND, EDGE, 0.5)
    for n, g in E.items():
        c.zone(g, "#5E1C19" if n == "Germany (Prussia)" else LAND, "#FFFFFF" if n == "Germany (Prussia)" else EDGE, 0.6)
    BLEU = "#2F5E8E"
    fl = [((-1.2, 50.7), (-0.5, 49.35), BLEU, 0.0), ((-0.2, 49.1), (4.0, 50.4), BLEU, -0.15), ((6.7, 42.3), (6.3, 43.2), BLEU, 0.0), ((5.0, 43.9), (5.8, 47.6), BLEU, 0.1),
          ((6.5, 50.4), (5.3, 50.05), SLATE, 0.0), ((6.9, 51.3), (10.8, 51.9), BLEU, -0.1), ((7.6, 49.4), (11.0, 48.6), BLEU, 0.1),
          ((21.0, 52.0), (15.2, 52.4), USSR, 0.08)]
    for a, b, col, k in fl:
        c.fleche(a, b, "#F7F3EA", 6, k)
        c.fleche(a, b, col, 3.2, k)
    F = lang == "fr"
    labs = [("ALLEMAGNE\n(frontières de 1937)" if F else "GERMANY\n(1937 borders)", 12.4, 50.55, "#fff"), ("FRANCE", 2.0, 46.6, SLATE),
            ("POLOGNE" if F else "POLAND", 19.8, 51.2, SLATE), ("URSS" if F else "USSR", 28.8, 54.0, SLATE)]
    for t, x, y, co in labs:
        c.texte(x, y, t, 11.5, 700, co, halo=co == SLATE, italique=t in ("Rhin", "Rhine", "Oder", "Vistule", "Vistula"))
    pts = [(-0.6, 49.35, -28, 18), (6.3, 43.2, 28, 14), (5.9, 50.25, -26, -22), (7.23, 50.58, -4, 34), (20.3, 52.2, 0, -28), (13.40, 52.52, 26, -18), (13.74, 51.05, 26, 16)]
    for n, (x, y, dx, dy) in enumerate(pts, 1):
        c.repere(x, y, n, dx, dy)
    return c


# ---------------------------------------------------------------- 4. la fin de la guerre dans le Pacifique
def pacifique(D, lang):
    c = Carte(98.0, 186.0, -16.0, 52.0, 1000, corr=False)
    g0 = unary_union([shape(f["geometry"]).buffer(0) for f in D["ne_50m_land.geojson"]["features"]])
    terre = unary_union([g0.intersection(box(98, -20, 180, 60)), translate(g0.intersection(box(-180, -20, -170, 60)), 360)])
    c.zone(terre.simplify(0.05, preserve_topology=True), LAND, EDGE, 0.5)
    W = {}
    for ft in D["world_1930.geojson"]["features"]:
        W.setdefault(str(ft["properties"]["NAME"]), []).append(shape(ft["geometry"]).buffer(0))
    japon = unary_union(W["Empire of Japan"]).simplify(0.05, preserve_topology=True)
    mand = unary_union(W["Manchuria"]).simplify(0.05, preserve_topology=True)
    c.zone(japon, "#5E1C19", "#FFFFFF", 0.6)
    c.zone(mand, WINE_L, "#FFFFFF", 0.6)
    BLEU = "#2F5E8E"
    saut = [(160.0, -9.4), (152.0, -3.5), (145.5, 14.5), (139.5, 30.0)]
    for a, b in zip(saut, saut[1:]):
        c.fleche(a, b, "#F7F3EA", 5.4, 0.2)
        c.fleche(a, b, BLEU, 2.8, 0.2, dash=True)
    c.fleche((131.0, 49.5), (126.5, 45.0), "#F7F3EA", 5.6, 0.0)
    c.fleche((131.0, 49.5), (126.5, 45.0), USSR, 3.2, 0.0)
    F = lang == "fr"
    labs = [("JAPON" if F else "JAPAN", 138.6, 39.5, "#fff"), ("MANDCHOURIE" if F else "MANCHURIA", 122.6, 43.4, SLATE), ("CHINE" if F else "CHINA", 108.0, 33.0, SLATE),
            ("URSS" if F else "USSR", 118.0, 50.6, SLATE), ("AUSTRALIE" if F else "AUSTRALIA", 135.0, -14.0, SLATE),
            ("océan Pacifique" if F else "Pacific Ocean", 170.0, 10.0, "#5C7A8C"), ("« saute-mouton »\n(schématique)" if F else "“leapfrogging”\n(schematic)", 160.5, 5.0, BLEU)]
    for t, x, y, co in labs:
        c.texte(x, y, t, 12, 700, co, halo=co != "#fff", italique=co in ("#5C7A8C", BLEU))
    pts = [(182.63, 28.21, -28, 22), (160.0, -9.6, -30, 14), (139.69, 35.69, 30, 4), (132.46, 34.39, -8, 30), (129.87, 32.75, -30, 14), (127.0, 45.5, 30, 12)]
    for n, (x, y, dx, dy) in enumerate(pts, 1):
        c.repere(x, y, n, dx, dy)
    return c


CARTES = {"europe49": europe49, "allemagne": allemagne, "victoire": victoire, "pacifique": pacifique}


def pour_site(D):
    """Géométrie commune aux deux langues + textes propres à chaque langue."""
    out = {}
    for nom, f in CARTES.items():
        a, b = f(D, "en"), f(D, "fr")
        assert len(a.parts) == len(b.parts)
        base = [p for p, q in zip(a.parts, b.parts) if p == q]
        en = [p for p, q in zip(a.parts, b.parts) if p != q]
        fr = [q for p, q in zip(a.parts, b.parts) if p != q]
        def chemin(m):
            d = re.sub(r"-?\d+\.\d+", lambda n: str(round(float(n.group(0)))), m.group(0))
            return re.sub(r"(L-?\d+,-?\d+)(?:\1)+", r"\1", re.sub(r"(M-?\d+,-?\d+)(?:L(-?\d+,-?\d+))", lambda q: q.group(0), d))
        entier = lambda t: re.sub(r'd="[^"]*"', chemin, t)
        base, en, fr = [entier(p) for p in base], [entier(p) for p in en], [entier(p) for p in fr]
        s = a.svg()
        defs = s[s.index("<defs>"):s.index("</defs>") + 7]
        out[nom] = {"w": a.w, "h": a.h, "defs": defs, "base": "".join(base), "en": "".join(en), "fr": "".join(fr)}
    return out


if __name__ == "__main__":
    D = charger(sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(ICI, ".donnees"))
    if "--site" in sys.argv:
        print(json.dumps(pour_site(D), ensure_ascii=False))
    else:
        for nom, f in CARTES.items():
            for lang in ("en", "fr"):
                fichier = os.path.join(ICI, "cartes", ("H4-%s.svg" % lang) if nom == "europe49" else ("H4-%s-%s.svg" % (nom, lang)))
                s = f(D, lang).svg()
                open(fichier, "w", encoding="utf-8").write(s)
                print(os.path.basename(fichier), len(s) // 1024, "Ko")
