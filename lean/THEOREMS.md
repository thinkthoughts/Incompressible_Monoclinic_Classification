# What the Lean statements say

The following are the exact type displays from the archived Stage 056 run. Each entry gives its source line inside the separate Lean ZIP and its transcript group and line. The grouping describes how the paper uses a result. A file’s registration key may point elsewhere. The first 56 entries follow the terminal statement inventory. The rest supply the distinct comparison entries missing from that inventory.

The proposition `SmoothIsotropic` is defined, then passed as an argument where needed. To inspect its quantifiers, start with the verbatim source below. For an actual frame see `frame_theorem`. For the rigid pair with variable angle see `calibrated_angles`. For the same neighborhood and all subballs compare `atlas_on_subballs` with `subballs_atlas`.

[Runbook](../RUN.md) · [Comparison guide](../supplements/README.md) · [Selected declarations](selected.tsv)

## Definition used in §12

```lean
def SmoothIsotropic : Prop :=
  ∀ c : Ericksen.Local.Chart, Ericksen.Local.isochoric c →
    (∀ (Ω : Set (Fin 2 → ℝ)) (W : (Fin 2 → ℝ) → ℝ), IsOpen Ω →
      Ericksen.Local.tracePair (Ericksen.Local.spatialB c (c.place c.base).coords) ∈ Ω →
      ContDiffOn ℝ ∞ W Ω →
      ∃ p : V → ℝ, Ericksen.Local.near c.target (c.place c.base).coords fun y =>
        Ericksen.Local.tracePair (Ericksen.Local.spatialB c y) ∈ Ω ∧
        DifferentiableAt ℝ p y ∧ ∀ j, Ericksen.Local.divergence
          (Ericksen.Local.elastic c W) y j = fderiv ℝ p y (Ericksen.Local.basisVector j)) →
    Ericksen.Local.listed c
```

## §11 · Finite law test

### `Mono.Join.fortyfour`

`Mechanics/MCJoin/FortyFour.lean:12` · theorem · group 6, line 4644

```lean
Mono.Join.fortyfour {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ) :
  Mono.Mechanics.Universal m ↔ Mono.Mechanics.FortyFour m
```

## §§12–13 · Assumption, prescribed placement and nonrigid germ

### `Mono.Join.Classification.SmoothIsotropic`

`Mechanics/MCJoin/RavelClassification.lean:350` · def · group 315, line 908

```lean
Mono.Join.Classification.SmoothIsotropic : Prop
```

### `Mono.Join.prescribed_iff`

`Mechanics/MCJoin/Prescribed.lean:56` · theorem · group 109, line 15065

```lean
Mono.Join.prescribed_iff {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B} (m : Mono.Cartesian.Marks χ)
  {X : Mono.Cartesian.V} {g h : Ericksen.Local.Motion} {T : Set Mono.Cartesian.V} {f : Ericksen.Local.Family}
  (s : Mono.Mechanics.Listed.Sector χ X f g h χ.source T)
  (nr : ¬∃ Q c, Matrix.transpose Q * Q = 1 ∧ Matrix.det Q = 1 ∧ ∀ y ∈ χ.source, χ.place y = Matrix.mulVec Q y + c) :
  Mono.Mechanics.Universal m ↔
    match f, s with
    | Ericksen.Local.Family.affine L b h_1, s => Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
    | Ericksen.Local.Family.planeCylinder α β γ d h_1, s => Mono.Join.plane_marks m g χ.source
    | Ericksen.Local.Family.cylinderPlane α β γ h_1, s => Mono.Join.shell_marks m g χ.source
    | Ericksen.Local.Family.cylinderCylinder A C k δ a b h_1, s =>
      if C = 0 ∧ δ = 0 ∧ a = 0 then
        if k ^ 2 = 1 then Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
        else Mono.Join.polar_marks m g χ.source ∨ Mono.Join.shell_marks m g χ.source
      else Mono.Join.shell_marks m g χ.source
    | Ericksen.Local.Family.sphereSphere Q C h_1, s => False
    | Ericksen.Local.Family.logCylinder A M K E R₀ hA hR h_1, s =>
      if K = 0 ∧ M ^ 2 = 1 then Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
      else Mono.Join.polar_marks m g χ.source ∨ K = 0 ∧ Mono.Join.shell_marks m g χ.source
```

### `Mono.Join.prescribed_tangents_iff`

`Mechanics/MCJoin/ObservedTable.lean:16` · theorem · group 110, line 16525

```lean
Mono.Join.prescribed_tangents_iff {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} {g h : Ericksen.Local.Motion} {T : Set Mono.Cartesian.V}
  {f : Ericksen.Local.Family} (s : Mono.Mechanics.Listed.Sector χ X f g h χ.source T) :
  Mono.Mechanics.Universal m ↔
    match f, s with
    | Ericksen.Local.Family.affine L b h_1, s =>
      if Mono.Cartesian.jac χ.place X * Matrix.transpose (Mono.Cartesian.jac χ.place X) = 1 then
        (Mono.Mechanics.Tip.gramFrame m).tests ∧
          (∀ x ∈ B.region,
              ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x) = 0) ∧
            ∀ x ∈ B.region,
              Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
                ∀
                  T ∈
                    [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                      (Mono.Mechanics.Tip.gramFrame m).mixed],
                  ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
      else Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
    | Ericksen.Local.Family.planeCylinder α β γ d h_1, s =>
      ∃ φ,
        (∀ (i : Fin 2), ContDiffOn ℝ (↑⊤) (φ i) (Mono.Mechanics.Listed.heights g χ.source)) ∧
          ∀ Y ∈ χ.source,
            ∀ (i : Fin 2),
              ∃ (t : 0 < Mono.Cartesian.dot (m.carried i (χ.place Y)) (m.carried i (χ.place Y))),
                m.tangent i (χ.place Y) t =
                  Mono.Mechanics.Listed.cylindrical h (χ.place Y) 0
                    (Real.cos (φ i (Mono.Mechanics.Listed.reverse g Y 0)))
                    (Real.sin (φ i (Mono.Mechanics.Listed.reverse g Y 0)))
    | Ericksen.Local.Family.cylinderPlane α β γ h_1, s =>
      ∃ φ,
        (∀ (i : Fin 2), ContDiffOn ℝ (↑⊤) (φ i) (Mono.Mechanics.Listed.radii g χ.source)) ∧
          ∀ Y ∈ χ.source,
            ∀ (i : Fin 2),
              ∃ (t : 0 < Mono.Cartesian.dot (m.carried i (χ.place Y)) (m.carried i (χ.place Y))),
                m.tangent i (χ.place Y) t =
                  Mono.Join.Sheet.planar h (Real.cos (φ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse g Y))))
                    (Real.sin (φ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse g Y))))
    | Ericksen.Local.Family.cylinderCylinder A C k δ a b h_1, s =>
      if C = 0 ∧ δ = 0 ∧ a = 0 then
        if k ^ 2 = 1 ∧ A = 1 then
          (Mono.Mechanics.Tip.gramFrame m).tests ∧
            (∀ x ∈ B.region,
                ∀ (i : Fin 2),
                  Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x) = 0) ∧
              ∀ x ∈ B.region,
                Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
                  ∀
                    T ∈
                      [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                        (Mono.Mechanics.Tip.gramFrame m).mixed],
                    ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
        else
          if k ^ 2 = 1 then Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
          else
            (∃ φ,
                ∀ y ∈ B.region,
                  ∀ (i : Fin 2),
                    ∃ (t : 0 < Mono.Cartesian.dot (m.carried i y) (m.carried i y)),
                      m.tangent i y t = Mono.Mechanics.Listed.cylindrical h y (Real.cos (φ i)) (Real.sin (φ i)) 0) ∨
              ∃ θ,
                (∀ (i : Fin 2), ContDiffOn ℝ (↑⊤) (θ i) (Mono.Mechanics.Listed.radii h B.region)) ∧
                  ∀ y ∈ B.region,
                    ∀ (i : Fin 2),
                      ∃ (t : 0 < Mono.Cartesian.dot (m.carried i y) (m.carried i y)),
                        m.tangent i y t =
                          Mono.Mechanics.Listed.cylindrical h y 0
                            (Real.cos (θ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h y))))
                            (Real.sin (θ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h y))))
      else
        (∀ Y ∈ χ.source,
            0 < Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse g Y) ∧
              0 < Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h (χ.place Y))) ∧
          ∃ φ,
            (∀ (i : Fin 2), ContDiffOn ℝ (↑⊤) (φ i) (Mono.Mechanics.Listed.radii g χ.source)) ∧
              ∀ Y ∈ χ.source,
                ∀ (i : Fin 2),
                  ∃ (t : 0 < Mono.Cartesian.dot (m.carried i (χ.place Y)) (m.carried i (χ.place Y))),
                    m.tangent i (χ.place Y) t =
                      Mono.Mechanics.Listed.cylindrical h (χ.place Y) 0
                        (Real.cos (φ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse g Y))))
                        (Real.sin (φ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse g Y))))
    | Ericksen.Local.Family.sphereSphere Q C h_1, s =>
      C = 0 ∧
        Matrix.det Q = 1 ∧
          (Mono.Mechanics.Tip.gramFrame m).tests ∧
            (∀ x ∈ B.region,
                ∀ (i : Fin 2),
                  Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x) = 0) ∧
              ∀ x ∈ B.region,
                Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
                  ∀
                    T ∈
                      [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                        (Mono.Mechanics.Tip.gramFrame m).mixed],
                    ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
    | Ericksen.Local.Family.logCylinder A M K E R₀ hA hR h_1, s =>
      if K = 0 ∧ M ^ 2 = 1 ∧ A = 1 then
        (Mono.Mechanics.Tip.gramFrame m).tests ∧
          (∀ x ∈ B.region,
              ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x) = 0) ∧
            ∀ x ∈ B.region,
              Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
                ∀
                  T ∈
                    [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                      (Mono.Mechanics.Tip.gramFrame m).mixed],
                  ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
      else
        if K = 0 ∧ M ^ 2 = 1 then Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
        else
          (∃ φ,
              ∀ y ∈ B.region,
                ∀ (i : Fin 2),
                  ∃ (t : 0 < Mono.Cartesian.dot (m.carried i y) (m.carried i y)),
                    m.tangent i y t = Mono.Mechanics.Listed.cylindrical h y (Real.cos (φ i)) (Real.sin (φ i)) 0) ∨
            K = 0 ∧
              ∃ θ,
                (∀ (i : Fin 2), ContDiffOn ℝ (↑⊤) (θ i) (Mono.Mechanics.Listed.radii h B.region)) ∧
                  ∀ y ∈ B.region,
                    ∀ (i : Fin 2),
                      ∃ (t : 0 < Mono.Cartesian.dot (m.carried i y) (m.carried i y)),
                        m.tangent i y t =
                          Mono.Mechanics.Listed.cylindrical h y 0
                            (Real.cos (θ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h y))))
                            (Real.sin (θ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h y))))
```

### `Mono.Join.Classification.nonrigid_necessary`

`Mechanics/MCJoin/RavelClassification.lean:403` · theorem · group 315, line 1026

```lean
Mono.Join.Classification.nonrigid_necessary {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source)
  (iso : Mono.Join.Classification.SmoothIsotropic) (nr : ¬Mono.Join.Classification.RigidGerm χ X)
  (v : Mono.Mechanics.Listed.LocalPressure m X) :
  Mono.Join.Classification.AffineRow m X ∨ Mono.Join.Classification.SectorRow m X
```

### `Mono.Join.Classification.nonrigid_converse`

`Mechanics/MCJoin/RavelClassification.lean:395` · theorem · group 315, line 1001

```lean
Mono.Join.Classification.nonrigid_converse {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source)
  (a : Mono.Join.Classification.AffineRow m X ∨ Mono.Join.Classification.SectorRow m X) :
  Mono.Mechanics.Listed.LocalPressure m X
```

### `Mono.Join.Classification.nonrigid`

