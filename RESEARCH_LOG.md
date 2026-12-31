# Research record

**Scope frozen on 31 December 2026.** Determine the essential past attractor of the expanding, normalized exceptional vacuum Bianchi VI(−1/9) equations. The target is a signed set. The test for success is equality after arbitrary null sets of initial conditions are discarded, with the original constraints, chart and direction of time. See [the precise statements](audit/Contract.lean).

## Mathematical milestones

| Step | Established fact | Reason for the step |
|---|---|---|
| Scope | The signs and time convention in the vacuum target agree with HHW under an explicit linear map. | A different gauge or a reversal of time would change the comparison. |
| Upper inclusion | The earlier measure result bounds almost all past limit sets by the single-transition set. | This leaves the possibility of a strict subnetwork. |
| Reduction | A positive-volume obstruction to simultaneous individual coverage up to sign would give a compact family of initial data with tails in a common closed symmetric set. | The family has a fixed target and a common time threshold. |
| Sampling | A moving observation window gives a positive-volume set of realized limiting rays. After slicing, the backward direction and two coefficients stay fixed. | This creates room to steer the forward parameter while avoiding simultaneous wall hits. |
| Steering | Rational frames at a density point give a small ratio of denominators as well as a target pair of projective endpoints. | The ratio puts the target further along the unfolded path. |
| Folding | Signs of integer rows and a decreasing nonnegative integer give a finite path of simple reflections with the required final direction. | Exact comparison is needed only for a fixed finite path. |
| Passage | During the terminal passage, the transverse quantity changes by a vanishing amount. The normal coordinate crosses each interior level between its limiting endpoints. | The limiting shear fills the chord, including non-equilibrium states. |
| Closure | The chords cover each shear ellipse. Closedness and the sign symmetry of the common set lift these chords to the physical target. | The countable-basis reduction now gives individual coverage up to sign. |
| Minimality | A typical datum and its sign partner can be chosen in any given full family. | Both signs occur across that family before any closure is taken. |
| Consequence | Every Kasner point is fixed by the sign map. | A single interior orbit answers the specified non-isolation question of Cao. |

## Obstacles and checks on stronger readings

**Concentration at a prescribed time.** A volume estimate on a single snapshot would not justify a positive-volume limit family by itself. The argument permits the observation time to depend on the avoided open set and the scale. Compact nested intersections and a second open cover transfer the estimate to actual limits. No density for the distribution at every fixed time is assumed.

**Order of quantifiers.** An ensemble could visit every desired neighborhood even if no individual orbit covered the target. For each basic open neighborhood and each integral time cutoff, a closed avoidance test rules out positive volume of eventual avoiders. There are only countably many tests. Their complement is the same full set for every target.

**An endpoint is insufficient.** Matching a projected endpoint need not put it in the future of the observed ray parameter. Matching both ends without controlling scale has the same defect. The denominator estimate in Section 4 fixes the inequality. A varying sequence of increasingly long words would require an unproved uniform comparison. The proof fixes a single finite path before taking the large-scale limit.

**Closedness matters.** The interior itself contains the tails of every interior orbit and misses every wall. It refutes a version of the intermediate proposition without closedness. The unrestricted minimality statement uses actual limit sets, so its competing sets need no closedness assumption.

**An exceptional solution matters.** The Robinson–Trautman equilibrium has both HHW diagnostics zero while its scale variable is positive. Taking all data gives a full family whose union strictly exceeds the target. [Vacuum.lean](Proof/Bianchi51/Vacuum.lean) checks this counterexample and the signed vacuum equality side by side.

**The sign lift has a limit.** The symmetry exchanges the two possible signs on each of the $R_3$ and $N_-$ families. A full family supplies a typical pair. A single orbit has no such second datum available. The present argument cannot conclude that almost every orbit sees both signs at each point.

## Verification and comparison

The source comparison and literature bounds are in [PRIOR_ART.md](PRIOR_ART.md). Mathematical review checked the two time conventions, coordinate inverses, ratio bounds, wall reflections, compactness hypotheses and measure quantifiers. The manuscript explicitly includes the null face $R_1=0$, the principal angle convention, the constraint-surface restriction on Cao's field, and the distinction between a cluster point and finite-time attainment. The formal checks are recorded in [VERIFICATION.md](VERIFICATION.md). These are computational checks and AI-assisted readings. No external peer review is claimed.
