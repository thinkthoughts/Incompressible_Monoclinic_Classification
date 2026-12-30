import Ericksen.SixConstitutiveCriterion

/- RLT-MONOCLINIC-001E-B, standalone Ericksen-side candidate.
   This does not import or certify the actual Stage 056 interface. -/
open scoped ContDiff Topology
namespace RLT.Monoclinic
open Set Filter Topology Ericksen.Local Ericksen.Variable

noncomputable section

/-- Exact law predicate of incompressible, changing only C³ to C∞. -/
def smoothLawBalance (c : Chart) : Prop :=
  ∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
    tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
    ContDiffOn ℝ ∞ W Ω →
    ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
      tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
      ∀ i, divergence (elastic c W) y i = fderiv ℝ p y (basisVector i)

def smoothUniversal (c : Chart) : Prop :=
  isochoric c ∧ smoothLawBalance c

theorem smooth_to_six (c : Chart) (h : smoothLawBalance c) :
    ∀ i : Fin 6, ∃ p : V → ℝ,
      pressureBalances (elastic c (sixTrialEnergy i)) p (Ericksen.Phase.placed c c.base.coords) := by
  intro i
  obtain ⟨p,N,op,mem,_,eq⟩ := h univ (sixTrialEnergy i) isOpen_univ
    (mem_univ _) (six_trial_smooth i).contDiffOn
  exact ⟨p, Filter.mem_of_superset (op.mem_nhds mem) fun y hy => (eq y hy).2⟩

theorem smoothUniversal_iff_incompressible (c : Chart) :
    smoothUniversal c ↔ incompressible c := by
  constructor
  · rintro ⟨iso,all⟩
    exact (incompressible_iff_six_trial_pressures c).mpr ⟨iso, smooth_to_six c all⟩
  · rintro ⟨iso,all⟩
    refine ⟨iso, ?_⟩
    intro Ω W op mark sw
    exact all Ω W op mark (sw.of_le (by decide))

/-- Source-level counterpart to Stage 056's curried proposition.
    The actual Stage 056 correspondence is a separate obligation. -/
theorem necessity_iff_smooth :
    necessity ↔ (∀ c : Chart, isochoric c → smoothLawBalance c → listed c) := by
  constructor
  · intro h c iso all
    exact h c ((smoothUniversal_iff_incompressible c).mp ⟨iso,all⟩)
  · intro h c inc
    have smooth := (smoothUniversal_iff_incompressible c).mpr inc
    exact h c smooth.1 smooth.2

end
end RLT.Monoclinic

#print RLT.Monoclinic.smoothLawBalance
#print RLT.Monoclinic.smoothUniversal_iff_incompressible
#print RLT.Monoclinic.necessity_iff_smooth
#print axioms RLT.Monoclinic.smooth_to_six
#print axioms RLT.Monoclinic.smoothUniversal_iff_incompressible
#print axioms RLT.Monoclinic.necessity_iff_smooth