`Mechanics/MCJoin/RavelClassification.lean:407` · theorem · group 315, line 1040

```lean
Mono.Join.Classification.nonrigid {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source)
  (iso : Mono.Join.Classification.SmoothIsotropic) (nr : ¬Mono.Join.Classification.RigidGerm χ X) :
  Mono.Mechanics.Listed.LocalPressure m X ↔
    Mono.Join.Classification.AffineRow m X ∨ Mono.Join.Classification.SectorRow m X
```

## §14 · Two labeled directions and pressure neighborhoods

### `Mono.Join.Classification.RigidGerm`

`Mechanics/MCJoin/RavelClassification.lean:361` · def · group 315, line 924

```lean
Mono.Join.Classification.RigidGerm {B : Mono.Cartesian.Ball} (χ : Mono.Cartesian.Placement B) (X : Mono.Cartesian.V) :
  Prop
```

### `Mono.Join.Classification.AffineRow`

`Mechanics/MCJoin/RavelClassification.lean:365` · def · group 315, line 932

```lean
Mono.Join.Classification.AffineRow {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (X : Mono.Cartesian.V) : Prop
```

### `Mono.Join.Classification.SectorRow`

`Mechanics/MCJoin/RavelClassification.lean:371` · def · group 315, line 945

```lean
Mono.Join.Classification.SectorRow {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (X : Mono.Cartesian.V) : Prop
```

### `Mono.Join.Classification.Atlas`

`Mechanics/MCJoin/RavelClassification.lean:375` · def · group 315, line 953

```lean
Mono.Join.Classification.Atlas {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B} (m : Mono.Cartesian.Marks χ)
  (X : Mono.Cartesian.V) : Prop
```

### `Mono.Join.Classification.local_atlas`

`Mechanics/MCJoin/RavelClassification.lean:416` · theorem · group 315, line 1070

```lean
Mono.Join.Classification.local_atlas {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source)
  (iso : Mono.Join.Classification.SmoothIsotropic) :
  Mono.Mechanics.Listed.LocalPressure m X ↔ Mono.Join.Classification.Atlas m X
```

### `Mono.Join.Classification.atlas_converse`

`Mechanics/MCJoin/RavelClassification.lean:384` · theorem · group 315, line 968

```lean
Mono.Join.Classification.atlas_converse {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source) (a : Mono.Join.Classification.Atlas m X) :
  Mono.Mechanics.Listed.LocalPressure m X
```

### `Mono.Join.Classification.atlas_fixed_ball`

`Mechanics/MCJoin/RavelClassification.lean:390` · theorem · group 315, line 985

```lean
Mono.Join.Classification.atlas_fixed_ball {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source) (a : Mono.Join.Classification.Atlas m X) :
  ∃ D,
    ∃ (i : D.region ⊆ B.region),
      D.center = χ.place X ∧
        X ∈ (Mono.Mechanics.Listed.cut χ i).source ∧ Mono.Mechanics.Universal (Mono.Mechanics.Listed.labels m i)
```

### `Mono.Join.Classification.fixed_ball_atlas`

`Mechanics/MCJoin/RavelClassification.lean:419` · theorem · group 315, line 1082

```lean
Mono.Join.Classification.fixed_ball_atlas {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source)
  (iso : Mono.Join.Classification.SmoothIsotropic) :
  (∃ D,
      ∃ (i : D.region ⊆ B.region),
        D.center = χ.place X ∧
          X ∈ (Mono.Mechanics.Listed.cut χ i).source ∧ Mono.Mechanics.Universal (Mono.Mechanics.Listed.labels m i)) ↔
    Mono.Join.Classification.Atlas m X
```

### `Mono.Join.Classification.OnSubballs`

`Mechanics/MCJoin/FixedNeighborhood.lean:12` · def · group 315, line 3230

```lean
Mono.Join.Classification.OnSubballs {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (X : Mono.Cartesian.V) : Prop
```

### `Mono.Join.Classification.atlas_on_subballs`

`Mechanics/MCJoin/FixedNeighborhood.lean:20` · theorem · group 315, line 3241

```lean
Mono.Join.Classification.atlas_on_subballs {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source) (a : Mono.Join.Classification.Atlas m X) :
  Mono.Join.Classification.OnSubballs m X
```

### `Mono.Join.Classification.subballs_atlas`

`Mechanics/MCJoin/FixedNeighborhood.lean:29` · theorem · group 315, line 3262

```lean
Mono.Join.Classification.subballs_atlas {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source)
  (iso : Mono.Join.Classification.SmoothIsotropic) :
  Mono.Join.Classification.OnSubballs m X ↔ Mono.Join.Classification.Atlas m X
```

## Given current ball

### `Mono.Join.Classification.BodyRows`

`Mechanics/MCJoin/RavelClassification.lean:440` · def · group 315, line 1103

```lean
Mono.Join.Classification.BodyRows {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) : Prop
```

### `Mono.Join.Classification.body_necessary`

`Mechanics/MCJoin/RavelClassification.lean:465` · theorem · group 315, line 1165

```lean
Mono.Join.Classification.body_necessary {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (iso : Mono.Join.Classification.SmoothIsotropic) (v : Mono.Mechanics.Universal m) :
  Mono.Join.Classification.BodyRows m
```

### `Mono.Join.Classification.body_converse`

`Mechanics/MCJoin/RavelClassification.lean:458` · theorem · group 315, line 1141

```lean
Mono.Join.Classification.body_converse {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (l : Mono.Join.Classification.BodyRows m) : Mono.Mechanics.Universal m
```

### `Mono.Join.Classification.body_atlas`

`Mechanics/MCJoin/RavelClassification.lean:474` · theorem · group 315, line 1186

```lean
Mono.Join.Classification.body_atlas {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (iso : Mono.Join.Classification.SmoothIsotropic) :
  Mono.Mechanics.Universal m ↔ Mono.Join.Classification.BodyRows m
```

### `Mono.Join.Classification.experiments`

`Mechanics/MCJoin/RavelClassification.lean:477` · theorem · group 315, line 1195

```lean
Mono.Join.Classification.experiments {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (iso : Mono.Join.Classification.SmoothIsotropic) :
  Mono.Mechanics.FortyFour m ↔ Mono.Join.Classification.BodyRows m
```

### `Mono.Join.Classification.all_particles`

`Mechanics/MCJoin/RavelClassification.lean:480` · theorem · group 315, line 1203

```lean
Mono.Join.Classification.all_particles {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (iso : Mono.Join.Classification.SmoothIsotropic) :
  Mono.Mechanics.Universal m ↔ ∀ Y ∈ χ.source, Mono.Join.Classification.Atlas m Y
```

### `Mono.Join.Classification.fixed_witness`

`Mechanics/MCJoin/RavelClassification.lean:489` · theorem · group 315, line 1224

```lean
Mono.Join.Classification.fixed_witness {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (iso : Mono.Join.Classification.SmoothIsotropic)
  (x : X ∈ χ.source) :
  Mono.Mechanics.Listed.LocalPressure m X ↔
    ∃ D,
      ∃ (i : D.region ⊆ B.region),
        D.center = χ.place X ∧
          X ∈ (Mono.Mechanics.Listed.cut χ i).source ∧
            Mono.Join.Classification.BodyRows (Mono.Mechanics.Listed.labels m i)
```

## §28 · Euclidean and calibrated claims

### `Mono.Join.Classification.Drawings`

`Mechanics/MCJoin/RavelClassification.lean:298` · def · group 315, line 827

```lean
Mono.Join.Classification.Drawings {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W) : Prop
```

### `Mono.Join.Classification.euclidean_necessary`

`Mechanics/MCJoin/RavelClassification.lean:317` · theorem · group 315, line 873

```lean
Mono.Join.Classification.euclidean_necessary {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W) (h : f.tests) :
  (∀ y ∈ W, f.twist y = 0 ∧ f.acceleration y = 0) ∧ Mono.Join.Classification.Drawings f
```

### `Mono.Join.Classification.euclidean_converse`

`Mechanics/MCJoin/RavelClassification.lean:321` · theorem · group 315, line 879

```lean
Mono.Join.Classification.euclidean_converse {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W)
  (w : Mono.Join.Classification.Drawings f) : f.tests
```

### `Mono.Join.Classification.euclidean`

`Mechanics/MCJoin/RavelClassification.lean:314` · theorem · group 315, line 867

```lean
Mono.Join.Classification.euclidean {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W) :
  f.tests ↔ Mono.Join.Classification.Drawings f
```

### `Mono.Join.Classification.frame_theorem`

`Mechanics/MCJoin/FrameConclusion.lean:10` · theorem · group 315, line 3282

```lean
Mono.Join.Classification.frame_theorem {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) :
  f.tests ↔
    (∀ y ∈ U, f.twist y = 0 ∧ f.acceleration y = 0) ∧
      (∀ x ∈ U, Mono.Join.LevelNormals.Surfaces f x) ∧
        Mono.Join.LevelNormals.Trajectories f ∧ Mono.Join.Classification.Drawings f
```

### `Mono.Join.Classification.calibrated_angles`

`Mechanics/MCJoin/RavelClassification.lean:323` · theorem · group 315, line 885

```lean
Mono.Join.Classification.calibrated_angles {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (h : ∀ y ∈ B.region, Mono.Mechanics.leftStrain χ y = 1) :
  let g := Mono.Mechanics.Tip.gramFrame m;
  Mono.Mechanics.Universal m ↔
    Mono.Join.Classification.Drawings g ∧
      (∀ x ∈ B.region, ∃ c, Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x = c • g.n x) ∧
        ∀ x ∈ B.region,
          Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
            ∀ T ∈ [g.uu, g.vv, g.mixed], ∃ c, Mono.Cartesian.divergence T x = c • g.n x
```

### `Mono.Join.Classification.rigid_criterion`

`Mechanics/MCJoin/RavelClassification.lean:398` · theorem · group 315, line 1012

```lean
Mono.Join.Classification.rigid_criterion {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source) (r : Mono.Join.Classification.RigidGerm χ X) :
  Mono.Join.SectionJet.Gantry.Available m X ↔ Mono.Join.rigidRow m X
```

### `Mono.Join.Classification.rigid_pressure`

`Mechanics/MCJoin/RavelClassification.lean:280` · theorem · group 315, line 812

```lean
Mono.Join.Classification.rigid_pressure {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} (x : X ∈ χ.source) {F : Mono.Cartesian.Mat} {t : Mono.Cartesian.V}
  (o : Matrix.transpose F * F = 1) (e : ∀ᶠ (Y : Mono.Cartesian.V) in nhds X, χ.place Y = Matrix.mulVec F Y + t) :
  Mono.Mechanics.Listed.LocalPressure m X ↔ Mono.Join.rigidRow m X
```

## §§31–32 and Appendices H–K · Measured component

### `Mono.Join.Line.fibre_endpoints`

`Mechanics/MCJoin/Endpoints.lean:24` · theorem · group 180, line 1792

