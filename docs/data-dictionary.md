# Assi e categorie della tassonomia: dizionario dei dati
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*
[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

---

**Fonte**
*Generato da `tei/taxonomy/tassonomia-gh.xml`. Mappa ogni asse ai suoi `xml:id` e alla forma con cui compaiono in `@ana` nel testo.*
**Convenzione `@ana`:** token separati da spazio, con `#`. L'asse **`func`** compare **senza** prefisso d'asse (es. `#legittimazione-tradizione`); **tutti gli altri assi** col prefisso `#{asse}-…` (es. `#impact-low`, `#mystic_state-unione`).

---

> **Nota terminologica.** Tre termini ricorrono su assi diversi e non vanno confusi: «**rischio**» è un valore dell'asse **`func`** (funzione retorica, con sottovalori `rischio-attenuatio/-precisatio/-declaratio`); «**risk**» è l'asse autonomo della **classe di pericolo** (`risk-dottrinale/-quietismo/-panteismo/-impeccabilita/-ambiguita`); «**attenuatio/precisatio/declaratio**» sono valori dell'asse **`operation`** (operazione prudenziale). Stesse radici, assi distinti.

---

## `func`- Funzioni retoriche

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `legittimazione` | `#legittimazione` | Procedure retoriche che consolidano l’ortodossia del discorso mistico mediante appoggi biblici, liturgici e tradizionali (anche aurorali), usati per evitare sospetti di quietismo e per ancorare temi rischiosi all’autorità della Chiesa, dei santi. |
| `legittimazione-biblica` | `#legittimazione-biblica` | Citazioni e parafrasi scritturali, spesso in latino, impiegate per rendere accettabili concetti come "quiete", "infusione" e "unione", mostrando conformità alla dottrina e inserendo l’esperienza mistica in una cornice canonica. |
| `legittimazione-liturgica` | `#legittimazione-liturgica` | Ricorso a formule, stilemi e registri liturgici come garanzia devozionale e dottrinale, utile a circoscrivere affermazioni speculative e a integrare il trattato nella tradizione della preghiera ecclesiale. |
| `legittimazione-tradizione` | `#legittimazione-tradizione` | Appello a maestri della mistica esplicitamente richiamati in prima persona dall’autrice ("la mia santa madre Teresa" per Teresa d’Avila; "il mio padre beato Giovanni della Croce") come legittimazione autorevole, a creare continuità con la genealogia carmelitana e a rafforzare la credibilità di un’autrice priva di formazione scolastica. |
| `pedagogia` | `#pedagogia` | Strategie formative rivolte ad anime "incipienti", "proficienti" e "perfette", basate su distinzioni operative, esemplificazioni concrete e introduzione graduale ai concetti mistici, al fine di guidare il lettore nel discernimento e prevenire errori dottrinali. |
| `pedagogia-introduzione` | `#pedagogia-introduzione` | Sezioni introduttive e inquadramenti che predispongono il lettore all’orazione mentale e alla costruzione del “castello”, facendo leva sull’obbedienza e sulla dichiarata umiltà dell’autrice. |
| `pedagogia-discernimento` | `#pedagogia-discernimento` | Distinzioni tra (1) "meditazione", (2) "contemplazione acquisita", (3) "contemplazione infusa", (4) "quiete" e (5) "sospensione delle potenze", con cui l’autrice chiarisce la progressione mistica e aiuta il lettore-ascoltatore a riconoscere illusioni o inganni spirituali. |
| `pedagogia-esemplificazione` | `#pedagogia-esemplificazione` | Uso di immagini quotidiane (acqua, mare, torrente, giardino, specchio) e comparazioni che rendono intelligibili realtà sovrasensibili, traducendo la teologia mistica in scenari comprensibili anche a un pubblico poco istruito. |
| `rischio` | `#rischio` | Insieme di strategie volte a prevenire o correggere letture potenzialmente eterodosse, specialmente nei punti critici (ex: Libro III), dove emergono concetti come "impeccabilità", "fusione con Dio", "notte oscura" e perdita apparente del "libero arbitrio". |
| `rischio-attenuatio` | `#rischio-attenuatio` | Glosse esplicative aggiunte per smorzare formulazioni rischiose, con cui l’autrice riduce ambiguità dottrinali. |
| `rischio-precisatio` | `#rischio-precisatio` | Limitazioni semantiche che delimitano concetti radicali (come “divenir un altro Dio”, “sicurtà totale”), precisando che il libero arbitrio non viene mai abolito e che l’azione resta sempre divina. |
| `rischio-declaratio` | `#rischio-declaratio` | Dichiarazioni esplicite di adesione alla Chiesa e di rifiuto della “molinia” (Molinos), formulate per disinnescare ogni sospetto di quietismo e per riconfigurare enunciati pericolosi in senso ortodosso. |
| `ethos` | `#ethos` | Costruzione dell’immagine autoriale come donna ignorante, obbediente e priva di lettere, che scrive per comando del confessore; strategia di protezione che al contempo rivendica l’esperienza diretta come fonte primaria di sapere mistico. |
| `ethos-umilta` | `#ethos-umilta` | Professioni di "indegnità" e "ignoranza" per minimizzare la propria autorità; l’autrice usa queste formule per giustificare la scrittura teologica da parte di una donna. |
| `ethos-esperienza` | `#ethos-esperienza` | Rivendicazione dell’esperienza (“non parlo senza l’esperienza”) come fondamento epistemico che legittima il discorso spirituale in mancanza di titoli di studio o di formazione teologica. |
| `ethos-obbedienza` | `#ethos-obbedienza` | Insistenza sull’obbedienza al confessore (a scopo difensivo), vista come condizione necessaria per scrivere e come garanzia di umiltà, prudenza e sottomissione dottrinale. |

## `impact`- Indice d'impatto (classe discreta)

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `impact-high` | `#impact-high` | Fascia alta dell'indice (0.66 ≤ I < 0.82): forte forza regolativa del marcatore. Passaggi che ridefiniscono proposizioni dottrinali centrali (contemplazione infusa, unione, quiete, notte dei sensi), decisivi per la comprensione dell'opera e frequente oggetto di glosse prudenziali. |
| `impact-medium` | `#impact-medium` | Fascia intermedia dell'indice (0.50 ≤ I < 0.66): forza regolativa moderata. Marcatori che rafforzano o integrano i concetti principali (esempi, distinzioni, spiegazioni accessorie) senza modificarne l'assetto teologico. |
| `impact-low` | `#impact-low` | Fascia inferiore dell'indice (I < 0.50): minima forza regolativa del marcatore. Parti ornamentali o reiterative, utili all'enfasi ma non decisive per l'argomentazione teologica. |
| `impact-critical` | `#impact-critical` | Fascia superiore dell'indice (I ≥ 0.82): massima forza regolativa del marcatore. Nel campione coincide con le declaratio (F=3), i sigilli performativi di ortodossia ("io mi dichiaro"), collocati nei nodi dottrinalmente più esposti (trasformazione, apparente "impeccabilità", "sicurtà divina", "sospensione delle potenze"). |

## Bande di calcolo dell'indice: `N_band` / `A_band` / `F`

*Le bande **non** compaiono in `@ana`: sono i valori `<symbol>`/`<numeric>` dei campi della feature structure `<fs>` nello `<standOff type="impact-index">`. L'annotatore sceglie la **banda**; il decimale è l'**ancora fissa** con cui lo script calcola l'indice. Formula: **`I = (4·Fnorm + 2·N + A) / 7`** (pesi AHP F:N:A = 4:2:1); la classe `#impact-*` in `@ana` coincide con la banda di `I`.*

### `N` — necessità interpretativa (quattro bande)

| `N_band` (`<symbol>`) | ancora `N` | intervallo | Descrizione |
|---|---|---|---|
| `critica` | 0.90 | N ≥ 0.85 | La rimozione del presidio esporrebbe il passo a eresia esplicita (panteismo o quietismo). |
| `alta` | 0.75 | 0.65 ≤ N < 0.85 | Passo teologicamente sensibile: la glossa è strutturalmente utile, ma il nodo non collassa in eresia esplicita. |
| `media` | 0.55 | 0.45 ≤ N < 0.65 | Chiarificazione utile, esposizione moderata; l'assenza non produrrebbe deriva dottrinale. |
| `bassa` | 0.30 | N < 0.45 | Funzione marginale, ornamentale o descrittiva. |

### `A` — riduzione dell'ambiguità (tre bande)

| `A_band` (`<symbol>`) | ancora `A` | intervallo | Descrizione |
|---|---|---|---|
| `alta` | 0.85 | A ≥ 0.80 | Chiude quasi del tutto l'ambiguità e delimita con precisione. |
| `media` | 0.675 | 0.55 ≤ A < 0.80 | Restringe il campo ma lascia un margine di lettura. |
| `bassa` | 0.40 | A < 0.55 | Tocca l'ambiguità solo marginalmente. |

### `F` — rango dell'operazione prudenziale (dall'asse `operation`)

| operazione | `F` | `Fnorm` = F/3 | classi d'impatto raggiungibili |
|---|---|---|---|
| `delimitazione` | 1 | 0.333 | low / medium |
| `attenuatio` · `precisatio` · `riequilibrio` | 2 | 0.667 | medium / high |
| `declaratio` | 3 | 1.0 | high / critical |

*Soglie di classe: `impact-low` I<0.50 · `impact-medium` 0.50≤I<0.66 · `impact-high` 0.66≤I<0.82 · `impact-critical` I≥0.82.*

## `risk`- Rischio dottrinale

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `risk-dottrinale` | `#risk-dottrinale` | Rischio generale di equivocità su dottrine come "grazia", "libertà", "unione" e "contemplazione", soprattutto nei punti dove la lingua dell’autrice risulta ambigua o metaforicamente esasperata. Categoria contenitore: se usata direttamente in @ana, senza una delle foglie (quietismo, panteismo, impeccabilità, ambiguità), denota, per astensione semantica (guida, regola 3), un rischio dottrinale di sottotipo non specificato. |
| `risk-quietismo` | `#risk-quietismo` | Possibile lettura quietista dei concetti di “quiete”, “otio”, “non operare”, “abbandono totale”; rischio amplificato dal contesto storico e dalle accuse processuali. |
| `risk-panteismo` | `#risk-panteismo` | Rischio di interpretazione panteistica nelle espressioni sulla “trasformatione” e sul “divenir un altro Dio”; necessità di glosse per riaffermare la distinzione ontologica creatura/Creatore. |
| `risk-impeccabilita` | `#risk-impeccabilita` | Ambiguità relative alla “sicurtà” mistica e alla percezione dell’impossibilità di peccare nello stato di unione (impeccabilità); richiede continui interventi mitiganti. |
| `risk-ambiguita` | `#risk-ambiguita` | Punti in cui la formulazione è oscura, metaforica o oscillante, generando difficoltà interpretative non collocabili in categorie specifiche. |

## `mystic_state` - Stati mistici

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `mystic_state-purificazione` | `#mystic_state-purificazione` | Fase purgativa del cammino mistico: prove, tribolazioni, sofferenze che preparano l’anima alla contemplazione, spesso associate alla croce. |
| `mystic_state-illuminazione` | `#mystic_state-illuminazione` | Fase illuminativa: elevazione, dolcezza, chiarezza contemplativa che precede l’unione piena. |
| `mystic_state-quiete` | `#mystic_state-quiete` | Stato di sospensione delle potenze, spesso minacciato da interpretazioni quietistiche; descritto come pace interiore infusa da Dio. |
| `mystic_state-otium` | `#mystic_state-otium` | Ozio delle potenze inteso non come inerzia quietista, ma come sospensione operata da Dio affinché l’anima riceva passivamente la contemplazione infusa. |
| `mystic_state-unione` | `#mystic_state-unione` | Stato mistico di massimo avvicinamento a Dio, descritto con lessico alto e analogie complesse; luogo delle maggiori ambiguità teologiche. |

## `operation` - Operazioni prudenziali

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `operation-delimitazione` | `#operation-delimitazione` | Operazioni che circoscrivono semanticamente concetti rischiosi, evitando letture estreme e guidando l’interpretazione entro limiti ortodossi. |
| `operation-attenuatio` | `#operation-attenuatio` | Interventi che smorzano formulazioni troppo ardite mediante spiegazioni aggiunte, spesso negli spazi marginali del manoscritto. |
| `operation-precisatio` | `#operation-precisatio` | Chiarimenti puntuali volti a definire meglio concetti ambigui, tipici della riflessione autografa posteriore alla stesura iniziale. |
| `operation-declaratio` | `#operation-declaratio` | Dichiarazioni dirette di ortodossia, con cui l’autrice esplicita la propria adesione alla dottrina per evitare interpretazioni sospette. |
| `operation-riequilibrio` | `#operation-riequilibrio` | Interventi equilibranti che compensano un’affermazione rischiosa con una precisazione ortodossa prima o dopo l’enunciato mistico. |

## `exposition` - Livello d'esposizione

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `exposition-low` | `#exposition-low` | Esposizione prudente di temi dottrinali, con ricorso limitato a tecnicismi e metafore. |
| `exposition-medium` | `#exposition-medium` | Esposizione moderata di contenuti mistici, con appoggi occasionali a citazioni e spiegazioni aggiuntive. |
| `exposition-high` | `#exposition-high` | Esposizione intensa di dottrine mistiche complesse che richiedono glosse, precisazioni e cautele retoriche. |
| `exposition-critical` | `#exposition-critical` | Livello massimo di esposizione dottrinale, tipico delle sezioni sul matrimonio spirituale, la trasformazione e l’unione; punti fortemente a rischio di censura. |

## `phase` - Fase discorsiva

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `phase-introduction` | `#phase-introduction` | Segmenti introduttivi che stabiliscono tono, pubblico e obbedienza iniziale, preparando la progressione mistica. |
| `phase-mediana` | `#phase-mediana` | Sezioni centrali in cui si analizzano stati intermedi del cammino contemplativo, con esempi ed esperienze. |
| `phase-conclusive` | `#phase-conclusive` | Chiusure che ricapitolano i contenuti, riordinano la materia e predispongono alla transizione verso stati più elevati. |
| `phase-critical` | `#phase-critical` | Marcatore trasversale, non posizionale: segnala che il segmento è teologicamente delicato indipendentemente da dove si colloca nella sequenza. Va assegnato insieme a una delle tre fasi posizionali sopra (introduction/mediana/conclusive), non al loro posto, per permettere l’allineamento tra collocazione testuale, rischio (risk) ed esposizione (exposition) sulla stessa occorrenza. |

## `relation` - Relazioni intertestuali

| `xml:id` | in `@ana` | Descrizione |
|---|---|---|
| `relation-mistica` | `#relation-mistica` | Relazioni che descrivono la progressione fenomenologica tra stati mistici lungo il cammino contemplativo, comprensiva delle immagini esperienziali (luce, tenebra, sonno, quiete) con cui l’autrice le descrive. |
| `relation-mistica-infusa-purificazione` | `#relation-mistica-infusa-purificazione` | Relazione concettuale che descrive il passaggio dalle prove purgative alla contemplazione infusa. |
| `relation-mistica-attiva-meditazione` | `#relation-mistica-attiva-meditazione` | Relazione progressiva dalla meditazione attiva alla maturazione spirituale che prepara alla contemplazione. |
| `relation-mistica-passiva-quiete` | `#relation-mistica-passiva-quiete` | Relazione tra contemplazione passiva e quiete, descritta come sospensione delle potenze per opera di Dio. |
| `relation-mistica-unione-sposalitio` | `#relation-mistica-unione-sposalitio` | Sequenza che conduce dall’unione allo sposalizio spirituale e alla trasformazione, secondo i modelli mistici tradizionali. |
| `relation-intertesto` | `#relation-intertesto` | Relazioni con fonti esterne al testo, di diversa natura e provenienza. |
| `relation-intertesto-biblico` | `#relation-intertesto-biblico` | Richiami espliciti o impliciti alla Scrittura che sostengono la dottrina mistica. |
| `relation-intertesto-liturgico` | `#relation-intertesto-liturgico` | Riferimenti a testi, formule o registri liturgici che rinforzano il tono devoto e la legittimità dell’opera. |
| `relation-intertesto-teresiano` | `#relation-intertesto-teresiano` | Risonanze e riprese del linguaggio e dei temi di Teresa d’Avila e delle tradizioni carmelitane. |
| `relation-intertesto-molinista` | `#relation-intertesto-molinista` | Affinità o divergenze rispetto al linguaggio della Guida di Molinos, spesso tematizzate per prendere le distanze dal quietismo. |
