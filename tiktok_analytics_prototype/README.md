# TikTok Analytics Prototype (Half-automated)

## Innehåll i paketet
- template.csv — Google Sheets CSV-template med kolumnrubriker.
- ocr_extract.py — Enkel OCR parser (pytesseract) + exempel på regex parsing.
- backend_example.py — Flask-backend som tar emot en bild och kör OCR, returnerar JSON.
- gpt_call_example.py — Exempel på hur du anropar GPT-5 API (ersätt med din nyckel & endpoint).
- frontend_example.html — Enkel upload-form för att testa backend lokalt.

## Snabbstart (lokalt)
1. Installera Python dependencies (rekommenderat virtuellt env):
   ```bash
   python -m venv venv
   source venv/bin/activate   # eller venv\Scripts\activate på Windows
   pip install flask pillow pytesseract requests opencv-python
   ```
2. Installera Tesseract på systemet (Ubuntu):
   ```bash
   sudo apt update && sudo apt install -y tesseract-ocr tesseract-ocr-swe
   ```
3. Starta backend:
   ```bash
   python backend_example.py
   ```
4. Öppna `frontend_example.html` i webbläsaren och klicka Upload (seite ska peka på localhost:8000 om du hostar backend lokalt).

## Zapier / Make integration (snabbtips)
- Bygg ett Zap som aktiveras när du sparar en ny fil i en Google Drive-mapp (screenshot). Zapier → skicka fil till din backend `/upload` endpoint (POST) → få tillbaka JSON → lägg till rad i Google Sheets via Zapier.
- Alternativt kan du använda Make (Integromat) för bättre filhantering + retries.

## Nästa steg (för mig att bygga åt dig eller hjälpa dig deploya)
1. Jag kan deploya backend till Heroku / Render / Fly och ge dig en live endpoint. (~1–2 timmar)
2. Jag kan lägga till Google Vision API istället för Tesseract för bättre OCR (kostar per bild). (~1 timme)
3. Jag kan skriva produktionstestad OCR parsing för TikTok Analytics-screenshots (specifika layouts). (~3–6 timmar)
4. Jag kan koppla GPT-5 API och skapa en snygg PDF/dashboards genom att använda Google Sheets + Data Studio / Supabase + Next.js. (~1–3 dagar beroende på scope)

## GDPR / integritet
- Om användare laddar upp screenshots, spara endast vad som behövs eller anonymisera innan lagring.
- För full-auto via TikTok OAuth, be users consentera och spara tokens säkert.

## Hjälp mig börja
Om du vill så kan jag:
- Deploya en första version (backend + OCR + GPT-5 pipeline) på en server och ge dig en enkel webapp att testa.
- Eller skicka en zip-fil med allt så du kan köra lokalt (följer med i detta paket).

Säg vad du vill göra härnäst — vill du att jag deployar en demo (jag kan ge steg-för-steg och deploya åt dig), eller vill du ladda ner paketet och köra lokalt först?
