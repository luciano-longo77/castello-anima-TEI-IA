# `logs/` - registro delle run della pipeline IA
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

**A che cosa serve.** Il progetto pone una domanda precisa: i dispositivi con cui l'autrice protegge le tesi più esposte — le citazioni di legittimazione, le glosse di attenuazione, le cancellature — sono davvero necessari alla tenuta del testo, o sono ornamento? Per rispondere, la Fase 2 fa un esperimento: rimuove o altera quei dispositivi, uno alla volta, e guarda se e quanto il testo si indebolisce. `logs/` è dove quell'esperimento diventa **dato**: qui si registra ogni prova e si misura il suo effetto, in forma tabellare e verificabile.

**Che cosa contiene.** Due tipi di file. Il primo è il diario delle prove, [`runs.tsv`](runs.tsv): ogni riga è una modifica eseguita, con l'operazione, il revisore, l'esito e i codici di controllo (`prompt_hash`, `output_hash`) che permettono di ritrovarla. Gli altri sono le misure dell'effetto, una per dimensione, perché la «necessità» di un dispositivo non si giudica su un solo piano: [`delta-I.tsv`](delta-I.tsv) dice quanto cambia l'indice d'impatto; [`D2-pilot.tsv`](D2-pilot.tsv) quanto si sfalda la rete di rimandi quando il segmento viene tolto; [`D1-D3.tsv`](D1-D3.tsv) quanto restano la chiarezza dell'argomentazione (D1) e la stabilità dottrinale (D3); [`T10-aggregato.tsv`](T10-aggregato.tsv) riunisce queste misure passo per passo; [`checklist-filologica.tsv`](checklist-filologica.tsv) tiene il controllo filologico a quattro assi. Le colonne di ogni file sono descritte più sotto.

## Schema della riga (TSV)
Campi obbligatori — coincidono con `teiHeader` → `xenoData` → `audit_trail/required_fields`:

| campo | significato |
| :--- | :--- |
| `locus_id` | `xml:id` del `<seg>` perturbato |
| `operation` | `-CIT` · `+TEXTsub` · `+CIT` |
| `seed` | seed della generazione: **deterministico** per le sottrattive (-CIT/+TEXTsub); **nominale** per il +CIT (il motore non espone un `seed`) |
| `model` | modello IA **+ versione** dell'operazione **generativa** (`+CIT`), che con prompt e `output_hash` ne garantisce la tracciabilità (l'esito non è riproducibile): `claude-opus-4-8`. `n/a`, per convenzione, per le operazioni **sottrattive** (-CIT/+TEXTsub): il modello le esegue con un'istruzione fissa (per +TEXTsub fissata dopo le esecuzioni registrate, vedi sotto) e l'esito è **deterministico** |
| `prompt_hash` | codice di 12 caratteri esadecimali del prompt istanziato sul locus; algoritmo non registrato, non ricalcolabile dai file (vedi sotto); `n/a` se l'operazione è stata eseguita senza prompt |
| `output_hash` | SHA-256 dell'esito, troncato ai primi 12 caratteri esadecimali |
| `reviewer` | chi ha validato (editore) |
| `esito` | `approvata` · `respinta` · `non-eseguibile` (`da-rivedere` = stato **transitorio** di lavorazione, non un esito finale) |
| `notes` | note filologiche/di validazione |

## Determinismo e replicabilità
Due famiglie, due regimi. Le operazioni **sottrattive** (-CIT/+TEXTsub) sono **deterministiche**:
l'esito si rigenera dalla lezione costituita e si verifica ricalcolando l'`output_hash` con `tools/verify_output_hash.py`
(fanno eccezione due codici storici, vedi sotto). Il **+CIT** è
l'unica operazione **generativa** e il motore adottato **non espone un parametro `seed`**: il `seed`
in `runs.tsv` è quindi **nominale** e l'esito **non è riproducibile**: ne garantiscono la **tracciabilità**
**modello+versione, prompt e `output_hash`**. `output_hash` certifica quale testo è stato
effettivamente validato ed eventualmente codificato come `<rdg resp="#AI_controllata">` in un `<app type="workflow-*">` nell'apparato
**esterno** [`../variants/castello-anima-variants.xml`](../variants/castello-anima-variants.xml)
(ancorato per `@loc` al `<seg>`), senza toccare il teiText di produzione.

