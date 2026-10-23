# Actual retuned annular phase response, including the six-column drift

execution_backend: PHAROS. Worker stage11r2b, continuation round36.
AUTHOR_UNVERIFIED_COMPLETE. One whole candidate; no gate and no new fact.
The conclusions below are not yet a correctness source.

## Fixed original problem and design

Fix the preassigned k>0 and d in the unit sphere in R³, and keep the
sole incident plane p(x)=exp(ik d·x) with coefficient exactly one.
A legal CB material is a nonempty bounded path-connected open subset
of R³, with connected compact embedded one-sided C∞ complete boundary
and connected own exterior. Its actual sound-soft field U_D=p+s_D
uses the full complex FF4 convention
s_D(Rω)=exp(ikR)F_D(ω)/(4πR)+O(R^-2).

Freeze ONE final finite design of accepted 0344a2af43a272ae, constructed
using be009316fe50f7a8. All routes, rows, the entire three-dimensional
degree-one cavity kernel, six real tuning profiles, original load,
full radiation Gram, real symmetric target A_m, and outer torus B are
fixed before the small positive channel parameter h. Let C be its
fixed housing, D_h=D_h(0,u_h) its actual tuned material, Γ_h its whole
wall, ν_h its material-to-fluid normal, and t_h=h³exp(-μ/h) its
transmission scale. Here μ² is the first unit-disk Dirichlet eigenvalue.
The six-parameter ambient maps T_u and the three reference moments are
exactly those of be009. Let Z_h(f,u) be their COMPLETE outgoing Schur
matrix, not a cavity-only substitute. At the root,
Re Z_h(0,u_h)=t_h²A_m, |u_h|=O(h³).

Choose a fixed exposed neighborhood P⊂Γ_C, together with a larger
protected collar, missing every mouth, route and tuning support.
The actual wall there equals Γ_C for all small h. The normal graph
f on P is extended by a fixed ambient map Φ_f, identity near all
other construction pieces. The actual two-parameter material is
D_h(f,u)=Φ_f(T_u(D_(h,0))). All six controls remain on their original
cavity patch. Write
C_h(f,u)=Re Z_h(f,u), L_h=D_u C_h(0,u_h).
The matrix L_h:R⁶→Sym₃(R) is invertible; Sym₃ has its Frobenius norm.

The observed affine field is denoted by U_h(f,u). Differences are in
the SAME accepted space
Y, ||v||_Y=max(sup_(O_η)|v|,4π||v^∞||_(C⁰(S²))),
where K={dist(x,∂B)≤δ/4}, O_η={dist(z,K)<η}, and v^∞ is ordinary
far field. Neither K, η, B nor the FF4 directions are changed.

Put E_h=E_(D_h), Λ_h=∂ν E_h, q_h=∂ν U_Dh. These are the complete
actual outgoing operators. Let w_(h,j), j=1,2,3, be the complete
moment-normalized physical lifts at the root, including their moment
sources, and κ_(h,j)=∂ν w_(h,j) on P. The full tuning response is
V_h v=D_u U_h(0,u_h)[v]=-E_h[q_h τ_h(v)],
where τ_h(v) is the actual normal velocity of T_(u_h+sv) at s=0.
It is supported on the original tuning patch. V_h is not a freely
chosen exterior column or an adjustable complex amplitude.

## Actual annuli and profiles

The accepted exposed zero and aperture representation give actual
q_h-coordinate disks on P. The proof chooses common radii
0<a<a0<a1<b1<b0<b and a common coordinate disk so
A_h={a<|q_h|<b}, A0_h={a0<|q_h|<b0},
A1_h={a1≤|q_h|≤b1} all lie in the protected patch. Fix a real smooth
physical profile r on Γ_C with support in the interior of every A1_h
for all sufficiently small h, and
integral_(Γ_C) r dS=0.
This is actual physical surface area; Γ_h and Γ_C coincide on support.
No flat-coordinate mean or prescribed density replaces it. For a
single fixed h any profile in N37's corresponding annular class works.
The common class is used only for the uniform assertion.

