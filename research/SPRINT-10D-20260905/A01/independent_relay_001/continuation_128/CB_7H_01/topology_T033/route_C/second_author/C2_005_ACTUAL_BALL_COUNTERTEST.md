# C2-005 — actual sphere-pair countertest to D006's uniform C¹ remainder

AUTHOR_RESEARCH; analytic calculation only. This tests the ORIGINAL D006
product remainder, not its correct L² identity or the corrected formula in
C2-004. Both materials below are lawful CB and SC, use the SAME original
unit plane, and their full forward responses are retained.

## 1. Choose an actual pair; do not prescribe its far field

Take D_1=B_a(0), D_2=B_(2a)(0), for a sufficiently small positive number
with 2ka<1/2. With μ=ω·d, the exact sphere far field in the task's
exp(ikr)/(4πr) normalization is

    F_a(μ)=(4π i/k) Σ_(l≥0)(2l+1)
                     [j_l(ka)/h_l^(1)(ka)] P_l(μ).       (1)

Indeed expand the full incident plane in regular spherical harmonics,
cancel each boundary coefficient with its outgoing h_l term, and use
i^l(-i)^(l+1)=-i in the far field. The scattered field is the complete
outgoing solution and all its boundary modes vanish with the incident
field. No finite-mode approximation defines the material or its field.

The small-z formulas, with z=ka, give

    j_1(z)/h_1^(1)(z)=i z³/3+O(z⁵).

For completeness the full l≥2 tail is controlled, rather than discarded.
The regular and irregular Frobenius solutions in D003 give, uniformly for
integer l≥1 and 0<z≤1/2,

    j_l(z)=z^l/(2l+1)!! (1+e_l),
    y_l(z)=-(2l-1)!! z^(-l-1)(1+f_l),
    |e_l|,|f_l|≤z²/(2l-z²)≤1/7.

The displayed relative bounds also follow by majorizing each recurrence
coefficient by z²/(2l). Since |h_l|≥|y_l|,

    |j_l(z)/h_l(z)|≤(4/3) z^(2l+1)
                               /[(2l+1)!!(2l-1)!!].    (2)

After multiplication by (2l+1)l(l+1), the sum of this bound over l≥2 is
O(z⁵): factor z⁵, use z≤1/2, and sum the remaining factorial-decaying
positive series. This proves the full angular-Laplacian tail estimate at
the pole. Thus (1), Δ_S²P_l=-l(l+1)P_l and P_l(-1)=(-1)^l yield

    Δ_S² F_a(-d)=-8π k² a³+O(k⁴a⁵),
    Δ_S²(F_a-F_(2a))(-d)=56π k²a³+O(k⁴a⁵)≠0          (3)

for all sufficiently small positive a. The statement is an exact analytic
existence conclusion from a nonzero leading coefficient, not a numerical
test or a manufactured near-root. The pair is fixed after choosing a.

## 2. The missing scalar radial term is nonzero for this actual pair

Write F=F_a-F_(2a) and W=U_a-U_(2a). In their genuine common exterior W is
outgoing with far field F. The fixed-surface Green representation supplies
a full inverse-radius expansion. Substituting

    W(rω)=exp(ikr)/(4πr)[F(ω)+A_1(ω)/r+O(r^-2)]

into Helmholtz gives -2ik A_1+Δ_S²F=0. Hence on the backward ray

    W(-rd)=exp(ikr)F(-d)/(4πr)
           +exp(ikr)Δ_S²F(-d)/(8π i k r²)+O(r^-3).

In particular the scalar q(r) defined in C2-004 has a nonzero order-r^-2
leading term. The inverse-radius expansion here is justified by the smooth
compact integration surface; it is not a large-l asymptotic interchange.

## 3. Failure in C¹, preservation in L²

Let P_r(θ)=U_1(-rd)U_1(-rd;-θ)-U_2(-rd)U_2(-rd;-θ). The exact splitting
from C2-004 gives

    P_r(θ)-[F(θ)+exp(ikr(1+θ·d))F(-d)]/(4πr)
        =q(r)exp(ikr θ·d)+E_r(θ),
    ||E_r||_C¹≤C/r².                                  (4)

At any equatorial θ with θ·d=0, |∇_S²(θ·d)|=1. By (3),

    |∇_S²[q(r)exp(ikr θ·d)]|=kr|q(r)|≥c_a/r

for large r, where c_a>0 belongs to this FIXED actual sphere pair.
Equation(4) then has C¹ norm at least c_a/(2r) for sufficiently large r.
It is therefore NOT O_C¹(r^-2). Multiplication by -4π gives the same
countertest for the full derivative difference g_1-g_2. The C⁰ and L²
remainders remain O(r^-2), exactly as C2-004 asserts.

This refutes only the stated uniform stronger-angular-norm remainder. It
does not refute the true source-correlation identity, scalar descent,
finite positive L² ray averaging, or any separately paid nonlinear estimate.
The correction is to retain b(r)=4πr exp(-ikr)W(-rd) exactly, as in C2-004.

## Reproduction and first open carrying arrow

Reproduce by the full sphere expansion (1), the all-mode majorant (2),
the nonzero coefficient (3), and the single equatorial derivative in (4).
No floating arithmetic, optimization, service request or executable
scattering computation was used. The first carrying gap remains useful
full two-material finite correction after its parasitic return, interaction
costs and distinct connected geometry have all been paid.
