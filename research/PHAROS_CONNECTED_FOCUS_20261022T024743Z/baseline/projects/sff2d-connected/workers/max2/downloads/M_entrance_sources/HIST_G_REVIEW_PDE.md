# Independent PDE and complex-analysis first report

Role: new nonauthor PDE/complex-analysis reviewer. RH_MODE=AUDIT_RH. Evidence class: AUDIT_FINDING_ONLY. Terminal verdict: **CHECKPOINT**.

This report audits S1–S7 at the exact scope in the frozen `ROOT_SCOPED_PACKAGE.md`. I found no substantive mathematical error in those scoped statements or their load-bearing proofs. This is an independent, explicitly scoped audit finding, not a whole-problem verification, formal verification, author acceptance, or promotion of the original uniqueness conjecture. No whole-problem verifier or formalization was run.

The one first open arrow for the original problem remains:

> The complete source condition of the preselected unit-amplitude plane wave excludes a second actual zero wall, including every complete filled comparison cell and the strictly nested annulus.

## 1. Frozen evidence, independence, and reading record

The reviewed manifest SHA256 is `57a232bce0522c6910bd846c6271537bf2cf5fb16200439c013b685927bd2ee7`. All 21 listed packet files matched both their SHA256 and byte length before mathematical review; the raw check is in `HASH_VERIFICATION.json`. The original problem hash is `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`.

I read the original problem in full before reasoning, together with the original `PLANAR_STARTING_IDENTITIES.md`. I used only this reviewer's frozen packet and append-only native memory. I did not read main memory, other reviewers' work, live author files, operational history, or material outside the workspace. No mathematical finding was shared with another reviewer before freezing this report. Historical acceptance labels were not premises.

Paths below are relative to `packet/`. `M` abbreviates `results/cb2d/CB2D-R001-20261016/math/`; `R` abbreviates `data/cb2d/CB2D-R001-20261016.refs/`. These are actual complete line ranges in this packet, not inherited reading claims.

| File | Exact range read | Use |
|---|---:|---|
| `data/cb2d/CB2D-R001-20261016.md` | 1–60, full | Authoritative original target |
| `R/PLANAR_STARTING_IDENTITIES.md` | 1–86, full | Signs, normalization, domains, prohibited promotions |
| `M/ROOT_SCOPED_PACKAGE.md` | 1–70, full | Exact candidate scope, not proof |
| `M/B/BOUNDARY_JET_PROOF_001.md` | 1–151, full | S1, S2, S3 |
| `M/C/BOUNDARY_ORDER_AND_TRANSFER.md` | 1–91, full | Independent S1 frequency route |
| `R/sources/T030/dependencies/C033_COMPLETE.md` | 1–150, full | Reconstruct frequency proof and old local mechanism |
| `R/sources/T030/PROOF.md` | 1–125, full | Reconstruct exact local transfer; unrelated 3D conclusions not imported |
| `M/ROOT_TWO_PHASE_CONTACT_001.md` | 1–54, full | S2 |
| `M/C/EXPOSED_GEOMETRY_DRAFT.md` | 1–97, full | S3 local and exposed geometry |
| `M/C/ACTIVE_FILLED_CELLS.md` | 1–120, full | S3 full geometry and weak spaces |
| `M/C/STREAM_VORTEX_PROPOSITION.md` | 1–133, full | S4 |
| `M/B/RADIAL_MONODROMY_BOUNDARY_001.md` | 1–87, full | S5 |
| `M/B/MONODROMY_SOURCE_PAIRING_001.md` | 1–71, full | S6 |
| `M/FAILED_RADIAL_CLOSURE_BRIDGE_001.md` | 1–41, full | Distinguish physical closure from radial deck closure |
| `M/A/PROOF_DRAFT_001.md` | 1–379, full | S7, A0–A3 |
| `M/A/ANGULAR_COMMUTATOR.md` | 1–62, full | S7, A4 |

The packet's HHT text, TASK, duplicated PROBLEM, quantifier/literature summary, and transfer ledger were hash checked but not read or imported as proof dependencies. In particular, I do not claim to have independently audited all external bibliographic or historical-provenance assertions. The B boundary argument is self-contained apart from the foundational tools it explicitly lists; the HHT citation is not load-bearing. The C033 argument was read rather than accepted by its historical label. No external theorem was added by this reviewer and no external search result was used to repair a candidate.

## 2. Fixed assumptions and foundational boundary