```lean
Mono.Join.Line.fibre_endpoints {K : Type} [Field K] [CharZero K] [Algebra ℂ K] {W : Set Mono.Cartesian.V}
  (f : Mono.Cartesian.Frame W) (t : f.tests) (tw : ∀ z ∈ W, f.twist z ≠ 0)
  (c : Mono.Closure.Selected (Mono.Join.augmentedSamples f)) (I : Ideal Mono.Closure.Poly) [I.IsPrime]
  (e : I = Mono.Closure.vanishing c.carrier) [Algebra (Mono.Closure.Poly ⧸ I) K]
  [IsFractionRing (Mono.Closure.Poly ⧸ I) K] (N : Subalgebra ℂ K) (U : Fin 24 → ↥N) (D : Mono.Twist.Frame.Pole.Fields K)
  [IsFractionRing (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) K]
  [IsIntegralClosure (↥N) (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) K] :
  let j := Mono.Join.Pole.toField I K;
  let s := Mono.Join.Pole.slots j;
  let ι := (algebraMap ℂ K) Complex.I;
  let Q := Mono.Join.Line.measured D s;
  let k := Mono.Twist.Frame.Pole.shearMark ι s.x;
  let b := (algebraMap ℂ ↥N) Complex.I * Mono.Contact.ScalePart.shear U;
  let J := Ideal.span {b - (algebraMap ℂ ↥N) (2 * Complex.I)};
  (∀ (z : ℂ), j (MvPolynomial.C z) = (algebraMap ℂ K) z) →
    (∀ (l : Fin 23), j (MvPolynomial.X l) = (algebraMap (↥N) K) (Mono.Join.Line.underlying23 U l)) →
      (∀ (x : K), x ∈ N ↔ IsIntegral (↥(Mono.Join.Divisor.chartRing (Mono.Join.Pole.ring j) k)) x) →
        IsUnit (Mono.Contact.ScalePart.shear U) →
          (algebraMap (↥N) K) (U 23) = Mono.Twist.Frame.Pole.w D s →
            k ≠ 0 →
              s.t ≠ 0 →
                Mono.Twist.Frame.Pole.Fixed D (Mono.Join.Pole.constants j) →
                  (∀ (i : Mono.Twist.Frame.Axis) (P : Mono.Closure.Poly),
                      j Mono.Join.pivotPoly * (D i) (j P) = j ((Mono.Join.spatialColumn i) P)) →
                    Mono.Twist.Frame.Pole.Laws D s →
                      (∀ (i l : Mono.Twist.Frame.Axis) (k : Fin 5), Mono.Twist.Frame.Pole.bracket D s.x i l (s.r k)) →
                        (∀ (ψ : ↥N →ₐ[ℂ] ℂ), 4 ≤ (RingHom.ker ψ).height) →
                          ∃ Y R a,
                            (algebraMap (↥N) K) b = k ∧
                              (∀ (i : Mono.Twist.Frame.Axis),
                                  (algebraMap (↥N) K) (a i) = Mono.Contact.WeightMotion.alpha D k i) ∧
                                ∃ L Z,
                                  (∀ (l : Fin 24),
                                      L (Mono.Contact.Orbit.chart ι Q l) = Mono.Contact.Orbit.scale ι Q l) ∧
                                    (∀ (l : Fin 24),
                                        Z (Mono.Contact.Orbit.chart ι Q l) = Mono.Contact.Orbit.phase ι Q l) ∧
                                      (∀ (z : ↥N),
                                          (algebraMap (↥N) K) (R z) =
                                            2 * L ((algebraMap (↥N) K) z) + Z ((algebraMap (↥N) K) z)) ∧
                                        (∀ (i : Mono.Twist.Frame.Axis) (z : ↥N),
                                            (algebraMap (↥N) K) ((Y i) z) =
                                              (Mono.Contact.WeightMotion.projected D (Derivation.restrictScalars ℚ L) k
                                                  i)
                                                ((algebraMap (↥N) K) z)) ∧
                                          Mono.Contact.ScalePart.chartReadings ℂ U ≤ Mono.Join.Radial.ringOf R b ∧
                                            ¬Mono.Join.Radial.rays R ⊆ ↑J.radical ∧
                                              ∃ d E Z,
                                                ∃ (_ : Mono.Join.Torus.split E) (_ : Mono.Join.Torus.split R),
                                                  (∀ (i : Mono.Twist.Frame.Axis) (z : ↥N),
                                                      (algebraMap (↥N) K) ((d i) z) = (D i) ((algebraMap (↥N) K) z)) ∧
                                                    (∀ (z : ↥N),
                                                        (algebraMap (↥N) K) (E z) = L ((algebraMap (↥N) K) z)) ∧
                                                      (∀ (z : ↥N), R z = 2 * E z + Z z) ∧
                                                        (∀ (i : Mono.Twist.Frame.Axis) (z : ↥N),
                                                            (d i) z = (Y i) z + a i * E z) ∧
                                                          let x := Mono.Join.Line.tableX N U;
                                                          (∀ (χ : ↥N →ₐ[ℂ] ℂ),
                                                              Mono.Twist.Frame.Pole.Ordinary.Data Complex.I χ x d E Z) ∧
                                                            let S := Mono.Join.Line.readings24 x d;
                                                            (∀ (i : Fin 23),
                                                                S i.castSucc = Mono.Join.Line.underlying23 U i) ∧
                                                              S 23 = U 23 ∧
                                                                Mono.Twist.Frame.Pole.Ordinary.firstNine S = x ∧
                                                                  Mono.Twist.Frame.Pole.Ordinary.reads S d ∧
                                                                    Mono.Twist.Frame.Pole.Ordinary.contact S d ∧
                                                                      Mono.Twist.Frame.Pole.Ordinary.Physical S d ∧
                                                                        ⋯ ∧ ⋯
```

### `Mono.Join.PressureSpin.Sorrel.System.return_data`

`Mechanics/MCJoin/WindlassReturn.lean:31` · theorem · group 314, line 2125

```lean
Mono.Join.PressureSpin.Sorrel.System.return_data {K : Type} [Field K] [CharZero K] [Algebra ℂ K]
  {I : Ideal Mono.Closure.Poly} [Algebra (Mono.Closure.Poly ⧸ I) K] [I.IsPrime]
  [IsFractionRing (Mono.Closure.Poly ⧸ I) K] (s : Mono.Join.PressureSpin.Sorrel.System I K) {W : Set Mono.Cartesian.V}
  (f : Mono.Cartesian.Frame W) (T : Mono.Closure.Selected (Mono.Join.augmentedSamples f))
  (same : I = Mono.Closure.vanishing T.carrier) (h : f.tests) (tw : ∀ z ∈ W, f.twist z ≠ 0)
  (large : 4 ≤ Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ I)) :
  Mono.Join.Torus.split s.E ∧
    Mono.Join.Torus.split (Mono.Join.Ferry.Capstan.combinedField s.E s.Z) ∧
      ¬Mono.Join.Moor.Hit s.U s.d s.E s.Z ∧
        (∀ (χ : ↥s.N →ₐ[ℂ] ℂ), ⇑χ ∘ s.U = Mono.Join.AtB.mark 1 → Mono.Join.Ferry.Windlass.Initial s.U s.d s.E s.Z) ∧
          ¬Mono.Join.Ferry.Lands s.U ∧ Mono.Join.Ferry.Windlass.Initial s.U s.d s.E s.Z
```

### `Mono.Join.Ferry.Windlass.positive_character`

`Mechanics/MCJoin/WindlassGlobal.lean:43` · theorem · group 314, line 28

```lean
Mono.Join.Ferry.Windlass.positive_character {N : Type} [CommRing N] [Algebra ℂ N] {U : Fin 24 → N}
  {d : Mono.Twist.Frame.Axis → Derivation ℂ N N} {E Z : Derivation ℂ N N} {χ : N →ₐ[ℂ] ℂ} {K : Type} [Field K]
  [CharZero K] [Algebra ℚ N] [IsScalarTower ℚ ℂ N] {x : Fin 9 → N} {p : N →+* K}
  (r : Mono.Join.AtMinus.Lantern.Frame U d E Z x p)
  (q :
    Mono.Join.Quay.Physical U (d Mono.Twist.Frame.Axis.u + Complex.I • d Mono.Twist.Frame.Axis.v)
      (d Mono.Twist.Frame.Axis.u - Complex.I • d Mono.Twist.Frame.Axis.v) (Complex.I • d Mono.Twist.Frame.Axis.n) E Z)
  (ang : Mono.Join.Ferry.Capstan.Angles d E Z)
  (stop :
    ∀ (φ : N →ₐ[ℂ] ℂ),
      Mono.Join.Moor.OnAxis U φ →
        (∀ (z : N), φ ((d Mono.Twist.Frame.Axis.u) z) = 0) ∧ ∀ (z : N), φ ((d Mono.Twist.Frame.Axis.v) z) = 0)
  [IsDomain N] [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N]
  (high : ∀ (φ : N →ₐ[ℂ] ℂ), 4 ≤ (RingHom.ker φ).height) (unit : IsUnit (Mono.Contact.ScalePart.shear U))
  (live : U 0 + U 4 ≠ 0) (den : Mono.Join.Ferry.Conductor U) [IsIntegrallyClosed N] {Ω : Set Mono.Closure.Point}
  {c : Mono.Closure.Selected Ω} (samples : Mono.Join.Ferry.Windlass.Samples Ω)
  (read : Mono.Join.Ferry.Windlass.Reads U c) (w : Mono.Join.Ferry.Windlass.Fixed U d E Z χ) :
  ∃ ψ, Mono.Join.AtMinus.Lantern.Mark U d E Z ψ
```

### `Mono.Join.Ferry.Windlass.exclude_zero`

`Mechanics/MCJoin/WindlassZero.lean:32` · theorem · group 314, line 3548

```lean
Mono.Join.Ferry.Windlass.exclude_zero {N : Type} [CommRing N] [Algebra ℂ N] {U : Fin 24 → N}
  {d : Mono.Twist.Frame.Axis → Derivation ℂ N N} {E Z : Derivation ℂ N N} {χ : N →ₐ[ℂ] ℂ} {K : Type} [Field K]
  [CharZero K] [Algebra ℚ N] [IsScalarTower ℚ ℂ N] {x : Fin 9 → N} {p : N →+* K}
  (r : Mono.Join.AtMinus.Lantern.Frame U d E Z x p)
  (q :
    Mono.Join.Quay.Physical U (d Mono.Twist.Frame.Axis.u + Complex.I • d Mono.Twist.Frame.Axis.v)
      (d Mono.Twist.Frame.Axis.u - Complex.I • d Mono.Twist.Frame.Axis.v) (Complex.I • d Mono.Twist.Frame.Axis.n) E Z)
  [IsDomain N] [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N]
  (unit : IsUnit (Mono.Contact.ScalePart.shear U)) (live : U 0 + U 4 ≠ 0) (den : Mono.Join.Ferry.Conductor U)
  (w : Mono.Join.Ferry.Windlass.Fixed U d E Z χ) (ht : 4 ≤ (RingHom.ker χ).height) : χ (U 17) ≠ 0
```

### `Mono.Join.RecordedAxis.zero_cut`

`Mechanics/MCJoin/AxisZeroExclude.lean:19` · theorem · group 257, line 13681

```lean
Mono.Join.RecordedAxis.zero_cut {N : Type} [CommRing N] [IsDomain N] [Algebra ℂ N] (U : Fin 24 → N)
  [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N] (δ : Mono.Twist.Frame.Axis → Derivation ℂ N N)
  (E Z : Derivation ℂ N N) (ten : Mono.Join.RecordedAxis.TenRows U) (unit : IsUnit (Mono.Contact.ScalePart.shear U))
  (live : U 0 + U 4 ≠ 0) (den : ∃ x, x ≠ 0 ∧ ∀ (z : N), x * z ∈ Mono.Contact.ScalePart.chartReadings ℂ U)
  (e : ∀ (j : Fin 24), E (U j) = Mono.Twist.Frame.Pole.SingleIdeal.rates Mono.Twist.Frame.Pole.SingleIdeal.degree U j)
  (z :
    ∀ (j : Fin 23),
      Mono.Contact.Shift.eval (Mono.Contact.Shift.doubled U) (Mono.Contact.Test.SpinLine.Null.Zraw ↑j) =
        512 * Z (U j.castSucc))
  (zl : Z (U 23) = 0)
  (t :
    ∀ (j : Fin 23),
      Mono.Contact.Shift.eval (Mono.Contact.Shift.doubled U) (Mono.Contact.FrameCheck.T ↑j) =
        512 * (Complex.I • δ Mono.Twist.Frame.Axis.n) (U j.castSucc))
  (up :
    ∀ (j : Fin 24),
      Mono.Contact.Shift.eval (Mono.Contact.Shift.doubled U) (Mono.Join.Square.raw ↑j) =
        512 * (δ Mono.Twist.Frame.Axis.u + Complex.I • δ Mono.Twist.Frame.Axis.v) (U j))
  (down :
    ∀ (j : Fin 24),
      Mono.Contact.Shift.eval (Mono.Contact.Shift.doubled U) (Mono.Join.Half.minus ↑j) =
        512 * (δ Mono.Twist.Frame.Axis.u - Complex.I • δ Mono.Twist.Frame.Axis.v) (U j))
  (χ : N →ₐ[ℂ] ℂ) (ax : ⇑χ ∘ U = Mono.Contact.ScalePart.axis ((algebraMap ℂ ℂ) (1 / 2)) 1 (χ (U 17)) (χ (U 23)))
  (fix : ∀ (z : N), χ ((Mono.Contact.Slice.onAxis U (Complex.I • δ Mono.Twist.Frame.Axis.n) E Z) z) = 0)
  (fu : ∀ (z : N), χ ((δ Mono.Twist.Frame.Axis.u) z) = 0) (fv : ∀ (z : N), χ ((δ Mono.Twist.Frame.Axis.v) z) = 0)
  (high : 4 ≤ (RingHom.ker χ).height) (par : χ (U 23) + 2 * χ (U 17) ^ 2 = 0) : χ (U 17) ≠ 0
```

