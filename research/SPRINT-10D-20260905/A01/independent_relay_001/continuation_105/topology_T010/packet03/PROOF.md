# Complete proof: analytic section, actual zero-control arc and protected local step

This object proves a local G1 result. It does not assert G2, an original-plane endpoint, or general CB/SC uniqueness. The precise theorem is stated at the end. All cited internal sources are reproduced in DEPENDENCIES.md and byte-bound in SOURCE_BINDING.json. The primary public theorem is fully stated at its used scope below; its original full paper remains LOCAL_ONLY at the bound workspace path. No historical verdict is a premise.

# Part I. Physical definitions and exact reused local premises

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

# Part II. Exact seed matrix, complete tail and complex parameter strip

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

This optional quantitative seed-domain proof agrees with Part III's generic
norm-continuity proof and may be used to fix a concrete u neighborhood.
It proves no order-one zero of det C_seed; its contribution is ONLY the
uniform complex seed inverse for the actual full pencil.

# Part III. Complete complexified inverse and the common parameter domain

## 1. Coordinates, sources and exact claim to be proved

Use all definitions from Part I: a,b,qbar,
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
using the fixed-width construction made explicit in Part IV. The outer required widths stay below the given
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
radial-chart and barycenter recovery from Part V is analytic into
fixed pulled-back Sobolev spaces and every fixed smaller permitted norm,
by the same holomorphic forward inverse. In particular the requested
C2 coefficient and C1 physical regularity hold with all real source and
center derivatives retained.

# Part IV. Endpoint normal spaces, low rows and holomorphic patching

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

# Part V. Physical recovery in fixed spaces

## Lemma 5: actual geometry, source center, and outgoing-field recovery

### Statement and proof

