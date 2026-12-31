# Architettura del repository
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

---

Questa pagina descrive come sono collegate le cartelle del repository: da quali file se ne ricavano altri, che cosa controlla la CI e che percorso segue la sperimentazione con l'IA. Le cartelle sono descritte una per una nel [README](../README.md#struttura-del-repository). I diagrammi non riportano conteggi, che sono dichiarati nei documenti indicati in ciascuna sezione.

## Indice

- [1. La mappa](#1-la-mappa)
- [2. Le quattro parti](#2-le-quattro-parti)
- [3. Fonti e controlli](#3-fonti-e-controlli)
- [4. I derivati](#4-i-derivati)
- [5. La sperimentazione con l'IA](#5-la-sperimentazione-con-lia)

---

## 1. La mappa

Le frecce piene vanno dal file di partenza a quello che se ne ricava. La freccia tratteggiata indica che i derivati li generano gli script di `tools/`.

```mermaid
flowchart LR
  subgraph F["Fonti"]
    T["tei/text<br/>testo codificato"]
    H["tei/header<br/>intestazione"]
    X["tei/taxonomy<br/>tassonomia"]
  end
  subgraph C["Controlli"]
    S["schema/<br/>RelaxNG e Schematron"]
    G[".github/workflows<br/>guardie della CI"]
  end
  subgraph D["Derivati, generati dagli script"]
    DD["docs/data-dictionary.md"]
    IE["docs/interventi-editoriali.md"]
    V["vocab/castello-anima-vocab.ttl<br/>vocabolario SKOS"]
  end
  subgraph E["Parte sperimentale"]
    VA["variants/<br/>varianti IA"]
    L["logs/<br/>run e misure"]
  end
  TO["tools/<br/>generatori e strumenti"]
  DOC["docs/<br/>documentazione e figure"]
  F --> C
  X --> DD
  T --> IE
  X --> V
  T --> VA
  VA --> L
  TO -.-> D
  T --> DOC
```

## 2. Le quattro parti

Le **fonti** sono i file TEI da cui dipende il resto, e si modificano a mano. Schemi, guardie, script, varianti, registri e guide sono anch'essi scritti a mano; soltanto i **derivati** (§4) sono prodotti dagli script e non si modificano direttamente.

```mermaid
flowchart LR
  F["<b>Fonti</b><br/>si editano a mano<br/>tei/text · tei/header · tei/taxonomy"]
  C["<b>Controlli</b><br/>sui push e sulle pull request verso main<br/>che toccano i file di competenza<br/>.github/workflows · schema/"]
  D["<b>Derivati</b><br/>generati dagli script<br/>docs/data-dictionary.md<br/>docs/interventi-editoriali.md<br/>vocab/castello-anima-vocab.ttl"]
  S["<b>Sperimentazione IA</b><br/>varianti e misure<br/>variants/ · logs/"]
  F --> C
  F --> D
  F --> S
```

## 3. Fonti e controlli

L'intestazione entra nel testo con `xi:include`; la guardia **E1** verifica che la `classDecl` dell'intestazione coincida con la tassonomia. Il testo è validato da *Validate Text*, la tassonomia da *Validate Taxonomy*. L'elenco delle guardie e il loro numero sono nel [README](../README.md#githubworkflows); la marcatura è descritta nella [guida alla codifica](teiText-guida-codifica.md).

```mermaid
flowchart LR
  X["<b>Tassonomia</b><br/>tei/taxonomy/tassonomia-gh.xml"]
  H["<b>Intestazione</b><br/>tei/header/castello-anima-teiHeader.xml"]
  T["<b>Testo</b><br/>tei/text/castello-anima-teiText.xml<br/>seg con @ana · apparato · strati standOff"]
  VX["<b>Validate Taxonomy</b><br/>RelaxNG · Schematron · guardia E1"]
  VT["<b>Validate Text</b><br/>RelaxNG TEI All e ODD<br/>Schematron · guardie Python"]
  H -- "xi:include" --> T
  X -. "E1: classDecl uguale" .-> H
  X --> VX
  T --> VT
```

## 4. I derivati

Dalla tassonomia si generano il [dizionario delle categorie](data-dictionary.md) e il [vocabolario SKOS](../vocab/), pubblicato con indirizzi stabili su w3id.org (la configurazione è descritta in [`w3id/`](../w3id/)); dal testo si genera il [rendiconto degli interventi editoriali](interventi-editoriali.md). I derivati non si modificano a mano: li producono gli script di `tools/` (`gen_data_dictionary.py`, `gen_skos.py`, `estrattore_interventi.py`), e i workflow *Genera data-dictionary*, *Genera interventi-editoriali* e *Vocab SKOS* li rigenerano o ne verificano l'allineamento.

```mermaid
flowchart TB
  X["<b>Tassonomia</b>"]
  T["<b>Testo</b>"]
  DD["docs/data-dictionary.md<br/>le categorie degli assi"]
  VO["vocab/castello-anima-vocab.ttl<br/>vocabolario SKOS"]
  W["w3id.org<br/>indirizzi stabili"]
  IE["docs/interventi-editoriali.md<br/>ogni intervento marcato"]
  X --> DD
  X --> VO
  VO -. "pubblicato su" .-> W
  T --> IE
```

## 5. La sperimentazione con l'IA

Sui loci del campione si applicano le operazioni `-CIT`, `+TEXTsub` e `+CIT`. Gli esiti restano nell'apparato esterno delle [varianti](../variants/) e non entrano nel testo; ogni esecuzione è registrata in [`logs/runs.tsv`](../logs/README.md) e misurata con l'indice d'impatto (ΔI) e le rubriche D1-D3 e D2. Le operazioni sono descritte nel [protocollo della codifica assistita](protocollo-IA-codifica.md), le misure nelle [rubriche](rubriche-D1-D3.md). *Validate Variants* verifica che varianti, testo e registro concordino.

```mermaid
flowchart LR
  T["<b>Testo</b><br/>loci del campione"]
  V["<b>Varianti</b><br/>variants/<br/>-CIT · +TEXTsub · +CIT"]
  R["<b>Registro delle run</b><br/>logs/runs.tsv<br/>modello · seed · hash"]
  M["<b>Misure</b><br/>logs/<br/>ΔI · D1-D3 · D2"]
  T --> V
  V --> R
  V --> M
```
