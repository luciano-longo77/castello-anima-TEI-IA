# Interventi editoriali: rendiconto verificabile
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*
[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

---

**Fonte**
*Generato da `tei/text/castello-anima-teiText.xml`. Fotografa ogni intervento editoriale **marcato**: l'apparato sostanziale/genetico (`add`/`del`/`subst`, dentro `app`), le ritracciature (`retrace`) e le integrazioni editoriali (`gap`/`unclear`/`supplied`). La **normalizzazione grafica** è silenziosa e dichiarata una volta per tutte (`docs/criteri-trascrizione.md` + `editorialDecl`): nel testo di lettura non compaiono elementi diplomatici (`choice`). L'attribuzione delle integrazioni è per-istanza (`supplied`: `@resp` + `@cert`).*

---

## 1. Apparato genetico e integrazioni

| elemento | n | con `@hand` | con `@cert` |
|---|---:|---:|---:|
| `add` | 71 | 71 | 10 |
| `del` | 98 | 98 | 0 |
| `subst` | 16 | 0 | 0 |
| `retrace` | 51 | 51 | 33 |
| `gap` | 67 | 0 | 0 |
| `unclear` | 6 | 0 | 0 |
| `supplied` | 207 | 0 | 207 |

### 1.1 Dettaglio dei valori

| attributo | valori (conteggio) |
|---|---|
| `del/@type` | `correction` (20) · `deletion` (64) |
| `del/@rend` | `strikethrough` (78) |
| `del/@place` | `inline` (76) |
| `add/@type` | `addition` (8) · `substitution` (18) |
| `add/@place` | `bottom` (1) · `infralinear` (2) · `inline` (17) · `margin` (3) · `margin-bottom` (1) · `margin-left` (9) · `margin-right` (9) · `supralinear` (21) |
| `gap/@reason` | `cancelled` (1) · `hole` (24) · `illegible` (42) |
| `gap/@unit` | `char` (59) · `chars` (2) · `word` (6) |
| `supplied/@reason` | `damage` (13) · `editorial` (5) · `heading-omitted` (1) · `hole` (168) · `illegible` (3) · `omitted` (7) · `stain` (10) |
| `retrace/@hand` | `#ink_1` (51) |
| `retrace/@cert` | `medium` (33) |

## 2. Controlli di coerenza

**Nessun rilievo.** Coerente con la policy dichiarata: nessun `choice` (normalizzazione silenziosa), ogni `supplied` con `@resp`+`@cert`, ogni `subst` = `add`+`del`.

## 3. Appendice · dettaglio per-istanza

*Una riga per intervento, in ordine di documento; `carta` = ultimo `pb` precedente, `seg` = segmento contenitore. Ordine deterministico: i diff mostrano esattamente cosa cambia.*

| # | elemento | carta | seg | tipo/valore | mano | cert | testo |
|---:|---|---|---|---|---|---|---|
| 1 | `add` | 1r | seg-b1-c1p1-miseria-creato | substitution | #ink_1 |  | quante |
| 2 | `add` | 9r | seg-b1-c4p47-san-paolo-vocatione | addition | #ink_1 |  | Domine, quid vis me facere? |
| 3 | `add` | 11v | seg-b1-c5p23-conformita-volere | addition | #ink_1 |  | da esser |
| 4 | `add` | 12v | seg-b1-c5p37-humilta-demonio | addition | #ink_1 |  | certa |
| 5 | `add` | 12v | seg-b1-c5p38-humilta-vera-quiete | addition | #ink_1 |  | è vera |
| 6 | `add` | 13v | seg-b1-c5p59-schiava-esempio | addition | #ink_1 |  | sono |
| 7 | `add` | 14r | seg-b1-c6p5-obedienza-penitenza | addition | #ink_1 |  | obedienza |
| 8 | `add` | 21v | seg-b1-c11p28-amor-proprio-cella | addition | #ink_1 |  | più piccole |
| 9 | `add` | 23r | seg-b1-c11p58-carita-cura | addition | #ink_1 |  |  |
| 10 | `add` | 85v | seg-b2-c7p33-certezza-salvatione | supralinear | #ink_1 |  | intervallo di |
| 11 | `add` | 146r | seg-b2-c21p10-quattro-passioni | margin | #ink_4-external |  | Mi dichiarò però che resta nell'anima pa |
| 12 | `add` | 158r | seg-b3-pro-p1-incapacitas | substitution | #ink_1 |  | i |
| 13 | `add` | 158v | seg-b3-c1p4-pace2 | substitution | #ink_1 |  | e |
| 14 | `add` | 158v | seg-b3-c1p7-viaggio | substitution | #ink_1 |  | e |
| 15 | `add` | 159v | seg-b3-c2p1-obbedienza-incipit | substitution | #ink_1 |  | a |
| 16 | `add` | 159v | seg-b3-c2p3-comparatione-teresa | supralinear | #ink_3-dark | medium | adacquar |
| 17 | `add` | 160v | seg-b3-c2p10-linguaggio-oscuro | substitution | #ink_1 |  | i |
| 18 | `add` | 161v | seg-b3-c2p16-silentio-non-parla | substitution | #ink_1 |  | i |
| 19 | `add` | 161v | seg-b3-c2p19-demonio-escluso | substitution | #ink_1 |  | i |
| 20 | `add` | 162r | seg-b3-c3p1-ripugnanza | substitution | #ink_1 |  | i |
| 21 | `add` | 162v | seg-b3-c3p1-ripugnanza | substitution | #ink_1 |  | i |
| 22 | `add` | 162v | seg-b3-c3p1-esortazione | substitution | #ink_1 |  | o |
| 23 | `add` | 162v | seg-b3-c3p3-raccoglimento | supralinear | #ink_1 |  |  |
| 24 | `add` | 163v | seg-b3-c3p7-declaratio-verita | substitution | #ink_1 |  | a |
| 25 | `add` | 163v | seg-b3-c3p7-declaratio-verita | substitution | #ink_1 |  | i |
| 26 | `add` | 164v | seg-b3-c3p14-mirabilia | margin-left | #ink_3-dark | medium | dico ciò non perché non s'ha detto la |
| 27 | `add` | 165r | seg-b3-c4p5-precisatio-sospensione | substitution | #ink_1 |  | i |
| 28 | `add` | 167r | seg-b3-c5p7-amore-prossimo | substitution | #ink_1 |  | e |
| 29 | `add` | 167r | seg-b3-c5p8-non-desiderar-croce | supralinear | #ink_1 |  | ar |
| 30 | `add` | 167r | seg-b3-c5p9-non-desiderar-morte | margin-left | #ink_1 | medium | Ciò s'intende per non |
| 31 | `add` | 167r | seg-b3-c5p10-palla-cera | inline | #ink_3-dark | medium | Ciò non s'intende a cose di male, ma che |
| 32 | `add` | 168r | seg-b3-c6p2-trasformazione-fomite | margin-right | #ink_3-dark |  | More alli mali habiti dell' |
| 33 | `add` | 168r | seg-b3-c6p4-fomite-peccato | margin-right | #ink_3-dark |  | ciò perché l' |
| 34 | `add` | 168r | seg-b3-c6p4-fomite-peccato | margin-bottom | #ink_3-dark |  | in questi tempi viene tanto supeditato d |
| 35 | `add` | 169r | seg-b3-c6p8-innocenza-guardia | margin-right | #ink_3-dark |  | però sappiasi che siemo in via, tememo,  |
| 36 | `add` | 169r | seg-b3-c6p8-innocenza-guardia | supralinear | #ink_1 |  | mo |
| 37 | `add` | 170r | seg-b3-c6p15-adamo-guardia | margin-left | #ink_3-dark |  | quasi |
| 38 | `add` | 170r | seg-b3-c6p15-adamo-guardia | margin-left | #ink_3-dark |  | pe |
| 39 | `add` | 171r | seg-b3-c6p22-fiamma-estasi | supralinear | #ink_1 |  | alle volte |
| 40 | `add` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | margin-left | #ink_2 | medium | questo s'intende per qua |
| 41 | `add` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | supralinear | #ink_1 |  | n |
| 42 | `add` | 174r | seg-b3-c7p12-dichiarazione-ortodossia-consomato | margin-right | #ink_3-dark |  | quasi |
| 43 | `add` | 174v | seg-b3-c7p17-glossa-fortezza-timore | margin-left | #ink_2 | medium | cioè per la |
| 44 | `add` | 174v | seg-b3-c7p17-glossa-desiderio-temporaneo | margin-left | #ink_2 | medium | cioè per qualche tempo dura il |
| 45 | `add` | 176r | seg-b3-c8p4-riequilibrio-vita | inline | #ink_3-dark | medium | sì bene lo |
| 46 | `add` | 176v | seg-b3-c8p10-quattroparti | substitution | #ink_1 |  | i |
| 47 | `add` | 178r | seg-b3-c8p22-replica-hore | supralinear | #ink_1 |  | cioè |
| 48 | `add` | 179r | seg-b3-c8p27-continua-oratione | margin-right | #ink_3-dark | medium | sì bene i sensi non donano in desordene, |
| 49 | `add` | 182v | seg-b3-c10p6-precisazione-volonta | margin | #ink_3-dark |  | cioè non ha sensi, e passioni tanto vive |
| 50 | `add` | 193r | seg-b3-c12p2-atteggiare-acquisita | substitution | #ink_1 |  | e |
| 51 | `add` | 193r | seg-b3-c12p2-atteggiare-acquisita | substitution | #ink_1 |  | o |
| 52 | `add` | 197v | seg-b3-c16p6-carne-con-carne | supralinear | #ink_3-dark |  | solo |
| 53 | `add` | 197v | seg-b3-c16p6-carne-con-carne | supralinear | #ink_3-dark |  | ancora |
| 54 | `add` | 197v | seg-b3-c16p6-carne-con-carne | margin-right | #ink_1 |  | E viene l'anima a non credere più quanto |
| 55 | `add` | 200v | seg-b3-c16p25-allegoria-re | supralinear | #ink_3-dark |  | stanza |
| 56 | `add` | 210r | seg-b3-c19p24-rimando-metatestuale | margin-left | #ink_1 |  | Doppo d'haver fornito questo capitolo, e |
| 57 | `add` | 219v | seg-b3-c24p6-prudenza-penitenza | supralinear | #ink_1 |  | giorni |
| 58 | `add` | 221r | seg-b3-c24p16-glossa-humanita | margin-right | #ink_3-dark |  | cioè non che la |
| 59 | `add` | 247r | seg-b3-c34p6-mutatione-oscuro | supralinear | #ink_1 |  | habituale |
| 60 | `add` | 247r | seg-b3-c34p7-effetti-taciuti | supralinear | #ink_1 |  | la gratia di |
| 61 | `add` | 258r | seg-b3-c38p13-persecutione-terzapersona | supralinear | #ink_1 |  | queste |
| 62 | `add` | 258r | seg-b3-c38p13-persecutione-terzapersona | margin-right | #ink_3-dark | medium | ; e questo del palar tanto mi pareva pes |
| 63 | `add` | 258v | seg-b3-c38p19-dichiaro-permettendo | bottom | #ink_1 |  | Qui mi dichiaro che |
| 64 | `add` | 259r | - | inline | #ink_3-dark |  | per quanto può stare in via |
| 65 | `add` | 259v | seg-b3-c39p5-precisazione-matrimonio | inline | #ink_3-dark |  | cioè fuor della sua capacetà, ma |
| 66 | `add` | 259v | seg-b3-c39p5-precisazione-matrimonio | infralinear | #ink_1 |  | di essa |
| 67 | `add` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | inline | #ink_3-dark |  | cioè questa libertà perduta non intento  |
| 68 | `add` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | infralinear | #ink_1 |  | o altre cose simili |
| 69 | `add` | 261v | seg-b3-c39p16-declaratio-antipanteismo | inline | #ink_3-dark |  | Io mi dichiaro che in tutte queste sorti |
| 70 | `add` | 262r | seg-b3-c39p21-corredenzione | inline | #ink_3-dark |  | Ciò s'intende unir li soi meriti con que |
| 71 | `add` | 262v | seg-b3-c40p3-sonno-corpo | margin-right | #ink_1 |  | S'intende però che il spirituali |
| 72 | `del` | 1r | seg-b1-c1p1-miseria-creato | correction | #ink_1 |  | queste |
| 73 | `del` | 3v | seg-b1-c2p14-claustrati-secolari | strikethrough | #ink_1 |  |  |
| 74 | `del` | 6r | seg-b1-c4p4-adoperarsi-notte | strikethrough | #ink_1 |  |  |
| 75 | `del` | 10v | seg-b1-c5p11-fondamento-castello | strikethrough | #ink_1 |  |  |
| 76 | `del` | 11r | seg-b1-c5p16-non-dar-parere | strikethrough | #ink_1 |  |  |
| 77 | `del` | 12r | seg-b1-c5p31-parola-ingioriosa | strikethrough | #ink_1 |  |  |
| 78 | `del` | 12r | seg-b1-c5p31-parola-ingioriosa | strikethrough | #ink_1 |  |  |
| 79 | `del` | 12r | seg-b1-c5p33-finta-humilta | strikethrough | #ink_1 |  |  |
| 80 | `del` | 12v | seg-b1-c5p36-falsita-mondo | strikethrough | #ink_1 |  | Divini |
| 81 | `del` | 12v | seg-b1-c5p38-humilta-vera-quiete | strikethrough | #ink_1 |  |  |
| 82 | `del` | 12v | seg-b1-c5p41-rimedi-padre | strikethrough | #ink_1 |  |  |
| 83 | `del` | 13v | seg-b1-c5p61-comperatione-fine | strikethrough | #ink_1 |  | s |
| 84 | `del` | 14r | seg-b1-c6p4-desiderio-sudita | strikethrough | #ink_1 |  |  |
| 85 | `del` | 14r | seg-b1-c6p5-obedienza-penitenza | strikethrough | #ink_1 |  | penitenza |
| 86 | `del` | 14v | seg-b1-c6p11-vera-obedienza | strikethrough | #ink_1 |  | d'animo |
| 87 | `del` | 158r | seg-b3-pro-p1-invocatio | correction | #ink_1 |  | to |
| 88 | `del` | 158r | seg-b3-pro-p1-incapacitas | correction | #ink_1 |  | e |
| 89 | `del` | 158v | seg-b3-c1p4-pace2 | correction | #ink_1 |  | a |
| 90 | `del` | 158v | seg-b3-c1p7-viaggio | correction | #ink_1 |  | è |
| 91 | `del` | 159r | seg-b3-c1p10-unione-velata | correction | #ink_1 |  | sc |
| 92 | `del` | 159v | seg-b3-c2p1-obbedienza-incipit | correction | #ink_1 |  | e |
| 93 | `del` | 159v | seg-b3-c2p3-comparatione-teresa | deletion | #ink_1 |  | o |
| 94 | `del` | 159v | seg-b3-c2p3-comparatione-teresa | deletion | #ink_1 |  |  |
| 95 | `del` | 160r | seg-b3-c2p4-giardino-quiete | deletion | #ink_1 |  | o |
| 96 | `del` | 160r | seg-b3-c2p6-differenza-raccoglimento | deletion | #ink_1 |  |  |
| 97 | `del` | 160v | seg-b3-c2p10-linguaggio-oscuro | correction | #ink_1 |  | e |
| 98 | `del` | 161r | seg-b3-c2p13-castellano-secreto | deletion | #ink_1 |  |  |
| 99 | `del` | 161r | seg-b3-c2p15-comunicazione-diretta | deletion | #ink_1 |  |  |
| 100 | `del` | 161v | seg-b3-c2p15-comunicazione-diretta | deletion | #ink_1 |  | diff |
| 101 | `del` | 161v | seg-b3-c2p16-silentio-non-parla | correction | #ink_1 |  | e |
| 102 | `del` | 161v | seg-b3-c2p19-demonio-escluso | correction | #ink_1 |  | e |
| 103 | `del` | 162r | seg-b3-c3p1-ripugnanza | correction | #ink_1 |  | e |
| 104 | `del` | 162v | seg-b3-c3p1-ripugnanza | correction | #ink_1 |  | e |
| 105 | `del` | 162v | seg-b3-c3p1-esortazione | correction | #ink_1 |  | a |
| 106 | `del` | 162v | seg-b3-c3p2-definizione-oblio | deletion | #ink_1 |  | , |
| 107 | `del` | 162v | seg-b3-c3p3-raccoglimento | deletion | #ink_1 |  | sonno |
| 108 | `del` | 163r | seg-b3-c3p4-opera-divina | deletion | #ink_1 |  | di |
| 109 | `del` | 163r | seg-b3-c3p5-propriastima | deletion | #ink_1 |  | s. |
| 110 | `del` | 163v | seg-b3-c3p7-declaratio-verita | correction | #ink_1 |  | e |
| 111 | `del` | 163v | seg-b3-c3p7-declaratio-verita | correction | #ink_1 |  | e |
| 112 | `del` | 163v | seg-b3-c3p7-statuette | deletion | #ink_1 |  | di silen |
| 113 | `del` | 164r | seg-b3-c3p12-linguaggio | deletion | #ink_1 |  |  |
| 114 | `del` | 165r | seg-b3-c4p3-ineffabilita-labirinto | deletion | #ink_1 |  | pa |
| 115 | `del` | 165r | seg-b3-c4p5-precisatio-sospensione | correction | #ink_1 |  | e |
| 116 | `del` | 167r | seg-b3-c5p7-amore-prossimo | correction | #ink_1 |  | a |
| 117 | `del` | 167v | seg-b3-c5p12-affetti-persi | deletion | #ink_1 |  | che |
| 118 | `del` | 167v | seg-b3-c5p16-tocchi-sostanza | deletion | #ink_1 |  | vecchi |
| 119 | `del` | 168r | seg-b3-c6p4-fomite-peccato | deletion | #ink_1 |  |  |
| 120 | `del` | 169r | seg-b3-c6p8-innocenza-guardia | deletion | #ink_1 |  | npe |
| 121 | `del` | 169r | seg-b3-c6p8b-mondo-beati | deletion | #ink_1 |  |  |
| 122 | `del` | 169r | seg-b3-c6p9-discernimento-guardia | deletion | #ink_1 |  |  |
| 123 | `del` | 169r | seg-b3-c6p9-discernimento-guardia | deletion | #ink_1 |  |  |
| 124 | `del` | 169r | seg-b3-c6p10-impassibilita-guardia | deletion | #ink_1 |  | dire |
| 125 | `del` | 170v | seg-b3-c6p17-fede-prattica-guardia | deletion | #ink_1 |  |  |
| 126 | `del` | 170v | seg-b3-c6p21-braggia-similitudine | deletion | #ink_1 |  |  |
| 127 | `del` | 171v | seg-b3-c6p26-esposti-guardia | deletion | #ink_1 |  |  |
| 128 | `del` | 172v | seg-b3-c6p33-puo-cadere-guardia | deletion | #ink_1 |  | Dio |
| 129 | `del` | 172v | seg-b3-c6p33-puo-cadere-guardia | deletion | #ink_1 |  |  |
| 130 | `del` | 173v | seg-b3-c7p9-precisazione-operare-participatione | deletion | #ink_1 |  | ed |
| 131 | `del` | 174r | seg-b3-c7p14-precisazione-impossibilita-peccato | deletion | #ink_1 |  |  |
| 132 | `del` | 174v | seg-b3-c7p21-similitudine-cera-sole | deletion | #ink_1 |  | per |
| 133 | `del` | 175r | seg-b3-c7p22-fiamma-fuoco | deletion | #ink_1 |  | ap |
| 134 | `del` | 175r | seg-b3-c7p24-conclusione-precisazione-nature | deletion | #ink_1 |  | pop |
| 135 | `del` | 175v | - | deletion | #ink_1 |  | se |
| 136 | `del` | 176v | seg-b3-c8p8-distrattioni | deletion | #ink_1 |  | co |
| 137 | `del` | 176v | seg-b3-c8p10-quattroparti | correction | #ink_1 |  | e |
| 138 | `del` | 177v | seg-b3-c8p18-bocca-sostanza | deletion | #ink_1 |  | d |
| 139 | `del` | 177v | seg-b3-c8p19-contatto-gloria | deletion | #ink_1 |  | intende |
| 140 | `del` | 178r | seg-b3-c8p21-esorto-hore | deletion | #ink_1 |  | t |
| 141 | `del` | 178r | seg-b3-c8p21-sicurta-cadute | deletion | #ink_1 |  | , |
| 142 | `del` | 179r | seg-b3-c8p25-estremi-sole | deletion | #ink_1 |  |  |
| 143 | `del` | 179r | seg-b3-c8p25-propria-stima | deletion | #ink_1 |  | che |
| 144 | `del` | 182v | seg-b3-c10p7-precisazione-perseveranza | deletion | #ink_1 |  |  |
| 145 | `del` | 182v | seg-b3-c10p7-precisazione-perseveranza | deletion | #ink_1 |  |  |
| 146 | `del` | 183r | seg-b3-c10p8-riequilibrio-fatica | deletion | #ink_1 |  |  |
| 147 | `del` | 193r | seg-b3-c12p2-atteggiare-acquisita | correction | #ink_1 |  | a |
| 148 | `del` | 193r | seg-b3-c12p2-atteggiare-acquisita | correction | #ink_1 |  | e |
| 149 | `del` | 193r | seg-b3-c12p3-ricevere-consenso | deletion | #ink_1 |  | con |
| 150 | `del` | 193r | seg-b3-c12p4-addormentarsi-amato | deletion | #ink_1 |  |  |
| 151 | `del` | 193v | seg-b3-c12p5-atti-continui | deletion | #ink_1 |  | per |
| 152 | `del` | 193v | seg-b3-c12p7-otio-possesso | deletion | #ink_1 |  | f |
| 153 | `del` | 193v | seg-b3-c12p7-otio-possesso | deletion | #ink_1 |  | sopr. |
| 154 | `del` | 195v | seg-b3-c14p5-sapienza-agonia | deletion | #ink_1 |  | s'an |
| 155 | `del` | 195v | seg-b3-c14p6-ombra-certezza | deletion | #ink_1 |  |  |
| 156 | `del` | 201r | seg-b3-c16p28-niente-trasformatione | deletion | #ink_1 |  |  |
| 157 | `del` | 202r | seg-b3-c16p37-certezza-niente | deletion | #ink_1 |  |  |
| 158 | `del` | 207v | seg-b3-c19p4-definizione-amicitia | deletion | #ink_1 |  | super |
| 159 | `del` | 208v | seg-b3-c19p11-riepilogo-gradi | deletion | #ink_1 |  | super |
| 160 | `del` | 221r | seg-b3-c24p16-glossa-humanita | deletion | #ink_3-dark |  | G |
| 161 | `del` | 246r | seg-b3-c34p1-distinzione-crocifisso | deletion | #ink_1 |  | di Dio |
| 162 | `del` | 246r | seg-b3-c34p1-distinzione-crocifisso | deletion | #ink_1 |  | detta |
| 163 | `del` | 248v | seg-b3-c34p17-olimpo-altezza | deletion | #ink_1 |  | t |
| 164 | `del` | 257v | seg-b3-c38p9-brama-padre-preghiera | deletion | #ink_1 |  |  |
| 165 | `del` | 258r | seg-b3-c38p13-persecutione-terzapersona | deletion | #ink_1 |  | tanti |
| 166 | `del` | 258v | seg-b3-c38p18-fede-oscurata | deletion | #ink_1 |  |  |
| 167 | `del` | 258v | seg-b3-c38p19-perdita-fede | deletion | #ink_1 |  |  |
| 168 | `del` | 262r | seg-b3-c39p20-salamandra | deletion | #ink_1 |  | Dio |
| 169 | `del` | 262r | - | deletion | #ink_1 |  | trigesimo |
| 170 | `subst` | 1r | seg-b1-c1p1-miseria-creato |  |  |  |  |
| 171 | `subst` | 14r | seg-b1-c6p5-obedienza-penitenza |  |  |  |  |
| 172 | `subst` | 159v | seg-b3-c2p1-obbedienza-incipit |  |  |  |  |
| 173 | `subst` | 160v | seg-b3-c2p10-linguaggio-oscuro |  |  |  |  |
| 174 | `subst` | 161v | seg-b3-c2p16-silentio-non-parla |  |  |  |  |
| 175 | `subst` | 161v | seg-b3-c2p19-demonio-escluso |  |  |  |  |
| 176 | `subst` | 162r | seg-b3-c3p1-ripugnanza |  |  |  |  |
| 177 | `subst` | 162v | seg-b3-c3p1-ripugnanza |  |  |  |  |
| 178 | `subst` | 162v | seg-b3-c3p1-esortazione |  |  |  |  |
| 179 | `subst` | 163v | seg-b3-c3p7-declaratio-verita |  |  |  |  |
| 180 | `subst` | 163v | seg-b3-c3p7-declaratio-verita |  |  |  |  |
| 181 | `subst` | 165r | seg-b3-c4p5-precisatio-sospensione |  |  |  |  |
| 182 | `subst` | 167r | seg-b3-c5p7-amore-prossimo |  |  |  |  |
| 183 | `subst` | 176v | seg-b3-c8p10-quattroparti |  |  |  |  |
| 184 | `subst` | 193r | seg-b3-c12p2-atteggiare-acquisita |  |  |  |  |
| 185 | `subst` | 193r | seg-b3-c12p2-atteggiare-acquisita |  |  |  |  |
| 186 | `retrace` | 159v | seg-b3-c2p2-fondo-anima |  | #ink_1 | medium | tem |
| 187 | `retrace` | 160v | seg-b3-c2p10-linguaggio-oscuro |  | #ink_1 | medium | è |
| 188 | `retrace` | 163r | seg-b3-c3p4-fondoraccolto |  | #ink_1 | medium | tom |
| 189 | `retrace` | 163r | seg-b3-c3p5-chiarezza |  | #ink_1 | medium | te |
| 190 | `retrace` | 163v | seg-b3-c3p7-declaratio-verita |  | #ink_1 | medium | u |
| 191 | `retrace` | 164r | seg-b3-c3p9-fortezza |  | #ink_1 | medium | e |
| 192 | `retrace` | 164r | seg-b3-c3p11-comunicazione |  | #ink_1 | medium | r |
| 193 | `retrace` | 164v | seg-b3-c3p13-santotio |  | #ink_1 | medium | m |
| 194 | `retrace` | 164v | seg-b3-c3p13-santotio |  | #ink_1 | medium | n |
| 195 | `retrace` | 164v | seg-b3-c3p14-mirabilia |  | #ink_1 | medium | mino |
| 196 | `retrace` | 164v | seg-b3-c4p2-attuale-habituale |  | #ink_1 | medium | l |
| 197 | `retrace` | 165r | seg-b3-c4p3-ineffabilita-labirinto |  | #ink_1 | medium | c |
| 198 | `retrace` | 165r | seg-b3-c4p3-ineffabilita-labirinto |  | #ink_1 | medium | n |
| 199 | `retrace` | 165r | seg-b3-c4p7-nuova-caccia-vecchia |  | #ink_1 | medium | s |
| 200 | `retrace` | 166v | seg-b3-c5p6-cessano-zeli |  | #ink_1 | medium | z |
| 201 | `retrace` | 167v | seg-b3-c5p12-affetti-persi |  | #ink_1 | medium | a |
| 202 | `retrace` | 169r | seg-b3-c6p8-innocenza-guardia |  | #ink_1 |  | b |
| 203 | `retrace` | 170v | seg-b3-c6p17-fede-prattica-guardia |  | #ink_1 |  | l |
| 204 | `retrace` | 170v | seg-b3-c6p20-consumazione-dolce |  | #ink_1 |  | n |
| 205 | `retrace` | 170v | seg-b3-c6p20-consumazione-dolce |  | #ink_1 |  | t |
| 206 | `retrace` | 170v | seg-b3-c6p21-braggia-similitudine |  | #ink_1 |  | p |
| 207 | `retrace` | 170v | seg-b3-c6p21-braggia-similitudine |  | #ink_1 |  | g |
| 208 | `retrace` | 170v | seg-b3-c6p22-fiamma-estasi |  | #ink_1 |  | m |
| 209 | `retrace` | 172v | seg-b3-c6p33-puo-cadere-guardia |  | #ink_1 |  | in |
| 210 | `retrace` | 174r | seg-b3-c7p15-similitudine-omicida |  | #ink_1 |  | n |
| 211 | `retrace` | 174r | seg-b3-c7p15-similitudine-omicida |  | #ink_1 |  | n |
| 212 | `retrace` | 175v | seg-b3-c8p1-secretum |  | #ink_1 | medium | c |
| 213 | `retrace` | 175v | seg-b3-c8p1-secretum |  | #ink_1 | medium | m |
| 214 | `retrace` | 176r | seg-b3-c8p3-morte-vitanuova |  | #ink_1 | medium | m |
| 215 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | r |
| 216 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | m |
| 217 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | t |
| 218 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | n |
| 219 | `retrace` | 176r | seg-b3-c8p6-sensi-sposalitio |  | #ink_1 | medium | nn |
| 220 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | c |
| 221 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | n |
| 222 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | n |
| 223 | `retrace` | 177r | seg-b3-c8p15-lambino |  | #ink_1 | medium | lambino |
| 224 | `retrace` | 177v | seg-b3-c8p19-contatto-gloria |  | #ink_1 | medium | tinuo |
| 225 | `retrace` | 177v | seg-b3-c8p19-contatto-gloria |  | #ink_1 | medium | co |
| 226 | `retrace` | 177v | seg-b3-c8p20-cella-chiarezza |  | #ink_1 | medium | ricittavolo |
| 227 | `retrace` | 177v | seg-b3-c8p20-cella-chiarezza |  | #ink_1 | medium | co |
| 228 | `retrace` | 178r | seg-b3-c8p21-esorto-hore |  | #ink_1 | medium | scu |
| 229 | `retrace` | 197v | seg-b3-c16p6-carne-con-carne |  | #ink_1 |  | c |
| 230 | `retrace` | 198v | seg-b3-c16p15-molte-strade |  | #ink_1 |  | r |
| 231 | `retrace` | 199v | seg-b3-c16p21-mutazione-desiderio |  | #ink_1 |  | m |
| 232 | `retrace` | 199v | seg-b3-c16p21-mutazione-desiderio |  | #ink_1 |  | t |
| 233 | `retrace` | 200v | seg-b3-c16p26-festa-sensi |  | #ink_1 |  | e |
| 234 | `retrace` | 202r | seg-b3-c16p37-certezza-niente |  | #ink_1 |  | e |
| 235 | `retrace` | 219v | seg-b3-c24p2-timore-naturale |  | #ink_1 |  | d |
| 236 | `retrace` | 220v | seg-b3-c24p13-fiducia-abbandono |  | #ink_1 |  | men |
| 237 | `gap` | 3v | seg-b1-c2p14-claustrati-secolari | cancelled |  |  |  |
| 238 | `gap` | 6r | seg-b1-c4p4-adoperarsi-notte | illegible |  |  |  |
| 239 | `gap` | 10v | seg-b1-c5p11-fondamento-castello | illegible |  |  |  |
| 240 | `gap` | 11r | seg-b1-c5p16-non-dar-parere | illegible |  |  |  |
| 241 | `gap` | 12r | seg-b1-c5p31-parola-ingioriosa | illegible |  |  |  |
| 242 | `gap` | 12r | seg-b1-c5p31-parola-ingioriosa | illegible |  |  |  |
| 243 | `gap` | 12r | seg-b1-c5p33-finta-humilta | illegible |  |  |  |
| 244 | `gap` | 12v | seg-b1-c5p38-humilta-vera-quiete | illegible |  |  |  |
| 245 | `gap` | 12v | seg-b1-c5p41-rimedi-padre | illegible |  |  |  |
| 246 | `gap` | 13v | seg-b1-c5p61-comperatione-fine | illegible |  |  |  |
| 247 | `gap` | 14r | seg-b1-c6p4-desiderio-sudita | illegible |  |  |  |
| 248 | `gap` | 23r | seg-b1-c11p58-carita-cura | hole |  |  |  |
| 249 | `gap` | 145v | seg-b2-c21p9-resta-il-male | illegible |  |  |  |
| 250 | `gap` | 152v | seg-b2-c21p36-protesta | illegible |  |  |  |
| 251 | `gap` | 159r | seg-b3-c1p10-unione-velata | illegible |  |  |  |
| 252 | `gap` | 159r | - | hole |  |  |  |
| 253 | `gap` | 159v | seg-b3-c2p3-comparatione-teresa | illegible |  |  |  |
| 254 | `gap` | 160r | seg-b3-c2p6-differenza-raccoglimento | illegible |  |  |  |
| 255 | `gap` | 161r | seg-b3-c2p13-castellano-secreto | illegible |  |  |  |
| 256 | `gap` | 161r | seg-b3-c2p15-comunicazione-diretta | illegible |  |  |  |
| 257 | `gap` | 162v | seg-b3-c3p1-santamadre | hole |  |  |  |
| 258 | `gap` | 163r | seg-b3-c3p5-propriastima | hole |  |  |  |
| 259 | `gap` | 163v | seg-b3-c3p7-statuette | hole |  |  |  |
| 260 | `gap` | 163v | seg-b3-c3p7-magnificar | hole |  |  |  |
| 261 | `gap` | 164r | seg-b3-c3p12-linguaggio | illegible |  |  |  |
| 262 | `gap` | 164v | seg-b3-c3p14-mirabilia | hole |  |  |  |
| 263 | `gap` | 164v | seg-b3-c3p14-mirabilia | hole |  |  |  |
| 264 | `gap` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  |  |  |
| 265 | `gap` | 168r | seg-b3-c6p3-morire-spogliarsi | illegible |  |  |  |
| 266 | `gap` | 168r | seg-b3-c6p4-fomite-peccato | hole |  |  |  |
| 267 | `gap` | 169r | seg-b3-c6p8-innocenza-guardia | illegible |  |  |  |
| 268 | `gap` | 169r | seg-b3-c6p8-innocenza-guardia | illegible |  |  |  |
| 269 | `gap` | 169r | seg-b3-c6p8b-mondo-beati | illegible |  |  |  |
| 270 | `gap` | 169r | seg-b3-c6p9-discernimento-guardia | illegible |  |  |  |
| 271 | `gap` | 169r | seg-b3-c6p9-discernimento-guardia | illegible |  |  |  |
| 272 | `gap` | 170r | seg-b3-c6p15-adamo-guardia | hole |  |  |  |
| 273 | `gap` | 170r | seg-b3-c6p15-adamo-guardia | illegible |  |  |  |
| 274 | `gap` | 170v | seg-b3-c6p17-fede-prattica-guardia | illegible |  |  |  |
| 275 | `gap` | 170v | seg-b3-c6p21-braggia-similitudine | illegible |  |  |  |
| 276 | `gap` | 171v | seg-b3-c6p26-esposti-guardia | illegible |  |  |  |
| 277 | `gap` | 177v | seg-b3-c8p18-bocca-sostanza | hole |  |  |  |
| 278 | `gap` | 178r | seg-b3-c8p21-esorto-hore | illegible |  |  |  |
| 279 | `gap` | 179r | seg-b3-c8p25-estremi-sole | illegible |  |  |  |
| 280 | `gap` | 179r | seg-b3-c8p25-propria-stima | illegible |  |  |  |
| 281 | `gap` | 182v | seg-b3-c10p7-precisazione-perseveranza | illegible |  |  |  |
| 282 | `gap` | 182v | seg-b3-c10p7-precisazione-perseveranza | illegible |  |  |  |
| 283 | `gap` | 183r | seg-b3-c10p8-riequilibrio-fatica | illegible |  |  |  |
| 284 | `gap` | 193r | seg-b3-c12p4-addormentarsi-amato | illegible |  |  |  |
| 285 | `gap` | 195v | seg-b3-c14p6-ombra-certezza | illegible |  |  |  |
| 286 | `gap` | 198v | seg-b3-c16p13-esperienza-propria | hole |  |  |  |
| 287 | `gap` | 201r | seg-b3-c16p28-niente-trasformatione | illegible |  |  |  |
| 288 | `gap` | 202r | seg-b3-c16p37-certezza-niente | illegible |  |  |  |
| 289 | `gap` | 202v | seg-b3-c16p39-capi-eresia | illegible |  |  |  |
| 290 | `gap` | 221r | seg-b3-c24p16-glossa-humanita | hole |  |  |  |
| 291 | `gap` | 246v | seg-b3-c34p3-identita-distinte | hole |  |  |  |
| 292 | `gap` | 248v | seg-b3-c34p17-olimpo-altezza | illegible |  |  |  |
| 293 | `gap` | 257v | seg-b3-c38p9-brama-padre-preghiera | illegible |  |  |  |
| 294 | `gap` | 258v | seg-b3-c38p18-fede-oscurata | illegible |  |  |  |
| 295 | `gap` | 261r | seg-b3-c39p16-annichilazione-insensibile | hole |  |  |  |
| 296 | `gap` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  |  |  |
| 297 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 298 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 299 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 300 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 301 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 302 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 303 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 304 | `unclear` | 168r | seg-b3-c6p4-fomite-peccato | illegible |  |  | st |
| 305 | `unclear` | 172v | seg-b3-c6p33-puo-cadere-guardia | illegible |  |  | ch |
| 306 | `unclear` | 174r | seg-b3-c7p14-precisazione-impossibilita-peccato | illegible |  |  | P |
| 307 | `unclear` | 174v | seg-b3-c7p17-glossa-fortezza-timore | illegible |  |  | lacciuto |
| 308 | `unclear` | 219r | - | stain |  |  | emita |
| 309 | `unclear` | 258v | seg-b3-c38p19-perdita-fede | stain |  |  | no |
| 310 | `supplied` | 3r | seg-b1-c2p6-nemico-demonio | hole |  | high | r |
| 311 | `supplied` | 3r | seg-b1-c2p7-tre-nemici | hole |  | high | n |
| 312 | `supplied` | 3v | seg-b1-c2p8-citta-assediata | hole |  | high | ste |
| 313 | `supplied` | 6v | seg-b1-c4p15-notte-necessaria | hole |  | high | ra |
| 314 | `supplied` | 7v | seg-b1-c4p26-prima-purga-dura | hole |  | high | p |
| 315 | `supplied` | 8r | seg-b1-c4p32-merito-bandiera | hole |  | high | p |
| 316 | `supplied` | 9r | seg-b1-c4p47-san-paolo-vocatione | hole |  | high | co |
| 317 | `supplied` | 9v | seg-b1-c4p55-temer-occasione | hole |  | high | ch |
| 318 | `supplied` | 10r | seg-b1-c5p1-metafora-fondamento | hole |  | high | lo |
| 319 | `supplied` | 10r | seg-b1-c5p3-cristo-peccatori | hole |  | high | u |
| 320 | `supplied` | 10r | seg-b1-c5p3-cristo-peccatori | hole |  | high | m |
| 321 | `supplied` | 10v | seg-b1-c5p3-cristo-peccatori | hole |  | medium | i |
| 322 | `supplied` | 10v | seg-b1-c5p11-fondamento-castello | hole |  | high | nto |
| 323 | `supplied` | 10v | seg-b1-c5p13-esterno-interno | hole |  | high | qu |
| 324 | `supplied` | 11r | seg-b1-c5p19-mortificar-passioni | hole |  | high | re |
| 325 | `supplied` | 11r | seg-b1-c5p20-anime-principianti | hole |  | high | o f |
| 326 | `supplied` | 11v | seg-b1-c5p26-rammarico-quiete | hole |  | high | l |
| 327 | `supplied` | 11v | seg-b1-c5p28-distacco-spirito | hole |  | high | i |
| 328 | `supplied` | 12r | seg-b1-c5p28-distacco-spirito | omitted |  | high | ma |
| 329 | `supplied` | 12r | seg-b1-c5p33-finta-humilta | hole |  | high | bil |
| 330 | `supplied` | 12v | seg-b1-c5p41-rimedi-padre | hole |  | high | op |
| 331 | `supplied` | 13r | seg-b1-c5p49-humilta-contrario | hole |  | high | m |
| 332 | `supplied` | 13r | seg-b1-c5p51-voltare-mondo | hole |  | high | a |
| 333 | `supplied` | 13v | seg-b1-c5p51-voltare-mondo | hole |  | high | à l' |
| 334 | `supplied` | 14r | seg-b1-c6p5-obedienza-penitenza | hole |  | high | l |
| 335 | `supplied` | 14r | seg-b1-c6p8-vite-santi | hole |  | high | d |
| 336 | `supplied` | 14v | seg-b1-c6p16-approfittate-intelletto | hole |  | high | i |
| 337 | `supplied` | 15r | seg-b1-c6p18-conclusione | omitted |  | high | t |
| 338 | `supplied` | 20r | seg-b1-c11p3-fatiche-niente | hole |  | high | qui |
| 339 | `supplied` | 20v | seg-b1-c11p13-mondo-schernisce | hole |  | high | lto |
| 340 | `supplied` | 20v | seg-b1-c11p15-parole-aspre | hole |  | high | m |
| 341 | `supplied` | 20v | seg-b1-c11p15-parole-aspre | hole |  | high | l |
| 342 | `supplied` | 21r | seg-b1-c11p23-ripugnanza-merito | hole |  | high | li d |
| 343 | `supplied` | 21v | seg-b1-c11p23-ripugnanza-merito | hole |  | high | l |
| 344 | `supplied` | 21v | seg-b1-c11p30-obedienza-toglie | hole |  | high | gli |
| 345 | `supplied` | 22r | seg-b1-c11p42-frutti-fanciulli | hole |  | high | al |
| 346 | `supplied` | 22v | seg-b1-c11p50-contadino-diligente | hole |  | high | r |
| 347 | `supplied` | 23r | seg-b1-c11p56-principianti-forze | hole |  | high | co |
| 348 | `supplied` | 23r | seg-b1-c11p58-carita-cura | hole |  | medium | l |
| 349 | `supplied` | 23r | seg-b1-c11p58-carita-cura | hole |  | high | tra |
| 350 | `supplied` | 23v | seg-b1-c11p64-cieca-obedienza | hole |  | high | e |
| 351 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | p |
| 352 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | i e |
| 353 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | a co |
| 354 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | d h |
| 355 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | e |
| 356 | `supplied` | 66v | seg-b2-c2p9-secretum | stain |  | medium | i |
| 357 | `supplied` | 70v | seg-b2-c3p8-proibir-lettura | omitted |  | medium | darà questo |
| 358 | `supplied` | 71v | seg-b2-c3p15-non-humore | omitted |  | high | ta |
| 359 | `supplied` | 73v | seg-b2-c4p8-enumerazione-sensi | stain |  | medium | ro |
| 360 | `supplied` | 75r | seg-b2-c5p4-liberta-quiete | omitted |  | medium | a |
| 361 | `supplied` | 75r | seg-b2-c5p4-liberta-quiete | omitted |  | medium | n |
| 362 | `supplied` | 75r | seg-b2-c5p5-timor-di-dio | omitted |  | medium | s |
| 363 | `supplied` | 75v | seg-b2-c5p8-dispositione-sponsale | stain |  | medium | qua |
| 364 | `supplied` | 80v | seg-b2-c7p1-raccoglimento-quiete | editorial |  | medium | isc |
| 365 | `supplied` | 81v | seg-b2-c7p4-sameritana | stain |  | medium | ia |
| 366 | `supplied` | 82r | seg-b2-c7p10-sensi-non-persi | stain |  | medium | ora |
| 367 | `supplied` | 82v | seg-b2-c7p10-volonta-fragilta | editorial |  | medium | con |
| 368 | `supplied` | 83r | seg-b2-c7p17-volonta-opera | editorial |  | medium | a |
| 369 | `supplied` | 84r | seg-b2-c7p21-terza-sospensione | editorial |  | medium | o |
| 370 | `supplied` | 86r | seg-b2-c7p35-effetti-falsi | editorial |  | medium | a |
| 371 | `supplied` | 88r | seg-b2-c8p3-abbandono-corpo | stain |  | high | e |
| 372 | `supplied` | 92r | seg-b2-c8p13-unione-attuale | stain |  | high | ua |
| 373 | `supplied` | 94v | seg-b2-c8p17-uscita-effetti | hole |  | high | to |
| 374 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | 'a |
| 375 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | io |
| 376 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | ge |
| 377 | `supplied` | 108r | seg-b2-c9p32-chiusa-bassello | damage |  | high | co |
| 378 | `supplied` | 108r | seg-b2-c9p32-chiusa-bassello | damage |  | high | utt |
| 379 | `supplied` | 108v | seg-b2-c10p4-horto-aura | damage |  | medium | i |
| 380 | `supplied` | 137v | - | heading-omitted |  | high | Capitolo vigesimo |
| 381 | `supplied` | 137v | seg-b2-c20p3-artefice-fuoco | damage |  | medium | e |
| 382 | `supplied` | 138r | seg-b2-c20p4-attonita-assorbita | damage |  | medium | sì |
| 383 | `supplied` | 138v | seg-b2-c20p8-alligirimenti | damage |  | medium | nd |
| 384 | `supplied` | 139r | seg-b2-c20p12-principi-sollievi | damage |  | medium | orti |
| 385 | `supplied` | 139v | seg-b2-c20p18-scoltore-statua | damage |  | medium | bel |
| 386 | `supplied` | 140r | seg-b2-c20p24-abbandono-unione | damage |  | medium | poi |
| 387 | `supplied` | 141v | seg-b2-c20p39-olio-balsami | damage |  | medium | d |
| 388 | `supplied` | 142r | seg-b2-c20p42-disciplina | damage |  | medium | ua |
| 389 | `supplied` | 143r | seg-b2-c21p1-artefice-fuoco | hole |  | medium | r |
| 390 | `supplied` | 144r | seg-b2-c21p4-serrate-porte | hole |  | medium | a |
| 391 | `supplied` | 144r | seg-b2-c21p4-serrate-porte | hole |  | medium | sì |
| 392 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | fic |
| 393 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | s |
| 394 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | c |
| 395 | `supplied` | 145r | seg-b2-c21p6-tre-notti | hole |  | medium | rt |
| 396 | `supplied` | 145v | seg-b2-c21p8-purga-passioni | damage |  | medium | delli sensi |
| 397 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | tre |
| 398 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | damage |  | low | supeditate |
| 399 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | d |
| 400 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | per |
| 401 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | art |
| 402 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | l |
| 403 | `supplied` | 146r | seg-b2-c21p11-iam-hiems | hole |  | medium | er |
| 404 | `supplied` | 147r | seg-b2-c21p14-statua-legno | hole |  | medium | r |
| 405 | `supplied` | 147v | seg-b2-c21p16-purga-lunga | hole |  | medium | D |
| 406 | `supplied` | 149r | seg-b2-c21p21-torniamo-patire | hole |  | medium | in |
| 407 | `supplied` | 149v | seg-b2-c21p23-tentazioni-scrupoli | hole |  | medium | ca |
| 408 | `supplied` | 151v | seg-b2-c21p31-contadino-prencipe | hole |  | medium | sa |
| 409 | `supplied` | 152r | seg-b2-c21p33-abbandono-naturale | hole |  | medium | l |
| 410 | `supplied` | 159r | - | hole |  | medium | e |
| 411 | `supplied` | 160r | seg-b3-c2p5-sposo-quiete | hole |  | medium | e |
| 412 | `supplied` | 160v | seg-b3-c2p12-castello-fondo | hole |  | medium | u |
| 413 | `supplied` | 161r | seg-b3-c2p13-castellano-secreto | hole |  | medium | e |
| 414 | `supplied` | 161v | seg-b3-c2p18-pace-continua | hole |  | medium | io |
| 415 | `supplied` | 162r | seg-b3-c2p20-autonomia-direttore | hole |  | medium | a |
| 416 | `supplied` | 162v | seg-b3-c3p1-santamadre | hole |  | medium | i |
| 417 | `supplied` | 163r | seg-b3-c3p5-propriastima | hole |  | medium | nt |
| 418 | `supplied` | 163v | seg-b3-c3p7-statuette | hole |  | medium | a |
| 419 | `supplied` | 163v | seg-b3-c3p7-magnificar | hole |  | medium | i |
| 420 | `supplied` | 164v | seg-b3-c3p14-mirabilia | hole |  | medium | modo |
| 421 | `supplied` | 164v | seg-b3-c3p14-mirabilia | hole |  | medium | arse |
| 422 | `supplied` | 165r | seg-b3-c4p8-conclusio | hole |  | medium | à |
| 423 | `supplied` | 166v | seg-b3-c5p6-non-capace-pena | hole |  | medium | e |
| 424 | `supplied` | 167r | seg-b3-c5p7-amore-prossimo | hole |  | medium | i |
| 425 | `supplied` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  | medium | e |
| 426 | `supplied` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  | medium | o |
| 427 | `supplied` | 169r | seg-b3-c6p8-innocenza-guardia | hole |  | high | e |
| 428 | `supplied` | 169r | seg-b3-c6p10-impassibilita-guardia | hole |  | high | a |
| 429 | `supplied` | 169r | seg-b3-c6p10-impassibilita-guardia | hole |  | high | n |
| 430 | `supplied` | 170r | seg-b3-c6p15-adamo-guardia | hole |  | high | à |
| 431 | `supplied` | 170r | seg-b3-c6p15-adamo-guardia | hole |  | high | a |
| 432 | `supplied` | 170v | seg-b3-c6p19-amor-sensibile-antitesi | stain |  | medium | n |
| 433 | `supplied` | 170v | seg-b3-c6p19-amor-sensibile-antitesi | hole |  | medium | ano |
| 434 | `supplied` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | hole |  | medium | s |
| 435 | `supplied` | 174v | seg-b3-c7p17-glossa-fortezza-timore | hole |  | low | deve temere |
| 436 | `supplied` | 175v | seg-b3-c8p2-roma | hole |  | medium | v |
| 437 | `supplied` | 177r | seg-b3-c8p15-lambino | hole |  | medium | a |
| 438 | `supplied` | 177v | seg-b3-c8p18-bocca-sostanza | hole |  | medium | a |
| 439 | `supplied` | 179r | seg-b3-c8p27-continua-oratione | hole |  | medium | oratione |
| 440 | `supplied` | 197r | seg-b3-c16p3-distinzione-unione | hole |  | medium | c |
| 441 | `supplied` | 200r | seg-b3-c16p25-allegoria-re | hole |  | medium | ret |
| 442 | `supplied` | 200r | seg-b3-c16p25-allegoria-re | hole |  | medium | n |
| 443 | `supplied` | 201r | seg-b3-c16p31-impossibile-cadere | hole |  | medium | a |
| 444 | `supplied` | 201r | seg-b3-c16p31-impossibile-cadere | hole |  | medium | P |
| 445 | `supplied` | 207r | seg-b3-c19p3-precisazione-gratia | hole |  | medium | e |
| 446 | `supplied` | 207r | seg-b3-c19p3-precisazione-gratia | hole |  | medium | Anch |
| 447 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | ra |
| 448 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | e |
| 449 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | ass |
| 450 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | g |
| 451 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | c |
| 452 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | re |
| 453 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | sa |
| 454 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | rl |
| 455 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | iù |
| 456 | `supplied` | 209v | seg-b3-c19p22-partecipazione-corpo | hole |  | medium | me |
| 457 | `supplied` | 219r | - | hole |  | medium | enta |
| 458 | `supplied` | 220v | seg-b3-c24p10-distinzione-interni | hole |  | medium | cu |
| 459 | `supplied` | 220v | seg-b3-c24p12-abbandono-padre | hole |  | medium | n |
| 460 | `supplied` | 220v | seg-b3-c24p14-critica-padri | hole |  | medium | c |
| 461 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | esse |
| 462 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | nza |
| 463 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | star |
| 464 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | medium | o pare |
| 465 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | e |
| 466 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | r |
| 467 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | r |
| 468 | `supplied` | 242r | seg-b3-c32p2-incognito-ineffabile | hole |  | high | a |
| 469 | `supplied` | 242v | seg-b3-c32p2-incognito-ineffabile | hole |  | high | v |
| 470 | `supplied` | 242v | seg-b3-c32p3-trasformazione-crocifisso | hole |  | high | l |
| 471 | `supplied` | 242v | seg-b3-c32p5-notte-luce | hole |  | high | in |
| 472 | `supplied` | 242v | seg-b3-c32p5-notte-luce | hole |  | high | è |
| 473 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | croci |
| 474 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | sì co |
| 475 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | li |
| 476 | `supplied` | 246v | seg-b3-c34p3-identita-distinte | hole |  | high | ù |
| 477 | `supplied` | 247r | seg-b3-c34p7-effetti-taciuti | hole |  | high | ivon |
| 478 | `supplied` | 247r | seg-b3-c34p7-effetti-taciuti | hole |  | high | no |
| 479 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | che |
| 480 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | a |
| 481 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | icco |
| 482 | `supplied` | 248r | seg-b3-c34p13-tentatione-agostino | hole |  | high | i |
| 483 | `supplied` | 248v | seg-b3-c34p18-silentio-comparazione | hole |  | high | ne |
| 484 | `supplied` | 248v | seg-b3-c34p18-silentio-comparazione | stain |  | medium | e |
| 485 | `supplied` | 256v | seg-b3-c38p4-aridita-continua | hole |  | high | vo |
| 486 | `supplied` | 257r | seg-b3-c38p8-discernimento-brama | hole |  | high | ti |
| 487 | `supplied` | 257v | seg-b3-c38p10-tantalo | hole |  | high | i |
| 488 | `supplied` | 257v | seg-b3-c38p10-tantalo | hole |  | high | dre |
| 489 | `supplied` | 257v | seg-b3-c38p11-benevolenza-honore | hole |  | high | he |
| 490 | `supplied` | 257v | seg-b3-c38p13-persecutione-terzapersona | hole |  | high | ar |
| 491 | `supplied` | 257v | seg-b3-c38p13-persecutione-terzapersona | hole |  | high | re |
| 492 | `supplied` | 259r | seg-b3-c39p4-deificatione-imagine | hole |  | high | ic |
| 493 | `supplied` | 259v | seg-b3-c39p5-precisazione-matrimonio | hole |  | medium | perita |
| 494 | `supplied` | 260r | seg-b3-c39p12b-veemenza | hole |  | medium | tro si |
| 495 | `supplied` | 260r | seg-b3-c39p12b-veemenza | hole |  | medium | dal |
| 496 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | stain |  | medium | re |
| 497 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d |
| 498 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d in |
| 499 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d a |
| 500 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | in |
| 501 | `supplied` | 261r | seg-b3-c39p13-silentio-annientamento | hole |  | high | nel |
| 502 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | rtù |
| 503 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | st' |
| 504 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | é |
| 505 | `supplied` | 262r | seg-b3-c39p20-salamandra | hole |  | medium | tan |
| 506 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | p |
| 507 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | ti |
| 508 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | pro |
| 509 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | ità |
| 510 | `supplied` | 262v | seg-b3-c40p2-cella-intima | hole |  | medium | t |
| 511 | `supplied` | 262v | seg-b3-c40p3-sonno-corpo | hole |  | medium | ugiato |
| 512 | `supplied` | 262v | seg-b3-c40p3-sonno-corpo | hole |  | medium | ett |
| 513 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | a |
| 514 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | s |
| 515 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | a |
| 516 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | ho |
