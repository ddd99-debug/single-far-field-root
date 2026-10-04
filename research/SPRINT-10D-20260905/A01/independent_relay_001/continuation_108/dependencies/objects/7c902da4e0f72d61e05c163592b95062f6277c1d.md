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


# Exact full internal dependency corpus for this submission

# Complete carrying internal dependencies

These are frozen source proofs and exact finite-data artifacts, not verdicts. Only their central local-section, full inverse/tail, corrected r=0,4 analytic foundations, and actual source continuation are used. Unused ring/compact-return conclusions are not imported. The erratum preserves and corrects the original derivative-signature error. No certificate was rerun in this stage.

# inputs/c105/C095_v003/manuscript/sections/central.tex

```text
\section{A continuous section of the central two-wall problem}
\label{an:central}

The central construction is performed at wavenumber one and with
axis $e_3$. It produces a section for a whole ball of local
Helmholtz inputs. This domain is essential when the illumination is
later supplied by physical remote obstacles.

\begin{definition}[Angular and local-input spaces]\label{an:spaces}
Let $Y_{l0}=\sqrt{(2l+1)/(4\pi)}P_l$ and
$\mathcal NY_{l0}=lY_{l0}$. For $\tau>0$ and $s\in\R$, set
\[
 \mathcal A_\tau^s=
 \left\{f=\sum_{l\ge0}f_lY_{l0}:
 \|f\|_{\tau,s}^2=\sum_{l\ge0}e^{2\tau l}(l+1)^{2s}|f_l|^2
 <\infty\right\}.
\]
The real subspace consists of functions real on the real sphere.
Coefficient reflection is $f^\#(z)=\overline{f(\bar z)}$.
For $L>0$ put
\begin{gather*}
 \psi_l(x)=(2l+1)!!j_l(r)P_l(x_3/r),\qquad r^2=x\mathbin\cdot x,\\
 X_L=\left\{g=\sum_{l\ge0}a_l\psi_l:
              \|g\|_L=\sum_{l\ge0}|a_l|L^l<\infty\right\}.
\end{gather*}
The functions $\psi_l$ are defined by their entire power series,
including at $r=0$; no branch choice enters this definition.
$X_L$ is a real Banach space of complex-valued axisymmetric fields.
Complex vector products in the analytic formulas are bilinear;
absolute vector norms and Sobolev inner products are Hermitian.
\end{definition}

The seed data $a,b,\bar q,\lambda=(u,\chi),q_0(\lambda)$ and
$Q_j(\lambda)$ are given explicitly in
Definitions~\ref{an:seed-data} and \eqref{an:control-definition}.
The cylinder is $\mathcal L=[.08,.09]\times(\R/2\pi\mathbb Z)$.
The coefficient matrix $C(u)$ is the full infinite-system
compatibility matrix \eqref{an:C-definition}; its two boundary
determinants have opposite signs by Proposition~\ref{an:C-signs}.

\begin{theorem}[Local-input section]\label{an:local-section}
Choose a sufficiently small compact modulus interval
$I\Subset(0,1)$ with $\bar q\in\operatorname{int}I$, fixed
independently of $\lambda$, a positive number $\sigma_*$, and
widths $H_0,H_\infty$ with
\[
 H_0>H_\infty>\max_{Q\in I}\log(1/Q)+\sigma_*.
\]
Choose $L$ sufficiently large that a complex ball strictly inside
the convergence domain of $X_L$ contains every complex central
embedding used on the initial meridian annulus, with a positive
margin. For a sufficiently small uniform $\rho_0>0$, there is a
continuous selected map
\[
 (g,\lambda)\longmapsto
 (A(g,\lambda),B(g,\lambda),c(g,\lambda),w(g,\lambda)),
 \qquad \|g-q_0(\lambda)\|_L<\rho_0,
\]
with the following properties. The two central materials $A,B$
are bounded analytic deformations of the balls $B_a,B_b$,
strictly nested and positively separated, and each has connected
exterior. Their boundaries are revolutions of the two circles of
one common real-symmetric holomorphic meridian map, with positive
limiting annular width and modulus in $I$. The vector $c\in\R^2$
is real. The field $w$ is the actual outgoing Helmholtz solution
on the entire exterior of $A$, and
\begin{equation}\label{an:section-zeros}
             g+c_1Q_1(\lambda)+c_2Q_2(\lambda)+w=0
             \quad\hbox{on }\partial A\cup\partial B.
\end{equation}
The local summands are defined on a neighborhood of the entire
closed central shell and of $A$. On one fixed sphere enclosing
all central configurations, the value and normal derivative of
$w$ are uniformly bounded and depend continuously on $(g,\lambda)$.
The geometry and all fixed real spatial derivatives are continuous
in fixed smaller analytic norms. These statements are uniform
on the full parameter cylinder and the stipulated input ball.
\end{theorem}
\begin{proof}
The complete inverse and its exact Hilbert completion are proved
in Appendix~\ref{an:infinite-appendix}. The physical outgoing
propagation, the real projected inverse, the conformal realization
of both normal velocities, and the uniform analytic iteration are
proved in Appendix~\ref{an:foundations}. In particular
Proposition~\ref{an:iteration} constructs an actual selected
sequence, rather than invoking an unspecified implicit-function
theorem. Lemma~\ref{an:local-input-bounds} supplies all its
input-dependent estimates for $X_L$. The limit proof there gives
\eqref{an:section-zeros}, physical outgoingness, the fixed-sphere
Cauchy bounds, and continuous dependence. No extension of $g$ to
remote obstacles or to spatial infinity is used.
\end{proof}

\begin{proposition}[The control loops]\label{an:control-loops}
For
$q_\lambda=(1-t)q_0(\lambda)+tp$, with $p=e^{\ii x_3}$ and
$|t|$ sufficiently small, the same selected section satisfies
\begin{equation}\label{an:control-expansion}
 c(q_\lambda,\lambda)=tC(u)(\cos\chi,\sin\chi)^T+O(t^2)
\end{equation}
uniformly on $\mathcal L$. At every sufficiently small nonzero
$t$, its boundary loops have winding $+1$ at $u=.08$ and $-1$
at $u=.09$. For fixed such $t$, a sufficiently small closed
$X_L$ ball of perturbations $v$ has a uniform positive boundary
margin: the straight homotopy from $c(q_\lambda+v,\lambda)$ to
$c(q_\lambda,\lambda)$ avoids zero on both boundary circles.
\end{proposition}
\begin{proof}
The first-step computation and the sum of all later steps are
given in Proposition~\ref{an:loop-proof}. An invertible real
matrix maps $(\cos\chi,\sin\chi)$ to a loop with winding equal
to its determinant sign: positive rescaling and shear reduce its
columns continuously to an orthogonal pair without crossing a
singular matrix. Equation~\eqref{an:control-expansion} and the
strict determinant signs preserve these windings for small $t$.
Continuity of the selected section near the compact set of the
two boundary circles gives the final uniform margin.
\end{proof}

\begin{remark}\label{an:interface-scope}
The selected field $g$ is local. Only $w$, recovered on its true
exterior from whole-boundary Dirichlet data, and the finite regular
controls $Q_j$ may be used as remote loads. The latter satisfy
$Q_j=O(|x|^{-1})$ on real remote spheres by the fixed-order
spherical Bessel recurrence. At this stage the coefficient-one
plane is an input direction, and the local illumination is not
claimed to have been exactly realized. The joint physical return
must impose both its feedback equation and $c=0$.
\end{remark}

```

# inputs/c105/C095_v003/manuscript/appendices/infinite_inverse.tex

