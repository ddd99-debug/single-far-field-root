# Independent geometry, full-spectrum, and terminal-scope review

RH_MODE=RETHLAS_ONLY. Reviewer: C088 GEOMETRY, a nonauthor of the three carrying R3/R4/R6 works. Exposure: history-aware bounded review; the earlier geometry packet was reviewer-authored but is not a premise here. No child, verifier, model session, service change, or canonical-state edit was used. This is an independent mathematical audit and exact finite computation, not native-verifier acceptance.

## 1. Bound objects and finding

Paths below are relative to `results/c018_original/C018_NATIVE_LEAD_001/phase_082/`.

| Read in full | SHA256 |
|---|---|
| `tasks/R4/NODAL_MOVING_CUTOFF_RETURN_PROOF.md` | `da26baa5e0289963fb6394a28496fcc5b8642602b2118d38f949fdc6c9282747` |
| `tasks/R6/NODAL_FULL_TAIL_RETURN_PROOF.md` | `f58cc4ddfec017dcf1f9802e360da4ec9307513ba4d4020f6100831278e71ecf` |
| `tasks/R3/RESONANT_SCHUR_ADDENDUM.md` | `409a03b181f0b798b91ea292cf9c0bc90dd051f0232b46cbb507c431c68b982a` |
| `tasks/R3/resonant_schur_exact.py` | `eb3ed2cba31b7852bcc763258c94ab0061a4c32d6a1002f03436a77cd54b2daf` |
| `tasks/R3/RESONANT_SCHUR_EXACT.json` | `e1f5ef22e6ea4bcbd0280ed9134080e0f00a0444d9fa7e11618b32c0a8362b48` |

The R3 prose hash is its current complete version, not the earlier `b82ad20f...` version bound by my previous optical review. The current text explicitly distinguishes finite modal cokernel functionals from a closed-range/Fredholm-inverse assertion. I read its complete current bytes and bind them here.

No unsupported carrying implication was found in the selected R4 theorem: for its specified actual nodal branches and every sequence with

`eta K^(2N) D_N^2 -> 0`, `eta=|epsilon|`, `D_N=(2N-1)!!`,

the complete real shell eigenspace at the fixed `k^2` is eventually one-dimensional, and the actual complete mixed-incidence far fields are unequal. The proof works for either sign of real epsilon. The subcritical conclusion `D_N=eta^(-aExp+o(1))`, fixed `0<aExp<1/2`, follows. This finding does not include the critical exponent, the coefficient-one pure-plane endpoint, arbitrary perturbations, or a quantitative residual lower bound.

## 2. Exact complete reference eigenspace and independent finite evidence

I reconstructed the exhaustion of the reference eigenspace, including all angular degrees. At `y-x=2pi`, spherical Hankel functions have the form

`H_l(z)=exp(iz) Q_l(1/z)/z`,

where `Q_0=-i`, `Q_1=-1-i/z`, and the polynomial recurrence is `Q_l=(2l-1)Q_(l-1)/z-Q_(l-2)`. A degree is resonant precisely when `Im(conj(Q_l(1/x)) Q_l(1/y))=0`. This condition is exactly the real Bessel Dirichlet determinant, multiplied by the positive factor `xy`.

Degree zero is resonant because the radial gap is `2pi/k`. The exact degree-three polynomial is

`H_3(z)=exp(iz)(z^3+6iz^2-15z-15i)/z^4`.

Its endpoint determinant vanishes using `xy=s` and `2s^2+15s+75-5(2pi)^2=0`. The positive prescribed radical is the root of this equation; no floating approximation is used to assert resonance. For each fixed angular degree the radial solution space satisfying both Dirichlet conditions has dimension at most one, since the inner value is zero and its normal derivative fixes the solution of a second-order ODE.

For all `l>=7`, any nonzero radial Dirichlet solution would satisfy