Throughout, k>0 and d in S1 are fixed before the obstacles, p(x)=exp(ik d dot x) has exactly unit coefficient, each original material is a nonempty bounded smooth one-sided Jordan interior with connected own exterior, and only the scattered part is outgoing. Every original wall has zero total-field trace. Equality of the complete complex far fields supplies equality of total fields only in E, the common unbounded fluid component. No hidden common fluid equality is assumed.

The source convention is L Phi=-delta, Phi=(i/4)H0^(1), q=partial_nu U with nu into the fluid, W=p-Sq, and F(theta)=-integral exp(-ik theta dot y)q(y)ds. These signs remain consistent through the source-pairing argument. Zero extension W is mathematical H1_loc data and is not treated as a physical homogeneous solution inside material.

The audit permits the explicitly delimited foundational facts used in the drafts: local smooth elliptic boundary regularity, harmonic/interior analytic continuation, smooth extension for jets, Laplace Dirichlet solvability and Hopf's lemma on a smooth patch, harmonic conjugates on a simply connected patch, Fourier completeness and Plancherel, the Jordan separation theorem and elementary finite embedded graph topology, the trace characterization of H1_0 on a bounded Lipschitz domain, compact H1_0-to-L2 embedding, and the usual integer Bessel definitions, Wronskian, real radial asymptotics, and outgoing mode characterization. I independently recomputed the load-bearing signs and identities rather than inferring them from an acceptance label. This report is not a foundational reproof of every one of these standard facts.

## 3. S1 — finite boundary order and finite normal zeros

Conclusion: **no substantive error found at the stated scope**. No analytic-wall hypothesis is hidden in either route.

Dependency reconstruction: actual boundary regularity and nontrivial real phase -> local conformal flattening -> odd reflection with a bounded potential -> the proved planar Carleman estimate -> finite one-sided order -> planar harmonic leading jet -> one-dimensional normal monomial -> isolated normal zeros and tangential exclusion. Independently, the shifted-center harmonic frequency argument -> finite boundary order for the three-dimensional harmonic lift -> the same planar jet conclusion.

### Carleman route

In B lines 17–33, a positive harmonic defining function with nonzero inward derivative and its harmonic conjugate produce a genuine conformal half-chart. The inverse is smooth up to the boundary, with nonzero derivative, but is not claimed holomorphic through a nonanalytic wall. Odd reflection has matching normal derivatives and no interface delta. Its reflected potential is bounded; the distributional equation and local H2 regularity suffice for the estimate.

For B lines 37–52, the polar substitution gives exactly the multiplier

`|(i xi+tau)^2-m^2|^2=(tau^2-m^2)^2+2(tau^2+m^2)xi^2+xi^4`.

At positive half-integer tau, its square root is at least tau/2. The weights in the two Euclidean L2 norms are consistent with r dr dtheta. For lines 56–69, fixed-tau flatness removes the inner-cutoff terms; the potential costs at most M R^2 times the left weighted norm. Taking tau sufficiently large absorbs it, and comparison of R/4 with R/2 yields a factor 2^(-tau), with constants independent of tau. Thus infinite boundary flatness would give a nonempty actual fluid open zero set.

### C033 frequency route

I recomputed the signs in C lines 31–49 and C033 lines 43–67. With fluid outward normal nu, the Rellich vector has graph flux `-((x-y) dot nu)|grad v|^2`; rearrangement gives the **positive** B term in `s I'=(n+2)I+8J+B`. The shifted center y=A r^2 e_n makes this boundary contribution nonnegative on every needed ball. The pointwise positive-part weight comparisons have the correct direction. They yield a dyadic ratio recurrence with factors 1+O(r_j); their convergent product gives a finite power lower bound. The lift exp(kt)h is harmonic in dimension three for the present planar Helmholtz problem, and infinite flatness of h would imply infinite flatness of the lift. The 3D physical scattering formulas in the historical proof are not transferred into this argument.

### Normal traces

B lines 79–117 identify the first jet as `c Im(x+iy)^m`. On the graph y=f(s), division by its true-side vertical coordinate gives `q_u(s)=cm s^(m-1)+o(|s|^(m-1))`, with the correct factor `sqrt(1+f'(s)^2)` in the exact normal formula. A zero is isolated; compactness then makes the closed zero set finite. This is a one-dimensional monomial argument, not analyticity of q or of the wall. The same leading quotient is nonzero in a sufficiently narrow true-fluid tangential cone. Every actual fixed real phase is nontrivial by the unit incident wave and outgoing decay, so the complex q-zero set is a subset of a finite real-phase zero set.

