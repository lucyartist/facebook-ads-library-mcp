# Tierarzt-Software Werbung auf Facebook finden

## 📋 Überblick

Dieses Projekt analysiert die Facebook-Werbung von Tierarzt-Software-Anbietern. Es durchsucht die öffentliche Facebook Ads Library und zeigt dir:

- **Welche Tierarzt-Software** aktuell auf Facebook wirbt
- **Wie viele Anzeigen** sie schalten
- **Welche Botschaften** sie verwenden
- **Bild vs. Video** Ads Verteilung
- Vergleich zwischen **deutschen und internationalen** Anbietern

## 🎯 Was das Skript findet

### Deutsche Tierarzt-Software:
- VetOffice
- debevet
- Vetera
- inbehandlung
- VetDream
- SoftPac Tierarzt

### Internationale Tierarzt-Software:
- IDEXX Neo
- ezyVet
- Provet Cloud
- Digitail
- Covetrus
- Avimark
- Impromed
- Cornerstone
- und viele mehr...

## 🚀 Setup (Einmalig erforderlich)

### Schritt 1: API-Key besorgen

Du benötigst einen **ScrapeCreators API-Key** um die Facebook Ads Library zu durchsuchen:

1. Gehe zu [ScrapeCreators.com](https://scrapecreators.com/?via=tntm)
2. Erstelle einen kostenlosen Account
3. Kopiere deinen API-Key aus dem Dashboard

**Kosten:**
- Erste Abfragen sind oft kostenlos
- Danach ca. $0.01-0.05 pro Abfrage
- Ideal für Marktanalysen

### Schritt 2: .env Datei erstellen

```bash
cd /home/user/facebook-ads-library-mcp
cp .env.template .env
nano .env  # oder ein anderer Editor
```

Füge deinen API-Key ein:
```
SCRAPECREATORS_API_KEY=dein_echter_api_key_hier
```

Speichern und schließen (Ctrl+X, dann Y, dann Enter in nano).

## 🔍 Suche starten

Sobald der API-Key konfiguriert ist:

```bash
cd /home/user/facebook-ads-library-mcp
./venv/bin/python search_veterinary_software.py
```

## 📊 Was du erhältst

### In der Console:
- Liste aller gefundenen Marken
- Anzahl der aktiven Anzeigen pro Marke
- Sample-Werbebotschaften
- Bild vs. Video Statistiken
- Marktübersicht

### Als Datei:
- `veterinary_software_ads_analysis.json` - Vollständige Daten für weitere Analyse

## 💡 Beispiel-Output

```
================================================================================
VETERINARY SOFTWARE - FACEBOOK ADS ANALYSIS
================================================================================

Searching for 25 veterinary software brands...

STEP 1: Finding brand Platform IDs in Facebook Ads Library...
--------------------------------------------------------------------------------
✅ Search completed!
   - Brands searched: 25
   - Brands found: 12
   - Brands not found: 13
   - Total platform IDs found: 15

BRANDS FOUND ON FACEBOOK:
--------------------------------------------------------------------------------
✓ ezyVet
  └─ ezyVet: 123456789
✓ IDEXX Neo
  └─ IDEXX: 987654321
...

STEP 2: Retrieving current ads for 15 brands...
--------------------------------------------------------------------------------
✅ Ads retrieved!
   - Total ads found: 127
   - Brands with ads: 10

DETAILED AD ANALYSIS:
================================================================================

📱 EZYVET
   Platform ID: 123456789
   Active Ads: 15

   Ad Types:
   └─ Images: 10
   └─ Videos: 5

   Sample Ad Messages:
   1. Streamline your veterinary practice with cloud-based software...
   2. Join 5000+ vets who trust ezyVet for practice management...
   3. Book a demo today and see why vets love ezyVet...
```

## 🔬 Erweiterte Analyse

### Einzelne Ad-Bilder analysieren:

Das Projekt kann auch **visuelle Analyse** von Werbebildern durchführen:

```python
from mcp_server import analyze_ad_image

# Analysiere ein spezifisches Werbebild
result = analyze_ad_image(
    media_url="https://...",  # URL aus den Ad-Daten
    brand_name="ezyVet",
    ad_id="123456"
)
```

Das gibt dir Details zu:
- Farben und visueller Stil
- Text-Elemente (Headlines, CTAs)
- Personen im Bild
- Layout und Komposition
- Marketing-Strategie

### Video-Ads analysieren:

Für Video-Ads benötigst du zusätzlich einen **Gemini API-Key**:

```bash
# In .env hinzufügen:
GEMINI_API_KEY=dein_gemini_key
```

Dann:
```python
from mcp_server import analyze_ad_video

result = analyze_ad_video(
    media_url="https://...",
    brand_name="ezyVet"
)
```

## 📈 Use Cases

**Marktforschung:**
- Welche Tierarzt-Software investiert am meisten in Facebook Ads?
- Wie unterscheiden sich deutsche von internationalen Anbietern?

**Wettbewerbsanalyse:**
- Was sind die Haupt-Botschaften der Konkurrenz?
- Nutzen sie eher Bild- oder Video-Ads?

**Marketing-Strategie:**
- Welche visuellen Elemente werden genutzt?
- Welche Call-to-Actions funktionieren?

**Produkt-Positionierung:**
- Wie positionieren sich verschiedene Anbieter?
- Welche Features werden hervorgehoben?

## 🛠️ Anpassungen

Du kannst die Marken-Liste in `search_veterinary_software.py` anpassen:

```python
veterinary_brands = [
    "Deine Marke",
    "Weitere Marke",
    # ...
]
```

## 📚 Weitere Features

Das MCP Server Projekt bietet noch mehr:

- **Batch-Verarbeitung**: Mehrere Marken gleichzeitig
- **Video-Batch-Analyse**: 88% Token-Ersparnis
- **Smart Caching**: Reduziert API-Kosten
- **Cache-Suche**: Finde früher analysierte Ads

Siehe `readme.md` für alle Features.

## ❓ Troubleshooting

**"API Key Not Found Error":**
- Stelle sicher, dass `.env` existiert (nicht `.env.template`)
- Key ohne Anführungszeichen einfügen
- Datei muss im Projekt-Root liegen

**"No brands found":**
- Manche Marken nutzen andere Namen für Werbung
- Probiere Variationen (z.B. "VetOffice" vs "Vet Office")
- Nicht alle Software wirbt auf Facebook

**"Credit exhausted":**
- Du hast deine ScrapeCreators Credits aufgebraucht
- Gehe zu [ScrapeCreators Dashboard](https://scrapecreators.com/dashboard)
- Kaufe weitere Credits (sehr günstig)

## 📞 Support

Für Fragen zum Projekt:
- GitHub Issues: [facebook-ads-library-mcp](https://github.com/talknerdytome-labs/facebook-ads-library-mcp)
- Feedback: feedback@usegala.com