**Come si calcola e si verifica `output_hash`.** È lo SHA-256 dell'esito, troncato ai primi 12 caratteri esadecimali. Per il +CIT l'esito è il contenuto del `<rdg>` così com'è scritto nell'apparato, markup interno compreso; per le operazioni sottrattive è il testo del segmento risultante, cioè il testo del `<seg>` in cui il testo del `<lem>` è sostituito da quello del `<rdg>`. `tools/verify_output_hash.py` ricalcola i codici dai file e li confronta con `runs.tsv`: 15 dei 16 codici correnti tornano; per `seg-b1-c6p5-obedienza-penitenza` la base non si ricostruisce dai file, e la garanzia resta la rigenerazione deterministica dell'operazione. Quando un locus è stato rieseguito ha più righe: vale l'ultima, le precedenti restano come storia. È il caso di `seg-b2-c8p9-luce-tenebre`, reintegrato il 30/12/2026 con le parole che mancavano nel teiText. L'impronta della prima esecuzione, `fde0a870dfba`, non è riproducibile dai file; la nuova esecuzione dello stesso giorno sul testo reintegrato, con impronta `f5009546450b`, la sostituisce come riferimento corrente. L'editore ha confermato l'approvazione e tutti i valori (D1, D3, ΔI). Le righe nuove stanno in fondo a `runs.tsv`, `D1-D3.tsv`, `delta-I.tsv`, `checklist-filologica.tsv` e `T10-aggregato.tsv`: chi calcola medie o disegna grafici sul pilota conti il locus una volta sola. `D2-pilot.tsv` non ha una riga nuova, perché si rigenera dal teiText e il risultato è identico. In `seg-b3-c39p6-precisazione-liberoarbitrio` è stata registrata lo stesso giorno, nel `<rdg>`, la cassatura di «in» dopo «distanza»: la lezione a testo non cambia e il codice torna su quella, senza i `<rdg>`. Dal 30/12/2026 la prova +TEXTsub su `seg-b2-c21p10-quattro-passioni` va letta come rimozione di una guardia tardiva autografa (`#ink_3-dark`): l'aggiunta in margine, che al momento della prova era attribuita a una mano esterna, è di Teresa per riscontro dell'editore sull'autografo, e la lettura è «Mi dichiaro», non «Mi dichiarò». Gli esiti e le misure registrati in questa cartella restano quelli, con la descrizione di allora, comprese le bande: la prova è stata eseguita quando il segmento era `precisatio` (I = 0.692, alta), mentre ora è `declaratio` (I = 0.882, critica), per la regola del 24/12 che assegna la dichiarazione quando dichiarazione e precisazione convivono. Il 31/12/2026 l'indice di `seg-b2-c21p10-quattro-passioni` è stato rimisurato sulla codifica attuale (I da 0.882 a 0.462, ΔI = −0.420): la riga nuova sta in fondo a `delta-I.tsv` e `T10-aggregato.tsv` e vale come riferimento corrente; la precedente resta come storia. In `D1-D3.tsv` è corretta la sola attribuzione della mano, a valori invariati. Il codice della prova torna, perché si calcola sul segmento senza l'aggiunta. I codici registrati non si riscrivono: sono storia delle esecuzioni. Per rilanciare la verifica dalla radice del repository (serve `lxml`; sola lettura, exit 1 se un codice non torna):

```bash
python3 tools/verify_output_hash.py    # default: variants/castello-anima-variants.xml, teiText, logs/runs.tsv
```

**Che cosa si può dire di `prompt_hash`.** È un codice di 12 caratteri esadecimali, diverso per ogni riga, che identifica il prompt istanziato sul locus. Fa eccezione la nuova esecuzione su `seg-b2-c8p9-luce-tenebre`, che è una rimozione fatta senza prompt e porta `n/a`. I prompt istanziati non sono conservati e l'algoritmo non è registrato né in `runs.tsv` né in uno script: il codice non si ricalcola dai file.

