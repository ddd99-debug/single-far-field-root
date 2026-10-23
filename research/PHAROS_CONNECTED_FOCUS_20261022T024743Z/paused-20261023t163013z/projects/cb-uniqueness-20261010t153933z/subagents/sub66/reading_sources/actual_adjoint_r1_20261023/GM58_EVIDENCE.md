# stage11n49 complete original-residual price candidate

AUTHOR_UNVERIFIED. INCOMPLETE H INPUT. No native gate is authorized or called.


<!-- BEGIN S.md -->
# Original residual projection and fixed-design control price

execution_backend: PHAROS. Worker stage11n, round49.
Status: AUTHOR_UNVERIFIED. One integrated candidate; no fact_submit authorized.
This is an INCOMPLETE H INPUT. It does not establish an affordable half-step,
a first reentry, or a distinct equal-FF4 pair.

## Physical objects and a fixed exterior norm

Fix k>0 and d in S² before geometry, and retain only p(x)=exp(ik d·x),
with coefficient one. A legal CB material is nonempty, bounded and
path connected, with a connected compact embedded one-sided C∞ complete
boundary and connected own exterior. Normals point from material to fluid.
Write U_E=p+s_E, q_E=partial_nu U_E and E_E^+a for the actual total
field, its full conormal, and the complete outgoing Dirichlet solver.
The FF4 convention is w(r theta)=exp(ikr)F_w(theta)/(4pi r)+O(r^-2).

Take B,C and the finite positive-h family D_h of accepted
0344a2af43a272ae and be009316fe50f7a8. In coordinates with e3=d,
B is the solid torus of major radius 32/k and minor radius 8/k;
C has the same major radius and minor radius 8/k-delta, with the
accepted delta>0. Every D_h lies in C, all channels have positive
scale, B\closure(D_h) is connected, and the same six-control seed root
u_h is used. No retuning accompanies the linear responses below.

Before choosing a finite design or its accuracy, fix
A={50/k<|x|<52/k}, A+={46/k<|x|<54/k}, and S_o={|x|=51/k}.
Candidate subsequent physical paths must stay inside {|x|<44/k}.
This is an independently specified containing region, not a proved
successful path. For an outgoing field w put
  Obs(w)=(w|A,F_w),
  ||w||_X²=||w||_H²(A)²+||F_w||_H²(S²)²,
  ||w||_Y+²=||w||_H²(A+)²+||F_w||_H²(S²)².
All Sobolev norms use physical volume/area and include the L² term.
X is the real Hilbert closure, in this product norm, of the observations
of smooth outgoing Helmholtz solutions on {|x|>44/k}. It includes the
actual fields considered here. These norms control complete complex
fields on positive-width annuli and the complete complex-valued FF4
on every real direction by Sobolev embedding. They contain no chosen
angular truncation. No inward or complex continuation is required
by this candidate. No claim is made in the old seed's larger complex
norm from these exterior norms in the reverse direction.

For any current nested legal D inside B, put
Sigma=partial B, Gamma_D=partial D,
R=U_B-U_D, e=||R||_X, T=U_D|Sigma, Q=partial_N U_D|Sigma.
Let F_B a denote the full FF4 of E_B^+a, and let Lambda_B^± be the
complete outgoing/incoming material-normal DtN maps. Put
  gamma=k/(16pi²), J_B=(Lambda_B^+-Lambda_B^-)/(2i),
  lambda_D=i(Q-Lambda_B^-T), ell_D(a)=Re integral_Sigma a bar(lambda_D),
  chi=i q_B, Z_0=E_B^+chi, m_B=||q_B||_L²(Sigma)²,
  C_d=2 gamma ||F_B chi||_L²(S²),
  C_X=2 gamma ||Z_0||_X/m_B,
  C_+=2 gamma ||Z_0||_Y+/m_B.
These constants depend on B, k,d and the already fixed observer only.
They are finite and strictly positive. Set
  e_bar=min(1,m_B/(2 C_d),1/(8 C_X)).
The symbol e_bar is a scalar-projection eligibility threshold only,
not an H qualification threshold.

## The actual augmented real response and its price

Choose a protected exposed q_h annulus from 0344, and a relatively
compact open set P within its interior, with nonempty interior and
fixed positive distance from all mouths and zeros. It can be chosen
independently of small h using the limiting transverse q chart.
Choose a fixed closed support set K_P inside P, containing a nonempty
open set. Mean-zero smooth tests below are supported in K_P; using
its interior gives the same annihilator argument.

Let s>=6 be an integer. 𝒰_h is the real Hilbert direct sum
  H^s(Gamma_Dh;R) + H^s(Sigma;R) + H^s_{K_P,0}(Gamma_Dh;R),
where the third space is the H^s closure of real C∞ functions supported
in K_P with integral r dS=0. The norms are sums of the integrals of
squared covariant derivatives through order s, combined in l².
The admissible smooth subspace 𝒰_h^sm uses C∞ functions in all three
components. Every ordinary part of both complete walls is allowed;
the selected upper-bound certificate happens to use exposed support.
Its existence is not an endpoint claim for stationary housing.

For u=(f_D,f_B,r), define
  L_h u=Obs{E_Dh^+(q_h f_D)-E_B^+(q_B f_B)
                        +(i/4)E_Dh^+(r/bar(q_h))}.                 (S1)
The quotient is extended by zero outside the protected nonzero annulus.
There is no division through any conormal zero. Ordinary controls are
the true physical derivative of R. The phase term has the normalization
of accepted 91c17995419db195: use the minus-sign physical response for
U_D so that its contribution to R is +(i/4)E_D(r/bar q_D).
Its realization is through the single total carrier and complete DtN
compensator of that fact, not through a free complex boundary control.
A linear profile price is not the physical cost of that realization.

For 0<eta<1 and Z in X, set
  P_eta,h(Z)=inf{||u||_𝒰_h: ||L_h u-Z||_X<=eta||Z||_X},
with inf(empty)=infinity. Smooth feasible controls are required when
realizing an actual C∞ shape. Their infimum has the same value for the
nonzero compatible targets below; the proof uses approximation with
strict error slack, not realization of arbitrary nonsmooth minimizers.
At Z=0 this price is zero.

## Candidate proposition

1. For every such current pair with e<=e_bar, define
  d_D=ell_D(chi), Pi_D=gamma||F_R||_L²(S²)²,
  alpha_D=Pi_D/d_D, Z_D=-R+alpha_D Z_0.                            (S2)
Then
  d_D>=m_B/2,
  ell_D(Z_D|Sigma)=0,
  ||Z_D+R||_X<=C_X e²,
  (7/8)e<=||Z_D||_X<=(9/8)e.                                    (S3)