```text
\section{The seed, the complete matrix, and its infinite inverse}
\label{an:infinite-appendix}

All results in this appendix concern the normalized equation
$(\Delta+1)U=0$. Write $H_l=j_l+\ii y_l$ for the spherical outgoing
Hankel function and $P_l(1)=1$ for the Legendre normalization. Matrix
coefficients in this appendix, except where explicitly converted, refer to
the unnormalized basis $P_l$.

\subsection{An exact two-sphere seed}
\begin{definition}\label{an:seed-data}
Set
\begin{align*}
 T_*&=\frac{-15+\sqrt{160\pi^2-375}}4,&
 a&=-\pi+\sqrt{\pi^2+T_*},& b&=a+2\pi,&\bar q&=a/b,\\
 \phi_l(r)&=j_l(r)y_l(a)-y_l(r)j_l(a),&
 E_l&=H_l(b)/H_l(a),&v&=1/10,&\zeta&=u+\ii v.
\end{align*}
The parameter cylinder is
$\mathcal L=[2/25,9/100]\times(\R/2\pi\mathbb Z)$, with
$\lambda=(u,\chi)$. Define
\begin{align}
 U_0&=e^{\ii\chi}(\phi_0+\zeta\phi_3P_3),\nonumber\\
 q_0&=e^{\ii\chi}(-\ii H_0(a)j_0-\ii\zeta H_3(a)j_3P_3),\label{an:seed-fields}\\
 s_0&=e^{\ii\chi}(\ii j_0(a)H_0+\ii\zeta j_3(a)H_3P_3).\nonumber
\end{align}
Here radial functions are evaluated at $r=|x|$ and $P_l$ at
$\mu=x_3/r$. Also put
\[
 \gamma=-a^{-2},\qquad \alpha=-(ab)^{-1},\qquad
 \beta=-\frac1{b^2E_3},\qquad B=\alpha+\beta\zeta P_3.
\]
\end{definition}

\begin{lemma}\label{an:seed}
The field $q_0$ is entire, $s_0$ is nonzero and outgoing on $r>0$,
and $U_0=q_0+s_0$ vanishes on both spheres $r=a,b$. Its radial
normal factors are
\[
 e^{-\ii\chi}\partial_rU_0(a)=\gamma(1+\zeta P_3),\qquad
 e^{-\ii\chi}\partial_rU_0(b)=B.
\]
They have no zeros on the real spheres. Moreover
$0.7<a<0.71$, $6.9<b<7$, $.100<\bar q<.101$,
$-.21<\alpha<-.20$, $8<\beta<9$, and $\gamma<-2$.
\end{lemma}
\begin{proof}
The recurrence $z_{l+1}=(2l+1)z_l/r-z_{l-1}$ starting with
$j_0=\sin r/r$, $y_0=-\cos r/r$ gives
\begin{align*}
 r^4j_3(r)&=(15-6r^2)\sin r+(r^3-15r)\cos r,\\
 r^4y_3(r)&=-(15-6r^2)\cos r+(r^3-15r)\sin r.
\end{align*}
The degree-zero zero at $b$ follows from $b-a=2\pi$. For degree
three the determinant is zero precisely when
\[
 (b-a)[15(a^2+b^2)-75ab-225-6a^2b^2]=0.
\]
Since $ab=T_*$ and $a^2+b^2=2T_*+4\pi^2$, the bracket is
$-3(2T_*^2+15T_*+75-20\pi^2)=0$. The radial ODE and the
initial formulas give $j_ly_l'-j_l'y_l=r^{-2}$. In particular
$H_l(a)\ne0$, and
\[
 E_0=\bar q,\qquad
 E_3=\bar q^4\frac{15-6b^2}{15-6a^2}<0
\]
are real. The same Wronskian gives
$\phi_l'(a)=-a^{-2}$ and $\phi_l'(b)=-(b^2E_l)^{-1}$ for
$l=0,3$. A zero of either asserted complex normal factor at a real
$\mu$ would first force $P_3(\mu)=0$ by taking imaginary parts,
then force its nonzero constant term to vanish. The identity
$\phi_l=-\ii H_l(a)j_l+\ii j_l(a)H_l$ proves the decomposition.
The regular solid modes are entire, and the finite Hankel sum is
outgoing and nonzero since $j_0(a)>0$. The rational enclosures follow
from the directed data in Proposition~\ref{cert:finite-data}.
\end{proof}

\subsection{The actual real-wall equation}
Let $p(x)=e^{\ii x_3}$. A real normal perturbation $h_R$ of a zero
sphere satisfies $W(R)=-h_R\partial_rU_0(R)$ at first order.
Outgoing continuation from $a$ to $b$ has multiplier $E_l$. The
complete plane mismatch is
\begin{equation}\label{an:plane-mismatch}
 f_l=(2l+1)\ii^l[j_l(b)-E_lj_l(a)],\qquad f=\sum_{l\ge0}f_lP_l.
\end{equation}
The expansion of $p$ follows by integrating against $P_l$ using
Rodrigues' formula; equivalently the regular radial ODE and the
leading Taylor term fix every coefficient. In particular it is the
full coefficient-one plane. The auxiliary $q_0$ has zero mismatch.

Let $M$ denote multiplication by $P_3$, and $e_r,e_i$ the real and
imaginary diagonal parts of $E$. For an inner real velocity $h$ the
phase-normalized outer trace of the first field is
$F=e^{-\ii\chi}f-\gamma E((1+\zeta P_3)h)$.
The outer velocity is real exactly when $\operatorname{Im}(B^\#F)=0$,
where $F^\#(z)=\overline{F(\bar z)}$. Expanding gives
\begin{align}
 A(u)&=\alpha e_i+v(\alpha e_rM-\beta Me_r)
       +u(\alpha e_iM+\beta Me_i)
       +(u^2+v^2)\beta Me_iM,\label{an:matrix}\\
 r(u,g)&=\gamma^{-1}
       [\alpha\operatorname{Im}g+u\beta M\operatorname{Im}g
                         -v\beta M\operatorname{Re}g].\label{an:rhs}
\end{align}
There are two real forcing columns $g=f,-\ii f$, since
$e^{-\ii\chi}f=\cos\chi f+\sin\chi(-\ii f)$. Every intermediate
index in $Me_iM$ is retained.

\begin{lemma}\label{an:matrix-zero-row}
The nonzero entries in column $l$ of $M$ are
\begin{align*}
 M_{l+3,l}&=\frac{5(l+1)(l+2)(l+3)}{2(2l+1)(2l+3)(2l+5)},\\
 M_{l+1,l}&=\frac{3l(l+1)(l+2)}{2(2l-1)(2l+1)(2l+5)}\quad(l\ge1),\\
 M_{l-1,l}&=\frac{3(l-1)l(l+1)}{2(2l-3)(2l+1)(2l+3)}\quad(l\ge2),\\
 M_{l-3,l}&=\frac{5l(l-1)(l-2)}{2(2l-3)(2l-1)(2l+1)}\quad(l\ge3).
\end{align*}
They are nonnegative, at most one, have column sum one, and
$M_{n+3,n}\ge5/16$. Row zero of $A$ and of both forcing columns
is exactly zero.
\end{lemma}
\begin{proof}
Apply $\mu P_l=((l+1)P_{l+1}+lP_{l-1})/(2l+1)$ three times to
$P_3=(5\mu^3-3\mu)/2$. The displayed formulas give positivity and
the lower bound by multiplying positive denominators. Evaluation
at $\mu=1$ gives the column sum. Row zero in a one-$M$ term can
only use degree three, and
$\alpha E_0=\beta E_3=-b^{-2}$ with $\operatorname{Im}E_0=
\operatorname{Im}E_3=0$. The sole intermediate index in its
two-$M$ term is also three. Finally $f_0=f_3=0$ exactly.
\end{proof}

\subsection{All radial degrees and both directions of the matrix tail}
\begin{lemma}\label{an:radial-tail}
For every $l\ge32$, with $\rho=10^{-18}$ and $q_+=.105$,
\begin{gather}
 \tfrac12(2l-1)!!x^{-l-1}\le-y_l(x)\le2(2l-1)!!x^{-l-1}
       \quad(x=a,b),\label{an:y-tail}\\
 |j_l(x)|\le\frac{2x^l}{(2l+1)!!},\qquad
 \frac{|j_l(x)|}{-y_l(x)}\le
 t_l:=\frac{4\,7^{2l+1}}{(2l+1)!!(2l-1)!!},\nonumber\\
 .096\le\frac{\operatorname{Re}E_{l+1}}{\operatorname{Re}E_l}
 \le q_+,\quad
 \operatorname{Re}E_l\ge.2\bar q^{l+1},\quad
 |E_l|\le6\bar q^{l+1},\quad
 \frac{|\operatorname{Im}E_l|}{\operatorname{Re}E_l}<\rho.
 \label{an:E-tail}
\end{gather}
\end{lemma}
\begin{proof}
Put $v_l=-y_l$ and $R_l=xv_l/((2l-1)v_{l-1})$.
Proposition~\ref{cert:finite-data} supplies
$.97<R_{32}<1$ and $1<v_{32}x^{33}/63!!<2$ at $a,b$.
The exact recurrence
\[
 R_{l+1}=1-\frac{x^2}{(2l+1)(2l-1)R_l}
\]
preserves $[.97,1]$ and positivity. The normalized $v_l$ is
multiplied by $R_l$ at each step, and its total possible loss is
\[
 \sum_{m=33}^\infty\frac{49}{.97(2m-1)(2m-3)}
       =\frac{49}{2(.97)63}<\frac12.
\]
The inequality $\prod(1-d_m)\ge1-\sum d_m$ proves
\eqref{an:y-tail}. The entire series
\begin{equation}\label{an:j-series}
 j_l(x)=\frac{x^l}{(2l+1)!!}
 \sum_{n=0}^\infty\frac{(-x^2)^n}
 {2^nn!\prod_{s=1}^n(2l+2s+1)}
\end{equation}
has absolute sum at most $\exp(49/[2(2l+3)])<2$.
At $l=32$, the rational expression $t_{32}<4.169\,10^{-35}$;
its successive ratio is $49/((2l+3)(2l+1))<1$.
Writing $s_x=j_l(x)/v_l(x)$, direct division yields
\[
 \operatorname{Re}E_l=\frac{v_l(b)}{v_l(a)}
       \frac{1+s_as_b}{1+s_a^2},\qquad
 \frac{|\operatorname{Im}E_l|}{\operatorname{Re}E_l}
       =\frac{|s_a-s_b|}{|1+s_as_b|}.
\]
The correction factor in the first expression and its consecutive
ratio differ from one by less than $10^{-60}$. Its principal
consecutive ratio is $\bar q R_{l+1}(b)/R_{l+1}(a)$.
The asserted coarse constants now follow from $.100<\bar q<.101$
and the bounds just proved; no finite cutoff is used here.
\end{proof}

Normalize row $n+3$ of $A$ by
\[
 D_n=\begin{cases}A_{n+3,n}(0),&n<32,\\
                   A_{n+3,n}(u),&n\ge32.
       \end{cases}
\qquad (\mathcal Bh)_n=(Ah)_{n+3}/D_n.
\]
The finite $D_n$ exclude zero by Proposition~\ref{cert:finite-data}.
In the tail, parity excludes a two-$M$ diagonal contribution, and
for $|u|\le.1$,
\begin{equation}\label{an:denominator}
 |D_n|\ge v\beta\operatorname{Re}E_nM_{n+3,n}(1-1.001\rho)>0.
\end{equation}
Indeed $v(\alpha\operatorname{Re}E_{n+3}-\beta\operatorname{Re}E_n)$
has one sign, while the imaginary perturbation divided by its
$\beta$ contribution is at most
$\rho(|u|/v)(1+(|\alpha|/\beta)q_+^3)$.

\begin{lemma}\label{an:complete-tail}
Every tail diagonal of $\mathcal B$ is one. Its full off-diagonal
row sum, including backward columns, is at most
\begin{align*}
 Q_{\mathrm{tail}}&=\frac{Q_{\mathrm{re}}(1+\rho)+10.24\rho+.84\rho q_+^3}
                    {1-1.001\rho}<.035965<.04,\\
 Q_{\mathrm{re}}&=\frac{16}5\left(3\frac{21}{800}q_+^3
                                      +q_+^2+q_+^4+q_+^6\right).
\end{align*}
Only columns $n-3,\ldots,n+9$ can occur. Its backward entries have
total absolute value at most $20\rho_n$, where
\[
 \rho_n=\frac{16\,7^{2n+1}}{(2n+1)!!(2n-1)!!}.
\]
For either normalized forcing column, $n\ge32$,
\begin{equation}\label{an:forcing-tail}
 |g_n|\le G_n:=\frac{20000\,70^n}{(2n-1)!!}.
\end{equation}
\end{lemma}
\begin{proof}
A one-$M$ term has columns $n,n+2,n+4,n+6$. Divide by
\eqref{an:denominator}, use $M\le1$, $M_{n+3,n}\ge5/16$,
$|\alpha|/\beta<21/800$, and the consecutive ratios in
\eqref{an:E-tail}. The three off-diagonal real contributions sum
to at most $Q_{\mathrm{re}}$. Their $u$-imaginary counterparts contribute
at most $\rho Q_{\mathrm{re}}$. The diagonal $\alpha e_i$ term contributes
at most $.84\rho q_+^3$. In $Me_iM$ each intermediate index is
one of $n,n+2,n+4,n+6$; there are at most sixteen products and
$(u^2+v^2)/v\le.2$, giving $10.24\rho$. This proves the full
row bound. The only columns below $n$ are $n-3,n-1$, both from
this last term. Replacing $\rho$ by the degree-dependent bound
$\rho_n$ proves the asserted backward estimate.

The plane series and Lemma~\ref{an:radial-tail} give
$|f_l|\le16b^l/(2l-1)!!$ for $l\ge32$. A row of $M$ has at most
four entries. Since $|\gamma|>2$, $|\alpha|<.21$, $\beta<9$,
$|u|+v\le.2$, and $|D_n|>.049\bar q^{n+1}$, the numerator's
coefficient bound is $((.21+4(.2)9)16/2)=59.28$.
Thus $59.28/(.049\bar q)<12100<20000$ and
$b/\bar q=b^2/a<70$ prove \eqref{an:forcing-tail}.
Both $G_n$ and $\rho_n$ decrease for $n\ge35$.
\end{proof}

\begin{proposition}\label{an:linfty-inverse}
The shifted operator $\mathcal B(u)$ is a bounded isomorphism of
$\ell^\infty$ for every $u\in[.08,.09]$, continuously in operator
norm and uniformly bounded on that interval. It is also invertible
at $u=0$.
\end{proposition}
\begin{proof}
In the first 32 rows include every column through 40. Let $H$ be
the first 32 columns and let $R$ be the exact rational matrix
specified by the finite certificate. For
$\mathcal P=\operatorname{diag}(R,I)$, that certificate proves
\[
 \|I-\mathcal P\mathcal B\|_{\infty\to\infty}<.288140,
 \qquad\|\mathcal P\|<5.623
\]
on the full parameter interval; the tail part of this inequality is
Lemma~\ref{an:complete-tail}, not a finite-section calculation.
At zero the respective bounds are $.035965$ and $1.591$.
The finite head of $I-\mathcal P\mathcal B$ has norm less than
one, so $RH$ and hence $R$ are invertible. Therefore
$\mathcal P$ is an automorphism, and
\[
 \mathcal B^{-1}=\sum_{j=0}^{\infty}
       (I-\mathcal P\mathcal B)^j\mathcal P.
\]
Polynomial dependence on $u$, the uniform nonzero denominators,
and the geometric radial ratios prove norm continuity of
$\mathcal B$; the resolvent identity proves continuity of its
inverse. The forcing belongs to $\ell^\infty$ by
\eqref{an:forcing-tail}.
\end{proof}

\subsection{Compatibility, smoothness, and outgoing reconstruction}
For $j=0,1$, let $h^{(j)}$ be the unique bounded solutions of the
high rows for $f,-\ii f$, and define
\begin{equation}\label{an:C-definition}
 C_{rj}(u)=(Ah^{(j)}-r^{(j)})_r,\qquad r=1,2.
\end{equation}
Full compatibility is precisely $C(u)(\cos\chi,\sin\chi)^T=0$.

\begin{proposition}\label{an:C-signs}
The matrix $C$ is continuous and
\[
 \det C(0)\in(111320,111322),\quad
 \det C(.08)\in(53365,53367),\quad
 \det C(.09)\in(-41184,-41181).
\]
In particular some $u_*\in(.08,.09)$ and $\chi_*$ are compatible.
At $u=0$ no phase is compatible, even allowing nonaxisymmetric
smooth real normal velocities.
\end{proposition}
\begin{proof}
The finite certificate's two approximating vectors have support
$0\le n\le200$. Their true interval residual is evaluated through
shifted row 203. Beyond that row the least possible column is
$n-3>200$, so the residual is exactly the forcing and is at most
$G_{204}$. Proposition~\ref{an:linfty-inverse} turns this complete
residual into a global solution error less than $3\,10^{-63}$.
Multiplication by the full absolute row sums of $A$ in rows one
and two gives the intervals in Proposition~\ref{cert:finite-data}
and hence the stated coarse determinant bounds. Continuity and the
intermediate value theorem supply a singular $C(u_*)$; a unit real
kernel vector gives $\chi_*$. Row zero is already exactly redundant.
For the last assertion, average a hypothetical full physical linear
solution over axial rotations. The incidence, base and propagation
are invariant, and the averaged velocities remain real and smooth.
The resulting axisymmetric solution contradicts $\det C(0)\ne0$.
\end{proof}

\begin{lemma}\label{an:entire-velocities}
At a compatible parameter the resulting $h_a=h$ and $h_b=-F/B$
are entire functions of $\mu$, real on $[-1,1]$. The reconstructed
$W=p-q_0+S$ is a genuine outgoing-remainder Helmholtz field on
$r\ge a$ with the complete prescribed trace at both spheres.
\end{lemma}
\begin{proof}
Put $H_n=\sup_{m\ge n}|h_m|$. The complete tail equation gives
\[
 H_n\le G_n+20\rho_n\|h\|_\infty+.04H_n\quad(n\ge35).
\]
The ratio $\rho_n/G_n$ is bounded and tends to zero. Hence
$|h_n|\le C70^n/(2n-1)!!\le C70^n/n!$. On $|\mu|\le R$ the
Legendre recurrence gives $|P_l(\mu)|\le(2R+2)^l$; Cauchy's
formula gives convergence of all derivatives. The same applies to
$F=e^{-\ii\chi}f-\gamma E((1+\zeta P_3)h)$.
On the real interval compatibility is $B^\#F=BF^\#$, hence this
entire identity holds everywhere. The polynomials $B,B^\#$ have
no common zero: subtraction would give $P_3=0$ and then
$\alpha=0$. Thus every zero of $B$ is canceled in $F$, with its
multiplicity, and $-F/B$ is entire and real on the real interval.

Set $g_a=-\partial_rU_0(a)h_a-[p(a)-q_0(a)]$ and
\[
 S(r,\mu)=\sum_{l\ge0}(g_a)_l\frac{H_l(r)}{H_l(a)}P_l(\mu).
\]
To check all radial distances and radiation, use the exact formula
\begin{equation}\label{an:H-polynomial}
 H_l(r)=(-\ii)^{l+1}\frac{e^{\ii r}}r
 \sum_{m=0}^l\frac{(l+m)!}{m!(l-m)!}\frac{\ii^m}{(2r)^m}.
\end{equation}
Writing $m=l-j$, the absolute coefficient divided by $(2l-1)!!$
is at most $2^j/j!$. Together with
$|H_l(a)|^{-1}\le2a^{l+1}/(2l-1)!!$, this bounds the radial
polynomial uniformly for every $r\ge a$ by $2a e^{2a}$ after
finitely many low degrees are absorbed. Fixed radial or angular
derivatives add only polynomial factors in $l$. The smooth trace
coefficients therefore give normal convergence including $r=a$.
Each term of $r(\partial_r-\ii)S$ tends to zero at infinity and is
dominated by $C(l+1)|(g_a)_l|$; $|P_l|\le1$ on the real sphere
permits dominated convergence. Thus the radiation condition is
uniform in angle. The inner trace is exact by construction and the
outer trace is $e^{\ii\chi}F=-\partial_rU_0(b)h_b$.
\end{proof}

\subsection{Hilbert completion and the exact real controls}
\begin{proposition}\label{an:hilbert-inverse}
Let $p_*=1/4$ and $\sigma>0$. The same shifted operator is an
isomorphism on the Legendre sequence space
\[
 \sum_{n\ge0}e^{2\sigma n}(n+1)^{-1/2}|h_n|^2<\infty.
\]
The bounds are uniform for $\sigma$ in compact positive intervals
and $u\in[.08,.09]$. Consequently
\begin{equation}\label{an:augmented-base}
 (h,d_1,d_2)\longmapsto
 P_{\ge1}(Ah-d_1P_1-d_2P_2)
\end{equation}
is a real bounded isomorphism from
$\mathcal A_\sigma^{p_*}\times\R^2$ onto the nonconstant real part
of $\mathcal A_{\sigma+\log(1/\bar q)}^{p_*}$.
\end{proposition}
\begin{proof}
The conversion $Y_{n0}=\sqrt{(2n+1)/(4\pi)}P_n$ changes the
polynomial exponent from $p_*$ to $p_*-1/2=-1/4$.
Conjugate the tail by $w_n=e^{\sigma n}(n+1)^{-1/4}$.
Forward shifts have exponential factors at most one and polynomial
ratios tending to one. Backward shifts acquire at most
$e^{3\sigma}$ times a bounded polynomial ratio, while their
coefficients decay superfactorially. On a sufficiently late tail,
the absolute off-diagonal row sum is less than $.1$; there are at
most twelve off-diagonal entries per column, so its column sum is
less than $1.2$. Schur's inequality gives operator norm less than
$\sqrt{.12}<1/2$, and hence a weighted tail inverse.

For a weighted forcing, positive $\sigma$ bounds its supremum norm.
Take the actual bounded solution from Proposition~\ref{an:linfty-inverse}
and fix its finite head. The weighted tail forcing is the given
tail plus a finitely supported head contribution. The weighted
solution is bounded and hence equals the bounded tail solution by
the unweighted contraction. This proves membership, the bound and
surjectivity; bounded injectivity proves injectivity. This argument
does not infer an $\ell^2$ inverse directly from an
$\ell^\infty$ inverse.
Finally $c\bar q^{n+1}\le|D_n|\le C\bar q^{n+1}$ in the tail,
and all head denominators are nonzero. Division of row $n+3$ by
$D_n$ identifies the stated output width with the input width,
up to fixed finite-shift factors. Solve the high rows, then set
$d_j=(Ah-g)_j$ for $j=1,2$ to obtain \eqref{an:augmented-base}.
\end{proof}

\begin{lemma}\label{an:controls}
The only resonant radial degrees $\phi_l(b)=0$ are $l=0,3$.
For $j=1,2$ the entire fields
\begin{equation}\label{an:control-definition}
 Q_j(\lambda;x)=
 \frac{e^{\ii\chi}\gamma\zeta}
 {\alpha v[j_j(b)-E_jj_j(a)]}\,j_j(r)P_j(\mu)
\end{equation}
are continuous and periodic in $\lambda$, and their
phase-normalized mismatches are
$F_j=\gamma\zeta P_j/(\alpha v)$. Their scalar forcings are
exactly $P_j$, and their compatibility columns, under convention
\eqref{an:C-definition}, are $-e_j$.
\end{lemma}
\begin{proof}
The certificate excludes $l=1,2,4,5,6$. For $l\ge7$, multiplying
the radial equation by $\phi_l$ on $[a,b]$ would, if both endpoint
values vanished, give
\[
 0=\int_a^b r^2(\phi_l')^2+
             [l(l+1)-r^2]\phi_l^2\,\dd r>0,
\]
since $b^2<49<56\le l(l+1)$ and $\phi_l'(a)\ne0$.
For the two needed controls one may alternatively avoid the finite
certificate: direct elementary formulas give
\[
 \phi_1(b)=\frac{b-a}{a^2b^2},\qquad
 \phi_2(b)=\frac{3(b-a)(3+ab)}{a^3b^3},\qquad
 j_j(b)-E_jj_j(a)=\frac{\ii\phi_j(b)}{H_j(a)}\ne0.
\]
The identity $B^\#\zeta=\alpha\zeta+\beta|\zeta|^2P_3$
gives $\operatorname{Im}(B^\#F_j)/\gamma=P_j$ in every degree.
Its shifted forcing is zero, so its unique high-row candidate is
zero and the remaining residual is $-e_j$. Only the coefficients
of these complex fields are required to be real.
\end{proof}

\begin{remark}\label{an:finite-span-check}
There is also a purely algebraic check that finite regular
incidences span both compatibility coordinates. Every polynomial
$F$ with $F_0=F_3=0$ is an actual finite regular mismatch by the
nonresonance just proved. If a nonzero real vector annihilated all
their compatibility images, let $\Lambda$ be the resulting
functional on finite scalar sequences and write its formal
Legendre dual as $\psi_n=\Lambda(P_n)/(2/(2n+1))$.
Testing real $P_l$ and $\ii P_l$, $l\notin\{0,3\}$, shows that
both $M\psi$ and $\alpha\psi+u\beta M\psi$ are supported in
$\{0,3\}$. Thus $\psi$ is supported there; since $M_{6,3}>0$,
$\psi_3=0$. But testing $P_1,P_2$ gives
$\Lambda(P_j)=-c_j$, contradicting nonzero $c$.
This uses only finite coefficient pairings and the weighted
self-adjointness of multiplication, not convergence of the formal
dual series. Lemma~\ref{an:controls} gives the explicit pair.
\end{remark}

```

# inputs/c105/C095_v003/manuscript/appendices/analytic_foundations.tex

