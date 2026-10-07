# Complete exact scoped verification, actual-residual strengthening

Execution requirements: gpt-6-astra / local ultra, one verifier without helpers.
Effective backend routing remains UNVERIFIED without independent attestation.
This is an authorized POST_REVEAL whole-chain scoped request, not original A/B.
Check all supplied frozen dependencies, all A items 1-4, and new item 5 together.
Do not rely on prior verifier acceptance. Pay particular attention to whether
item 5 uses a genuine physical initial residual, why its high coefficients do
not vanish, whether every finite iterate exists, and why its exact affine root
still does not solve the inner real-boundary or pure-incidence gates. All material
proofs are supplied, with the final theorem last. Any error or gap is failure.
Preserve the actual run_id and provenance in the response when available.

# Complete selected frozen-B scoped audit request

Execution requirements: use gpt-6-astra / local ultra; effective backend routing
is UNVERIFIED unless independently evidenced. This request is authorized
POST_REVEAL scoped verification. It does not ask for the original A/B theorem.
Verify all exact statements and their actual proofs below, including the C7/C8/C9
prerequisites embedded in C10, the C12/C13 scopes, and author-only purity chain.
Keep namespace labels local to their frozen sections when they repeat. Treat any
gap as failure. Public primary references may be checked. Report actual run_id
and execution provenance if available. Do not infer a terminal theorem from a pass.

## Frozen C10_flat_family_v1 exact scoped statement

With the explicit constants and parametrizations in the accompanying complete proof, the following scoped theorem and hostile construction hold.

Fix the original k>0 and d in S^2. There are epsilon>0, smooth real parameter functions v(t), theta(t), and two smooth-parameter families of distinct strictly nested admissible real analytic obstacles D_a(t),D_b(t), |t|<epsilon, based at the transverse degree-0/3 seed, with the following property. Under the same exact mixed incidence

I_t(x)=(1-t) exp(i theta(t)) q_(0,v(t))(kx)+t exp(i k x dot d),

their actual physical sound-soft far-field patterns A_a(t),A_b(t) satisfy, for every N,m>=0,

||A_a(t)-A_b(t)||_(C^m(S^2)) <= C_(N,m) |t|^N.

The difference is smooth and all of its parameter derivatives at zero vanish. The two boundary families realize all of the formal jets from the preceding theorem; their first graph coefficients are not both zero. For nonzero t, dividing the fields by t yields the same flat estimate (with different constants) for incidence exp(i k x dot d)+(1-t)exp(i theta(t))q_(0,v(t))(kx)/t.

No equality of far fields at any nonzero t is asserted. The finite auxiliary incident part has not been eliminated. This is neither terminal alternative A nor B.

The complete proof also establishes that the auxiliary full-composition equation u(t,z-u(t,z))=t exp(z), u(0,z)=0, has unique entire-coefficient formal jets with identity derivative, divergent parameter series, and no exact entire solution for any fixed nonzero t. Its smooth cutoff realization has a flat but nonzero residual. This hostile example is not a scattering model.


## Frozen C12_phase_geometry_v1 exact scoped statement

Fix the original k>0 and d in S^2. The following two scoped results hold, with normalized wavenumber1 formulas and their exact dilation to the original k supplied in the proof.

(1) A physical coefficient-one plane-scattering family of balls translated along d has scattered traces on a fixed enclosing centered sphere that depend analytically on the translation parameter in every C^m norm. Every Taylor coefficient at zero is entire in centered angular mu and extends as an outgoing coefficient field to every positive centered radius. For every nonzero sufficiently small translation, the exact angular trace is not entire. The balls remain admissible. They are not asserted to have equal far fields.

(2) For the exact outgoing spherical Dirichlet-to-Neumann map T_r and any complex polynomial g(mu) nonzero on the real sphere, C_g h=Im(T_r(g h)/g), initially for real smooth axisymmetric h, extends boundedly on real L2 and each fixed Sobolev space with no positive derivative loss. If a Helmholtz seed vanishes on that sphere with radial derivative g and a first total perturbation q+w (q regular, w outgoing) has trace -g h, then the real second-displacement change Htilde=H-2h Re(T_r(g h)/g)-2h²/r transforms its second-order boundary equation exactly into V2+g Htilde+2h Q_r q-2i g h C_g h=0, where Q_r q=partial_r q-T_r q. Its displayed phase source has the stated order-zero product bounds. The same formula applies at each of two seed spheres and leaves their linearized elimination unchanged.

The real change of H contains an order-one operator; no integrated coordinate transformation, nonlinear inverse, exact nonzero-parameter pair, pure-plane continuation, or terminal A/B is claimed.


## Frozen C13_phase_chart_obstruction_v1 exact scoped statement

