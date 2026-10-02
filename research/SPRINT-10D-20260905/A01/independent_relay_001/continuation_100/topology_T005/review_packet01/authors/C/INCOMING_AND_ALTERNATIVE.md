# Full incoming-field countertest and a tested alternative homotopy

AUTHOR_RESEARCH. The incident fields below are exact entire Helmholtz fields at the fixed frequency. Except for the supplied seed, no associated exact double-wall geometry is asserted. The complete physical equation, range obligations and a concrete failure of uniform recentering are included.

## 1. An explicit false-bound counterexample

Normalize k=1,d=e3 and write `J_l=j_l(r)P_l(mu)`, `psi_l=(2l+1)!! J_l`. In the exact C095 local space `||sum b_l psi_l||_L=sum |b_l|L^l`, the plane coefficients are

`p=sum_{l>=0}(2l+1)i^l J_l=sum_{l>=0} i^l/(2l-1)!! psi_l`,

with (-1)!!=1. To derive the coefficient, project exp(ir mu) onto P_l and use Rodrigues' formula with l integrations by parts; its power series is `int_-1^1 exp(ir mu)P_l(mu)dmu=2 i^l j_l(r)`. Factorial bounds give normal convergence on every fixed complex ball, so all fixed derivatives and the original field are recovered.

Define the exact partial sums p_N through degree N. Their smooth Herglotz densities are

`a_N(omega)=(1/(4pi)) sum_{l=0}^N(2l+1)P_l(d.omega)`.

Indeed integration of a plane against each zonal harmonic, using orthogonal spherical projections, gives `H[a_N]=p_N`, where `H[a](x)=int_S2 exp(i omega.x)a(omega)domega`. Orthogonality `int_S2 P_l(d.omega)P_m(d.omega)domega=4pi delta_lm/(2l+1)` yields the exact identity

`||a_N||_2²=(1/(4pi))sum_{l=0}^N(2l+1)=(N+1)²/(4pi)`.

In contrast

`||p_N||_L=sum_{l=0}^N L^l/(2l-1)!! <= S0(L)<infinity`,

because successive positive terms have ratio L/(2l+1), tending to zero. The omitted tail tends to zero, so p_N converges to p in every X_L. More generally `S_j(L)=sum l^j L^l/(2l-1)!!` is finite for every fixed integer j>=0.

Thus no bound on the incoming L2 density norm follows from a bounded local analytic field norm. The plane's distributional incoming density is not, by itself, an obstruction to the local spaces used by C095.

This also has an actual forward-field test, not only an incident-space interpretation. On a fixed ball A=B_a, define

`s_N=-sum_{l=0}^N (2l+1)i^l [j_l(a)/H_l(a)] H_l(r)P_l(mu)`.

Then U_N=p_N+s_N is the actual sound-soft response in r>a, with zero on the whole inner sphere and an outgoing remainder. The full infinite series at N=infinity gives the response to p. At a fixed sphere the outgoing Dirichlet operator is bounded; this follows directly from its nonzero Hankel multipliers, their large-l ratios and the complete spherical expansion, or from the completely read C095 spherical CFIE proof. Since the boundary data converge in every fixed smooth norm, these scattered fields converge in all fixed local smooth exterior norms and their enclosing-sphere Cauchy norms. Thus incoming-density blowup need not cause actual forward-field or fixed-geometry blowup. No second zero wall is claimed for any p_N, and finite sums are not substituted for the endpoint's all-order field.

## 2. Analytic all-order alternative, with exact endpoints

The initial exploratory heat filter is retained in checkpoint001 and SCOPE_CORRECTION_001. To have a two-sided analytic time parameter, use instead

`p_tau=sum_{l>=0}(2l+1)i^l exp(-tau*l)J_l`, `rho=exp(-tau)`.

On every compact complex tau set, its X_L norm and each tau derivative are bounded by some S_j(exp(R)L). Hence p_tau is entire as an X_L-valued function. This is angular coefficient smoothing, not a rescaling of x or k.

