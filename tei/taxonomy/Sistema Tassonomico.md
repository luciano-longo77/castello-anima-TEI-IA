# Sistema Tassonomico
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703) 
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

## Abstract
Questo documento descrive in modo **formale** il sistema di tassonomie adottato per l'annotazione semantica del manoscritto autografo *Castello dell'anima* (Palermo, BCP, ms. 2 Qq E 29, sec. XVII ex.). Il modello è progettato per rappresentare in modo **computabile**, **interrogabile** e **filologicamente auditabile** la dinamica prudenziale, retorica e dottrinale della scrittura mistica tardomoderna. Il sistema tassonomico qui descritto costituisce il **core semantico** dell'edizione digitale e governa l'uso dell'attributo `@ana` nel corpus TEI.

## Indice
1. [Principi generali del modello](#1-principi-generali-del-modello)
- 1.1 [Stack di Validazione (componenti del pacchetto)](#11-stack-di-validazione-componenti-del-pacchetto)
2. [Assi interpretativi del sistema](#2-assi-interpretativi-del-sistema)
- 2.1 [Asse fenomenologico](#21-asse-fenomenologico)
- 2.2 [Asse prudenziale](#22-asse-prudenziale)
- 2.3 [Asse strutturale ed esplicativo](#23-asse-strutturale-ed-esplicativo)
3. [Tassonomie operative (core)](#3-tassonomie-operative-core)
4. [Uso dell'attributo `@ana`](#4-uso-dellattributo-ana)
- 4.1 [Regole sui prefissi](#41-regole-sui-prefissi)
- 4.2 [Marcatori trasversali: `phase-critical`](#42-marcatori-trasversali-phase-critical)
5. [Indice composito di impatto (N–A–F)](#5-indice-composito-di-impatto-naf)
- 5.1 [Formula (AHP)](#51-formula-ahp)
- 5.2 [Discretizzazione (soglie calibrate)](#52-discretizzazione-soglie-calibrate)
- 5.3 [Registrazione TEI](#53-registrazione-tei)
- 5.4 [Robustezza](#54-robustezza)
6. [Vincoli semantici cross-assiali](#6-vincoli-semantici-cross-assiali)
- 6.1 [Corrispondenza `rischio-*` ↔ `operation-*`](#61-corrispondenza-rischio---operation-)
7. [Querying (XPath/XQuery – esempi)](#7-querying-xpathxquery--esempi)
8. [Validazione e setup ambientale](#8-validazione-e-setup-ambientale)
- 8.1 [Configurazione oXygen XML Editor](#81-configurazione-oxygen-xml-editor)
- 8.2 [Vincoli Schematron (automatici)](#82-vincoli-schematron-automatici)
- 8.3 [Vincoli di annotazione — automatizzati e manuali](#83-vincoli-di-annotazione--automatizzati-e-manuali)
9. [Come citare questo lavoro](#9-come-citare-questo-lavoro)
10. [Workflow: aggiornamento e rigenerazione](#10-workflow-aggiornamento-e-rigenerazione)
11. [Materiali della cartella](#11-materiali-della-cartella)
12. [Statuto del documento](#12-statuto-del-documento)

## 1. Principi generali del modello
Il sistema tassonomico si fonda sui seguenti principi strutturali:

* Ogni valore dell'attributo `@ana` fa riferimento in modo **esplicito e univoco** a una categoria dichiarata in una tassonomia all'interno di `classDecl`.
* Ogni tassonomia definisce **un asse interpretativo distinto**, non riducibile agli altri.
* Le tassonomie sono **ortogonali ma non indipendenti**: la loro combinazione è regolata da vincoli interpretativi espliciti, alcuni **enforced da Schematron** (automatico) e altri **gestiti in fase editoriale** (manuale).

Non è ammessa l'introduzione di valori annotativi che non siano dichiarati nelle tassonomie. Il modello non è ontologico in senso rigido, ma costituisce una **ontologia interpretativa leggera**, progettata per garantire:

* interrogabilità computazionale (XPath, XQuery);
* trasparenza metodologica;
* auditabilità filologica e riproducibilità dell'annotazione.

### 1.1 Stack di Validazione (componenti del pacchetto)
L'integrità del sistema è garantita da una catena di validazione a tre livelli inclusa nella repository:

1.  **Sorgente (ODD):** definizione astratta e documentazione tecnica in
`tei/taxonomy/schema/taxonomy-odd.odd`.
2.  **Struttura (Relax NG):** validazione grammaticale e controllo di integrità strutturale tramite
`tei/taxonomy/schema/taxonomy-rng.rng` (generato da ODD).
3.  **Logica (Schematron):** vincoli semantici avanzati e coerenza dei prefissi/relazioni tramite
`tei/taxonomy/schema/taxonomy-sch.sch` (generato da ODD, queryBinding="xslt").

**Flusso di generazione**:
`taxonomy-odd.odd` → Roma (oXygen) → `taxonomy-rng.rng` + `taxonomy-sch.sch`.

## 2. Assi interpretativi del sistema
Il modello si articola in **tre assi interpretativi principali**, ciascuno dei quali corrisponde a un diverso livello di descrizione del testo.

### 2.1 Asse fenomenologico
Descrive **ciò di cui il testo parla** e il modo in cui il contenuto mistico e dottrinale viene articolato nel discorso. Tassonomie coinvolte:

* `func` — funzioni retoriche e discorsive;
* `mystic_state` — stati mistici e fenomenologici;
* `relation` — relazioni concettuali e intertestuali.

### 2.2 Asse prudenziale
Descrive **come il testo gestisce il rischio dottrinale** in un contesto storico‑inquisitoriale.
Tassonomie coinvolte:

*   `risk` — condizioni storiche e teologiche di esposizione;
*   `operation` — operazioni discorsive concrete (delimitazione, attenuatio, precisatio, declaratio, riequilibrio);
*   `exposition` — livello di esposizione dottrinale.

### 2.3 Asse strutturale ed esplicativo
Descrive **dove** un segmento agisce nel discorso e **con quale forza interpretativa**. Tassonomie coinvolte:

*   `impact` — impatto interpretativo, **esito della discretizzazione dell'indice composito N–A–F (§5)**, non giudizio diretto;
*   `phase` — fase discorsiva.

## 3. Tassonomie operative (core)

```xml
<classDecl>
<taxonomy xml:id="func"/>
<taxonomy xml:id="relation"/>
<taxonomy xml:id="impact"/>
<taxonomy xml:id="risk"/>
<taxonomy xml:id="mystic_state"/>
<taxonomy xml:id="operation"/>
<taxonomy xml:id="exposition"/>
<taxonomy xml:id="phase"/>
<!-- tassonomie-banda di servizio: vocabolario controllato della <fs> d'impatto (N/A),
     non assi @ana. Portano a 10 il totale degli elementi <taxonomy> in classDecl. -->
<taxonomy xml:id="impact-band-N"/>
<taxonomy xml:id="impact-band-A"/>
</classDecl>
```

Gli **otto** assi sopra sono le tassonomie interpretative destinate all'`@ana`; le due `impact-band-*`
sono tassonomie di servizio (vocabolario delle bande N/A registrate nella `<fs>` dell'indice, cfr. §5).
Gli elementi `<taxonomy>` complessivi in `classDecl` sono quindi **dieci**.

**Elenco completo dei valori ammessi**
L'elenco delle `<category>` per ciascuna tassonomia è definito nel file
**`./tassonomia-gh.xml`**, che costituisce la **fonte normativa primaria** dei valori annotativi.

## 4. Uso dell'attributo `@ana`
In TEI P5 l'attributo `@ana` ha tipo **pointer** e **deve contenere URI o fragment identifier** che puntano alle categorie tassonomiche (es. riferimenti interni `#xml-id`).
L'attributo `@ana` può contenere **valori multipli**, separati da spazi bianchi (whitespace), ciascuno riferito a una categoria distinta.

### Esempio (forma TEI‑compliant)

```xml
<seg
ana="#pedagogia
  #relation-mistica-attiva-meditazione
    #risk-dottrinale
      #operation-precisatio
        #exposition-high
          #phase-mediana
            #impact-high">
Testo annotato del manoscritto...
</seg>
```

### 4.1 Regole sui prefissi
**Regola generale**: in tutte le tassonomie tranne `func`, l'identificatore di ogni categoria inizia con il prefisso della tassonomia radice a cui appartiene.

**Esempio**:
- Tassonomia `risk`
→ categorie come `risk-dottrinale`, `risk-quietismo`, `risk-panteismo`, `risk-impeccabilita`, `risk-ambiguita` (prefisso `risk-` obbligatorio)
- Tassonomia `operation`
→ categorie come `operation-delimitazione`, `operation-attenuatio`, `operation-precisatio`, `operation-declaratio`, `operation-riequilibrio` (prefisso `operation-` obbligatorio)
- Tassonomia `exposition`
→ categorie come `exposition-low`, `exposition-medium`, `exposition-high`, `exposition-critical` (prefisso `exposition-` obbligatorio)

**Eccezione**: l'asse `func` è **esente dal vincolo di prefisso tassonomia**.
Le sue categorie di primo livello non portano il prefisso `func-`:
- ✅ `legittimazione`, `pedagogia`, `rischio`, `ethos` (NO prefisso `func-`).

Le loro sottocategorie seguono la gerarchia naturale e il prefisso della categoria madre:
- ✅ `legittimazione-biblica`, `legittimazione-liturgica`, `legittimazione-tradizione`
- ✅ `pedagogia-introduzione`, `pedagogia-discernimento`, `pedagogia-esemplificazione`
- ✅ `rischio-attenuatio`, `rischio-precisatio`, `rischio-declaratio`
- ✅ `ethos-umilta`, `ethos-esperienza`, `ethos-obbedienza`

**Implementazione**:
il vincolo è **imposto dal file `taxonomy-sch.sch`** mediante la regola Schematron `category-prefix-consistency`; per i rami di `func` vale la regola `func-branch-consistency` (§8.2).

### 4.2 Marcatori trasversali: `phase-critical`
La categoria `phase-critical` della tassonomia `phase` è un **marcatore trasversale**, non posizionale.

**Significato**: segnala che il segmento è **teologicamente delicato** indipendentemente da dove si colloca nella sequenza discorsiva (introduzione, sezione mediana, o conclusione).

**Regola di applicazione**: quando un passaggio riceve `#phase-critical`, deve ricevere **contemporaneamente** uno e uno solo tra:
- `#phase-introduction` (se il passaggio critico si trova nella fase introduttiva)
- `#phase-mediana` (se il passaggio critico si trova in sezione centrale)
- `#phase-conclusive` (se il passaggio critico si trova in conclusione)

**Esempio corretto** (sono mostrati i soli token pertinenti; un segmento reale porta anche gli altri assi obbligatori, §8.3):

```xml
<seg
ana="#phase-critical
      #phase-mediana
        #exposition-critical
          #risk-quietismo">
Testo con problematiche teologiche in sezione centrale...
</seg>
```

**Esempio scorretto** (manca fase posizionale):

```xml
<seg
ana="#phase-critical
    #exposition-critical
      #risk-quietismo">

<!-- Errore: manca fase posizionale (introduction/mediana/conclusive) -->
</seg>
```

**Implementazione**: il vincolo è **imposto in CI** dalla guardia di co-occorrenza (`cooccurrence_guard.py`, workflow *Validate Text*) — vedi §8.3.

## 5. Indice composito di impatto (N–A–F)
L'indice di impatto è un valore **derivato** (non una tassonomia) che quantifica
la forza regolativa di ogni occorrenza annotata. Combina tre parametri:

- **N** = necessità interpretativa (esposizione dottrinale del passo *prima*
  dell'intervento), assegnata per **banda** (Critica/Alta/Media/Bassa → ancore 0.90/0.75/0.55/0.30);
- **A** = riduzione dell'ambiguità (quanto l'intervento restringe le letture),
  assegnata per **banda** (Alta/Media/Bassa → ancore 0.85/0.675/0.40);
- **F** = funzione prudenziale, espressa come **classe formale del marcatore** su
  scala ordinale {1, 2, 3}, **derivata dal rango dell'asse `operation`**:
  - `operation-delimitazione` → F = 1 (il «cioè»: circoscrive una parola);
  - `operation-attenuatio` / `operation-precisatio` / `operation-riequilibrio`
    → F = 2 (il «s'intende/ non s'intende»: ridefinisce una proposizione);
  - `operation-declaratio` → F = 3 (il «io mi dichiaro»: dichiarazione performativa).

N e A si assegnano scegliendo una **banda**; il valore‑ancora è determinato dalla banda,
l'annotatore non digita il decimale. F si legge dall'asse `operation`.

### 5.1 Formula (AHP)
Pesi da confronti a coppie (Analytic Hierarchy Process) in rapporto F : N : A = 4 : 2 : 1:

    I = (4·Fnorm + 2·N + 1·A) / 7,   con Fnorm = F/3

(w_F = 4/7, w_N = 2/7, w_A = 1/7).

> **Nota sull'etichetta.** La sigla storica «N–A–F» elenca i parametri, non la
> loro gerarchia. Nel modello AHP **F è il peso dominante** (4/7), seguito da N
> (2/7) e A (1/7): l'ordine di importanza è dunque F → N → A.

### 5.2 Discretizzazione (soglie calibrate)
Il valore I è ricondotto alle 4 categorie dell'asse `impact`. Le soglie **non sono
fissate a priori**: sono **calibrate sul campione** e verificate contro la
distribuzione reale dei valori di I (le 29 glosse della matrice, §6 di `docs/base-dati_campionamento.md`). Il taglio superiore isola le
occorrenze a massima forza regolativa; i tagli intermedi cadono in corrispondenza
degli addensamenti della distribuzione. Una volta calibrate, restano **invarianti
su tutto il corpus**:

- `impact-low`:      I < 0.50
- `impact-medium`:   0.50 ≤ I < 0.66
- `impact-high`:     0.66 ≤ I < 0.82
- `impact-critical`: I ≥ 0.82

Nel campione la banda `impact-critical` viene a **coincidere** con le *declaratio*
(F = 3), i sigilli performativi di ortodossia. Si tratta di un **esito riscontrato**,
non di una definizione: la banda è determinata dalla soglia (I ≥ 0.82), non dalla
categoria di `operation`. La coincidenza è coerente con il `catDesc` di
`impact-critical`.

### 5.3 Registrazione TEI
La classe discreta è dichiarata in `@ana` sul segmento (una delle 4 categorie
`impact`); il calcolo (N_band, A_band, N, A, F, Fnorm, I) è registrato come **feature structure** `<fs>`
in `<standOff type="impact-index">`, collegata al segmento via `@corresp`. La
formula è dichiarata **una sola volta** nell'`editorialDecl`, non ripetuta.

Oltre a `impact-index`, il modello impiega altri tre strati `<standOff>` fratelli di `<text>`: `rhetorical-figures` (figure retoriche), `semantic-focus` (aree `#area-*`) e `semantic-chains` (catene tematiche e relazioni rischio↔operazione/intertesto, via `<link>`/`<linkGrp>`). Le catene semantiche coprono **tutti e tre i libri**: 199 `<linkGrp>` in totale (Libro I 40, Libro II 46, Libro III 113).

### 5.4 Robustezza
Ricalcolo con pesi alternativi (analisi di sensibilità): la quota di segmenti che cambiano banda è pubblicata come misura di robustezza in [`docs/sensitivity-indice-impatto.md`](../../docs/sensitivity-indice-impatto.md).

## 6. Vincoli semantici cross-assiali
Alcuni vincoli collegano categorie provenienti da assi diversi. Di seguito sono elencati i vincoli **cross-assiali** principali.

### 6.1 Corrispondenza `rischio-*` ↔ `operation-*`
**Regola semantica fondamentale**:
Ogni categoria della tassonomia `func` che appartenga al ramo `rischio` (cioè `rischio-attenuatio`, `rischio-precisatio`, `rischio-declaratio`) presuppone logicamente una categoria corrispondente dalla tassonomia `operation`.

| Categoria `func`     | Categoria `operation` |
|----------------------|-----------------------|
| `rischio-attenuatio` | `operation-attenuatio`|
| `rischio-precisatio` | `operation-precisatio`|
| `rischio-declaratio` | `operation-declaratio`|

**Significato**:
- `rischio-attenuatio` descrive la **strategia autoriale** di mitigazione di un enunciato rischioso (perché l'autrice interviene)
- `operation-attenuatio` descrive il **meccanismo discorsivo concreto** (glossa, precisazione, parentetica) tramite cui la mitigazione avviene (come il testo interviene)

**Regola di applicazione**:
Un segmento che riceve `#rischio-attenuatio` deve ricevere anche `#operation-attenuatio`. Analogamente per `precisatio` e `declaratio`, salvo l'eccezione che segue.

**Eccezione dichiarata**:
In sette segmenti di `castello-anima-teiText.xml` l'operazione non corrisponde al `rischio-*`, perché secondo i loro commenti la recinzione agisce per riequilibrio (i primi cinque) o per precisatio (gli ultimi due), e l'asse `operation` registra il meccanismo effettivo del passo:

| Segmento | `func` | `operation` |
|----------|--------|-------------|
| `seg-b2-c20p37-sollievo-nonlasciata` | `rischio-precisatio` | `operation-riequilibrio` |
| `seg-b2-c20p42-disciplina` | `rischio-precisatio` | `operation-riequilibrio` |
| `seg-b3-c16p28-niente-trasformatione` | `rischio-precisatio` | `operation-riequilibrio` |
| `seg-b3-c16p37-certezza-niente` | `rischio-attenuatio` | `operation-riequilibrio` |
| `seg-b3-c34p11-riequilibrio-patire` | `rischio-precisatio` | `operation-riequilibrio` |
| `seg-b3-c16p36-indifferenza-lode` | `rischio-declaratio` | `operation-precisatio` |
| `seg-b3-c16p38-cautela-scrittura` | `rischio-declaratio` | `operation-precisatio` |

**Esempio corretto** (sono mostrati i soli token pertinenti):

```xml
<seg
ana="#rischio-attenuatio
#operation-attenuatio
#risk-dottrinale
#legittimazione">
Glosse esplicative che smorzano formulazioni rischiose...
</seg>
```

**Esempio scorretto** (manca operazione corrispondente):

```xml
<seg ana="#rischio-attenuatio
#legittimazione">
<!-- Errore: manca #operation-attenuatio -->
</seg>
```

**Implementazione**:
il vincolo è **formalmente dichiarato ma non ancora codificato in Schematron** (vedi §8.3).
È gestito mediante **linee guide editoriali** e **revisione manuale** in fase di annotazione.

**Status**: Un futuro aggiornamento a `taxonomy-sch.sch` dovrà includere una regola Schematron che enforci questa corrispondenza automaticamente, con l'eccezione dei sette segmenti elencati sopra.

## 7. Querying (XPath/XQuery – esempi)
>**Nota:** le query presuppongono che il namespace TEI (`xmlns:tei="http://www.tei-c.org/ns/1.0"`) sia correttamente dichiarato nel processore XPath/XQuery e che `@ana` contenga **pointer** (fragment identifier con `#`).

### Segmenti a rischio dottrinale non specificato con operazione attenuativa

```xpath
//tei:seg[matches(@ana, '#risk-dottrinale') and matches(@ana, '#operation-attenuatio')]
```

### Segmenti marcati come critical in fase mediana

```xpath
//tei:seg[matches(@ana, '#phase-critical') and matches(@ana, '#phase-mediana')]
```

### Segmenti che ricevono strategia di rischio (per validazione)

```xpath
//tei:seg[matches(@ana, '#rischio-')]
```

### Tutti i segmenti che violano il vincolo `rischio-*` ↔ `operation-*` (per validazione manuale; attese solo le eccezioni del §6.1)

```xpath
//tei:seg[(matches(@ana, '#rischio-attenuatio') and not(matches(@ana, '#operation-attenuatio')))
  or (matches(@ana, '#rischio-precisatio') and not(matches(@ana, '#operation-precisatio')))
  or (matches(@ana, '#rischio-declaratio') and not(matches(@ana, '#operation-declaratio')))]
```

## 8. Validazione e setup ambientale
### 8.1 Configurazione oXygen XML Editor
Per attivare la validazione automatica (strutturale e logica) durante l'editing della tassonomia, `tassonomia-gh.xml` referenzia gli schemi locali inclusi nel pacchetto:

```xml
<?xml-model
href="schema/taxonomy-rng.rng" type="application/xml"
schematypens="http://relaxng.org/ns/structure/1.0"?>
<?xml-model href="schema/taxonomy-sch.sch" type="application/xml"
schematypens="http://purl.oclc.org/dsdl/schematron"?>
```

Il percorso `href` è relativo a `tei/taxonomy/`. Il testo codificato usa altri schemi, dichiarati in `castello-anima-teiText.xml` e descritti in [`schema/README.md`](../../schema/README.md).

### 8.2 Vincoli Schematron (automatici)
Il sistema impone controlli rigorosi via Schematron (definiti in `taxonomy-sch.sch`):

*   **`category-catdesc-present`**: Ogni `<category>` deve contenere un `<catDesc>`.
*   **`category-catdesc-not-empty`**: Il contenuto di ogni `<catDesc>` non può essere vuoto (solo spazi bianchi).
*   **`category-prefix-consistency`**: Per tutte le tassonomie tranne `func`, ogni categoria inizia con il prefisso della tassonomia radice (es. `risk-*`, `operation-*`, `exposition-*`, etc.).
*   **`taxonomy-category-xmlid-unique`**: Unicità globale di `@xml:id` su tutti gli elementi `<taxonomy>` e `<category>` (rete di sicurezza per i validatori RelaxNG che non controllano gli ID duplicati).
*   **`func-branch-consistency`**: Nell'asse `func` (esente dalla prefissazione radice), ogni `<category>` deve appartenere a uno dei quattro rami — `legittimazione`, `pedagogia`, `rischio`, `ethos` — o iniziare con uno di essi seguìto da trattino.

### 8.3 Vincoli di annotazione — automatizzati e manuali

Parte di questi vincoli è oggi **imposta automaticamente dalla CI**; resta manuale solo la corrispondenza fra i rami interni di `func` e `operation`.

**Automatizzati in CI (bloccanti):**

- **Coerenza `@ana` → categorie** — ogni token `@ana` punta a una categoria di `tassonomia-gh.xml`: guardia **E2** (`e2_guard.py`, workflow *Validate Text*).
- **Cardinalità degli assi** — ogni `<seg>` annotato porta un solo valore di `operation`, `risk`, `exposition` e `impact`, almeno uno di `func`, al più uno di `mystic_state`, una sola fase posizionale; `relation` è libera: **guardia di co-occorrenza** (`cooccurrence_guard.py`).
- **Compatibilità `phase-critical`** (vedi §4.2) — `#phase-critical` sempre con una e una sola fase posizionale (`#phase-introduction`/`#phase-mediana`/`#phase-conclusive`): **guardia di co-occorrenza** (`cooccurrence_guard.py`).
- **Coerenza dell'indice `impact-index`** (vedi §5.3) — vocabolario delle bande, valori-ancora, `I` = formula e classe `#impact-*` = banda di `I`: **Schematron `impactindex.sch`** (workflow *Validate Text*).

**Ancora manuale (revisione editoriale):**

- **Corrispondenza `rischio-*` ↔ `operation-*`** (vedi §6.1): quando un segmento riceve `#rischio-attenuatio` (o `precisatio`, `declaratio`) deve ricevere la corrispondente `#operation-attenuatio` (o `precisatio`, `declaratio`), salvo i sette segmenti dichiarati come eccezione. Non ancora convertita in regola Schematron.

**Nota.** La presenza della `<fs>` per ogni `<seg>` annotato è imposta in CI dallo Schematron `impactindex.sch`, la congruenza F ↔ `operation` nella clausola del commento da `commenti_guard.py`. Il confronto fra la F della `<fs>` e l'`operation` in `@ana` resta allo strumento `tools/impact_index.py`, in modalità audit (non bloccante in CI).

## 9. Come citare questo lavoro
Se utilizzi questo sistema tassonomico o i file di validazione nella tua ricerca, cita come segue:

**Citazione bibliografica**
> Luciano Longo, *Sistema Tassonomico del modello TEI interpretativo per il Castello dell'anima di Teresa di San Geronimo* (versione 2026), Repository GitHub: https://github.com/luciano-longo77/castello-anima-TEI-IA

**Formato BibTeX**

```bibtex
@software{longo_tassonomia_2026,
  author       = {Longo, Luciano},
  title        = {Sistema Tassonomico del modello TEI interpretativo per il Castello dell'anima},
  year         = {2026},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/luciano-longo77/castello-anima-TEI-IA}},
  note         = {TEI + IA controllata}
}
```

## 10. Workflow: aggiornamento e rigenerazione
Ogni modifica al sistema tassonomico deve avvenire tramite **Pull Request** e includere:

1. **Aggiornamento di `tei/taxonomy/tassonomia-gh.xml`**: aggiunta/modifica di categorie o descrizioni.
2. **Rigenerazione dello schema** (se necessario): usare Roma (oXygen) per generare `taxonomy-rng.rng` e `taxonomy-sch.sch` a partire da `tei/taxonomy/schema/taxonomy-odd.odd`. Aggiornare poi le impronte in `tei/taxonomy/schema/taxonomy-odd.sha256`, che la CI confronta con i tre file, e includere nella PR l'ODD, i due file generati e le impronte.
3. **Aggiornamento del presente documento (`Sistema Tassonomico.md`)** per riflettere i nuovi assi, categorie, o vincoli, inclusi eventuali aggiornamenti alla mappatura a tre assi interpretativi (§2) se una nuova tassonomia viene introdotta.

## 11. Materiali della cartella

Oltre alla fonte normativa (`tassonomia-gh.xml`) e agli schemi (`schema/`), la cartella
`tei/taxonomy/` raccoglie materiali di corredo, qui elencati perché nessun altro documento
vi rimanda:

| File | Che cos'è |
|---|---|
| [`docs/Documento metodologico.md`](docs/Documento%20metodologico.md) | La nota metodologica estesa del sistema tassonomico. |
| [`docs/rng-taxonomy-diagram.md`](docs/rng-taxonomy-diagram.md) | Diagramma della struttura RelaxNG della tassonomia. |
| [`docs/Interpretive_Taxonomy_v1-4.html`](docs/Interpretive_Taxonomy_v1-4.html) | Presentazione navigabile della tassonomia interpretativa. |
| [`esempio/README-Esempio di annotazione tassonomica.md`](esempio/README-Esempio%20di%20annotazione%20tassonomica.md) | Guida all'esempio di annotazione: come leggere `taxonomy-text-model.xml`. |
| [`esempio/taxonomy-text-model.xml`](esempio/taxonomy-text-model.xml) | L'esempio di annotazione, validato in CI da *Validate Taxonomy*. |
| [`esempio/viewer-text-ex.html`](esempio/viewer-text-ex.html) | Visualizzatore dell'esempio annotato, apribile nel browser. |
| [`docs/validate-taxonomy.html`](docs/validate-taxonomy.html) | Guida all'integrazione CI/CD della validazione tassonomica. |
| [`log/[index] – Tassonomia interp.md`](log/%5Bindex%5D%20%E2%80%93%20Tassonomia%20interp.md) | Indice dei 15 log di lavorazione della tassonomia, in `log/`. |

I file in `log/` sono **materiale di lavorazione**: documentano le decisioni prese sugli assi
nel corso del progetto, non hanno valore normativo.

## 12. Statuto del documento
Questo documento descrive il sistema tassonomico a **scopo di orientamento**. La **fonte normativa vincolante** resta *tassonomia-gh.xml (dati) e taxonomy-odd.odd (definizione formale)*; in caso di divergenza tra questo documento e i file XML della repository, prevalgono questi ultimi.


**Licenza:**
Tutti i contenuti del repository sono rilasciati sotto licenza
**Creative Commons Attribution 4.0 International (CC BY 4.0)**.
