# Independent critical-cutoff geometry and complete axisymmetric spectral review

RH_MODE=RETHLAS_ONLY. C088 GEOMETRY nonauthor review, history-aware. This review does not constitute native-verifier acceptance. No child, verifier, service, Git, Goal, author-file, or canonical-state operation was performed.

## 1. Exact binding, theorem reviewed, and finding

The complete candidate reviewed is `tasks/R3/critical_cutoff/CRITICAL_AXISYMMETRIC_NODAL_PROOF.md`, relative to `results/c018_original/C018_NATIVE_LEAD_001/phase_082/`, SHA256

`4bdbbcf4369179582c7dbc841bb0b813567ad218830fb39bc5aff7c55c3d1be2`.

Its exact angular source and output, both read completely, hash

* `gaunt_axisymmetric_exact.py`: `3af9d81b36d4e8419b95e427c53f7ae41be0be683fcb4b9b01ead90f6d9326e2`;
* `gaunt_axisymmetric_exact.json`: `0736e3e53c6a3c56d0edf1e71914b6000481a549eb3905e3bcee4467e8fbab8e`.

I first read the complete predecessor `f929514f78d74a25c959265c2c02f549532b22c70db0a95f1a2ab0040d1323e4`, then read the final candidate completely after the author added explicit uniform-third-derivative, C4 nodal derivative-count, and full radial-row arguments. I did not read the initially assigned `2b1a3c21...` version and do not bind an audit to it. Exact local input copies are retained. The initial post-read copy raced the author's revision and already contained final bytes; its hash exposed this, and that copy is retained under `CRITICAL_INPUT_REVISION_RACE_4BDBBCF4.md`. The correctly named predecessor was subsequently copied from the author's preserved predecessor and its hash verified. No mathematical conclusion relies on the copy's former filename.

The selected theorem concerns the actual whole nodal branches of `w0+epsilon W_N`, for positive epsilon and the fixed calibrated seed. It claims that the complete real axisymmetric shell eigenspace at `k^2` is eventually one-dimensional whenever `N->infinity` and `epsilon D_N K_*^N->0` for a sufficiently large fixed `K_*>1`. Consequently the two actual mixed-incidence far fields are unequal. This includes the minimal critical cutoff `D_N>=epsilon^(-1/2)` and each fixed factorial exponent `0<aExp<1`.

No unsupported carrying implication was found in that statement. The rank-two space is the complete invariant cluster, the pinned radial branch is retained, the true nodal second displacement produces the claimed cancellation, the high quadratic term has a strictly negative coefficient, all remaining quadratic terms are controlled, and the uniform cubic error is smaller than that negative quadratic term in the stated regime. Actual geometry and the complete physical return are valid. This is not a claim of complete eight-dimensional spectral simplicity, arbitrary-obstacle uniqueness, a pure-plane endpoint construction, or a quantitative residual lower bound.

## 2. Dependencies reconstructed and complete rank-two reduction

The carrying reference-spectrum and chart dependencies are already bound in my independent `NODAL_SPECTRAL_RESULT.md` (SHA256 `f0b06c4608e06fd8f3c58e134eda766b3fd81dca6fd15a9c7b59318e2497464b`): full R3 E8/rank7 proof at `409a03b1...`, R4 full Riesz proof at `da26baa5...`, and R6 whole nodal/tail proof at `f58cc4dd...`. Those works were read in full and their reference finite certificate independently replayed and reimplemented. The critical theorem uses those proofs, not their verdicts.

The complete reference real eigenspace at `k^2` has angular degrees zero and three only. Under rotations fixing d, each of these degrees has exactly one invariant real spherical harmonic. Therefore its invariant subspace has dimension two. This is a complete spectral statement, not selection of two modes from an unexamined axisymmetric multiplicity.

For axisymmetric graph data, choose the same linear radial collar extension as in R4. It commutes with the rotations. The pulled-back energy and mass forms, their representing operators, inverse square roots, and resolvent all commute with those rotations, so they preserve the fixed closed axisymmetric Hilbert subspace. Restrict the complete compact selfadjoint operator to that subspace and use the same fixed contour around `1/k^2`. The projection has rank two throughout one small C1 graph neighborhood. Its complementary resolvent still includes every other axisymmetric radial and angular mode.