```text
\section{Physical outgoing propagation and the analytic section}
\label{an:foundations}

This appendix proves the analytic interfaces used in
Theorem~\ref{an:local-section}. Complex embeddings are parameters
for bounded holomorphic operators. Physical domains and their
outgoing fields are always taken at real parameters.

\subsection{Radial and Sobolev preliminaries}
\begin{lemma}\label{an:radial-asymptotics}
On any fixed compact subset of $\C\setminus\{0\}$, as $l$ tends
to infinity,
\begin{align}
 j_l(z)&=\frac{z^l}{(2l+1)!!}(1+O(l^{-1})),\nonumber\\
 y_l(z)&=-(2l-1)!!z^{-l-1}(1+O(l^{-1})),\label{an:radial-asymp}\\
 H_l'(z)/H_l(z)&=-(l+1)/z+O(l^{-1}).\nonumber
\end{align}
The estimates may be differentiated a fixed number of times on a
slightly larger compact set. For positive real $z$, $H_l(z)\ne0$.
\end{lemma}
\begin{proof}
Besides \eqref{an:j-series}, the radial ODE gives
\[
 y_l(z)=-(2l-1)!!z^{-l-1}
 \sum_{m\ge0}\frac{(-z^2/2)^m}
 {m!\prod_{h=1}^m(-2l+2h-1)}.
\]
These convergent series follow from the coefficient recursion;
the initial $l=0$ formulas and the three-term recurrence fix their
normalizations. If $|z|\le Z$, the $j_l$ ratios are
$O((l+1)^{-1})$. In the other series
$m|2l-2m+1|\ge l$ for every $m\ge1,l\ge1$, so every absolute
successive ratio is at most $Z^2/(2l)$. The sum after the initial
term is bounded by $r/(1-r)$, and its first logarithmic derivative
by $2\sum m r^m=2r/(1-r)^2$. The factorially small $j_l/y_l$
and its derivative give \eqref{an:radial-asymp}. Higher fixed
derivatives follow from the same series or Cauchy's formula on a
larger compact. The Wronskian $j_ly_l'-j_l'y_l=z^{-2}$ excludes
real positive Hankel zeros. The finitely many low degrees are
controlled separately on compact positive intervals.
\end{proof}

For later use, the spherical outgoing series with $H^{1/2}$ data
on a sphere is a genuine exterior solution. To verify radiation,
reverse the finite polynomial \eqref{an:H-polynomial}. Its
$h$-th reversed coefficient, divided by its leading coefficient
at a fixed positive radius $z_0$, is at most $z_0^h/h!$, since
$\prod_{j=0}^{h-1}(l-j)/(2l-j)\le2^{-h}$. On any larger sphere
the boundary-to-field ratio therefore has geometric decay
$(R/R_1)^l$. Fixed derivatives add polynomial powers of $l$;
$r(\partial_r-\ii k)$ has an additional factor
$C(l+1)/r$. This proves normal convergence outside $R_1>R$ and
the uniform Sommerfeld condition for the complete series.

On a fixed spherical annulus the trace $H^1\to H^{1/2}$ is bounded
and has a bounded right inverse. Indeed, degree by degree, apply
the one-dimensional trace inequality on an interval of length
$\min(\delta,(l+1)^{-1})$; its multiplication by $l+1$ is bounded
by the radial derivative and angular energy. The right inverse
is a cutoff times $e^{-(l+1)(r-b)/b}f_{lm}$ in a collar. Its
energy is at most $C(l+1)|f_{lm}|^2$. Compactness of
$H^1\hookrightarrow L^2$ follows by making the high angular
tail small using $l(l+1)$, then applying one-dimensional
$H^1$ compactness to each of finitely many radial coefficients.
That last fact follows from their uniform one-half H\"older
bound and finite-dimensional piecewise linear approximation.
Multiplication by a $C^2$ function is bounded on $H^{1/2}$ and
$H^{-1/2}$: the product rule gives the $L^2,H^1$ bounds,
interpolation gives the half order, and duality gives the negative
half order.

\subsection{Combined fields and actual-source continuation}
The following foundation also records the source-continuation
argument underlying the prescribed first-field construction.

\begin{lemma}\label{an:cfie}
For a complex $C^2$ radial graph $X(\theta)=r(\theta)\theta$
sufficiently close to a positive sphere of radius $a$, the pulled
combined-field operator $T_r=\frac12I+K_r-\ii V_r$ is a uniformly
bounded holomorphic isomorphism on $L^2(S^2)$. For real smooth
graphs its combined potential is the actual outgoing exterior
Dirichlet solution.
\end{lemma}
\begin{proof}
Set
\[
 N=r^2\theta-r\nabla_Sr,\quad J_r=\sqrt{N\mathbin\cdot N},\quad
 G(x,y)=\frac{e^{\ii R}}{4\pi R},\quad
 R=\sqrt{(x-y)\mathbin\cdot(x-y)}.
\]
Use branches near $a^2$ and $a|\theta-\omega|$. The layer kernels
in reference measure are $G(X(\theta),X(\omega))J_r(\omega)$ and
$N(\omega)\mathbin\cdot\nabla_yG(X(\theta),X(\omega))$.
Small $C^1$ distance gives
\[
 |(X(\theta)-X(\omega))^2-a^2|\theta-\omega|^2|
 \le C\varepsilon|\theta-\omega|^2.
\]
The square root is fixed by a convergent series in the disk
$|z-1|<1/2$. Orthogonality
$N(\omega)\cdot dX_\omega(v)=0$ and the $C^2$ remainder give
$|N(\omega)\cdot(X(\theta)-X(\omega))|
\le C|\theta-\omega|^2$, with an extra factor $\varepsilon$ for
the difference from the spherical expression. Both kernel
differences are consequently bounded by
$C\varepsilon|\theta-\omega|^{-1}$. Their two absolute integral
suprema are bounded; the weighted Cauchy--Schwarz/Fubini proof of
Schur's estimate yields $\|T_r-T_a\|\le C\varepsilon$.
Removing a diagonal strip of width $h$ gives an operator-norm
$O(h)$ error. The cut-off kernels are holomorphic in the graph,
so the limit is norm-holomorphic. The same approximation proves
compactness of the spherical layers.

Projecting the fundamental solution onto orthonormal spherical
harmonics, solving the radial ODE on each side of $a$ and matching
the derivative jump gives
\[
 G(x,a\omega)=\ii\sum_{lm}j_l(a)H_l(|x|)Y_{lm}(\hat x)
                                  \overline{Y_{lm}(\omega)}.
\]
Source differentiation gives the combined trace eigenvalue
\[
 \tau_l=\ii a^2H_l(a)[j_l'(a)-\ii j_l(a)].
\]
It is nonzero: $H_l(a)\ne0$, and the real $j_l,j_l'$ cannot
simultaneously vanish by ODE uniqueness. Lemma~\ref{an:radial-asymptotics}
gives $\tau_l\to1/2$. Thus $T_a^{-1}$ is bounded and a Neumann
series gives $T_r^{-1}$.

For a real graph the potential $(D-\ii S)\varphi$, with
$\varphi=-T_r^{-1}(q\circ X)$, has exterior trace $-q$.
For the sign, the exterior planar singular integral equals
$\varphi/2$: integrate
$\epsilon/(4\pi(|v|^2+\epsilon^2)^{3/2})$ over a tangent disk
and let $\epsilon\downarrow0$. The curved remainder is weakly
singular, and the single layer is continuous. Density extends
these identities to $L^2$ traces. The potential is outgoing
because its source surface is bounded. Uniqueness follows from
the imaginary Green flux, the outgoing harmonic expansion,
Rellich's argument outside an enclosing sphere, and unique
continuation on the connected exterior. Equivalently, the zero
far field sets every outgoing coefficient to zero, and local
unique continuation extends this vanishing. The potential is
therefore the physical solution, smooth up to smooth boundaries.
\end{proof}

\begin{lemma}[Continuation of the actual source]\label{an:source}
Let $E_L$ be the Bernstein ellipse with semiaxes $\cosh L,\sinh L$.
Fix $0<\eta<L$ and $A>a$. For a real radial graph
$\rho(\mu)$ holomorphic near $\overline E_L$ and sufficiently
close to $a$, the actual scattered field for an axisymmetric
entire incidence $q$ has outgoing coefficients
\begin{equation}\label{an:source-coefficients}
 |c_l|\le C M(l+1)^4\frac{(Ae^{-\eta})^l}{(2l+1)!!},\qquad
 M=\sup_{|z|\le2Ae^\eta}|q(z)|.
\end{equation}
Thus the same field extends regularly, including the physical axis,
to $|x|>Ae^{-\eta}$, with all fixed compact $C^m$ bounds.
\end{lemma}
\begin{proof}
Let $R_z$ be rotation about the second coordinate axis through
complex angle $z$. The graphs $r_z(\theta)=\rho((R_z\theta)_3)$
are uniformly close to $a$ in $C^2$ for $|\operatorname{Im}z|\le
\eta$, by Cauchy's formula on the larger ellipse. The actual
combined densities of Lemma~\ref{an:cfie} obey
$\|\varphi_z\|_2\le CM$ and depend holomorphically on $z$.
Their outgoing coefficient vectors satisfy
\[
 c_{lm}(z)=\ii\int_{S^2}\varphi_z
 \{N_z\cdot\nabla_y[j_l(|y|)\overline{Y_{lm}(\hat y)}]
       -\ii J_zj_l(|y|)\overline{Y_{lm}(\hat y)}\}\,\dd\omega,
 \quad y=r_z(\omega)\omega.
\]
The bars conjugate only the fixed polynomial coefficients, never
the complex point. The regular solid factors are entire. The
series for $j_l$ and its derivative, together with
\[
 \sum_m|Y_{lm}|^2=(2l+1)/(4\pi),\qquad
 \sum_m|\nabla_SY_{lm}|^2=l(l+1)(2l+1)/(4\pi),
\]
give $\|c_l(z)\|_2\le CM(l+1)^3A^l/(2l+1)!!$.
For real rotations, physical uniqueness gives covariance of the
actual solution; holomorphy extends each finite-degree vector
identity to complex $z$. Since the original solution is zonal,
\[
 \|c_l(\ii\eta)\|_2=|c_l(0)|\sqrt{P_l(\cosh2\eta)}.
\]
This equality follows from the harmonic addition theorem,
extended polynomially to complex unit vectors. The Laplace
integral
\[
 P_l(\cosh2\eta)=\pi^{-1}\int_0^\pi
       (\cosh2\eta+\sinh2\eta\cos t)^l\,\dd t
\]
restricted to $0\le t\le(l+1)^{-1/2}$ is at least
$e^{2\eta l}/(2\pi\sqrt{l+1})$. This proves
\eqref{an:source-coefficients}, with the deliberately enlarged
polynomial exponent four. The finite Hankel formula on a compact
radial interval outside $Ae^{-\eta}$ then gives a geometric
majorant for every fixed derivative of the complete series.
Homogeneous harmonic polynomials or regular spherical charts
include the poles. The series agrees with the actual field at
large real radius, so its radiation and far field are unchanged.
\end{proof}

\begin{lemma}[Radial chart and the prescribed trial family]
\label{an:trial}
Suppose $\Phi$ is close to $bw$ on
$r_0<|w|<r_1$, where $r_0<\bar q<1<r_1$ and
$r_1>\bar q^2/r_0$. For real $Q$ near $\bar q$ its inner
revolved curve is an analytic radial graph, uniformly on each
strictly smaller allowed ellipse. For the compatible velocities
of Lemma~\ref{an:entire-velocities} there is a complete Laurent
trial $\Phi_t=bw+tV$, $Q_t=\bar q+t\ell$ with exactly those two
normal velocities. Its actual outer residual under
$(1-t)q_0+tp+O(t^2)$ finite regular controls is $O(t^2)$ on each
one fixed finite ellipse, for a sufficiently small parameter disk
depending on that ellipse.
\end{lemma}
\begin{proof}
Put $A_\Phi(z)=\Phi(Qz)/(bQz)$ and
\[
 R(z)=bQ\sqrt{A_\Phi(z)A_\Phi(1/z)},\qquad
 \Xi_0(z)=z\sqrt{A_\Phi(z)/A_\Phi(1/z)}.
\]
The branches are near one. On a fixed symmetric annulus
$\Xi_0$ is a small derivative perturbation of the identity.
The equation $z=\xi-[\Xi_0(z)-z]$ is a contraction on uniform
small disks in a smaller annulus; its local inverses agree by
injectivity. For separated pairs injectivity follows by compact
difference-quotient bounds. The symmetries
$\Xi_0(1/z)=1/\Xi_0(z)$ and $R(1/z)=R(z)$ imply that
$R(z(\xi))$ descends through $\mu=(\xi+\xi^{-1})/2$.
At $\xi=\pm1$, write $\xi=\pm e^s$; the invariant function is
even in $s$, and $s^2$ is holomorphic in $\mu\mp1$. This proves
regularity at both poles, positive radius and the real radial
diffeomorphism. For any $r_c\in(r_0,\bar q)$ choose
\[
 \log(\bar q/r_c)<\eta<L_1<L_0<\log(\bar q/r_0),\qquad
 \bar q e^{L_0}<r_1.
\]
Choose $A>b\bar q$ sufficiently close that $Ae^{-\eta}<br_c$.
Lemma~\ref{an:source} then continues the actual field through the
whole inner wall to the revolution of $r_c\le|w|\le Q$, with
strict margins. It makes no assertion at $r_0$ with one uniform
nonzero parameter.

Expand the two entire velocities as
$h_a(J(z))=\sum A_nz^n$, $h_b(J(z))=\sum B_nz^n$, where
$J(z)=(z+z^{-1})/2$ and $A_{-n}=A_n,B_{-n}=B_n$ are real.
Set
\begin{align*}
 \ell&=(A_0-\bar q B_0)/b,& v_0&=B_0,\\
 v_n&=\frac{2(B_n-\bar q^{n-1}A_n)}{1-\bar q^{2n}},&
 v_{-n}&=\frac{2(\bar q^{n-1}A_n-\bar q^{2n}B_n)}{1-\bar q^{2n}},\\
 V(w)&=w\sum_{n\in\mathbb Z}v_nw^n.&&
\end{align*}
The series converges on every compact punctured annulus.
$v_n+v_{-n}=2B_n$ and
$\bar q^{n+1}v_n+\bar q^{1-n}v_{-n}=2A_n$ prove the two
normal identities, with the inner mean contribution $b\ell$.
Small real $t$ preserves univalence, real symmetry and regular
positive revolution by the preceding difference-quotient bounds.
For any fixed ellipse choose a larger source ellipse so that
$Ae^{-\eta}<b e^{-H}$ with slack. The actual source series then
converges on the outer radial graph, holomorphically in $\mu,t$,
including the axis. At zero the Eulerian derivative has incident
part $p-q_0$, inner trace $-\partial_rU_0(a)h_a$, and outgoing
remainder. Uniqueness identifies it with the complete $W$ of
Lemma~\ref{an:entire-velocities}. Its outer derivative is
$W(b)+\partial_rU_0(b)h_b=0$. Thus $F_0=F'_0=0$, and Cauchy's
formula in $t$ gives the claimed full-function $O(t^2)$ bound.
\end{proof}

\begin{remark}\label{an:source-cauchy-scope}
For a fixed finite entire incidence space, actual exterior Cauchy
data can also bound its incidence coefficients: at a fixed sphere
$R_{\mathrm{ext}}$ the exact identity is
\[
 a_{lm}=\frac{R_{\mathrm{ext}}^2}{\ii}
 [U_{lm}(R_{\mathrm{ext}})H_l'(R_{\mathrm{ext}})
      -\partial_rU_{lm}(R_{\mathrm{ext}})H_l(R_{\mathrm{ext}})].
\]
Choose finitely many coefficient functionals distinguishing that
finite space and take their bounded left inverse. This bounds its
complex sup norms. No such finite-dimensional recovery is used or
asserted for the arbitrary local inputs of Theorem~\ref{an:local-section}.
\end{remark}

\subsection{The actual exterior conormal operator}
\begin{lemma}\label{an:variational}
For an embedding $X:S^2\to\C^3$ sufficiently close to $b\theta$
in $C^2$, there is a norm-holomorphic exterior conormal operator
in fixed reference measure, satisfying
\begin{equation}\label{an:dtN-Sobolev}
 \|\Lambda_X-\Lambda_b\|_{H^{1/2}\to H^{-1/2}}
          \le C\|X-b\theta\|_{C^2}.
\end{equation}
For real embeddings, $\Lambda_X=j_XT_X$, where $j_X\dd\Omega$
is actual surface measure and $T_X$ the actual exterior
outward-normal DtN.
\end{lemma}
\begin{proof}
On the reference annulus $b<|x|<R$ take a fixed cutoff $\chi_0$
equal to one near $b$, zero near $R$, and define
\[
 \Psi_X(r\theta)=r\theta+\chi_0(r)(X(\theta)-b\theta),\quad
 B_X=D\Psi_X,\quad d_X=\det B_X,\quad
 A_X=d_XB_X^{-1}B_X^{-T}.
\]
Small $C^1$ distance makes the real map a diffeomorphism, by a
uniform Lipschitz perturbation argument and the identity at $R$.
The coefficients are holomorphic and close to their spherical
values; the transpose is bilinear. The exact outer spherical DtN
has eigenvalues
\[
 t_l=kH_l'(kR)/H_l(kR)=-(l+1)/R+O((l+1)^{-1}),\quad
 \operatorname{Im}t_l=\frac1{kR^2|H_l(kR)|^2}>0.
\]
On $V=\{v\in H^1:v|_{r=b}=0\}$ use
\begin{equation}\label{an:variational-form}
 a_X(u,v)=\int(A_X\nabla u\cdot\nabla\bar v-k^2d_Xu\bar v)
 -\int_{r=R}(T_Ru)\bar v.
\end{equation}
Compare $a_b$ with the positive form having volume integrand
$\nabla u\cdot\nabla\bar v+u\bar v$ and boundary term
$\int((\mathcal N+1)u/R)\bar v$. The latter is a Riesz
isomorphism; their difference is compact by the Sobolev facts
above and the diagonal remainder $O((l+1)^{-1})$. In a homogeneous
kernel, imaginary parts force all outer coefficients to vanish;
the natural boundary condition also gives zero radial derivative.
Each radial harmonic ODE with these Cauchy data is zero.
For completeness, injectivity of identity plus compact implies
invertibility here: approximate its compact part by finite rank,
factor the remaining norm-small perturbation, then use finite
dimensional linear algebra on the finite-rank range. Thus $a_b$
has a bounded inverse, and $a_X^{-1}$ is a convergent Neumann
series.

For Dirichlet datum $f$, choose the fixed bounded trace extension
$Ef$ and solve $u=Ef+w$, $a_X(w,v)=-a_X(Ef,v)$. Define
\[
 \langle\Lambda_X f,g\rangle=-a_X(u,Eg),
\]
where $Eg$ may vanish near $R$. Independence from extension
follows from the equation. The minus sign accounts for the inner
outward normal of the annulus being opposite to the exterior
obstacle normal. Integration by parts gives $j_XT_X$ for real
$X$. At $R$ the exact spherical DtN glues to the full outgoing
solution with matching Cauchy data and no surface source.
The same inverse estimates give \eqref{an:dtN-Sobolev} and
norm holomorphy. They also give uniform physical $H^1$ bounds.
\end{proof}

\begin{lemma}[Rotation and exact angular weight]\label{an:rotation}
Suppose the equivariant rotated embeddings
$X_z(\theta)=R_{-z}X(R_z\theta)$ are uniformly $C^2$-close to
$b\theta$ for $|\operatorname{Im}z|\le\tau$, with a fixed
slightly larger neighborhood. Then
\begin{equation}\label{an:quarter-estimate}
 \|\Lambda_X-\Lambda_b\|_{\mathcal A_\tau^{1/4}
                                   \to\mathcal A_\tau^{-3/4}}
 \le C\varepsilon.
\end{equation}
Analytic multiplication factors have the analogous same-space
bounds at this weight.
\end{lemma}
\begin{proof}
For zonal polynomials, physical covariance gives
$\Lambda_{X_z}(f\circ R_z)=(\Lambda_Xf)\circ R_z$ for real $z$.
Finite-degree projection and holomorphic continuation extend the
identity without assuming that its infinite output is analytic.
The exact rotation norm is
$\|Y_{l0}\circ R_{\ii\tau}\|_2^2=P_l(\cosh2\tau)$.
The addition theorem proves this first for real unit vectors and
then polynomially for complex unit vectors. The Laplace integral
used in Lemma~\ref{an:source} gives, uniformly on positive compact
$\tau$ intervals,
\begin{equation}\label{an:rotation-weight}
 c\frac{e^{2\tau l}}{\sqrt{l+1}}\le P_l(\cosh2\tau)
                  \le C\frac{e^{2\tau l}}{\sqrt{l+1}}.
\end{equation}
For the upper bound divide the integral's factor by $e^{2\tau}$,
write it as $1-c_\tau(1-\cos t)$, and dominate it by
$e^{-2c_\tau t^2/\pi^2}$; the lower bound restricts to
$t\le(l+1)^{-1/2}$. Different degrees remain orthogonal.
Multiplying \eqref{an:rotation-weight} by the Sobolev weights
$(l+1)^{\pm1}$ in \eqref{an:dtN-Sobolev} proves precisely the
quarter powers in \eqref{an:quarter-estimate}. Density identifies
the completion with the physical operator. Rotate a scalar
multiplier as well and use the fixed Sobolev product bound to
obtain its assertion. A geometry margin is used, not a reduction
of the datum's angular width.
\end{proof}

\subsection{The meridian gauge and the complete outgoing transfer}
Fix $Q\in I\Subset(0,1)$, $s_0=\log Q$, and
$\mathcal D=\log(1/Q)$. Initially take a fixed annulus containing
\[
 Qe^{-\sigma}<|w|<Q^{-1}e^\sigma
\]
with strict uniform margins. Let $\Phi$ be close to $bw$, real
under conjugation. With $r=e^s$, $w_\pm=re^{\pm\ii\theta}$,
$\mu=\cos\theta$, define
\begin{equation}\label{an:meridian-factors}
 M=\frac{\Phi(w_+)-\Phi(w_-)}{w_+-w_-},\quad
 J=\Phi'(w_+)\Phi'(w_-),\quad
 Z=\frac{\Phi(w_+)+\Phi(w_-)}2.
\end{equation}
Use the derivative value of $M$ on the diagonal. The actual
revolved embedding is
$X_r(\theta)=(rM\theta_1,rM\theta_2,Z)$.
Symmetric divided differences extend holomorphically through
$\mu=\pm1$. Local Taylor bounds and compact bounds for separated
pairs give smallness, univalence and regular positive revolution;
no straight chord through the excluded origin is used.

\begin{lemma}\label{an:gauge}
For an actual axisymmetric Helmholtz field $u$, the regular gauge
$y=e^{s/2}\sqrt M\,u$ satisfies
\begin{equation}\label{an:gauged-equation}
 y_{ss}-(\mathcal N+1/2)^2y+[k^2e^{2s}J+K]y=0,
 \qquad K=\frac{J/M^2-1}{4(1-\mu^2)}.
\end{equation}
The potential extends through both poles and
$K(\pm1)=-r^2\mathcal S(\Phi)(\pm r)/6$, where
$\mathcal S(\Phi)=\Phi'''/\Phi'-(3/2)(\Phi''/\Phi')^2$.
The true outgoing outer condition is
\begin{equation}\label{an:outer-condition}
 y_s=B_\Phi y,\qquad
 B_\Phi=\tfrac12+\frac{M_s}{2M}
                   +M_1^{-1/2}\Lambda_{X_1}M_1^{-1/2}.
\end{equation}
Its spherical value is
$B_0Y_{l0}=[1/2+kbH_l'(kb)/H_l(kb)]Y_{l0}$.
\end{lemma}
\begin{proof}
In physical meridian coordinates $Z,Y$, set $v=\sqrt Y\,u$.
Direct differentiation gives
$v_{ZZ}+v_{YY}+[k^2+1/(4Y^2)]v=0$.
Pulling back conformally and using $Y=r\sin\theta M$ gives
\eqref{an:gauged-equation}; its angular operator before the
$e^{s/2}$ gauge is $(1-\mu^2)\partial_\mu^2-2\mu\partial_\mu$,
the spherical operator. Near a pole, center the roots at
$m=r\mu$ and put $h=\ii r\sqrt{1-\mu^2}$. Then
\[
 M=\Phi'(m)+h^2\Phi'''(m)/6+O(h^4),\quad
 J=\Phi'(m)^2+h^2[\Phi'(m)\Phi'''(m)-\Phi''(m)^2]+O(h^4).
\]
Substitution proves the pole value and removability. The final
gauge $\sqrt M$ is regular and nonzero at the axes, although the
intermediate $\sqrt Y$ is not. The meridian speed is $r\sqrt J$,
normal derivative is $(r\sqrt J)^{-1}\partial_s$, and surface
density in $\dd\Omega$ is $r^2M\sqrt J$. At $r=1$,
$\Lambda_{X_1}=M\sqrt J T_{X_1}$. Differentiating the gauge
now gives exactly \eqref{an:outer-condition}, with both
multipliers and the area factor retained.
\end{proof}

Put $w(s)=\sigma+s-s_0$ and $p_*=1/4$. On its angular ellipse,
the map arguments obey
$|w_\pm|\ge Qe^{-\sigma}$ and $|w_\pm|\le Q^{-1}e^\sigma$.
Thus the fixed geometry margins give a uniform additional width.
The actual interior perturbation
\[
 V_\Phi=k^2e^{2s}(J-b^2)+K
\]
is a small multiplier on $\mathcal A_{w(s)}^{p_*}$.
Here is an all-mode proof of this claim. A bounded analytic
coefficient on the wider ellipse has Legendre coefficients
$|v_j|\le C\varepsilon(j+1)e^{-(w(s)+\delta/2)j}$, by
truncating its symmetric Laurent series and pairing with $P_j$.
Multiplication by $P_j$ has degree bandwidth $j$ and normalized
matrix entries at most one, since its $L^2$ norm is at most one.
After weight conjugation, Schur's row and column bounds are at
most $(2j+1)(j+1)^{|p_*|}e^{w(s)j}$. Summing proves the claim.
Lemma~\ref{an:rotation} similarly gives
\begin{equation}\label{an:outer-small}
 \|B_\Phi-B_0\|_{\mathcal A_{\sigma+\mathcal D}^{p_*}
                           \to\mathcal A_{\sigma+\mathcal D}^{p_*-1}}
 \le C\varepsilon.
\end{equation}

\begin{proposition}[Exact-width outgoing propagation]\label{an:propagation}
Let $E_{\Phi,Q}$ be actual outgoing Dirichlet propagation from
$X_Q$ to $X_1$ in their common conformal parameters. Then
\begin{equation}\label{an:normalized-transfer}
 \mathcal K_{\Phi,Q}
 =Q^{-\mathcal N}M_1^{1/2}E_{\Phi,Q}Q^{-1/2}M_Q^{-1/2}
\end{equation}
is an isomorphism of $\mathcal A_\sigma^{p_*}$ onto itself,
uniformly for small geometry and $Q\in I$. Its difference from
the spherical diagonal
$Q^{-l-1/2}H_l(kb)/H_l(kbQ)$ has norm at most $C\varepsilon$.
\end{proposition}
\begin{proof}
Set $a_Q=bQ$,
$\phi_l(R)=j_l(kR)y_l(ka_Q)-y_l(kR)j_l(ka_Q)$,
$A_l(s)=e^{s/2}\phi_l(be^s)$ and
$C_l(s)=e^{s/2}H_l(kbe^s)$.
For $W(f,g)=fg'-f'g$ the exact Wronskians are
\[
 W_R(\phi_l,H_l(kR))=H_l(ka_Q)/(kR^2),\quad
 W_s(A_l,C_l)=H_l(ka_Q)/(kb).
\]
Hence the inner-zero, outer-outgoing Green kernel and boundary
lifts are
\begin{equation}\label{an:green-kernels}
 G_l(s,s')=\frac{kbA_l(\min(s,s'))C_l(\max(s,s'))}{H_l(ka_Q)},
 \quad Z_l(s)=-G_l(s,0),\quad D_l(s)=C_l(s)/C_l(s_0).
\end{equation}
The derivative jump of $G_l$ is $+1$, while $Z_l$ has outer
Robin trace $+1$. No shell Dirichlet spectral restriction is
involved. Lemma~\ref{an:radial-asymptotics}, estimating the two
products in $\phi_l$ separately, gives
\begin{equation}\label{an:green-estimates}
 |G_l(s,s')|\le\frac C{l+1}e^{-(l+1/2)|s-s'|},\qquad
 |D_l(s)|\le Ce^{-(l+1/2)(s-s_0)}.
\end{equation}
The reflected product is bounded by
$e^{-(l+1/2)(s+s'-2s_0)}$ and is no larger. Finite low degrees
are absorbed using nonzero Hankel denominators on the compact
parameter interval. One $s$ derivative costs at most $C(l+1)$;
further ones follow from the ODE off the diagonal.

Use the Banach space with norm
$\|y\|_{\mathcal Y}=\sup_{s_0\le s\le0}\|y(s)\|_{w(s),p_*}$,
requiring weighted continuity in $s$. Since $w(s)-w(s')=s-s'$,
the angular exponential cancels the forward decay in
\eqref{an:green-estimates}, and the reverse direction decays.
Minkowski's inequality gives
\[
 \|GF\|_{\mathcal Y}\le C\|F\|_{\mathcal Y},\quad
 \|ZR\|_{\mathcal Y}\le C\|R\|_{\sigma+\mathcal D,p_*-1},\quad
 \|Dg\|_{\mathcal Y}\le C\|g\|_{\sigma,p_*}.
\]
Finite harmonic density and dominated convergence prove the
continuity assertions. This is boundedness at the critical
increasing weight, not a two-derivative gain.
Solve the complete integral equation
\begin{equation}\label{an:full-integral}
 y=Dg-G(V_\Phi y)+Z[(B_\Phi-B_0)y(0)].
\end{equation}
The last two terms have norm at most $C\varepsilon<1/2$.
Their Neumann series gives
$\|y-Dg\|_{\mathcal Y}\le C\varepsilon\|g\|_{\sigma,p_*}$.
Positive angular width and the differentiated kernel estimates
make this a classical real-shell solution, including the poles.
At the outer wall attach the actual exterior solution of
Lemma~\ref{an:variational}. Condition~\eqref{an:outer-condition}
matches the true normal derivatives, so Green's identity leaves
no surface source. Inverting the regular gauge gives precisely
the outgoing solution for inner datum
$Q^{-1/2}M_Q^{-1/2}g$, by uniqueness. Thus the integral equation
is the actual physical propagation.

At the sphere the diagonal in the statement is nonzero and tends
uniformly to $Q^{1/2}$. Its finitely many remaining values have a
positive minimum in modulus. The spherical map is an isomorphism,
and norm perturbation proves the full onto statement. All factors
in \eqref{an:normalized-transfer} are in the written order.
\end{proof}

\begin{corollary}\label{an:residual-domain}
For any local analytic axisymmetric incidence $q$ controlled on
the required complex embeddings, its actual residual is
$F=q_b-E_{\Phi,Q}q_a$. It belongs, after multiplication by
$M_1^{1/2}$, to $\mathcal A_{\sigma+\mathcal D}^{p_*}$.
The outgoing correction with outer trace $-F$ has inner trace
\[
 -Q^{-1/2}M_Q^{-1/2}\mathcal K_{\Phi,Q}^{-1}
                         [Q^{-\mathcal N}M_1^{1/2}F].
\]
This is a complete outgoing field; its inner trace is generally
nonzero and is not yet a real wall displacement.
\end{corollary}
\begin{proof}
The analytic input traces lie in the stated spaces. To check
regularity at the axes, expand an analytic rotation-invariant
function in the axial coordinate and $x_1^2+x_2^2$; on the
embedding these are $Z$ and $r^2(1-\mu^2)M^2$. The expansion
converges uniformly on the fixed compact. Apply
Proposition~\ref{an:propagation} and invert its factors.
\end{proof}

\subsection{Real projection at deformed walls}
For fixed $\lambda$, phase-normalize all traces by $e^{-\ii\chi}$.
For the actual inner-obstacle solution $U=q+w$, write
\[
 F=e^{-\ii\chi}U|_{X_1},\quad
 c_a=e^{-\ii\chi}\partial_\nu U|_{X_Q},\quad
 c_b=e^{-\ii\chi}\partial_\nu U|_{X_1},\quad
 F_j=e^{-\ii\chi}(Q_j|_{X_1}-E_{\Phi,Q}Q_j|_{X_Q}).
\]
Both normals are the exterior normals of the corresponding
central materials. Introduce real-linear coefficient operators
\begin{equation}\label{an:real-projections}
 \mathcal Rf=\frac{\zeta f^\#-\bar\zeta f}{\zeta-\bar\zeta},
 \qquad
 \mathcal Sf=\frac{f-f^\#}{\zeta-\bar\zeta},
 \qquad f=\mathcal Rf+\zeta\mathcal Sf.
\end{equation}
They take real values on the real interval and are bounded on
every angular space. Put $b_R=\mathcal Rc_b$, $b_S=\mathcal Sc_b$.
At the seed $b_R=\alpha$ and $b_S=\beta P_3$. For nearby
actual configurations define
\begin{equation}\label{an:real-J}
 \mathcal J_bf=\mathcal Sf-(b_S/b_R)\mathcal Rf
              =\operatorname{Im}(c_b^\#f)/(vb_R)
\end{equation}
on the real interval and extend by reflection. The justification
of the nonzero denominator, including its complex domain, follows
below; neither individual normal is divided out.

\begin{lemma}[Correct higher-order rotated estimate]\label{an:leibniz}
Suppose the meridian map is in a sufficiently small
twelve-derivative neighborhood on
$\mathbb A_H=\{e^{-H}<|w|<e^H\}$, with
$\sigma=H-\log(1/Q)\ge\sigma_*>0$ and $H,Q$ in fixed compact
intervals. Here $X=X_1$ is the outer revolved embedding defined
from \eqref{an:meridian-factors}, and
$\tau=H=\sigma+\log(1/Q)$. The controlled annulus supplies
$X_z(\theta)=R_{-z}X_1(R_z\theta)$ for $|\operatorname{Im}z|\le H$;
thus this is the outer conormal estimate at its actual terminal
rotation width. For the orders $r=0,4$ needed here,
\begin{equation}\label{an:correct-weight}
 \| (\Lambda_X-\Lambda_b)f\|_{\tau,r-3/4}
          \le C_r\varepsilon\|f\|_{\tau,r+1/4}
\end{equation}
at the same angular width $\tau$. The constants are uniform at
the terminal widths. The corresponding multiplier estimates
preserve the same polynomial order.
\end{lemma}
\begin{proof}
Let $A(z)=\Lambda_{X_z}-\Lambda_b$, $f_z=f\circ R_z$,
$g=(\Lambda_X-\Lambda_b)f$. Covariance gives $g_z=A(z)f_z$
degree by degree. The correct operator estimates are
\begin{equation}\label{an:operator-derivatives}
 \|\partial_z^qA(z)\|_{H^{1/2}\to H^{-1/2}}
       \le C_r\varepsilon\quad(0\le q\le r).
\end{equation}
Indeed derivatives of the inverse in
\eqref{an:variational-form} are finite sums of products of its
uniformly bounded inverse and coefficient derivatives. Every
positive derivative of the covariantly rotated spherical
embedding vanishes. Each term in its difference therefore has
an $O(\varepsilon)$ coefficient or embedding derivative. The
required first $q$ embedding derivatives in $C^2$ are supplied
by the finite map derivatives, not by a Cauchy estimate across
a shrinking angular margin.

For precision at the poles, the two roots
$r(\mu\pm\sqrt{\mu^2-1})$ stay in fixed holomorphic map disks
on fixed complex $\mu$ disks about $\pm1$. Their centers $\pm r$
have uniform positive distance from the annular boundary because
$\sigma\ge\sigma_*$. Symmetric divided differences and the
removed potential $K$ are bounded there, and Cauchy's formula
on those fixed disks controls their required derivatives. Away
from the disks all denominators are separated and finite
differentiation applies. This avoids any assertion that arbitrary
raw $\mu$ derivatives always cost their order plus three map
derivatives. For $r=0,4$ the required rotated embedding, gauge
and potential derivatives fit the fixed twelve-derivative norm.

For zonal polynomials the full product estimate is
\begin{align}
 \|\partial_z^rg_z\|_{H^{-1/2}}
 &\le\sum_{j=0}^r\binom rj
 \|\partial_z^{r-j}A(z)\|_{H^{1/2}\to H^{-1/2}}
                         \|\partial_z^jf_z\|_{H^{1/2}}\nonumber\\
 &\le C_r\varepsilon\sum_{j=0}^r
                         \|\partial_z^jf_z\|_{H^{1/2}}.
 \label{an:full-Leibniz}
\end{align}
Also $\|g_z\|_{H^{-1/2}}\le C\varepsilon\|f_z\|_{H^{1/2}}$.
The input derivatives in \eqref{an:full-Leibniz} are indispensable.
Diagonalize the second-axis rotation generator in degree $l$,
with eigenvalues $m\in[-l,l]\cap\mathbb Z$, and write $a_{lm}$
for the coordinates of $Y_{l0}$. Set
\[
 M_{l,j}(\tau)=\sum_m m^{2j}|a_{lm}|^2e^{-2\tau m}.
\]
Then $M_{l,0}=P_l(\cosh2\tau)$ and
$M_{l,j}\le l^{2j}M_{l,0}$. Uniformly on a positive compact
$\tau$ interval,
\begin{equation}\label{an:moment-lower}
 M_{l,0}+M_{l,r}\ge
          c_r e^{2\tau l}(l+1)^{2r-1/2}.
\end{equation}
To prove the lower bound, differentiate the Laplace integral
$2r$ times. If $A=\cosh2\tau+\sinh2\tau\cos t$, then
$A''=4A$. Every term has an even total number of odd derivatives
and is nonnegative. For sufficiently large $l$, retain
$(l)_{2r}A^{l-2r}(A')^{2r}$ and restrict to
$0\le t\le c/\sqrt{l+1}$. There $A'/A$ has a uniform positive
lower bound and $A^l$ has the same Gaussian lower bound as in
\eqref{an:rotation-weight}. Finitely many smaller $l$ are
covered by $M_{l,0}$. The upper bound follows from $|m|\le l$.

At $z=\ii\tau$ orthogonality of different degrees gives
\begin{align*}
 \|\partial_z^jf_z\|_{H^{1/2}}^2
 &=\sum_l(l+1)|f_l|^2M_{l,j}
 \le C_j\|f\|_{\tau,j+1/4}^2
 \le C_j\|f\|_{\tau,r+1/4}^2,\\
 \|g_z\|_{H^{-1/2}}^2+\|\partial_z^rg_z\|_{H^{-1/2}}^2
 &=\sum_l(l+1)^{-1}|g_l|^2(M_{l,0}+M_{l,r})
 \ge c_r\|g\|_{\tau,r-3/4}^2.
\end{align*}
Combining these with \eqref{an:full-Leibniz} proves
\eqref{an:correct-weight}. Density gives the same physical
operator. First proving at smaller widths and then increasing
to the endpoint uses uniform finite derivative constants and
Fatou's inequality; it does not assume a uniform spare analytic
width. The multiplier proof differentiates the rotated product
in the same way and uses the fixed Sobolev product bound. No
unrestricted-$r$ conclusion from twelve map derivatives is used.
\end{proof}

\begin{remark}[Why the input order cannot be omitted]
\label{an:scaling-test}
For the admissible common scaling $\Phi=b(1+\varepsilon)w$,
the reference conormal eigenvalue at radius $B=b(1+\varepsilon)$
is $B^2kH_l'(kB)/H_l(kB)$. Its difference from radius $b$ is
$-b\varepsilon(l+1)+O(\varepsilon/(l+1))$. At rotation parameter
zero, $r$ derivatives of the full product multiply this by
$L_y^rY_{l0}$. The exact second moment is
$\|L_yY_{l0}\|_2^2=l(l+1)/2$; Jensen's inequality gives
$\|L_y^rY_{l0}\|_2^2\ge[l(l+1)/2]^r$. Thus its operator norm
on undifferentiated $H^{1/2}$ input would grow as
$|\varepsilon|l^r$ for $r>0$. This test is consistent with,
and explains the necessity of, the input space in
\eqref{an:correct-weight}.
\end{remark}

\begin{lemma}\label{an:normal-bounds}
In the neighborhood of Lemma~\ref{an:leibniz}, for uniformly
controlled analytic input close to $q_0$, the actual phase-normal
factors obey
\[
 c_a\to\gamma(1+\zeta P_3)\text{ in }\mathcal A_\sigma^{p_*+3},
 \qquad c_b\to B\text{ in }\mathcal A_H^{p_*+3}
\]
as geometry and input tend to the seed. The convergence and all
multiplier bounds are uniform on $\mathcal L$. In particular
$b_R$ is bounded away from zero on the full complex ellipse.
\end{lemma}
\begin{proof}
Apply Lemma~\ref{an:leibniz} for $r=0,4$ to the gauge, potential
and outer conormal in Proposition~\ref{an:propagation}. The
Green construction therefore works at both polynomial orders
$p_*$ and $p_*+4$. Differentiating its radial kernel costs one
order, so $y_s\in\mathcal A_{w(s)}^{p_*+3}$. The actual normal
derivatives use $(Q\sqrt{J_Q})^{-1}\partial_s$ at the inner
wall and $J_1^{-1/2}\partial_s$ at the outer, with all regular
factors retained. The incidence compositions have uniformly
bounded $p_*+4$ norms on their fixed complex compact; for local
inputs this is proved in Lemma~\ref{an:local-input-bounds} below.
The resolvent estimates and these explicit formulas give
continuity and convergence to the seed normals. At a round
radius $bQ$, the finite degree-zero/three solution varies
continuously with $Q$, which handles the varying modulus.

The exact rotation norm identifies $\mathcal A_\tau^{p_*+3}$
with rotated $H^{7/2}$. In dimension two, $H^{7/2}\hookrightarrow
C^2$ by Fourier Cauchy--Schwarz on a finite chart cover, since
$7/2>2+2/2$. The points $(R_{\ii\tau}\theta)_3$ fill the closed
ellipse as $\theta$ ranges over the real sphere. Thus the normal
factors and their first two rotated derivatives are controlled
on that whole ellipse. Since $\mathcal RB=\alpha\ne0$, its
small perturbation $b_R$ has a uniform nonzero lower bound.
\end{proof}

\begin{proposition}[Deformed real inverse]\label{an:real-inverse}
Let $T=\sigma+\log(1/Q)$ and define
\[
 A_*h=(v\alpha/\gamma)\mathcal J_bE_{\Phi,Q}(c_ah),\quad
 G_j=(v\alpha/\gamma)\mathcal J_bF_j,
 \qquad
 \mathcal L_*(h,d)=P_{\ge1}(A_*h-d_1G_1-d_2G_2).
\]
For all actual nearby configurations this is a real bounded
isomorphism
$\mathcal A_\sigma^{p_*}\times\R^2\to
P_{\ge1}\mathcal A_T^{p_*}$, with the uniform identifications
and estimates specified below.
\end{proposition}
\begin{proof}
At the seed the operator is exactly
\eqref{an:augmented-base}, since $G_j=P_j$. The variable target
must be normalized using
\begin{equation}\label{an:variable-D}
 D_n(Q)=(Q/\bar q)^{n+1}D_n(u)
\end{equation}
on rows $n+3$ and the unchanged two low coordinates. These
denominators identify the output with the fixed weighted Hilbert
space of Proposition~\ref{an:hilbert-inverse}, uniformly for
$Q$ near $\bar q$. They do not compare $Q^n$ and $\bar q^n$ in
one unnormalized exponential norm.
From \eqref{an:normalized-transfer},
\[
 E_{\Phi,Q}=M_1^{-1/2}Q^{\mathcal N}\mathcal K_{\Phi,Q}
                                 Q^{1/2}M_Q^{1/2}.
\]
Input multipliers are bounded at $\sigma$; output multipliers,
including those in $\mathcal J_b$, are bounded at $T$.
Conjugation by $Q^{-\mathcal N}$ transports their output norms
exactly to the input space. Reflection commutes with the real
diagonal $Q^{\mathcal N}$. The spherical normalized multiplier
$m_l(Q)=Q^{-l}H_l(b)/H_l(bQ)$ satisfies
\[
 \partial_Q\log m_l=-l/Q-bH_l'(bQ)/H_l(bQ)=1/Q+O(l^{-1}).
\]
Lemma~\ref{an:radial-asymptotics} and the finite low-degree
nonzero denominators therefore give norm-Lipschitz dependence
on $Q$. Finite shifts in \eqref{an:variable-D} give only bounded
continuous powers of $Q$. The fixed polynomial multiplier has
finite bandwidth; its small deformed remainders are handled by
the transported multiplier estimate without truncation.
The control responses $F_j$ converge in the same output norm.
Every term is thus a small bounded perturbation of the full
base isomorphism. Its Neumann inverse proves the assertion.
All constructions preserve real coefficient subspaces. Individual
complex zeros of $c_a,c_b$ never appear as denominators.
\end{proof}

\begin{proposition}[Complete projected correction and flux]
\label{an:projected-correction}
For the actual residual $F$, put
$g=(v\alpha/\gamma)\mathcal J_bF$ and solve
\begin{equation}\label{an:normal-correction}
 \mathcal L_*(h_a,d)=P_{\ge1}g,\qquad
 h_b=-\frac{\mathcal R[F+d_1F_1+d_2F_2-E_{\Phi,Q}(c_ah_a)]}{b_R}.
\end{equation}
All three corrections are real and have norm at most
$C\|F\|_{T,p_*}$ in their respective spaces. The complete
linearized residual is
\begin{equation}\label{an:constant-defect}
 V=F+d_1F_1+d_2F_2-E_{\Phi,Q}(c_ah_a)+c_bh_b=\zeta c_*
\end{equation}
for one real constant $c_*$. For an actual small nonlinear update,
if its pulled-back residual is $\zeta c_*+R_2$, then
$|c_*|\le C\|R_2\|_{C^0}$.
\end{proposition}
\begin{proof}
The inverse and multipliers give the stated bound.
Equation~\eqref{an:normal-correction} sets $\mathcal RV=0$ and
all nonconstant coefficients of $\mathcal SV$ to zero, yielding
\eqref{an:constant-defect} in the full function space.
To identify the derivative physically, extend the inner normal
velocity smoothly into a compactly supported deformation, zero
near the outer wall and infinity. Differentiate the pulled-back
variational inverse, then subtract $\nabla U$ times the
deformation from the material derivative. The result solves the
unchanged Helmholtz equation, is outgoing after its incident
derivative, and has inner trace $-\partial_\nu U h_a$ from the
exact inner zero value. Its outer phase-normalized trace is
$d_1F_1+d_2F_2-E(c_ah_a)$ by outgoing uniqueness. Evaluation at
the actual outer normal graph adds $c_bh_b$. This is the complete
shape derivative, with the inner normal source retained.

For completeness the physical normal-graph Taylor remainder is
quadratic in every fixed real $C^m$ norm. Pullback coefficients
have convergent matrix power series with linear $C^1$ bound and
quadratic remainder; the resolvent identity gives the same
$H^1$ estimates for the actual field. Mixed incidence and shape
terms are bounded by $C\|h\|_{C^1}|d|$. Near the outer wall the
deformation can be the identity, so the Eulerian remainders solve
constant-coefficient Helmholtz there. Nested cutoffs and
$\|v\|_{H^{s+2}}\le C(\|\Delta v\|_{H^s}+\|v\|_2)$,
with interpolation for cutoff first derivatives, give all local
$C^m$ estimates. Taylor evaluation on the outer graph then has
remainder at most
$C_m(\|h_a\|_{C^{m+2}}+\|h_b\|_{C^{m+2}}+|d|)^2$.
Positive angular widths bound these norms by the analytic
residual. A fixed $C^2$ smallness suffices for embeddings.

The actual updated field vanishes on the entire inner wall, so
Green's identity in the actual shell gives
\[
 0=c_*\int\operatorname{Im}(\bar\zeta c_{b,\mathrm{new}})\,\dd S
       +\int\operatorname{Im}(\overline{R_2}c_{b,\mathrm{new}})\,\dd S.
\]
At the seed the first coefficient is
$-4\pi b^2v\alpha\ne0$. Actual normals and surface measure
remain bounded and this coefficient stays separated from zero.
The asserted control of $c_*$ follows. The flux is applied only
after all projected equations and an actual remainder have been
established; the total field itself is never called outgoing.
\end{proof}

\subsection{Conformal realization and the uniform analytic update}
Measure the geometry by
\[
 \|\Phi-bw\|_{m,H}
 =\max_{0\le j\le m}\sup_{\overline{\mathbb A_H}}
                         |(w\partial_w)^j(\Phi-bw)|,\qquad m=12.
\]
Widths lie in one compact interval and
$H-\log(1/Q)\ge\sigma_*>0$. The fixed pole disks used in
Lemma~\ref{an:leibniz} remain uniform throughout this neighborhood.

\begin{lemma}[Both normal velocities in one annular map]
\label{an:conformal-correction}
For the correction of Proposition~\ref{an:projected-correction}
let $e=\|F\|_{H,p_*}$. For $0<\delta<1$ sufficiently small
relative to the fixed widths there are a real-symmetric
holomorphic increment $\Xi$ and a real modulus increment $dQ$
which realize exactly $h_a,h_b$ as normal velocities. They obey
\begin{equation}\label{an:Xi-bound}
 \|\Xi\|_{12,H-3\delta}\le C\delta^{-15}e,\qquad
                         |dQ|+|d|\le Ce.
\end{equation}
The retained outer tangential contribution to the residual has
norm at most $C\delta^{-10}e^2$ in
$\mathcal A_{H-4\delta}^{p_*}$.
\end{lemma}
\begin{proof}
On the real circles let
$g_b=h_b/\sqrt{J_1}$ and $g_a=h_a/(Q\sqrt{J_Q})$.
Write their even real Fourier series as
$g_b=\sum B_ne^{\ii n\theta}$, $g_a=\sum A_ne^{\ii n\theta}$,
where opposite coefficients agree. Define
\begin{align}
 dQ&=Q(A_0-B_0),& f_0&=B_0,\nonumber\\
 f_n&=\frac{2(B_n-Q^nA_n)}{1-Q^{2n}},&
 f_{-n}&=\frac{2(Q^nA_n-Q^{2n}B_n)}{1-Q^{2n}}\quad(n\ge1),
 \label{an:Laurent-correction}\\
 f(w)&=\sum_{n\in\mathbb Z}f_nw^n,&\Xi(w)&=w\Phi'(w)f(w).
 \nonumber
\end{align}
All denominators are uniformly nonzero. On the outer circle
$\operatorname{Re}f=g_b$; on the inner it is $g_a-dQ/Q$.
The normal component of $\Xi$ is $r\sqrt{J_r}\operatorname{Re}f$,
and moving the inner radius adds $dQ\sqrt{J_Q}$. These identities
prove the two exact normal velocities, including their means.

For $h\in\mathcal A_\tau^{p_*}$ the harmonic coefficient
bound and Cauchy--Schwarz give, on the strip $\tau-\delta$,
\begin{equation}\label{an:strip-loss}
 \sup|\partial_\theta^jh|
       \le C_j\delta^{-j-2}\|h\|_{\tau,p_*}.
\end{equation}
One may use $|Y_{l0}(\cos\theta)|\le C\sqrt{l+1}
e^{(\tau-\delta)l}$, then a Cauchy estimate on an intermediate
strip for derivatives and a geometric-power sum. The deliberately
larger integer exponents suffice. Multiplier bounds are available
on the original spaces by Lemma~\ref{an:normal-bounds}. Thus
\[
 |A_n|\le C\delta^{-2}e\,e^{-(\sigma-\delta)|n|},\quad
 |B_n|\le C\delta^{-2}e\,e^{-(H-\delta)|n|}.
\]
The identity $Q^ne^{-(\sigma-\delta)n}=e^{-(H-\delta)n}$
makes \eqref{an:Laurent-correction} convergent on the full
annulus and bounds its sup norm by $C\delta^{-3}e$ on
$H-2\delta$. Multiplication by $w\Phi'$ is uniformly bounded
there. Taking twelve Cauchy derivatives on the smaller
$H-3\delta$ gives \eqref{an:Xi-bound}; taking them on
$H-2\delta$ instead would unjustifiably require a thirteenth
map derivative. The asserted domain is part of the estimate.

The outer tangential parameter velocity is $\operatorname{Im}f$,
so the complete transported residual adds
$\operatorname{Im}f\,\partial_\theta F$. It extends through
both poles: both factors are odd in $\theta$ and their sine
factors cancel in the invariant coordinate. Bounds from
\eqref{an:strip-loss} give $C\delta^{-3}e$ for each factor
on an intermediate strip. Converting the product sup bound to
the smaller angular space costs at most $C\delta^{-2}$ by
polynomial approximation. The stated conservative power ten
absorbs these losses. The term is quadratic in the current
actual residual. The inner tangential derivative is zero because
its entire value trace is zero.
\end{proof}

\begin{lemma}[Complex modulus and actual Taylor remainder]
\label{an:complex-Q}
The physical residual map has a locally bounded holomorphic
extension in the small complex geometry, modulus and input
parameters into a fixed slightly smaller angular space. The
update using \eqref{an:Laurent-correction} satisfies
\begin{align}
 \|F_{\mathrm{new}}\|_{H-8\delta,p_*}
       &\le C\delta^{-40}e^2,\nonumber\\
 \|\Phi_{\mathrm{new}}-\Phi\|_{12,H-8\delta}
       &\le C\delta^{-15}e,\qquad
 |Q_{\mathrm{new}}-Q|+|d|\le Ce,
 \label{an:analytic-step}
\end{align}
provided $e\le c\delta^{16}$ and the configuration is in the
uniform neighborhood.
\end{lemma}
\begin{proof}
Choose one branch of $\log Q$ near the positive interval $I$,
and parameterize the radial segment by
$s(x)=(1-x)\log Q$, $0\le x\le1$. Use the same radial functions,
Wronskians and integrals in \eqref{an:green-kernels} along this
complex segment. The finitely many low denominators $H_l(bQ)$
remain nonzero after shrinking the neighborhood.
Lemma~\ref{an:radial-asymptotics} on the compact complex radial
set controls all remaining degrees and derivatives. For ordered
$x\ge x'$ the Green factor uses
$e^{-(l+1/2)\operatorname{Re}(s(x)-s(x'))}$, with the reflected
factor in the other product; arc length contributes bounded
$|\log Q|$.

Conjugate the intermediate trace by
$e^{(s-s_0)\mathcal N}=Q^{-x\mathcal N}$. The whole equation
is now on the fixed Banach space
$C([0,1],\mathcal A_\sigma^{p_*})$. Forward degree factors cancel
exactly, and reverse factors have modulus
$e^{-2l\operatorname{Re}(s(x')-s(x))}\le1$. The transformed
outer load includes its $Q^{\mathcal N}$ factor. The multipliers
and the actual variational DtN are bounded at widths
$\sigma+\operatorname{Re}(s-s_0)$ and
$\sigma+\operatorname{Re}\log(1/Q)$ respectively, by the
finite-derivative estimates above. Their finite harmonic matrix
entries are holomorphic. Uniform bounds on a smaller complex
parameter neighborhood, scalar Cauchy formulas on dense finite
harmonic vectors, and the operator-norm Cauchy remainder prove
norm holomorphy. The argument is uniform in $x$. Hence the
transformed Neumann inverse is holomorphic as well. This proves
a parameter continuation of actual real solutions, not the
existence of physical complex obstacles.

More explicitly, on a geometry annulus $\mathbb A_h$ the map
\[
 (\Phi,Q,q)\longmapsto e^{-\ii\chi}(q_b-E_{\Phi,Q}q_a)
\]
is bounded and holomorphic into $\mathcal A_{h-\delta}^{p_*}$
when $|\log Q-\log Q_{\mathrm{center}}|<c\delta$.
Choose the fixed input width
$\sigma_0=h-\delta-\min\operatorname{Re}\log(1/Q)$ over this
disk. Its output width is at least $h-\delta$, while the largest
geometry width required is at most
$h-\delta+2c\delta<h-\delta/2$ for $c<1/4$; $\sigma_0$ stays
positive. The input is evaluated only on its fixed central
complex compact.

Take $h=H-3\delta$ and
$\Phi_\eta=\Phi+\eta\Xi$, $Q_\eta=Q+\eta dQ$,
$q_\eta=q+\eta\sum d_jQ_j$. If
$B_*:=\|\Xi\|_{12,h}+|dQ|+|d|\le C\delta^{-15}e$, then on
$|\eta|<c\delta/B_*$ the geometry remains in the uniform
neighborhood, its log modulus stays within $c'\delta$, and the
residual is uniformly bounded in $\mathcal A_{H-4\delta}^{p_*}$.
The case $B_*=0$ is immediate. Otherwise the step hypothesis
makes this disk have radius at least two. Cauchy's coefficient
formula gives a second-and-higher remainder at $\eta=1$ bounded
by $C\delta^{-32}e^2$. Add the complete tangential term of
Lemma~\ref{an:conformal-correction}. The residual is then
$\zeta c_*+R_2$ with norm at most $C\delta^{-40}e^2$ for $R_2$.
Apply the actual shell flux of
Proposition~\ref{an:projected-correction}; its nonzero scalar
coefficient bounds $c_*$ by this remainder. The constant angular
mode has norm bounded by $C|c_*|$. This proves
\eqref{an:analytic-step}, retaining both axes, actual normals,
all controls and the true outgoing solution.
\end{proof}

\subsection{The local input space and convergence}
\begin{lemma}\label{an:local-input-bounds}
The space $X_L$ controls every derivative needed above on each
fixed complex ball $|x|\le M$ with $3M<L$, and on smaller compact
sets with a positive margin. Conversely a regular axisymmetric
Helmholtz function bounded on a sufficiently large complex ball
has bounded $X_{2L}$ norm. The projections
$\Pi_N\sum a_l\psi_l=\sum_{l=0}^Na_l\psi_l$ have norm at most
one and satisfy
\begin{equation}\label{an:compact-tail}
 \|(I-\Pi_N)g\|_L\le2^{-N-1}\|g\|_{2L}.
\end{equation}
Thus bounded subsets of $X_{2L}$ are relatively compact in $X_L$.
\end{lemma}
\begin{proof}
Every regular axisymmetric Helmholtz germ has a unique expansion
in the $\psi_l$. Its lowest homogeneous harmonic Taylor term
determines each coefficient, and the Helmholtz recursion fixes
its radial descendants. Alternatively separate each harmonic's
radial ODE and exclude its singular solution at the origin.
The zonal solid harmonic is the polynomial
\[
 H_l(x)=\frac1{2\pi}\int_0^{2\pi}
       [x_3+\ii(x_1\cos\varphi+x_2\sin\varphi)]^l\,\dd\varphi.
\]
Hence $|H_l(x)|\le(\sqrt2|x|)^l\le(3M)^l$ on that ball.
The entire radial series gives a further bound
$\exp(M^2/6)$, independent of $l$. This proves normal
convergence and all fixed smaller-ball derivative estimates by
Cauchy's formula, linearly in $\|g\|_L$.
For the converse evaluate on $x=\ii r\theta$, $\theta\in S^2$:
\[
 \psi_l(\ii r\theta)=\ii^lr^lb_l(r)P_l(\theta_3),\qquad
                         b_l(r)\ge1.
\]
The positive modified radial series gives the last inequality.
Legendre orthogonality yields
$|a_l|r^lb_l(r)\le(2l+1)M_0$ for a sup bound $M_0$ on the
larger complex ball. The identity first holds on a small sphere
and then by analytic continuation. Choose $r>2L$ within that
ball and sum $(2l+1)(2L/r)^l$; this bounds $\|g\|_{2L}$.
There is no division by a real Bessel zero. The projection
estimate follows term by term. Uniform finite-dimensional
approximation by these projections proves compactness.
\end{proof}

\begin{proposition}[The complete selected iteration]
\label{an:iteration}
For every sufficiently small $X_L$ perturbation of $q_0(\lambda)$,
uniformly in $\lambda\in\mathcal L$, the actual iteration of
Propositions~\ref{an:real-inverse}--\ref{an:projected-correction}
and Lemmas~\ref{an:conformal-correction}--\ref{an:complex-Q}
converges and has all conclusions of
Theorem~\ref{an:local-section}.
\end{proposition}
\begin{proof}
First fix $H_0$, $\delta_0<1$, and the modulus interval with
$H_\infty=H_0-8\delta_0>\max_I\log(1/Q)+\sigma_*$.
Then fix $L$ so the required complex embeddings and derivative
neighborhoods are strictly inside its controlled central ball.
These choices precede the small input parameter. The incidence
appears in the preceding proof only as values and finitely many
derivatives on those embeddings, as the actual inner Dirichlet
datum, as a Helmholtz solution in the shell for Green's identity,
and through the added two real controls. Lemma~\ref{an:local-input-bounds}
supplies each of these uses. No inverse on the incidence space,
incoming spectrum, or evaluation of $g$ at infinity occurs.
The estimates for the outgoing operator itself are independent
of the incidence.

All constants are uniform on the compact cylinder. The projection
denominator $\zeta-\bar\zeta=2\ii v$ and
$\mathcal RB=\alpha$ are fixed nonzero constants; the flux
coefficient $-4\pi b^2v\alpha$ is fixed. The finite controls
are uniformly bounded and continuous. The high-row inverse and
its Hilbert completion are uniform: choose a single tail start
using the largest positive angular width and the smallest
positive lower width. The norm-resolvent identity gives continuity
in $u$, and \eqref{an:variable-D} handles varying $Q$. The normal
multiplier estimates therefore have one common neighborhood
without a disappearing margin.

Start with the actual round walls $\Phi^{(0)}=bw$, $Q^{(0)}=\bar q$
and the chosen $g$. Since $q_0$ has zero mismatch,
$F_0=(g-q_0)|_b-E(g-q_0)|_a$ has
$e_0:=\|F_0\|_{H_0,p_*}\le C\|g-q_0\|_L$.
At step $n$ solve the actual inner exterior problem, compute the
full real correction, form the complete Laurent map increment,
and add $d_{n,1}Q_1+d_{n,2}Q_2$ to the local incidence. The
parameter $\lambda$ and the fields $Q_j(\lambda)$ are held fixed
during each such iteration. Every iterate solves Helmholtz on
the entire central shell. Set
\[
 \delta_n=\delta_0 2^{-n-1},\qquad H_{n+1}=H_n-8\delta_n.
\]
The updates satisfy
\[
 e_{n+1}\le C\delta_0^{-40}2^{40(n+1)}e_n^2,\quad
 \|\Phi_{n+1}-\Phi_n\|_{12,H_{n+1}}\le C\delta_n^{-15}e_n,\quad
 |Q_{n+1}-Q_n|+|d_n|\le Ce_n.
\]
Let $A_*=C\delta_0^{-40}2^{80}$, enlarged for the fixed
constants, and $w_n=A_*2^{40n}e_n$. Direct substitution gives
$w_{n+1}\le w_n^2$. Choosing $A_*e_0<1/2$ yields the actual
infinite estimate
\begin{equation}\label{an:iteration-rate}
 e_n\le A_*^{-1}2^{-40n}(A_*e_0)^{2^n}.
\end{equation}
It also closes the induction: $\sum\delta_n^{-15}e_n\le C'e_0$
and $\sum e_n\le C'e_0$, while $e_n\le c\delta_n^{16}$ after
one initial smallness choice. Make these sums fit inside the
remaining uniform geometry neighborhood and keep $Q_n\in I$.
Each increment is holomorphic on a strictly larger annulus than
the next closed domain. All steps are therefore defined for
every $n$; no finite angular cutoff is substituted.

The maps converge in the twelve-derivative norm on
$\overline{\mathbb A_{H_\infty}}$, the moduli converge in $I$,
and the real control sums converge. A fixed smaller annulus
gives convergence of all real spatial derivatives by Cauchy's
formula. Small real $C^2$ geometry preserves analytic embeddings,
positive radius, nesting and positive separation, so the limits
bound two ball-like materials with connected exteriors.
The actual exterior inverses give convergence of outgoing fields
in $H^1$ on a fixed truncated exterior and in every $C^m$ norm
on separated compact subsets; their boundary pullbacks converge
by the same inverse. The inner trace is identically zero at every
stage, and \eqref{an:iteration-rate} sets the whole limiting
outer trace to zero. The limit is the actual outgoing Dirichlet
solution, not merely a locally defined Helmholtz series.

Each finite step depends continuously on $(g,\lambda)$ through
explicit coefficient formulas and bounded norm-continuous
inverses. The uniform convergence estimates imply continuity of
the selected limit in every stated smaller norm. On a fixed
enclosing sphere the exterior inverse and interior regularity
give uniform continuous value and normal derivative traces.
This proves all section claims. A nonzero degree-zero outgoing
coefficient stays close to $e^{\ii\chi}\ii j_0(a)$, uniformly,
if the neighborhood is also chosen to retain nonzero scattering.
\end{proof}

\begin{proposition}\label{an:loop-proof}
For the same section started at the round walls with
$g=(1-t)q_0+tp$, the expansion
\eqref{an:control-expansion} holds with its stated sign and
uniformity. For every sufficiently small nonzero $t$ at least
one interior parameter has both control coefficients zero.
\end{proposition}
\begin{proof}
The complete initial phase-normalized residual is
$F^{(0)}=t e^{-\ii\chi}f$, with $f$ given by
\eqref{an:plane-mismatch}; it is $O(t)$, not $O(t^2)$ for an
arbitrary base parameter. The actual initial normals and the
projected inverse differ from their seed values by $O(t)$ in
the exact multiplier and operator norms. The first forcing is
$t\operatorname{Im}(B^\#e^{-\ii\chi}f)/\gamma+O(t^2)$.
In high rows the seed inverse gives $h$; in rows one and two
$Ah-d_jP_j=r$ gives $d_j=(Ah-r)_j$. Thus
\[
 d^{(0)}=tC(u)(\cos\chi,\sin\chi)^T+O(t^2)
\]
uniformly. The first updated complete residual is $O(t^2)$ by
\eqref{an:analytic-step} at a fixed first margin. Applying
\eqref{an:iteration-rate} from that stage shows that all later
control increments sum to $O(t^2)$. This proves the expansion
for the actual limiting coefficients of this same section.

On either boundary $u=.08,.09$ the leading loop is separated
from zero. Its winding is the sign of the determinant, respectively
$+1,-1$. For small $t$ the straight homotopy to $c/t$ avoids
zero there. If $c$ had no zero on the cylinder, $c/|c|$ would
give a homotopy between the two loops in the unit circle, which
is impossible. To see homotopy invariance directly for continuous
loops, lift phases on a finite partition into open semicircles.
The total increment is an integer multiple of $2\pi$; the same
finite construction on small rectangles in a homotopy makes
that integer locally constant and hence constant. No continuous
selection of the interior zeros is asserted. The resulting
zero-control incidence is $(1-t)q_0+tp$, still an auxiliary
incidence at small $t$; the physical plane endpoint is supplied
only by the separate joint return.
\end{proof}

\subsection{Prescribed first fields and cancellation of normal zeros}
The following details preserve the more specialized trial
construction without using it as an assumption in the general
local-input section.

\begin{lemma}\label{an:finite-correction}
For the compatible trial of Lemma~\ref{an:trial}, two real
analytic finite control coefficients can cancel both exact base
compatibility coordinates of its actual nonlinear residual at
every sufficiently small nonzero parameter. The control is
$t^2(1-t)\sum d_j(t)Q_j$, so its full first field is unchanged.
\end{lemma}
\begin{proof}
Fix one ellipse of width $H>\log(b/a)$ with strict margins.
The actual trial residual $F_t^0$ is $O(t^2)$ there, and the
responses $F_t^j$ to $Q_j$ are holomorphic in $t$ in that space
by Lemmas~\ref{an:cfie}--\ref{an:trial}. Set
$G_t^j=\operatorname{Im}(B^\#e^{-\ii\chi}F_t^j)/\gamma$ on
the real interval, extended by coefficient reflection. Real
analytic dependence complexifies by reflecting the Taylor
coefficients, equivalently by
$\overline{F_{\bar t}(\bar\mu)}$; it does not treat conjugation
of a moving complex argument as holomorphic.

For scalar analytic $G$, solve the high rows and put
$\mathcal C(G)=(Ah-G)_{1,2}$. This is continuous: polynomial
approximation on smaller ellipses bounds Legendre coefficients
by $Ce^{-H'n}$, and normalization divides them by quantities
bounded below by $c\bar q^{n+1}$. Since $H'>\log(b/a)$,
the high forcing is bounded and Proposition~\ref{an:linfty-inverse}
applies. For each $0<\omega<H'-\log(b/a)$, conjugating a late
tail by $e^{\omega n}$ keeps the forward terms small and the
superfactorial backward terms small; its weighted Neumann
solution agrees with the bounded one with the same finite head.
Thus the candidate is $O(t^2e^{-\omega n})$ when $G=O(t^2)$.

Lemma~\ref{an:controls} gives
$\mathcal C(G_0^j)=-e_j$. The real analytic matrix
$M(t)=(1-t)[\mathcal C(G_t^1),\mathcal C(G_t^2)]$ has
$M(0)=-I$. The vector $b(t)=\mathcal C(G_t^0)/t^2$ has a
removable singularity at zero. Set $d(t)=-M(t)^{-1}b(t)$.
Linearity of the actual forward problem now gives exact zero
compatibility for the corrected incidence at each small real
$t$. Its full base equation is
$Ah_t=G_t-(G_t)_0P_0$; the remaining constant and the actual
outer trace have not been declared zero by this finite step.
A smooth cutoff supported inside the local $t$ interval extends
the incidence formula to $[0,1]$ with endpoint $p$, but asserts
no walls or analytic parameter continuation there.
\end{proof}

\begin{lemma}\label{an:normal-zero-cancellation}
On any one fixed finite ellipse for the sufficiently small trial,
let $c=e^{-\ii\chi}\partial_\nu U_t$ at the outer wall. Then
$D=\zeta c^\#-\bar\zeta c$ stays bounded away from zero.
For any holomorphic $f$ satisfying the complete compatibility
$c^\#f=cf^\#$, the unique real holomorphic solution of
$f+ch=0$ is
\[
 h=-\frac{\zeta f^\#-\bar\zeta f}{D}.
\]
Its norm is at most $4|\zeta|\|f\|/|\alpha(\zeta-\bar\zeta)|$.
The analogous assertion holds at the inner wall with $\alpha$
replaced by $\gamma$.
\end{lemma}
\begin{proof}
The differentiated actual-source series is normally convergent
on a slightly larger ellipse. For a radial graph the normalized
normal has analytic factor
$\sqrt{1+(1-\mu^2)(\rho'/\rho)^2}$ on the branch near one;
this gives actual analytic normal derivatives without division
by $\sin\theta$. Thus $c\to B$ and $c^\#\to B^\#$ uniformly.
At the seed $\zeta B^\#-\bar\zeta B=
\alpha(\zeta-\bar\zeta)\ne0$, so $|D|$ has half this lower
bound for small real $t$. Multiplying the numerator by $c$
and using the complete compatibility gives $Df$. On the real
interval numerator and denominator are purely imaginary, so
$h$ is real. The norm and uniqueness follow. Every separate
complex normal zero is canceled; one real projection alone
would not suffice for this identity.
\end{proof}

\begin{remark}\label{an:fixed-first-field}
Starting Proposition~\ref{an:iteration} instead from the
compatible trial with the exact finite correction gives
$e_0=O(t^2)$ and initial geometry $O(t)$.
The same induction keeps the initial geometry inside half the
uniform neighborhood and the summable corrections inside the
remaining half. The geometry and incidence corrections are
$O(t^2)$, so both entire first velocities, the incidence
derivative $p-q_0$, and the complete Eulerian first field $W$
are preserved. No fixed-base first derivative is asserted for
an independently selected moving zero $(u_t,\chi_t)$ of the
coefficient map: changes of those parameters can contribute
$u'(0)\partial_uU_0+\chi'(0)\ii U_0$.
\end{remark}

\begin{remark}[A second form of the flux redundancy]
\label{an:source-flux}
Let $\gamma_0=e^{\ii\chi}B$ pulled back to the outer wall.
If a real nearby shell field has whole inner zero value,
$\operatorname{Re}(\bar\gamma_0U)=0$, and all nonconstant
coefficients of $U/(\ii\gamma_0)$ vanish, then
$U=\ii\gamma_0c$ for one real constant. The exact shell flux is
\[
 0=-c\int\operatorname{Re}(\bar\gamma_0\partial_\nu U)
                                                J_b\,\dd\Omega.
\]
At the seed the integral is $b^2\int|\gamma_0|^2\dd\Omega>0$,
and it remains positive nearby. Hence $c=0$. The actual Jacobian
and normal derivative are essential; only the inner value, not
the inner normal source, vanishes. This form and
Proposition~\ref{an:projected-correction} express the same
physical redundancy in different projected coordinates.
\end{remark}

\paragraph{Analytic provenance.}
The radial recurrences and Wronskians agree with the spherical
Bessel formulas in \cite{DLMF}; the required complete estimates
were proved above. The weak-kernel cutoff and holomorphic
operator-inversion method has a general treatment in
\cite{DolzHenriquez}, for affine summable families of bi-Lipschitz
maps and their specified parameter polyellipses. That framework
does not by itself assert angular continuation of the present
nonlinear family; Lemmas~\ref{an:cfie}--\ref{an:source} supply
the needed statements directly. Ordinary Sobolev shape calculus
as in \cite{EscapilJerez} does not supply the exact angular
weight; it is derived in Lemmas~\ref{an:rotation} and
\ref{an:leibniz}. The analytic Newton architecture is consistent
with \cite{Berti}, but the uniform physical inverse, Taylor
bound, positive limiting width and scalar convergence induction
are all proved here rather than imported from an abstract
inverse-function theorem.

```