For real tau>0, its complete smooth positive Herglotz density is the spherical Poisson kernel

`a_tau(mu)=(1-rho²)/(4pi(1-2rho mu+rho²)^(3/2))`.

To derive it, start with `sum rho^l P_l(mu)=(1-2rho mu+rho²)^(-1/2)`, differentiate in rho, and add the original series. This gives `sum(2l+1)rho^l P_l=(1-rho²)/(1-2rho mu+rho²)^(3/2)`. Its mass is one, and the harmonic identity in §1 proves H[a_tau]=p_tau. Its exact squared L2 norm is

`||a_tau||_2²=(1+rho²)/(4pi(1-rho²)²)`.

This follows by orthogonality and `sum(2l+1)s^l=(1+s)/(1-s)²`. It diverges as tau decreases to zero while the fields converge to p in every X_L.

Fix a small positive epsilon and set

`tau(t)=epsilon t(1-t)`,

`g_t(lambda)=(1-t)q0(lambda)+t p_tau(t)`, 0<=t<=1.

Then g_0=q0 and g_1=p exactly. Also `g'_0=p-q0`, and

`||g_t-[(1-t)q0+t p]||_L <= epsilon t²(1-t) S1(L)`.

Indeed `|exp(-tau*l)-1|<=tau*l` for nonnegative tau. The derivative is

`dot g=p_tau-q0+t tau' partial_tau p_tau+(1-t)partial_lambda q0 dot lambda`.

Its fixed-L norm is uniformly bounded when the displayed parameter speeds are bounded, using S0,S1; higher fixed derivatives are bounded likewise. The original controls remain the exact real Q1,Q2, and their parameter derivatives must still be included when nonzero controls vary. Equality of the initial input derivative does not by itself prove a new selected control loop; it is only a direct comparison of the actual entire inputs.

## 3. The actual complete equation and centered range test

For each actual geometry Phi=(A,B), the equation remains

`Z(Phi,g_t+c.Q(lambda))=0`,

where Z uses the complete outgoing solution of the actual inner material. All original whole-wall, gap, embedding, real-control, analytic-width and normal-zero obligations remain. Along a zero-control exact family, its derivative is the supplied complete equation

`-E(q_A h_A)+q_B h_B+M dot g=0`.

For any centering coordinate z, the complete transformed input is

`(1-t)e^{-iz}q0(lambda;x+z e3)+t e^{-iz}p_tau(t)(x+z e3)+sum c_j e^{-iz}Q_j(lambda;x+z e3)`.

It is not legal to keep p_tau unshifted when centering the geometry. Every translated incident mode and control remains. A new centered inverse must solve this whole equation and the centering condition, including all adjoint compatibility. In particular every nonradiating shell functional annihilates every entire incident variation automatically, while the radiating adjoint remains as in RADIATING_ADJOINT_PAIRING.md. Bounded input norms do not establish that range.

This alternative also retains the lead's endpoint translation degeneration. With K=i-partial_3, the exact J_n coefficient of K p_tau is

`i^(n+1) rho^(n-1)(1-rho)[(n+1)rho-n]`,

with the n=0 cancellation understood as i(1-rho). This follows from the full derivative recurrence in TRANSLATION_GAUGE_CHECK.md. Since 1-rho<=tau and rho stays bounded away from zero for the fixed t interval, the complete coefficients imply `||Kp_tau||_L<=C_L tau`. Therefore

`Kg_t=(1-t)Kq0+t Kp_tau=O(1-t)`

in every fixed X_L. On controlled actual exact states, the same translation identity Jv=-M Kg_t produces a small column. Smoothing the incoming density does not repair this full geometric range issue. At t=1 the exact centered and uncentered ranges coincide by the translation decomposition, without a Fredholm premise; this does not characterize the common range. The endpoint uniqueness/degree scope test also applies unchanged.

