# C105 Author A: finite-parameter regularity of the actual selected section

Author proof candidate, 2026-10-03. RH_MODE=RETHLAS_ONLY. History-aware bounded
AUTHOR A, requested gpt-6-astra/ultra, backend UNKNOWN. This document does not
assert a simple seed root, a zero-control branch, G1 completion, G2, or CB/SC.
It upgrades the parameter regularity of the specified actual C095 iteration.
No review or verification service has been called by this role.

## Definitions and frozen dependency scope

All quantities below have the normalized wavenumber k=1 and axis e3. Write
p(x)=exp(i x3); its endpoint coefficient remains one. The auxiliary input is
g(t,u,chi)=(1-t)q0(u,chi)+t p, v=1/10, zeta=u+i v, and u in [.08,.09].
The seed and controls are EXACTLY those of C095 `infinite_inverse.tex`:

    T*=(-15+sqrt(160 pi^2-375))/4,
    a=-pi+sqrt(pi^2+T*), b=a+2pi, qbar=a/b,
    H_l^+=j_l+i y_l, H_l^-=j_l-i y_l, E_l=H_l^+(b)/H_l^+(a),
    gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2 E_3),
    q0=e^(i chi)[-i H_0^+(a)j0-i zeta H_3^+(a)j3 P3],
    Q_j=e^(i chi)gamma zeta j_j P_j/[alpha v(j_j(b)-E_j j_j(a))], j=1,2.

The regular products j_l(r)P_l(x3/r) are their entire solid-mode series.
Both control denominators are nonzero: their numerators in the Wronskian
formula are phi1(b)=(b-a)/(a^2 b^2) and
phi2(b)=3(b-a)(3+ab)/(a^3 b^3). All source coefficients and all their finite
parameter derivatives are thus bounded on each fixed central complex compact.

Let E_H be the Banach space of meridian maps holomorphic on
A_H={exp(-H)<|w|<exp(H)}, with twelve bounded logarithmic derivatives on its
closure. Its real subspace is Phi(conj w)=conj Phi(w). Let

    ||f||_(tau,s)^2=sum_(l>=0) exp(2 tau l)(l+1)^(2s)|f_l|^2

in the normalized Y_l0 basis. Put p*=1/4. The equivalent unnormalized
Legendre norm has exponent -1/2 in its squared polynomial weight.

Choose exactly the complete C095 small neighborhood, including a compact
positive modulus interval I, an X_L complex-input compact with positive
margin, and widths

    H_n=H_0-8 sum_(j<n) delta_j, delta_j=delta0 2^(-j-1),
    H_infty=H_0-8delta0>max_(Q in I)log(1/Q)+sigma*>0.

The real state is S=(Phi,Q,c), with the local incident
q=g+sum c_j Q_j. A is the material bounded by X_Q, B that bounded by X_1.
They are strictly nested ball-like materials; both complete exteriors are
connected. The actual field is U=q+w, w=P_A[-q|A], where P_A is the entire
outgoing exterior Dirichlet solver. In particular the B traces of this field
are in the true exterior of A. Only w is outgoing. The meridian embedding is

    M_r=[Phi(r e^(i theta))-Phi(r e^(-i theta))]/(2 i r sin theta),
    Z_r=[Phi(r e^(i theta))+Phi(r e^(-i theta))]/2,
    J_r=Phi'(r e^(i theta))Phi'(r e^(-i theta)),
    X_r(omega)=(r M_r omega1,r M_r omega2,Z_r).

The divided difference at the axes is its derivative value. The physical
surface density is r^2 M_r sqrt(J_r), and normal derivative is
(r sqrt(J_r))^-1 partial_s, s=log r. All square roots use the branch near
the positive seed factors. Individual complex zeros of the physical normal
are never used as denominators.

The following exact previous results, not their verdict labels, are reused.
Their complete proofs and finite data are staged in the files named below.