First unsupported line in S1: none found. Limitations: no uniform order bound over obstacles, no assertion that q never vanishes, no analytic continuation across the wall, and no exclusion of all double walls.

Minimal repair: none mathematically required. For editorial accuracy, the C source table calls its C033 file “159 lines”; this frozen copy actually has 150 lines. Its hash and content match the manifest, so that count discrepancy is not a missing mathematical dependency.

## 4. S2 — two-phase gcd contact restriction

Conclusion: **no substantive error found at the stated scope**.

Dependency reconstruction: S1 for every nonzero real projection -> finite leading normal coefficient a s^r -> phase alignment by conjugate(a) -> finite strictly larger order t for the imaginary projection -> leading harmonic degrees m=r+1 and n=t+1 -> simultaneous angular zeros -> Bezout gcd constraint.

The first aligned normal coefficient is |a|^2, whereas the other phase's r-th coefficient vanishes. The second real projection remains nontrivial because the original incident wave cannot have globally constant phase; S1 therefore makes t finite. For a regular transverse zero arc entering actual fluid, its nonzero limiting tangent forces both sin(m theta)=0 and sin(n theta)=0. Bezout gives theta=ell pi/g, with 1<=ell<=g-1. This uses only two real projections of the one actual complex field.

The use for a second wall at an E-accessible intersection is legitimate only after the common local fluid sector has been assigned to E. The draft states this condition explicitly (lines 36–40), and S3 supplies it. The standalone local statement does not identify hidden intersections. The J2/J4 test is a valid local model for g=2 and is correctly excluded from the physical counterexample class.

First unsupported line in S2: none found. Limitations: no argument forces g=1 somewhere relevant, and g>=2 is allowed. Strict nesting remains untouched.

Minimal wording repair: in line 17, specify “nonzero real rescaling” when claiming that a constant multiple only changes the selected phase's scale. Arbitrary complex multiplication rotates the aligned pair and need not preserve its separate orders. This ambiguity does not affect the proof, where a is the actual fixed leading coefficient and no arbitrary complex replacement is used. Also understand the regular arc at its endpoint as having the nonzero limiting tangent used in line 34.

## 5. S3 — full filled geometry and weak-space bridge

Conclusion: **no substantive error found at the stated scope**. The proof does not silently require analytic walls or finite hidden intersection sets.

Dependency reconstruction: original same-data equality on E and S1 -> exclusion of accessible tangent departure on accumulating open gap sets -> clopen propagation of a same-side exposed common patch -> only transverse accessible intersections for a distinct pair -> compact discrete X -> finite exposed degree-two graph -> disjoint-material gluing contradiction -> one filled Jordan envelope -> exact Q_j geometry -> Lipschitz trace bridge and two independent real eigenfunctions.

In `EXPOSED_GEOMETRY_DRAFT` lines 37–45, the divided difference is smooth through the arbitrary jet extension. It vanishes on an open set accumulating at the contact, so all its derivatives vanish at the contact. Its leading term is the leading harmonic jet's normal derivative; zero Dirichlet and zero normal polynomial force that harmonic polynomial to vanish. This excludes arbitrarily thin or infinitely many accumulating tangent gaps without imposing an analytic graph.

Both normal orientations in lines 57–63 are handled. In the same-side case the entire local region above the two graphs is connected and meets E. In the opposite-side case only the strip components meeting E are used; the proof never promotes hidden strips to E. The clopen common-patch argument uses the connected original Jordan boundary and does not need equality in hidden common fluid.

Compact X is finite because transverse intersections are locally isolated. After deleting X, exposed membership is relatively open and closed on each remaining original-wall arc. At each exposed crossing there is exactly one connected common fluid sector, so the outer boundary graph has degree two and no crossing. Its bounded interiors cannot be nested as separate boundary components of the same unbounded E. If the original closed materials were disjoint, their common fluid would be connected and the two fields would glue to an entire homogeneous Helmholtz field with an outgoing difference from p, yielding the impossible wall condition p=0. Hence the filled union is connected and the exposed graph has one Jordan component.