Fix H*<H_infty with H*>max_I log(1/Q)+sigma_*' for some sigma_*'>0.
The analytic map (Phi,Q,c) supplied by Parts III–IV gives C1 (indeed C2 in each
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

The same resolvent and composition constructions are holomorphic on the common parameter domain of Parts III–IV. Their real restrictions are therefore analytic, not merely C1. This statement uses the proved common domain and does not infer regularity from individual analytic iterates.

# Part VI. Normalized actual core and primary finite-dimensional arc

In this part AP denotes the analytic section and actual physical recovery proved in Parts III–V, including the original complete control expansion and small-positive-t zeros from Part I. It is not an extra analytic-regularity hypothesis.

## 3. The imported primary theorem and its applicability

paper_id=doi:10.1007/BF02699126; Edward Bierstone and Pierre D. Milman,
Semianalytic and subanalytic sets, Publ. Math. IHES 67 (1988), 5-42.
theorem_id=Theorem0.2; arXiv id: not applicable. Theorem0.2 is
RECTILINEARIZATION, not literally a theorem named curve selection.

Its complete used statement: if M is a real analytic manifold of pure
dimension m and X is a subanalytic subset of M, then for each compact
K subset M there are finitely many real analytic maps phi_i:R^m->M and
compact L_i subset R^m such that union_i phi_i(L_i) is a neighborhood
of K in M and each phi_i^-1(X) is a union of quadrants.

Definition2.1: semianalytic means locally a finite Boolean combination
of strict analytic inequalities, equivalently a finite union of sets
specified by finitely many analytic equalities and strict inequalities.
Definition3.1: subanalytic means locally a projection of a relatively
compact semianalytic subset in a product with a real analytic manifold.
Definition5.4: a quadrant is specified by a partition of coordinate
indices into zero, strictly positive and strictly negative coordinates.
The finite family includes lower-dimensional quadrants.

The complete primary proof on printed pp.32-33 and the supporting
definitions/proofs were read, as bound in the local primary-source reading record. Its mechanism is
finite differences of closed subanalytic sets, their subanalytic distance
functions, uniformization of the graphs to make those functions analytic,
and normal crossings after a proper analytic modification. Compactness
gives finitely many charts; the coordinate diffeomorphism
x -> epsilon x/sqrt(1+x^2) makes each chart an R^m map without changing
coordinate signs. The compact lift sets persist. It is those compact
lifts and quadrants, not an unstated infinite-dimensional theorem, which
are used in the proof below. The relevant extra assumption is the analytic section's real
analyticity in exactly three finite coordinates. C1 d from a C2 section
does not make this zero set semianalytic by these definitions.

## 4. The actual normalized zero set and complete arc proof

By Parts III–V, c_sec(0,lambda)=0 identically. Its convergent local power series
has zero t^0 coefficient. Division by t therefore defines the ACTUAL
analytic map

    d(t,lambda)=c_sec(t,lambda)/t,
    d(0,lambda)=C_seed(u)e(chi).

There is no new control and no change to its positive-t zero set.
The old local section provides exact zeros for every sufficiently small
positive t. Choose such t_n down to zero and their lambda_n in the
compact I_u x S1. A subsequence has limit lambda*. The uniform expansion
gives C_seed(u*)e(chi*)=0. The old endpoint determinants, positive at
.08 and negative at .09 with strict rational enclosures, are nonzero,
so u* lies in the OPEN interval. A local real phase chart at chi* gives
an accumulation point theta* in an open three-dimensional real manifold M.
Shrink M within the analytic section's domain and the old small-input section.

The exact set Z={theta in M:d1(theta)=d2(theta)=0,t>0} is semianalytic
and locally subanalytic by the definitions just stated. Apply BM0.2 to
X=Z and K={theta*}. For all large n choose a compact lift y_n in some L_i
with phi_i(y_n)=theta_n. Pass to a subsequence with one i, then by
compactness to y_n->y0 in L_i. Continuity gives phi_i(y0)=theta*.
There are finitely many quadrants; a further subsequence belongs to one
Q in phi_i^-1(Z), with y0 in its closure. Choose one of its points y1.
Set

    gamma(s)=phi_i(y0+s(y1-y0)).

For s near zero this map is analytic. For 0<s<=1 each zero coordinate
remains zero and each sign coordinate has its required strict sign,
because y0 has the weak sign and y1 has the strict sign. Thus the segment
lies in Q and gamma(s) lies in Z. The lift y0 need not be the origin.

Write gamma(s)=(t(s),u(s),chi(s)). Since t(0)=0 and t(s)>0 for small
positive s, its analytic series has a finite first nonzero term

    t(s)=s^m a(s), m>=1, a(0)=a_m>0.

Then t'(s)>0 after shrinking the arc. Its inverse parametrizes ALL
0<t<tau1=t(s1), not merely a discrete subsequence. The coefficients
c_sec vanish exactly there. Nothing proves m=1 or an actual simple
zero of det C_seed. The graph lambda(t) can be ramified at zero and is
only asserted continuous there, analytic for positive t.

# Part VII. Complete high-response core and the actual control matrix

## State and operator domain

Use the actual C095 meridian configuration (Phi,Q) in its fixed twelve-derivative analytic neighborhood with H-log(1/Q)>sigma_*>0, fixed v=1/10, u in [2/25,9/100], and phase chi. Q is the geometric modulus, whereas Q_j are the two entire incidence controls. The actual section solves both complete walls for

    I=(1-t)q0(u,chi)+t p+sum_j c_sec,j Q_j(u,chi), p=exp(ix3).

There is NO factor (1-t) in front of c_sec,j in this convention. Some C102 source coordinates instead use I=(1-t)(q0+sum c_j Q_j)+t p; there c_sec=(1-t)c. Do not transfer a derivative matrix between these conventions without the factor and its derivative.

Let E=Tr_B P_A be actual whole-boundary outgoing propagation, M f=f_B-E f_A, a_S=e^(-i chi) partial_nuA U, b_S=e^(-i chi) partial_nuB U. Normals point out of each material. Surface measure is the actual dS, not dOmega. Define

    R F=Re F-(u/v)Im F, S F=Im F/v,
    b_R=R b_S, b_I=S b_S, J F=S F-(b_I/b_R)R F,
    c0=v alpha/gamma,
    A_S h=c0 J E(a_S h), e_S(f)=c0 J M(e^(-i chi)f).

Only b_R is inverted, with its proved full complex-domain lower bound. Neither complex normal a_S nor b_S is divided out. At the seed b_R=alpha, and a_S=gamma(1+zeta P3), b_S=alpha+beta zeta P3.

On the current common meridian coordinate, normalize row n+3 by D_n(Q)=(Q/Qbar)^(n+1)D_n(u). Use the actual shape high operator B_S=N_Q P_ge3 A_S is the full isomorphism proved on the old local neighborhood. For any entire incident variation f, define

    h(f)=B_S^(-1)N_Q P_ge3 e_S(f),
    C_S(f)=(A_S h(f)-e_S(f))_(1,2),
    k(f)=-R[M(e^(-i chi)f)-E(a_S h(f))]/b_R.

Every high degree is solved. C_S is real-linear, generally not complex-linear. After radial reparametrization the profiles Pj,S are the actual transported P_j, not new freely chosen spherical profiles.

## The Q response and section derivative

The actual 2x2 real matrix is

    K_Q(S,lambda)=[C_S(Q_1), C_S(Q_2)].                 (C1)

At the exact seed, e_S(Q_j)=P_j, the high solution is zero, so K_Q=-I. This follows directly from

    Q_j=e^(i chi) gamma zeta/[alpha v Delta_j] j_j(r)P_j(mu),
    Delta_j=j_j(b)-E_j j_j(a),
    e^(-i chi) M Q_j=gamma zeta P_j/(alpha v),
    Im((alpha+beta bar(zeta)P3)zeta)=alpha v.

Delta_j is nonzero for j=1,2 by the explicit radial formulas in an:controls. On the proved old small neighborhood, the complete normalized operator perturbation gives K_Q=-I+O(eta), where eta includes geometry, modulus, input, and center after translation. If ||K_Q+I||<1/2 then ||K_Q^(-1)||<=2 in that same chosen Euclidean operator norm. The bound requires the actual operator estimate, not entrywise numerical resemblance.

By Parts III–V this selected section is differentiable in a real parameter direction v_par=(dot t,dot u,dot chi). The explicit incident derivative before dot c_sec is

    f0=dot t(p-q0)+(1-t)(partial_u q0 dot u+i q0 dot chi)
         +sum_j c_sec,j(partial_u Q_j dot u+i Q_j dot chi).

Here partial_u Q_j=Q_j/zeta is an explicit complex-valued entire field multiplied by the REAL dot u; it does not grant a complex control. Differentiating the complete two-wall zero and solving its unique high rows gives exactly

    C_S(f0)+K_Q D c_sec[v_par]=0.                     (C2)

Thus D c_sec=-K_Q^(-1)C_S(f0), with the full high-row solution inside each column. Parameter derivatives of projections, profiles, or row normalization multiply the original zero residual and do not add a term to this first derivative equation. Derivatives of Q_j multiplied by nonzero c_sec must remain.

At c_sec=0 and t>0 set d=c_sec/t. Then

    t K_Q Dd[v_par]=-C_S(dot t(p-q0)
                          +(1-t)(partial_u q0 dot u+i q0 dot chi)). (C3)

This is the precise bridge to the C104 compatibility core. Neither c_sec nor d equals C104's C_S. Equation (C3) becomes a physical branch tangent only when the selected map's differentiability and the actual zero branch have been proved. K_Q being invertible permits augmented incidence corrections; it does not solve the u/chi zero-control problem.

## Weighted constant, actual area, and outgoing reconstruction

At a complete zero state write e^(-i chi)U=U_R+zeta U_I with real shell solutions. Green against U_R,U_I gives

    integral_B b_R e_S(f)dS=integral_B b_R A_S h dS=0.

If A_S h-e_S(f)=C0+C1 P1,S+C2 P2,S, then

    omega_j=integral_B b_R Pj,S dS / integral_B b_R dS,
    C0=-omega_1 C1-omega_2 C2.

The nonzero denominator is inherited from the actual local normal/flux margin. Outer real recovery consequently gives the whole function identity

    M f+L_S(h,k)=sum_j Cj psi_j,S,
    L_S(h,k)=-E(e^(i chi)a_S h)+e^(i chi)b_S k,
    psi_j,S=-e^(i chi)zeta/c0 (Pj,S-omega_j).          (C4)

This uses actual normals, both complete walls, and every angular mode. The outgoing Eulerian correction is exactly

    dot w=P_A[-f_A-partial_nuA U h].                 (C5)

Its full exterior field, including fixed-sphere Cauchy data and all far-field modes, comes from the same physical inverse. Total dot U=f+dot w is not called outgoing.

## Center, plane normalization, and source motion

For the uncentered inner material let z be its true axial volume barycenter. Translate coordinates by -z e3 and multiply the field by exp(-iz). Then p remains coefficient-one, q_z=exp(-iz)q0(x+ze3), Q_j,z=exp(-iz)Q_j(x+ze3), and I_z=(1-t)q_z+t p+sum c_sec,j Q_j,z.

At the centered state, set tau_i=e3.nu_i. A pre-centering real speed pair (h,k) has

    s=|A|^(-1) integral_A x3 h dS,
    X_A=h-s tau_A, X_B=k-s tau_B, ell(X_A)=0.

The divergence theorem gives ell(tau_A)=1. With D=partial_3-i,

    L_S(tau_A,tau_B)=M(D I_z)
      =(1-t)M(Dq_z)+sum c_sec,j M(DQ_j,z).            (C6)

Hence (C4) is

    M(f0+sum dot c_sec,j Q_j,z+s D I_z)+L_S(X_A,X_B)
       =sum Cj psi_j,S.                              (C7)

On a zero-control branch the sum with c_sec and dot c_sec vanishes, but s(1-t)Dq_z remains. One may use (h,k) with f0 or (X_A,X_B) with f0+s D I_z; adding s twice is wrong. The source-center response has zero core because its complete response is -tau, yet its physical coordinate cost is not zero.

# Part VIII. Uniform physical Taylor and centered differentness

## 1. Precise inputs and coordinates

Use the normalized Helmholtz equation Delta+1, the exact C095 radii a,b, the coefficient-one fixed direction p=exp(ix3), and the entire source

    q0(lambda)=exp(i chi)[-i H0(a) J0-i zeta H3(a) J3],
    J_l(x)=j_l(|x|)P_l(x3/|x|), zeta=u+iv, v=1/10.

Every J_l is defined by its entire solid-mode series. The real parameters lambda(s) remain in the compact old source cylinder and tend to lambda*. The old seed physical field U0(lambda) vanishes on both spheres for EVERY lambda, so

    M0 q0(lambda)=0                                (D1)

is exact, not an asymptotic at lambda*. Here M0 f=f|b-E0(f|a), and E0 is the full outgoing propagation from radius a to b.

Suppose the actual supplied zero-control arc has t(s)=kappa s^m+O(s^(m+1)), kappa>0, m>=1, and t_s>0 for small positive s. Let its centered radial walls and its recovered source-center parameter satisfy

    rho^c(s)=t(s)V^c(s), z(s)=t(s)Z(s),
    V^c(s)->V^c(0) in C3 pair space, Z(s)->Z(0).     (D2)

For the temporal conclusion additionally require V^c(s) differentiable with bounded derivative and t/t_s=O(s). These follow from the analytic section/arc premise in RAMIFIED_PHYSICAL_BUDGET_007, not from a merely continuous selection. The variable z is the barycenter of the UNcentered inner material. The centered inner material has barycenter zero. The centered source is

    q_z(lambda;x)=exp(-iz)q0(lambda;x+z e3),
    g=(1-t)q_z+t p.                                (D3)

The map translates both old bodies by -z e3 and multiplies the translated field by exp(-iz); thus the unit plane is invariant. In particular the regular source center is at -z e3, and

    partial_z q_z|z=0=(partial_3-i)q0=:Dq0.         (D4)

The sign of zDq0 is POSITIVE. Replacing it by minus would correspond to a different coordinate transformation.

## 2. Actual Taylor operator and material-normal signs

For two small centered radial graph displacements rho=(rho_A,rho_B), define

    M_rho f=f|boundaryB_rho
             -Tr_boundaryB_rho P_(A_rho)[f|boundaryA_rho].

All outer traces are in A_rho's actual fluid, with a uniform positive separation from its material. The total solution is f+P_(A_rho)[-f|A_rho]. Only its scattered part is outgoing.

At the zero seed for q0(lambda), write

    a_lambda=partial_nuA U0(lambda)|a,
    b_lambda=partial_nuB U0(lambda)|b,

where BOTH normals point outward from their respective materials, hence radially outward on these spheres. For a real radial displacement pair h, the complete first derivative of M_rho q0 at rho=0 is

    M0'[h]q0(lambda)
       =-E0(a_lambda h_A)+b_lambda h_B=:L_lambda h. (D5)

Proof: differentiate the inner zero in a pulled-back fluid collar. The Eulerian derivative has incident derivative zero, is outgoing, and has inner trace -a_lambda h_A. Whole exterior uniqueness gives its field P_a[-a_lambda h_A], and its evaluation at the displaced outer wall adds +b_lambda h_B. This gives the minus inner / plus outer signs in(D5). These are material-normal signs; the outward normal of the shell on its inner component is opposite, and must not be inserted into(D5).

For a further independent sign check, differentiating the explicit synchronized translation of U0 yields

    L_lambda(tau_A,tau_B)=M0 Dq0(lambda),
    tau_i=e3.nu_i.                                (D6)

Indeed DU0 has incident Dq0 and inner value a_lambda tau_A, since U0=0 there. Therefore DU0 is the total solution for incident Dq0 plus the outgoing field with inner trace a_lambda tau_A. At b this gives b_lambda tau_B=M0Dq0+E0(a_lambda tau_A), precisely(D6). Equivalently uncentered first walls V^u and centered first walls V^c are related by V^u=V^c+Z tau. Both checks give the same positive center term.

## 3. Uniform remainder without differentiating lambda(s)

There is a fixed C>0 on the small old C3 geometry neighborhood and compact source cylinder such that the pulled outer trace satisfies

    M_rho q_z(lambda)
      =L_lambda rho+z M0Dq0(lambda)+R,
    ||R||_L2(S2)<=C(||rho||_C3²+|z| ||rho||_C3+z²). (D7)

Also M_rho p=M0p+O(||rho||_C3) in the same norm. The constants are uniform in lambda; no derivative of lambda is used.

Here is the domain justification. Choose fixed reference collars around r=a and r=b, an enclosing sphere R>b, and a smooth cutoff deformation of the truncated reference fluid exterior a<r<R that carries the inner boundary to A_rho and is the identity near the outer collar and r=R. Its Jacobian stays invertible in the fixed small C3 ball. The pulled variational coefficients are det(DPsi)DPsi^-1DPsi^-T and det(DPsi), with the exact full outgoing spherical DtN at R. Their first and second norm Taylor bounds and the resolvent identity give the same bounds for the actual exterior solution with the pulled entire Dirichlet input. All lambda-dependent sources and their spatial derivatives are uniformly bounded on the fixed larger entire-input compact.

Near B the physical deformation can be the identity for the forward inner problem; all such B collars remain fluid for every A_rho under consideration. Interior elliptic estimates there upgrade the variational Taylor remainder to a fixed C1 or L2 outer-trace estimate, and ordinary Taylor evaluation at the B radial graph supplies its own quadratic term. At A the derivative is defined by the pullback and its one-sided fluid trace. No nonzero-rho field is evaluated inside its moving solid, and no field is continued through an opponent's solid. Cross terms with z follow by the ordinary entire-source expansion(D4) and uniform operator continuity. The actual area/Jacobian factors are contained in the pulled variational operator; they are not frozen to flat measure.

This proves(D7) using a forward physical Taylor estimate, not a derivative of the selected roots. Because of(D1), there is NO term [M0q0(lambda(s))-M0q0(lambda*)]/t to estimate: both expressions are exactly zero. Even a poorly differentiable lambda(s) cannot spoil that cancellation.

Use the exact complete state equation M_rho g=0, substitute(D2)-(D3), and divide by t>0. Since ||rho||+|z|=O(t), (D7) yields

    (1-t)[L_(lambda(s)) V^c(s)
                 +Z(s) M0Dq0(lambda(s))]
                       +M0p+O(t)=0.                (D8)

The remainder is uniform in the whole outer L2 trace. Taking s down to zero gives

    L_(lambda*) V^c(0)+Z(0) M0Dq0(lambda*)+M0p=0.  (D9)

No lambda_t or selected-root derivative occurs in(D8)-(D9).

## 4. The complete plane forces a nonzero centered coefficient

The regular-wave identity

    partial_3 J_l=[l/(2l+1)]J_(l-1)
                        -[(l+1)/(2l+1)]J_(l+1)

follows from the spherical radial and Legendre recurrences (at l=0 only the second term occurs). Thus Dq0 involves only degrees0,1,2,3,4. Since M0 is the complete spherical diagonal map, M0Dq0 has no degree7. In fact its degrees0 and3 vanish by the exact resonances, but that additional cancellation is unnecessary here.

The coefficient-one plane mismatch has its exact degree7 coefficient

    (M0p)_7=15 i^7[j7(b)-E7 j7(a)]
           =15 i^8 phi7(b)/H7(a).                  (D10)

H7(a)!=0 by the real Wronskian. If phi7 vanished at both a and b, its real radial ODE, multiplied by phi7 and integrated, would give

    0=integral_a^b [r²(phi7')²+(56-r²)phi7²]dr>0,

since the exact seed has b²<49<56 and phi7'(a)=-a^-2. Hence phi7(b)!=0. This is an exact all-degree radial argument specialized to one necessary coefficient, not a sampled scattering residual.

If V^c(0)=0 as a pair of whole functions, (D9) would reduce to Z(0)M0Dq0+M0p=0. Its degree7 coefficient contradicts(D10). Therefore

    V^c(0) != 0.                                   (D11)

The actual walls may have infinitely many angular modes. No truncation of their equations has been made; one bounded Legendre coefficient functional detects this impossibility. This proves a differentness witness only, not a new uniform quantitative lower-cost theorem.

## 5. One fixed functional varies on the whole small interval

For t>0 differentiate the actual identity rho^c=t V^c(s(t)):

    rho_t^c=V^c(s)+(t/t_s)V_s^c(s) -> V^c(0).       (D12)

The convergence uses precisely the bounded s derivative and t/t_s=O(s), not bounded lambda_t. Let v0=V^c(0) in the real L2 wall-pair space, with v0!=0 by(D11). Define the fixed bounded REAL functional

    ell(h)=<h,v0>/||v0||.

After reducing t_* once, ell(rho_t^c)>=||v0||/2 for every 0<t<t_*. The bounded derivative gives absolute continuity through t=0, so for EVERY 0<=t0<t1<=t_*,

    ell(rho^c(t1)-rho^c(t0))
                         >=(t1-t0)||v0||/2>0.       (D13)

Consequently the centered material PAIR strictly changes along the entire selected small interval. This is independent of the positive nesting gap that already makes A(t) different from B(t) at each fixed t. The full outgoing field and equal auxiliary far fields at a fixed t are those of the supplied exact section; varying t changes the auxiliary incident, so(D13) is not an original-plane nonuniqueness theorem.

## Dependency and scope conclusion

This proof uses the exact C095 seed identity, its complete full-plane mismatch, standard radial recurrences proved in the original source, the original actual forward Taylor/variational chain, and the supplied arc/factorization premises. It does NOT use any C104 lower-cost statement, constant, or acceptance. It may replace PHYSICAL_BUDGET_003's optional C104 temporal-differentness paragraph once the relevant branch premises are established. RAMIFIED_PHYSICAL_BUDGET_007 section6 is consistent with this derivative-free-in-lambda proof.

The actual zero-control arc premise used in this part was proved in Part VI. No G2, t=1 endpoint or original CB/SC conclusion follows. Reproduction consists of the explicit domain pullback Taylor estimate, identities(D1)-(D10), and the real functional integration(D12)-(D13); no computation or service request was needed.

# Part IX. Actual ramified rates, source integrability and finite nonlinear step

Use the arc just proved in Part VI, with t(s)=kappa s^m+O(s^(m+1)). Shrink s_* so (kappa/2)s^m<=t(s)<=(3kappa/2)s^m and (m kappa/2)s^(m-1)<=t_s<=(3m kappa/2)s^(m-1). Let L bound |lambda_s|. These give t/t_s<=3s/m and |lambda_t|<=2L s^(1-m)/(m kappa). Thus the formulas labelled P1–P2 in the following derivation refer to these inequalities, not an omitted assumption.

## 3. Physical recovery, true center and bounded geometry rate

Choose fixed smaller spatial widths below the retained analytic annulus/inner width, and fixed pulled-back exterior spaces. Let G contain Phi,Q, the two uncentered and centered radial wall functions, and the true uncentered inner barycenter z. Use a fixed strong product norm; its radial components dominate C3 and sup norms, with chart constants absorbed once. Radial reparametrization is analytic in these fixed smaller spaces because the seed radial/angular Jacobians are nonzero. The true barycenter is

    z=[(1/4)int_S2 mu (R_A^unc)^4 dOmega]
           /[(1/3)int_S2 (R_A^unc)^3 dOmega].

Its volume denominator stays positive. Its material derivative is

    z_t=Vol(A)^-1 int_boundaryA (x3-z) h_A dS,

with actual area and material-outward normal velocity. Center BOTH bodies by -z e3. The analytic seed geometry is independent of lambda; analytic division by t in the fixed Banach space gives

    G(t,lambda)=G_seed+t W_G(t,lambda).

Let B0, Bt and B_lambda be suprema of ||W_G||, ||partial_t W_G|| and ||D_lambda W_G|| on one smaller compact parameter box containing the arc. These are finite ACTUAL constants supplied by the analytic section, not free velocity hypotheses. Then

    G_t=W_G+t partial_t W_G+t D_lambda W_G lambda_s/t_s,
    ||G_t||<=B0+t Bt+(3/m)B_lambda L(2t/kappa)^(1/m)=:V(t).              (P3)

Thus G is C1 in t through zero, with derivative W_G(0,lambda*), even when lambda_t is unbounded. Its cumulative upper bound is

    I(t0,t1)=B0(t1-t0)+(Bt/2)(t1^2-t0^2)
       +[3 B_lambda L/(m+1)](2/kappa)^(1/m)
                         [t1^(1+1/m)-t0^(1+1/m)].                   (P4)

One fixed positive physical width eta is retained throughout. Its local loss rate is W_width=0. This is a restriction within the old construction's already retained width, not a recovered or enlarged region. Actual normal speeds follow by dotting the derivatives of the actual wall embeddings with their actual normals; their fixed norm bounds follow from (P3). The conformal inner embedding derivative includes Phi'(Q exp(+-i theta))Q_t exp(+-i theta).

## 4. Exact source/control bridge after centering

Synchronize the spatial translation and phase:

    q_z(lambda;x)=exp(-iz)q0(lambda;x+z e3),
    Q_j,z(lambda;x)=exp(-iz)Q_j(lambda;x+z e3),
    w^c(x)=exp(-iz)w^unc(x+z e3).

This leaves p=exp(ix3) unchanged. D=partial3-i, so partial_z q_z=Dq_z with a PLUS sign. The regular/source expansion center is -z e3. On the actual zero arc the centered incident is I=(1-t)q_z+t p and its exact derivative is

    f_true=I_t=p-q_z+(1-t)[q_z,u u_t+i q_z chi_t+z_t Dq_z].            (P5)

For the current centered walls define E=Tr_B P_A, Mf=f_B-E f_A, and

    L(h_A,h_B)=-E(a h_A)+b h_B,
    a=partial_nuA U, b=partial_nuB U.

Both normals are material-outward. Set tau_i=e3.nu_i. Differentiating D U, or the synchronized translation, gives the exact whole-function identity

    L(tau_A,tau_B)=M D I=(1-t)M Dq_z.                                (P6)

The plane is killed by D. If h denotes the uncentered normal rate transported to current centered coordinates, and X=h-z_t tau the centered rate, then Lh+Mf0=0 with

    f0=p-q_z+(1-t)(q_z,u u_t+i q_z chi_t)

is exactly equivalent to LX+Mf_true=0. Hence the displayed positive sign and source-centering formula agree; the source-center derivative occurs ONCE. The actual outgoing Eulerian derivative on the fluid is P_A[-f_true|A-a X_A]. It is defined by differentiating the pulled-back forward inverse and then the Eulerian field; no nonzero-parameter solution is evaluated inside its moving solid to justify this formula.

Let C_S(f) be the actual two-row compatibility response after the FULL high solve in Part VII and K_Q=[C_S(Q_1,z),C_S(Q_2,z)] at a centered state. The shifted sources in this formula are essential. At the seed K_Q=-I; the complete perturbation keeps it invertible in a fixed smaller neighborhood. C_S is real-linear, not complex-linear, and is not c_sec. Differentiating the actual augmented section at c_sec=0 gives

    C_S(f0)+K_Q D c_sec[(1,u_t,chi_t)]=0,
    t K_Q Dd[(1,u_t,chi_t)]=-C_S(f0)=0.                              (P7)

The last zero is the derivative of the extracted ACTUAL zero arc. It asserts no free choice of u_t,chi_t and no invertible finite-parameter root Jacobian. All terms c_sec,j DQ_j vanish only because c_sec is identically zero along this arc. Off the arc, both control derivatives and all source-center terms in Part VII remain required.

For the actual transported profiles, the weighted constant is

    C0=-sum_j omega_j Cj,
    omega_j=int_B b_R Pj,S dS/int_B b_R dS.

The identity follows from the complete shell Green relation, retaining the inner normal source; actual real normal displacements contribute no imaginary normal-flux defect. Since both Cj are zero, the constant is zero. Actual areas, full high/low rows and both walls are retained. This does not divide by a possibly zero individual complex normal.

## 5. Source and full-field rate budgets, and an interior generating sphere

On the fixed entire-input compact, q_z, q_z,u, i q_z and Dq_z are uniformly bounded. Equations (P2)-(P5) give

    int_(t0)^(t1)||I_t||_input dt
       <=C[(t1-t0)+L(s1-s0)+I(t0,t1)].                              (P8)

The actual outgoing field has analytic recovery in fixed pulled-back truncated-exterior norms and full enclosing-sphere Cauchy/far-field norms. Write w(t,lambda)=w0(lambda)+t W_w(t,lambda). The seed w0 depends on lambda, so its derivative contributes D_lambda w0 lambda_t. That term is generally unbounded at zero but has dt integral at most C L(s1-s0). The remaining terms have the form of (P3). Thus the COMPLETE field and its complete radiation data have finite variation. A bound on geometry rates is not a bound on source or field rates at zero.

The old actual-source continuation lemma supplies the full coefficient estimate

    |c_l|<=C M(l+1)^4 R_conv^l/(2l+1)!!,
    R_conv=A exp(-eta_source)<a,

after fixing source width and A>a close enough, then shrinking the actual small radial neighborhood. The entire affine source is uniformly bounded on the required larger source compact. Choose ONCE R_gen with

    R_conv<R_gen<inf_(arc,omega) R_A^unc(omega).

The complete outgoing series, including all derivatives on |x|=R_gen, converges there. Its actual Dirichlet trace on that sphere generates the same whole exterior field; all real positive H_l(R_gen) are nonzero. The closed generating ball lies strictly inside A. No data at the open convergence threshold are used. After centering, translate its center to -z e3, preserving the clearance. This is the proved actual-source representation, not an evaluation of an opponent's physical solution in its solid.

## 6. Nonzero centered motion without C104

Write the centered radial wall pair as rho^c=t V^c(s), the true center as z=t Z(s), with both coefficient functions analytic in s. The exact seed identity M0q0(lambda)=0 holds for EVERY lambda. The actual forward Taylor estimate on a fixed C3 geometry neighborhood and compact source cylinder is

    M_rho q_z(lambda)=L_lambda rho+z M0Dq0(lambda)+R,
    ||R||_L2<=C(||rho||_C3^2+|z| ||rho||_C3+z^2),
    M_rho p=M0p+O(||rho||_C3).

Part VIII gives the full domain derivation: a cutoff deformation of the actual inner-fluid exterior, identity near the outer collar and enclosing sphere, with the full spherical outgoing DtN, the pulled Jacobians and resolvent Taylor estimate; outer evaluation occurs in a collar uniformly separated from the inner material. The one-sided inner trace supplies the shape derivative. This is uniform in lambda and never differentiates a selected root.

Divide the exact whole zero equation M_rho[(1-t)q_z+t p]=0 by t. The seed cancellation is exact at lambda(s), so the limit is

    L_lambda* V^c(0)+Z(0)M0Dq0(lambda*)+M0p=0.                       (P9)

The centered source term has the plus sign checked in (P6). Dq0 has degrees at most four, by the exact regular-wave derivative recurrence. But

    (M0p)_7=15 i^8 phi7(b)/H7(a) !=0.

The real Wronskian gives H7(a)!=0. If phi7(b)=0, its radial equation integrated against phi7 would imply

    0=int_a^b [r^2(phi7')^2+(56-r^2)phi7^2]dr>0,

because phi7'(a)=-a^-2 and b^2<49<56. For the last bound, pi^2<10 gives T=(-15+sqrt(160pi^2-375))/4<5; then pi<22/7 gives b<22/7+sqrt((22/7)^2+5)=22/7+27/7=7. This uses no scan or numerical residual.

Thus V^c(0)!=0. Since t/t_s=O(s) and V_s^c is bounded,

    rho_t^c=V^c(s)+(t/t_s)V_s^c(s)->v0:=V^c(0).

For the fixed real L2-pair functional ell(h)=<h,v0>/||v0||, reduce s_* once so ell(rho_t^c)>=||v0||/2 throughout (0,T]. It follows for EVERY 0<=t0<t1<=T that

    ell(rho^c(t1)-rho^c(t0))>=(t1-t0)||v0||/2>0.                    (P10)

This gives temporal differentness of the centered pair from the full equation. It is separate from A(t)!=B(t), which follows from the nesting gap. No C104 estimate or acceptance is a carrying dependency.

## 7. Fixed normalized operator budget: precise reading of the local step

Do not infer control of an analytic weighted inverse from only a C3 wall displacement. Instead choose a FIXED sigmahat>0 with

    sigmahat+sup_theta log(1/|Q(theta)|)<H_retained

with strict slack on a small compact parameter box containing the arc. Use the actual Q-dependent normalizer (Parts III–IV equation C6), but put its domain and identified range on the same fixed A_sigmahat^p x C^2. Choose a fixed output normal width above all sigmahat+log(1/|Q|) and below H_retained. The actual analytic section composed with the complete normalized operator, normals, weighted constant and true K_Q maps is holomorphic on a neighborhood of this box, into fixed spaces. Consequently its finite-parameter derivative has a finite supremum C_op there.

For two arc points this gives, componentwise in the appropriate fixed norms,

    ||O(theta(s1))-O(theta(s0))||
       <=C_op[(t1-t0)+L(s1-s0)].                                  (P11)

The line segment estimate is made in a smaller convex parameter box where the composite is defined. No moving-width norm is differentiated. The bound with the additional nonnegative I(t0,t1) therefore follows. This direct composite-parameter proof also avoids requiring the small physical radial width by itself to control an arbitrary normalized operator. Alternatively one may include the necessary strong analytic geometry norm in G before applying (P3).

At the seed/full local neighborhood the complete inverse Neumann margin, b_R nonzero multiplier margin, weighted denominator and K_Q inversion margin are positive. Their bounds persist at an actual positive state and have the continuity budget (P11), without a root-Jacobian claim.

## 8. An explicitly specified actual positive state and nonlinear step

After the shrinkings above, set s0=s_*/4, t0=t(s0)>0, and S0 equal to the actual entire section state at theta(s0). This is an attained state specified by its existence domain, not guessed coordinates. Let r0>0 be its minimum uncentered inner radius, src0 its generating-ball clearance, g0 its Euclidean nesting gap, j0 its remaining geometry/chart margin, beta0 its minimum normalized operator/projection margin, and mu0 its parameter-box margin. All are positive by the proved section neighborhood.

On [s0,s_*/2] set M_t=sup t_s, Vbar=sup max(1,V(t)), and

    Dg=1+Vbar M_t, Do=1+C_op(M_t+L), Dp=1+M_t+L.

These are finite constants of the actual branch. Define

    delta_s=min{s_*/8, r0/(4Dg), src0/(4Dg), g0/(8Dg),
                         j0/(4Dg), beta0/(4Do), mu0/(4Dp)},
    s1=s0+delta_s, t1=t(s1).

Then delta_s>0, s1<s_*/2 and t1>t0. The endpoint S1 is the actual section evaluated at s1. Equations (P3)-(P4) and (P11) give the finite displacement and all parameter/operator margins. In particular

    gap(t1)>=g0-2 I(t0,t1)>=3g0/4,
    clearance(t1)>=src0-I(t0,t1)>=3src0/4.

Radius, chart and operator margins retain at least a positive fixed fraction, and eta remains fixed. The same inequalities apply throughout the intervening arc. The t endpoint is not constructed by integrating an unsolved linear shape equation. All exact zeros are provided by the selected analytic section and actual arc; (P7) checks their derivative interface.

For topology, a positive small smooth radial graph is carried from its reference ball by a radial cutoff map that is the identity near the origin and adds the boundary radial displacement in an annular collar. Its radial derivative remains positive by the established small C1 norm, and its angular map is the identity. It is a diffeomorphism of the ball and extends to an ambient diffeomorphism. Thus each material is a genuine ball-like smooth domain with connected boundary and simply connected interior. Radial escape gives its COMPLETE exterior connected. Positive Euclidean separation prevents contact or crossing of the two nested bodies. Their common translation does not change any distances or topology.

The interior generating ball remains inside A, so no source is exposed. The outgoing field of A restricts to the complete exterior of B and vanishes with the same incidence on B; exterior uniqueness gives exactly the same scattered field and full complex far field for these two different AUXILIARY-incidence obstacles. Formula (P10) also makes S1's centered pair different from S0's. A positive remaining chart/parameter/operator margin and s1<s_*/2 provide an explicit local next-step reserve. This reserve remains inside OLD SECTION.

# Part X. Scope and normalization back to the fixed data

For fixed original k>0,d choose Oe3=d and x=Oy/k. Radii, gaps, centers and physical wall lengths scale by 1/k; the plane is exp(ik d.x). The actual incident on this branch remains (1-t)q_z+t p. Only at t=1 would the auxiliary source disappear. Each selected material is diffeomorphic to a ball, has connected whole boundary and connected complete exterior, hence satisfies both the selected SC and CB conditions. This is not a reduction of those full classes.

The exact normalized-core root is supplied by the analytic arc, not by a simple determinant root. The complete physical response core is related to d by the actual Q-response matrix in Part VII, and is never identified with c_sec. The actual positive state and finite step in Part IX use only the original local neighborhood. No larger protected interval, t=1/2, t=1 or cumulative endpoint cost has been proved.

The first open G2 arrow is a protected actual state region and zero-control continuation beyond the old SECTION with the complete operator, analytic-width, source and geometric bounds there.

# Main theorem

## statement

Fix the exact C095 seed radii

 T=(-15+sqrt(160 pi^2-375))/4,
 a=-pi+sqrt(pi^2+T), b=a+2pi, Qbar=a/b,

and v=1/10, u in [2/25,9/100], chi modulo2pi. Let H_l=j_l+i y_l, zeta=u+iv, gamma=-a^-2, alpha=-(ab)^-1, beta=-1/(b^2 E_3), E_l=H_l(b)/H_l(a). Define the entire inputs

 q0=e^(i chi)[-i H0(a)j0(r)-i zeta H3(a)j3(r)P3(mu)],
 Q_j=e^(i chi)gamma zeta j_j(r)P_j(mu)/[alpha v(j_j(b)-E_j j_j(a))], j=1,2,
 p=exp(ix3), g_t=(1-t)q0+t p.

The solid modes are defined by their entire power series. Use the same complete C095 selected iteration, with its fixed meridian widths, full shifted inverse, actual outgoing field and exact finite seed data, and with incident controls added as c_sec,1 Q1+c_sec,2 Q2. No factor 1-t multiplies c_sec. All degrees remain.

The conclusions are as follows.

1. After one uniform shrinking of the original local input neighborhood, the SAME selected (Phi,Q,c_sec) is real analytic in finite (t,u,chi) near {0} times the full parameter cylinder, with values in one fixed positive-width meridian Banach space with twelve controlled derivatives. Actual wall embeddings, normals, areas and true barycenter are analytic on fixed smaller spatial domains. The full outgoing field is analytic in a fixed pulled-back H1 space on a TRUNCATED exterior, with the exact outer outgoing DtN condition and its complete value/normal data on a fixed enclosing sphere. In particular the required coefficient C2 and physical C1 assertions hold. This is proved by a common complex parameter domain for the complete selected iteration, not by merely analytic finite iterates.

2. The ACTUAL map d=c_sec/t has a removable real analytic extension at t=0, with d(0,u,chi)=C_seed(u)(cos chi,sin chi). There exist an interior lambda*=(u*,chi*), an integer m>=1, kappa>0 and a real analytic parameter arc (t(s),lambda(s)), 0<=s<=s_*, such that t(0)=0, lambda(0)=lambda*, t(s)=kappa s^m+O(s^(m+1)), t_s>0 for s>0, and c_sec(t(s),lambda(s))=0 EXACTLY. No simple root or order-one parameter graph at zero is asserted. The root proof uses the actual old small-t zero points only after analyticity is established; finite-dimensional rectilinearization supplies the ramified selection.

3. The recovered physical materials are analytic ball-like domains A(s) strictly inside B(s), with positive Euclidean gap and connected complete exteriors. They are in the selected SC and CB classes. Both entire boundaries are zero walls of g_t+w, with w the actual full outgoing solution on the exterior of A; outgoing uniqueness identifies the same scattered field outside B. These are auxiliary-incident pairs at every t<1.

4. Let z be the true inner barycenter and center both materials by -z e3. The centered source is q_z=e^(-iz)q0(x+z e3), so the coefficient-one reference plane p is exactly invariant under this coordinate operation. The actual incident on the branch is (1-t)q_z+t p. Centered and uncentered radial wall displacements and z have the exact factorization t W(t,lambda) in a fixed smaller strong geometry space. Consequently, as a function of increasing t>0 along the arc, the geometry extends C1 to0 and has a finite bounded speed majorant

 V(t)=B0+t Bt+(3/m)B_lambda L (2t/kappa)^(1/m),

where L bounds |lambda_s| and the B's are explicitly defined finite suprema of W and its first derivatives on a compact subset of the proved analytic neighborhood. Their finiteness follows from the new common-domain proof. All finite source-coordinate rates and complete field rates have integrable dt bounds; lambda_t and w_t need not stay bounded when m>1. The fixed local analytic-width loss rate can be chosen0.

5. An actual positive t0 is any chosen interior value of this arc's image. Choosing a positive finite Delta bounded by the remaining parameter/chart radius, source clearance and gap divided by the proved V majorant gives another ACTUAL complete zero-control state at t0+Delta. The gap obeys gap(t1)>=gap(t0)-2 integral V, and source clearance obeys the corresponding one-wall bound. The pair genuinely changes after centering: its leading centered wall coefficient is nonzero, because otherwise the whole divided seed matching equation would require M0(p+Z Dq0)=0 although Dq0=(partial3-i)q0 has degrees at most4 and the actual plane degree7 mismatch is nonzero. A fixed linear functional then separates ordered times on a sufficiently short arc. This is a witness of finite local motion, not a new cumulative-unreachability assertion.

All constants and times are existential uniform constants justified on the OLD SECTION neighborhood, with no numerical interval or root asserted. The exact fixed original k,d are restored by x=Oy/k, Oe3=d. No new protected t region beyond that neighborhood, t=1/2, t=1, original-plane pair, or full-class uniqueness is claimed. G2's first missing arrow is a protected actual region/cost estimate outside the old section; the local branch theorem does not supply it.


## proof

Parts I–IV prove the common-domain analytic upgrade of the same complete selected iteration. Part V recovers the full physical fields and geometry in fixed spaces. Part VI proves the actual normalized zero arc without a simple-root premise. Parts VII–IX retain the full high/core/weighted-constant equations, synchronized source center, real normal rates, actual positive state and protected nonlinear step, and prove centered temporal differentness. Part X restores the fixed physical data and limits the conclusion to G1. These prove every asserted conclusion.
