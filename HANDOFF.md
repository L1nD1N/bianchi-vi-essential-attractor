# Handoff

## Status

The agreed vacuum measure equality is proved in the supplied Lean project. The [manuscript](paper/paper.pdf) presents the argument in Sections 1–6, the two changes of formulation in Section 7 and the verification scope in Section 8. This research snapshot is available for independent review.

- Read [the proof guide](docs/PROOF_MAP.md) alongside [Contract.lean](audit/Contract.lean).
- Run [the reproduction procedure](VERIFICATION.md) in a separate extraction. Compare [the source map](evidence/verification.json), [repeat run](evidence/reproduction.json), [root list](audit/roots.txt), [axiom reports](evidence/axioms.log) and [kernel output](evidence/replay.log).
- The build target is `Bianchi51` in `Proof`. The umbrella imports [Cao](Proof/Bianchi51/Cao.lean) and [Vacuum](Proof/Bianchi51/Vacuum.lean). Earlier work is vendored at the exact revision in [upstream.json](evidence/upstream.json).
- Compare [prior work](PRIOR_ART.md) before making any novelty claim. The [research record](RESEARCH_LOG.md) gives the rejected inferences and a formal counterexample.
- Code, text, third-party notices and AI roles are described in [CONTRIBUTORS.md](CONTRIBUTORS.md).

## Boundaries for review

Full measure is defined on a four-dimensional vacuum chart with $A>0$ and $R_1\ge0$. The vacuum result does not establish a five-dimensional claim for fluids. Almost every individual solution has the entire target after adjoining the image under simultaneous reversal of $R_3,N_-$. Both signs belong to the essential target itself. The single-orbit conclusion without that image, ordered infinite shadowing, frequency laws and general inhomogeneous cosmic censorship are outside this result.

An external reader can check three interfaces especially economically. Compare the equations and time sign in [HHW.lean](Proof/Bianchi51/HHW.lean) with HHW (2.8). Compare [Cao.lean](Proof/Bianchi51/Cao.lean) with Paper III (2.1), (2.2), (2.8) and (3.7). Then trace the proof of [saturation](Proof/Bianchi51/Main.lean) into [the countable-basis argument](Proof/Bianchi51/Essential.lean). Each main conclusion discharges the intermediate hypotheses inside the formalization.