No small physical-wall trace is assumed or inferred from e.
The full radiative factorization proves the denominator estimate.
The functional ell_D has a bounded representation on X by the
incoming adjoint on S_o, and its value is invariant between Sigma and
S_o. In particular the correction is a change of the target used for
linear approximation, not an actual preprocessing change of D or B.
Its entire error alpha_D Z_0 remains in the final residual ledger.

2. For each sufficiently accurate final finite design m of 0344,
freeze all its rows, endpoints, full three-mode matrix, routes,
exposed patch and six-control root family before taking h small.
Its full actual residuals R_h have a limit R_* in Y+, and
  e_*:=||R_*||_X>0.                                              (S4)
After reducing the positive h interval, e_h>=e_*/2,
Z_h=-R_h+alpha_h Z_0 converges in Y+ to a nonzero Z_*, and
  ||Z_h||_Y+ <= L_m e_h,
  L_m=2||R_*||_Y+/e_*+1+C_+ e_bar.                               (S5)
Thus this is a paid relative larger-domain bound on the ORIGINAL
source-derived residual family at a fixed design. It is not a bound
uniform as the design or a subsequent physical state changes.

3. For every fixed m as above, eta in (0,1) and integer s>=6, there is
one smooth real pair (f_m,r_m), supported in K_P and with integral
r_m dS=0, and one finite B_m,eta,s, independent of small positive h,
such that u_m=(f_m,0,r_m) obeys
  ||u_m||_𝒰_h=B_m,eta,s,
  ||L_h u_m-Z_h||_X<=eta||Z_h||_X,
  P_eta,h(Z_h)<=B_m,eta,s.                                      (S6)
P defines B_m by a finite Gram problem using full observation fields,
after rebuilding the complete limiting response and endpoint adjoint.
It provides no favorable bound on B_m as e_* decreases across designs.
The h limit is used only to prove estimates for finite positive h;
no limiting material is declared legal.

4. The exact restricted real adjoint and the Hilbert singular-value
price formula in P§8 use both q_D and q_B and the actual mean-zero
phase class. They give an actual full-operator test for any proposed
budget. They do not supply numerical or asymptotic bounds for the
actual singular coefficients.

## Exact remaining arrow

At eta=1/8 and e_h<=e_bar, an implementation of u_m with total physical
error at most (15/64)e_h would give
  ||R_new||_X<=e_h/2,                                          (S7)
since the two already counted errors sum to at most (17/64)e_h.
No such implementation, geometry budget, or first reentry is proved.

In particular S6 alone cannot choose a prescribed nonzero response
amplitude, pay the R18 frequency/compensator/mixed terms, or compare
B_m with the same design's safe shape and regularity reserves.
The full joint system in RESULT.md has no demonstrated feasible
(m,h_*,controls,frequency) instance. This is the first unpaid H
estimate, not an impossibility theorem. Neither the original H nor
the original exact CB problem is solved.

<!-- END S.md -->


<!-- BEGIN P.md -->
# Proof and target-price audit

AUTHOR_UNVERIFIED. This is one integrated proof attempt. Internal steps below
are not separate facts. Its accepted predecessors are 0344a2af43a272ae,
be009316fe50f7a8 and 3079f11ab880c409. The physical interpretation of the
phase slot uses the exact fixed-body conclusion of 91c17995419db195,
without strengthening its amplitude or uniformity. No AUTHOR result
from N46, N47, N48, A42, R36 or R37 is a premise.

## 1. Fix the observer before the design and pay the comparison

B is contained in {|x|<40/k}, whereas the closure of A+ is separated
from {|x|<=44/k}. The complete outgoing exterior Dirichlet solver of B
maps H^(1/2)(Sigma) boundedly to H²(A+) and to H²(S²) in its FF4.
To see the derivative and full-angle assertions, use the complete
Dirichlet Green/Poisson kernel of the fixed smooth body B. Its receiver
variable and its boundary variable have positive separation on the
compact products in question. A fixed exterior inverse and interior
regularity bound its derivatives there. For the far field use the
complete Green representation on a fixed surrounding sphere; its
kernel exp(-ik theta·y) and each fixed angular derivative are bounded
on that sphere times the entire S². No spherical mode is suppressed.
Thus for a fixed constant C_E,
  ||E_B^+a||_Y+ <= C_E ||a||_H^(1/2)(Sigma).                 (P1)

The accepted seed norm Y_old controls a fixed complex neighborhood of
the whole Sigma. Cauchy estimates on its fixed positive margin control
the real H^(1/2) trace. Differences of the seed fields are outgoing
in G_B, so uniqueness and (P1) give
  ||w||_X <= ||w||_Y+ <= C_cmp ||w||_Y_old.                 (P2)
C_cmp is chosen using B and the original fixed complex collar before
any finite design or h. Only this forward comparison is used. We do
not recover an inward trace from the new exterior norm.

The physical outgoing sources and all observations remain complete.
The Hilbert closure defining X is a closed real subspace of the
product space. Restriction to an intermediate sphere inside A is
continuous in H². Outgoing trace representation then identifies the
far-field component of every limit with that of its exterior solution.
In particular no independent arbitrary far-field data are introduced
by taking the closure.

There is no claim about a physical update yet. The containing ball is
an a priori proposed corridor constraint compatible with the initial
seed; it is not a statement that a successful path has been found.

## 2. Radiation controls the scalar projection without inward recovery

Use the FF4 map F_B, and complex L² pairings linear in the first
argument. Accepted 3079f11ab880c409, proof §§7–8, gives bilinear
reciprocity, (Lambda_B^+)*=Lambda_B^-, and the outgoing flux identity.
Polarize the latter identity to obtain
  J_B=gamma F_B* F_B                                      (P3)
as a map H^(1/2)(Sigma) to H^(-1/2)(Sigma). This is an equality of
sesquilinear forms; it holds for complex, not just real, traces.
The smooth far-field source kernel also shows that F_B* maps L²(S²)
to C^j(Sigma) for every fixed j. This additional smoothing is not
an inverse estimate.

On G_B, U_D-U_B is outgoing with trace T. Complete exterior uniqueness
therefore gives
  U_D-U_B=E_B^+T, Q=q_B+Lambda_B^+T,
  lambda_D=i q_B-2 J_B T, F_B T=-F_R.                     (P4)
The original incident work is inside q_B, the actual same-plane
conormal of B. It is never replaced by a free density.

With chi=i q_B, equations (P3)–(P4) give
  |ell_D(chi)-m_B|
    =2|Re integral_Sigma chi overline(J_B T)|
    <=2 gamma ||F_B chi||_L² ||F_B T||_L²
    <=C_d e.                                             (P5)
The far-field part of X contains its L² norm. Thus (P5) needs no
bound on ||T||, no inverse continuation, and no assumption that T
is small on the physical wall.

