# C105 Author A final mathematical packet

AUTHOR_RESEARCH; not nonauthor acceptance or service verification.
Same problem c018_topology/T010, predecessor T009, same Goal/native
01a0fb2c-a632-7ac3-bb69-45d6ec7d9611. Requested gpt-6-astra/ultra;
backend UNKNOWN. RH_MODE=RETHLAS_ONLY.

This standalone packet contains the exact seed definitions, complete
finite-C2 proof with its fixed-target refinement, stronger uniform-complex
inverse and analytic iteration proof, and the boundary/normalizer/holomorphy
closure. Earlier component bytes remain preserved. The original C095
mathematical dependencies are stated explicitly and remain part of the
hypotheses; their exact staged files are bound in SOURCE_BINDING.json.
No earlier verdict is a premise.

The final theorem at the end is the author regularity conclusion only.
It does not assert actual branch extraction, G1/G2, or CB/SC completion.
# Exact seed matrix and optional concrete complex strip

This records the definitions needed to read the final author packet without
consulting an earlier conversation. It also reconstructs the explicit seed
strip in Author B COMPLETE_SEED_AND_DERIVATIVE section 5. That result was read
after the general uniform-strip proof in A003; the quantitative version is
not a new computation, simple-root certificate, or nonlinear continuation.

Write E_l=H_l^+(b)/H_l^+(a), er=diag(Re E_l), ei=diag(Im E_l), with these
real numbers FIXED from the exact real seed radii. Let M be multiplication
by P3 on the P_l coefficient basis. For real u, and then its formal
coefficient complexification, the complete scalar matrix is

    A(u)=alpha ei+v(alpha er M-beta M er)
         +u(alpha ei M+beta M ei)+(u^2+v^2)beta M ei M.

Every intermediate index in the double product is retained. Define

    f_l=(2l+1)i^l[j_l(b)-E_l j_l(a)],
    r(u,g)=gamma^-1[alpha Im g+u beta M Im g-v beta M Re g],

for the TWO FIXED load sequences g=f and g=-i f. The Re/Im coefficients
in these seed load sequences are fixed real numbers; they do not conjugate
the moving u. In terms of these complete real data,

    D_n(u)=A_(n+3,n)(0) for n<32,
    D_n(u)=A_(n+3,n)(u) for n>=32,
    B(u)_(n,l)=A(u)_(n+3,l)/D_n(u).

The exact high candidates h^(j) solve B h^(j)=(r^(j)_(n+3)/D_n)_n in
the whole infinite space. The actual seed core is

    C_seed,rj=(A h^(j)-r^(j))_r, r=1,2.

Row zero is the exact spherical redundant row, not a row removed from
the nonlinear problem; its nonlinear replacement is the actual weighted
Green relation. This C_seed is distinct from every later physical response
core. Its fixed-point control signs are c_sec=t C_seed e(chi)+O(t²).

For completeness the only nonzero entries of M in column l are

    M_(l+3,l)=5(l+1)(l+2)(l+3)/[2(2l+1)(2l+3)(2l+5)],
    M_(l+1,l)=3l(l+1)(l+2)/[2(2l-1)(2l+1)(2l+5)], l>=1,
    M_(l-1,l)=3(l-1)l(l+1)/[2(2l-3)(2l+1)(2l+3)], l>=2,
    M_(l-3,l)=5l(l-1)(l-2)/[2(2l-3)(2l-1)(2l+1)], l>=3.

They are real nonnegative, at most one, with column sum one and
M_(l+3,l)>=5/16. The full normalized bandwidth and backward entries in
the imported complete-tail proof are exactly those of this matrix.

## A concrete complex seed strip from the old complete contraction

Freeze Dstar=D(17/200), set T(u)=Dstar^-1 P_high A(u), and let P be the
OLD exact finite rational preconditioner extended by the identity on the
tail. Then T(u) is an operator polynomial of degree at most two. Its
coefficients are bounded on complex ell-infinity by the complete tail
bounds, not merely a finite block.

The double-M term has even degree shift, so it contributes nothing to
the row n+3,column n denominator in the tail. With rho=10^-18 and the
old radial-ratio bounds,

    |D_n'(u)/D_n(u)|
       <=10rho[1+(21/800)(.105)^3]/(1-1.001rho)<11rho

on the real interval. The tail denominators are linear in u, so throughout
I=[.08,.09] their relative difference from the midpoint is <.055rho.
The finite head denominators are fixed, hence unchanged. P commutes with
this row rescaling, because its nonidentity block is wholly in that head.
Using the old FULL bound ||I-P B(u)||<.288140 and tail row norm <1.04,

    ||I-P T(u)||<.288140+.1rho<q*=.289.

Let m=17/200, h=1/200, x=(u-m)/h, and write
K(u)=I-P T(u)=K0+K1 x+K2 x². Evaluations at x=0,+1,-1 give
||K0||<=q*, ||K1||<=q*, ||K2||<=2q*. Therefore for real u0 in I,
||K'(u0)||<=5q*/h and ||K''||<=4q*/h². At |z-u0|<=1/1000=.2h,
the EXACT quadratic Taylor polynomial gives

    ||K(z)||<=q*(1+5*.2+2*.2²)=3757/6250<1.

Thus T(z)^-1=sum_(m>=0)K(z)^m P is normally convergent on this union of
complex disks. Its norm is <5.623/(1-3757/6250)<15. The old full argument
already proves P invertible, so this is a two-sided inverse. No numerical
sampling, new Bessel computation, or finite root test was performed.

The complete Hilbert completion extends to this complex neighborhood.
Indeed |z|<.1 there; the actual normalized tail diagonal remains one and
its whole forward and superfactorial backward absolute bounds persist
with |u| in place of u. For sigma in its fixed compact positive interval,
the same sufficiently late weighted tail has row sum <.1 and column sum
<1.2, hence Hilbert operator norm <sqrt(.12)<1/2. For a weighted forcing,
take the bounded solution supplied by the just proved complete inverse,
fix its finite head, and solve the weighted tail. Weighted vectors are
bounded; uniqueness of the unweighted tail solution identifies the two.
This gives membership, bounded inverse and surjectivity in the actual
weighted space. It does not infer an ell2 inverse from ell-infinity alone.
The finite-to-tail block and all backward coupling are retained. Bounds
are uniform on a slightly smaller closed complex strip. Completing the
two unchanged low rows supplies the augmented seed inverse used in U11.

