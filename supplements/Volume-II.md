# Volume II · Twist and the final classification

[Reader’s guide](README.md) · [Paper](../release/Monoclinic.pdf) · [All 50 comparisons](../paper-lean-map.tsv) · [Lean types](../lean/THEOREMS.md)

Each reference uses the printed folio. Source paths are relative to the unpacked Lean ZIP. The map includes the separate TeX key and line. These are selected mathematical correspondences. The external input for general necessity is described in §12.

## Measuring a twisting patch

### Shear vanishing on a patch

[Appendix E   ·   p. 166](../release/Monoclinic.pdf#page=170) · `app:E` · [TeX source](../paper/appendices/E.tex#L2)

| Manuscript | Lean |
|---|---|
| Appendix E separates a shear-free twisting patch from an isolated zero of shear. | The auxiliary gauge retains the normal. A nonzero phase rate gives the radial contradiction. At zero rate the reduced analytic system gives an impossible derivative at a positive minimum. |

**Use in the argument**  
Some nearby shearing ball suffices. It can have a different center.

`Mono.Join.no_screw`  
`Mechanics/MCJoin/NoTwist.lean:15`

### Recovering the 23 entries

[§F.2   ·   p. 175](../release/Monoclinic.pdf#page=179) · `s:F10` · [TeX source](../paper/appendices/F.tex#L36)

| Manuscript | Lean |
|---|---|
| Appendix F reconstructs the derivatives of the measured record from the frame laws. | Lean projects the directional readings to q and r. Commutation on q supplies B − tw = 0 with t = −τ and w the normal derivative of q₈. |

**Use in the argument**  
The reconstruction works on tested frames at nonzero twist. It does not assert integrability of arbitrary jets.

`Mono.Join.tests_reconstruction`  
`Mechanics/MCJoin/Reconstruction.lean:42`

### Two extra motions

[§F.3   ·   p. 176](../release/Monoclinic.pdf#page=180) · `s:rotation` · [TeX source](../paper/appendices/F.tex#L58)

| Manuscript | Lean |
|---|---|
| Length scaling and a common plane rotation augment the three spatial walks. | Lean uses reciprocal scale with degrees 1, 2, 3 and pivot −aτ. It verifies the bracket laws on the resulting smooth family. |

**Use in the argument**  
A variable rotation or an ambient bracket identity would be stronger. The measured family suffices.

`Mono.Join.measured_brackets`  
`Twist/MCTwist/FamilyBracket.lean:57`

### Extending the last velocity

[§H.10   ·   p. 205](../release/Monoclinic.pdf#page=209) · `s:J10` · [TeX source](../paper/appendices/H.tex#L530)

| Manuscript | Lean |
|---|---|
| The projective obstruction in Appendix H controls poles on a component of large dimension. | On each chosen component of dimension at least four, a minimal bad valuation leads to rank loss or incompatible crossing orders. A power of K₊ times w becomes integral. |

**Use in the argument**  
Graph finiteness applies after inverting K₊. Keep this component throughout the contact argument.

`Mono.Join.PressureSpin.Sorrel.ordinary_fields`  
`Mechanics/MCJoin/SorrelClear.lean:82`

## Selecting the incoming lift

### A stationary character

[§H.11   ·   p. 207](../release/Monoclinic.pdf#page=211) · `s:G6` · [TeX source](../paper/appendices/H.tex#L622)

| Manuscript | Lean |
|---|---|
| A nonvertex point on the normalized shear slice supplies relative velocities. | Lean keeps a stable prime on K₊ = 2i with a nonzero residual field. A fraction-field span calculation and the pressure identities produce a character on the entire normalization. |

**Use in the argument**  
Equality of displayed readings need not identify two lifts.

`Mono.Join.Line.stationary_fibre`  
`Mechanics/MCJoin/StationaryFibre.lean:39`

### The ordinary orbit

[§H.13.1   ·   p. 210](../release/Monoclinic.pdf#page=214) · `s:H4` · [TeX source](../paper/appendices/H.tex#L758)

| Manuscript | Lean |
|---|---|
| The paper tabulates finite calculations after imposing the stationary conditions. | Lean commutes the 17 rows before restriction. It uses sixth-power containment at 1009 with i = 469. The last hyperplane cut is outside the differential closure. |

**Use in the argument**  
One prime suffices for the height bound. The numerical tables have separate checks.

`Mono.Join.Line.ordinary_height`  
`Mechanics/MCJoin/OrdinaryHeight.lean:18`

### The six boundary rows

[§H.14.1   ·   p. 212](../release/Monoclinic.pdf#page=216) · `s:H9` · [TeX source](../paper/appendices/H.tex#L833)

| Manuscript | Lean |
|---|---|
| The signed rows distinguish isolated marks, a relative contact and an incoming character. | Lean retains y = −i q₈ and unscaled w on the same fields. It excludes every lift of D₀ and D₋₂, and excludes C₀(0) with the specified velocities. |

**Use in the argument**  
An incoming character remains. The two A₀ cases require separate arguments.

`Mono.Join.PressureSpin.Sorrel.System.return_data`  
`Mechanics/MCJoin/WindlassReturn.lean:31`

### Counting all the branches

[§I.27   ·   p. 259](../release/Monoclinic.pdf#page=263) · `s:M18` · [TeX source](../paper/appendices/I.tex#L1719)

| Manuscript | Lean |
|---|---|
| Appendix I sums local contributions to force a positive mark. | Lean groups pairs of a character and a minimal prime in its completion by the global curve. A negative reciprocal sum contradicts the trace value on exactly those places. |

**Use in the argument**  
The implication uses all branches and the zero-case exclusion. It need not reprove every generic branch description.

`Mono.Join.Ferry.Windlass.positive_character`  
`Mechanics/MCJoin/WindlassGlobal.lean:43`

## Where the component matters

### Which zero is being excluded?

[Appendix K   ·   p. 324](../release/Monoclinic.pdf#page=328) · `app:K` · [TeX source](../paper/appendices/K.tex#L2)

| Manuscript | Lean |
|---|---|
| Appendix K rules out the fixed-axis lift A₀(0) by the last coefficient comparison. | Windlass.exclude_zero uses the ten measured rows, live twist, unit shear and the conductor. The opposite velocity test prevents slot 17 from vanishing. Follow RecordedAxis.zero_cut. |

**Use in the argument**  
Here slot 8 is one. The earlier D₀ exclusion has slot 8 zero and cannot replace this step.

`Mono.Join.Ferry.Windlass.exclude_zero`  
`Mechanics/MCJoin/WindlassZero.lean:32`

### The two endpoints

[§I.32.3   ·   p. 271](../release/Monoclinic.pdf#page=275) · `s:N18` · [TeX source](../paper/appendices/I.tex#L2134)

| Manuscript | Lean |
|---|---|
| The incidence argument supplies a positive A₀(−2) lift and rules out full relative C₀(0) contact. | Lean works on one normalization with the same ideal and fields at rank at least four. Initial and final characters may differ even when their readings agree. |

**Use in the argument**  
A full contact concerns velocities on the normalization. Coincidence in the chart is insufficient.

`Mono.Join.PressureSpin.Sorrel.System.endpoint`  
`Mechanics/MCJoin/WindlassPhysical.lean:27`

### Two different slices

[Appendix J   ·   p. 274](../release/Monoclinic.pdf#page=278) · `app:J` · [TeX source](../paper/appendices/J.tex#L2)

| Manuscript | Lean |
|---|---|
| Appendix J compares the incoming component at the positive lift and at B. The slice equations at the two ends are different. | Lean follows the selected prime. The positive slice fixes slots 0 and 8. The comparison fixes 0 and 2. An isolated return rules out rank four. Pressure and the B comparison dispose of higher rank. |

**Use in the argument**  
The contradiction uses the full-contact exclusion on that observed system. Isolated-mark exclusions alone do not supply it.

`Mono.Join.AtMinus.Ravel.observed_hit`  
`Mechanics/MCJoin/RavelObserved.lean:40`

### What Theorem 32.1 assumes

[Theorem 32.1   ·   p. 108](../release/Monoclinic.pdf#page=112) · `dimension` · [TeX source](../paper/sections/07_algebra.tex#L92)

| Manuscript | Lean |
|---|---|
| The theorem bounds the complex dimension of every component of the actual augmented record for a tested frame with nonzero twist and shear. | Lean follows each component’s own vanishing ideal and fraction field to its finite normalization. The endpoint and contracting conclusions contradict transcendence degree at least four there. |

**Use in the argument**  
The revised wording states the three force tests explicitly. Dropping them would give a false assertion.

`Mono.Join.PressureSpin.Ravel.component`  
`Mechanics/MCJoin/RavelPhysical.lean:40`

## Back to real motions

### Five columns, rank at most three

[Equation 31.1   ·   p. 105](../release/Monoclinic.pdf#page=109) · `matrix` · [TeX source](../paper/sections/07_algebra.tex#L46)

| Manuscript | Lean |
|---|---|
| The component bound forces dependence among the three walks and the two group motions. | For any four real outputs Lean multiplies component relations. Full output rank would give an open image. The derivative and the five measured columns have equal ranges. |

**Use in the argument**  
This controls the derivative at every admissible parameter, including points of rank change.

`Mono.Join.PressureSpin.Ravel.five_column_rank`  
`Mechanics/MCJoin/MeasuredRank.lean:28`

### Two local carrying motions

[Theorem 31.1   ·   p. 106](../release/Monoclinic.pdf#page=110) · `motion` · [TeX source](../paper/sections/07_algebra.tex#L52)

| Manuscript | Lean |
|---|---|
| The paper transports kernel data to similarities carrying the frame. | Lean propagates an affine candidate for each initial relation by uniqueness on segments of one ball. Spatial projection is injective on the kernel. The phase is the negative of dilation. |

**Use in the argument**  
There is no need to make a smooth choice of kernels on a constant-rank neighborhood.

`Mono.Join.motion_pair`  
`Mechanics/MCJoin/Paired.lean:32`

### Why two motions are impossible

[Proposition 30.1   ·   p. 102](../release/Monoclinic.pdf#page=106) · `pair` · [TeX source](../paper/sections/06_geometry.tex#L380)

| Manuscript | Lean |
|---|---|
| The similarity cases reduce a pair with independent spatial values to a spherical sector and a meridian obstruction. | Only the reduced ordinary differential system is continued in Lean. Twice winding and incompatible endpoint equations contradict the carrying identities. |

**Use in the argument**  
Neither a global angular period nor analyticity of the original smooth physical frame is assumed.

`Mono.Join.pair_exclusion`  
`Mechanics/MCJoin/PairExclusion.lean:10`

### Closing the contradiction

[Appendix G   ·   p. 179](../release/Monoclinic.pdf#page=183) · `app:G` · [TeX source](../paper/appendices/G.tex#L2)

| Manuscript | Lean |
|---|---|
| A twisting point produces a shearing ball on which the upper rank bound conflicts with the motion argument. | Lean organizes the last step by contraposition. Failure of four independent readings would produce the forbidden pair. The component bound precludes those four readings. |

**Use in the argument**  
Twist therefore vanishes on the original open frame. Volume I then gives straight normals.

`Mono.Join.PressureSpin.Ravel.twist`  
`Mechanics/MCJoin/RavelClassification.lean:26`

## Restoring the marked body

### The Euclidean theorem

[Theorem 28.1   ·   p. 82](../release/Monoclinic.pdf#page=86) · `rigid` · [TeX source](../paper/sections/05_frame.tex#L291)

| Manuscript | Lean |
|---|---|
| For the tested orthonormal frame, the planes fit into surfaces, the normal trajectories are straight and each point has a local drawing. | Lean separates regular levels, integral curves and signed drawings. frame_theorem collects them. The converse already follows from the drawings alone. |

**Use in the argument**  
The three frame tests are now characterized. The material opening is still a separate variable.

`Mono.Join.Classification.frame_theorem`  
`Mechanics/MCJoin/FrameConclusion.lean:10`

### One ball and all subballs

[Theorem 14.1   ·   p. 50](../release/Monoclinic.pdf#page=54) · `atlas` · [TeX source](../paper/sections/02b_classification.tex#L260)

| Manuscript | Lean |
|---|---|
| The classification returns to the original placement and both labelled material fields on a neighborhood. | Lean uses one centered current ball and all its subballs, including off-center ones. Each ball admits its own law domains. Taking the whole ball recovers the fixed-ball statement. |

**Use in the argument**  
General necessity uses §12. The row gives sufficiency on the common ball without that input.

`Mono.Join.Classification.subballs_atlas`  
`Mechanics/MCJoin/FixedNeighborhood.lean:29`
