# Mechanics and material recovery

**Finding.** I found evidence for both directions of the fixed-ball 44-law theorem and for the listed material rows with the original two labels. General recovery of an unknown nonrigid placement still requires the smooth local isotropic implication in §12. It is an explicit proposition passed to the necessity theorem. The geometric rows imply equilibrium without that premise. The rigid criterion and the classification for a prescribed regular family also stand independently of it.

I reviewed all 23 M entries, including the carried entries, against the manuscript, Lean types, definitions and selected proof bodies. `M.tsv` records the selected declarations. This is a source audit with separate algebra checks. I did not run Lean, reprove the entire chain or verify the outside isotropic result. File references below use `J/` for `Mechanics/MCJoin/`, `M/` for `Mechanics/MCMechanics/`, `B/` for `Leaves/MCBase/` and `Z/` for `Leaves/MCLeaves/`. Paper references follow the TeX sections.

## What is fixed during a test

`B/Cartesian.lean` and `M/Response.lean:17–63` use the Euclidean dot product, row divergence and curl of divergence. The mixed dyad is the sum of the two orders. Pressure enters as $T-pI$ and there is no body force. The placement and its inverse are smooth between the open reference region and a positive-radius current ball, with determinant one. The two smooth unit arrows have ordered indices and $0<q^2<1$ throughout. Independent sign changes of smooth representatives preserve the readings and stress (`J/Representatives.lean:8–38`). The local choice of arrows agrees with the paper.

The stress variation uses $(I+tE_{ij})F$ at the inverse particle, holding the reference arrows fixed. Current carried vectors $FN_i$, their normalized tangents and the transported plane normal play different roles. The slot order is $1,2,4,5,6,7,8,9$. In particular $I_8=qN_1\cdot C N_2$ and $I_9=q^2$. The last channel contributes zero direct stress. Its spatial variation can still weight every other channel (`M/Channels.lean:48–90`, `J/OpeningStress.lean:17–29`).

### Pressure and the order of quantifiers

- `Universal` in `M/Experiments.lean:15–21` fixes one specimen and ball first. For each open law domain containing **all** its readings and each smooth law there, some pressure balances the stress on that ball. `FortyFour` gives each row its own pressure.
- `LocalPressure` in `M/GermPressure.lean:12–16` requires the domain to contain the base reading. The neighborhood can depend on the law. `J/DrumLocal.lean:15–44` intersects only the finitely many test neighborhoods, chooses one centered current ball, then applies the 44-law equivalence. In reverse, continuity permits shrinking to keep the readings inside the given law domain.
- `J/FixedNeighborhood.lean:12–32` obtains every contained ball by restricting the tests and reapplying the theorem. This accommodates laws defined only on the smaller ball's readings. The converse takes the centered ball itself as a subball. The underlying placement and both labels survive the cuts.
- `B/PressureUpgrade.lean:9–34` treats differentiable pressures. `B/Radial.lean:13–35` and `B/Exact.lean:53–71` recover a smooth pressure from closed force by integration along the segment from the center. Closedness on an arbitrary open patch alone makes no promise about periods around holes.

## Finite measurements and the common plane

I expanded the forms in `02a_fortyfour.tex:5–28` independently in the eight coordinate slots. The seven linear coordinates omit $y_9$. The 18 directions are the four $H,K,H\pm K$ choices, six $Z_0$ choices, the three choices for each of $Z_1,Z_2$, and $L,L+H$. Each gives a square and cube, followed by the square of $Z_3$ alone. All 44 ordered pairs of degree and integer vector match `M/Core.lean:24–68`, with 7 linear, 19 quadratic and 18 cubic laws, all distinct. `M/Real.lean:29–37` divides by the degree factorial. $Z_2-2Z_1+Z_0=y_9$ checks the easily missed opening column.

The center of the cubic is a spatial constant in the differentiation (`M/Experiments.lean:119–141`, `M/ShortCubic.lean:66–88`). Four samples suffice for the planar pencil in `M/Semicircle.lean:37–113`. `M/FiveReadings.lean:86–129` locates the gradients of $I_1,I_4,I_6,I_8,I_9$. On an open nonprincipal patch the two circle arguments in `M/Tip.lean:24–103` finish constancy and fix the Gram components of the mixed column. On a principal patch with an active rate the square equations retain $Z_3$ in the finite difference (`M/SquareElimination.lean:10–35`, `M/NormalForces.lean:106`). At a critical point the gradient terms vanish. A nonzero residual curl would persist on an open patch, which would have to be principal. `M/PrincipalClosed.lean:45–100` and `J/Nonprincipal.lean:42–68` thus cover boundary points too. `J/FortyFour.lean:12–41` returns to pressures.

