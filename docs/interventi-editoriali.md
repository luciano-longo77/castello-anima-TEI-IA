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
| `add` | 89 | 89 | 14 |
| `del` | 116 | 116 | 2 |
| `subst` | 17 | 0 | 0 |
| `retrace` | 51 | 51 | 33 |
| `gap` | 67 | 0 | 0 |
| `unclear` | 6 | 0 | 0 |
| `supplied` | 207 | 0 | 207 |

### 1.1 Dettaglio dei valori

| attributo | valori (conteggio) |
|---|---|
| `del/@type` | `correction` (21) · `deletion` (81) |
| `del/@rend` | `strikethrough` (95) |
| `del/@place` | `inline` (94) |
| `add/@type` | `addition` (8) · `substitution` (19) |
| `add/@place` | `infralinear` (2) · `inline` (20) · `margin` (2) · `margin-bottom` (1) · `margin-left` (9) · `margin-right` (9) · `supralinear` (38) |
| `gap/@reason` | `cancelled` (1) · `hole` (24) · `illegible` (42) |
| `gap/@unit` | `char` (60) · `chars` (2) · `word` (5) |
| `supplied/@reason` | `damage` (13) · `editorial` (5) · `heading-omitted` (1) · `hole` (168) · `illegible` (3) · `omitted` (7) · `stain` (10) |
| `retrace/@hand` | `#ink_1` (51) |
| `retrace/@cert` | `medium` (33) |

## 2. Controlli di coerenza

**Nessun rilievo.** Coerente con la policy dichiarata: nessun `choice` (normalizzazione silenziosa), ogni `supplied` con `@resp`+`@cert`, ogni `subst` = `add`+`del`.

## 3. Appendice · dettaglio per-istanza

*Una riga per intervento, in ordine di documento; `carta` = ultimo `pb` precedente, `seg` = segmento contenitore. Ordine deterministico: i diff mostrano esattamente cosa cambia.*