The reference energy inner product, the L2 mass normalization, and the reciprocal matrix inversion are exactly those checked in the previous review. Analytic coefficient formulas in the C1 graph variable give bounded third derivatives on a smaller fixed ball. This follows from convergent inverse series and contour resolvent identities, with their reference inverse bounds fixed once. No spectral gap or derivative order depending on N enters. Hence the actual two-eigenvalue trace has a uniform cubic Taylor expansion in the C1 graph norm.

The exact normalized nodal eigenfunction belongs to this invariant subspace and is nonzero on a fixed interior patch when the graph budget is small. Thus one of the two exact eigenvalues is `k^2`. The trace minus `2k^2` equals the other eigenvalue minus `k^2`, even at coincidences. Trace analyticity avoids choosing a differentiable branch across the double reference eigenvalue. The remaining first slope is `mu0=-B_(m=0)/G3<0`, retaining the zero radial row. The exact B interval has positive sign and G3 is positive. This slope is independent of N once N is at least six.

## 3. Actual nodal displacement, regularity, and the uniform cubic budget

Let `F(t,f,theta)=w0(r_j+f)+t v(r_j+f,theta)` and let `M>=1+||v||C4` on one fixed collar. The radial denominator `D=w0'(r_j+f)+t v_r(r_j+f,theta)` is uniformly bounded away from zero on `|t|M` small. Differentiating `F=0` gives the actual radial graph derivatives. At zero,

`h=-v/q`,

`z=-(h v_r + h^2 w0''/2)/q`,

where `f=t h+t^2 z+...`. The second coefficient has the factor one half in the seed curvature term as stated; it is not an arbitrarily chosen second graph correction.

The first angular derivative of f is `-t v_theta/D`, hence `O(|t|M)`. The t derivatives of orders one, two, and three in C1 are bounded by `C M`, `C M^2`, and `C M^3`. In the third derivative formula the largest v derivative is `t v_rrr` multiplying three first derivatives of f; its coefficient is bounded because `|t|M` is small. One angular derivative uses at most fourth-order collar derivatives, including `v_rrrtheta` and `v_rrrr f_theta`. The quotient denominator and its angular derivative stay uniformly controlled. Thus Taylor's integral remainder genuinely is `O(|t|^3 M^3)` in C1. No finite-regularity analytic-composition assertion is needed.

The fixed-collar finite Bessel estimates give `M_N<=C K^N D_N`. Substituting the graph expansion into the complete trace expansion gives

`Lambda(epsilon,N)=epsilon mu0+epsilon^2 Q_N+R`,

`|R|<=C epsilon^3 K^(3N) D_N^3`.

This includes the cubic nodal error, the cross term between first and second graph displacements in the spectral Hessian, and the third-order spectral remainder. All constants are fixed before choosing epsilon and N.

For sufficiently small graph budget the two radii remain positive and the gap remains positive. The solids are distinct nested smooth star-shaped obstacles, each containing the origin and having connected exterior. Their shell is connected. Each finite field is analytic away from the origin, so each actual whole graph is smooth, although no uniform norm involving every derivative is asserted. These facts hold also for every cutoff exponent below one, because its graph budget tends to zero.

## 4. Pinned branch, exact second wall data, and absence of a lost spectral term

For a pure input of degree n at least ten, the first effective matrix vanishes on the complete reference E: all products of reference angular modes have degree at most six. The same is true for any sum of such high inputs. Write the exact pinned eigenvector in fixed reduced coordinates as `e0+t e1+O(t^2)` and the reduced matrix as `k^2 Id+t^2 K2+O(t^3)`. Its exact eigenvalue equation implies `K2 e0=0`, and real symmetry implies the zero radial row as well. This is stronger than a zero radial Rayleigh quotient. Polarization retains it for all high-high bilinear terms.

