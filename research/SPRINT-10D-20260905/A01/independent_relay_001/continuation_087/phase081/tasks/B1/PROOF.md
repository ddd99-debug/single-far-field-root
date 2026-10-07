# C087 B1: exact plane-wave differential flux and its comparison limit

Status: AUTHOR_RESEARCH. RH_MODE=RETHLAS_ONLY. No independent verifier or formalization has been run on this packet. No priority claim is made for radiation-pressure or Green identities. The purpose is to state the exact plane-specific relation and test whether its positivity supplies a return to the original two-obstacle problem.

## 1. Fixed setting and true domains

Fix the original k>0 and d in S². Let D be any nonempty admissible original obstacle: bounded open, complete one-sided C∞ boundary Γ, connected exterior G=R³\\cl(D). All material components and complete walls are retained. Let ν point from material to fluid and let

U=p+s,  p(x)=exp(ik x·d),  q=∂νU|Γ.

Only s is outgoing. We use the explicit far-field normalization

s(rθ)=exp(ikr) f(θ)/r+O(r^-2).

A different fixed common normalization merely rescales f by the same known constant in every displayed radiation integral. Equality of the original measured data is unchanged. No physical incidence is rescaled.

All traces below are from G. Smooth boundary regularity gives the needed derivatives of U up to Γ. H=divΓν is the sum of principal curvatures. The tangential projection of a real constant vector e is e_T=e−(e·ν)ν. Define

J=Im(conj(q)∇Γq),
P=∫Γ ν|q|² dS,
A=∫Γ sym(ν⊗J) dS,

where sym(v⊗w)=(v⊗w+w⊗v)/2. The definition of J remains smooth at zeros of q; no globally defined phase or division by q is assumed.

## 2. Exact incoming Cauchy signature; every angular mode retained

Take R large enough that cl(D)⊂B_R. The outgoing exterior Dirichlet-to-Neumann map Λ_out on S_R is defined by the unique outgoing exterior solution with prescribed Dirichlet trace. The actual total field satisfies exactly

∂rU−Λ_out U=(∂r−Λ_out)p on S_R.                 (2.1)

The right side is not zero. With complex orthonormal spherical harmonics Y_lm and spherical Hankel h_l=h_l^(1), the diagonal DtN multiplier is

λ_l(R)=k h_l'(kR)/h_l(kR).

The complete plane-wave expansion gives, for every l≥0 and −l≤m≤l,

[(∂r−Λ_out)p]_lm
=4π i^l conjugate(Y_lm(d)) k[j_l'(kR)−h_l'(kR)j_l(kR)/h_l(kR)]
=−4π i^(l+1) conjugate(Y_lm(d))/(k R² h_l(kR)).       (2.2)

Here j_l y_l'−j_l' y_l=1/z² implies j_l'h_l−j_lh_l'=−i/z². Real positive z has h_l(z)≠0, since j_l,y_l cannot vanish simultaneously. Formula (2.2) is a complete infinite sequence, not a truncation.

For a general finite angular measure μ defining an entire Herglotz field, the factor conjugate(Y_lm(d)) is replaced by ∫conjugate(Y_lm(ω))dμ(ω). Formula (2.1), however, must still retain the whole nonzero right side. This is a useful exact way to distinguish illumination without claiming that writing μ=δ_d is itself a new theorem.

The Cauchy condition (2.1) is sufficient as well as necessary for U−p to be outgoing outside S_R when U is a Helmholtz solution there with the stated Cauchy traces: solve the outgoing problem with Dirichlet value (U−p)|S_R and use its equal Neumann trace and Cauchy uniqueness in an exterior collar, then unique continuation. It does not identify an interior wall.

## 3. Plane-annihilating derivatives preserve the actual wall source

For a real constant vector e set L_e=∂e−ik(e·d). Then L_ep=0, so

w_e=L_eU=L_es

is outgoing in the same true exterior G. Its far field is

w_e^∞(θ)=ik[e·(θ−d)]f(θ).                         (3.1)

No extra incidence or measured response is introduced. These fields are obtained by differentiating the single known exterior field.

Since U=0 on Γ, ∇U=qν there. Also ΔU=∂ν²U+H∂νU+ΔΓU, so ∂ν²U=−Hq on Γ. The mixed Hessian satisfies Hess U(ν,e_T)=e_T·∇Γq. Consequently,

w_e|Γ=(e·ν)q,
∂νw_e|Γ=e_T·∇Γq−H(e·ν)q−ik(e·d)q.              (3.2)

These nonzero Dirichlet traces are essential. In particular w_e is not being placed in an H_0^1 cavity eigenspace.

For completeness, the outgoing-derivative condition characterizes the plane background, up to amplitude: if U=v+s with v entire Helmholtz and s outgoing, and L_ej U is outgoing for a Cartesian basis e_j, then each L_ejv is an entire outgoing Helmholtz solution and is zero. Thus ∇(exp(−ikx·d)v)=0 and v=Cp. The original coefficient is separately fixed as C=1. This is an equivalence of full exterior signatures, not a source of additional data.