The nonvanishing of q_B follows from zero-Cauchy continuation:
if it vanished identically, U_B and its material normal derivative
would vanish on a nonempty wall patch, forcing U_B=0 in its connected
exterior, contrary to p plus an outgoing field. Hence m_B>0. If
F_B chi vanished, Rellich and uniqueness would force E_B^+chi=0
and chi=0, the same contradiction. Thus C_d and both observation
norms of Z_0 are positive and finite.

At e<=m_B/(2C_d), d_D>=m_B/2. Accepted A36 gives
  ell_D(R|Sigma)=ell_D(-T)=Pi_D
                   =gamma||F_R||_L²².                    (P6)
Consequently the actual real alpha_D in S2 satisfies
  0<=alpha_D<=2gamma e²/m_B,
  ell_D((-R+alpha_D Z_0)|Sigma)=0.                        (P7)
Multiplying the first bound by the fixed X or Y+ norm of Z_0 proves
  ||Z_D+R||_X<=C_X e²,
  ||Z_D+R||_Y+<=C_+ e².                                  (P8)
At e<=1/(8C_X), the two-sided X bounds in S3 follow from the triangle
inequality. If e=0, R=0 in the observed exterior; outgoing uniqueness
gives R=0 in G_B, T=0, alpha_D=0 and Z_D=0. The zero-target price is
then zero. We never divide by e on that branch.

This projection is an analysis of the original target -R. It does
not move either body and does not implement Z_0 as another incidence.
An eventual physical implementation is allowed to leave alpha_D Z_0
in its final error; it must count that error.

## 3. Move the flux functional, not the physical wall

For a smooth outgoing w on G_B, reciprocity rewrites ell_D as
  ell_D(w|Sigma)
   =Im integral_Sigma{w partial_N bar(U_D)
                         -bar(U_D) partial_N w}.           (P9)
The expression is the imaginary part of a full Green Wronskian.
Both fields solve Helmholtz between Sigma and S_o, so the two surface
integrals, with material-to-exterior normals, agree. On S_o, let
T_o=U_D|S_o, Q_o=partial_n U_D|S_o and let Lambda_o^- be the full
incoming exterior sphere DtN. Since w is outgoing outside S_o,
  ell_D(w|Sigma)
   =Re integral_S_o w overline{i(Q_o-Lambda_o^-T_o)}.       (P10)
Trace from H²(A), followed by this fixed smooth pairing, is continuous.
It therefore defines the promised real functional on X. The same
identity holds by density whenever the field is represented in X.
This avoids incorrectly calling inward recovery a bounded map.

The true outer-body contribution has the scalar sensitivity
  b_D=Re(q_B bar(lambda_D))
      =-2Re(q_B overline(J_B T)),
  ell_D(-E_B^+(q_B f_B)|Sigma)=-integral_Sigma f_B b_D.     (P11)
In particular ||b_D||_C^j<=C_j e for each fixed j, by (P3) and the
smooth full far-field kernel. It is not
Im(bar(Q)Lambda_B^-T), which belongs to motion of an observation
trace. The two physical conormals have not been conflated.

For fixed relative accuracy eta>0, the scalar defect Pi_D=O(e²)
alone does not give a positive lower bound of order e on the price.
Indeed its dual numerator is Pi_D-eta||Z|| ||ell_D||, which need not
be positive. This observation is not an upper inverse estimate; the
other small singular directions of the real response remain.

## 4. The actual finite-design residual has a nonzero limit

Freeze a final finite design m of 0344. Use physical-area point-trace
kernels P_y^+ on Gamma_C=partial C. Let
  H_j^+=sum_p r_pj P_yp^+, F=(H^+)^infty, G=F*F>0,
  b_j=4pi F_j(-d), M=A_m-ikG, c=M^-1 b=rho(1,i,0)^t.
The far fields in this display are ordinary far fields, as in the
accepted seed; the factor 4pi converts them to FF4. G is real symmetric,
with all cross terms. The whole third column and equation remain.

At the same accepted root u_h let w_h be the three moment-normalized
lifts, Zmat_h their outgoing Schur matrix, v_h the complementary
original-plane field, and a_h their coefficients. Set
  tau_h=h³exp(-mu/h), H_h=tau_h^-1 w_h,
  M_h=tau_h^-2 Zmat_h, c_h=tau_h a_h.
The exact physical field is
  U_h=v_h+H_h c_h.                                       (P12)
The complete moment volume sources cancel in this sum. Accepted be009,
proof §§4–8, and 0344, proof §§6–7, give
  H_h->H^+, M_h->M, c_h->c, v_h->V=U_C                  (P13)
in the old complete observation norm for fields, and in matrix norm
for the finite matrices. The same-root complete aperture measures have
bounded total variation and converge weakly to every actual row's
point masses. Their kernels, differentiated any fixed number of
times on A+, remain bounded because of separation. Thus (P13) also
holds in Y+, including the full H² far field. Alternatively (P2)
transfers the field convergence through the fixed B solver.

Let W be the accepted continuation of U_B to G_C and g=W|Gamma_C.
Then W=V+P_C^+g. Define
  U_*=V+H^+c, R_*=W-U_*.
The actual residuals R_h=U_B-U_h converge to R_* in Y+ and in fixed
Sobolev traces on Sigma. This proves existence of the limit in S4.

Here its nonzero nature is source specific. If R_*=0 in X, its outgoing
field is zero on the open annulus, and unique continuation makes
W=U_* throughout connected G_C. Away from the finitely many endpoints
U_* has zero trace on Gamma_C, so g=0 there and, by continuity, on
all Gamma_C. This is impossible for the actual W. For completeness,
in toroidal coordinates (theta,phi,t), 0<t<delta, the layer B\bar C
has volume factor (a-t)(R0+(a-t)cos theta), with ratio minimum/maximum
at least 21/40. The normal coordinate has unit speed. The one-dimensional
Dirichlet inequality and nonnegative tangential energy yield
  integral_layer |grad v|²
     >=(21/40)pi² delta^-2 integral_layer |v|²
     >k² integral_layer |v|²                             (P14)
for zero trace on both walls; delta<=1/(2k). If g=0, W has zero
trace on both walls and its Helmholtz energy contradicts (P14) unless
W=0. Continuation then contradicts its coefficient-one plane at
infinity. This also rechecks the accepted be009 §1 nonzero-target input.
No positivity of a discarded finite-mode tail is being imported.

Thus e_*>0. By (P2), accepted0344 allows the design to be chosen first
so that its complete error, for all sufficiently small h, is less than
e_bar/(2C_cmp) in Y_old. This ensures e_h<e_bar/2 and e_*<=e_bar/2.
Freeze that design. This is only scalar eligibility and does not
qualify it against its own future control costs.

The coefficients in (P5)–(P8) are continuous under this convergence,
so alpha_h->alpha_* and Z_h->Z_* in Y+. The two-sided bound gives
||Z_*||_X>=(7/8)e_*>0. There is no unresolved zero-limit branch here.
The generic e=0 branch was already treated in §2.