# inputs/c105/C095_v003/manuscript/appendices/certificate.tex

```text
\section{Directed finite certificate and reproducibility}\label{app:certificate}
This appendix specifies the finite computational input to the infinite inverse. The analytic tail and the Hilbert-space completion are proved in the preceding analytic appendices. The computation neither solves a nonlinear scattering problem nor certifies an approximate final counterpair.

\begin{proposition}[Finite directed data]\label{cert:finite-data}
For the exact seed and matrix defined in the central construction, the following outward enclosures hold:
\[
 .7<a<.71,\quad 6.9<b<7,\quad .100<\bar q<.101,
\]
\[
 -.21<\alpha<-.20,\qquad 8<\beta<9,
 \qquad \gamma=-a^{-2}.
\]
The normalized radial recurrence seeds at degree $32$ satisfy $0.97<R_{32}<1$ and $1<-y_{32}(x)x^{33}/63!!<2$ for $x=a,b$. The analytic complete tail bound is less than $0.035965$. A finite rational preconditioner, extended by the identity on the tail, has
\[
 \norm{I-P\mathcal B(u)}_{\ell^\infty\to\ell^\infty}<0.288140,
 \qquad \norm P<5.623
 \quad (0.08\leq u\leq0.09),
\]
where $\mathcal B$ is the normalized shifted full matrix. At $u=0$ the corresponding bounds are $0.035965$ and $1.591$. The two complete load solutions approximated through degree $200$ have supremum errors below $3\cdot10^{-63}$ at each of $u=0,0.08,0.09$. Their complete compatibility determinants obey
\begin{center}
\begin{tabular}{cc}\toprule
$u$&Enclosure of $\det C(u)$\\\midrule
$0$&$(111320,111322)$\\
$0.08$&$(53365,53367)$\\
$0.09$&$(-41184,-41181)$\\\bottomrule
\end{tabular}
\end{center}
Finally $\phi_\ell(b)=j_\ell(b)y_\ell(a)-y_\ell(b)j_\ell(a)$ is nonzero for $\ell=1,2,4,5,6$, and $b^2<49$. These are finite inputs to the all-degree resonance proof, not a finite-mode replacement for it.
\end{proposition}

\begin{proof}[Certificate specification and its verification]
All arithmetic producing enclosures uses decimal intervals with $100$ significant digits, rounding each lower endpoint downward and each upper endpoint upward. Finite decimal preconditioner entries and solution entries are exact rational candidates, whatever rounding was used to produce them. Only their subsequent directed residual inequalities constitute evidence.

The constant $\pi$ is enclosed using
\[
 \pi=16\arctan(1/5)-4\arctan(1/239),
\]
with $200$ exact rational alternating terms in each arctangent and the signed next-term remainder. Positive square roots are enclosed by the adjacent outward decimal values. Set
\[
 T=\frac{-15+\sqrt{160\pi^2-375}}4,\qquad
 a=-\pi+\sqrt{\pi^2+T},\qquad b=a+2\pi.
\]
Sine and cosine are evaluated with their Taylor sums through the stated degree and a bound $8^{402}/402!$ for the omitted remainder on the relevant interval. The regular spherical Bessel series is summed through $200$ terms. Its omitted terms have a geometric ratio bound
\[
 r_\ell=\frac{64}{402(2\ell+403)}<1,
\]
so the final retained term times $r_\ell/(1-r_\ell)$ bounds their absolute sum. Irregular spherical functions are obtained from their exact sine/cosine initial values and the three-term recurrence. This encloses every radial entry needed in the finite block and load check.

Multiplication by $P_3$ is assembled with exact rational coefficients. The matrix and both real phase loads use the full trace composition and the exact resonant values at degrees $0$ and $3$. The first $32$ normalized shifted rows form the finite core. When bounding $I-P\mathcal B$, the columns through $40$ are retained, including the finite-to-tail block; the analytic tail bound supplies every remaining row. Thus the displayed contraction is a bound on the full operator. The Neumann argument then gives the two-sided infinite inverse with norm at most $\norm P/(1-q)$, where $q$ is the displayed contraction bound.

For each endpoint, the two rational candidate vectors have support through degree $200$. The complete interval residual is evaluated through shifted row $203$; the complete monotone forcing tail supplies all remaining rows. Multiplying its supremum bound by $\norm P/(1-q)$ gives the stated full solution errors. The low compatibility rows are applied to the rational candidates and enlarged by their exact row-norm bounds times these errors. Directed multiplication and subtraction then enclose the determinant. The analytic proof, rather than the finite computation, establishes why the uncomputed tails and row denominators have the asserted bounds.

The radial check evaluates the five displayed $\phi_\ell(b)$ with the same directed radial definitions. Their signs are respectively $+,+,-,-,-$. For $\ell\geq7$, the separate energy proof uses $\ell(\ell+1)>b^2$ and rules out a Dirichlet radial resonance. The exact algebra supplies the resonances $0$ and $3$. Thus there is no untested degree in the resonance assertion.

The accompanying source implements precisely these operations. Its recorded successful replay reproduced every JSON field of the supplied seed certificate and radial certificate. The conservative decimal bounds in the proposition are strict widenings of those exact recorded intervals. They are not fitted constants or binary floating-point diagnostics.
\end{proof}

\subsection{Files and exact reproduction boundary}
The portable packet contains \texttt{reproducibility/original\_certificates/} with the exact literal embedded seed source, its preserved historical export, and the supplied isolated radial source. The historical export omits exactly one final blank-line LF from the literal code-fence payload; a separate extraction binding records both hashes. The executed copies are in \texttt{reproducibility/reproduction\_001/}. A transparent diff records the seed wrapper's portability change: an operating-system guard on the Windows extended-path prefix. No arithmetic, matrix coefficient, interval endpoint, iteration count or precision was changed. The radial source was copied byte for byte.

Run \texttt{python reproducibility/run\_reproduction.py} from the packet root with a compatible Python~3 standard-library interpreter. The runner writes only into its reproduction directory and records timestamps, interpreter version, script and output hashes, exit codes, stdout and stderr. Preserve the delivered receipt before making a new run. The delivered runs used Python~3.12.14; both exited zero with empty stderr. The machine-specific interpreter location is confined to the private build record and is not required by the portable packet.

The complete coefficient interval outputs are JSON files, not rounded manuscript tables. The literal seed-fence payload hash is
\begin{quote}\ttfamily\small
27bc9d7ea4da6f6a0e3cc6189e95f6127541c1af5731647703ca1e95d272434f.
\end{quote}
The preserved historical export, from which the executed portable copy is derived, has hash
\begin{quote}\ttfamily\small
cc32f77b473431b75868e8c4114987ca4dacb73036a9e234fd16981b3cf58d93.
\end{quote}
The unchanged radial source hash is
\begin{quote}\ttfamily\small
894579bf59e3528fd32f40cdc89b3d32526379c1a4b5c96c4305fca558d7254c.
\end{quote}
The manifest binds the portable copies, exact outputs and receipt. A separate earlier matrix implementation exists in the provenance record, with a disclosed prior exposure to author code; it is not represented here as code-unexposed or as a new replay. Other diagnostics were not rerun for this manuscript edition. None of the certificate records replaces the analytic local section, finite torus response or joint degree proof.

```

