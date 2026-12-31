# From the equations to the two equalities

The [statement checks](../audit/Contract.lean) expand a datum to a six-component real vector on the constraint surface. The text uses one-based chart indices. Lean uses `Fin 4` and `Fin 6` starting at zero. The order of state variables is $(x,z,r,b,n,a)=(\Sigma_1,\Sigma_3,R_1,R_3,N_-,A)$. Time increases towards the past in the main equations. The HHW section uses the opposite convention.

## Main claims

All short names below have prefix `Bianchi51.`.

| Paper | Formal statement | Content |
|---|---|---|
| Theorem 1 (1) | [typical_equations](../Proof/Bianchi51/Minimal.lean) | Almost-everywhere existence and uniqueness on all real times and simultaneous coverage after adjoining the joint sign image |
| Theorem 1 (1) | [kasner_contact](../Proof/Bianchi51/Contact.lean) | Whole Kasner circle and all single $R_1$ states on one orbit, with non-isolation at every Kasner point |
| Theorem 1 (2) | [unavoidable](../Proof/Bianchi51/Main.lean), [exact_family](../Proof/Bianchi51/Minimal.lean) | Inclusion for every full family and equality for some full family before closure |
| Theorem 1 (3) | [essential_attractor](../Proof/Bianchi51/Main.lean), [least_capture, singles_invariant, least_attractor](../Proof/Bianchi51/Minimal.lean) | Intersection equality, unrestricted minimality and closed invariant minimality. Compactness follows from closedness in the compact constraint space. |
| Proposition 2 | [saturation](../Proof/Bianchi51/Main.lean), [compact_window, saturation_tail, saturation_ae](../Proof/Bianchi51/Essential.lean) | A common closed symmetric constraint on a positive-volume family forces the whole target. The formal proof restricts to a uniform window before applying `saturation`. |
| Corollary 10 | [HHW.transfer](../Proof/Bianchi51/HHW.lean), [HHW.vacuum_attractor](../Proof/Bianchi51/Vacuum.lean) | Algebraic dictionary, change of time, chart, target and essential equality |
| Corollary 11 | [Cao.nonisolated_contact](../Proof/Bianchi51/Cao.lean) | A complete interior solution in Cao's coordinates and a distinct Kasner limit point in every neighborhood of $K_0$ |

[Common.lean](../Proof/Bianchi51/Common.lean) defines the intermediate proposition `Saturation`. It is proved inside the project. Its presence as an argument in the reduction lemmas does not leave a premise in the main theorem. The same applies to the change of variables, whose transfer lemma takes the already established equality.

## Proof structure

This diagram shows mathematical implications. The [module graph](../evidence/modules.dot) uses the reverse orientation, from each module to its imports. The [recorded theorem paths](../evidence/proof-paths.tsv) use the dependency orientation too.

```mermaid
flowchart TD
  O["Occupation and volume bounds"] --> C["Compact family of limiting rays"]
  C --> D["Positive measure section without simultaneous hits"]
  D --> S["Steer both endpoints with forward time control"]
  S --> R["Fold a finite path by integer descent"]
  R --> H["Reach an incoming wall configuration"]
  P["Comparison for finite paths"] --> H
  H --> I["Interpolate through the last transition"]
  I --> T["All three families of shear chords"]
  T --> A["Saturation of every common closed symmetric tail constraint"]
  A --> L["Countable basis and almost-sure lower bound"]
  U["Earlier almost-sure upper bound"] --> E["Individual equality up to sign"]
  L --> E
  E --> F["Full-family equality and minimality"]
  F --> V["HHW vacuum formulation"]
  E --> K["Every Kasner point on one orbit"]
  K --> Q["Non-isolated contact at K0"]
```

## Where the lower bound is proved

1. **Sections 2–3.** [Sample](../Proof/Bianchi51/Sample.lean) obtains late observations from a common compact source using [OccPick](../Proof/Bianchi32/OccPick.lean). Successively later observations give a compact set of realized parameters. [Slices](../Proof/Bianchi51/Slices.lean) fixes the backward angle and two positive coefficients. [Ties](../Proof/Bianchi51/Ties.lean) removes a countable exceptional set.
2. **Section 4.** [Density](../Proof/Bianchi51/Density.lean), [Standard](../Proof/Bianchi51/Standard.lean), [Frames](../Proof/Bianchi51/Frames.lean) and [Magnify](../Proof/Bianchi51/Magnify.lean) control a moving interval at a density point. [Steer](../Proof/Bianchi51/Steer.lean) reaches two prescribed endpoint neighborhoods with a small denominator ratio. [Launch](../Proof/Bianchi51/Launch.lean) turns the ratio into a strict time inequality.
3. **Section 5.** [Root](../Proof/Bianchi51/Root.lean) proves sign coherence of the transformed rows and descent of an integer potential. [Route](../Proof/Bianchi51/Route.lean) chooses simple hits, proves termination and identifies the endpoint and direction.
4. **Section 6.** [follow](../Proof/Bianchi51/Main.lean) invokes [Flight.propagate](../Proof/Bianchi32/Propagate.lean). [PassageField](../Proof/Bianchi51/PassageField.lean), [PassageTravel](../Proof/Bianchi51/PassageTravel.lean), [PassageLimit](../Proof/Bianchi51/PassageLimit.lean) and [Passage](../Proof/Bianchi51/Passage.lean) control the inactive coordinates, the sign of the time increment and interpolation of the shear. The limit belongs to the original closed set trapping the tails.
5. **Completion.** [Target](../Proof/Bianchi51/Target.lean) handles openness of failure and extends coverage to every incident direction. [ChordsGeometry](../Proof/Bianchi51/ChordsGeometry.lean) places any strict interior shear on a chord. [Chords](../Proof/Bianchi51/Chords.lean) lifts the shear and recovers the boundary by closedness. [Main](../Proof/Bianchi51/Main.lean) connects these results to the measure reduction.

## Reading the conclusion

The late observations used in the intermediate construction may come from different data. They are constrained by one fixed closed set. For the individual conclusion, eventual avoidance of a basic neighborhood and its reflected neighborhood would give precisely such a constraint on a positive-volume compact subfamily. Removing the countably many null avoidance sets gives one full set of data for the entire target. Only after that step does a single solution have the stated simultaneous coverage.