Take h small enough that ||R_h-R_*||_Y+<=e_*/2. Then e_h>=e_*/2 and
  ||R_h||_Y+ <= ||R_*||_Y++e_*/2
              <=(2||R_*||_Y+/e_*+1)e_h.
Combine with (P8) and e_h<=e_bar to obtain S5. The divisor e_* is
proved positive, but no favorable lower bound across designs is
proved. In particular S5 cannot be called a uniform relative analytic
extension bound on a moving input class.

## 5. Rebuild the complete limiting exposed response

This section rebuilds the new step internally; it does not cite N46.

Choose P and K_P in a fixed smaller q_* annulus about the exposed
limiting transverse zero. Convergence q_h->q_* in C¹ on larger fixed
patches is accepted0344 §7. Reduce h so the same supports lie strictly
inside the q_h image annuli and |q_h|>=q_min>0 there. All physical
walls and surface measures agree exactly with Gamma_C on these
supports. Smooth mean-zero r there is allowed by the native N37
annular class for each fixed h; its full realization constants may
depend on that h.

For a complex trace a supported in K_P, take a fixed trace lift near
P, away from every mouth, cavity and tuning support. It has zero
three moments and H¹ norm at most C||a||_H^(1/2). Solve in the full
zero-moment complement using the uniform fixed-design complement
inverse from be009 §4. Denote the resulting affine zero-moment
field by R_h^c a. It has boundary trace a on P, zero on the rest
of the actual material wall, and satisfies the weak equation against
the whole zero-moment space. The moment forcing is retained. Its
ambient H¹ extension has norm at most C||a||_H^(1/2).

On Gamma_C its trace differs from a only on all actual aperture caps.
Their area is O(h²). The fixed-Gamma_C H¹ trace bound to H^(1/2),
the H^(1/2)->L⁴ surface embedding, and Holder give
  ||Tr_Gamma_C R_h^c a-a||_L¹
                   <=C h^(3/2)||a||_H^(1/2).               (P15)
The full Poisson operator on G_C sends this L¹ trace to Y+ with a
bounded norm, because all receiver and angular kernels are separated.
Hence
  ||R_h^c a-P_C^+a||_Y+
                   <=C h^(3/2)||a||_H^(1/2).               (P16)

Let kappa_h,j=partial_nu w_h,j|P and K_h=tau_h^-1 kappa_h.
The bilinear Green identity for -Delta-k² between a lift and the
complete homogeneous field E_Dh^+a gives, for its three moments beta,
  Zmat_h beta=integral_P kappa_h a dS.                    (P17)
Here beta_j=integral_K0 phi_j(E_Dh^+a composed T_u_h); equivalently
it is the physical integral against
sigma_j=(phi_j/det DT_u_h) composed T_u_h^-1. These are precisely
the seed's full pulled moments, not unweighted physical moments
after a non-volume-preserving retuning.
The fluid normal is -nu on the material wall: its boundary term is
+ integral a partial_nu w_h,j, which fixes the sign in (P17).
The outer outgoing/outgoing bilinear Wronskian vanishes. Subtract
the resulting lift combination to obtain the exact identity
  E_Dh^+a=R_h^c a+
                H_h M_h^-1 integral_P K_h a dS.            (P18)
No moment coefficient has been declared free.

The full normalized aperture measures and the separated conormal
kernel imply K_h->K^+=partial_nu H^+|P in C¹. The same representation
gives q_h->q_*=partial_nu(V+H^+c) in C¹, and higher fixed derivatives
if needed; only C¹ is used for multiplication on H^(1/2).
Since G>0, ||M^-1||<=1/(k lambda_min G), and M_h^-1 stays bounded.
Equations (P13), (P16) and (P18) prove the operator-norm limit
  E_Dh^+a -> E_*a
        :=P_C^+a+H^+ M^-1 integral_P K^+a dS               (P19)
from supported H^(1/2) data to Y+.

In particular, for fixed real smooth (f,r) supported in K_P and
integral r=0, define
  a_h=q_h f+i r/(4bar q_h),
  a_*=q_* f+i r/(4bar q_*).
Then
  ||Obs(E_Dh^+a_h)-Obs(E_*a_*)||_X
            <=omega_m(h)(||f||_H^s+||r||_H^s),
  omega_m(h)->0.                                          (P20)
Constants and the modulus are fixed-design quantities. This is the
unretuned map. It includes all background, load, full radiation Gram
and induced Schur feedback. R35's retuned map is not being substituted.

## 6. The limiting adjoint retains every endpoint

Work first on Y_Sigma=H^(1/2)(Sigma;C)_R. Put H^-=bar(H^+),
M^-=bar M=A_m+ikG. Define the row evaluation
  R_end v=sum_p r_p v(y_p)
and the point-trace distribution
  D_end z=sum_p (r_p^t z)delta_yp.
D_end is injective: D_end z=0 makes H^+z=0, hence z*Gz=0.

The full radiation kernel from accepted0344 (5.4) gives
  R_end partial_nu(H^+-H^-)=2ikG.                         (P21)
The difference has zero distributional Dirichlet trace and a smooth
conormal, including at every endpoint, because its identical real
singular kernels cancel. Its full smooth imaginary kernel is k
times the ordinary far-field Gram kernel. The same-plane reciprocity
of be009 (2.2) gives R_end partial_nu V=b. Therefore
  R_end partial_nu[V+(H^+-H^-)c]
       =b+2ikGc=M^-c.                                    (P22)
This identity retains the original plane and all three columns.

For lambda in H^(-1/2)(Sigma), let v_0 be the complete incoming
surface-source field for C with source -lambda delta_Sigma and
zero Dirichlet trace on Gamma_C. Let a_0=partial_nu v_0. Define
  beta_j=integral_Sigma H_j^- lambda= (R_end a_0)_j,
  z=(M^-)^-1 beta,
  v_lambda=v_0+H^-z, a_lambda=partial_nu v_lambda|P.        (P23)
The first equality is the incoming Dirichlet Green formula; source
and endpoint are separated. The field v_lambda has jumps
[v]=0, [partial_N v]=-lambda at Sigma and boundary trace D_end z.
It is singular at endpoints and is not asserted H¹ there.

Symmetry of M and the outgoing/incoming Green formula give
  Re integral_Sigma (E_*a)bar lambda
                  =Re integral_P a bar(a_lambda).         (P24)
Indeed the feedback term pairs as
(integral K^+a)^t M^-1 bar(beta), which is exactly the second term
on the right of (P24) after conjugating z. Thus the real transpose
for (f,r) is
  integral_P f Re(q_*bar a_lambda)
          +(1/4)integral_P r Im(a_lambda/q_*).             (P25)

