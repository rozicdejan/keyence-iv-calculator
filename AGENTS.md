# AGENTS.md — orkestracija agentov za `keyence-iv-calculator`

> Ta datoteka je **sistemski protokol** za vse agente (glavni/orchestrator, kodirna
> agenta, testerje) v tem repozitoriju. Vsak agent jo prebere **pred** prvim delom.
> Jezik komunikacije: slovenščina (razen kode in commit-sporočil, glej §9).

## 0. Kontekst projekta (dejstvo, ne predpostavka)

- Aplikacija je **Streamlit monolit** (`main.py`, ni ločenega frontend/backend
  API-ja, baze ali JS frontenda), zato oba kodirna agenta delata na istem
  repozitoriju in pogosto na istih datotekah → zaklepanje datotek (§4) je obvezno.
- **⚠️ Veja `main` je prazna** (samo `README.md`); vsa koda je na `origin/master`.
  **Korak 0** vsakega releasa je zato: vsebino `origin/master` postaviti na `main`
  (po potrdi uporabnika, §10) in šele nato kodirati/testirati.
- Delo se izvaja v odprtem **Visual Studio Code**; testi in sprostitve se
  pripravijo ter pregledajo tam. Testiranje v živo: lokalni **Chrome** (browser
  orodja), v katerega agent odpre lokalno tekočo aplikacijo.
- Razvoj poteka **korak za korakom**: orkestrator po vsaki fazi poroča in čaka na
  uporabnikovo potrditev, preden nadaljuje (glej §10).

## 1. Vloge

| Vloga | Število | Odgovornost |
|---|---|---|
| **Orkestrator** (glavna seja) | 1 | Načrtuje, spawn-a/respawn-a agente, razrešuje konflikte in zaklepanja, preverja rezultate testerjev, kot edini pripravi release + commit (§8). Nikoli ne push-a brez gate-a (§8). |
| **Frontend coder** | 1 | UI: Streamlit widgeti, zavihki, CSS, grafi, dostopnost, odzivnost (`main.py` UI del). |
| **Backend coder** | 1 | Izračuni (`evaluate_application`, `recommend_cameras`, …), podatki kamer, izvozi PDF/XLSX/CSV, validacija, varnost strežnika. |
| **Tester FE-1, FE-2** | 2 (za frontend) | Neodvisno testirata frontend kodirni agentov izhod (§7). |
| **Tester BE-1, BE-2** | 2 (za backend) | Neodvisno testirata backend kodirni agentov izhod (§7). |
| **Release** | orkestrator | Smí izvesti le orkestrator, ko sta oba para testerjev zelena (§8). |

> Pravilo "2 testerja na kodirnega agenta": frontend coder ima vedno **FE-1 in
> FE-2**, backend coder **BE-1 in BE-2**. Tester nikoli ne popravlja kode —
> samo preverja in poroča (dokazi: izhod testov, posnetki zaslona, vrstice datotek).

## 2. Orkestracija in respawn (življenjski cikel naloge)

```
uporabnik potrdi korak (§10)
  → orkestrator spawn-a FE coder + BE coder (vzporedno, vsak svoj worktree/vejo, §4)
  → oba kodirna agenta izmenjujeta podatke prek orkestratorja (§5)
  → ko coder konča: orkestrator respawn-a njegova 2 testerja (FE-1+FE-2 oz. BE-1+BE-2)
  → testerja poročata PASS/FAIL z dokazi (§7)
      ├─ FAIL → orkestrator respawn-a istega coderja z ugotovitvami testerjev
      │         (cikel se ponovi, največ 3 krogi; nato eskalacija uporabniku)
      └─ PASS (oba testerja) → nadaljevanje
  → zelena sta OBA para (FE in BE) → release gate (§8) → commit → push
```

- Spawn/respawn: orkestrator ustvari novo pod-sejo agenta **s popolnim
  kontekstom** (kaj popraviti, katere datoteke so zaklenjene, kaj sta povedala
  testerja). Nikoli ne predpostavlja, da agent pozna prejšnji pogovor.