The 164-monomial result follows by expanding these rows in weakly ordered monomials with repeats ($8+36+120$). This route through `J/Finite.lean:11` proves the equivalence independently of the printed Taylor proof. For §16 the arbitrary-coefficient pencil and pressure-augmented span are separate statements. `M/SpanRange.lean:12–46` connects actual channels to the abstract span. The dimensions are four on a principal plane and six otherwise. `M/Variation.lean:34–79` uses invariant planes to control each gradient. `J/CommonBall.lean:11` imposes force normality where some rate is nonzero. `J/RegularFrame.lean:13–30` gives the local plane or cylindrical geometry under this regularity condition.

## The exact external input

The paper invokes the smooth local case in `02b_classification.tex:7–37` and identifies the upstream use of Morrey regularity. `J/RavelClassification.lean:350–359` asks for the following forward implication.

1. Take a smooth chart with smooth inverse on open sets, positive orientation throughout and unit determinant near the material base.
2. For each smooth law on an open set containing the base pair $(\mathrm{tr}\thinspace B,\mathrm{tr}\thinspace \mathrm{adj}\thinspace B)$, require a current neighborhood with readings in that set and differentiable pressure satisfying $\mathrm{div}(2W_1 B-2W_2\mathrm{adj}\thinspace B)=\nabla p$.
3. Obtain a single family, fixed motions $g,h$, a connected open material neighborhood $N$ of the base and a connected open regular parameter set $T$. The reference development through $g$ is injective on $T$, lands in $N$ and has dense image there. The actual placement agrees with the current development through $h$ for every parameter. The image may omit the base.

See `M/EricksenStatement.lean:27–68,90–145`. This precise chart conclusion and the smooth-law quantifier need comparison with any proposed outside proof. The separate `incompressible` and `necessity` at lines 70–75 and 151 quantify over $C^3$ laws. A result demanding equilibrium for that larger class in its hypotheses would require a bridge from the smooth-law premise. The earlier six-test formulation is also distinct. No such substitutions are needed to read the final conditional theorem.

`M/SmoothRestriction.lean:15–70` projects the law domain, uses $\mathrm{adj}\thinspace B=B^{-1}$ at unit determinant and obtains stress equality on an open set before taking divergence. `M/ListedNormal.lean:16–45` derives matching determinant signs for the motions. `M/ListedCanonical.lean:44` transports the two fields together. `J/RegularTests.lean:15–69` extends the finite curls by continuity across the omitted set. For accepted nonaffine markings `J/ObservedGerm.lean:20–38` subsequently obtains a smaller full chart. This extra conclusion is downstream of the material argument.

## The actual pair on the actual map

`Atlas` in `J/RavelClassification.lean:361–376` has three geometric arms. A proper rigid germ requires `rigidRow`. An affine cut through the particle requires the actual volume-preserving $F$, $FF^\mathsf{T}\ne I$ and `affine_layout`. A sector requires fixed frames, equal signs, a reduced family and `material_marks`. None includes equilibrium. Some intermediate objects such as `Gantry.Chart` and `Drum.Realized` do include universality, so they would be unsuitable substitutes for this final criterion.

The material formulas in `J/ListedLayout.lean:16–57` are equalities to the given `m.N i`. P has two local smooth plane profiles. R has two local smooth profiles in positive reference radius. Q uses two constant polar angles. The given opening remains the dot product. I compared `02b_classification.tex:41–75,260–277` and `atlas_rows.tex:3–14` with the following branches.

| Map | Material outcome and check |
| --- | --- |
| F0, nonrigid | Uniform pairs can span any plane. P uses an eigenvector of $F^\mathsf{T}F$. For a double stretch Q and R may also use a line parallel to the simple axis. The center orthogonal to that axis chooses its foot and allows offsets. `J/MaterialAffine.lean:14–49` splits the spectra. `M/FixedPull.lean:13–35` takes the simple spatial axis back by $F^\mathsf{T}z/\sqrt{d+\mu}$. |
| F1 and F2 | P for bending, R for opening. `J/SheetEquivalence.lean:13–40` and `M/FamilyMaterial.lean:18–42` handle the sheet criterion and continuation at critical radii. |
| F3 | R off the zero triple. If $C_0=\delta=a=0$, positivity forces $A>0$ and the map becomes F5 with $A_r=\sqrt A,M=k,K=0,E=b$. Thus Q or R for $k^2\ne1$, and the affine test for $k^2=1$. See `M/ListedOverlap.lean:38–71` and `J/RegularTable.lean:79–109`. |
| F4 | `J/ListedSphere.lean:12–22` and `J/RegularTable.lean:56–65` force $C_0=0$, positive orthogonal determinant and a proper rigid motion on the neighborhood. No nonrigid row survives. |
| F5 | Q always in the nonaffine branch. R additionally requires $K=0$, hence $M^2\ne1$ there. $K\ne0$ with $M^2=1$ still allows Q. For $K=0,M=\pm1$ the map is affine, rigid when $A_r=1$. Both winding signs enter the test in `J/LogMeasured.lean:40–62`. |