In `ACTIVE_FILLED_CELLS` lines 29–65, X empty gives strict nesting; a contact would be an excluded accessible tangency. For X nonempty, every material has a nonempty exposed arc. The exact Q_j boundary consists only of its own unexposed wall arcs and the other wall's exposed envelope arcs. Hidden crossings with the other wall do not add boundaries of Q_j. At an exposed vertex, its cell angle is pi-alpha in (0,pi), with rational alpha/pi. Consequently the boundary is a finite embedded degree-two graph with genuine positive corner angles. The complement `(R2\Omega) union closure(D_j)` is connected because the two connected sets meet along exposed arcs. The supplied Jordan-curve filling argument then makes every component simply connected, with one Jordan boundary, and finite graph size gives finitely many components.

The weak-space bridge in lines 77–87 is sound. U_j and its gradient are bounded on the bounded actual-fluid closure by its own smooth-wall regularity and interior regularity. All relevant boundary values are zero from either the original wall or a limit from E. The already established Lipschitz domain has zero Sobolev trace, hence U_j belongs to H1_0. The weak Helmholtz identity extends from compactly supported tests by density. A real linear relation between the two phases on one nonempty cell would continue through connected G_j and contradict the incident oscillation at infinity. The same argument applies to the nested annulus. No interior kernel is discarded.

The filled-envelope source interface in lines 91–105 is also consistent: the actual conormal is the inherited q_j on each exposed arc, gradients vanish at X, and integration by parts gives a surface distribution with no corner point source. The resulting envelope is only a Lipschitz auxiliary obstacle, not a replacement for either smooth original obstacle.

First unsupported line in S3: none found. Limitations: the proof says nothing about finiteness of all hidden intersections, does not identify U1 and U2 in hidden fluid, and does not exclude the eigenfunctions that it finds. Minimal repair: none needed in the mature statement. Old BO-missing prose is explicitly superseded at the head of the retained draft; it must not be cited as the current dependency status.

## 6. S4 — stream extrema, local vortices, and physical cells

Conclusion: **no substantive error found at the stated scope**.

Dependency reconstruction: interior Helmholtz analyticity and local real-phase independence -> analytic stream function -> no extremum where U is nonzero -> unequal leading orders produce a sign-changing stream jet -> equal independent harmonic orders at every extremum -> isolated nonzero-index zero. S3 and the actual zero traces then give a common boundary stream constant and an interior extremum on every nonnested complete cell.

At U nonzero, `div(|U|^(-2) grad Psi)=0` follows from j=|U|^2 grad(phi) and the stated counterclockwise rotation. A nonconstant lowest Taylor term of Psi is harmonic and changes sign; a locally constant Psi would imply constant phase and violate the hypothesis. Thus an extremum must occur at U=0.

If leading phase orders are different after a determinant-one shear, the first stream term is

`r^(m+n) H(theta)`, with `H=-(P Q'-Q P')/(m+n)`.

It is nonzero: otherwise the leading divergence-free current, including `(n-m)P Q` in its radial component, would vanish. Orthogonality of different angular frequencies makes its mean zero, so it changes sign. This excludes extrema in that case, including collinear equal-degree leading jets after the indicated shear.

For equal independent order m, `P Q'-Q P'=m delta`. With the stipulated stream convention, `j_theta=-partial_r Psi`, so

`Psi-Psi(a)=-(delta/2)r^(2m)+O(r^(2m+1))`.

The invertible coefficient matrix gives a positive minimum modulus of the leading complex angular term. Therefore the common zero is isolated, and the positive-circle winding is m sign(delta). The signs agree with the square example: delta=-4a^2, index -1, and Psi has a negative strict minimum. The displayed currents and Laplacian in that example also check by differentiation.

Physical applicability is properly supplied in lines 83–99. Extending the actual current by zero across its own zero wall preserves distributional divergence zero and gives a global C1 stream function. Equality in E fixes the two additive constants. On the connected filled-envelope boundary, both streams are constant; each original material's exposed arc identifies its own material constant with that value. Thus every nonnested Q_j cell has a single boundary value. Its stream cannot be constant because that would impose a local phase relation on the actual field, and the extreme-value theorem supplies an interior extremum. A nested annulus is expressly conditional on equality of its two boundary constants.

First unsupported line in S4: none found. Limitations: no exclusion of vortices, no zero-free conclusion, no phase-period deletion, no general Laplace maximum principle for Psi, and no unconditional nested-annulus vortex statement. Minimal repair: none.

## 7. S5 — integer-Hankel obstruction in independent variables

Conclusion: **no substantive error found at the stated scope**.

