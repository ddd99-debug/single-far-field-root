# Complete proof and frozen-source diagnosis

execution_backend: PHAROS. AUTHOR_RESEARCH_UNVERIFIED.
All new calculations form this ONE author object. Direct native inputs:
ac6edaca56e3ddfa (the frozen instance and actual first output);
affc6ad13adab66d and be009316fe50f7a8 (complete source);
9c6765dbbdd8695f (complete inverse, scalar shape transport, Green
kernel, bilinear transpose, fixed-order regularity);
edce6d1507222d53 (physical source and full FF4 identities).
The earlier phase packets and closureadjoint R4 are method leads, not
predecessors. No N37 effective phase actuator is included in this map.

## P1. The two actual derivatives

On G_B, U_B-U_D is outgoing with trace z. Exterior uniqueness from
fact_id 9c6765dbbdd8695f gives U_B-U_D=E_Bz and c=q-Λz.

Let j=Im(conjugate(U)grad U) in Ω. Since k is real,
div j=Im(grad conjugate(U).grad U-k²|U|²)=0. On Γ the zero
complete trace gives j=0. On Σ its normal and tangential components
are respectively J and -K. The divergence theorem on every shell
component gives ∫ΣJ=0.

The actual Eulerian derivatives supplied by native9c, with the
material normals of S, are U_D'=-E_D(q_Da) and U_B'=-E_B(qb).
Differentiating the evaluation at the moving outer wall yields
z'=C_a-bc. The scalar normal derivative obeys

 c'=-ΛC_a+b∂NN U-grad_Σb.grad_ΣU
    =-ΛC_a-Hbc+div_Σ(b grad_Σz)+k²bz,                  (P1)

where H=div_ΣN. The first line uses N'=-grad_Σb. The second
uses the Fermi-coordinate Helmholtz equation, with U|Σ=-z.
The density derivative also includes (dS)'=Hb dS. In differentiating
Im(z conjugate(c))dS, the term -b|c|² is real, the curvature
term cancels HbJ, and k²b|z|² is real. The remaining outer term is

 Im(z div_Σ(b grad_Σ conjugate(z)))=div_Σ(bK).

The difference of the two expressions is
b Im(grad_Σz.grad_Σconjugate(z))=0. This proves S(1).
A tangential wall velocity τ adds div_Σ(τJ) to the density
derivative; it does not remove a normal term.

Exterior uniqueness also gives O_D=O_BT, and therefore

 L(a,b)=O_B(C_a-qb)=O_B(C_a-bc)-O_B(bΛz).               (P2)

This is the original observed derivative, with its complete outgoing
DtN correction. An outer current estimate does not justify deleting
this observed term.

## P2. The whole transpose and the physical shell representation

For a real smooth ψ, bilinear transpose symmetry of Λ from native9c
gives

 ∫Σ ψ I_c a
 =Im∫Σ C_a[ψ conjugate(c)+Λ(ψ conjugate(z))].            (P3)

The separated physical-area Poisson formula
C_a(y)=∫Γ P_D(y,x)q_D(x)a(x)dS_x then gives g_D in S(4).
Surface integration by parts gives g_B=-K.gradψ. The smooth
separated kernel permits distributional continuation to the stated
Sobolev duals; this does not require division by q_D.

Put h_ψ=ψ conjugate(c)+Λ(ψ conjugate(z)) and
W_ψ(x)=∫Σ G_D(x,y)h_ψ(y)dS_y. This field has zero trace on Γ,
is outgoing, and satisfies (Δ+k²)W_ψ=-h_ψ δ_Σ.
Its inner normal derivative is T^t h_ψ.

For the extension Ψ of S, define the piecewise field

 Y_ψ=Ψ conjugate(U) in Ω,
 Y_ψ=-E_B(ψ conjugate(z)) in G_B.

Its traces agree at Σ because conjugate(U)|Σ=-conjugate(z).
Its normal derivative jump, exterior minus shell, is

 -Λ(ψ conjugate(z))-ψ conjugate(c)=-h_ψ,                (P4)

using ∂NΨ=0. A continuous piecewise H² field has distributional
Laplacian equal to its two volume Laplacians plus this derivative
jump times surface area: this follows by integrating by parts on
the two sides against a compact smooth test. Thus

 (Δ+k²)Y_ψ=1_Ω f_ψ-h_ψ δ_Σ.

By the Green normalization, (Δ+k²)V_ψ=-1_Ω f_ψ.
The sum Y_ψ+V_ψ has the same zero Γ trace, outgoing condition
and full source as W_ψ. Their difference solves the homogeneous
complete exterior Dirichlet problem and is zero by native uniqueness.
Consequently

 W_ψ=Y_ψ+V_ψ.                                         (P5)

