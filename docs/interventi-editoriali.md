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
| `add` | 166 | 166 | 32 |
| `del` | 179 | 179 | 7 |
| `subst` | 31 | 0 | 0 |
| `retrace` | 73 | 73 | 55 |
| `gap` | 73 | 0 | 0 |
| `unclear` | 7 | 0 | 0 |
| `supplied` | 207 | 0 | 207 |

### 1.1 Dettaglio dei valori

| attributo | valori (conteggio) |
|---|---|
| `del/@type` | `correction` (35) · `deletion` (130) |
| `del/@rend` | `strikethrough` (145) |
| `del/@place` | `inline` (154) · `supralinear` (1) |
| `add/@type` | `addition` (8) · `substitution` (33) |
| `add/@place` | `infralinear` (2) · `inline` (30) · `margin` (3) · `margin-bottom` (1) · `margin-left` (16) · `margin-right` (20) · `supralinear` (86) |
| `gap/@reason` | `cancelled` (1) · `hole` (24) · `illegible` (48) |
| `gap/@unit` | `char` (64) · `chars` (2) · `word` (7) |
| `supplied/@reason` | `damage` (13) · `editorial` (5) · `heading-omitted` (1) · `hole` (168) · `illegible` (3) · `omitted` (7) · `stain` (10) |
| `retrace/@hand` | `#ink_1` (73) |
| `retrace/@cert` | `low` (22) · `medium` (33) |

## 2. Controlli di coerenza

**Nessun rilievo.** Coerente con la policy dichiarata: nessun `choice` (normalizzazione silenziosa), ogni `supplied` con `@resp`+`@cert`, ogni `subst` = `add`+`del`.

## 3. Appendice · dettaglio per-istanza

*Una riga per intervento, in ordine di documento; `carta` = ultimo `pb` precedente, `seg` = segmento contenitore. Ordine deterministico: i diff mostrano esattamente cosa cambia.*