If this vanishes for every smooth real f and every smooth mean-zero
r supported in K_P, the first coefficient is zero and the second
is a single real constant on its interior. To check the latter,
fix psi of integral one with that support and test
r=varphi-(integral varphi)psi. Hence a_lambda=i c_lambda q_*
on a nonempty patch. Both v_lambda and i c_lambda U_* have zero
Dirichlet trace there. Zero-Cauchy extension across that source-free
patch, followed by continuation inside connected B\bar C, gives
  v_lambda=i c_lambda U_* in B\bar C.                     (P26)
This does not cross any endpoint. Equality of their distributional
boundary traces and injectivity of D_end imply z=i c_lambda c.
The same trace on Sigma and incoming exterior uniqueness imply
  lambda=c_lambda lambda_*,
  lambda_*=i(Q_*-Lambda_B^-T_*),                          (P27)
where T_*=U_*|Sigma and Q_*=partial_N U_*|Sigma.

For the converse, form v=iU_* inside Sigma and iE_B^-T_* outside.
It has jump -lambda_*. Subtract iH^-c. By (P21) the result is
smooth up to the whole Gamma_C, with zero trace and only source
-lambda_*delta_Sigma. It is incoming outside and therefore equals
the actual filled-housing v_0. Equation (P22) then yields
beta=iM^-c and z=ic in (P23). Thus v is exactly the correct adjoint,
and (P25) vanishes because integral r=0. This checks all endpoint
conditions instead of replacing the adjoint by v_0 alone.

If lambda_*=0, U_* has the same Cauchy data at Sigma as the incoming
field E_B^-T_*. Continuation to infinity would equate a field
p+O(|x|^-1) with O(|x|^-1), a contradiction. Therefore the complete
trace annihilator is exactly R lambda_*.
Real Hilbert separation proves that the closure of these smooth
supported responses is ker ell_*, where ell_*(a)=Re integral a bar lambda_*.

Passing the finite-h identity (P6) to the limit gives
ell_*(R_*|Sigma)=gamma||F_R*||². Thus ell_*(Z_*|Sigma)=0.
There is no singular-boundary energy calculation at a mouth in this
passage. All limiting fields and derivatives are smooth on Sigma.

Approximate Z_*|Sigma in H^(1/2) by the stated real responses, then
apply (P1). Both approximant and target are outgoing in G_B.
This proves Z_* belongs to their closure in the FULL fixed X.
No inward continuation from Sigma is needed for this observer.
This is a new exterior consumer, not a repair of N46's old larger
complex-collar conclusion.

## 7. A full-field finite Gram certificate and its actual limit

Choose any countable H^s-dense family u_j=(f_j,0,r_j) of smooth
real supported controls of the above class; each r_j has its exact
physical-area mean removed with the same fixed psi. Let
  v_j=Obs E_*[q_* f_j+i r_j/(4bar q_*)].
For the first n controls define the REAL matrices and vector
  G_n,ij=(v_i,v_j)_X,R, b_n,i=(Z_*,v_i)_X,R,
  H_n,ij=(u_i,u_j)_𝒰_h,R.
All field and FF4 integrals are complete. These are a finite
dictionary of actual control responses, not finitely sampled data.

Let G_n dagger be the real Moore-Penrose inverse, c_n=G_n dagger b_n.
Since b_n is orthogonal to ker G_n,
  Delta_n²=||Z_*||_X²-b_n^t G_n dagger b_n
          =||Z_*-sum_j c_n,j v_j||_X².                   (P28)
The closure result in §6 and density of the family imply Delta_n->0.
Choose a finite n with Delta_n<=eta e_*/16 and set
  u_m=sum_j c_n,j u_j,
  B_m,eta,s=(c_n^t H_n c_n)^(1/2).                        (P29)
This defines a finite real price from the complete response and target.
It does not estimate n, small Gram eigenvalues, or B_m across designs.

The support geometry and covariant metric on P do not vary with h,
so ||u_m||_𝒰_h is exactly the same number B_m. For small positive h
demand the explicit simultaneous inequalities
  ||R_h-R_*||_Y+<=e_*/2,
  ||Z_h-Z_*||_X<=eta e_*/16,
  omega_m(h) B_m<=eta e_*/16.                             (P30)
Every quantity other than h has now been fixed; each error tends to
zero at this fixed design, so their common interval is positive.
Combining (P20), (P28) and (P30),
  ||L_h u_m-Z_h||_X<=3eta e_*/16.
On that interval ||Z_h||_X>=7e_*/16, so the error is strictly less
than eta||Z_h||_X. This proves S6 with genuine relative slack.
It does not choose a physical amplitude or change the seed.

One could rewrite B_m<= (2B_m/e_*)e_h. Such a rewriting has no
changing-design force: its coefficient contains the unestimated
ratio B_m/e_*. We do not present it as an almost-linear price law
usable in an iteration.

## 8. The true double-wall adjoint and the exact price diagnostic

The upper-bound witness in §7 sets f_B=0, but the feasible class and
price still allow all ordinary controls on both complete walls.

For any continuous real functional lambda on X, complexify by
lambda_C(w)=lambda(w)-i lambda(iw). Let K_E(y)=Obs(P_E,y) be the full
outgoing Dirichlet Poisson observation kernel of the current body E.
Define the smooth wall function
  a_E(y)=overline{lambda_C(K_E(y))}.
Separation between all sources and A, together with the complete
far-field kernel, justifies every wall derivative. For complex g,
  <Obs E_E^+g,lambda>_R=Re integral_Gamma_E g bar(a_E).
Consequently the full restricted adjoint is the functional
  <L_h u,lambda>_R
   =integral_Gamma_Dh f_D Re(q_h bar a_D)
    -integral_Sigma f_B Re(q_B bar a_B)
    +(1/4)integral_K_P r Im(a_D/q_h).                     (P31)
In the last slot the density is taken modulo constants because the
actual area mean is zero. The 𝒰_h* norm is the norm on the stated
Sobolev dual spaces, not the L² norm of these densities. There is
no freely chosen complex-wall test in (P31).

For a nonzero target, Cauchy-Schwarz gives the requested lower test
  P_eta,h(Z)>=
 [<Z,lambda>_R-eta||Z||_X||lambda||_X*]/||L_h*lambda||_𝒰_h* (P32)
when its numerator is positive and denominator nonzero. If the
denominator is zero and numerator positive, that accuracy is
unattainable.

There is also an exact Hilbert price formula at this fixed physical
state. L_h is compact: bounded controls give bounded arbitrarily
high observer and angle Sobolev norms through the separated kernels,
and the embeddings into H²(A) and H²(S²) are compact. Use the real
singular system (sigma_j,e_j,v_j) on the complements of its kernels.
For a nonzero compatible target Z in closure(Ran L_h), write
Z=sum z_j v_j, z_j real. For 0<eta<1 there is a unique a>0 with
  sum_j [a/(sigma_j²+a)]² z_j²=eta²||Z||_X².              (P33)
