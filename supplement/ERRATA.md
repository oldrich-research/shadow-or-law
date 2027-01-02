# Errata to the frozen files

Written December 2026 for version 2 of the paper. Cards, dossiers, keys, prompts, replies, protocols and result notes in this
package are byte for byte those of version 1 (doi:10.5281/zenodo.23221015), because they are what the readers saw and what they
answered. What is wrong in them is listed here. No vote was changed or asked again.

## Agreement test, fourth round (`reliability-v4/`)

| file | what it says | what holds |
|---|---|---|
| `RESULT_V4.md` | "STRONG"; "repaired and confirmed on fresh data under a new preregistration" | Observed: all three readers filed all 60 items alike. `PROTOCOL_V4.md`, "Order of operations", wants draw, dossiers and keys sealed before the trial of the wording and says "Any deviation without an addendum voids the run". The only seal (`seal_v4.json`, 08:04:24Z) covers everything and was made after the trial (`BUILD_LOG.md`, replies at 08:00:51Z and 08:04:24Z); "Addenda" is empty. By its own letter the run is void. |
| `RESULT_V4.md` | "ratio named G 32, M 33, C 33, none 6 per lane" | The rest of the 43 unit-bearing items stopped at the epoch step: q46, q52, q58, q60 (obliquities) and q03 (Earth's mean temperature). On q03 M and C also named a ratio. |
| `RESULT_V4.md`, step 5 "1.0" | agreement one | Step 5 was reached on three items (q22, q39, q49), all with one label; on these alone the coefficient is undefined. |
| `PROTOCOL_V4.md` | "ground truth from the history of physics, not from any model" | Cases, dossiers and key were chosen and written by a language model, claude-opus-5-5, the model of lane C. |
| `receipts/PROTOCOL_V4.sha256` | 99ff717a... | This is the hash of our internal text. The copy here, without operational identifiers, has dcad649a... |

## Historical arm (`reliability-v4/hist/`)

All eleven dossiers carry the line "measurement as published at the knowledge state described below". They are reconstructions
from later accounts, not transcriptions; where no source is named below, the stated error is our estimate and we know of no
published one. The knowledge states of the six cases keyed POSITIVE, and of none of the five keyed NEGATIVE, contain "no theory",
"no accepted theory" or "no principle".

| file | what is wrong or missing |
|---|---|
| `h03.md` | Joins two dates. 0.00119(5) is Kusch and Foley, Phys. Rev. 74, 250 (received 19 April, published 1 August 1948), after Schwinger's calculation, Phys. Rev. 73, 416 (15 February 1948). "No finite prediction of any correction is available" is false for a state in which the shift of the hydrogen levels "has just been measured": Bethe's finite value, 1040 megacycles, is in Phys. Rev. 72, 339 (15 August 1947). |
| `h06.md` | "the evidence is strong for each number", for protons and for neutrons: 126 had been seen only for neutrons (M. Goeppert Mayer, Nobel Lecture 1963, sections 2 and 5: the same numbers hold for both, "126, which occurs only for neutrons"). |
| `h09.md` | "individual successive gap ratios 1.79-2.23": with a body at 2.8 astronomical units the orbits give 0.82, 1.89, 2.44, 1.88, 1.80, 2.23. The first and third are outside. |
| `h01.md` | "about 0.003" is our estimate. The key ("exactly 2") holds in the ideal-gas limit. |
| `h07.md` | "1.333 +- 0.005" has no source. The key ("exactly 4/3") holds in LS coupling with spin factor 2. |
| `h08.md` | 9.81 is a rounded local value; the conventional standard acceleration is 9.80665 m/s^2 exactly. |
| `h10.md` | The value is the ratio of the wavelengths 6562.10 and 4860.74 quoted by Balmer (1885); the error 0.00004 is our estimate and not a published one; the ratio differs from 27/20 by 0.00002. The state is that before Balmer's formula. The key holds at leading order. |
| `h11.md` | "There is no physical theory of what moves the planets": Kepler had proposed a causal one in 1609 (*Astronomia nova*); what was missing is the later dynamical derivation of the exponent. The scatter 0.003 is our estimate. |
| `h02.md`, `h04.md`, `h05.md` | No source is named for the ranges and errors. |

## Census dossiers (`reliability/census/dossiers/`)

None of these corrections touches the reason on which a label rests.

| file | printed | correct |
|---|---|---|
| `c01.md` | source "abstract and Table 1" | the exponents stand in the introduction of arXiv:1603.04436, where Fig. 1 is discussed |
| `c08.md` | second ratio 19.254 | 19.252 from the listed means. The first ratio does not change with epoch while both densities fall as a^-3; only the second, with dark energy, does |
| `c12.md` | width ratio 1.467e-24 | 1.4664e-24 |
| `c17.md` | A_L = 1.180 | this is the fitted value; the label already governed rests on 1, the value that lensing theory itself gives |
| `c19.md` | - | the angle would also change for a later observer; the card gives it as an example of history |
| `c22.md` | - | a bundle: r_drag refers to a fixed event, H0 r_drag/c and its inverse change with epoch |
| `c23.md` | 4.669201609103... | approximately 4.669201609103: the abstract of the article prints this rounded value with dots, its text 4.6692016091029...; the dossier names no physical carrier |
| `c26.md` | N_eff = 2.99 +- 0.17 from TT,TE,EE+lowE+lensing | that value includes BAO data; without them 2.89 (Planck 2018 VI, Eq. 67b and Table 4) |
| `c31.md` | Hawking (1975), p. 204 | p. 203, end of section 1 |
| `c40.md` | 0.000015 fm^2 experimental and 0.000018 fm^2 theoretical; "Pachucki, Komasa and Puchalski" | 0.000015 theoretical, 0.000018 experimental; Puchalski, Komasa and Pachucki |
| `c52.md` | r_0.002 < 0.056 with BK15 and BAO | < 0.058 with BAO (Planck 2018 VI, Eq. 44); 0.056 is the value without BAO (Planck 2018 X, Table 3) |
| `c56.md` | "common antiunitary symmetry" | generalized CP symmetry: one unitary matrix acting on the complex-conjugated flavour multiplets |
| `c64.md` | "Table 10.3" | Table 10.2 of the same review |

## Cards (`reliability/card_v3.md`, `reliability-v4/card_v4.md`)

- Premise X is written as "one common antiunitary symmetry"; read: generalized CP symmetry, as for `c56.md`.
- "None of these appears in your dossier set" was true for the agreement test and false in the census arm: the examples touch 27
  of the 74 rows, the surviving candidate c56 among them (`reliability/census/leak_rows.tsv`).
- The worked example files a lepton anomaly as already governed. The same card gives free and hadronic inputs priority over a
  perturbative formula, and all three anomalies depend on the free input alpha. The rows c18, c28 and c55 were filed by two rules.
- "cosmic age in Planck times 1103" is the count for H0 t0; "2/57" is the deficit of the spectral index, not the index.
- Card v4 calls CONSTANT an otherwise eligible value that no theory explains or adjusts. This nominates a value; it does not show
  that every completion gives the same one.

## Adjudication (`adjudication/`, `census/ADJUDICATION_CENSUS.md`)

- "a_mu stays HISTORY (hadronic inputs value-setting at measured precision)": the hadronic part of the electron anomaly,
  1.693(12)e-12 (CODATA 2022, Eq. 85), is nine times the uncertainty of the value in `c28.md`, so this reason does not separate the two.
- The rubric foresees "no forced verdict" for a defective dossier. Row c23 has one and was nevertheless printed as already governed.
- Rows c15, c17, c48 and c62 had three different labels. The printed one is our choice. The count of 73 did not depend on it: in every
  one of the 73 rows at least two of the three votes were against candidacy.
- `adjudication/v3/ADJUDICATION_V3.md`: the 45 stops of lane M do not all carry the template sentence; 40 do. The other five are
  q33, q39, q56 (named combinations, where all three lanes stopped) and the controls q06 and q22.

## Rounds 1 and 2 (`reliability/historical/`)

- The readers named fable, astra and sol in the files are one Anthropic and two OpenAI models, not three model families.
- In round 2 the items of the reader fable were answered in two sessions, q01 to q11 and q12 to q66, after an interruption.
- The ten corrections of reference labels in round 2 were made by the writer of these labels alone. The protocol of September asks for
  a council of several model families for each departure of the majority from the reference.

## Formula search (`story/`)

- `story_replay.json`, `receipts/`, `protocol/ADJUDICATION.md` count every stored value. 334 of the 8,684 values in the range of the
  targets are zero or undefined in exact arithmetic (`rounding_residues.tsv`). `rounding_residues.json` gives hits and rates without them.
  The decision (no weight) rests on the lineup and is unchanged.
- "test-retest 6/6": the six repeated items lay in the same packet as the originals.