Dependency reconstruction: actual outgoing Fourier radial ODE -> each outgoing coefficient a_n H_|n|^(1) -> complete integer-Hankel monodromy -> angular Laurent coefficient of an assumed jointly holomorphic product extension -> one-variable radial continuation contradiction -> all scattered coefficients vanish -> own-exterior continuation and impossible unit-plane-wave wall trace.

The identity in lines 33–43 follows from the displayed noninteger definition of Y_nu and the integer-order limit: one counterclockwise radial turn gives `Delta Y_n=4i J_n` and `Delta H_n^(1)=-4 J_n`. This is analytic continuation, not evaluation of a principal branch at an unchanged numerical argument. For negative Fourier indices the use of order |n| is harmless.

Taking the angular Laurent coefficient of H on the fixed compact unit circle produces a single-valued holomorphic function of r on the full exterior annulus. The incident coefficient is entire in r. The identity theorem identifies their difference with the actual outgoing Hankel germ. After a full turn its change must be both zero and -4 a_n J_|n|. As an identity of germs, and not merely a value at one possible Bessel zero, this forces every a_n to vanish. Fourier completeness retains all modes. Connected own-exterior continuation and the full wall condition then contradict |p|=1.

The polar pullback `Z=c1+i c2+r zeta`, `W=c1-i c2+r/zeta` uses two independent complex variables. It does not make the Helmholtz field a holomorphic function of physical z alone. The reflected phase has the opposite jump and does not supply the missing single-valued extension. A compact radial cut leaves a full large annulus, so the stated corollary is legitimate.

First unsupported line in S5: none found. Limitations: logarithmic covers and cuts reaching infinity are not excluded; the absence of the particular product-domain extension does not refute inverse uniqueness or every complexification method. Minimal repair: none.

## 8. S6 — actual-source monodromy and nonzero pairing

Conclusion: **no substantive error found at the stated scope**. The winding direction, both minus signs, and strict nonzero conclusion are consistent.

Dependency reconstruction: original actual-source formula -> uniform large-radius square-root continuation of source distances -> S5's Hankel jump -> circular plane-wave average -> the entire Herglotz test H_F -> complex-conjugate source pairing -> F nonzero by Rellich, connected own-exterior continuation, and the original unit incident wave.

For bounded physical y and zeta in a fixed compact annulus, the power-series branch

`rho_y(r)=r sqrt(1-2 omega dot (y-c)/r+|y-c|^2/r^2)`

is uniformly valid for sufficiently large |r|. Its square-root factor stays near 1 and has winding zero. Thus rho_y winds **once counterclockwise**, and the squared distance winds twice. Multiplication by k>0 does not change that orientation. The positive-real starting branch is the physical distance.

Since `Delta Phi=(i/4)(-4 J0)=-i J0` and U=p-Sq, the total-field change is `M=+i integral J0 q`. The full far-field formula gives `H_F=-integral J0 q`, so `M=-i H_F`. Here Delta denotes the continuation jump in this paragraph, not the Laplacian. The J0 expression is interpreted by its even entire power series in the squared complex distance. This supplies an entire Cartesian defect, independent of radial center; it does not continue U physically through the material.

On the real original wall, conjugation gives exactly the exponential `exp(-ik theta dot y)` required by the actual F formula. Fubini gives

`integral_Gamma q conjugate(H_F) ds=-(1/(2pi)) integral_S1 |F|^2 dtheta`.

F cannot vanish identically: Rellich would make s vanish far away, own-exterior continuation makes s vanish up to the original wall, and U=0 there would force the never-zero unit p to vanish. Thus the pairing is strictly negative, and `integral q conjugate(M)=-i ||F||^2/(2pi)` is nonzero as stated. Consequently the entire defect cannot vanish on the entire original wall.

First unsupported line in the actual S6 claim: none found. The conditional consumer at lines 65–67 correctly identifies an additional, unproved premise. It must not be read as already establishing radial deck invariance of an original zero wall. The separate failed-bridge file correctly disproves the purported inference from mere Jordan closure: on a physical loop the Z and W source-relative windings cancel, while the specified complex radial loop has equal rather than opposite windings.

Minimal repair: none mathematically required. Preserve the distinction between the entire defect's evaluation at the wall and the presently unproved continuation of a zero germ back to that wall.

## 9. S7 — conformal and weakened-source method boundaries

Conclusion: **no substantive error found at the stated scope**. The examples are not original-problem counterexamples.