# inputs/c105/C095_v003/manuscript/appendices/editorial_scope.tex

```text
\section{The differentiated operator estimate and its scope}\label{app:editorial-scope}
The higher-regularity estimate in the analytic appendix must be read with its differentiated input. To make the distinction explicit, set
\[
 A(z)=\Lambda_{X_z}-\Lambda_b,\qquad f_z=f\circ R_z,
 \qquad g=(\Lambda_X-\Lambda_b)f.
\]
The covariance identity gives $g_z=A(z)f_z$. The small operator-derivative bounds have the signature
\[
 \norm{\partial_z^q A(z)}_{H^{1/2}\to H^{-1/2}}
 \leq C_r\varepsilon,\qquad 0\leq q\leq r.
\]
They imply, by the full Leibniz rule,
\[
 \norm{\partial_z^r g_z}_{H^{-1/2}}
 \leq C_r\varepsilon\sum_{j=0}^r
       \norm{\partial_z^j f_z}_{H^{1/2}}.
\]
The exact rotation moments then yield, at the same angular width,
\[
 \Lambda_X-\Lambda_b:A_\tau^{r+1/4}\longrightarrow
 A_\tau^{r-3/4},\qquad \norm{\Lambda_X-\Lambda_b}\leq C_r\varepsilon.
\]
The proof uses only $r=0$ and $r=4$ in the twelve-derivative geometry neighborhood. It does not infer bounds for arbitrary $r$ from that fixed finite regularity.

There is no bound of the entire $r$-times differentiated product by the undifferentiated $H^{1/2}$ input norm for $r>0$. Indeed, common scaling $\Phi(w)=b(1+\varepsilon)w$ changes the degree-$\ell$ conormal multiplier by
\[
 -b\varepsilon(\ell+1)+O\bigl(\varepsilon/(\ell+1)\bigr),
\]
while $r$ rotation derivatives introduce the order $\ell^r$ factor. This disproves that stronger signature. The higher-input-space estimate above retains the factor and is the one used to bound the actual normal multipliers, the projected inverse, the analytic iteration, and the local-input section. Its complete coefficient, Leibniz and rotation-moment proof is in the analytic appendix. No new inverse, extra angular margin or physical hypothesis is introduced by this explicit distinction.

The manuscript separates the resulting proof obligations from the certificate computation. A successful finite replay does not establish the analytic section or the global return. The proof is not a machine-checked formalization. The accompanying provenance document records the source edition, the explicit correction and the exact scope of the editorial reviews without treating earlier verdicts as mathematical premises.

```

