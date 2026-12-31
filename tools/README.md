# tools/ — Strumenti a supporto dell'edizione 
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

## Strumenti a supporto dell'edizione del *Castello dell'anima* 
Uno script a riga di comando e tre strumenti visuali autonomi (pagine HTML, si aprono nel browser con doppio clic, **nessuna dipendenza esterna**).
La cartella ospita inoltre gli strumenti della **fase sperimentale** (misure sperimentali) e i **generatori** invocati dalla CI, documentati nella sezione [*Altri strumenti*](#altri-strumenti-pipeline-fase-2-e-generatori) più sotto.
Gli strumenti sono **aiuti** all'annotazione: la verifica autoritativa resta la **CI** (guardie E1/E2, co-occorrenza,
RelaxNG, Schematron, NFC).

## Il flusso

```mermaid
flowchart TD
    A["Testo trascritto<br/> si individua il `seg`"]:::step --> B["1-assistente-ana.html<br/>scelta degli assi → `@ana`"]:::tool
    B --> C["@ana<br/> impact = segnaposto `#impact*`"]:::data
    C --> D["2-calcolatore-indice.html<br/> 1 segmento · banda N + banda A"]:::tool
    D --> F["teiText compilato<br/> `#impact`-* in `@ana` + `fs` in `standOff`"]:::data
    F --> G["3-visualizzatore-indice.html<br/> audit · distribuzione · export CSV/JSON"]:::tool
    F --> H["impact_index.py<br/>audit · authoring batch (--bands)"]:::tool
    G --> I["CI GitHub — verifica autoritativa<br/> E1 · E2 · co-occorrenza · RNG · Schematron · NFC"]:::ci
    H --> I

    classDef step fill:#ffffff,stroke:#7f8c8d,color:#2c3e50;
    classDef tool fill:#f5f1e8,stroke:#b8986e,color:#2c3e50;
    classDef data fill:#ffffff,stroke:#3d5a80,color:#2c3e50;
    classDef ci fill:#1a252f,stroke:#1a252f,color:#e8eaed;
```

Confine metodologico: lo studioso decide gli **assi** interpretativi e le due **bande** N (necessità interpretativa) /A (riduzione dell'ambiguità); tutto il resto
(F (funzione prudenziale, letta da *operation*), I (indice), classe, `<fs>`) è prodotto **automaticamente** e in modo **deterministico**. Il valore I non si digita:
si calcola.

## Gli strumenti

| File | Tipo | Ruolo | Input → Output |
|---|---|---|---|
| `1-assistente-ana.html` | browser | compila `@ana` dagli assi della tassonomia | scelte per asse → `@ana` + `<seg>` |
| `2-calcolatore-indice.html` | browser | indice di **un** segmento, con guida alla griglia | banda N/A + operation → `I`, `#impact-*`, `<fs>` |
| `3-visualizzatore-indice.html` | browser | viewer read-only + audit + export | teiText compilato → tabella/distribuzione, CSV/JSON |
| `impact_index.py` | CLI | audit e authoring **batch** deterministico | teiText → report di coerenza e puntatori |

---

### `1-assistente-ana.html` — Assistente @ana

Individuato il `<seg>`, lo studioso sceglie per ogni **asse** la categoria dalla tassonomia (con descrizione a
fianco); lo strumento compone l'`@ana` con i prefissi corretti (l'asse `func` senza prefisso — `#legittimazione-…`,
`#ethos-…`, gli altri con prefisso) e genera il `<seg>`. L'asse `impact` resta il segnaposto **`#impact*`**, risolto
poi dal *Calcolatore*.

Include un pannello **Controlli** che replica in tempo reale le guardie della CI: **E2** (ogni token risolve alla
tassonomia), **co-occorrenza** (1 valore di `operation`, `risk` ed `exposition`, almeno 1 di `func`, 1 fase base, `#phase-critical` sempre con una base), assenza di
duplicati, presenza di `impact`. Le categorie sono uno **snapshot** di **`tei/taxonomy/tassonomia-gh.xml`**.

### `2-calcolatore-indice.html` — Calcolatore indice d'impatto

Strumento a segmento singolo, da usare **mentre** si codifica. Si scelgono `operation` (dà F), **banda N** e
**banda A**; applica **`I = (4·Fnorm + 2·N + A)/7`** e restituisce `I`, la classe `#impact-*` e la `<fs>` pronta da
incollare. Include la **Guida alla griglia** (rubriche N/A/F, ancore, soglie, esempi ancorati) sempre visibile a
fianco, l'aiuto contestuale sotto ogni menù e un'area appunti per la codifica. Il numero non si digita: si sceglie
la banda, l'ancora è determinata. Per generare le `<fs>` di **molti** segmenti in un colpo si usa
`impact_index.py --bands`.