For the degree-three axisymmetric reference function `psi=f3 Y30`, the first Eulerian correction has boundary values `rho_j v_n(r_j) P_n Y30` and has angular degrees `n-3,n-1,n+1,n+3`. None is resonant for n at least ten. Solving the two-endpoint radial ODE in each of these degrees is the full complementary response; each ODE solution includes its entire radial spectral content. Addition of a reference E function can be fixed by orthogonality and cannot alter the second diagonal coefficient when the first matrix is zero.

The physical second boundary coefficient is

`psi2=-h psi1_r-z f3'Y30-h^2 f3''Y30/2`.

Substituting the actual z above and the endpoint identities `w0''=-2q/r`, `f3''=-2f3'/r` gives exactly

`psi2=-h(psi1_r-rho v_n' P_n Y30)`.

The two curvature terms cancel. This is why a linear graph path alone would not produce the audited quadratic coefficient.

With `(-Delta-k^2)psi2=lambda2 psi`, Green's identity gives `lambda2 G3=integral_boundary psi2 partial_nu psi`. The inner outward normal is `-e_r`. The resulting inner-wall contribution is proportional to `rho_a^2 A_n^2 (Lambda_l-Lambda_n)` after the exact shell response is written out. In particular the sign is not reversed by the inner boundary. The radial branch contributes zero to the trace coefficient; the other diagonal coefficient therefore is exactly Q for these high inputs. This reasoning can equally be made with jets of the invariant reduced frame; it does not require assuming a second eigenbranch before its coefficient is calculated.

I checked that the exact two-endpoint matrix S in the candidate uses weighted outward derivatives and is symmetric by the radial Wronskian. The reflected corrections have size `O(poly(n) q^(2n-6))` for bounded degree gaps. Both endpoints and all cross-wall terms remain in the formula; replacing the shell by a decaying half-line solution would be an approximation with those controlled errors, not an exact identity. The independent PHYSICS lane separately audits that algebra; its conclusions are not premises of this report.

## 5. Independent exact angular calculation and high-mode sign

I read the complete author recurrence code and actual output. I then wrote and executed `CRITICAL_ANGULAR_INDEPENDENT.py`, using exact rational functions of n and their leading polynomial degrees, rather than the author's truncated power series. It begins with the closed Legendre coefficients

`c3=5(n+1)(n+2)(n+3)/(2(2n+1)(2n+3)(2n+5))`,

`c1=3n(n+1)(n+2)/(2(2n-1)(2n+1)(2n+5))`,

`c-1=3(n-1)n(n+1)/(2(2n-3)(2n+1)(2n+3))`,

`c-3=5n(n-1)(n-2)/(2(2n-3)(2n-1)(2n+1))`.

These formulas are themselves checked against three exact Legendre recurrences. Squared weights are `7 c_s^2/(2n+2s+1)`. Exact rational-function numerator cancellation gives the leading coefficients

`sum s g_s^2 = -2709/(512 n^4)+O(n^-5)`,

`sum s^2 g_s^2 = 819/(128 n)+O(n^-2)`,

`sum [1/(2n-1)-1/(2n+2s-1)]g_s^2 = -819/(256 n^4)+O(n^-5)`.

For gaps 2,4,6, the same independent code gives principal coefficients `-945/256,-1575/1024,0` and Bessel coefficients `-567/1024,315/512,1575/1024`, all at order `n^-4`. For gap six the principal rational function is identically zero. There are no floating-point or sampled-asymptotic decisions. After its leading monomial is removed each rational function is analytic in `1/n` near zero, so the remainder orders follow from the exact rational functions, not from numerical fits.

The candidate's logarithmic Neumann expansion has the correct needed order. Its `z^4` rational correction is `O(n^-3)` but changes by `O(n^-4)` for bounded shifts; the residual `O(n^-4)` terms themselves contribute at most `O(n^-5)` after multiplication by the angular weights `O(n^-1)`. The `z^6` logarithmic coefficient is `O(n^-5)`. The bounded-shift estimates therefore leave both displayed contributions at order `n^-4`, with the same negative sign on the diagonal. Dropping the first Bessel correction would lose a leading-order contribution.