# inputs/c105/C095_v003/revision/ERRATUM_1364.md

```text
# Explicit correction to the rotated-product estimate

This is an E1 correction to frozen proof SHA-256 `77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f`, 241988 bytes, 2034 lines, at commit `b4967d7ef36138eab49376563c45348ac0b0be41`. The frozen bytes have not been edited. The minimal version changes original line 1364 and adds a displayed domain conversion before original line 1370. It retains every other original line and their order. Original bytes use LF; line numbers were computed from these bytes, not copied from a report.

## Original location and inaccurate sentence

The enclosing headings are “Complete uniform-scale nonlinear argument J” (1347), “Closing the local auxiliary two-wall continuation by an analytic iteration” (1349), and “1. A uniform geometry neighborhood at the terminal angular weight” (1353). The next subsection, “2. Putting the real normal correction in the common conformal chart”, begins at 1378. J1 is at 1362–1363 and J2 at 1369.

Original line 1364, verbatim:

> The difference from the spherical expression has H^(1/2)->H^(-1/2) norm O(epsilon) when ||Phi-bw||_(r+3,H)<=epsilon. Coefficientwise the left side is the r-th rotation derivative of the actual output, by covariance and holomorphic continuation as in N.

Attached to the whole differentiated product, the first sentence is false for r>0. It is not recast here as a proved smoothing estimate.

## Exact admissible scaling countertest

Take the common meridian map `Phi(w)=b(1+epsilon)w`, keeping Q fixed. For any fixed allowed annulus its twelve-derivative distance from bw tends to zero with epsilon. Both walls are real concentric spheres of radii `B=b(1+epsilon)` and `BQ`; all positivity, separation, axis and embedding requirements remain valid for sufficiently small nonzero epsilon. Thus the test is a legal common scaling, not an arbitrary high-frequency perturbation outside the geometry norm.

The reference-measure exterior conormal eigenvalue is

`lambda_l(B)=B^2 k H_l'(kB)/H_l(kB)`.