### `Mono.Join.PressureSpin.Sorrel.System.endpoint`

`Mechanics/MCJoin/WindlassPhysical.lean:27` · theorem · group 314, line 1835

```lean
Mono.Join.PressureSpin.Sorrel.System.endpoint {K : Type} [Field K] [CharZero K] [Algebra ℂ K]
  {I : Ideal Mono.Closure.Poly} [Algebra (Mono.Closure.Poly ⧸ I) K] [I.IsPrime]
  [IsFractionRing (Mono.Closure.Poly ⧸ I) K] (s : Mono.Join.PressureSpin.Sorrel.System I K) {W : Set Mono.Cartesian.V}
  (f : Mono.Cartesian.Frame W) (T : Mono.Closure.Selected (Mono.Join.augmentedSamples f))
  (same : I = Mono.Closure.vanishing T.carrier) (h : f.tests) (tw : ∀ z ∈ W, f.twist z ≠ 0)
  (large : 4 ≤ Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ I)) :
  (∃ χ, Mono.Join.AtMinus.Lantern.Mark s.U s.d s.E s.Z χ) ∧ ¬Mono.Join.Moor.Hit s.U s.d s.E s.Z
```

### `Mono.Join.Ferry.Lockgate.comparison`

`Mechanics/MCJoin/LockgateTest.lean:32` · theorem · group 314, line 8117

```lean
Mono.Join.Ferry.Lockgate.comparison {N K : Type} [CommRing N] [Algebra ℂ N] [Field K] [CharZero K] [Algebra ℂ K]
  {I : Ideal Mono.Join.Ferry.Test23} [Algebra (Mono.Join.Ferry.Test23 ⧸ I) K] {U : Fin 24 → N} {i : N →ₐ[ℂ] K}
  {d : Mono.Twist.Frame.Axis → Derivation ℂ N N} {D : Mono.Twist.Frame.Pole.Fields K} {E Z : Derivation ℂ N N}
  (s : Mono.Join.Ferry.Bitts.Observation U d i I D E Z) [I.IsPrime] [IsFractionRing (Mono.Join.Ferry.Test23 ⧸ I) K]
  [IsDomain N] [Algebra ℚ N] [IsScalarTower ℚ ℂ N] (h : Mono.Join.Ferry.Capstan.SlotAngles U d E Z)
  [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N] : Mono.Join.Moor.AtBTest U
```

### `Mono.Join.AtMinus.Ravel.assemble`

`Mechanics/MCJoin/RavelAssembly.lean:39` · theorem · group 315, line 59

```lean
Mono.Join.AtMinus.Ravel.assemble {N K : Type} [CommRing N] [Algebra ℂ N] [Algebra ℚ N] [IsScalarTower ℚ ℂ N] [Field K]
  [CharZero K] {U : Fin 24 → N} {d : Mono.Twist.Frame.Axis → Derivation ℂ N N} {E Z : Derivation ℂ N N} {x : Fin 9 → N}
  {ι : N →+* K}
  (s :
    Mono.Join.Quay.Physical U (d Mono.Twist.Frame.Axis.u + Complex.I • d Mono.Twist.Frame.Axis.v)
      (d Mono.Twist.Frame.Axis.u - Complex.I • d Mono.Twist.Frame.Axis.v) (Complex.I • d Mono.Twist.Frame.Axis.n) E Z)
  (r : Mono.Join.AtMinus.Lantern.Frame U d E Z x ι) {A : Type} [CommRing A] [Algebra ℂ A] [IsNoetherianRing A]
  [IsLocalRing A] [IsIntegrallyClosed N] [IsDomain N] [IsNoetherianRing N]
  [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N] (ν : N →ₐ[ℂ] A) (σ : A →ₐ[ℂ] ℂ)
  [IsAdicComplete (RingHom.ker σ) A] (m : Mono.Join.AtMinus.Lantern.Mark U d E Z (σ.comp ν))
  (dense : Mono.Join.Moor.LocalAxis.DenseAt ν σ) (P : Ideal A) (hp : P ∈ minimalPrimes A) (τ : A ⧸ P →ₐ[ℂ] ℂ)
  (same : τ.comp (Ideal.Quotient.mkₐ ℂ P) = σ) (unit : IsUnit (Mono.Contact.ScalePart.shear U)) (live : U 0 + U 4 ≠ 0)
  (weir : Mono.Join.Moor.AtBTest U) (large : 4 < Algebra.trdeg ℂ N)
  (sp : Mono.Join.Torus.split (Mono.Join.Ferry.Capstan.combinedField E Z)) :
  let j := (Ideal.Quotient.mkₐ ℂ P).comp ν;
  let I := Ideal.span {U 0 - (algebraMap ℂ N) (1 / 2), U 8 - 1};
  ∀ [inst : Algebra (N ⧸ I) A] [inst_1 : IsScalarTower ℂ (N ⧸ I) A] [inst_2 : Module.Flat (N ⧸ I) A],
    (∀ (y : N), ν y = (algebraMap (N ⧸ I) A) ((Ideal.Quotient.mk I) y)) →
      P = ⊥ ∧
        IsDomain (A ⧸ P) ∧
          IsIntegrallyClosed (A ⧸ P) ∧
            Mono.Join.Moor.Ranks N (A ⧸ P) ∧
              Mono.Join.Moor.Decision U j τ (Mono.Join.Moor.Hit U d E Z) ∧
                (Mono.Join.Moor.Moves U j τ → Algebra.trdeg ℂ N ≤ 6) ∧
                  (¬Mono.Join.Ferry.Lands U →
                    ¬Mono.Join.Moor.Hit U d E Z → ∃ Q, Mono.Join.AtMinus.Ravel.Branch U d (σ.comp ν) Q)
```

### `Mono.Join.AtMinus.Ravel.observed_hit`

`Mechanics/MCJoin/RavelObserved.lean:40` · theorem · group 315, line 2221

```lean
Mono.Join.AtMinus.Ravel.observed_hit {N K : Type} [CommRing N] [Algebra ℂ N] [Algebra ℚ N] [IsScalarTower ℚ ℂ N]
  [Field K] [CharZero K] [Algebra ℂ K] {I : Ideal Mono.Join.Ferry.Test23} [I.IsPrime]
  [Algebra (Mono.Join.Ferry.Test23 ⧸ I) K] [IsFractionRing (Mono.Join.Ferry.Test23 ⧸ I) K] {U : Fin 24 → N}
  {i : N →ₐ[ℂ] K} {d : Mono.Twist.Frame.Axis → Derivation ℂ N N} {D : Mono.Twist.Frame.Pole.Fields K}
  {E Z : Derivation ℂ N N} (s : Mono.Join.Ferry.Bitts.Observation U d i I D E Z) [IsDomain N] [IsIntegrallyClosed N]
  [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N] {χ : N →ₐ[ℂ] ℂ}
  (h : Mono.Join.Ferry.Capstan.SlotAngles U d E Z) (m : Mono.Join.AtMinus.Lantern.Mark U d E Z χ)
  (rank : 4 ≤ Algebra.trdeg ℂ (Mono.Join.Ferry.Test23 ⧸ I)) : Mono.Join.Moor.Hit U d E Z
```

### `Mono.Join.PressureSpin.Sorrel.by_systems`

`Mechanics/MCJoin/SorrelAvailable.lean:58` · theorem · group 312, line 7339

```lean
Mono.Join.PressureSpin.Sorrel.by_systems {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W)
  (T : Mono.Closure.Selected (Mono.Join.augmentedSamples f)) (h : f.tests) (tw : ∀ p ∈ W, f.twist p ≠ 0)
  (sh : ∀ p ∈ W, f.shearK p ≠ 0)
  (rule :
    ∀ (K : Type) [inst : Field K] [inst_1 : CharZero K] [inst_2 : Algebra ℂ K]
      [inst_3 : Algebra (Mono.Closure.Poly ⧸ Mono.Closure.vanishing T.carrier) K]
      [inst_4 : IsFractionRing (Mono.Closure.Poly ⧸ Mono.Closure.vanishing T.carrier) K],
      Mono.Join.PressureSpin.Sorrel.System (Mono.Closure.vanishing T.carrier) K →
        4 ≤ Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ Mono.Closure.vanishing T.carrier) → False) :
  Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ Mono.Closure.vanishing T.carrier) ≤ 3
```

### `Mono.Join.PressureSpin.Ravel.component`

`Mechanics/MCJoin/RavelPhysical.lean:40` · theorem · group 315, line 2440

```lean
Mono.Join.PressureSpin.Ravel.component {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W)
  (T : Mono.Closure.Selected (Mono.Join.augmentedSamples f)) (h : f.tests) (tw : ∀ p ∈ W, f.twist p ≠ 0)
  (sh : ∀ p ∈ W, f.shearK p ≠ 0) : Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ Mono.Closure.vanishing T.carrier) ≤ 3
```

## §37 · Rank and twist

### `Mono.Join.family_rank_three`

`Mechanics/MCJoin/OutputRank.lean:19` · theorem · group 6, line 5031

```lean
Mono.Join.family_rank_three {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (h : f.tests)
  (dep :
    ∀ (c : Mono.Closure.Selected (Mono.Join.augmentedSamples f)) (L : Fin 4 → Mono.Closure.Poly),
      ∃ P, P ≠ 0 ∧ ∀ z ∈ c.carrier, (MvPolynomial.eval fun i => (MvPolynomial.eval z) (L i)) P = 0)
  {z : Mono.Join.FamilyPoint} (hz : z.2.2 ∈ U) :
  Module.finrank ℝ ↥(LinearMap.range ↑(fderiv ℝ (Mono.Join.familyRead f) z)) ≤ 3
```

### `Mono.Join.family_range`

`Twist/MCTwist/FamilyRank.lean:79` · theorem · group 5, line 6965

```lean
Mono.Join.family_range {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) {z : Mono.Join.FamilyPoint} (h : f.tests)
  (hz : z.2.2 ∈ U) (ht : (Mono.Join.familyState f z).t ≠ 0) :
  LinearMap.range ↑(fderiv ℝ (Mono.Join.familyRead f) z) =
    LinearMap.range (Mono.Join.motionMap (Mono.Join.familyState f z) ht)
```

### `Mono.Join.PressureSpin.Ravel.augmented_rank_of_components`

`Mechanics/MCJoin/MeasuredRank.lean:17` · theorem · group 315, line 3193

```lean
Mono.Join.PressureSpin.Ravel.augmented_rank_of_components {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W)
  (h : f.tests)
  (bound :
    ∀ (T : Mono.Closure.Selected (Mono.Join.augmentedSamples f)),
      Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ Mono.Closure.vanishing T.carrier) ≤ 3)
  (z : Mono.Join.FamilyPoint) (hz : z.2.2 ∈ W) :
  Module.finrank ℝ ↥(LinearMap.range ↑(fderiv ℝ (Mono.Join.familyRead f) z)) ≤ 3
```

