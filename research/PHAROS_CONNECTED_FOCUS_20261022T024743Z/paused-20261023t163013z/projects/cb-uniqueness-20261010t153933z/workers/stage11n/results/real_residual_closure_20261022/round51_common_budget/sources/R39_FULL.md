# Complete R39 uniform exposed-response candidate

AUTHOR_RESEARCH / UNVERIFIED. No native gate authorized or invoked.
One complete supported-input proposition; H and the original pair remain open.

<!-- BEGIN S.md -->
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

<!-- END S.md -->

<!-- BEGIN P.md -->
# R39 — Complete internal proof of the uniform exposed response candidate

AUTHOR_RESEARCH / UNVERIFIED. Execution backend PHAROS.
This is one argument for S.md. Its internal steps are not separate facts.
No native gate, external publication, actor dispatch or computation is used.
All constants below may depend on the frozen finite design m. None depends
on its small positive h. The original six knobs are fixed at u_h.

## 1. Accepted physical entrance, the arbitrary enclosing sphere, and notation

Accepted be009316fe50f7a8 P4 permits any ONE fixed enclosing sphere.
Choose radius R=45/k. All material, routes and local supports lie below
44/k. The physical outgoing lifts and Schur matrix do not depend on this
choice: restriction and outgoing extension across a source-free annulus
preserve their equations, moment normalization and weak identities.
Equivalently the accepted P4 complement proof applies at this R verbatim;
its exterior zero-mode limit and compactness argument use no prescribed R.
No root or physical source is changed.

On the reference zero-material space V_h in H¹(B_R), let ell_j be the
three fixed real cavity moments, and W_h their common kernel. We use the
bilinear symmetric outgoing form B_h, with the complete sphere operator
T_R. All energy identities insert conjugation explicitly. The accepted
lifts w_j^0 have moments ell_i(w_j^0)=delta_ij and are B_h^0-orthogonal
to W_h at the actual u_h. Write w^0 for their three-column map,
Z^0_ij=B_h^0(w_i^0,w_j^0), M^0=t_h^-2 Z^0.

The accepted SAME-ROOT inputs, from be009 P4–P8 and R35
edd0edcc980e8fcc P1, are

  ||Q_h^0||<=Q_0,  Q_h^0=(B_h^0|W_h)^-1,
  ||w^0||_(C³ -> H¹(B_R))<=W_0,
  ||w^0||_(C³ -> H¹(N))<=L_0 t_h,
  ||gamma_R w^0||_(C³ -> H^(1/2)(S_R))<=T_0 t_h,
  M^0=A_m-ik Ghat_h^0,
  Ghat_h^0>=g_m I/2,  ||M^0||<=M_0.                         (1.1)

C³ in operator domains means the three-dimensional coefficient space,
not a differentiability index. Column norms can be bounded by the
square root of three times the largest column norm. All constants in
(1.1) are fixed-design constants. In particular R_0=2/(k g_m) bounds
||(M^0)^-1||.

The local small factor in (1.1) is not a consequence of distant weak
convergence. The accepted complete aperture measure
t_h^-1 Tr w_j^0 dS has bounded total variation and is supported in the
actual small mouth caps. Its exact housing Poisson representation,
t_h^-1 w_j^0(x)=integral P_y^C(x) dmu_hj(y), and the off-diagonal
complete Green regularity of accepted 9c6765dbbdd8695f P.I.2 give the
H¹(N) and fixed-sphere trace bounds. N is separated from all the caps.
This is exactly the mechanism proved in accepted R35 P1.5. Neither
an absolute small error divided by t_h nor the leading tube mode is
being substituted for that input.

The fixed analytic chart X_0 can be an ordinary torus chart, after a
constant real invertible linear change and a restriction. Accepted
0344a2af43a272ae P7–P8 gives a limiting actual finite-source conormal
q_ext on this patch, a transverse zero and the same-root convergence

  ||q_(h,0)-q_ext||_C¹ <= R_q(h),   R_q(h)->0.                (1.2)

Only the fixed-design modulus and the positive limiting derivative
margin are used. No rate in h or in m is assumed. All three coefficients
and the complete background occur in (1.2).

## 2. Fixed knobs and a complete localized resolvent

We first work with arbitrary smooth AMBIENT vector displacements V
supported in a slightly smaller part of N, small in C¹. The normal
graphs in S are a subset of this class. The old tuning map is identity
on N and disjoint from V, so its composition with Id+V is exactly the
sum of the two displacements in reference coordinates. Complexify V
only in coefficients on that real reference space.

The pulled coefficients are J=det DTheta and
A=J DTheta^-1 DTheta^-T. The inverse matrix series converges when its
C¹ displacement norm is small. Thus the forms are holomorphic in a
complex C¹ ball. Their difference satisfies

 |(B(V)-B^0)(z_1,z_2)|
        <=C_B ||V||_C¹ ||z_1||_H¹(N)||z_2||_H¹(N).          (2.1)

The constant C_B is a finite bound from the matrix series on an
initial ball, the fixed k and collar. There are no h-dependent charts
near a mouth in (2.1). Choose a preliminary radius r such that
Q_0 C_B r<=1/2. Then the ENTIRE complement has inverse Q(V) with
||Q(V)||<=2Q_0=:Q. The normalized lifts w(V) satisfy exactly

 B(V)(w_j-w_j^0,z)=-(B(V)-B^0)(w_j^0,z),   z in W_h,
 ||w-w^0||_H¹(B_R)<=Q C_B L_0 t_h ||V||_C¹.                (2.2)

Set L=L_0(1+Q C_B r); then ||w||_H¹(N)<=L t_h. There is no
claim that w/t_h is bounded in the cavity. Symmetry and fixed moments
give the exact TWO-SIDED identity

 Z_ij(V)-Z_ij^0=(B(V)-B^0)(w_i(V),w_j^0),
 ||M(V)-M^0||<=C_B L L_0 ||V||_C¹,  M=t_h^-2 Z.             (2.3)

Choose r smaller, still independently of h, so that
R_0 C_B L L_0 r<=1/2. The FINITE normalized matrix therefore has a
holomorphic inverse R_M=M^-1 with ||R_M||<=2R_0=:R_Mcap on the
complex ball. The large full inverse was never used in this Neumann
test. The real part Re M varies with V.

For real V, the full original load/radiation identities of be009 P5
and R35 P6 continue to hold. To check them directly, moment decomposition
gives B(w_j,z)=sum_i Z_ij ell_i(z). The corresponding physical source is
sum_i Z_ij sigma_i in the moved cavity, with the actual transported
densities sigma_i. Imaginary energy on the complete sphere gives

 Z=Re Z-ik F_lift^* F_lift,   Z^T=Z.                       (2.4)

Here the star is the integral over ALL S² and includes every cross
term. Applying the fixed sphere trace map to (2.2) proves
||F_lift(V)/t_h-F_lift(0)/t_h||_L²<=C_F ||V||_C¹.
If necessary choose r so that
(2F_0+C_F r)C_F r<=g_m/4, where F_0 bounds the baseline normalized
far fields. Then the full Gram is >=g_m I/4 throughout the real ball.
This supplies a separate physical check on the normalized inverse.
It does not impose Re M=A_m or retune anything.

Here is the precise restricted full-inverse estimate. A local weak
source F is a continuous functional on the ambient H¹ restrictions,
supported in N, with

       |F(z)|<=a ||z||_H¹(N).                             (2.5)

Let v_F=Q(F|W_h), beta_F=(F(w_1),F(w_2),F(w_3))^T.
The exact complete solution is

       R_h(V)F=v_F+w Z^-1 beta_F.                         (2.6)

Indeed B(v_F,z)=F(z)-sum_i beta_F,i ell_i(z), while the second
term has the opposite moment source. ALL sources cancel to F.
Its full boundary is zero and its sphere condition is outgoing.
Thus (2.6) is the true full weak inverse on this source, not a
three-dimensional effective problem. From (2.5),

 ||v_F||_H¹<=Q a,       |beta_F|<=L t_h a,
 ||R_h(V)F||_H¹(N)<=C_loc a,   C_loc=Q+L² R_Mcap.            (2.7)

The global bound is only Q a+W R_Mcap L a/t_h, where
W=W_0+Q C_B L_0 r. This retains the large cavity response.

For a sphere load F_a(z)=<a,gamma_R z>, a in H^(-1/2)(S_R), put
T=T_0+C_tr Q C_B L_0 r, with C_tr the fixed sphere trace norm.
Then |F_a(w)|<=T t_h ||a||, and the same calculation gives

 ||R_h(V)F_a||_H¹(N)
        <=C_plane ||a||,  C_plane=Q C_tr+L R_Mcap T.         (2.8)

The original incident datum is a_p=partial_r p-T_R p, with fixed
norm L_p. Equations (2.6),(2.8) give the ACTUAL total field:
its cavity sources cancel, the sphere load is that of precisely p,
and exterior uniqueness identifies it everywhere with U_(h,V).
No free moment or illumination was chosen. In particular

              ||U_(h,V)||_H¹(N)<=C_plane L_p.              (2.9)

These maps, including the restriction in (2.9), are bounded
holomorphic maps on a smaller complex C¹ ball: v_F, w/t_h restricted
to N, beta_F/t_h and M^-1 have the displayed bounds there.
Cauchy's formula on polydiscs inside this ball supplies each finite
mixed shape derivative, with constants j! times powers of its
reciprocal radius. This says nothing by itself about source derivatives.

## 3. Paying the master exterior observer

For an outgoing solution homogeneous outside S_R, with trace a,
Green representation outside S_R uses a and T_R a. For x in A_plus,
all derivatives in x through order two of Phi_k(x-y) and its y-normal
derivative, y in S_R, have uniformly bounded H^(1/2) or H^(-1/2)
pairing norms because |x-y|>=1/k. The FF4 kernel is exp(-ik omega·y)
and its normal derivative. All angular derivatives through two are
bounded on the complete S². Integrate these squared bounds over the
fixed annulus and the full sphere. This proves

 ||(E_R a,F_(E_R a))||_Yplus<=C_obs ||a||_H^(1/2)(S_R),      (3.1)

