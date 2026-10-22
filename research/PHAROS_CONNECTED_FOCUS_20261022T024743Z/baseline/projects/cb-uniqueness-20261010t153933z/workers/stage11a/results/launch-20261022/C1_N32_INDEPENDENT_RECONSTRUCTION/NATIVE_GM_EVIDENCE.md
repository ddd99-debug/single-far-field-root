# Complete independent reconstruction of the repaired n32 source theorem

INDEPENDENT_PROOF_ATTEMPT_UNVERIFIED. No fact_submit or gate. The exact complete statements, independent proof, and source/read/scope ledgers follow. This is shared evidence, not an accepted fact.

<!-- BEGIN FILE RESULT.md -->
# Complete independent reconstruction of n32

Status: INDEPENDENT_PROOF_ATTEMPT_UNVERIFIED. No gate was called.

The complete 556-line repaired statement and 2,207-line assembled
proof were read, including the complete corrected N27 statement,
proof and all relative-transfer steps. I independently reconstructed
the whole theorem in P.md, retaining the main source statement
byte for byte in S.md and the complete carrier statement in
CARRYING_STATEMENT.md.

No remaining mathematical defect was identified in this reconstruction.
This is an independent proof attempt, not acceptance or a correctness
certificate. The old native verdict d19223a115891ee3 remains the
rejection of the old bytes; no uncriticized old module is treated as
partially accepted. The repaired source 8ff0b1033bc06564 remains
unverified with fact_id=null.

The three original defects have explicit resolutions:
- Geometric Frobenius maps, coefficient operator inverses, Hilbert--Schmidt
  quantities and Banach column maps are distinguished. Every conversion
  needed by the theorem is paid, including sqrt(n), sqrt(3), sqrt(d_l)
  and sqrt(6). The exact real-root Lipschitz constant is reconstructed.
- W,E,R0 and the rectangular R_m have their indices and ranges defined.
  The main physical geometry has exactly n ports. The separate m>n
  range assertion is algebraic. The six-port carrier still has three
  cavity columns.
- The full complex radial/angular tube has explicit global branches
  and singularity exclusion, low- and high-degree bounds, source
  derivatives, strict logarithmic margins, complete coefficient and
  radial spaces, and a complete compatible Banach wall target. The
  actual positive-h column, background and coefficient errors pass
  through its whole-wall restriction with the stated bound.

The reconstruction also supplies the carrying geometry, full cavity
spectrum and complement, actual Jacobian-weighted volume forcing,
same original plane load, full cross-Gram, nonlinear same-root tuning,
receiving-solution coercivity and relative exponential aperture
transfer. It does not rely on the author's self-audit or on the prior
review's absence of additional criticism.

Route worth continuing: yes, as the complete fixed-finite-l source
candidate at this exact scope. The assigned next whole gate remains
with its designated owner; this task authorizes none.

The original CB pair remains open. An actual field at strictly positive
h must vanish exactly on an entire separated legal enclosing wall.
A model zero plus convergence is insufficient. No arbitrary incident
source or matrix, joint l/h construction, or full real phase right
inverse is inferred. No statement excludes all analytic nonspherical
walls.

Read P.md for the independent argument, NORM_INTERFACE_AUDIT.md for
the backwards scope check, and SOURCE_LEDGER.md / READ_LEDGER.md for
the exact source and personal-reading record. PUBLICATION.json and
NATIVE_READBACK.json record the subsequent shared-evidence binding.
<!-- END FILE RESULT.md -->

<!-- BEGIN FILE S.md -->
# Complete repaired finite-multiplet actual original-source synthesis

AUTHOR_UNVERIFIED. One complete repaired statement; no gate is invoked.
All geometry, full complement and relative transfer are internal parts
of the accompanying complete proof, not assumed accepted predecessors.

Fix the original k>0 and d in S², and keep p_d(x)=exp(ik d·x) with coefficient
one. Real spherical harmonics are orthonormal for area dω of mass 4π.
Fix a finite integer l≥1, n=2l+1, and a real orthonormal basis Y_1,...,Y_n
of the complete degree-l space V_l. Put

    E_l = V_0 ⊕ V_2 ⊕ ... ⊕ V_(2l),
    T_l f = (∫ f Y_i Y_j dω)_(i,j),
    z_l = first positive zero of the spherical Bessel function j_l,
    R_l=z_l/k,     L_l=(z_l+1)/k.

Vectors in R^n or C^n have Euclidean norm ||.||_2. Matrix norms are
explicit: ||.||_F is Frobenius and ||.||_op is Euclidean operator norm.
Geometric targets and the Schur map use Frobenius norm; derivatives of
that map use the induced L²(E_l)-to-Frobenius norm (and the corresponding
bilinear norm for second derivatives). Inverses acting on coefficient
vectors use operator norm. In particular ||C||_op<=||C||_F<=sqrt(n)||C||_op
for n-by-n matrices, and a bound 1/(kg) on an inverse in operator norm
permits only sqrt(n)/(kg) in Frobenius norm. Column maps from C^n to
function spaces use their induced Banach operator norm; HS means the
Hilbert--Schmidt norm when the target is Hilbert. Bounded real symmetric
A sets mean bounded in Frobenius norm. Harmonic norms use the stated
area-orthonormal basis.


Additional definitions for this self-contained statement: B_r={x in R^3:|x|<r}
and S_r=partial B_r. A legal CB body here is a bounded connected open material
set with compact connected smooth embedded boundary, locally one-sided, whose
own exterior R^3 minus its closure is connected. Its coefficient-one total
field U is the solution of (Delta+k^2)U=0 in that entire exterior, U=0 on
the entire boundary, and U-p_e outgoing in the Sommerfeld sense. FF4 means
the coefficient in U-p_e=e^(ikr) FF4(theta)/(4*pi*r)+O(r^(-2)).
For every degree a, V_a is the real degree-a harmonic space on S^2;
j_a and h_a^(1)=j_a+i y_a are the spherical Bessel and outgoing Hankel
functions. The closed Schur derivative in (A3) is evaluated in the real
L^2-normalized full cavity frame, with the same fixed moment normalization
used in C.

For the precise smoothing in B, take an even nonnegative smooth probability
density varrho supported in (-1,1). Let m_delta be the convolution of min
on R^(n+2) with the product scaled densities, and delta=h^2/100.
In dimensionless z=kx coordinates choose smooth nondecreasing zeta_l that
is zero below z_l/4 and one above z_l/2, and set
    g_in=(|z|^2-z_l^2)/(2z_l),
    g_out=((z_l+1)^2-|z|^2)/(2(z_l+1)),
    g_p=(|z|^2-(z dot xi_p)^2-a_p^2)/(2a_p)
                       +2(z_l+1)(1-zeta_l(z dot xi_p)),
    Dhat_h={m_delta(g_in,g_out,g_1,...,g_n)>0}.
The actual unrotated body is D_(h,f)=T_f(k^(-1)Dhat_h); all fields and
forms are for this same body. The physical rotated body is O D_(h,f).
The symbols T_f, xi_p, a_p and their parameter ranges are specified in B.

In C, V_h={u in H^1(B_T):u=0 almost everywhere on k^(-1)Dhat_h}.
Extend the phi_j in B by zero. Put J_f=det DT_f and
A_f=J_f DT_f^(-1)DT_f^(-T). The bilinear form denoted B_f is
    B_f(u,v)=integral_(B_T)(A_f grad u dot grad v-k^2 J_f u v)
                           -<Lambda_k Tr_(S_T)u,Tr_(S_T)v>,
where Lambda_k has degree-a multiplier
k h_a^(1)'(kT)/h_a^(1)(kT), for every a>=0.
The physical lift is w_j^phys=w_j composed with T_f^(-1);
its volume density is rho_j=(phi_j/J_f) composed with T_f^(-1).
The exact incident load is
L_e(t)=<partial_r p_e-Lambda_k p_e,Tr_(S_T)t>.
The complementary field v_(h,e) in D is the solution in W_h of
B_f(v_(h,e),t)=L_e(t) for every t in W_h. All reference-space quantities
are pulled back by T_f; in the exterior observation collars T_f is identity.

For the cells in D, let D be the unit disk, psi_1 its positive L^2-normalized
first Dirichlet eigenfunction, and mu the square root of its eigenvalue.
On X_disk=H^(1/2)_(00)(D), the energy trace space for zero extensions to
the plane, D0=sqrt(-Delta_D) uses the full Dirichlet disk spectrum and
Lambda is the positive half-space Dirichlet-to-Neumann form.
    f_in=(D0+Lambda)^(-1)1, A_in=<f_in,psi_1>,
    f_out=(D0+Lambda)^(-1)(2mu psi_1), M_out=<1,f_out>,
    eta=A_in M_out=2mu A_in^2, gamma_l=-eta q_l/k^3.
These symbols are unrelated to a wall deformation or to a far-field column.
P_y is normalized so that an exterior boundary datum g on S_(L_l)
produces integral P_y(x)g(y)dS_y, with physical surface area dS_y.

For rho>L_l, tau>0 and real s>=0, write u_(a,m)(rho) for the coefficients
of u(rho omega) in a real area-orthonormal basis of V_a. The complete
analytic trace norm used below, and denoted (F1), is
    ||u||_(rho,tau,s)=sum_(a=0)^infinity exp(tau*a)(1+a)^s
                                  (sum_m|u_(a,m)(rho)|^2)^(1/2).
A full exterior collar means a compact annulus separated from S_(L_l).
Complete complex collars, radial derivatives and analytic wall spaces
are defined with explicit strict margins in F below. All assertions below
are for each fixed finite l; constants may depend on k, l, the fixed beta
box, the cutoff and port choices, and the specified observation spaces.

## A. Full matrix space and geometric cost

T_l:E_l→Sym_n(R) is an isomorphism. Its squared singular value on V_(2s)
is, with multiplicity 4s+1,

    σ_(l,s)² = n²/(4π) a_(l,s),       0≤s≤l,
    a_(l,s) = [(l+s)!/(s!²(l-s)!)]²
               (2s)!²(2l-2s)!/(2l+2s+1)! >0.                 (A1)

Every σ_(l,s)≥1/sqrt(8π). For every integer r>=0, in particular

    ||T_l^(-1)M||_2 ≤ sqrt(8π)||M||_F,
    ||T_l^(-1)M||_(C^r) ≤ C_r(1+2l)^(r+1)||M||_F.          (A2)

The kernel on all real L²(S²) is exactly E_l^⊥. There are no other matrix
constraints, apart from symmetry. The finite geometric control basis can
be the real harmonics of degrees 0,2,...,2l: precisely (l+1)(2l+1)
controls. A normal velocity R_l f has the closed-cavity derivative

    D Z_closed[f] = -2k² T_l f.                              (A3)

Thus its inverse norm from (Sym_n,Frobenius) to (E_l,L²)
is at most sqrt(2π)/k². All these are first-order
statements at the ball; part C supplies the actual nonlinear open-body map.

## B. The whole cavity spectrum and finite positive ports

The entire Dirichlet k² eigenspace of B_(R_l) is precisely V_l times
j_l(kr), with no other angular or radial modes. Its real orthonormal frame
φ_j=N_l j_l(kr)Y_j has normal derivative q_l Y_j, where
q_l=N_l k j_l'(z_l) and q_l²=2k²/R_l³.

Writing z_(a,b) for the b-th positive zero of j_a, a>=0 and b>=1
integers, the actual complementary
gap and form-inverse cost can be taken as

    Δ_l = min_(a,b)≠(l,1) |k² z_(a,b)²/z_l²-k²| >0,
    J_l = sup_(a,b)≠(l,1)
          (1+k² z_(a,b)²/z_l²)/|k² z_(a,b)²/z_l²-k²| <∞.     (B1)

No l-independent gap is claimed. In fact

    Δ_l ≤ 2k²/l,       J_l ≥ 1+l(1+k²)/(2k²),
    sqrt(l(l+1)) < z_l ≤ 2 sqrt(l(l+1)+π²).                 (B2)

Choose n points ξ_p on S² maximizing |det(Y_j(ξ_p))|. This maximum is
nonzero. With E=(Y_j(ξ_p))_(1<=p<=n,1<=j<=n) in R^(n by n),

    ||E^(-1)||_op ≤ sqrt(4π n),
    dist_S²(ξ_p,ξ_q) ≥ [n l(l+1)]^(-1/2), p≠q.             (B3)

These are mathematical finite choices, not a numerical search. Choose a
fixed compact real box of β_p. Drill n radial circular channels of
dimensionless radii a_p=h exp(hβ_p), length tending to one, through the
shell z_l<|kx|<z_l+1. Smooth each edge by the precise mollified-min
construction in P §4 at width h²/100. For every sufficiently small h>0
this is one bounded smooth legal CB body: its material and entire
boundary are connected, its boundary has genus n-1, and its own exterior
is connected through every positive channel.

Move it by the actual real ambient map

    T_f(rω)=[r+R_l χ_l(r)f(ω)]ω,       f∈E_l,               (B4)

where χ_l is smooth, zero near 0, one near R_l, and zero for
r≥R_l+1/(2k). The same map moves the inner junctions and channel portions;
it is identity near and outside S_(L_l). The small real controls used
below make it a global diffeomorphism. There is no additional closed-
eigenvalue constraint after opening the channels.

The endpoint l=0 has the same construction with n=1, z_0=π and genus
zero. Its product singular value is 1/sqrt(4π); omit the 1/l bounds
and the vacuous distinct-port separation inequality. The other formulas
and conclusions have their displayed l=0 interpretation.

## C. Actual finite-h symmetric Schur control

All cavity indices i,j range from 1 through n. Fix T>L_l.
In the reference zero-extension space V_h⊂H¹(B_T), remove
exactly the n moments ℓ_j(u)=∫_(B_Rl)φ_j u to obtain W_h. Use the full
outgoing spherical DtN at k on S_T and the real pullback of (B4).
Let w_j be the outgoing lifts with ℓ_i(w_j)=δ_ij and full bilinear form
orthogonality to W_h. Let Z_ij= B_f(w_i,w_j).

For each fixed l, ports and β box the entire W_h inverse is bounded for
all sufficiently small positive h and all f in a fixed small ball.
Its bound depends on the complete spectral separation (B1), the filled-
ball exterior inverse, and the indicated geometry. All other cavity,
channel and radiating modes remain in this inverse.

For constants C_l finite at each fixed l,

    ||Re Z(h,0)||_F ≤ C_l h³,
    ||D_f Re Z(h,0)+2k²T_l||_(L²->F) ≤ C_l h^(3/2),
    ||D_f² Re Z||_(L² times L²->F) ≤ C_l.                                   (C1)

Consequently, for every fixed C_0>0, every real symmetric M with ||M||_F≤C_0 h³ is attained
EXACTLY by some real f_h(M) with

    Re Z(h,f_h(M))=M,
    ||f_h(M)||_2 ≤ C_l h³,
    ||f_h(M)-f_h(N)||_2 ≤ 2 sqrt(2π) k^(-2)||M-N||_F.        (C2)

Here h is taken small enough depending on l, C_0 and the displayed
background data. This is a local nonlinear onto statement for the
complete outgoing Schur map, not merely a closed spectral identity.

## D. Linked complete outgoing columns and a new port-rank estimate