For F5, `J/LogStrainLimit.lean:38–82` extends $r^2\lVert\nabla B\rVert^2=2A_r^4[(1-K^2-M^2)^2+4K^2]$ and $r^2=A_r^2 R^2$ by continuity. Both axes are excluded in the nonaffine case. Under $c\ne0$ in Lemma 21.1, `M/TiltFiniteBox.lean:24–42` supplies the third curl and obtains a section on a smaller box, possibly at a different point. `M/TiltResultant.lean:53–66` tests a determinant at $(g,h,t,v)=(0,1,1,1/2)$. Rational parametrization gives finitely many exceptional circle values. A quartic with leading coefficient $1/(1+h^2)$ controls the second rate (`M/TiltFibre.lean:10–59`). This proves the needed finiteness by a different route. I did not validate the printed resultant degree table.

### Scope of the implications

`J/Prescribed.lean:56–95` treats a supplied sector covering the source densely. For a prescribed sector in $N$ and no proper rigid motion on all of $N$, `J/RegularTable.lean:70,115` gives the table from the 44 regular-chart curls or from pressure germs at **every** particle of $N$. In that version the affine layout is checked on all contained subballs. A germ at one particle alone does not control a prescribed larger $N$.

For an unknown map, `J/SmoothBody.lean:124–157` and `J/RavelClassification.lean:403–422` recover a row locally with the explicit §12 input. In reverse, `J/MaterialAtlas.lean:34–47` splits the geometric alternatives. `J/SectorReturn.lean:16–70` gives universality on contained cuts via the sheet and logarithmic converses. `atlas_fixed_ball` at line 390 of `RavelClassification.lean` supplies a single centered ball. The separate whole-ball `BodyRows` at lines 440–498 uses one global rigid or affine map, or a nonvanishing placement Hessian throughout with a sector at each particle. The last arm allows local angular charts.

## Restoring the opening

At unit left strain throughout a ball, `M/RigidMap.lean:14–58` gives a proper rigid motion. At fixed signed opening the three tests on the squares of $N_1,N_2,N_1+N_2$ suffice (`J/FrameCriterion.lean:10`). With variable opening the first six readings are constant and the final two equal $q^2$. Obliquity permits cancellation of $2q$. The Gram curls must hold, the gradient of $q$ must be normal and the three forces must be normal where this gradient is nonzero (`J/CommonBall.lean:33–103`, `J/RegularFrame.lean:52`).

`J/FrameConclusion.lean:10` supplies the Euclidean result. Its converse uses the drawings alone. The older `PlateauAtlas` criterion includes an extra test. `Z/LiteralScalar.lean:42–160` makes the opening a plane or radius profile in P or R and constant in Q. `J/Inclinations.lean:16,46` and `J/RigidRow.lean:13–61` restore the second arrow $q u+\sqrt{1-q^2}\thinspace v$ and pull both arrows back through the proper motion. `J/RigidRowPressure.lean:29–73` gives the return direction.

## Independent checks and index cautions

I used exact symbolic differentiation at $F=I$ and at the upper triangular matrix with rows $(2,1,-1),(0,1,1/2),(0,0,1/2)$. For $N_1=(2,-2,1)/3$ and $N_2=(3,4,0)/5$, $q=-2/15$. All 144 scalar derivatives across the two tests agreed with the eight stress channels. All four sign choices preserved the readings and channels. Symbolic determinants for F1, F2, F3 and F5 gave $1,1,A(kb-\delta a),A_r^2ME$. The F3 strain trace and F5 squared commutator also agreed with the formulas used.

For the paper's $I_9 I_4$ examples, Cartesian divergence of $2q^2u\otimes u$ gave zero for $u=e_x,q=q(z)$, $2q^2 e_r/r$ for $u=e_r,q=q(z)$ and $-2q^2 e_r/r$ for $u=e_\theta,q=q(r)$. Only the middle case can have nonzero curl, $4qq'e_\theta/r$. These diagnostics check signs and coefficients in selected cases.

- `variableStrain` repeats `regularLayer`. The family evidence is in the table above. `logCylinder` cites a tangents theorem for the radius key. `strain_limit` supplies the formula directly.
- A static import traversal places eight selected M entry files outside `MCJoin.Stage056` and inside `Audit`. Their keys are `cubic`, `centredForms`, `fiveReadings`, `pencil`, `readingGradients`, `tiltFibre`, `logCylinder` and `rawTests`. The same qualification applies to the supplementary `Prescribed`, `RegularTable`, `OpeningCharts` and `ObservedGerm` files. This is a source dependency observation only.
- `M/TiltExceptions.lean:5` gives the omitted circle point in the paper's $(h,g)$ order, while the implementation uses $(g,h)$. For $(g,h)=(2x,1-x^2)/(1+x^2)$ at line 60 the omitted point is $(0,-1)$. In the implementation order $(-1,0)$ occurs at $x=-1$. Line 98 correctly inserts $(0,-1)$ in the proof. Specifying the order in the comment would remove the ambiguity.