The frozen differentiated radial series gives, uniformly for B in a fixed positive compact interval,

`lambda_l(B)-lambda_l(b)=-b epsilon(l+1)+O(epsilon/(l+1))`.

For a normalized zonal harmonic at z=0, the r-th rotation derivative of the product is this scalar times `L_y^r Y_l0`. The generator spectral measure has

`||L_y Y_l0||_2^2=l(l+1)/2`,

and Jensen's inequality gives `||L_y^r Y_l0||_2^2 >= [l(l+1)/2]^r`; the upper bound is `l^(2r)`. Dividing the output H^(-1/2) norm by the input H^(1/2) norm therefore leaves a quantity of order `|epsilon| l^r`. It is unbounded for every r>0. For r=0 this test is consistent with the actual order-one Sobolev estimate. This is an exact asymptotic countertest derived from the complete radial series, not a numerical residual. No new experiment is claimed.

## Correct statement and complete domain accounting

Write `A(z)=Lambda_(X_z)-Lambda_b`, `f_z=f composed with R_z`, and `g=(Lambda_X-Lambda_b)f`. For zonal polynomials, physical covariance followed by coefficientwise holomorphic continuation gives `g_z=A(z)f_z`. With the original finite geometry control, each **operator derivative** satisfies

`||partial_z^q A(z)||_[H^(1/2)->H^(-1/2)] <= C_r epsilon`, `0<=q<=r`.

The whole product instead satisfies

`||partial_z^r g_z||_H^(-1/2) <= C_r epsilon sum_(j=0)^r ||partial_z^j f_z||_H^(1/2)`.

This is the full Leibniz sum, including every differentiated input. The zeroth-order estimate is retained. For `tau` in the stipulated compact positive interval, the exact rotation moments obey

`M_(l,j)(tau) <= C_j exp(2tau l)(l+1)^(2j-1/2)`,

`M_(l,0)(tau)+M_(l,r)(tau) >= c_r exp(2tau l)(l+1)^(2r-1/2)`.

The input Sobolev factor `(l+1)` therefore produces the squared weight `exp(2tau l)(l+1)^(2r+1/2)`, while the output factor `(l+1)^(-1)` produces `exp(2tau l)(l+1)^(2r-3/2)`. Consequently the valid same-width estimate is

`||(Lambda_X-Lambda_b)f||_A_tau^(r-3/4) <= C_r epsilon ||f||_A_tau^(r+1/4)`.

Polynomial density and the already stated smaller-width/Fatou passage identify the operator and endpoint norm. The manuscript gives this as Lemma `an:leibniz`; it includes the Laplace-integral lower bound rather than citing the audit's favorable classification.

## Existing proof and downstream call map

All ranges below are actual frozen line ranges.

| Frozen location | Existing argument or use | Correct input/output obligation |
|---|---|---|
| 1039–1068 | Pulled-back variational inverse and reference conormal | H^(1/2) → H^(-1/2); small coefficient difference |
| 1070–1090 | Covariance, exact rotation norm, initial quarter-order estimate | A_tau^(1/4) → A_tau^(-3/4) |
| 1355–1361 | Twelve-derivative neighborhood and direct inverse differentiation | Uniform coefficient derivatives, with fixed pole disks |
| 1362–1369 | Full Leibniz formula and rotation moments | A_tau^(r+1/4) → A_tau^(r-3/4), retaining differentiated input |
| 1370 | Analytic multiplier analogue | Same input regularity on both sides; no width reduction |
| 1372 | Actual uses r=0 and r=4 in Green propagation | p=1/4 and p+4=17/4; one radial derivative gives p+3=13/4 |
| 1374–1376 | Normal multipliers, filled ellipse, uniform inverse and endpoint limit | Rotated H^(7/2) → C^2, fixed positive sigma; uniform constants |
| 1380–1394 | Whole-circle real normal realization and transport | Uses the already bounded normal multipliers; Xi twelve derivatives on H−3delta |
| 1398–1418 | Complex-Q continuation and Taylor remainder | Same uniform operator bounds in a fixed conjugated space; explicit smaller output width |
| 1422–1436 | Actual iteration and limit | Uniform p/p+4 bounds, summable increments, positive limiting annulus |
| 1493–1501 | Uniform cylinder, pole disks, modulus normalization | Same r=0,4 neighborhood; no all-r claim |
| 1509–1538 | Cylinder iteration and coefficient expansion | Reuses uniform projected inverse and quadratic update |
| 1619–1638 | General local-input section | X_L directly bounds all needed input derivatives on a fixed complex compact |

The preceding source theorem's finite-dimensional recovery of incidence from exterior Cauchy data (703–709) is not extended to arbitrary local input. The section instead bounds its input traces directly by X_L and bounds outgoing output by the exterior inverse. The distinction is retained explicitly.

## Editorial assessment and provenance limits

The editor reread the full frozen proof and the C094 B/E reports, P1–P8, and B's crosscheck. The needed higher input space is already J2; all downstream calls use r=0 or r=4 and the input regularity explicitly supplied there. On that inspected dependency chain this correction adds no physical hypothesis, inverse, analytic width, or carrying estimate absent from the frozen derivation. It therefore remains E1, an explicit correction of an overstrong sentence and expansion of its adjacent proof, rather than M1. This is an author-side editorial assessment for the new revision; the independent revision review must check it. No new fresh verdict or external expert acceptance is claimed.

C094 sources: `J1364_EXPOSITION_SCOPE.md`; `reviews/E_TERMINAL/POST_FIRST_COMPARISON.md`, P1–P8; `reviews/B_SECTION/FIRST_REPORT.md`, Sections 6–8; and `reviews/B_SECTION/POST_FIRST_CROSSCHECK.md`. These are provenance for the correction, not mathematical premises in the formal proof. The scaling countertest remains preserved. If a later review locates a use of the false undifferentiated-input estimate, that finding must be frozen as `NEW_BEARING_ISSUE`; this note does not authorize silently strengthening the proof.

```

# inputs/c105/C095_v003/reproducibility/original_certificates/seed_interval_fence_exact.py

```python
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,time
getcontext().prec=100
DN=Context(prec=100,rounding=ROUND_FLOOR);UP=Context(prec=100,rounding=ROUND_CEILING)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.lo,self.hi=a.lo,a.hi;return
        if isinstance(a,F):self.lo=DN.divide(D(a.numerator),D(a.denominator));self.hi=UP.divide(D(a.numerator),D(a.denominator));return
        self.lo=D(a);self.hi=D(a if b is None else b)
    def __add__(x,y):
        y=I(y);return I(DN.add(x.lo,y.lo),UP.add(x.hi,y.hi))
    __radd__=__add__
    def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))
    def __sub__(x,y):return x+-I(y)
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=I(y);v=[(a,b) for a in [x.lo,x.hi] for b in [y.lo,y.hi]]
        return I(min(DN.multiply(a,b) for a,b in v),max(UP.multiply(a,b) for a,b in v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I(y);assert not y.lo<=0<=y.hi
        return x*I(DN.divide(D(1),y.hi),UP.divide(D(1),y.lo))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        if n<0:return I(1)/(x**(-n))
        r=I(1)
        while n:
            if n&1:r=r*x
            n//=2
            if n:x=x*x
        return r
    def sqrt(x):
        assert x.lo>=0
        return I(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())
    def mid(x):return (x.lo+x.hi)/2
    def out(x):return [str(x.lo),str(x.hi)]
def atan_bounds(q,N=200):
    z=F(1,q);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));t=z**(2*N+1)/F(2*N+1)
    return s,s+t
l5,h5=atan_bounds(5);l239,h239=atan_bounds(239)
# Use exact rational endpoints, each converted outwards.
PI=I(I(16*l5-4*h239).lo,I(16*h5-4*l239).hi)
T=(-15+(160*PI*PI-375).sqrt())/4
a=-PI+(PI*PI+T).sqrt();b=a+2*PI;q=a/b
assert I('.100').lo<q.lo and q.hi<I('.101').hi
assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
def trig(x):
    sn=st=x;co=ct=I(1)
    for j in range(1,201):
        st=st*(-x*x)/((2*j)*(2*j+1));ct=ct*(-x*x)/((2*j-1)*(2*j))
        sn=sn+st;co=co+ct
    e=I(F(8**402,factorial(402)))
    return sn+I(-e.hi,e.hi),co+I(-e.hi,e.hi)
def jy(x,N):
    sx,cx=trig(x);ys=[-cx/x,-cx/(x*x)-sx/x]
    for l in range(1,N):ys.append((2*l+1)*ys[-1]/x-ys[-2])
    js=[];pref=I(1)
    for l in range(N+1):
        if l:pref=pref*x/(2*l+1)
        term=sm=I(1)
        for n in range(1,201):
            term=term*(-x*x)/(2*n*(2*l+2*n+1));sm=sm+term
        rat=I(64)/(402*(2*l+403));rem=I(term.mag())*rat/(1-rat)
        js.append(pref*(sm+I(-rem.hi,rem.hi)))
    return js,ys
L=32;N=200;lim=N+18
ja,ya=jy(a,lim);jb,yb=jy(b,lim)
er=[];ei=[]
for l in range(lim+1):
    den=ja[l]*ja[l]+ya[l]*ya[l]
    er.append((jb[l]*ja[l]+yb[l]*ya[l])/den);ei.append((yb[l]*ja[l]-jb[l]*ya[l])/den)
er[0]=q;er[3]=q**4*(15-6*b*b)/(15-6*a*a);ei[0]=ei[3]=I(0)
alpha=-1/(a*b);beta=-1/(b*b*er[3]);gamma=-1/(a*a);v=I('.1')
assert D('-.21')<alpha.lo<alpha.hi<D('-.20') and D(8)<beta.lo<beta.hi<D(9) and D('-2.1')<gamma.lo<gamma.hi<D(-2)
def df(n):
    r=1
    for j in range(n,0,-2):r*=j
    return r
radial_checks=[]
for x,j,y in [(a,ja,ya),(b,jb,yb)]:
    rat=x*y[L]/((2*L-1)*y[L-1]);norm=(-y[L])*x**(L+1)/df(2*L-1)
    assert I('.97').lo<rat.lo and rat.hi<1
    assert 1<norm.lo<norm.hi<2
    radial_checks.append({'ratio32':rat.out(),'normalized_y32':norm.out()})
small=I(F(4*7**65,df(65)*df(63)))
assert small.hi<D('1e-20')
rho=I('1e-18');qp=I('.105');ar=I(F(21,800))
Qre=I(F(16,5))*(3*ar*qp**3+qp**2+qp**4+qp**6)
Qtail=(Qre*(1+rho)+I('10.24')*rho+I('.84')*rho*qp**3)/(1-I('1.001')*rho)
assert Qtail.hi<D('.04')
def mc(l):
    r={l+3:F(5*(l+1)*(l+2)*(l+3),2*(2*l+1)*(2*l+3)*(2*l+5))}
    if l>=1:r[l+1]=F(3*l*(l+1)*(l+2),2*(2*l-1)*(2*l+1)*(2*l+5))
    if l>=2:r[l-1]=F(3*(l-1)*l*(l+1),2*(2*l-3)*(2*l+1)*(2*l+3))
    if l>=3:r[l-3]=F(5*l*(l-1)*(l-2),2*(2*l-3)*(2*l-1)*(2*l+1))
    assert sum(r.values())==1 and all(x>=0 for x in r.values())
    return {j:I(x) for j,x in r.items()}
M=[mc(l) for l in range(lim+1)]
def mm(r,c):return M[c].get(r,I(0)) if 0<=c<=lim else I(0)
fr=[];fi=[]
for l in range(lim+1):
    xx=(2*l+1)*(jb[l]-er[l]*ja[l]);yy=-(2*l+1)*ei[l]*ja[l]
    if l in (0,3):xx=yy=I(0)
    fr.append([xx,-yy,-xx,yy][l%4]);fi.append([yy,xx,-yy,-xx][l%4])
def A(r,c,u):
    if r==0:return I(0)
    z=alpha*ei[r] if r==c else I(0)
    z=z+v*(alpha*er[r]-beta*er[c])*mm(r,c)+u*(alpha*ei[r]+beta*ei[c])*mm(r,c)
    z=z+(u*u+v*v)*beta*sum((mm(r,j)*ei[j]*mm(j,c) for j in M[c]),I(0))
    return z
def rhs(r,u,ph=0):
    if r==0:return I(0)
    rr,ii=(fr,fi) if ph==0 else (fi,[-x for x in fr])
    return (alpha*ii[r]+u*beta*sum((mm(r,c)*ii[c] for c in range(max(0,r-3),r+4)),I(0))-v*beta*sum((mm(r,c)*rr[c] for c in range(max(0,r-3),r+4)),I(0)))/gamma
D0=[A(n+3,n,I(0)) for n in range(L)]
assert all(not d.lo<=0<=d.hi for d in D0)
def row(n,u):
    r=n+3;den=D0[n] if n<L else A(r,n,u)
    return {c:A(r,c,u)/den for c in range(max(0,n-3),n+10)},[rhs(r,u,ph)/den for ph in [0,1]]
def invert(mat):
    m=len(mat);a=[r[:]+[D(i==j) for j in range(m)] for i,r in enumerate(mat)]
    for j in range(m):
        z=max(range(j,m),key=lambda i:abs(a[i][j]));assert a[z][j]!=0
        a[z],a[j]=a[j],a[z];pv=a[j][j]
        for c in range(2*m):a[j][c]/=pv
        for i in range(m):
            if i==j:continue
            f=a[i][j]
            if f:
                for c in range(2*m):a[i][c]-=f*a[j][c]
    return [r[m:] for r in a]
def precondition(ul,uh):
    ui=I(ul,uh);um=I((D(ul)+D(uh))/2)
    hm=[row(n,um)[0] for n in range(L)]
    R=invert([[hm[n].get(c,I(0)).mid() for c in range(L)] for n in range(L)])
    hh=[row(n,ui)[0] for n in range(L)]
    mx=D(0);pmax=D(1)
    for i in range(L):
        sm=D(0);ps=D(0)
        for vv in R[i]:ps=UP.add(ps,vv.copy_abs())
        pmax=max(pmax,ps)
        for c in range(L+9):
            val=sum((I(R[i][j])*hh[j].get(c,I(0)) for j in range(L)),I(0))
            if c==i:val=val-1
            sm=UP.add(sm,val.mag())
        mx=max(mx,sm)
    return max(mx,Qtail.hi),pmax
cells=[]
def cover(lo,hi,depth=0):
    qq,pp=precondition(lo,hi)
    if qq<D('.8'):
        cells.append({'u':[str(lo),str(hi)],'q':str(qq),'Pnorm':str(pp)});return
    assert depth<12
    mid=(lo+hi)/2;cover(lo,mid,depth+1);cover(mid,hi,depth+1)