For the explicit degree-zero/degree-three annular seed with any fixed real amplitude v and unit complex phase, normalized radii $a=-\pi+\sqrt{\pi^2+P}$, $b=a+2\pi$, $P=(-15+\sqrt{160\pi^2-375})/4$, and its exact dilation to the originally fixed k>0,d, the following scoped conclusions hold.

1. On sufficiently small fixed finite complex radial and angular field neighborhoods, the two real boundary equations have unique real analytic radial roots. The roots and the two remaining imaginary phase residuals depend real analytically on the field, with no angular-domain loss in the root construction. For actual Helmholtz fields on the moving annulus, vanishing of a fixed codimension-one projection of the phase residuals is equivalent to their full vanishing. The candidate graphs are positive, strictly nested, and bound admissible real analytic obstacles. Any given incident/outgoing decomposition is unchanged.

2. For any sufficiently smooth normal motion of a physical zero-Dirichlet boundary with nonvanishing complex normal derivative g, normal speed h, and surface Jacobian J, put $q=\partial_t I$, $Qq=\partial_\nu q-Tq$, $B_g h=\operatorname{Re}(T(gh)/g)$, $C_g h=\operatorname{Im}(T(gh)/g)$, $\mathcal H=\operatorname{div}_\Gamma\nu$, and $m=h|g|^2J$, where T is the instantaneous outgoing Dirichlet-to-Neumann map. With material dots and $V_2=\partial_t^2U$ the Eulerian second derivative, the exact identities are $\dot g=Qq-T(gh)-\mathcal Hgh$, $\dot J=\mathcal HhJ$, $\dot\theta=\operatorname{Im}(Qq/g)-C_g h$, $\dot m/(|g|^2J)=\dot h-2h B_g h-\mathcal Hh^2+2h\operatorname{Re}(Qq/g)$, and $V_2+g\dot m/(|g|^2J)+2igh\dot\theta=0$. At a sphere this identifies the quadratic real displacement change with an actual material density. These identities are conditional on a smooth physical family and do not assert its existence.

3. In the real-root chart at the seed, the actual outgoing zero-incident variations $E_a(-g_a h)$ in rotated coordinates (physical variations $\gamma E_a(-g_a h)$), for real polynomial h, have zero inner phase derivative and outer phase derivative Lh=-Im P(g_a h)+beta Y Re P(g_a h). Use $\|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2$ in the normalized orthonormal Legendre basis. For every real spectral norm pair $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$ with $\tau-\sigma<\log(b/a)$, this operator is compact and has real polynomial unit input sequences with output tending to zero, even after imposing arbitrarily many fixed finite scalar gauges. Consequently finite control columns and bounded invertible coordinate changes cannot yield a bounded left inverse, and a differentiable nonlinear inverse with bounded derivative in those norms is impossible whenever the corresponding nonlinear map is defined and differentiable there. This includes every fixed finite Sobolev loss at equal exponential weights.

These conclusions establish an actual local geometric reduction and an exact physical obstruction to finite-loss coupled inversion. They do not exclude inversion in more singular or geometry-dependent analytic spaces, do not integrate the formal or smooth-flat annular family into an exact nonlinear equal-data family, do not eliminate the auxiliary incident modes, and do not resolve terminal alternative A or B.



At wavenumber1, with the far-field convention $u^s(r\omega)=e^{ir}A(\omega)/r+O(r^{-2})$, the prescribed coefficient-one plane produces far-field patterns for balls of radii a,b whose normalized $L^2(S^2)$ distance is greater than1. Consequently a neighborhood of this pair in the topology of smooth radial graphs has pure-plane far-field distance greater than1/2. At the original k, these bounds become1/k and1/(2k) in the corresponding convention.




In a sufficiently small fixed smooth-graph neighborhood of the seed balls there is a constant eta>0 such that a pair with equal physical far fields for incidence $p_d+q$ must satisfy $\|q\|_{C^1(\overline B_R)}\geq\eta$, where R contains all the obstacles and q is any Helmholtz incident field regular on a neighborhood of that ball. The same assertion with a smaller eta holds for far-field differences tending to zero.




Suppose there is a sequence of admissible pairs $(D_{1,n},D_{2,n})$, all in a fixed ball, with the following properties. For j=1,2, their boundaries converge by C1 diffeomorphisms to smooth boundaries of admissible domains $D_{j,*}$; the diffeomorphisms extend to the exterior truncated at a common outer sphere and converge to the identity there. The symmetric-difference volumes have a positive lower bound. Let q_n solve Helmholtz on a neighborhood of the containing ball with $\|q_n\|_{C^1}\to0$. If

