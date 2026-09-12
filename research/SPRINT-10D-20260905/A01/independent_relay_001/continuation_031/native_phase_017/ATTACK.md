# Actual second-order test and the nonlinear physical equation

This is downstream AUTHOR RESEARCH, outside req1 and its eventual verdict. In particular, finite numerical second-order residuals below are not an all-mode nonexistence theorem. S/P are the standalone first-order candidate; every phase017 version and failure remains retained.

## Exact second-order equations on this physical base

Use the actual full first field W from P at a compatible u_*,chi_*. Work after multiplication by e^(-i chi_*), so gamma_a=gamma Z, gamma_b=B. If a C2 real radial pair has
rho_R(t)=R+t h_R+t^2 g_R/2+o(t^2),
U(t)=U0+t W+t^2 V/2+o(t^2),
then differentiating the WHOLE trace gives
V_R+gamma_R g_R=C_R,
C_R=-2h_R partial_r W_R-h_R^2 partial_r^2 U0_R
    =-2h_R partial_r W_R+(2/R)gamma_R h_R^2.             (C2)
The last identity uses the full Helmholtz equation on the sphere: the trace U0 and all its angular derivatives are zero, so U0''=-2U0'/R. All quantities here are full fields, not leading multipoles.

For a globally entire second incident derivative q2, set f2=q2(b)-E q2(a). The outgoing response gives
A(u_*)g_a=Im(conjugate(B)[f2+E C_a-C_b])/gamma.         (R2)
The same A as P occurs, but the load is the ACTUAL quadratic field expression. In particular, choosing the fixed affine incidence q_t=(1-t)q0+t p sets q2=f2=0. It is not justified to assume this load vanishes or lies in the complete real-wall range simply because the first derivative does.

## The redundant row is a physical flux identity, not a discarded source

For any globally entire q2, f2_0=f2_3=0 exactly, since those radial modes are resonant at the two spheres. Let angle brackets be average over the unit sphere. The unnormalized row-zero numerator in (R2) is
J0=Im<conjugate(B)(E C_a-C_b)>
  =-b^(-2) Im<conjugate(Z) C_a>-Im<conjugate(B) C_b>
  =(a^2/b^2) Im<conjugate(gamma_a) C_a>
       -Im<conjugate(gamma_b) C_b>.
The first equality after J0 uses M_(0,3)=1/7, alpha E0=beta E3=-1/b^2, and no truncation. Because W_R=-gamma_R h_R and h_R is real,
Im(conjugate(gamma_R) C_R)=2 Im(conjugate(W_R) partial_r W_R).
Green's identity for the ACTUAL Helmholtz field W throughout a<r<b gives
b^2 Im<conjugate(W_b) W_b'>-a^2 Im<conjugate(W_a) W_a'>=0.
Therefore J0=0 exactly. This uses the real normal-derivative sources and full Cauchy data; it does not remove them by zero extension or identify buried fields. It is an application of the already known moving-shell flux mechanism, not a new general flux theorem.

## Executed full-field finite test

The exploratory script c2.py uses 300-digit standard-library Decimal arithmetic, actual spherical Hankel DtN multipliers H_l'(R)/H_l(R), exact Legendre recurrences and all products of the retained fields. It retains the minus-U0 part of W:
e^(-i chi)W=e^(-i chi)p+Out_a[-gamma Z h_a-e^(-i chi)p(a)]-U0_tilde.
Thus W'_R includes -gamma_R. Omitting that term would change the prescribed field; it is not omitted here.

The script first locates a finite N80 compatibility zero near
u=.08661461084066872888599316730861424571,
cos chi=.80619653263467334946, sin chi=-.59164782663999541563.
This numerical location does not redefine the exact IVT u_* in P or establish uniqueness of a root. It then recomputes h and the true quadratic formulas at N160 and N200. Conversion between Legendre and monomial bases is used only for polynomial products, with 300-digit precision; every finite high-head/high-tail contribution is retained through the product degree. The outer velocity is obtained by cubic polynomial division; its residual and imaginary coefficients are explicitly recorded. No division at a presumed nonzero real critical point occurs (the base has no such point).

Both runs give second compatibility defects approximately
(-5.1551636117180682715e22, +1.8691297720792849106e22).
The row-zero residual is about 7.2e-55, consistent with the exact flux identity and the approximate root. The inner first velocity has maximum coefficient about 2.50e15, whereas the outer one has maximum about 1.13e4. These are genuine ill-conditioning diagnostics, not evidence of nonexistence or a zero radius of continuation.

The first failed line of the naive continuation is therefore the unproved assertion that the two remaining R2 compatibility functionals vanish for fixed affine incidence. The numerical test strongly opposes it, but an interval enclosure of the actual root, quadratic products and infinite normalized forcing would be needed to upgrade this to exact nonexistence. The first-order certificate does NOT certify these new quadratic numbers. C2.json and C2_ROOT.json preserve all digits, finite sizes, residuals and scope.

## Executed coupled repairs, with their scope distinguished