1. `infinite_inverse.tex`, an:complete-tail, an:linfty-inverse,
   an:hilbert-inverse, an:augmented-base: the COMPLETE normalized seed high
   matrix B(u), including all backward entries, is uniformly invertible on
   A_sigma^(1/4), uniformly when sigma ranges in a compact positive interval.
   The augmented nonconstant map (h,d)->P>=1(Ah-d1P1-d2P2) is an isomorphism
   A_sigma^(1/4) x R^2 -> P>=1 A_(sigma+log(1/qbar))^(1/4).
   Its inputs are the original directed finite preconditioner inequalities
   ||I-P B||_infty<.288140, ||P||<5.623, the complete tail bound <.035965,
   and the stated nonzero row denominators. The old certificate is used at
   precisely this scope and is not replayed or promoted to new root data.
2. `analytic_foundations.tex`, an:variational, an:rotation, an:propagation:
   the physical exterior conormal is holomorphic in a sufficiently small
   complex C2 geometry ball, H^(1/2)->H^(-1/2), through its actual variational
   inverse with full outgoing spherical DtN. The normalized full transfer

       K^+=Q^-N M_1^(1/2) E^+ Q^-1/2 M_Q^-1/2

   is a bounded isomorphism on A_sigma^(1/4). Here N Y_l0=l Y_l0; the inverse
   and bounds hold in the complete space. The same proof at polynomial
   order p*+4, using the corrected conormal signature below, supplies actual
   normal factors at order p*+3. The underlying Green equation is

       y=Df-G(V_Phi y)+Z[(B_Phi-B0)y(0)],
       V_Phi=e^(2s)(J-b^2)+(J/M^2-1)/(4(1-mu^2)),
       B_Phi=1/2+M_s/(2M)+M_1^-1/2 Lambda_X1 M_1^-1/2.

   Its perturbation norm is <1/2 on the increasing-width space, and its
   gluing condition is the actual outgoing normal condition. It is not a
   shell Dirichlet inverse or a finite harmonic transfer.
3. `analytic_foundations.tex`, an:leibniz, an:normal-bounds, an:real-inverse,
   with `revision/ERRATUM_1364.md` and `appendices/editorial_scope.tex`:
   for r=0,4 ONLY, the conormal difference maps A_tau^(r+1/4) to
   A_tau^(r-3/4) with O(geometry) bound. The differentiated input is retained.
   The actual phase-normal factors a,b have order p*+3 bounds at inner/outer
   widths. R b is uniformly close to alpha on the entire complex ellipse,
   not just the real sphere. The complete augmented deformed inverse is a
   real isomorphism after normalization

       D_n(Q,u)=(Q/qbar)^(n+1)D_n(u), high physical row n+3, n>=0,

   and unchanged low coordinates 1,2. Its proof transports ALL output
   multipliers through Q^N and uses the complete seed inverse by Neumann
   perturbation; no comparison of Q^n and qbar^n in one fixed unnormalized
   space is allowed.
4. `analytic_foundations.tex`, an:conformal-correction, an:complex-Q,
   an:iteration, an:loop-proof: the specified REAL selected sequence starts
   at (bw,qbar,0), recomputes the actual inner field and all normal data at
   every step, and satisfies

       e_(n+1)<=C delta_n^-40 e_n^2,
       ||Phi_(n+1)-Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
       |Q_(n+1)-Q_n|+|c_(n+1)-c_n|<=C e_n,
       e_n<=A^-1 2^-40n eta^(2^n), eta=A e0<1/2.

   These estimates retain the complete tangential transport term and the
   actual shell flux with true surface area. Their scope is the actual real
   sequence. They provide uniform continuous limits, not a parameter
   differentiability premise. The loss 15 comes from strip conversion
   (power 2), Laurent summation (power 1), then twelve Cauchy derivatives on
   a smaller annulus. The quadratic loss 40 bounds the true Taylor remainder
   (power 32), tangential term (power 10), and nonzero weighted flux scalar.

No C104 lower-cost theorem is needed as a premise. Its lower-cost scope is
preserved and does not supply an upper bound for this proof.

## Lemma 1: legal real-analytic complexification of the complete correction

### Statement

