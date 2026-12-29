# Schema - file di validazione della tassonomia
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0  

Questa cartella contiene i file che governano la validazione formale del sistema tassonomico. Non contengono la tassonomia stessa (quella è in [`tassonomia-gh.xml`](../tassonomia-gh.xml)) — definiscono le regole a cui `tassonomia-gh.xml` deve conformarsi.

## I file

| File | Ruolo | Origine |
|---|---|---|
| `taxonomy-odd.odd` | **Fonte normativa** — definizione astratta del modello, in linguaggio ODD (TEI) | Scritto a mano |
| `taxonomy-rng.rng` | Schema RelaxNG — validazione strutturale | **Generato automaticamente** da `taxonomy-odd.odd` |
| `taxonomy-sch.sch` | Regole Schematron — validazione semantica (5 regole: presenza `catDesc`, non-vacuità, coerenza prefisso, unicità `xml:id`, coerenza ramo `func`) | **Generato automaticamente** da `taxonomy-odd.odd` |
| `taxonomy-odd.sha256` | Impronte SHA-256 dei tre file, controllate in CI | Aggiornato a ogni rigenerazione |

## ⚠️ Non modificare `.rng` e `.sch` a mano

Sono file generati. Qualsiasi modifica diretta viene persa al prossimo giro di rigenerazione. Per cambiare una regola di validazione, modifica **sempre** `taxonomy-odd.odd`, poi rigenera.

## Come rigenerare

Con Roma (integrato in oXygen XML Editor):
taxonomy-odd.odd → Roma → taxonomy-rng.rng + taxonomy-sch.sch

Dopo la rigenerazione si aggiornano le impronte in `taxonomy-odd.sha256`, con `sha256sum taxonomy-odd.odd taxonomy-rng.rng taxonomy-sch.sch`; i quattro file vanno committati insieme.

## Validazione automatica

Ogni push o pull request verso `main` che tocca `tei/taxonomy/**` attiva il workflow [`main.yml`](../../../.github/workflows/main.yml) (elenco completo dei file che lo avviano nel [README dei workflow](../../../.github/workflows/README.md)), che valida `tassonomia-gh.xml` contro questi due schemi e verifica che gli `xml:id` siano univoci (più un controllo sui file in `esempio/`). Se `taxonomy-rng.rng` o `taxonomy-sch.sch` mancano, la CI fallisce.

Il workflow [`validate-text.yml`](../../../.github/workflows/validate-text.yml) esegue la guardia di sincronia (`odd_rng_sync_guard.py`), che fallisce se l'ODD, la RNG o lo Schematron cambiano senza che le impronte siano aggiornate. La guardia non rigenera gli schemi: che siano davvero derivati dall'ODD attuale va verificato a ogni rigenerazione.

## Documentazione completa

Per la descrizione delle 10 tassonomie (8 assi interpretativi @ana + 2 bande impact-band-N/A), delle regole Schematron nel dettaglio e dei vincoli editoriali non ancora automatizzati, vedi [`Sistema Tassonomico.md`](../Sistema%20Tassonomico.md).
