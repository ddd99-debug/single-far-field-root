# Complete fixed-finite-multiplet actual passive source synthesis

Fix the original k>0 and d in S², and keep p_d(x)=exp(ik d·x) with coefficient
one. Real spherical harmonics are orthonormal for area dω of mass 4π.
Fix a finite integer l≥1, n=2l+1, and a real orthonormal basis Y_1,...,Y_n
of the complete degree-l space V_l. Put

    E_l = V_0 ⊕ V_2 ⊕ ... ⊕ V_(2l),
    T_l f = (∫ f Y_i Y_j dω)_(i,j),
    z_l = first positive zero of the spherical Bessel function j_l,
    R_l=z_l/k,     L_l=(z_l+1)/k.

Matrices have the Frobenius norm unless an operator norm is specified.
Harmonic function norms on S² use the stated orthonormal basis.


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
Norms on compact radial intervals and derivatives require the strict
propagation margins specified in F and in the proof. All assertions below
are for each fixed finite l; constants may depend on k, l, the fixed beta
box, the cutoff and port choices, and the specified observation spaces.

## A. Full matrix space and geometric cost

T_l:E_l→Sym_n(R) is an isomorphism. Its squared singular value on V_(2s)
is, with multiplicity 4s+1,

    σ_(l,s)² = n²/(4π) a_(l,s),       0≤s≤l,
    a_(l,s) = [(l+s)!/(s!²(l-s)!)]²
               (2s)!²(2l-2s)!/(2l+2s+1)! >0.                 (A1)

Every σ_(l,s)≥1/sqrt(8π). In particular

    ||T_l^(-1)M||_2 ≤ sqrt(8π)||M||_F,
    ||T_l^(-1)M||_(C^r) ≤ C_r(1+2l)^(r+1)||M||_F.          (A2)

The kernel on all real L²(S²) is exactly E_l^⊥. There are no other matrix
constraints, apart from symmetry. The finite geometric control basis can
be the real harmonics of degrees 0,2,...,2l: precisely (l+1)(2l+1)
controls. A normal velocity R_l f has the closed-cavity derivative

    D Z_closed[f] = -2k² T_l f.                              (A3)

Thus its inverse L² cost is at most sqrt(2π)/k². All these are first-order
statements at the ball; part C supplies the actual nonlinear open-body map.

## B. The whole cavity spectrum and finite positive ports

The entire Dirichlet k² eigenspace of B_(R_l) is precisely V_l times
j_l(kr), with no other angular or radial modes. Its real orthonormal frame
φ_j=N_l j_l(kr)Y_j has normal derivative q_l Y_j, where
q_l=N_l k j_l'(z_l) and q_l²=2k²/R_l³.

Writing z_(a,b) for the b-th positive zero of j_a, the actual complementary
gap and form-inverse cost can be taken as

    Δ_l = min_(a,b)≠(l,1) |k² z_(a,b)²/z_l²-k²| >0,
    J_l = sup_(a,b)≠(l,1)
          (1+k² z_(a,b)²/z_l²)/|k² z_(a,b)²/z_l²-k²| <∞.     (B1)

No l-independent gap is claimed. In fact

    Δ_l ≤ 2k²/l,       J_l ≥ 1+l(1+k²)/(2k²),
    sqrt(l(l+1)) < z_l ≤ 2 sqrt(l(l+1)+π²).                 (B2)

Choose n points ξ_p on S² maximizing |det(Y_j(ξ_p))|. This maximum is
nonzero. With E=(Y_j(ξ_p))_(p,j),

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

Fix T>L_l. In the reference zero-extension space V_h⊂H¹(B_T), remove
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
    ||D_f Re Z(h,0)+2k²T_l|| ≤ C_l h^(3/2),
    ||D_f² Re Z|| ≤ C_l.                                   (C1)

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

    y_p=L_l ξ_p,    w_p=exp(μβ_p)>0,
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

with the rank-one and zero-vector restrictions above. The n Fekete ports
have an invertible real matrix of weights W E, so no additional linear
restriction on their complex port coefficients remains; (E2) survives
that real change of coordinates. For more than n ports their coefficients
also have to belong to the complexification of range(W E).

## F. Full analytic interface and the original-pair gap

For ρ>L_l, τ>0 and s≥0, define the complete spherical trace norm

    ||u||_(ρ,τ,s)=Σ_(a=0)^∞ e^(τa)(1+a)^s
                    (Σ_m |u_(a,m)(ρ)|²)^(1/2).             (F1)

There is no angular truncation. The column and response approximation
above is valid whenever

    0<τ<log(ρ/L_l).                                       (F2)

For each fixed l and any fixed margin in (F2), every desired positive
error tolerance is achieved by some finite h>0. Explicit full-kernel
norm series, the complete column errors and a finite-matrix perturbation
bound are given in P §§7–8. Analytic continuation to a smaller full
collar and to analytic walls in that collar uses a further stated width
margin. Smooth arbitrary walls may instead use complete Sobolev traces.

There is NO claim of an l→∞ construction. Already R_l→∞ and Δ_l→0.
For a fixed physical separation δ, the common angular width available
from (F2) is at most log(1+δ/L_l)→0. One can retain a positive angular
width by taking ρ_l≥e^(τ+ε)L_l, but both the physical support and
observation geometry then grow. The remaining constants include Δ_l,
full receiver/complement estimates and the fixed-l aperture error modulus;
no usable joint degree/aperture estimate for a single whole-wall root is
proved. Nor does a family of distinct finite optical spheres prove any
non-density statement across changing geometries.

For an enclosing complete legal candidate wall Σ the residual to be
consumed is the WHOLE complex function Tr_Σ(V_e+Hc), with (E2).
No such residual has been proved zero, or below a supplied real nonlinear
repair margin. P §9 records the exact remaining full-function right-
inverse/degree budget. Thus the bounded outcome is a new quantitative
matrix-and-radiation controllability input and an actual passive synthesis
theorem at every finite order, with the original second-wall and
equal-FF4-pair questions still open. R019's historical disconnected
construction and all of its common physical sources are preserved.

For the conditional final consumer, the actual U_(h,e) at some positive h
must vanish exactly on the entire boundary Sigma of a legal enclosing
outer obstacle containing closure(D_(h,f)) with positive separation.
Only then does exterior uniqueness give the same coefficient-one incident
plane and exact full complex FF4 for two distinct legal obstacles. Neither
a model zero wall nor convergence to a model zero wall supplies this premise.

The main synthesis assertion, with all preceding definitions, is therefore:
for every preassigned k>0 and d in S^2, every fixed finite l (including the
specified l=0 endpoint), every fixed allowed port profile and direction e,
and every c satisfying (E2), choose one finite real symmetric A with
(A-ikG)c=b and one rotation Oe=d. Then all sufficiently small positive h
give the legal bodies O D_(h,f_h(t_h^2 A)) and their actual coefficient-one
responses whose body-coordinate fields converge to V_e+Hc in every fixed
complete norm (F1) with 0<tau<log(rho/L_l), with the stated additional
margins for collars and analytic walls. The normalized coefficients obey
t_h alpha_h -> c, the linked actual source/load/full-Gram identities (D1)
hold exactly, and the same-root column limits (D3) and bound (D4) hold.