### `Mono.Join.PressureSpin.Ravel.five_column_rank`

`Mechanics/MCJoin/MeasuredRank.lean:28` · theorem · group 315, line 3209

```lean
Mono.Join.PressureSpin.Ravel.five_column_rank {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W) (h : f.tests)
  (tw : ∀ y ∈ W, f.twist y ≠ 0) (sh : ∀ y ∈ W, f.shearK y ≠ 0) (z : Mono.Join.FamilyPoint) (hz : z.2.2 ∈ W) :
  ∃ (ht : (Mono.Join.familyState f z).t ≠ 0),
    Module.finrank ℝ ↥(LinearMap.range (Mono.Join.motionMap (Mono.Join.familyState f z) ht)) ≤ 3
```

### `Mono.Join.PressureSpin.Ravel.twist`

`Mechanics/MCJoin/RavelClassification.lean:26` · theorem · group 315, line 343

```lean
Mono.Join.PressureSpin.Ravel.twist {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W) (h : f.tests)
  (y : Mono.Cartesian.V) : y ∈ W → f.twist y = 0
```

## §§28 and 37 · Regular levels and integral curves

### `Mono.Join.LevelNormals.tangent_level`

`Mechanics/MCJoin/LevelNormals.lean:13` · theorem · group 315, line 2671

```lean
Mono.Join.LevelNormals.tangent_level {U : Set Mono.Cartesian.V} {y : Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  {s : Mono.Cartesian.V → ℝ} (hy : y ∈ U) (g : Mono.Cartesian.grad s y = f.n y) :
  (fderiv ℝ s y) (f.n y) = 1 ∧ ∀ (w : Mono.Cartesian.V), (fderiv ℝ s y) w = 0 ↔ ∃ a b, w = a • f.u y + b • f.v y
```

### `Mono.Join.LevelNormals.trajectory`

`Mechanics/MCJoin/LevelNormals.lean:30` · theorem · group 315, line 2738

```lean
Mono.Join.LevelNormals.trajectory {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (z : ∀ p ∈ U, f.twist p = 0 ∧ f.acceleration p = 0) {J : Set ℝ} (o : IsOpen J) (k : IsPreconnected J)
  {γ : ℝ → Mono.Cartesian.V} (m : ∀ t ∈ J, γ t ∈ U) (h : ∀ t ∈ J, HasDerivAt γ (f.n (γ t)) t) {t u : ℝ} (ht : t ∈ J)
  (hu : u ∈ J) : f.n (γ t) = f.n (γ u) ∧ γ t = γ u + (t - u) • f.n (γ u)
```

### `Mono.Join.LevelNormals.same_normal`

`Mechanics/MCJoin/LevelNormals.lean:58` · theorem · group 315, line 2833

```lean
Mono.Join.LevelNormals.same_normal {U : Set Mono.Cartesian.V} {x : Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (z : ∀ p ∈ U, f.twist p = 0 ∧ f.acceleration p = 0) (h : f.tests) (hx : x ∈ U) :
  ∀ᶠ (q : ℝ × Mono.Cartesian.V) in nhds (0, x), f.n (q.2 + q.1 • f.n q.2) = f.n q.2
```

### `Mono.Join.LevelNormals.Surfaces`

`Mechanics/MCJoin/LevelNormals.lean:107` · def · group 315, line 3108

```lean
Mono.Join.LevelNormals.Surfaces {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (x : Mono.Cartesian.V) : Prop
```

### `Mono.Join.LevelNormals.Trajectories`

`Mechanics/MCJoin/LevelNormals.lean:121` · def · group 315, line 3133

```lean
Mono.Join.LevelNormals.Trajectories {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) : Prop
```

### `Mono.Join.LevelNormals.surfaces`

`Mechanics/MCJoin/LevelNormals.lean:172` · theorem · group 315, line 3143

```lean
Mono.Join.LevelNormals.surfaces {U : Set Mono.Cartesian.V} {x : Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (z : ∀ p ∈ U, f.twist p = 0 ∧ f.acceleration p = 0) (h : f.tests) (hx : x ∈ U) : Mono.Join.LevelNormals.Surfaces f x
```

### `Mono.Join.LevelNormals.trajectories`

`Mechanics/MCJoin/LevelNormals.lean:217` · theorem · group 315, line 3187

```lean
Mono.Join.LevelNormals.trajectories {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (z : ∀ p ∈ U, f.twist p = 0 ∧ f.acceleration p = 0) : Mono.Join.LevelNormals.Trajectories f
```

## Additional comparison entries

### `Mono.Join.finite`

`Mechanics/MCJoin/Finite.lean:11` · theorem · group 43, line 46307

```lean
Mono.Join.finite {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ) :
  Mono.Mechanics.Universal m ↔ Mono.Mechanics.Cubics.tests m
```

### `Mono.Join.shortcubic`

`Mechanics/MCJoin/Experiment.lean:11` · theorem · group 1, line 16631

```lean
Mono.Join.shortcubic {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ)
  (balances : Mono.Mechanics.FortyFour m) {d : List ℤ} (hd : (3, d) ∈ Mono.Mechanics.lawRows) {x : Mono.Cartesian.V}
  (hx : x ∈ b.region) :
  Mono.Cartesian.cross (Mono.Cartesian.grad (Mono.Mechanics.form d ∘ Mono.Mechanics.readings m) x)
      (Matrix.mulVec (Mono.Mechanics.stress m (Mono.Mechanics.form d) x)
        (Mono.Cartesian.grad (Mono.Mechanics.form d ∘ Mono.Mechanics.readings m) x)) =
    0
```

### `Mono.Mechanics.semicircle`

`Mechanics/MCMechanics/Semicircle.lean:97` · theorem · group 2, line 27580

```lean
Mono.Mechanics.semicircle {S R : Mono.Mechanics.PlaneMat}
  (h : ∀ (a b : ℝ), a ≠ 0 ∨ b ≠ 0 → Matrix.det (a • S + b • R) < 0) (u v : Mono.Mechanics.Plane)
  (e : ∀ (a b : ℝ), a • u + b • v ≠ 0 → ∃ r, Matrix.mulVec (a • S + b • R) (a • u + b • v) = r • (a • u + b • v))
  (a b : ℝ) : a • u + b • v = 0
```

### `Mono.Join.five_readings`

`Mechanics/MCJoin/Five.lean:10` · theorem · group 2, line 18000

```lean
Mono.Join.five_readings {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ)
  (h : Mono.Mechanics.FortyFour m) {x : Mono.Cartesian.V} (hx : x ∈ b.region) (j : Fin 8) (hj : j ∈ [0, 2, 4, 6, 7]) :
  let n := m.planeNormal x ⋯;
  let g := Mono.Cartesian.grad (fun y => Mono.Mechanics.readings m y j) x;
  (∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) g = 0) ∧
    (Mono.Cartesian.cross n (Matrix.mulVec (Mono.Mechanics.leftStrain χ x) n) ≠ 0 → g = 0)
```

### `Mono.Join.nonprincipal_patch`

`Mechanics/MCJoin/Nonprincipal.lean:13` · theorem · group 3, line 17194

```lean
Mono.Join.nonprincipal_patch {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ)
  (h : Mono.Mechanics.FortyFour m) {x : Mono.Cartesian.V} (hx : x ∈ b.region)
  (hn :
    let n := m.planeNormal x ⋯;
    Mono.Cartesian.cross n (Matrix.mulVec (Mono.Mechanics.leftStrain χ x) n) ≠ 0) :
  let f := Mono.Mechanics.Tip.gramFrame m;
  let z := fun y =>
    let v := Matrix.mulVec (Mono.Mechanics.leftStrain χ y) (f.n y);
    v - Mono.Cartesian.dot (f.n y) v • f.n y;
  ∃ D,
    Mono.Cartesian.Patch b.region D ∧
      x ∈ D ∧
        ∀ y ∈ D,
          Mono.Cartesian.cross (f.n y) (Matrix.mulVec (Mono.Mechanics.leftStrain χ y) (f.n y)) ≠ 0 ∧
            Mono.Mechanics.readings m y = Mono.Mechanics.readings m x ∧
              m.opening (χ.inverse y) = m.opening (χ.inverse x) ∧
                Mono.Cartesian.dot (f.u y) (z y) = Mono.Cartesian.dot (f.u x) (z x) ∧
                  Mono.Cartesian.dot (f.v y) (z y) = Mono.Cartesian.dot (f.v x) (z x)
```

### `Mono.Mechanics.Principal.normalforces`

`Mechanics/MCMechanics/NormalForces.lean:106` · theorem · group 6, line 9875

```lean
Mono.Mechanics.Principal.normalforces {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b}
  (m : Mono.Cartesian.Marks χ) (h : Mono.Mechanics.FortyFour m) {x : Mono.Cartesian.V} (hx : x ∈ b.region)
  (hr : ∃ j, Mono.Mechanics.Principal.rate m j x ≠ 0) (l : Fin 8) :
  l ∈ [0, 2, 4, 6] → ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Mechanics.Principal.force m l x) = 0
```

### `Mono.Mechanics.Span.universal_pencil`

`Mechanics/MCMechanics/ReadingPencil.lean:38` · theorem · group 45, line 2376

```lean
Mono.Mechanics.Span.universal_pencil {x : Mono.Cartesian.V} {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (h : Mono.Mechanics.Universal m) (hx : x ∈ B.region) : Mono.Mechanics.Span.pencil m x
```

### `Mono.Mechanics.Span.stress_span`

`Mechanics/MCMechanics/StressSpan.lean:54` · theorem · group 45, line 6145

```lean
Mono.Mechanics.Span.stress_span {x : Mono.Cartesian.V} {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (hx : x ∈ B.region) :
  (Mono.Mechanics.Span.principal m x →
      Module.finrank ℝ ↥(Mono.Mechanics.Span.particle m x) = 4 ∧
        ∀ (T : Mono.Cartesian.Mat),
          T ∈ Mono.Mechanics.Span.particle m x ↔
            Matrix.transpose T = T ∧
              ∃ l, Matrix.mulVec T (Mono.Mechanics.Span.axes m hx).n = l • (Mono.Mechanics.Span.axes m hx).n) ∧
    (¬Mono.Mechanics.Span.principal m x →
      Module.finrank ℝ ↥(Mono.Mechanics.Span.particle m x) = 6 ∧
        ∀ (T : Mono.Cartesian.Mat), T ∈ Mono.Mechanics.Span.particle m x ↔ Matrix.transpose T = T)
```

### `Mono.Mechanics.Span.variation`

`Mechanics/MCMechanics/Variation.lean:69` · theorem · group 45, line 6593

```lean
Mono.Mechanics.Span.variation {x : Mono.Cartesian.V} {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) (hx : x ∈ B.region) (h : Mono.Mechanics.Span.pencil m x) :
  (¬Mono.Mechanics.Span.principal m x →
      ∀ (j : Fin 8), Mono.Cartesian.grad (fun y => Mono.Mechanics.readings m y j) x = 0) ∧
    (Mono.Mechanics.Span.principal m x →
      ∀ (j : Fin 8),
        ∃ l, Mono.Cartesian.grad (fun y => Mono.Mechanics.readings m y j) x = l • (Mono.Mechanics.Tip.gramFrame m).n x)
```

### `Mono.Join.common_iff`

`Mechanics/MCJoin/CommonBall.lean:11` · theorem · group 8, line 3380

```lean
Mono.Join.common_iff {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ)
  (hn :
    ∀ y ∈ b.region,
      let n := (Mono.Mechanics.Tip.gramFrame m).n y;
      Mono.Cartesian.cross n (Matrix.mulVec (Mono.Mechanics.leftStrain χ y) n) = 0) :
  Mono.Mechanics.Universal m ↔
    (Mono.Mechanics.Tip.gramFrame m).tests ∧
      (∀ x ∈ b.region,
          ∀ (j : Fin 8) (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Mechanics.Principal.rate m j x) = 0) ∧
        ∀ x ∈ b.region,
          (∃ j, Mono.Mechanics.Principal.rate m j x ≠ 0) →
            ∀
              T ∈
                [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                  (Mono.Mechanics.Tip.gramFrame m).mixed],
              ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
```