c2repair.py tests genuine globally entire incident controls e^(i chi)j_l(r)P_l(mu), and i times these, for l=1,2,4. Their mismatch is exactly Herglotz-regular radial mismatch j_l(b)-E_l j_l(a); this is not an arbitrary boundary load. The two REAL l=2 and l=4 controls have a computed compatibility determinant about .001258561903202012. They cancel the two computed quadratic defects with q2 coefficients approximately
-1.2424388201607025e23, -1.3753582541609718e24.
Both the column determinant and these quadratic values remain exploratory, not independently certified. For any exact version of this repair, a candidate endpoint-preserving incidence is
q_t=(1-t)q0+t p+[t^2(1-t)/2]e^(i chi)(c2 j_2 P_2+c4 j_4 P_4).    (I)
It is globally entire for every t, has q'_0=p-q0, has the required q''_0, and is EXACTLY p at t=1. Its first field remains the one in S/P. Those facts about the incident formula do not prove that either wall or equality of far fields exists for any t!=0.

A different tested repair lets u(t),chi(t) vary in the base incidence inside (1-t)q_base(u(t),chi(t))+t p. It changes the first field to W+u'(0)partial_u U0+chi'(0)iU0, although it leaves first wall velocities unchanged. At a rank-one compatibility zero the corresponding quadratic columns are 2partial_u[C(u)v] and 2C(u)v_perp, where v=(cos chi,sin chi). This follows by differentiating the full first-order phase constraint, including B and Z, and comparing with the C2 terms -2h_R partial_r(partial_u U0) and -2i h_R gamma_R. The finite determinant is about -1.0198664e7, with very large compensating gauge derivatives. This is expressly NOT the original prescribed first field. It is retained as an alternative coupled repair, not silently substituted for (I).

## Actual nonzero-parameter problem and attempted analytic inverse

For (I), let rho_a(t),rho_b(t) be unknown real smooth radial graphs near a,b, and let S_a[rho_a,q_t] be the genuine outgoing solution of the Dirichlet scattering problem on the inner obstacle. This automatically imposes the whole inner trace and keeps incidence globally entire. The remaining complex function is
F_t(mu)=[q_t+S_a[rho_a,q_t]](rho_b(t,mu) theta),  mu=theta_z.       (N)
The required equation is F_t=0 on the WHOLE real sphere, with both real graphs admissible, not merely its first N coefficients. If it holds, restricting the same outgoing field to the outer exterior gives exact same auxiliary data for two actual obstacles. Reaching t=1 is a further global question; the formula alone does not transport the walls there.

The attempted route was to use the inverse in P to solve (N) by analytic Newton iteration, with the two entire controls removing the two finite compatibility rows and the flux identity handling the dependent row. At the spherical base, normalization divides by E_(n)~(a/b)^n; multiplication/conjugation has a finite real polynomial structure and a superfactorially small backward part. For each fixed quadratic order, the actual fields in P are entire in mu, their products are entire, and multiplying coefficients by (b/a)^n preserves that property. This explains why no finite-order source-domain obstruction follows merely from exponential radial amplification. It does not prove convergence of the nonlinear iteration.

The carrying estimate needed at a nonzero parameter is different. Evaluation of an outgoing series on rho_b(mu), and the inner scattering solution on rho_a, involve variable radial arguments and the actual complex continuation domains of both walls and their normal phases. The base norm proof controls Bcal(u) on coefficients at two constant radii only. It does not bound the inverse of the derivative of (N) on its actual residual. For a fixed multipole source-radius norm, evaluating at a deformed complex wall can consume angular analyticity; the output width and input width differ by the radial gap. Choosing two analytic widths whose difference is log(b/a) accounts for the base inverse, but leaves the nonzero wall-dependent evaluation/inverse estimates unproved. A Cauchy estimate for each separate radius with a shrinking parameter interval cannot supply one nonzero parameter for every required domain. Conversely, this failed estimate is not evidence that the actual residual is outside its domain.

No replacement by an arbitrary analytic load, a bounded-shell eigenfield, a scalar auxiliary incidence, or an exterior singularity was made in this test. The linear full-field solution and the quadratic residual were actually constructed. The selected incident formula (I) already enforces global entireness and the eventual plane endpoint; the missing part is a genuine nonlinear real-wall/outgoing solution of (N). Proving suitable estimates on moving complex contours or constructing another coupled solution would be substantive. Repeating formal jets or increasing a cutoff would not discharge that implication.

## Dependency and acceptance boundary

All displayed C2/flux identities are complete author derivations on the explicit base, supported by the full W in P, not covered by req1. The new numerical C2 and repair calculations are finite evidence only. No new carrying nonlinear theorem is accepted here. The old M47/M48 finite-order and endpoint-preserving-incidence mechanisms are antecedents for the type of repair; this application tests the new actual first field and is not counted as another general finite-order theorem. The standalone contribution submitted for fresh verification is S/P's full range classification and repaired first direction.

Exactly one first open physical arrow at this checkpoint: obtain a nonzero-parameter solution of (N), or a justified coupled replacement preserving the actual first field, with real complete zero walls, globally entire incidence and a common nonzero outgoing field. The original coefficient-one-plane endpoint remains downstream. Neither the first-order positive result nor the finite quadratic repair completes the original Goal.