If Ψ vanishes near Γ, ∂ν_D W_ψ=∂ν_D V_ψ. For a general real
extension with trace μ at Γ, its derivative instead equals
μ conjugate(q_D)+∂ν_D V_ψ. Multiplying the first term by q_D
gives μ|q_D|², which is real. This proves S(4) for either extension.

Extensions exist with a price fixed by geometry. Choose a Fermi
collar of Σ of width ρ_c less than one eighth of its reach and gap
from Γ. In coordinates y+tN, -ρ_c<t≤0, take Ψ=ψ(y)χ(t/ρ_c)
with a fixed real cutoff χ equal to one near zero, with χ'(0)=0,
and zero near -1. Extend by zero deeper in Ω. Each C^j extension
norm is bounded by a finite E_{Ψ,j}||ψ||Cj, obtained by the product
rule and the fixed Fermi atlas; E_{Ψ,j} retains all ρ_c^-j factors.
No part of the whole shell is filled in with an outer solution.

The source f_ψ is smooth up to Σ on its inner side and zero near Γ;
its zero extension need not be smooth across Σ, but it is L² and
compactly supported. The full weak inverse solves it. Local estimates
near the separated Γ give the smooth conormal in (P5). Thus the
argument is also valid at shell eigenfrequencies and does not invert
a bounded-shell Dirichlet operator.

For an actual bounded X functional, the physical-area Poisson
representation gives
λ_X(O_Eg)=Re∫g conjugate(a_E).
Since O_D=O_BT, its inner trace is FORCED to be a_D=T* a_B.
Applying this to the two signs in L proves S(6), including every
annular and sphere derivative inside the X pairing.

## P3. The nonconstant actual source numerator

The far-field kernel of native9c §2, at the original direction -d,
is G_D(x,y)^FF4(-d)=U_D(y;d)=U(y). Hence

 F_{V_ψ}(-d)=∫Ω U[(ΔΨ)conjugate(U)
                         +2 grad Ψ.grad conjugate(U)]. (P6)

This is a Green representation of a mathematical source field, not
the use of a second measured or controlled incident plane.

Integrate the ΔΨ term by parts. The boundary term is zero:
on Σ, ∂NΨ=0; on Γ, U=0. The volume expression becomes

 ∫Ω grad Ψ.[U grad conjugate(U)-conjugate(U)grad U]
 =-2i∫Ω grad Ψ.j
 =-2i∫Σ ψ J.                                          (P7)

The last step uses div j=0 and the COMPLETE zero inner-wall trace.
This proves S(5), including its vanishing real part.

If two extensions are used, their difference δΨ vanishes at Σ and
has zero normal derivative there. The piecewise field δΨ conjugate(U)
inside Ω and zero outside Σ has zero Γ trace and is outgoing. Its
equation is 1_Ω[Δ,δΨ]conjugate(U), with no Σ distribution.
Its negative is the corresponding difference of the two V fields.
Its far field is zero and its Γ conormal is
-δΨ|Γ conjugate(q_D); multiplication by q_D has zero imaginary
part. This verifies extension independence directly.

For ψ=1 one may take Ψ=1 on all Ω. Then f_ψ=0 and V_ψ=0,
while W_1=conjugate(U) in Ω and -E_B(conjugate(z)) outside.
Its Γ derivative is conjugate(q_D). In particular

 T^t[conjugate(c)+Λconjugate(z)]=conjugate(q_D).          (P8)

For a collar-supported extension of the SAME constant test, V_1
need not vanish inside Ω, but has zero far field and the same real
alignment at Γ; (P7) and (P8) remain consistent.