## 4. Concrete failure under unbounded recentering

The affine path retains an exact plane part, and `e^{-iz}p(x+z e3)=p(x)` for every real z. Its finite regular q0 part is uniformly bounded on any fixed complex ball for all real z; direct fixed-order radial recurrences give O(1/|z|) for large |z|. The larger-ball coefficient estimate therefore gives uniform X_L bounds. Thus `(1-t)e^{-iz}q0(x+z e3)` tends to zero uniformly for *arbitrary* real z=z(t). Drift alone is no affine input obstruction.

The smoothed-plane part behaves differently. Fix a complex ball |x|<=R. Integrating azimuth first gives

`p_tau(x+z e3)=2pi int_-1^1 e^{iz mu} a_tau(mu) f_x(mu)dmu`,

`f_x(mu)=e^{i mu x3} J0(sqrt((1-mu²)(x1²+x2²)))`.

The last Bessel expression is its entire power series in `(1-mu²)(x1²+x2²)`, so no branch is chosen. Both f_x and its mu derivative are bounded on [-1,1] uniformly for x in the fixed complex ball. The positive a_tau is monotone increasing, has mass `2pi int a_tau=1`, and

`a_tau(1)=(1+rho)/(4pi(1-rho)²) <= C tau^-2` for 0<tau<=1.

One integration by parts in mu consequently yields

`sup_|x|<=R |p_tau(x+z e3)| <= C_R/(|z|tau²)`        (P1)

for real |z|>=1. The boundary terms and total variation of a_tau are bounded by C a_tau(1), and the f_x derivative term by its fixed bound times the density's mass. This supplies every term in the estimate; it is not an unproved stationary-phase approximation.

For completeness, a uniform bound on a larger complex ball controls X_L directly: evaluate a regular axisymmetric Helmholtz series on x=i r theta, r>2L. Its degree-l radial factor is `i^l r^l b_l(r)P_l`, with b_l(r)>=1 by the positive modified radial series. Projection bounds the coefficient b_l(input) by `(2l+1)M/r^l`. Summing `(2l+1)(L/r)^l` gives the required coefficient-norm bound, without dividing by real Bessel zeros. Apply this to (P1) on that larger ball to get the same O(1/(|z|tau²)) estimate in X_L.

Choose the explicit real drift `z(t)=tau(t)^-3` near t=1. Then

`||e^{-iz(t)}p_tau(t)(x+z(t)e3)||_L <= C_L tau(t) -> 0`.

The recentered finite q0 term also tends to zero as above. Therefore the **complete recentered filtered incident tends to zero, not p**, although the uncentered filtered incident tends to p. At the endpoint p itself is invariant under every finite translation; the two limits are not uniform in this unbounded coordinate.

This countertest does not assert that any actual exact wall family realizes the chosen drift. It invalidates only the proposed inference from uniformly bounded uncentered forcing to a gauge-uniform plane endpoint for this alternative. It is a concrete disadvantage relative to the exact affine path, not a new obstruction to that path. If a centered exact family did follow this filtered drift with uniformly bounded forward operators, its total field and normals would tend to zero, so a nondegenerate inverse would require a separate exclusion of this scenario.

## 5. Researched boundary and reproducibility

The smoothing alternative is mathematically well defined, full-order and has the right fixed-coordinate endpoint. It neither supplies centered full-range compatibility nor avoids translation degeneration; it also lacks the affine path's robustness under unbounded recentering. It is therefore not recommended as a claimed repair based solely on incoming regularity.

The first open arrow remains exact real full-range solvability, with the necessary analytic and geometric estimates, for an actual selected solution family. These incident calculations do not produce such a family. All claims can be reproduced from the stated convergent series, Legendre orthogonality, one integration by parts and the exact derivative recurrence. No field sampling, MFS, optimization, finite-mode certification or numerical tail claim appears here.
