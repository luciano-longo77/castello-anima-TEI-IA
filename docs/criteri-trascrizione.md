# Criteri di trascrizione e normalizzazione
## Intertestualità sotto sorveglianza
### *Modello TEI-driven e AI-assisted per l'analisi di citazioni, glosse e rimandi nel Castello dell'anima*

[![TEI P5](https://img.shields.io/badge/TEI-P5-334155)](https://tei-c.org/) [![Castello dell'anima](https://img.shields.io/badge/Castello%20dell%27anima-7b2d3b)](https://github.com/luciano-longo77/castello-anima-TEI-IA)

**Autrice**: Teresa di San Geronimo (Anna La Longa, 1670–post 1703)  
**Editor**: Luciano Longo  
**Licenza**: CC BY 4.0

*Edizione digitale del **Castello dell'anima** di Teresa di San Geronimo (Anna La Longa),
ms. Palermo, Biblioteca Comunale, 2 Qq E 29.*

Questo documento fissa **una volta per tutte** le procedure di normalizzazione applicate al testo.
È la fonte di autorità della politica editoriale: nell'encoding TEI il testo è dato **già
nella forma interpretativa costituita**, senza marcare inline i singoli passaggi
diplomatica → interpretativa. Le procedure qui dichiarate valgono per l'intero corpus e sono
richiamate nel `teiHeader` (`encodingDesc/editorialDecl`).

> **Modello editoriale.** Trascrizione **interpretativa moderatamente interventista** (non
> diplomatica conservativa): si ammoderna e regolarizza grafia e interpunzione per la
> leggibilità, conservando i tratti linguistici significativi. Nell'encoding **non compaiono
> elementi diplomatici** (`orig`/`reg`, `sic`/`corr`, `abbr`/`expan`, correzioni grafiche
> `subst`/`del`/`add` d'ambito grafico): l'unico apparato marcato è quello **sostanziale**
> (`app`/`lem`/`rdg`, varianti d'autrice nei punti teologicamente sensibili). Le integrazioni
> editoriali restano segnalate (`supplied`/`gap`).

---

## 1. Normalizzazioni grafiche **silenziose**
Applicate senza segnalazione inline (responsabilità dell'editore, `#editor`, dichiarata qui).

### 1.1 Segni diacritici
Adeguati all'uso moderno:

| Forma del testimone | Forma normalizzata |
|---|---|
| `buon'animo` | `buon animo` |
| `ed'` + vocale | `ed` + vocale |
| `poiche` / `poi che` (causale) | `poiché` |
| `perche` / `per che` | `perché` |

### 1.2 Alternanze regolarizzate

| Testimone | → |
|---|---|
| `à` / `hà` / `a` (prep.) | `a` |
| `ò` / `hò` / `o` (cong. disgiuntiva) | `o` |
| `hò` / `ho` / `ò` (verbo) | `ho` / `[h]o` |
| `quì` / `qui` | `qui` |
| `ne` / `né` | `né` |
| `se` / `sè` | `sé` |
| `si` / `sì` | `sì` |
| `perche` / `perché` | `perché` |

### 1.3 Unione e separazione delle parole
Conformate all'uso odierno: `per che > perché`; `inalto > in alto`; `egli > e gli`;
`nelei > né lei`; `nonsapeva > non sapeva`; `inquestitempi > in questi tempi`; ecc.

### 1.4 Maiuscole / minuscole
Normalizzate all'uso moderno: `Io > io`; `Padre / padre` (riferito alla guida spirituale)
`> padre`; `Statua / statua > statua`; `Divina / divina > divina`; ecc.

### 1.5 Punteggiatura
Ritoccata dove obsoleta o dove la piena intelligibilità del testo risulti compromessa. In
particolare i **due punti** del testimone (valore di pausa media) sono resi, secondo il
contesto, con punto e virgola o punto fermo.

### 1.6 Abbreviazioni
Sciolte **senza indicazione**: `d.a > detta`; `total.te > totalmente`; `final.te > finalmente`;
`dunq. > dunque`; `V.R. > Vostra Reverenza`.

---

## 2. Elementi **segnalati** (restano nell'encoding)

### 2.1 Integrazioni editoriali — `[ ]`
Le parentesi quadre segnalano sia le **integrazioni congetturali** sia quelle su **guasto
meccanico** (buco). Nell'encoding TEI:
- integrazione → `<supplied reason="…" resp="#editor" cert="…">…</supplied>`, con `@reason` fra i valori della
  [guida di codifica, §2.1](teiText-guida-codifica.md#21-vocabolari-chiusi-dichiarati-editorialdecl) (`hole`, `damage`, `omitted`, `editorial`…);
- lettere illeggibili entro il guasto (i `…` della Nota) → `<gap reason="illegible" unit="char" quantity="…"/>`.

### 2.2 Apparato sostanziale — solo `<app>`
I **ripensamenti della scrivente** e le varianti d'autrice teologicamente rilevanti sono
resi con l'apparato in segmentazione parallela `app`/`lem`/`rdg` (il `lem` è l'ultima volontà).
Le cassature all'interno delle lezioni si trascrivono, nell'apparato, entro parentesi
uncinate `< >`. **Nessun altro elemento diplomatico** è marcato inline nel testo di lettura.

**Fonte dell'apparato del Libro II.** L'apparato d'autrice dei capitoli II.1-5, II.7-10, II.20 e
II.21 è ricavato dalla trascrizione diplomatica dell'editore (`castelloI_II.doc`, Libri I e II) e
confrontato con l'apparato di pagina della sua trascrizione interpretativa. Il testo di lettura
resta quello dell'interpretativa. In questo libro valgono le regole seguenti:
- dove la diplomatica e l'interpretativa divergono, vale l'interpretativa, che coincide con
  l'edizione: se leggono l'intervento in modo diverso, si codifica la lettura dell'interpretativa; se
  lo registra solo la diplomatica e l'interpretativa tace, l'intervento non entra in apparato;
- fanno eccezione i luoghi che l'editore ha riscontrato sull'autografo il 30/12/2026: II.21 § 10
  (c. 146r), II.10 § 14 (c. 110v), II.3 (c. 69v) e II.21 § 25 (c. 150v);
- per decisione dell'editore restano in apparato anche le quattro integrazioni marginali che solo la
  diplomatica segnala come tali: II.2 § 1 (c. 64r), II.3 § 8 (c. 70v), II.3 § 14 (c. 71v) e II.5 § 5
  (c. 75r). Portano `cert="low"`, salvo II.3 § 8, che segue la regola dell'inchiostro «diverso»;
- se le fonti concordano sull'intervento e solo la diplomatica ne precisa l'inchiostro più scuro,
  `cert="medium"`;
- inchiostro più scuro → `#ink_3-dark`; inchiostro detto soltanto «diverso» → `#ink_2` con
  `cert="medium"`, come le glosse di III.7, di I.4 (c. 9r) e di III.5 (c. 167r); inchiostro più chiaro → `#ink_1`, perché nessuna mano dichiarata gli corrisponde;
- parola ricalcata con inchiostro più scuro, a testo invariato → `<retrace hand="#ink_1" cert="low">`;
- restano fuori dall'apparato le correzioni di singole lettere, le false partenze, le virgole
  cassate, le parole di richiamo a piè di pagina, i segni e le macchie.

**Inchiostro delle aggiunte del Libro III.** Le trascrizioni dell'editore dicono «inchiostro diverso».
L'attribuzione allo strato tardivo `#ink_3-dark` poggia sulla descrizione dell'Introduzione di
Rosa Casapullo all'edizione (p. 9), secondo la quale le aggiunte del terzo libro sono «tutte
accomunate dal colore dell'inchiostro, di un bruno più scuro rispetto a quello sbiadito adoperato nel
corpo del testo». Segue questa fonte anche III.38 § 20 (c. 258v, «Qui mi dichiaro che Dio non afflige
tentando…»), che l'Introduzione cita fra quelle aggiunte (`cert="medium"`). Fanno eccezione, per
decisione dell'editore, le tre glosse di III.7 e quella di III.5 (c. 167r), che restano `#ink_2`.

### 2.3 Convenzioni di supporto
- `/` (nel testo-fonte) = fine di ogni carta → in TEI `<pb n="…"/>`.
- Numero di carta tra parentesi tonde `( )` → in TEI l'attributo `@n` su `<pb>`.
- Se il cambio di carta cade in un tratto che il campione non comprende, il `<pb>` sta all'inizio del primo testo codificato di quella carta. I capitoli del Libro II compresi nel campione sono dati per intero, con i cambi di carta nel punto della trascrizione; la regola vi si applica solo a 137v, all'inizio di II.20, di cui il campione comprende la seconda parte.
- Note filologico-linguistiche e note di commento **unificate**.

---

## 3. Responsabilità e attribuzione
Le normalizzazioni grafiche e gli scioglimenti di abbreviazione (§1) sono responsabilità
dell'editore (`#editor`) e sono dichiarati **qui una volta per tutte**: non si ripete
`@resp` sui singoli luoghi. Restano attribuiti e certificati per-istanza (`@resp` + `@cert`)
i soli interventi **sostanziali o congetturali**: le integrazioni (`supplied`, di norma
`cert="medium"` salvo diversa valutazione) e le varianti dell'apparato (`app`/`rdg`).

*Fonte: Nota al testo, §2 «Criteri di trascrizione».*