\[
 \|A_{D_{1,n}}(p_d+q_n)-A_{D_{2,n}}(p_d+q_n)\|_{L^2(S^2)}\to0,
\]

then the two limit domains are distinct admissible obstacles with exactly equal full complex far fields for the original coefficient-one plane. These hypotheses would therefore prove terminal alternative B. They have not been established by the annular construction.




For the actual C10 incident homotopy, after restoring the plane coefficient to one, the auxiliary incident term obeys the exact bound

\[
 \|q_t\|_{C^1(\overline B_R)}\geq |q_t(0)|
          =\frac{|1-t|}{a|t|},\qquad t\ne0,
\]

for every containing ball centered at the seed center, regardless of the real amplitude v(t) and unit phase. Thus no subsequence with t tending to zero can satisfy the small-auxiliary-incidence hypothesis in the compactness proposition. This is an author-derived direct consequence of the checked seed decomposition, not a separately submitted verifier theorem.



# Joint A scoped research statement (not original alternative A or B)

Fix k>0 and the original direction d. In dimensionless coordinates y=kx,
let a,b,rho,kappa be the exact degree-0/3 annular constants from frozen C7:

P=(-15+sqrt(160*pi^2-375))/4,
a=-pi+sqrt(pi^2+P), b=a+2*pi, rho=a/b, eta=log(b/a),
kappa=-rho/Re(h_3(b)/h_3(a)).

Use the real normalized zonal basis psi_l=sqrt(2l+1)P_l(omega.d) and the
complex or real sequence Hilbert spaces H^s_sigma with squared norm
sum_(l>=0) (1+l)^(2s) exp(2*sigma*l)|f_l|^2. Let M multiply by P_3,
D_R,D_I be the real and imaginary diagonal parts of h_l(b)/h_l(a), and

L_v=D_I-kappa*v^2*M*D_I*M+v*(D_R*M+kappa*M*D_R).

The following statements are asserted together with their full scoped proofs.

1. For every s in R, sigma>=0 and v>0, L_v:H^s_sigma(real) ->
   H^s_(sigma+eta)(real) is bounded Fredholm of index -3. At C8's transverse
   amplitude v_* it has zero kernel. Let h_* be the entire solution of
   L_(v_*) h_*=F(v_*,theta_*), where
   T_l=i^l sqrt(2l+1)[j_l(b)-h_l(b)j_l(a)/h_l(a)] and
   F(v,theta)=cos(theta)(Im T+kappa*v*M Re T)
                +sin(theta)(-Re T+kappa*v*M Im T).
   Define c_v=(partial_v L_v)h_*-partial_v F and
   c_theta=-partial_theta F at (v_*,theta_*).
   Then (h,alpha,beta) -> L_(v_*)h+alpha*c_v+beta*c_theta is a bounded
   isomorphism H^s_sigma(real) x R^2 -> {g in H^s_(sigma+eta)(real):g_0=0}.
   Constants may depend on s,sigma and the fixed seed. This is a seed
   linear theorem; no moving-geometry inverse estimate follows from it.

2. For any 0<A<B let P_(A,B) be the exact outgoing Dirichlet trace transfer
   between centered spheres A/k and B/k. It is an isomorphism
   H^s_sigma -> H^s_(sigma+log(B/A)). For the reference a,b and nearby
   A,B, put D=P_(A,B)P_(a,b)^(-1), initially on finite sequences, and
   delta=log((A/B)/(a/b)). Its diagonal multiplier satisfies
   d_l=exp((l+1)*delta)(1+o(1)). If delta>0, D and I-D are unbounded on
   every fixed H^s_tau. If delta<0, D is compact and there is no uniform
   bound ||(I-D)g||<=q||g|| with q<1, even for resolved finite polynomials.
   On degrees <=N any such q bound implies
   (N+1)*delta <= log(1+q)+o(1) when delta>0, and
   (N+1)*(-delta) <= -log(1-q)+o(1) when delta<0.
   Here the o(1) is uniform for A,B in a fixed sufficiently small compact
   neighborhood of a,b; the inequalities apply also to varying A_N,B_N.
   In contrast, for real analytic positive radii A(t),B(t) near a,b, put
   eta(t)=log(B(t)/A(t)). After the explicit output identification
   J_t g=(exp(eta(t)*l)g_l)_l from H^s_(sigma+eta(t)) to H^s_sigma,
   J_t P_(A(t),B(t)) and its inverse are bounded operator-valued analytic
   functions of t on a fixed neighborhood. This is a geometry-dependent
   inverse for the diagonal physical block only.