This optional quantitative seed-domain proof agrees with A003's generic
norm-continuity proof and may be used to fix a concrete u neighborhood.
It proves no order-one zero of det C_seed; its contribution is ONLY the
uniform complex seed inverse for the actual full pencil.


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


# Author A crosscheck of the finite-C2 argument

AUTHOR_RESEARCH, not a nonauthor audit. Read C's HOSTILE_REGULARITY_CHECK_002
and PHYSICAL_BUDGET_003 only after writing A PARAMETER_REGULARITY_PROOF_001.
The independent arguments use the same actual smaller-width uniqueness,
same-Q outgoing/incoming companion and complete variable normalizer. Their
agreement is not mathematical evidence in place of the following check.

## Fixed-space check of C Step 4

For T_c=H-2delta and sigma=T_c-log(1/Q_c), write Q=Q_c exp(z) with
|z|<delta/8. The normalized transfer K+ and K- act on the SAME fixed
A_sigma^(1/4). Every term in the full h-block has the factorization

    Q^-N M_out E^+- M_in
     =(Q^-N M_out M_1^-1/2 Q^N) K^+- Q^1/2 M_Q^1/2 M_in.

The output multiplier includes the actual b_S/b_R, zeta factors, and the
minus sign/slot in J_b. The actual incoming field uses H_l^- on the SAME
Q. Each factor on the right is bounded on A_sigma, because the output
multiplier is bounded at sigma+log(1/|Q|). This is a full matrix identity,
not a diagonal-mode calculation. The final high normalizer is Q^2 d_n(u)^-1
and a shift by three, where d_n=D_n/qbar^(n+1) is uniformly bounded above
and away from zero in its fixed u-neighborhood. Both low rows remain.
The same calculation applies to the finite control columns and normalized
source right-hand side; the actual G_j are not replaced by P_j.

One detail merits an explicit fixed-space formulation. To preserve b_R
under Cauchy perturbation, do not differentiate a norm whose output width
moves with Q. Set hatT=H-3delta/2 and

    hatsigma=hatT-log(1/Q_c)+delta/8.

For every Q in the same disk the auxiliary normal construction has outer
width in [hatT,hatT+delta/4], all below H-delta. It supplies bounded
holomorphic raw normal maps into the FIXED A_hatT^(p+3), and inner normal
maps into a fixed space strictly larger than A_sigma. The real-center
reciprocal b_R^-1 is bounded there by the complete original normal lemma.
Cauchy on a c delta ball bounds the normal difference by C r/delta in
this fixed multiplier algebra. Reducing r to c' delta preserves the
reciprocal by its Neumann series. This avoids a variable-target-space
Cauchy step and establishes exactly the hypothesis used in C Step 4.

For the full normalized operator itself the space is already fixed
A_sigma x C^2. Its matrix coefficients are holomorphic and its norm is
uniformly bounded by the factorization above. The bounded operator Cauchy
estimate therefore gives O(r/delta) variation in this space. The complete
real inverse and a second Neumann series give the uniform complex inverse
on c'' delta. Thus C Step 4 survives this reconstruction with the explicit
fixed-normal-space refinement. It requires neither common complex radius
nor an estimate on a complex quadratic residual.

## Inverse-derivative and Taylor constants

A's displayed inverse derivative identities contain both ordered products
in the second derivative, and differentiation of D_n(Q,u) is included.
The resulting Cauchy4 bounds therefore include derivatives of the inverse;
forward differentiability has not replaced them.

The real Taylor second-difference estimate is
||f''||<=4a/h^2+b h^2/12. The four-point first derivative stencil has
error <=C b h^3 with only C4 regularity; it is not claimed to have its
usual fifth-derivative error when f is only C4. This gives the explicitly
summable a^(3/4)b^(1/4) and a^(1/2)b^(1/2) bounds. For compact interior
subcylinders every stencil stays in the actual real domain. No extension
of the seed certificate outside its u interval is required for A's theorem.

## Physical budget check

C's (P3) uses the now-targeted mixed derivative D_t D_lambda(Phi,Q) and
the exact identity D_lambda(Phi,Q)(0,lambda)=0. The parameter budget from
a proved simple root would yield the finite wall-speed upper bound.
The actual root premise is explicitly unresolved, so these formulas do
not yet identify an attained branch. The physical centering formulas
retain the source derivative z_dot(partial_3-i)q and the true area.
The Euclidean gap estimate via the sum of two Hausdorff variations is
appropriate; a same-ray radial gap was not substituted. All this has old
SECTION coverage and does not by itself give G2.

## Stronger common-radius route remains separate

The lead's paired complex Green identity and nonzero scalar coefficient
are algebraically consistent. The finite-C2 proof above does not need
that identity on complex states. A fixed external disk would additionally
require a uniform SMALL perturbation estimate of the complete normalized
operator at variable sigma, not merely this raw boundedness plus the
shrinking c delta Neumann ball. That additional estimate is being tested
as a separate argument; no analyticity conclusion is inherited from C2.


# C105 Author A: complete complex inverse and common-disk selected iteration

AUTHOR_RESEARCH proof candidate. This is a separate strengthening of
PARAMETER_REGULARITY_PROOF_001 plus CROSSCHECK_AND_REFINEMENT_002, which remain
preserved as a finite-C2 fallback. It uses the same exact C095 section and
the same complete dependency statements recorded there. Requested
gpt-6-astra/ultra, backend UNKNOWN. No author-side service or review call.

This document supplies the uniform COMPLEX operator estimate asked for in
the lead's PAIRED_COMPLEX_FLUX_TEST_002. It does not infer it from a spherical
diagonal or from a favorable old verdict. It uses the corrected finite
twelve-derivative proof at angular orders r=0,4, then accounts for every
term of the actual augmented projected operator. The limit analyticity
conclusion is proved only after the complete common-disk induction.

## 1. Coordinates, sources and exact claim to be proved