### `Mono.Join.rigid_gram_iff`

`Mechanics/MCJoin/CommonBall.lean:66` · theorem · group 8, line 4004

```lean
Mono.Join.rigid_gram_iff {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ)
  (hB : ∀ y ∈ b.region, Mono.Mechanics.leftStrain χ y = 1) :
  Mono.Mechanics.Universal m ↔
    (Mono.Mechanics.Tip.gramFrame m).tests ∧
      (∀ x ∈ b.region,
          ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x) = 0) ∧
        ∀ x ∈ b.region,
          Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
            ∀
              T ∈
                [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                  (Mono.Mechanics.Tip.gramFrame m).mixed],
              ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
```

### `Mono.Join.regular_layers`

`Mechanics/MCJoin/RegularFrame.lean:13` · theorem · group 8, line 8741

```lean
Mono.Join.regular_layers {b : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement b} (m : Mono.Cartesian.Marks χ)
  (h : Mono.Mechanics.FortyFour m) {x : Mono.Cartesian.V} (hx : x ∈ b.region)
  (hr : ∃ j, Mono.Mechanics.Principal.rate m j x ≠ 0) :
  let f := Mono.Mechanics.Tip.gramFrame m;
  ∃ U,
    Mono.Cartesian.Patch b.region U ∧
      x ∈ U ∧
        (∃ j, ∀ y ∈ U, Mono.Mechanics.Principal.rate m j y ≠ 0) ∧
          (∀ y ∈ U,
              f.twist y = 0 ∧
                f.acceleration y = 0 ∧
                  Mono.Leaves.Offset.gauss f y = 0 ∧
                    ∀ (w : Mono.Cartesian.V),
                      Mono.Cartesian.dot (f.n y) w = 0 →
                        (fderiv ℝ f.u y) w = Mono.Cartesian.dot (f.n y) ((fderiv ℝ f.u y) w) • f.n y ∧
                          (fderiv ℝ f.v y) w = Mono.Cartesian.dot (f.n y) ((fderiv ℝ f.v y) w) • f.n y) ∧
            ((∀ᶠ (y : Mono.Cartesian.V) in nhds x, y ∈ U ∧ f.n y = f.n x) ∨
              ∃ c e,
                Mono.Cartesian.dot e e = 1 ∧
                  ∀ᶠ (y : Mono.Cartesian.V) in nhds x,
                    y ∈ U ∧
                      Mono.Leaves.Offset.H f y ≠ 0 ∧
                        y - c - Mono.Cartesian.dot e (y - c) • e = (1 / Mono.Leaves.Offset.H f y) • f.n y)
```

### `Mono.Early.Plane.polyanalytic_unit`

`Leaves/MCEarly/Polyanalytic.lean:116` · theorem · group 3, line 987

```lean
Mono.Early.Plane.polyanalytic_unit {U : Set ℂ} (ho : IsOpen U) (hc : IsConnected U) {N : ℕ} {a : ℕ → ℂ → ℂ}
  (ha : ∀ j ≤ N, DifferentiableOn ℂ (a j) U) {W : ℂ → ℂ}
  (hw : ∀ z ∈ U, W z = ∑ j ∈ Finset.range (N + 1), a j z * (starRingEnd ℂ) z ^ j) (hu : ∀ z ∈ U, ‖W z‖ = 1) :
  ∃ p l,
    p ≠ 0 ∧
      p.natDegree ≤ N ∧
        ‖l‖ = 1 ∧
          ∀ z ∈ U, Polynomial.eval z p ≠ 0 ∧ W z = l * (starRingEnd ℂ) (Polynomial.eval z p) / Polynomial.eval z p
```

### `Mono.Early.Plane.cartesian_mark`

`Leaves/MCEarly/PlaneFrame.lean:123` · theorem · group 2, line 32568

```lean
Mono.Early.Plane.cartesian_mark {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (ct : Mono.Cartesian.ClosedForce U (f.uu - f.vv)) (cs : Mono.Cartesian.ClosedForce U f.mixed)
  (hn : ∀ x ∈ U, f.n x = Mono.Cartesian.basis 2 ∨ f.n x = -Mono.Cartesian.basis 2) {x : Mono.Cartesian.V} (hx : x ∈ U) :
  ∃ r,
    0 < r ∧
      (∀ s ∈ Metric.ball (x 2) r,
          ∀ z ∈ Metric.ball (Mono.Early.Plane.coordinate x) r, Mono.Early.Plane.position s z ∈ U) ∧
        ((∃ l,
            ContDiffOn ℝ (↑⊤) l (Metric.ball (x 2) r) ∧
              ∀ s ∈ Metric.ball (x 2) r,
                ‖l s‖ = 1 ∧
                  ∀ z ∈ Metric.ball (Mono.Early.Plane.coordinate x) r,
                    Mono.Early.Plane.horizontal_phase f (Mono.Early.Plane.position s z) = l s) ∨
          ∃ c l,
            c ∉ Metric.ball (Mono.Early.Plane.coordinate x) r ∧
              ‖l‖ = 1 ∧
                ∀ s ∈ Metric.ball (x 2) r,
                  ∀ z ∈ Metric.ball (Mono.Early.Plane.coordinate x) r,
                    Mono.Early.Plane.horizontal_phase f (Mono.Early.Plane.position s z) =
                      l * ((starRingEnd ℂ) z - (starRingEnd ℂ) c) / (z - c))
```

### `Mono.Early.Meridian.azimuthal_impossible`

`Leaves/MCEarly/Azimuthal.lean:86` · theorem · group 1, line 21993

```lean
Mono.Early.Meridian.azimuthal_impossible {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (ht : Mono.Cartesian.ClosedForce U (f.uu - f.vv)) (hs : Mono.Cartesian.ClosedForce U f.mixed)
  (hoff : ∀ x ∈ U, 0 < x 0 ^ 2 + x 1 ^ 2)
  (hn : ∀ x ∈ U, f.n x = Mono.Early.Meridian.azimuthal x ∨ f.n x = -Mono.Early.Meridian.azimuthal x) : False
```

### `Mono.Mechanics.Fixed.fixedaxis`

`Mechanics/MCMechanics/FixedAxis.lean:41` · theorem · group 40, line 3724

```lean
Mono.Mechanics.Fixed.fixedaxis {D : Set Mono.Cartesian.V} {z : Mono.Cartesian.V} (ho : IsOpen D) (con : IsConnected D)
  (unit : Mono.Cartesian.dot z z = 1) {k : Mono.Cartesian.V → Mono.Cartesian.V} (sm : ContDiffOn ℝ (↑⊤) k D)
  (uk : ∀ y ∈ D, Mono.Cartesian.dot (k y) (k y) = 1) (horizontal : ∀ y ∈ D, Mono.Cartesian.dot z (k y) = 0)
  (kk : Mono.Cartesian.ClosedForce D fun y => Mono.Cartesian.dyad (k y) (k y))
  (kz : Mono.Cartesian.ClosedForce D fun y => Mono.Cartesian.symDyad (k y) z) :
  (∃ a, ∀ y ∈ D, k y = a) ∨
    ∃ c ε,
      Mono.Cartesian.dot z c = 0 ∧
        ε ^ 2 = 1 ∧
          ∀ y ∈ D,
            0 < Mono.Mechanics.Fixed.radius z c y ∧
              k y =
                (ε / Mono.Mechanics.Fixed.radius z c y) • Mono.Cartesian.cross z (Mono.Mechanics.Fixed.plane z y - c)
```

### `Mono.Mechanics.Tilt.tiltfinite`

`Mechanics/MCMechanics/TiltFiniteBox.lean:24` · theorem · group 40, line 23595

```lean
Mono.Mechanics.Tilt.tiltfinite {D : Set Mono.Cartesian.V} {x : Mono.Cartesian.V} {c s : ℝ} {ψ : Mono.Cartesian.V → ℝ}
  (f : Mono.Cartesian.Frame D) (hr : ∀ y ∈ D, 0 < Mono.Early.Shell.r y) (hp : c ^ 2 + s ^ 2 = 1)
  (hψ : ContDiffOn ℝ (↑⊤) ψ D) (ha : ∀ y ∈ D, f.u y = Mono.Mechanics.Cylinder.axis c s y)
  (hk : ∀ y ∈ D, f.v y = Real.cos (ψ y) • Mono.Mechanics.Cylinder.side c s y + Real.sin (ψ y) • Mono.Cartesian.basis 2)
  (hx : x ∈ D) (hvv : Mono.Cartesian.ClosedForce D f.vv) (hm : Mono.Cartesian.ClosedForce D f.mixed) (hc : c ≠ 0)
  (nd : fderiv ℝ ψ x ≠ 0) :
  ∃ y ∈ D,
    ∃ ε δ,
      0 < ε ∧
        0 < δ ∧
          Metric.ball y ε ⊆ D ∧
            ∃ σ,
              σ (ψ y) = y ∧
                (∀ t ∈ Metric.ball (ψ y) δ,
                    σ t ∈ D ∧
                      ContDiffAt ℝ (↑⊤) σ t ∧ ψ (σ t) = t ∧ ContDiffAt ℝ (↑⊤) (Mono.Mechanics.Tilt.velocity ψ ∘ σ) t) ∧
                  ∀ z ∈ Metric.ball y ε,
                    ψ z ∈ Metric.ball (ψ y) δ ∧
                      fderiv ℝ ψ z ≠ 0 ∧
                        Real.sin (ψ z) ≠ 0 ∧
                          (Mono.Mechanics.Tilt.choices c s (Real.sin (ψ z)) (Real.cos (ψ z))).Finite ∧
                            Mono.Mechanics.Tilt.velocity ψ z = Mono.Mechanics.Tilt.velocity ψ (σ (ψ z))
```

### `Mono.Join.material_affine_iff`

`Mechanics/MCJoin/MaterialAffine.lean:14` · theorem · group 43, line 46916

```lean
Mono.Join.material_affine_iff {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B} (m : Mono.Cartesian.Marks χ)
  {F : Mono.Cartesian.Mat} {q : Mono.Cartesian.V} (aff : ∀ X ∈ χ.source, χ.place X = Matrix.mulVec F X + q)
  (ne : F * Matrix.transpose F ≠ 1) :
  Mono.Mechanics.Universal m ↔
    (∃ w, ∀ X ∈ χ.source, ∀ (i : Fin 2), m.N i X = w i) ∨
      Mono.Mechanics.Fixed.principal_planes m F ∨
        ∃ z d μ,
          Mono.Cartesian.dot z z = 1 ∧
            0 < d ∧
              0 < d + μ ∧
                μ ≠ 0 ∧
                  (∀ (v : Fin 3 → ℝ), (F * Matrix.transpose F).mulVec v = d • v + (μ * Mono.Cartesian.dot z v) • z) ∧
                    let Z := Mono.Mechanics.Fixed.referenceAxis F z (d + μ);
                    (∃ C θ,
                        Mono.Cartesian.dot Z C = 0 ∧
                          (∀ X ∈ χ.source, 0 < Mono.Mechanics.Fixed.radius Z C X) ∧
                            ∀ X ∈ χ.source,
                              m.opening X = Real.cos (θ 0 - θ 1) ∧
                                ∀ (i : Fin 2),
                                  m.N i X =
                                    Real.cos (θ i) • Mono.Mechanics.Fixed.out Z C X +
                                      Real.sin (θ i) • Mono.Mechanics.Fixed.azimuth Z C X) ∨
                      ∃ C,
                        Mono.Cartesian.dot Z C = 0 ∧
                          (∀ X ∈ χ.source, 0 < Mono.Mechanics.Fixed.radius Z C X) ∧
                            ∀ X ∈ χ.source,
                              ∃ θ,
                                (∀ᶠ (u : ℝ) in nhds (Mono.Mechanics.Fixed.radius Z C X),
                                    ∀ (i : Fin 2), ContDiffAt ℝ (↑⊤) (θ i) u) ∧
                                  ∀ᶠ (Y : Mono.Cartesian.V) in nhds X,
                                    Y ∈ χ.source ∧
                                      let R := Mono.Mechanics.Fixed.radius Z C Y;
                                      m.opening Y = Real.cos (θ 0 R - θ 1 R) ∧
                                        ∀ (i : Fin 2),
                                          m.N i Y =
                                            Real.cos (θ i R) • Mono.Mechanics.Fixed.azimuth Z C Y + Real.sin (θ i R) • Z
```