Write R_h=|q_h|, J_h=Im(conjugate(q_h)∇_Γ q_h) and
θ_h'=Im(dq_h/q_h), a globally defined real one-form on the annulus.
The vector ∇θ_h is its metric dual. There need not be a single-valued
real θ_h. All following tensor products are bilinear, not Hermitian,
and ξ⊙ζ=(ξ⊗ζ+ζ⊗ξ)/2.

For a real smooth symmetric tensor K supported in A_h, define the
real symmetric matrix
H_h(K)_ij = Re integral_(Γ_C) K : B_(h,ij) dS,
B_(h,ij) = R_h² ∇(κ_(h,i)/R_h)⊙∇(κ_(h,j)/R_h)
                 -κ_(h,i)κ_(h,j) ∇θ_h⊗∇θ_h.                  (S1)
The colon is metric contraction. All divisions are supported away
from q_h=0. Define the actual response operator on such tensors by
Rcal_h(K) = (i/4) E_h[div_Γ(KJ_h)/conjugate(q_h)]
                           -(1/4)V_h L_h^-1 H_h(K).          (S2)
Every quantity in the finite-column term belongs to the same actual
positive-h body and original-plane root.

## Whole candidate conclusion

There are constants h_*>0, a positive C² shape radius r_*, and finite
constants depending on this fixed design and the specified profile
but not on 0<h<h_*, with the following properties.

1. The complete simultaneously retuned branch u_h(f) exists on
||f||_(C²)<r_*, with C_h(f,u_h(f))=t_h²A_m,
|u_h(f)-u_h|≤Ct_h²||f||_(C²) and three derivatives bounded by Ct_h².
Its complete observation map F_h(f)=U_h(f,u_h(f))-U_Dh is C³ into Y,
with three derivatives bounded by C and cubic Taylor remainder
C||f||_(C²)³. This is an INTERNAL part of this candidate, proved by
the incorporated complete forward argument in Appendix F; author
source 3b40def940d3f9b1 is not used as an accepted predecessor.

2. The full localized boundary and observation kernels satisfy
Λ_h|_(P×P)=Λ_C|_(P×P)+S_h,
E_h|_(Y←P)=E_C|_(Y←P)+T_h,                              (S3)
where S_h is a smooth kernel on any fixed compact protected subpatch,
and T_h is a smooth input kernel with values in Y. Every fixed
seminorm of these kernels is uniformly bounded as h→0. Also
κ_(h,j)/t_h and q_h have uniform C^m bounds there for each fixed m.
The localized constrained map is EXACTLY
Λ_h^c g=Λ_h g-κ_h^T Z_h^-1 integral_(Γ_h) κ_h g dS.       (S4)
Its localized finite-rank correction has uniform C^m kernel bounds.
These are consequences proved here from the accepted COMPLETE
aperture measures and complementary inverse, not assumed uniform
pseudodifferential constants for a degenerating whole boundary.

3. N37's actual-area construction gives tensors
K_h^±=λ K0_h±L_(h,r)≥0, div(K0_h J_h)=0,
div(L_(h,r)J_h)=r,
where λ≥1 is fixed for the given r. They have a finite decomposition
K_h^±=Σ_j (a_(h,j)^±)² Q_h(φ_(h,j)),
Q_h(φ)=|∇φ|^-1(I-e_φ⊗e_φ), e_φ=∇φ/|∇φ|.
The phases are linear functions of (Re q_h,Im q_h), with fixed
covectors, and all single and mixed gradients have a common positive
lower bound. Every required finite derivative bound is uniform in h.
Put a_(h,N)^±=Σ_j a_(h,j)^± cos(Nφ_(h,j)).

The COMPLETE actual first tuning and field derivatives are
η_(h,N)^±=Du_h(0)[a_(h,N)^±],
W_(h,N)^±=DF_h(0)[a_(h,N)^±].
Use the real supported compensator
g_(h,N)^±=H_geom (a_(h,N)^±)²
       -2a_(h,N)^± Re[(∂ν W_(h,N)^±)/q_h],               (S5)
where H_geom=div_Γν_h on P. It includes the first retuning response.
The second retuning acceleration is imposed by the entire implicit
equation, as printed in P§4, not independently selected.

For either sign, let
Q_(h,N)^±=DF_h(0)[g_(h,N)^±]
                         +D²F_h(0)[a_(h,N)^±,a_(h,N)^±].