Use all definitions from A's PARAMETER_REGULARITY_PROOF_001: a,b,qbar,
gamma,alpha,beta, v=1/10, the entire q0 and Q_j, normalized angular spaces
A_tau^p with p=1/4, E_H with twelve logarithmic map derivatives, and the
actual sequence H_n,delta_n. Write D(Q)=Re log(1/Q). Fix compact width
intervals such that H>=H_infty and

    sigma=H-D(Q)>=sigma_min>0,

for every Q in a sufficiently small FIXED complex disk about qbar. Log Q
has one branch there and |Q|<q_max<1. The real interval u in [.08,.09]
has a sufficiently small fixed complex neighborhood. The phase chi has a
fixed strip modulo 2pi. These are external parameter neighborhoods, not
moving angular spaces in a holomorphy assertion. The moving number sigma
will only be used for norm estimates.

Complexify the REAL coefficient coordinates (Phi,Q,c,t,u,chi). At real
coordinates the incident and its conjugate are q^+,q^-; continue their
coefficients holomorphically. Thus q^+=(1-t)q0^++t p^++sum c_j Q_j^+,
q^-=(1-t)q0^-+t p^-+sum c_j Q_j^- with p^+-=exp(+-i x3),
zeta^+-=u+-i v, exp(i chi)^-=exp(-i chi). The fixed source coefficients
in q0^- and Q_j^- are conjugated; the variable coordinates are NOT.
Both families have exactly the SAME Phi,Q,c. The minus exterior solver
is incoming, with H_l^-=j_l-i y_l. The plus exterior solver is outgoing,
with H_l^+=j_l+i y_l. Only the plus field on the real slice is physical.

Let eps denote

    ||Phi-bw||_(12,H)+|Q-qbar|
        +||q^+-q0^+(u,chi)||_L+||q^--q0^-(u,chi)||_L.

Shrink the fixed neighborhood so eps<eps0. The old source compact is
chosen before eps0, uniformly over the small complex u/chi neighborhoods.
All embedding arguments stay inside that compact with its strict margin.

The carrying estimate is

    ||Ltilde_(Phi,Q,q,u,chi)-Ltilde_seed(u)||_(sigma) <= C eps,       (U1)

where Ltilde is the FULL complexified augmented operator on
A_sigma^p x C^2, normalizing physical row n+3 by
D_n(Q,u)=(Q/qbar)^(n+1)D_n(u) and retaining rows 1,2. C is uniform in H,
sigma and all the stated small complex coordinates; it has NO delta
factor. In particular inverse norm <=2M is available for eps0 small,
where M is a uniform bound for the complex seed inverse. The same proof
retains the shape-only full high operator, when that operator is used.

## 2. Uniform complex forward estimates at the current modulus

The required complete propagation facts follow from the exact old kernels,
not from differentiating Q^N in one unshifted space. Put

    s(x)=(1-x)log Q, r(x)=Q^(1-x), w(x)=sigma+x D(Q), 0<=x<=1.

On the angular ellipse of width w(x), the two meridian arguments have
moduli between exp(-H) and exp(H). Their minimum is
|Q|exp(-sigma)=exp(-H); their maximum at x is
exp(sigma)|Q|^(1-2x)<=exp(sigma)/|Q|=exp(H).
The phase of Q rotates these arguments and does not change either bound.
Both pole centers +-r(x) have uniformly positive distance from the
annular boundary since sigma>=sigma_min. Their removed divided-difference
and potential expressions therefore have uniformly bounded derivatives
on fixed pole disks, exactly as in corrected an:leibniz. Away from those
disks the denominators are uniformly separated. This is the domain needed
for the finite-map-derivative estimates even at the terminal width H.

For each sign the gauge potential is

    V_Phi=e^(2s)(J-b^2)+(J/M^2-1)/(4(1-mu^2)).

At Phi=bw it vanishes. Its required multiplier norms at orders p and p+4
are O(||Phi-bw||_(12,H)). To see the linear factor without a parameter
Cauchy loss, differentiate the finite coefficient expressions between bw
and Phi: the numerators vanish at bw, all denominators and branches stay
in their fixed algebra balls, and the pole-disk formulas use fixed disks.
The finite derivative bookkeeping is precisely r=0,4, not arbitrary r.

For the outer conormal, use the pulled variational matrix
A_X=det(DPsi)DPsi^-1DPsi^-T and mass det(DPsi), with the fixed plus or
minus outer spherical DtN. Their differences from the real spherical
coefficients, and their first four rotation derivatives, are O(eps_Phi).
The identity

    T_X^-1-T_b^-1=-T_X^-1(T_X-T_b)T_b^-1

proves the same linear factor for the inverse. Differentiating the
coefficients and inverse gives finite sums of bounded inverses and these
coefficient derivatives, with at least one small factor in each difference.
The FULL Leibniz rule retains all differentiated inputs. The exact rotation
moments therefore give

    ||(Lambda_X^+- -Lambda_b^+-)f||_(H,r-3/4)
       <=C eps_Phi ||f||_(H,r+1/4), r=0,4.                     (U2)

This argument is valid for small COMPLEX coefficients: the reference
inverse is the fixed spherical one; perturbative bounded inversion does
not require real coercivity of the perturbed form. Incoming reference
invertibility follows from the same uniqueness proof with reversed flux
sign. All products and transposes in the continued coefficients are
bilinear. The Hermitian norm is only used for the estimates.

