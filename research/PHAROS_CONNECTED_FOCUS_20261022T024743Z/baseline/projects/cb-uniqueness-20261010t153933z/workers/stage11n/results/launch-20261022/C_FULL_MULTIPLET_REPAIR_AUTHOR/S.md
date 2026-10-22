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
