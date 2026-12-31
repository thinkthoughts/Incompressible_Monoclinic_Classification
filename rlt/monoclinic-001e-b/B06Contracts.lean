import StageInterfaceBridge

/- B06: statement-contract controls; mutants are not claims of falsity.
   Each altered proposition is independently well-typed before a separate
   test asks whether it is definitionally identical to the registered one. -/
open scoped ContDiff Topology
namespace RLT.Monoclinic.Controls
open Ericksen.Local
noncomputable section

def expected : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

example : Mono.Join.Classification.SmoothIsotropic = expected := rfl

example : Ericksen.Local.necessity ↔ Mono.Join.Classification.SmoothIsotropic :=
  RLT.Monoclinic.necessity_iff_stage_smooth

example : Ericksen.Variable.analyticConstraintInterior → Mono.Join.Classification.SmoothIsotropic :=
  RLT.Monoclinic.stage_smooth_of_interior

def missing_isochoric : Prop :=
  ∀ c : Chart, 
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check missing_isochoric

def c3_instead_of_smooth : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ 3 W Ω →
      ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check c3_instead_of_smooth

def missing_open_domain : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), 
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check missing_open_domain

def existential_law : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair), ∃ (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check existential_law

def different_marked_point : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (0 : V)) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, near c.target (0 : V) fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check different_marked_point

def pointwise_balance : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, let y := (c.place c.base).coords;
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check pointwise_balance

def global_smooth_only : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiff ℝ ∞ W →
      ∃ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check global_smooth_only

def universal_pressure : Prop :=
  ∀ c : Chart, isochoric c →
    (∀ (Ω : Set Pair) (W : Pair → ℝ), IsOpen Ω →
      tracePair (spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∀ p : V → ℝ, near c.target (c.place c.base).coords fun y =>
        tracePair (spatialB c y) ∈ Ω ∧ DifferentiableAt ℝ p y ∧
        ∀ j, divergence (elastic c W) y j = fderiv ℝ p y (basisVector j)) →
    listed c

#check universal_pressure

end
end RLT.Monoclinic.Controls