| # | elemento | carta | seg | tipo/valore | mano | cert | testo |
|---:|---|---|---|---|---|---|---|
| 1 | `add` | 1r | seg-b1-c1p1-miseria-creato | substitution | #ink_1 | low | quante |
| 2 | `add` | 9r | seg-b1-c4p47-san-paolo-vocatione | addition | #ink_2 | medium | Domine, quid vis me facere? |
| 3 | `add` | 11v | seg-b1-c5p23-conformita-volere | addition | #ink_1 |  | da esser |
| 4 | `add` | 12v | seg-b1-c5p37-humilta-demonio | addition | #ink_1 |  | certa |
| 5 | `add` | 12v | seg-b1-c5p38-humilta-vera-quiete | addition | #ink_1 |  | è vera |
| 6 | `add` | 13v | seg-b1-c5p59-schiava-esempio | addition | #ink_1 |  | sono |
| 7 | `add` | 14r | seg-b1-c6p5-obedienza-penitenza | addition | #ink_1 |  | obedienza |
| 8 | `add` | 21r | seg-b1-c11p22-demonio-affatica | supralinear | #ink_1 |  | sa |
| 9 | `add` | 21v | seg-b1-c11p28-amor-proprio-cella | addition | #ink_1 |  | più piccole |
| 10 | `add` | 23r | seg-b1-c11p58-carita-cura | addition | #ink_1 |  |  |
| 11 | `add` | 64r | seg-b2-c2p1-definizione-acquisita | margin-left | #ink_1 | low | cioè non sta l'intelletto in |
| 12 | `add` | 64v | seg-b2-c2p2-secca | supralinear | #ink_1 |  | interna |
| 13 | `add` | 65r | seg-b2-c2p3-guardia-timore | margin-left | #ink_1 |  | natura |
| 14 | `add` | 65v | seg-b2-c2p5-fanciulli | supralinear | #ink_1 |  | a |
| 15 | `add` | 68r | seg-b2-c2p13-demonio-discernimento | margin-left | #ink_1 |  | q |
| 16 | `add` | 68r | seg-b2-c2p13-demonio-discernimento | supralinear | #ink_1 |  | ue |
| 17 | `add` | 69r | seg-b2-c3p1-svezzamento | substitution | #ink_1 |  | cioè |
| 18 | `add` | 69r | seg-b2-c3p1-castello-segni | supralinear | #ink_2 | medium | ar |
| 19 | `add` | 70v | seg-b2-c3p7-cieca-eccezione | supralinear | #ink_1 |  | no |
| 20 | `add` | 70v | seg-b2-c3p8-proibir-lettura | margin-left | #ink_2 | medium | di legere libri, e discorrere con qualch |
| 21 | `add` | 70v | seg-b2-c3p9-cieca-sole | margin-right | #ink_2 | medium | di lege |
| 22 | `add` | 71v | seg-b2-c3p14-restrizione-assorbimento | margin-left | #ink_1 | low | intendo dire che perde queste affettioni |
| 23 | `add` | 74v | seg-b2-c4p16-appoggi-fede | supralinear | #ink_1 |  | ma |
| 24 | `add` | 75r | seg-b2-c5p5-timor-di-dio | margin-right | #ink_1 | low | non intendo circa il timor di |
| 25 | `add` | 85v | seg-b2-c7p33-certezza-salvatione | supralinear | #ink_1 |  | intervallo di |
| 26 | `add` | 86r | seg-b2-c7p35-effetti-falsi | margin-right | #ink_1 |  | medesimo |
| 27 | `add` | 86r | seg-b2-c7p35-effetti-falsi | supralinear | #ink_1 |  | Demonio |
| 28 | `add` | 87r | seg-b2-c7p39-guide-ignoranti | margin-right | #ink_1 |  | di |
| 29 | `add` | 87r | seg-b2-c7p39-guide-ignoranti | inline | #ink_1 |  | no |
| 30 | `add` | 87r | seg-b2-c7p39-guide-ignoranti | supralinear | #ink_1 |  | e |
| 31 | `add` | 87r | seg-b2-c7p39-guide-ignoranti | margin-right | #ink_1 |  | devertita |
| 32 | `add` | 88r | seg-b2-c8p3-abbandono-corpo | substitution | #ink_1 |  | dice |
| 33 | `add` | 88r | seg-b2-c8p3-abbandono-corpo | substitution | #ink_1 |  | e |
| 34 | `add` | 88v | seg-b2-c8p4-difesa-camino | margin-right | #ink_2 | medium | non |
| 35 | `add` | 88v | seg-b2-c8p4-difesa-camino | supralinear | #ink_1 |  | son |
| 36 | `add` | 89v | seg-b2-c8p7-torrente-tazza | substitution | #ink_1 |  | era |
| 37 | `add` | 90r | seg-b2-c8p8-dotta-ignorante | supralinear | #ink_1 |  | è |
| 38 | `add` | 91r | seg-b2-c8p10-tocco-sposalitio | supralinear | #ink_1 |  | come |
| 39 | `add` | 91v | seg-b2-c8p11-cella-sponsale | supralinear | #ink_1 |  | un |
| 40 | `add` | 92r | seg-b2-c8p14-potenze-sensi | margin-right | #ink_1 |  | potenze |
| 41 | `add` | 94v | seg-b2-c8p17-uscita-effetti | margin-right | #ink_1 |  | pazzia |
| 42 | `add` | 95r | seg-b2-c8p18-certezza-stato | inline | #ink_1 |  | in |
| 43 | `add` | 95v | seg-b2-c8p20-santa-superbia | substitution | #ink_1 |  | e |
| 44 | `add` | 95v | seg-b2-c8p20-santa-superbia | substitution | #ink_1 |  | stima |
| 45 | `add` | 98r | seg-b2-c8p26-virtu-infuse | supralinear | #ink_1 |  | è |
| 46 | `add` | 99r | seg-b2-c8p28-miseria-mondo | substitution | #ink_3-dark | medium | honore |
| 47 | `add` | 100v | seg-b2-c8p34-pastorale-otio | margin-left | #ink_1 |  | che |
| 48 | `add` | 102v | seg-b2-c8p39-contemplatione-acquisita | supralinear | #ink_1 |  | ne |
| 49 | `add` | 103r | seg-b2-c8p39-contemplatione-acquisita | supralinear | #ink_1 |  | cossì |
| 50 | `add` | 103r | seg-b2-c8p40-centro-castello | supralinear | #ink_1 |  |  |
| 51 | `add` | 104r | seg-b2-c9p7-aridita | margin-left | #ink_1 |  | e |
| 52 | `add` | 109r | seg-b2-c10p9-visite-sposo | supralinear | #ink_1 |  | mo |
| 53 | `add` | 110r | seg-b2-c10p14-demonio-scoperto | supralinear | #ink_1 |  | non |
| 54 | `add` | 110v | seg-b2-c10p14-demonio-scoperto | supralinear | #ink_1 |  | con |
| 55 | `add` | 110v | seg-b2-c10p14-demonio-scoperto | supralinear | #ink_1 |  |  |
| 56 | `add` | 111r | seg-b2-c10p16-parole-astitit | supralinear | #ink_1 |  | fa |
| 57 | `add` | 137v | seg-b2-c20p4-attonita-assorbita | margin-right | #ink_1 |  | detto |
| 58 | `add` | 138r | seg-b2-c20p4-attonita-assorbita | supralinear | #ink_1 |  | ve |
| 59 | `add` | 138r | seg-b2-c20p6-fatica-salti | supralinear | #ink_1 |  | certa fatica |
| 60 | `add` | 138r | seg-b2-c20p6-fatica-salti | substitution | #ink_1 |  | fa |
| 61 | `add` | 139r | seg-b2-c20p13-tempesta-navicella | supralinear | #ink_1 |  | no |
| 62 | `add` | 139r | seg-b2-c20p13-tempesta-navicella | supralinear | #ink_3-dark | medium | isi |
| 63 | `add` | 139v | seg-b2-c20p19-statua-fatighe | supralinear | #ink_1 |  | non è |
| 64 | `add` | 139v | seg-b2-c20p19-statua-fatighe | supralinear | #ink_1 |  |  |
| 65 | `add` | 140r | seg-b2-c20p20-silentio-serrate | supralinear | #ink_1 |  |  |
| 66 | `add` | 140v | seg-b2-c20p28-penna-obedienza | supralinear | #ink_1 |  | che |
| 67 | `add` | 141r | seg-b2-c20p35-natura-fiacca | supralinear | #ink_1 |  | in |
| 68 | `add` | 141v | seg-b2-c20p37-sollievo-nonlasciata | inline | #ink_3-dark |  | di |
| 69 | `add` | 142r | seg-b2-c20p41-inverno-sereno | substitution | #ink_1 |  | patire |
| 70 | `add` | 142v | seg-b2-c20p45-contemplatione | substitution | #ink_3-dark | medium | ste |
| 71 | `add` | 143r | seg-b2-c20p52-arco-noe | supralinear | #ink_1 |  | e |
| 72 | `add` | 143v | seg-b2-c21p1-artefice-fuoco | supralinear | #ink_1 |  | e |
| 73 | `add` | 144r | seg-b2-c21p4-serrate-porte | supralinear | #ink_3-dark | medium | siete |
| 74 | `add` | 144r | seg-b2-c21p4-serrate-porte | margin-right | #ink_1 |  | sa |
| 75 | `add` | 144r | seg-b2-c21p4-serrate-porte | substitution | #ink_3-dark | medium | pene |
| 76 | `add` | 144v | seg-b2-c21p6-tre-notti | supralinear | #ink_1 |  | in |
| 77 | `add` | 144v | seg-b2-c21p6-tre-notti | substitution | #ink_1 |  | mol |
| 78 | `add` | 145v | seg-b2-c21p9-resta-il-male | margin | #ink_2 | medium | non però si può dire che venghino a mori |
| 79 | `add` | 146r | seg-b2-c21p10-quattro-passioni | margin | #ink_3-dark | medium | Mi dichiaro però che resta nell'anima pa |
| 80 | `add` | 146v | seg-b2-c21p11-iam-hiems | margin-right | #ink_3-dark |  | havere |
| 81 | `add` | 147v | seg-b2-c21p15-buon-segno | substitution | #ink_1 |  | o |
| 82 | `add` | 147v | seg-b2-c21p15-buon-segno | supralinear | #ink_1 |  | ne |
| 83 | `add` | 149v | seg-b2-c21p22-dui-venti | inline | #ink_3-dark |  | ne |
| 84 | `add` | 150v | seg-b2-c21p26-moribondo | supralinear | #ink_1 |  | dato |
| 85 | `add` | 151v | seg-b2-c21p31-contadino-prencipe | supralinear | #ink_1 |  | per |
| 86 | `add` | 151v | seg-b2-c21p31-contadino-prencipe | substitution | #ink_3-dark | medium | a |
| 87 | `add` | 152r | seg-b2-c21p32-ferita-desiderio | supralinear | #ink_1 |  | e |
| 88 | `add` | 152r | seg-b2-c21p33-abbandono-naturale | inline | #ink_3-dark |  | al |
| 89 | `add` | 152v | seg-b2-c21p36-protesta | inline | #ink_3-dark | medium | Qui faccio una protesta, ed è che tutti  |
| 90 | `add` | 158r | seg-b3-pro-p1-incapacitas | substitution | #ink_1 |  | i |
| 91 | `add` | 158v | seg-b3-c1p4-pace2 | substitution | #ink_1 |  | e |
| 92 | `add` | 158v | seg-b3-c1p7-viaggio | substitution | #ink_1 |  | e |
| 93 | `add` | 159v | seg-b3-c2p1-obbedienza-incipit | substitution | #ink_1 |  | a |
| 94 | `add` | 159v | seg-b3-c2p3-comparatione-teresa | supralinear | #ink_3-dark | medium | r |
| 95 | `add` | 160v | seg-b3-c2p10-linguaggio-oscuro | substitution | #ink_1 |  | i |
| 96 | `add` | 161v | seg-b3-c2p16-silentio-non-parla | substitution | #ink_1 |  | i |
| 97 | `add` | 161v | seg-b3-c2p19-demonio-escluso | substitution | #ink_1 |  | i |
| 98 | `add` | 162r | seg-b3-c3p1-ripugnanza | substitution | #ink_1 |  | i |
| 99 | `add` | 162v | seg-b3-c3p1-ripugnanza | substitution | #ink_1 |  | i |
| 100 | `add` | 162v | seg-b3-c3p1-esortazione | substitution | #ink_1 |  | o |
| 101 | `add` | 162v | seg-b3-c3p3-raccoglimento | supralinear | #ink_1 |  |  |
| 102 | `add` | 163r | seg-b3-c3p5-sole-verita | supralinear | #ink_1 |  | va |
| 103 | `add` | 163v | seg-b3-c3p7-declaratio-verita | substitution | #ink_1 |  | i |
| 104 | `add` | 163v | seg-b3-c3p7-declaratio-verita | substitution | #ink_1 |  | i |
| 105 | `add` | 164v | seg-b3-c3p14-mirabilia | margin-left | #ink_3-dark | medium | dico ciò non perché non s'ha detto la |
| 106 | `add` | 165v | seg-b3-c4p5-precisatio-sospensione | substitution | #ink_1 |  | i |
| 107 | `add` | 165v | seg-b3-c4p7-nuova-caccia-vecchia | supralinear | #ink_3-dark | low | le |
| 108 | `add` | 167r | seg-b3-c5p7-amore-prossimo | substitution | #ink_1 |  | e |
| 109 | `add` | 167r | seg-b3-c5p8-non-desiderar-croce | supralinear | #ink_1 |  | ar |
| 110 | `add` | 167r | seg-b3-c5p9-non-desiderar-morte | margin-left | #ink_2 | medium | Ciò s'intende per non |
| 111 | `add` | 167r | seg-b3-c5p10-palla-cera | inline | #ink_3-dark | medium | Ciò non s'intende a cose di male, ma che |
| 112 | `add` | 168r | seg-b3-c6p2-trasformazione-fomite | margin-right | #ink_3-dark |  | More alli mali habiti dell' |
| 113 | `add` | 168r | seg-b3-c6p3-morire-spogliarsi | supralinear | #ink_1 |  | con |
| 114 | `add` | 168r | seg-b3-c6p4-fomite-peccato | margin-right | #ink_3-dark |  | ciò perché l' |
| 115 | `add` | 168r | seg-b3-c6p4-fomite-peccato | margin-bottom | #ink_3-dark |  | in questi tempi viene tanto supeditato d |
| 116 | `add` | 169r | seg-b3-c6p8-innocenza-guardia | margin-right | #ink_3-dark |  | però sappiasi che siemo in via, tememo,  |
| 117 | `add` | 169r | seg-b3-c6p8-innocenza-guardia | supralinear | #ink_1 |  | mo |
| 118 | `add` | 169r | seg-b3-c6p9-discernimento-guardia | supralinear | #ink_1 |  | le |
| 119 | `add` | 170r | seg-b3-c6p14-amaro-merito | supralinear | #ink_3-dark | low | che |
| 120 | `add` | 170r | seg-b3-c6p15-adamo-guardia | margin-left | #ink_3-dark |  | quasi |
| 121 | `add` | 170r | seg-b3-c6p15-adamo-guardia | margin-left | #ink_3-dark |  | pe |
| 122 | `add` | 171r | seg-b3-c6p22-fiamma-estasi | supralinear | #ink_1 |  | alle volte |
| 123 | `add` | 173r | - | supralinear | #ink_1 |  | fa |
| 124 | `add` | 173v | seg-b3-c7p7-sicurta-sposo | supralinear | #ink_1 |  | come |
| 125 | `add` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | margin-left | #ink_2 | medium | questo s'intende per qua |
| 126 | `add` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | supralinear | #ink_1 |  | n |
| 127 | `add` | 174r | seg-b3-c7p12-dichiarazione-ortodossia-consomato | margin-right | #ink_3-dark |  | quasi |
| 128 | `add` | 174v | seg-b3-c7p17-glossa-fortezza-timore | margin-left | #ink_2 | medium | cioè per la |
| 129 | `add` | 174v | seg-b3-c7p17-glossa-desiderio-temporaneo | margin-left | #ink_2 | medium | cioè per qualche tempo dura il |
| 130 | `add` | 176r | seg-b3-c8p4-riequilibrio-vita | inline | #ink_3-dark | medium | sì bene lo |
| 131 | `add` | 176v | seg-b3-c8p10-quattroparti | substitution | #ink_1 |  | i |
| 132 | `add` | 178r | seg-b3-c8p22-replica-hore | supralinear | #ink_1 |  | cioè |
| 133 | `add` | 179r | seg-b3-c8p27-continua-oratione | margin-right | #ink_3-dark | medium | sì bene i sensi non donano in desordene, |
| 134 | `add` | 179v | seg-b3-c8p29-tesoro | supralinear | #ink_1 |  |  |
| 135 | `add` | 182v | seg-b3-c10p6-precisazione-volonta | inline | #ink_3-dark |  | cioè non ha sensi, e passioni tanto vive |
| 136 | `add` | 183r | seg-b3-c10p8-riequilibrio-fatica | supralinear | #ink_3-dark | low | le |
| 137 | `add` | 193r | seg-b3-c12p2-atteggiare-acquisita | substitution | #ink_1 |  | e |
| 138 | `add` | 193r | seg-b3-c12p2-atteggiare-acquisita | substitution | #ink_1 |  | o |
| 139 | `add` | 193v | seg-b3-c12p7-otio-possesso | supralinear | #ink_1 |  | di |
| 140 | `add` | 197v | seg-b3-c16p6-carne-con-carne | supralinear | #ink_3-dark |  | solo |
| 141 | `add` | 197v | seg-b3-c16p6-carne-con-carne | supralinear | #ink_3-dark |  | ancora |
| 142 | `add` | 197v | seg-b3-c16p6-carne-con-carne | margin-right | #ink_1 |  | E viene l'anima a non credere più quanto |
| 143 | `add` | 200v | seg-b3-c16p25-allegoria-re | supralinear | #ink_3-dark |  | stanza |
| 144 | `add` | 201r | seg-b3-c16p27-cortina-attributi | substitution | #ink_1 |  | e |
| 145 | `add` | 209r | seg-b3-c19p12-definizione-quiete | supralinear | #ink_1 |  | sua |
| 146 | `add` | 209v | seg-b3-c19p19-definizione-matrimonio | supralinear | #ink_1 |  | fa |
| 147 | `add` | 210r | seg-b3-c19p24-rimando-metatestuale | margin-left | #ink_1 |  | Doppo d'haver fornito questo capitolo, e |
| 148 | `add` | 219v | seg-b3-c24p6-prudenza-penitenza | supralinear | #ink_1 |  | giorni |
| 149 | `add` | 221r | seg-b3-c24p16-glossa-humanita | margin-right | #ink_3-dark |  | cioè non che la |
| 150 | `add` | 247r | seg-b3-c34p6-mutatione-oscuro | supralinear | #ink_1 |  | habituale |
| 151 | `add` | 247r | seg-b3-c34p7-effetti-taciuti | supralinear | #ink_1 |  | la gratia di |
| 152 | `add` | 248v | seg-b3-c34p17-humilta-precipitare | supralinear | #ink_1 |  | e |
| 153 | `add` | 256v | seg-b3-c38p5-oratione-arida | supralinear | #ink_1 |  | mio |
| 154 | `add` | 257v | seg-b3-c38p9-brama-padre-preghiera | supralinear | #ink_1 |  | in |
| 155 | `add` | 258r | seg-b3-c38p13-persecutione-terzapersona | supralinear | #ink_1 |  | queste |
| 156 | `add` | 258r | seg-b3-c38p13-persecutione-terzapersona | margin-right | #ink_3-dark | medium | ; e questo del palar tanto mi pareva pes |
| 157 | `add` | 258v | seg-b3-c38p19-dichiaro-permettendo | inline | #ink_3-dark | medium | Qui mi dichiaro che |
| 158 | `add` | 259r | - | inline | #ink_3-dark |  | per quanto può stare in via |
| 159 | `add` | 259v | seg-b3-c39p5-precisazione-matrimonio | inline | #ink_3-dark |  | cioè fuor della sua capacetà, ma |
| 160 | `add` | 259v | seg-b3-c39p5-precisazione-matrimonio | infralinear | #ink_3-dark |  | di essa |
| 161 | `add` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | inline | #ink_3-dark |  | cioè questa libertà perduta non intento  |
| 162 | `add` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | infralinear | #ink_3-dark |  | cose simili |
| 163 | `add` | 261v | seg-b3-c39p16-annichilazione-insensibile | supralinear | #ink_1 |  | di |
| 164 | `add` | 261v | seg-b3-c39p16-declaratio-antipanteismo | inline | #ink_3-dark |  | Io mi dichiaro che in tutte queste sorti |
| 165 | `add` | 262r | seg-b3-c39p21-corredenzione | inline | #ink_3-dark |  | Ciò s'intende unir li soi meriti con que |
| 166 | `add` | 262v | seg-b3-c40p3-sonno-corpo | margin-right | #ink_1 |  | S'intende però che il spirituali |
| 167 | `del` | 1r | seg-b1-c1p1-miseria-creato | correction | #ink_1 | low | queste |
| 168 | `del` | 3v | seg-b1-c2p14-claustrati-secolari | strikethrough | #ink_1 |  |  |
| 169 | `del` | 6r | seg-b1-c4p4-adoperarsi-notte | strikethrough | #ink_1 |  |  |
| 170 | `del` | 7r | seg-b1-c4p18-habito-fuori-dentro | deletion | #ink_1 | low | ne |
| 171 | `del` | 8r | seg-b1-c4p31-piccolo-albero-vento | deletion | #ink_1 |  | nno |
| 172 | `del` | 10v | seg-b1-c5p11-fondamento-castello | strikethrough | #ink_1 |  |  |
| 173 | `del` | 11r | seg-b1-c5p16-non-dar-parere | strikethrough | #ink_1 |  |  |
| 174 | `del` | 12r | seg-b1-c5p31-parola-ingioriosa | strikethrough | #ink_1 |  |  |
| 175 | `del` | 12r | seg-b1-c5p31-parola-ingioriosa | strikethrough | #ink_1 |  |  |
| 176 | `del` | 12r | seg-b1-c5p33-finta-humilta | strikethrough | #ink_1 |  |  |
| 177 | `del` | 12v | seg-b1-c5p36-falsita-mondo | strikethrough | #ink_1 |  | Divini |
| 178 | `del` | 12v | seg-b1-c5p38-humilta-vera-quiete | strikethrough | #ink_1 |  |  |
| 179 | `del` | 12v | seg-b1-c5p41-rimedi-padre | strikethrough | #ink_1 |  |  |
| 180 | `del` | 13v | seg-b1-c5p61-comperatione-fine | strikethrough | #ink_1 |  | s |
| 181 | `del` | 14r | seg-b1-c6p4-desiderio-sudita | strikethrough | #ink_1 |  |  |
| 182 | `del` | 14r | seg-b1-c6p5-obedienza-penitenza | strikethrough | #ink_1 |  | penitenza |
| 183 | `del` | 14v | seg-b1-c6p11-vera-obedienza | strikethrough | #ink_1 |  | d'animo |
| 184 | `del` | 20r | seg-b1-c11p2-cuore-geloso | deletion | #ink_1 |  | ma |
| 185 | `del` | 21v | seg-b1-c11p28-amor-proprio-cella | deletion | #ink_1 |  | spirituali |
| 186 | `del` | 64r | seg-b2-c2p1-definizione-acquisita | deletion | #ink_1 |  | ciò che ama, né |
| 187 | `del` | 64v | seg-b2-c2p2-secca | deletion | #ink_1 |  | in |
| 188 | `del` | 66v | seg-b2-c2p9-secretum | deletion | #ink_1 |  | che |
| 189 | `del` | 69r | seg-b2-c3p1-svezzamento | correction | #ink_1 |  | di |
| 190 | `del` | 69v | seg-b2-c3p2-penalita | deletion | #ink_1 |  | fra |
| 191 | `del` | 71r | seg-b2-c3p10-padre-prattico | deletion | #ink_1 |  | se |
| 192 | `del` | 71v | seg-b2-c3p16-scrupoli | deletion | #ink_1 |  | il |
| 193 | `del` | 74r | seg-b2-c4p11-notte-oscura | deletion | #ink_1 |  | che |
| 194 | `del` | 76r | seg-b2-c5p8-dispositione-sponsale | deletion | #ink_1 |  | spose |
| 195 | `del` | 80v | seg-b2-c7p1-raccoglimento-quiete | deletion | #ink_1 |  | di Giesù Christo |
| 196 | `del` | 83v | seg-b2-c7p18-due-modi | deletion | #ink_1 |  | e |
| 197 | `del` | 85r | seg-b2-c7p29-solitudine | deletion | #ink_1 |  | ma |
| 198 | `del` | 88r | seg-b2-c8p3-abbandono-corpo | correction | #ink_1 |  | dichi |
| 199 | `del` | 88r | seg-b2-c8p3-abbandono-corpo | correction | #ink_1 |  | non |
| 200 | `del` | 88v | seg-b2-c8p4-difesa-camino | deletion | #ink_1 |  | Divine |
| 201 | `del` | 89r | seg-b2-c8p6-notitia-mare | deletion | #ink_1 |  | qual |
| 202 | `del` | 89v | seg-b2-c8p7-torrente-tazza | correction | #ink_1 |  | ed cossì |
| 203 | `del` | 89v | seg-b2-c8p7-torrente-tazza | deletion | #ink_1 |  | non potevo |
| 204 | `del` | 91v | seg-b2-c8p12-misericordia | deletion | #ink_1 |  | facevo |
| 205 | `del` | 94r | seg-b2-c8p16-mosche-sensi | deletion | #ink_1 |  | che |
| 206 | `del` | 95v | seg-b2-c8p20-santa-superbia | correction | #ink_1 |  |  |
| 207 | `del` | 95v | seg-b2-c8p20-santa-superbia | correction | #ink_1 |  | chiama |
| 208 | `del` | 96v | seg-b2-c8p23-sicure-discernimento | deletion | #ink_1 |  | di |
| 209 | `del` | 99r | seg-b2-c8p28-miseria-mondo | correction | #ink_1 |  |  |
| 210 | `del` | 102v | seg-b2-c8p38-oratione-vocale | deletion | #ink_1 |  | dire |
| 211 | `del` | 105r | seg-b2-c9p8-gelosia | deletion | #ink_1 |  | da |
| 212 | `del` | 107v | seg-b2-c9p32-chiusa-bassello | deletion | #ink_1 |  | nel |
| 213 | `del` | 108r | seg-b2-c10p1-virtu-acquisite | deletion | #ink_1 |  | un |
| 214 | `del` | 110v | seg-b2-c10p14-demonio-scoperto | deletion | #ink_1 |  | cose |
| 215 | `del` | 111r | seg-b2-c10p18-crescere-virtu | deletion | #ink_1 |  | ne |
| 216 | `del` | 111v | seg-b2-c10p19-certezza-humilta | deletion | #ink_1 |  | fa |
| 217 | `del` | 138r | seg-b2-c20p4-attonita-assorbita | deletion | #ink_1 |  | in |
| 218 | `del` | 138r | seg-b2-c20p6-fatica-salti | correction | #ink_1 |  | fa |
| 219 | `del` | 139v | seg-b2-c20p17-lima-ferruzzo | deletion | #ink_1 |  | arte |
| 220 | `del` | 140r | seg-b2-c20p20-silentio-serrate | deletion | #ink_1 |  | che |
| 221 | `del` | 140r | seg-b2-c20p20-silentio-serrate | deletion | #ink_1 |  | ma |
| 222 | `del` | 140r | seg-b2-c20p24-abbandono-unione | deletion | #ink_1 |  | di |
| 223 | `del` | 140v | seg-b2-c20p24-abbandono-unione | deletion | #ink_1 |  | ad |
| 224 | `del` | 140v | seg-b2-c20p29-camera-sole | deletion | #ink_1 |  | vedo |
| 225 | `del` | 141v | seg-b2-c20p37-sollievo-nonlasciata | deletion | #ink_1 |  | fare |
| 226 | `del` | 141v | seg-b2-c20p40-gaudio-conoscemento | deletion | #ink_1 |  |  |
| 227 | `del` | 142r | seg-b2-c20p41-inverno-sereno | correction | #ink_1 |  | godere |
| 228 | `del` | 142v | seg-b2-c20p45-contemplatione | correction | #ink_1 | medium | vo |
| 229 | `del` | 143r | seg-b2-c21p1-artefice-fuoco | deletion | #ink_1 |  | ad |
| 230 | `del` | 143v | seg-b2-c21p4-serrate-porte | deletion | #ink_1 |  | se |
| 231 | `del` | 144r | seg-b2-c21p4-serrate-porte | deletion | #ink_1 |  | la |
| 232 | `del` | 144r | seg-b2-c21p4-serrate-porte | correction | #ink_1 | medium | onde |
| 233 | `del` | 144v | seg-b2-c21p6-tre-notti | correction | #ink_1 |  | fra |
| 234 | `del` | 145r | seg-b2-c21p6-tre-notti | deletion | #ink_1 |  | viene |
| 235 | `del` | 145v | seg-b2-c21p8-purga-passioni | deletion | #ink_1 | medium | se |
| 236 | `del` | 145v | seg-b2-c21p9-resta-il-male | deletion | #ink_1 |  | seconda |
| 237 | `del` | 146r | seg-b2-c21p10-quattro-passioni | deletion | #ink_1 |  | soggetta |
| 238 | `del` | 146r | seg-b2-c21p11-iam-hiems | deletion | #ink_1 |  | s |
| 239 | `del` | 146r | seg-b2-c21p11-iam-hiems | deletion | #ink_1 |  | ne |
| 240 | `del` | 146v | seg-b2-c21p11-iam-hiems | deletion | #ink_3-dark | medium | te |
| 241 | `del` | 146v | seg-b2-c21p12-cieco-sole | deletion | #ink_1 |  | del |
| 242 | `del` | 147r | seg-b2-c21p14-statua-legno | deletion | #ink_1 |  | modo |
| 243 | `del` | 147r | seg-b2-c21p14-statua-legno | deletion | #ink_1 |  | ma |
| 244 | `del` | 147v | seg-b2-c21p15-buon-segno | correction | #ink_1 |  | e |
| 245 | `del` | 148v | seg-b2-c21p18-croce-di-cristo | deletion | #ink_1 |  | Dio |
| 246 | `del` | 150r | seg-b2-c21p24-mondo-contro | deletion | #ink_1 |  | nel |
| 247 | `del` | 150v | seg-b2-c21p26-moribondo | deletion | #ink_1 |  | te |
| 248 | `del` | 151v | seg-b2-c21p31-contadino-prencipe | correction | #ink_1 | medium | come |
| 249 | `del` | 158r | seg-b3-pro-p1-invocatio | correction | #ink_1 |  | to |
| 250 | `del` | 158r | seg-b3-pro-p1-incapacitas | correction | #ink_1 |  | e |
| 251 | `del` | 158v | seg-b3-c1p4-pace2 | correction | #ink_1 |  | a |
| 252 | `del` | 158v | seg-b3-c1p7-viaggio | correction | #ink_1 |  | è |
| 253 | `del` | 159r | seg-b3-c1p10-unione-velata | correction | #ink_1 |  | sc |
| 254 | `del` | 159v | seg-b3-c2p1-obbedienza-incipit | correction | #ink_1 |  | e |
| 255 | `del` | 159v | seg-b3-c2p3-comparatione-teresa | deletion | #ink_1 |  | o |
| 256 | `del` | 159v | seg-b3-c2p3-comparatione-teresa | deletion | #ink_1 |  | del |
| 257 | `del` | 160r | seg-b3-c2p4-giardino-quiete | deletion | #ink_1 |  | o |
| 258 | `del` | 160r | seg-b3-c2p6-differenza-raccoglimento | deletion | #ink_1 |  |  |
| 259 | `del` | 160v | seg-b3-c2p10-linguaggio-oscuro | correction | #ink_1 |  | e |
| 260 | `del` | 161r | seg-b3-c2p13-castellano-secreto | deletion | #ink_1 |  |  |
| 261 | `del` | 161r | seg-b3-c2p15-comunicazione-diretta | deletion | #ink_1 |  |  |
| 262 | `del` | 161v | seg-b3-c2p15-comunicazione-diretta | deletion | #ink_1 |  | diff |
| 263 | `del` | 161v | seg-b3-c2p16-silentio-non-parla | correction | #ink_1 |  | e |
| 264 | `del` | 161v | seg-b3-c2p19-demonio-escluso | correction | #ink_1 |  | e |
| 265 | `del` | 162r | seg-b3-c3p1-ripugnanza | correction | #ink_1 |  | e |
| 266 | `del` | 162v | seg-b3-c3p1-ripugnanza | correction | #ink_1 |  | e |
| 267 | `del` | 162v | seg-b3-c3p1-esortazione | correction | #ink_1 |  | a |
| 268 | `del` | 162v | seg-b3-c3p2-definizione-oblio | deletion | #ink_1 |  | , |
| 269 | `del` | 162v | seg-b3-c3p3-raccoglimento | deletion | #ink_1 |  | sonno |
| 270 | `del` | 163r | seg-b3-c3p4-opera-divina | deletion | #ink_1 |  | di |
| 271 | `del` | 163r | seg-b3-c3p5-propriastima | deletion | #ink_1 |  | s. |
| 272 | `del` | 163v | seg-b3-c3p7-declaratio-verita | correction | #ink_1 |  | e |
| 273 | `del` | 163v | seg-b3-c3p7-declaratio-verita | correction | #ink_1 |  | e |
| 274 | `del` | 163v | seg-b3-c3p7-statuette | deletion | #ink_1 |  | di silen |
| 275 | `del` | 164r | seg-b3-c3p12-linguaggio | deletion | #ink_1 |  |  |
| 276 | `del` | 165r | seg-b3-c4p3-ineffabilita-labirinto | deletion | #ink_1 |  | pa |
| 277 | `del` | 165v | seg-b3-c4p5-precisatio-sospensione | correction | #ink_1 |  | e |
| 278 | `del` | 167r | seg-b3-c5p7-amore-prossimo | correction | #ink_1 |  | a |
| 279 | `del` | 167v | seg-b3-c5p12-affetti-persi | deletion | #ink_1 |  | che |
| 280 | `del` | 167v | seg-b3-c5p16-tocchi-sostanza | deletion | #ink_1 |  | vecchi |
| 281 | `del` | 168r | seg-b3-c6p4-fomite-peccato | deletion | #ink_1 |  |  |
| 282 | `del` | 169r | seg-b3-c6p8-innocenza-guardia | deletion | #ink_1 |  | npe |
| 283 | `del` | 169r | seg-b3-c6p8b-mondo-beati | deletion | #ink_1 |  |  |
| 284 | `del` | 169r | seg-b3-c6p9-discernimento-guardia | deletion | #ink_1 |  |  |
| 285 | `del` | 169r | seg-b3-c6p9-discernimento-guardia | deletion | #ink_1 |  |  |
| 286 | `del` | 169r | seg-b3-c6p10-impassibilita-guardia | deletion | #ink_1 |  | dire |
| 287 | `del` | 170v | seg-b3-c6p17-fede-prattica-guardia | deletion | #ink_1 |  |  |
| 288 | `del` | 170v | seg-b3-c6p21-braggia-similitudine | deletion | #ink_1 |  |  |
| 289 | `del` | 171v | seg-b3-c6p26-esposti-guardia | deletion | #ink_1 |  |  |
| 290 | `del` | 172v | seg-b3-c6p33-puo-cadere-guardia | deletion | #ink_1 |  | Dio |
| 291 | `del` | 172v | seg-b3-c6p33-puo-cadere-guardia | deletion | #ink_1 |  |  |
| 292 | `del` | 173v | seg-b3-c7p9-precisazione-operare-participatione | deletion | #ink_1 |  | ed |
| 293 | `del` | 174r | seg-b3-c7p14-precisazione-impossibilita-peccato | deletion | #ink_1 |  |  |
| 294 | `del` | 174v | seg-b3-c7p21-similitudine-cera-sole | deletion | #ink_1 |  | per |
| 295 | `del` | 175r | seg-b3-c7p22-fiamma-fuoco | deletion | #ink_1 |  | ap |
| 296 | `del` | 175r | seg-b3-c7p24-conclusione-precisazione-nature | deletion | #ink_1 |  | pop |
| 297 | `del` | 175v | - | deletion | #ink_1 |  | se |
| 298 | `del` | 176v | seg-b3-c8p8-distrattioni | deletion | #ink_1 |  | co |
| 299 | `del` | 176v | seg-b3-c8p10-quattroparti | correction | #ink_1 |  | e |
| 300 | `del` | 177v | seg-b3-c8p18-bocca-sostanza | deletion | #ink_1 |  | d |
| 301 | `del` | 177v | seg-b3-c8p19-contatto-gloria | deletion | #ink_1 |  | intende |
| 302 | `del` | 178r | seg-b3-c8p21-esorto-hore | deletion | #ink_1 |  | t |
| 303 | `del` | 178r | seg-b3-c8p21-sicurta-cadute | deletion | #ink_1 |  | , |
| 304 | `del` | 179r | seg-b3-c8p25-estremi-sole | deletion | #ink_1 |  |  |
| 305 | `del` | 179r | seg-b3-c8p25-propria-stima | deletion | #ink_1 |  | che |
| 306 | `del` | 182v | seg-b3-c10p6-precisazione-volonta | deletion | #ink_1 |  | nella |
| 307 | `del` | 182v | seg-b3-c10p7-precisazione-perseveranza | deletion | #ink_1 |  |  |
| 308 | `del` | 182v | seg-b3-c10p7-precisazione-perseveranza | deletion | #ink_1 |  |  |
| 309 | `del` | 183r | seg-b3-c10p8-riequilibrio-fatica | deletion | #ink_1 |  |  |
| 310 | `del` | 193r | seg-b3-c12p2-atteggiare-acquisita | correction | #ink_1 |  | a |
| 311 | `del` | 193r | seg-b3-c12p2-atteggiare-acquisita | correction | #ink_1 |  | e |
| 312 | `del` | 193r | seg-b3-c12p3-ricevere-consenso | deletion | #ink_1 |  | con |
| 313 | `del` | 193r | seg-b3-c12p4-addormentarsi-amato | deletion | #ink_1 |  |  |
| 314 | `del` | 193v | seg-b3-c12p5-atti-continui | deletion | #ink_1 |  | per |
| 315 | `del` | 193v | seg-b3-c12p7-otio-possesso | deletion | #ink_1 |  | f |
| 316 | `del` | 193v | seg-b3-c12p7-otio-possesso | deletion | #ink_1 |  | sopr. |
| 317 | `del` | 195v | seg-b3-c14p5-sapienza-agonia | deletion | #ink_1 |  | s'an |
| 318 | `del` | 195v | seg-b3-c14p6-ombra-certezza | deletion | #ink_1 |  |  |
| 319 | `del` | 199v | seg-b3-c16p21-mutazione-desiderio | deletion | #ink_1 |  | non |
| 320 | `del` | 201r | seg-b3-c16p27-cortina-attributi | deletion | #ink_1 |  | una |
| 321 | `del` | 201r | seg-b3-c16p27-cortina-attributi | correction | #ink_1 |  | o |
| 322 | `del` | 201r | seg-b3-c16p28-niente-trasformatione | deletion | #ink_1 |  |  |
| 323 | `del` | 202r | seg-b3-c16p37-certezza-niente | deletion | #ink_1 |  |  |
| 324 | `del` | 202v | seg-b3-c16p37-certezza-niente | deletion | #ink_1 |  | di |
| 325 | `del` | 207v | seg-b3-c19p4-definizione-amicitia | deletion | #ink_1 |  | super |
| 326 | `del` | 207v | seg-b3-c19p5-definizione-supernaturale | deletion | #ink_1 |  | non |
| 327 | `del` | 208v | seg-b3-c19p11-riepilogo-gradi | deletion | #ink_1 |  | super |
| 328 | `del` | 208v | seg-b3-c19p12-definizione-quiete | deletion | #ink_1 |  | no |
| 329 | `del` | 208v | seg-b3-c19p12-definizione-quiete | deletion | #ink_1 |  | che |
| 330 | `del` | 221r | seg-b3-c24p16-glossa-humanita | deletion | #ink_3-dark |  | G |
| 331 | `del` | 242v | seg-b3-c32p4-unione-vera-croce | deletion | #ink_1 |  | che |
| 332 | `del` | 242v | seg-b3-c32p5-notte-luce | deletion | #ink_1 |  | che |
| 333 | `del` | 246r | seg-b3-c34p1-distinzione-crocifisso | deletion | #ink_1 |  | di Dio |
| 334 | `del` | 246r | seg-b3-c34p1-distinzione-crocifisso | deletion | #ink_1 |  | detta |
| 335 | `del` | 246v | seg-b3-c34p2-principii-lode | deletion | #ink_1 |  | far |
| 336 | `del` | 248v | seg-b3-c34p17-olimpo-altezza | deletion | #ink_1 |  | t |
| 337 | `del` | 257v | seg-b3-c38p9-brama-padre-preghiera | deletion | #ink_1 |  |  |
| 338 | `del` | 258r | seg-b3-c38p13-persecutione-terzapersona | deletion | #ink_1 |  | tanti |
| 339 | `del` | 258r | seg-b3-c38p17-miracolo-supernaturale | deletion | #ink_1 |  | che |
| 340 | `del` | 258v | seg-b3-c38p18-fede-oscurata | deletion | #ink_1 |  |  |
| 341 | `del` | 258v | seg-b3-c38p19-perdita-fede | deletion | #ink_1 |  |  |
| 342 | `del` | 259v | seg-b3-c39p6-precisazione-liberoarbitrio | deletion | #ink_1 |  | in |
| 343 | `del` | 261v | seg-b3-c39p19-ricchezza-virtu | deletion | #ink_1 |  | per |
| 344 | `del` | 262r | seg-b3-c39p20-salamandra | deletion | #ink_1 |  | Dio |
| 345 | `del` | 262r | - | deletion | #ink_1 |  | trigesimo |
| 346 | `subst` | 1r | seg-b1-c1p1-miseria-creato |  |  |  |  |
| 347 | `subst` | 14r | seg-b1-c6p5-obedienza-penitenza |  |  |  |  |
| 348 | `subst` | 69r | seg-b2-c3p1-svezzamento |  |  |  |  |
| 349 | `subst` | 88r | seg-b2-c8p3-abbandono-corpo |  |  |  |  |
| 350 | `subst` | 88r | seg-b2-c8p3-abbandono-corpo |  |  |  |  |
| 351 | `subst` | 89v | seg-b2-c8p7-torrente-tazza |  |  |  |  |
| 352 | `subst` | 95v | seg-b2-c8p20-santa-superbia |  |  |  |  |
| 353 | `subst` | 95v | seg-b2-c8p20-santa-superbia |  |  |  |  |
| 354 | `subst` | 99r | seg-b2-c8p28-miseria-mondo |  |  |  |  |
| 355 | `subst` | 138r | seg-b2-c20p6-fatica-salti |  |  |  |  |
| 356 | `subst` | 142r | seg-b2-c20p41-inverno-sereno |  |  |  |  |
| 357 | `subst` | 142v | seg-b2-c20p45-contemplatione |  |  |  |  |
| 358 | `subst` | 144r | seg-b2-c21p4-serrate-porte |  |  |  |  |
| 359 | `subst` | 144v | seg-b2-c21p6-tre-notti |  |  |  |  |
| 360 | `subst` | 147v | seg-b2-c21p15-buon-segno |  |  |  |  |
| 361 | `subst` | 151v | seg-b2-c21p31-contadino-prencipe |  |  |  |  |
| 362 | `subst` | 159v | seg-b3-c2p1-obbedienza-incipit |  |  |  |  |
| 363 | `subst` | 160v | seg-b3-c2p10-linguaggio-oscuro |  |  |  |  |
| 364 | `subst` | 161v | seg-b3-c2p16-silentio-non-parla |  |  |  |  |
| 365 | `subst` | 161v | seg-b3-c2p19-demonio-escluso |  |  |  |  |
| 366 | `subst` | 162r | seg-b3-c3p1-ripugnanza |  |  |  |  |
| 367 | `subst` | 162v | seg-b3-c3p1-ripugnanza |  |  |  |  |
| 368 | `subst` | 162v | seg-b3-c3p1-esortazione |  |  |  |  |
| 369 | `subst` | 163v | seg-b3-c3p7-declaratio-verita |  |  |  |  |
| 370 | `subst` | 163v | seg-b3-c3p7-declaratio-verita |  |  |  |  |
| 371 | `subst` | 165v | seg-b3-c4p5-precisatio-sospensione |  |  |  |  |
| 372 | `subst` | 167r | seg-b3-c5p7-amore-prossimo |  |  |  |  |
| 373 | `subst` | 176v | seg-b3-c8p10-quattroparti |  |  |  |  |
| 374 | `subst` | 193r | seg-b3-c12p2-atteggiare-acquisita |  |  |  |  |
| 375 | `subst` | 193r | seg-b3-c12p2-atteggiare-acquisita |  |  |  |  |
| 376 | `subst` | 201r | seg-b3-c16p27-cortina-attributi |  |  |  |  |
| 377 | `retrace` | 110r | seg-b2-c10p14-demonio-scoperto |  | #ink_1 | low | tenghi |
| 378 | `retrace` | 140r | seg-b2-c20p21-opera-ascolta |  | #ink_1 | low | cresciono |
| 379 | `retrace` | 140r | seg-b2-c20p21-opera-ascolta |  | #ink_1 | low | cresce |
| 380 | `retrace` | 141r | seg-b2-c20p37-sollievo-nonlasciata |  | #ink_1 | low | creda |
| 381 | `retrace` | 144r | seg-b2-c21p4-serrate-porte |  | #ink_1 | low | penitra sino |
| 382 | `retrace` | 144v | seg-b2-c21p4-serrate-porte |  | #ink_1 | low | con |
| 383 | `retrace` | 145v | seg-b2-c21p7-purga-potenze |  | #ink_1 | low | terzo |
| 384 | `retrace` | 148r | seg-b2-c21p16-purga-lunga |  | #ink_1 | low | meno |
| 385 | `retrace` | 148v | seg-b2-c21p17-non-sollievi-mondo |  | #ink_1 | low | potrà |
| 386 | `retrace` | 149v | seg-b2-c21p22-dui-venti |  | #ink_1 | low | gilosia |
| 387 | `retrace` | 150r | seg-b2-c21p23-tentazioni-scrupoli |  | #ink_1 | low | crede |
| 388 | `retrace` | 151r | seg-b2-c21p29-apostrofe-morte |  | #ink_1 | low | molti |
| 389 | `retrace` | 151v | seg-b2-c21p30-sdegno-sospesa |  | #ink_1 | low | credendosi |
| 390 | `retrace` | 151v | seg-b2-c21p30-sdegno-sospesa |  | #ink_1 | low | credo, laccio |
| 391 | `retrace` | 151v | seg-b2-c21p30-sdegno-sospesa |  | #ink_1 | low | posa |
| 392 | `retrace` | 151v | seg-b2-c21p31-contadino-prencipe |  | #ink_1 | low | contadino |
| 393 | `retrace` | 151v | seg-b2-c21p31-contadino-prencipe |  | #ink_1 | low | pigliasse |
| 394 | `retrace` | 151v | seg-b2-c21p31-contadino-prencipe |  | #ink_1 | low | crede |
| 395 | `retrace` | 152r | seg-b2-c21p32-ferita-desiderio |  | #ink_1 | low | solitudine |
| 396 | `retrace` | 152r | seg-b2-c21p33-abbandono-naturale |  | #ink_1 | low | crede |
| 397 | `retrace` | 152r | seg-b2-c21p33-abbandono-naturale |  | #ink_1 | low | musca |
| 398 | `retrace` | 152v | seg-b2-c21p35-chi-e-spirituale |  | #ink_1 | low | son |
| 399 | `retrace` | 159v | seg-b3-c2p2-fondo-anima |  | #ink_1 | medium | tem |
| 400 | `retrace` | 160v | seg-b3-c2p10-linguaggio-oscuro |  | #ink_1 | medium | è |
| 401 | `retrace` | 163r | seg-b3-c3p4-fondoraccolto |  | #ink_1 | medium | tom |
| 402 | `retrace` | 163r | seg-b3-c3p5-chiarezza |  | #ink_1 | medium | te |
| 403 | `retrace` | 163v | seg-b3-c3p7-declaratio-verita |  | #ink_1 | medium | u |
| 404 | `retrace` | 164r | seg-b3-c3p9-fortezza |  | #ink_1 | medium | e |
| 405 | `retrace` | 164r | seg-b3-c3p11-comunicazione |  | #ink_1 | medium | r |
| 406 | `retrace` | 164v | seg-b3-c3p13-santotio |  | #ink_1 | medium | m |
| 407 | `retrace` | 164v | seg-b3-c3p13-santotio |  | #ink_1 | medium | n |
| 408 | `retrace` | 164v | seg-b3-c3p14-mirabilia |  | #ink_1 | medium | mino |
| 409 | `retrace` | 164v | seg-b3-c4p2-attuale-habituale |  | #ink_1 | medium | l |
| 410 | `retrace` | 165r | seg-b3-c4p3-ineffabilita-labirinto |  | #ink_1 | medium | c |
| 411 | `retrace` | 165r | seg-b3-c4p3-ineffabilita-labirinto |  | #ink_1 | medium | n |
| 412 | `retrace` | 165v | seg-b3-c4p7-nuova-caccia-vecchia |  | #ink_1 | medium | s |
| 413 | `retrace` | 166v | seg-b3-c5p6-cessano-zeli |  | #ink_1 | medium | z |
| 414 | `retrace` | 167v | seg-b3-c5p12-affetti-persi |  | #ink_1 | medium | a |
| 415 | `retrace` | 169r | seg-b3-c6p8-innocenza-guardia |  | #ink_1 |  | b |
| 416 | `retrace` | 170v | seg-b3-c6p17-fede-prattica-guardia |  | #ink_1 |  | l |
| 417 | `retrace` | 170v | seg-b3-c6p20-consumazione-dolce |  | #ink_1 |  | n |
| 418 | `retrace` | 170v | seg-b3-c6p20-consumazione-dolce |  | #ink_1 |  | t |
| 419 | `retrace` | 170v | seg-b3-c6p21-braggia-similitudine |  | #ink_1 |  | p |
| 420 | `retrace` | 170v | seg-b3-c6p21-braggia-similitudine |  | #ink_1 |  | g |
| 421 | `retrace` | 170v | seg-b3-c6p22-fiamma-estasi |  | #ink_1 |  | m |
| 422 | `retrace` | 172v | seg-b3-c6p33-puo-cadere-guardia |  | #ink_1 |  | in |
| 423 | `retrace` | 174r | seg-b3-c7p15-similitudine-omicida |  | #ink_1 |  | n |
| 424 | `retrace` | 174r | seg-b3-c7p15-similitudine-omicida |  | #ink_1 |  | n |
| 425 | `retrace` | 175v | seg-b3-c8p1-secretum |  | #ink_1 | medium | c |
| 426 | `retrace` | 175v | seg-b3-c8p1-secretum |  | #ink_1 | medium | m |
| 427 | `retrace` | 176r | seg-b3-c8p3-morte-vitanuova |  | #ink_1 | medium | m |
| 428 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | r |
| 429 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | m |
| 430 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | t |
| 431 | `retrace` | 176r | seg-b3-c8p4-riequilibrio-vita |  | #ink_1 | medium | n |
| 432 | `retrace` | 176r | seg-b3-c8p6-sensi-sposalitio |  | #ink_1 | medium | nn |
| 433 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | c |
| 434 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | n |
| 435 | `retrace` | 176v | seg-b3-c8p7-navicella |  | #ink_1 | medium | n |
| 436 | `retrace` | 177r | seg-b3-c8p15-lambino |  | #ink_1 | medium | lambino |
| 437 | `retrace` | 177v | seg-b3-c8p19-contatto-gloria |  | #ink_1 | medium | tinuo |
| 438 | `retrace` | 177v | seg-b3-c8p19-contatto-gloria |  | #ink_1 | medium | co |
| 439 | `retrace` | 177v | seg-b3-c8p20-cella-chiarezza |  | #ink_1 | medium | ricittavolo |
| 440 | `retrace` | 177v | seg-b3-c8p20-cella-chiarezza |  | #ink_1 | medium | co |
| 441 | `retrace` | 178r | seg-b3-c8p21-esorto-hore |  | #ink_1 | medium | scu |
| 442 | `retrace` | 197v | seg-b3-c16p6-carne-con-carne |  | #ink_1 |  | c |
| 443 | `retrace` | 198v | seg-b3-c16p15-molte-strade |  | #ink_1 |  | r |
| 444 | `retrace` | 199v | seg-b3-c16p21-mutazione-desiderio |  | #ink_1 |  | m |
| 445 | `retrace` | 199v | seg-b3-c16p21-mutazione-desiderio |  | #ink_1 |  | t |
| 446 | `retrace` | 200v | seg-b3-c16p26-festa-sensi |  | #ink_1 |  | e |
| 447 | `retrace` | 202r | seg-b3-c16p37-certezza-niente |  | #ink_1 |  | e |
| 448 | `retrace` | 219v | seg-b3-c24p2-timore-naturale |  | #ink_1 |  | d |
| 449 | `retrace` | 220v | seg-b3-c24p13-fiducia-abbandono |  | #ink_1 |  | men |
| 450 | `gap` | 3v | seg-b1-c2p14-claustrati-secolari | cancelled |  |  |  |
| 451 | `gap` | 6r | seg-b1-c4p4-adoperarsi-notte | illegible |  |  |  |
| 452 | `gap` | 10v | seg-b1-c5p11-fondamento-castello | illegible |  |  |  |
| 453 | `gap` | 11r | seg-b1-c5p16-non-dar-parere | illegible |  |  |  |
| 454 | `gap` | 12r | seg-b1-c5p31-parola-ingioriosa | illegible |  |  |  |
| 455 | `gap` | 12r | seg-b1-c5p31-parola-ingioriosa | illegible |  |  |  |
| 456 | `gap` | 12r | seg-b1-c5p33-finta-humilta | illegible |  |  |  |
| 457 | `gap` | 12v | seg-b1-c5p38-humilta-vera-quiete | illegible |  |  |  |
| 458 | `gap` | 12v | seg-b1-c5p41-rimedi-padre | illegible |  |  |  |
| 459 | `gap` | 13v | seg-b1-c5p61-comperatione-fine | illegible |  |  |  |
| 460 | `gap` | 14r | seg-b1-c6p4-desiderio-sudita | illegible |  |  |  |
| 461 | `gap` | 21v | seg-b1-c11p28-amor-proprio-cella | illegible |  |  |  |
| 462 | `gap` | 23r | seg-b1-c11p58-carita-cura | hole |  |  |  |
| 463 | `gap` | 95v | seg-b2-c8p20-santa-superbia | illegible |  |  |  |
| 464 | `gap` | 103r | seg-b2-c8p40-centro-castello | illegible |  |  |  |
| 465 | `gap` | 110v | seg-b2-c10p14-demonio-scoperto | illegible |  |  |  |
| 466 | `gap` | 140r | seg-b2-c20p20-silentio-serrate | illegible |  |  |  |
| 467 | `gap` | 141v | seg-b2-c20p40-gaudio-conoscemento | illegible |  |  |  |
| 468 | `gap` | 145v | seg-b2-c21p9-resta-il-male | illegible |  |  |  |
| 469 | `gap` | 146r | seg-b2-c21p11-iam-hiems | illegible |  |  |  |
| 470 | `gap` | 152v | seg-b2-c21p36-protesta | illegible |  |  |  |
| 471 | `gap` | 159r | seg-b3-c1p10-unione-velata | illegible |  |  |  |
| 472 | `gap` | 159r | - | hole |  |  |  |
| 473 | `gap` | 160r | seg-b3-c2p6-differenza-raccoglimento | illegible |  |  |  |
| 474 | `gap` | 161r | seg-b3-c2p13-castellano-secreto | illegible |  |  |  |
| 475 | `gap` | 161r | seg-b3-c2p15-comunicazione-diretta | illegible |  |  |  |
| 476 | `gap` | 162v | seg-b3-c3p1-santamadre | hole |  |  |  |
| 477 | `gap` | 163r | seg-b3-c3p5-propriastima | hole |  |  |  |
| 478 | `gap` | 163v | seg-b3-c3p7-statuette | hole |  |  |  |
| 479 | `gap` | 163v | seg-b3-c3p7-magnificar | hole |  |  |  |
| 480 | `gap` | 164r | seg-b3-c3p12-linguaggio | illegible |  |  |  |
| 481 | `gap` | 164v | seg-b3-c3p14-mirabilia | hole |  |  |  |
| 482 | `gap` | 164v | seg-b3-c3p14-mirabilia | hole |  |  |  |
| 483 | `gap` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  |  |  |
| 484 | `gap` | 168r | seg-b3-c6p3-morire-spogliarsi | illegible |  |  |  |
| 485 | `gap` | 168r | seg-b3-c6p4-fomite-peccato | hole |  |  |  |
| 486 | `gap` | 169r | seg-b3-c6p8-innocenza-guardia | illegible |  |  |  |
| 487 | `gap` | 169r | seg-b3-c6p8-innocenza-guardia | illegible |  |  |  |
| 488 | `gap` | 169r | seg-b3-c6p8b-mondo-beati | illegible |  |  |  |
| 489 | `gap` | 169r | seg-b3-c6p9-discernimento-guardia | illegible |  |  |  |
| 490 | `gap` | 169r | seg-b3-c6p9-discernimento-guardia | illegible |  |  |  |
| 491 | `gap` | 170r | seg-b3-c6p15-adamo-guardia | hole |  |  |  |
| 492 | `gap` | 170r | seg-b3-c6p15-adamo-guardia | illegible |  |  |  |
| 493 | `gap` | 170v | seg-b3-c6p17-fede-prattica-guardia | illegible |  |  |  |
| 494 | `gap` | 170v | seg-b3-c6p21-braggia-similitudine | illegible |  |  |  |
| 495 | `gap` | 171v | seg-b3-c6p26-esposti-guardia | illegible |  |  |  |
| 496 | `gap` | 177v | seg-b3-c8p18-bocca-sostanza | hole |  |  |  |
| 497 | `gap` | 178r | seg-b3-c8p21-esorto-hore | illegible |  |  |  |
| 498 | `gap` | 179r | seg-b3-c8p25-estremi-sole | illegible |  |  |  |
| 499 | `gap` | 179r | seg-b3-c8p25-propria-stima | illegible |  |  |  |
| 500 | `gap` | 182v | seg-b3-c10p7-precisazione-perseveranza | illegible |  |  |  |
| 501 | `gap` | 182v | seg-b3-c10p7-precisazione-perseveranza | illegible |  |  |  |
| 502 | `gap` | 183r | seg-b3-c10p8-riequilibrio-fatica | illegible |  |  |  |
| 503 | `gap` | 193r | seg-b3-c12p4-addormentarsi-amato | illegible |  |  |  |
| 504 | `gap` | 195v | seg-b3-c14p6-ombra-certezza | illegible |  |  |  |
| 505 | `gap` | 198v | seg-b3-c16p13-esperienza-propria | hole |  |  |  |
| 506 | `gap` | 201r | seg-b3-c16p28-niente-trasformatione | illegible |  |  |  |
| 507 | `gap` | 202r | seg-b3-c16p37-certezza-niente | illegible |  |  |  |
| 508 | `gap` | 202v | seg-b3-c16p39-capi-eresia | illegible |  |  |  |
| 509 | `gap` | 221r | seg-b3-c24p16-glossa-humanita | hole |  |  |  |
| 510 | `gap` | 246v | seg-b3-c34p3-identita-distinte | hole |  |  |  |
| 511 | `gap` | 248v | seg-b3-c34p17-olimpo-altezza | illegible |  |  |  |
| 512 | `gap` | 257v | seg-b3-c38p9-brama-padre-preghiera | illegible |  |  |  |
| 513 | `gap` | 258v | seg-b3-c38p18-fede-oscurata | illegible |  |  |  |
| 514 | `gap` | 261r | seg-b3-c39p16-annichilazione-insensibile | hole |  |  |  |
| 515 | `gap` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  |  |  |
| 516 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 517 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 518 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 519 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 520 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 521 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 522 | `gap` | 262v | seg-b3-c40p3-sonno-corpo | hole |  |  |  |
| 523 | `unclear` | 99r | seg-b2-c8p28-miseria-mondo | illegible |  |  | cure |
| 524 | `unclear` | 168r | seg-b3-c6p4-fomite-peccato | illegible |  |  | st |
| 525 | `unclear` | 172v | seg-b3-c6p33-puo-cadere-guardia | illegible |  |  | ch |
| 526 | `unclear` | 174r | seg-b3-c7p14-precisazione-impossibilita-peccato | illegible |  |  | P |
| 527 | `unclear` | 174v | seg-b3-c7p17-glossa-fortezza-timore | illegible |  |  | lacciuto |
| 528 | `unclear` | 219r | - | stain |  |  | emita |
| 529 | `unclear` | 258v | seg-b3-c38p19-perdita-fede | stain |  |  | no |
| 530 | `supplied` | 3r | seg-b1-c2p6-nemico-demonio | hole |  | high | r |
| 531 | `supplied` | 3r | seg-b1-c2p7-tre-nemici | hole |  | high | n |
| 532 | `supplied` | 3v | seg-b1-c2p8-citta-assediata | hole |  | high | ste |
| 533 | `supplied` | 6v | seg-b1-c4p15-notte-necessaria | hole |  | high | ra |
| 534 | `supplied` | 7v | seg-b1-c4p26-prima-purga-dura | hole |  | high | p |
| 535 | `supplied` | 8r | seg-b1-c4p32-merito-bandiera | hole |  | high | p |
| 536 | `supplied` | 9r | seg-b1-c4p47-san-paolo-vocatione | hole |  | high | co |
| 537 | `supplied` | 9v | seg-b1-c4p55-temer-occasione | hole |  | high | ch |
| 538 | `supplied` | 10r | seg-b1-c5p1-metafora-fondamento | hole |  | high | lo |
| 539 | `supplied` | 10r | seg-b1-c5p3-cristo-peccatori | hole |  | high | u |
| 540 | `supplied` | 10r | seg-b1-c5p3-cristo-peccatori | hole |  | high | m |
| 541 | `supplied` | 10v | seg-b1-c5p3-cristo-peccatori | hole |  | medium | i |
| 542 | `supplied` | 10v | seg-b1-c5p11-fondamento-castello | hole |  | high | nto |
| 543 | `supplied` | 10v | seg-b1-c5p13-esterno-interno | hole |  | high | qu |
| 544 | `supplied` | 11r | seg-b1-c5p19-mortificar-passioni | hole |  | high | re |
| 545 | `supplied` | 11r | seg-b1-c5p20-anime-principianti | hole |  | high | o f |
| 546 | `supplied` | 11v | seg-b1-c5p26-rammarico-quiete | hole |  | high | l |
| 547 | `supplied` | 11v | seg-b1-c5p28-distacco-spirito | hole |  | high | i |
| 548 | `supplied` | 12r | seg-b1-c5p28-distacco-spirito | omitted |  | high | ma |
| 549 | `supplied` | 12r | seg-b1-c5p33-finta-humilta | hole |  | high | bil |
| 550 | `supplied` | 12v | seg-b1-c5p41-rimedi-padre | hole |  | high | op |
| 551 | `supplied` | 13r | seg-b1-c5p49-humilta-contrario | hole |  | high | m |
| 552 | `supplied` | 13r | seg-b1-c5p51-voltare-mondo | hole |  | high | a |
| 553 | `supplied` | 13v | seg-b1-c5p51-voltare-mondo | hole |  | high | à l' |
| 554 | `supplied` | 14r | seg-b1-c6p5-obedienza-penitenza | hole |  | high | l |
| 555 | `supplied` | 14r | seg-b1-c6p8-vite-santi | hole |  | high | d |
| 556 | `supplied` | 14v | seg-b1-c6p16-approfittate-intelletto | hole |  | high | i |
| 557 | `supplied` | 15r | seg-b1-c6p18-conclusione | omitted |  | high | t |
| 558 | `supplied` | 20r | seg-b1-c11p3-fatiche-niente | hole |  | high | qui |
| 559 | `supplied` | 20v | seg-b1-c11p13-mondo-schernisce | hole |  | high | lto |
| 560 | `supplied` | 20v | seg-b1-c11p15-parole-aspre | hole |  | high | m |
| 561 | `supplied` | 20v | seg-b1-c11p15-parole-aspre | hole |  | high | l |
| 562 | `supplied` | 21r | seg-b1-c11p23-ripugnanza-merito | hole |  | high | li d |
| 563 | `supplied` | 21v | seg-b1-c11p23-ripugnanza-merito | hole |  | high | l |
| 564 | `supplied` | 21v | seg-b1-c11p30-obedienza-toglie | hole |  | high | gli |
| 565 | `supplied` | 22r | seg-b1-c11p42-frutti-fanciulli | hole |  | high | al |
| 566 | `supplied` | 22v | seg-b1-c11p50-contadino-diligente | hole |  | high | r |
| 567 | `supplied` | 23r | seg-b1-c11p56-principianti-forze | hole |  | high | co |
| 568 | `supplied` | 23r | seg-b1-c11p58-carita-cura | hole |  | medium | l |
| 569 | `supplied` | 23r | seg-b1-c11p58-carita-cura | hole |  | high | tra |
| 570 | `supplied` | 23v | seg-b1-c11p64-cieca-obedienza | hole |  | high | e |
| 571 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | p |
| 572 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | i e |
| 573 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | a co |
| 574 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | d h |
| 575 | `supplied` | 23v | seg-b1-c11p66-fidare-al-padre | hole |  | high | e |
| 576 | `supplied` | 66v | seg-b2-c2p9-secretum | stain |  | medium | i |
| 577 | `supplied` | 70v | seg-b2-c3p8-proibir-lettura | omitted |  | medium | darà questo |
| 578 | `supplied` | 71v | seg-b2-c3p15-non-humore | omitted |  | high | ta |
| 579 | `supplied` | 73v | seg-b2-c4p8-enumerazione-sensi | stain |  | medium | ro |
| 580 | `supplied` | 75r | seg-b2-c5p4-liberta-quiete | omitted |  | medium | a |
| 581 | `supplied` | 75r | seg-b2-c5p4-liberta-quiete | omitted |  | medium | n |
| 582 | `supplied` | 75r | seg-b2-c5p5-timor-di-dio | omitted |  | medium | s |
| 583 | `supplied` | 75v | seg-b2-c5p8-dispositione-sponsale | stain |  | medium | qua |
| 584 | `supplied` | 80v | seg-b2-c7p1-raccoglimento-quiete | editorial |  | medium | isc |
| 585 | `supplied` | 81v | seg-b2-c7p4-sameritana | stain |  | medium | ia |
| 586 | `supplied` | 82r | seg-b2-c7p10-sensi-non-persi | stain |  | medium | ora |
| 587 | `supplied` | 82v | seg-b2-c7p10-volonta-fragilta | editorial |  | medium | con |
| 588 | `supplied` | 83r | seg-b2-c7p17-volonta-opera | editorial |  | medium | a |
| 589 | `supplied` | 84r | seg-b2-c7p21-terza-sospensione | editorial |  | medium | o |
| 590 | `supplied` | 86r | seg-b2-c7p35-effetti-falsi | editorial |  | medium | a |
| 591 | `supplied` | 88r | seg-b2-c8p3-abbandono-corpo | stain |  | high | e |
| 592 | `supplied` | 92r | seg-b2-c8p13-unione-attuale | stain |  | high | ua |
| 593 | `supplied` | 94v | seg-b2-c8p17-uscita-effetti | hole |  | high | to |
| 594 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | 'a |
| 595 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | io |
| 596 | `supplied` | 104v | seg-b2-c9p8-gelosia | illegible |  | medium | ge |
| 597 | `supplied` | 108r | seg-b2-c9p32-chiusa-bassello | damage |  | high | co |
| 598 | `supplied` | 108r | seg-b2-c9p32-chiusa-bassello | damage |  | high | utt |
| 599 | `supplied` | 108v | seg-b2-c10p4-horto-aura | damage |  | medium | i |
| 600 | `supplied` | 137v | - | heading-omitted |  | high | Capitolo vigesimo |
| 601 | `supplied` | 137v | seg-b2-c20p3-artefice-fuoco | damage |  | medium | e |
| 602 | `supplied` | 138r | seg-b2-c20p4-attonita-assorbita | damage |  | medium | sì |
| 603 | `supplied` | 138v | seg-b2-c20p8-alligirimenti | damage |  | medium | nd |
| 604 | `supplied` | 139r | seg-b2-c20p12-principi-sollievi | damage |  | medium | orti |
| 605 | `supplied` | 139v | seg-b2-c20p18-scoltore-statua | damage |  | medium | bel |
| 606 | `supplied` | 140r | seg-b2-c20p24-abbandono-unione | damage |  | medium | poi |
| 607 | `supplied` | 141v | seg-b2-c20p39-olio-balsami | damage |  | medium | d |
| 608 | `supplied` | 142r | seg-b2-c20p42-disciplina | damage |  | medium | ua |
| 609 | `supplied` | 143r | seg-b2-c21p1-artefice-fuoco | hole |  | medium | r |
| 610 | `supplied` | 144r | seg-b2-c21p4-serrate-porte | hole |  | medium | a |
| 611 | `supplied` | 144r | seg-b2-c21p4-serrate-porte | hole |  | medium | sì |
| 612 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | fic |
| 613 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | s |
| 614 | `supplied` | 144v | seg-b2-c21p6-tre-notti | hole |  | medium | c |
| 615 | `supplied` | 145r | seg-b2-c21p6-tre-notti | hole |  | medium | rt |
| 616 | `supplied` | 145v | seg-b2-c21p8-purga-passioni | damage |  | medium | delli sensi |
| 617 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | tre |
| 618 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | damage |  | low | supeditate |
| 619 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | d |
| 620 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | per |
| 621 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | art |
| 622 | `supplied` | 145v | seg-b2-c21p9-resta-il-male | hole |  | medium | l |
| 623 | `supplied` | 146r | seg-b2-c21p11-iam-hiems | hole |  | medium | er |
| 624 | `supplied` | 147r | seg-b2-c21p14-statua-legno | hole |  | medium | r |
| 625 | `supplied` | 147v | seg-b2-c21p16-purga-lunga | hole |  | medium | D |
| 626 | `supplied` | 149r | seg-b2-c21p21-torniamo-patire | hole |  | medium | in |
| 627 | `supplied` | 149v | seg-b2-c21p23-tentazioni-scrupoli | hole |  | medium | ca |
| 628 | `supplied` | 151v | seg-b2-c21p31-contadino-prencipe | hole |  | medium | sa |
| 629 | `supplied` | 152r | seg-b2-c21p33-abbandono-naturale | hole |  | medium | l |
| 630 | `supplied` | 159r | - | hole |  | medium | e |
| 631 | `supplied` | 160r | seg-b3-c2p5-sposo-quiete | hole |  | medium | e |
| 632 | `supplied` | 160v | seg-b3-c2p12-castello-fondo | hole |  | medium | u |
| 633 | `supplied` | 161r | seg-b3-c2p13-castellano-secreto | hole |  | medium | e |
| 634 | `supplied` | 161v | seg-b3-c2p18-pace-continua | hole |  | medium | io |
| 635 | `supplied` | 162r | seg-b3-c2p20-autonomia-direttore | hole |  | medium | a |
| 636 | `supplied` | 162v | seg-b3-c3p1-santamadre | hole |  | medium | i |
| 637 | `supplied` | 163r | seg-b3-c3p5-propriastima | hole |  | medium | nt |
| 638 | `supplied` | 163v | seg-b3-c3p7-statuette | hole |  | medium | a |
| 639 | `supplied` | 163v | seg-b3-c3p7-magnificar | hole |  | medium | i |
| 640 | `supplied` | 164v | seg-b3-c3p14-mirabilia | hole |  | medium | modo |
| 641 | `supplied` | 164v | seg-b3-c3p14-mirabilia | hole |  | medium | arse |
| 642 | `supplied` | 165v | seg-b3-c4p8-conclusio | hole |  | medium | à |
| 643 | `supplied` | 166v | seg-b3-c5p6-non-capace-pena | hole |  | medium | e |
| 644 | `supplied` | 167r | seg-b3-c5p7-amore-prossimo | hole |  | medium | i |
| 645 | `supplied` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  | medium | e |
| 646 | `supplied` | 167r | seg-b3-c5p9-non-desiderar-morte | hole |  | medium | o |
| 647 | `supplied` | 169r | seg-b3-c6p8-innocenza-guardia | hole |  | high | e |
| 648 | `supplied` | 169r | seg-b3-c6p10-impassibilita-guardia | hole |  | high | a |
| 649 | `supplied` | 169r | seg-b3-c6p10-impassibilita-guardia | hole |  | high | n |
| 650 | `supplied` | 170r | seg-b3-c6p15-adamo-guardia | hole |  | high | à |
| 651 | `supplied` | 170r | seg-b3-c6p15-adamo-guardia | hole |  | high | a |
| 652 | `supplied` | 170v | seg-b3-c6p19-amor-sensibile-antitesi | stain |  | medium | n |
| 653 | `supplied` | 170v | seg-b3-c6p19-amor-sensibile-antitesi | hole |  | medium | ano |
| 654 | `supplied` | 173v | seg-b3-c7p7-glossa-impeccabilita-consenso | hole |  | medium | s |
| 655 | `supplied` | 174v | seg-b3-c7p17-glossa-fortezza-timore | hole |  | low | deve temere |
| 656 | `supplied` | 175v | seg-b3-c8p2-roma | hole |  | medium | v |
| 657 | `supplied` | 177r | seg-b3-c8p15-lambino | hole |  | medium | a |
| 658 | `supplied` | 177v | seg-b3-c8p18-bocca-sostanza | hole |  | medium | a |
| 659 | `supplied` | 179r | seg-b3-c8p27-continua-oratione | hole |  | medium | oratione |
| 660 | `supplied` | 197r | seg-b3-c16p3-distinzione-unione | hole |  | medium | c |
| 661 | `supplied` | 200r | seg-b3-c16p25-allegoria-re | hole |  | medium | ret |
| 662 | `supplied` | 200r | seg-b3-c16p25-allegoria-re | hole |  | medium | n |
| 663 | `supplied` | 201r | seg-b3-c16p31-impossibile-cadere | hole |  | medium | a |
| 664 | `supplied` | 201r | seg-b3-c16p31-impossibile-cadere | hole |  | medium | P |
| 665 | `supplied` | 207r | seg-b3-c19p3-precisazione-gratia | hole |  | medium | e |
| 666 | `supplied` | 207r | seg-b3-c19p3-precisazione-gratia | hole |  | medium | Anch |
| 667 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | ra |
| 668 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | e |
| 669 | `supplied` | 207v | seg-b3-c19p6-definizione-volonta | hole |  | medium | ass |
| 670 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | g |
| 671 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | c |
| 672 | `supplied` | 208r | seg-b3-c19p8-precisazione-contemplatione-infusa | hole |  | medium | re |
| 673 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | sa |
| 674 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | rl |
| 675 | `supplied` | 209r | seg-b3-c19p16-precisazione-sposalitio-sostanza | hole |  | medium | iù |
| 676 | `supplied` | 209v | seg-b3-c19p22-partecipazione-corpo | hole |  | medium | me |
| 677 | `supplied` | 219r | - | hole |  | medium | enta |
| 678 | `supplied` | 220v | seg-b3-c24p10-distinzione-interni | hole |  | medium | cu |
| 679 | `supplied` | 220v | seg-b3-c24p12-abbandono-padre | hole |  | medium | n |
| 680 | `supplied` | 220v | seg-b3-c24p14-critica-padri | hole |  | medium | c |
| 681 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | esse |
| 682 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | nza |
| 683 | `supplied` | 221r | seg-b3-c24p16-glossa-humanita | hole |  | medium | star |
| 684 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | medium | o pare |
| 685 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | e |
| 686 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | r |
| 687 | `supplied` | 242r | seg-b3-c32p2-incomincio | hole |  | high | r |
| 688 | `supplied` | 242r | seg-b3-c32p2-incognito-ineffabile | hole |  | high | a |
| 689 | `supplied` | 242v | seg-b3-c32p2-incognito-ineffabile | hole |  | high | v |
| 690 | `supplied` | 242v | seg-b3-c32p3-trasformazione-crocifisso | hole |  | high | l |
| 691 | `supplied` | 242v | seg-b3-c32p5-notte-luce | hole |  | high | in |
| 692 | `supplied` | 242v | seg-b3-c32p5-notte-luce | hole |  | high | è |
| 693 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | croci |
| 694 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | sì co |
| 695 | `supplied` | 246r | seg-b3-c34p1-distinzione-crocifisso | hole |  | high | li |
| 696 | `supplied` | 246v | seg-b3-c34p3-identita-distinte | hole |  | high | ù |
| 697 | `supplied` | 247r | seg-b3-c34p7-effetti-taciuti | hole |  | high | ivon |
| 698 | `supplied` | 247r | seg-b3-c34p7-effetti-taciuti | hole |  | high | no |
| 699 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | che |
| 700 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | a |
| 701 | `supplied` | 247v | seg-b3-c34p12-croce-sempre | hole |  | medium | icco |
| 702 | `supplied` | 248r | seg-b3-c34p13-tentatione-agostino | hole |  | high | i |
| 703 | `supplied` | 248v | seg-b3-c34p18-silentio-comparazione | hole |  | high | ne |
| 704 | `supplied` | 248v | seg-b3-c34p18-silentio-comparazione | stain |  | medium | e |
| 705 | `supplied` | 256v | seg-b3-c38p4-aridita-continua | hole |  | high | vo |
| 706 | `supplied` | 257r | seg-b3-c38p8-discernimento-brama | hole |  | high | ti |
| 707 | `supplied` | 257v | seg-b3-c38p10-tantalo | hole |  | high | i |
| 708 | `supplied` | 257v | seg-b3-c38p10-tantalo | hole |  | high | dre |
| 709 | `supplied` | 257v | seg-b3-c38p11-benevolenza-honore | hole |  | high | he |
| 710 | `supplied` | 257v | seg-b3-c38p13-persecutione-terzapersona | hole |  | high | ar |
| 711 | `supplied` | 257v | seg-b3-c38p13-persecutione-terzapersona | hole |  | high | re |
| 712 | `supplied` | 259r | seg-b3-c39p4-deificatione-imagine | hole |  | high | ic |
| 713 | `supplied` | 259v | seg-b3-c39p5-precisazione-matrimonio | hole |  | medium | perita |
| 714 | `supplied` | 260r | seg-b3-c39p12b-veemenza | hole |  | medium | tro si |
| 715 | `supplied` | 260r | seg-b3-c39p12b-veemenza | hole |  | medium | dal |
| 716 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | stain |  | medium | re |
| 717 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d |
| 718 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d in |
| 719 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | d a |
| 720 | `supplied` | 260v | seg-b3-c39p13-silentio-annientamento | hole |  | high | in |
| 721 | `supplied` | 261r | seg-b3-c39p13-silentio-annientamento | hole |  | high | nel |
| 722 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | rtù |
| 723 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | st' |
| 724 | `supplied` | 261v | seg-b3-c39p19-ricchezza-virtu | hole |  | high | é |
| 725 | `supplied` | 262r | seg-b3-c39p20-salamandra | hole |  | medium | tan |
| 726 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | p |
| 727 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | ti |
| 728 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | pro |
| 729 | `supplied` | 262r | seg-b3-c40p2-cella-intima | hole |  | medium | ità |
| 730 | `supplied` | 262v | seg-b3-c40p2-cella-intima | hole |  | medium | t |
| 731 | `supplied` | 262v | seg-b3-c40p3-sonno-corpo | hole |  | medium | ugiato |
| 732 | `supplied` | 262v | seg-b3-c40p3-sonno-corpo | hole |  | medium | ett |
| 733 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | a |
| 734 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | s |
| 735 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | a |
| 736 | `supplied` | 262v | seg-b3-c40p5-morte-apparente | hole |  | medium | ho |
