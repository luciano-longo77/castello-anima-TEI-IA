# CI del *Castello dell'anima* - workflow e guardie

Questa cartella contiene l'**integrazione continua** dell'edizione: sui `push` e sulle `pull_request` verso `main` che toccano i file di competenza di ciascun workflow
GitHub Actions verifica che testo, tassonomia e header restino **ben formati, validi e coerenti**.
La validazione è **a più livelli**: prima la buona formazione e lo schema (RelaxNG), poi le regole
semantiche (Schematron), infine le **guardie** Python che impongono le invarianti del modello.

[![Validate Text](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/validate-text.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/validate-text.yml)
[![Validate Taxonomy](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/main.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/main.yml)
[![Genera data-dictionary](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/gen-data-dictionary.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/gen-data-dictionary.yml)
[![Genera interventi-editoriali](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/gen-interventi-editoriali.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/gen-interventi-editoriali.yml)
[![Vocab SKOS](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/vocab-skos.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/vocab-skos.yml)
[![Validate Variants](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/validate-variants.yml/badge.svg?branch=main)](https://github.com/luciano-longo77/castello-anima-TEI-IA/actions/workflows/validate-variants.yml)

## I sei workflow

| File | Nome | Quando parte | Che cosa garantisce |
|---|---|---|---|
| `validate-text.yml` | **Validate Text** | modifiche a `tei/text/**`, `tei/header/**`, `tei/taxonomy/tassonomia-gh.xml`, `tei/taxonomy/esempio/**`, `tei/taxonomy/schema/**`, `schema/tei_all.rng`, `schema/impactindex.sch`, `docs/teiText-guida-codifica.md`, `docs/rubriche-D1-D3.md`, `logs/D1-D3.tsv`, `requirements-ci.txt`, al workflow, a `scripts/**` | il teiText è valido e coerente su tutti i piani |
| `main.yml` | **Validate Taxonomy** | modifiche a `tei/taxonomy/**`, `tei/header/**`, `schema/tei_all.rng`, `requirements-ci.txt`, a `cooccurrence_guard.py` o al workflow | la tassonomia è valida e la sua copia nell'header non diverge |
| `validate-variants.yml` | **Validate Variants** | modifiche a `variants/*.xml`, `schema/tei_all.rng`, `tei/text/**`, `tei/header/**`, `logs/runs.tsv`, `requirements-ci.txt`, al workflow, a `scripts/**` | l'apparato esterno delle varianti IA è ben formato, NFC e valido TEI |
| `vocab-skos.yml` | **Vocab SKOS** | modifiche alla tassonomia, al teiText, a `vocab/**`, al generatore SKOS, a `skos_guard.py`, a `requirements-ci.txt` o al workflow | il `.ttl` è sincronizzato con la tassonomia e ogni `@ana`/banda risolve a un `skos:Concept` |
| `gen-data-dictionary.yml` | **Genera data-dictionary** | modifiche a `tei/taxonomy/tassonomia-gh.xml`, al generatore, a `requirements-ci.txt` o al workflow | rigenera `docs/data-dictionary.md` dalla tassonomia e fallisce se differisce dal file versionato |
| `gen-interventi-editoriali.yml` | **Genera interventi-editoriali** | modifiche a `tei/text/castello-anima-teiText.xml`, all'estrattore, a `requirements-ci.txt` o al workflow | rigenera `docs/interventi-editoriali.md` dal teiText e fallisce se differisce dal file versionato |

Tutti e sei accettano l'avvio manuale dalla scheda **Actions** (`workflow_dispatch`).

### `validate-text.yml` — Validate Text
Sul file `tei/text/castello-anima-teiText.xml`, in sequenza (prima dei controlli sul testo girano due guardie di coerenza della documentazione: **coerenza ODD/guida/guardie**, che tiene allineati i vocabolari chiusi, e **bande D1/D3**, che impone la griglia 0,25 su rubriche, teiHeader e `logs/D1-D3.tsv`):
1. **NFC** — tutti i file XML in forma Unicode NFC.
2. **Ben formato + XInclude** (`xmllint --xinclude`) e composizione del documento risolto.
3. **RelaxNG** (`jing schema/tei_all.rng`) sul documento risolto, poi la RNG derivata dall'ODD del modello (`tei/text/schema/castello-anima-teiText.rng`).
4. **Guardia sincronia ODD↔RNG** (`odd_rng_sync_guard.py`) — le impronte SHA-256 di `tei/text/schema/teiText-odd.odd` e di `castello-anima-teiText.rng` coincidono con quelle dichiarate in `teiText-odd.sha256`; ogni `valList` chiusa dell'ODD ha gli stessi valori sullo stesso attributo della RNG, e ogni `moduleRef` vi trova il suo elemento-firma. Lo stesso controllo delle impronte vale per ODD, RNG e Schematron della tassonomia (`tei/taxonomy/schema/taxonomy-odd.sha256`). Segnala ogni modifica che non aggiorni le impronte (gli schemi non si rigenerano in CI: manca il toolchain TEI).
5. **Guardia E2** — ogni token `@ana` risolve a una categoria della tassonomia; sugli `<span>` degli strati `<standOff>` è ammesso anche un `<interp>`/`<interpGrp>` del vocabolario locale.
6. **Guardia co-occorrenza** — 1 `#impact-*`, 1 `#operation-*`, 1 fase base per `seg`; `#phase-critical` con base.
7. **Guardia cit/glossa** — `cit` dentro `seg` con `quote`; `note type="glossa"`, dove presente, vuota in `add` (asse operation); nessuna `fs` verso cit/note.
8. **Guardia citazioni** — grammatica di `cit`/`quote`/`bibl` (struttura del `cit`, `quote@xml:lang`, presenza e forma di `bibl`/`ref`).
9. **Guardia commenti** — grammatica dei commenti `<!-- … -->` sui `seg` (clausola N/A/F→I, ancore col decimale, `commento-I == fs-I`, keyword ammesse).
10. **Guardia interventi editoriali** — ogni `supplied` con `@resp` + `@cert`; `subst` ben formato; ogni `lem` dell'apparato con `@wit="#txt-c"`. *(La normalizzazione grafica è silenziosa e dichiarata: nessun `choice`.)*
11. **Guardia regole-fissate** — invarianti stratigrafiche/strutturali: `retrace` = `#ink_1` (mai `#ink_3-dark`, mai annidato in `add`); naming `seg-b<L>-cNpP-label`; `@ana` interpretativo solo sul `seg`; sobrietà del `#phase-critical`.
12. **Guardia anti-corruzione whitespace** — nessun whitespace iniettato dentro `subst`/`choice` intra-parola (anti-corruzione da riformattazione dell'editor).
13. **Guardia note/@type** — ogni `note` del testo e del teiHeader ha un `@type` della lista ammessa nella guida di codifica.
14. **Guardia valori d'attributo** — gli attributi a vocabolario chiuso usano solo i valori della tabella §2.1 della guida.
15. **Guardia fig/area** — ogni `#fig-*` e `#area-*` risolve all'`interp` del proprio strato `<standOff>`.
16. **Schematron** (`schema/impactindex.sch`) — C0–C5 ancoraggio e completezza delle `fs`, R1 vocabolario bande, R2 ancore + formula, R3 classe ↔ I.

### `main.yml` — Validate Taxonomy
Due job:
- **validate** — su `tei/taxonomy/tassonomia-gh.xml`: ben formato, **`xml:id` univoci**, **RelaxNG** (`tei/taxonomy/schema/taxonomy-rng.rng`), **Schematron** (`taxonomy-sch.sch`), presenza delle **tassonomie core**, `@ana` referenziale negli esempi (`tei/taxonomy/esempio/*.xml`), validazione strutturale degli esempi contro `tei_all.rng` e guardia di co-occorrenza sugli esempi.
- **e1-guard** — **guardia E1**: le tassonomie interpretative copiate nel `classDecl` dell'header sono **identiche** alla fonte `tassonomia-gh.xml` (categorie e `catDesc`). Impedisce che header e fonte divergano.

### `validate-variants.yml` — Validate Variants
Sull'apparato **esterno** delle varianti sperimentali IA (`variants/*.xml`), un file `<TEI>` autonomo (nessun `xi:include`): **NFC**, **buona formazione** (`xmllint --noout`) e **RelaxNG** (`jing schema/tei_all.rng`). Valida lo strato sperimentale — che per scelta editoriale **non entra nel teiText** — senza toccare la *Validate Text*; il teiText di produzione resta l'edizione pulita. Chiude la **guardia cross-file** (`variants_crossref_guard.py`): ogni variante aggancia un `seg` del testo e la sua riga di `logs/runs.tsv`, con operazione, esito e modello coerenti; `rdg/@resp` risolve al teiHeader e `lem/@wit` è `#txt-c`.

### `vocab-skos.yml` — Vocab SKOS
Sul vocabolario SKOS: rigenera il `.ttl` dalla tassonomia con `tools/gen_skos.py` e verifica **sync** (il file committato è byte-identico alla rigenerazione) e **round-trip** (ogni token `@ana` e ogni banda del teiText risolve a un `skos:Concept`), tramite la guardia `.github/workflows/scripts/skos_guard.py`.

### `gen-data-dictionary.yml` — Genera data-dictionary
Esegue `tools/gen_data_dictionary.py` e confronta il risultato con `docs/data-dictionary.md` versionato: se differiscono, **fallisce** e chiede di rigenerare il file in locale (`python3 tools/gen_data_dictionary.py`) e di committarlo nella pull request. È di sola lettura (`permissions: contents: read`): non committa e non fa push, perché le modifiche entrano solo con una pull request.

### `gen-interventi-editoriali.yml` — Genera interventi-editoriali
Esegue `tools/estrattore_interventi.py`, che rigenera dal teiText il rendiconto degli interventi editoriali (apparato sostanziale/genetico e integrazioni), e lo confronta con `docs/interventi-editoriali.md` versionato: se differiscono, **fallisce** e chiede di rigenerare il file in locale (`python3 tools/estrattore_interventi.py`) e di committarlo nella pull request. Di sola lettura come il data-dictionary (`contents: read`): non committa e non fa push.

## Le guardie (`scripts/`)

Script Python indipendenti, richiamati dai workflow ma eseguibili anche **in locale** (`python3 .github/workflows/scripts/<guardia>.py <file>`), utili prima di committare.

| Script | Verifica |
|---|---|
| `e2_guard.py` | integrità referenziale di `@ana`, per elemento: ogni token risolve a una `<category>` della tassonomia; solo sugli `<span>` anche a un `<interp>`/`<interpGrp>` locale |
| `cooccurrence_guard.py` | invarianti di co-occorrenza degli assi (1 impact / 1 operation / 1 fase base; `phase-critical` con base) |
| `cit_glossa_guard.py` | modello intertestuale: `cit` nel `seg` con `quote`; `note glossa` vuota in `add` con `@ana` operation; indice solo sul `seg` |
| `citazioni_guard.py` | grammatica delle citazioni: struttura di `cit`, `quote@xml:lang`, forma e presenza di `bibl`/`ref` |
| `commenti_guard.py` | grammatica dei commenti dei `seg` (clausola N/A/F→I, ancore col decimale, `commento-I == fs-I`, keyword `Genetico:`/`Norm:`) |
| `interventi_guard.py` | interventi marcati: ogni `supplied` con `@resp` + `@cert`; `subst` ben formato; ogni `lem` con `@wit="#txt-c"` (controlli `reg`/`expan`/`corr` legacy, vacui: 0 `choice`) |
| `regole_fissate_guard.py` | regole fissate: `retrace` = `#ink_1` (mai `#ink_3-dark`, mai annidato in `add`); naming `seg-b<L>-cNpP`; `@ana` solo sul `seg`; sobrietà del `#phase-critical` |
| `whitespace_guard.py` | anti-corruzione: nessun whitespace iniettato dentro `subst`/`choice` intra-parola (riformattazione dell'editor) |
| `note_type_guard.py` | vocabolario chiuso di `note/@type`, letto dalla guida di codifica |
| `attr_values_guard.py` | valori degli attributi a vocabolario chiuso (tabella §2.1 della guida) |
| `fig_area_guard.py` | risoluzione tipizzata di `#fig-*` e `#area-*` negli strati `<standOff>` |
| `odd_consistency_guard.py` | coerenza dei vocabolari chiusi fra ODD, guida §2.1 e guardia dei valori d'attributo |
| `odd_rng_sync_guard.py` | sincronia fra gli ODD e gli schemi derivati: impronte SHA-256 per testo e tassonomia, corrispondenza strutturale per il testo |
| `rubriche_bands_guard.py` | bande D1/D3: quattro ancore a passo 0,25, allineate fra rubriche, teiHeader e `logs/D1-D3.tsv` |
| `variants_crossref_guard.py` | apparato esterno: aggancio delle varianti al testo e a `logs/runs.tsv`; `lem/@wit` = `#txt-c` |
| `skos_guard.py` | round-trip SKOS: ogni token `@ana` e ogni banda del testo risolve a uno `skos:Concept` |

## Dove stanno gli schemi

- **Testo:** `schema/tei_all.rng` (RelaxNG TEI All, vendorizzato) · `schema/impactindex.sch` (Schematron dell'indice).
- **Tassonomia:** `tei/taxonomy/schema/taxonomy-rng.rng` · `tei/taxonomy/schema/taxonomy-sch.sch`.

## Eseguire la CI in locale (prima di committare)

```bash
pip install -r requirements-ci.txt   # lxml, nella versione della CI
sudo apt-get install -y libxml2-utils jing   # xmllint + jing (per RelaxNG)

# Validate Text (in sequenza)
python3 .github/workflows/scripts/odd_consistency_guard.py
python3 .github/workflows/scripts/rubriche_bands_guard.py
python3 - <<'PY'
import unicodedata; s=open("tei/text/castello-anima-teiText.xml",encoding="utf-8").read()
assert s==unicodedata.normalize("NFC",s), "NON NFC"
PY
xmllint --noout --xinclude tei/text/castello-anima-teiText.xml
xmllint --nofixup-base-uris --xinclude tei/text/castello-anima-teiText.xml > resolved.xml
jing schema/tei_all.rng resolved.xml
jing tei/text/schema/castello-anima-teiText.rng resolved.xml
python3 .github/workflows/scripts/odd_rng_sync_guard.py
python3 .github/workflows/scripts/e2_guard.py           tei/text/castello-anima-teiText.xml tei/taxonomy/tassonomia-gh.xml
python3 .github/workflows/scripts/cooccurrence_guard.py tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/cit_glossa_guard.py   tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/citazioni_guard.py    tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/commenti_guard.py     tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/interventi_guard.py   tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/regole_fissate_guard.py tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/whitespace_guard.py    tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/note_type_guard.py     tei/text/castello-anima-teiText.xml tei/header/castello-anima-teiHeader.xml docs/teiText-guida-codifica.md
python3 .github/workflows/scripts/attr_values_guard.py   tei/text/castello-anima-teiText.xml
python3 .github/workflows/scripts/fig_area_guard.py      tei/text/castello-anima-teiText.xml
python3 - <<'PY'
from lxml import etree, isoschematron
sch = isoschematron.Schematron(etree.parse("schema/impactindex.sch"))
assert sch.validate(etree.parse("tei/text/castello-anima-teiText.xml")), "Schematron: asserzioni fallite"
PY
```

## Regola pratica: dove va cosa

- **Le guardie (`.py`)** stanno **qui**, in `.github/workflows/scripts/`. La documentazione di metodo
  (grammatiche, protocolli) sta in `docs/` o nella *skill*, **non** qui.
- Aggiungere una guardia = committare lo script in `scripts/` **e** aggiungere lo step nel workflow
  che la richiama (altrimenti non gira). Guardia e testo che la soddisfa vanno committati **insieme**.
