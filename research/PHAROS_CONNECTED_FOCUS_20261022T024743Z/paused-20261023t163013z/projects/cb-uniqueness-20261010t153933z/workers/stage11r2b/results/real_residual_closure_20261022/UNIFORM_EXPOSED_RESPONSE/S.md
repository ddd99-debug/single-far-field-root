# R39 — Uniform local physical response on one exposed finite design

execution_backend: PHAROS. Worker stage11r2b.
Status: AUTHOR_RESEARCH / UNVERIFIED. This is one whole proposed result.
It is not a fact and no verification is requested or performed.

## Fixed physical family and independent inputs

Fix the original k>0, d in S², and p(x)=exp(ik d·x) with coefficient one.
Here a legal CB material is a nonempty bounded path-connected open set
with compact connected embedded one-sided C-infinity complete boundary
and connected own exterior G_D=R³\closure(D).
Freeze ONE entire finite design from accepted 0344a2af43a272ae, with its
accepted be009316fe50f7a8 construction: housing solid torus C, enclosing
solid torus B, all m channels and routes, one cavity and its THREE modes,
six real tuning profiles, target A_m, and the actual roots u_h.
For each sufficiently small POSITIVE h let D_h be that legal CB material.
Its original six knobs remain exactly u_h during every deformation below.
Let delta_gap>0 be its fixed housing-to-outer-wall separation.
Write t_h=h³ exp(-mu/h), where mu² is the unit-disk ground eigenvalue.
The integer m denotes the entire frozen finite design, not just its row count.

Choose a real analytic geometric chart X_0:V -> boundary C containing
the exposed limiting transverse zero in 0344, and nested compact source
patches in V. They and a larger fixed ambient collar N are separated
from every mouth, rounding, route, cavity and tuning support. On N the
actual boundary equals boundary C for all small h. Fix the normal extension
Phi_f=Id+V_f supported in N. Set C_f=Phi_f(C), D_(h,f)=Phi_f(D_h), and
X_f=X_0+f^# nu_C, where f^#=f composed X_0. All supports and cutoffs
are selected before h; their images lie inside |x|<44/k and inside B.

Let 1<s<v, rho>0, rho_r>0 and M>=0 be independent input data.
For a function a in d real variables put

  |a|_(s,r)=sum_alpha r^|alpha|/(|alpha|!)^s
                                         ||partial^alpha a||_infinity.