The sum is continuous and strictly increasing from zero to ||Z||²:
dominated convergence uses sum z_j²<infinity, and at least one z_j
is nonzero. The exact price is
  P_eta,h(Z)²=sum_j sigma_j² z_j²/(sigma_j²+a)².           (P34)
Indeed
u_a=sum_j sigma_j z_j/(sigma_j²+a)e_j
minimizes ||L_hu-Z||²+a||u||² by completing squares in each coordinate.
It has precisely the residual in (P33). If any feasible u had smaller
norm, its penalized objective would be smaller, a contradiction.
The sum in (P34) is finite since sigma/(sigma²+a)<=1/(2sqrt a).

Every projected Z_h is compatible, by A36 on Sigma and (P1).
For smooth feasible controls, first use an eta'<eta, approximate the
Hilbert minimizer in 𝒰_h by its defining dense smooth subspace, and
spend the strict eta-eta' residual slack. Let eta' increase to eta.
The corresponding positive a values and costs in (P33)–(P34) vary
continuously. This proves equality of the two infima for these targets.
No nonsmooth graph is thereby declared physically admissible.

For an arbitrary target, split Z=Z_perp+sum z_j v_j. Its perpendicular
component contributes the fixed error ||Z_perp||². If it exceeds
eta²||Z||², the price is infinity. If it is smaller, add it to the left
of (P33) and use the same proof. At equality, feasibility requires
the exact preimage sum sum z_j²/sigma_j² to be finite. The zero target
has price zero. These cases preserve the full original kernel.

Equations (P31)–(P34) specify an actual target test, including every
ordinary channel and the balanced phase restriction. The unevaluated
spectral data are exactly the missing quantitative input, not a
solution obtained by naming a bound.

## 9. Test the two prospective routes to H

First route: use the scalar projection and qualitative strong closure.
It now removes the need for the O(t) outer preparation. It gives S6
at one design uniformly for small h. It does not bound the chosen
profile in the Gevrey norm needed by R18, nor bound its amplitude
against the physical safe neighborhood. N37 only gives an unspecified
positive response sequence. Scaling a fixed control and allowing
an arbitrarily small response is not a proof of a half-step.

Second route: use S5 as the larger-domain input for quantitative
restricted-adjoint propagation. S5 is a true relative estimate, but
its constant depends on e_* and the full finite design. More
importantly, a bound on the target alone does not estimate the
small real singular values in (P34). A quantitative estimate for
the exact constrained adjoint (P31), with its physical norm and
constants tied to this design, is still required. No bounded-domain
complex-control Runge theorem has been transferred into that slot.

Here is a direct falsification test of the tempting abstract inference.
Let X=Y+=R and U=R, take e_n=2^-n,
Z_n=e_n and L_n u=exp(-1/e_n²)u. The target has the best possible
relative larger-domain bound ||Z_n||_Y+=e_n and every L_n has full
range. Nevertheless
  P_eta,n(Z_n)=(1-eta)e_n exp(1/e_n²).
Thus relative target size and density alone give no affordable
family price. This model is not a CB counterexample and does not
exclude the actual source family. It identifies the missing
operator-sensitive input.

For eta=1/8, (P8) and S6 imply the exact linear accounting
  ||R_h+L_hu_m||_X
     <=C_X e_h²+(1/8)||Z_h||_X
     <=(8/64+9/64)e_h=(17/64)e_h.                         (P35)
To infer a half-step one still needs a real physical path whose
difference from this full intended response is <=15e_h/64,
with every ordinary/carrier mixed term, actual full DtN compensation,
geometry/regraph cost and first reentry paid. RESULT.md spells out
the joint inequalities instead of assuming this path.

The positivity of e_* also prevents making this obligation disappear
by taking h to zero at a fixed design: e_h tends to e_*>0, while
some whole-wall graph scales can shrink like h². The selected exposed
certificate may have better local safety than that minimum reach;
one must use the actual corridor bounds, not impose h² gratuitously.
Neither possibility supplies the missing comparison automatically.

This ends the integrated candidate at the authorized consumer boundary.
No new theorem is promoted to the fact graph, no sibling candidate is
used as a fact, and no exact-endpoint impossibility is concluded.

<!-- END P.md -->


<!-- BEGIN RESULT.md -->
# Result and first unpaid H inequality

Status: AUTHOR_UNVERIFIED / INCOMPLETE H INPUT.
Execution backend: PHAROS. Worker stage11n, round49.
No native verifier was called. H and the exact CB endpoint remain OPEN.

The complete candidate S/P now proves, at author level, a quadratic
flux projection of the ORIGINAL residual in a fixed exterior observation
norm. Its denominator is controlled by the complete far field through
J_B=gamma F_B*F_B, so no inward trace estimate and no O(t) preparation
are used. The auxiliary field Z_0 is only part of a target projection;
its O(e²) error is retained in the final physical residual budget.

For a fixed sufficiently accurate finite design of 0344, the actual
finite positive-h projected residual family has a relative larger-domain
bound and a smooth real approximate-control price bounded independently
of small h. The proof rebuilds the full singular response and its endpoint
adjoint inline, retaining all three modes, the original load, complete
complement, radiation Gram and same root. It derives the nonzero limiting
residual from the actual smooth housing trace and finite point-source
structure; the old zero-limit loophole is not suppressed by convention.

This is useful as an original-target, exterior-observer input. It is
not yet the quantitatively affordable price asked for by H:
the bound B_m,eta,s is defined by a finite complete-data Gram problem,
and no useful comparison with e_*, geometry, or reentry reserves is
proved. Changing the design can make the relevant Gram eigenvalues,
phase chart and allowable radii deteriorate. Shrinking h does not
remove the fixed positive residual e_* of a fixed finite design.

## Same-instance selection ledger actually obtained

1. Fix k,d,p, actual B,C and the fixed exterior A,A+,S_o first.
   Prove C_cmp, m_B, C_d, C_X, C_+ before selecting a design.
2. Fix e_bar=min(1,m_B/(2C_d),1/(8C_X)).
   Use accepted0344 only to select a finite design with old error
   below e_bar/(2C_cmp). This is scalar eligibility, not H qualification.
3. Freeze every row/endpoint, route, six-control target, exposed
   support and its physical area. The actual U_* and e_*>0 are fixed.
4. For eta=1/8, choose the finite Gram dictionary and coefficient
   vector of P§7. This fixes one complete smooth control u_m and
   all of its finite C^j norms. No native physical realization price
   is extracted from the H^s norm.
5. Choose h>0 in the intersection of accepted seed geometry/phase
   conditions and P30:
      ||R_h-R_*||_Y+<=e_*/2,
      ||Z_h-Z_*||_X<=eta e_*/16,
      omega_m(h) B_m<=eta e_*/16.
   Each is eventual at this fixed design. This certifies the stated
   mathematical linear target estimate at positive h.