## 4. Outgoing Hermitian flux identity

For two outgoing Helmholtz solutions a,b in G define

B_Γ(a,b)=(1/(2i))∫Γ[conj(a)∂νb−b∂νconj(a)]dS.

Green's second identity on B_T\\cl(D), whose inner normal is −ν, equates B_Γ to the corresponding flux on S_T. Taking T→∞ gives

B_Γ(a,b)=k∫S² conjugate(a^∞)b^∞ dθ.             (4.1)

The derivatives of outgoing asymptotic expansions justify the limit. For a=b this reduces to Im∫Γconj(a)∂νa=k∫|a^∞|². It applies to all wall components together.

Putting a=b=w_e and using (3.2), the curvature term is real and therefore drops from the imaginary part. We obtain

∫Γ(e·ν)e_T·J dS −k(e·d)∫Γ(e·ν)|q|²dS
=k³∫S²[e·(θ−d)]²|f(θ)|²dθ.                     (4.2)

By real polarization,

M:=A−k sym(d⊗P)
=k³∫S²(θ−d)⊗(θ−d)|f(θ)|²dθ.                    (4.3)

There is no discarded boundary source or hidden interior extension in this derivation.

## 5. Radiation pressure and the phase-current tensor

Apply (4.1) with a=s and b=w_e. On Γ,

s=−p,   ∂νconj(s)=conj(q)+ik(d·ν)conj(p).

Substitution into the numerator of B_Γ(s,w_e) gives

∫Γ[−conj(p)e_T·∇Γq+H(e·ν)conj(p)q
      +ik(e·d)conj(p)q−(e·ν)|q|²
      −ik(e·ν)(d·ν)conj(p)q]dS.

On each closed wall, integrate the first term by parts. Since

divΓ e_T=−H(e·ν),
∇Γconj(p)=−ik d_T conjugate(p),

the terms containing conjugate(p)q cancel exactly. Hence

B_Γ(s,w_e)=−(1/(2i))e·P=(i/2)e·P.

The radiation side is ik²∫e·(θ−d)|f|². Therefore

P=2k²∫S²(θ−d)|f(θ)|²dθ.                         (5.1)

Substitution into (4.3) gives the exact plane-specific phase-current relation

A=k³∫S²[θ⊗θ−d⊗d]|f(θ)|²dθ.                     (5.2)

The strict sign statements follow without a sign premise for q/p. First f is not identically zero: otherwise outgoing uniqueness gives s=0 in G, contradicting p|Γ≠0. Its analytic far field is nonzero on a nonempty open subset. For each real e≠0, e·(θ−d) cannot vanish on this entire open subset, so eᵀMe>0. Thus M is strictly positive definite.

For e⊥d, e≠0, equation (5.2) gives eᵀAe=k³∫(e·θ)²|f|²>0. In contrast,

dᵀAd=−k³∫[1−(d·θ)²]|f|²<0.

Therefore the real symmetric A has exactly two positive and one negative eigenvalue. Its trace is zero, consistently with ν·J=0 pointwise. These are complete-wall necessary relations for every actual original unit-plane response, not restricted to a hypothetical same-data pair.

## 6. Correct return to a hypothetical original pair

Suppose D1,D2 are actual original obstacles with equal full complex far fields. They share f and have identical total field on their unbounded common exterior E. Apply sections 1–5 separately in G1 and G2, with q_j=∂νj U_j on every component of ∂D_j. Then

P1=P2, A1=A2, M1=M2≻0,                          (6.1)

and the entire outer-sphere Cauchy forcing remains exactly (2.2).

No part of (6.1) identifies U1 and U2 inside a bounded common-fluid component. Neither field has been evaluated through the other solid. Original wall normal sources remain present.

The strongest attempted bridge was: positivity of M, supplemented by the plane-specific inertia of A, might make the difference in (6.1) a coercive measure of distinct wall geometry. That implication has not been proved. Its first unsupported step would be asserting a signed comparison inequality for the two separate boundary integrals. On an actual source-free annular region between two zero walls, (4.2) is conserved flux; subtracting the two walls gives zero by Green's identity. For a general nonnested pair, source terms and hidden-fluid fields prevent replacing that subtraction by an unsigned defect norm.

Accordingly this packet does not infer geometric equality from (6.1), and does not infer that an actual original counterpair exists.

## 7. Exact hostile test with two complete walls and nonzero scattering

This is an auxiliary illumination test. It is not a replacement for the original plane-wave target.

Choose coordinates with original d=e3 for notation, and put

Y(ω)=ω1+iω2,
v(x)=j1(kr)Y(x/r),
j1(z)=sin(z)/z²−cos(z)/z,
y1(z)=−cos(z)/z²−sin(z)/z,
h1=j1+i y1.