The old spherical Green kernels, for each sign, have complex radial
denominators H_l^+-(bQ). Finitely many low-degree denominators stay nonzero
on the fixed Q disk; for all remaining l the uniform large-order series
on a compact complex radial set gives the same bounds. After conjugating
the intermediate trace by Q^(-x N), the forward factors cancel and the
reverse factor is exp[-2l Re(s(x')-s(x))]<=1 in its ordered region.
The second, radially reflected, Green product is no larger. The segment
length is bounded by |log Q|. These observations reproduce the original
Green integral bounds on C([0,1],A_sigma^p) with uniform constants. At
order p+4 use (U2) at r=4. The perturbation is O(eps_Phi), hence <1/2
for a fixed eps0; its Neumann inverse is uniform. Consequently

    ||K^+- -K_sph^+-(Q)||_(A_sigma^p -> A_sigma^p)
          <=C eps_Phi,                                             (U3)

and the analogous p+4 bound holds. Here

    K^+-=Q^-N M_1^1/2 E^+- Q^-1/2 M_Q^-1/2,
    K_sph,l^+-(Q)=Q^(-l-1/2)H_l^+-(b)/H_l^+-(bQ).

Every degree is included. This proof compares with the sphere at the SAME
complex Q before comparing with qbar. No Q-versus-conjugate-Q exponential
or unnormalized different-radius comparison is made.

## 3. Uniform complex normals, projection and source/control bounds

The plus and minus actual incident traces have bounded order p+4 norms
by the X_L derivative estimate on the fixed central compact. The trace
difference after a geometry/source change is O(eps_Phi+eps_source), by
the ordinary derivative of those explicit analytic compositions and the
same finite rotated derivatives. Apply the p+4 Green construction in
section 2 and its resolvent identity. One radial derivative costs one
polynomial order in the full kernels. Including the exact factors
(Q sqrt J_Q)^-1 and J_1^-1/2 gives the normal differences at order p+3.

For comparison use the ROUND problem at inner radius bQ with the SAME
q0^+-. It has only degrees 0 and 3, so its normal factors differ from the
original qbar seed ones by O(|Q-qbar|) in every fixed width in our compact
range. Their finite radial coefficients are holomorphic with nonzero
Hankel denominators. This supplies, with NO shrinking-width loss,

    ||a^+- -gamma(1+zeta^+- P3)||_(sigma,p+3)
      +||b^+- -(alpha+beta zeta^+- P3)||_(H,p+3) <= C eps.       (U4)

The phases exp(+-i chi) have already been removed in a,b. This is the
complete actual normal estimate, including source change and Q change;
it is not continuity restricted to real Q.

For the field slots define

    R f=(zeta^+ f^--zeta^- f^+)/(2iv),
    S f=(f^+-f^-)/(2iv), b_R=R b, b_S=S b, m=b_S/b_R,
    J_b f=[(1+m zeta^-)f^+-(1+m zeta^+)f^-]/(2iv).

The exact seed identities b_R=alpha and b_S=beta P3 hold for complex u
as algebraic identities. Equation (U4) makes b_R-alpha a small multiplier
in the full width-H algebra. The uniformly convergent reciprocal series
therefore gives

    ||m-(beta/alpha)P3||_Mult(A_H^p) <= C eps,              (U5)

and a uniform reciprocal b_R^-1. The high p+3 multiplier control is enough
for all products used here; no division by either b^+ or b^- occurs.

Similarly, for the actual finite-source mismatches F_j^+-, the complete
projected columns G_j=c0 J_b(F_j^+,F_j^-) satisfy

    ||G_j-P_j||_(H,p)<=C eps.                              (U6)

At the original seed G_j=P_j exactly even for complex u, by the formal
reflection identity zeta^+ zeta^-=u^2+v^2. For changed Q at a sphere the
source responses have finite degrees j; their radial coefficients change
O(|Q-qbar|). The geometry/source/normal differences are controlled by
(U3)-(U5). Actual G_j away from the seed is never replaced by P_j.

The two-slot actual residual F obeys the full normalized forcing bound

    ||N_(Q,u)P>=1 c0 J_b F||_(sigma) <=C (||F^+||_(H,p)+||F^-||_(H,p)).
                                                                    (U7)

Indeed Q^-N identifies width H with sigma in absolute norm, and all J_b
coefficients are bounded width-H multipliers. This is the whole incident
forcing, including all tail components, not an independently selected load.

## 4. The COMPLETE uniform small-perturbation inverse estimate

For f=(f^+,f^-), the augmented map is

    L_*(h,d)=P>=1{c0 J_b(E^+(a^+h),E^-(a^-h))-sum_j d_j G_j}.

In each of its two h-terms write the exact factorization

    Q^-N M_out E^+- M_in
      =(Q^-N M_out M_1^-1/2 Q^N)
                   K^+- Q^1/2 M_Q^1/2 M_in.                    (U8)

M_in is the actual inner normal a^+-; M_out contains precisely the
coefficient (1+m zeta^-)/(2iv) or -(1+m zeta^+)/(2iv). All geometric
multipliers are in their written order. For ANY output multiplier B,

    ||Q^-N B Q^N||_(A_sigma^p)=||B||_(A_H^p),                 (U9)

because Q^N is an isometric identification up to diagonal unitary phases
between those two weighted coefficient norms. Thus the deformed remainder
in M_out M_1^-1/2, which is O(eps) by (U5) and the geometry bounds, stays
O(eps) after the COMPLETE matrix conjugation. This is valid for an infinite
multiplier, not just a banded or diagonal one.

Its SEED part is a fixed polynomial of degree at most 3, with uniformly
bounded complex-u coefficients. Conjugating that part at Q and at qbar
changes each of its finitely many diagonals by a bounded power
Q^(j-l)-qbar^(j-l), |j-l|<=3. The corresponding operator difference is
O(|Q-qbar|), uniformly in sigma. This finite-band comparison is used ONLY
for the seed polynomial; the actual deformed remainder used (U9).

For the spherical transfer put

    m_l^+-(Q)=Q^-l H_l^+-(b)/H_l^+-(bQ).

All degrees satisfy a uniform bound and a uniform Q-derivative bound on
the chosen complex disk. The finitely many low degrees follow from their
nonzero denominators. For the entire high tail,

    partial_Q log m_l^+-(Q)
       =-l/Q-b (H_l^+-)'(bQ)/H_l^+-(bQ)=1/Q+O(1/l),          (U10)

by the uniform differentiated complex radial series. The normalized
diagonal tends to Q, up to its fixed radius convention, and is uniformly
bounded away from zero. Formula (U10) consequently compares it to the
qbar diagonal in operator norm with O(|Q-qbar|). This is ONE ingredient
in (U8); it is not the proof of the full inverse on its own. The scalar
Q^1/2 factors and seed gauge factors also vary by O(|Q-qbar|).

The inner normal difference in (U4) is an O(eps) multiplier at sigma.
Inserting these decompositions and (U3) into the full product (U8), and
telescoping the product, bounds its difference from the normalized seed
term by C eps. The same argument applies separately to the incoming
term; it does not presume any cancellation of their remainders. All
tail-to-head and head-to-tail entries are controlled in the resulting
operator-norm inequality.

For the exact high normalizer write d_n(u)=D_n(u)/qbar^(n+1). Then

    [N_(Q,u)f]_n=Q^2 d_n(u)^-1 (Q^-N f)_(n+3).

The diagonal d_n(u) and its inverse are bounded uniformly, and analytic
in u in a fixed complex strip. In the finite head this follows from the
nonzero fixed denominator; in the tail it follows from the explicit
linear-in-u denominator and its uniform relative coefficient bound in
an:denominator. The shift by three is bounded uniformly on the compact
sigma interval. Q^2 changes by O(|Q-qbar|). Physical rows 1 and 2 are
bounded finite coefficient functionals of the full expressions and are
retained unchanged. This proves the h-block contribution to (U1).

For the two control columns, (U6) and (U9) bound the entire high normalized
remainder by C eps. The seed P1,P2 have no high coefficients; their two
unchanged low coordinates are exactly the seed control columns. Thus
(U1) holds for the FULL augmented operator including both controls.

The seed inverse is uniformly bounded on all real u and sigma in their
compact ranges by the exact certificate and full Hilbert completion.
Its normalized coefficients have bounded u derivatives in operator norm:
the matrix has the specified finite bandwidth, tail coefficients are
uniformly controlled by the full radial-ratio bounds, and denominator
derivatives have the just stated relative bound. Conjugation by the
compact range of sigma weights and row/column bounds gives a uniform
derivative bound. A FIXED small complex-u strip therefore has a uniformly
bounded seed inverse by Neumann perturbation. Let its norm be <=M.
Choose eps0 with MC eps0<1/2 in (U1). It follows that

    ||Ltilde^-1||<=2M                                      (U11)

on the WHOLE stated complex state neighborhood, uniformly in H and the
current sigma=H-D(Q), without any delta factor. The correction satisfies

    ||h_A||_(sigma,p)+||h_B||_(H,p)+|d|<=C e,
    e=||F^+||_(H,p)+||F^-||_(H,p).                          (U12)

Here h_B is the exact continued R-recovery and (U7) supplies its forcing.

This establishes the previously open full uniform inverse estimate. Its
proof used actual normals, true source/control responses, both companion
transfers, all multiplier remainders, the exact variable normalizer,
and both low rows. No eigenvalue simplicity, finite-mode solve, or freely
chosen two-phase physical field was assumed.

## 5. Holomorphy on smaller widths is local, while the estimates are uniform

At ANY complex state in a smaller version of the neighborhood of sections
1-4, fix a state ball of radius c delta and a constant input width just
as in A's finite-C2 proof. The outer required widths stay below the given
geometry width by a portion of delta. Finite harmonic matrix entries of
the outgoing and incoming kernels and the multiplier formulas are
holomorphic; the bounds in sections 2-4 and operator Cauchy formulas give
norm holomorphy on these fixed local spaces. The inverse exists by (U11),
not by a real-center-only assertion. It is holomorphic locally by the
resolvent identity or its local Neumann series.

Uniqueness makes these local constructions agree on overlaps and on the
real slice with the original full correction. Restricting a higher-width
solution to a smaller width solves the identical complete equations;
the inverse there is unique. Consequently local choices of sigma or
margin do not change the selected correction. Norm estimates at the
current sigma involve Re log Q, but this number is never substituted into
a formula for a parameter-holomorphic map; it is only the proof's choice
of norm. No holomorphy of Re log Q is asserted or needed.

The complete Laurent reconstruction with the SAME Q has denominators
1-Q^(2n), uniformly nonzero. Its two directions have the exact norm
matching |Q|^n exp[-(sigma-delta)n]=exp[-(H-delta)n]. Thus the ORIGINAL
loss estimate extends to the full pair:

    ||Xi||_(12,H-3delta)<=C delta^-15 e, |dQ|+|d|<=C e.      (U13)

Even complex Fourier coefficients replace real even coefficients. The
formal normal part is (f(w)+f(1/w))/2, and the tangential scalar on the
outer circle is (f(w)-f(1/w))/(2i). These formulas involve no conjugation
of the complex state. The tangential contribution to each residual is
that scalar times partial_theta F^+-, and has norm <=C delta^-10 e^2
on H-4delta, including its removable pole factors. The inner tangential
contribution vanishes because BOTH exact inner value traces are zero.

## 6. Paired bilinear flux and the actual complex quadratic step

Let the exact projected correction be applied along
Phi_eta=Phi+eta Xi, Q_eta=Q+eta dQ, q_eta^+-=q^+-+eta sum d_j Q_j^+-.
Set B*=||Xi||_(12,H-3delta)+|dQ|+|d|<=C delta^-15 e. The residual map
is bounded holomorphic into A_(H-4delta)^p when |eta|<c delta/B*.
This is the local complex-Q construction of section 5 centered at the
CURRENT complex state. The bound is uniform throughout the fixed small
state neighborhood. Require e<=c' delta^16 so that this disk has radius
at least two and the updated geometry remains in the neighborhood.
If B*=0 the step is immediate. Otherwise Cauchy's coefficient formula
gives the true second-and-higher remainder <=C delta^-32 e^2.
Adding the retained tangential term and enlarging to the original safe
power 40 yields the two complete updated residuals

    F_new^+=zeta^+ c_*+R^+,
    F_new^-=zeta^- c_*+R^-,
    ||R^+||_(H-4delta,p)+||R^-||_(H-4delta,p)<=C delta^-40 e^2. (U14)

The SAME complex scalar c_* occurs in both slots. Indeed the linear
equations give R V=0 and every nonconstant coefficient of S V=0, so
V^+-=zeta^+- c_* by the exact paired algebra. No realness assumption was
used to obtain this identity on complex states.

To eliminate c_* use Green's BILINEAR identity, not the real imaginary
part inequality. Both continued total fields solve the same pulled-back
Helmholtz equation on the same shell. The coefficient matrix of that
equation is symmetric under transpose, so integration by parts gives

    0=int_B (U^- partial_nu U^+ - U^+ partial_nu U^-) dS.

Both inner value traces vanish, eliminating its entire contribution.
All normal and surface factors are the analytic pullbacks of the same
complex geometry. Equivalently the identity is the holomorphic extension
of the real bilinear Green identity; its coefficients are the explicit
bilinear determinant/inverse factors, with no conjugated moving variable.
The phase factors cancel. Substituting (U14) gives

    c_* int_B(zeta^- b_new^+ -zeta^+ b_new^-)dS
         =-int_B(R^- b_new^+ -R^+ b_new^-)dS.                 (U15)

At the seed the coefficient on the left is

    (-2iv alpha)(4pi b^2)=-8pi i b^2 v alpha !=0.

The normal estimates (U4) and the exact area factor ensure its difference
from this number is O(eps0) in the fixed complex neighborhood. Reduce
eps0 so its modulus is bounded below by half the seed modulus. The right
side is bounded by C(||R^+||+||R^-||). Therefore c_* obeys the same
quadratic bound. On the smaller next width, the FULL paired residual
satisfies

    e_new<=C delta^-40 e^2.                                (U16)

This proves the complex quadratic constant-mode control, including the
weighted surface Jacobian. Real positivity is not used; the nonzero
complex scalar and a modulus estimate are sufficient. Both full traces
remain present, and the total field is not called outgoing.

## 7. One common external complex parameter domain

Fix the small complex-u neighborhood of [.08,.09] from (U11) and a small
complex phase strip. Take a FIXED disk |t|<tau. At round initial geometry
Q=qbar, c=0 the two seed q0^+- fields vanish on BOTH spheres for every
complex u,chi by their exact radial formulas. Consequently

    F_0^+=t exp(-i chi) f^+,
    F_0^-=t exp(+i chi) f^-,
    sup e0<=C tau.                                         (U17)

All initial source differences from their paired seeds are O(tau) in
X_L, uniformly on this common parameter domain. Choose tau so that
A e0<=eta<1/2 uniformly, with A=C delta0^-40 2^80 enlarged for all the
fixed constants. Equations (U13),(U16), applied at the current complex
Q_n and sigma_n=H_n-D(Q_n), give the SAME explicit bound

    e_n<=A^-1 2^-40n eta^(2^n),
    ||Delta Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
    |Delta Q_n|+|Delta c_n|<=C e_n.                         (U18)

The sums are <=C e0 uniformly on the fixed external domain. Reduce tau
once more so those sums and the initial source difference lie strictly
inside half the eps0 neighborhood. They keep Q_n inside the FIXED complex
Q disk, all source compacts intact, and H_n-D(Q_n)>=sigma_min. They also
ensure e_n<=c delta_n^16 for every n by the same explicit double-exponential
majorant as the original iteration. This closes the complex induction
for EVERY external parameter in this ONE domain. It does not successively
shrink the external t,u,chi disks.

At each finite step local holomorphy from section 5, together with
uniqueness on overlapping state neighborhoods, makes the selected finite
iterate holomorphic on the common external domain. Its local state
Cauchy neighborhoods may shrink like delta_n; this does not shrink the
external set on which the actual operator is defined and the induction
has just supplied uniform bounds. The uniformly summable (U18) gives
uniform convergence in E_Hinfty x C^3, hence also every fixed smaller
physical norm. Banach Cauchy integrals on compact polydisks in the common
external domain may be passed through the uniformly convergent series.
They prove that the limit is holomorphic and that all finite parameter
derivatives are its actual derivatives. This is the justified common-disk
argument that was unavailable from real continuity alone.

On the real slice every step agrees with the original selected section,
by the same complete inverse and Laurent gauge uniqueness. Therefore
the ORIGINAL c_sec and selected geometry are real analytic locally on
the stated real parameter cylinder. This is not a newly selected solution
with merely the same zero set. The actual outgoing-field, normal, area,
radial-chart and barycenter recovery from A's Lemma 5 is analytic into
fixed pulled-back Sobolev spaces and every fixed smaller permitted norm,
by the same holomorphic forward inverse. In particular the requested
C2 coefficient and C1 physical regularity hold with all real source and
center derivatives retained.

## Main author conclusion and its exact limit

Under the UNCHANGED complete C095 local-section premises, its SAME
selected affine-input section is real analytic in finite (t,u,chi) near
{0} x [.08,.09] x S1, with values in a fixed positive-width geometry
space, and with the full actual outgoing-field recovery. In particular
c_sec(0,u,chi)=0 identically. Division by the common t factor has a
holomorphic removable extension

    d(t,u,chi)=int_0^1 partial_t c_sec(s t,u,chi) ds,
    d(0,u,chi)=C_seed(u)(cos chi,sin chi)^T.

It is this ACTUAL normalized core, not the C104 response core. The complete
zero set at positive t is unchanged. No actual simple seed root is proved
here. A finite-dimensional analytic-arc argument now has a proved author
regularity premise, but its own source theorem, applicability, branch
selection and physical budget remain separate obligations. This author
does not assert G1/G2/CB/SC or a t=1 endpoint from regularity alone.

## Hostile checks and reproducibility

1. Using conjugate(Q) in the minus transfer would not be the holomorphic
   complexification. At equal moduli it produces degreewise phase factors
   whose norm difference need not tend to zero with arg Q; more general
   unmatched moduli introduce exponential mismatch. The proof uses the
   SAME complex Q and fixed coefficient reflection throughout.
2. Freezing D_n at qbar destroys the exact weight identification in (U9).
3. Treating the ENTIRE deformed multiplier as finite band is invalid.
   Only its seed polynomial is finite band; the full remainder uses (U9).
4. The finite12 estimates are used only at r=0,4 with higher input order.
   No false smoothing estimate or extra angular derivative is imported.
5. The real flux estimate alone says nothing about complex residuals.
   The two-slot bilinear identity (U15) is essential for the stronger route.
6. Merely entire finite iterates do not prove an analytic limit. The ONE
   common domain and uniform bounds were established by (U1)-(U18) first.

Reproduce by the displayed exact factorization and norm estimates using
the same hash-bound central, infinite_inverse, analytic_foundations,
certificate, corrected erratum and editorial_scope sources as the finite
C2 proof. No numerical computation, certificate replay, imported external
paper theorem or change of physical incident is used. All constants are
existential uniform constants on explicitly fixed old neighborhoods;
no numerical size for tau, a root, or a continuation endpoint is claimed.


# Author A technical closure of three interfaces

This supplements UNIFORM_COMPLEX_INVERSE_AND_ANALYTICITY_003 without
changing its physical hypotheses or claims. It supplies explicit domains
for the boundary-normal estimate, both low-row normalizations, and the
holomorphic patching argument at complex centers. It is author mathematics,
not independent review or service acceptance.

## 1. Intermediate complex radius and both boundary normals

Fix a complex current Q in the chosen disk, one branch of log Q, and
s(x)=(1-x)log Q, r(x)=Q^(1-x). The fixed geometric norm is E_H and
w(x)=sigma+x Re log(1/Q), H=sigma+Re log(1/Q). Thus the meridian arguments
r(x)(mu+-sqrt(mu^2-1)) have absolute values in [exp(-H),exp(H)]. At the
potentially diagonal pole points +-r(x), the log-distance to the inner
annular boundary is at least sigma_min, uniformly in x and Q. The outer
distance is also uniformly positive. Fixed pole disks therefore remain
available for the symmetric divided differences, the removable potential
K=(J/M^2-1)/(4(1-mu^2)), and their finite derivatives. The branch of each
square root is the one near the seed value. Complex phases of r do not
move the arguments outside the annulus.

The outer conormal in (U2) is evaluated ONLY at X_1, with angular width H.
No additional exterior conormal at each intermediate r is being assumed.
At intermediate x the required operators are the potential multiplier
and the exact spherical Green kernels. Their finite rotated derivatives
are controlled by the SAME twelve derivatives of Phi on A_H and the
fixed pole disks. In the conormal proof at X_1 the inverse derivatives
are bounded finite products of the actual variational inverse and its
coefficient derivatives; each difference from the sphere contains one
small factor. The complete Leibniz rule keeps r differentiated inputs.
At r=4 the correct signature is

    Lambda_X1^+- -Lambda_b^+- : A_H^(17/4) -> A_H^(13/4).

Here 17/4=p+4 and 13/4=p+3. There is no estimate on an undifferentiated
A_H^(1/4) input that replaces this signature.

For clarity apply the Green construction first to the SCATTERED field
w^+- with inner datum -q_a^+-. The outgoing/incoming outer condition is
imposed on this field only, never on U^+-=q^+-+w^+-. In the gauge
y=e^(s/2) M^1/2 w, the full equation is

    y=D f-G(V_Phi y)+Z[(B_Phi-B0)y(1)],
    f=Q^1/2 M_Q^1/2(-q_a),

with the endpoint notation y(1) referring to x=1, s=0. The original
form uses y(0) in the s-coordinate; these denote the same outer trace.

Define Y_j by sup_(0<=x<=1)||y(x)||_(w(x),p+j), j=0,4.
The p+4 potential preserves that polynomial order; (U2) at r=4 maps
the outer y value to its needed order p+3 load. The exact Green and outer
lift bounds therefore make the perturbation O(eps_Phi) on Y_4 and Y_0.
Their Neumann inverse gives the uniform actual field estimate at BOTH
orders. It compares the complex geometry to the sphere at the SAME Q.

Differentiate the exact radial kernels ONCE with respect to s. The
original all-degree estimate then costs at most C(l+1), for either sign;
therefore D_s, G_s and Z_s map the just used data to the increasing-width
order p+3 space. For G_s the derivative has a jump only on s=s'; splitting
the integral at x'=x gives the same absolute kernel bound on each side.
The first derivative introduces no delta source. The endpoint x=0 and
x=1 one-sided limits exist in the corresponding A_sigma^(p+3) and
A_H^(p+3) spaces: verify on finite harmonics, then use uniform operator
bounds and density. This proves boundary normal control, not merely an
interior normal estimate away from the walls.

The exact conversion is

    partial_nu w|r
       =(r sqrt J_r)^-1 e^(-s/2) M_r^-1/2
          [y_s-(1/2+M_s/(2M))y], r=Q or 1.

Both normals point outward from their material. The shell's inner
outward normal has the opposite sign in Green's formula, but its value
term vanishes because the total inner trace is zero. The conversion
retains Q at the inner wall, the radial derivative of the gauge, and
all true normal/Jacobian factors. Add the actual incident derivative
partial_nu q^+- to obtain the TOTAL normal a^+-,b^+-. Its source
composition and all finite needed derivatives are bounded by X_L on the
same fixed larger compact. Taking a difference from the spherical problem
at the same Q in the resolvent equation and differentiated kernels gives
the linear O(eps_Phi+eps_source) factor at these boundary spaces. Finally
the spherical q0 problem has only l=0,3 and changes O(|Q-qbar|) with Q,
giving exactly (U4). No uncontrolled angular-tail normal derivative is
discarded in this passage.

## 2. Exact normalization of BOTH low rows and the high sequence

The original D_n(u) and the compatibility coordinates are defined in the
UNNORMALIZED Legendre basis P_l. Use that basis for the following exact
identities; its Hilbert norm is
sum exp(2sigma n)(n+1)^(-1/2)|h_n|^2. This is equivalent to the normalized
Y_l0 convention of A_sigma^(1/4), with the already fixed conversion.

For f=sum f_l P_l, put hatf_l=Q^-l f_l and d_n(u)=D_n(u)/qbar^(n+1).
The ENTIRE augmented output identification is

    N_(Q,u) f = (Q hatf_1, Q^2 hatf_2,
                       {Q^2 d_n(u)^-1 hatf_(n+3)}_(n>=0)).       (T1)

It equals (f_1,f_2,{f_(n+3)/D_n(Q,u)}), exactly. Thus the two low rows
can be estimated from the same full Q^-N transport as the high rows, then
multiplied by their finite powers Q,Q^2. Those finite powers change by
O(|Q-qbar|). Both coordinate functionals are bounded on A_sigma with
uniform constants for sigma in its compact interval. They were never
discarded or frozen at the wrong modulus.

If every high sequence is instead written in normalized Y_l0 coefficients,
the exact row n+3 to n shift includes the additional diagonal
sqrt((2n+7)/(2n+1)). It is bounded above and below, independent of Q,u,
and must be included in an exact normalized-coordinate matrix. It has
no effect on the small-perturbation estimate or holomorphy. Formula (T1)
in the original P_l convention avoids this extra notation altogether.

This also clarifies the telescoping comparison in U8-U11: first bound
Q^-N times the FULL h-block difference on A_sigma, then apply (T1).
The high normalizer contributes its bounded Q^2/d_n and the shift; the
low normalizer contributes its bounded Q,Q^2 factors. For the control
columns G_j-P_j use the same identification. Since P1,P2 have no high
coefficients, their seed low coordinates are exactly unchanged. All
finite-to-infinite and infinite-to-finite couplings remain in the operator
being estimated.

## 3. Norm-local holomorphy at COMPLEX centers and equality across widths

Let S_c be any complex state satisfying the strict uniform neighborhood
conditions of U1-U11, at current width H and modulus Q_c. Choose

    sigma_c=H-2delta-Re log(1/Q_c)

as a CONSTANT for this local construction. On
|log Q-log Q_c|<delta/8 and a sufficiently small E_H state ball, its
required terminal widths sigma_c+Re log(1/Q) lie strictly below H-delta.
The operator estimates U1-U11 apply at every such local state with
input width sigma_c: just use that state's permitted terminal width,
which is below the available geometric width H. Thus the complete
inverse has the same uniform bound on ONE FIXED Banach space throughout
this local complex ball. It is not obtained by returning to a real center.

In that fixed space, each finite harmonic matrix entry of the kernels,
compositions, projections and exact normalizer is holomorphic. The radial
integrals use the fixed x interval [0,1], with s(x,Q) holomorphic in Q;
the uniform Green bounds give the needed local domination. All denominators
and branches stay in their fixed domains. For finite input/output vectors
scalar Cauchy integrals give bounded Taylor coefficients of the operator.
Their norm bounds extend by density; the uniformly bounded operator
Cauchy remainder tends to zero in operator norm. Hence Ltilde is
norm-holomorphic, not merely entrywise analytic. Its inverse is locally
norm-holomorphic by the resolvent identity and U11. The same proof applies
to the forcing; the Laurent output then lands holomorphically in
E_(H-8delta) using its explicit reserved margins.

Suppose two such local choices use sigma_1 and sigma_2 at an overlapping
complex state. Both solutions belong to A_min(sigma1,sigma2) x C^2 and
solve the SAME complete coefficient equations. U11 also supplies the
inverse at this smaller width, with the same actual Q and actual sources.
Their difference is in its kernel, so h_A and both d_j agree exactly.
The full R recovery gives the same h_B. The fixed Laurent formulas,
including f0=B0 and dQ=Q(A0-B0), then give the same meridian increment;
no unrecorded gauge freedom is introduced. The forward exterior inverse
likewise identifies the resulting w. This proves equality across widths,
not merely equality of two zero sets or agreement to leading order.

Consequently each finite iteration is one holomorphic map on the common
external domain whose pointwise existence and uniform bounds were proved
by U17-U18. Local state radii may shrink with delta_n; the induction still
defines that map for every external parameter in the SAME fixed domain.
Uniform convergence into E_Hinfty permits Banach Cauchy integrals on
fixed compact parameter polydisks there. Re log Q appears only in norm
choices and is never treated as a holomorphic function. This closes the
norm-local versus common-domain distinction explicitly.

## Exact scope of this closure

These additions address all three requested interfaces without adding
physical hypotheses, a source control, a finite tail truncation, or an
extra parameter assumption. The carrying conclusion remains regularity
of the actual selected section and its normalized core. Branch extraction,
physical budget on that extracted branch, final lead freeze, independent
nonauthor reconstruction, and any whole-object verification are separate.

# Final author theorem: actual selected parameter regularity

## statement

Retain the exact C095 seed, actual complete high-row and augmented inverse,
directed finite-data and infinite-tail hypotheses, corrected finite12
r=0,4 estimates, and fixed source/geometry/positive-width neighborhood
specified in this packet. For the SAME selected iteration with auxiliary
incident (1-t)q0(u,chi)+t exp(i x3), at v=1/10 and real u in [.08,.09],
there is a neighborhood of t=0 on which the selected meridian map Phi,
annular modulus Q and actual two real control coefficients c_sec depend
real analytically on the finite parameters (t,u,chi), with values in a
fixed positive-width geometry space. The full actual outgoing scattered
field, true normal/Jacobian data and barycenter recovery have at least
C1 dependence in their fixed pulled-back or separated-fluid norms.
In particular c_sec is C2, and c_sec/t extends analytically across t=0
with value C_seed(u)(cos chi,sin chi)^T. Both full zero walls, all angular
modes and all source/control/center derivatives are retained. Only the
scattered part is outgoing; the original coefficient-one plane occurs
only at its required endpoint t=1.

## proof

The exact seed interface fixes the full matrix, normalization and an
admissible uniform complex seed inverse. U1-U12 prove the COMPLETE
complex augmented inverse on the current moving input width, without
a delta-dependent inverse neighborhood. The technical closure proves
boundary p+4-to-p+3 normal control, exact low/high row identification,
norm-local holomorphy at complex centers and agreement across widths.
U13-U16 retain the actual tangential term, both companion fields and the
weighted bilinear flux to give the complete delta^-15 geometry and
delta^-40 residual estimates. U17-U18 close ONE common external complex
parameter neighborhood, before uniform convergence and Banach Cauchy
integrals prove analytic dependence of the SAME selected limit. Actual
forward exterior inversion and the explicit meridian and barycenter
formulas recover the stated physical derivatives. The identity
c_sec(0,u,chi)=0 and the displayed integral of partial_t c_sec give the
removable analytic normalized core. The entire proof, including the
weaker finite-C2 difference-quotient route and inverse derivative terms,
is included above.

## scope limitations and first remaining stage arrow

This theorem is an author proof candidate under the unchanged complete
old local premises. It has not received independent nonauthor review or
service acceptance. It does not prove a simple seed root, select an
actual zero-control branch, establish that branch's physical budget,
expand the old attained region, reach t=1/2 or t=1, or resolve CB/SC.
Exactly one first remaining stage arrow is: the actual normalized
analytic zero set -> a legitimate zero-control branch with physical
budget. That arrow belongs to the lead/B/C integration, not this role.