This is the geometric cancellation available at the inner wall.
It cancels the multiplication term μ conjugate(q_D), for EVERY
real test extension, not just the constant mean. It does not cancel
the commutator field for a nonconstant test. The first variation of
the current's normal flux on the inner wall makes the same point:
its possible term Im(conjugate(U')q_D) equals
Im(-a|q_D|²)=0, because the shape velocity is real. All influence
on the outer current must still pass through the induced complete
field E_D(q_Da).

The remaining source-specific implication would be a quantitative
relation between Im(q_D∂ν_D V_ψ) on Γ and F_{V_ψ}(-d), possibly
with the full outer column. The phase condition on the former is
one real condition, not zero complex Cauchy data for V_ψ. Neither
exterior uniqueness nor (P7) proves that relation. P5–P7 below
replace it by a finite actual-source test with rigorous tails.

## P4. Complete native source and forward relative bounds

This paragraph rebuilds the carrying source bound; R3 is not cited
as a correctness premise. Use native ac6 §§7–8 and affc §§1–2,6 at
their exact finite-instance scope.

Let B0 be the original torus of major radius 32/k and minor radius
8/k, W0 its paid original-plane continuation, C_δ its inward
parallel housing, Γ_δ=∂C_δ and g=W0|Γ_δ. Let E_δ be its full
outgoing Dirichlet solver. The old original-plane continuation is
used only on K_δ={dist(x,∂B0)≤δ/4}. Native ac6 ensures the actual
first-output Σ and a sufficiently thin collar around it lie there.
Choose the collar for Ψ inside this set as well. This avoids any
need to continue the NEW outer field inward.

Let t_h=h³exp(-μ_ch/h). Write w_h for the three physical lifts,
v_bg for the COMPLETE complementary field, F_h=w_h^infinity for
their ordinary-far-field columns, and retain the original equations

 Z_h=t_h²A_n-ikG_h, G_h=F_h*F_h, b_h=4πF_h(-d),
 Z_h α_h=b_h, U_D=w_h α_h+v_bg.                          (P9)

The infinite complementary field and all volume forcing cancellation
are part of this equation. Put Hhat=w_h/t_h, Fhat=F_h/t_h,
Ghat=G_h/t_h², bhat=b_h/t_h, c_h=t_hα_h. With actual aperture
trace measures and background trace define

 μ_h,j=t_h^-1 Tr_Γδ(w_h,j)dS,
 ν_bg=Tr_Γδ(v_bg-U_Cδ)dS,
 c_h=(A_n-ikGhat)^-1 bhat,
 Ξ_h=g dS-ν_bg-Σ_(j=1)^3 c_h,j μ_h,j.                   (P10)

The exact exterior identity is

 W0-U_D=E_δ Ξ_h.                                       (P11)

Measures in (P10) include the actual physical areas. If μ_h,j on an
aperture has mass m_pj and endpoint y_p, its zero-mass contribution
is ∫[P_δ,y(x)-P_δ,y_p(x)]dμ_h,j(y). It is bounded, never removed.
Thus (P10) retains all three ACTUAL complex coefficients, including
the third; replacing c_h by a multiple of (1,i,0) would be wrong.

Here is a forward construction of the constants. Let K_j0,K_j1
bound the C^j(K_δ) norm of the complete housing Poisson kernel and
its first source derivative. Their finiteness follows directly from

 P_δ,y(x)=∂ν_y Φ_k(x-y)
             -Λ_Cδ[Φ_k(x-.)|Γ_δ](y), Φ_k=e^{ik|x|}/(4π|x|),

on sets separated by at least 3δ/4, the full inverse and fixed-wall
elliptic estimates in native9c. These constants do not solve an
observation-to-wall inverse problem.

Write s0=2π/n, f_δ=(Re g,Im g,cosφ), H0=E_δ f_δ,
c0=(1,i,0)^t. Four periodic integrations by parts in the real grid
coordinates bound the Fourier coefficients of the C^j(K_δ)-valued
source integrand by M_j4(1+|l|²)^-2. Summability in two dimensions
and the shifted periodic-grid cancellation then give raw error
≤C_Q M_j4 s0^4. The original row perturbation has total size ≤s0^8,
the deleted row has size ≤V_*s0², V_*=sup J_δ|f_δ|, and the
complete feedback row has size ≤C_fb s0^8. Therefore

 ||H_n-H0||Cj≤D_j^src s0²,
 D_j^src=C_Q M_j4+K_j0(V_*+1+C_fb).                      (P12)

The same estimate in Yplus and the full smooth far-field norm
controlling evaluation at -d gives D_N^src. The native passive
quotient ρ_src(H)=-Im(c0*b(H))/(k||H^infinity c0||²) equals one
at H0. Its denominator has the native positive lower bound. Its
complete quotient derivative has a finite bound C_ρ on the paid
source box. For c_n=ρ_src(H_n)c0 and G_j=||E_δg||Cj,

 ||E_δg-H_n c_n||Cj≤A_j^src s0²,
 A_j^src=C_ρD_N^srcG_j+(5sqrt(2)/4)D_j^src.              (P13)

The full positive-h source moduli of the SAME ac6 instance satisfy

 e_H^+=sqrt(3)(K_0^+e_mass+K_1^+d_ap M_TV),
 e_c=2(Δ_b+kΔ_G C_c)/(kg_K),
 Eplus=C_bg K_0^+h³+e_H^+ C_c+(H_K+e_H^+)e_c
       ≤s0² ell η/32.                                 (P14)

Here K_i^+ are the complete Yplus kernel bounds, M_TV bounds all
normalized aperture measures, d_ap is their diameter, e_mass their
exact mass error, Δ_b and Δ_G their linked original-load/full-Gram
errors, g_K is the paid Gram lower bound, C_c the full coefficient
bound, H_K the full limiting column bound, and C_bg the complementary
trace constant. All are those of native ac6, not newly selected
parameters. The exact coefficient subtraction is

 c_h-c_n=(A_n-ikGhat)^-1[
                 (bhat-b_n)+ik(Ghat-G_n)c_n].            (P15)

Taking the imaginary part of the full matrix energy and using
Ghat≥g_K I/2 proves its inverse norm ≤2/(kg_K); hence (P14)
bounds every coordinate in (P15).

Let H_j^src be a finite C^j column bound on the fixed source box,
obtained by kernel bounds times its full row strengths. Set
L_j^src=max(1,K_j0/K_0^+,K_j1/K_1^+,H_j^src/H_K).
Using the exact aperture spreads, (P14) and (P15) gives

 ||U_D-[U_Cδ+H_n c_n]||Cj≤L_j^src Eplus,
 ||W0-U_D||Cj(Kδ)≤s0² Ztilde_j,
 Ztilde_j=A_j^src+L_j^src ell η/32.                     (P16)

There is no additional choice of h for larger j. The separation
allows every fixed derivative to be bounded by the SAME already
paid source masses/spreads, with its own kernel constant.

Let Y_u=Y0+u f_nat ν0 be the native executed outer path, with
0≤u≤a_H, and let C_Yj bound composition by Y_u. The native
actual residual estimates imply

 e_u≥c_-s0²ell, a_H≤t0 c_+s0²ell/v0,
 c_-=(47/64)(1-η/16)>0, c_+=1+η/16, t0=1/4.

Since W0∘Y0=0, put
W_j=sup_u||f_nat ν0.grad W0∘Y_u||Cj. Then, on the actual output,

 ||z||Cj≤Z_j e,
 Z_j=[C_Yj Ztilde_j+t0 c_+ell W_j/v0]/(c_-ell).           (P17)

The actual c has a fixed forward C^j bound C_j^c by differentiating
W0-E_δΞ_h on the paid collar and using (P16), the current normal,
and the finite geometry constants. Products on a finite atlas give

 ||J||Hj≤D_j e,
 D_j=C_prod,j Z_{j+1} C_{j+1}^c.                        (P18)

Enlarge C_prod,j for the chosen spectral norm. Similarly
||K||C^(r+1)≤C_prod,r Z_{r+2}²e². Surface divergence and
multiplication H^(r+1)→H^r give a finite

 C_K=C_div,r C_prod,r Z_{r+2}²                           (P19)

in S(2), since m≥r+1. These are forward formulas, not definitions
using ||J||/e after seeing the target.

Equations (P10)–(P11) also give an EXACT source for every matrix
entry of S(7). On the chosen Ψ collar substitute
U=W0-E_δΞ_h in (3). Equivalently, on Σ use
z=E_δΞ_h-W0 and c=∂N(W0-E_δΞ_h) in J and in the kernel.
No continuum source or missing row approximation replaces those
quantities. The approximation (P16) is used only to bound tails.

The conormal q_D and Green kernel in the matrix ALWAYS belong to
the actual complete D, with all its cavity and channel fluid.
The housing formula is not substituted for this inner inverse.

## P5. Smooth real kernel, norms and finite tails

Write the full real kernel, with physical areas, as

 k_c(y,x)=Im{q_D(x)[P_D(y,x)conjugate(c(y))
                        +conjugate(z(y))Λ_y P_D(.,x)(y)]}. (P20)

It is smooth on Σ×Γ. Indeed the walls are strictly separated,
the full Green kernel is smooth off its pole diagonal by native9c,
and Λ takes smooth functions to smooth functions with fixed-order
bounds. In particular I_c is smoothing even though Λ itself has
order one. This uses the TRUE q_D, not a generic nonzero multiplier.

The real kernel of A is

 a_c(y,x)=B_{Σ,r}^{(y)} B_{Γ,m}^{-1,(x)} k_c(y,x).        (P21)

The inverse here is only the positive wall metric operator
1-Δ_Γ; it is not an inverse of the physical control map.
It preserves smoothness and has L² norm at most one.
All derivative norms of (P21) have finite upper bounds in the
C^j norms of q_D,z,c, the separated full Green kernel and the
complete Λ bound. Those in turn come from the actual K_D,K_B,
the fixed exterior-sphere load, and the separated kernel expression
G_D=Φ_k-E_D[Φ_k|Γ] with the differentiated loads. No free-density
control or restricted q chart is used in obtaining these FORWARD
bounds. This gives H_{B,t},H_{D,t} in S(9).

For clarity the metric spectral conventions need no unproved
physical range assertion. The coercive form
∫_S(|grad v|²+|v|²) on the compact smooth S gives an inverse
of 1-Δ_S from L² to H¹. The compactness of H¹→L² follows by
a finite chart partition and Fourier truncation on bounded squares.
The inverse is compact, positive, real and symmetric. Successively
maximize its Rayleigh quotient on orthogonal complements: compactness
gives each maximum and its eigenfunction; the maxima tend to zero,
since otherwise the images of the orthonormal maximizing sequence
would have no convergent subsequence. If the remaining orthogonal
complement were nonzero, strict positivity would give another
positive maximum. This constructs the complete real eigenbasis.
Local elliptic estimates give smooth eigenfunctions. Applying those
estimates to powers of 1-Δ_S, and using finite-chart Fourier
Sobolev embedding in dimension two, gives

 ||v||Cj≤E_{S,j}||v||H^(j+2).                           (P22)

The norm-equivalence constants and E_{S,j} are fixed geometric
constants, independent of target, cutoff and matrix conditioning.

Expand f in the χ_i basis. For μ_i>L_B,
(1+μ_i)^t≥(1+L_B)^t; summing squares gives

 ||(I-P_B)f||₂≤(1+L_B)^(-t/2)||f||Ht
               ≤(1+L_B)^(-t/2)D_{r+t}e.               (P23)

Similarly the Hilbert-Schmidt kernel estimate in the y variable
bounds ||(I-P_B)A|| by (1+L_B)^(-t/2)H_{B,t}. Applying
the x-variable estimate bounds ||A(I-Q_D)|| by
(1+L_D)^(-t/2)H_{D,t}. Since

 A-P_B A Q_D=(I-P_B)A+P_B A(I-Q_D),

the triangle inequality proves (8)–(9). It retains the entire
omitted kernel and the entire actual source through explicit tails.

The source formula in (7) follows by self-adjointness of B_{Σ,r}
in ∫χ_i B_{Σ,r}J and by (P7). The matrix formula follows by
(P3) and (P5), with the input profile B_{Γ,m}^{-1}φ_j.
This is the physical correlation between the finite source vector
and the finite adjoint rows. They are not independently prescribed.

## P6. Finite candidate and a source-aligned full adjoint test

Let M_N denote the real matrix of A_N just in this paragraph, to
avoid confusing it with the control-budget multiplier M.
Diagonalize its finite real symmetric Gram matrix M_N^t M_N.
If θ_l≥0 are its eigenvalues and b_l the coordinates of
M_N^t f_N, then b_l=0 whenever θ_l=0: a Gram null vector
is also a null vector of M_N.

The least-norm unconstrained least-squares coefficients are
v_l=-b_l/θ_l for θ_l>0 and zero at θ_l=0. If their norm is
at most P, take these coefficients and λ_N=0. Otherwise choose
the unique λ_N>0 with

 Σ_(θ_l>0) b_l²/(θ_l+λ_N)²=P²,                          (P24)

and put v_l=-b_l/(θ_l+λ_N), zero in Gram null directions.
The left side is continuous and strictly decreasing from a value
greater than P² to zero, so this λ_N exists. Substitution proves
(10). For any other w in the ball, expanding the squared error gives

 ||f_N+M_Nw||²-||f_N+M_Nv_N||²
 =||M_N(w-v_N)||²-2λ_N〈v_N,w-v_N〉≥0,                  (P25)

because λ_N=0 or ||v_N||=P≥||w||. This proves optimality without
assuming an invertible control Gram matrix. Choosing zero in Gram
null directions gives the minimal-norm minimizer.

The actual profile a_N is real and smooth, a finite combination of
the smooth φ_j. Its H^m norm equals p_N. At any fixed order j,
its spectral H^(j+2) norm is bounded by
(1+L_D)^max((j+2-m)/2,0)p_N. Equation (P22) proves (11)'s
C^j estimate. Its ACTUAL untruncated output satisfies

 ||f+A v_N||₂
 ≤||f_N+A_Nv_N||₂+||f-f_N||₂+||(A-A_N)v_N||₂
 ≤ρ_N+τ_N+δ_Np_N.                                     (P26)

Suppose ρ_N>0. The dual norm of ψ_N=B_{Σ,r}r_N/ρ_N is one
because ||B_{Σ,r}^{-1}ψ_N||₂=1. The vector r_N is retained
by P_B. Therefore, with NO source-tail loss in this numerator,

 ∫ψ_NJ=〈r_N,f〉/ρ_N=〈r_N,f_N〉/ρ_N
      =[||r_N||²-〈r_N,A_Nv_N〉]/ρ_N
      =ρ_N+λ_Np_N²/ρ_N.                               (P27)

This is a positive actual-source numerator, not a generic dual
norm and not a weakly-null high-frequency construction. Its
normalized value is (ρ_N+λ_Np_N²/ρ_N)/e; it may nevertheless
be small, which is why the useful threshold remains unproved.

The exact inner dual norm is

 ||g_D[ψ_N]||H^-m
   =||B_{Γ,m}^{-1}g_D[B_{Σ,r}r_N/ρ_N]||₂
   =||A^t(r_N/ρ_N)||₂
   ≤λ_Np_N/ρ_N+δ_N.                                  (P28)

The outer bound follows by duality from (P19). For all controls
in the declared budget, pairing their actual error with ψ_N gives

 ||J+A_c(a,b)||Z
 ≥ρ_N+λ_Np_N²/ρ_N
           -P(λ_Np_N/ρ_N+δ_N)-C_K e²Q
 =ρ_N-δ_NP-C_K e²Q,                                  (P29)

where complementary slackness λ_N(P-p_N)=0 was used. If the
right side is negative, the nonnegative bound zero applies.
If ρ_N=0, (P26) already gives the upper certificate and the
zero lower bound applies.

One may also retain the unsimplified numerator for a price lower
bound. If h_N=ρ_N+λ_Np_N²/ρ_N and
h_N-γe-C_K e²Q>0, any inner control reaching error γe with
outer budget Q has

 ||a||Hm≥[h_N-γe-C_K e²Q]/[λ_Np_N/ρ_N+δ_N],             (P30)

when the denominator is positive. If the actual adjoint norm is
zero and the numerator positive, that tolerance is unattainable.
The stated upper bound on the denominator is safe in (P30).
We have not shown that its numerator is positive at a useful γ
for the frozen data.

These lower bounds apply to all ordinary real H^m controls, so
they also apply to any geometrically restricted subset. The upper
candidate requires the separate physical-radius test in P8.

## P7. A specific finite decision test, without a range hypothesis

Choose any even t≥2 and ε>0. Sufficient finite cutoffs are

 1+L_B≥max{1,(D_{r+t}/ε)^(2/t),
                    (2M H_{B,t}/ε)^(2/t)},
 1+L_D≥max{1,(2M H_{D,t}/ε)^(2/t)}.                    (P31)

They imply τ_N≤εe and δ_NP≤εe. Constants are known forward
quantities on this fixed instance. Selecting cutoffs does not
change n,h*, any source row, or either physical wall.

With ε=1/32, (P26) gives error ≤ρ_N+e/16. Equation (P29)
gives error ≥ρ_N-e/32-C_K e²Q for EVERY two-wall control
within the budgets. Thus (15) follows, with its explicit additional
outer-budget test. If the outer budget is not small enough for that
example, (P29) is the applicable threshold; it cannot be ignored.

A practical certified test would use the full actual q_D and the
full-source U in (7), compute the finitely many complete volume
solutions V_{B_rχ_i}, and bound the displayed surface integrals,
FF4 moments and full inverse errors. Alternatively it may evaluate
(P20) and J from the same complete fields. Discretization of the
physical PDE, if used, must have its own certified error; the
finite matrix here is not permission to delete physical modes.

If a certified approximate matrix and vector obey
||Ahat_N-A_N||≤ε_A and ||fhat_N-f_N||≤ε_f, their ball-constrained
minimum ρhat_N satisfies

 |ρhat_N-ρ_N|≤ε_f+Pε_A.                                (P32)

For every fixed v in the ball, the two residual norms differ by
at most this amount; taking the two minima proves both directions.
The approximate minimizer also supplies a real finite actual
profile, with upper error at most
ρhat_N+ε_f+Pε_A+τ_N+Pδ_N. For the lower certificate subtract
ε_f+Pε_A in (P29). Thus no unverified numerical trend is needed
or sufficient.

The still missing assertion is now a value or rigorous bound for
THIS finite ρ_N/e at a budget that passes P8. There is no claim
that its value is favorable. This test is narrower than proving
an infinite-dimensional inverse, density, a universal observability
inequality, or exact range membership. It evaluates one full-source
vector against rows forced by its actual shell field.

## P8. Complete physical price and the residual-pairing debit

Here are independent finite geometry constants, constructed without
the desired correction. Let r_D,r_B be positive complete tubular
radii, c_D the smallest marked inner channel clearance, and
g_DB=dist(Γ,Σ)>0 at the frozen state. These are positive by native
ac6, with its c_m h*/k channel and c_m h*²/k reach bounds.
Choose separate complete normal cutoffs supported inside |x|<44/k
and write their ambient extensions as H_D[a], H_B[b]. Their fixed
atlas product rules give, for every j,
||H_E[u]||Cj≤C_ext,E,j||u||Cj.

Choose preliminary radii so ||DH_E||∞≤1/4 and displacement less
than one eighth of the respective collar widths. The global
equation x=y-H_E(x) is a contraction, giving ambient inverses with
positive determinants. Materials, full walls and entire exteriors
are images of their originals, so all CB connectedness conditions
persist. Independent maps are applied to their respective bodies;
they need not fix the other body as ambient maps. Displacement
less than g_DB/8 on each keeps strict separation.

For completeness the reach lower bound is controlled by the
complete normal-coordinate maps. On finitely many small convex
coordinate disks their reference derivatives have positive minimum
singular values σ_E. Pairs outside these disks have a positive
separation d_E by compactness and reference injectivity. Choose
the height C² radius so the normal-coordinate derivative changes
are <σ_E/8 and position changes <d_E/4. The mean-value inequality
inside a disk and the separated-pair estimate outside prove
injectivity on fixed narrower collars, retaining a positive reach.
Channel cross sections and registered clearances remain at least
one half of their reference values by the same displacement and
bi-Lipschitz bounds. These are finite pre-control tests.

For each complete physical exterior truncate at sphere45/k and
use its FULL outgoing sphere DtN with every harmonic, as in
native9c. A pulled graph has coefficients

 F=I+DH_E, J_E=det F, M_E=J_E F^-1 F^-T,
 A_E(u,v)=∫(M_E grad u.grad conjugate(v)-k²J_Eu conjugate(v))
                        -〈Λ45 Tr u,Tr v〉.             (P33)

The original load ℓ_p is fixed because the map is identity near
the sphere. Let K_E^0 be the complete reference inverse norm.
On ||DH_E||≤1/4 the derivatives of the finite rational maps
F→det F and F→det(F)F^-1F^-T are bounded on a compact set.
Including extension and form constants gives
||A_E(u)-A_E(0)||≤C_op,E||u||Cp_geo.
Require K_E^0 C_op,E||u||Cp_geo≤1/2. Then the Neumann
series bounds the entire inverse by 2K_E^0. Every hidden fluid
region, wall, mouth and resonant complementary contribution stays
inside this inverse.

Define r_geo>0 to be the minimum of the explicit displacement,
C¹, normal-coordinate, channel and separation thresholds just
described and the two inverse thresholds
1/(2K_E^0 C_op,E). It is independent of the sought profile.
The sufficient single-height condition in S follows from m=p_geo+2
and (P22). For two heights use
||a||Cp_geo+||b||Cp_geo≤r_geo. Passing this condition pays
legal geometry, not the accuracy inequality (15).

All fixed higher norms are finite and charged as follows. The finite
profile has constants
F_j^a=E_Γ,j(1+L_D)^max((j+2-m)/2,0)P.
For a supplied outer profile use its corresponding F_j^b.
The full forward inverse-map recursion is obtained from Φ∘Ξ=Id:

 DΞ=(DΦ∘Ξ)^-1,
 D^jΞ=-(DΦ∘Ξ)^-1
   Σ_{partitions π, |π|≥2}
       (D^|π|Φ∘Ξ)[D^|Q1|Ξ,...,D^|Q_|π||Ξ], j≥2.      (P34)

Every inverse derivative on the right has lower order. Together
with Ξ-Id=-H_E∘Ξ this gives all displacement and path-length
bounds. Actual normal and physical area are

 ν_new∘Φ=F^-Tν/|F^-Tν|,
 dS_new∘Φ=det(F)|F^-Tν|dS.                             (P35)

Their product/reciprocal differentiation gives every fixed
normal/area bound. Regraphing over an intermediate wall uses its
paid normal-coordinate inverse and the same recursion (P34).
For finite spectral cutoffs, the resulting C^j costs are bounded
by finite constants C_geo,j(L_D,L_B,reference data) times P+Q
on the fixed low-norm radius. These constants include ALL high
profile derivatives, rather than treating band limitation as free.

For physical fields, differentiating A_Eu_E=ℓ_p gives

 u_E'=-A_E^-1 A_E' u_E,
 u_E''=2A_E^-1 A_E'A_E^-1 A_E'u_E-A_E^-1 A_E''u_E.      (P36)

For mixed directions use both ordered first-derivative products.
Local elliptic estimates on nested complete wall collars, applied
to these equations and their difference equations, give the fixed
C^j field/conormal costs from height derivatives through j+6.
Each constant is a finite expression in the full inverse, load,
ellipticity, fixed collar separations and the coefficient derivatives
computed from (P33)–(P35). The exterior observer follows from the
full sphere Green representation separated from Aplus and the
complete FF4 kernel. This is the native9c/ac6 fixed-domain argument,
now applied to the supplied actual finite profiles. It proves an
ordinary two-wall Taylor bound

 ||Jtilde_new-J-A_c(a,b)||Z
       ≤Q_c(||a||Cp_geo+||b||Cp_geo)²,                  (P37)

and an analogous master-X residual bound with constant Q_R.
The constants are taken on this low-norm neighborhood. The target
H^r density bound needs only finitely many coefficient derivatives,
all covered by p_geo=r+8. Larger C^j estimates carry their separate
finite profile costs; they are not silently uniform in the cutoffs.

Now let ζ be the CURRENT native profile, including its normal
factor f_nat ν0.N, and V=O_B(qζ). Native ac6's actual first-output
angle and norm bounds give D_R≥d0e, d0=ηv0/4. The complete
linear map a→O_D(q_Da) has finite norm L_D,m from H^m to X;
one upper bound is the physical-area L² norm of
q_D(x)Obs P_D,x, since H^m dominates L². Thus

 |(R,L(a_N,0))_R|≤e L_D,m P.

The value of t in S therefore has its stated bound. Since
L(0,ζ)=-V, the repaired pairing equals -κe² exactly.
The current repair is div_Σ(tζK), bounded by (P19), proving
(16). Every C^j norm of b is |t|||ζ||Cj and is entered in the
same geometry and Taylor ledger.

Finally the observed debit in (P2) is bounded, not deleted. Fixed
DtN and Poisson observation bounds, (P17) and multiplication give

 ||O_B(bΛz)||X≤C_obs,c e||b||Hm.                        (P38)

For O(e) heights it is O(e²), while the linear current repair is
O(e³). The nonlinear remainder (P37) is generally O(e²), not
cubic. A useful nonlinear current tolerance would have to add
both (16) and (P37) to (11). A residual-decreasing path would
have to use Q_R and the exact negative pairing. Nothing here
pays a renewed source/e estimate after that path.

## P9. Direct attempts, stress tests, and exact unresolved outcome

First direct attempt: use the physical shell identity to force
source compatibility from every inner annihilator. Formula (P5)
cancels the purely real inner-wall term, but leaves
Im(q_D∂ν_D V_ψ)=0. This does not say ∂ν_D V_ψ=0. The
actual source numerator is -1/2 Im F_{V_ψ}(-d). Without a
quantitative link, no zero-source conclusion follows. The known
constant case is consistent, but settles only that case.

Second direct attempt: use geometric symmetries as a source-specific
inner correction. A common translation by a constant vector v
multiplies the incident plane by exp(ikd.vt) while translating
the actual solution back, so its current is simply translated.
Its moving-wall density derivative gives the exact check

 I_c(v.ν_D)=-div_Σ((v.N)K+v_T J).                       (P39)

Here v_T is the tangential part of v on Σ. This uses the actual
translation derivative ik(d.v)U-v.grad U and does not introduce
a new incident coefficient in the physical problem. The three
translation columns do not solve a prescribed arbitrary surface
function -J; (P39) has no zeroth-order amplitude cancellation.
A dilation introduces the actual frequency derivative as well,
so it is not a free amplitude direction at fixed k.

For a local consistency test at an exact zero outer trace z=0,
one has J=K=0, yet I_ca=Im(C_a conjugate(c)) can remain
nonzero. Thus the inner column is not generally another copy of
the small outer transport. This is a conditional identity check,
not a claim that a distinct exact pair exists. It explains why
the full inner column cannot be discarded in a lower bound.

The finite-matrix formulas survive rank-zero and singular-Gram
tests: if A_N=0, the least-norm control is zero and ρ_N=||f_N||;
if f_N=0, a_N=0 and the actual source is paid solely by τ_N.
These tests prevent a hidden surjectivity or positive singular
value assumption. They are finite algebra checks, not physical
counterexamples. No new legal physical counterexample was found.

The current round does not compute or bound the ACTUAL ρ_N/e
on either side of (15). Consequently it supplies neither a
demonstrated useful full-map obstruction nor a demonstrated
affordable actual correction. Positivity in (12) is exact for
ρ_N>0, but its normalized useful margin is unknown. The analytic
tail bounds are finite and may be very expensive because the
actual inner inverse and high conormal derivatives may be large.

The narrowed missing estimate is the single finite minimum in
(7),(10),(15), with the source and rows linked by (P5)–(P7),
at a declared physical budget satisfying P8. A rigorous finite
evaluation with (P31)–(P32), or an analytic estimate of this SAME
finite minimum, would decide it to the displayed margin. Repeating
zero mean, invoking a conditional inverse on an assumed range
element, or testing weakly-null oscillations would not decide it.

Route worth continuing: uncertain. The shell reduction and
certification formulas make the next test concrete, but provide
no evidence yet that the frozen source passes it. Further formal
regularization identities alone are not recommended. Main should
choose between an actual certified evaluation of these moments
and a new source-specific analytic estimate of their correlation.
No gate, automatic successor, seed change or exact endpoint is
asserted by this packet.
