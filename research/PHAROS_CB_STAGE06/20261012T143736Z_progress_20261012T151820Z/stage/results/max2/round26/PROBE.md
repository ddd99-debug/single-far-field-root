# X26 working proof: full spatial cap-to-wall estimate

AUTHOR / UNVERIFIED. This is one complete candidate with its source-consumer
obstruction. No fact_submit is authorized. All assertions below are
internal steps of this one candidate, not new verified premises.

## 1. Fixed physical and geometric entrance

Use accepted fact 24e75b775030b033 only at its printed actual entrance:
fixed k>0 and d, p=exp(ik d.x), two original complete sound-soft obstacles,
equal complete far fields, equality on the unbounded common exterior E,
the exact analytic circle profiles with their actual material/fluid sides,
no other wall in the collar, and the actual lower-transverse-jet hypothesis.
The common field has a nonzero analytic germ and vanishes at least to the
printed n>=3 along the intersection circle. No common radius for other
fields is claimed. The short-arc obstruction itself is not used to prove
this estimate and is not being repeated.

Write R_c for the circle radius, kappa=1/R_c, z=X+iY,
F(s)=s+i a_1 s^4, z=F(s), s=rho exp(i phi). The original physical chart is

    x=o+(R_c-X)e_r(theta)+Y a_axis.

Let lambda=|F'(s)|>0 and H=R_c-Re F(s)>0. The EXACT Euclidean metric is

    lambda^2 d rho^2+lambda^2 rho^2 d phi^2+H^2 d theta^2,
    dx=lambda^2 H rho d rho d phi d theta.

Both coefficients are independent of theta. The first wall is the real
s axis. The second wall is exactly

    s_2(theta,t)=F^{-1}(exp(i alpha)[t+i a_2 t^4+i g(theta)t^5]),
    g(theta)=epsilon cos(r theta), D=a_2-eta a_1<0,
    eta=cos(3alpha), alpha in {pi/3,2pi/3}.

To check the only asymptotic geometry used in the sign argument, inversion
of F gives F^{-1}(z)=z-i a_1 z^4+O(z^7). Substitution into the EXACT second
wall gives

    s_2(theta,t)=exp(i alpha)[t+i D t^4+i g(theta)t^5+O(t^7)].

Here exp(3i alpha)=eta is real; this is precisely where D, rather than
a_2-a_1 for both angles, appears. For t=tau u, u>0, factoring tau gives
tau exp(i alpha)[u+i tau D u^4+i g(theta)u^5+O(u^7)]. Its modulus is
rho=u+O(u^7), with a strictly positive derivative for small u. Therefore
one can solve uniquely for u(theta,rho). All remainders and their needed
derivatives are uniform around the compact theta circle.

For t of sign tau in {+1,-1}, write its polar graph as
phi=beta_tau(theta,rho), using a continuous unwrapped angle. Local
inversion gives, with smooth uniform remainders,

    beta_tau=alpha+(1-tau)pi/2+tau D rho^3+g(theta)rho^4+O(rho^6),
    partial_rho beta_tau=3 tau D rho^2+4g(theta)rho^3+O(rho^5).

Hence tau partial_rho beta_tau <= (3D/2)rho^2 for a sufficiently small
positive collar. The full beta_tau, not this expansion, is used below.

The actual two own-fluid sides select one adjacent angular interval
I(theta,rho) between a ray of the first wall and one branch of the second.
It has length at most L<pi after shrinking. Require the full theta-circle
sector to lie in E. Put Omega_s={0<rho<s, phi in I(theta,rho), theta in T},
and first integrate over Omega_(delta,s) with delta>0. The first and
second original wall pieces, and BOTH caps rho=delta,s, form its complete
boundary. No other original wall occurs there.

This choice covers all four possible adjacent sectors. The branch sign
tau and the actual side sign sigma are not freely reassigned physical
data: the given original fluid sides determine them. Each first-wall ray
is constant (0, pi or 2pi in an unwrapped angle), while beta_tau is the
adjacent second-wall endpoint. Its outward angular sign is sigma tau.
The local estimates below actually require only this geometry, the
Helmholtz equation, both zero wall traces, and a vanishing inner-cap limit.
The accepted actual entrance supplies these for the one physical field
under its full printed assumptions. No assertion that every smooth X
pair has this chart is made.