### `Mono.Join.LogAxis.log_tangents_iff`

`Mechanics/MCJoin/LogMeasured.lean:40` · theorem · group 110, line 11253

```lean
Mono.Join.LogAxis.log_tangents_iff {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B}
  (m : Mono.Cartesian.Marks χ) {X : Mono.Cartesian.V} {T : Set Mono.Cartesian.V} {g h : Ericksen.Local.Motion}
  {A M K E R : ℝ} {ha : 0 < A} {hr : 0 < R} {hv : A ^ 2 * M * E = 1}
  (s : Mono.Mechanics.Listed.Sector χ X (Ericksen.Local.Family.logCylinder A M K E R ha hr hv) g h χ.source T) :
  Mono.Mechanics.Universal m ↔
    if K = 0 ∧ M ^ 2 = 1 ∧ A = 1 then
      (Mono.Mechanics.Tip.gramFrame m).tests ∧
        (∀ x ∈ B.region,
            ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x) = 0) ∧
          ∀ x ∈ B.region,
            Mono.Cartesian.grad (Mono.Mechanics.Tip.q m) x ≠ 0 →
              ∀
                T ∈
                  [(Mono.Mechanics.Tip.gramFrame m).uu, (Mono.Mechanics.Tip.gramFrame m).vv,
                    (Mono.Mechanics.Tip.gramFrame m).mixed],
                ∀ (i : Fin 2), Mono.Cartesian.dot (m.carried i x) (Mono.Cartesian.divergence T x) = 0
    else
      if K = 0 ∧ M ^ 2 = 1 then Mono.Join.affine_layout m (Mono.Cartesian.jac χ.place X)
      else
        (∃ φ,
            ∀ y ∈ B.region,
              ∀ (i : Fin 2),
                ∃ (t : 0 < Mono.Cartesian.dot (m.carried i y) (m.carried i y)),
                  m.tangent i y t = Mono.Mechanics.Listed.cylindrical h y (Real.cos (φ i)) (Real.sin (φ i)) 0) ∨
          K = 0 ∧
            ∃ θ,
              (∀ (i : Fin 2), ContDiffOn ℝ (↑⊤) (θ i) (Mono.Mechanics.Listed.radii h B.region)) ∧
                ∀ y ∈ B.region,
                  ∀ (i : Fin 2),
                    ∃ (t : 0 < Mono.Cartesian.dot (m.carried i y) (m.carried i y)),
                      m.tangent i y t =
                        Mono.Mechanics.Listed.cylindrical h y 0
                          (Real.cos (θ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h y))))
                          (Real.sin (θ i (Mono.Early.Shell.r (Mono.Mechanics.Listed.reverse h y))))
```

### `Mono.Join.fixed_opening_curls`

`Mechanics/MCJoin/FrameCriterion.lean:10` · theorem · group 54, line 31582

```lean
Mono.Join.fixed_opening_curls {B : Mono.Cartesian.Ball} {χ : Mono.Cartesian.Placement B} (m : Mono.Cartesian.Marks χ)
  (hB : ∀ y ∈ B.region, Mono.Mechanics.leftStrain χ y = 1) {c : ℝ} (h : ∀ X ∈ χ.source, m.opening X = c) :
  Mono.Mechanics.Universal m ↔
    (∀ X ∈ χ.source, Mono.Cartesian.L (Mono.Mechanics.Raw.D (m.N 0)) X = 0) ∧
      (∀ X ∈ χ.source, Mono.Cartesian.L (Mono.Mechanics.Raw.D (m.N 1)) X = 0) ∧
        ∀ X ∈ χ.source, Mono.Cartesian.L (Mono.Mechanics.Raw.D (m.N 0 + m.N 1)) X = 0
```

### `Mono.Early.Sphere.tangent_impossible`

`Leaves/MCEarly/SphereFrame.lean:192` · theorem · group 4, line 27501

```lean
Mono.Early.Sphere.tangent_impossible {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U)
  (ct : Mono.Cartesian.ClosedForce U (f.uu - f.vv)) (cs : Mono.Cartesian.ClosedForce U f.mixed) (c : Mono.Cartesian.V)
  (hoff : ∀ x ∈ U, x ≠ c) (hu : ∀ x ∈ U, Mono.Cartesian.dot (f.u x) (x - c) = 0)
  (hv : ∀ x ∈ U, Mono.Cartesian.dot (f.v x) (x - c) = 0) : False
```

### `Mono.Join.straight_layout`

`Mechanics/MCJoin/StraightLayout.lean:81` · theorem · group 11, line 44072

```lean
Mono.Join.straight_layout {U : Set Mono.Cartesian.V} {x : Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (t : f.tests)
  (h : ∀ y ∈ U, f.twist y = 0 ∧ f.acceleration y = 0) (hx : x ∈ U) :
  ∃ a, Mono.Join.planeData (a.frame f) (a.coord x) ∨ Mono.Join.shellData (a.frame f) (a.coord x)
```

### `Mono.Join.umbilic_fixed`

`Mechanics/MCJoin/StraightLayout.lean:14` · theorem · group 11, line 43943

```lean
Mono.Join.umbilic_fixed {U : Set Mono.Cartesian.V} {x : Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (t : f.tests)
  (h : ∀ y ∈ U, f.twist y = 0 ∧ f.shearK y = 0) (hx : x ∈ U) :
  ∀ᶠ (y : Mono.Cartesian.V) in nhds x, y ∈ U ∧ f.n y = f.n x
```

### `Mono.Leaves.Pure.straight`

`Leaves/MCLeaves/PureStraight.lean:64` · theorem · group 9, line 14374

```lean
Mono.Leaves.Pure.straight {U : Set Mono.Cartesian.V} {x : Mono.Cartesian.V} {f : Mono.Cartesian.Frame U}
  (tw : ∀ y ∈ U, f.twist y = 0) (j : ∀ y ∈ U, f.tangentialJ y = 0) (t : f.tests) (hk : ∀ y ∈ U, f.shearK y ≠ 0)
  (hx : x ∈ U) : f.acceleration x = 0
```

### `Mono.Join.grid_excluded`

`Mechanics/MCJoin/GridExcluded.lean:15` · theorem · group 106, line 21638

```lean
Mono.Join.grid_excluded {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) {x : Mono.Cartesian.V} (t : f.tests)
  (tw : ∀ᶠ (y : Mono.Cartesian.V) in nhds x, f.twist y = 0) (hx : x ∈ U) : f.shearK x * f.tangentialJ x = 0
```

### `Mono.Leaves.Grid.Chart.parallel_excluded`

`Leaves/MCLeaves/ParallelExcluded.lean:85` · theorem · group 43, line 32004

```lean
Mono.Leaves.Grid.Chart.parallel_excluded {U W : Set Mono.Cartesian.V} {f : Mono.Cartesian.Frame U}
  {x z : Mono.Cartesian.V} (c : Mono.Leaves.Grid.Chart f x) {a : ℂ} {C : ℝ} {d : ℝ → ℂ} (t : f.tests)
  (tw : ∀ y ∈ U, f.twist y = 0) (o : IsOpen W) (sub : W ⊆ c.target) (shear : ∀ y ∈ W, f.shearK (c.place y) ≠ 0)
  (na : ‖a‖ = 1) (nC : 0 < C) {k : ℝ → ℝ} (sm : ∀ y ∈ W, ContDiffAt ℝ (↑⊤) k (y 2) ∧ ContDiffAt ℝ (↑⊤) d (y 2))
  (h :
    ∀ y ∈ W,
      (starRingEnd ℂ) (c.phase y) = a ∧
        c.ρ y = C * Real.exp ((starRingEnd ℂ) a * Mono.Leaves.Grid.pressure y).re ∧
          a * c.P y = Complex.I * ↑(k (y 2)) * Mono.Leaves.Grid.pressure y + d (y 2))
  (hz : z ∈ W) : False
```

### `Mono.Join.straight`

`Mechanics/MCJoin/StraightLeaves.lean:14` · theorem · group 55, line 17659

```lean
Mono.Join.straight {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (t : f.tests) (tw : ∀ y ∈ U, f.twist y = 0)
  (x : Mono.Cartesian.V) : x ∈ U → f.acceleration x = 0
```

### `Mono.Join.no_screw`

`Mechanics/MCJoin/NoTwist.lean:15` · theorem · group 43, line 47066

```lean
Mono.Join.no_screw {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (h : f.tests) (nz : ∀ y ∈ U, f.twist y ≠ 0)
  (sk : ∀ y ∈ U, f.shearK y = 0) : False
```

### `Mono.Join.tests_reconstruction`

`Mechanics/MCJoin/Reconstruction.lean:42` · theorem · group 3, line 17854

```lean
Mono.Join.tests_reconstruction {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (h : f.tests)
  {p : Mono.Cartesian.V} (hp : p ∈ U) (ht : f.twist p ≠ 0) :
  let s := (Mono.Join.frameRecord f p).state;
  let z := Mono.Twist.Frame.secondSource s.x s.q;
  let D := Mono.Twist.Frame.qResponse s.x s.q;
  let w := (Mono.Join.frameRecord f p).w;
  let b := Mono.Twist.Frame.thirdSource s z D w;
  ∃ (hn : s.t ≠ 0),
    Mono.Twist.Frame.secondProject z = z ∧
      Mono.Twist.Frame.thirdProject b = b ∧
        w = Mono.Twist.Frame.pivotNumerator s z D / s.t ∧
          ∀ (i : Mono.Twist.Frame.Axis),
            Mono.Twist.Frame.packState (Mono.Twist.Frame.movingTable (Mono.Join.axes f) (Mono.Join.connection f) p i)
                (Mono.Twist.Frame.movingTable (Mono.Join.axes f) (Mono.Join.measuredQ f) p i)
                (Mono.Twist.Frame.movingTable (Mono.Join.axes f)
                  (Mono.Twist.Frame.rField (Mono.Join.axes f) (Mono.Join.measuredQ f)) p i) =
              Mono.Twist.Frame.stateVelocity s hn i
```

### `Mono.Join.measured_brackets`

`Twist/MCTwist/FamilyBracket.lean:57` · theorem · group 5, line 6398

```lean
Mono.Join.measured_brackets {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) {z : Mono.Join.FamilyPoint}
  (h : f.tests) (hz : z.2.2 ∈ U) (ht : (Mono.Join.familyState f z).t ≠ 0) :
  let W := Mono.Join.familyWalk f;
  let Y := Mono.Join.familyRead f;
  let s := Mono.Join.familyState f z;
  let v := fun i => Mono.Twist.Frame.stateSlot (Mono.Twist.Frame.stateVelocity s ht i);
  (∀ (i j : Mono.Twist.Frame.Axis),
      Mono.Join.familyBracket Y (W i) (W j) z =
        Mono.Join.combineAxes v (Mono.Twist.Frame.conn s.x i j - Mono.Twist.Frame.conn s.x j i)) ∧
    (∀ (i : Mono.Twist.Frame.Axis), Mono.Join.familyBracket Y (fun x => Mono.Join.lengthStep) (W i) z = v i) ∧
      (∀ (i : Mono.Twist.Frame.Axis),
          Mono.Join.familyBracket Y (fun x => Mono.Join.phaseStep) (W i) z = Mono.Join.spinAxes v i) ∧
        Mono.Join.familyBracket Y (fun x => Mono.Join.lengthStep) (fun x => Mono.Join.phaseStep) z = 0
```