Then
|| (N/2)Q_(h,N)^±-Rcal_h(K_h^±)||_Y≤C_r/N,              (S6)
||W_(h,N)^±||_Y≤C_(L,r)N^-L for each fixed L,
||a_(h,N)^±||_(C^m)≤C_(m,r)N^m,
||g_(h,N)^±||_(C^m)≤C_(m,r)N^(m+3).                    (S7)
All constants in these displays are uniform at this fixed design.
In particular t_h²V_h and t_h^-2H_h(K_h^±) are uniformly bounded;
the raw tuning response V_h need not be uniformly bounded.

4. Set m_(h,N)=max_±||W_(h,N)^±||_Y>0 for sufficiently large N,
s_(h,N)=sqrt(Nm_(h,N)), ε_(h,N)=m_(h,N)=s_(h,N)²/N,
f_(h,N)^±=s_(h,N)a_(h,N)^±
                   +(s_(h,N)²/2)g_(h,N)^±.
The actual materials
D_(h,N)^±=D_h(f_(h,N)^±,u_h(f_(h,N)^±))
are legal CB bodies using precisely the same unit plane. Their fixed
outer observer remains B, with gap at least δ/2. Uniformly in small h,
|| (U_(D_(h,N)^±)-U_Dh)/ε_(h,N)-Rcal_h(K_h^±)||_Y
        ≤C_r/N+s_(h,N)+C_r s_(h,N)N^8 →0.              (S8)
This statement uses the actual source-dependent amplitudes ε_(h,N);
it gives no lower bound for them or prescription of arbitrary ε.

The exposed graph cost is
||f_(h,N)^±||_(C^m)
 ≤C_(m,r)[s_(h,N)N^m+s_(h,N)²N^(m+3)].
The tuning increment is bounded by Ct_h²||f_(h,N)^±||_(C²).
The exposed L² cost divided by ε_(h,N) is at least
c_r N/s_(h,N), and diverges. The untouched mouths and routes keep
their accepted geometry; this is a local ambient construction, not
an assertion that the whole-wall reach has become h-independent.

5. The formula does NOT automatically give the two pure N37 fields.
For the chosen circulation it reads
Rcal_h(K_h^±)=Bcal_h ± Pcal_h(r),
Bcal_h=-(λ/4)V_h L_h^-1 H_h(K0_h),
Pcal_h(r)=(i/4)E_h[r/conjugate(q_h)]
                        -(1/4)V_h L_h^-1 H_h(L_(h,r)).        (S9)
Each is realized relative to the SAME physical base U_Dh; subtraction
of two physical responses is not used as a realization.

V_h is injective on the six real controls. Consequently the response
for a given K equals its pure imaginary N37 field if and only if
H_h(K)=0. A real smooth low-frequency correction supported on the
exposed annulus cannot cancel a nonzero tuning-column drift while
leaving that pure field unchanged. The extra actual requirement for
both pure signs is the existence of K^±≥0 with
div(K^±J_h)=±r and H_h(K^±)=0. In this selected K0±L_r construction
it is exactly H_h(K0_h)=0 and H_h(L_(h,r))=0. The accepted seed
provides neither these six real tensor moments nor their solvability.
No nonzero value or failure of solvability on this design is asserted.

## Scope and status

This is a full candidate for the ACTUAL retuned phase response and its
fixed-design uniform h budget, with a precise finite-moment boundary
for the pure signed claim. No uncomputed finite-column drift remains
in the displayed operator. The unresolved arrow is whether actual
allowed tensors satisfy the additional matrix moments for a desired
profile, and then whether the actual target is controllable at an
affordable prescribed scale. No target inverse, real outer-wall
compatibility, changing-design uniformity, Gevrey schedule, second
exact zero wall, or original equal-FF4 pair is claimed.

Accepted mathematical inputs are be009316fe50f7a8,
0344a2af43a272ae, 91c17995419db195, and the fixed-domain/source
inputs 9c6765dbbdd8695f and edce6d1507222d53 used inside Appendix F.
Historical C127/C093–095 credit is preserved without a library reproof.
All new arguments, including the incorporated forward argument and
the additional uniform kernel step, remain within this ONE unaccepted
candidate. TASK forbids fact_submit; no verification is requested.