| # | elemento | carta | seg | tipo/valore | mano | cert | testo |
|---:|---|---|---|---|---|---|---|
| 1 | `add` | 1r | seg-b1-c1p1-miseria-creato | substitution | #ink_1 | low | quante |
| 2 | `add` | 9r | seg-b1-c4p47-san-paolo-vocatione | addition | #ink_1 |  | Domine, quid vis me facere? |
| 3 | `add` | 11v | seg-b1-c5p23-conformita-volere | addition | #ink_1 |  | da esser |
| 4 | `add` | 12v | seg-b1-c5p37-humilta-demonio | addition | #ink_1 |  | certa |
| 5 | `add` | 12v | seg-b1-c5p38-humilta-vera-quiete | addition | #ink_1 |  | è vera |
| 6 | `add` | 13v | seg-b1-c5p59-schiava-esempio | addition | #ink_1 |  | sono |
| 7 | `add` | 14r | seg-b1-c6p5-obedienza-penitenza | addition | #ink_1 |  | obedienza |
| 8 | `add` | 21r | seg-b1-c11p22-demonio-affatica | supralinear | #ink_1 |  | sa |
| 9 | `add` | 21v | seg-b1-c11p28-amor-proprio-cella | addition | #ink_1 |  | più piccole |
| 10 | `add` | 23r | seg-b1-c11p58-carita-cura | addition | #ink_1 |  |  |
| 11 | `add` | 85v | seg-b2-c7p33-certezza-salvatione | supralinear | #ink_1 |  | intervallo di |
| 12 | `add` | 146r | seg-b2-c21p10-quattro-passioni | margin | #ink_4-external |  | Mi dichiarò però che resta nell'anima pa |
| 13 | `add` | 158r | seg-b3-pro-p1-incapacitas | substitution | #ink_1 |  | i |
| 14 | `add` | 158v | seg-b3-c1p4-pace2 | substitution | #ink_1 |  | e |
| 15 | `add` | 158v | seg-b3-c1p7-viaggio | substitution | #ink_1 |  | e |
| 16 | `add` | 159v | seg-b3-c2p1-obbedienza-incipit | substitution | #ink_1 |  | a |
| 17 | `add` | 159v | seg-b3-c2p3-comparatione-teresa | supralinear | #ink_3-dark | medium | r |
| 18 | `add` | 160v | seg-b3-c2p10-linguaggio-oscuro | substitution | #ink_1 |  | i |
| 19 | `add` | 161v | seg-b3-c2p16-silentio-non-parla | substitution | #ink_1 |  | i |
| 20 | `add` | 161v | seg-b3-c2p19-demonio-escluso | substitution | #ink_1 |  | i |
| 21 | `add` | 162r | seg-b3-c3p1-ripugnanza | substitution | #ink_1 |  | i |
| 22 | `add` | 162v | seg-b3-c3p1-ripugnanza | substitution | #ink_1 |  | i |
| 23 | `add` | 162v | seg-b3-c3p1-esortazione | substitution | #ink_1 |  | o |
| 24 | `add` | 162v | seg-b3-c3p3-raccoglimento | supralinear | #ink_1 |  |  |
| 25 | `add` | 163r | seg-b3-c3p5-sole-verita | supralinear | #ink_1 |  | va |
| 26 | `add` | 163v | seg-b3-c3p7-declaratio-verita | substitution | #ink_1 |  | i |
| 27 | `add` | 163v | seg-b3-c3p7-declaratio-verita | substitution | #ink_1 |  | i |
| 28 | `add` | 164v | seg-b3-c3p14-mirabilia | margin-left | #ink_3-dark | medium | dico ciò non perché non s'ha detto la |
| 29 | `add` | 165r | seg-b3-c4p5-precisatio-sospensione | substitution | #ink_1 |  | i |
| 30 | `add` | 165r | seg-b3-c4p7-nuova-caccia-vecchia | supralinear | #ink_3-dark | low | le |
| 31 | `add` | 167r | seg-b3-c5p7-amore-prossimo | substitution | #ink_1 |  | e |
| 32 | `add` | 167r | seg-b3-c5p8-non-desiderar-croce | supralinear | #ink_1 |  | ar |
| 33 | `add` | 167r | seg-b3-c5p9-non-desiderar-morte | margin-left | #ink_1 | medium | Ciò s'intende per non |
| 34 | `add` | 167r | seg-b3-c5p10-palla-cera | inline | #ink_3-dark | medium | Ciò non s'intende a cose di male, ma che |
| 35 | `add` | 168r | seg-b3-c6p2-trasformazione-fomite | margin-right | #ink_3-dark |  | More alli mali habiti dell' |
| 36 | `add` | 168r | seg-b3-c6p3-morire-spogliarsi | supralinear | #ink_1 |  | con |
| 37 | `add` | 168r | seg-b3-c6p4-fomite-peccato | margin-right | #ink_3-dark |  | ciò perché l' |
| 38 | `add` | 168r | seg-b3-c6p4-fomite-peccato | margin-bottom | #ink_3-dark |  | in questi tempi viene tanto supeditato d |
| 39 | `add` | 169r | seg-b3-c6p8-innocenza-guardia | margin-right | #ink_3-dark |  | però sappiasi che siemo in via, tememo,  |
| 40 | `add` | 169r | seg-b3-c6p8-innocenza-guardia | supralinear | #ink_1 |  | mo |
| 41 | `add` | 169r | seg-b3-c6p9-discernimento-guardia | supralinear | #ink_1 |  | le |
| 42 | `add` | 170r | seg-b3-c6p14-amaro-merito | supralinear | #ink_3-dark | low | che |
| 43 | `add` | 170r | seg-b3-c6p15-adamo-guardia | margin-left | #ink_3-dark |  | quasi |
| 44 | `add` | 170r | seg-b3-c6p15-adamo-guardia | margin-left | #ink_3-dark |  | pe |
| 45 | `add` | 171r | seg-b3-c6p22-fiamma-estasi | supralinear | #ink_1 |  | alle volte |
| 46 | `add` | 173r | - | supralinear | #ink_1 |  | fa |
| 47 | `add` | 173v | seg-b3-c7p7-sicurta-sposo | supralinear | #ink_1 |  | come |
| 48 | `add` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | margin-left | #ink_2 | medium | questo s'intende per qua |
| 49 | `add` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | supralinear | #ink_1 |  | n |
| 50 | `add` | 174r | seg-b3-c7p12-dichiarazione-ortodossia-consomato | margin-right | #ink_3-dark |  | quasi |
| 51 | `add` | 174v | seg-b3-c7p17-glossa-fortezza-timore | margin-left | #ink_2 | medium | cioè per la |
| 52 | `add` | 174v | seg-b3-c7p17-glossa-desiderio-temporaneo | margin-left | #ink_2 | medium | cioè per qualche tempo dura il |
| 53 | `add` | 176r | seg-b3-c8p4-riequilibrio-vita | inline | #ink_3-dark | medium | sì bene lo |
| 54 | `add` | 176v | seg-b3-c8p10-quattroparti | substitution | #ink_1 |  | i |
| 55 | `add` | 178r | seg-b3-c8p22-replica-hore | supralinear | #ink_1 |  | cioè |
| 56 | `add` | 179r | seg-b3-c8p27-continua-oratione | margin-right | #ink_3-dark | medium | sì bene i sensi non donano in desordene, |
| 57 | `add` | 179v | seg-b3-c8p29-tesoro | supralinear | #ink_1 |  |  |
| 58 | `add` | 182v | seg-b3-c10p6-precisazione-volonta | inline | #ink_3-dark |  | cioè non ha sensi, e passioni tanto vive |
| 59 | `add` | 183r | seg-b3-c10p8-riequilibrio-fatica | supralinear | #ink_3-dark | low | le |
| 60 | `add` | 193r | seg-b3-c12p2-atteggiare-acquisita | substitution | #ink_1 |  | e |
| 61 | `add` | 193r | seg-b3-c12p2-atteggiare-acquisita | substitution | #ink_1 |  | o |
| 62 | `add` | 193v | seg-b3-c12p7-otio-possesso | supralinear | #ink_1 |  | di |
| 63 | `add` | 197v | seg-b3-c16p6-carne-con-carne | supralinear | #ink_3-dark |  | solo |
| 64 | `add` | 197v | seg-b3-c16p6-carne-con-carne | supralinear | #ink_3-dark |  | ancora |
| 65 | `add` | 197v | seg-b3-c16p6-carne-con-carne | margin-right | #ink_1 |  | E viene l'anima a non credere più quanto |
| 66 | `add` | 200v | seg-b3-c16p25-allegoria-re | supralinear | #ink_3-dark |  | stanza |
| 67 | `add` | 201r | seg-b3-c16p27-cortina-attributi | substitution | #ink_1 |  | e |
| 68 | `add` | 209r | seg-b3-c19p12-definizione-quiete | supralinear | #ink_1 |  | sua |
| 69 | `add` | 209v | seg-b3-c19p19-definizione-matrimonio | supralinear | #ink_1 |  | fa |
| 70 | `add` | 210r | seg-b3-c19p24-rimando-metatestuale | margin-left | #ink_1 |  | Doppo d'haver fornito questo capitolo, e |
| 71 | `add` | 219v | seg-b3-c24p6-prudenza-penitenza | supralinear | #ink_1 |  | giorni |
| 72 | `add` | 221r | seg-b3-c24p16-glossa-humanita | margin-right | #ink_3-dark |  | cioè non che la |
| 73 | `add` | 247r | seg-b3-c34p6-mutatione-oscuro | supralinear | #ink_1 |  | habituale |
| 74 | `add` | 247r | seg-b3-c34p7-effetti-taciuti | supralinear | #ink_1 |  | la gratia di |
| 75 | `add` | 248v | seg-b3-c34p17-humilta-precipitare | supralinear | #ink_1 |  | e |
| 76 | `add` | 256v | seg-b3-c38p5-oratione-arida | supralinear | #ink_1 |  | mio |
| 77 | `add` | 257v | seg-b3-c38p9-brama-padre-preghiera | supralinear | #ink_1 |  | in |
| 78 | `add` | 258r | seg-b3-c38p13-persecutione-terzapersona | supralinear | #ink_1 |  | queste |
| 79 | `add` | 258r | seg-b3-c38p13-persecutione-terzapersona | margin-right | #ink_3-dark | medium | ; e questo del palar tanto mi pareva pes |
| 80 | `add` | 258v | seg-b3-c38p19-dichiaro-permettendo | inline | #ink_1 |  | Qui mi dichiaro che |
| 81 | `add` | 259r | - | inline | #ink_3-dark |  | per quanto può stare in via |
| 82 | `add` | 259v | seg-b3-c39p5-precisazione-matrimonio | inline | #ink_3-dark |  | cioè fuor della sua capacetà, ma |
| 83 | `add` | 259v | seg-b3-c39p5-precisazione-matrimonio | infralinear | #ink_1 |  | di essa |
| 84 | `add` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | inline | #ink_3-dark |  | cioè questa libertà perduta non intento  |
| 85 | `add` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | infralinear | #ink_1 |  | o altre cose simili |
| 86 | `add` | 261v | seg-b3-c39p16-annichilazione-insensibile | supralinear | #ink_1 |  | di |
| 87 | `add` | 261v | seg-b3-c39p16-declaratio-antipanteismo | inline | #ink_3-dark |  | Io mi dichiaro che in tutte queste sorti |
| 88 | `add` | 262r | seg-b3-c39p21-corredenzione | inline | #ink_3-dark |  | Ciò s'intende unir li soi meriti con que |
| 89 | `add` | 262v | seg-b3-c40p3-sonno-corpo | margin-right | #ink_1 |  | S'intende però che il spirituali |
| 90 | `del` | 1r | seg-b1-c1p1-miseria-creato | correction | #ink_1 | low | queste |
| 91 | `del` | 3v | seg-b1-c2p14-claustrati-secolari | strikethrough | #ink_1 |  |  |
| 92 | `del` | 6r | seg-b1-c4p4-adoperarsi-notte | strikethrough | #ink_1 |  |  |
| 93 | `del` | 7r | seg-b1-c4p18-habito-fuori-dentro | deletion | #ink_1 | low | ne |
| 94 | `del` | 8r | seg-b1-c4p31-piccolo-albero-vento | deletion | #ink_1 |  | nno |
| 95 | `del` | 10v | seg-b1-c5p11-fondamento-castello | strikethrough | #ink_1 |  |  |
| 96 | `del` | 11r | seg-b1-c5p16-non-dar-parere | strikethrough | #ink_1 |  |  |
| 97 | `del` | 12r | seg-b1-c5p31-parola-ingioriosa | strikethrough | #ink_1 |  |  |
| 98 | `del` | 12r | seg-b1-c5p31-parola-ingioriosa | strikethrough | #ink_1 |  |  |
| 99 | `del` | 12r | seg-b1-c5p33-finta-humilta | strikethrough | #ink_1 |  |  |
| 100 | `del` | 12v | seg-b1-c5p36-falsita-mondo | strikethrough | #ink_1 |  | Divini |
| 101 | `del` | 12v | seg-b1-c5p38-humilta-vera-quiete | strikethrough | #ink_1 |  |  |
| 102 | `del` | 12v | seg-b1-c5p41-rimedi-padre | strikethrough | #ink_1 |  |  |
| 103 | `del` | 13v | seg-b1-c5p61-comperatione-fine | strikethrough | #ink_1 |  | s |
| 104 | `del` | 14r | seg-b1-c6p4-desiderio-sudita | strikethrough | #ink_1 |  |  |
| 105 | `del` | 14r | seg-b1-c6p5-obedienza-penitenza | strikethrough | #ink_1 |  | penitenza |
| 106 | `del` | 14v | seg-b1-c6p11-vera-obedienza | strikethrough | #ink_1 |  | d'animo |
| 107 | `del` | 20r | seg-b1-c11p2-cuore-geloso | deletion | #ink_1 |  | ma |
| 108 | `del` | 21v | seg-b1-c11p28-amor-proprio-cella | deletion | #ink_1 |  | spirituali |
| 109 | `del` | 158r | seg-b3-pro-p1-invocatio | correction | #ink_1 |  | to |
| 110 | `del` | 158r | seg-b3-pro-p1-incapacitas | correction | #ink_1 |  | e |
| 111 | `del` | 158v | seg-b3-c1p4-pace2 | correction | #ink_1 |  | a |
| 112 | `del` | 158v | seg-b3-c1p7-viaggio | correction | #ink_1 |  | è |
| 113 | `del` | 159r | seg-b3-c1p10-unione-velata | correction | #ink_1 |  | sc |
| 114 | `del` | 159v | seg-b3-c2p1-obbedienza-incipit | correction | #ink_1 |  | e |
| 115 | `del` | 159v | seg-b3-c2p3-comparatione-teresa | deletion | #ink_1 |  | o |
| 116 | `del` | 159v | seg-b3-c2p3-comparatione-teresa | deletion | #ink_1 |  | del |
| 117 | `del` | 160r | seg-b3-c2p4-giardino-quiete | deletion | #ink_1 |  | o |
| 118 | `del` | 160r | seg-b3-c2p6-differenza-raccoglimento | deletion | #ink_1 |  |  |
| 119 | `del` | 160v | seg-b3-c2p10-linguaggio-oscuro | correction | #ink_1 |  | e |
| 120 | `del` | 161r | seg-b3-c2p13-castellano-secreto | deletion | #ink_1 |  |  |
| 121 | `del` | 161r | seg-b3-c2p15-comunicazione-diretta | deletion | #ink_1 |  |  |
| 122 | `del` | 161v | seg-b3-c2p15-comunicazione-diretta | deletion | #ink_1 |  | diff |
| 123 | `del` | 161v | seg-b3-c2p16-silentio-non-parla | correction | #ink_1 |  | e |
| 124 | `del` | 161v | seg-b3-c2p19-demonio-escluso | correction | #ink_1 |  | e |
| 125 | `del` | 162r | seg-b3-c3p1-ripugnanza | correction | #ink_1 |  | e |
| 126 | `del` | 162v | seg-b3-c3p1-ripugnanza | correction | #ink_1 |  | e |
| 127 | `del` | 162v | seg-b3-c3p1-esortazione | correction | #ink_1 |  | a |
| 128 | `del` | 162v | seg-b3-c3p2-definizione-oblio | deletion | #ink_1 |  | , |
| 129 | `del` | 162v | seg-b3-c3p3-raccoglimento | deletion | #ink_1 |  | sonno |
| 130 | `del` | 163r | seg-b3-c3p4-opera-divina | deletion | #ink_1 |  | di |
| 131 | `del` | 163r | seg-b3-c3p5-propriastima | deletion | #ink_1 |  | s. |
| 132 | `del` | 163v | seg-b3-c3p7-declaratio-verita | correction | #ink_1 |  | e |
| 133 | `del` | 163v | seg-b3-c3p7-declaratio-verita | correction | #ink_1 |  | e |
| 134 | `del` | 163v | seg-b3-c3p7-statuette | deletion | #ink_1 |  | di silen |
| 135 | `del` | 164r | seg-b3-c3p12-linguaggio | deletion | #ink_1 |  |  |
| 136 | `del` | 165r | seg-b3-c4p3-ineffabilita-labirinto | deletion | #ink_1 |  | pa |
| 137 | `del` | 165r | seg-b3-c4p5-precisatio-sospensione | correction | #ink_1 |  | e |
| 138 | `del` | 167r | seg-b3-c5p7-amore-prossimo | correction | #ink_1 |  | a |
| 139 | `del` | 167v | seg-b3-c5p12-affetti-persi | deletion | #ink_1 |  | che |
| 140 | `del` | 167v | seg-b3-c5p16-tocchi-sostanza | deletion | #ink_1 |  | vecchi |
| 141 | `del` | 168r | seg-b3-c6p4-fomite-peccato | deletion | #ink_1 |  |  |
| 142 | `del` | 169r | seg-b3-c6p8-innocenza-guardia | deletion | #ink_1 |  | npe |
| 143 | `del` | 169r | seg-b3-c6p8b-mondo-beati | deletion | #ink_1 |  |  |
| 144 | `del` | 169r | seg-b3-c6p9-discernimento-guardia | deletion | #ink_1 |  |  |
| 145 | `del` | 169r | seg-b3-c6p9-discernimento-guardia | deletion | #ink_1 |  |  |
| 146 | `del` | 169r | seg-b3-c6p10-impassibilita-guardia | deletion | #ink_1 |  | dire |
| 147 | `del` | 170v | seg-b3-c6p17-fede-prattica-guardia | deletion | #ink_1 |  |  |
| 148 | `del` | 170v | seg-b3-c6p21-braggia-similitudine | deletion | #ink_1 |  |  |
| 149 | `del` | 171v | seg-b3-c6p26-esposti-guardia | deletion | #ink_1 |  |  |
| 150 | `del` | 172v | seg-b3-c6p33-puo-cadere-guardia | deletion | #ink_1 |  | Dio |
| 151 | `del` | 172v | seg-b3-c6p33-puo-cadere-guardia | deletion | #ink_1 |  |  |
| 152 | `del` | 173v | seg-b3-c7p9-precisazione-operare-participatione | deletion | #ink_1 |  | ed |
| 153 | `del` | 174r | seg-b3-c7p14-precisazione-impossibilita-peccato | deletion | #ink_1 |  |  |
| 154 | `del` | 174v | seg-b3-c7p21-similitudine-cera-sole | deletion | #ink_1 |  | per |
| 155 | `del` | 175r | seg-b3-c7p22-fiamma-fuoco | deletion | #ink_1 |  | ap |
| 156 | `del` | 175r | seg-b3-c7p24-conclusione-precisazione-nature | deletion | #ink_1 |  | pop |
| 157 | `del` | 175v | - | deletion | #ink_1 |  | se |
| 158 | `del` | 176v | seg-b3-c8p8-distrattioni | deletion | #ink_1 |  | co |
| 159 | `del` | 176v | seg-b3-c8p10-quattroparti | correction | #ink_1 |  | e |
| 160 | `del` | 177v | seg-b3-c8p18-bocca-sostanza | deletion | #ink_1 |  | d |
| 161 | `del` | 177v | seg-b3-c8p19-contatto-gloria | deletion | #ink_1 |  | intende |
| 162 | `del` | 178r | seg-b3-c8p21-esorto-hore | deletion | #ink_1 |  | t |
| 163 | `del` | 178r | seg-b3-c8p21-sicurta-cadute | deletion | #ink_1 |  | , |
| 164 | `del` | 179r | seg-b3-c8p25-estremi-sole | deletion | #ink_1 |  |  |
| 165 | `del` | 179r | seg-b3-c8p25-propria-stima | deletion | #ink_1 |  | che |
| 166 | `del` | 182v | seg-b3-c10p6-precisazione-volonta | deletion | #ink_1 |  | nella |
| 167 | `del` | 182v | seg-b3-c10p7-precisazione-perseveranza | deletion | #ink_1 |  |  |
| 168 | `del` | 182v | seg-b3-c10p7-precisazione-perseveranza | deletion | #ink_1 |  |  |
| 169 | `del` | 183r | seg-b3-c10p8-riequilibrio-fatica | deletion | #ink_1 |  |  |
| 170 | `del` | 193r | seg-b3-c12p2-atteggiare-acquisita | correction | #ink_1 |  | a |
| 171 | `del` | 193r | seg-b3-c12p2-atteggiare-acquisita | correction | #ink_1 |  | e |
| 172 | `del` | 193r | seg-b3-c12p3-ricevere-consenso | deletion | #ink_1 |  | con |
| 173 | `del` | 193r | seg-b3-c12p4-addormentarsi-amato | deletion | #ink_1 |  |  |
| 174 | `del` | 193v | seg-b3-c12p5-atti-continui | deletion | #ink_1 |  | per |
| 175 | `del` | 193v | seg-b3-c12p7-otio-possesso | deletion | #ink_1 |  | f |
| 176 | `del` | 193v | seg-b3-c12p7-otio-possesso | deletion | #ink_1 |  | sopr. |
| 177 | `del` | 195v | seg-b3-c14p5-sapienza-agonia | deletion | #ink_1 |  | s'an |
| 178 | `del` | 195v | seg-b3-c14p6-ombra-certezza | deletion | #ink_1 |  |  |
| 179 | `del` | 199v | seg-b3-c16p21-mutazione-desiderio | deletion | #ink_1 |  | non |
| 180 | `del` | 201r | seg-b3-c16p27-cortina-attributi | deletion | #ink_1 |  | una |
| 181 | `del` | 201r | seg-b3-c16p27-cortina-attributi | correction | #ink_1 |  | o |
| 182 | `del` | 201r | seg-b3-c16p28-niente-trasformatione | deletion | #ink_1 |  |  |
| 183 | `del` | 202r | seg-b3-c16p37-certezza-niente | deletion | #ink_1 |  |  |
| 184 | `del` | 202v | seg-b3-c16p37-certezza-niente | deletion | #ink_1 |  | di |
| 185 | `del` | 207v | seg-b3-c19p4-definizione-amicitia | deletion | #ink_1 |  | super |
| 186 | `del` | 207v | seg-b3-c19p5-definizione-supernaturale | deletion | #ink_1 |  | non |
| 187 | `del` | 208v | seg-b3-c19p11-riepilogo-gradi | deletion | #ink_1 |  | super |
| 188 | `del` | 208v | seg-b3-c19p12-definizione-quiete | deletion | #ink_1 |  | no |
| 189 | `del` | 208v | seg-b3-c19p12-definizione-quiete | deletion | #ink_1 |  | che |
| 190 | `del` | 221r | seg-b3-c24p16-glossa-humanita | deletion | #ink_3-dark |  | G |
| 191 | `del` | 242v | seg-b3-c32p4-unione-vera-croce | deletion | #ink_1 |  | che |
| 192 | `del` | 242v | seg-b3-c32p5-notte-luce | deletion | #ink_1 |  | che |
| 193 | `del` | 246r | seg-b3-c34p1-distinzione-crocifisso | deletion | #ink_1 |  | di Dio |
| 194 | `del` | 246r | seg-b3-c34p1-distinzione-crocifisso | deletion | #ink_1 |  | detta |
| 195 | `del` | 246v | seg-b3-c34p2-principii-lode | deletion | #ink_1 |  | far |
| 196 | `del` | 248v | seg-b3-c34p17-olimpo-altezza | deletion | #ink_1 |  | t |
| 197 | `del` | 257v | seg-b3-c38p9-brama-padre-preghiera | deletion | #ink_1 |  |  |
| 198 | `del` | 258r | seg-b3-c38p13-persecutione-terzapersona | deletion | #ink_1 |  | tanti |
| 199 | `del` | 258r | seg-b3-c38p17-miracolo-supernaturale | deletion | #ink_1 |  | che |
| 200 | `del` | 258v | seg-b3-c38p18-fede-oscurata | deletion | #ink_1 |  |  |
| 201 | `del` | 258v | seg-b3-c38p19-perdita-fede | deletion | #ink_1 |  |  |
| 202 | `del` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | deletion | #ink_1 |  | in |
| 203 | `del` | 261v | seg-b3-c39p19-ricchezza-virtu | deletion | #ink_1 |  | per |
| 204 | `del` | 262r | seg-b3-c39p20-salamandra | deletion | #ink_1 |  | Dio |
| 205 | `del` | 262r | - | deletion | #ink_1 |  | trigesimo |
| 206 | `subst` | 1r | seg-b1-c1p1-miseria-creato |  |  |  |  |
| 207 | `subst` | 14r | seg-b1-c6p5-obedienza-penitenza |  |  |  |  |
| 208 | `subst` | 159v | seg-b3-c2p1-obbedienza-incipit |  |  |  |  |
| 209 | `subst` | 160v | seg-b3-c2p10-linguaggio-oscuro |  |  |  |  |
| 210 | `subst` | 161v | seg-b3-c2p16-silentio-non-parla |  |  |  |  |
| 211 | `subst` | 161v | seg-b3-c2p19-demonio-escluso |  |  |  |  |
| 212 | `subst` | 162r | seg-b3-c3p1-ripugnanza |  |  |  |  |
| 213 | `subst` | 162v | seg-b3-c3p1-ripugnanza |  |  |  |  |
| 214 | `subst` | 162v | seg-b3-c3p1-esortazione |  |  |  |  |
| 215 | `subst` | 163v | seg-b3-c3p7-declaratio-verita |  |  |  |  |
| 216 | `subst` | 163v | seg-b3-c3p7-declaratio-verita |  |  |  |  |
| 217 | `subst` | 165r | seg-b3-c4p5-precisatio-sospensione |  |  |  |  |
| 218 | `subst` | 167r | seg-b3-c5p7-amore-prossimo |  |  |  |  |
| 219 | `subst` | 176v | seg-b3-c8p10-quattroparti |  |  |  |  |
| 220 | `subst` | 193r | seg-b3-c12p2-atteggiare-acquisita |  |  |  |  |
| 221 | `subst` | 193r | seg-b3-c12p2-atteggiare-acquisita |  |  |  |  |
| 222 | `subst` | 201r | seg-b3-c16p27-cortina-attributi |  |  |  |  |
| 223 | `retrace` | 159v | seg-b3-c2p2-fondo-anima |  | #ink_1 | medium | tem |
| 224 | `retrace` | 160v | seg-b3-c2p10-linguaggio-oscuro |  | #ink_1 | medium | è |
| 225 | `retrace` | 163r | seg-b3-c3p4-fondoraccolto |  | #ink_1 | medium | tom |
| 226 | `retrace` | 163r | seg-b3-c3p5-chiarezza |  | #ink_1 | medium | te |
| 227 | `retrace` | 163v | seg-b3-c3p7-declaratio-verita |  | #ink_1 | medium | u |
| 228 | `retrace` | 164r | seg-b3-c3p9-fortezza |  | #ink_1 | medium | e |
| 229 | `retrace` | 164r | seg-b3-c3p11-comunicazione |  | #ink_1 | medium | r |
| 230 | `retrace` | 164v | seg-b3-c3p13-santotio |  | #ink_1 | medium | m |
| 231 | `retrace` | 164v | seg-b3-c3p13-santotio |  | #ink_1 | medium | n |
| 232 | `retrace` | 164v | seg-b3-c3p14-mirabilia |  | #ink_1 | medium | mino |
| 233 | `retrace` | 164v | seg-b3-c4p2-attuale-habituale |  | #ink_1 | medium | l |
| 234 | `retrace` | 165r | seg-b3-c4p3-ineffabilita-labirinto |  | #ink_1 | medium | c |
| 235 | `retrace` | 165r | seg-b3-c4p3-ineffabilita-labirinto |  | #ink_1 | medium | n |
| 236 | `retrace` | 165r | seg-b3-c4p7-nuova-caccia-vecchia |  | #ink_1 | medium | s |
| 237 | `retrace` | 166v | seg-b3-c5p6-cessano-zeli |  | #ink_1 | medium | z |
| 238 | `retrace` | 167v | seg-b3-c5p12-affetti-persi |  | #ink_1 | medium | a |
| 239 | `retrace` | 169r | seg-b3-c6p8-innocenza-guardia |  | #ink_1 |  | b |
| 240 | `retrace` | 170v | seg-b3-c6p17-fede-prattica-guardia |  | #ink_1 |  | l |
| 241 | `retrace` | 170v | seg-b3-c6p20-consumazione-dolce |  | #ink_1 |  | n |
| 242 | `retrace` | 170v | seg-b3-c6p20-consumazione-dolce |  | #ink_1 |  | t |
| 243 | `retrace` | 170v | seg-b3-c6p21-braggia-similitudine |  | #ink_1 |  | p |
| 244 | `retrace` | 170v | seg-b3-c6p21-braggia-similitudine |  | #ink_1 |  | g |
| 245 | `retrace` | 170v | seg-b3-c6p22-fiamma-estasi |  | #ink_1 |  | m |
| 246 | `retrace` | 172v | seg-b3-c6p33-puo-cadere-guardia |  | #ink_1 |  | in |
| 247 | `retrace` | 174r | seg-b3-c7p15-similitudine-omicida |  | #ink_1 |  | n |
| 248 | `retrace` | 174r | seg-b3-c7p15-similitudine-omicida |  | #ink_1 |  | n |
| 249 | `retrace` | 175v | seg-b3-c8p1-secretum |  | #ink_1 | medium | c |
| 250 | `retrace` | 175v | seg-b3-c8p1-secretum |  | #ink_1 | medium | m |
| 251 | `retrace` | 176r | seg-b3-c8p3-morte-vitanuova |  | #ink_1 | medium | m |
| 252 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | r |
| 253 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | m |
| 254 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | t |
| 255 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | n |
| 256 | `retrace` | 176r | seg-b3-c8p6-sensi-sposalitio |  | #ink_1 | medium | nn |
| 257 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | c |
| 258 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | n |
| 259 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | n |
| 260 | `retrace` | 177r | seg-b3-c8p15-lambino |  | #ink_1 | medium | lambino |
| 261 | `retrace` | 177v | seg-b3-c8p19-contatto-gloria |  | #ink_1 | medium | tinuo |
| 262 | `retrace` | 177v | seg-b3-c8p19-contatto-gloria |  | #ink_1 | medium | co |
| 263 | `retrace` | 177v | seg-b3-c8p20-cella-chiarezza |  | #ink_1 | medium | ricittavolo |
| 264 | `retrace` | 177v | seg-b3-c8p20-cella-chiarezza |  | #ink_1 | medium | co |
| 265 | `retrace` | 178r | seg-b3-c8p21-esorto-hore |  | #ink_1 | medium | scu |
| 266 | `retrace` | 197v | seg-b3-c16p6-carne-con-carne |  | #ink_1 |  | c |
| 267 | `retrace` | 198v | seg-b3-c16p15-molte-strade |  | #ink_1 |  | r |
| 268 | `retrace` | 199v | seg-b3-c16p21-mutazione-desiderio |  | #ink_1 |  | m |
| 269 | `retrace` | 199v | seg-b3-c16p21-mutazione-desiderio |  | #ink_1 |  | t |
| 270 | `retrace` | 200v | seg-b3-c16p26-festa-sensi |  | #ink_1 |  | e |
| 271 | `retrace` | 202r | seg-b3-c16p37-certezza-niente |  | #ink_1 |  | e |
| 272 | `retrace` | 219v | seg-b3-c24p2-timore-naturale |  | #ink_1 |  | d |
| 273 | `retrace` | 220v | seg-b3-c24p13-fiducia-abbandono |  | #ink_1 |  | men |
| 274 | `gap` | 3v | seg-b1-c2p14-claustrati-secolari | cancelled |  |  |  |
| 275 | `gap` | 6r | seg-b1-c4p4-adoperarsi-notte | illegible |  |  |  |
| 276 | `gap` | 10v | seg-b1-c5p11-fondamento-castello | illegible |  |  |  |
| 277 | `gap` | 11r | seg-b1-c5p16-non-dar-parere | illegible |  |  |  |
| 278 | `gap` | 12r | seg-b1-c5p31-parola-ingioriosa | illegible |  |  |  |
| 279 | `gap` | 12r | seg-b1-c5p31-parola-ingioriosa | illegible |  |  |  |
| 280 | `gap` | 12r | seg-b1-c5p33-finta-humilta | illegible |  |  |  |
| 281 | `gap` | 12v | seg-b1-c5p38-humilta-vera-quiete | illegible |  |  |  |
| 282 | `gap` | 12v | seg-b1-c5p41-rimedi-padre | illegible |  |  |  |
| 283 | `gap` | 13v | seg-b1-c5p61-comperatione-fine | illegible |  |  |  |
| 284 | `gap` | 14r | seg-b1-c6p4-desiderio-sudita | illegible |  |  |  |
| 285 | `gap` | 21v | seg-b1-c11p28-amor-proprio-cella | illegible |  |  |  |
| 286 | `gap` | 23r | seg-b1-c11p58-carita-cura | hole |  |  |  |
| 287 | `gap` | 145v | seg-b2-c21p9-resta-il-male | illegible |  |  |  |
| 288 | `gap` | 152v | seg-b2-c21p36-protesta | illegible |  |  |  |
| 289 | `gap` | 159r | seg-b3-c1p10-unione-velata | illegible |  |  |  |
| 290 | `gap` | 159r | - | hole |  |  |  |
| 291 | `gap` | 160r | seg-b3-c2p6-differenza-raccoglimento | illegible |  |  |  |
| 292 | `gap` | 161r | seg-b3-c2p13-castellano-secreto | illegible |  |  |  |
| 293 | `gap` | 161r | seg-b3-c2p15-comunicazione-diretta | illegible |  |  |  |
| 294 | `gap` | 162v | seg-b3-c3p1-santamadre | hole |  |  |  |
| 295 | `gap` | 163r | seg-b3-c3p5-propriastima | hole |  |  |  |
| 296 | `gap` | 163v | seg-b3-c3p7-statuette | hole |  |  |  |
| 297 | `gap` | 163v | seg-b3-c3p7-magnificar | hole |  |  |  |
| 298 | `gap` | 164r | seg-b3-c3p12-linguaggio | illegible |  |  |  |
| 299 | `gap` | 164v | seg-b3-c3p14-mirabilia | hole |  |  |  |
| 300 | `gap` | 164v | seg-b3-c3p14-mirabilia | hole |  |  |  |
| 301 | `gap` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  |  |  |
| 302 | `gap` | 168r | seg-b3-c6p3-morire-spogliarsi | illegible |  |  |  |
| 303 | `gap` | 168r | seg-b3-c6p4-fomite-peccato | hole |  |  |  |
| 304 | `gap` | 169r | seg-b3-c6p8-innocenza-guardia | illegible |  |  |  |
| 305 | `gap` | 169r | seg-b3-c6p8-innocenza-guardia | illegible |  |  |  |
| 306 | `gap` | 169r | seg-b3-c6p8b-mondo-beati | illegible |  |  |  |
| 307 | `gap` | 169r | seg-b3-c6p9-discernimento-guardia | illegible |  |  |  |
| 308 | `gap` | 169r | seg-b3-c6p9-discernimento-guardia | illegible |  |  |  |
| 309 | `gap` | 170r | seg-b3-c6p15-adamo-guardia | hole |  |  |  |
| 310 | `gap` | 170r | seg-b3-c6p15-adamo-guardia | illegible |  |  |  |
| 311 | `gap` | 170v | seg-b3-c6p17-fede-prattica-guardia | illegible |  |  |  |
| 312 | `gap` | 170v | seg-b3-c6p21-braggia-similitudine | illegible |  |  |  |
| 313 | `gap` | 171v | seg-b3-c6p26-esposti-guardia | illegible |  |  |  |
| 314 | `gap` | 177v | seg-b3-c8p18-bocca-sostanza | hole |  |  |  |
| 315 | `gap` | 178r | seg-b3-c8p21-esorto-hore | illegible |  |  |  |
| 316 | `gap` | 179r | seg-b3-c8p25-estremi-sole | illegible |  |  |  |
| 317 | `gap` | 179r | seg-b3-c8p25-propria-stima | illegible |  |  |  |
| 318 | `gap` | 182v | seg-b3-c10p7-precisazione-perseveranza | illegible |  |  |  |
| 319 | `gap` | 182v | seg-b3-c10p7-precisazione-perseveranza | illegible |  |  |  |
| 320 | `gap` | 183r | seg-b3-c10p8-riequilibrio-fatica | illegible |  |  |  |
| 321 | `gap` | 193r | seg-b3-c12p4-addormentarsi-amato | illegible |  |  |  |
| 322 | `gap` | 195v | seg-b3-c14p6-ombra-certezza | illegible |  |  |  |
| 323 | `gap` | 198v | seg-b3-c16p13-esperienza-propria | hole |  |  |  |
| 324 | `gap` | 201r | seg-b3-c16p28-niente-trasformatione | illegible |  |  |  |
| 325 | `gap` | 202r | seg-b3-c16p37-certezza-niente | illegible |  |  |  |
| 326 | `gap` | 202v | seg-b3-c16p39-capi-eresia | illegible |  |  |  |
| 327 | `gap` | 221r | seg-b3-c24p16-glossa-humanita | hole |  |  |  |
| 328 | `gap` | 246v | seg-b3-c34p3-identita-distinte | hole |  |  |  |
| 329 | `gap` | 248v | seg-b3-c34p17-olimpo-altezza | illegible |  |  |  |
| 330 | `gap` | 257v | seg-b3-c38p9-brama-padre-preghiera | illegible |  |  |  |
| 331 | `gap` | 258v | seg-b3-c38p18-fede-oscurata | illegible |  |  |  |
| 332 | `gap` | 261r | seg-b3-c39p16-annichilazione-insensibile | hole |  |  |  |
| 333 | `gap` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  |  |  |
| 334 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 335 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 336 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 337 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 338 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 339 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 340 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 341 | `unclear` | 168r | seg-b3-c6p4-fomite-peccato | illegible |  |  | st |
| 342 | `unclear` | 172v | seg-b3-c6p33-puo-cadere-guardia | illegible |  |  | ch |
| 343 | `unclear` | 174r | seg-b3-c7p14-precisazione-impossibilita-peccato | illegible |  |  | P |
| 344 | `unclear` | 174v | seg-b3-c7p17-glossa-fortezza-timore | illegible |  |  | lacciuto |
| 345 | `unclear` | 219r | - | stain |  |  | emita |
| 346 | `unclear` | 258v | seg-b3-c38p19-perdita-fede | stain |  |  | no |
| 347 | `supplied` | 3r | seg-b1-c2p6-nemico-demonio | hole |  | high | r |
| 348 | `supplied` | 3r | seg-b1-c2p7-tre-nemici | hole |  | high | n |
| 349 | `supplied` | 3v | seg-b1-c2p8-citta-assediata | hole |  | high | ste |
| 350 | `supplied` | 6v | seg-b1-c4p15-notte-necessaria | hole |  | high | ra |
| 351 | `supplied` | 7v | seg-b1-c4p26-prima-purga-dura | hole |  | high | p |
| 352 | `supplied` | 8r | seg-b1-c4p32-merito-bandiera | hole |  | high | p |
| 353 | `supplied` | 9r | seg-b1-c4p47-san-paolo-vocatione | hole |  | high | co |
| 354 | `supplied` | 9v | seg-b1-c4p55-temer-occasione | hole |  | high | ch |
| 355 | `supplied` | 10r | seg-b1-c5p1-metafora-fondamento | hole |  | high | lo |
| 356 | `supplied` | 10r | seg-b1-c5p3-cristo-peccatori | hole |  | high | u |
| 357 | `supplied` | 10r | seg-b1-c5p3-cristo-peccatori | hole |  | high | m |
| 358 | `supplied` | 10v | seg-b1-c5p3-cristo-peccatori | hole |  | medium | i |
| 359 | `supplied` | 10v | seg-b1-c5p11-fondamento-castello | hole |  | high | nto |
| 360 | `supplied` | 10v | seg-b1-c5p13-esterno-interno | hole |  | high | qu |
| 361 | `supplied` | 11r | seg-b1-c5p19-mortificar-passioni | hole |  | high | re |
| 362 | `supplied` | 11r | seg-b1-c5p20-anime-principianti | hole |  | high | o f |
| 363 | `supplied` | 11v | seg-b1-c5p26-rammarico-quiete | hole |  | high | l |
| 364 | `supplied` | 11v | seg-b1-c5p28-distacco-spirito | hole |  | high | i |
| 365 | `supplied` | 12r | seg-b1-c5p28-distacco-spirito | omitted |  | high | ma |
| 366 | `supplied` | 12r | seg-b1-c5p33-finta-humilta | hole |  | high | bil |
| 367 | `supplied` | 12v | seg-b1-c5p41-rimedi-padre | hole |  | high | op |
| 368 | `supplied` | 13r | seg-b1-c5p49-humilta-contrario | hole |  | high | m |
| 369 | `supplied` | 13r | seg-b1-c5p51-voltare-mondo | hole |  | high | a |
| 370 | `supplied` | 13v | seg-b1-c5p51-voltare-mondo | hole |  | high | à l' |
| 371 | `supplied` | 14r | seg-b1-c6p5-obedienza-penitenza | hole |  | high | l |
| 372 | `supplied` | 14r | seg-b1-c6p8-vite-santi | hole |  | high | d |
| 373 | `supplied` | 14v | seg-b1-c6p16-approfittate-intelletto | hole |  | high | i |
| 374 | `supplied` | 15r | seg-b1-c6p18-conclusione | omitted |  | high | t |
| 375 | `supplied` | 20r | seg-b1-c11p3-fatiche-niente | hole |  | high | qui |
| 376 | `supplied` | 20v | seg-b1-c11p13-mondo-schernisce | hole |  | high | lto |
| 377 | `supplied` | 20v | seg-b1-c11p15-parole-aspre | hole |  | high | m |
| 378 | `supplied` | 20v | seg-b1-c11p15-parole-aspre | hole |  | high | l |
| 379 | `supplied` | 21r | seg-b1-c11p23-ripugnanza-merito | hole |  | high | li d |
| 380 | `supplied` | 21v | seg-b1-c11p23-ripugnanza-merito | hole |  | high | l |
| 381 | `supplied` | 21v | seg-b1-c11p30-obedienza-toglie | hole |  | high | gli |
| 382 | `supplied` | 22r | seg-b1-c11p42-frutti-fanciulli | hole |  | high | al |
| 383 | `supplied` | 22v | seg-b1-c11p50-contadino-diligente | hole |  | high | r |
| 384 | `supplied` | 23r | seg-b1-c11p56-principianti-forze | hole |  | high | co |
| 385 | `supplied` | 23r | seg-b1-c11p58-carita-cura | hole |  | medium | l |
| 386 | `supplied` | 23r | seg-b1-c11p58-carita-cura | hole |  | high | tra |
| 387 | `supplied` | 23v | seg-b1-c11p64-cieca-obedienza | hole |  | high | e |
| 388 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | p |
| 389 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | i e |
| 390 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | a co |
| 391 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | d h |
| 392 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | e |
| 393 | `supplied` | 66v | seg-b2-c2p9-secretum | stain |  | medium | i |
| 394 | `supplied` | 70v | seg-b2-c3p8-proibir-lettura | omitted |  | medium | darà questo |
| 395 | `supplied` | 71v | seg-b2-c3p15-non-humore | omitted |  | high | ta |
| 396 | `supplied` | 73v | seg-b2-c4p8-enumerazione-sensi | stain |  | medium | ro |
| 397 | `supplied` | 75r | seg-b2-c5p4-liberta-quiete | omitted |  | medium | a |
| 398 | `supplied` | 75r | seg-b2-c5p4-liberta-quiete | omitted |  | medium | n |
| 399 | `supplied` | 75r | seg-b2-c5p5-timor-di-dio | omitted |  | medium | s |
| 400 | `supplied` | 75v | seg-b2-c5p8-dispositione-sponsale | stain |  | medium | qua |
| 401 | `supplied` | 80v | seg-b2-c7p1-raccoglimento-quiete | editorial |  | medium | isc |
| 402 | `supplied` | 81v | seg-b2-c7p4-sameritana | stain |  | medium | ia |
| 403 | `supplied` | 82r | seg-b2-c7p10-sensi-non-persi | stain |  | medium | ora |
| 404 | `supplied` | 82v | seg-b2-c7p10-volonta-fragilta | editorial |  | medium | con |
| 405 | `supplied` | 83r | seg-b2-c7p17-volonta-opera | editorial |  | medium | a |
| 406 | `supplied` | 84r | seg-b2-c7p21-terza-sospensione | editorial |  | medium | o |
| 407 | `supplied` | 86r | seg-b2-c7p35-effetti-falsi | editorial |  | medium | a |
| 408 | `supplied` | 88r | seg-b2-c8p3-abbandono-corpo | stain |  | high | e |
| 409 | `supplied` | 92r | seg-b2-c8p13-unione-attuale | stain |  | high | ua |
| 410 | `supplied` | 94v | seg-b2-c8p17-uscita-effetti | hole |  | high | to |
| 411 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | 'a |
| 412 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | io |
| 413 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | ge |
| 414 | `supplied` | 108r | seg-b2-c9p32-chiusa-bassello | damage |  | high | co |
| 415 | `supplied` | 108r | seg-b2-c9p32-chiusa-bassello | damage |  | high | utt |
| 416 | `supplied` | 108v | seg-b2-c10p4-horto-aura | damage |  | medium | i |
| 417 | `supplied` | 137v | - | heading-omitted |  | high | Capitolo vigesimo |
| 418 | `supplied` | 137v | seg-b2-c20p3-artefice-fuoco | damage |  | medium | e |
| 419 | `supplied` | 138r | seg-b2-c20p4-attonita-assorbita | damage |  | medium | sì |
| 420 | `supplied` | 138v | seg-b2-c20p8-alligirimenti | damage |  | medium | nd |
| 421 | `supplied` | 139r | seg-b2-c20p12-principi-sollievi | damage |  | medium | orti |
| 422 | `supplied` | 139v | seg-b2-c20p18-scoltore-statua | damage |  | medium | bel |
| 423 | `supplied` | 140r | seg-b2-c20p24-abbandono-unione | damage |  | medium | poi |
| 424 | `supplied` | 141v | seg-b2-c20p39-olio-balsami | damage |  | medium | d |
| 425 | `supplied` | 142r | seg-b2-c20p42-disciplina | damage |  | medium | ua |
| 426 | `supplied` | 143r | seg-b2-c21p1-artefice-fuoco | hole |  | medium | r |
| 427 | `supplied` | 144r | seg-b2-c21p4-serrate-porte | hole |  | medium | a |
| 428 | `supplied` | 144r | seg-b2-c21p4-serrate-porte | hole |  | medium | sì |
| 429 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | fic |
| 430 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | s |
| 431 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | c |
| 432 | `supplied` | 145r | seg-b2-c21p6-tre-notti | hole |  | medium | rt |
| 433 | `supplied` | 145v | seg-b2-c21p8-purga-passioni | damage |  | medium | delli sensi |
| 434 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | tre |
| 435 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | damage |  | low | supeditate |
| 436 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | d |
| 437 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | per |
| 438 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | art |
| 439 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | l |
| 440 | `supplied` | 146r | seg-b2-c21p11-iam-hiems | hole |  | medium | er |
| 441 | `supplied` | 147r | seg-b2-c21p14-statua-legno | hole |  | medium | r |
| 442 | `supplied` | 147v | seg-b2-c21p16-purga-lunga | hole |  | medium | D |
| 443 | `supplied` | 149r | seg-b2-c21p21-torniamo-patire | hole |  | medium | in |
| 444 | `supplied` | 149v | seg-b2-c21p23-tentazioni-scrupoli | hole |  | medium | ca |
| 445 | `supplied` | 151v | seg-b2-c21p31-contadino-prencipe | hole |  | medium | sa |
| 446 | `supplied` | 152r | seg-b2-c21p33-abbandono-naturale | hole |  | medium | l |
| 447 | `supplied` | 159r | - | hole |  | medium | e |
| 448 | `supplied` | 160r | seg-b3-c2p5-sposo-quiete | hole |  | medium | e |
| 449 | `supplied` | 160v | seg-b3-c2p12-castello-fondo | hole |  | medium | u |
| 450 | `supplied` | 161r | seg-b3-c2p13-castellano-secreto | hole |  | medium | e |
| 451 | `supplied` | 161v | seg-b3-c2p18-pace-continua | hole |  | medium | io |
| 452 | `supplied` | 162r | seg-b3-c2p20-autonomia-direttore | hole |  | medium | a |
| 453 | `supplied` | 162v | seg-b3-c3p1-santamadre | hole |  | medium | i |
| 454 | `supplied` | 163r | seg-b3-c3p5-propriastima | hole |  | medium | nt |
| 455 | `supplied` | 163v | seg-b3-c3p7-statuette | hole |  | medium | a |
| 456 | `supplied` | 163v | seg-b3-c3p7-magnificar | hole |  | medium | i |
| 457 | `supplied` | 164v | seg-b3-c3p14-mirabilia | hole |  | medium | modo |
| 458 | `supplied` | 164v | seg-b3-c3p14-mirabilia | hole |  | medium | arse |
| 459 | `supplied` | 165r | seg-b3-c4p8-conclusio | hole |  | medium | à |
| 460 | `supplied` | 166v | seg-b3-c5p6-non-capace-pena | hole |  | medium | e |
| 461 | `supplied` | 167r | seg-b3-c5p7-amore-prossimo | hole |  | medium | i |
| 462 | `supplied` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  | medium | e |
| 463 | `supplied` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  | medium | o |
| 464 | `supplied` | 169r | seg-b3-c6p8-innocenza-guardia | hole |  | high | e |
| 465 | `supplied` | 169r | seg-b3-c6p10-impassibilita-guardia | hole |  | high | a |
| 466 | `supplied` | 169r | seg-b3-c6p10-impassibilita-guardia | hole |  | high | n |
| 467 | `supplied` | 170r | seg-b3-c6p15-adamo-guardia | hole |  | high | à |
| 468 | `supplied` | 170r | seg-b3-c6p15-adamo-guardia | hole |  | high | a |
| 469 | `supplied` | 170v | seg-b3-c6p19-amor-sensibile-antitesi | stain |  | medium | n |
| 470 | `supplied` | 170v | seg-b3-c6p19-amor-sensibile-antitesi | hole |  | medium | ano |
| 471 | `supplied` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | hole |  | medium | s |
| 472 | `supplied` | 174v | seg-b3-c7p17-glossa-fortezza-timore | hole |  | low | deve temere |
| 473 | `supplied` | 175v | seg-b3-c8p2-roma | hole |  | medium | v |
| 474 | `supplied` | 177r | seg-b3-c8p15-lambino | hole |  | medium | a |
| 475 | `supplied` | 177v | seg-b3-c8p18-bocca-sostanza | hole |  | medium | a |
| 476 | `supplied` | 179r | seg-b3-c8p27-continua-oratione | hole |  | medium | oratione |
| 477 | `supplied` | 197r | seg-b3-c16p3-distinzione-unione | hole |  | medium | c |
| 478 | `supplied` | 200r | seg-b3-c16p25-allegoria-re | hole |  | medium | ret |
| 479 | `supplied` | 200r | seg-b3-c16p25-allegoria-re | hole |  | medium | n |
| 480 | `supplied` | 201r | seg-b3-c16p31-impossibile-cadere | hole |  | medium | a |
| 481 | `supplied` | 201r | seg-b3-c16p31-impossibile-cadere | hole |  | medium | P |
| 482 | `supplied` | 207r | seg-b3-c19p3-precisazione-gratia | hole |  | medium | e |
| 483 | `supplied` | 207r | seg-b3-c19p3-precisazione-gratia | hole |  | medium | Anch |
| 484 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | ra |
| 485 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | e |
| 486 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | ass |
| 487 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | g |
| 488 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | c |
| 489 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | re |
| 490 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | sa |
| 491 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | rl |
| 492 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | iù |
| 493 | `supplied` | 209v | seg-b3-c19p22-partecipazione-corpo | hole |  | medium | me |
| 494 | `supplied` | 219r | - | hole |  | medium | enta |
| 495 | `supplied` | 220v | seg-b3-c24p10-distinzione-interni | hole |  | medium | cu |
| 496 | `supplied` | 220v | seg-b3-c24p12-abbandono-padre | hole |  | medium | n |
| 497 | `supplied` | 220v | seg-b3-c24p14-critica-padri | hole |  | medium | c |
| 498 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | esse |
| 499 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | nza |
| 500 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | star |
| 501 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | medium | o pare |
| 502 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | e |
| 503 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | r |
| 504 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | r |
| 505 | `supplied` | 242r | seg-b3-c32p2-incognito-ineffabile | hole |  | high | a |
| 506 | `supplied` | 242v | seg-b3-c32p2-incognito-ineffabile | hole |  | high | v |
| 507 | `supplied` | 242v | seg-b3-c32p3-trasformazione-crocifisso | hole |  | high | l |
| 508 | `supplied` | 242v | seg-b3-c32p5-notte-luce | hole |  | high | in |
| 509 | `supplied` | 242v | seg-b3-c32p5-notte-luce | hole |  | high | è |
| 510 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | croci |
| 511 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | sì co |
| 512 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | li |
| 513 | `supplied` | 246v | seg-b3-c34p3-identita-distinte | hole |  | high | ù |
| 514 | `supplied` | 247r | seg-b3-c34p7-effetti-taciuti | hole |  | high | ivon |
| 515 | `supplied` | 247r | seg-b3-c34p7-effetti-taciuti | hole |  | high | no |
| 516 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | che |
| 517 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | a |
| 518 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | icco |
| 519 | `supplied` | 248r | seg-b3-c34p13-tentatione-agostino | hole |  | high | i |
| 520 | `supplied` | 248v | seg-b3-c34p18-silentio-comparazione | hole |  | high | ne |
| 521 | `supplied` | 248v | seg-b3-c34p18-silentio-comparazione | stain |  | medium | e |
| 522 | `supplied` | 256v | seg-b3-c38p4-aridita-continua | hole |  | high | vo |
| 523 | `supplied` | 257r | seg-b3-c38p8-discernimento-brama | hole |  | high | ti |
| 524 | `supplied` | 257v | seg-b3-c38p10-tantalo | hole |  | high | i |
| 525 | `supplied` | 257v | seg-b3-c38p10-tantalo | hole |  | high | dre |
| 526 | `supplied` | 257v | seg-b3-c38p11-benevolenza-honore | hole |  | high | he |
| 527 | `supplied` | 257v | seg-b3-c38p13-persecutione-terzapersona | hole |  | high | ar |
| 528 | `supplied` | 257v | seg-b3-c38p13-persecutione-terzapersona | hole |  | high | re |
| 529 | `supplied` | 259r | seg-b3-c39p4-deificatione-imagine | hole |  | high | ic |
| 530 | `supplied` | 259v | seg-b3-c39p5-precisazione-matrimonio | hole |  | medium | perita |
| 531 | `supplied` | 260r | seg-b3-c39p12b-veemenza | hole |  | medium | tro si |
| 532 | `supplied` | 260r | seg-b3-c39p12b-veemenza | hole |  | medium | dal |
| 533 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | stain |  | medium | re |
| 534 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d |
| 535 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d in |
| 536 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d a |
| 537 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | in |
| 538 | `supplied` | 261r | seg-b3-c39p13-silentio-annientamento | hole |  | high | nel |
| 539 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | rtù |
| 540 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | st' |
| 541 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | é |
| 542 | `supplied` | 262r | seg-b3-c39p20-salamandra | hole |  | medium | tan |
| 543 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | p |
| 544 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | ti |
| 545 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | pro |
| 546 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | ità |
| 547 | `supplied` | 262v | seg-b3-c40p2-cella-intima | hole |  | medium | t |
| 548 | `supplied` | 262v | seg-b3-c40p3-sonno-corpo | hole |  | medium | ugiato |
| 549 | `supplied` | 262v | seg-b3-c40p3-sonno-corpo | hole |  | medium | ett |
| 550 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | a |
| 551 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | s |
| 552 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | a |
| 553 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | ho |
