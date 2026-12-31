# Reproduction and proof audit

The evidence directory records an actual build and proof check. Start with [the statement contract](audit/Contract.lean) and [the proof map](docs/PROOF_MAP.md). A successful build establishes type correctness in the pinned environment. The contract, dependency audit, kernel replay and external check address additional questions.

## Recorded checks

| Stage | Result | Evidence |
|---|---|---|
| Source identity | 219 previous Lean files identical to the pinned Git archive, plus 26 new modules and their umbrella | [Upstream inventory](evidence/upstream.json) |
| Project build | All 246 Lean files built with an initially absent project build directory. Lake reported 6,322 jobs including dependencies. | [Command and times](evidence/build.json), [log](evidence/build.log), [pins](evidence/pins.json) |
| Statement contract | 13 elaborated examples, including full-measure quantifiers, signs, complete solutions, the two time orientations and the specified contact point | [Source](audit/Contract.lean), [printed types](evidence/contract.log) |
| Axioms | 154 public theorem or lemma declarations in the new modules and 15 selected upstream interfaces, all checked individually | [List](audit/roots.txt), [statements queried](audit/Axioms.lean), [results](evidence/axioms.log) |
| Kernel replay | 52,181 declarations accepted and matched, starting with an empty Lean kernel environment | [Replay program](audit/Replay.lean), [log](evidence/replay.log) |
| External recheck | All 169 named theorem records present in a 402,775,985-byte leanexport file checked by Nanoda with exit code 0 | [Durations, return codes and hashes](evidence/verification.json) |
| Graph | 246 modules, 341 internal imports, 129,026 direct reference records and 804 project paths from eight selected entries | [Imports](evidence/modules.dot), [direct uses](evidence/direct-uses.tsv), [paths](evidence/proof-paths.tsv), [counts](evidence/reachability.json) |
| Repeat run | Separate source extraction, fresh project build, regenerated root list and repeated checks | [Comparison](evidence/reproduction.json) |

Both runs used prebuilt dependencies at the pinned revisions. This procedure rebuilt the complete project twice on the same host. It did not rebuild the Lean compiler or all of Mathlib from source. All 253 formal input files, 169 root names, nine dependency revisions, the ten compared logs and graph files, and the export SHA-256 matched. The two build logs record different timing data.

## Reproduce the check

Use a fresh extraction. Before generating new evidence, run the integrity check from the top-level directory.

```sh
python -B scripts/check_bundle.py
```

The manifest covers the distributed files except `SHA256SUMS` itself. Compare the archive digest separately when supplied. SHA-256 checks detect byte changes and do not authenticate the author. A new build replaces logs, timings and some generated files. Use a second extraction to retain an untouched snapshot.

