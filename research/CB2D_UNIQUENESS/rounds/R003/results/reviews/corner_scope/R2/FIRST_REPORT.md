# R003/R2_corner independent first report

RH_MODE=RETHLAS_ONLY. Fresh nonauthor reviewer R2, gpt-6-astra / ultra, no children. Parent RUN_ID `01a142a8-a0ec-7a13-bc4a-d08725f2f8cf`. T0 `2026-10-16T11:20:10Z`; HARD_END `2026-10-16T15:20:10Z`.

This report was frozen before reading R3's report or receiving R3 findings. The earlier R2 joined-scope report remains unchanged at SHA-256 `371ebd9bb3523c22fc29e1cc30499d7e4a5aaffe893d5f6621d6d25309e1d518`. No Goal, Git, whole-problem verifier, Horizon, external search, or auxiliary-incident calculation was used. All reads and writes stayed in the R003 workspace.

## 1. Result and first unsupported implication

The fixed differential defining function, its angular derivative genericity, and the mixed-source collar proof check under the exact stated hypotheses. The almost-everywhere negative corner orientation, exclusion of path-accessible incompatible contacts by countability, and retention of the same component and sheet on a connected Lipschitz epigraph also check using a **single C2 real extension**.

The exact stronger wording in M_CORNER_ORIENTATION_005, requiring a smooth full real graph and a smooth real h, is not completely justified by its displayed finite-order reflection argument. Section 1, line 35 moves from a C^r extension for each fixed finite r to one smooth graph. At a corner the graphs from different extensions need not agree outside the original product. Differentiating the original holomorphic equation only controls the actual-product side and cannot upgrade the arbitrarily chosen extension across both source boundaries.

This is a **missing regularity justification**, not a counterexample to the smooth-extension theorem or to the original scattering target. A standard local smooth-extension construction can supply it. I give a fully written candidate in `REVIEWER_SMOOTH_EXTENSION_001.md`, but that proof is **reviewer-authored and not independently approved**. It must not be counted as independent approval of itself.

The first unsupported implication for accepting the exact frozen corner wording is therefore:

> The actual C-infinity one-sided product jets admit one fixed full real C-infinity extension, so that one fixed smooth implicit graph and one fixed smooth h can be used across both source boundaries.

The supplied candidate supplement is one concrete way to pay that implication after separate review. Alternatively, the existing frozen proof supports C2 real graph/h and the stated connected Lipschitz actual epigraph without that additional lemma. This distinction is local; no failure was found in the orientation or strip-accessibility mechanism itself.

Scope is **AUDIT_FINDING_ONLY**. Original CB2D and complete N2/X2 remain **UNRESOLVED**. Whole-target verification, formalization, and independent approval of the reviewer supplement are **NOT_COVERED**. The global source-incompatibility problem remains open regardless of the local regularity repair; no positivity, nonzero action value, positive corner mass, or global circle map has been inferred.

## 2. Inputs and original quantifiers

The complete original problem was re-read first. Its SHA-256 remains `6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876`.

Both frozen candidate files match every manifest byte count and SHA-256:

| Frozen file | Bytes | SHA-256 |
| --- | ---: | --- |
| M_MIXED_COLLAR_004.md | 11021 | `9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a` |
| M_CORNER_ORIENTATION_005.md | 9902 | `7699d3bad7f328f7fb36ebfb3af077d0821a507de545a2b3ba0d43b20452580c` |

The necessary-condition hypotheses remain the original preselected k,d, incident p=exp(ik d.x) with coefficient exactly one, actual q=partial_nu U, both complete original phases, full smooth Jordan walls, and all resonances. Strict nesting is only the conditional case being investigated, not an added hypothesis of the original general target. The ordinary plane exterior is not declared simply connected. No hidden-fluid equality or generic perturbation preserving data is assumed.

In the new files, F denotes a differential defining function of the determinant, not the physical far-field function. This report keeps that distinction.

The local reading ledger distinguishes fresh full reads from actual earlier complete/ranged R2 reads whose hashes were rechecked. No other reviewer's acceptance label is used as proof. The earlier R2 report is a reading index, not mathematical authority.