Both actual phase parities are present: `|sin(x+n pi/2)|` is either `sin x` or `cos x`, each bounded below by a fixed positive number since `0<x<1`. Thus for `A_n=v_n(a)`,

`|A_n|` is comparable to `n D_n x^(-n-1)`, and `|A_(n-1)/A_n|<=C/n` eventually.

The regular Bessel component is superalgebraically small relative to the singular component and the outer-wall ratio is `q^(n+1)(1+O(1/n))`. Consequently the exact diagonal coefficient is

`Q_nn=-C_* A_n^2/n^4 (1+O(1/n))`,

`C_*=(rho_a^2/G3)(2709a/512+819k^2a^3/256)>0`.

The nonzero endpoint derivative of f3 follows from radial ODE uniqueness, so `rho_a` is nonzero. The mixed terms satisfy the stated absolute bound `C |A_n A_m|/max(n,m)^4`, with only even gaps at most six. Their signs need not agree with the diagonal and are not assumed to do so.

## 6. Full low-high selection, normalization, and summation

I reconstructed the possible low-high terms explicitly, rather than treating the high-high calculation as the whole Hessian. Here is a useful normalized description. Along a direction for which the first slope of the nonpinned branch is nonzero, choose its physical derivative with `<psi1,psi>=0` and impose orthogonality to the exact pinned function `w0+t v` on the moving shell. Since both reference functions vanish on the boundary, the first derivative of that orthogonality is

`<psi1,w0>+<psi,v>=0`.

Thus its possible radial E component depends only on input degree three. Its first inhomogeneous PDE source is `mu(v) psi`, which is degree three and exists only for the finitely many input degrees at most six. The resulting degree-three response can pair in the second boundary identity only with another degree at most six. The radial E component can pair only with input degree three. The normalization removes the `<psi1,psi>` term from the second Green identity.

Every remaining complementary channel produced by an input m lies in the angular support of `P_m P3`. Pairing against an input n and the output Y30 requires intersection with the support of `P_n P3`. This forces n and m to have the same parity and `|n-m|<=6`. The reference reduced resolvent is diagonal in angular degree, so it cannot create additional channels. The pinned first correction is the input field itself and obeys the corresponding selection. These arguments cover every second boundary and normalization term. Directions with zero first slope follow by continuity/polarization of the analytic trace Hessian; nonzero-slope directions form the complement of one linear hyperplane. No eigenbranch choice is needed to extend the bilinear identity.

It follows that input degrees below any fixed n0 interact only with finitely many neighbors. Their contribution is a fixed finite number once N exceeds `n0+6`. For larger modes, use the exact coefficient estimates and the factorial ratio. In the region `N/2<=n<=N`,

`|A_n/A_N| <= (C/N)^(N-n)`.

The next diagonal `(N-1,N-1)` is smaller in squared amplitude by `O(N^-2)`. The potential pair `(N,N-1)` is forbidden exactly by parity; the first allowed off-diagonal `(N,N-2)` is smaller in amplitude product by `O(N^-2)`. Their coefficient costs are `O(N^-4)`. Summing the ensuing geometric series gives `O(A_N^2/N^6)`. Modes below N/2 are smaller than every inverse power of N relative to `A_N`, by iterating the same eventual ratio and absorbing the fixed finite initial segment. The finite bandwidth prevents an uncontrolled double sum.

Therefore all terms other than `(N,N)` have absolute sum at most `C A_N^2/N^6+O(1)`. The complete quadratic coefficient is exactly

`Q_N=-C_* A_N^2/N^4 (1+O(1/N))<0`

eventually. The proof does not need favorable signs for mixed terms or an omitted tail of the nodal field.

## 7. Cubic comparison and actual complete-field return

Divide the uniform cubic budget by the magnitude of the negative quadratic term. The amplitude lower bound gives

`|R|/(epsilon^2 A_N^2/N^4) <= C epsilon D_N N^2 (K^3 x^2)^N`.

