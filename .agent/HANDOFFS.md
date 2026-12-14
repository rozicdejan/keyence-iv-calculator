# Handoff dnevnik — izmenjava frontend ↔ backend

> Zapisi FE↔BE gredo vsi prek orkestratorja (`AGENTS.md` §5). Vsak handoff-blok
> ima obliko:

```
HANDOFF  <datum>  <pošiljatelj → prejemnik>  <datoteka(:vrstica)>
SPREMEMBA: kaj se je spremenilo (signatura, ključi slovarja, widget, kamere…)
KONTRAKT: točen nov kontrakt
VPLIV:   kaj mora prejemnik prilagoditi / preveriti
STATUS:  LOCKED | RELEASED-FOR-TEST | TEST-PASS | TEST-FAIL
```

## Modeli v uporabi (AGENTS.md §6)

| Vloga | Model |
|---|---|
| Orkestrator | Muse Ember 1.1 Free (`opencode/muse-ember-1.1-free`) |
| FE coder / BE coder | privzeto isti model kot orkestrator |
| FE-1, FE-2, BE-1, BE-2 (testerji) | privzeto isti model kot orkestrator |
| ROI analitik (plačljivi, 2026-12-14) | `deepseek/deepseek-flash` ($0.15/$0.60 per M tokenov) — odobril uporabnik ("Dovoljujem uporabo plačljivih modelov") |
| Code review (plačljivi, 2026-12-14) | `openai/gpt-6.3-astra#max` (cena ni javno navedena) — na izrecno uporabnikovo željo, neodvisna globoka recenzija pravilnosti + ROI |

Plačljivi modeli (DeepSeek, ChatGPT/Astra, …) se **ne uporabljajo**, dokler
uporabnik ne pošlje odobritvenega besedila iz `AGENTS.md` §6.1.

## Handoff — ROI #1–#4 (2026-12-14)

```
HANDOFF  2026-12-14  BE coder → FE coder  main.py
SPREMEMBA: cacheirani find_valid_distance_range / recommend_cameras /
           generate_excel_log; novi recommendations_to_xlsx(df)->bytes in
           _distance_sweep_data(...)->tuple; PDF se generira le ob kliku
           na gumb "Generate PDF report" (shranjen v session_state,
           fingerprint nad payload brez "created").
KONTRAKT: podpisi obstoječih funkcij nespremenjeni; PDF download se prikaže
          šele po generaciji in izgine ob spremembi vnosov.
VPLIV:   FE (Reports zavihek) mora upoštevati dvostopenjski tok
         Generate → Download; tester FE-1/FE-2 to preverita v Chromu.
STATUS:  RELEASED-FOR-TEST
```

```
HANDOFF  2026-12-14  Orkestrator (respawn cikli BE-2/FE-2 FAIL)
SPREMEMBA: PDF: prelom besedila (tudi znotraj dolgih besed) + font
           Arial/DejaVu (č/ć/ž/š); .streamlit/config.toml [theme] base="light";
           legenda sweep grafa pod graf; README/AGENTS zastarele vrstice popravljene.
KONTRAKT: PDF oznaki Project/Engineer/Camera... nespremenjeni; dolga besedila
          se zdaj prelomijo namesto rezanja čez stran.
VPLIV:   BE-2 ponovi test dolgega besedila v PDF; FE-2 ponovi kontrast v temni shemi.
STATUS:  RELEASED-FOR-TEST (ponovni test)
```

```
HANDOFF  2026-12-14  BE coder → FE coder  main.py (get_camera_data, sidebar)
SPREMEMBA: slike kamer: iv4-g500ca.png / iv4-g600ca.png (obstoječi),
           shematske Pictures/iv4-400ca.png, iv4-400ma.png, iv4-500ma.png,
           iv4-600ma.png; pot BASE_DIR = Path(__file__).parent.
KONTRAKT: cam["image"] je ime datoteke v Pictures/; manjkajoča slika →
          caption fallback (obstoječe obnašanje).
VPLIV:   sidebar prikaz slike za vseh 6 modelov; FE-1 preveri v Chromu.
STATUS:  RELEASED-FOR-TEST
```