## 3. Bearing dependencies reconstructed

### 3.1 Actual source and actual component

The R002 I source formula has the exact full unit plane and the complete regular and single-log source integrals. For the actual density,

    U=V-H ell/(4pi), U#=V#-H# ell/(4pi),
    exp ell=P=(z-a0)(w-conj(a0)),
    D=V H#-V# H.

V is holomorphic on Omega=G x G*, H is entire, and a positive deck changes the fields by -iH/2 and -iH#/2. The reflected phase is the conjugate physical field on the real slice; it is not a new outgoing experiment.

M004 selects the irreducible component C containing an actual outer-wall common-zero germ on which H is nonzero. Its determinant is not identically zero, by the actual four-frequency argument; the nonzero source pairing supplies the required starting arc. The analytic outer germ is legitimate because it lies inside the true inner exterior, including at critical zeros by the lowest planar harmonic Taylor polynomial and analytic implicit-function argument.

On the connected normalization S, the meromorphic quotient R=4pi V/H agrees with the physical logarithm initially. The identity exp R=P extends off the discrete H zeros and R'=P'/P removes every possible pole at those zeros. Both original phase equations hold on its canonical lift. Normalization is proper over compact subsets of Omega. Neither coordinate projection is assumed proper or of finite degree.

The new proofs use this actual S and its chosen component throughout. A differential equation F=0 alone is not silently substituted for the two actual zero phases; the last branch-identity step is separately checked below.

### 3.2 Arbitrarily high fixed one-sided derivatives

The N2b and M008 source regularity mechanism supplies every fixed finite derivative needed here. Locally there is a sum of two separate logarithmic integrals, not a product of singular logarithms. Differentiating produces a Cauchy term plus log and smooth terms. Subtracting the source value in the Cauchy term leaves an O(|s-s0|) numerator against a denominator bounded below by c sqrt((s-s0)^2+t^2), so the residual short-arc integral tends uniformly to zero. The constant term has the explicit one-sided index. Repeated kernel derivatives are transferred by integration by parts to smooth source amplitudes. Derivatives in the other characteristic variable act on smooth entire amplitudes and are uniform up to its boundary.

Thus all actual one-sided mixed jets have continuous traces, including tangential approaches and corners. Since q is the actual smooth-wall normal trace, the finite source derivatives used in the argument exist. This gives C-infinity one-sided data. It does not by itself identify a particular finite-order real extension with a C-infinity extension outside the actual product; that is the precise distinction in section 7 below.

### 3.3 The particular angular probability and null sets

The angular measure is the one built from the disk universal cover of the same S. The bounded nonzero coordinates rho/(z-a0), rho/(w-conj(a0)), and 1/(1+R-2log rho) have finite nonzero angular limits almost everywhere by the bounded Fatou and direct no-growth angular uniqueness arguments. Proper normalization, not coordinate properness, forces at least one finite base coordinate to its source wall. The finite R limit fixes the actual local integer sheet.

The no-growth uniqueness lemma states: a holomorphic function on Delta with nontangential limit zero on a positive-length boundary set is identically zero. Its direct cone/Poisson-barrier proof was actually read and reconstructed in the previous R2 audit, along with Krantz Proposition 5.3 and Remark 5.4, arXiv:1608.08685, local lines 476-620. No Hardy growth condition or radial-only uniqueness is substituted.

The same particular angular measure has source-face marginal nu_z<=omega_G^{z0}: for nonnegative continuous wall data b, its bounded exterior harmonic extension pulls back to a bounded harmonic disk function, and the mean-value identity followed by bounded convergence gives the domination. The logarithmic point-capacity barrier after inversion gives omega_G^{z0}({b})=0 for every source point b. Therefore every countable source set is null, independently of its arclength. No smooth density theorem for harmonic measure is needed.

Neither positive mixed mass nor positive corner mass is assumed. All almost-everywhere corner conclusions can be vacuous if corner mass is zero. The new geometric proof does not use finite normal-zero sets or a new boundary-jet result to replace nonatomicity.

### 3.4 Common action