**Versioni delle istruzioni al modello.** I modelli di prompt di -CIT, +TEXTsub e +CIT sono pubblicati nel [protocollo](../docs/protocollo-IA-codifica.md) (Task F) e versionati con git insieme al documento; quello di +TEXTsub è stato fissato il 31/12/2026, dopo le esecuzioni registrate. `runs.tsv` non registra quale versione del protocollo era in uso in ciascuna esecuzione: la traccia verificabile delle istruzioni è la storia git del protocollo.

## Le misure del pilota (file derivati)
Oltre a `runs.tsv`, la cartella raccoglie le **misure** calcolate sui loci del **pilota**
(l'elenco dei loci è in [`../tools/pilot-loci.tsv`](../tools/pilot-loci.tsv), con la nota di metodo in
[`../tools/pilot-loci.md`](../tools/pilot-loci.md)). Ogni riga è chiavata per `locus_id` (se un locus è stato rieseguito, vale l'ultima riga); le misure di
giudizio sono validate dall'editore (`rater=#editor`) e coerenti tra i file.

| file | cosa misura | schema (colonne) |
| :--- | :--- | :--- |
| [`delta-I.tsv`](delta-I.tsv) | **indice d'impatto** sperimentale: I del costituito (`lem`) e della variante sperimentale (`rdg`), con ΔI | `locus_id · operation · esito · N_lem · A_lem · F_lem · I_lem · N_rdg · A_rdg · F_rdg · I_rdg · dI · rater · note` |
| [`D1-D3.tsv`](D1-D3.tsv) | misure interpretative **D1** (chiarezza argomentativa) e **D3** (stabilità dottrinale), costituito → variante sperimentale | `locus_id · operation · esito · D1_lem · D1_rdg · dD1 · D3_lem · D3_rdg · dD3 · rater · note` |
| [`D2-pilot.tsv`](D2-pilot.tsv) | **coesione strutturale** (D2): effetto della rimozione del `<seg>` sulle catene semantiche — misura **deterministica** (nessun giudizio), **rigenerabile** | `locus_id · operation · chains_touched · chains_broken · chains_shortened · degree · neighbors_isolated · delta_connectivity` |
| [`T10-aggregato.tsv`](T10-aggregato.tsv) | **join** finale per locus: ΔI · D2 (broken/shortened/conn) · ΔD1 · ΔD3 — fonte unica per grafici e §4 | `locus_id · operation · esito · I_lem · I_rdg · dI · D2_broken · D2_shortened · D2_conn · dD1 · dD3` |
| [`checklist-filologica.tsv`](checklist-filologica.tsv) | **controllo filologico 4-assi** per variante (A1 stile · A2 dottrina · A3 antianacronismo · A4 integrità TEI) → esito: esplicita il vaglio editoriale del §3.4.2 (valori `OK` / `n/a` / `FALLITA`); copre **tutti i 15 loci del pilota** (tentativi respinti/non-eseguibili inclusi) **più `c4p6` (fuori pilota)** → 16 loci, contro i 15 dei file-misura del pilota, e **17 righe** con la riesecuzione di `c8p9` | `locus_id · operation · A1_stile · A2_dottrina · A3_antianacronismo · A4_integrita_tei · esito · note` |

**Convenzioni.** Gli ancoraggi del modello: N {critica .90 / alta .75 / media .55 / bassa .30}; A {alta .85 / media .675 / bassa .40};
F {delimitazione 1 / attenuatio·precisatio·riequilibrio 2 / declaratio 3}; D1 {alta .90 / media .65 / bassa .40 / nulla .15}; D3 {alta .90 / media .65 / bassa .40 / critica .15};
`I = (4·Fnorm + 2·N + A)/7`. Le celle **vuote** indicano misure **n/a**: il lato `lem` (testo costituito) è sempre misurato; il lato `rdg` (variante sperimentale) e il relativo Δ restano vuoti quando l'esito è `respinta`/`non-eseguibile`, salvo dove la reiezione stessa produce un esito misurabile, annotato nella riga (per es. una rimozione che azzera la chiarezza: `D1_rdg=nulla`).

**Rigenerare D2** (deterministico, dal teiText + elenco loci del pilota):

```bash
python3 tools/delta_cohesion.py tei/text/castello-anima-teiText.xml --pilot tools/pilot-loci.tsv --tsv > logs/D2-pilot.tsv
```