At each real state in the preceding fixed small neighborhood, use plus and
minus exterior families on the SAME complexified geometry and modulus.
The actual reflected projection, controls, normals, and augmented operator
then have holomorphic extensions on a state neighborhood with angular margin.
Reflection does not require conjugating any moving complex parameter.

### Proof

Complexify the real Banach coordinates (Phi,Q,c,t,u,chi). For the finite
incidences define q^+ by the displayed source formula, and q^- by conjugating
its fixed coefficients and replacing exp(i chi) by exp(-i chi), zeta by
zeta^-=u-i v, p by exp(-i x3), while retaining the SAME Q,c,t,u,chi and Phi.
The minus Hankel function is H_l^-; its incoming exterior solution is the
coefficient-reflected companion of the plus outgoing one on real states.
Continue both holomorphically from their real formulas. The real-coefficient
complexification rule is Q#=Q, u#=u, c#=c, Phi#=Phi; it is not complex
conjugation on the new parameter domain. The independent pair consists of
the two field slots, not two independent physical wall displacements.

The incoming variational solver is obtained by replacing the outgoing outer
DtN with its coefficient conjugate on the real sphere and continuing it.
The real seed inverse exists by the same flux uniqueness proof with reversed
sign of imaginary flux. Its near-sphere Neumann proof is identical in norm.
The incoming radial Green kernels use H_l^- in place of H_l^+; real-axis
nonvanishing follows from the Wronskian, finitely many complex low-degree
denominators stay nonzero near I, and the full high-degree asymptotics have
the same absolute bounds. Thus all plus/minus proofs have common constants.
This is a formal analytic companion; no incoming physical scattered field
is substituted for w in the actual real solution.

Let F^+=exp(-i chi)Tr_B U^+, a^+=exp(-i chi)partial_nuA U^+,
b^+=exp(-i chi)partial_nuB U^+, and use exp(+i chi) for the minus slots.
For any pair f=(f^+,f^-), define

    R f=(zeta^+ f^--zeta^- f^+)/(2 i v),
    S f=(f^+-f^-)/(2 i v),
    b_R=R b, b_S=S b, m=b_S/b_R,
    J_b f=[(1+m zeta^-)f^+-(1+m zeta^+)f^-]/(2 i v).

On the real slice these are EXACTLY the original reflected R,S,J_b.
At the seed b_R=alpha; the order p*+3 multiplier estimates keep b_R-alpha
small in multiplier norm on the full relevant ellipse. Its reciprocal is
the uniformly convergent geometric series about alpha. This proves a
holomorphic reciprocal without requiring either b^+ or b^- to be nonzero.

All physical geometric factors are bilinear analytic expressions, including
the surface density r^2 M sqrt J and normal factor (r sqrt J)^-1. The apparent
pole quotients in M and K are removable on fixed disks around the axes, as
proved by the symmetric divided-difference expansion; the disks have a
uniform margin because the inner angular width is positive. This uses the
same twelve geometric derivatives and corrected r=0,4 estimates, not the
false higher-order estimate with undifferentiated input.

For a scalar complex h (the complexification of ONE real h), the two slots
of E(a h) are E^+(a^+ h) and E^-(a^- h). The augmented map is

    L_*(h,d)=P>=1[c0 J_b(E^+(a^+h),E^-(a^-h))
                         -sum_j d_j c0 J_b(F_j^+,F_j^-)],
    c0=v alpha/gamma.

Both control slots are the actual mismatch of their entire plus/minus
sources. This formula is complex linear in (h,d), holomorphic in the state,
and restricts to the real projected map. All reflected terms have now been
specified. In particular no unmentioned conjugate of Q occurs. QED.

## Lemma 2: the full one-step map has a polynomial-radius complex neighborhood

### Statement

Fix an actual real selected state at width H and a sufficiently small
0<delta<1, with H-8delta still in the fixed positive-width interval. Denote
the COMPLETE selected update by T_delta. There are uniform constants c,C>0,
independent of the iterate number, such that T_delta has a holomorphic
extension from a state ball of radius c delta, measured in E_H and the
finite coordinates, into E_(H-8delta) and those coordinates. On that ball,

    ||T_delta||<=C delta^-15,
    ||D T_delta||<=C delta^-16