Vector and matrix norms sum over every component. Functions with compact
support are extended by zero with their full smooth jets. The independent
base class is

  B_delta={f real smooth: supp f^# subset S,
                                  |f^#|_(s,rho;V)<=delta},

where S is a fixed compact subset of the exposed chart with interior
containing the later phase support and a positive reserve. Delta>0 is
chosen from the declared data, independently of h and of any output.

For D_(h,f) let U_(h,f)=p+s_(h,f) be its ACTUAL complete sound-soft field,
q_(h,f)=partial_nu U_(h,f), E_(h,f) its complete outgoing Dirichlet solver,
and Lambda_(h,f)=partial_nu E_(h,f), with nu pointing from material into fluid.
No component of the wall, fluid, complement, load or radiation is removed.

The MASTER observations are fixed:

  A={50/k<|x|<52/k},       A_plus={46/k<|x|<54/k},
  ||z||_X²=||z||_H²(A)²+||F_z||_H²(S²)²,
  ||z||_Yplus²=||z||_H²(A_plus)²+||F_z||_H²(S²)².

Here F_z is the entire complex FF4, with outgoing asymptotic
z(r omega)=exp(ikr)F_z(omega)/(4 pi r)+O(r^-2).
The complete weak sphere is S_(45/k); its full DtN is retained.
All estimates below hold in Yplus and hence in X.

## Proposed uniform-input proposition

There exist h_0>0, delta>0, fixed positive local widths and finite
constants, depending on the frozen design m and the declared independent
data but NOT on 0<h<h_0, f in B_delta, frequency or requested error,
with the following joint properties.

1. ACTUAL q AND PHYSICAL AREA. The real maps
Q_(h,f)=(Re q_(h,f),Im q_(h,f)) composed X_f have a common image disk
W_plus around zero, a smaller disk W compactly contained in W_plus,
uniformly positive derivative singular values, and actual inverse maps
Z_(h,f):W_plus -> V. They and q_(h,f), X_f composed Z_(h,f), metric,
inverse metric, physical area density

  x_(h,f)=X_f composed Z_(h,f),
  mu_(h,f)=sqrt(det(DX_f^T DX_f)(Z_(h,f))) |det DZ_(h,f)|

have SAME-ORDER Gevrey-s bounds at specified positive widths.
In particular 0<mu_min<=mu_(h,f)<=mu_max, with uniform reciprocal bounds.
The zero is the zero of the original physical field and can move.

Fix 0<a<a_0<a_1<b_1<b_0<b within W and the annulus
A_1={a_1<=|w|<=b_1}, whose physical preimages fit strictly inside S.
Choose once a positive h_ref<h_0 and the ACTUAL reference density
mu_ref=mu_(h_ref,0). One common profile ball is

  R_M={rhat real: supp rhat subset A_1,
          |rhat|_(s,rho_r;W_plus)<=M, integral mu_ref rhat dw=0}.

The physical profile is exactly

  r_(h,f)(x_(h,f)(w))=mu_ref(w) rhat(w)/mu_(h,f)(w).

It has uniform local Gevrey bounds and EXACT actual surface mean zero.
Alternatively one may use the actual mu_(h,0) separately at each h;
the same uniform constants apply. No profile is a prescribed replacement q.

2. COMPLETE LOCALIZED OPERATORS. For every fixed positive input width r_b,
and trace b supported in a prescribed exposed patch inside N, the complete
physical solution and DtN satisfy

  ||E_(h,f)b||_H¹(N_inner)+||E_(h,f)b||_Yplus
                                           <=C_E ||b^#||_H^(1/2),
  |(Lambda_(h,f)b) composed X_f|_(s,r_Lambda)
       <=C_Lambda ( |b composed X_f|_(s,r_b)
                                      +||b^#||_H^(1/2) ).

Here the trace norm is in the fixed exposed atlas with zero extension,
N_inner is the fixed smaller fluid collar pulled to reference coordinates,
and r_Lambda>0 is chosen independently of h. The output patch may contain
the entire phase support. The solver is the full physical solver;
only its input and the stated boundary output are localized.

More strongly, on fixed nested exposed patches there is an EXACT identity

  Lambda_(h,f)=Lambda_(C_f)+S_(h,f)

between localized kernels, with physical area in both operators.
The auxiliary Lambda_(C_f) is the full outgoing housing DtN.
The correction S_(h,f) is the response of the COMPLETE D_(h,f),
not a finite-rank replacement, and its kernel in reference source and
output coordinates obeys, for all multi-indices alpha,beta,

  |partial_x^alpha partial_y^beta S_(h,f)(x,y)|
    <=A_S B_out^|alpha| B_in^|beta|
                                 (|alpha|!)^s (|beta|!)^s.

Thus all required finite local symbol/remainder/radiative bounds are
uniform. This claim concerns actual source derivatives, separately
from the shape derivatives in part 4.

3. FULL-OBSERVER SOURCE KERNEL. Let
K_(h,f)(y)=(P_(h,f)(·,X_f(y)), T_(h,f)(·,X_f(y))) denote the physical
Poisson and FF4 kernels, regarded as a Yplus-valued pair. Then

  ||partial_y^alpha K_(h,f)(y)||_Yplus
                           <=A_K B_K^|alpha| (|alpha|!)^s.

The kernel is with respect to physical dS, not coordinate area.
Composition into the ACTUAL q coordinates, and multiplication by
mu_(h,f), mu_ref, q, 1/q or 1/conj(q) on their protected annuli, have
uniform SAME-ORDER bounds at positive source widths. This is a
Banach-valued bound for the ENTIRE complex observations and all angles.
It is not inferred from finite C³ shape regularity or a finite symbol
expansion. No relation between this source width and rho_r is asserted.

4. ACTUAL FINITE RESPONSE LEDGER. Normal heights u supported on the phase
patch, based at ANY D_(h,f), have an h-independent C¹ Taylor radius r_T.
The exact observation map
O_(h,f)(u)=U_(D_(h,f)[u])-U_(h,f)
has uniform first, second and third derivatives into Yplus, and

  ||O(u)-DO(0)u-(1/2)D²O(0)[u,u]||_Yplus
                                            <=C_T ||u||_C¹³.

The full six knobs stay fixed. The real Schur matrix is allowed to vary.
All load, receiver, Gram, complement and mixed derivative terms remain.

In particular the finite physical construction of accepted
aa9b6ba2ea9d515f (R18) can be carried out on these independent balls,
with constants UNIFORM in small h at this one design. There are a
single finite real q-covector list kappa_j, lambda>=1, c>0, N_0 and
finite C_1,C_2,C_3,C_G, with positive output width rho_plus, such that,
for either sign sigma and every sufficiently small prescribed epsilon,

  phi_j=kappa_j·(Re q_(h,f),Im q_(h,f)),
  H_N^sigma=sum_j a_j^sigma cos(N phi_j),
  G_N^sigma=Hcurv (H_N^sigma)²
       +2H_N^sigma Re[Lambda_(h,f)(q_(h,f)H_N^sigma)/q_(h,f)],
  N=ceil((max(1,2/c) log(1/epsilon))^s),
  tau=sqrt(epsilon N),
  u=tau H_N^sigma+(tau²/2)G_N^sigma

are real, supported, and physically legal, and

 ||O(u)/epsilon-sigma(i/4)E_(h,f)[r_(h,f)/conj(q_(h,f))]||_Yplus
 <= C_1 sqrt(lambda)epsilon^-1/2 N^1/2 exp(-c N^(1/s))
        +C_2 lambda/N+C_3 lambda^(3/2)epsilon^1/2 N^(13/2).       (R)

The finite amplitudes a_j^sigma are those constructed from the actual
metric, physical mean and phase current; their construction is in P.
Here Hcurv=div_(boundary D_(h,f)) nu is the physical mean-curvature trace.
For each fixed alpha in (0,1/2), after one common epsilon threshold,

  |u composed X_f|_(v,rho_plus)<=C_G lambda epsilon^alpha.

There are also positive common widths and constants for the displacement
vector and its regraph over boundary C, including the bound for the
increment from f. These are output statements at v>s; they are NOT
same-class reentry. The constants, frequency gaps and epsilon threshold
are selected before h, f, rhat, sign and epsilon within the declared family.

## Scope and the exact uncancelled term

This does NOT assert that Lambda_(h,f), applied to arbitrary complete-wall
traces, has a uniform local bound. For a general zero-wall forcing F,
with complete lifts w_j and Schur matrix Z=t_h² M, its resonant local term is

  (w|N/t_h) M^-1 (F(w)/t_h).

For exposed supported forcing F(w)=O(t_h); for an unrestricted cavity
forcing it need only be O(1), leaving a possible t_h^-1 amplification.
The large global cavity field is retained even for the successful local
class: its bound is generally O(t_h^-1), not O(1).

Arbitrary remote inner motion changes the local lift factors and the
normalized Schur matrix; no uniform estimate for that enlarged family
is established here. Full ordinary inner/outer motion remains allowed
in the overall H problem and retains its separate unpaid costs.
This local proposition cannot be imposed as an endless fixed-housing
iteration class or as an exact-endpoint corridor.

There is no bound uniform in m, no actual-target inverse or price,
no selected residual/correction-threshold comparison, no first reentry,
no H fixed-fraction decrease and no exact distinct equal-FF4 pair.
Every physical body uses h>0; varying h here is only a family estimate.

Accepted inputs, at their stated scopes:
edd0edcc980e8fcc, aa9b6ba2ea9d515f, 0344a2af43a272ae,
be009316fe50f7a8, 9c6765dbbdd8695f and edce6d1507222d53.
The author R37 and R38 packets are unchanged and are not predecessors.
