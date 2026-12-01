"""Build assets/iiif-map.geojson for assets/iiif-map.html.

Points come from the IIIF community map (https://bit.ly/iiifmap, Google My Maps,
"IIIF Implementations and Consortium Map"). Adopters and museums carry
coordinates in the KML export. Consortium members come from the members page
of iiif.io (the KML's member folders are outdated) and are placed at city level
from the table below.

Usage: python3 scripts/iiif-map-data.py assets/iiif-map.geojson
"""
import json
import sys
import urllib.request
import xml.etree.ElementTree as ET

KML = "https://www.google.com/maps/d/kml?mid=1faJRKJpj2Vau__RDwt8af040x0GTVozp&forcekml=1"
K = "{http://www.opengis.net/kml/2.2}"

# IIIF Consortium members as listed on https://iiif.io/community/consortium/members/
# (73 members, checked December 2026), with city-level coordinates (lat, lon).
# None = location unknown, not drawn.
MEMBERS = {
    "member": {  # Champion and Full Members
        "Stanford University": (37.427, -122.170),
        "Wellcome Trust": (51.525, -0.134),
        "Yale University": (41.316, -72.922),
        "Bayerische Staatsbibliothek": (48.147, 11.580),
        "Bibliothèque nationale de France": (48.834, 2.376),
        "British Library": (51.530, -0.127),
        "Chinese University of Hong Kong": (22.419, 114.207),
        "Cornell University": (42.447, -76.483),
        "DaSCH (University of Basel)": (47.558, 7.583),
        "Europeana": (52.080, 4.310),
        "French Ministry of Culture": (48.863, 2.336),
        "J. Paul Getty Trust": (34.078, -118.474),
        "Ghent University": (51.044, 3.725),
        "Harvard University": (42.374, -71.117),
        "Indiana University": (39.168, -86.523),
        "ITHAKA": (40.741, -74.000),
        "Jisc": (51.454, -2.588),
        "Johns Hopkins University": (39.329, -76.620),
        "Kakadu Software": (-33.869, 151.209),
        "Leiden University": (52.157, 4.485),
        "National Gallery of Art": (38.891, -77.020),
        "National Library of Norway": (59.917, 10.727),
        "National Library of Finland": (60.170, 24.950),
        "National Library of the Netherlands": (52.081, 4.327),
        "National Library of Poland": (52.213, 21.005),
        "National Library of Wales": (52.414, -4.070),
        "New York Public Library": (40.753, -73.982),
        "New York University Libraries": (40.729, -73.997),
        "NC State University Libraries": (35.785, -78.682),
        "Boston Public Library and Norman B. Leventhal Map & Education Center": (42.349, -71.078),
        "Northwestern University Libraries": (42.056, -87.675),
        "OCLC": (40.099, -83.114),
        "Ohio State University": (40.007, -83.030),
        "Pennsylvania State University Libraries": (40.798, -77.860),
        "Princeton University Library": (40.343, -74.651),
        "Smithsonian Institution": (38.889, -77.026),
        "Texas A&M Libraries": (30.618, -96.336),
        "TU Delft": (52.002, 4.373),
        "University of California, Los Angeles": (34.069, -118.445),
        "University of Edinburgh": (55.944, -3.189),
        "University of Leeds": (53.807, -1.553),
        "University of Michigan": (42.278, -83.738),
        "University of Notre Dame": (41.703, -86.239),
        "University of Oxford (Bodleian Library)": (51.754, -1.254),
        "University of Toronto": (43.663, -79.396),
        "Vatican Library": (41.904, 12.454),
        "Vanderbilt University Libraries": (36.145, -86.803),
    },
    "associate": {
        "4Science": (45.464, 9.190),
        "Cambridge University": (52.204, 0.119),
        "Canadian Research Knowledge Network": (45.421, -75.697),
        "Dartmouth College": (43.703, -72.289),
        "DB Seret": (41.903, 12.496),
        "Folger Shakespeare Library": (38.889, -77.003),
        "Göttingen State and University Library": (51.539, 9.935),
        "The Huntington Library, Art Museum, and Botanical Gardens": (34.129, -118.114),
        "Kyoto University Library Network": (35.026, 135.781),
        "LYRASIS": (39.952, -75.165),
        "MediaLibraryOnLine (MLOL)": (44.494, 11.343),
        "Metropolitan New York Library Council (METRO)": (40.748, -73.992),
        "The National Archives (UK)": (51.481, -0.279),
        "National Institute of Japanese Literature": (35.712, 139.404),
        "National Library of Estonia": (59.436, 24.744),
        "National Library of Israel": (31.776, 35.198),
        "National Library of Scotland": (55.949, -3.192),
        "Notch8": (33.091, -117.264),
        "Systemik Solutions": (-33.879, 151.188),
        "University of Amsterdam": (52.369, 4.889),
        "University of Bern": (46.950, 7.438),
        "University of British Columbia Libraries": (49.268, -123.252),
        "University of Chicago Library": (41.790, -87.600),
        "University of Minnesota Libraries": (44.974, -93.235),
        "Vienna University Library": (48.213, 16.360),
        "Saint Louis University": (38.637, -90.234),
    },
}

CATEGORY = {"IIIF Adopters": "adopter", "Museums": "museum"}  # member folders of the KML are outdated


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
    for cat, members in MEMBERS.items():
        for name, ll in members.items():
            if ll is None:
                unplaced.append(name)
                continue
            features.append({"type": "Feature", "properties": {"name": name, "category": cat},
                             "geometry": {"type": "Point", "coordinates": [ll[1], ll[0]]}})
    with open(out, "w") as f:
        json.dump({"type": "FeatureCollection", "features": features}, f, ensure_ascii=False, separators=(",", ":"))
    print(len(features), "points written;", len(unplaced), "not placed:", unplaced)


if __name__ == "__main__":
    main(sys.argv[1])