Choose a single fixed `K_*` larger than all graph constants and larger than `K^3 x^2` by a fixed factor absorbing `N^2`. The condition `epsilon D_N K_*^N->0` then makes this ratio vanish and also gives graph existence. No comparison with the unknown actual graph norm is substituted for this explicit budget.

At the minimal critical cutoff, `D_N<(2N-1)epsilon^(-1/2)` and `N=o(log(1/epsilon))`. Hence the ratio is bounded by `C epsilon^(1/2) N^3 (K^3 x^2)^N->0`. For every fixed `0<aExp<1`, the assumption `D_N=epsilon^(-aExp+o(1))` likewise implies `N=o(log(1/epsilon))` and the general condition. Both `epsilon mu0` and `epsilon^2 Q_N` are negative for positive epsilon. With remainder negligible relative to the latter, their sum is strictly negative regardless of their relative magnitudes.

The other axisymmetric eigenvalue is therefore below `k^2`, while the exact pinned eigenvalue remains `k^2`. No further axisymmetric eigenvalue can equal `k^2` outside the chosen complete contour. The axisymmetric eigenspace is exactly one-dimensional; no claim about nonaxisymmetric eigenspaces is needed.

The actual obstacles and complete incident field are invariant under rotations fixing d. Rotating an actual total field gives another total field with the same incident wave, zero whole-wall trace, and outgoing scattered part. Exterior uniqueness implies the actual total field is axisymmetric. If full complex far fields agreed, Rellich would give equality on the outer exterior. The inner total field is genuinely fluid on the whole shell and across the outer wall, so it has zero traces on both walls. Its real and imaginary parts belong to the one-dimensional complete axisymmetric eigenspace.

Thus it is a constant complex multiple of a real function on the shell. It cannot be zero there, by unique continuation and the nonzero plane component at infinity. After phase rotation its imaginary part vanishes on the shell and hence throughout the connected actual inner exterior. Along `X=r d`, however, it equals `epsilon sin(kr-theta0)+O(1/r)`, which attains nonzero amplitude along an unbounded sequence. This contradiction uses the full plane tail and actual outgoing field, not the truncated auxiliary field.

At the critical cutoff the R6 full-response upper bound still applies. The combined conclusion is `0<||Delta||L2<=epsilon^(2-o(1))` in its asymptotic sense. Positivity concerns the norm of the residual, not a pointwise ordering of a complex far-field function. It supplies no positive numerical lower certificate or lower asymptotic rate.

## 8. Scope, sources, reproduction, and first open arrow

The proof handles positive epsilon only as stated. For general negative epsilon the linear and quadratic terms can compete; no two-sided extension is inferred here. It handles the specified smooth axisymmetric nodal construction and small activation, not arbitrary shapes or arbitrary field prescriptions. The pair remains legal and distinct, and its exact equal-data illumination is explicitly the auxiliary truncated mixture. Nothing proves a legal same-data pair under the original incidence at epsilon one.

Native theorem search was executed for the second-variation step; the saved actual response is `CRITICAL_SEARCH_RAW.json`. No returned external theorem is used as a premise. The fixed-chart compact-operator and first-Hadamard dependencies, including the locally read Suzuki–Tsuchiya primary comparison, remain those documented in `NODAL_SPECTRAL_RESULT.md`. Higher derivatives, nodal curvature cancellation, angular identities, support rules, and remainder comparison were reconstructed directly here. This review does not import a general second-shape-derivative theorem as a black box.

Reproduction: verify the bound hashes and retained input copies; run `CRITICAL_ANGULAR_INDEPENDENT.py` with the installed interpreter. It writes `CRITICAL_ANGULAR_INDEPENDENT.json`, and its actual successful log is retained. Then check the radial Green sign, nodal displacement formula, invariant full projection, finite-band support, and displayed cubic ratio. No floating PDE computation or unrecorded spectrum was used.

There is no identified unsupported line within the selected theorem. Exactly one first open original arrow remains: static exclusion or exact admissible realization for an arbitrary unchanged coefficient-one-plane pair, without imposing this radial seed, axisymmetry, or finite-field nodal family.

Terminal verdict: CHECKPOINT.