### `3-visualizzatore-indice.html` — Visualizzatore indice d'impatto

Sola lettura. Apre un `teiText` compilato, legge le `<fs>`, **ricalcola I** dalle ancore e ne **verifica la
coerenza** con la classe `#impact-*` (segnala `DIVERGE` con il motivo), valida i puntatori, mostra la
**distribuzione** per classe e per F, ed **esporta CSV/JSON**. È l'anteprima browser dei controlli che
`impact_index.py` fa da riga di comando e lo Schematron in CI.

### `impact_index.py` — audit e authoring da riga di comando

Calcolo deterministico e audit dell'**indice d'impatto** (`I = (4·Fnorm + 2·N + A)/7`, pesi AHP 4:2:1).
Modello **a bande‑ancora**: N ∈ {0.90, 0.75, 0.55, 0.30}, A ∈ {0.85, 0.675, 0.40};
F = rango dell'asse `operation` (delimitazione=1; attenuatio/precisatio/riequilibrio=2; declaratio=3).
Definizione e protocollo: `docs/indice-impatto.md`, `docs/Protocollo-indice-impatto.md`.

Richiede `python3` e `lxml` (`pip install lxml`).

---

> **Esempi pronti** in [`tools/esempi/`](esempi/): [`esempio1assistente.xml`](esempi/esempio1assistente.xml) (segmento grezzo) → [`esempio2calcolatore.xml`](esempi/esempio2calcolatore.xml) (`@ana` + `#impact*`) → [`esempio3visualizzatore.xml`](esempi/esempio3visualizzatore.xml) (teiText compilato, apribile nel Visualizzatore). Stesso segmento (`seg-b3-tit-libroIII`) nei tre stadi del flusso.

---

**Modalità**
- **audit** (default) — legge le `<fs>` presenti, ri‑mappa N/A alle bande, ricalcola I con le ancore e lo confronta
  con l'`#impact-*` dichiarato in `@ana`; valida i puntatori (`@corresp`/`@target` → `xml:id` esistenti; ogni
  `<seg>` con `#impact-*` ha la sua `<fs>`).