6. It does NOT certify the physical inequalities below on that h.

No shared parameter master has been modified. This local ledger has
symbolic finite-design quantities and no fabricated numerical instance.

## Full physical half-step budget, still unproved

Let u=(f_D,f_B,r) be an actual chosen smooth control, and denote the
ordinary whole-wall shape size in the norm needed for a forward theorem
by F. If a paid profile ball allows r=B_r rhat with rhat in its unit
input ball, the physical phase amplitude for a fraction theta of this
linear target is
  epsilon=theta B_r,
not theta e. B_r=0 is the no-phase case; all phase terms are omitted
then. If the selected r does not belong to the required Gevrey input
space at its frozen width, B_r is not known finite in that space.
The H^s price does not repair that regularity obligation.

For a one-shot half-step using the full target in S, theta=1 and
epsilon=B_r. With the R18 notation lambda,c,C_1,C_2,C_3, the FULL
phase error in the unnormalized residual would be bounded by
  E_phase(N,epsilon)
   = C_1 sqrt(lambda epsilon) N^(1/2) exp(-c N^(1/s_G))
      +C_2 lambda epsilon/N
      +C_3 lambda^(3/2) epsilon^(3/2) N^(13/2).
Here s_G>1 is the Gevrey order, distinct from the Sobolev integer s.
Every constant belongs to the SAME current body/profile/input class.
R18 is accepted only at its local class and output-order scope;
the use of this displayed bound on the present full-wall update is
an unpaid interface until the actual input and observer comparisons
are proved.

Let a_N be the ENTIRE real carrier plus its ENTIRE DtN compensator,
with t=sqrt(epsilon N). Its ordinary finite derivative upper bounds
have the form, for the paid carrier constants,
  ||a_N||_C^j
       <=C_j[sqrt(lambda epsilon N)N^j
                         +lambda epsilon N N^(j+3)].
All same-carrier and distinct-carrier mixed terms are in a_N. This
display is a bookkeeping form, not a new uniform estimate on the
moving class. R18 alternatively supplies an output Gevrey bound
C_G lambda epsilon^alpha, 0<alpha<1/2, at s_+>s_G, after its actual
threshold has been met. That output is not by itself first reentry.

A true full-wall Taylor/transport estimate must supply E_ordinary
and E_mixed for the same actual composition, including terms of
sizes C F² and C F||a_N|| in its declared control norms if a C²
map is used. Nonlinear changes of q, Lambda, metric, area, support,
regraph and any tuning state must be included exactly once. For
a finite corridor or multiple charts, add all segment errors and
coordinate-composition costs; do not charge only the last chart.

The joint residual condition at eta=1/8 is
  E_phase+E_ordinary+E_mixed+E_transport <=15 e_h/64.        (H1)
Together with P35 it would give e_new<=e_h/2.

At the same (m,h), frequency and controls one also needs, at minimum,
  epsilon<=min(exp(-1),epsilon_*(eta_phase,alpha; current paid data)),
  epsilon eta_phase<=e_h/16,
  N=ceil((A log(1/epsilon))^s_G), A=max(1,2/c),             (H2)
when invoking R18 with its stated selection. For B_r>0 and theta=1,
the second condition is eta_phase<=e_h/(16 B_r). If its three error
terms are paid separately, each must be <=e_h/48; the middle one
requires N>=48 C_2 lambda B_r/e_h. These conditions must hold together
with the actual R18 frequency choice and its other two error terms.
This is a sufficient certificate for this implementation, not a
lower bound on optimal physical frequency. An explicit allocation
in H1 is E_phase,E_ordinary,E_mixed<=e_h/16 each and
E_transport<=3e_h/64.

Let rho_geo be the actual available geometric reserve from a complete
same-instance path theorem. Then require
  ||f_D||_C²+||f_B||_C²+||a_N||_C²
                + all regraph/transport costs <=rho_geo,   (H3)
or the corresponding finite-segment corridor inequalities. rho_geo
must preserve full embedding, one-sidedness, connectedness, channel
positivity, gap and the fixed observer separation. A globally tiny
c_m h² chart can be replaced by a proved better localized or transported
reserve; neither choice is automatic.

Finally the endpoint must satisfy the SAME independently specified
input class:
  lower q-chart singular value and nonzero-annulus margin,
  support and physical-area transport,
  complete current exterior inverse bound,
  regularity order and positive widths,
  all full-wall, channel, gap and tuning-state bounds.       (H4)
These tests use U_Dnew,U_Bnew and their true conormals. They cannot
be checked using the old q or by defining the input class as the
set of successful outputs.

No simultaneous instance satisfying H1–H4 is exhibited here. That
failure is not fixed by taking theta arbitrarily small. If several
microsteps are used, their cumulative progress must reach the fixed
half-factor and all intermediate versions of H1–H4 must be paid.
No such finite macrostep is supplied.

## The next useful estimate

The sharp remaining target-price task is to bound the actual source
coefficients in P34, or the actual finite Gram price in P29, in a
control norm that also pays H1–H4 on the SAME design. The restricted
adjoint is P31; the scalar near-annihilator has already been accounted
for and is not the remaining first-order obstruction.

The newly received sub66 RUNGE_PRICE_ADVICE sharpens the norm issue:
finite Sobolev controls do not pay R18's fixed-radius balanced profile
ball. Its proposed quantitative dual estimate in that physical norm,
with half-error slack and explicit dependence on current widths,
is still unproved here. The present exact Hilbert formula is a
diagnostic and cannot replace that estimate. Existing R2B31 remains
AUTHOR; its finite-Sobolev bound is not imported as a predecessor.

Relative target extension S5 and qualitative density alone cannot
supply that estimate (P§9 gives an explicit abstract countertest).
This is method incompleteness, not nonexistence of a legal correction
or of an exact CB counterpair. The old fixed-B/stationary-housing
diagnostic concerns exact endpoints and does not refute this first
finite target approximation.

<!-- END RESULT.md -->


<!-- BEGIN SELF_AUDIT.md -->
# Self-audit and scope

AUTHOR self-audit only. No independent or native acceptance.

- Original data: k,d fixed before geometry; coefficient-one p unchanged.
  All fields are complete physical outgoing solutions. FF4 includes
  every real observation direction, with full complex values.
- Controls: the class permits ordinary real normal motion on BOTH
  complete walls. Outer derivative uses q_B, not Q=partial_N U_D.
  The price witness uses a smaller supported subspace only to prove
  an upper bound; this is not a permanently frozen-wall iteration.
- Phase: r is real with zero physical-area mean on a protected annulus.
  Its normalized direction is i E_D(r/bar q_D)/4 in the residual,
  realized by the opposite physical U_D sign. The full N37 compensator
  is required. A36 by itself does not physically realize r.
