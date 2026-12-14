# Zaklepanje datotek — register ključavnic

> Ta register vzdržuje **izključno orkestrator** (glavna seja), po protokolu
> `AGENTS.md` §4. Dokler je datoteka `LOCKED`, jo vsi ostali agenti samo berejo.
> Pisanje je dovoljeno le lastniku ključavnice.

| File | Owner (agent + model) | Task | Locked at | Status |
|---|---|---|---|---|
| `main.py` | Orkestrator kot FE+BE coder, sekvenčno (muse-ember-1.1-free) | ROI #2 cache/leni PDF, ROI #4 slike+Path, PDF prelom/font, tema/legenda | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `.devcontainer/devcontainer.json`, `.streamlit/config.toml` | Orkestrator kot BE coder (muse-ember-1.1-free) | ROI #3 varnost strežnika + `[theme] base="light"` | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `README.md` | Orkestrator (muse-ember-1.1-free) | Dokumentacija + opis popravkov | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `main.py` (DB del) | Orkestrator kot BE coder (muse-ember-1.1-free) | DB: 24 modelov (standard/G/H/HG), Keyence specs 2026-12-14, slike družin | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `main.py` (UI/CSS del), `.streamlit/config.toml` | Orkestrator kot FE coder (muse-ember-1.1-free) | Pre-oblikovanje: profesionalna industrijska tema, kontrast vseh zavihkov | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `README.md` | Orkestrator (muse-ember-1.1-free) | 24 modelov, nov frontend, viri slik/specs | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `main.py`, `.streamlit/config.toml`, `README.md` | Orkestrator kot FE+BE coder (muse-ember-1.1-free) | Napredni selector + Setup Guide + 3D pogledi + guidance ob Not-suitable + copyright + barve (rdeča samo napaka) | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `main.py` | Orkestrator kot BE+FE coder (muse-ember-1.1-free) | Popravek rekomendacji (fit→detekcija) + orientacija kamere 0°/90° (WxH/HxW) v sidebarju, selectorju, guidance in vodniku | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
| `main.py` | Orkestrator kot FE coder (muse-ember-1.1-free) | GUI: paneli → st.container(border=True) (brez fantomskih belih škatel), zbijanje margin/padding, sidebar razmiki | 2026-12-14 | PAUSED (uporabnik izbral selector correctness) |
| `main.py` | Orkestrator kot BE+FE coder (muse-ember-1.1-free) | Selector correctness: OUT OF RANGE namesto clamp-OK, target FOV obe osi + settable razdalja, fit-first sortiranje, rotacija v obe smeri | 2026-12-14 | CLOSED (gate 4×PASS, ta commit) |