The field v is entire: j1(kr)Y(x/r) has its removable value at r=0 and a convergent power series proportional to (x1+i x2) times a series in r². It is a smooth-density Herglotz wave because

v(x)=(1/(4πi))∫S²(ω1+iω2)exp(ikx·ω)dω.

Let ρ1=π and c=j1(π)/h1(π)=π/(π+i), which is nonzero. Define

s(x)=−c h1(kr)Y(x/r), U=v+s.

This s is outgoing for r>0. At any positive ρ where

N(ρ):=(1+πρ)sinρ+(π−ρ)cosρ=0,

we have j1(ρ)−π y1(ρ)=0, hence j1(ρ)h1(π)−j1(π)h1(ρ)=0 and U vanishes on the entire sphere r=ρ/k. Now N(π)=0, N(2π)=−π, and N(3π)=2π. The intermediate value theorem supplies a root ρ2∈(2π,3π). Use any such root in the exact definition; no numerical root approximation is part of the construction. The radial ODE and uniqueness ensure the nonzero radial factor has only simple zeros.

The two balls D_j=B_(ρj/k)(0) are distinct, smooth, bounded, and have connected exteriors. The displayed field is their exact physical solution for the same auxiliary v, by outgoing Dirichlet uniqueness. They have identical nonzero full complex far field

f(θ)=(c/k)(θ1+iθ2),                             (7.1)

because h1(z)=−exp(iz)(z+i)/z². The real and imaginary parts of U are independent, since Y has the independent factors θ1,θ2 and its radial factor has a fixed nonzero complex phase times a real function. This test therefore retains two phases, unlike a purely real standing radial mode.

At either wall q=Q_jY for a nonzero scalar Q_j. Consequently

P_j=|Q_j|² r_j²∫S² θ(θ1²+θ2²)dθ=0,
J_j=(|Q_j|²/r_j)(−θ2,θ1,0),
A_j=0,

the last equality because the symmetrized integral of θ⊗(−θ2,θ1,0) is zero. A naive application of (4.3) to L_eU would therefore wrongly give zero outgoing covariance.

The correct outgoing field is w_e=L_es=L_eU−h_e, with h_e=L_ev. Its full wall traces are

w_e=(e·ν)q−h_e,
∂νw_e=e_T·∇Γq−H(e·ν)q−ik(e·d)q−∂νh_e.       (7.2)

Using these traces in (4.1), the exact covariance on each complete wall is

C=k³∫S²(θ−e3)⊗(θ−e3)|f(θ)|²dθ
 =[16π³k/(15(π²+1))] diag(1,1,3) ≻0.           (7.3)

Indeed ∫θ1²(θ1²+θ2²)=16π/15, ∫θ3²(θ1²+θ2²)=8π/15, ∫(θ1²+θ2²)=8π/3, and odd moments vanish. Thus the source-corrected positive covariance is the same on two distinct complete walls. This refutes a proposed illumination-independent inference from such covariance positivity to wall uniqueness. It does not refute an unproved stronger inference that uses h_e=0 together with all actual plane Cauchy data.

The executable exact check proves the radius independence of (7.3), without truncation. For k=1 factor s=c exp(ir)(1/r+i/r²)Y. Then

L_es=c exp(ir)[α(r)(e·θ)Y+β(r)(e1+i e2)+γ_e(r)Y],
α=i/r−3/r²−3i/r³,
β=1/r²+i/r³,
γ_e=(e·e3)(−i/r+1/r²).

The program forms the full Hermitian boundary flux of these Laurent polynomials, integrates all angular monomials using exact rational sphere moments, and proves the matrix is 4π|c|² diag(4/15,4/15,4/5) for every r>0. Scaling restores the factor k. It separately verifies P=A=0. The incidental numerical root value in the log is explicitly diagnostic only.

## 8. Dependence and scope

The carrying arguments are Green's identity, differentiation, closed-surface integration by parts, the complete outgoing far-field expansion, elementary spherical-wave identities, and the IVT. The external paper read was Spence–Chandler-Wilde–Graham–Smyshlyaev (2011), DOI 10.1002/cpa.20378, local sources/SCWGS11.pdf and .txt. Its section 1.1 fixes the same material-to-fluid normal and scattered-only radiation convention; section 1.3 and Lemmas 2.1–2.4 give the Green/multiplier derivations and differentiated far-field expansion. Its star-shaped coercivity theorem is not imported: the sign of x·ν is an extra hypothesis absent from the original class, and it would not justify subtraction across two arbitrary source-bearing walls.

No original target theorem is claimed proved or refuted. No fresh service, Archon session, Lean compilation, new package, or external model session was used. The precise remaining arrow is a valid geometric comparison coercivity for two true unit-plane zero-wall solutions retaining (2.2), every original wall source, and both hidden-fluid fields.
