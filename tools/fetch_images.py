"""Lädt freie Bilder (Wikimedia Commons) für die Folien herunter und schreibt img/credits.json.

Aufruf: /usr/bin/python3 tools/fetch_images.py   (im Projektordner)
"""
import io
import json
import os
import re
import urllib.parse
import urllib.request

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "img")
os.makedirs(IMG, exist_ok=True)

HEADERS = {"User-Agent": "Infrarot-Schulapp/1.0 (Schulprojekt, github.com/suppwisegit)"}

# Schlüssel -> (Suchbegriffe der Reihe nach, bevorzugte Bestandteile des Dateinamens)
QUERIES = {
    "nebel-sichtbar": (["Eagle Nebula ESO visible light", "Messier 16 Eagle Nebula"],
                       ["eagle nebula from eso", "messier 16 (eagle", "eagle nebula"]),
    "nebel-infrarot": (["Eagle Nebula Spitzer infrared", "Eagle Nebula infrared"],
                       ["infrared eagle nebula", "the eagle nebula in infrared", "infrared view of the eagle"]),
    "heizung": (["Infrarot Heizstrahler", "infrared heater radiant heater"], ["heizstrahler", "infrarotheiz", "infrared heater"]),
    "thermometer": (["infrared thermometer", "Infrarotthermometer"], ["an infrared thermometer", "infrared thermometer", "infrarotthermometer"]),
    "thermografie": (["Thermografie Haus", "Wärmebild Haus", "thermal imaging house", "thermography building"],
                     ["haus", "house", "thermografie", "thermographie", "thermogram", "thermal"]),
    "teleskop": (["VISTA telescope Paranal", "infrared telescope", "UKIRT telescope"], ["vista", "ukirt", "irtf", "telescope", "teleskop"]),
    "faser": (["optical fibre light", "Glasfaser Licht"], ["red optical fibers", "fibre", "fiber", "glasfaser", "lichtwellenleiter"]),
    "fernbedienung": (["remote control television", "Fernbedienung"], ["remote", "fernbedienung"]),
}


def api(params):
    url = "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=25) as resp:
        return json.load(resp)


def strip_html(text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text or "")).strip()


def pick(pages, wanted):
    usable = [p for p in pages if p.get("imageinfo") and p["imageinfo"][0].get("width", 0) >= 500
              and p["title"].lower().endswith((".jpg", ".jpeg"))]
    for w in wanted:
        for p in usable:
            if w in p["title"].lower():
                return p
    return usable[0] if usable else None


def main():
    credits = {}
    for key, (queries, wanted) in QUERIES.items():
        page = None
        for query in queries:
            try:
                data = api({
                    "action": "query", "format": "json", "generator": "search",
                    "gsrnamespace": 6, "gsrlimit": 8, "gsrsearch": query,
                    "prop": "imageinfo", "iiprop": "url|extmetadata|size", "iiurlwidth": 1100,
                })
            except Exception as exc:
                print("   FEHLER Suche", key, repr(exc))
                continue
            pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p.get("index", 99))
            print(key, "|", query, "->", [p["title"][5:55] for p in pages[:4]])
            page = pick(pages, wanted)
            if page:
                break
        if not page:
            print("   KEINE NUTZBARE DATEI für", key)
            continue
        try:
            info = page["imageinfo"][0]
            req = urllib.request.Request(info["thumburl"], headers=HEADERS)
            with urllib.request.urlopen(req, timeout=40) as resp:
                raw = resp.read()
            im = Image.open(io.BytesIO(raw)).convert("RGB")
            im.thumbnail((1100, 1100))
            out = os.path.join(IMG, key + ".jpg")
            im.save(out, "JPEG", quality=82, optimize=True)
            meta = info.get("extmetadata", {})
            credits[key] = {
                "title": page["title"][5:],
                "page": info["descriptionurl"],
                "license": strip_html(meta.get("LicenseShortName", {}).get("value", "")),
                "artist": strip_html(meta.get("Artist", {}).get("value", ""))[:120],
                "size": os.path.getsize(out),
            }
            print("   OK", credits[key]["title"], "|", credits[key]["license"], "|", im.size)
        except Exception as exc:  # einzelnes Bild darf den Rest nicht blockieren
            print("   FEHLER Download", key, repr(exc))
    with open(os.path.join(IMG, "credits.json"), "w", encoding="utf-8") as fh:
        json.dump(credits, fh, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
