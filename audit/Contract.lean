import Bianchi51
noncomputable section

/-! Independent reductions of the public statements. This file is not
imported by the library. Every example checks by definitional equality
without adding premises or using the simp database. -/

namespace Contract
open BianchiZero BianchiAttractor Bianchi32 Filter Set MeasureTheory
open scoped Topology
abbrev Point := Fin 6 → ℝ
abbrev Ratio := Fin 4 → ℝ
abbrev Datum := {q : Point // allowed q ∧ 0 < q 5 ∧ 0 ≤ q 2}
def F (p : Point) : Point := ![p 0,p 1,p 2,-p 3,-p 4,p 5]
def S := kasnerCircle ∪ frameR1 ∪ frameR3 ∪ curvatureN
def full (G : Set Datum) : Prop :=
  volume {x : Ratio | 0 ≤ x 3 ∧ stateOf x ∉ Subtype.val '' G} = 0
def limits (G : Set Datum) : Set Point :=
  {p | ∃ d ∈ G, ∃ f : ℝ → Point, f 0 = d.val ∧ LUOrbit f ∧ MapClusterPt p atTop f}

example : S = {p : Point | p ∈ space ∧ 0 ≤ p 2 ∧ p 5 = 0 ∧ p 2*p 3 = 0 ∧
                           p 2*p 4 = 0 ∧ p 3*p 4 = 0} := Bianchi32.singles_exact
example : (⋂ G : Set Datum, ⋂ (_ : full G), closure (limits G)) = S :=
  Bianchi51.essential_attractor
example {G : Set Datum} (h : full G) : S ⊆ limits G := Bianchi51.unavoidable h
example : ∃ G : Set Datum, full G ∧ limits G = S := Bianchi51.exact_family

example : ∀ᵐ y : Ratio ∂volume, 0 ≤ y 3 →
    (∃! f : ℝ → Point, f 0 = stateOf y ∧ LUOrbit f) ∧
    ∀ f : ℝ → Point, f 0 = stateOf y → LUOrbit f →
      {p | MapClusterPt p atTop f} ∪ F '' {p | MapClusterPt p atTop f} = S :=
  Bianchi51.typical_equations

def captures (K : Set Point) : Prop :=
  ∀ᵐ y : Ratio ∂volume, 0 ≤ y 3 →
    (∃! f : ℝ → Point, f 0 = stateOf y ∧ LUOrbit f) ∧
    ∀ f : ℝ → Point, f 0 = stateOf y → LUOrbit f → {p | MapClusterPt p atTop f} ⊆ K

def invariant (K : Set Point) : Prop :=
  ∀ p ∈ K, (∃! f : ℝ → Point, f 0 = p ∧ LUOrbit f) ∧
    ∀ f : ℝ → Point, f 0 = p → LUOrbit f → ∀ t : ℝ, f t ∈ K

example : IsLeast {K : Set Point | captures K} S := Bianchi51.least_capture
example : IsLeast {K : Set Point | IsClosed K ∧ invariant K ∧ captures K} S :=
  Bianchi51.least_attractor
example : ∀ᵐ y : Ratio ∂volume, 0 ≤ y 3 →
    ∀ f : ℝ → Point, f 0 = stateOf y → LUOrbit f →
      kasnerCircle ∪ frameR1 ⊆ {p | MapClusterPt p atTop f} ∧
      ∀ p ∈ kasnerCircle, ∀ U ∈ 𝓝 p,
        ∃ q ∈ U, q ≠ p ∧ q ∈ kasnerCircle ∧ MapClusterPt q atTop f :=
  Bianchi51.kasner_contact

/- HHW uses the opposite time convention. The two independent chart
factors are two on A and minus one on the cross shear. -/
namespace Original
open Bianchi51.HHW
def HHWdata : Set Point :=
  {p | (omega p = 0 ∧ g p = 0) ∧ 0 < p 5 ∧ 0 ≤ p 2}
def HHWpast (G : Set Point) : Set Point :=
  {p | ∃ f : ℝ → Point, f 0 ∈ HHWdata ∩ G ∧
        (∀ t, (omega (f t) = 0 ∧ g (f t) = 0) ∧
           HasDerivAt f (Bianchi51.HHW.field (f t)) t) ∧ MapClusterPt p atBot f}
example : (⋂ G : Set Point, ⋂ (_ : volume
    {x : Ratio | 0 ≤ x 3 ∧ invL (stateOf x) ∉ G} = 0), closure (HHWpast G)) =
    sN ∪ sCross ∪ sTwo ∪ kasner := vacuum_attractor
example (p : Point) :
    Bianchi51.HHW.L p = ![p 0+Real.sqrt 3*p 1,-2*p 0,p 2,-p 3,p 4,2*p 5] := rfl
example (p : Point) :
    p ∈ sN ∪ sCross ∪ sTwo ∪ kasner ↔
      (omega p = 0 ∧ g p = 0) ∧ 0 ≤ p 2 ∧ p 5 = 0 ∧
        (p 4*p 2)^2 + (p 2*p 3)^2 + (p 3*p 4)^2 = 0 :=
  target_delta p
end Original

#check Bianchi51.HHW.vacuum_attractor
#check Bianchi51.essential_attractor
#check Bianchi51.least_attractor
#check Bianchi51.typical_equations
#check Bianchi51.kasner_contact
#check Bianchi51.HHW.equilibrium_scope
namespace Contact
open Bianchi51.Cao

def past (f : ℝ → Point) : Set Point :=
  {p | ∃ s : ℕ → ℝ, Tendsto s atTop atTop ∧ Tendsto (f ∘ s) atTop (𝓝 p)}

example : K0 = k ((15 + Real.sqrt 285)/10) := rfl
example : ∃ f : ℝ → Point,
    (∀ s, f s ∈ Bianchi51.Cao.M ∧ HasDerivAt f (flowField (f s)) s) ∧
    (∀ s, f s ∈ Bianchi51.Cao.M ∧ f s 3 * f s 5 ≠ 0) ∧
    K0 ∈ past f ∩ K ∧ ∀ U ∈ 𝓝 K0, ∃ p ∈ U, p ≠ K0 ∧ p ∈ past f ∩ K :=
  nonisolated_contact
#check Bianchi51.Cao.nonisolated_contact
end Contact
end Contract