after reducing its radius by a fixed factor for the second bound. The
correction on the real slice is exactly the original selected correction.

### Proof: fixed spaces and complex-Q margin

Let Q_c be the real reference modulus, D_c=log(1/Q_c), and choose

    T_c=H-2delta, sigma=T_c-D_c.

This is an auxiliary evaluation width; the selected iteration's actual
H_n and its original real sequence are not changed. Uniform positivity
of sigma follows from the original H_infty margin, after reducing the
allowed upper bound on delta if necessary (finitely many initial steps
can equivalently use a fixed smaller margin).

Choose one logarithm branch near I and take
|log(Q/Q_c)|<delta/8. Put T(Q)=sigma+Re log(1/Q). Then

    H-17delta/8<T(Q)<H-15delta/8.

Consequently all embeddings required for the outgoing and incoming Green
problems have a spare angular margin of at least delta from the given
E_H geometry. Inputs are always measured in the FIXED space A_sigma^p*.
Neither the external parameter disk nor the output exponential weight is
silently fixed at qbar.

For each sign, parameterize the complex radial segment by
s(x)=(1-x)log Q, 0<=x<=1, and conjugate its trace by Q^(-x N). The Green
equation is on the fixed Banach space C([0,1],A_sigma^p*). The forward
exponential cancels exactly; the reverse factor is
exp[-2l Re(s(x')-s(x))]<=1 in its ordered region. The reflected radial
product has no larger absolute bound. The perturbation operator remains
<1/2 in a fixed sufficiently small complex geometry/source neighborhood.
At order p*+4 the same statement follows from the corrected r=4 conormal
estimate, with a radial derivative losing ONE polynomial order, not
fifteen additional geometric derivatives. Thus K^+,K^-, the actual normals,
and all finite control responses are uniformly bounded on these widths.

The holomorphic claims can be established directly in operator norm:
finite harmonic matrix coefficients are holomorphic, the displayed norms
are locally uniform on the complex state ball, and scalar Cauchy formulas
on finite vectors give the operator-norm Cauchy remainder by density.
The variational inverse already has this property. For the Green Neumann
inverse the uniform <1/2 series preserves it. Source compositions use only
the fixed larger X_L compact and its positive margin, so their bounds are
uniform as well. No estimate for an actual obstacle with complex coordinates
as a physical object is asserted.

### Proof: full normalized reflected operator

Write d_n(u)=D_n(u)/qbar^(n+1). On the real compact interval d_n and d_n^-1
are bounded uniformly in n: this is precisely the seed denominator and
full-tail proof. These bounds extend to a fixed complex u-neighborhood.
For the finitely many head entries D_n is fixed at u=0; in the tail it is
linear in u and its relative u coefficient is uniformly bounded by the
complete radial ratio estimate. Thus no new unbounded degree factor is
introduced by this dependence. Normalization of output row l=n+3 is

    f_(n+3)/D_n(Q,u)=Q^2 d_n(u)^-1 (Q^-N f)_(n+3).

The remaining shift by three degrees is bounded on the entire fixed
weighted space; the two low coordinates are unchanged. This is the actual
normalizer used for both operator and right-hand side.

The exact transfers factor in the order

    E^+-=M_1^-1/2 Q^N K^+- Q^1/2 M_Q^1/2.

If m_out is any complete output multiplier at width T(Q), then
Q^-N m_out Q^N is bounded on A_sigma^p* with the same norm: multiplication
by Q^N identifies A_sigma with A_(sigma+log(1/|Q|)), up to degreewise phases
of modulus one. The same identity applies separately to EVERY coefficient
in the displayed J_b formula. Inner multipliers are at sigma. Hence the
FULL normalized augmented operator L_tilde, including its minus transfer,
outer reciprocal, source/control responses and low rows, has norm <=C on
the stated complex state ball. Its normalized right-hand side
b_tilde=N_(Q,u)P>=1 c0 J_b F has norm <=C as well. The q_b terms are
bounded at T(Q) by the controlled source compositions; the E q_a terms
use the exact normalized transfers. This handles the whole forcing, not
only its homogeneous high part.

The reference real operator L_tilde,c has inverse norm <=C0 uniformly
by the complete real deformed inverse at width sigma. Applying Cauchy's
formula to the bounded operator on a state ball of radius c0 delta gives

    ||L_tilde(S)-L_tilde(S_c)||<=C1 delta^-1 ||S-S_c||.

The finite parameters are included in S for this estimate. Choose the
radius c delta so that C0 C1 c<1/2. Then

    L_tilde(S)^-1=[I+L_tilde,c^-1(L_tilde(S)-L_tilde,c)]^-1 L_tilde,c^-1

is holomorphic and has norm <=2C0. This is the required complete inverse
estimate. It is not inferred from the normalized spherical multiplier
alone. The two slots, every angular degree, and all back-coupling remain.

Solve y=(h_A,d)=L_tilde^-1 b_tilde and recover

    h_B=-R(F+sum d_j F_j-E(a h_A))/b_R.

Their norms are uniformly bounded in A_sigma, R^2, and A_T(Q), respectively.
At a REAL state the original solution from the larger width belongs to
these smaller spaces and solves the identical normalized equations.
Uniqueness of the complete smaller-width augmented inverse identifies it
with this solution, including both control increments. The real h_B and
the Laurent coefficients below are therefore identical to the original
selected update. This observation, not a choice of a different section,
justifies the auxiliary width.

### Proof: exact conformal reconstruction and powers of delta

Set g_A=h_A/(Q sqrt J_Q), g_B=h_B/sqrt J_1, with even complex Fourier
coefficients A_n,B_n; evenness in theta survives the complexification.
Define the SAME complete Laurent formulas

    dQ=Q(A0-B0), f0=B0,
    f_n=2(B_n-Q^n A_n)/(1-Q^(2n)),
    f_-n=2(Q^n A_n-Q^(2n)B_n)/(1-Q^(2n)), n>=1,
    Xi(w)=w Phi'(w) sum_(n in Z) f_n w^n.

All denominators have lower bound 1-sup|Q|^2>0. Converting the harmonic
norms to Fourier coefficients on strips smaller by delta costs at most
C delta^-2. The exact absolute identity
|Q|^n exp[-(sigma-delta)n]=exp[-(T(Q)-delta)n]
controls BOTH Laurent directions. Summation on A_(T(Q)-2delta) costs
one further delta^-1. Multiplication by w Phi' is bounded there. Taking
twelve Cauchy derivatives on A_(T(Q)-3delta) costs delta^-12, giving

    ||Xi||_(12,T(Q)-3delta)<=C delta^-15,
    |dQ|+|d|<=C.

There is no demand for a thirteenth derivative of Phi at its original
boundary. Since T(Q)-3delta>H-6delta>H-8delta, the required target norm is
bounded by the same expression. Adding Xi,dQ,d to the state gives the
claimed size bound. One more Cauchy estimate on the state ball of radius
c delta gives ||D T_delta||<=C delta^-16. Changes of parameter u,chi,t
are carried by identity components. All constants depend only on the
fixed old neighborhood, width interval and source compact.

The proof needed no small residual on complex iterates, no complex flux
inequality and no common complex external parameter radius. QED.

## Lemma 3: inverse derivatives and finite-composition radii

### Statement

Every finite actual iterate S_n(theta) is real analytic locally in theta.
There are uniform constants C0,C1>0 on every compact real subcylinder of
(-t0,t0) x (.08,.09) x S1, and local complex radii r_n satisfying

    r_n>=C0 exp[-C1(n+1)^2],

on which S_n extends holomorphically with uniformly bounded size in E_Hn
and its finite coordinates. Consequently, with Delta_n=S_(n+1)-S_n and
values restricted to the FIXED Banach space E_Hinfty x C^3,

    sup ||D^4 Delta_n||<=C exp[C(n+1)^2].                 (A1)

### Proof

The normalized inverse derivatives are not omitted. If L y=b, they are

    y_i=L^-1(b_i-L_i y),
    y_ij=L^-1(b_ij-L_ij y-L_i y_j-L_j y_i),
    (L^-1)_i=-L^-1 L_i L^-1,
    (L^-1)_ij=L^-1 L_j L^-1 L_i L^-1
              +L^-1 L_i L^-1 L_j L^-1-L^-1 L_ij L^-1.

All L derivatives include variable D_n(Q,u), both normal factors, reflected
projection, controls, source compositions, full transfer and true Jacobians.
These identities follow by differentiating L L^-1=I; alternatively the
same terms arise by differentiating the Neumann series. Lemma 2 bounds
them through the holomorphic COMPLETE inverse, not only the forward PDE.
For example fixed-state derivatives of order j of that inverse cost at
most C_j delta^-j on its proved ball. Products with the Laurent map give
the one-step Lipschitz bound used below.

Enlarge the finite state by theta, which the update leaves unchanged.
The initial state (bw,qbar,0;theta) is affine and has a uniform analytic
Lipschitz constant B0>=1. At stage j put L_j=max(2,C delta_j^-16), and let
a_j=c delta_j be a radius on which the full step and its derivative bound
hold. Reduce c once so the doubled ball is in Lemma 2's domain. For a
fixed real center theta_c, choose

    r_n=(c delta_n)/(4 B0 product_(j<n)L_j).

If |theta-theta_c|<r_n, induction and the mean-value integral bound for
holomorphic maps give, at every j<=n,

    ||S_j(theta)-S_j(theta_c)||_(H_j)
       <=B0(product_(i<j)L_i)|theta-theta_c|<=a_j/4.

Indeed delta_n<=delta_j and each omitted L_i>=2. Thus every preceding
map is evaluated inside its actual proved complex ball. The iteration
never requires a complex quadratic residual bound. The real centers stay
in a fixed bounded smaller part of the original neighborhood by the real
convergence proof, so these holomorphic iterates have a uniform size bound.

Since log L_j<=C+16(j+1)log2,
log(1/r_n)<=C+C sum_(j<=n)(j+1)<=C'(n+1)^2. The same radius r_(n+1)
controls Delta_n, with norm bounded by twice the uniform state bound after
restriction to H_infty. Banach-valued Cauchy integrals on a smaller
polydisk give (A1), with dimensional constants absorbed. Each local
extension agrees with the actual real iterate by Lemma 2's uniqueness
argument, and agrees on complex overlaps by analytic uniqueness. No
positive lower bound independent of n is asserted for r_n. QED.

## Lemma 4: summable first and second parameter increments

### Statement

Let K be a compact real subcylinder in the interior of the preceding
parameter domain, and choose a slightly larger compact K' in that domain.
There are constants C,c>0, depending on K,K', such that for j=0,1,2,

    sup_K ||D^j Delta_n||_(12,H_infty; finite)
       <=C exp[C(n+1)^2-c(1-j/4)2^n].                 (A2)

Thus both the first- and second-parameter derivative increments are
summable in one FIXED positive-width space.

### Proof without an imported interpolation theorem

The REAL iteration gives, uniformly on K',

    a_n:=sup||Delta_n||<=C delta_n^-15 e_n
                        <=C 2^-25n eta_*^(2^n), eta_*<1/2.

Its crude fourth derivative is b_n<=C exp[C(n+1)^2] by (A1). Set
b_n=max(b_n,1). For a Banach-valued C4 function f along a real segment,
Taylor with integral remainder gives

    ||f''(0)||<=4 sup||f||/h^2 + (h^2/12)sup||f^(4)||.

The four-value first derivative formula with coefficients
[-f(2h)+8f(h)-8f(-h)+f(-2h)]/(12h) cancels degree-two and degree-three
terms, and its integral remainder gives

    ||f'(0)||<=C sup||f||/h+C h^3 sup||f^(4)||.

These are norm inequalities from exact Taylor formulas, equally valid for
Banach-valued functions. Take h=(a_n/b_n)^(1/4); it lies inside the fixed
K-to-boundary margin for all sufficiently large n. The finitely many
earlier n have bounded derivatives already. Applying the formulas on
coordinate and coordinate-sum lines gives

    ||D Delta_n||<=C a_n^(3/4)b_n^(1/4),
    ||D^2 Delta_n||<=C a_n^(1/2)b_n^(1/2).

For mixed derivatives use
2D_iD_j=D_(e_i+e_j)^2-D_i^2-D_j^2. Compactness of K and a finite number
of phase charts give uniform constants. Substitution proves (A2), and
double-exponential decay dominates exp(Cn^2). This is a real finite-order
argument. It does not assert holomorphic convergence on a common disk.

For explicit difference-quotient bookkeeping, write
V_(n+1),i=V_n,i+D_i Delta_n and
W_(n+1),ij=W_n,ij+D_iD_j Delta_n. Their increments obey (A2), hence
are Cauchy with tails bounded by the corresponding summed right-hand
side. For every legal real h,k,

    D_h^i Delta_n(theta)=int_0^1 D_i Delta_n(theta+s h e_i) ds,
    D_h^i D_k^j Delta_n(theta)
       =int_0^1 int_0^1 D_iD_j Delta_n(theta+s h e_i+r k e_j) ds dr.

The same summable bounds hold UNIFORMLY in h,k on smaller compacts.
Thus their series may be passed through these integrals and then through
h,k->0. This proves, rather than assumes, that the limits V,W are the
first and second derivatives of the actual selected limit. Continuity
follows from uniform convergence of continuous derivatives. QED.

## Lemma 5: actual geometry, source center, and outgoing-field recovery

### Statement and proof

Fix H*<H_infty with H*>max_I log(1/Q)+sigma_*' for some sigma_*'>0.
The C2 map (Phi,Q,c) supplied by Lemma 4 gives C1 (indeed C2 in each
fixed smaller spatial norm) physical embeddings, actual normals and
Jacobians through the explicit M,J,Z formulas. For X_Q both the change
of Phi and of Q are differentiated. Symmetric divided differences remove
the axis singularities; Cauchy estimates on the fixed spare width bound
all fixed spatial derivatives needed here. Taking a fixed finite further
spatial regularity does not assert all-r conormal estimates from twelve
derivatives at the original endpoint width.

The real maps remain positive radial graphs after a uniform chart
conversion. The old radial conversion is a near-identity inversion with
uniformly invertible derivative on a fixed smaller real/complex domain;
differentiating its defining identity or its local Neumann inverse gives
C1 parameter dependence. Small C2 geometry preserves injectivity, gap,
positive radius and ball-like topology. The external scattered field
continues to be defined by the ACTUAL outgoing Dirichlet solver on A.

For precision choose a fixed truncated exterior and a smooth radial
cutoff deformation carrying the reference inner boundary to the actual
radial graph, equal to the identity near its outer enclosing sphere.
Its pullback coefficients are det(DPsi)DPsi^-1DPsi^-T and det(DPsi), with
all parameter derivatives included. The inverse variational operator is
C1 by the resolvent identity, and its differentiated boundary datum is
the actual derivative of -q composed with the boundary map. Hence the
pulled-back w is C1 into H1. On separated fluid compacts, nested interior
elliptic estimates applied to the differentiated homogeneous equation
give C1 into every fixed C^m. On the enclosing sphere they give C1 value
and normal Cauchy data; the full exterior outgoing expansion then agrees
with this solver. No field is evaluated in a moving solid. The total
field U has the prescribed local incident part and only its w part is
outgoing. No finite angular truncation occurs.

The TRUE inner barycenter is also C1. In radial coordinates R_A(omega),

    V_A=(1/3)int R_A^3 dOmega,
    z=(1/(4V_A))int omega3 R_A^4 dOmega.

Its positive volume denominator stays separated from zero. Equivalently
its shape derivative is z_dot=V_A^-1 int_(partial A)(x3-z)h_A dS,
with the actual normal speed h_A and actual area. If v_i is a parameter
velocity of the boundary chart, h_i=v_i dot nu_i; tangential coordinates
are not identified with normal motion. Under recentering by -z e3 the
two normal velocities become h_i-z_dot(e3 dot nu_i). The source and
outgoing field become

    q_z(y)=exp(-i z)q(y+z e3), w_z(y)=exp(-i z)w(y+z e3).

The plane is EXACTLY invariant under this synchronized operation, and
the source derivative includes z_dot(partial_3-i)q. Both controls and q0
are translated with it. The complete source stays defined on the same
central neighborhood after a small fixed shrinking. Any explicit central
seed multipole singularity stays inside A by the positive inner-radius
margin. This is a recovered physical center, not a new compatibility
control. QED.

## Main author theorem: C2 actual coefficient section and C1 physical recovery

### Statement

For the EXACT selected C095 iteration with input
(1-t)q0(u,chi)+t exp(i x3), under its unchanged complete fixed-neighborhood,
directed-seed-data and infinite-tail premises, there exists t0>0 such that
its actual selected control coefficient c_sec(t,u,chi) is C2 on
(-t0,t0) x (.08,.09) x (R/2piZ). Its selected common meridian map and
modulus are C2 with values in one fixed positive-width twelve-derivative
space E_Hinfty x R. On each fixed smaller permitted width the two physical
walls, true barycenter and outgoing field have the C1 dependence and
fixed-domain physical interpretation of Lemma 5. Bounds are uniform on
compact parameter subcylinders. The coefficient vector is the original
two REAL incident controls, not the C104 physical-response core.

The actual equations are

    (1-t)q0+t p+c_sec,1 Q1+c_sec,2 Q2+w=0
                          on BOTH complete selected walls.

The normalized coefficient map

    d(t,u,chi)=c_sec(t,u,chi)/t (t!=0),
    d(0,u,chi)=C_seed(u)(cos chi,sin chi)^T

is therefore C1 on that same domain and has exactly the same zero set as
c_sec for t!=0. This regularity assertion DOES NOT supply a zero-control
parameter branch, an actual simple root of det C_seed, an enlarged
attained region, a t=1/2 state, a t=1 endpoint, or a CB/SC solution.

### Proof

The real sequence and its limits are those of the frozen complete
construction by Lemma 2's smaller-width uniqueness. Lemmas 3 and 4 prove
C2 convergence, including the full inverse terms, in the fixed space;
Lemma 5 proves the physical conclusions. At t=0 the residual and every
increment are zero, so c_sec(0,u,chi)=0. The fundamental theorem of
calculus yields

    d(t,u,chi)=int_0^1 partial_t c_sec(s t,u,chi) ds,
    partial_t d=int_0^1 s partial_tt c_sec(s t,u,chi) ds,
    partial_lambda d=int_0^1 partial_tlambda c_sec(s t,u,chi) ds.

All integrands are continuous by the proved C2 result. The seed value is
the actual first-step coefficient t C_seed(u)e(chi) and the original
O(t^2) sum of later control increments, so its sign and identity are
unchanged. No derivative of an O(t^2) symbol is taken. QED.

## Scope, first remaining arrow, and reproducibility

This is a finite-parameter regularity proof candidate at the old local
section. It supplies the previously missing 5A premise of C105; it is
not itself G1. No real analyticity of the limit is claimed. A ramified
analytic-arc theorem cannot be invoked on the basis of this C2 conclusion.
The first remaining G1 arrow is the actual normalized core root/selection
problem, together with the branch budget after such a selection is proved.

Reproduction is mathematical: use the staged original N/R/J/K chain at
the signatures stated above, reconstruct the plus/minus operator on the
auxiliary width, use the exact high-row normalizer and Neumann radius,
then multiply the one-step Lipschitz bounds and apply the displayed Taylor
identities. There is no new numerical claim, executable experiment,
installed package, root scan, or certificate replay. No external paper
result is imported; the interpolation argument has its full proof here.
Original k,d are restored by x=O y/k, Oe3=d; fixed rescaling preserves all
regularity statements and does not change the endpoint incident coefficient.