The physical lifts have ordinary far fields f_(h,j), meaning outgoing
term exp(ikr)f_(h,j)(θ)/r. Their FF4 columns are 4π f_(h,j). Let F_h be
the operator with these ordinary far-field columns and G_h=F_h*F_h.
For the actual unit plane in body coordinates e, the exact identities are

    Z α_h=b_h(e),   b_(h,j)(e)=4π f_(h,j)(-e),
    Z=Re Z-ikG_h,   G_h is real symmetric,
    U_(h,e)∘T_f = w α_h+v_(h,e),
    ||v_(h,e)-V_e||_(H¹(B_T)) ≤ C_l h^(3/2).                (D1)

V_e is the filled-ball B_(L_l) total field, extended by zero inside that
ball. Each lift has its actual cavity volume forcing; it is not itself
a homogeneous total field. All Gram cross terms in (D1) are retained.

Use the complete disk/half-space cell operators from n27, reproduced in
P §6: μ is the square root of the first disk Dirichlet eigenvalue,
A_in>0 is its entrance coefficient, η=2μ A_in², γ_l=-η q_l/k³, and
t_h=h³ exp(-μ/h). Let P_y be the full outgoing exterior Dirichlet Poisson
kernel of B_(L_l), normalized for physical surface area. Put

    y_p=L_l ξ_p,    w_p=exp(μβ_p)>0,   1<=p<=n,
    W=diag(w_1,...,w_n) in R^(n by n),
    H_j=γ_l Σ_(p=1)^n w_p Y_j(ξ_p) P_(y_p),
    F=(H_1^∞,...,H_n^∞),   G=F*F,
    b_j(e)=4π H_j^∞(-e).                                   (D2)

The fixed-l extension of n27's full relative transfer has no new AP
claim uniform in l: its precisely checked transfer interface is P §6.
At the SAME real root f_h(t_h² A), for any fixed bounded real symmetric A,

    t_h^(-1)w_j^phys → H_j,
    t_h^(-1)f_(h,j) → H_j^∞,
    t_h^(-2)G_h → G>0.                                    (D3)

The first convergence holds in every complete fixed exterior collar,
and also in the full analytic norm (F1) below at its stated positive
width. The second holds in C^m(S²) for every fixed m. They are uniform
on fixed compact β boxes and bounded A sets for this fixed l.

The NEW degree-explicit bound, retaining the full Gram, is

    λ_min G ≥ γ_l² w_min² /
       [(4π n)² k² L_l⁴ |h_l^(1)(kL_l)|²]
      ≥ η² w_min² k /
       [8π² n²(l+1) z_l³(z_l+1)²]
      ≥ c_cell w_min² k (l+1)^(-8).                         (D4)

Here w_min=min_p w_p and c_cell>0 is a universal constant determined
only by the disk cell and the numerical radius bound (B2). Thus the
normalized radiation rank need not suffer an unspecified exponential
loss in l for these chosen ports. This does NOT bound the full cavity
complement or its aperture threshold uniformly in l.

## E. Exact passive coefficient class and source-synthesis conclusion

For fixed D2 data and a fixed physical body-coordinate direction e, let
c=x+iy∈C^n, b=u+iv, and set

    X=[x,y],       Y=[u-kGy, v+kGx].                         (E1)

There exists a real symmetric A with (A-ikG)c=b if and only if

    ker X ⊂ ker Y       and       X^T Y is symmetric.         (E2)

If rank_R X=2, the condition is exactly

    Im(c* b)+k c*G c=0.                                    (E3)

Writing Q=X(X^T X)^(-1/2), R=Y(X^T X)^(-1/2), one choice is

    A=RQ^T+QR^T-Q(Q^T R)Q^T,
    ||A||_op ≤ 3||Y||_op/σ_min(X).                          (E4)

If c=e^(iθ)z with z∈R^n\{0}, the exact condition is instead

    Im(e^(-iθ)b)=-kGz.                                    (E5)

For c=0 one needs b=0. These cases keep dependent phases. In particular
the scalar optical identity alone is insufficient in the rank-one case.

For every finite l and every c satisfying (E2), choose such an A once.
For all sufficiently small positive h the legal finite body of B–C,
with f=f_h(t_h²A), has actual coefficient-one response

    U_(h,e) → V_e+Hc                                       (E6)

in the complete analytic collar spaces specified below, and
t_h α_h→c. This is approximation by actual original-plane responses,
not exact prescription of finite-h coefficients with frozen G,b.
A fixed rotation O with Oe=d writes the result for the preassigned d
without changing its unit amplitude or k.

The attainable class for fixed columns and load is proper. Its necessary
optical locus is the sphere

    ||G^(1/2)c-i G^(-1/2)b/(2k)||²
                       = ||G^(-1/2)b||²/(4k²),             (E7)

with the rank-one and zero-vector restrictions above. The geometrically
implemented theorem uses EXACTLY the n Fekete ports of B. Their complete
port coefficient vector is z_port=gamma_l W E c in C^n; gamma_l W E is
an invertible REAL matrix, so it imposes no further linear restriction.
The passive condition (E2) survives the corresponding real congruence.

The following separate additional-port statement is ALGEBRAIC ONLY.
For any integer m>n, distinct directions zeta_1,...,zeta_m in S² and
positive numbers v_1,...,v_m, define E^(m)_(p,j)=Y_j(zeta_p),
1<=p<=m, 1<=j<=n, W^(m)=diag(v_1,...,v_m), and
R_m=gamma_l W^(m)E^(m) in R^(m by n). For the formal complete columns
H_j^(m)=gamma_l sum_(p=1)^m v_pY_j(zeta_p)P_(L_l zeta_p),
every vector of port coefficients is z^(m)=R_m c and hence lies in
range_C(R_m), the complexification of the real range. Its dimension is
rank(E^(m))<=n<m. This assertion does not implement m additional physical
ports, claim a new geometric theorem for them, or transfer D4 to their
arbitrary evaluation matrix. The full physical source theorem remains
the square n-port construction above.

## F. Complete analytic propagation and fixed-wall restriction

Set L=L_l. All complex dot products below are bilinear; |.| is the
Hermitian Euclidean norm. For every a>=0 choose a real area-orthonormal
basis Y_(a,m), -a<=m<=a, of V_a and extend its homogeneous harmonic
polynomial to C^3. For a real rho>L, let A_(rho,tau,s) be the complete
weighted l1-of-l2 coefficient space with norm

    ||g||_(rho,tau,s)=sum_(a>=0) e^(tau a)(1+a)^s
                           (sum_(m=-a)^a |g_(a,m)|^2)^(1/2),       (F1)

where tau>0, s>=0 and g_(a,m)=int_S² g(rho omega)Y_(a,m)(omega)domega.
The column and response limits hold in this whole space whenever
0<tau<log(rho/L), with no angular truncation.

Here are precise stronger collar and wall versions. Fix a compact radial
interval I=[r_-,r_+] with L<r_-<r_+<infinity, numbers
0<delta_-<delta_+<r_--L, 0<sigma_-<sigma_+, tau>0, epsilon>0, and s>=0
satisfying

    max(tau,sigma_+)+epsilon < log((r_--delta_+)/L).                  (F2)

Put a_*=r_--delta_+, D_(I,delta)={z in C:dist(z,I)<delta},
Q_sigma={omega in C^3:omega·omega=1, |Im omega|<sinh(sigma)}, and

    Omega_(I,delta,sigma)={z omega:z in D_(I,delta), omega in Q_sigma}.
    X_+=H^infinity(D_(I,delta_+) times Q_(sigma_+)),                   (F3)

with the supremum norm. This is a Banach space of bounded jointly
holomorphic functions; the compatible physical realization on Omega is
under the map (z,omega)->z omega. Its inverse uses the principal square
root r(x)=sqrt(x·x), Re r(x)>0, and omega(x)=x/r(x). On this range
x·x avoids the nonpositive real axis. Every kernel uses this branch.

For y=L xi, xi in S², the continuation of the outgoing Poisson kernel is
the COMPLETE series

    P_(Lxi)(z omega)=L^(-2) sum_(a>=0,m=-a..a)
          [h_a^(1)(kz)/h_a^(1)(kL)]Y_(a,m)(omega)Y_(a,m)(xi).         (F4)

The real denominators are nonzero. Let

    M_a(L)=sup_(z in D_(I,delta_+))
                     |h_a^(1)(kz)/h_a^(1)(kL)|,
    K_+=L^(-2) sum_(a>=0) M_a(L) (2a+1)e^(sigma_+ a)/(4pi),
    K'_+=L^(-3) sum_(a>=0) M_a(L)
                            sqrt(a(a+1))(2a+1)e^(sigma_+ a)/(4pi).
                                                                    (F5)

These are finite specified constants. The kernel map from finite complex
Borel measures nu on S_L, with total variation norm, into X_+ has norm
at most K_+; its physical source-tangential derivative has bound K'_+.
No distance-to-Dirac convergence in total variation is asserted.

The complex distance to each real source point also has an unambiguous
branch on F3: for u=omega·xi and q=L/z, define
D(q,u)=sqrt(1-2qu+q^2) by its analytic germ D(0,u)=1 on |q|<e^(-sigma_+).
The distance is zD(L/z,u), positive for real z>L and real omega.
Condition (F2) keeps this branch away from zero. The full kernel series,
rather than an unspecified continuation of separate germs, defines F4.

For every integer j>=0 define the complete radial-derivative norm by

    ||u||_(I,tau,s;j)=sum_(a>=0) e^(tau a)(1+a)^s
       sum_(q=0)^j sup_(r in I)
                   (sum_m |partial_r^q u_(a,m)(r)|^2)^(1/2).        (F6)

The ambient target is the complete weighted l1 sum of the spaces
C^j(I;C^(2a+1)), with the displayed sum of derivative norms.
The norm is finite for the fields in this theorem. The measure-to-F6 constant is

    K_j=L^(-2) sum_(a>=0) e^(tau a)(1+a)^s
       sum_(q=0)^j sup_(r in I)
          |partial_r^q[h_a^(1)(kr)/h_a^(1)(kL)]| sqrt((2a+1)/(4pi)).
                                                                    (F7)

Define K'_j by replacing L^(-2)sqrt((2a+1)/(4pi)) by
L^(-3)sqrt(a(a+1)(2a+1)/(4pi)) in F7. Both series converge by (F2).
Cauchy on the radial delta_+ neighborhood gives the bound
sup_I |partial_r^q ratio|<=q! delta_+^(-q) M_a(L), so the
sum through order j costs sum_(q=0)^j q! delta_+^(-q).
All orders j are allowed, separately; no uniformity in j is asserted.

For clarity, continuation from a spherical analytic trace is also a
bounded map with an explicit loss. Given rho>L and a trace in
A_(rho,tau_0,s_0), tau_0>0, s_0>=0, its outgoing extension to F3 is

    E_rho g(z,omega)=sum_(a,m) g_(a,m)
                    h_a^(1)(kz)Y_(a,m)(omega)/h_a^(1)(krho).         (F8)

It is bounded into X_+ if, for some epsilon_0>0,

    sigma_+ + max(0,log(rho/a_*)) + epsilon_0 < tau_0.                (F9)

The norm is at most
sup_a [M_a(rho)e^(sigma_+ a)sqrt((2a+1)/(4pi))/
                                      (e^(tau_0 a)(1+a)^(s_0))],
where M_a(rho) is F5 with L in its denominator replaced by rho.
Radial derivatives on D_(I,delta_-) cost at most
j!/(delta_+-delta_-)^j times this constant. Thus an inward continuation
to a smaller radial collar spends the explicit logarithmic margin in F9.

Now fix a COMPLETE legal real analytic enclosing wall Sigma in the real
annulus {r_-<|x|<r_+}. The following finite atlas is part of the target
data. For nu=1,...,N choose 0<t_nu<r_nu<R_nu and a holomorphic map
Psi_nu, a holomorphic embedding on a neighborhood of the closed polydisc
D^2_(R_nu)={zeta in C²: |zeta_1|<R_nu, |zeta_2|<R_nu}
into C³, real on its real part. Its real part is an
embedded chart of Sigma, and the images of [-t_nu,t_nu]^2 cover Sigma.
Require on the entire closed polydisc

    r(Psi_nu(zeta)) in D_(I,delta_-),
    |Im(Psi_nu(zeta)/r(Psi_nu(zeta)))| <= sinh(sigma_-).             (F10)

The square root in F10 is the F3 branch; the requirement includes its
existence. Consequently every complex chart has its entire image in
the SAME larger domain Omega_(I,delta_+,sigma_+), with positive radial
and angular margins delta_+-delta_- and sigma_+-sigma_-.

Define A_(Sigma,atlas) to be the closed subspace of
product_(nu=1)^N H^infinity(D^2_(r_nu)) consisting of tuples (g_nu)
such that g_nu(zeta)=g_mu(eta) whenever
Psi_nu(zeta)=Psi_mu(eta) for zeta in D^2_(r_nu) and eta in D^2_(r_mu).
This includes every real overlap and makes the complex chart data
single-valued on their union.
Its norm is max_nu sup_(D^2_(r_nu)) |g_nu|. This is a complete analytic
wall space: each tuple defines the whole complex trace on Sigma through
the covering smaller real patches. Restriction R_Sigma from X_+ is
the tuple u(r(Psi_nu),Psi_nu/r(Psi_nu)); it is bounded with norm <=1.
It even extends to each D^2_(R_nu), and for every multi-index alpha,

    sup_(D^2_(r_nu)) |partial_zeta^alpha(R_Sigma u)_nu|
       <= alpha! (R_nu-r_nu)^(-|alpha|) ||u||_(X_+).                 (F11)

Every fixed compact legal analytic wall separated from B_L admits some
I, margins and finite atlas of this kind, after choosing and then
shrinking its chart widths. The constants and widths depend on that
wall and atlas; there is no uniform assertion over arbitrary analytic
walls. Smooth walls may instead use the complete Sobolev trace spaces.