## 2. Actual normals and the selected multiplier

In the original orthonormal frame E_X=-e_r, E_Y=a_axis, E_theta=e_theta,
set f_i(theta,t)=a_i t^4+1_(i=2)g(theta)t^5 and
varphi_i=w_i.(X,Y)-f_i(theta,v_i.(X,Y)). On wall i,

    grad varphi_i=w_i-(partial_t f_i)v_i
                     -(partial_theta f_i/H)E_theta.

The outward integration normal is the appropriate actual sign of this
vector divided by its full length. This includes the angular tilt of
wall 2. Set sigma=+1 when its fluid side is varphi_2<0 and sigma=-1 when
the side is varphi_2>0. In the conformal polar orthonormal frame,

    N_tau=[(beta_rho/lambda)^2+(1/(lambda rho))^2
                                      +(beta_theta/H)^2]^(1/2),
    n_2=(sigma tau/N_tau)[-(beta_rho/lambda)e_rho
                          +(1/(lambda rho))e_phi
                          -(beta_theta/H)e_theta].

Choose V=-sigma rho partial_rho and constant a_sigma=1 if sigma=+1,
a_sigma=4 if sigma=-1. The first-wall weight is EXACTLY V.n_1=0.
The second-wall weight is

    V.n_2=tau rho beta_rho/N_tau
          =tau lambda rho^2 beta_rho/S_tau<0,
    S_tau=[1+rho^2 beta_rho^2+lambda^2 rho^2 beta_theta^2/H^2]^(1/2).

Thus -V.n_2 >= [3|D|lambda_min/(2 S_max)]rho^4. With
dS_2=lambda H S_tau d rho d theta, the exact pressure is

    P_s=integral_wall2 (-V.n_2)|partial_n2 U|^2 dS_2
       =integral [-tau lambda^2 H rho^2 beta_rho]|partial_n2 U|^2
                                                        d rho d theta.

No component of the normal derivative is deleted.
In particular, differentiating the actual zero trace on wall 2 gives
U_rho=-beta_rho U_phi and U_theta=-beta_theta U_phi there, whence

    |partial_n2 U|^2=N_tau^2 |U_phi|^2.

The beta_theta contribution in this expression is retained. Replacing it
by a meridian normal derivative would change the pressure in the estimate.

## 3. Exact bulk and its coercivity

For the real stress tensor T=2 Re(grad U tensor grad conjugate(U))
-(|grad U|^2-k^2|U|^2)I and current

    J=T V+a_sigma Re(conjugate(U)grad U),

differentiate using (Delta+k^2)U=0. The divergence is

    B=[2 sym(DV)-(div V)I+a_sigma I]:Re(grad U tensor grad conjugate(U))
      +k^2(div V-a_sigma)|U|^2.

Set G=F'(s)s, c=Re(1+sF''(s)/F'(s)), B_0=Re G/H. The full Euclidean
strain of V has meridian eigenvalues -sigma c and angular eigenvalue
sigma B_0; it has no symmetric mixed entries. Consequently

    B=(a_sigma-sigma B_0)(|U_X|^2+|U_Y|^2)
      +(a_sigma+2sigma c+sigma B_0)H^(-2)|U_theta|^2
      +k^2(-2sigma c+sigma B_0-a_sigma)|U|^2.             (1)

This is exact in the physical circular metric. Choose the collar so that
3/4<=c<=5/4 and |B_0|<=1/4. For BOTH actual side choices,

    B >= (3/4)|grad U|^2-(15/4)k^2|U|^2.

