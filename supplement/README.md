# Shadow or law? Reproducibility release

Reproducibility release of the paper *Shadow or law? Measured numbers as projections of an invariant whole, and a test
of which of them could be fixed by structure* (Oldřich Dvořák, 2026), version 2, December 2026; all versions: doi:10.5281/zenodo.23221014.

**Read `ERRATA.md` with the frozen files.** Cards, dossiers, keys, prompts, replies, protocols and result notes are byte for byte those of
version 1; the errata name what is wrong in them, first of all in the fourth reliability round and in the historical arm.

The agreement tests: round 1 inconclusive (alpha = 0.639), round 2 failed (0.389), round 3 (v3) failed (0.0955). In round 4 (v4) three
model families filed all 60 fresh quantities identically, but the run is void by its own protocol. The historical arm gave S = 6/6 and
F = 0/5 on cases reconstructed by us, recognised by every reader, and with a phrase in the dossiers that gives the key away. The census
labels are votes under the rule of the card. A later blind test, reported separately, did not support the use of the card as a screen for
unknown laws; the refusals counted here are no evidence that no law fixes those values.
This release preserves both tested instruments and their outputs. The census is programme-built and adjudicated by the author's programme. The shadow principle's universal
form and the source argument are argued in the paper, not computed here.

## Contents

- `ERRATA.md`: what is wrong in the frozen files (new in version 2).
- `version2/`: `recount.py`, an independent recount of the numbers that are new or reworded in version 2.
- `census/`: the census CSV and the adjudicated census tables (column dictionary in `census/README.md`).
- `reliability/`: the exact tested card, foreign and census-arm dossiers, sealed references, lane outputs and the
  checksum-pinned scorer with its driver.
- `reliability-v4/`: corrected card, fresh stratified draw, dossiers, prompts, keys, reply texts, pretest, validity summaries, scorer and historical arm.
- `adjudication/`: frozen adjudication rubrics and adjudication tables.
- `story/`: the story grammar, search population, selected-hit data and blinded lineup receipts; `rounding_residues.py` (new in version 2) finds the
  stored values that are products of rounding and gives hits and rates without them.
- `routes/`: the scoped route index.
- `arithmetic/`: the exact rational calculator with the uniform-circle arithmetic-null protocol.
- `figures/`: the standalone figure sources.
- `claims/`: the complete 164-claim register with grades and standing (Appendix F prints its 73 core cards).
- `SHA256SUMS` (per-file SHA-256 checksums), `provenance.json` (hash of the original and adaptation of each curated file),
  `requirements.txt`, `reproduce.py`, `check_receipts.py`.

## One command

From the directory that contains `supplement/`, with Python 3.13 and the versions in `requirements.txt`
(numpy 2.5.3, scipy 1.18.1, sympy 1.14.0, mpmath 1.3.0):

```sh
python -B supplement/reproduce.py
```

It recomputes from these files the v3, v4 and round-2 reliability coefficients, the census agreement and dispositions,
the arithmetic-null counts and tails, the story rates with and without products of rounding, the lineup ranks, the route-index counts and
the counts new in version 2. The run writes its output files anew; time stamps, line layout and local paths in them differ from the
shipped ones, the values do not. It makes no network requests and starts no model sessions; runtime is several minutes.

Historical missing sham receipts and absent per-route class assignments are disclosed, not replaced by synthetic data.

## Files over 10 MB

| path in `supplement.tar.gz` | bytes | SHA-256 |
|---|---:|---|
| `supplement/story/inputs/gfull_engine_exprs.csv.gz` | 48,344,619 | 5cf9069a396933967b6a4805ebecfbad8f0732f9b431d5ea21b4a41c289f89de |
| `supplement/story/receipts/population.npz` | 67,845,635 | 6662954abc6e42c02d43c452c54e1e97afcd453f6bf969ebf96dae788fcee0be |

The companion repository keeps these two files out of its git tree; they ship inside `supplement.tar.gz`, which the
Zenodo record holds and each major revision's GitHub release attaches as an asset. To rerun from a repository
checkout, take `supplement/` from that archive. The raw search population is stored gzip-compressed (lossless);
`story/story_independent.py` checks the SHA-256 of the decompressed bytes.

## Licence and citation

CC-BY-4.0. Cite the paper: doi:10.5281/zenodo.23221014 (all versions).