The actual column convergence (D3) and response convergence (E6) hold
in X_+, in every F6, and after R_Sigma in A_(Sigma,atlas), with the
above FIXED data. More quantitatively, write the normalized actual
aperture measures as nu_(h,j)=t_h^(-1)Tr_(S_L)w_j^phys dS.
Precisely, aperture p is the component E_(p,h) of S_L intersected
with the actual fluid R³ minus closure(D_(h,f)) near y_p, with its
rim included when taking support or maximum distance. These n sets
are in disjoint fixed neighborhoods of the y_p, and the trace is zero
on the rest of S_L. The map T_f is identity there. All source distances
below are the physical geodesic distances on S_L.
Let M_TV be a common bound for max_j ||nu_(h,j)||_TV, let d_h be the
maximum spherical geodesic distance of a point of any aperture from its
center y_p, and put

    epsilon_mass(h)=max_(1<=j<=n) sum_(p=1)^n
       |nu_(h,j)(aperture p)-gamma_l w_pY_j(xi_p)| ->0.
    e_H(h)=sqrt(n)[K_+ epsilon_mass(h)+d_h K'_+ M_TV].               (F12)

Here d_h<=C_l h/k. Then ||t_h^(-1)w^phys-H||_(C^n->X_+)<=e_H(h).
The same bound with K_j,K'_j holds into F6. Use the indicated Banach
operator norms, not Frobenius norms of arrays of functions.

For the complement choose any fixed intermediate radius
L<b<a_* exp[-max(tau,sigma_+)-epsilon/2], possible by F2.
The full outgoing propagation of its sphere trace gives
||v_(h,e)-V_e||_(X_+)<=C_bg h^(3/2), and the corresponding F6 bound.
The constant is finite: multiply the fixed ambient H¹-to-L²(S_b,domega)
trace constant, the full-complement H¹ error constant, and the complete
series bound given in P §7A.
All angular modes of the background are retained. V_e itself is
p_e minus the outgoing Poisson extension of p_e on S_L, so also has
the asserted analytic realization.

Let g=lambda_min G, eta_G=||t_h^(-2)G_h-G||_op and
eta_b=||t_h^(-1)b_h-b||_2. For eta_G<=g/2 the coefficient and full-field
errors obey

    ||t_h alpha_h-c||_2
         <= 2/(kg)[eta_b+k eta_G||c||_2]=:e_c(h),
    ||U_(h,e)-(V_e+Hc)||_(X_+)
         <= C_bg h^(3/2)+e_H(h)||c||_2
                                   +(||H||_(C^n->X_+)+e_H(h))e_c(h).
                                                                    (F13)

The right side tends to zero. Restriction to the whole analytic wall
has norm <=1, so this SAME right side bounds the complete wall error.
No claim exchanges these limits with arbitrary new wall variations.

Every constant is fixed before h: k,l, the finite ports and their
separation, the compact beta box, the smoothing and cutoffs, T and the
full complementary inverse enter C_l, M_TV and the aperture modulus;
k,L,I,delta_+,sigma_+,tau,s and j enter the displayed series and radial
bounds; b and the fixed ambient trace constant enter C_bg; c,A,e and
g enter F13; the chosen wall atlas and its gaps enter F10--F11.
Uniformity on compact beta boxes and bounded Frobenius A sets is only
at this fixed l. No constant here is asserted uniform in l, in shrinking
propagation margins, in degenerating wall atlases or in passive phase
conditioning.

## G. The original-pair gap and final synthesis assertion

There is no l->infinity construction: R_l->infinity, Delta_l->0, and
for fixed physical gap delta the spherical width is at most
log(1+delta/L_l)->0. Taking rho_l>=exp(tau+epsilon)L_l preserves width
only by changing the physical support and observation geometry. The
full complement and aperture-error thresholds have no joint l/h bound.

For a fixed complete wall satisfying F10, the remaining residual is
the ENTIRE element Tr_Sigma(V_e+Hc) of A_(Sigma,atlas), with (E2).
No such residual has been proved zero or within a supplied real
nonlinear repair margin. A finite matrix inverse is not a right inverse
onto all complex wall traces. Changing geometries across l also prevents
a non-density conclusion from the proper passive sphere at one fixed
configuration. R019's historical disconnected construction retains its
exact credit and is not used as a source of a wall inverse here.

For the conditional final consumer, the ACTUAL U_(h,e) at some positive h
must vanish exactly on the ENTIRE boundary Sigma of a legal enclosing
outer obstacle containing closure(D_(h,f)) with positive separation.
Only then does exterior uniqueness give the same coefficient-one plane
and exact full complex FF4 for two distinct legal obstacles. Neither a
model zero wall nor convergence to a model zero wall supplies this premise.

With all preceding definitions, the complete author synthesis assertion
is: for every preassigned k>0,d in S², every fixed finite l (including
the stated l=0 endpoint), every allowed square port profile and direction
e, and every c satisfying (E2), choose a finite real symmetric A with
(A-ikG)c=b and a fixed proper rotation Oe=d. All sufficiently small
positive h give the legal bodies O D_(h,f_h(t_h²A)) and their ACTUAL
coefficient-one responses. Their body-coordinate fields converge to
V_e+Hc in every specified F1, and in every fixed F3, F6 and complete
wall target satisfying F2 and F10. The normalized coefficients converge
to c, the exact identities D1, the same-root limits D3 and full-Gram
bound D4 all hold. This is one complete source theorem candidate;
it is AUTHOR_UNVERIFIED and does not construct the original pair.
<!-- END FILE S.md -->

<!-- BEGIN FILE CARRYING_STATEMENT.md -->
# The actual tuned unequal-port original-source model

Corrected complete carrying N27 module, stage11n. **AUTHOR_UNVERIFIED.**
The historical source is archived unchanged. This revised module is internal
to the new full multiplet proof; it is not an accepted predecessor. The
paired proof is carrying/N27_P_CORRECTED.md. No original equal-FF4 pair
is established.

Norms in this module: coefficient vectors have Euclidean norm; B, its
increments and geometric targets M_h use Frobenius norm. Schur matrices
Z use Frobenius norm. A is bounded in Frobenius norm when a bounded set
is quantified. An inverse acting on coefficient vectors uses the explicitly
marked operator norm. Linear maps of geometric controls use the induced
Frobenius-to-Frobenius or Frobenius-to-stated-function-space norm. Column
operators use the Euclidean domain norm; HS denotes Hilbert--Schmidt norm.
For a 3-by-3 matrix C, ||C||_op<=||C||_F<=sqrt(3)||C||_op.

## Fixed physical data and actual geometry

Fix the original k>0, d in S² and p_d(x)=exp(ik d·x), with coefficient one.
Let R0 be the first positive zero of j1, L0=R0+1, R=R0/k and L=L0/k.
Fix a compact box K_beta in R^6. Write its parameters as beta_{j,sigma},
j=1,2,3 and sigma=+1,-1. Select a fixed beta with at least one unequal
opposite pair. For 0<h<h_* set a_{j,sigma}=h exp(h beta_{j,sigma}) and
delta=h²/100. If a parameter for every epsilon>0 is needed, use
h=h_* epsilon/(h_*+epsilon).

Fix an even nonnegative smooth density rho supported in (-1,1), of integral
one. For eight arguments let
m_delta(t)=integral min_i(t_i-delta u_i) product_i rho(u_i) du.
Fix a smooth nondecreasing zeta, zero below R0/4 and one above R0/2. Put

    g_in=(|z|²-R0²)/(2R0),       g_out=(L0²-|z|²)/(2L0),
    g_{j,sigma}=(|z|²-z_j²-a_{j,sigma}²)/(2a_{j,sigma})
                  +2L0(1-zeta(sigma z_j)),
    Dhat_{h,beta}={m_delta(g_in,g_out,g_{1,+},g_{1,-},
                         g_{2,+},g_{2,-},g_{3,+},g_{3,-})>0}.

Fix a smooth chi, one for s<=R0+1/4 and zero for s>=R0+1/2. For a small
real symmetric 3-by-3 matrix B and O in SO(3) define

    T_B(x)=x+chi(k|x|)Bx,
    D_{h,beta,B,O}=O T_B(k^{-1} Dhat_{h,beta}).

This map moves the entire inner tube portions and their mouths, as well as
the cavity. It is identity on the outer half of the shell and for |x|>=L.
No closed-eigenvalue=k² constraint is imposed on (I+B)B_R.

A complete geometric outer candidate is the radial wall
Sigma_eta={r=rho0+eta Q(omega)}, rho0=L+pi/(2k),
Q=(5/2)sum_j omega_j^4-3/2, with 0<|eta|<pi/(16k). Its interior is the
outer body. This candidate will not be assumed to be a zero wall.

## Full source objects and the determined limit columns

Let phi_j=c j1(kr)omega_j, c>0, be real L²(B_R)-orthonormal functions,
extended by zero. Set q=c k j1'(kR), so partial_nu phi_j=q omega_j on S_R.
For a fixed T>L, before rotation, set

    V_h={u in H¹(B_T):u=0 a.e. on k^{-1}Dhat_{h,beta}},
    ell_j(u)=integral_{B_R}phi_j u,       W_h=V_h intersect ker ell,
    J_B=det DT_B,       A_B=J_B DT_B^{-1}DT_B^{-T},
    B_B(u,v)=integral(A_B grad u·grad v-k²J_B uv)
                           -<Lambda_k Tr_{S_T}u,Tr_{S_T}v>.

Lambda_k is the complete outgoing sphere Dirichlet-to-Neumann operator;
B_B is bilinear. Define w_j-phi_j in W_h by B_B(w_j,t)=0 for every t in W_h,
and Z_ij=B_B(w_i,w_j). Write w_j^phys=w_j composed with T_B^{-1} and let
f_j be its ordinary far field, with outgoing term exp(ikr) f_j/r.
The FF4 far field is 4pi f_j. Let F_h a=sum_j a_j f_j and G_h=F_h^*F_h.

Let D be the unit disk, with its complete Dirichlet eigenbasis psi_n,
first positive normalized eigenfunction psi_1, and mu=sqrt(lambda_1).
On X=H^{1/2}_{00}(D), let D0=sqrt(-Delta_D) and let Lambda be the positive
half-space Dirichlet-to-Neumann form for disk traces extended by zero to
the plane. Define the full cell data

    f_in=(D0+Lambda)^{-1}1,          A_in=<f_in,psi_1> >0,
    f_out=(D0+Lambda)^{-1}(2mu psi_1),
    M_out=<1,f_out>=2mu A_in,
    gamma=-(q/k³)A_in M_out=-(2mu q/k³)A_in² !=0.              (S3)

These are full energy operators, including every transverse and planar
mode. Let P_y(x) be the outgoing Dirichlet Poisson kernel of the exterior
of B_L, normalized with surface measure dS_y, and let p_y^infinity be its
ordinary far field. With y_{j,sigma}=sigma L e_j and
c_{j,sigma}=exp(mu beta_{j,sigma}), put

    t_h=h³ exp(-mu/h),
    H_j=gamma(c_{j,+}P_{y_{j,+}}-c_{j,-}P_{y_{j,-}}),
    h_j^infinity=gamma(c_{j,+}p_{y_{j,+}}^infinity
                                -c_{j,-}p_{y_{j,-}}^infinity),
    G_ij=integral_{S²}conjugate(h_i^infinity)h_j^infinity,
    Bload_j(e)=4pi h_j^infinity(-e).

H denotes the operator with columns H_j. No column is a finite multipole
truncation. V_e denotes the filled-ball total field for the original
unit plane of direction e, extended by zero inside B_L.

## Supporting author conclusions

1. For every sufficiently small positive h, the material is connected, its
entire boundary is a connected compact embedded one-sided smooth surface
of genus five, and its own fluid is connected. All six positive passages
remain. The actual T_B is a global diffeomorphism for a fixed small B ball
and preserves containment in B_L. The radial outer body is legal and has
distance at least 7pi/(16k) from B_L.

2. The full cavity eigenspace at k² is exactly the three phi_j. The entire
complementary form on W_h has a uniform inverse in a fixed small B ball.
At B=0,

    ||w_j-phi_j||_{H¹}<=C h^{3/2},       ||Z(h,beta,0)||_F<=C h³,
    D_B Re Z[H]=-(2k²/5)(2H+tr(H)I)+O(h^{3/2})||H||_F.

The second B derivative is bounded uniformly. For any real symmetric M_h
with ||M_h||_F<=C0 h³, a real contraction produces an actual B_h(M_h) with
||B_h||_F<=C1 h³ and Re Z(B_h)=M_h exactly. Moreover
||B_h(M)-B_h(N)||_F<=C||M-N||_F. All orders of the real Schur shift are paid.

3. At these geometries the actual total field obeys the full decomposition

    U_{h,e} composed with T_B=w alpha+v_{h,e},
    Z alpha=b_h(e),       b_{h,j}(e)=4pi f_j(-e),
    -Im_H Z=kG_h,
    -(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
    rho_j=(phi_j/J_B) composed with T_B^{-1}.

All cross terms and the actual volume forcing are retained. The complete
complement has ||v_{h,e}-V_e||_{H¹(B_T)}<=C h^{3/2}; the same order holds
in every fixed exterior collar H^m and in C^m scattered far field.

4. The relative aperture interface is established in P §10A at the same
real tuned geometry. If g_{h,j}=Tr_{S_L}w_j^phys and E_{p,h} is its p-th
actual aperture cap, then

    ||g_{h,j}||_{L¹(S_L)}<=C t_h,
    t_h^{-1}integral_{E_{(i,sigma),h}}g_{h,j}dS
          ->gamma sigma delta_ij exp(mu beta_{i,sigma}).      (AP)

The proof uses positivity of the real exterior energy on its actual
receiving solutions, an exponential tube weight with rate mu/h-C, full
entrance/exit energy limits and all-mode spectral separation. It retains
the actual curved smoothed junctions and all exterior port interactions.
An auxiliary holomorphic complex B ball of radius c h² gives
||D_B(column)||<=C t_h/h², both in full collar/far-field norms and in
the aperture L¹ trace norm (domain Sym_3 with Frobenius norm).
The Cauchy constant includes the factor sqrt(6) from an orthonormal
coordinate basis of Sym_3. Thus the actual O(h³) real tuning changes
these columns by O(h t_h). Complex B is only an analytic auxiliary device;
every asserted physical body uses real B.

5. For any bounded real symmetric A, at B_h(t_h²A) the complete columns satisfy

    t_h^{-1}w_j^phys -> H_j in every fixed exterior collar H^m,
    t_h^{-1}f_j -> h_j^infinity in C^m(S²) and L²(S²),
    t_h^{-2}G_h -> G>0.

G is real symmetric. The further t_h²A tuning changes B from the zero root
by O(t_h²) and columns by O(t_h²), hence only O(t_h) after normalization.
All these convergence statements are uniform on the compact beta box and
bounded A sets. In particular the smallest radiation eigenvalue is at
least (lambda_min G)t_h²/2 for sufficiently small h.

6. Independently of the asymptotic expansion, the zero-real-part root has
G_h>0 and the exact original-source identities

    integral_{S²}||F_h alpha(e)||² de=48pi²/k²,               (S1)
    integral_{S²}||Pi_ev F_h alpha(e)||² de
        =16pi² tr(G_h^{-1}F_h^*Pi_ev F_h)/k².                (S2)

Here Pi_ev f(theta)=(f(theta)+f(-theta))/2. These identities use unit-plane
loads, never freely selected modal amplitudes.

## Main author source conclusion and outer-wall interface

For every fixed selected beta with an opposite imbalance, and every fixed
bounded real symmetric A, the original unit-plane total field at the actual
geometry B_h(t_h²A) satisfies, before rotation,

    U_{h,e} -> V_e+H(A-ikG)^{-1}Bload(e)                     (S4)

in every full fixed exterior collar H^m, uniformly in e. If eta_W and eta_F
are the relative column errors just established, the error is bounded by
C[h^{3/2}+eta_W+eta_F+t_h], with eta_W,eta_F->0. Thus no absolute error
is multiplied by an uncontrolled resonant coefficient.

For a centrally symmetric full collar let E=Pi_ev H. Its j-th column is
gamma(c_{j,+}-c_{j,-})(P_{y_{j,+}}+P_{y_{j,-}})/2. Hence E!=0.
Writing M=A-ikG and g_*=lambda_min G, the linked source obeys

    integral_{S²}||E M^{-1}Bload(e)||² de
       =16pi² tr(E M^{-1}G M^{-*}E^*)
       >=16pi² g_* ||E||_{HS}²/||M||_op² >0.                  (S5)

There is a fixed physical direction e with limiting even-correction norm
at least sqrt(4pi g_*)||E||_{HS}/||M||_op. A fixed proper rotation Oe=d
then preserves the original k,d, unit amplitude and complete FF4 data.
The actual even full-collar correction has a positive lower bound and a
finite upper bound for all small h. The positive lower bound depends on
the selected imbalance; it is not uniform as the imbalance tends to zero.

For a complete legal wall Sigma in this collar the remaining residual is
the entire complex trace

    R_0=Tr_Sigma[V_e+H(A-ikG)^{-1}Bload(e)].

The actual trace differs from R_0 by the proved error in (S4). No wall has
been shown to make R_0 zero or small enough for a complete nonlinear
repair. P §11 gives the full real wall derivative and a quantitative
inverse/radius margin such a repair would require. This is a source-level
construction input, author-unverified, with the outer-root problem open.
<!-- END FILE CARRYING_STATEMENT.md -->

<!-- BEGIN FILE P.md -->
# Independent reconstruction of the complete repaired finite-source theorem

Status: INDEPENDENT_PROOF_ATTEMPT_UNVERIFIED. Author: stage11a.
This is an independent reconstruction, not a verifier decision. No
fact_submit is authorized or made. No accepted predecessor is invoked.

The precise main statement is the byte-preserved S.md in this directory
(SHA256 b8de9286264cec4337024b99aa0e3e309dc81956e7cfba2cbc30edbb977b51a4).
CARRYING_STATEMENT.md preserves the complete corrected three-column,
six-port N27 statement. This proof covers both, including the latter's
original-load identities and even correction. It does not assume either
author proof is true. The source packet and prior rejection are preserved
under source/. References to numbered formulas such as F2 refer to the
frozen main statement, not to a previously accepted fact.

The frozen statements retain their original internal P-section references.
Those references resolve to source/P.md (its corrected main block) and
source/N27_P_CORRECTED.md. They are provenance labels, not imported proof
steps. This independent proof instead has the following coverage:
sections 2--5 cover main A--C and exact D1; section 6 proves relative
transfer for both actual geometries; sections 7--10 prove main D2--F;
section 11 proves the additional carrying assertions; section 12 gives G.

## 1. Fixed data, norms, and the two geometries being proved

Fix k>0, the original direction d, and a coefficient-one plane
p_e(x)=exp(ik e·x). Choose a fixed finite l, n=2l+1, and an
area-orthonormal real basis Y_j of V_l. The area of S² is 4pi.
R=z_l/k, L=(z_l+1)/k, where z_l is the first positive zero of j_l.
The main case has exactly n physical mouths at its Fekete points.
In the carrying case l=1, there are exactly six physical mouths
xi_(i,sigma)=sigma e_i, three orthonormal cavity functions
phi_j=c j_1(kr)omega_j, and affine symmetric control B.
These are two specified geometries, not a claim that arbitrary extra
physical ports are obtained by the rectangular algebra in S E.

Vectors have Euclidean norm. Symmetric geometric matrices use Frobenius
norm. The main control space E_l has its L² norm. Every inverse from a
coefficient vector to a coefficient vector uses operator norm. In
dimension n, operator-to-Frobenius conversion costs at most sqrt(n).
A column map is a linear map from Euclidean C^n to its stated full
function space; if its individual column errors are at most e, its
operator error is at most sqrt(n)e. In the carrying case n=3 throughout,
regardless of the six mouths.

For common parts of the proof denote the number of actual mouths by N_p
(N_p=n or N_p=6), and set
a_p=h exp(h beta_p), delta=h²/100, t_h=h³ exp(-mu/h).
All beta parameters lie in a fixed compact real box. Every constant
below is for fixed k,l,N_p, mouth separation, cutoffs and beta box,
unless a displayed formula explicitly supplies a degree bound.

## 2. Complete product map and spectral costs

For M in Sym_n, the Frobenius adjoint of T_l is
T_l^*M=sum_(i,j)M_ij Y_iY_j; both off-diagonal terms occur. Harmonic
decomposition of degree-2l homogeneous polynomials shows that all these
products lie in E_l=V_0+V_2+...+V_(2l).
The addition identity gives the integral kernel
n²P_l(omega·xi)²/(16pi²) for T_l^*T_l. A zonal kernel K acts on V_a
by 2pi int_(-1)^1 K(t)P_a(t)dt, as follows by rotating the evaluation
point to the pole and integrating the azimuthal basis.

The imported exact special-function identity is
(1/2)int_(-1)^1 P_l(t)²P_(2s)(t)dt
=[(l+s)!/(s!²(l-s)!)]² (2s)!²(2l-2s)!/(2l+2s+1)!,
for 0<=s<=l, with zero coefficients in the other degrees.
It is the specialization of DLMF 34.3.5 and 34.3.21 to
j_1=j_2=l, j_3=2s, J=2(l+s), with the triangle/parity conditions
satisfied and every displayed factorial nonnegative.
Sources: https://dlmf.nist.gov/34.3.E5 and
https://dlmf.nist.gov/34.3.E21. No magnetic-index nonvanishing assumption
is involved. These formulas are also determined by the Legendre
three-term recurrence and orthogonality.

It follows that the squared singular values are exactly A1.
All are positive. Since sum_(s=0)^l(4s+1)=(l+1)(2l+1)=dim Sym_n,
T_l maps E_l onto Sym_n. On the full L² space its kernel is E_l^perp.

Here is the quantitative estimate, including the endpoints. Let
C_m=binom(2m,m), C_0=1. For m>=1,
4^m/(2sqrt(m))<=C_m<=4^m/sqrt(3m+1).
Induction uses C_m/C_(m-1)=4-2/m; the lower induction inequality is
m(1-1/(2m))²>=m-1, and the upper one is
(4m²-4m+1)(3m+1)<=4m²(3m-2).
Writing a_(l,s)=C_s² C_(l-s)/[(2(l+s)+1)C_(l+s)], for 0<s<l gives
a_(l,s)>=1/[16s sqrt(l²-s²)]>=1/(8l²).
At s=0 it is 1/(2l+1); at s=l the same binomial bounds give
a_(l,l)>=sqrt(6l+1)/[4l(4l+1)]>=1/(8l²).
Therefore n²a_(l,s)/(4pi)>=1/(8pi). This proves the L² inverse
bound in A2. For an r-fold rotation derivative of a harmonic basis,
the sum of squared evaluations is bounded by
C_r(1+a)^(2r)(2a+1); summing degrees through 2l and applying
Cauchy--Schwarz gives the C^r bound in A2. Rotation fields span the
tangent bundle, so this controls a fixed C^r norm.

For spectral isolation the only imported Bessel noncoincidence result is:
if alpha>=0 is rational and m>=1 is an integer, J_alpha and
J_(alpha+m) have no common positive zero.
Source: G. Negro and D. Oliveira e Silva, Intermittent symmetry breaking
and stability of the sharp Agmon--Hörmander estimate on the sphere,
arXiv:2107.14273v2 (2022), Appendix A, Lemma 8;
https://arxiv.org/html/2107.14273v2#A1.
The appendix defines J by its usual power series and identifies this as
Bourget's theorem, referring to Watson §15.28; it does not prove that
classical theorem. I use this exact external result, not an alleged
new proof in that appendix. Its applicability is immediate after
j_a(z)=sqrt(pi/(2z))J_(a+1/2)(z): distinct integer degrees differ by
a positive integer and the smaller half-integer order is rational and
nonnegative. At a fixed order, a positive zero is simple by uniqueness
for the radial second-order ODE.

Separation into the complete harmonic basis and regular radial
solutions therefore shows that the whole k² kernel of B_R is exactly
the stated n-dimensional space. Compact Dirichlet embedding makes the
remaining eigenvalues discrete and divergent. Consequently Delta_l>0
and J_l<infinity in B1, without deleting any radial or angular mode.
Using the H¹ inner product int(|grad u|²+|u|²), the complementary form
inverse has diagonal ratios (1+lambda)/|lambda-k²|, precisely J_l.

On (0,1), the radial first eigenvalue is that of
-v''+l(l+1)r^(-2)v and equals z_l². Its positive derivative energy
gives z_l²>l(l+1). The sine test supported in (1/2,1) gives
z_l²<=4pi²+4l(l+1).
Testing the degree-(l+1) operator on the degree-l ground state gives
0<z_(l+1,1)²-z_l²<=2z_l²/l when l>=1.
Rescaling to R=z_l/k proves Delta_l<=2k²/l and the lower bound on
J_l in B2. This argument proves no uniform complementary gap.

The radial Wronskian, differentiated with respect to k and integrated
from 0 to R, gives
int_0^R r²j_l(kr)²dr=R³j_(l+1)(z_l)²/2,
j_l'(z_l)=-j_(l+1)(z_l), hence q_l²=2k²/R³.
For cavity functions u,v and velocity V, differentiation of the
pulled-back form is the integral of the divergence of
V(grad u·grad v-k²uv)-(V·grad u)grad v-(V·grad v)grad u.
Its wall flux, where u=v=0, is
-(V·nu)partial_nu u partial_nu v.
For V·nu=Rf this gives -2k²T_l f and inverse norm
a0=sqrt(2pi)/k² from Frobenius to L².

The l=0 case has z_0=pi, one mode, product singular value
1/sqrt(4pi), and the same normalization and complement argument.
Only the 1/l and distinct-point inequalities are omitted.
For the carrying l=1 case there is also an independent elementary
check: the first zero R0 of sin z-z cos z is in (pi,3pi/2);
at that zero j_0,j_2,j_3,j_4 are nonzero by recurrence, and R0²<30
excludes all degrees at least five by radial energy. No extra cavity
mode is concealed by using three moments.

## 3. Port selection and all CB topology

The evaluation vectors Y(xi) span R^n: an annihilating vector would
give an identically zero harmonic with nonzero coefficients. Thus the
determinant maximum in B3 is positive and attained. Replacing row p
by any new evaluation shows that its cardinal harmonic L_p has
supremum at most one, hence L² norm at most sqrt(4pi).
Its coefficient vector is column p of E^(-1). Therefore
||E^(-1)||_op<=||E^(-1)||_F<=sqrt(4pi n).
The addition formula differentiated in a unit tangent direction gives
|D_v L_p|<=sqrt(n l(l+1)).
Since L_p(xi_p)-L_p(xi_q)=1, integration along a shortest geodesic
gives the B3 separation. All constants in subsequent local charts
may depend on that positive separation. The six carrying mouths
already have fixed positive separation.

Use exactly the mollified minimum in the statements. Concavity and
zero mean imply m_delta<=min, while |m_delta-min|<=delta.
Its derivative is a convex combination of the active coordinate
directions; a coordinate separated from the minimum by more than
2delta is inactive. On the shell, the signed cutoff ensures a
channel constraint can be active only near its own positive axis.
In its transition band the transverse squared distance is bounded
below independently of h, making its 1/a_p contribution positive
and large. Distinct axis caps are disjoint for small h.
The inner and outer sphere constraints cannot be active together.
At a sphere-cylinder edge, the sphere normal has an axial component
bounded below and the cylinder normal is transverse. Neither their
convex combinations nor either single active normal vanishes,
including the O(delta) rounding neighborhood. Thus the zero level is
a compact regular smooth hypersurface with a definite material side.

Before rounding, the shell is the product of [0,1] with a sphere
minus N_p disks: disjoint angular changes trivialize the varying cap
radii arcsin(a_p/r). The material is connected. Its boundary is the
double of this punctured sphere and has Euler characteristic
2(2-N_p), hence genus N_p-1 and is connected.
In an edge chart use the two active constraint values as coordinates.
Both min and m_delta increase at unit speed on lines parallel to
(1,1). Their zero graphs meet each such line exactly once and differ
by at most delta. Mapping these intersections with a cutoff to the
identity outside the chart gives the corner-rounding homeomorphism.
The charts are disjoint. The fluid consists of the central cavity,
the positive-width tubes, and the exterior, all connected through
the tubes; this rounding adds only the attached corner collars.
It creates no isolated material or fluid piece.

The main ambient map is x+V_f(x) with the prescribed cutoff, and its
W^(r,infinity) extension norm on finite-dimensional E_l is finite.
The stated coarse K_(l,1) follows from A2 and the radial cutoff
derivatives. For ||DV_f||_infinity<1/2, solving
x=y-V_f(x) by contraction proves global bijectivity; its derivative
is invertible and its smooth inverse follows. The carrying affine
map x+chi(k|x|)Bx has the same property for small Frobenius B.
Both maps move the complete junctions, not just isolated cavity
patches, and both are identity near S_L. All containment, topology,
one-sidedness and own-exterior connectedness survive.
In the carrying case the displayed radial outer wall has
|Q|<=1 and minimum radius at least L+7pi/(16k); it is a legal
embedded sphere with connected interior and exterior. This last
geometric statement says nothing about its trace being zero.

## 4. Full outgoing framework and uniform moment complement

Fix T>L sufficiently large for the collars used in the argument.
On S_T the full outgoing DtN has multipliers
lambda_a=k h_a^(1)'(kT)/h_a^(1)(kT).
The j,y Wronskian gives nonzero denominators and
Im lambda_a=1/[kT²|h_a^(1)(kT)|²]>0.
The finite Hankel formula, or its factorization proved in section 9
below, gives lambda_a=-(a+1)/T+O((a+1)^(-1)).
Consequently Lambda_k-Lambda_0 is compact H^(1/2)->H^(-1/2),
where Lambda_0 has multipliers -(a+1)/T.

The reference form
Q(u)=int|grad u|²-<Lambda_0 Tr u,Tr u>
controls H¹(B_T): failure would give, by compact L² convergence,
a nonzero constant limit with zero outer trace. The mass term and
DtN difference are compact. Restrictions to closed zero-extension
subspaces are therefore Fredholm of index zero.
A homogeneous zero-wall outgoing solution in a connected fluid
has zero imaginary flux, so each positive outgoing spherical term
is zero; the entire exterior solution is zero by analyticity.
One can obtain the latter locally by making exp(kt)u(x) harmonic
in one higher dimension. This proves uniqueness and, by Fredholm,
existence at fixed geometry. No outgoing angular tail is removed.

The unperturbed limiting space is
V_0=H¹_0(B_R) direct-sum H¹_(S_L=0)(B_T minus closure(B_L)),
with zero extensions. It lies in every V_h.
Every H¹-bounded sequence in V_h, h->0, has a weak limit in V_0,
because compact shell subsets away from the finitely many axes
eventually lie in material. The axes have zero volume; global H¹
membership supplies the zero traces on both limiting spheres.
Moments pass to the limit. On W_0 the cavity part has the full
complementary inverse of section 2 and the exterior part has the
filled-ball outgoing inverse. A null vector in the cavity moment
complement is orthogonal to every test; the excluded tests phi_j
give zero by their eigenfunction equation, so no restricted
null vector remains.

If the W_h inverses were unbounded along h->0, choose unit H¹
approximate null vectors with dual residual tending to zero.
Test against every fixed member of W_0 to identify the weak limit
as zero. Compact mass and outgoing perturbations then vanish;
testing the residual against the conjugate vector contradicts
the positive reference form. The argument works along arbitrary
beta sequences in the compact box. It supplies a fixed-l inverse
bound M_l and a positive threshold, without a quantified degree
dependence. Real control in a fixed sufficiently small ball, and
its complexification, preserve this inverse by a norm-small
Neumann series for the pulled-back coefficients. All complementary
cavity, tube and radiation modes remain in this inverse.

## 5. Actual Schur map, exact real root, and original forcing

Let phi_j be extended by zero and solve w_j-phi_j in W_h using the
full bilinear form. Each opening on S_R has area O(h²/k²).
The fixed-sphere trace H¹->H^(1/2)->L⁴ and Holder give
|B_0(phi_c,t)|<=A_l h^(3/2)||c||_2||t||_(H¹),
where one may take
A_l=C_trace(R,T)|q_l|sqrt(n/(4pi))(C n/k²)^(3/4).
Here C_trace is the fixed H¹-to-L⁴ sphere trace norm and C is an
opening-area bound uniform on the fixed beta box. The carrying case
uses its six caps and three fixed normal derivatives in the same
Holder estimate.
Thus ||w-phi||_(C^n->H¹)<=M_l A_l h^(3/2).
The Schur matrix is the residual paired with this correction,
so its operator norm is at most M_l A_l²h³ and its Frobenius
norm at most sqrt(n)M_l A_l²h³.

Because every derivative of a lift has zero moments and is
orthogonal to the lifts for the bilinear form,
DZ[f']_ij=DB_f[f'](w_i,w_j).
The coefficient derivatives and the full inverse are bounded.
Replacing both lifts by their cavity functions costs
O_l(h^(3/2)) in operator norm, and an additional sqrt(n) for
Frobenius norm. Section 2 identifies the remaining derivative
as -2k²T_l. Differentiating again gives the claimed Hessian
bound in the bilinear L²-times-L²-to-Frobenius norm.
No coefficient-matrix inverse norm is used in this geometric
derivative calculation.

Write F_h(f)=Re Z(h,f) and L_h=DF_h(0).
First make ||L_h+2k²T_l||<1/(4a0). Then
||L_h^(-1)||_(F->L²)<=4a0/3.
The equation
f=L_h^(-1)[M-F_h(0)-R_h(f)]
is a contraction on a fixed multiple of the radius-h³ ball
when ||M||_F<=C0 h³: R_h has size C_l||f||² and derivative
size C_l||f||. Reducing h makes the variation of the derivative
over this ball smaller than 1/(4a0). The total deviation from
-2k²T_l is then below 1/(2a0), yielding inverse bound 2a0
along the solution path for every target segment. This proves
the exact root and the precise Lipschitz constant in C2.
In particular t_h²A is admissible for any fixed finite A since
t_h²||A||_F=o(h³). A bound on ||A||_op pays sqrt(n) first.

For affine carrying control H, the velocity is Hx on the inner
sphere. Its fourth spherical moment gives
L(H)=-(2k²/5)(2H+tr(H)I).
The trace and traceless subspaces are Frobenius-orthogonal, with
multipliers -2k² and -4k²/5. Therefore its inverse norm is
5/(4k²). The same contraction gives all stated carrying roots
B_h(M), their Lipschitz dependence, and uniform second derivatives.
This is a six-dimensional geometric map, not a three-by-three
coefficient inverse.

For every t in V_h, subtract sum_j ell_j(t)phi_j to obtain a
member of W_h. Bilinear symmetry gives
B_f(w_i,t)=sum_j Z_ij ell_j(t).
In physical coordinates this is precisely
-(Delta+k²)w_i^phys=sum_j Z_ij rho_j,
rho_j=(phi_j/J_f) composed with T_f^(-1).
The Jacobian is essential. The lifts are actual volume-forced
outgoing functions, not homogeneous total fields.

The complementary field v solves the exact original load on W_h.
The filled-ball coefficient-one field V_e, zero-extended inside
B_L, lies in W_0. Its equation has only the exterior-cap residual
-int_(S_L)partial_nu V_e t. This is O_l(h^(3/2)) in the full dual
norm by the same L⁴ estimate, uniformly in e.
Thus ||v-V_e||_(H¹)<=C_l h^(3/2).
For any exterior collar the difference is homogeneous and outgoing,
so fixed-domain interior estimates and the full outgoing sphere
map give all asserted Sobolev and C^m far-field estimates.

The total field decomposes as w alpha+v and satisfies Z alpha=b_h.
The Wronskian with p_e on S_T, outside all volume forcing, is
L_e(w_j)=4pi f_(h,j)(-e). This fixes the full physical load and
the FF4 normalization. Testing the lift equations against
conjugate lifts and polarizing flux gives
(Z-Z*)/(2i)=-k F_h^*F_h.
Since Z^T=Z, its Hermitian imaginary part has real symmetric
entries. Thus the full Gram is real symmetric and
Z=Re Z-ikG_h. Every cross term is retained.
If Z alpha=0, the combination w alpha is homogeneous in the
entire own fluid, hence zero by outgoing uniqueness; its moments
then give alpha=0. This proves actual finite-h invertibility.


## 6. Relative aperture transfer, reconstructed on the actual domains

Work in z=kx, so the tube equation has mass one. For either of the
two specified geometries choose a fixed M>4 and cut each cylinder at
distance Mh from its inner and outer pole. For small h the two cuts
and fixed scaled neighborhoods lie in the exact cylindrical region.
The common between-cut length is ell=1-2Mh. The reference cross
sections are disks of radius a_p. The ambient perturbation is identity
in the entire receiving region, including every outer stub and lip.

### 6.1 Receiving coercivity is a statement about solutions

Let X_h^out be the part between the outer cut disks and S_T, with all
outer junctions, exterior port interactions and the full outgoing DtN.
For any admissible cut traces let u be the homogeneous outgoing
zero-side-wall solution there. We claim
Re a_out(u,u)>=c||u||_(H¹(X_h^out))² uniformly for small h.

Here is why no arbitrary-exterior coercivity is being smuggled in.
Reflect u across each cut into a length-h cylindrical strip and taper
it to zero over a further strip. On every disk transverse Poincare
bounds the squared cutoff-gradient contribution h^(-2)int|u|² by
C int|grad u|². The disjoint strips and zero material extension give
an H¹ extension to one fixed ball, with norm at most C_M||u||_(H¹).
The same construction bounds its gradient by the original gradient.
Thus gradient plus the outer-sphere trace controls its H¹ norm
uniformly, using the fixed-ball Poincare/trace argument.

If the asserted solution estimate failed, normalize a sequence to
unit H¹ norm. Extract a weak limit of these extensions. Its support
is outside the limiting filled ball and its inner trace is zero.
For fixed tests away from the finitely many limiting mouth points
the homogeneous equations and exact outgoing condition pass to
the limit. Such tests are dense in the full zero-wall energy space:
a cutoff removing radius-r balls about those points has
int|grad cutoff|²=O(r); apply it first to smooth bounded tests
and then use energy approximation. The limit is therefore a
homogeneous outgoing filled-ball solution, so it is zero.
Ambient compactness makes the mass term vanish; compactness of
Lambda_k-Lambda_0 makes that term vanish as well. But the gradient
plus negative Laplace-DtN form remains bounded below on the unit
sequence. This contradiction proves the claim. It works uniformly
along every beta sequence in the compact box. No port-decoupling
assumption was used.

### 6.2 A true exponential estimate in a complex control ball

Use the complexified control space with its L² norm in the main
case and Frobenius norm in the affine case. Pullback coefficients
J and A are holomorphic functions of these finitely many parameters;
the moment complement remains the same fixed space. Its inverse
is holomorphic by a norm-convergent Neumann series. For parameters
of norm at most c_l h² the coefficients are I+O_l(h²), and
||w_j-phi_j||_(H¹)<=C_l(h^(3/2)+h²)<=C_l h^(3/2).

At an inlet cut phi_j=0. Rescale a neighboring cylindrical strip
by h and the function by h^(-1). The scaled energy is bounded.
The zero side trace and transverse Poincare bound its L² norm.
On a smaller fixed strip, difference-quotient elliptic estimates
for the uniformly smooth coefficients, and Dirichlet estimates
on the fixed smooth circular side wall, give bounded H² norm.
Consequently the physical inlet flux pairing has modulus at most
C_{l,M} h³. This is a bound for the full trace and conormal;
no first-mode restriction is made.

Set b_h=mu/h-C_* with C_* larger than
mu max_(p,beta)beta_p plus a fixed positive margin. Put the weight
exp(b_h s) on each between-cut tube, s=0 at its inlet, and the
constant exp(b_h ell) on the receiver. The weights match at every
outlet. Test the homogeneous equation on tubes and receiver by
weight² times the conjugate field. Fluxes at all internal cuts
cancel. Writing v=weight w, the identity-coefficient real tube
energy is int(|grad v|²-(1+b_h²)|v|²).
The complex metric changes its real part by at most
C_l h² int(|grad v|²+(1+b_h²)|v|²).
Transverse Poincare therefore leaves
(1-C_lh²)mu²/a_p²-(1+C_lh²)(1+b_h²)>=c_l/h>0.
Indeed mu/a_p=mu/h-mu beta_p+O(h); the metric loss is only O_l(1),
whereas choosing C_* gives a strictly positive 1/h term.
One can retain a nonnegative axial gradient term and absorb the
remaining perturbation in this transverse margin.

The receiver is unperturbed and contributes at least
c exp(2b_h ell)||w||_(H¹(receiver))² by 6.1. The only boundary input
is the inlet flux of size C h³. Hence, throughout this complex ball,
||w_j||_(H¹(receiver))<=C_{l,M}h^(3/2)exp(-mu/h).
The finite factor exp(C_*+2Mmu+O(h)) is absorbed in C_{l,M};
there is no remaining exp(epsilon/h) loss.

Apply the receiver extension and the fixed S_L trace estimate.
The aperture area is O_l(h²/k²), so Holder with the L⁴ trace gives
||Tr_(S_L)w_j||_1<=C_l h³exp(-mu/h)=C_l t_h.
The exterior Poisson map is bounded from these L¹ traces into
every separated complete H^m collar and C^m far-field space:
its complete spherical series has geometric decay on collars
and factorial decay in the far field. Thus all those column
norms are at most C_l t_h on the same complex control ball.
The exponential bound is obtained before taking either cell limit.

### 6.3 The full entrance and exit cells

Let X=H^(1/2)_(00)(D), the trace space for zero extension of disk
data to the plane. Write D0=sqrt(-Delta_D) using the complete
Dirichlet disk eigenbasis and Lambda for the positive half-space
Dirichlet energy form. Their sum is coercive on X.
Both 1 and psi_1 are continuous functionals there, so
f_in=(D0+Lambda)^(-1)1 and
f_out=(D0+Lambda)^(-1)(2mu psi_1) exist uniquely and are real.

In the entrance cell (half-space s<0 joined to a disk tube s>0),
a field with behavior -s on the half-space side has disk derivative
-1+Lambda f, while its decaying tube extension has derivative -D0 f.
Matching gives the f_in equation. Equivalently the finite-energy
correction has positive disk source 1. Testing its negative part
in the joined-domain energy makes it nonnegative; the nonzero
source and interior maximum principle give positivity in the
connected cell. In particular A_in=<f_in,psi_1>>0.

In the exit cell (tube s<0 joined to half-space s>0), prescribe
the growing incident tube mode exp(-mu s)psi_1. The derivative
from the tube at its mouth is D0 f-2mu psi_1, and the half-space
derivative is -Lambda f. This gives f_out. Self-adjointness yields
M_out=<1,f_out>=2mu A_in, and eta=A_in M_out=2mu A_in².
Thus the complete transverse and planar operators determine
one fixed nonzero coefficient. No scalar truncation defines it.

At an inner mouth xi_p write Q_jp=partial_nu phi_j(Rxi_p).
It is q_lY_j(xi_p) in the main case and q sigma delta_ij
in the six-port case. At zero geometric control, blow up that
pole by a_p in dimensionless coordinates and divide the field
by h. The ambient zero extension of w_j-phi_j has energy O(h³);
a fixed extension across S_T and cutoff preserves that estimate.
The scaled correction is therefore bounded in D^(1,2)(R³)
and L^6(R³).

On every fixed scaled compact set, the spherical graph differs
from the tangent plane by O(h) in C¹ and the rounding width is
O(h). Compact subsets of the limiting material are eventually
material. Weak limits of the zero extensions have zero trace on
the limiting Lipschitz entrance wall. Compactly supported smooth
tests in the limiting open cell are admissible on the actual
domains for small h; their closure in the zero-wall energy space
gives the weak cell equation. Its mass coefficient is O(h²).
The actual volume source also disappears: Z=O(h³), the cavity
functions have first-order zeros at the pole, and the rescaled
equation multiplies its physical right side by h.

The scaled cavity part tends locally to
(Q_jp/k) min(s,0). Hence the limiting total field is the harmonic
entrance solution with this slope and a finite-energy correction.
Uniqueness follows by subtracting two limits and testing the
resulting zero-wall finite-energy harmonic difference against
large cutoffs of itself; the D^(1,2) and L^6 bounds control the
cutoff errors. The limit is
-(Q_jp/k) Phi_in.
On each fixed positive cylindrical slice, fixed-strip elliptic
estimates make the trace convergence strong in L² and bounded
in the complete energy trace norm. In particular its first
decaying-mode amplitude, measured from the inner pole and divided
by h, tends to -(Q_jp/k)A_in. If Q_jp=0 the limit is zero;
nothing is divided by this possibly vanishing number.

### 6.4 All-mode transport and normalization at the actual outer mouth

At zero control the exact cylindrical equation separates in the
complete disk basis. With s measured from the inner pole,
u_n(s)=A_(n,h)exp(-kappa_n s)
       +C_(n,h)exp(kappa_n(s-1)),
kappa_n=sqrt(lambda_n/a_p²-1).
The two end traces determine these coefficients through the
two-end DtN with diagonal kappa_n coth(kappa_n ell) and
off-diagonal -kappa_n csch(kappa_n ell).

For precision about the infinite tail, identify the energy trace
space with sequences weighted by kappa_n. The operator from one
end trace to the opposite conormal has diagonal
kappa_n csch(kappa_n ell); between the energy space and its dual
the weights cancel the kappa_n factor. Away from the first disk
eigenspace the normalized bound is at most a polynomial in 1/h
times exp[-(sqrt(lambda_2)-mu)(1-2Mh)/a_p].
This tends to zero. Bounds at the inlet come from 6.3 and at the
outlet from 6.2; solving the two-end equations also shows that
the reflected contribution at the inlet is exponentially o(h).
Thus the entrance limit determines A_(1,h)/h, and all incoming
higher modes vanish after the first-mode exponential normalization.
The reflected modes remain present at the exit.

Blow up the outer pole and divide the receiving field by
h exp(-mu/h). The energy scaling is exactly
h^(-3)exp(2mu/h) times the physical energy, so 6.2 bounds the
scaled receiver energy, not merely its unnormalized version.
Extend across its cut by the controlled reflection and use the
outgoing extension to a fixed larger sphere followed by a cutoff.
This gives a bounded scaled D^(1,2) family. The outer cutoff and
the other finitely many mouths escape to infinity. Weak lower
semicontinuity gives a finite-energy half-space limit. It cannot
contain a nonzero zero-trace finite-energy harmonic half-space
addition generated by those remote mouths.

For every fixed negative scaled tube slice the modal formula is
valid for small h. Its sole incoming growing coefficient tends to
-(Q_jp/k)A_in exp(mu beta_p), because
kappa_1=mu/h-mu beta_p+O(h).
The reflected component has finite energy on the half-cylinder:
its energy is controlled by the complete trace sequence at a
fixed slice and the decaying exponential series. After subtraction
of the prescribed growing mode, the limiting exit problem is
therefore precisely the one in 6.3. Its unique solution is
-(Q_jp/k)A_in exp(mu beta_p) Phi_out.
For uniqueness, the difference has neither growing modes nor
nonzero wall trace; its half-space and tube energies are finite,
and the cutoff energy identity forces it to vanish.

It remains to justify that a complete aperture mass, not a
pointwise value, has been determined. The scaled extensions are
bounded in H¹ on fixed boxes across the mouth. Compactness of
the H¹ trace into L² on the limiting planar disk supplies strong
trace convergence. Replacing that disk by the actual C¹-small
spherical graph changes the L² trace by a quantity tending to
zero: the normal displacement estimate follows by integrating
the normal derivative and Cauchy--Schwarz, with uniform local
H¹ bound. Outside the limiting disk the rounded rim has area
tending to zero and the uniform L⁴ trace controls its integral.
The physical surface measure contributes a_p²/k², and a_p/h->1.
Consequently
t_h^(-1)int_(aperture p)Tr_(S_L)w_j dS
  ->-(eta/k³)Q_jp exp(mu beta_p).
Together with the total-variation bound from 6.2 this is the
entire aperture interface for both specified geometries.

This proof applies to arbitrary sequences of beta in the compact
box. Passing to a convergent beta subsequence and using uniqueness
of both cell limits proves uniformity. It supplies no quantitative
rate uniform in l, the number of mouths, or their separation.

### 6.5 Transport to the same real Schur root

For each fixed h the collar, far-field and S_L L¹ trace maps are
Banach-valued holomorphic in the finite control coordinates, with
norm at most C_l t_h on the complex radius-c_l h² ball.
Use an orthonormal control basis. Coordinate disks of radius
c_l h²/2 lie in that ball when the base point is in its half-ball.
Cauchy's formula bounds each partial derivative by
2C_l t_h/(c_l h²). Combining d_l=(l+1)(2l+1) main coordinates
costs sqrt(d_l), and combining the six affine coordinates costs
sqrt(6). Thus the control derivative is O_l(t_h/h²) in the
specified induced operator norm, including the full aperture L¹ norm.

The exact real Schur root has size O_l(h³), so integrating this
derivative along its real segment changes the aperture traces and
full exterior columns by O_l(h t_h). The limiting masses just
proved therefore hold at the actual root f_h(t_h²A) or B_h(t_h²A).
One may also separate the zero root and the subsequent O(t_h²)
target change by the Lipschitz root estimate. Its ordinary bounded
column derivative produces O(t_h²) change, which is O(t_h) after
normalization. Neither argument multiplies a merely algebraic
absolute error by an exponential inverse.

Since T is identity near S_L, the aperture locations and supports
there are unchanged by this tuning. This completes the relative
transfer for the actual tuned geometry. The full column limit is
the Poisson extension of the limiting atomic measure, with masses
-(eta/k³)Q_jp exp(mu beta_p). It is exactly D2 in the main case and
exactly the signed six-kernel columns in CARRYING_STATEMENT.md.

## 7. Radiation rank and the full physical source classification

For a source point Lxi the ordinary far-field kernel is
P_(Lxi)^infinity(theta)
=(kL²)^(-1)sum_(a,m)[(-i)^(a+1)/h_a^(1)(kL)]
                         Y_(a,m)(theta)Y_(a,m)(xi).
The complete kernel Gram is real because its addition kernels
are real and its degree multipliers are squared moduli.

In the main square case W=diag(exp(mu beta_p)) is n by n,
E_pj=Y_j(xi_p), and the port map is the real invertible matrix
R0=gamma_l W E. The degree-l block of the full far-field column
map is
gamma_l(-i)^(l+1) E^T W E/[kL²h_l^(1)(kL)].
The Fekete estimate gives
sigma_min(E^TWE)>=w_min/(4pi n).
Retaining this positive block as a lower bound on F^*F proves
the first D4 inequality. All other degrees add a positive matrix.

For real z>0 the full finite identity
|h_l^(1)(z)|²=z^(-2)sum_(a=0)^l
 binom(2a,a)4^(-a)(l+a)!/(l-a)! z^(-2a)
is DLMF 10.49.17--18, with h=j+iy.
Source: https://dlmf.nist.gov/10.49.E17 and
https://dlmf.nist.gov/10.49.E18.
It is a real-argument sum of squares, not a complex modulus identity.
If z²>=l(l+1), each factorial ratio equals
product_(r=1)^a[l(l+1)-r(r-1)]<=z^(2a).
Hence |h_l^(1)(z)|²<=(l+1)/z².
With z=kL=z_l+1, q_l²=2k^5/z_l³ and
gamma_l²=2eta²/(k z_l³), substitution gives the middle D4 bound.
The radius bound in section 2, and n=2l+1, give its
c_cell w_min² k(l+1)^(-8) consequence. This is a bound on the
normalized complete Gram, not on M_l or the aperture threshold.

In the carrying case, zero far field of a combination implies
zero exterior field by the full outgoing expansion. Its
distributional Dirichlet trace is a combination of Dirac masses
at six distinct points. These distributions are independent;
their positive weights and the three signed coordinate columns
force the coefficient vector to vanish. Thus its full G is
positive without borrowing the square-case estimate D4.

For any positive real G and real symmetric A,
|z*(A-ikG)z|>=k z*Gz>=k lambda_min(G)||z||_2².
Cauchy--Schwarz yields
||(A-ikG)^(-1)||_op<=1/[k lambda_min(G)].
The Frobenius bound has the additional sqrt(n), with n=3 in the
carrying case. At A=0 the exact Frobenius value is
k^(-1)(sum_j lambda_j(G)^(-2))^(1/2), confirming the necessity
of the correction to the rejected packet.

Let c=x+iy, b=u+iv. The coefficient equation is equivalent to
AX=Y with X=[x,y], Y=[u-kGy,v+kGx].
A real symmetric A implies ker X subset ker Y and X^TY symmetric.
Conversely the kernel inclusion makes Xv->Yv a well-defined
linear map on span(X). The symmetry condition makes its
compression symmetric; its orthogonal off-diagonal block can
be filled with its transpose and the remaining diagonal block
chosen symmetric. This constructs A.

When X has rank two, Q=X(X^TX)^(-1/2) and
R=Y(X^TX)^(-1/2) give
A=RQ^T+QR^T-Q(Q^TR)Q^T.
Here Q^TQ=I and Q^TR is symmetric. Multiplication verifies
AX=Y, and its operator norm is at most 3||Y||_op/sigma_min X.
The Frobenius cost is at most sqrt(n) times this.
The one off-diagonal symmetry equation is
Im(c*b)+k c*Gc=0.
If rank X=1, write c=exp(i theta)z with real nonzero z.
The necessary and sufficient imaginary equation is
Im(exp(-i theta)b)=-kGz. The remaining real equation Az=r is
solved by
A=(rz^T+zr^T)/||z||²-(z·r)zz^T/||z||⁴.
For c=0 the condition is b=0. These cover all ranks.

Completing the square gives E7. The scalar optical equation
alone is insufficient for a rank-one vector: at k=1, G=I,
c=e_1 and b=-i e_1+i e_2 it holds but the full vector condition
fails. This is an algebraic countertest, not a new physical pair.
For fixed columns the attainable class is proper; it does not
imply a nondensity theorem as l, the domains and columns vary.

Real congruence by R0 maps the square physical equation to
(R0^(-T) A R0^(-1)-ikK)z_port=b_port.
Thus there is no extra linear restriction in square port
coordinates, but the same passive restrictions remain.
For the separately defined m>n formal columns,
R_m=gamma_l diag(v_p)(Y_j(zeta_p))_(p=1..m,j=1..n)
and z^(m)=R_m c. Its complex range dimension is rank E^(m)<=n<m.
There is no inverse congruence and no claim that m ports have
been physically implemented or inherit D4.


## 8. Actual normalized coefficients and response errors

Define Gtilde_h=t_h^(-2)G_h and btilde_h=t_h^(-1)b_h.
The aperture theorem and complete far-field kernel give
Ftilde_h=t_h^(-1)F_h -> F in every fixed C^m far-field norm.
In induced Euclidean-to-L² norm,
||Gtilde_h-G||_op
 <=(||Ftilde_h||_op+||F||_op)||Ftilde_h-F||_op.
For the load, the Euclidean norm of the evaluation row is the
norm of its scalar functional, so
||btilde_h-b||_2
 <=4pi||Ftilde_h-F||_(C^n->C^0).
If one starts with separate column estimates, sqrt(n) is paid
before using these inequalities. A Frobenius Gram bound requires
another sqrt(n); the coefficient estimate needs only operator norm.

At the actual root Re Z=t_h²A, the exact equation is
(A-ikGtilde_h)(t_h alpha_h)=btilde_h.
Choose A once for a compatible c. Put g=lambda_min G>0.
Once eta_G=||Gtilde_h-G||_op<=g/2, the actual inverse has
operator norm at most 2/(kg). Subtraction of the limiting
equation gives exactly
||t_h alpha_h-c||_2
 <=2/(kg)[||btilde_h-b||_2+k eta_G||c||_2]=e_c(h).
This is the first estimate F13, and also the corrected carrying
coefficient estimate.

For any of the complete exterior Banach targets below, write
Htilde_h=t_h^(-1)w^phys. The exact error identity is bounded by
||v_h-V_e||+
||Htilde_h-H|| ||c||_2+
||Htilde_h|| ||t_h alpha_h-c||_2.
Thus only bounded normalized coefficients multiply relative
column errors. This identity proves the source limit when the
column and background estimates in the target have been supplied.
It gives no exact prescription of unnormalized finite-h coefficients.

## 9. Complete complex kernel, singularities, and propagation

Use exactly the fixed data of F2:
I=[r_-,r_+], a_*=r_--delta_+>L,
max(tau,sigma_+)+epsilon<log(a_*/L),
and the strictly smaller positive delta_-,sigma_-.
Let D_+=D_(I,delta_+) and Q_+=Q_(sigma_+).

For clarity, an explicit bound for every Hankel degree follows
from its finite elementary expression. Write
h_a^(1)(w)=-i(2a-1)!!w^(-a-1)B_a(w),
B_a(w)=exp(iw)sum_(m=0)^a(-iw)^m b_(a,m)/m!,
b_(a,m)=product_(q=0)^(m-1)2(a-q)/(2a-q).
For a=0 use B_0=exp(iw) and (-1)!!=1.
This expression follows by factoring the highest inverse power
out of the finite spherical Hankel formula; equivalently it
satisfies the three-term spherical recurrence and the two
elementary initial functions.

For a>=1, all factors in b lie in [0,1], and
0<=1-b_(a,m)<=sum_(q=0)^(m-1)q/(2a-q)
                    <=m(m-1)/(2a).
On |w|<=W, comparison with exp(-iw), including the omitted
m>a tail bounded by a^(-1)sum_m mW^m/m!, gives
sup|B_a(w)-1|<=C(W)/a,
C(W)=exp(2W)(W²/2+W) being sufficient.
This is uniform on a complex disk. Applying Cauchy to this
difference on a slightly larger disk also controls derivatives.
It justifies the full DtN compact perturbation used in section 4.

For each real b>0 all denominators h_a^(1)(kb) are nonzero by
the Wronskian. For sufficiently large a the preceding bound
makes B_a(kb) bounded away from zero and B_a(kz) bounded on
the closed D_+. Every remaining degree is a finite rational-
exponential function with no pole in D_+ because z stays away
from zero. Taking the maximum of those finitely many suprema
and the large-degree bound yields
M_a(b)=sup_(z in D_+)|h_a^(1)(kz)/h_a^(1)(kb)|
 <=C_rad(k,b,I,delta_+)(b/a_*)^(a+1)
for every a>=0. Thus low outgoing degrees are explicitly paid.
Cauchy on disks inside D_+ gives
sup_I|partial_r^q ratio|<=q!delta_+^(-q)M_a(b);
on the smaller radial tube the denominator is instead
(delta_+-delta_-)^q.

For omega in the complex quadric write t=asinh|Im omega|.
The bilinear equation omega·omega=1 gives
|Re omega|=cosh t and Re omega perpendicular to Im omega.
Polynomial continuation of the addition formula gives
sum_m|Y_(a,m)(omega)|²
 =(2a+1)P_a(cosh(2t))/(4pi)
 <=(2a+1)exp(2at)/(4pi).
The last inequality can be verified from
P_a(cosh v)=(2pi)^(-1)int_0^(2pi)
                   (cosh v+sinh v cos theta)^a dtheta.
Its generating series integrates to
(1-2q cosh v+q²)^(-1/2), which identifies the polynomial.
This proves the needed complex angular estimate for every degree.

At a real source xi the sums of squared evaluations and
spherical gradients are respectively
(2a+1)/(4pi), a(a+1)(2a+1)/(4pi).
The second is rotation invariant, and its integral is the
eigenvalue times the L² norm of the complete basis.
Cauchy--Schwarz and the physical source derivative factor 1/L
therefore give the constants K_+, K'_+ in F5 exactly.
Their series converge: the terms have a polynomial factor
times exp[-(log(a_*/L)-sigma_+)a].
The strict F2 margin pays this exponential gap, including the
first source derivative. Locally all further observation
derivatives follow by Cauchy on smaller tubes.

Consequently F4 defines a bounded jointly holomorphic full
kernel on D_+ times Q_+, with its physical source-tangential
derivative bounded by K'_+. Integration against any finite
complex measure gives a bounded map of norm at most K_+.
All modes are retained. On the real exterior it is the usual
outgoing Poisson solution by its harmonic coefficients and
uniqueness, so it is the continuation of the actual kernel.

There is also a single physical complex domain. For x=z omega
in this product, x·x=z² with Re z>0. Such a square never lies
on the nonpositive real axis. The principal square root r(x)
equals z and omega=x/r(x), giving a holomorphic inverse of
the product map. Hence the physical image Omega in F3 is
one domain, without independently chosen incompatible germs.

The distance to a real source is equally controlled. If
u=omega·xi, then u lies in the filled ellipse with semiaxes
cosh t and sinh t. The roots lambda,lambda^(-1) of
lambda²-2u lambda+1=0 have moduli between exp(-t) and exp(t).
Indeed a root of modulus R>exp(t) would express u on an
ellipse with both semiaxes strictly larger; it lies outside
the filled allowed ellipse. At t=0 the interval case has
unit-modulus roots. For |q|exp(sigma_+)<1, set
LogD²=-sum_(m>=1)q^m(lambda^m+lambda^(-m))/m.
The parentheses are polynomials in u, as follows from their
second-order recurrence, and are bounded by 2exp(m sigma_+).
The series converges on the entire required range. Its
exponential is 1-2qu+q², and
D=exp(LogD²/2) is nonzero and equals 1 at q=0.
F2 ensures the strict inequality for q=L/z uniformly.
Thus zD(L/z,omega·xi) is a single nonvanishing distance
branch, agreeing with the positive real distance.
The Poisson kernel is defined by its full convergent series;
neither hidden numerator singularities nor extra branch
choices are being excluded by declaration.

The coefficient space F1 is the weighted l1 sum of complete
finite-dimensional l2 spaces and is Banach. The radial space
F6 is the weighted l1 sum of C^j(I;C^(2a+1)), with every
derivative from 0 through j included, so it too is Banach.
The measure-to-coefficient estimate is
||u_a(r)||_2<=L^(-2)||nu||_TV
 |h_a^(1)(kr)/h_a^(1)(kL)|sqrt((2a+1)/(4pi)).
Summing its derivative versions gives exactly K_j in F7;
physical source differentiation gives K'_j. The strict gap
log(a_*/L)-tau pays all fixed polynomial weights and all
finitely many derivatives. No uniformity in j is claimed.
For any rho>L and tau<log(rho/L), choose I short around rho
and then small delta_+,sigma_+,epsilon to obtain all of F1's
claimed single-sphere range.

For the continuation F8, degreewise evaluation gives the
operator constant
sup_a M_a(rho)exp(sigma_+a)sqrt((2a+1)/(4pi))
                  exp(-tau_0a)(1+a)^(-s_0).
It is finite under F9, since the inward radial ratio can
spend at most max(0,log(rho/a_*)) of exponential width.
The remaining epsilon_0 margin pays the polynomial factor.
The full series is holomorphic and agrees with the outgoing
solution on a real exterior overlap, hence supplies its
continuation. Radial Cauchy estimates on D_- cost
j!/(delta_+-delta_-)^j. This is not a bounded continuation
assertion for arbitrary smooth data.

## 10. Transport of actual errors into the complete wall space

At the same real tuned root let
nu_(h,j)=t_h^(-1)Tr_(S_L)w_j^phys dS.
Section 6 proves a common total-variation bound, convergence
of the mass on each actual aperture, and support within
geodesic distance d_h<=C_l h/k of the corresponding center.
Those are separate facts about a measure; convergence to
Dirac in total variation is not asserted.

For each column the exact Poisson representation and a
short real source-sphere geodesic give
||Htilde_(h,j)-H_j||_(X_+)
 <=K_+ epsilon_mass(h)+d_h K'_+ M_TV.
The first term compares the full aperture masses, and the
second compares the kernels on the aperture; neither is a
norm of the measure difference to a Dirac mass.
Combining the n columns costs sqrt(n), exactly F12.
Using K_j,K'_j instead gives the full radial-derivative
target estimate. This establishes positive-h complex
column errors, rather than only analytic regularity of
the limiting columns.

The complementary difference q_h=v_h-V_e is homogeneous
and outgoing for r>L with ambient H¹ norm O_l(h^(3/2)).
Choose the fixed b specified after F12:
L<b<a_*exp[-max(tau,sigma_+)-epsilon/2].
F2 makes this interval nonempty. A fixed-sphere trace bound
gives ||q_h(b omega)||_(L²(domega))<=C_trace C_l h^(3/2).
The full outgoing expansion and Cauchy--Schwarz over every
degree and magnetic index bound its X_+ norm by that
quantity times
[sum_a M_a(b)²(2a+1)exp(2sigma_+a)/(4pi)]^(1/2).
This series is finite since b exp(sigma_+)<a_*.
For F6 the corresponding multiplier is
[sum_a exp(2tau a)(1+a)^(2s)
 (sum_(q=0)^j sup_I|partial_r^q
     [h_a^(1)(kr)/h_a^(1)(kb)]|)²]^(1/2).
Here no angular evaluation factor is needed, because the
target already uses coefficient-vector l2 norms.
This proves the specified C_bg h^(3/2) estimates, with all
low and high background modes retained.

The background itself is V_e=p_e-P_L[p_e|S_L].
The plane is entire and bounded on the fixed tube.
Its F6 membership follows by expanding
sum_(v>=0)(ikr)^v(e·omega)^v/v!: its degree-a projection
vanishes for a>v and each projection has L² norm at most
sqrt(4pi). After q radial derivatives, the remaining
factorial (v-q)! dominates the sum of all weights for a<=v,
bounded by (v+1)^(s+1)exp(tau v).
The Poisson term has already been treated. Thus the actual
full field, including the original incident plane, belongs
to the declared spaces.

Now take the complete finite wall atlas in F10.
Its closed larger chart images lie in the smaller common
radial/angular tube, so the one inverse r,omega is valid
on every chart. Composition of u in X_+ with a chart
is holomorphic on D²_(R_nu), bounded by ||u||_(X_+),
and equal on every complex overlap.
Restriction to D²_(r_nu) therefore has norm at most one.

For completeness, H^infinity on any of these polydiscs
is Banach by uniform convergence and local holomorphic
convergence. Their finite product is Banach. Each equality
at an overlap is the kernel of a continuous difference
of point evaluations. The intersection of all these
kernels is closed. This proves completeness of
A_(Sigma,atlas), even if there are infinitely many overlap
conditions. The smaller real patches cover the entire
wall. A holomorphic function vanishing on a real open
patch of its two chart variables vanishes identically,
by applying one-variable uniqueness successively;
hence the complex chart data are uniquely determined
by the whole real trace. Cauchy on each larger polydisc
gives the mixed derivative bound F11 with
alpha!/(R_nu-r_nu)^(|alpha|).

Every fixed compact analytic wall outside B_L has such an
atlas, with wall-dependent widths. Enclose its radii in
the interior of I and choose sufficiently small positive
tube widths for F2. At every real point, a real analytic
parametrization has a holomorphic extension. An invertible
two-coordinate derivative minor yields a locally injective
holomorphic coordinate projection and thus an embedding.
A sufficiently small closed polydisc has image inside
the smaller common tube by continuity and the positive
radial branch. Choose still smaller real neighborhoods,
extract a finite cover, and take nested radii
t_nu<r_nu<R_nu. This gives exactly the atlas in the
statement. It supplies no common atlas width for arbitrary
analytic walls. Uniform statements require a family with
the supplied common margins and chart bounds.

Finally insert F12, the C_bg estimate and section 8 into
the response error identity. It yields
||U_h-(V_e+Hc)||_(X_+)
 <=C_bg h^(3/2)+e_H(h)||c||_2
                    +(||H||+e_H(h))e_c(h).
All constants are fixed before h, and the right side
tends to zero. Applying the bounded whole-wall restriction
gives exactly the same right side in A_(Sigma,atlas).
The F6 and F1 versions follow from their corresponding
column and background bounds. A fixed smooth wall uses
its complete Sobolev trace operator instead; its trace
constant need not be one. No moving-wall derivative or
uniform family estimate follows from this restriction
argument without further hypotheses.

## 11. Additional carrying claims and their precise source scope

For the six-port construction set Re Z=0. Then Z=-ikG_h,
and the finite-h invertibility already proved makes G_h
positive. Reciprocal loading and its reality give
int_(S²)b_h(e)b_h(e)^*de=16pi²G_h.
Consequently, for alpha=(i/k)G_h^(-1)b_h,
int alpha alpha^*=(16pi²/k²)G_h^(-1).
Taking traces after F_h and after the even projection
Pi_ev gives exactly carrying S1 and S2:
int||F_h alpha||²=48pi²/k² and
int||Pi_ev F_h alpha||²
 =(16pi²/k²)tr(G_h^(-1)F_h^*Pi_ev F_h).
The trace fraction lies in [0,3] because the even projection
is a positive contraction. These are actual original-plane
averages, not independent choices of modal amplitudes.
A continuous function on connected S² takes its average
value; thus the stated finite-h directional consequence
and rotation are legitimate. Nonvanishing at each h would
not alone supply a uniform even fraction.

The exact six-port limiting column is
H_j=gamma(c_(j,+)P_(Le_j)-c_(j,-)P_(-Le_j)).
On a centrally symmetric collar its even part is
gamma(c_(j,+)-c_(j,-))(P_(Le_j)+P_(-Le_j))/2.
If one opposite pair is imbalanced the even column operator
E is nonzero, since its boundary Dirac distribution is
nonzero and the outgoing Poisson map is injective.

Let M=A-ikG and g_*=lambda_min G. The reciprocal load
covariance gives
int||E M^(-1)Bload(e)||²de
 =16pi²tr(E M^(-1)G M^(-*)E^*).
Positivity of G and
||E||_HS=||E M^(-1)M||_HS
 <=||E M^(-1)||_HS||M||_op
give the carrying lower bound
16pi²g_*||E||_HS²/||M||_op².
A fixed direction therefore has norm at least
sqrt(4pi g_*)||E||_HS/||M||_op.
The coefficient inverse has operator bound 1/(kg_*)
and Frobenius bound sqrt(3)/(kg_*).
The complete normalized response convergence makes this
an actual positive even correction and finite upper bound
for all sufficiently small h, in the stated Hilbert collar.
The lower bound depends on the imbalance.

The further target shift from zero to t_h²A changes B by
O(t_h²); the bounded ordinary column derivative gives
relative O(t_h). The relative column errors eta_W,eta_F
from section 6 and the separate background error therefore
give the carrying S4 bound
C[h^(3/2)+eta_W+eta_F+t_h].
This preserves its entire source conclusion. No assertion
about the candidate quartic wall being zero has entered it.

The historical DGM, AFT and AO discussion in the source
is not a premise here. No logarithmic resonance result,
single simple real mode theorem, or sealed-tube theorem
has been transferred as a black box to these complex
outgoing multiplets. Sections 6.1--6.5 supply the required
replacement in its actual receiving solution space.

## 12. Order of choices and the conditional second-wall consumer

The legal finite source result has the following order.
First fix the original k,d, finite l, complete cavity frame,
ports and their separation, beta box, actual smoothing,
cutoffs, and enclosing truncation sphere. Then fix a
compatible c and one finite real symmetric A, and choose
a proper rotation O with Oe=d. Fix the observation tube,
its strict margins, every derivative order and polynomial
weight, and the entire wall atlas if used. Only then take
h sufficiently small for the complement, root, relative
aperture error, Gram inversion and observation tolerance.
Compact beta boxes and bounded Frobenius A sets allow
the uniformity stated at this fixed l.

A phase-conditioned construction of A may diverge as
rank(X) degenerates. Neither its small-h threshold nor
the complement threshold has a degree-uniform bound.
R_l grows at least linearly with l/k, Delta_l<=2k²/l,
and for a fixed physical offset delta the available
sphere width satisfies tau<log(1+delta/L_l)->0.
Enlarging the observation radius proportionally changes
the physical target. The polynomial radiation estimate
does not resolve these separate costs. Thus there is
no joint l/h construction and no whole-family density
or nondensity theorem.

For any fixed complete candidate wall in the allowed
collar the remaining residual is the whole complex
trace of V_e+Hc, in its declared target. The proof gives
the actual positive-h error relative to that residual.
A model residual of zero would only imply convergence
of the actual residual to zero, not its exact vanishing.

The usual sufficient Newton budget would require a
separately supplied real Banach-space right inverse
with norm C_inv, derivative Lipschitz constant C_der,
and legal parameter radius r, with
||R_0||+error(h)<r/(2C_inv), C_inv C_der r<=1/2,
plus its complete-range and geometric hypotheses.
These are explicit conditional data, not consequences
of the Schur inverse.
The full shape derivative consists of the outgoing
response to -v_- partial_nu U on the moving inner wall
and the evaluation term v_+ partial_nu U on the candidate
outer wall, with real velocities and every source and
wall part included.

There is an independent linear range warning. On a
regular zero-wall patch, q=partial_nu U is nonzero.
The real projection r->Im(conjugate(q)r) kills q v_+
for any real outer-wall velocity. The variations from
a finite number of inner parameters have a finite-
dimensional image under this projection. A nonzero
smooth real test on that patch annihilating those
finitely many functions gives a nonzero cokernel
functional on all smooth complex traces.
This prevents an unrestricted smooth complex-trace
right inverse for that finite-parameter-plus-outer-wall
map. It does not rule out isolated nonlinear roots or
a compatible-residual construction. No division by q
at its critical zeros is performed.

Finally suppose, as an additional premise, that for
some actual positive h the actual coefficient-one
field U_h vanishes on the entire boundary Sigma of
a legal outer obstacle containing closure(D_h) with
positive separation. Its restriction to the full
outer exterior solves the same homogeneous Helmholtz
equation, is zero on the whole wall, and has exactly
the original plane plus its outgoing part.
Full exterior uniqueness identifies it with the outer
obstacle's total field. The two distinct legal bodies
then have equal entire complex FF4.
This implication is the complete conditional consumer;
none of the preceding approximation or classification
arguments supplies its premise.

All main conclusions A--F and the bounded source synthesis
in G, as well as the complete carrying source conclusions,
have now been reconstructed within this proof attempt.
The original pair remains open. This is an independently
written unverified proof, not an accepted graph fact and
not an authorization to call a gate.
<!-- END FILE P.md -->

<!-- BEGIN FILE NORM_INTERFACE_AUDIT.md -->
# Backwards audit of the complete independent reconstruction

Status: independent mathematical advice and proof attempt, unverified.
The proof is P.md; this table is not a substitute for it.

| Interface | Independent reconstruction and exact cost |
|---|---|
| Full product map | Frobenius adjoint counts both off-diagonal terms. The positive Gaunt coefficients and dimension equality prove surjectivity; the singular-value bound yields the geometric L² inverse. |
| Geometric inverse | The map Sym_n(F) to E_l(L²) has bound sqrt(2pi)/k². This is not an inverse acting on C^n. |
| Fekete evaluation | Column L² bounds first yield Frobenius sqrt(4pi n), then the operator bound. Separation is a minimum-distance bound, not coverage of all low degrees. |
| Schur size and derivatives | Vector residual estimate gives operator O_l(h³); Frobenius costs sqrt(n). Derivatives and Hessian have the stated L²-to-Frobenius norms. |
| Nonlinear root | Separate quarter-margins at zero and across the root ball yield total 1/(2a0), preserving the exact 2a0 Lipschitz constant in C2. |
| Affine carrier | Sym_3 trace/traceless Frobenius decomposition gives 5/(4k²). The six shape coordinates do not change the three-dimensional coefficient inverse. |
| Full complement | Ambient H¹ dual-to-H¹ inverse contains every complementary mode. Its fixed-l threshold and constant are not made polynomial by D4. |
| Physical forcing and load | Density is (phi_j/J) composed with the inverse ambient map. Wronskian evaluation is outside the entire source and yields 4pi f_j(-e). No incident amplitude is rescaled. |
| Gram | Exact Hermitian flux plus complex symmetry gives a real symmetric full Gram. No cross term is discarded. Operator Gram perturbation is a product estimate; Frobenius would cost sqrt(n). |
| Receiving energy | Coercivity is proved only on homogeneous outgoing receiving solutions. Cut-reflection extension, point-removal density, full exterior uniqueness and compact perturbations justify it. |
| Relative aperture | Exponential weighted estimate precedes cell normalization. Both complete cells and all reflected modes remain; higher incoming modes are controlled in their energy sequence norm. |
| Same root | Holomorphic radius c_l h² and uniform t_h column bound give t_h/h² derivative. Coordinate aggregation costs sqrt(d_l), or sqrt(6) in the carrier. The actual O(h³) root changes columns by O(h t_h). |
| Square and rectangular ports | E is n by n, W=diag(w_p), R0=gamma_l WE invertible real. R_m is m by n; only its complex range is claimed, with rank at most n<m. Exactly n ports are implemented by the main geometry. |
| Radiation lower bound | The degree-l block supplies only a lower bound on the full Gram. All other blocks remain positive additions. The real Hankel square identity yields D4. |
| Coefficient inverse | Operator norm <=1/(kg); Frobenius <=sqrt(n)/(kg). The A=0 test checks the distinction. The actual inverse uses 2/(kg) after an operator Gram error g/2. |
| Passive classification | Kernel compatibility and symmetry are both kept. Rank two reduces to the optical scalar; rank one keeps the full vector condition; the zero case needs b=0. A's conditioning is not uniform near rank degeneration. |
| Columns to Banach target | Individual column errors cost sqrt(n) to give F12. No array-of-functions Frobenius convention is used. |
| Radial/angle domain | Principal radial square root is global on the full stated image. The distance logarithm uses symmetric polynomials in the two ellipse roots and excludes zeros on the entire tube. |
| Hankel degrees | Uniform complex B_a estimate controls the tail; finitely many low degrees are included in C_rad. Numerator zeros are harmless and real denominators are nonzero. |
| Source derivatives | Complete gradient addition sum, physical factor 1/L and the strict exponential margin give K'_+, K'_j. |
| Complete targets | Weighted l1-of-l2 sphere space and weighted l1-of-C^j radial space are Banach, with derivative orders 0 through j. |
| Propagation | F2 pays both tau and sigma_+. F9 explicitly pays any inward logarithmic loss plus epsilon_0. No continuation from arbitrary smooth data is asserted. |
| Wall restriction | Fixed finite embedding charts have closed larger images in a common smaller tube. All complex overlaps are enforced by closed evaluation conditions. Norm <=1; derivatives cost the explicit R_nu-r_nu gap. |
| Fixed versus uniform wall width | Every fixed compact analytic wall admits some widths by finite covering and shrinking. A family needs common prescribed margins and atlas bounds. |
| Actual wall error | Aperture mass plus variation bound gives F12; a fixed intermediate sphere gives the full background error; the exact coefficient equation gives F13. Restriction transports this same positive-h error. |
| Carrier even correction | Exact original-load covariance and an HS inequality with denominator ||M||_op² give its fixed-direction positive correction. No extra free modal vector is selected. |
| Final consumer | It requires the actual positive-h full field to vanish exactly on the entire legal outer wall. Convergence and a limiting model zero do not establish this. |

Stress tests performed in written reasoning:
1. A=0 and positive G with dimension greater than one force the Frobenius
   factor; the revised estimates pass.
2. c=e_1, G=I, b=-i e_1+i e_2 passes the scalar optical identity but
   fails rank-one compatibility; the revised classification excludes it.
3. Low Hankel degree a=0 and complex radial points are included in the
   finite-head estimate; no real-axis asymptotic is used for them.
4. The angular ellipse's exterior root bound checks the nonvanishing
   distance branch, including the t=0 interval.
5. Aperture measures cannot approach nonzero Dirac masses in total
   variation; the revised proof uses mass convergence and separate
   bounded variation instead.
6. The L² background trace alone cannot continue inward arbitrarily;
   the intermediate sphere b is explicitly below a_*exp[-max(tau,sigma_+)].
7. A model trace error tending to zero has no exact-zero implication;
   the conditional consumer keeps that premise separate.

These are internal checks within one complete proof attempt. None is
promoted to an accepted fact, and none replaces the designated whole gate.
<!-- END FILE NORM_INTERFACE_AUDIT.md -->

<!-- BEGIN FILE SOURCE_LEDGER.md -->
# Source and status ledger

Worker stage11a; task C1 independent whole reconstruction of n32.
Only this assigned bounded task was pursued. No gate or retry, new actor,
goal change, model/account change or mathematical computation was made.

## Exact source

The current author source is native proof_attempt 8ff0b1033bc06564,
status unverified, fact_id=null. Its full 171527-character evidence was
retrieved through gm_get. The whole NATIVE_GM_EVIDENCE.md source file
equals that returned evidence exactly. Each of the eight embedded FILE
blocks reproduces its source file after restoring the single final LF
omitted by that publication's block serialization. No other whitespace
or Unicode normalization was applied. The checks are in
source/NATIVE_SOURCE_READBACK.json.

The independently computed source SHA256 values are:
- S.md: b8de9286264cec4337024b99aa0e3e309dc81956e7cfba2cbc30edbb977b51a4.
- P.md: ad2456bb04968c414bbe88bc70739d20729e8180aed3332dcc2f2f88f5b77a9c.

Both have byte-preserved snapshots under source/. The unchanged main
statement is also S.md in this packet. CARRYING_STATEMENT.md is the
complete corrected N27 statement. Its paired source proof is preserved
under source/N27_P_CORRECTED.md. P.md in this packet is newly and
independently written, not a renamed copy or three-line patch.

The actual old VERIFICATION.json was read completely and copied to
source/OLD_VERIFICATION.json. It records wrong, one critical error and
two gaps, native d19223a115891ee3, against the old bytes. Neither its
uncensured modules nor old independent advice is an accepted predecessor.

PREDECESSORS.json in the author packet is empty. Fact searches were
performed before reconstruction. No accepted fact was invoked by this
proof; it contains its own carrying arguments and the external classical
inputs specified below. Current control cards are scope awareness,
not mathematical premises.

## Independently checked external inputs

1. Negro--Oliveira e Silva, arXiv:2107.14273v2, Appendix A Lemma 8.
   Native search_arxiv_theorems returned its exact rational-order
   noncoincidence statement. The arXiv version page identifies v2,
   10 March 2022, as current. The exact v2 PDF was downloaded into
   downloads/2107.14273v2.pdf and extracted once beside it.
   Appendix A definitions, recurrence/zero context and Lemma 8 were
   read. This appendix attributes the result to Watson §15.28; it
   does not contain that classical proof, and I did not read Watson.
   The application is only to rational half-integer orders with
   positive integer differences. The statement and source are
   explicitly included in independent P section 2.

2. DLMF 34.3.5 and 34.3.21, primary formula pages.
   Read the zero-index triangle/parity factorial formula, definition
   J=j1+j2+j3 and the complete triple-Legendre integral. The
   specialization j1=j2=l,j3=2s is recorded in P section 2.
   No nonzero magnetic-index theorem is used.

3. DLMF 10.49.17--18, primary formula pages and their local context.
   Read the coefficient definition and complete sum of squares.
   P section 7 uses it only for real z>0. Complex estimates in
   P section 9 are derived from the explicit finite Hankel expression,
   with low degrees treated separately. The current formula pages
   were checked; no independent DLMF release-number claim is made.

The old context-only arXiv:2310.19585 product citation is not a premise
of this reconstruction. DGM/AFT/AO historical transfer discussions were
read as parts of the full source proof, but their papers were not
reopened and none supplies a black-box aperture theorem here.

The project's Do not cite / superseded section was checked. No private
draft was sent to an external service; the only mathematical query
sent externally was the public Bessel noncoincidence theorem.

## Scope and provenance discipline

The source's complete actual finite-l conclusion is retained.
The original fixed k,d, coefficient-one plane and complete FF4
consumer are unchanged. Exactly n square ports are physically
implemented, with the separate original three-column/six-port
carrier at its own scope. No arbitrary rectangular physical
extension is inferred.

The accepted R019/C093--C095, C127/C128 and analytic-neighborhood
uniqueness results mentioned by TASK are not premises, not re-proved,
and not downgraded. Their existing credit and exact scopes are
retained. In particular, no conclusion excludes all analytic
nonspherical target walls.

All mathematical work is an unverified proof attempt. The publication
and readback establish what bytes were shared, not that the
mathematics was accepted.
<!-- END FILE SOURCE_LEDGER.md -->

<!-- BEGIN FILE READ_LEDGER.md -->
# Personal read ledger — stage11a

This records this session's reads only. It does not inherit the author's
reading credit, the previous review's credit, or sibling proof acceptance.

| Object | Actual read and use |
|---|---|
| TASK.md | Complete current assignment, including no-gate and bounded-endpoint restrictions. Copied under source/. |
| query-memory skill | Complete; current TASK prohibition on private memory superseded its default recall suggestion. |
| obtain-immediate-conclusions skill | Complete procedure read for orientation; no separate trivial fact was generated. |
| direct-proving skill | Complete; used for the independent reconstruction of the full dependency chain. |
| construct-counterexamples skill | Complete; its algebraic and analytic stress-test procedure informed the backwards audit. |
| search-math-results skill | Complete; used for the narrow primary-source check of the exact imported Bessel theorem and special-function identities. |
| Native gm_search | Current n32 source/completion summaries and old rejection summaries. These were awareness only. Initial large combined search output was truncated and is not counted as full reading of every returned statement. |
| Native gm_get 8ff0b1033bc06564 | Full evidence retrieved and bound exactly to the source's whole native evidence file. The file blocks were then checked against the actual packet files. Reading credit comes from the full file reads below, not merely retrieval. |
| Main source S.md | Complete lines 1--556, in two chunks 1--280 and 281--556; no remaining truncation. |
| Assembled source P.md | Complete lines 1--2207. Initial 1--380 output had a middle truncation; explicit rereads 1--89, 90--280 and 281--380 removed it. Other uninterrupted reads: 381--800, 801--1240, 1241--1640 and 1641--2207. |
| Corrected N27 statement | Complete, embedded in assembled P lines 24--238; standalone copy preserved. Three columns, six mouths, all original-load and even-correction assertions read. |
| Corrected N27 proof | Complete, assembled P lines 240--1207, including §§1--11 and every subsection of §10A. |
| Corrected main proof | Complete, assembled P lines 1209--2207, including the entire new §7A at 1715--2001. |
| Source RESULT, CHANGE_MAP, NORM_AUDIT, SELF_AUDIT, SOURCE_LEDGER, EXTERNAL_REFS, PREDECESSORS | Complete; audit materials are not correctness premises. PREDECESSORS is []. |
| Actual old VERIFICATION.json | Complete summary, one critical error, two gaps and repair hints. Its verdict remains attached to old bytes. |
| Control C_SMOOTH_SOURCE_SEED_RESOLUTION_ARCHITECTURE | Read the displayed source-seed, linked passive-system, spatial-resolution, degree/geometry, full-wall and historical-credit discussion; a combined output was truncated and the 115--204 reread also lost its final part in a combined result. Not claimed as a complete independent proof reading. No theorem from it is used as a premise. |
| Control C_GLOBAL_FAILURE_SYNTHESIS_0115 | Selected displayed discussion and scope/history, including the unresolved multicavity and repair costs. Combined output was truncated; not claimed as a complete read. It did not change the assigned C1 scope. |
| Fact searches | Completed before reconstruction. Returned candidate titles/statements were screened; the first oversized output was not read in full. No accepted predecessor was invoked. |
| fact_get 5548e170a60211ff | Retrieved; only its opening statement/identity preview was inspected to identify an unrelated hit. No full-statement or proof-reading credit claimed; not used. |
| GUIDANCE Do not cite / superseded | Exact known file, lines 78--106, read. No source prohibition relevant to the public Bessel/DLMF inputs was encountered. No root strategy edits. |
| arXiv public primary | Exact v2 HTML Appendix A lemma/context and current version page; exact v2 PDF extracted once; text lines 638--700 including Appendix A definitions and Lemma 8 read. The rest of that paper and Watson's proof were not read in this session. |
| DLMF primary | 34.3 local definition J, triangle/parity formula 34.3.5 and integral 34.3.21; 10.49 coefficient/square formulas 10.49.17--18 and local context. |
| Independent P.md | Written in full, then checked against the statement, source scope, norm costs, actual receiver/transfer proof and wall/error chain. NORM_INTERFACE_AUDIT records the backwards check. |

No worker-private memory content was read or written. A file-name-only
listing of this worker's local_memory was issued in the initial parallel
orientation before TASK returned; no listed file was opened or used.
Subsequent work obeyed TASK's prohibition, including for this worker's
own private memory. No other worker's private memory was accessed.

No mathematical computation was run. File copying, hashes, text extraction
and evidence serialization are provenance operations. No actor, gate,
external message, external publication, Goal or account change was made.
The required native project finding is shared awareness only.
<!-- END FILE READ_LEDGER.md -->

<!-- BEGIN FILE EXTERNAL_REFS.json -->
[
  {
    "key": "NOeS22-Bourget",
    "authors": [
      "Giuseppe Negro",
      "Diogo Oliveira e Silva"
    ],
    "title": "Intermittent symmetry breaking and stability of the sharp Agmon–Hörmander estimate on the sphere",
    "arxiv": "2107.14273v2",
    "year": 2022,
    "theorem_id": "Appendix A, Lemma 8",
    "cited_for": "Noncoincidence of positive zeros for rational nonnegative Bessel orders separated by a positive integer; used for the entire spherical cavity kernel.",
    "url": "https://arxiv.org/html/2107.14273v2",
    "grounding": "Native search_arxiv_theorems in this session returned the complete Lemma 8 statement; exact v2 Appendix A and version page checked. Classical proof is referred to Watson, not claimed read."
  },
  {
    "key": "DLMF-Gaunt",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 34, equations 34.3.5 and 34.3.21",
    "cited_for": "Complete zero-magnetic-index factorial formula with triangle/parity conditions, and triple-Legendre integral; specialized to l,l,2s.",
    "urls": [
      "https://dlmf.nist.gov/34.3.E5",
      "https://dlmf.nist.gov/34.3.E21"
    ],
    "grounding": "Both exact primary formulas and local definitions checked in this session."
  },
  {
    "key": "DLMF-Hankel-squares",
    "authors": [
      "NIST Digital Library of Mathematical Functions"
    ],
    "title": "Chapter 10, equations 10.49.17–18",
    "cited_for": "Complete finite positive sum for j_l(z)^2+y_l(z)^2 on the positive real axis, used for the full-Gram lower bound.",
    "urls": [
      "https://dlmf.nist.gov/10.49.E17",
      "https://dlmf.nist.gov/10.49.E18"
    ],
    "grounding": "Coefficient definition and complete sum checked on primary pages in this session; complex estimates proved separately."
  }
]
<!-- END FILE EXTERNAL_REFS.json -->

<!-- BEGIN FILE PREDECESSORS.json -->
[]
<!-- END FILE PREDECESSORS.json -->

<!-- BEGIN FILE PRIMARY_SHA256SUMS.txt -->
b8de9286264cec4337024b99aa0e3e309dc81956e7cfba2cbc30edbb977b51a4  S.md
80eaf6068b4b4a08270902897a0f620f9d4b925c5820d240cc4cbb0cf86e6d06  P.md
711f62207e0a252b7654af4b630afcc92b1e15ef897506ec32431539564aa4ba  CARRYING_STATEMENT.md
7dbc0fbae53c323e1c5aa0e777a3bc6ad933e2f043c1bc2424db6892c0ec6f36  RESULT.md
59eeb36f91e3a059ecce919e6e22d235573a09aeef9e2bccff2d6effc25ec01c  NORM_INTERFACE_AUDIT.md
59abf437038321c39d729afc00e9e040a01fc588985c27fd9ff51175d5ced161  SOURCE_LEDGER.md
f1aca1595569d43f2e67a3e610385c3f2fc0f8ef3e9aec3079d673e728256fbd  READ_LEDGER.md
5fac4c2f6ef0c2fc9cae60ec0663b78847381c076b4170a89c3ff4ef22e7b676  EXTERNAL_REFS.json
37517e5f3dc66819f61f5a7bb8ace1921282415f10551d2defa5c3eb0985b570  PREDECESSORS.json
<!-- END FILE PRIMARY_SHA256SUMS.txt -->