- **authoring batch** (`--bands`) — da una tabella `id;banda_N;banda_A` calcola I, banda e valori per molti
  segmenti in un colpo (l'equivalente da riga di comando del Calcolatore).

```bash
# audit dell'intero teiText
python3 tools/impact_index.py tei/text/castello-anima-teiText.xml

# audit + validazione schema (RelaxNG TEI All + Schematron dell'indice)
python3 tools/impact_index.py tei/text/castello-anima-teiText.xml \
        --rng schema/tei_all.rng --sch schema/impactindex.sch

# authoring batch da bande decise dallo studioso
python3 tools/impact_index.py tei/text/castello-anima-teiText.xml --bands bande.csv
```

```csv
# bande.csv — id;banda_N;banda_A
seg-b3-c1p8-desiderio;critica;alta
```

## Altri strumenti (pipeline Fase 2 e generatori)

Oltre agli aiuti all'indice d'impatto, la cartella contiene gli strumenti della **fase sperimentale** (misure sperimentali) e i **generatori** di artefatti derivati invocati dalla CI.

**Misure della pipeline sperimentale (Fase 2)**

| File | Ruolo |
|---|---|
| `delta_cohesion.py` | misura **D2** (coesione strutturale): quanto la rete di catene semantiche si degrada rimuovendo un `<seg>` — **deterministica**, nessun LLM. Legge i loci da `pilot-loci.tsv` e produce [`../logs/D2-pilot.tsv`](../logs/D2-pilot.tsv) |
| `pilot-loci.tsv` · `pilot-loci.md` | l'elenco dei **loci del pilota** (input della D2) e la relativa **nota di metodo** (composizione, criteri) |
| `sensitivity.py` | **analisi di sensibilità** dell'indice: quanto le bande `#impact-*` resistono a perturbazioni dei pesi AHP, delle ancore N/A e delle soglie di classe. Doc: [`../docs/sensitivity-indice-impatto.md`](../docs/sensitivity-indice-impatto.md) |
| `conteggi_guard.py` | **verifica standalone** dei conteggi canonici del corpus: 946 `<seg>` per 944 unità = 944 `<fs>`, 41 `<cit>`, 199 `<linkGrp>` (I 40 · II 46 · III 113), 409 figure, 1011 fuochi, classi d'impatto 716/94/114/20, operazioni 726/162/31/20/5 e guardie tardive `#ink_3-dark` per libro (I 0 · II 11 · III 20). Fallisce (exit 1) se un numero in prosa/paper diverge dai dati. Lancio **manuale**, non è una guardia CI |
| `verify_output_hash.py` | **verifica standalone** degli `output_hash` delle varianti: ricalcola ogni codice dai file (contenuto del `<rdg>` per il +CIT, testo del segmento risultante per le sottrattive), lo confronta con `logs/runs.tsv` e dichiara i loci la cui base non si ricostruisce. Fallisce (exit 1) su ogni codice che non torna fuori dall'elenco dichiarato. Lancio **manuale**, non è una guardia CI |
| `revisionDesc_guard.py` | **verifica standalone** del `revisionDesc` del teiHeader, in sola lettura: date ISO in ordine non crescente, `@who` e `@ana` (solo `fase`/`workflow`) risolti, numero di `<change>` uguale a quello dichiarato in [`../tei/header/teiHeader-GUIDA.md`](../tei/header/teiHeader-GUIDA.md); controlla anche che ogni `<?xml-model?>`/`<schemaRef>` locale punti a uno schema esistente. Fallisce (exit 1) su ogni violazione. Lancio **manuale**, non è una guardia CI |
| `link_check.py` | **verifica standalone** della raggiungibilità degli URI esterni (VIAF, GeoNames, w3id, arXiv, DHQ…): **warning-only** (exit sempre 0). `--list` elenca gli URI senza rete. Lancio **manuale**, non è un workflow |

**Generatori di artefatti derivati** (`gen_edizione_skos.py` si lancia a mano; gli altri tre sono invocati dai workflow `gen-*` e `Vocab SKOS`, e il committato deve essere byte-identico alla rigenerazione)

| File | Rigenera | Da |
|---|---|---|
| `gen_skos.py` | il vocabolario SKOS [`../vocab/castello-anima-vocab.ttl`](../vocab/castello-anima-vocab.ttl) | `../tei/taxonomy/tassonomia-gh.xml` |
| `gen_edizione_skos.py` | lo SKOS del **gemello** (17 stati-mistici) + l'allineamento `skos:*Match` | teiHeader del gemello `castello-dell-anima-edizione` |
| `gen_data_dictionary.py` | [`../docs/data-dictionary.md`](../docs/data-dictionary.md) | `../tei/taxonomy/tassonomia-gh.xml` |
| `estrattore_interventi.py` | [`../docs/interventi-editoriali.md`](../docs/interventi-editoriali.md) | `../tei/text/castello-anima-teiText.xml` |

**Visualizzatore**

| File | Ruolo |
|---|---|
| `4-vocabolario-skos.html` | viewer **offline** del vocabolario SKOS (dati incorporati, apribile da disco); la versione navigabile online è in [`../vocab/site/`](../vocab/site/) |

> Come le pagine HTML, anche gli script `.py` sono **aiuti/generatori**: la fonte di verità resta il repository (tassonomia, teiText, schemi) e la **CI** ne impone la coerenza.

## Verificabilità e falsificabilità

Gli strumenti **anticipano** i controlli che la CI poi **impone**:

| Livello | Dove | Controlli |
|---|---|---|
| Anteprima (mentre annoti) | strumenti visuali | `1-assistente-ana` → E2 + co-occorrenza; `2-calcolatore-indice` → formula espansa; `3-visualizzatore-indice` → audit `DIVERGE` |
| Verifica autoritativa (al commit) | workflow GitHub | E1, E2, co-occorrenza, RelaxNG `tei_all`, Schematron `impactindex.sch`, NFC |

Se un `@ana` supera i Controlli dell'Assistente, supera E2 e la co-occorrenza anche in pipeline; se una `<fs>` è
coerente nel Visualizzatore, lo è anche per lo Schematron. Gli strumenti non sostituiscono la CI: la **fonte di
verità** è il repository (tassonomia, schemi, guardie).

## Nota tecnica

Le pagine HTML sono **autonome** (nessuna libreria esterna, nessuna rete) e non vengono validate dalla CI: sono
strumenti d'ausilio, non dati del corpus (una modifica alle pagine non fa partire alcun workflow; la fanno partire quelle ai generatori `gen_data_dictionary.py`, `estrattore_interventi.py` e `gen_skos.py`). I dati tassonomici incorporati
negli strumenti sono uno **snapshot** di **`tei/taxonomy/tassonomia-gh.xml`** al momento della generazione.