`integral_a^b [r^2 |f'|^2+l(l+1)|f|^2] dr = k^2 integral_a^b r^2|f|^2 dr <= y^2 integral_a^b |f|^2 dr`.

The strict bound `y^2<56<=l(l+1)` makes this impossible. Thus the remaining finite determinant checks for degrees 1,2,4,5,6 exhaust the complete spectrum at `k^2`. Spherical-harmonic completeness gives exactly one degree-zero mode and all seven degree-three modes.

The author script's interval implementation was inspected in full: directed rounding, division only across intervals excluding zero, integer square-root enclosure, alternating Machin remainders, and polynomial quadrature are valid. Its Machin tangent identity requires the usual branch check: `0<4 arctan(1/5)-arctan(1/239)<0.8<pi/2`; hence its angle with tangent one is `pi/4`. I replayed a byte-identical copy as `NODAL_SPECTRAL_AUTHOR_REPLAY.py`. Its actual generated JSON is byte-identical to the bound author JSON.

I additionally wrote and executed `NODAL_SPECTRAL_INDEPENDENT.py`. It uses integer intervals at scale `10^30`, exact rational Machin remainders with different term counts, and the Hankel recurrence above instead of the author's factorial-coefficient construction. It derives the even control polynomials from the real parts of those recurrence polynomials. Its exact assertions reproduce

`-2<D1<-1`, `-7<D2<-6`, `412<D4<413`, `6727<D5<6728`, `83336<D6<83337`,

and all four strict degree-three block intervals

`(165903,165904)`, `(-129365,-129364)`, `(55547,55548)`, `(-9135,-9134)`.

The multiplicities are 1,2,2,2. Every sign decision uses integer/rational enclosures; no decimal display is a proof input. The independent source, JSON, and actual successful log are retained.

The analytic identification of the computed block was also checked. At the endpoints the dimensionless even controls are `E2=-15/z`, `E4=-90/z+945/z^3`, `E6=-273/z+16380/z^3-135135/z^5`. Since the same real radial degree-three function occurs in each angular mode, division of B by the positive factor `a^2 f3'(a)^2/(c k)` gives the compression of `sum_l (gamma E_l(y)-E_l(x))P_l` to degree three. Axial symmetry separates azimuthal order, and exact polynomial integration gives the displayed Gaunt factors. This supplies seven nonzero real eigenvalues of that block.

The radial row is separately zero by the actual two-wall Wronskian: `h_bn=(b/a)R_n h_an` and `f_n'(b)/f_n'(a)=a^2/(b^2 R_n)`, while `f0'(a)=k/a` and `f0'(b)=k/b`. Substitution cancels its two terms exactly. Symmetry cancels the column. Degree-zero wall velocity itself vanishes; the nonzero coefficient `alpha_0=1-c` is nevertheless retained in the field. Products of reference degrees 0 and 3 have degree at most 6, so B is exactly independent of every cutoff `N>=6`. Unmatched higher physical modes are not discarded in making this finite projection.

Consequently B has rank seven and radial kernel. The actual spectral derivative is `H_*=-G^(-1/2) B G^(-1/2)`, not B in an unnormalized eigenbasis. The positive common degree-three mass factor preserves nonvanishing; its radial factor causes no coupling. There is a fixed positive `mu_*=min |mu_i|` over the seven nonzero slopes. No numerical value of this minimum is needed.

## 3. Uniform whole-wall construction and actual geometry

On a fixed annular collar bounded away from the origin, the finite Hankel formula bounds every fixed number of radial derivatives by `C K^N D_N`. Its factorial coefficients are nondecreasing: the consecutive ratio is `(l+q+1)(l-q)/(2(q+1))>=1` for `0<=q<l`. Angular derivatives and one extra derivative for the Hölder bound cost only fixed powers of l; an enlarged fixed K absorbs them. Thus R4's stronger `C^(m+2,beta)` bound is uniform in N.

