# Volume I · Equilibrium and geometry

[Reader’s guide](README.md) · [Paper](../release/Monoclinic.pdf) · [All 50 comparisons](../paper-lean-map.tsv) · [Lean types](../lean/THEOREMS.md)

Each reference uses the printed folio. Source paths are relative to the unpacked Lean ZIP. The map includes the separate TeX key and line. These are selected mathematical correspondences. The external input for general necessity is described in §12.

## The law and the ball

### One placement, 44 experiments

[Theorem 11.2   ·   p. 31](../release/Monoclinic.pdf#page=35) · `fortyfour` · [TeX source](../paper/sections/02a_fortyfour.tex#L12)

| Manuscript | Lean |
|---|---|
| The paper fixes the ball and the two labels before varying the energy. Each experiment can have its own pressure. | On the principal and nonprincipal sets Lean first proves closedness. Persistence of a nonzero residual deals with their boundary. Integration along radii gives actual pressures. |

**Use in the argument**  
This equivalence needs no classification of placements. No minimality claim follows.

`Mono.Join.fortyfour`  
`Mechanics/MCJoin/FortyFour.lean:12`

### Why the older 164 tests suffice

[Proposition 11.1   ·   p. 29](../release/Monoclinic.pdf#page=33) · `finite` · [TeX source](../paper/sections/02_foundations.tex#L350)

| Manuscript | Lean |
|---|---|
| Taylor expansion explains why monomials through degree three capture the derivatives of a general law. | Lean reverses the order of the argument. The 8 + 36 + 120 ordered monomials with repetition span the 44 chosen laws. The 44-law result then recovers every law. |

**Use in the argument**  
The same conclusion has a different proof. The Taylor calculation stands on its own.

`Mono.Join.finite`  
`Mechanics/MCJoin/Finite.lean:11`

### What moves when a cubic is centered?

[Equation 11.1   ·   p. 31](../release/Monoclinic.pdf#page=35) · `shortcubic` · [TeX source](../paper/sections/02a_fortyfour.tex#L36)

| Manuscript | Lean |
|---|---|
| A shifted cubic isolates a relation between one stress and one spatial gradient. | Lean holds the center fixed during differentiation. The matching square and seven linear channels cancel lower terms. The opening channel has zero direct stress. |

**Use in the argument**  
The 18 listed directions suffice here. Arbitrary coefficients enter later in §16.

`Mono.Join.shortcubic`  
`Mechanics/MCJoin/Experiment.lean:11`

### A planar pencil

[Lemma 11.3   ·   p. 32](../release/Monoclinic.pdf#page=36) · `semicircle` · [TeX source](../paper/sections/02a_fortyfour.tex#L41)

| Manuscript | Lean |
|---|---|
| A circle argument limits the ways a nonzero planar stress can be compatible with the measurements. | Four parameter values suffice in Lean. The negative determinant gives invertibility. Separate cases cover vanishing test vectors and dependent images. |

**Use in the argument**  
This version even works without symmetry. It feeds the gradient test.

`Mono.Mechanics.semicircle`  
`Mechanics/MCMechanics/Semicircle.lean:97`

## From readings to a plane

### Five scalar gradients

[Lemma 11.4   ·   p. 32](../release/Monoclinic.pdf#page=36) · `fivegrad` · [TeX source](../paper/sections/02a_fortyfour.tex#L56)

| Manuscript | Lean |
|---|---|
| The carried marks test the gradients of I₁, I₄, I₆, I₈ and I₉. | Lean uses slots 0, 2, 4, 6 and 7. Finite differences recover the opening slot. Each gradient kills both marks and vanishes when n × Bn is nonzero. |

**Use in the argument**  
This is pointwise. Local constancy still needs a connected patch.

`Mono.Join.five_readings`  
`Mechanics/MCJoin/Five.lean:10`

### The nonprincipal patch

[Lemma 11.5   ·   p. 33](../release/Monoclinic.pdf#page=37) · `tip` · [TeX source](../paper/sections/02a_fortyfour.tex#L87)

| Manuscript | Lean |
|---|---|
| The circle construction fixes the readings even though the mixed column can turn in space. | Lean first shrinks to a connected open patch. Two circle arguments determine all eight readings, the signed opening and the two Gram components. |

**Use in the argument**  
The components are fixed in the moving basis. A fixed spatial direction would be stronger.

`Mono.Join.nonprincipal_patch`  
`Mechanics/MCJoin/Nonprincipal.lean:13`

### An active reading

[Lemma 11.6   ·   p. 34](../release/Monoclinic.pdf#page=38) · `normalforces` · [TeX source](../paper/sections/02a_fortyfour.tex#L123)

| Manuscript | Lean |
|---|---|
| At a regular point the principal plane constrains the relevant force directions. | The square elimination keeps the fourth sample and the opening rate even though direct opening stress vanishes. Forces 1, 4, 6 and 8 kill both marks. |

**Use in the argument**  
An active gradient must persist. The critical case belongs to the 44-law proof.

`Mono.Mechanics.Principal.normalforces`  
`Mechanics/MCMechanics/NormalForces.lean:106`

### The unrestricted pencil

[Equation 16.1   ·   p. 51](../release/Monoclinic.pdf#page=55) · `pencil` · [TeX source](../paper/sections/03_tests.tex#L8)

| Manuscript | Lean |
|---|---|
| Section 16 now allows every constant linear combination of the readings. | Lean differentiates the frozen cubic with all eight coefficients. The independent pressure multiple of the identity contributes parallel to the gradient after contraction. |

**Use in the argument**  
The coefficients are spatial constants. This is the input to the span calculation.

`Mono.Mechanics.Span.universal_pencil`  
`Mechanics/MCMechanics/ReadingPencil.lean:38`

## The common plane

### How many stresses?

[Lemma 16.1   ·   p. 51](../release/Monoclinic.pdf#page=55) · `span` · [TeX source](../paper/sections/03_tests.tex#L15)

| Manuscript | Lean |
|---|---|
| The dimension of the span distinguishes principal and nonprincipal material planes. | Lean identifies the range of the eight physical channels together with the pressure direction. The pointwise dimensions are four and six respectively. |

**Use in the argument**  
The identity belongs in the count. The next step uses the full range.

`Mono.Mechanics.Span.stress_span`  
`Mechanics/MCMechanics/StressSpan.lean:54`

### Directions of variation

[Lemma 16.2   ·   p. 52](../release/Monoclinic.pdf#page=56) · `variation` · [TeX source](../paper/sections/03_tests.tex#L33)

| Manuscript | Lean |
|---|---|
| The plane test forces vanishing or normality of each reading gradient. | Lean uses two invariant planes of an individual symmetric stress and the previous span. On the principal set each gradient is a multiple of the Gram normal. |

**Use in the argument**  
This extends the five-reading argument to every slot.

`Mono.Mechanics.Span.variation`  
`Mechanics/MCMechanics/Variation.lean:69`

### From local equations to pressure

[Proposition 16.3   ·   p. 53](../release/Monoclinic.pdf#page=57) · `common` · [TeX source](../paper/sections/03_tests.tex#L78)

| Manuscript | Lean |
|---|---|
| The criterion combines three Gram curls, normal gradients and a force condition wherever any reading varies to first order. | Lean separates closedness on open subpatches from exactness on balls. It proves the criterion in both directions on a principal ball. |

**Use in the argument**  
No assertion about periods around holes is required.

`Mono.Join.common_iff`  
`Mechanics/MCJoin/CommonBall.lean:11`

### Planes or cylinders

[Proposition 16.4   ·   p. 54](../release/Monoclinic.pdf#page=58) · `regularlayer` · [TeX source](../paper/sections/03_tests.tex#L98)

| Manuscript | Lean |
|---|---|
| A varying reading gives a family of layers with a distinguished normal. | Lean uses a connected patch with one active reading. Tangential derivatives of the Gram axes are purely normal. Twist and normal acceleration vanish. |

**Use in the argument**  
The normal is constant or radial about one fixed line locally. Critical radii require an extension.

`Mono.Join.regular_layers`  
`Mechanics/MCJoin/RegularFrame.lean:13`

## Testing a prescribed placement

### A single transverse center

[Lemma 22.1   ·   p. 67](../release/Monoclinic.pdf#page=71) · `fixedaxis` · [TeX source](../paper/sections/04_families.tex#L324)

| Manuscript | Lean |
|---|---|
| The fixed-axis argument reduces the layout to constant marks or circles around an axis. | Two closed forces determine one center and sign on the connected open set. The circular alternative stays at strictly positive radius. |

**Use in the argument**  
The choice of center cannot drift from one small patch to the next.

`Mono.Mechanics.Fixed.fixedaxis`  
`Mechanics/MCMechanics/FixedAxis.lean:41`

### Finiteness of tilt rates

[Lemma 21.1   ·   p. 62](../release/Monoclinic.pdf#page=66) · `tiltfinite` · [TeX source](../paper/sections/04_families.tex#L196)

| Manuscript | Lean |
|---|---|
| Lemma 21.1 uses an elimination and tabulates resultant degrees at nonzero coupling and positive radius. | Lean takes a smaller transverse section, tests a determinant at (0, 1, 1, 1/2), and uses a rational circle parametrization and a quartic with leading coefficient 1/(1 + h²). |

**Use in the argument**  
This proves the required local finiteness independently of the printed degree table.

`Mono.Mechanics.Tilt.tiltfinite`  
`Mechanics/MCMechanics/TiltFiniteBox.lean:24`

### Simple and repeated stretches

[Lemma 22.1   ·   p. 67](../release/Monoclinic.pdf#page=71) · `fixedaxis` · [TeX source](../paper/sections/04_families.tex#L324)

| Manuscript | Lean |
|---|---|
| The affine classification distinguishes a uniform pair from the layouts allowed by the eigenspaces. | Lean splits the spectrum of the supplied map. A uniform pair needs no principal plane. The repeated case allows a translated simple axis and keeps both labels. |

**Use in the argument**  
The cited fixed-axis lemma is one ingredient. The affine equivalence assumes nonrigid strain.

`Mono.Join.material_affine_iff`  
`Mechanics/MCJoin/MaterialAffine.lean:14`

### Why exact zero matters

[Equation 21.1   ·   p. 59](../release/Monoclinic.pdf#page=63) · `radius` · [TeX source](../paper/sections/04_families.tex#L112)

| Manuscript | Lean |
|---|---|
| Family 5 admits horizontal polar markings. The extra cylindrical layout requires zero logarithmic shear in the nonaffine case. | Lean separates the affine and rigid overlaps first. In the genuinely nonaffine case a radius identity extends by continuity and rules out both axes. |

**Use in the argument**  
In the atlas compare nonzero shear with exact zero at the same angular scale.

`Mono.Join.LogAxis.log_tangents_iff`  
`Mechanics/MCJoin/LogMeasured.lean:40`

## Which implications need §12?

### Across a critical radius

[Proposition 16.4   ·   p. 54](../release/Monoclinic.pdf#page=58) · `regularlayer` · [TeX source](../paper/sections/03_tests.tex#L98)

| Manuscript | Lean |
|---|---|
| Read the classification table together with the argument extending regular layers to all admissible radii. | The shared entry regular_layers only controls the regular patch. FamilyMaterial extends it. SheetEquivalence treats Families 1–3 and ListedSphere forces rigidity for Family 4. |

**Use in the argument**  
This row needs several declarations. The regular-layer lemma alone cannot classify the families.

`Mono.Join.regular_layers`  
`Mechanics/MCJoin/RegularFrame.lean:13`

### The nonrigid germ

[Theorem 13.1   ·   p. 37](../release/Monoclinic.pdf#page=41) · `nonrigid` · [TeX source](../paper/sections/02b_classification.tex#L59)

| Manuscript | Lean |
|---|---|
| The paper recovers an affine cut or a reduced sector with the original pair of labels. | Lean separates recovery of the placement, checking an already prescribed family, and the converse. The last two proceed directly from the map and the geometric row. |

**Use in the argument**  
Only recovery for an arbitrary unknown placement calls the external implication.

`Mono.Join.Classification.nonrigid`  
`Mechanics/MCJoin/RavelClassification.lean:407`

### The external premise

[§12   ·   p. 35](../release/Monoclinic.pdf#page=39) · `sec:maps` · [TeX source](../paper/sections/02b_classification.tex#L7)

| Manuscript | Lean |
|---|---|
| Section 12 imports the smooth local isotropic classification before testing the two material directions. | SmoothIsotropic quantifies over oriented isochoric charts and smooth laws of the two traces with local differentiable pressures. The regular parameter image may be dense and omit the base. |

**Use in the argument**  
This is an explicit proposition. A proof of it and the upstream Morrey input are outside Stage 056.

`Mono.Join.Classification.SmoothIsotropic`  
`Mechanics/MCJoin/RavelClassification.lean:350`

### Variable opening

[Lemma 24.1   ·   p. 74](../release/Monoclinic.pdf#page=78) · `rigid-gram-reduction` · [TeX source](../paper/sections/05_frame.tex#L76)

| Manuscript | Lean |
|---|---|
| Unit strain on the ball leaves only the angle-dependent readings free. Obliquity allows cancellation by twice the signed opening. | Lean proves both directions of the Gram criterion. Force normality is required only where the opening gradient is nonzero. |

**Use in the argument**  
Knowing unit strain just at one point would not license this reduction.

`Mono.Join.rigid_gram_iff`  
`Mechanics/MCJoin/CommonBall.lean:66`

## At fixed opening

### Three dyadic tests

[Equation 24.2   ·   p. 73](../release/Monoclinic.pdf#page=77) · `raw` · [TeX source](../paper/sections/05_frame.tex#L49)

| Manuscript | Lean |
|---|---|
| For a rigid placement and constant opening, test the squares of the two marks and of their sum. | Lean removes the motion and transfers exactness. Polarization recovers the symmetric mixed term with both orders present. |

**Use in the argument**  
To let the opening vary one must return to the calibrated criterion.

`Mono.Join.fixed_opening_curls`  
`Mechanics/MCJoin/FrameCriterion.lean:10`

### The planar phase

[Lemma A.1   ·   p. 135](../release/Monoclinic.pdf#page=139) · `poly` · [TeX source](../paper/appendices/A.tex#L16)

| Manuscript | Lean |
|---|---|
| A unit polyanalytic field on a disk admits a quotient representation. | Lean reflects a polynomial of degree at most N to obtain a unit constant times its conjugate divided by the polynomial. The denominator stays nonzero on the chosen patch. |

**Use in the argument**  
The local argument needs no global gluing of roots.

`Mono.Early.Plane.polyanalytic_unit`  
`Leaves/MCEarly/Polyanalytic.lean:116`

### Lifting the phase to two marks

[§A.3   ·   p. 138](../release/Monoclinic.pdf#page=142) · `planemark` · [TeX source](../paper/appendices/A.tex#L127)

| Manuscript | Lean |
|---|---|
| For a fixed plane normal the layout either varies with height or uses one pole in the plane. | Lean handles both normal signs. The horizontal slope is independent of height. LiteralAngles then lifts the phase to the two actual arrows. |

**Use in the argument**  
The pole lies outside the polar patch. A formula for a phase alone would lose the labels.

`Mono.Early.Plane.cartesian_mark`  
`Leaves/MCEarly/PlaneFrame.lean:123`

### No concentric spheres

[§A.1   ·   p. 135](../release/Monoclinic.pdf#page=139) · `sphere` · [TeX source](../paper/appendices/A.tex#L11)

| Manuscript | Lean |
|---|---|
| The two trace-free force tests obstruct tangency to a family of round spheres. | Lean pulls back a polynomial relation containing the factor 1 + zw. Evaluating at w = −1/z would give infinitely many roots. |

**Use in the argument**  
This uses an open spatial patch away from the center. Both orientations are covered.

`Mono.Early.Sphere.tangent_impossible`  
`Leaves/MCEarly/SphereFrame.lean:192`

## The zero-twist alternatives

### Parallel surfaces

[§A.2   ·   p. 137](../release/Monoclinic.pdf#page=141) · `offsets` · [TeX source](../paper/appendices/A.tex#L91)

| Manuscript | Lean |
|---|---|
| The offset argument restricts the curvatures and excludes round spheres. | Lean proves tangential constancy of the trace of the normal derivative and of the trace of its square. Gauss and the sphere exclusion leave a plane or a fixed cylinder. |

**Use in the argument**  
The endpoint recovers local layouts. It does not assert each intermediate length formula.

`Mono.Join.straight_layout`  
`Mechanics/MCJoin/StraightLayout.lean:81`

### Turning planes

[Theorem B.1   ·   p. 141](../release/Monoclinic.pdf#page=145) · `meridianTest` · [TeX source](../paper/appendices/B.tex#L94)

| Manuscript | Lean |
|---|---|
| A turning family of flat planes leads to an azimuthal normal and a meridian calculation. | Lean differentiates in ambient space before restricting to a meridian. This retains the term W/r for either sign of the normal. |

**Use in the argument**  
No azimuthal symmetry is imposed. The argument stays off the axis.

`Mono.Early.Meridian.azimuthal_impossible`  
`Leaves/MCEarly/Azimuthal.lean:86`

### The umbilic patch

[Appendix B   ·   p. 139](../release/Monoclinic.pdf#page=143) · `app:B` · [TeX source](../paper/appendices/B.tex#L2)

| Manuscript | Lean |
|---|---|
| When twist and shear both vanish, exclude first spherical curvature and then turning planes. | Lean applies the common-center obstruction in the curved case and the meridian obstruction in the flat case. The normal is locally fixed. |

**Use in the argument**  
Geodesic normals emerge from the argument. They are not an initial assumption.

`Mono.Join.umbilic_fixed`  
`Mechanics/MCJoin/StraightLayout.lean:14`

### The pure-normal alternative

[Appendix C   ·   p. 143](../release/Monoclinic.pdf#page=147) · `app:C` · [TeX source](../paper/appendices/C.tex#L2)

| Manuscript | Lean |
|---|---|
| Appendix C treats zero twist and J = 0 with nonzero shear on an open stratum. | Lean shrinks before differentiating a vanishing component. A local phase change preserves the normal and tests. Two real square obstructions force zero acceleration. |

**Use in the argument**  
This removes an open stratum. Passing to boundary particles is still necessary.

`Mono.Leaves.Pure.straight`  
`Leaves/MCLeaves/PureStraight.lean:64`

## Can the pressure grid drift?

### Producing a pressure chart

[§D.1   ·   p. 146](../release/Monoclinic.pdf#page=150) · `s:B10` · [TeX source](../paper/appendices/D.tex#L8)

| Manuscript | Lean |
|---|---|
| Appendix D introduces a flat metric and the pressure grid in the nondegenerate case. | GridWitness and PressureChart construct the inverse from the measured frame. The named grid_excluded theorem is a downstream consequence of straightness and the drawings. |

**Use in the argument**  
Use the chart construction for the forward proof. Using the endpoint here would be circular.

`Mono.Join.grid_excluded`  
`Mechanics/MCJoin/GridExcluded.lean:15`

### A translating grid

[§D.13   ·   p. 156](../release/Monoclinic.pdf#page=160) · `case:parallel` · [TeX source](../paper/appendices/D.tex#L489)

| Manuscript | Lean |
|---|---|
| The parallel model allows the location and angle to vary from surface to surface. | Lean retains smooth transverse coefficients in aP = ik(t)h + d(t). It eliminates rotation and oblique drift before contradicting the remaining nonzero real shift. |

**Use in the argument**  
The measured frame and positivity conditions are essential.

`Mono.Leaves.Grid.Chart.parallel_excluded`  
`Leaves/MCLeaves/ParallelExcluded.lean:85`

### A rotating radial grid

[§D.15.3   ·   p. 162](../release/Monoclinic.pdf#page=166) · `case:radial` · [TeX source](../paper/appendices/D.tex#L749)

| Manuscript | Lean |
|---|---|
| The paper tests the radial alternative with the determinants in (D.12) and (D.13). | Lean separates weights before fixing transverse derivatives. radial_d_zero and rotating_patch handle translation, a local root, both signs and a varying angular rate. |

**Use in the argument**  
The formal elimination bypasses those two determinants. The map points to their common consumer.

`Mono.Join.straight`  
`Mechanics/MCJoin/StraightLeaves.lean:14`

### Back to every particle

[Proposition 29.1   ·   p. 86](../release/Monoclinic.pdf#page=90) · `zero` · [TeX source](../paper/sections/06_geometry.tex#L10)

| Manuscript | Lean |
|---|---|
| A nonstraight normal would lead locally to one of the excluded models. | Lean uses persistence of nonzero acceleration, then successive restrictions to reach simultaneous nonzero K and J. The pressure alternatives contradict that patch. |

**Use in the argument**  
Zero twist must hold on the open set. This step also covers the stratum boundaries.

`Mono.Join.straight`  
`Mechanics/MCJoin/StraightLeaves.lean:14`