- Scalar: Pi=gamma||F_R||² is retained. The projection uses real alpha,
  and the leftover alpha Z_0 is counted. No new physical incidence,
  free source or preparatory O(t) error has been inserted.
- Observations: X and Y+ are fixed before scalar seed eligibility.
  Their old-norm comparison is one-way and priced by C_cmp. No reverse
  Cauchy continuation or old complex-norm success is asserted.
- Domains: the exterior annuli are outside the containing ball. No
  field is continued through a new material. The old target W is
  used only on its accepted G_C during the finite-design limit proof.
- Seed: accepted full same-root aperture measures, three moments,
  complement, load and Gram are all retained. The h-limit is an
  analytical device only; every stated seed estimate is at positive h.
- Endpoint adjoint: the singular incoming feedback and all endpoint
  distributions are explicitly retained in P23–P27. A filled-housing
  adjoint without those terms would be incorrect.
- Zero cases: general e=0 has Z=0 and price zero. For the actual
  fixed finite source family e_*>0 is proved using g and the complete
  thin-layer inequality. The corrected Z_* is nonzero by the
  quadratic projection estimate; not by assertion.
- Price: the Hilbert norm is only a finite-order profile price.
  The smooth feasible infimum equals it by strict slack/density;
  nonsmooth minimizers are never declared C∞ physical graphs.
- Gram: complete X inner products include all field and FF4 data.
  Finite dictionaries do not replace the observation by finite samples.
  No lower eigenvalue or numerical budget is claimed.
- Relative domain: L_m is finite for fixed m. It explicitly contains
  1/e_* and need not be stable across designs or new states.
- Physical closure: neither N37's unspecified sequence nor R18's
  order loss is converted into a fixed-amplitude, same-class update.
  The three R18 error terms, actual amplitude B_r, ordinary/phase
  mixed terms, geometry, and endpoint reserves remain in H1–H4.
- Geometry: no proof of escaping a fixed-B no-root neighborhood is
  imposed as a prerequisite for a single half-step. Conversely the
  supported linear certificate is not claimed to have an exact endpoint.
- Countertest: the diagonal scalar operator example refutes only an
  abstract density-plus-extension inference. It is not a physical
  counterexample or an impossibility result.
- Verification: no fact_submit, Goal mutation, new actor, mathematical
  computation, shared-parameter edit, protected draft edit, or external
  publication occurred. Main retains the sole consumer gate decision.

Unresolved audit items are substantive: actual price versus H1–H4,
a paid profile regularity norm for the selected controls, complete
physical implementation and first reentry. These are not hidden
premises of the mathematical target-price proposition.


<!-- END SELF_AUDIT.md -->


<!-- BEGIN SOURCE_READINGS.md -->
# Source reading scope

Execution backend PHAROS; stage11n round49. This is a reading record,
not a correctness opinion about unread sources.

## Steering and memory

Read current TASK.md; pinned PHAROS_LONG_TERM_TASK.md at commit-directory
dc4f365a51aa19b283172bfefb050ddf2ba50858; MATHEMATICAL_DIAGNOSTICS.md;
READING_LEDGER.json; SOURCE_INDEX.md as an index; current
expert_guidance/GUIDANCE.md and the evolving activation INTERFACE.md.
Also read the complete GEOMETRY_H_ADVICE.md, advice only.
After the draft, read the complete new RUNGE_PRICE_ADVICE.md from
sub66. Its primary-paper readings are not claimed as my own. Its
Sobolev-to-fixed-radius-profile warning is retained in RESULT and
the first-unpaid-arrow record; no R2B31 result is imported.
Recovered own most recent local notes/events and searched global
findings and facts using native tools. No other worker's local memory
was read. No project/global store was recursively scanned.

Applied query-memory, obtain-immediate-conclusions, direct-proving and
construct-counterexamples as mathematical procedures. No external
theorem was imported in this proof, so no new external_refs are asserted.
The new target argument does not invoke Rüland–Salo as a black box;
the exact restricted-adjoint estimate remains unproved.

## Native accepted objects freshly fetched this round

All five named native objects were retrieved with fact_get(with_proof=true)
using the worker's project-pinned default. Historical AUTHOR labels
inside their accepted statement/proof bytes do not undo native status.
Copies under sources/ are for precise local reference and do not edit
the native graph.

- 3079f11ab880c409: complete current statement and complete proof read.
  Used for the exact flux scalar, true incoming adjoint, and trace
  range closure. The radiative polarization and exterior consumer
  are derived inside P.
- be009316fe50f7a8: complete current statement and proof §§1–9 read
  this round. Used at its same-root, complete-complement/aperture and
  finite-design scope. No uniform changing-design constants inferred.
- 0344a2af43a272ae: complete current statement and proof §§1–9 read
  in chunks; missing truncated §6–8 portions separately read. Used
  for the actual exposed same-body source and full kernel/transfer.
- 91c17995419db195: complete current statement and complete carrying
  repaired proof §§1–9 read this round, including the actual layer,
  commutator, mixed-phase, observation and nonlinear remainder steps.
  The appended historical C127 source was retrieved but only its
  initial statement/forward portions were reread. Prior own N48
  records distinguish this repair from the old rejected proof. Used
  only at its fixed-body normalized realization scope, not as a
  uniform prescribed-amplitude estimate for H.
- aa9b6ba2ea9d515f: complete current statement read; proof retrieved,
  not reread as a new proof this round. Used only to list its actual
  three error terms and output-order limitation in the unpaid H
  ledger. It is not a predecessor of the target-price proof.

## Prior author objects

Read own N46 complete S and P§§1–3 plus the beginning of its scalar
preparation section. Its limiting-response and endpoint-adjoint ideas
are reconstructed inside P§§5–6, not cited as accepted conclusions.
The old R2B33 preparation and old full-collar claim are not used.

A42 source and N48 were recalled at the assigned packet/audit scope;
the new proof does not reuse their conclusions as premises. No second
whole N48 audit was performed. R35 retuned, R36 retuned carrier and
R37 fixed-knob candidates are not pasted into this unretuned map.
No sibling geometry or reentry candidate is a mathematical predecessor.

## Search outcomes and exact novelty boundary

Native fact_search before this proof returned the seed, A36 and related
accepted modules, but no accepted original-residual quadratic projection
or same-family quantitative affordability result. Global memory recalled
N46/N47/N48, the old target-tail failure, and current geometry/reentry
plans. These were awareness, not proof bricks.

The new result remains AUTHOR_UNVERIFIED. Its novelty is the original
target with no preparatory error, the far-field-only denominator
estimate, and its exterior strong/fixed-design price consumer.
It does not establish the unpriced h/design/regularity joint budget.

<!-- END SOURCE_READINGS.md -->
