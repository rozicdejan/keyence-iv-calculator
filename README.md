# Keyence IV4 Calculator

Streamlit aplikacija za hitro inženirsko odločanje pri izbiri Keyence IV4
pametne kamere/senzorja: na podlagi velikosti dela, najmanjšega detajla in
zahtevanega števila pikslov na detajl izračuna primernost nastavitve,
priporočen obseg delovnih razdalj in najboljše modele med vsemi
**24 modeli** (družine standard / G / H / HG × razredi 400/500/600 × CA/MA).

Zavihki: **Overview** (verdict in povzetek), **Application Sizing**,
**FOV & Visuals** (grafa), **Compare Models**, **Full Technical Specs** in
**Reports & Export** (PDF, XLSX, CSV, sejni dnevnik).

## Novosti v tej izdaji (ROI #1–#4)

| # | Popravek | Kaj je bilo prej / kaj je zdaj |
|---|---|---|
| **ROI #1** | Privzeta veja `main` | `main` je vsebovala samo ta README; vsa koda je bila na `origin/master`. Zdaj je celotna aplikacija združena v privzeto vejo `main` (brez force-push). |
| **ROI #2** | Hitrost / leni izračuni | PDF se je generiral ob **vsaki** spremembi vnosa, izračuni pa so se ponavljali več tisočkrat na rerun. Zdaj: `@st.cache_data` na iskanju razdalj, priporočilih, grafu in izvozih; PDF nastane šele ob kliku **Generate PDF report**, nato pa ga preneseš z gumbom za prenos (velja, dokler se vnosi ne spremenijo). |
| **ROI #3** | Varnost strežnika | Zagonski ukaz je izključeval zaščiti (`--server.enableCORS false --server.enableXsrfProtection false`). Zdaj zagonski ukaz nima teh zastavic, privzeta varnost pa je zapisana v `.streamlit/config.toml`. |
| **ROI #4** | Slike kamer | Referenčna imena slik niso obstajala, pot pa je bila odvisna od delovnega imenika (`os.getcwd()`), zato se slike nikoli niso prikazale. Zdaj: pot iz `Path(__file__).parent`, zapiranje slike z `with`, družinske fotografije s keyence.eu v `Pictures/` (glej poglavje Baza modelov). |

## Baza modelov in frontend (izdaja 2026-12-14)

Podatki so povzeti s strani
[keyence.eu IV4 models](https://www.keyence.eu/products/vision/vision-sensor/iv4/models/)
in [specs](https://www.keyence.eu/products/vision/vision-sensor/iv4/specs/)
(preverjeno 2026-12-14). V bazi je vseh **24 senzorjev/kamer** — ojačevalca
(IV4-G120/HG120), luči in kabli niso modeli za kalkulator in niso v bazi.

| Družina | Modeli | Oblika | Zahteva |
|---|---|---|---|
| Standard | `IV4-400/500/600CA·MA` | smart camera | — |
| G | `IV4-G400/G500/G600CA·MA` | compact sensor head | amplifier `IV4-G120` |
| H | `IV4-H400/H500/H600CA·MA` | smart camera | — |
| HG | `IV4-HG400/HG500/HG600CA·MA` | compact sensor head | amplifier `IV4-HG120` |

Optika po razredih (enaka v vseh družinah, senzor 1280×960, 1/2,9″ CMOS):

| Razred | Razdalja | FOV (H×V) |
|---|---|---|
| 400 narrow / long-range | 400–3000 mm | 58×44 → 464×348 mm |
| 500 standard | 50–3000 mm | 22×16 → 1184×888 mm |
| 600 wide | 50–3000 mm | 51×38 → 2730×2044 mm |

Slike: `Pictures/model-iv4-{standard,g,h,hg}.jpg` — družinske fotografije s
strani keyence.eu, uporabljene kot referenca v stranski vrstici (Keyence
prikaže isto sliko za vse modele znotraj družine).

Frontend je preoblikovan v mirno industrijsko temo: temna navigacijska
stranska vrstica, bela delovna površina, statusne barve vedno skupaj z
besedilnim verdictom in oznakami meritev. **Rdeča je samo za napake**
(»Not suitable«), rumena za opozorila (»Marginal«), siva/mornarica pa za
izbiro in poudarke. Tema je v `.streamlit/config.toml`.

### Napredni izbiralnik, vodnik in 3D pogledi

- **Advanced Selector** — trije načini izbire v istih tabelah kot drugod:
  po delu+detajlu (privzeto iz sidebarja, filtri: senzor, samo polnoprehodne
  kamere, samo že prehodne pri trenutni razdalji; sortiranje po px/FOV/
  razdalji), po ciljnem FOV (katera kamera doseže FOV v svojem obsegu) in
  pri fiksni razdalji. Gumb **Use …** nastavi kamero+razdaljo v sidebarju
  in celotna aplikacija preračuna.
- **Setup Guide** — vodenje v 5 korakih (del/detajl → prileganje → detekcija
  → kamera/razdalja → preverba/izvoz) z izračuni iz trenutnih vnosov.
- **Ob »Not suitable«** panel **How to improve this setup** poimenuje vzrok
  (ne prilega se / premalo px / obsegi se ne prekrivajo) in priporoči
  konkretno kamero in razdaljo z gumbom za uporabo. Priporočila vedno
  najprej upoštevajo prileganje z margino (razdalja, kjer je del znotraj
  FOV/ROI), šele nato detekcijo — kamera brez full-pass obsega je označena
  kot »Closest fit« oz. »Does not fit«, nikoli kot priporočena na razdalji,
  kjer del ne se prilega.
- **Orientacija kamere 0°/90°** — senzor 1280×960 pomeni, da rotacija 90°
  zamenja W×H FOV glede na del (mm/px ostaneta enaka). Za visoke dele je
  rotirana postavitev pogosto boljša (daljša stran FOV po višini dela).
  Izbiralnik, guidance in wodnik za vsako kamero preverijo obe orientaciji
  in predlagajo boljšo; gumb za uporabo nastavi tudi orientacijo
  v sidebarju (»Camera orientation«).
- **FOV & Visuals** — izbira **3D / 2D**: 3D pogled (Plotly, brez novih
  odvisnosti) pokaže kamero, stožec FOV in del kot ploščo z razdaljo v mm
  (os razdalje je stisnjena zaradi berljivosti, oznake so prave vrednosti).
- Noga strani: `© <leto> Dejan Rožič`.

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

- Izbirna ultra-ozka leča (OP-88909/OP-89329) za G/HG 500 ni vključena v
  izračun — kalkulator uporablja osnovno optiko razreda 500 (50–3000 mm).
- Družinski fotografiji z keyence.eu sta enaki za vse modele znotraj družine
  (tako jih prikazuje tudi Keyence).
- `report_generator.py` in `i.py` sta legacy kodi in se ne uporabljata
  (glej ROI #5 v `AGENTS.md`).