### `Mono.Join.PressureSpin.Sorrel.ordinary_fields`

`Mechanics/MCJoin/SorrelClear.lean:82` · theorem · group 313, line 142

```lean
Mono.Join.PressureSpin.Sorrel.ordinary_fields {K : Type} [Field K] [CharZero K] {I : Ideal Mono.Closure.Poly}
  [Algebra (Mono.Closure.Poly ⧸ I) K] [I.IsPrime] [IsFractionRing (Mono.Closure.Poly ⧸ I) K]
  (large : 4 ≤ Algebra.trdeg ℂ (Mono.Closure.Poly ⧸ I)) {W : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame W)
  (T : Mono.Closure.Selected (Mono.Join.augmentedSamples f)) (same : I = Mono.Closure.vanishing T.carrier) (h : f.tests)
  (tw : ∀ p ∈ W, f.twist p ≠ 0) (sh : ∀ p ∈ W, f.shearK p ≠ 0) :
  ∃ d,
    Mono.Join.PressureSpin.Sorrel.Spatial (Mono.Join.Pole.toField I K) d ∧
      Mono.Join.PressureSpin.Sorrel.clears (Mono.Join.Pole.toField I K) d
```

### `Mono.Join.Line.stationary_fibre`

`Mechanics/MCJoin/StationaryFibre.lean:39` · theorem · group 128, line 32433

```lean
Mono.Join.Line.stationary_fibre {K : Type} [Field K] [CharZero K] [Algebra ℂ K] {W : Set Mono.Cartesian.V}
  (f : Mono.Cartesian.Frame W) (t : f.tests) (tw : ∀ z ∈ W, f.twist z ≠ 0)
  (c : Mono.Closure.Selected (Mono.Join.augmentedSamples f)) (I : Ideal Mono.Closure.Poly) [I.IsPrime]
  (e : I = Mono.Closure.vanishing c.carrier) [Algebra (Mono.Closure.Poly ⧸ I) K]
  [IsFractionRing (Mono.Closure.Poly ⧸ I) K] (N : Subalgebra ℂ K) (U : Fin 24 → ↥N) (D : Mono.Twist.Frame.Pole.Fields K)
  [IsFractionRing (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) K]
  [IsIntegralClosure (↥N) (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) K] :
  let j := Mono.Join.Pole.toField I K;
  let s := Mono.Join.Pole.slots j;
  let ι := (algebraMap ℂ K) Complex.I;
  let Q := Mono.Join.Line.measured D s;
  let k := Mono.Twist.Frame.Pole.shearMark ι s.x;
  let b := (algebraMap ℂ ↥N) Complex.I * Mono.Contact.ScalePart.shear U;
  let J := Ideal.span {b - (algebraMap ℂ ↥N) (2 * Complex.I)};
  (∀ (z : ℂ), j (MvPolynomial.C z) = (algebraMap ℂ K) z) →
    (∀ (l : Fin 23), j (MvPolynomial.X l) = (algebraMap (↥N) K) (Mono.Join.Line.underlying23 U l)) →
      (∀ (x : K), x ∈ N ↔ IsIntegral (↥(Mono.Join.Divisor.chartRing (Mono.Join.Pole.ring j) k)) x) →
        IsUnit (Mono.Contact.ScalePart.shear U) →
          (algebraMap (↥N) K) (U 23) = Mono.Twist.Frame.Pole.w D s →
            k ≠ 0 →
              s.t ≠ 0 →
                Mono.Twist.Frame.Pole.Fixed D (Mono.Join.Pole.constants j) →
                  (∀ (i : Mono.Twist.Frame.Axis) (P : Mono.Closure.Poly),
                      j Mono.Join.pivotPoly * (D i) (j P) = j ((Mono.Join.spatialColumn i) P)) →
                    Mono.Twist.Frame.Pole.Laws D s →
                      (∀ (i l : Mono.Twist.Frame.Axis) (k : Fin 5), Mono.Twist.Frame.Pole.bracket D s.x i l (s.r k)) →
                        (∀ (ψ : ↥N →ₐ[ℂ] ℂ), 4 ≤ (RingHom.ker ψ).height) →
                          ∃ Y R a,
                            (algebraMap (↥N) K) b = k ∧
                              (∀ (i : Mono.Twist.Frame.Axis),
                                  (algebraMap (↥N) K) (a i) = Mono.Contact.WeightMotion.alpha D k i) ∧
                                ∃ L Z,
                                  (∀ (l : Fin 24),
                                      L (Mono.Contact.Orbit.chart ι Q l) = Mono.Contact.Orbit.scale ι Q l) ∧
                                    (∀ (l : Fin 24),
                                        Z (Mono.Contact.Orbit.chart ι Q l) = Mono.Contact.Orbit.phase ι Q l) ∧
                                      (∀ (z : ↥N),
                                          (algebraMap (↥N) K) (R z) =
                                            2 * L ((algebraMap (↥N) K) z) + Z ((algebraMap (↥N) K) z)) ∧
                                        (∀ (i : Mono.Twist.Frame.Axis) (z : ↥N),
                                            (algebraMap (↥N) K) ((Y i) z) =
                                              (Mono.Contact.WeightMotion.projected D (Derivation.restrictScalars ℚ L) k
                                                  i)
                                                ((algebraMap (↥N) K) z)) ∧
                                          Mono.Contact.ScalePart.chartReadings ℂ U ≤ Mono.Join.Radial.ringOf R b ∧
                                            ¬Mono.Join.Radial.rays R ⊆ ↑J.radical ∧
                                              ∃ d E Z,
                                                ∃ (_ : Mono.Join.Torus.split E) (_ : Mono.Join.Torus.split R),
                                                  (∀ (i : Mono.Twist.Frame.Axis) (z : ↥N),
                                                      (algebraMap (↥N) K) ((d i) z) = (D i) ((algebraMap (↥N) K) z)) ∧
                                                    (∀ (z : ↥N),
                                                        (algebraMap (↥N) K) (E z) = L ((algebraMap (↥N) K) z)) ∧
                                                      (∀ (z : ↥N), R z = 2 * E z + Z z) ∧
                                                        (∀ (i : Mono.Twist.Frame.Axis) (z : ↥N),
                                                            (d i) z = (Y i) z + a i * E z) ∧
                                                          let x := Mono.Join.Line.tableX N U;
                                                          (∀ (χ : ↥N →ₐ[ℂ] ℂ),
                                                              Mono.Twist.Frame.Pole.Ordinary.Data Complex.I χ x d E Z) ∧
                                                            let S := Mono.Join.Line.readings24 x d;
                                                            (∀ (i : Fin 23),
                                                                S i.castSucc = Mono.Join.Line.underlying23 U i) ∧
                                                              S 23 = U 23 ∧
                                                                Mono.Twist.Frame.Pole.Ordinary.firstNine S = x ∧
                                                                  Mono.Twist.Frame.Pole.Ordinary.reads S d ∧
                                                                    Mono.Twist.Frame.Pole.Ordinary.contact S d ∧
                                                                      Mono.Twist.Frame.Pole.Ordinary.Physical S d ∧
                                                                        ∃ P, ⋯
```

### `Mono.Join.Line.ordinary_height`

`Mechanics/MCJoin/OrdinaryHeight.lean:18` · theorem · group 109, line 14206

```lean
Mono.Join.Line.ordinary_height {N : Type} [CommRing N] [Algebra ℂ N] (S : Fin 24 → N)
  (f : Mono.Twist.Frame.Axis → Derivation ℂ N N) (ψ : N →ₐ[ℂ] ℂ)
  (e : ⇑ψ ∘ Mono.Twist.Frame.Pole.Ordinary.firstNine S = Mono.Twist.Frame.Pole.Ordinary.origin Complex.I)
  (st : Mono.Twist.Frame.Pole.Ordinary.stationary ψ f) (b : Mono.Twist.Frame.Pole.Ordinary.contact S f)
  (rd : Mono.Twist.Frame.Pole.Ordinary.reads S f) (p : Mono.Twist.Frame.Pole.Ordinary.Physical S f)
  (rate :
    ∀ (i : Mono.Twist.Frame.Axis) (l : Fin 23),
      Mono.Twist.Frame.Pole.Ordinary.Local.t S * (f i) (Mono.Twist.Frame.Pole.Ordinary.Local.records S l) ∈
        Algebra.adjoin ℂ (Set.range (Mono.Twist.Frame.Pole.Ordinary.Local.records S)))
  (U : Fin 24 → N) [Module.Finite (↥(Mono.Contact.ScalePart.chartReadings ℂ U)) N]
  (unit : IsUnit (Mono.Contact.ScalePart.shear U)) (un : ∀ (i : Fin 23), S i.castSucc = Mono.Join.Line.underlying23 U i)
  (E Z R : Derivation ℂ N N) (re : ∀ (z : N), R z = 2 * E z + Z z)
  (ex : ∀ (j : Fin 9), E (Mono.Twist.Frame.Pole.Ordinary.firstNine S j) = Mono.Twist.Frame.Pole.Ordinary.firstNine S j)
  (zx :
    ∀ (j : Fin 9),
      Z (Mono.Twist.Frame.Pole.Ordinary.firstNine S j) =
        -(algebraMap ℂ N) Complex.I *
          Mono.Twist.Frame.Pole.Ordinary.Direction.phaseX (Mono.Twist.Frame.Pole.Ordinary.firstNine S) j)
  (ef : ∀ (i : Mono.Twist.Frame.Axis) (z : N), E ((f i) z) - (f i) (E z) = (f i) z)
  (rv :
    ∀ (y : N),
      R ((f Mono.Twist.Frame.Axis.v) y) - (f Mono.Twist.Frame.Axis.v) (R y) =
        2 * (f Mono.Twist.Frame.Axis.v) y + (algebraMap ℂ N) Complex.I * (f Mono.Twist.Frame.Axis.u) y)
  (rn :
    ∀ (y : N),
      R ((f Mono.Twist.Frame.Axis.n) y) - (f Mono.Twist.Frame.Axis.n) (R y) = 2 * (f Mono.Twist.Frame.Axis.n) y) :
  (RingHom.ker ψ).height ≤ 3
```

### `Mono.Join.motion_pair`

`Mechanics/MCJoin/Paired.lean:32` · theorem · group 8, line 8051

```lean
Mono.Join.motion_pair {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) (h : f.tests) {p : Mono.Cartesian.V}
  (hp : p ∈ U) (ht : (Mono.Join.familyState f (0, 0, p)).t ≠ 0) (hk : f.shearK p ≠ 0)
  (rank : Module.finrank ℝ ↥(LinearMap.range (Mono.Join.motionMap (Mono.Join.familyState f (0, 0, p)) ht)) ≤ 3) :
  ∃ ε,
    0 < ε ∧
      Metric.ball p ε ⊆ U ∧
        ∃ a, (LinearIndependent ℝ fun i => (a i).velocity p) ∧ ∀ (i : Fin 2), (a i).Carries f (Metric.ball p ε)
```

### `Mono.Join.pair_exclusion`

`Mechanics/MCJoin/PairExclusion.lean:10` · theorem · group 43, line 49659

```lean
Mono.Join.pair_exclusion {U : Set Mono.Cartesian.V} (f : Mono.Cartesian.Frame U) {p : Mono.Cartesian.V} (h : f.tests)
  {W : Set Mono.Cartesian.V} (op : IsOpen W) (sub : W ⊆ U) (hp : p ∈ W) (ht : f.twist p ≠ 0) (hk : f.shearK p ≠ 0)
  (a : Fin 2 → Mono.Join.InfinitesimalSimilarity) (hi : LinearIndependent ℝ fun i => (a i).velocity p)
  (ha : ∀ (i : Fin 2), (a i).Carries f W) : False
```