Dependency reconstruction: A0's conformal chain rule and transformed full physical source; A1's explicit univalent exterior map, cyclic-character variational eigenfunction, and scaling; A2's integer Bessel ODE/Wronskian, translated entire cylindrical wave, and complete source coefficients; A3's exact radial energy identity; A4's angular commutator and harmonic continuation of log|f'|^2.

A0 preserves the same physical circle, generally not a parameter circle. The phase-conjugated equation has the complex coefficient exp(2ikh), so it supplies no unmentioned positivity.

A1's bound `|w^(-N)-z^(-N)|<=N|w-z|` on the closed exterior proves injectivity when N epsilon<1, and the derivative is nonzero. The cyclic character space is nonempty and closed. Compactness gives a minimizer, and character orthogonality upgrades its Euler equation to all tests. The physical scale L=sqrt(lambda)/k preserves the preselected k. The nonreal character guarantees independent real phases. Zero Dirichlet and a constant-phase normal trace on an open arc would give a nontrivial real component with zero Cauchy data, contradicting local zero-extension continuation. Its claimed failure to extend to the actual incident wave is justified by its rotational covariance and the nondecaying plane-wave difference along a suitable ray. This construction therefore checks insufficiency of the local conditions, without substituting its shell normal for actual q_D.

A2's radial combination has derivative -2/(pi a) at its inner zero. The resulting two-wall field is a constant multiple of a real radial profile times exp(i m vartheta), and its scattering part is explicitly outgoing. The translated incident coefficients are indeed `a_n=J_(n-m)(k sigma) exp(-i(n-m) beta)`; the phase factors cancel in the Jacobi–Anger integral as printed. For 0<k sigma<1, the alternating series proves every such coefficient is nonzero. The physical-circle source factor is correctly `-2i/(pi R H_n^(1)(kR))`. The coefficient magnitudes decay factorially instead of being identically one as for a unit plane wave. Thus all-channel nonvanishing does not substitute for the original full source.

A3 keeps the nonnegative `n^2/r-k^2 r` term for |n|>=kb; the derivative term and zero endpoint traces force that radial mode to vanish. ODE continuation and the nonzero actual plane-wave source then exclude only the stated concentric-circle case.

A4 has the correct forced sign: `(-Delta-k^2 n)D v=k^2 n_theta v`. Both v and Dv have zero trace because the boundaries are parameter circles. Green's identity gives the kernel orthogonality, with no positivity. If this one nonzero field's angular derivative stays in the kernel, n_theta v=0 and interior analyticity/continuity force n_theta=0. Radial harmonic log n is A log|w|+B; continuation through the full exterior and the normalization at infinity make A=0, then constant modulus of f' makes f affine. The implication is limited to this circular parameter annulus and full normalized exterior map.

First unsupported line in S7: none found. Limitations: none of A1/A2 realizes the original unit-plane-wave same-data pair; the complete source correlations remain essential, and a general conformal angular coupling cannot be deleted. Minimal repair: none.

## 10. Findings classification and reproducibility

No false scoped S1–S7 claim was found. No missing load-bearing proof was found within the foundational boundary stated above. Two minor editorial points are identified in S1/S2; neither invalidates the proof actually used. No unsupported full-target promotion occurs in the mature synopsis: it explicitly leaves the original arrow open. The retained historical BO-missing annotations are superseded explicitly, not silently treated as evidence.

The claim that physical Jordan closure alone implies radial deck closure is false, but it is recorded as a rejected inference, not asserted as S6. The absence of evidence for the remaining full-source exclusion is an open dependency, not evidence of a counterexample. The local and shell examples are correctly scoped pressure tests.

To reproduce: verify the packet against its manifest; read the exact ranges in section 1; recompute the Carleman multiplier and frequency boundary sign; follow only E-accessible collars in the exposed graph construction; establish the Q_j trace spaces before using the spectrum; use the stipulated stream rotation to check the vortex sign; take a full positive radial turn for every actual layer source; and pair the original F formula with the conjugate H_F trace. No finite-mode truncation, numerical residual, deleted kernel, added incidence, analytic-wall approximation, or replacement target is required by these calculations.

The report will be frozen by an actual-UTC record containing its SHA256 and the reviewed manifest SHA256. Subsequent corrections, if any, must be written separately. This report supplies no authorization to mark the original problem solved or to create `blueprint_verified.md`.

Terminal verdict: **CHECKPOINT**.