with a finite C_obs depending only on k,R, the fixed gaps and T_R.
This construction uses all sphere harmonics. It takes no inward
continuation and makes no conversion of C⁰ far-field control into H².

For local sources (2.5), v_F is outgoing and homogeneous outside
the support and cavity moment sources, all below 44/k. Applying
(3.1) to (2.6) gives

 ||R_h(V)F||_Yplus<=C_ext a,
 C_ext=C_obs(C_tr Q+T R_Mcap L).                           (3.2)

For the physical total field with sphere datum a_p, the exterior
scattered trace is gamma_R U-p. Equations (2.6),(2.8) therefore also
bound its observer by
C_obs(C_tr Q C_tr L_p+T R_Mcap T L_p+||p||_H^(1/2)).
Only this fixed affine bound is needed for Cauchy derivatives of
the original-plane observation. Differences are outgoing.

Neither (3.1) nor (3.2) uses a bound on the full cavity H¹ norm of
the resonant term. The normalization is evaluated at the actual
sphere receiver, where the second t_h factor is present.

## 4. The local factorial estimate, with its actual finite entrance

We specify the derivative budget rather than infer it from the C¹
shape map. Write f^#=f composed X_0. In the fluid collar use

 F_f(z,t)=X_0(z)+(t+f^#(z))nu_C(z),       t>=0.               (4.1)

The normal cutoff of the ambient extension is exactly one here;
its arbitrary smooth transition lies outside the factorial argument.
For the independent Gevrey ball the Jacobian columns are
partial_a X_0+(t+f^#)partial_a nu_C+(partial_a f^#)nu_C and nu_C.
Set r_a=min(rho/4,r_ref), r_c=r_a/2, where r_ref pays the analytic
reference chart and its inverse. The summed norm is an algebra:
the weighted Leibniz coefficient is at most
binom(n,j)^(1-s)<=1. For derivative loss define

 D_l(s,theta)=sup_(n>=0) theta^n ((n+l)!/n!)^s <infinity.
 |D^l a|_(s,theta r)<=r^-l D_l(s,theta)|a|_(s,r).            (4.2)

With M_0=|J_0^-1|_(s,r_a), M_J=|J_0|_(s,r_a) and a bound M_nu
for nu_C and its first tangential derivatives, impose

 delta M_0 M_nu[2+2rho^-1 D_1(s,r_a/rho)]<=1/2.              (4.3)

The exact Neumann series gives |J_f^-1|<=2M_0 and
|J_f|<=M_J+1/(2M_0). The coefficients of

 L_f u=a^{ij}partial_ij u+b^j partial_j u+k²u,
 a=J_f^-1 J_f^-T, b^j=j_f^-1 partial_i(j_f a^{ij})           (4.4)

therefore have derivative bounds H A^n(n!)^s and common ellipticity
lambda_0,Lambda_0>0. For explicit allowable choices put
V_J=2M_0, W_J=M_J+1/(2M_0), J_b=6W_J³, I_b=6V_J³,
C_der=r_a^-1 D_1(s,1/2), and take

 H=1+k²+2V_J²+6I_b C_der J_b V_J²,
 A=max(1,r_c^-1), lambda_0=W_J^-2, Lambda_0=4M_0².           (4.5)

All normal derivatives of these coefficients are included.

For clarity the LOCAL result proved inside accepted R18
aa9b6ba2ea9d515f P2–P3 has the following inputs: coefficients (4.5),
fixed half-ball margins, zero flat trace, an actual H¹ entrance on a
larger half ball, and a forcing pair
||D^alpha F||_L²<=J A_F^|alpha|(|alpha|!)^s.
It needs no global inverse hypothesis once that entrance is supplied.
We give its carrying recurrence to specify the present specialization.

Choose R_ell<=1, smaller than the fixed chart/collar gaps, such that
lambda_0^-1(3E_1 R_ell+2E_b R_ell+4k² R_ell²)<=1/4,
E_1=3HA, E_b=3H. Freezing the principal matrix, odd extension at
zero Dirichlet trace, Fourier H² bounds, and a cutoff give

 ||D²u||_(B_r^+)<=C_D[||L_f u||_(B_(r+d)^+)
              +d^-1||Du||_(B_(r+d)^+)+d^-2||u||_(B_(r+d)^+)], (4.6)

where C_D=10^6(1+lambda_0^-1)(1+Lambda_0+E_b+k²)(1+C_chi)²
is sufficient. This is a LOCAL estimate; its H¹ entrance is on
the fixed larger collar only. The initial H² bound is
E<=C_st(local H¹ norm+||F||_L²), with
C_st a fixed multiple of C_D(1+R_ell^-2).

Tangential differentiation of order n keeps zero trace. The commutator
contains every coefficient term
binom(alpha,beta)D^beta c_gamma D^(alpha-beta+gamma)u.
Using the moving cutoff gap (R_ell-r)/(n+1), the normalized derivative
maxima N_n of R18 (32) obey

 N_n<=C_5[J R_ell²(A_F R_ell)^n+N_(n-1)+N_(n-2)
                    +sum_(i=1)^(n+2)(A R_ell)^i N_(n-i)],
 C_5=10^6 C_D(1+H),   N_(-2),N_(-1),N_0<=E.                (4.7)

The factorial inequalities follow from
binom(n,j)(j!)^s((n-j-l)!)^s/(n!)^s<=1, l=0,1,2.
Set
lambda_PDE=16(1+C_5)(1+A R_ell+A_F R_ell) and
M_PDE=lambda_PDE² max(1,4C_5)(E+J).
Induction in (4.7) gives N_n<=M_PDE lambda_PDE^n.

To include all normal derivatives solve (4.4) for partial_tt u.
The divided coefficients have a pair (H_N,A_N), obtained by the
algebra/reciprocal/composition rules below, and the forcing F/a^{33}
has a pair (J_G,A_G), with J_G<=C_N J. Differentiate that identity,
induct first on total order then on the number of normal indices.
For total n and j normal derivatives, choose

 B=max(1,2lambda_PDE/R_ell,2A_N,A_G),
 tau_N=max(2,80H_N), H_U=max(M_PDE,4J_G,E).

The coefficient sum divided by H_U B^n(n!)^s tau_N^j is at most
(10H_N/tau_N)sum_l(A_N/B)^l<=1/4, and the forcing at most 1/4.
Thus every derivative, including pure normal ones, is bounded by
H_U(B tau_N)^n(n!)^s. A fixed H²-to-L-infinity half-ball estimate
then gives the derivative pair

 A_U=C_S R_ell^-3/2 H_U (B tau_N)² D_2(s,1/2),
 B_U=2B tau_N.                                             (4.8)

An enlarged numerical C_S includes the finite Sobolev derivatives.
Taking a derivative and multiplying the physical conormal coefficient
gives a pair (A_q,B_q), whose amplitude is linear in E+J and whose
growth constant is independent of E+J. These are exactly the
all-normal recurrence and dimension conventions in accepted R18,
now with the NEW local entrance, not its old global 2K_* entrance.

For later use, a derivative pair means ||D^n a||<=A_a B_a^n(n!)^s
in l¹ component norms. In d variables with m_out output components,

 |a|_(s,r)<=m_out A_a(1-B_a r)^(-d),   B_a r<1.              (4.9)

Products have pair (A_1 A_2,B_1+B_2), a derivative has pair
(A B D_1(s,1/2),2B), and real composition has the safe recipe

 Comp((A,B),(H,C))=(2A,2C(1+2BH)).                          (4.10)

The normalized Faa di Bruno coefficients are bounded by the analytic
ones since k! product(j_i!)<=n!, sum j_i=n. The scalar geometric
majorant then proves (4.10). A positive reciprocal or square root
uses its analytic scalar bound on disks with radius half its positive
lower bound. This is a formal derivative majorant, not holomorphic
continuation of a Gevrey source.

For the original conormal, (2.9) supplies in (4.8)

 E<=C_st C_pull C_plane L_p,   J=0, A_F=1.                  (4.11)

The exact zero-trace normal is
q_(h,f)(X_f(z))=sqrt(a^{33})partial_t(U_(h,f) composed F_f)(z,0).
Thus (4.8)–(4.11) prove all-order actual q bounds uniformly in h.
The global cavity amplitude was accounted for in (2.6); (4.11)
replaces its GLOBAL norm only after proving a LOCAL bound.

## 5. Complete supported Dirichlet data and the exact DtN trace

The boundary input b is supported in a fixed exposed subpatch.
A fixed local Fourier trace lift, cut off in N, has norm C_L from
the exposed H^(1/2) trace norm to H¹, uniformly for the small local
graphs. The actual metrics and Jacobians have common finite bounds.
Call this lift l_b. It vanishes near the sphere and remote wall.
When the form is written on ambient H¹(B_R), continue this nonzero-trace
lift across the fixed exposed wall with the local extension theorem.
Its norm remains controlled by the same fixed collar constants.
All test functions vanish in material, so this interior continuation
does not change the weak functional. Only its fluid restriction is
part of the physical solution.
Then

 E_(h,f)b=l_b+R_h(f)(-B_h(f)l_b).                           (5.1)

The functional -B l_b is supported in N and its norm in (2.5)
is <=C_form C_L||b^#||_H^(1/2). Equations (2.7),(3.2) prove

 ||E_(h,f)b||_H¹(N_inner)<=
      C_L(1+C_form C_loc)||b^#||_H^(1/2)=:C_E,loc||b^#||,
 ||E_(h,f)b||_Yplus<=C_ext C_form C_L||b^#||.                (5.2)

The lift is compactly supported, so it contributes no exterior observer
term. The physical solution may still be large in the cavity.

For the all-order DtN use the local NORMAL-CONSTANT lift b_0(z)=
b(X_f(z)) in (4.1). Subtract it from E_(h,f)b in the local factorial
argument. Its zero-trace forcing is exactly

 F=-sum_(a,b<=2) a^{ab}partial_ab b_0
                  -sum_(a<=2)b^a partial_a b_0-k² b_0.     (5.3)

If B_b=|b_0|_(s,r_b), set r_for=min(r_c,r_b/2) and

 C_for=H[1+2r_b^-1 D_1(s,r_for/r_b)
                           +4r_b^-2 D_2(s,r_for/r_b)].

Include the fixed collar volume factor in C_for. Then
J=C_for B_b, A_F=max(1,r_for^-1), and the finite entrance is

 E<=C_st(C_pull C_E,loc||b^#||+C_b1 B_b+C_for B_b).          (5.4)

Use (4.7)–(4.10). The EXACT conormal after subtracting this lift is

 (Lambda_(h,f)b)(X_f(z))
   =sqrt(a^{33})partial_t u(z,0)
                  +sum_(a<=2)a^{3a}/sqrt(a^{33}) partial_a b_0. (5.5)

The tangential term is retained. Equations (5.3)–(5.5) give the
positive r_Lambda and C_Lambda in S. The identical argument works
at order v>s, with separately chosen positive widths; the base
coefficient bounds at order s imply the bounds at v.

For each finite j this proof with only j+4 difference-quotient
steps also gives, on the output patch,

 ||Lambda_(h,f)b||_C^j<=T_j ||b^#||_C^(j+3).                 (5.6)

The constants depend only on the finite local coefficient jets,
(5.2) and fixed nested collar margins. The same finite proof with
Fourier trace lifts gives the corresponding Sobolev estimates.
No global C^j norm of q or Lambda on the shrinking channels is
asserted or used.

## 6. Exact housing comparison and ALL source derivatives

This section replaces any attempted use of a globally uniform C^j
DtN bound on the thin channels. C_f is an auxiliary complete solid
housing; it is not substituted for the physical body.

The fixed complete outgoing inverse for C exists by accepted
9c6765dbbdd8695f P.I.0, with no material-interior eigenvalue exclusion.
On the small exposed C¹ ball the coefficient Neumann test gives
a uniform housing inverse K_C<=2K_C0. Its global smooth atlas has
uniform finite jets of every requested finite order, from the
independent Gevrey ball and the fixed remote housing. In particular
there is no shrinking channel or h in this auxiliary inverse.

Choose an exposed patch P_0 containing the closures of all actual
phase supports, a larger patch P_1, and a fixed collar cutoff chi
equal to one on a whole neighborhood of P_1. The support of chi
is in N. Its transition region T=supp dchi is at positive distance
from P_1. Its pullback is fixed; for all f the relevant distances
have positive lower bounds. D_(h,f) and C_f have identical material
and fluid within supp chi. On the inward side there is no other
physical fluid in this collar. Thus chi times a housing exterior
solution is a well-defined H¹ function in the complete D exterior,
extended by zero outside this collar.

First prove a housing off-diagonal estimate sufficient for this
construction. Let b be supported in P_1. For any bounded linear
functional psi on H¹(T), extend it by restriction to the complete
housing H¹ space, and solve the zero-wall outgoing housing problem
B_C v_psi=psi. Its full norm is <=K_C C_res||psi||. Near P_1
the forcing vanishes, so v_psi solves a homogeneous zero-Dirichlet
equation. The local recurrence (4.7)–(4.8), including physical conormal,
gives, for all n,

 ||D_y^n(partial_nu v_psi)(X_f(y))||
                         <=A_aux B_aux^n(n!)^s ||psi||.    (6.1)

The width is independent of psi and n. Constants include K_C,
the local coefficient bounds, the separation from T, and coordinate
norms. This is a direct use of the full auxiliary inverse followed
by the local factorial recursion.

Bilinear Green reciprocity identifies the conormal in (6.1) as
the transpose of b -> (E_Cf b)|T. To verify this without assuming a
kernel estimate, choose a local trace lift l_b supported away from T.
For w=E_Cf b-l_b, symmetry gives
psi(E_Cf b)=psi(w)=B_C(v_psi,w)=-B_C(v_psi,l_b).
Integration by parts where the latter lift is supported, using
the material normal and the zero local forcing, gives
-B_C(v_psi,l_b)=integral b partial_nu v_psi dS.
All exterior Wronskians are outgoing/outgoing and cancel.

Consequently the actual physical-area housing Poisson kernel satisfies

 ||partial_y^beta P_Cf(·,X_f(y))||_H¹(T)
                      <=A_aux B_aux^|beta|(|beta|!)^s.      (6.2)

For each smooth f, the separated kernel and its derivatives exist
by accepted 9c P.I.2. Applying H¹(T) duality to those derivatives
gives (6.2), including points of T up to its separate zero wall.
Uniform bounds at the next derivative give norm continuity; hence
these are strong Banach-valued derivatives. This proof avoids placing
an observer approaching a different wall point into a pole estimate
whose global boundary norm would diverge. It also avoids demanding
analyticity of a merely smooth remote wall.

In pulled coordinates define v_y=P_Cf(·,X_f(y)) on the transition.
Its full cutoff commutator source is

 F_y(z)=integral_T A_f[
          z grad(v_y)·grad chi-v_y grad chi·grad z].         (6.3)

This formula uses both terms, the full Jacobian coefficient A_f
and the actual pullbacks. For smooth supported b, F_b is the integral
of F_y b(y) against physical dS_y. It equals -B_h(chi E_Cf b,z);
the identity follows by subtracting B_h(E_Cf b,chi z)=0.
The mass terms cancel, and no part of the moment source is in T.
It is not a prescribed independent cavity load.

Let C_chi=2||A_f||_infinity||grad chi||_infinity, enlarged for
the fixed pullback equivalences. Equations (6.2),(6.3) give

 ||partial_y^beta F_y||_(local H¹ dual)
            <=C_chi A_aux B_aux^|beta|(|beta|!)^s.           (6.4)

The support of every derivative remains in T. Define
z_y=R_h(f)F_y by the COMPLETE inverse (2.6). Equations (2.7),(3.2)
prove

 ||partial_y^beta z_y||_H¹(N_inner)
            <=C_loc C_chi A_aux B_aux^|beta|(|beta|!)^s,
 ||partial_y^beta z_y||_Yplus
            <=C_ext C_chi A_aux B_aux^|beta|(|beta|!)^s.      (6.5)

Every derivative in (6.5) is a SOURCE derivative. The operator at f
is fixed while differentiating y. The normalized moment coefficient
is F_y(w)/t_h, not an unscaled arbitrary moment. Thus no factor of
t_h^-1 was lost when the derivatives were taken.

For each actual supported smooth b there is now the EXACT identity

 E_(h,f)b=chi E_Cf b+R_h(f)F_b.                            (6.6)

Its right side has trace b on the entire physical wall and its
forcing is zero, since B(chi E_Cf b,z)=-F_b(z).
It is outgoing, so complete exterior uniqueness proves (6.6).
Outside the collar chi=0. Hence its physical Poisson/FF4 kernel
on the master observations is EXACTLY Obs(z_y). In particular

 A_K=C_ext C_chi A_aux,    B_K=B_aux                        (6.7)

are allowable amplitudes and growth constants in S, in the
reference source chart. The field and full FF4 components are both
included in (6.5); no angular directions are tested separately
or discarded. Source kernels are integrated against dS_y throughout.

On P_1 the field z_y is zero-Dirichlet and homogeneous, because
its source lies in T. Apply the local factorial recurrence once
more, now in the OUTPUT variable x, to partial_y^beta z_y.
Its entrance is the first bound in (6.5). Since the coefficients
do not depend on the source y, the growth constant in x is independent
of beta. Taking the physical normal derivative at x gives

 |partial_x^alpha partial_y^beta (partial_nu z_y)(X_f(x))|
 <=C_rec C_loc C_chi A_aux
        B_out^|alpha| B_aux^|beta| (|alpha|!)^s(|beta|!)^s.   (6.8)

All quantities are in actual boundary coordinates; multiplication by
normal or area coefficients uses (4.9)–(4.10) and fixed positive
width reductions. Choose larger constants in (6.8) to include those.
On the region where chi=1 its normal derivative is zero, so (6.6)
gives exactly

 Lambda_(h,f)b=Lambda_Cf b+integral S_(h,f)(x,y)b(y)dS_y,
 S_(h,f)(x,y)=(partial_nu z_y)(X_f(x)).                     (6.9)

This proves the asserted smooth correction kernel and ALL its mixed
source/output derivatives from a fresh PDE argument. The full physical
R_h in (6.8) includes the complete cavity, all channel/complement
modes, the full Schur matrix and every radiation coupling.
A finite-rank term occurs inside its exact formula, but its full
complement term is also present.

Incoming physical and housing maps are the complex conjugates of
the outgoing maps at real geometry. Therefore the analogous correction
and all its estimates hold for Lambda_- as well. No outgoing DtN is
declared real or Hermitian.

## 7. Actual common q image, inverse, density and mean

We must establish a common image before using an inverse majorant.
The holomorphic local field estimate in (2.9), on a smaller C¹ ball,
gives a local H¹ Lipschitz bound for the pulled fields at f and 0.
In flattened coordinates their difference solves

 L_f(u_f-u_0)=-(L_f-L_0)u_0,  (u_f-u_0)|flat=0.             (7.1)

On nested local collars the finite H⁴ estimate proved in accepted
9c P.II.2–II.3 uses only the larger collar's H¹ entrance.
Its cutoff proof, repeated locally here, gives
||u_0||_H⁴<=C from (2.9). The right side of (7.1) has H² norm
<=C||f||_C6 by the exact Leibniz expansion through three coefficient
derivatives. The same estimate and the exact transformed scalar
normal therefore give

       ||Q_(h,f)-Q_(h,0)||_C¹<=C_shape ||f||_C6,             (7.2)

with a constant independent of h. Its H¹ entrance is the localized
one from (2.9), not the global difference of size O(t_h^-1).
All shape-dependent normal factors are included. For example on a
reference zero trace q composed Phi=|D Phi^-T nu| partial_nu u.
The physical area derivative is not substituted for this scalar.

Let z_* be the limiting transverse zero of Q_ext=q_ext composed X_0,
and L_*=D Q_ext(z_*). Choose a real convex input disk of radius r_*,
with its closure in P_0, such that
||I-L_*^-1 DQ_ext||<=1/8 there. By (1.2),(7.2), first choose h_0
small and then delta small enough that throughout the independent ball

 ||I-L_*^-1 DQ_(h,f)||<=1/4,
 |L_*^-1 Q_(h,f)(z_*)|<=r_*/8.                            (7.3)

The norm conversion
||f||_C6<=delta sum_(j<=6) n_j rho^-j(j!)^s
pays this shrink. For |L_*^-1 w|<r_*/4, the map
z -> z+L_*^-1(w-Q_(h,f)(z)) is a contraction of the closed disk
into its interior. Integration of its derivative bound along segments
proves injectivity. Thus one may take, for example,

 W_plus=B_(r_*/(8||L_*^-1||))(0),
 W=B_(r_*/(16||L_*^-1||))(0),
 sigma_q=(3/4)||L_*^-1||^-1.                              (7.4)

The patches are enlarged at the start so all phase preimages, collars
and cutoff reserves lie in S and P_0. No late support enlargement
depending on a frequency is made. The common upper derivative bound
is denoted L_Q. All these constants concern the unscaled ACTUAL q;
there is no factor t_h in this chart.

Let (A_Q,B_Q) be the pair for both real components of Q from (4.11).
Set L_inv=max(1,sqrt(2)/sigma_q). Differentiating Q(Z(w))=w and
isolating DQ D^n Z, the normalized remaining jets are bounded by
the scalar series

 g=L_inv t+L_inv A_Q (B_Q g)²/(1-B_Q g).
 a_inv=min(1/4,1/[16(1+L_inv A_Q B_Q)]),
 r_inv=a_inv/(2B_Q L_inv).                               (7.5)

On |g|<=a_inv/B_Q and |t|<=r_inv the right side contracts with
derivative <=1/4. Its coefficients dominate the normalized real
jets by the factorial partition inequality in (4.10). Hence
||D^n Z||<=A_Z r_inv^-n(n!)^s, including n=0 after bounding the
fixed input disk. Set r_Z=min(r_inv/2,eta_w/4), where eta_w is the
preassigned image-edge margin. Equation (4.9) gives the actual
component-summed norm, including its factor of two for Z.

The geometry now follows by explicit finite operations. With
m_J=(2M_0)^-1 and W_J as in (4.5),

 m_J² I<=DX_f^T DX_f<=W_J² I,
 mu_min=m_J²/L_Q² <=mu_(h,f)<= W_J²/sigma_q²=mu_max.         (7.6)

Use (4.10) for X_f composed Z, the metric and its inverse, the
positive square root of its determinant, and the determinant of DZ.
Its sign is constant on this coordinate disk, so its absolute value
is that sign times the determinant polynomial. Reciprocal mu uses
the analytic scalar bound on disks of radius mu_min/2. At every
step take r<=1/(2B_result) and also a quarter of the real edge margin;
(4.9) includes every scalar entry. This proves positive uniform
widths for the physical embedding, density and inverse density.

The reference density mu_ref is obtained from ONE positive h_ref
in the already qualified small-h interval and f=0. Its constants
obey the same bounds, so it is not a freely assigned density.
For rhat in the declared independent profile ball, multiplication
by mu_ref/mu_(h,f) and composition with Q_(h,f) use (4.9)–(4.10).
Their bounds are linear in M. The exact change of variables gives

 integral_(boundary D_(h,f)) r_(h,f) dS
                   =integral_W mu_ref rhat dw=0.          (7.7)

On the protected annulus q(x_(h,f)(w))=w_1+iw_2. The scalar
reciprocals 1/(w_1 plus/minus i w_2) have analytic pair
(2/a_0,8/a_0) on slightly enlarged nonzero annuli. Products and
compositions pay every supported quotient. Zero extension uses
cutoffs inside the larger annulus; nothing is divided at the zero.

Finally compose the Yplus-valued kernel (6.7) with Z, and multiply
by the actual densities and reciprocal factors as required.
The scalar majorant proof (4.10) applies to Banach-valued outer
derivatives using the triangle inequality. Its growth constant
depends on the inner amplitude, not on the outer amplitude.
This gives one positive source width r_K and one finite K_G with

 sum_beta r_K^|beta|/(|beta|!)^s
      ||partial_w^beta K_(h,f)(Z_(h,f)(w))||_Yplus<=K_G,    (7.8)

and the analogous weighted/annular bounds. In particular every
bounded full-X dual functional has the corresponding scalar source
bound linear in its norm. This is a regularity bound only; no dual
smallness interpolation or price theorem is inferred from it.

## 8. The finite symbol/remainder allowance is paid locally

We now pay the finite symbol norms R18 actually needs, independently
of (6.8)'s all-order proof. The exact localized physical operator is
the housing operator plus the smooth correction (6.9).

For C_f choose the fixed complete housing atlas, with the local
Gevrey graph inserted. Every finite jet bound G_j^C is obtained from
the analytic reference charts, inverse-Jacobian lower bounds and

          ||D^l f^#||<=delta rho^-l(l!)^s.

The whole housing inverse is K_C; it has no h dependence. Accepted
R18 P8 proves its finite-calculus construction directly from such
finite geometry jets and a full weak inverse. Its steps before using
q coordinates require no zero of the housing conormal. We apply the
construction to C_f, then use the ACTUAL D_(h,f) q chart as a real
coordinate change on the common exposed surface.

Here is the full finite dependence, including the remainder.
With the convention D=-i partial, the single-layer principal symbol
is 1/(2|xi|_g); the integrable double layer begins at order -1.
The finite chord expansion and dyadic remainder calculation of R18
P8.3 depend on finitely many G_j^C. Patch principal inverses E_0
on this COMPLETE auxiliary housing, put R=I-E_0 S_+, and form

 E_40=sum_(j=0)^39 R^j E_0,   E_40 S_+=I-R^40.
 Lambda_Cf=P_par+R^40 Lambda_Cf,
 P_par=E_40(-I/2+C_+).                                   (8.1)

These are exact finite identities; no single-layer inverse or interior
nonresonance is assumed. R18 P8.2 gives a sufficient backward request
at a composition node of left order m_1, desired seminorm r and
truncation J:

 L=J+2r+ceil(|m_1-J|)+4,
 d(m_1,r,J)=max(r+J,r+2L).                               (8.2)

The corresponding bound is a finite product of input seminorms times
the explicitly integrable Fourier weight in that proof.
Coordinate conversion uses the exact double amplitude with
M(w,z)=integral_0^1 DF^-1(z+t(w-z))dt and determinant quotient;
for q=2r+2ceil(|m_1|)+16, J=ceil(|m_1|)+q+4, derivatives through
2J+2q+4 suffice. Uniform inverse derivatives come from (7.5).

Request the order-one seminorm 40 of E_40 and P_par, the order-minus-
forty seminorm 28 of R^40, and the J=1 principal remainder. Recursively
apply (8.2) and the coordinate rule until reaching the explicit layer
kernels and G_j^C. This is a finite, preassigned list J_req independent
of h and N. It is bounded by the declared base ball; no unknown
high-order physical solution norm is on the input list.

The kernel r_40 has a common total C28 bound. Its EXACT remainder is

       k_rem(x,y)=Lambda_(C_f),y[r_40(x,·)](y).             (8.3)

The complete housing finite DtN estimate
||Lambda_Cf b||_C^j<=T_j^C||b||_C^(j+3), proved from its full
inverse K_C and finite collars as in R18 (76), bounds this kernel
in C12. In particular (8.3) was not discarded or claimed uniformly
small. The explicit smooth layer differences
sin(k|x-y|)/|x-y|, their normal derivatives, (8.1) and (8.3)
give the same finite C12 bound for the entire auxiliary radiative
part, exactly as in R18 (88). These facts concern the complete C_f.

Add the PHYSICAL correction kernel in (6.8). It and its incoming
conjugate have uniform total C12 bounds, explicitly bounded by
A_S times the finite maximum of
B_out^a B_in^b (a!)^s(b!)^s, a+b<=12, with the finite multi-index
and coordinate factors. A compact C12 kernel gives the symbol
seminorms used below by Fourier integration in its input variable
through order eight. The actual q-coordinate conversion is paid
by (7.5),(8.2). Consequently the exact real and radiative LOCAL
operators L=(Lambda_++Lambda_-)/2 and
K=(Lambda_+-Lambda_-)/(2i) satisfy

 ell=-vartheta(xi)|xi|_g+ell_0,
 order-one seminorms: |alpha|<=1, |beta|<=3,
 order-zero seminorms for ell_0: |alpha|<=1, |beta|<=2,       (8.4)

and the physical local radiative kernel has a uniform C12 bound.
All localized separated kernels needed through order two are bounded
by (8.4), integration in xi off the diagonal, and (6.8).

This uses full physical operators on both sides of the localization.
The factors h_N in the later quadratic pairing have support in P_0.
Insert equal real cutoffs chi_0=1 on that support on both sides of
Lambda. The compressed real part is still transpose-symmetric with
respect to ACTUAL area, and the compressed radiative kernel remains
complete. The integrals with the two h_N factors are unchanged.
Thus global C^j bounds of q on remote channels are unnecessary.
The nonlocal physical effect of those channels is in S_(h,f), not
deleted by this exact localization.

The first-jet source estimates come from (6.2)–(7.8), not from
(8.1) or the finite C12 remainder. Conversely no all-order symbol
theorem has been inferred from the kernel source bounds.

## 9. Physical phase construction and the full uniform quadratic estimate

All operations in this section use actual q coordinates w=(u,v),
actual metric g and actual area mu_(h,f)(w)dw. The uniform constants
of Sections 4–8 are now fixed. No frequency or target-dependent base
class is introduced.

We spell out how accepted R18 P9's construction uses only these
local inputs. Write w=R exp(i theta), J=Im(conj(q)grad q), and set

 b_c=mu^-1 partial_theta,
 S_0=(b_c tensor b_c)/(b_c·J)+(I-J tensor J/|J|²),
 K_0=chi_phase² S_0.                                    (9.1)

Here chi_phase is a fixed Gevrey-s radial cutoff in (a,b), equal to
one on the smaller working annulus. Since J^flat=R² dtheta,
b_c·J=R²/mu>0, S_0 is positive definite and S_0 J=b_c.
The actual polar divergence
(mu R)^-1[partial_R(mu R V^R)+partial_theta(mu R V^theta)]
gives div(K_0 J)=0.

For r=r_(h,f), let F(R,theta)=mu R r=mu_ref R rhat and choose
a fixed Gevrey eta_0 supported in (a_1,b_1) with integral one.
Set
A_r(theta)=integral_(a_0)^(b_0)F(v,theta)dv,
B_r(theta)=integral_0^theta A_r(t)dt,
V^R=(mu R)^-1 integral_(a_0)^R(F(v,theta)-eta_0(v)A_r(theta))dv,
V^theta=(mu R)^-1 eta_0(R)B_r(theta), and
L_r=(V tensor J+J tensor V)/|J|²-(V·J)J tensor J/|J|⁴.
The physical mean (7.7) makes B_r periodic; the radial difference
vanishes at both support ends. Therefore these are smooth supported
fields and

                div(L_r J)=r.                           (9.2)

The pair rules (4.9)–(4.10) give a common order-s bound for S_0
and a bound C_L M, linear in M, for L_r. The reciprocal denominators
are bounded below on the protected annulus. Polar charts have fixed
positive radial margins. Integration costs interval length or one
fewer derivative. Supported Gevrey cutoffs can be chosen by the
flat exponential exp(-t^(-1/(s-1))) and the normalized transition
recipe explicitly proved in accepted R18 P9. Their finite constants
are part of the support ledger, not free uniform constants as s->1.

At the limiting exposed metric, choose on each member of a finite
subcover three constant q-covectors whose perpendicular rank-one
tensors form a basis and positively represent S_0. A square Gevrey
partition on the compact annulus patches these bases. The C¹
convergence (1.2), the uniform perturbation (7.2) and continuity of
metric/area conversion allow h_0 and delta to be chosen so the same
finite bases work for the WHOLE family: their inverse matrices have
one bound C_basis and the coefficients of S_0 have one lower
bound gamma>0. This choice can be made at the limit before choosing
h_ref; its actual mu_ref obeys the same uniform bounds.

For lambda=1+2C_basis C_L M/gamma, the coefficients for
S_0 plus/minus L_r/lambda are at least gamma/2. Their positive
square roots and the fixed partition give amplitudes a_j^sigma
such that

 sum_j (a_j^sigma)² |grad phi_j|^-1(I-e_j tensor e_j)
           =lambda K_0+sigma L_r,
 phi_j=kappa_j·w, e_j=grad phi_j/|grad phi_j|,
 div((lambda K_0+sigma L_r)J)=sigma r.                    (9.3)

Rescale the finitely many kappa_j successively so the minimum norm
of a new one exceeds twice the maximum norm of all preceding ones,
uniformly in the metric. The compensating square-root rescaling of
a_j leaves (9.3) unchanged. All doubled covectors and all signed
distinct sums then have a fixed positive lower length. Denote the
individual and mixed lower bounds kappa_min and kappa_mix.
By the pair rules,

        ||D^n a_j^sigma||<=A_a sqrt(lambda)B_a^n(n!)^s.     (9.4)

This constructs the actual phase profiles, rather than assuming a
tensor or conormal density is freely selectable.

Let H_N=sum a_j cos(N phi_j), and use the COMPLETE local compression
of Lambda=L+iK from Section 8. Multiplication operators are denoted
M_b. In q coordinates the exact phase-current operator is

 A_q H=Im(conj(q)Lambda(qH))=(C+R_rad)H,
 C=M_u L M_v-M_v L M_u,
 R_rad=M_u K M_u+M_v K M_v.                              (9.5)

Transpose is with physical area. Thus C^t=-C and

 integral b H C H dS=(1/2)integral H[M_b,C]H dS.            (9.6)

Equal cutoffs on both sides of the compressed operator make this
identity exact for supported H; no integrand involving H outside
P_0 exists. The complex observer test b may be extended within the
larger annulus.

For completeness the finite quantitative estimate proved in accepted
R18 P9, (96)–(100), uses precisely the paid list (8.4), C12 kernel
bound, metric/area C8, and positive phase gaps. Its principal
double-commutator symbol is

 p_(b,-1)=-|xi|_g^-1 grad b·(I-xihat tensor xihat)J.

The exact Fourier commutator symbol is the integral of
-[c(w,xi+eta)-c(w,xi)] b_hat(eta).
Taylor expansion for |eta|<=|xi|/2 and the C8 Fourier tail on its
complement give the order-minus-two error. Evaluating at
plus/minus N kappa and splitting at |eta|=N|kappa|/2 yields

 ||[b,C](a exp(plus/minus iN kappa·w))
   -N^-1 exp(plus/minus iN kappa·w)p_(b,-1)(w,plus/minus kappa)a||_L²
                    <=C_sym ||b||_C8||a||_C8 N^-2.        (9.7)

The radiative and separated kernel terms have the same bound by
two integrations in the nonzero input direction, using their
paid derivatives. Every distinct carrier product has a doubled
or signed-sum covector separated from zero; one more integration
on its principal term supplies its O(N^-2) bound. The two factors
1/2 are the skew identity (9.6) and the diagonal cosine average.
Combining all ordered pairs, then using (9.3), gives

 |N integral b H_N A_q H_N dS
               -(sigma/4)integral b r dS|
         <=C_quad (sum_j||a_j||_C8)² ||b||_C8/N.           (9.8)

This records the actual lower-order and radiative terms; it is not
an asymptotic principal-symbol assertion without a remainder.

The master observer change is paid as follows. For any norm-one
complex Hilbert dual functional zeta on Yplus, the full kernel
(7.8) gives a test
b_zeta(w)=zeta(K_(h,f)(x_(h,f)(w)))/conj(w_1+iw_2)
with a fixed supported extension and a common C8 bound K_test.
The representation uses actual dS. Apply (9.8) to this test and
take the supremum over zeta. This produces the Yplus norm, including
the H² annulus and every FF4 direction, with no appeal to the old
R18 complex observer norm.

Define W_N=-E_(h,f)(q H_N) and the actual compensated second jet
Z_N=DO(0)G_N+D²O(0)[H_N,H_N]. Differentiating the actual zero wall
twice gives its exact boundary value
2H_N Lambda(qH_N)+Hcurv q H_N²-qG_N. With the full compensator
in S, this equals 2i H_N A_q H_N/conj(q). Hence (9.8) implies

 ||N Z_N-sigma(i/2)E_(h,f)(r/conj(q))||_Yplus
                                                <=C_Z lambda/N. (9.9)

Every mixed carrier is retained in G_N and in this calculation.

## 10. Uniform first-jet decay and complete Gevrey compensator

Using (7.8), the first jet is an integral of the Yplus-valued
physical kernel times mu q a_j and exp(plus/minus iN kappa_j·w).
All factors have one supported source derivative pair
(A_I sqrt(lambda),B_I), independently of h. Integrate n times
in the constant direction kappa_j/|kappa_j|. For N large and
n=floor((N kappa_min/(2B_I))^(1/s)), the bound n!<=n^n yields

 ||W_N||_Yplus<=C_1 sqrt(lambda)exp(-c N^(1/s)),
 c=(log 2)/2 (kappa_min/(2B_I))^(1/s)>0.                   (10.1)

All integration edges vanish by the actual smooth zero extensions.
The Bochner integral estimate and bounded duality justify this
calculation for the full Hilbert observer. Only source derivatives
were optimized; no observer derivative consumes another source width.

For v>s select a positive carrier measuring width
r_H=min(1,(2B_a)^-1,rho_r,eta_ann/8). Put
b_v=v max_j(r_H||kappa_j||_1)^(1/v).
The exponential-series inequality
sum_n x^n/(n!)^v<=exp(v x^(1/v)) gives

 |H_N|_(v,r_H;q coordinates)
                    <=C_H sqrt(lambda)exp(b_v N^(1/v)).   (10.2)

Compose through Q before applying the DtN. The pair rule gives
B_in=2B_Q(1+2A_Q/r_H), independent of N. A fixed minimum with the
q, coefficient and cutoff widths supplies r_in>0 and

 |q H_N composed X_f|_(v,r_in)
                    <=C_b sqrt(lambda)exp(b_v N^(1/v)).   (10.3)

The entire trace is supported on the exposed patch. Its fixed local
H^(1/2) norm is bounded by a chart constant times (1+2/r_in) times
(10.3), with physical area. The local lift of Section 5 is therefore
an actual complete-wall trace lift of uniformly bounded H¹ norm.
No h-uniform equivalence with an arbitrary remote-wall atlas norm
is asserted. Section 5 at order v supplies a common positive
r_Lambda,v and the same exponential
growth for Lambda(qH_N). Division by q is only on the larger
nonzero annulus; multiply its actual cutoff reciprocal and Hcurv.
At one positive rho_plus, the whole compensator therefore obeys

 |H_N composed X_f|_(v,rho_plus)
                      <=C_H sqrt(lambda)exp(b_v N^(1/v)),
 |G_N composed X_f|_(v,rho_plus)
                      <=C_G0 lambda exp(2b_v N^(1/v)).     (10.4)

Every constant in (10.4) is now h-independent. There is no discarded
global K_* hidden in this application of R18 P5: its entrance has
been replaced explicitly by (5.2), proved for the actual supported trace.

## 11. Actual uniform C³ Taylor domain and all three errors

At any base D_(h,f), extend a supported real normal height u in its
FIXED local collar, using u nu_(h,f) and a transverse cutoff. Its
C¹ extension norm is bounded by a constant E_ext from the finite
local C² geometry; the bound is uniform in h. The base f occupies
an inner half of the independent ambient ball of Section 2.
Choose r_T so that E_ext r_T fits the remaining ball and the fixed
local support, topology and wall-gap margins. The new full pulled
coefficients are analytic in this normal-height C¹ ball.

For each base, Sections 2–3 apply to this entire supported perturbation:
both local lift factors persist, the complete complement remains
bounded, and the normalized complex Schur matrix is invertible.
The original plane load at S_R stays fixed. The exact full physical
observation is therefore analytic with a uniform bound on a complex
normal-height ball, and Cauchy's formula gives constants D_j,
j=1,2,3, into Yplus, independent of h and base. A sufficient choice is
D_j=j! C_forward(4E_ext/r)^j after allowing the finite polarization
factor. All coefficient, lift, receiver, load and matrix inverse
derivatives are included in that analytic map. In particular

 ||O(u)-DO(0)u-(1/2)D²O(0)[u,u]||<=D_3||u||_C¹³/6.         (11.1)

This C¹ statement is proved here; it is not obtained by silently
relabeling R35's conservative C² input norm. The weak coefficient
and local form estimates (2.1)–(2.3) genuinely use only C¹, and
(3.1) pays the strong observer without differentiating the wall.

For each fixed j, the local finite estimates (5.6),(9.4) give

 ||H_N||_C^j<=C_j sqrt(lambda)N^j,
 ||G_N||_C^j<=C_j lambda N^(j+3).                          (11.2)

Only local outputs of the full Lambda are needed in the second
bound, because the exterior factor H_N is supported there.
Taking u=tau H_N+tau²G_N/2 and subtracting exactly
tau W_N+tau²Z_N/2 leaves the mixed Hessian term, the G_N-square
Hessian term, and the full cubic remainder. With z=|tau|sqrt(lambda),

 ||Rem||_Yplus<=C[ z³ N^5+z^4 N^8+(zN+z²N^4)³ ].          (11.3)

No mixed term is dropped. When z N³<=c_T, for a fixed positive
c_T sufficiently small to fit the Taylor ball, (11.3) is at most
C_R lambda^(3/2)|tau|³N^5. Set tau=sqrt(epsilon N). Then
the actual condition is

       sqrt(lambda epsilon)N^(7/2)<=c_T.                 (11.4)

Combining (10.1),(9.9),(11.3) proves EXACTLY (R) in S, with
C_2=C_Z/2 and C_3=C_R. In particular the power N^(13/2) has not
been worsened by replacing a C¹ Taylor estimate with a C² one.

For completeness all full matrix derivatives can also be recovered
without Cauchy notation. If c=M^-1 beta, then
c_1=M^-1(beta_1-M_1 c),
c_2=M^-1(beta_2-M_2c-M_1[a]c_1[b]-M_1[b]c_1[a]),
and the third derivative has all three (2,1) and all three (1,2)
splits. The field is v+w c/t_h. Its first through third product
derivatives retain v, w, beta and both real and imaginary parts
of M. The original load is beta_j=L_p(w_j)/t_h
=4pi F_lift,j(-d)/t_h for real parameters. The Gram derivatives
are the full derivatives of F_lift^* F_lift. There is no zero
derivative of Re M and no compensating six-control term.

## 12. Positive output widths, physical geometry and choice order

Let a=s/v<1, alpha in (0,1/2), delta_alpha=1/2-alpha,
A_freq=max(1,2/c), L=log(1/epsilon), N=ceil((A_freq L)^s).
For L>=1, N<=2(A_freq L)^s. Equation (10.4) gives

 |u composed X_f|_(v,rho_plus)
   <=C_G lambda L^s exp(-L/2+B_0 L^a),
 B_0=2^(1+1/v)b_v A_freq^a.                              (12.1)

A sufficient common lower bound is
L_G=max(1,(2B_0/delta_alpha)^(1/(1-a)),(2s/delta_alpha)^2).
Then (12.1)<=C_G lambda epsilon^alpha. This retains R18's strict
order increase and its exponent v/(v-s), without a gap-uniform claim.

For a response tolerance eta>0 put
D_1=sqrt(2)C_1 A_freq^(s/2),
D_3=2^(13/2)C_3 A_freq^(13s/2),
D_T=2^(7/2)A_freq^(7s/2).
For L>=(26s)^2 the three errors are bounded by, respectively,

 D_1 sqrt(lambda)e^-L,
 C_2 lambda/(A_freq L)^s,
 D_3 lambda^(3/2)e^(-L/4).                               (12.2)

Let T_6 bound conversion from the order-v rho_plus norm to the
C6 local ambient extension; its explicit finite factor is
E_6 sum_(j<=6)(j+1)(j!)^v rho_plus^-j. Choose delta_geom from the
fixed local collar, support and delta_gap/2 gap reserves, derivative
norm <1/2, and the localized C6-to-C1 q stability (7.2) at all bases.
The same estimates apply about each base by Sections 2 and 4, so
a nearby actual transverse zero persists. The complete wall stays
smooth and embedded by the global supported ambient isotopy.
Every untouched channel and rounding remains exactly as before;
no global tubular radius proportional to h² is used as a local
displacement allowance.

A sufficient uniform epsilon threshold is exp(-L_*), where

 L_*=max{
  1, N_0^(1/s)/A_freq, (26s)^2, L_G,
  log_+(3D_1 sqrt(lambda)/eta),
  A_freq^-1(3C_2 lambda/eta)^(1/s),
  4log_+(3D_3 lambda^(3/2)/eta),
  4log_+(D_T sqrt(lambda)/c_T),
  alpha^-1 log_+(T_6 C_G lambda/delta_geom)
 }.                                                       (12.3)

Include the following regraph smallness in delta_geom as well.
The reference tubular projection and signed height of the ANALYTIC
housing C are analytic on the fixed local collar. For
Y(z)=X_f(z)+u(z)nu_f(X_f(z)), its projected coordinate map satisfies

 Pi_coord(Y(z))-z
   =u(z) integral_0^1 DPi_coord(X_f(z)+t u(z)nu_f(z))nu_f(z)dt. (12.4)

The same identity holds for the signed-height difference from f.
The composition rules give positive uniform vector and regraph
widths. The map in (12.4) is C¹-small, so its inverse exists by
contraction and has a uniform real Gevrey-v inverse pair from (7.5).
Writing T for this inverse, T-id=-(Pi_coord(Y)-id) composed T.
Then the exact regraphed height increment is
[h_C(Y)-f] composed T+f composed T-f.
For the second term use the integral of Df along the segment from
z to T(z); the base belongs to the stronger order-s ball.
Products and compositions prove the stated bound for the increment
at a fixed rho_ref>0. This uses only the protected collar, where
D_h and C agree; it does not apply an analytic chart to a remote
smoothed channel. It does not put f_new in the original input ball.

The selection order is noncircular. Freeze the finite 0344 design
and positive exposed separations. Fix the local charts, nested patches,
ambient cutoff, auxiliary housing, weak sphere and master observations.
Choose the preliminary complex ambient ball using Q_0,L_0,g_m
and the inequalities of Section 2. Fix s,rho,v,rho_r,M independently.
Use (4.3) and finite C6 conversion to put the independent base ball
inside that ambient ball. The limiting q chart and finite tensor basis
determine common image/support margins; choose h_0 so (1.1),(1.2)
meet their finitely many margins, and delta so (7.3) and the finite
basis margins hold. Fix h_ref=h_0/2, whose actual density has the
already uniform bounds. All subsequent constants are the displayed
finite recipes from these bounds; no further choice of h is needed.
Choose frequencies and epsilon LAST using (12.3).

If using the per-h reference area mu_(h,0), the common bounds and
selection order are identical. A common physical reference h_ref
merely makes the profile Banach space literally independent of h.

## 13. Stress tests, enlarged classes, and what has not been proved

The two small factors are visible in the exact formula (2.6):
input F(w)=O(t_h) and output w|N or gamma_R w=O(t_h).
Between them is Z^-1=t_h^-2 M^-1. The full cavity norm of w is
O(1), so its field remains potentially O(t_h^-1). No source or
amplified amplitude was removed.

For an arbitrary zero-wall forcing, define beta_F=F(w). Its resonant
observed field is exactly

      (Obs w/t_h) M^-1 (beta_F/t_h).                      (13.1)

The first UNPAID estimate outside the local class is
|beta_F|<=C t_h||F||. An arbitrary cavity moment functional lacks
that factor. Indeed for F=ell_j, v_F=0 and beta_F=e_j exactly.
At the baseline, full Gram positivity and ||M||<=M_0 give the
ordinary far-field lower bound
||(R_h ell_j)^infinity||_L²>=sqrt(g_m/2)/(M_0 t_h).
The norm of ell_j as an H¹ functional is uniformly bounded.
Thus a uniform arbitrary-forcing-to-full-observer bound is actually
false. This check is internal to the argument, not an assertion
that local phase controls must pay this price.

Likewise P5 of the original fixed-body R18 allowed arbitrary complete
H^(1/2) traces. Our UNIFORM replacement uses traces supported on the
exposed patch, exactly the traces q H_N and r/conj(q) consumed by
the physical construction. For arbitrary remote traces, a lift l
would leave beta=-B(l,w) without its local t_h factor. The local
Gevrey recurrence still applies but its entrance can depend on h.
No stronger global-to-local DtN assertion is included in S.

For an ambient perturbation supported on a general set K, the
two-sided estimate is instead
|Delta Z|<=C||V||_C¹||w_new||_H¹(K)||w_old||_H¹(K).
The required normalized constant is therefore
t_h^-2 times the product of those two LOCAL lift norms.
Moving another separated exposed housing patch may retain both
factors if they are independently proved there. Moving mouths,
cavity walls or the original tuning supports is not covered by N.
For the latter, accepted be009 gives the actual nonsingular real
six-direction derivative L_h=D_u Re Z with uniformly bounded
inverse. Consequently D_u Re M=t_h^-2 L_h has norm bounded below
by a positive multiple of t_h^-2. This is a specific failure of
a uniform normalized-Schur derivative for that enlarged parameter
class, not a lower bound for every physical correction or output.

No retuning has been hidden in this proof. If it were introduced,
the full six equations would be Re Z(f,u(f))=t_h²A_m, giving
u'=-[D_u Re Z]^-1 Re Z_f and the full mixed second derivative
equation. Those terms would change the phase response; they are
absent here because the physical parameters truly stay u_h.

Complete ordinary inner and outer motion remains permitted by the
overall H interface. Its full costs, changed actual q, source and
reentry must be proved in that larger class; this result cannot
freeze housing throughout an eventual iteration. The fixed B is
only part of this supported local probe. H, actual target price,
the simultaneous fixed-design feasibility comparison, first reentry,
and the original exact pair remain unproved.

This completes the whole candidate at AUTHOR level. No result here
is promoted to verified truth until the authorized whole consumer
has passed the native verifier.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# R39 result and boundary

AUTHOR_RESEARCH / UNVERIFIED. One whole uniform-input candidate is complete
in S.md and P.md. No native fact_submit or gate was invoked.

The candidate gives an affirmative answer for the COMPLETE physical
phase apparatus actually consumed by exposed supported R18 controls:
one frozen finite 0344 design, the original p, actual u_h fixed during
motion, and all small positive h. It does not claim a uniform
global-to-local operator on arbitrary remote boundary data.

The new mechanism is the exact identity
Lambda_D localized = Lambda_Cf localized + S_(h,f).
The correction is constructed by cutting off the complete housing Poisson
solution and solving its full commutator source with the physical
Schur/complement factorization. The source lies in the exposed collar.
Its moment pairing is O(t_h); its local/exterior receiver is O(t_h);
Z^-1=t_h^-2 M^-1. The two factors cancel. The cavity field is still
allowed to be O(t_h^-1).

The proof derives all source derivatives from a local forced Dirichlet
factorial recurrence with a proved uniform LOCAL entrance. The auxiliary
housing kernel on a transition region is first controlled by a full
housing adjoint and the same local recurrence. This supplies genuine
Yplus-valued physical Poisson/FF4 source bounds, and the actual q inverse,
density, physical mean and annular reciprocals. It does not extrapolate
from R37's C3 estimates or R18's forty-term finite parametrix.

The finite symbol construction is paid on the nondegenerating complete
housing, including its exact R^40 Lambda_Cf remainder; the full physical
correction has separately proved uniform kernel derivatives. A supported
C1 analytic forward argument pays the actual C3 Taylor radius and keeps
R18's three errors unchanged, including N^(13/2). The observer is exactly
the master's H2 annulus plus the entire complex FF4 H2, also on A_plus.

Dependencies are accepted facts at their exact scopes:
be009316fe50f7a8; 0344a2af43a272ae; edd0edcc980e8fcc;
aa9b6ba2ea9d515f; 9c6765dbbdd8695f; edce6d1507222d53.
R37/R38 and the source-advice notes are not predecessors.

The exact scope limit is beta_F=F(w)=O(t_h). It holds for exposed
supported sources and their source derivatives. A cavity moment forcing
ell_j has beta=e_j and a full far-field size bounded below by c_m/t_h;
a general cavity tuning direction has D_u Re M=t_h^-2 L_h.
These stress checks do not refute the supported proposition or give a
lower price for an actual target correction.

Route worth continuing: YES, as one bounded uniform-input consumer.
Recommended next step: main may select an independent WHOLE reading of
this packet, especially P2, P6, P8 and P11, before any native gate.
If accepted, it can supply N50's all-source X-valued input and the
supported portion of r2a's R18 constant ledger. No pricing or reentry
proof is supplied here.

H remains unqualified. There is no actual-target price, cross-design
threshold, simultaneous seed instance, first reentry, residual halving,
iteration or exact distinct legal equal-FF4 pair. The original R37 and
R38 packets remain unchanged; this is a new local probe, not a replacement
of their whole-wall scope.


<!-- END RESULT.md -->

<!-- BEGIN CONSTANT_SELECTION_LEDGER.md -->
# R39 dependency and constant selection ledger

AUTHOR_RESEARCH. Every numerical constant is a finite expression or a
norm of a named fixed finite-order map; no unknown all-order solution
norm or successful-output supremum is an input.

| Order | Independent data / selection | Formula or paid obligation | h dependence |
|---|---|---|---|
| 0 | Original k,d,p; complete 0344 finite design m | All routes, lengths, rows, cavity modes, six profiles, A_m, actual u_h | Only h and its accepted u_h vary; m is frozen |
| 1 | Master observer and sphere | R=45/k; A=50–52/k; A_plus=46–54/k; ambient support below44/k | Fixed gaps |
| 2 | Exposed analytic chart and collars | N misses every mouth, route, rounding, cavity, tuning support; all nested patches and transition T fixed | Positive design-dependent floors |
| 3 | Accepted complement and two receivers | Q_0,W_0,L_0,T_0,M_0,g_m in P(1.1) | Common on one eventual h interval |
| 4 | Complex local ambient ball | Q_0 C_B r<=1/2; L=L_0(1+2Q_0 C_B r); R_0 C_B L L_0 r<=1/2 | r independent of h |
| 5 | Full physical Gram check | (2F_0+C_F r)C_F r<=g_m/4 | No retuning; Re M varies |
| 6 | Local and exterior restricted inverse | C_loc=2Q_0+L²(2R_0); C_ext=C_obs(C_tr 2Q_0+T(2R_0)L) | Uniform; global norm may be O(t_h^-1) |
| 7 | Original-plane local entrance | C_plane=2Q_0 C_tr+L(2R_0)T; field entrance C_plane L_p | Original complete load, no free density |
| 8 | Independent regularity input | Fix 1<s<v, rho,rho_r,M, support S before outputs | No h or epsilon choice in these data |
| 9 | Base Gevrey radius | P(4.3), finite C6 conversion, ambient half-ball and image margins | delta>0 independent of h |
| 10 | Local coefficients and recurrence | P(4.5), R_ell, C_D,C_st,C_5,lambda_PDE,B,tau_N; P(4.7)–(4.10) | Growth constants do not depend on field amplitude |
| 11 | Actual q pair | Local E=C_st C_pull C_plane L_p, forcing J=0 | Uniform A_Q,B_Q, both retained in inverse width |
| 12 | Physical supported DtN | C_E,loc=C_L(1+C_form C_loc); forced recurrence P(5.3)–(5.5) | Uniform r_Lambda(r_b)>0 |
| 13 | Auxiliary complete housing | Full inverse K_C<=2K_C0 after its C1 test; complete finite atlas | No thin geometry in this auxiliary body |
| 14 | Auxiliary off-diagonal kernel | Full housing inverse plus local recurrence by H1(T) duality, P(6.1)–(6.2) | A_aux,B_aux uniform |
| 15 | Physical commutator source | C_chi=2||A_f|| infinity ||grad chi|| infinity times fixed pullback factors | Derivatives in source y do not differentiate h or remote geometry |
| 16 | Full source kernel and local correction | A_K=C_ext C_chi A_aux; A_S=C_rec C_loc C_chi A_aux, with separate input/output growth constants | All source orders, positive widths |
| 17 | Common actual q-image | 0344 R_q(h)->0 plus P(7.2), contraction P(7.3) | Choose ONE final small h_0; no rate assumed |
| 18 | Actual inverse and area | P(7.5), r_inv; mu_min=m_J²/L_Q²; mu_max=W_J²/sigma_q²; pair rules | Uniform positive physical floors |
| 19 | Common physical reference profile space | h_ref=h_0/2; mu_ref is its actual density; mean integral mu_ref rhat=0 | Profile space literally fixed across h |
| 20 | Kernel transport | P(7.8), actual inverse and densities, protected annular division | Positive source width unrelated to input rho_r |
| 21 | Finite complete symbol request | Housing R^40 Lambda retained; backward requests P(8.2); finite J_req; add physical S C12 | No global physical-channel Cj bound assumed |
| 22 | Actual tensors and carriers | P(9.1)–(9.4); finite covector list, basis lower bound gamma, lambda=1+2C_basis C_L M/gamma | Same for all bases and h |
| 23 | First-jet decay | c=(log2)/2 (kappa_min/(2B_I))^(1/s), C_1 from source pairs | No all-order inference from finite symbols |
| 24 | Quadratic term | C_Z=C_quad K_test times amplitude C8 bounds; C_2=C_Z/2 | All mixed/radiative terms |
| 25 | Actual Taylor radius | Supported normal extension E_ext; remaining ambient complex ball; Cauchy D_1,D_2,D_3 | C1 radius independent of h, all real-Schur changes |
| 26 | Cubic term | P(11.3); C_3=C_R; sqrt(lambda epsilon)N^(7/2)<=c_T | Same R18 exponent N^(13/2) |
| 27 | Order-v output and regraph | r_H,r_in,r_Lambda,v, reciprocals/curvature; minimum rho_plus; P(12.4) | Positive h-uniform widths; v>s |
| 28 | Epsilon last | P(12.3), with tolerance eta and alpha<1/2 | One threshold for the whole declared family |

C_obs in row 6 is paid directly: differentiate the free Green kernels
from S_(45/k) to A_plus through two x orders and the full FF4 plane
kernel through two sphere-coordinate orders; use the H^(1/2)/H^(-1/2)
pairings and ||T_R||, and integrate their squared fixed kernel bounds.
No old C0 far-field estimate is converted to H2 without this step.

All shrink decisions can be made with strict reserve. Selecting the
limiting q chart and a finite positive tensor basis precedes the final
h_0. Their open inequalities and 0344's C1 modulus give one eventual
interval. The reference h_ref is then selected inside it; its uniform
density bounds were already proved. All subsequent constants use those
bounds, not a new h-dependent smallness test.

No row compares these finite-design constants to the actual residual.
Their behavior as m changes is not bounded. Full ordinary inner/outer
motions require a different ledger; the two local factors must then
be proved on their actual support rather than assumed.


<!-- END CONSTANT_SELECTION_LEDGER.md -->

<!-- BEGIN SELF_AUDIT.md -->
# R39 author self-audit

This is an author audit, not independent verification or mathematical
acceptance. No fact is created by this document.

1. Original problem preserved: k,d fixed before geometry; coefficient-one
plane; complete legal CB materials, entire own fluids, all three cavity
moments, full complement, original load, full complex FF4 and all Gram
cross terms. No extra physical illumination, port, mode or cavity.

2. Exact fixed-knob restriction: u_h stays fixed during every local graph.
P2 proves the inverse with Re M varying. Neither the retuned R35 branch
nor author R36's signed response is substituted for the actual map.
All R37 carrying steps used here are rebuilt inside this proof.

3. Large global cavity amplitude: P2.6 is the exact complete inverse.
Its local and exterior bounds use beta_F=O(t_h), and its global bound
retains O(t_h^-1). P13's ell_j test demonstrates that the omitted input
factor would cause an actual divergent far-field response. This does
not make the local control price a lower bound.

4. Supported versus arbitrary data: the uniform replacement of R18 P5
is for complete physical solvers acting on exposed supported traces.
Those are exactly q H_N and r/conj(q). A global-to-local DtN estimate
for arbitrary complete-wall traces is NOT asserted. Local H1/2 norms
are paid by actual complete trace lifts, without assuming uniform
norm equivalence on a degenerating global boundary atlas.

5. Exact housing comparison: the auxiliary C_f and physical D_(h,f)
coincide with their material side throughout the collar. The cutoff
commutator source is written with both gradient terms, actual A_f and
physical area. Its support is separated from both kernel variables.
The complete inverse solves it; no remote response is deleted.

6. Source derivatives versus shape derivatives: P4 proves every normal
and tangential coefficient derivative in the local factorial recursion.
P6 obtains the auxiliary transition kernel by H1(T) duality and that
recursion, then obtains the physical kernel with the restricted FULL
inverse. A second local recurrence gives mixed input/output derivatives
of the correction. No source Gevrey estimate is inferred from C3 shape
analyticity or from forty finite symbol corrections.

7. Physical q and mean: q is computed from the original total field;
its C1 persistence bound is proved from a uniform LOCAL H1 difference
and finite local H4 estimates. The real inverse has an explicit
majorant with its amplitude retained. mu_ref is the area density of
one actual positive-h reference body; transport divides by the actual
current density. The physical mean is exactly zero.

8. Finite symbols: the housing construction keeps R^40 Lambda_Cf and
its full finite-order inverse cost. The entire physical correction is
then added with a separately proved uniform kernel bound. Symmetric
localization is exact in the quadratic integral because both carrier
factors are supported there; no global q bound on thin channels is used.

9. Master observations: sphere45/k, support44/k, H2 annuli50–52/k and
46–54/k, entire complex FF4 H2(S2). P3 proves the all-harmonic observer
map. P6 kernels are Yplus-valued; P9 uses arbitrary Hilbert duals of
that kernel bound without identifying them with a physical boundary
density. No price theorem is inferred.

10. Exact Taylor order: P11 rebuilds a C1 ambient/normal-height analytic
map. R35's C2 statement alone would not retain the displayed N^(13/2)
power. The proof includes mixed Hessian, compensator-square and cubic
terms and the actual real-Schur/load/receiver/Gram changes.

11. Selection order: one finite design, supports, independent s/rho balls,
common image margins, h_0, physical reference density, finite symbols
and carriers, then requested epsilon. The same h>0 supplies all physical
objects. The family limit is not an H iteration. The final epsilon
threshold is uniform only within this one declared finite design.

12. Remote motion and endpoint: the exact enlarged-support estimate and
tuning derivative D_u Re M=t_h^-2 L_h are stated in P13. The overall H
class is not narrowed to fixed housing. Full ordinary double-wall
motion, actual target price, first reentry and exact pair are unproved.

Author stress-test status: the arbitrary-forcing enlargement is refuted
by the explicit ell_j test; the claimed supported proposition was not
refuted by the source-support, trace-space, diagonal-kernel, C1 Taylor,
actual-area or observer tests. Absence of a counterexample is not a
correctness verdict.

Suggested whole-reader focus: P2.5–2.8 (restricted full inverse),
P6.1–6.9 (housing duality/commutator and both source variables),
P8 (full finite remainder transferred locally), and P11 (C1 Taylor
and the original three error exponents).

The first large retrieval display was truncated; unseen text was not
credited. The carrying sources were subsequently read in bounded
sections as recorded in SOURCE_READINGS.md. No mathematical computation,
unaccepted predecessor, fact_submit, gate, actor dispatch, model/account
change or protected-source mutation occurred.


<!-- END SELF_AUDIT.md -->

<!-- BEGIN SOURCE_READINGS.md -->
# R39 exact source reading ledger

All paths are relative to this worker unless stated otherwise.
Fresh project-pinned native fact_get calls omitted the project argument.
Historical AUTHOR headings embedded in accepted bytes are not treated
as reversing their native fact-graph status.

## Steering and shared awareness actually read

- TASK.md in full at start; current activation paragraph of
  ../../expert_guidance/GUIDANCE.md. The initial combined historical
  GUIDANCE output was truncated; no full historical digest reading is
  claimed. Its current activation and do-not-cite restrictions were visible.
- ../../activations/PHAROS_CB_REAL_RESIDUAL_CLOSURE_20261022/INTERFACE.md
  in full, including the master observer and local-probe scope.
- R18_REGULARITY_SOURCE_ADVICE.md in full in the bounded first part of
  the returned source output. It is ADVICE, not a proof premise.
- R18_REMOTE_GEOMETRY_SCOPE_ADVICE.md: introduction, master observer,
  constant map and scope discussion read; the combined output truncated
  its middle. Lines42–145 were subsequently read exactly. Later scope
  and final-reading paragraphs were visible. No whole-note reading
  credit is claimed.
- GEVREY_DUAL_PRICE_LITERATURE_ADVICE.md lines1–85, including its exact
  X-valued source-kernel warning and the independent-width distinction.
  No external theorem from that note is used here.
- gm_search returned the new assignment direction f555250a0f79eb98,
  R38/N49 summaries and R18's accepted verification4c7a92745567d845.
  The R16 component-norm rejection and N41 rejection summaries were
  checked. They are awareness, not dependencies.
- Own local notes for rounds34–38 and the tail of own events. No other
  worker's private memory was read.

## Native accepted sources

1. edd0edcc980e8fcc (R35):
   fresh complete statement and COMPLETE proof P1–P9 read in two
   consecutive bounded text ranges. This is the actual prebranch
   (f,s) input, not merely its retuned conclusion. The local lift
   estimate, two-sided Schur identity, complete source/load/Gram
   identities and complex product-ball proof were specifically checked.

2. aa9b6ba2ea9d515f (R18):
   fresh complete statement and COMPLETE P0–P13 read in consecutive
   ranges covering all 75,585 proof characters. Particular attention
   to P4 local entrance, P5 arbitrary-global versus supported data,
   P6 all-source kernels, P7 area/inverse majorants, P8 the exact
   R^40 Lambda remainder, and P11 C1 Taylor / S13 exponents.
   The accepted norm correction includes every component factor.

3. 0344a2af43a272ae:
   fresh complete statement; P7–P9 in full. These give actual same-root
   C1 exposed transfer, positive limiting derivative/image margins,
   fixed mouth/route separation, and same-design selection order.
   Earlier source-engineering P1–P6 was not newly re-audited.

4. be009316fe50f7a8:
   fresh complete statement; P4–P5 in full and P1 opening for geometry.
   The arbitrary enclosing sphere, full complement proof, exact
   moment source, original load and full Gram were read directly.
   Its relative aperture result is also used through the full accepted
   R35 proof that explicitly invokes it. No new complete rereading
   of transmission P6–P8 is claimed.

5. 9c6765dbbdd8695f:
   fresh native object; statement opening and relevant theorem scope.
   P.I.0–P.I.2 and P.II.1–P.II.5 were read in bounded pieces; a clipped
   middle of II.2–II.3 was reread completely. Used only for full outgoing
   weak forms/uniqueness, reciprocal physical kernels, local finite
   Dirichlet estimates, and exact normal transport. Its transversality
   theorem and historical source appendices are not premises here.

6. edce6d1507222d53:
   fresh native object; statement's complete-source convention and
   proof P0–P2 in full. Used for complete physical outgoing uniqueness
   and FF4/normal conventions, not its rotation-rigidity theorem.

7. 91c17995419db195:
   fresh native retrieval and initial statement scope were inspected.
   Its full proof was NOT newly read. The required finite compensated
   calculation is used through R18's accepted internal reconstruction,
   so this is not listed as an additional direct predecessor.

Fresh S/P copies of sources1–4 are stored under sources/<fact_id>/.

## Author files and procedures

- Existing C_FIXED_KNOBS_FORWARD/P.md sections1–5 read for method
  awareness. R37 remains AUTHOR and every used carrying step is rebuilt.
- Existing real_residual_closure_20261022/P.md sections0–1 read;
  local memory supplied the previous round's conclusion. R38 was not
  treated as accepted or newly whole-audited. Both packets are unchanged.
- Read the query-memory, obtain-immediate-conclusions, direct-proving
  and construct-counterexamples skill sources at their prescribed
  developer-provided paths. Query recall, whole direct proof and scope
  stress tests were applied. No independent shallow fact was split off.

No new external paper or mathematical black box was introduced. The
factorial recurrence and finite calculus are accepted internal results
of aa9b6ba2ea9d515f at the precise local-data scopes reproduced in P.
The present round does not claim fresh primary-paper reading credit
for Murthy, Grubb, Taylor, Runge or the helper's Gevrey literature.
No external_refs metadata is submitted because no gate is authorized.


<!-- END SOURCE_READINGS.md -->