The real normalized seed has nonzero derivatives `c/a,c/b` at the chosen two zeros. On fixed disjoint collars the pointwise zero equation, viewed in the fixed Banach graph space, has derivative equal to this nonzero multiplication operator plus an operator bounded by the graph norm and `eta ||V_N||`. Product and composition estimates with the stated extra derivatives give a uniform contraction ball. The resulting actual graphs satisfy

`||f|| <= C eta K1^N D_N`,

`||f-epsilon h^N|| <= C eta^2 K1^(2N) D_N^2`.

These are upper bounds, not an asserted comparison with the actual graph norm. Smoothness follows from the pointwise implicit function theorem for each finite analytic field. No uniform norm involving every derivative is claimed.

When this budget is small, the radii stay positive and the radial gap stays positive. Each solid contains the origin, is smooth and star-shaped, and has connected exterior. The shell is diffeomorphic to `S^2 x (0,1)`, hence connected. The exact identity

`V_N=(p_N-I0)-i exp(-ix) sum Im(C_l) H_l P_l`

identifies the incident field and a finite outgoing correction. All singularities are at the origin strictly inside both solids. The same total field vanishes on both whole actual walls, so exterior uniqueness identifies the actual two physical responses for the auxiliary incidence. This is legitimate physical equality for that stated auxiliary illumination.

The normalized total field stays nonzero on a fixed interior patch where the seed is nonzero. Its restriction to the moving shell is therefore a genuine nonzero real Dirichlet eigenfunction at exactly `k^2`. The seed's additional intermediate zero sphere does not invalidate this argument: a Dirichlet eigenfunction may change sign inside a connected shell.

## 4. Fixed full Riesz reduction and normalization

For small real C1 graph data a fixed collar extension `T_f=Id+X_f` maps the reference shell onto the actual shell. The derivative of the extension is bounded by the C1 graph norm. The pulled-back energy and mass operators on the fixed Hilbert space `H=H01(Omega0)`, equipped with the reference energy inner product, have the following properties:

* A is uniformly positive and near the identity; B is positive compact by compact inclusion into L2.
* Their coefficient formulas are analytic in the small C1 ball, with uniformly bounded first and second derivatives. Inverse matrices use a convergent series, the determinant is polynomial, and multiplication by bounded coefficients controls operator norms.
* `C=A^(-1/2) B A^(-1/2)` is compact selfadjoint with nonzero eigenvalues equal to the complete reciprocal Dirichlet spectrum.

These facts do not depend on angular degree. Choose one contour enclosing `1/k^2`, no other reference spectral point, and not zero. The resolvent identity and Neumann series control it on one entire graph neighborhood. Its full spectral projection P is analytic and has rank eight because it remains within operator distance less than one of the reference projection. This includes all modes after the shell moves.

The basis `phi_i=sum_j psi_j(G^(-1/2))_ji` is L2-orthonormal. The map E with columns `phi_i/k` is energy-orthonormal. Then

`Q=P E(E* P E)^(-1/2)`

is an isometry onto the entire moving spectral space. `M=Q* C Q` and `L=M^(-1)` are analytic real symmetric eight-by-eight matrices whose eigenvalues are exactly the reciprocal cluster and Dirichlet cluster, respectively. Uniform second derivatives give `L_f=k^2 Id+DL0[f]+O(||f||C1^2)` on that fixed neighborhood. In particular this is a simultaneous estimate in epsilon and N, not an N-dependent one-parameter remainder.

The derivative normalization is correct. On the reference space,

`E* C' E = b'[phi,phi]/k^2 - a'[phi,phi]/k^4`.

The Q derivatives cancel by `Q*Q=Id` and the scalar restriction `C0=Id/k^2`. Multiplication by `-k^4` when differentiating the inverse gives `L'=a'-k^2 b'`. Integrating its explicit volume derivative by parts gives the complete Hadamard form

`L'ij=-integral_boundary (X_h dot nu) partial_nu phi_i partial_nu phi_j`.