cover(D('.08'),D('.09'))
q0,p0=precondition(D(0),D(0));assert q0<1
def solve_point(u):
    rr=[row(n,I(u)) for n in range(N+1)]
    mat=[[r.get(c,I(0)).mid() for c in range(N+1)]+[g[0].mid(),g[1].mid()] for r,g in rr]
    for j in range(N+1):
        z=max(range(j,N+1),key=lambda i:abs(mat[i][j]));assert mat[z][j]!=0
        mat[j],mat[z]=mat[z],mat[j];pv=mat[j][j]
        for i in range(j+1,N+1):
            f=mat[i][j]/pv
            if f:
                for c in range(j,N+3):mat[i][c]-=f*mat[j][c]
    hs=[]
    for ph in [0,1]:
        h=[D(0)]*(N+1)
        for j in range(N,-1,-1):h[j]=(mat[j][N+1+ph]-sum(mat[j][c]*h[c] for c in range(j+1,N+1)))/mat[j][j]
        hs.append(h)
    qq,pp=precondition(D(u),D(u));assert qq<1
    errors=[];compat=[]
    tail=I(F(20000*70**(N+4),df(2*(N+4)-1)))
    for ph,h in enumerate(hs):
        residual=tail.hi
        for n in range(N+4):
            r,g=row(n,I(u));z=sum((val*I(h[c]) for c,val in r.items() if c<=N),I(0))-g[ph]
            residual=max(residual,z.mag())
        err=(I(pp)*I(residual)/(1-I(qq))).hi
        errors.append(str(err));col=[]
        for r in [1,2]:
            z=sum((A(r,c,I(u))*I(h[c]) for c in range(r+7)),I(0))-rhs(r,I(u),ph)
            rowsum=sum((I(A(r,c,I(u)).mag()) for c in range(r+7)),I(0))
            ee=(rowsum*I(err)).hi;col.append(z+I(-ee,ee))
        compat.append(col)
    det=compat[0][0]*compat[1][1]-compat[1][0]*compat[0][1]
    return {'u':str(u),'inverse_q':str(qq),'inverse_Pnorm':str(pp),'global_solution_errors':errors,'compatibility_matrix':[[compat[0][j].out(),compat[1][j].out()] for j in [0,1]],'determinant':det.out()}
answers=[solve_point(x) for x in ['0','.08','.09']]
assert D(answers[0]['determinant'][0])>0
assert D(answers[1]['determinant'][0])>0 and D(answers[2]['determinant'][1])<0
out={'scope':'Directed Decimal finite certificate WITH separately proved full infinite-tail bounds; not an original counterpair or nonlinear path','precision':100,'L':L,'N':N,'pi':PI.out(),'a':a.out(),'b':b.out(),'q':q.out(),'alpha':alpha.out(),'beta':beta.out(),'gamma':gamma.out(),'radial_tail_seeds':radial_checks,'j_over_y_uniform_seed_bound':small.out(),'analytic_tail_row_bound':Qtail.out(),'all_parameter_cells':cells,'endpoint_certificates':answers,'claims_checked':['original epsilon=.1 mixing has no compatible overall phase','some real mixing u in (.08,.09) has a nonzero real compatibility vector','full row>=3 inverse on bounded coefficient sequences throughout the repair interval'],'does_not_claim':['nonlinear path','pure-plane endpoint','original full uniqueness','exact original counterpair']}
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'):p=Path('\\\\?\\'+str(p))
p.joinpath('CERT.json').write_bytes((json.dumps(out,indent=2)+'\n').encode('utf-8'))
print(json.dumps(out),flush=True)


```

# inputs/c105/C095_v003/reproducibility/original_certificates/radial_original.py

```python
from decimal import Decimal as D, Context, ROUND_FLOOR, ROUND_CEILING, getcontext
from fractions import Fraction as F
from pathlib import Path
from math import factorial
import json,time
getcontext().prec=100
DN=Context(prec=100,rounding=ROUND_FLOOR);UP=Context(prec=100,rounding=ROUND_CEILING)
class I:
    def __init__(self,a,b=None):
        if isinstance(a,I):self.lo,self.hi=a.lo,a.hi;return
        if isinstance(a,F):self.lo=DN.divide(D(a.numerator),D(a.denominator));self.hi=UP.divide(D(a.numerator),D(a.denominator));return
        self.lo=D(a);self.hi=D(a if b is None else b)
    def __add__(x,y):
        y=I(y);return I(DN.add(x.lo,y.lo),UP.add(x.hi,y.hi))
    __radd__=__add__
    def __neg__(x):return I(DN.minus(x.hi),UP.minus(x.lo))
    def __sub__(x,y):return x+-I(y)
    def __rsub__(x,y):return I(y)+-x
    def __mul__(x,y):
        y=I(y);v=[(a,b) for a in [x.lo,x.hi] for b in [y.lo,y.hi]]
        return I(min(DN.multiply(a,b) for a,b in v),max(UP.multiply(a,b) for a,b in v))
    __rmul__=__mul__
    def __truediv__(x,y):
        y=I(y);assert not y.lo<=0<=y.hi
        return x*I(DN.divide(D(1),y.hi),UP.divide(D(1),y.lo))
    def __rtruediv__(x,y):return I(y)/x
    def __pow__(x,n):
        if n<0:return I(1)/(x**(-n))
        r=I(1)
        while n:
            if n&1:r=r*x
            n//=2
            if n:x=x*x
        return r
    def sqrt(x):
        assert x.lo>=0
        return I(x.lo.sqrt().next_minus(),x.hi.sqrt().next_plus())
    def mag(x):return max(x.lo.copy_abs(),x.hi.copy_abs())
    def mid(x):return (x.lo+x.hi)/2
    def out(x):return [str(x.lo),str(x.hi)]
def atan_bounds(q,N=200):
    z=F(1,q);s=sum(((-1)**j*z**(2*j+1)/F(2*j+1) for j in range(N)),F(0));t=z**(2*N+1)/F(2*N+1)
    return s,s+t
l5,h5=atan_bounds(5);l239,h239=atan_bounds(239)
# Use exact rational endpoints, each converted outwards.
PI=I(I(16*l5-4*h239).lo,I(16*h5-4*l239).hi)
T=(-15+(160*PI*PI-375).sqrt())/4
a=-PI+(PI*PI+T).sqrt();b=a+2*PI;q=a/b
assert I('.100').lo<q.lo and q.hi<I('.101').hi
assert D('.7')<a.lo<a.hi<D('.71') and D('6.9')<b.lo<b.hi<D(7)
def trig(x):
    sn=st=x;co=ct=I(1)
    for j in range(1,201):
        st=st*(-x*x)/((2*j)*(2*j+1));ct=ct*(-x*x)/((2*j-1)*(2*j))
        sn=sn+st;co=co+ct
    e=I(F(8**402,factorial(402)))
    return sn+I(-e.hi,e.hi),co+I(-e.hi,e.hi)
def jy(x,N):
    sx,cx=trig(x);ys=[-cx/x,-cx/(x*x)-sx/x]
    for l in range(1,N):ys.append((2*l+1)*ys[-1]/x-ys[-2])
    js=[];pref=I(1)
    for l in range(N+1):
        if l:pref=pref*x/(2*l+1)
        term=sm=I(1)
        for n in range(1,201):
            term=term*(-x*x)/(2*n*(2*l+2*n+1));sm=sm+term
        rat=I(64)/(402*(2*l+403));rem=I(term.mag())*rat/(1-rat)
        js.append(pref*(sm+I(-rem.hi,rem.hi)))
    return js,ys
ja,ya=jy(a,6)
jb,yb=jy(b,6)
vals={}
for ell in [1,2,4,5,6]:
    z=jb[ell]*ya[ell]-yb[ell]*ja[ell]
    assert not z.lo<=0<=z.hi
    vals[str(ell)]=z.out()
out={'scope':'Isolated replay of embedded radial definitions only; no outside source read', 'phi_l_b':vals, 'b_squared_upper':str(UP.multiply(b.hi,b.hi))}
out_path=Path(__file__).resolve().parent/'radial_replay.json'
out_path.write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')
print(json.dumps(out),flush=True)
```

# inputs/c105/C095_v003/reproducibility/reproduction_001/CERT.json

```json
{
  "scope": "Directed Decimal finite certificate WITH separately proved full infinite-tail bounds; not an original counterpair or nonlinear path",
  "precision": 100,
  "L": 32,
  "N": 200,
  "pi": [
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117067",
    "3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628034825342117068"
  ],
  "a": [
    "0.704804705259230243824485754893494000836418927726539229208717568279504083773110362490012194850192280",
    "0.704804705259230243824485754893494000836418927726539229208717568279504083773110362490012194850192287"
  ],
  "b": [
    "6.987990012438816720749772521452499769230757726476750871158606752895136896345528359746081845534426414",
    "6.987990012438816720749772521452499769230757726476750871158606752895136896345528359746081845534426423"
  ],
  "q": [
    "0.1008594322551489414615376045067620592042434319475207964140900899249305032255113667761393937781120018",
    "0.1008594322551489414615376045067620592042434319475207964140900899249305032255113667761393937781120031"
  ],
  "alpha": [
    "-0.2030387493488887090247013086986239688179432566060359804845920198662733890015687485851625536241582381",
    "-0.2030387493488887090247013086986239688179432566060359804845920198662733890015687485851625536241582357"
  ],
  "beta": [
    "8.556250789232792631937238344593620326239631899695918110981146283368618920417996312008427894582292314",
    "8.556250789232792631937238344593620326239631899695918110981146283368618920417996312008427894582292893"
  ],
  "gamma": [
    "-2.013086379816731965571879367675858605702834063314654403756172574933094783112172070726576120821033387",
    "-2.013086379816731965571879367675858605702834063314654403756172574933094783112172070726576120821033346"
  ],
  "radial_tail_seeds": [
    {
      "ratio32": [
        "0.9998707212449363778198173953922785675757211757938101247347995023509397552853792026055859972696399577",
        "0.9998707212449363778198173953922785675757211757938101247347995023509397552853792026055859972696408594"
      ],
      "normalized_y32": [
        "1.003950495283112624585883324338585052828847927259446058040505275293817912001265829571036559092535717",
        "1.003950495283112624585883324338585052828847927259446058040505275293817912001265829571036559092536507"
      ]
    },
    {
      "ratio32": [
        "0.9871158262102279856866178411534663191263153171953457036839820619669111315249900593131857182111486249",
        "0.9871158262102279856866178411534663191263153171953457036839820619669111315249900593131857182179690515"
      ],
      "normalized_y32": [
        "1.477072566534221601515419992990368442617012966205428696535574377955426248909972172859118570786594132",
        "1.477072566534221601515419992990368442617012966205428696535574377955426248909972172859118570791761964"
      ]
    }
  ],
  "j_over_y_uniform_seed_bound": [
    "4.168201039760292306366924040551600505283619360506018940440024643788670797184290300884438827320110562E-35",
    "4.168201039760292306366924040551600505283619360506018940440024643788670797184290300884438827320110563E-35"
  ],
  "analytic_tail_row_bound": [
    "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803573",
    "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577"
  ],
  "all_parameter_cells": [
    {
      "u": [
        "0.08",
        "0.09"
      ],
      "q": "0.2881397071742038577750707123334892247116331732908686781633150896900384453736705587196238800294917572",
      "Pnorm": "5.622419962421829136457941107352951803864142028495663944838001684296034827242608186888035954103834035"
    }
  ],
  "endpoint_certificates": [
    {
      "u": "0",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "1.590629539022940470490006009023026097895933010257295938400458788006999245211255643956667403419788609",
      "global_solution_errors": [
        "6.158587717796771434068376863876734591180598834635218143296318128643092771727313507227985217944977672E-64",
        "6.158587717796771434068376863876734591180598834635218143296318128643092771727313507227985217944977672E-64"
      ],
      "compatibility_matrix": [
        [
          [
            "224.1498656520613005011798870853453605223152113179250062487846101554912379820910936480148427170461966",
            "224.1498656520613005011798870853453605223152113179250062487846101555036377917741106008492434162048383"
          ],
          [
            "63.72906375616972607651908655424292485190547242653325925460363623911027155170745558631496203022496237",
            "63.72906375616972607651908655424292485190547242653325925460363623912267136139047253914936272937419270"
          ]
        ],
        [
          [
            "-952.7929324055140163734413179773415049614787138424568567943242395360088847535287893860179738447320223",
            "-952.7929324055140163734413179773415049614787138424568567943242395359867785164148254441258163929568033"
          ],
          [
            "225.7428472922699881107194048987711179811471975534041951091474460549839376555229957099710852817913232",
            "225.7428472922699881107194048987711179811471975534041951091474460550060438926369596518632427335582419"
          ]
        ]
      ],
      "determinant": [
        "111320.8304281750229643731555691184771191575148777314199810465040467368403706193609466524657415102483",
        "111320.8304281750229643731555691184771191575148777314199810465040467578179098658519054941555185826476"
      ]
    },
    {
      "u": ".08",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "4.571314965046889298450421243957448594413482792108510375043919434804336693488214702975292940828228944",
      "global_solution_errors": [
        "1.769918356678545396010221613622750401965458081247359466674693910742000568773386562577888409011191896E-63",
        "1.769918356678545396010221613622750401965458081247359466674693910742000568773386562577888409011191896E-63"
      ],
      "compatibility_matrix": [
        [
          [
            "240.3564153153079715930124780075796553566755019951906829578327903841902004514587194444007852759647242",
            "240.3564153153079715930124780075796553566755019951906829578327903842247274943748372569235354493890144"
          ],
          [
            "262.3371373481670294119868007427536673702856165091475597149535964415057679652906244403282975557053163",
            "262.3371373481670294119868007427536673702856165091475597149535964415402950082067422528510477291270878"
          ]
        ],
        [
          [
            "-871.9835759964665575888594111727591391247286163227697403678050496203789190467686231120424179794701805",
            "-871.9835759964665575888594111727591391247286163227697403678050496202712852062419842238085101648781661"
          ],
          [
            "-729.6980089733110527237555687605326952682514078662740920109877858931845482547173242085848113581394018",
            "-729.6980089733110527237555687605326952682514078662740920109877858930769144141906853203509035435476571"
          ]
        ]
      ],
      "determinant": [
        "53366.0774419884157874458011229187902875846758069886109056614255877264626947395792698285711706296777",
        "53366.0774419884157874458011229187902875846758069886109056614255878358708612429363958901963325962370"
      ]
    },
    {
      "u": ".09",
      "inverse_q": "0.03596497180605001031293831358390606032325125189748996638357450314938745634995807765253684380630803577",
      "inverse_Pnorm": "7.280886747353186516169610379696510538416632609924687269422862952828663247157636328964330231423309480",
      "global_solution_errors": [
        "2.819008360957637511415153833031474278199414460819852390167142982876370538670792685803513708375163824E-63",
        "2.819008360957637511415153833031474278199414460819852390167142982876370538670792685803513708375163824E-63"
      ],
      "compatibility_matrix": [
        [
          [
            "202.2023706919754027288900288302084998153451111157748787233876534915078204531972332120026439066957757",
            "202.2023706919754027288900288302084998153451111157748787233876534915645654846741471287952342640993072"
          ],
          [
            "317.5480269883941351282002085582324996039527899914588150575444044058568768213358101457901361443716836",
            "317.5480269883941351282002085582324996039527899914588150575444044059136218528127240625827265017890210"
          ]
        ],
        [
          [
            "-406.5821477158488272500985065877471006457659161155985704033526296199523665171055423182553508451872153",
            "-406.5821477158488272500985065877471006457659161155985704033526296197722068454175586471185155896881976"
          ],
          [
            "-842.1869665783575646382166312188093294847839072761600131740501694357080554244752378387831332861912680",
            "-842.1869665783575646382166312188093294847839072761600131740501694355278957527872541676462980306817950"
          ]
        ]
      ],
      "determinant": [
        "-41182.8423921557413905004854395165176762165355455985157626892427494419727505026883655293265014678603",
        "-41182.8423921557413905004854395165176762165355455985157626892427492774732467988713854638358854078896"
      ]
    }
  ],
  "claims_checked": [
    "original epsilon=.1 mixing has no compatible overall phase",
    "some real mixing u in (.08,.09) has a nonzero real compatibility vector",
    "full row>=3 inverse on bounded coefficient sequences throughout the repair interval"
  ],
  "does_not_claim": [
    "nonlinear path",
    "pure-plane endpoint",
    "original full uniqueness",
    "exact original counterpair"
  ]
}

```

# inputs/c105/C095_v003/reproducibility/reproduction_001/radial_replay.json

```json
{
  "scope": "Isolated replay of embedded radial definitions only; no outside source read",
  "phi_l_b": {
    "1": [
      "0.2590226413097196897492792669598285235197514211119054513357839813392046496258043431946163128281313499",
      "0.2590226413097196897492792669598285235197514211119054513357839813392046496258043431946163128281330389"
    ],
    "2": [
      "1.250392622230300609786541204398809330980667961279315086795066431567280155016156012136000596953928666",
      "1.250392622230300609786541204398809330980667961279315086795066431567280155016156012136000596953932628"
    ],
    "4": [
      "-83.72400302711558606316235710182108614403541023513544893790479853830771246754169188513043476465372070",
      "-83.72400302711558606316235710182108614403541023513544893790479853830771246754169188513043476465362462"
    ],
    "5": [
      "-1365.978289888543000493672292867172134134064874369522067602174746437546181768578545594535496094945038",
      "-1365.978289888543000493672292867172134134064874369522067602174746437546181768578545594535496094944234"
    ],
    "6": [
      "-16920.62458338909965470752095531556417653942382715700767175458637803362014889996955416673855173049148",
      "-16920.62458338909965470752095531556417653942382715700767175458637803362014889996955416673855173048417"
    ]
  },
  "b_squared_upper": "48.83200441394465386758856717677383207741566983461716135969253860500715515424076049754735235338114221"
}

```

# inputs/c105/C095_v003/reproducibility/FENCE_EXTRACTION_BINDING.json

```json
{
  "source_proof_sha256": "77ed711cf3013da6a46cd129a01d5152e0e030ff84996027ce35bbcc2e7f7e1f",
  "literal_fence_payload": {
    "path": "original_certificates/seed_interval_fence_exact.py",
    "bytes": 9249,
    "sha256": "27bc9d7ea4da6f6a0e3cc6189e95f6127541c1af5731647703ca1e95d272434f"
  },
  "historical_export_preserved": {
    "path": "original_certificates/seed_interval_original.py",
    "bytes": 9248,
    "sha256": "cc32f77b473431b75868e8c4114987ca4dacb73036a9e234fd16981b3cf58d93"
  },
  "exact_relation": "literal_fence_payload = historical_export + one final LF",
  "classification": "E0 final-blank-line export normalization; no arithmetic or executed byte changes",
  "actual_replay_input": "reproduction_001/seed_interval.py derived from historical export by documented platform-guard diff"
}

```

# inputs/c105/C095_v003/reproducibility/REPLAY_RECEIPT.json

```json
[
  {
    "script": "seed_interval.py",
    "script_sha256": "ed085e3ae9a3f730a6ba6475f5c0577c8c4ea54fab51fe808507961d851e02ba",
    "command_portable": [
      "python",
      "seed_interval.py"
    ],
    "python_version": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
    "start_utc": "2026-10-01T19:21:44.931059+00:00",
    "end_utc": "2026-10-01T19:21:51.218209+00:00",
    "exit_code": 0,
    "stdout_sha256": "883060ff9286a5417341fb95b7da234f95fa761e5abc45723cc21751cb06fa81",
    "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  },
  {
    "script": "radial_replay.py",
    "script_sha256": "894579bf59e3528fd32f40cdc89b3d32526379c1a4b5c96c4305fca558d7254c",
    "command_portable": [
      "python",
      "radial_replay.py"
    ],
    "python_version": "3.12.14 (main, Aug 25 2026, 14:01:42) [MSC v.1944 64 bit (AMD64)]",
    "start_utc": "2026-10-01T19:21:51.219209+00:00",
    "end_utc": "2026-10-01T19:21:51.347853+00:00",
    "exit_code": 0,
    "stdout_sha256": "23ab576e4fbb9c2f86410721b379af75a792d042861314583ded797436680cbf",
    "stderr_sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
  }
]

```