Here is a direct strain check. In the physical complex meridian z, the
vector V has complex component -sigma G(F^{-1}(z)). Its complex derivative
is -sigma(1+sF''/F'), whose real symmetric differential is -sigma c I_2.
In the angular direction, E_theta(V)=-(V_X/H)E_theta because
E_theta(E_X)=-E_theta/H. Since V_X=-sigma Re G, its angular strain is
sigma B_0. There are no symmetric meridian/angular cross entries. This
computes the full three-dimensional strain; it is not a two-dimensional
PDE approximation. The exact Laplacian in these coordinates is

    Delta U=(lambda^2 H rho)^(-1)
       [partial_rho(H rho U_rho)+partial_phi((H/rho)U_phi)]
           +H^(-2)U_theta_theta.

The coordinate change is theta-independent. All theta dependence of the
second wall remains in its exact boundary graph and full normal; no
theta-dependent flattening with unpaid mixed terms is performed.

At fixed (theta,rho), the function U vanishes at both endpoints of I.
The one-dimensional Dirichlet Poincare inequality, followed by comparison
of the actual metric weights, yields

    integral_Omega_s |U|^2 <= C_P s^2 integral_Omega_s |grad U|^2,
    C_P=(H_max/H_min)lambda_max^2(L/pi)^2.

For completeness, on an interval of length ell the sine expansion of a
zero-endpoint complex function gives integral |f|^2 <= (ell/pi)^2
integral |f'|^2, since every sine frequency is at least pi/ell. At fixed
(theta,rho), compare the largest weight H lambda^2 rho on the left with
the smallest weight H/rho multiplying |U_phi|^2 in the gradient energy.
The ratio is at most (H_max/H_min)lambda_max^2 rho^2. Integrating gives
the displayed C_P bound. The moving endpoints need no differentiation for
this estimate, so beta_theta has not been suppressed.

Shrinking once more so k^2 C_P s^2<=1/15 gives

    integral_Omega_s B >= (1/2)integral_Omega_s |grad U|^2.       (2)

All constants are geometric constants of this one fixed small domain;
there is no claim about arbitrary formal seeds or an inverse continuation.

## 4. Complete cap and the actual-field estimate

On Sigma_s={rho=s}, let n=e_rho, q_s=partial_n U and grad_C U be the full
two-dimensional cap gradient, with both phi and theta components. Since
V=-sigma lambda s n, its COMPLETE outward cap flux is

    C(s)=integral_Sigma_s [-sigma lambda s
                     (|q_s|^2-|grad_C U|^2+k^2|U|^2)
                       +a_sigma Re(conjugate(U)q_s)]dS.       (3)

The inner cap contributes -C(delta). The first wall contributes zero,
and the second contributes -P_(delta,s). Thus

    C(s)-C(delta)-P_(delta,s)=integral_Omega_(delta,s) B.        (4)

The accepted actual analytic entrance gives U=O(rho^n), grad U=O(rho^(n-1))
uniformly around the circle. Therefore C(delta)=O(delta^(2n))->0; this is
an actual-field limit, not arbitrary Cauchy propagation. Equations (2)-(4)
give the first desired restriction

    C(s) >= P_s+(1/2)integral_Omega_s |grad U|^2.              (5)

It is strict for the nonzero actual germ. The second-wall pressure has
the explicit positive rho^4 weight above. Every original wall and cap
term is accounted for.

For sigma=+1, Young's inequality in (3), then the cap Dirichlet Poincare
inequality, improve (5) to

    P_s+(1/2)integral_Omega_s |grad U|^2
       +(1/2)integral_Sigma_s lambda s |q_s|^2
    <= (1+C_cap/2)integral_Sigma_s lambda s |grad_C U|^2,       (6)
    C_cap=(H_max/H_min)(L/pi)^2.

For sigma=-1, the corresponding full-cap inequality is

    P_s+(1/2)integral_Omega_s |grad U|^2
       +integral_Sigma_s lambda s |grad_C U|^2
    <= integral_Sigma_s [2 lambda s |q_s|^2
                +(k^2 lambda s+4/(lambda s))|U|^2].          (7)

These are estimates of the SAME actual compatible field. They make no
linearity, closure or bounded-propagator assertion for an actual-data set.

To check the cap constants, use dS=lambda H s dphi dtheta. For sigma=+1,
Re(conjugate(U)q_s) <= (lambda s/2)|q_s|^2+|U|^2/(2lambda s).
The remaining mass term in (3) has favorable sign. Moreover,

    integral_Sigma_s |U|^2/(lambda s)=integral H|U|^2
       <= C_cap integral H|U_phi|^2
       <= C_cap integral_Sigma_s lambda s |grad_C U|^2.

For sigma=-1, the precise Young bound is
4 Re(conjugate(U)q_s) <= lambda s |q_s|^2+4|U|^2/(lambda s).
Substitution gives (7), including its retained value trace. At fixed
delta>0 the domain is piecewise smooth with transverse boundary edges,
so the divergence theorem has exactly the displayed face fluxes. The
only collapsed boundary is the inner cap already estimated explicitly.

## 5. Source consumer and first missing step

Extend V smoothly in physical space from this local tube to -(x-o)
outside a ball containing the obstacles, and keep a=a_sigma constant.
Apply the stress identity separately to each ACTUAL own exterior G_j,
cut off by an enclosing sphere. All complete original wall terms remain:

    Q_R-integral_Gamma_j (V.nu_j)|q_j|^2=integral_G_j^R B_j,
    Q_R=integral_S_R [R(|grad_S u|^2-|t|^2-k^2|u|^2)
                                         +a Re(conjugate(u)t)],
    t=Lambda_out u+b_p.

Here nu_j is material-outward and U_j is used throughout its own fluid;
only the sphere data and the local E sector are common. In particular,
this formula never equates hidden-fluid restrictions of U_1 and U_2.
All sphere traces are smooth; no multiplication of rough abstract traces
is needed. With Lambda=Lambda_out, the functional is explicitly

    Q_R=R integral (|grad_S u|^2-|Lambda u|^2-k^2|u|^2)
          +a Re integral conjugate(u)Lambda u
          -2R Re integral (Lambda u)conjugate(b_p)
          -R integral |b_p|^2+a Re integral conjugate(u)b_p.    (8)

Every integral in (8) is on S_R. In particular its source cross term is
not inferred to vanish for an axial incident wave. This candidate uses
a virial current rather than a rotation; its non-Killing defect is the
full volume density B already displayed, including the cutoff region.

There is a smooth extension of V: its physical meridian expression
-sigma F'(F^{-1}(z))F^{-1}(z) is regular at rho=0, and a smooth cutoff
inside a slightly larger tube joins it to -(x-o). This changes neither
field nor wall. Write

    W_j=integral_Gamma_j (V.nu_j)|q_j|^2,
    D_j(R,s)=integral_(G_j intersect B_R) minus Omega_s B_j+W_j-P_s.

The first integral in D_j is over the set difference, not a difference
of fields. Subtraction of the local identity (4), after delta->0, from
the complete own-exterior identity gives EXACTLY

    Q_R=C(s)+D_j(R,s).                                      (9)

For j=2, W_2 contains the local wall pressure P_s and the remaining
complete original wall. For j=1, its local first-wall part is zero and
the retained -P_s comes from the second original wall as an interior
interface of G_1. U_1 is valid on both sides of that interface inside
its own fluid; U_2 is never substituted in hidden regions. A source
contradiction would need D_j(R,s)>=0 or another quantitative lower bound
strong enough to force Q_R>=0. The local estimate proves neither.

That sign is not available. Directly on the original p+s,

    Q_R=-(8 pi/3)k^2 R^3+O(R^2)<0,

where the O(R^2) includes the complete incident-response and outgoing
terms. Moreover, in the region where V=-(x-o),

    B_j=(a+1)|grad U_j|^2-(a+3)k^2|U_j|^2
       =-2k^2+O(1/|x-o|).

Thus the direct nonnegative-bulk transfer candidate fails on the SAME
actual source, independently of the local wall estimate. A renormalized
or differently signed exterior consumer would require another proved
restriction; none is asserted here. This is a precise remaining defect,
not a physical counterexample or a no-go theorem for all multipliers.

Here is the complete large-sphere calculation used in this test. The
plane has partial_R p=ik(d.omega)p and
|grad_S p|^2=k^2[1-(d.omega)^2], so its exact contribution is
-2k^2 R^3 integral_S2 (d.omega)^2=-(8pi/3)k^2 R^3; its a term has zero
real part. The actual outgoing response and its gradient are O(1/R)
uniformly. These bounds can be obtained directly by representing s_j
outside one fixed enclosing sphere S_0 as

    s_j(x)=integral_S_0 [s_j(y)partial_ny Phi_k(x-y)
                              -Phi_k(x-y)partial_ny s_j(y)]dS_y,
    Phi_k(z)=exp(ik|z|)/(4pi|z|),

and differentiating in x; the fixed smooth densities and kernels give
the bounds. Thus the virial quadratic of the outgoing response is O(R),
the entire cross term is O(R^2), and the scalar a term is at most O(R).
The original p+s, not p alone, is used in the conclusion. The same bounds
give the pointwise exterior bulk -2k^2+O(1/R). In particular no choice of
constant a repairs this leading sign: the a-dependent terms cancel on
the original unit plane. Since W_j and P_s are fixed compact integrals,
D_j(R,s)=-(8pi/3)k^2R^3+O(R^2). This is the explicit unabsorbed quantity.

## 6. Actual leading-jet test: shrinking the collar does not close the gap

This check uses the leading jet of the SAME actual analytic germ; it
neither selects a new seed nor assumes that a formal seed is realizable.
Let q be its least nonzero transverse order. Multiplication by the
accepted conjugating factor and the map F, tangent to the identity,
preserve that order. The lowest-order PDE makes this homogeneous term
meridian harmonic. Its zero trace on the straightened first ray removes
the cosine harmonic, and the second tangent ray requires sin(q alpha)=0.
Consequently q is a positive multiple of 3 and

    U(theta,rho,phi)=rho^q A(theta)sin(q phi)+O(rho^(q+1)),

where A is a smooth nonzero periodic coefficient of this actual field.
The signs of the ray and an overall scalar are included in A. Let ell_0
be the limiting opening, alpha or pi-alpha, and let
||A||^2=integral_T |A(theta)|^2 dtheta. Direct integration of this fixed
jet gives

    E_s:=integral_Omega_s |grad U|^2
      =R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    C(s)=a_sigma R_c (q ell_0/2)||A||^2 s^(2q)+O(s^(2q+1)),
    P_s=[3|D|R_c q^2/(2q+3)]||A||^2
                                  s^(2q+3)+O(s^(2q+4)).      (10)

Indeed the leading meridian gradient has squared norm
q^2 rho^(2q-2)|A|^2; the leading cap radial/tangential stress difference
integrates cos(2q phi) to zero between adjacent nodal rays. The remaining
a_sigma term integrates sin^2(q phi) to ell_0/2. On wall 2 the leading
normal derivative has magnitude q rho^(q-1)|A|, while
-V.n_2=3|D|rho^4+O(rho^5) and dS_2=R_c(1+O(rho))d rho dtheta.
These observations give every coefficient in (10).

In particular,

    P_s/E_s=[6|D|q/((2q+3)ell_0)]s^3+O(s^4),
    C(s)/E_s -> a_sigma>0.                                 (11)

The coercive estimate has a strictly positive leading cap-energy term,
while its wall-pressure information first enters three radial orders
later. Thus neither sending s to zero nor merely tightening the inner-cap
limit turns (5) into field vanishing. The strict angular slope is retained
in the entrance but supplies no additional inequality in this proof.
Using it to remove the leading energy or control the complete defect in
(9) is an unpaid further step, not an inferred consequence of (10).

## Status after the internal audit

New relative to the baseline: the explicit wall-adapted multiplier, its
actual two normal weights, complete circular-metric positive bulk, and
the same-field inequalities (5)-(7). The source transfer is unresolved;
its naive sign version has the actual far-exterior obstruction above.
The two orientation signs, exact circular strain, pressure measure,
inner-cap limit, both cap Young inequalities, source expansion, complete
own-wall complement formula and actual leading-jet scaling have been
checked directly by the author. This is not independent/native acceptance.
General N/X/CB/SC remain OPEN. Calls=0, helpers=0, computation=0.