For the last action statements only, B's primitive is available on the actual logarithm cover. The cover's fundamental group is the kernel of (m,n)->m+n, generated by a physical exterior loop. The closed alpha(U,U#) form has zero generator period by the complete actual inner zero wall and its C1 traces. Thus a global primitive Psi exists and is normalized to zero on the canonical lift of connected S. B's bounded-coefficient local path argument gives its unique trace at every finite finite-sheet product boundary point. No orientation or integration of the probability measure is required to retain this zero trace on a collar.

## 4. Fixed derivative and mixed collar

At a regular point of the actual physical outer-wall germ, away from other local determinant components, write w=s(z), with s'!=0. The latter follows on the physical analytic wall from s'=conj(tau)/tau. In transverse coordinate t=w-s(z), the nonzero holomorphic D has finite multiplicity m and, after choosing a point with nonzero leading coefficient,

    D=a(z,w)t^m, a!=0.

Taking partial_z at fixed w exactly m-1 times gives

    F=m! a(-s')^(m-1)t+O(t^2).

The coefficient and the factor m! are correct. Hence F vanishes on the germ, F_w is nonzero there, and F_z=-s'F_w is nonzero there. One fixed m and one globally defined F=partial_z^(m-1)D are chosen. The identity theorem on connected S gives F|S=0; F_z|S and F_w|S are not identically zero. No claim about reducedness or a nonzero first gradient of D everywhere is needed.

For Q holomorphic on Omega with continuous finite one-sided product traces, Q o nu o pi is a holomorphic disk function whose angular limit at a finite good arrival is Q_e(b,c). No growth assumption is required. The direct angular uniqueness lemma therefore makes Q_e=0 a null event whenever Q|S is not identically zero. Applying it to the two actual global derivatives F_z,F_w proves their simultaneous nonvanishing almost everywhere, including corners. Merely smooth boundary expressions would not suffice, but these Q are genuine holomorphic derivatives.

At a mixed z-source arrival, w remains in a disk compactly inside G*. Finite-order normal reflection in the z-wall coordinate gives a C^r extension, holomorphic in w. The real w-Jacobian at the arrival is multiplication by F_w, hence invertible. A C1 extension supplies one graph on a full real z-neighborhood. On the actual one-sided z-domain the equation is holomorphic, so implicit differentiation gives phi_conjugate(z)=0 and phi'=-F_z/F_w.

Here the claimed C-infinity **one-sided** regularity is justified: every C^r extension agrees with the same original F throughout the exterior z-domain and the fixed w disk. Uniqueness of the local root identifies all these graphs on that whole exterior side and on its boundary. Repeated implicit differentiation gives their actual one-sided jets of every finite order. No smooth extension of phi through the source wall is claimed in the mixed theorem. Shrinking gives a connected exterior collar and keeps phi inside G*.

An arriving radial tail gives actual C points on this graph. Near an interior such point F_w!=0, so the one-dimensional analytic C agrees locally with the regular graph F=0; an analytic subset of a complex one-dimensional graph cannot be a proper one-dimensional subset. Hence both actual phase equations hold on a nonempty open branch with the actual integer n. Their holomorphic compositions on the connected collar vanish identically. The preimage of the closed analytic C under the holomorphic graph is analytic and contains an open set, so the whole graph belongs to that same C. The regular normalization lift is unique. R-L0 is the same fixed integer throughout, including possible H zeros by the canonical lift.

The full N2b mixed integrals, arc terms, densities, and derivatives remain. Both phase traces and Psi=0 pass to the collar boundary by their actual one-sided regularity. No physical continuation through the material has occurred.

## 5. Corner transversality and incompatible-side accessibility

Use one fixed C2 real extension obtained by the displayed reflection construction in the two normal coordinates. At the corner, its jets are the actual jets. Thus F_conjugate(w)=F_conjugate(z)=0 there, the real w-Jacobian is multiplication by F_w, and the local implicit graph is C2 with

    Dphi(delta z)=-(F_z/F_w)delta z.

This finite regularity is sufficient for all arguments in this section and for the Lipschitz conclusion in section 6.

On the source parameter torus, K(t,u)=F_e(gamma(t),conj(gamma(u))) is smooth. Its real Jacobian columns are F_z tau(t) and F_w conj(tau(u)). Rank two makes that zero pair isolated by the inverse-function theorem. Isolated zeros in a second-countable space are countable: assign to each an element of a countable basis containing no other zero. Their z-projections are countable and hence have zero source-face mass. This does not assume finitely many intersections.

At the remaining good corners, the two nonzero columns are real dependent, so

    lambda=-F_z tau(t)/(F_w conj(tau(u)))

is nonzero real. For counterclockwise gamma, nu=-i tau and conj(nu)=i conj(tau). Therefore

    Dphi(nu)=-i lambda conj(tau)=-lambda conj(nu).

For signed distance delta_* positive in G*, the function

    a(s,t_normal)=delta_*(phi(gamma(s)+t_normal nu(s)))

satisfies a_t=-lambda at the corner. This sign and the conjugate orientation are correct.

If lambda>0, a_t<0 throughout a sufficiently small chart. Its zero set is t_normal=h(s), and the actual product domain in the graph is exactly 0<t_normal<h(s). The positive set of the continuous h is a countable union of disjoint open intervals. Each corresponding strip is connected, and distinct strips are separated by a source parameter where no positive t_normal is admissible.

A good angular arrival has a continuous radial tail converging to the corner in all base coordinates and in R. For one fixed chart, the entire sufficiently late tail stays in it. Its z-projection is connected and lies in the actual strip domain, so it lies in a single strip. A limiting contact with h(s0)=0 must be an endpoint of that strip's positive interval. Such endpoints are countable in the chart. A limit of many other strips need not be path-accessible and cannot be reached by a single late connected tail switching strips: switching would require leaving this chart or crossing its inadmissible set. Convergence prevents the first, and the actual exterior inequalities prevent the second.

Choose a countable subcover of the lambda>0 corner neighborhoods. The union of their path-accessible contact z-points is countable, independent of how many u values or sheets may project to a point. Nonatomicity of the z-source marginal makes all these arrivals null. This establishes lambda<0 almost everywhere among corner arrivals. No finiteness of tangencies, finite-order contact, or coordinate properness was used.

## 6. Compatible epigraph and actual branch retention

For lambda<0, a_t>0. The actual product inequalities are t_normal>0 and t_normal>h(s), hence

    t_normal>max(0,h(s)).

At the selected tangent corner, a_s=0 and therefore h'(s0)=0. With one C2 extension h is C2, so max(0,h) is locally Lipschitz. Shrink the s interval so |h| is below half the chart's upper height. Vertical paths to a common larger height and a horizontal path at that height show that the actual epigraph is connected. This proof permits infinitely many zeros, flat contacts and arbitrary closed zero sets of h.

Where both exterior inequalities hold, the extension equals the original holomorphic F. Implicit differentiation therefore makes phi holomorphic on the actual epigraph. The arriving branch gives a nonempty open piece of the actual C. On one fixed local logarithm chart, the finite arriving R determines n. Both actual fields U_n and U#_n composed with the graph are holomorphic and vanish on that open piece, so vanish everywhere on the connected epigraph. The same analytic-subset argument as in the mixed collar identifies this whole regular graph with the same C branch and its unique normalized lift. The canonical R remains L0+2pi i n and the common action remains Psi=0. There is no sheet selected to solve a new endpoint equation.

This verifies the central new geometric conclusion and its source semantics at C2/Lipschitz regularity. A smooth full real graph and smooth h follow if the additional extension lemma in section 7 is supplied.

One wording qualification is advisable in frozen section 4, line 79: the negative **tangent** correspondence is asserted at the selected good tangent contacts, or almost everywhere on arrivals. A bare equation h=0 does not imply h'=0; transverse contacts can remain as an exceptional countable set. They were removed in measure, not proved absent from every local chart. The proposition's main almost-everywhere statement already has the correct scope.

No local correspondence has been promoted to a map of the whole source circle. It need not cover the wall, join into a closed contact curve, or have a physical diagonal fixed point. Such conclusions require additional global evidence not present here.

## 7. Exact smoothness gap, countercheck and candidate repair

The relevant frozen lines are M_CORNER_ORIENTATION_005 lines 33-35: finite-order reflection gives a C^r extension for any fixed finite r, then a smooth graph is asserted, with the suggestion to start at r=2 and obtain higher one-sided derivatives. In contrast to the mixed case, an artificial graph outside the original product may depend on the extension. Its values there solve no original holomorphic equation, so actual one-sided derivatives cannot upgrade it across both walls.

Here is an exact local check of that proof mechanism. Take the entire holomorphic function F(z,w)=w-exp(z), with z=s+it and the original side t>=0, and examine its graph at (z,w)=(0,1). Both F_z and F_w are nonzero. For the displayed r=2 reflection, the Vandermonde coefficients are (6,-8,3):

    sum c_j=1, sum c_j(-j)=1, sum c_j(-j)^2=1,
    sum c_j(-j)^3=-23.

On t<0 the extension's unique implicit graph is

    w=exp(s)[6 exp(-it)-8 exp(-2it)+3 exp(-3it)].

It agrees with exp(s+it) through second derivatives at zero, but the third normal derivative differs because -23!=1. Thus this particular graph is C2 and not C3. A second reflection in the w normal leaves its affine w dependence unchanged. The actual graph on the true side remains holomorphic and has all one-sided jets. This example is an exact counterexample to automatic upgrading of the **chosen finite-order extension graph**, not to the existence of another smooth extension. It is a local proof-mechanism test, not an actual scattering configuration or an original-target counterexample.

The companion file `REVIEWER_SMOOTH_EXTENSION_001.md` supplies a candidate repair: for boundary normal jets f_n(y), use an infinite cutoff Taylor sum chi(lambda_n t)f_n(y)t^n/n! on the other side, with lambda_n chosen so all derivatives of order <=n/2 of the nth term are bounded by 2^(-n). Uniform convergence of every fixed finite derivative order gives a C-infinity extension matching every jet. Extend the two normal coordinates successively, then apply the C-infinity implicit-function theorem once. This produces one fixed smooth graph/h without making any extended value physical or holomorphic outside the original domain.

The complete proof and applicability are written in that file. It was newly supplied by this reviewer and has not passed independent review. Acceptance of the exact frozen C-infinity wording is therefore conditional on separately validating this supplement or an author replacement. The weaker C2 real-extension route already suffices for the almost-everywhere orientation, countable accessibility, connected Lipschitz domain and fixed-sheet source identities.

## 8. Proof status, omissions and reproducibility

No error was found in the fixed multiplicity reduction, the global derivative choice, the actual high finite source derivatives, the angular no-growth genericity argument, the two-column transversality criterion, the -lambda normal sign, the countable strip-endpoint argument with arbitrary infinite tangencies, the nonatomic marginal use, or the actual-component/fixed-sheet identity continuation.

The exact smooth-extension step is missing evidence in the frozen proof. The exp(z) calculation identifies a false shortcut if that step is read as automatic upgrading of a fixed finite-r extension. It does not show the claimed smooth extension is false. No candidate proof of original uniqueness is assembled or sent to a verifier.

Reproduce by checking the two frozen hashes and the original quantifiers; deriving the leading term of partial_z^(m-1)D at the actual germ; applying angular uniqueness only to the actual global holomorphic F derivatives; taking one finite C2 real extension and checking every graph/normal sign; proving countability by isolated torus zeros and positive-interval endpoints; using the actual nonatomic z-face marginal; and continuing both phase equations only on the connected actual-product epigraph. Inspect the smooth-extension supplement separately if retaining the exact C-infinity real graph/h conclusion.

The read ledger below contains actual fresh and reused ranges with verified hashes. The full public report, local countercheck and reviewer supplement are appended to native memory as R003/R2_corner. The report and supplement are frozen before dispatch; their hashes are stored in `FIRST_REPORT_FREEZE.json`. No earlier R2 report or canonical control state is changed.

## Appendix: exact reading evidence

| Workspace-relative file | Read ranges | Reading status | SHA-256 |
| --- | --- | --- | --- |
| data/cb2d/CB2D-R001-20261016.md | all | R003/R2_corner fresh reading | 6b867320266349f2107825a4e83cdd26d1d25988263598c7ec4fb47976f3f876 |
| results/cb2d/CB2D-R001-20261016/reviews/corner_scope/frozen/MANIFEST.json | all | R003/R2_corner fresh reading | 3eeae0a7f06da074fd75640b888c2b0b7a9bf05a69d1f1cbc97fcfbc0760f021 |
| results/cb2d/CB2D-R001-20261016/reviews/corner_scope/frozen/M_MIXED_COLLAR_004.md | all | R003/R2_corner fresh reading | 9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a |
| results/cb2d/CB2D-R001-20261016/reviews/corner_scope/frozen/M_CORNER_ORIENTATION_005.md | all | R003/R2_corner fresh reading | 7699d3bad7f328f7fb36ebfb3af077d0821a507de545a2b3ba0d43b20452580c |
| AGENTS.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 8c1464eb610729e451b0aefedfbba126b30d1c48ec0fd943f9ca9cdbd53b38d8 |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/A_BOUNDARY_MEASURE_001.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 8d1b0caa1b2babee5718bf20466f82c22933fb7d5280142c2a3452ddf2e00208 |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/M_ANGULAR_ARRIVALS_001.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 5af2132d1a9fe2d31d9995a744b34f2e4fa7e910b13ff5c48ea9d8063f3c3ffe |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/B_SOURCE_ACTION_002.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | a9c60f0c8f7c7d9d3a813863bb95f4f1e91e0ccab8895d363b6054497bb8a525 |
| results/cb2d/CB2D-R001-20261016/reviews/joined_scope/frozen/M_GENERIC_SOURCE_ARRIVALS_003.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | a532186f0cf18e7154f716290ae635503cc6f06f256ac1246f3b907e6738e9e8 |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_GLOBAL_LOG_LIFT_004.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 780edeb09f6c76a107cc8198fedcbe8857633cd24c04445bf3806caab5e0e1ea |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/lanes/N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3 |
| data/cb2d/CB2D-R001-20261016.refs/R002/results/math/M_DIAGONAL_CORNER_BARRIER_008.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 1bda437630ff3671790a918fe82fb9d48010cbab29efc9c1dc4c75798f790e6f |
| data/cb2d/CB2D-R001-20261016.refs/R001/results/math/B/BOUNDARY_JET_PROOF_001.md | all | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 920a90a48c2643287085ea7c3b9582de48992db12105e5215df07db0bb1c46af |
| results/cb2d/CB2D-R001-20261016/literature/M/krantz_1608.08685.txt | 476-620; 1-38 additional provenance metadata | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | e74a0bc983201b51c27af8f33f964a2679a2bbd530d649d6fa64fc9e6b75670f |
| results/cb2d/CB2D-R001-20261016/literature/M/rutgers_complex_variables.txt | 2681-3030: complete sections 3.2-3.3 and lead-in; 1-38 additional provenance metadata | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 143f482f8eecac614675eb838a1d67f9e717bcd29c68219086783e6732ceb40c |
| runtime/A/downloads/Sunder_Riesz_representation.txt | 1-276 | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 26df86cccc405b0b0886e985a0d255c35eefdeebe3f427127a6cc76d755d837c |
| runtime/A/downloads/Rainer_Riemann_surfaces.txt | 1-38, 550-940; 481-550 additional complex-structure and uniqueness-of-lift proof | R003/R2_corner reuses actual prior full/ranged R2 reading; hash reverified | 42a0838d3a88f0ea4dfe18a9727e4dcea15fed165d558121be86195c40379cfd |

The source-provenance rows include earlier actually read primary proof ranges, with fresh hash checks. No unread portion is certified by listing the file. The new local proof uses the already reconstructed direct angular argument, original one-sided source derivatives and standard local implicit-function theorem; the new smooth-extension supplement is explicitly reviewer-authored.

Terminal verdict: CHECKPOINT
