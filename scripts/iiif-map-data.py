"""Build assets/iiif-map.geojson for assets/iiif-map.html.

Points come from two sources:
- IIIF adopters (including museums): the IIIF community map (https://bit.ly/iiifmap,
  Google My Maps, "IIIF Implementations and Consortium Map"), whose KML export
  carries coordinates.
- IIIF Consortium members: the members page of iiif.io (the KML's member
  folders are outdated). Each member is matched to a Wikidata item; its
  coordinates (P625, preferred rank first) are fetched at build time. When the
  member's own item has no coordinates, a related item that does is used
  (e.g. the library building, or the parent university). Members without any
  Wikidata coordinates fall back to a manual position (city or street level).

Usage: python3 scripts/iiif-map-data.py assets/iiif-map.geojson
"""
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

KML = "https://www.google.com/maps/d/kml?mid=1faJRKJpj2Vau__RDwt8af040x0GTVozp&forcekml=1"
K = "{http://www.opengis.net/kml/2.2}"
UA = {"User-Agent": "slides-map-builder/1.0"}

# IIIF Consortium members as listed on https://iiif.io/community/consortium/members/
# (73 members, checked December 2026).
# name: (Wikidata item, item that carries the coordinates or None, manual (lat, lon) or None)
MEMBERS = {
    "member": {  # Champion and Full Members
        "Stanford University": ("Q41506", None, None),
        "Wellcome Trust": ("Q326276", "Q7981191", None),  # Wellcome Collection, Euston Road
        "Yale University": ("Q49112", None, None),
        "Bayerische Staatsbibliothek": ("Q256507", None, None),
        "Bibliothèque nationale de France": ("Q193563", None, None),
        "British Library": ("Q23308", None, None),
        "Chinese University of Hong Kong": ("Q15570", None, None),
        "Cornell University": ("Q49115", None, None),
        "DaSCH (University of Basel)": (None, None, (47.558, 7.583)),
        "Europeana": ("Q20875125", None, (52.0817, 4.3275)),  # office in the KB building, The Hague
        "French Ministry of Culture": ("Q384602", None, None),
        "J. Paul Getty Trust": ("Q2919540", None, None),
        "Ghent University": ("Q1137665", "Q611001", None),  # Ghent University Library (Book Tower)
        "Harvard University": ("Q13371", None, None),
        "Indiana University": ("Q1079140", None, None),  # Bloomington campus
        "ITHAKA": ("Q6094538", None, None),
        "Jisc": ("Q6269240", None, (51.4496, -2.5868)),  # Bristol
        "Johns Hopkins University": ("Q193727", None, None),
        "Kakadu Software": (None, None, (-33.869, 151.209)),  # Sydney
        "Leiden University": ("Q156598", None, None),
        "National Gallery of Art": ("Q214867", None, None),
        "National Library of Norway": ("Q924551", None, None),
        "National Library of Finland": ("Q420747", None, None),
        "National Library of the Netherlands": ("Q1526131", None, None),
        "National Library of Poland": ("Q856423", None, None),
        "National Library of Wales": ("Q666063", None, None),
        "New York Public Library": ("Q219555", "Q7013887", None),  # Main Branch
        "New York University Libraries": ("Q22094776", "Q3051566", None),  # Bobst Library
        "NC State University Libraries": ("Q5203611", None, None),  # D. H. Hill Jr. Library
        "Boston Public Library and Norman B. Leventhal Map & Education Center": ("Q894583", "Q7051939", None),
        "Northwestern University Libraries": ("Q615670", None, None),
        "OCLC": ("Q190593", None, (40.099, -83.114)),  # Dublin, Ohio
        "Ohio State University": ("Q309331", None, None),
        "Pennsylvania State University Libraries": ("Q7164203", None, None),
        "Princeton University Library": ("Q3297681", None, None),
        "Smithsonian Institution": ("Q131626", None, None),
        "Texas A&M Libraries": ("Q7707473", "Q49212", None),  # Texas A&M University
        "TU Delft": ("Q752663", None, None),
        "University of California, Los Angeles": ("Q174710", None, None),
        "University of Edinburgh": ("Q160302", None, None),
        "University of Leeds": ("Q503424", "Q24568958", None),  # University of Leeds Libraries
        "University of Michigan": ("Q230492", None, None),
        "University of Notre Dame": ("Q178848", None, None),
        "University of Oxford (Bodleian Library)": ("Q82133", None, None),
        "University of Toronto": ("Q180865", None, None),
        "Vatican Library": ("Q213678", None, None),
        "Vanderbilt University Libraries": ("Q16849893", None, None),
    },
    "associate": {
        "4Science": ("Q65557960", None, (45.464, 9.190)),  # Milan
        "Cambridge University": ("Q35794", None, None),
        "Canadian Research Knowledge Network": ("Q76609347", None, None),
        "Dartmouth College": ("Q49116", None, None),
        "DB Seret": (None, None, (41.903, 12.496)),  # Rome (also London)
        "Folger Shakespeare Library": ("Q728116", None, None),
        "Göttingen State and University Library": ("Q564783", None, None),
        "The Huntington Library, Art Museum, and Botanical Gardens": ("Q1400558", None, None),
        "Kyoto University Library Network": ("Q111735403", "Q336264", None),  # Kyoto University
        "LYRASIS": ("Q6709869", None, (33.7915, -84.3880)),  # Atlanta (headquarters)
        "MediaLibraryOnLine (MLOL)": ("Q104159743", None, (44.494, 11.343)),  # Bologna
        "Metropolitan New York Library Council (METRO)": ("Q15253272", None, (40.762, -73.999)),  # Manhattan
        "The National Archives (UK)": ("Q392703", None, None),
        "National Institute of Japanese Literature": ("Q4346458", None, None),
        "National Library of Estonia": ("Q609471", None, (59.4319, 24.7379)),  # Tõnismägi 2, Tallinn
        "National Library of Israel": ("Q188915", None, None),
        "National Library of Scotland": ("Q1670994", None, None),
        "Notch8": (None, None, (33.091, -117.264)),  # Carlsbad, California
        "Systemik Solutions": (None, None, (-33.879, 151.188)),  # Glebe, Sydney
        "University of Amsterdam": ("Q214341", None, None),
        "University of Bern": ("Q659080", None, None),
        "University of British Columbia Libraries": ("Q391028", None, None),  # University of British Columbia
        "University of Chicago Library": ("Q7895259", None, None),
        "University of Minnesota Libraries": ("Q7895799", "Q238101", None),  # University of Minnesota
        "Vienna University Library": ("Q1478417", None, None),
        "Saint Louis University": ("Q734774", None, None),
    },
}

