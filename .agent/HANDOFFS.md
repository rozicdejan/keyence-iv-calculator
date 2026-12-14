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

Plačljivi modeli (DeepSeek, ChatGPT/Astra, …) se **ne uporabljajo**, dokler
uporabnik ne pošlje odobritvenega besedila iz `AGENTS.md` §6.1.