3. Let A(t)=a(1+t), B=b. There is a C-infinity curve r(t) in the Frechet
   space of entire angular functions, flat at t=0 in every H^s_sigma,
   consisting of at most one polynomial harmonic at each nonzero t, such
   that the exact outgoing trace-correction equation
   F_t(f)=P_(A(t),b)f-r(t)=0 has an entire-angular solution f_*(t) which is
   also C-infinity and flat at zero, but the correction using the fixed
   seed inverse fails as follows. At t_n=1/n (n>=10) the nonzero residual
   is supported in degree n^2, and

   ||(I-P_(A(t_n),b)P_(a,b)^(-1))r(t_n)|| / ||r(t_n)||
       >= 2^(n-1)-1.

   The ratio holds in every H^s_sigma. Starting at f=0, undamped Richardson
   correction f <- f+P_(a,b)^(-1)(r-P_(A(t),b)f) therefore diverges at
   each t_n. A spectral cutoff that contains that degree gives the same
   divergence. The residual and all correction fields are exact outgoing
   Helmholtz trace data, not a finite-mode approximation to an asserted
   obstacle collision. The two spheres stay smooth, bounded, strictly
   nested and have connected exteriors. Their radii tend to the frozen
   seed radii as t_n->0. This refutes a fixed-seed correction estimate even
   under flatness in every finite angular width; it does not refute a
   geometry-adapted inverse or the actual C10 residual-specific mechanism.

4. R1–R4 and the analytic-scale addendum hold with their stated scopes:
   sharp diagonal width, fixed-finite-domain flatness of C10's explicit
   approximate traces (including a proved Legendre coefficient bound),
   the diagonal flat-data range counterexample, and the actual-derivative
   Banach correction identity and sufficient convergence criterion. The
   compact right-inverse obstruction requires the full augmented reduced
   derivative to be compact into its actual infinite-dimensional output.
   Repeated full positive width loss cannot preserve positive limiting
   width from a finite initial width. No all-width/nonzero-parameter
   exchange is justified.

5. In addition, the following literal physical residual assertion holds.

Use the same fixed k,d and annular seed constants a,b,v_*,gamma as C7/C8.
Let q_0 be the finite entire incident part of
gamma(f_0+i v_* f_3 P_3). Put lambda(t)=exp(-1/t^2) for t!=0 and lambda(0)=0,
A(t)=a(1+lambda(t)), and I_t(x)=(1-lambda(t))q_0(kx)+lambda(t)p_d(x).
For sufficiently small real t define the genuine physical total field
U_t=U_(B_(A(t)/k),I_t), and its literal outer trace
r(t)=U_t|_(|x|=b/k), pulled back by x=(b/k)omega.

Then r(t) is an entire-angular C-infinity curve flat at zero in every H^s_sigma.
It is nonzero at each nonzero t, and every degree l>=7 is nonzero. The inner
and outer balls remain distinct smooth admissible strictly nested obstacles.
For each fixed nonzero small t, apply the fixed seed transfer correction to
the actual outer residual, using the exact affine outgoing error equation

F_t(f)=r(t)+P_(A(t),b)f,
f_0=0,
f_(m+1)=f_m-P_(a,b)^(-1)F_t(f_m).

Every finite iterate is an entire-angular trace and gives an actual outgoing
Helmholtz correction in the inner sphere exterior. Nevertheless
||F_t(f_m)||_(H^s_sigma)->infinity as m->infinity, for every fixed real s,sigma.
The same holds for any fixed spectral cutoff sufficiently large (depending
on t). The correctly geometry-adapted inverse gives a smooth entire-flat
exact solution f_*=-P_(A(t),b)^(-1)r(t) of the affine outer equation.

At every fixed A>a sufficiently near a, the same divergence holds when r is
the literal coefficient-one pure-plane residual U_(B_(A/k),p_d)|_(b/k),
without any flatness claim for that pure-plane residual.

The conclusion is a residual-specific obstruction to this fixed-seed
outgoing correction substep. It is not divergence of every coupled shape
scheme. A nonzero correction changes the inner Dirichlet trace and still
requires a real inner-boundary repair. The exact affine root alone is not
an obstacle collision. The incidence here is the explicit mixed incidence
I_t, not the terminal coefficient-one plane; restoring its plane coefficient
gives the same auxiliary floor already checked in the audit.
The spherical family used here is explicitly specified and is not C10's
realized radial-graph curve. The flat reparameterization is a hostile test
of the correction, not new evidence toward a terminal collision.

The tested failure in item 3 is an auxiliary physical trace-correction
problem with freely specified boundary error. It is not the physical
coefficient-one pure-plane map R_p(D_-,Gamma_+) and does not establish either
original terminal alternative. Its use in the campaign is to exclude this
specific correction strategy unless further residual-specific structure is
proved. E1 still needs auxiliary-free global continuation; E2 still needs
vanishing auxiliary incidence and two distinct admissible smooth limits.
