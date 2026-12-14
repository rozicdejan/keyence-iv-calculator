# Keyence IV4 Calculator

Streamlit aplikacija za hitro inženirsko odločanje pri izbiri Keyence IV4
pametne kamere: na podlagi velikosti dela, najmanjšega detajla in zahtevanega
števila pikslov na detajl izračuna primernost nastavitve, priporočen obseg
delovnih razdalj in najboljše modele kamer (IV4-400CA/MA, IV4-500CA/MA,
IV4-600CA/MA).

Zavihki: **Overview** (verdict in povzetek), **Application Sizing**,
**FOV & Visuals** (grafa), **Compare Models**, **Full Technical Specs** in
**Reports & Export** (PDF, XLSX, CSV, sejni dnevnik).

## Novosti v tej izdaji (ROI #1–#4)

| # | Popravek | Kaj je bilo prej / kaj je zdaj |
|---|---|---|
| **ROI #1** | Privzeta veja `main` | `main` je vsebovala samo ta README; vsa koda je bila na `origin/master`. Zdaj je celotna aplikacija združena v privzeto vejo `main` (brez force-push). |
| **ROI #2** | Hitrost / leni izračuni | PDF se je generiral ob **vsaki** spremembi vnosa, izračuni pa so se ponavljali več tisočkrat na rerun. Zdaj: `@st.cache_data` na iskanju razdalj, priporočilih, grafu in izvozih; PDF nastane šele ob kliku **Generate PDF report**, nato pa ga preneseš z gumbom za prenos (velja, dokler se vnosi ne spremenijo). |
| **ROI #3** | Varnost strežnika | Zagonski ukaz je izključeval zaščiti (`--server.enableCORS false --server.enableXsrfProtection false`). Zdaj zagonski ukaz nima teh zastavic, privzeta varnost pa je zapisana v `.streamlit/config.toml`. |
| **ROI #4** | Slike kamer | Referenčna imena slik niso obstajala, pot pa je bila odvisna od delovnega imenika (`os.getcwd()`), zato se slike nikoli niso prikazale. Zdaj: pravilna imena (`iv4-g500ca.png`, `iv4-g600ca.png`), pot iz `Path(__file__).parent`, zapiranje slike z `with`, za manjkajoče modele pa označene shematske slike v `Pictures/` (niso fotografije — prave fotografije dodaj z istimi imeni datotek). |

## Namestitev

Zahteve: **Python 3.11+** in dostop do interneta za prenos paketov.

### Windows (PowerShell)

```powershell
git clone https://github.com/<uporabnik>/keyence-iv-calculator.git
cd keyence-iv-calculator
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run main.py
```

### macOS / Linux

```bash
git clone https://github.com/<uporabnik>/keyence-iv-calculator.git
cd keyence-iv-calculator
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run main.py
```

Aplikacija se odpre na **http://localhost:8501**.

> Opomba: izberi aktualno različico Streamlita (`pip install -r
> requirements.txt` in po potrebi `pip install --upgrade streamlit`) —
> koda uporablja novejše API-je (npr. `width="stretch"`).

### VS Code / Codespaces

Repozitorij vsebuje `.devcontainer/` (Python 3.11). V VS Code izberi
**Dev Containers: Reopen in Container**; strežnik se sam zaganja z
`streamlit run main.py` (brez izključene varnosti, ROI #3) na vratih 8501.

## Uporaba

1. V stranski vrstici izberi kamero ter vneseš projekt, inženirja, dimenzije
   dela, najmanjši detajl, zahtevane piksle, margino in želeno razdaljo.
2. Zavihek **Overview** takoj pokaže verdict (Suitable/Marginal/Not suitable)
   in priporočen obseg razdalj.
3. V zavihku **Reports & Export** vneseš opombe in klikneš
   **Generate PDF report**, nato preneseš PDF. Na voljo so tudi XLSX/CSV
   priporočil in sejni dnevnik (gumb »Log overview decision« v zavihku
   Overview).

## Struktura repozitorija

```
main.py                  # Streamlit aplikacija (UI + izračuni + izvozi)
report_generator.py      # starejsi, neuporabljeni generator poročil
i.py                     # legacy IV3 prototip (ni vstopna točka)
Pictures/                # slike kamer (glej ROI #4 zgoraj)
.streamlit/config.toml   # privzeta varnost strežnika
requirements.txt         # odvisnosti (Streamlit, pandas, plotly, ...)
AGENTS.md                # protokol orkestracije agentov/testerjev
.agent/                  # LOCKSO datotek in HANDOFFS FE<->BE (glej AGENTS.md)
```

## Varnost in deployment

- Ne izključuj CORS/XSRF zaščite (`--server.enableCORS false`,
  `--server.enableXsrfProtection false`).
- Aplikacija nima vgrajene avtentikacije. Pred javno izpostavitvijo jo postavi
  za reverse proxy z avtentikacijo (ali Streamlit auth) in omejitvijo dostopa.
- Skrivnosti hrani v `.streamlit/secrets.toml` — datoteka je v `.gitignore`
  in nikoli ne sme v repozitorij.

## Odpravljanje težav

- **Stran se ne naloži / napaka `width`:** posodobi Streamlit
  (`pip install --upgrade streamlit`) in znova zaženi.
- **Vrata 8501 so zasedena:** `streamlit run main.py --server.port 8502`.
- **Slika kamere se ne prikaže:** slike se zdaj iščejo relativno na datoteko
  `main.py` (`Path(__file__).parent / "Pictures"`), neodvisno od delovnega
  imenika. Preveri, da `Pictures/` vsebuje datoteko z imenom iz podatkov kamere.
- **PDF gumb za prenos ni viden:** klikni pred tem **Generate PDF report**;
  ob spremembi vnosov ga klikni znova (PDF se zavestno ne generira ob vsakem
  rerunu).

## Znane omejitve

- `Pictures/iv4-g500ca.png` in `iv4-g600ca.png` sta trenutno enaki datoteki;
  zamenjaj ju s pravima fotografijama (isti imeni).
- Za modele brez fotografije so v `Pictures/` shematske slike z oznako modela.
- `report_generator.py` in `i.py` sta legacy kodi in se ne uporabljata
  (glej ROI #5 v `AGENTS.md`).