The inner normal is `-e_r` and its normal displacement is `-h_a`; the outer normal and displacement have positive radial sign. Consequently `DL0[h^N]=-G^(-1/2) B G^(-1/2)`. Both walls and the correct inner sign are retained.

## 5. Moving cutoff, exact eighth eigenvalue, and complete physical contradiction

Combining the uniform graph expansion and the matrix expansion yields

`L_f=k^2 Id+epsilon H_*+R`, `||R|| <= C eta^2 K2^(2N) D_N^2`.

Under the theorem's condition this error is `o(eta)`. The same condition implies the graph budget tends to zero: `(eta K2^N D_N)^2=eta (eta K2^(2N)D_N^2)->0`. Enlarge K2 once to include every earlier fixed constant.

The symmetric-matrix min-max inequality moves each ordered eigenvalue by at most `||R||`. The seven nonzero eigenvalues of `epsilon H_*` are thus at distance at least `eta mu_*/2` from zero eventually. For negative epsilon their order reverses, without changing this conclusion. The remaining eigenvalue is not assigned zero merely because its slope vanishes: the actual nodal eigenfunction from Section 3 pins it exactly at `k^2`. Therefore the full cluster has exactly one eigenvalue at `k^2`, with multiplicity one. An eigenvalue equal to `k^2` outside this cluster is impossible, because its reciprocal would lie inside the very contour defining the entire cluster.

For `D_N=eta^(-aExp+o(1))`, fixed `0<aExp<1/2`, Stirling-free factorial bounds give `log D_N` of order `N log(N+1)`. Thus `N=o(log(1/eta))`, every fixed `K^(2N)=eta^(-o(1))`, and the required ratio is `eta^(1-2aExp-o(1))->0`. Integer jumps do not defeat this reasoning; choosing the largest N with `D_N<=eta^(-aExp)` has a factor `2N+1` gap, whose logarithm is lower order.

Suppose the full actual mixed-incidence far fields of these same obstacles agreed. Their scattered-field difference is outgoing. Rellich gives equality on the outer exterior. The actual inner total field exists throughout the entire shell and across the outer wall, which is fluid for the inner obstacle; exterior equality and the outer obstacle's zero trace give zero trace there. Its real and imaginary parts are therefore in the complete one-dimensional real shell eigenspace. The complex field is a constant complex multiple of a real eigenfunction.

It is nonzero: otherwise unique continuation throughout the connected inner exterior would make a nonzero plane coefficient cancel against fields decaying as `1/r`. Rotating its constant phase now gives a real Helmholtz solution whose imaginary part vanishes on the shell; unique continuation forces that imaginary part to vanish on the entire actual inner exterior. But along `X=r d`,

`Im(exp(-i theta0)U)=Im(exp(-i theta0)epsilon exp(ikr))+O(1/r)`.

The radial incident part and the actual outgoing scatter contribute the remainder. For each fixed nonzero epsilon, the first term attains amplitude `|epsilon|` on an unbounded sequence of r. This contradicts its identical vanishing. No uniform far-field remainder in epsilon is needed because r tends to infinity after fixing the pair. This argument retains the complete plane, both actual obstacles, all outgoing modes, and their true connected fluid exteriors.

## 6. R6 full-tail estimate and separation of scope

I read the complete R6 proof, not only its summary. Its half-integer Neumann series has positive terms through index l; the first negative term is `(z^2/2)^(l+1)/((l+1)!D_l)`, and the remaining alternating ratios are eventually bounded by `z^2/(6(l+2))`. The positive-part ratio is at most `z^2/(2l)`. These justify the stated fixed-radius lower/upper bounds and the factorial tail bounds.

The exact outer-sphere forcing identity is correctly signed:

`(partial_r-Lambda_R) j_l(kr)=-i/(kR^2 h_l(kR))`.

