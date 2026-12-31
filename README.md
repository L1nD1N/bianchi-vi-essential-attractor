# The essential past attractor of exceptional vacuum Bianchi VI(−1/9)

**L1nD1N and OpenAI Codex (AI co-author)** · Research manuscript · 31 December 2026

[Read the paper](paper/paper.pdf) · [LaTeX source](paper/paper.tex) · [Proof guide](docs/PROOF_MAP.md) · [Verification](VERIFICATION.md) · [Prior work](PRIOR_ART.md)

## Result

In the expanding vacuum model, **the smallest set containing the past limit sets of almost all data consists of the Kasner circle and all three families of single transitions**. It is compact and invariant. Both signs are included wherever they occur in the chosen sector.

Take $A>0$ and $R_1\ge 0$. Use four-dimensional Lebesgue measure in the ratio chart $(\Sigma_3/A,R_3/A,N_-/A,R_1/A)$. A full family may omit any set of data of measure zero. Write $L(d)$ for the past limit set of the normalized solution from $d$. In the compact constraint space let $S$ be the set with $R_1\ge 0$, $A=0$ and at most one nonzero entry among $R_1,R_3,N_-$. Let $F$ reverse $R_3$ and $N_-$ together.

* **Full families.** Every full family realizes every point of $S$ as a past limit of a member, even before taking the closure of the union. There is a full family whose union of limit sets is exactly $S$. Consequently the intersection of those closed unions is $S$.
* **Individual solutions.** For almost every $d$, the equality $L(d)\cup F(L(d))=S$ holds simultaneously for the whole target. The same solution approaches every Kasner point and every single $R_1$ transition arbitrarily closely at arbitrarily late past-directed times.
* **Application.** One interior solution has non-isolated Kasner contact at the specified $K_0$ of [Cao, Paper III, p. 33](https://raw.githubusercontent.com/cjx18234230606-sys/Bianchi18/0a01d4e1b4381e9023e0f40bd09f7226636dba8e/Bianchi18-III.pdf#page=33). The formalization uses his equations and point explicitly.

The essential equality addresses the vacuum target of [Uggla, (39)](https://arxiv.org/pdf/1304.6905#page=19) and the vacuum specialization of [Hewitt, Horwood and Wainwright, (5.6)](https://arxiv.org/pdf/gr-qc/0211071#page=11) with the measure convention above. An individual signed equality without $F$ remains open here. The proof does not treat positive fluid density, prescribe visit frequencies or settle strong cosmic censorship.

## How the lower bound works

Assume a positive-volume family eventually avoids a neighborhood of a target and its sign partner. A compact restriction gives a common closed set trapping the tails. A moving time window produces a positive-measure family of limiting rays from those very tails. Integer matrices steer a ray to a prescribed open configuration **after** its observed starting position. A terminating sequence of reflections and a finite comparison with the differential equations recover all points along a physical transition. This contradicts the avoidance assumption. A countable basis gives simultaneous coverage for almost every datum.

The [previous study](https://github.com/L1nD1N/bianchi-vi-mixed-transitions/tree/54ac7be3f7720158db31ca5813ad722d81b4747c) supplies the opposite inclusion, the underlying flow and the finite comparison estimates. These source files are included unchanged. The new argument is in [Proof/Bianchi51](Proof/Bianchi51).

## Inspect or reproduce

Read [the expanded statements](audit/Contract.lean) first. The main declarations are [essential_attractor](Proof/Bianchi51/Main.lean), [typical_equations and least_capture](Proof/Bianchi51/Minimal.lean), [HHW.vacuum_attractor](Proof/Bianchi51/Vacuum.lean) and [Cao.nonisolated_contact](Proof/Bianchi51/Cao.lean).

Run in a fresh copy with Git, Elan and Python 3.10 or later. The full audit uses the pinned Lean toolchain with `leanexport` and `nanoda_bin`. It replaces the recorded build and audit logs in that copy.

```sh
python -B scripts/check_bundle.py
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

The recorded checks cover 169 declarations and an empty-environment replay of 52,181 declarations. An independent checker accepted an export containing all 169 named theorem records. See [the audit procedure and limits](VERIFICATION.md), [research record](RESEARCH_LOG.md) and [handoff](HANDOFF.md). The manuscript has not undergone external peer review.

## Authorship and reuse

See [contributions and provenance](CONTRIBUTORS.md) and [citation metadata](CITATION.cff). Original code is under [MIT](LICENSE). Original text and the figure are under [CC BY 4.0](LICENSE-TEXT.md). Upstream notices and third-party terms are retained.
