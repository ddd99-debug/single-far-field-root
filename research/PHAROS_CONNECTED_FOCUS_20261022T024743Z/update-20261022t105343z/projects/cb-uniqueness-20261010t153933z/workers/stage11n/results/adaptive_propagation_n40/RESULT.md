# N40 bounded adaptive-propagation challenge

execution_backend: PHAROS. **AUTHOR_UNVERIFIED. No gate.**

Outcome: the adaptive method improves the supplied exponent but still
fails the required comparison. This bounded combination should be parked.
The complete changed argument is in THEOREM_AND_PROOF.md; it does not
defer the propagation, adjoint, pairing or output-width steps to a gate.

Keep the same legal actual D, analytic observation body B, prescribed
coefficient-one plane, gap g_*, collar parameters b<=g_*/8 and
0<a<=b/6, incoming surface source on Sigma_a, and complete target pairing
on Sigma_{2a}. The actual target remains

    z=-T-Q sigma_0,
    sigma_0=P_rad delta/||delta||_2^2,
    delta=Im(conjugate(Q) Lambda_B^-T),
    Z=U_B-U_D-E_B^+(Q sigma_0) on G_B.

The scalar-dependent N39 budget remains

    A=C_0[A_B+A_D+P_rad A_D^3/||delta||_2^2],
    M_a<=C_I(a) A^(1-theta(a)) e^theta(a),
    theta(a)=log(2b/(b+3a))/log 2,
    e=||z||_{H^{1/2}(Sigma)}.

N39's target estimate is an unverified estimate being screened. The
negative result holds even granting it. Accepted A36 fact
3079f11ab880c409 pays the exact scalar identity; accepted
710f3a7e2925744b supplies only the fixed complete exterior inverse.

The adaptive construction first uses clearance-based radii through a
fixed compact core, then normal Whitney balls with small radius
(t-a)/4 and outer radius 3(t-a)/4. Their clearances halve from b-a to a,
with one final fractional step. A complete net of Sigma_{2a} and its
whole collar is retained. The unchanged weak-conormal conversion and
fixed core give beta_0=2^(-n_0-1), where n_0 is an explicitly selected
finite path/clearance step bound independent of a. Set

    alpha_*=log(6/5)/log 3,
    J=floor(log_2((b-a)/a)),
    q_f=2^J a/(b-a),
    alpha(q)=log(3/(4-3q))/log 3.

The proved coefficient is

    beta_ad(a)=beta_0 alpha_*^J alpha(q_f),
    mu_ad(a)=1/beta_ad(a)-1.

It yields the full R2B31 kind of finite-accuracy estimate:

    ||E_D^+g-Z||_{X_{m,a/256}}<=epsilon M_a,
    ||g||_{H^{m+2}}<=C_m(a) epsilon^(-mu_ad(a)) M_a,
    Im integral conjugate(q_D)g=0,

with smooth compact patch controls. All trace, complete-cover, inverse,
derivative, smoothing and complex-tube constants are retained before
residual smallness. The positive width a/256 is fixed for each chosen a.

Writing p_ad=log(1/alpha_*)/log 2>1, the explicit lower certificate is

    beta_ad(a)>=beta_0 alpha_*[a/(b-a)]^p_ad.

This changes the dependence of the coefficient from exponential to a
power of the collar depth. It does not bound the whole prefactor by a
power. The decisive upper comparison is

    beta_ad(a)<=a/[2(b-a)]<=3a/(5b)
       <2a/(b log 2)<=1-theta(a).

Thus the requested strict inequality fails for every allowed a. The
absolute-error control certificate has residual exponent

    1-(1-theta(a))/beta_ad(a)<0.

There is also a more general reason within this mechanism. For a
three-ball step, let d_j be distance from its center to the actual
source wall Sigma_a, r_j the small radius, R_j<=d_j the outer radius,
and sigma_j a middle radius containing the next small ball. Then

    alpha_j=log(R_j/sigma_j)/log(R_j/r_j)
       <=(d_{j+1}-r_{j+1})/(d_j-r_j).

The proof uses only the convex chord bound for log(R/x), the
1-Lipschitz property of boundary distance, and actual ball containment.
The ratio telescopes. The retained inner-wall seed has
d_0-r_0>g_*/2; a final ball covering a point of Sigma_{2a} has
d_J-r_J<=a. Including the initial exponent at most 1/2 gives

    beta_chain<a/g_*<1-theta(a).

The result permits detours, arbitrary changes of all ball ratios,
off-surface endpoints, and finite-cover norm aggregation. Its scope is
the product certificate from these specified three-ball operations.
It is not an optimal-control lower bound or a claim that all
quantitative continuation methods fail.

No actual near-root family or small scalar price is assumed or supplied.
The physical realization and high-order nonlinear budgets remain separate.
R019's reviewed joint source/width/inverse/degree mechanism keeps its
original scope. No new source family, Carleman route, geometry, actor,
verification gate, external message or automatic successor is started.

Route worth continuing: **no**, for the N39 interpolation combined with
this retained adjoint and containment-based adaptive interior ball-chain
mechanism. Recommended action: retain the precise negative certificate
for the main review and end this bounded route.