- Delujoči agent se ne moti s pollingom; orkestrator počaka na
  `<background-result>` in šele nato ukrepa.
- Če tester ali coder dvakrat zapored odpove na isti točki, orkestrator ustavi
  cikel in vpraša uporabnika (sprememba pristopa / modela §6 / obseg naloge).

## 3. (rezervirano — struktura repozitorija po koraku 0)

Po koraku 0 ciljno stanje (ROI #5/#6 iz analize): `calc.py` (čiste funkcije),
`data.py` (kamere), `charts.py`, `reports.py`, `main.py` (UI). Do takrat oba
coderja delata na `main.py` **strogo sekvenčno prek zaklepov** (§4).

## 4. 🔒 Zaklepanje datotek (obvezno)

**Pravilo: ena datoteka = en lastnik naenkrat. Dokler je datoteka zaklenjena,
jo vsi ostali (vključno z drugim coderjem in testerji) SMEEJO SAMO BRATI.
Brisanje/prepisovanje je dovoljeno šele po sprostitvi ključavnice.**

### Registracija zaklepov
Ključavnice se vodijo v `.agent/LOCKS.md` (orkestrator je edini, ki vanjo piše).
Vsak vnos ima obliko:

| File | Owner (agent + model) | Task | Locked at | Status |
|---|---|---|---|---|
| `main.py` | FE coder (muse-ember-1.1-free) | a11y naslovi | 2026-…T… | LOCKED |

### Protokol
1. **Pridobitev:** coder orkestratorju sporoči nameravano datoteko → orkestrator
   preveri `.agent/LOCKS.md`; če je prosta, vpiše `LOCKED`; če je zasedena,
   coder **čaka** (le bere) ali dela na drugi datoteki.
2. **Delo:** lastnik ureja datoteko; vsi ostali jo samo berejo. Lastnik ne sme
   razširiti zaklepa na datoteko, ki je ni prijavil.
3. **Predaja podatkov:** ob spremembi, ki zadeva drugega (npr. BE spremeni
   podpis/payload funkcije, ki jo kliče FE), lastnik pred sprostitvijo pošlje
   orkestratorju **handoff-blok** (§5); orkestrator ga posreduje drugemu agentu.
4. **Sprostitev:** lastnik sporoči "RELEASE DATOTEKA <pot> — sprememba:
   <kratka razlaga> — status: READY-FOR-TEST". Orkestrator zaklep označi
   `RELEASED-FOR-TEST`, šele zdaj smeta testerja datoteko preizkusiti.
5. **Po uspešnem testu** orkestrator zaklep zapre (`CLOSED`, z datumom in
   commit-hashom). Pri FAIL se zaklep vrne istemu coderju (respawn, §2).

### Delovne kopije
Vsak coder dela v svojem **worktreeju + veji** (`feat/fe-…`, `feat/be-…`),
orkestrator združi. Tako fizično ni nevarnosti, da bi dva agent
vzporedno pisala v isto datoteko — zaklep `LOCKS.md` kljub temu velja za
*vsebino* (kanonično `main.py`), da ni tihega prepisovanja pri združevanju.

## 5. Izmenjava informacij frontend ↔ backend

FE in BE **ne komunicirata neposredno** — vse gre prek orkestratorja, da je sled
popolna. Za vsako spremembo, ki prečka mejo FE/BE, lastnik pošlje handoff-blok
(vpis v `.agent/HANDOFFS.md` prek orkestratorja):

```
HANDOFF  <datum>  <pošiljatelj → prejemnik>  <datoteka(:vrstica)>
SPREMEMBA: kaj se je spremenilo (signatura, ključi slovarja, widget, kamere…)
KONTRAKT: točen nov kontrakt (npr. generate_pdf_report(params) pričakuje
          params["camera_name"]: str, params["distance"]: float, …)
VPLIV:   kaj mora prejemnik prilagoditi / preveriti
STATUS:  LOCKED | RELEASED-FOR-TEST | TEST-PASS | TEST-FAIL
```

Tipična meja v tem projektu: BE lasti izračunske funkcije in payload za izvoz,
FE lasti widgete in klice teh funkcij. Vsak nezdružljiv kontrakt = blokada
orkestratorja, dokler se ena stran ne prilagodi (in testira, §7).

## 6. Modeli — izbira in plačljivi modeli

### Privzeto (brezplačno / trenutni model)
Orkestrator privzeto uporablja **trenutnega** agenta/model za vse vloge;
raziskovalne (explore) naloge tečejo na privzetem hitrem modelu. Kodirni agenti
in testerji so po privzetku isti model kot orkestrator — **vedno lahko
preklopite na drugega brezplačnega (npr. Muse Ember 1.1 Free), razen če
to ni vaš trenutni profil.**

### Močnejši / plačljivi modeli (DeepSeek, ChatGPT/Astra, …)
- Uporaba plačljivih modelov je dovoljena **samo ob izrecni uporabnikovi
  odobritvi** z besedilom iz §6.1. Brez odobritve: nikoli.
- Ko uporabnik odobri, orkestrator **pred prvim klicem preveri razpoložljive
  modele** (ne ugiba ID-jev) in v `.agent/HANDOFFS.md` zapiše, kateri model
  teče za katero vlogo, ter oceno stroška celotne naloge.
- Kdaj je smiselno zaprositi za močnejši model: zapleteno razbijanje
  monolita (§3), težko razhroščevanje, obsežen refactor izvozov — ne za
  rutinske popravke.

### 6.1 Poziv uporabniku za odobritev plačljivih modelov (prompt)

Uporabnik to besedilo prilepi v pogovor, ko želi dovoliti plačljive modele:

```
DOVOLJUJEM uporabo plačljivih modelov (npr. DeepSeek / ChatGPT Astra /
Muse Ember 1.1 ali močnejši) za agente v tem repozitoriju za nalogo:
<opis naloge>. Omejitve: največ <€/$ znesek> in največ <N> klicev.
Pred prvim plačljivim klicem orkestrator sporoči izbrani model in oceno
stroška. Odobritev velja do mojega "USTAVI PLAČLJIVE MODELE".
```

Dokler uporabnik tega ne pošlje, orkestrator ostane pri privzetih modelih in
plačljivih klicev ne opravlja.

## 7. Testiranje — testerji FE-1/FE-2 in BE-1/BE-2

Vsak tester testira **neodvisno** (drug drugega ne vidi) in poroča PASS/FAIL
per postavka + dokazi. Aplikacijo vedno poganja lokalno
(`streamlit run main.py`), **nikoli** na javno izpostavljenem naslovu.

### 7.1 Testi (špecifični za posameznega testerja)

Skupno (oba para):
- [ ] Statično: datoteke se prevedejo (`python -m py_compile`), ni novih
      `unsafe_allow_html` interpolacij brez `html.escape`, ni odklenjenih
      varnostnih zastavic (§3, korak 0).
- [ ] Regresija: obstoječi testi (če obstajajo) gredo skozi; če ne obstajajo,
      tester zabeleži, katere teste je treba napisati (ne piše jih sam).

Frontend (FE-1: funkcionalno, FE-2: UX/delitev pogledov):
- [ ] V **lokalnem Chromu** (browser orodja): stran se naloži brez konzolnih
      napak, posnetek zaslona, vsi zavihki (Overview, Sizing, FOV & Visuals,
      Compare, Specs, Reports) se prikažejo, drsniki/selecti delujejo,
      slike kamer se prikažejo (ali graciozen fallback ni več potreben).
- [ ] FE-2: odzivnost/berljivost — naslovi, kontrast, mobilni pogled,
      deljivost stanja (če je implementirana), "font/tipka" stanja widgetov.
- [ ] Izvozi na pravih gumbih ne sesujejo strani (PDF/XLSX/CSV se prenesejo).

Backend (BE-1: izračuni, BE-2: izvoz/varnost):
- [ ] Robni primeri izračunov: deljenje z nič, izven-območja razdalje,
      meje FOV, veljavne/neveljavne vrednosti (inf/NaN se ne pokažejo kot
      rezultat), konkurenčna primerjava A/B.
- [ ] BE-2: PDF/XLSX/CSV vsebina (odpri prenesene datoteke: pravilna oblika,
      dolga besedila se ne odrežejo čez rob), formule v celicah, zagonski
      ukaz brez `--server.enableXsrfProtection false`.

### 7.2 Poročilo testerja (obvezna oblika)

```
TESTER: FE-1 | MODEL: <model> | DATOTEKA: main.py@<hash>
REZULTAT: PASS|FAIL
DOKAZI: <ukazi + izhod / posnetki zaslona / vrstice>
UGOTOVITVE: [<resnost> <datoteka:vrstica> <opis>]  (procesno)
```

Orkestrator zbira poročila; **gate je zelen šele, ko FE-1+FE-2 in BE-1+BE-2
vsi poročajo PASS za isto verzijo kode (isti commit-hash).**

## 8. Release gate, commit in push

1. **Gate:** FE-1 ✓, FE-2 ✓, BE-1 ✓, BE-2 ✓ — vsi na istem hashu. En FAIL =
   ni releasa (cikel §2).
2. Orkestrator sam ponovi ključne teste (ne zaupa slepo) in pregleda diff.
3. **Commit** (v VS Code / git, en commit na logično spremembo) z obveznim
   podrobni opisom:
   ```
   <tip>(<obseg>): <kratek naslov>

   Kaj: <datoteke in kaj se je spremenilo — FE/BE razdeljeno>
   Zakaj: <težava, ref. AGENTS.md § / ROI #>
   Testi: FE-1 PASS, FE-2 PASS, BE-1 PASS, BE-2 PASS (hash <…>)
   Tveganje: <znana omejitev ali "brez">
   ```
4. **Push** šele na izrecen uporabnikov ukaz v koraku (§10) — nikoli
   force-push, nikoli neposredno brez gate-a. Veja releasa je `main`
   (po koraku 0 je to kanonična veja z resnično kodo).
5. Po pushu orkestrator zapiše v `.agent/HANDOFFS.md`: hash, rezultat
   testerjev, povezavo do commit-a, zaklenjene datoteke zapre (§4.5).

## 9. Konvencije

- **Branje brez zaklepa je vedno dovoljeno; pisanje nikoli brez zaklepa.**
- Koda: slovenski komentarji le, kjer ni samoumevno; imena funkcij obdrži.
- Commit-sporočila in release-opisi: slovenščina dovoljena, obvezna struktura §8.3.
- Skrivnosti (API ključi, gesla, `.streamlit/secrets.toml`) nikoli v repozitorij
  in nikoli v handoff-bloke; `.gitignore` mora te datoteke pokrivati.
- Vsak agent na začetku naloge navede: vlogo, datoteke, ki si jih namerava
  zakleniti, in ali bo potreboval močnejši/plačljivi model (§6).

## 10. Potek po korakih z uporabnikom (STOP točke)

Orkestrator dela izključno po teh korakih in se med njimi **ustavi** ter čaka
na uporabnikovo potrditev (v VS Code pregleda predlagane spremembe):

| Korak | Vsebina | Izhod |
|---|---|---|
| 0 | Veja `main` ← `origin/master` + `.gitignore` | uporabnik potrdi diff |
| 1 | Vzpostavitev: `AGENTS.md`, `.agent/LOCKS.md`, `.agent/HANDOFFS.md` | ta datoteka |
| 2 | FE coder + BE coder (izboljšave po dogovoru, ena ROI-točka naenkrat) | zaklenjene datoteke, handoff-bloki |
| 3 | FE-1/FE-2 + BE-1/BE-2 testirajo (§7), po potrebi respawn coderja | 4 poročila TESTER |
| 4 | Release gate + commit (§8) | commit s podrobni opisom |
| 5 | Push na `origin` (izrecen uporabnikov ukaz) | hash objavljen v projektu |

**Ukaz za začetek (prilepi uporabnik):**
`ZAČNI KORAK 0: orkestrator pripravi združitev origin/master → main in čaka na mojo potrditev.`
