# Infrarotstrahlung · interaktive Folien

Web-Anwendung für den Physikvortrag zur Infrarotstrahlung, aufgebaut wie ein Foliendeck.

**Aufruf:** https://suppwisegit.github.io/infrarot-strahlung/

## Bedienung

- `→` / `←` / Leertaste: blättern (auf dem Handy: wischen oder die Pfeile unten links)
- `E`: leere Erklärfolie mit Überschrift, zurück mit `E` oder `Esc`
- `F`: Vollbild
- `#5` an die Adresse hängen: direkt zur 5. Folie springen

## Folien

1. Titel
2. Bereiche und Bezeichnungen der Infrarotstrahlung (Spektrum mit Zeiger)
3. Nachweisexperiment von Herschel, 1800 (Animation, Thermometer ziehbar)
4. Thermische und photoelektrische Empfänger (IR-Puls, Signalverlauf)
5. Plancksches Strahlungsgesetz (Temperaturregler, Anteile infrarot und sichtbar)
6. Adlernebel im sichtbaren Licht und im Infraroten (Vergleichsbalken)
7. Infrarotquellen zur Wärmeerzeugung (Leistungsregler, Lackhärtung)
8. Berührungslose Temperaturmessung (Zeiger über der Szene)
9. Thermografie (Übergang zum Wärmebild, Zonen abfragen)
10. Chemische Analyse (Schwingungsarten des Wassermoleküls, Spektrum, Konzentration)
11. Infrarot-Astronomie (Sichtbar/Infrarot, Staub, atmosphärische Fenster)
12. Lichtschranke, Fernbedienung, Glasfaser
13. Quellen und Bildnachweise

## Ändern

Alles liegt in `index.html` (kein Build-Schritt). Nach `git commit` und `git push`
baut GitHub Pages die Seite in etwa einer Minute neu.

- `img/`: Bilder, `img/credits.json`: Herkunft und Lizenzen
- `tools/fetch_images.py`: lädt die Bilder erneut von Wikimedia Commons
- `tools/deploy_api.py status`: Zustand von GitHub Pages (legt nichts an, liest nur)

## Herkunft

Textgrundlage: Arbeitsblatt „Infrarotstrahlung“ (Welt der Physik, 17.04.2009).
Die Adlernebel-Bilder stammen von ESO bzw. NASA/JPL-Caltech (siehe Folie 13),
alle übrigen Grafiken sind eigene schematische Darstellungen.
