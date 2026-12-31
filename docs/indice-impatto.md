# Indice d'impatto (`impact-index`)
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

Documentazione dell'**indice d'impatto** del modello TEI+IA del *Castello dell'anima*.
Vocabolario: `tassonomia-gh.xml`, asse `impact`. Procedura di assegnazione passo per passo:
`Protocollo-indice-impatto.md`.

---

## Indice

- [Cos'è](#cosè)
- [Posizione nella pipeline](#posizione-nella-pipeline)
- [I tre parametri](#i-tre-parametri-scala-01)
- [F - rango ordinale dell'asse `operation`](#f---rango-ordinale-dellasse-operation)
- [N e A - bande e valori-ancora](#n-e-a---bande-e-valori-ancora)
- [Formula (pesi AHP)](#formula-pesi-ahp)
- [Bande (asse `impact`)](#bande-asse-impact)
- [Comportamento dell'indice](#comportamento-dellindice)
- [Codifica TEI](#codifica-tei)
- [Automazione - `impact_index.py`](#automazione--impact_indexpy)
- [Pipeline e workflow sperimentale](#pipeline-e-workflow-sperimentale)
- [Robustezza e riproducibilità](#robustezza-e-riproducibilità)
- [Limiti e validità](#limiti-e-validità)

---

## Cos'è

Metrica composita che misura la **forza regolativa** di una glossa, citazione o segmento
prudenziale nel punto esatto in cui compare. Opera **a valle** dell'interpretazione
filologica, su unità già codificate: non giudica l'ortodossia dell'intervento, ne
quantifica l'incidenza sulla tenuta del discorso. Pesi e soglie sono **fissi e invariati**
su tutto il corpus, così ogni occorrenza è comparabile con ogni altra.

L'indice è, insieme, un **valore statico**, quanto un nodo pesa nella sua posizione, e la
base di una **misura dinamica**: sotto perturbazione controllata (§ *Pipeline e workflow*),
la sua oscillazione **ΔI** dice quanto il discorso dipende da quel nodo. Il primo valore descrive,
il secondo prova.

## Posizione nella pipeline

L'indice non è un modulo isolato: è il terzo anello di una catena che va dal dato materiale alla misura sperimentale.

```
testo costituito (trascrizione interpretativa)
        ↓
annotazione TEI interpretativa      ← <seg> + tassonomia @ana (func, operation, risk,
        ↓                             exposition, phase, mystic_state, relation) + @hand/@place
INDICE D'IMPATTO  ← (questo documento)   a valle, su unità già codificate
        ↓
validazione a 3 livelli             ← RelaxNG · Schematron · sperimentale (TEI+IA)
        ↓
IA controllata (expert-in-the-loop) ← eventi sperimentali, mai retroattivi sul testo
        ↓
misura ΔI su D1/D2/D3
```

La direzione è  **(1)** filologo → **(2)** codifica TEI → **(3)** intervento computazionale.
L'attribuzione di senso resta in ogni fase prerogativa del filologo; l'indice ne è un
derivato formale, non un giudizio autonomo.

## I tre parametri (scala 0–1)

| Sigla | Parametro | Definizione operativa |
|-------|-----------|-----------------------|
| **N** | necessità interpretativa | quanto il passo era dottrinalmente esposto *prima* dell'intervento; stima controfattuale interna al *Castello*, senza termini di confronto esterni |
| **A** | riduzione dell'ambiguità | quanto l'occorrenza restringe le letture possibili dei termini ad alta densità mistica (unione, fusione, *otium*, annichilazione, trasformazione) |
| **F** | funzione prudenziale | rango ordinale dell'operazione del marcatore (vedi sotto) — non stimato |

N e A sono le due sole **decisioni interpretative**; F si legge dalla codifica. La procedura
d'assegnazione — rubriche, criteri, esempi ancorati — è nel `Protocollo-indice-impatto.md`.

## F - rango ordinale dell'asse `operation`

F è il **rango dell'operazione** dichiarata in `@ana`, normalizzato `Fnorm = F/3`.

| Grado | Operazioni (`operation`) | Correlato fenomenologico (Casapullo) |
|:-----:|--------------------------|--------------------------------------|
| 1 | `delimitazione` | *cioè* — delimita una parola |
| 2 | `attenuatio`, `precisatio`, `riequilibrio` | *s'intende / non s'intende* — ridisegna una proposizione |
| 3 | `declaratio` | *io mi dichiaro* — dichiarazione performativa |

I gradi sono **classi funzionali**, non un elenco chiuso di formule: un marcatore non
canonico si assegna al grado la cui **operazione** condivide. La scala è robusta perché colloca
nello stesso grado le operazioni più difficili da distinguere (attenuatio ↔ precisatio).
Serialità decrescente dei marcatori nel campione codificato — **cioè 150 · s'intende/non s'intende 56 (9 negate) · mi dichiaro 4** .

## N e A - bande e valori-ancora

La formula richiede un **numero**, mentre il giudizio filologico è affidabile solo a
livello di **banda**. N e A si assegnano perciò scegliendo una banda; il valore è poi determinato da
un **valore-ancora fisso** per banda. L'annotatore sceglie la banda, non il decimale.

| Parametro | Critica | Alta | Media | Bassa |
|-----------|:-------:|:----:|:-----:|:-----:|
| **N** | 0.90 | 0.75 | 0.55 | 0.30 |
| **A** | — | 0.85 | 0.675 | 0.40 |

Le soglie di banda e i criteri d'attribuzione (con esempi ancorati) sono nel **Protocollo**.
Effetto: l'indice diventa **interamente ordinale**, tre giudizi di banda (F si legge, N e A
si scelgono) e ogni cifra è determinata. A parità di bande scelte si ottiene lo stesso identico **I**: 
il giudizio si esercita sulla banda — categoria ordinale ispezionabile — non su un decimale non ispezionabile.

## Formula (pesi AHP)

```
I = (4·Fnorm + 2·N + 1·A) / 7          Fnorm = F / 3
wF = 4/7    wN = 2/7    wA = 1/7        (F : N : A = 4 : 2 : 1)
```

Pesi derivati per confronto a coppie (Analytic Hierarchy Process): F:N = 2, N:A = 2,
F:A = 4. **Internamente consistenti** perché F:A = 4 coincide con (F:N) × (N:A) = 2 × 2 →
*consistency ratio* = 0; verificabile a mano. F è dominante perché è il segnale meno
inferenziale (N è condizione ma non atto; A è in parte già catturato dalla scelta del
marcatore).

> **Nota di replica.** Nella formula si inserisce **sempre `Fnorm`, mai F grezzo**: un F non
> normalizzato (1–3 anziché 0.333–1) porterebbe I fuori scala senza segnalare l'errore.

## Bande (asse `impact`)

Soglie fisse, tagliate sulla distribuzione reale del campione (le 29 glosse della matrice, §6 di `docs/base-dati_campionamento.md`) e invariate sul
corpus:

| Banda | Soglia |
|-------|--------|
| `impact-low` | I < 0.50 |
| `impact-medium` | 0.50 ≤ I < 0.66 |
| `impact-high` | 0.66 ≤ I < 0.82 |
| `impact-critical` | I ≥ 0.82 |

## Comportamento dell'indice

Con i valori-ancora, il grado di F **determina una finestra di due classi**; dentro la
finestra sono N e A a scegliere la classe. È una proprietà della formula, verificabile
calcolando l'indice ai due estremi delle ancore per ciascun grado:

| F (operazione) | I minimo → massimo | Classi raggiungibili |
|:--------------:|:------------------:|----------------------|
| 1 (`delimitazione`) | 0.333 → 0.569 | `low` / `medium` |
| 2 (`attenuatio`/`precisatio`/`riequilibrio`) | 0.524 → 0.760 | `medium` / `high` |
| 3 (`declaratio`) | 0.714 → 0.950 | `high` / `critical` |

Due letture: (1) **F fissa la finestra** — giustificazione del peso dominante 4/7: una
`delimitazione` non raggiunge mai `high`, una `declaratio` non scende mai sotto `high`. (2)
**dentro la finestra decidono N e A** — nel grado 2, per esempio, sono i due parametri stimati
a separare `medium` da `high`: la prova che non sono decorativi, ma risolvono la classe dove F
lascia margine. Il confronto banda↔decimale su un campione già codificato si ottiene con
`impact_index.py` in modalità audit (§ *Automazione*).

## Codifica TEI

Doppia registrazione: la **categoria discreta** in `@ana` sul `<seg>`; il **calcolo** in un
`<fs>` dentro `<standOff type="impact-index">`, fratello di `<text>`, collegato via
`@corresp`. La formula è dichiarata **una sola volta** in `editorialDecl`; il valore `I` è
prodotto dal calcolo, mai immesso dall'annotatore. Si usa `<fs>`, non `<val>`.

```xml
<!-- nel testo: la sola categoria discreta -->
<seg xml:id="seg-b3-c1p8-desiderio"
     ana="#rischio-precisatio #operation-precisatio #risk-quietismo #exposition-critical
          #phase-mediana #phase-critical #mystic_state-quiete
          #relation-mistica-passiva-quiete #impact-high"
     hand="#ink_1" cert="medium"> (...) incomincia l'anima a perdire qualunque desiderio (...)</seg>

<!-- in standOff, stesso documento del testo: il fascio computabile -->
<standOff type="impact-index">
  <fs xml:id="idx-seg-b3-c1p8-desiderio" corresp="#seg-b3-c1p8-desiderio" cert="medium">
    <f name="N_band"><symbol value="critica"/></f>   <!-- banda scelta dall'annotatore -->
    <f name="A_band"><symbol value="alta"/></f>      <!-- banda scelta dall'annotatore -->
    <f name="N"><numeric value="0.90"/></f>          <!-- banda Critica → ancora 0.90 -->
    <f name="A"><numeric value="0.85"/></f>          <!-- banda Alta    → ancora 0.85 -->
    <f name="F"><numeric value="2"/></f>             <!-- operation precisatio → grado 2 -->
    <f name="Fnorm"><numeric value="0.667"/></f>
    <f name="I"><numeric value="0.760"/></f>
  </fs>
</standOff>
```

**Esempio.** N: banda Critica → 0.90 · A: banda Alta → 0.85 · F: `precisatio` → grado 2 →
**I = (4·0.667 + 2·0.90 + 0.85) / 7 = 0.760 → `impact-high`**.

## Automazione — `impact_index.py`

Il calcolo è affidato a uno **script deterministico** (Python, `lxml`), fedele al principio:
I non si digita, si calcola. Confine netto fra ciò che resta umano e ciò che è meccanico.

**Input umano — due sole etichette per segmento:** la banda di N e la banda di A.

**Il resto è automatico:** lettura di F dall'asse `operation`, `Fnorm = F/3`, conversione
delle bande nei valori-ancora, calcolo di I, assegnazione della banda `impact-*`, checklist di
validazione. (La *scrittura* della `<fs>` nel documento è affidata agli strumenti visuali —
Calcolatore e Assistente `@ana` in `tools/` —; lo script calcola, verifica e rende auditabile.)

Due modalità:

- **authoring** — da una tabella `id;banda_N;banda_A` calcola I e la banda per molti segmenti
  (la scrittura della `<fs>` è affidata agli strumenti visuali);
- **audit** — legge le `<fs>` già presenti, ri-mappa i loro valori alle bande, ricalcola con
  le ancore e confronta con l'`impact-*` dichiarato; risolve i puntatori
  (`@corresp`/`@target`/`<link>` → `xml:id` esistenti); esegue RelaxNG e Schematron opzionali.

```bash
# audit dell'intero teiText + validazione TEI
python3 tools/impact_index.py tei/text/castello-anima-teiText.xml \
        --rng <schema-relaxng> --sch <regole-schematron>

# authoring da bande decise dall'annotatore
python3 tools/impact_index.py tei/text/castello-anima-teiText.xml --bands bande.csv
```

```csv
# bande.csv  —  id;banda_N;banda_A
seg-b3-c1p8-desiderio;critica;alta
seg-b3-c1p2-purificazione;critica;alta
```

Le stesse due bande producono **output identico**: la riproducibilità è garantita per costruzione.

## Pipeline e workflow sperimentale

L'indice statico è la premessa di una **prova sperimentale**. La pipeline IA non tocca il
testo stabilito: genera **eventi sperimentali** su unità già codificate e ne misura
l'effetto, in un regime *expert-in-the-loop*.

### I tre scenari

Ogni perturbazione è una lettura alternativa `<rdg>`, marcata con un token di workflow e
registrata nell'apparato esterno (`variants/castello-anima-variants.xml`) e nel registro delle esecuzioni (`logs/runs.tsv`):

| Token workflow | Sigla | Operazione |
|----------------|:-----:|------------|
| `#workflow-rimozione` | **-CIT** | rimozione di una citazione, con la sua formula attributiva |
| `#workflow-recupero-cancellature` | **+TEXTsub** | ripristino dello stato anteriore a una revisione (cassatura recuperata o aggiunta rimossa), quando il manoscritto lo consente |
| `#workflow-aggiunta` | **+CIT** | integrazione *in extenso* di una citazione solo richiamata |
| `#workflow-validazione` | — | verifica della tenuta dei criteri annotativi sotto perturbazione |

Gli eventi sperimentali convalidati sono archiviati nell'**apparato esterno**
delle varianti come *eventi simulati*, **senza alcuna retroazione** sul testo stabilito: la
perturbazione entra solo come termine di confronto ermeneutico a valle.

### La misura: ΔI

Per ogni scenario si ricalcola l'indice sul nodo perturbato e se ne prende lo scarto:

```
ΔI = I(dopo perturbazione) − I(prima)
```

ΔI è un **sensore di instabilità**: se il valore statico dice *quanto un nodo pesa*, la sua
oscillazione dice *quanto il discorso dipende da esso*. È qui — e non nel valore statico di A
— che il test sperimentale interviene: A è un *input* dell'indice, mentre ciò che la
perturbazione verifica è ΔI. La variazione si proietta su tre dimensioni osservabili:

- **D1 — chiarezza argomentativa** (riduzione delle ambiguità nei nodi sensibili);
- **D2 — coesione strutturale** (misurata sulle catene semantiche che legano il segmento agli altri);
- **D3 — stabilità dottrinale percepita** (persistenza/oscillazione della cornice teologica).

Un ΔI ampio a fronte di una `-CIT` segnala un nodo che *dipende* dal proprio presidio; un ΔI
trascurabile, un presidio ridondante. Così la logica seriale della prudenza dottrinale passa
da postulato a evidenza verificabile.

### Governance dell'IA

L'IA agisce come **perturbatore controllato**, mai come interprete:

- modello, parametri (**temperatura, top-p**), operazioni e campi dell'audit-trail sono dichiarati nel
  blocco `xenoData` del teiHeader; i modelli di prompt stanno nel [protocollo](protocollo-IA-codifica.md)
  (Task F), il seed, nominale, in [`logs/runs.tsv`](../logs/runs.tsv);
- ogni output è sottoposto a controllo *expert-in-the-loop*: l'IA propone la perturbazione,
  il filologo ne stabilisce l'accettabilità dottrinale, teologica e stilistica;
- l'**indice d'impatto è calcolato dalla formula AHP su N/A/F ed è quindi indipendente dal
  modello IA**: l'IA interviene solo nella generazione degli scenari, non nel calcolo di I.

## Robustezza e riproducibilità

- **Sensibilità ai pesi** — ricalcolo con ponderazioni alternative; la quota di segmenti che
  cambiano banda è pubblicata come misura di sensibilità.
- **Determinismo** — versione del modello e parametri fissati; `I` prodotto dallo script; la
  griglia (formula, ancore, soglie) dichiarata una sola volta e invariata sul corpus.
- **FAIR** — testo, tassonomia, schemi e strumenti versionati in repository pubblico; ogni
  passaggio, dalla trascrizione alla misura, tracciabile e replicabile.

## Limiti e validità

L'indice d'impatto è uno **strumento euristico formalizzato**, non una misura assoluta: serve a rendere *comparabili e testabili* i dispositivi prudenziali del *Castello*, non a quantificarne un valore in sé. Se ne dichiarano i limiti, e il perimetro entro cui resta valido.

**1. Natura degli input.** Le bande `N` (necessità), `A` (riduzione d'ambiguità) e `F` (operazione) sono **giudizi editoriali**, non misure. La catena di validazione (RelaxNG, Schematron, guardie) certifica la *forma* e l'*integrità referenziale* dell'annotazione, non la sua **correttezza interpretativa**: nessuna guardia può stabilire se una banda sia «giusta». *Mitigazione:* le bande sono **ancorate** (valori fissi per livello) e documentate con rubriche ed esempi; l'indice è **ordinale/comparativo** — conta la banda `#impact-*`, non il terzo decimale — e la sua funzione è la comparabilità, non la misura.

**2. Circolarità fra stima e prova.** `N` è essa stessa una valutazione controfattuale («se togliessi il presidio, il nodo scivolerebbe verso l'eterodossia?»): pre-giudica in parte ciò che `ΔI` dovrebbe mostrare, e `ΔI` incorpora `N`. *Mitigazione:* `ΔI` **non è la prova da solo**. L'evidenza è la **convergenza (o divergenza)** fra tre dimensioni in parte indipendenti — `ΔI`, `D2` (coesione, *deterministica*, senza giudizio) e `D1`/`D3` (rubriche separate): è lo scarto *fra* le misure, non `ΔI` isolato, a sostenere o smentire l'ipotesi.

**3. Precisione apparente.** `I` è serializzato a tre decimali pur nascendo da poche scelte di banda discrete. *Mitigazione:* i decimali servono alla **riproducibilità byte-identica** del calcolo (verificata dallo Schematron a tolleranza 0.001), non a una pretesa di precisione di misura; l'output operativo è la **banda** (low/medium/high/critical), ed è su quella che poggiano lettura e grafici.

**4. Calibrazione e dimensione del campione.** Le soglie di banda sono tagliate sulla distribuzione di un campione ristretto (le 29 glosse della matrice del §6 di `docs/base-dati_campionamento.md`, alcune a confidenza `low`); il pilota sperimentale conta **15 loci**. *Mitigazione:* è uno **studio pilota/esplorativo**, dichiaratamente **non inferenziale-statistico**. Il campione è **ragionato** (*purposive*): selezionato sui nodi ad alta esposizione dottrinale per gli esperimenti −CIT/+TEXTsub/+CIT, non per rappresentatività dell'intera opera. Non si rivendica alcuna generalizzazione statistica oltre il corpus annotato.

**5. Dimensioni interpretative a valutatore singolo.** `D1` (chiarezza) e `D3` (stabilità) sono assegnate dal **solo editore**. *Mitigazione:* il limite è dichiarato; `D2` fornisce un'àncora **oggettiva** (deterministica).

**6. Riproducibilità vs tracciabilità.** Le operazioni sottrattive (−CIT, +TEXTsub) operano su testo già presente e sono **deterministiche**; l'unica operazione **generativa** (+CIT) usa un motore che non espone un `seed`, quindi **non è riproducibile** in senso stretto. *Mitigazione:* per il +CIT si garantisce **tracciabilità** (modello+versione, prompt, `output_hash` dell'esito validato), non riproducibilità: ogni esito è *verificabile a posteriori*, pur non essendo *rigenerabile* identico.

**Perimetro di validità.** Entro questi confini il metodo è uno strumento **formale, trasparente e auditabile** per trattare citazioni, glosse e rimandi come entità comparabili e per saggiarne la funzione con esperimenti ripetibili e revisionati (*expert-in-the-loop*). La sua forza sta nella **falsificabilità della pipeline**: ogni passo — annotazione, indice, variante sperimentale, misura — è ispezionabile, contestabile e rifattibile. I limiti qui dichiarati non indeboliscono i risultati: ne **definiscono l'ambito di validità**.