It controls the restored entire-plane tail in H^(-1/2) forcing norm; it does not assign an L2 incoming density to a delta. The DtN eigenvalues have negative real part and strictly positive imaginary part. Coercivity after an L2 shift, compactness, and injectivity give the reference variational inverse. A collar pullback fixed near the outer sphere gives a uniform inverse and Lipschitz response change on one C1 neighborhood, with no material or shell resonance restriction. The full-field upper estimate therefore retains both actual shape-response terms.

At R6's critical cutoff `D_N>=eta^(-1/2)` chosen minimally, the factorial jumps are subpower and the stated graph bound `eta^(1/2-tau)` and complete residual upper bound `eta^(2-tau)` follow. An upper bound, including that one, establishes neither exact equality nor nonzero residual. R4's separation ratio at this cutoff is not proved to tend to zero. There is no contradiction between the two files and no endpoint conclusion supplied by their combination.

The simple-eigenspace physical argument is an existing tool. The increment audited here is the specific full-spectrum conclusion for the moving nodal family, using a rank-seven splitting and its exact pinned eighth eigenvalue. I have not treated the old simple-E argument itself as a new main theorem or certified a global originality claim.

## 7. Dependencies, source comparison, first open arrow, and reproduction

Native theorem search was executed and its raw output is `NODAL_SPECTRAL_SEARCH_RAW.json`. Its returned tangential results are not premises. The primary comparison source is Suzuki and Tsuchiya, *Hadamard variation of eigenvalues with respect to general domain perturbations*, arXiv `2309.00273v2`, paper_id `SuzukiTsuchiya2309.00273v2`, Theorems 1,10,12 and Lemma 11; public locator: https://arxiv.org/abs/2309.00273. I read the local extracted deformation definition, pullback definitions, coercive-form assumptions, complete derivative statements, and Lemma 11/Theorem 12 proof. The local text hashes `a73fb04d44abb1e07e83cfa378c0974d008b0d959886bb2eaadb6171af2e036f`.

The comparison statement is: for real Hilbert spaces V compactly embedded in X, symmetric energy forms uniformly bounded and coercive on V and mass forms uniformly bounded and coercive on X, with bounded first derivatives and operator-norm first-order expansions at the parameter, the one-sided derivatives of an isolated full eigenvalue cluster are the ordered eigenvalues of `A'-lambda B'` on that full eigenspace in a B-orthonormal basis; left ordering reverses. The paper's domain chart is bi-Lipschitz with uniformly bounded parameter derivatives of its Jacobian and inverse Jacobian. Our smooth shell chart satisfies these assumptions. This theorem only corroborates the derivative: the necessary moving-N uniform quadratic matrix bound has been independently reconstructed above and is not inferred from the one-parameter comparison theorem.

Other dependencies used with their ordinary scope are: compact Sobolev inclusion on bounded smooth shells, Dirichlet trace and elliptic regularity there, the compact selfadjoint spectral theorem and min-max principle, and outgoing exterior Dirichlet uniqueness/Rellich and unique continuation for the constant-coefficient Helmholtz equation on connected fluid regions. None requires the shell eigenspace to be empty. Their uses in the selected proof are identified above; no new external black-box scattering or inverse theorem is invoked.

There is no identified unsupported line within the selected theorem. Exactly one first open original arrow remains: establish static exclusion or an exact admissible realization for an arbitrary pair under the unchanged coefficient-one plane incidence, without assuming this nodal construction or its small-activation condition.

Reproduction: run the two retained Python files with the installed interpreter, retaining their logs; the author replay writes `RESONANT_SCHUR_EXACT.json` beside itself, which was renamed to `NODAL_SPECTRAL_AUTHOR_REPLAY.json` after the recorded run. The independently authored script writes its own `NODAL_SPECTRAL_INDEPENDENT.json`. Recheck the source hashes, exact sign assertions, radial energy exhaustion, normalized matrix derivative, and ratio `||R||/eta`. The attached dependency graph and state delta record scope only. Frozen author files and canonical control files were not edited.

Terminal verdict: CHECKPOINT.