CATEGORY = {"IIIF Adopters": "adopter", "Museums": "adopter"}  # member folders of the KML are outdated


def get_json(url):
    for wait in (5, 15, 40, 90):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60))
        except (urllib.error.HTTPError, json.JSONDecodeError):
            time.sleep(wait)
    raise RuntimeError("Wikidata did not answer: " + url)


def wikidata_coordinates(qids):
    """P625 of each item, preferred rank first, as {qid: (lat, lon)}."""
    found, qids = {}, sorted(set(qids))
    for i in range(0, len(qids), 50):
        data = get_json("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "wbgetentities", "ids": "|".join(qids[i:i + 50]), "props": "claims", "format": "json"}))
        for qid, entity in data.get("entities", {}).items():
            claims = [c for c in entity.get("claims", {}).get("P625", []) if c["mainsnak"].get("datavalue")]
            claims.sort(key=lambda c: c.get("rank") != "preferred")
            if claims:
                v = claims[0]["mainsnak"]["datavalue"]["value"]
                found[qid] = (v["latitude"], v["longitude"])
        time.sleep(2)
    return found


def main(out):
    root = ET.fromstring(urllib.request.urlopen(KML, timeout=60).read())
    features, unplaced = [], []
    for folder in root.iter(K + "Folder"):
        cat = CATEGORY.get(folder.find(K + "name").text)
        if not cat:
            continue
        for pm in folder.findall(K + "Placemark"):
            name = " ".join((pm.find(K + "name").text or "").split())
            coords = pm.find(".//" + K + "coordinates")
            if coords is None:
                unplaced.append(name)
                continue
            lon, lat = map(float, coords.text.strip().split(",")[:2])
            features.append({"type": "Feature", "properties": {"name": name, "category": cat},
                             "geometry": {"type": "Point", "coordinates": [round(lon, 4), round(lat, 4)]}})

    wanted = [c or q for members in MEMBERS.values() for q, c, _ in members.values() if c or q]
    wd = wikidata_coordinates(wanted)
    sources = {"wikidata": 0, "manual": 0}
    for cat, members in MEMBERS.items():
        for name, (qid, coord_qid, manual) in members.items():
            ll = wd.get(coord_qid or qid) if (coord_qid or qid) else None
            source = "wikidata"
            if ll is None:
                ll, source = manual, "manual"
            if ll is None:
                unplaced.append(name)
                continue
            sources[source] += 1
            props = {"name": name, "category": cat}
            if qid:
                props["wikidata"] = qid
            features.append({"type": "Feature", "properties": props,
                             "geometry": {"type": "Point", "coordinates": [round(ll[1], 5), round(ll[0], 5)]}})
    with open(out, "w") as f:
        json.dump({"type": "FeatureCollection", "features": features}, f, ensure_ascii=False, separators=(",", ":"))
    print(len(features), "points written; members from", sources, ";", len(unplaced), "not placed:", unplaced)


if __name__ == "__main__":
    main(sys.argv[1])