The recorded environment was 64-bit Windows, Python 3.10.0, Git 2.42.0 and Elan 4.5.0. Use Python 3.10 or later with Git and Elan on the executable search path. The [toolchain file](Proof/lean-toolchain) selects Lean 4.36.0, [commit 611c117b](evidence/version.log). [Lake](Proof/lakefile.toml) pins Mathlib to `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Keep [the lock file](Proof/lake-manifest.json) so all nine dependencies stay fixed. A first installation downloads the toolchain, dependency repositories and Mathlib cache. Allow space for the dependencies, the build and a temporary export of about 403 MB.

```sh
cd Proof
lake exe cache get
cd ..
python -B scripts/build.py
python -B scripts/roots.py
python -B scripts/verify.py --external
python -B scripts/paths.py
python -B scripts/modules.py
python -B scripts/check_bundle.py --after-build
```

The final command checks the regenerated audit records and the immutable source checksums. Its counts refer to this snapshot. The cache step can be skipped if the pinned dependencies and their compiled artifacts are already present. The build script defaults to four Lean threads, overridable with `LEAN_NUM_THREADS`. It checks dependency HEADs, tracked changes and nonignored untracked Lean files. The audit runs separately using one Lean thread. Running `python -B scripts/verify.py` without `--external` performs the contract, axioms and kernel checks only. The full command expects `leanexport` and `nanoda_bin` alongside the executable identified by `elan which lean` in `Proof`. The formal audit uses only Python's standard library.

## What was checked

1. **Statements.** [Contract.lean](audit/Contract.lean) is outside the proof library. It spells out the target and the two full-family quantifiers, tests the stronger individual statement for actual solutions, and checks both applications. It reuses the project definitions of the equations, chart and named sets. A reader should compare these definitions with the source papers using [the literature review](PRIOR_ART.md).
2. **Public roots.** [roots.py](scripts/roots.py) scans declarations using this source tree's formatting convention. It adds 15 upstream results, rejects duplicates, checks key names and generates the audit queries. The lists are fixed in the snapshot. The audit rejects missing compiled project files and scans proof sources for prohibited declarations and placeholders. Kernel checks operate on dependencies even when they are private helpers or absent from the root list.
3. **Axioms.** The 169 reports use subsets of `propext` (propositional extensionality), `Classical.choice` and `Quot.sound` (soundness of quotients). Of these, 166 use all three, two use propositional extensionality and quotient soundness, and one uses propositional extensionality alone. No additional axiom, admitted proof or conjectural input occurs in the audited closure. Conditions such as the vacuum constraints and positive chart coordinate are mathematical hypotheses.
4. **Kernel replay.** [Replay.lean](audit/Replay.lean) follows the constants used by the types and values, including mutually inductive families and quotient primitives. It rejects unsafe or partial dependencies and axioms outside the allowed set. The Lean kernel generates the three primitive quotient operations itself. After replay, every entry is compared against its original declaration. This uses the Lean kernel implementation again.
5. **Independent implementation.** [verify.py](scripts/verify.py) computed a cover of 12 entry points for the export command and included the required primitives. It parsed the resulting 3.1.0 NDJSON records and verified a theorem with a proof value for each of the 169 roots. Nanoda checked the export with hard failure on unpermitted axioms. The recorded [Nanoda log](evidence/nanoda.log) is empty because a successful invocation was silent. Check its exit code in [verification.json](evidence/verification.json). The temporary export is regenerated on demand. Its SHA-256 in the first run was `0d6554acba5bcdff7b4beaa8d3e45744dff5eea6d5c555f907f66ec39e6902a0`.
6. **Dependencies.** [modules.py](scripts/modules.py) checks for import cycles and unreachable project modules. [paths.py](scripts/paths.py) verifies paths from the main conclusions to sampling, steering, the finite route, passage and prior analytical inputs. The direct-use table lists edges out of project declarations encountered in the replay. The paths retain only project names and give one shortest path per reachable audited root. The full transitive replay also includes dependencies outside these tables.

## Rebuild the manuscript

The PDF and vector figure are included. From the package root, rebuild the figure if desired, then run Tectonic.

```sh
python -m pip install -r requirements.txt
python -B scripts/figure.py
cd paper
tectonic --untrusted paper.tex
```

The recorded run used ReportLab 4.5.1 and Tectonic 0.17.0+20260731 with cached TeX resources. The figure is drawn from the three analytic shear foliations. No trajectory simulation is used. Retaining the bundled `chords.pdf` removes the Python dependency for typesetting. In a separate regeneration the figure was byte-identical. The manuscript PDF differed at the file level. At 125 dpi all 14 rendered pages were identical, with 28 embedded fonts. The [comparison](evidence/reproduction.json) records these distinctions. PDF metadata, TeX resources and timings can differ between machines.

## Interpretation

The computational checks concern formal correctness and reproducibility within the stated toolchain. They cannot establish priority, the physical relevance of a chosen typicality convention or human peer review. The domain, definitions and remaining questions are explicit in [the paper](paper/paper.pdf) and [handoff](HANDOFF.md).
