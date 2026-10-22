# COMPLETE ARTIFACT: S.md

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



# COMPLETE ARTIFACT: P.md

# Proof of the whole retuned response candidate

execution_backend: PHAROS. stage11r2b round36.
AUTHOR_UNVERIFIED. Every new lemma below is internal to this one proof.
No earlier author statement is promoted to a fact. The accepted facts
are named by their native fact_id. The final Appendix F reproduces the
ENTIRE earlier forward proof as an internal part of the present
candidate, with its unaccepted status explicit.

## 1. Base input, actual charts, and what uniform means

Fix precisely the final finite design in S. Accepted
0344a2af43a272ae gives its exposed transverse zero and protected
ordinary housing annulus, actual original load, all three coefficients,
whole Gram, and same positive-h physical seed. Accepted
be009316fe50f7a8 supplies the following complete baseline objects.
All are at the actual root u_h; put t=t_h in this proof.

In physical coordinates the three moment functionals are
l_j(v)=integral σ_j v, with σ_j=(φ_j/J_(u_h))∘T_(u_h)^-1.
Let W_h be their simultaneous kernel on the zero-wall H¹ space
in the fixed truncation ball. The full outgoing form B_h restricted
to W_h is invertible with norm at most C. The lifts w_j have
l_i(w_j)=δ_ij, B_h(w_j,W_h)=0, and
-(Δ+k²)w_j=Σ_i Z_ij σ_i.
Here Z=Z_h(0,u_h) is the complete three-by-three matrix. Its physical
ordinary far-field columns F obey
Z=t²A_m-ikF*F, b=4πF(-d), Zα=b,
U_Dh=v_h+wα, -(Δ+k²)v_h=-Σ_i b_i σ_i.             (1.1)
The source terms cancel in U_Dh. The matrix F*F includes the entire
sphere and all off-diagonal terms. The complete far-field limit gives
M_h=Z/t² uniformly bounded and uniformly invertible, and
||L_h||+||L_h^-1||≤C. The large physical coefficients are α=t^-1c_h,
with c_h bounded. No full global outgoing inverse is declared uniform.

The complete aperture sets A_h^mouth on Γ_C lie in fixed small caps
around the finite endpoints, separated from P. Their area is O(h²).
The measures
μ_(h,j)=t^-1 Tr_(Γ_C)w_j dS
are supported there, have uniformly bounded total variation and
convergent masses at each endpoint. The complementary trace
ν_(bg,h)=Tr_(Γ_C)v_h dS has total variation O(h³). Exactly on G_C,
w_j/t=P_C μ_(h,j), v_h=U_C+P_C ν_(bg,h).
The resulting actual trace ν_h of U_Dh on Γ_C has uniformly bounded
total variation and converges in its masses to the finite source
weights. These are the COMPLETE trace measures of the accepted
proofs, not a selection of first transverse modes.

For any fixed integer m, the complete fixed kernel
∂_(ν_C,x)P_y^C(x) and its derivatives through order m in x and one
in y are bounded on P times the separated endpoint caps. Integrating
against the measures proves
||κ_j/t||_(C^m(P))≤C_m, ||q_h||_(C^m(P))≤C_m,
q_h→q_ext in C^m(P).                                    (1.2)
For the convergence use the same mass-error plus support-diameter
estimate as accepted0344 P§7, now with m derivatives. This is a direct
new consequence of its exact representation; it does not infer
conormal estimates from small far-field data.

The accepted C¹ lower margins and (1.2) allow a common actual q-value
disk. In its physical parameter disk, the maps q_h are uniformly
C¹-close to the injective limiting map, with inverse Jacobian bounded.
Choose a smaller compact value disk and then fixed concentric annuli
inside it. Their inverse images are contained in the protected
physical annulus after reducing its radii if necessary. Every fixed
higher derivative of the inverse charts is bounded by differentiating
q_h∘q_h^-1=identity and using (1.2) and the Jacobian lower bound.
The pulled metric, inverse metric and physical area density in these
actual coordinates therefore have uniform finite derivative bounds.

Choose r once on the unchanged Γ_C with support in the common
interior annulus and integral r dS=0. Its q_h-coordinate representative
has uniform C^m bounds, and its actual-area integral is still zero.
It is this profile, not an untransported flat mean, that is used below.

## 2. A complete localized kernel estimate, with the resonant return

This section pays the high-frequency uniformity that fixed-body N37
alone does not give. Choose nested protected patches with compact
closures; all input and output cutoffs below are inside them. The
same fixed endpoint caps contain every A_h^mouth.

Let g be smooth and supported on the inner protected patch, and
e_0=E_C[g] on G_C, extended by zero into the cavity and channels
inside C. The extension belongs to the physical fluid H¹ space:
its trace on every artificial mouth interface is zero since g is
supported away from those interfaces. It has zero moments and the
desired trace g on the exposed physical wall, zero trace on the rest.

For every zero-physical-wall test z, integration by parts in G_C gives
B_h(e_0,z)=-integral_(A_h^mouth) (Λ_C g) Tr z dS.           (2.1)
The outward normal of that fluid is -ν_C. The complete outgoing
sphere contribution cancels exactly. Let
F_g(z)=integral_(A_h^mouth) (Λ_Cg) Tr z dS.
Let v_g∈W_h solve B_h(v_g,z)=F_g(z) for every z∈W_h, and set
β_g=(F_g(w_j))_(j=1)^3. Orthogonality and the full decomposition give
the EXACT homogeneous exterior solution
E_h[g]=e_0+v_g+w Z^-1 β_g.                               (2.2)
Indeed the right side has trace g, and its form against arbitrary
zero-wall tests is zero after splitting those tests into W_h and all
three lift coordinates. The moment-source terms of the last two
summands cancel the residual of e_0 in that full equation. Outgoing
uniqueness identifies it with E_h[g]. No new physical incident field
has been supplied by this auxiliary mathematical operator.

Let K_C(y,x) be the Schwartz kernel of Λ_C off its diagonal, with
physical-area convention. Here y lies in the fixed endpoint caps
and x in the protected input patch, so it is smooth with all
derivatives bounded. For each x define
F_x(z)=integral_(A_h^mouth) K_C(y,x) Tr z(y)dS_y,
v_x=(B_h|W_h)^-1 F_x,
β_x=(F_x(w_j))_j, b_x=β_x/t.
The fixed Γ_C trace bound H¹→L⁴ and the O(h²) aperture area give
||∂_x^α F_x||_(W_h*)≤C_α h^(3/2),
||∂_x^α v_x||_(H¹)≤C_α h^(3/2).                         (2.3)
All norms use the full ambient functions, with zero extension through
material. Hölder and the same trace bound then give
||Tr_(A_h^mouth)∂_x^α v_x||_(L¹)≤C_α h³.                 (2.4)
The complete physical measures μ_(h,j), not a limiting approximation,
give
b_x,j=integral K_C(y,x)dμ_(h,j)(y), ||∂_x^α b_x||≤C_α.    (2.5)

Outside C, v_x is precisely P_C of its entire aperture trace; it has
zero trace on the rest of Γ_C and is homogeneous and outgoing there.
Combining (2.2) with β_x=tb_x and Z=t²M_h yields the exact observation
kernel correction
T_h(x)=v_x|_Y+(w/t)|_Y M_h^-1 b_x.                       (2.6)
Equations (2.3)–(2.5), the fixed housing Poisson map into the original
Y, and the accepted w/t receiver bound give
sup_x ||∂_x^α T_h(x)||_Y≤C_α.                            (2.7)
For the local normal derivative at an output y in a protected patch,
use the separated full housing kernel on the aperture traces:
S_h(y,x)=∂_(ν_y)v_x(y)+(κ_h(y)/t)^T M_h^-1 b_x.           (2.8)
Every mixed finite derivative of (2.8) is uniformly bounded by
(1.2), (2.4) and the same separated-kernel estimate. This proves S3,
including the original complex O_η and ALL FF4 angles.

The transpose convention is bilinear throughout. In particular the
complete outgoing Λ_h is symmetric for this transpose, but need not
be real. The incoming map is its entrywise complex conjugate. On the
fixed protected patch, (2.8) therefore transfers N37's complete
decomposition to
Λ_h=L_h^out+iK_h^rad,                                  (2.9)
where L_h^out is a real symmetric order-one operator with principal
symbol -|ξ|_g, and K_h^rad is a real symmetric smooth kernel.
The fixed housing part has its fixed complete symbol; the additional
smooth kernels and all their finite seminorms are uniformly bounded
by (2.8). Here the letter L_h^out is different from the six-control
matrix L_h. No claim is made about an unweighted global DtN bound
on the degenerating mouths or cavity wall.

For later use define the zero-moment Dirichlet solution
E_h^c[g]=E_h[g]-w l(E_h[g]).
Green's identity between E_h[g] and each sourced lift in (1.1) gives
Z l(E_h[g])=integral_(Γ_h) κ_h g dS.                     (2.10)
The exterior bilinear Wronskian is zero, and the inner normal is
-ν_h; these two signs give the positive right side. Hence S4 follows
by taking the exposed normal derivative. On P×P the correction has
kernel κ_h(y)^T Z^-1κ_h(x), equal to
(κ_h(y)/t)^T M_h^-1(κ_h(x)/t).
It and every fixed derivative are uniformly bounded. This retains
the exact full finite-mode feedback and all remaining complement
modes.

## 3. Uniform forward map and actual area tensors

Appendix F is a complete internal proof of the localized retuned
forward theorem, with the exact same reference moments and supports
as here. It is NOT cited as a previously accepted assertion. Its
carrying facts are be009, 9c6765 and edce6. The final finite design
from0344 meets the be009 assumptions used there. For clarity, its
decisive steps and the slightly stronger product-space consequence
needed here are as follows.

The ambient maps have disjoint supports, so their pulled forms obey
B(f,u)-B(0,u_h)=Δ_fB+Δ_uB exactly, with
|Δ_fB(v,z)|≤C||f||_(C²)||v||_(H¹(N))||z||_(H¹(N)),
|Δ_uB(v,z)|≤C|u-u_h|||v||_(H¹)||z||_(H¹).
The baseline lifts are O(t) in the fixed exposed collar N by the
complete aperture measures. On u=u_h+t²s, the full complementary
inverse and its form resolvent yield
||w(f,s)-w^0||_(H¹)≤C(t||f||_(C²)+t²|s|).
Orthogonality gives the EXACT two-sided identity
Z_ij(f,s)-Z_ij(0,0)=[B(f,s)-B(0,0)](w_i(f,s),w_j^0).
There are two local t factors on the exposed support. Thus Z/t²,
the full normalized receivers w|_Y/t, the normalized original load,
and the complementary observed field are bounded analytic maps on
an h-independent complex product ball. The exact proofs of the
fixed Y receiver, every moment source, original load and full Gram
are retained in Appendix F §§1–6.

The normalized base matrix M_h^-1 is bounded. Shrink this complex
product ball so the difference of its normalized matrix from M_h
is below 1/(2 sup||M_h^-1||). The Neumann series now gives a bounded
inverse on the entire smaller product ball. This is an inverse for
the normalized three-by-three matrix, not for the full resonant
operator. Therefore
Uhat_h(f,s)=U_h(f,u_h+t²s)
has uniformly bounded mixed derivatives through any prescribed
finite order on a smaller ball into Y. Cauchy estimates use only
the product-ball bounds just proved. This also proves
||t²V_h||_(R⁶→Y)≤C.                                    (3.1)

At f=0 all s-dependent fields have zero Dirichlet trace on a larger
protected patch, with no volume source there. The lift difference
divided by t has H¹ bound O(t|s|), and the background difference has
H¹ bound O(t²|s|); fixed local boundary elliptic estimates give their
exposed conormal derivatives in every fixed C^m norm. The normalized
coefficient c_h(f,s) has the same bounded mixed derivatives as above.
Using U=v+wα and κ_h/t from (1.2) proves
||t²∂ν V_h||_(R⁶→C^m(P))≤C_m.                           (3.2)
This is a local separated-support assertion, not a high-order
conormal bound on the entire shrinking wall.

The real implicit equation for Re Z=t²A_m has derivative L_h in
the rescaled variable s. Appendix F §5 solves it on an independent
ball by a real contraction and derives its first three derivatives.
All mixed derivatives used here are thereby bounded in the variables
(f,s), and the full retuned map has the uniform C³ bound in S1.
The four terms in each mixed chain rule are not discarded merely
because the AMBIENT coefficient supports are disjoint.

Now apply accepted91c17995419db195 P§§1–3 on the actual q_h chart.
Its construction is explicit: with actual area
dS=μ_h(R,θ) R dR dθ, J_h^flat=R²dθ, put
b_h^circ=μ_h^-1 ∂θ,
S0_h=(b_h^circ⊗b_h^circ)/(b_h^circ·J_h)
                      +I-J_h⊗J_h/|J_h|²,
K0_h=χ(R)²S0_h.
Then div(K0_hJ_h)=0 and S0_h is positive definite on the common
compact annulus. For r, N37's radial primitive minus its angular
average, together with the periodic angular primitive, produces
V_(h,r) supported in A1_h with div V_(h,r)=r. The periodic primitive
exists exactly because integral r dS=0. Its symmetric tensor
L_(h,r)=(V⊗J+J⊗V)/|J|²-(V·J)J⊗J/|J|⁴
satisfies L_(h,r)J_h=V_(h,r).
The uniform chart bounds of §1 make every fixed derivative bound
uniform in h. A fixed sufficiently large λ makes
K_h^±=λK0_h±L_(h,r) positive with a uniform margin where the
amplitudes are active.

For completeness, the finite phase list need not be chosen anew
without control for every h. At the limiting chart choose the finite
positive rank-one representations and squared partition of unity
from N37 P§3. Their bases remain invertible and their positive
coefficients remain positive for all small h by the C∞ chart
convergence. The SAME constant covectors in q_h coordinates give
the deformed bases. Solve their finite coefficient systems, take
their smooth positive square roots, and multiply by the same radial
cutoff and transported partition. Their finite C^m bounds are uniform.
Choose the covector scalings with strict factor larger than two,
using the common gradient bounds. All ± mixed phases and doubled
phases then have uniform noncritical lower bounds. This proves the
uniform version used in S; it is not an inference from a fixed-h
N37 constant.

## 4. Exact first and second derivatives, including complete compensators

All partial derivatives here are at (f,u)=(0,u_h), with f and u
independent. Write a=a_(h,N)^± and suppress the sign.
Let η=Du_h(0)[a]. The exact implicit differentiation gives
η=-L_h^-1 Re Z_f[a],
D²u_h(0)[a,b]=-L_h^-1 Re{Z_ff[a,b]+Z_fu[a,Du_h b]
              +Z_uf[Du_h a,b]+Z_uu[Du_h a,Du_h b]}.     (4.1)
These are derivatives of the actual six-real equation.

Let W=DF_h(0)[a]=U_f[a]+V_hη. The first shape derivative is
U_f[a]=-E_h[q_h a], and V_hη=-E_h[q_h τ_h(η)].
The full real compensator chosen here is
g=H_geom a²-2a Re[(∂ν W)/q_h].
The quotient is evaluated only on a larger nonzero-q annulus and
is multiplied by the supported a, so it extends smoothly by zero.
The second derivative of the actual control along the path
f(s)=sa+s²g/2 is
ζ=Du_h(0)[g]+D²u_h(0)[a,a]
 =-L_h^-1 Re{Z_f[g]+Z_ff[a,a]+2Z_fu[a,η]+Z_uu[η,η]}.    (4.2)
The complete second observed field is
Q=U_f[g]+U_ff[a,a]+2U_fu[a,η]+U_uu[η,η]+V_hζ.           (4.3)
No term is suppressed. In particular the actual second acceleration
ζ is not a six-vector that can be selected after computing Q.

On the exposed wall, where the graph convention is exactly normal,
differentiate its exact zero trace twice. Since the base trace is
zero and the source is absent there,
∂ν²U_Dh=-H_geom q_h.
Consequently the complete second exposed trace is
Q|_P=-2a∂νW+H_geom a²q_h-gq_h
     =-2i a Im(conjugate(q_h)∂νW)/conjugate(q_h).        (4.4)
On the tuning patch the trace is the one induced by η, ζ and the
original ambient T_u. Formula (4.3) includes its tangential and
second-geometric effects; no independent tuning compensator is
postulated. It also includes the true field in the entire exterior,
not only (4.4).

For reference, the source feedback can alternatively be read through
Appendix F §8. If bars denote total retuned derivatives, then
B_1=B_f+B_u u_1,
B_2=B_ff+B_fu u_1+B_uf u_1+B_uu[u_1,u_1]+B_u u_2.
The full zero-moment equations determine w_1,w_2 and v_1,v_2.
For the normalized receiver H, background V, load β and matrix M,
U_1=V_1+H_1c+Hc_1,
U_2=V_2+H_2c+H_1[a]c_1[b]+H_1[b]c_1[a]+Hc_2,
c_1=M^-1(β_1-M_1c),
c_2=M^-1(β_2-M_2c-M_1[a]c_1[b]-M_1[b]c_1[a]).
The actual full Gram derivatives include
G_1=F_1*F+F*F_1,
G_2=F_2*F+F*F_2+F_1[a]*F_1[b]+F_1[b]*F_1[a],
and β_j=4πF_j(-d). These are identities of the unchanged unit-plane
problem. They verify that (4.1)–(4.3) retain the load, background,
third column and radiation; none is a free amplitude.

## 5. The complete Schur Hessian and its averaged tensor moment

The first exposed derivative is
Z_f[a]_ij=integral_P a κ_iκ_j dS.                        (5.1)
Its positive sign follows from differentiating the full form:
on the material-outward velocity aν, the fluid outward normal is
-ν, and the zero-trace divergence flux is +aκ_iκ_j. The deformation
is identity on all moment sources, so no source transport occurs
in this particular partial derivative.

The Eulerian lift derivative for fixed u is
w_j'[a]=-E_h^c[κ_j a].                                  (5.2)
Indeed its boundary trace is -κ_j a, its moment derivative is zero,
and its sourced equation is obtained by differentiating (1.1).
Equations (2.10) and (5.1) give exactly its full source derivative,
so (5.2) is not a homogeneous-lift approximation.

Differentiating its conormal along the normal graph gives
κ_j'[a]=-Λ_h^c[κ_j a]-H_geom aκ_j.
The tangential trace of w_j is zero, and its source vanishes near P.
The area derivative is H_geom a dS. Hence
Z_ff[a,a]_ij =
-integral_P {aκ_iΛ_h^c(κ_j a)+aκ_jΛ_h^c(κ_i a)
                              +H_geom a²κ_iκ_j}dS.    (5.3)
All curvature terms here are with the actual area and normal.

First use the ordinary complete compensator
g0=H_geom a²+2a Re[Λ_h(q_h a)/q_h].
Then
D_N,ij:=Z_f[g0]_ij+Z_ff[a,a]_ij
 =integral a{(κ_iκ_j/q_h)Λ_h(q_h a)
       +(κ_iκ_j/conjugate(q_h)) conjugate(Λ_h)(conjugate(q_h)a)
       -κ_iΛ_h^c(κ_j a)-κ_jΛ_h^c(κ_i a)}dS.             (5.4)
The notation conjugate(Λ_h) means entrywise incoming conjugation,
not a bilinear transpose. This identity includes the whole outgoing
radiative part and the exact finite-rank correction in Λ_h^c.

Here is the calculation of the new term, with its coefficient.
Write q=q_h, κ_i=κ_(h,i), R=|q|, s_ij=κ_iκ_j, and
L=L_h^out from (2.9). Every contribution to (5.4) from K_h^rad
or Λ_h^c-Λ_h is a smooth-kernel quadratic form. Applied to the
finite noncritical carriers it decays faster than any power of N.
After division by t² its constants remain uniform: each exterior
κ has a factor t, the finite-rank kernel is uniformly bounded by
§2, and all remaining coefficients and radiative kernels have
uniform finite seminorms.

The remaining quadratic form is exactly integral a T_ij a dS,
where the bilinearly symmetric operator is
T_ij =
 (M_(s_ij/q)L M_q+M_q L M_(s_ij/q)
  +M_(s_ij/conjugate(q))L M_conjugate(q)
  +M_conjugate(q)L M_(s_ij/conjugate(q)))/2
  -M_κi L M_κj-M_κj L M_κi.                            (5.5)
Multiplication operators are denoted by M. Symmetrization is valid
because L is symmetric for physical-area bilinear transpose.

The kernel multiplier of (5.5) at (x,y) is
A(x,y)=
 [s(x)q(y)/q(x)+s(y)q(x)/q(y)
  +s(x)conjugate(q(y))/conjugate(q(x))
  +s(y)conjugate(q(x))/conjugate(q(y))]/2
 -κ_i(x)κ_j(y)-κ_j(x)κ_i(y).
It and its first y derivative vanish at y=x. Its second y derivative
at that diagonal is the tensor
2∇κ_i⊙∇κ_j
 -∇(s/q)⊙∇q-∇(s/conjugate(q))⊙∇conjugate(q)
 =2{R²∇(κ_i/R)⊙∇(κ_j/R)-κ_iκ_j∇θ⊗∇θ}
 =2B_(h,ij).                                           (5.6)
To check the equality, put l=∇log R and v=∇θ. Then
∇q/q=l+iv and ∇conjugate(q)/conjugate(q)=l-iv.
On expanding, the l⊗l and mixed l terms cancel, leaving precisely
the expression displayed. Because the diagonal value and gradient
vanish, coordinate Hessians and covariant Hessians agree in (5.6).

Use N37's quantization D=-i∂. Multiplication by the quadratic
difference kernel contributes minus one half of its Hessian contracted
with the ξ-Hessian of the principal symbol of L. That symbol is
-|ξ|_g. Thus the order-minus-one symbol of T_ij is
σ_-1(T_ij)(x,ξ)
 =|ξ|_g^-1 B_(h,ij):(I-ξhat⊗ξhat).                    (5.7)
This also follows directly by Taylor-expanding the exact product
symbol Σ f(x) integral exp(ix·η)ell(x,ξ+η)ghat(η)dη:
the zeroth and first terms cancel; the quadratic term is
-(1/2)∂_ξ²ell contracted with (5.6). Lower order ell0∈S⁰ contributes
only order -2. This checks both the sign and the factor.

There is a quantitative remainder, rather than just a formal symbol.
Cut off to the fixed compact coordinate neighborhood. On
|η|≤|ξ|/2, the third Taylor remainder for ell∈S¹ is bounded by
C<ξ>^-2 |η|³. On the complementary region, the growth of ell and
the two subtracted Taylor terms, multiplied by <ξ>², is bounded by
a fixed polynomial of degree at most three in <η>. Fourier decay
of each compact coefficient bounds its integral by a finite C^m
seminorm. The ell0 quadratic term is bounded the same way using
its second ξ derivative. The separated part of each kernel is
smooth and has arbitrary decay by integration by parts in the
input variable. Thus the remainder after (5.7) has a symbol with
absolute value at most Ct²<ξ>^-2. The needed first derivatives of
the principal part have the corresponding uniform bound. Taking,
for example, coefficient, cutoff, chart and smooth-kernel derivatives
through order24 is a sufficient finite budget here; no constant
uniform in that derivative order is asserted.

For each actual q_h-coordinate linear phase, the exact Fourier
translation by N times its fixed covector is the one in accepted
N37 P6d. Splitting amplitude Fourier variables at N|covector|/2
gives L² error Ct²N^-2 after the leading term N^-1σ_-1(T)(dφ)a.
The cosine diagonal average contributes one half. Every doubled
or mixed phase has a common nonzero gradient by §3 and is integrated
once more by parts. This proves, for the COMPLETE carrier sum,
|| N t^-2 D_N
     -(1/2)t^-2 integral K_h^±:B_h dS ||≤C_r/N.          (5.8)
The real part is therefore
N Re D_N=(1/2)H_h(K_h^±)+O(t²/N).                        (5.9)
The limiting tensor is the whole K, not just div(KJ). In particular
div(K0_hJ_h)=0 does not cancel its matrix moment in (5.9).

## 6. Retuning derivatives and the full observed leading operator

The first derivative (5.1), divided by t², pairs a noncritical
oscillatory carrier with the smooth coefficient κ_iκ_j/t².
Repeated integration by parts in the actual q_h chart yields
|η|/t²≤C_(L,r)N^-L for every fixed L.                    (6.1)
The complete supported observation kernels in (2.7) and q_h bounds
give the same arbitrary-decay bound for U_f[a]. Equations (3.1)
and (6.1) therefore prove S7's bound for W=U_f[a]+V_hη.

The actual compensator in (4.4) differs from g0 by
g-g0=-2a Re[(∂νV_hη)/q_h].
By (3.2) and (6.1) its C^m norm is O_(m,L,r)(N^-L), with
an arbitrary reduction of L to cover derivatives of a. In particular
no first retuning derivative has been set to zero: this is its
proved asymptotic size.

In the normalized variables (f,s), all mixed U and Z/t² derivatives
are uniformly bounded by §3. Since ||a||_(C²)=O(N²) and
η/t² is arbitrarily rapidly decaying, every term containing η in
(4.2)–(4.3), after the appropriate normalizations, is arbitrarily
rapidly decaying. The same is true of replacing g by g0. For example
Z_fu[a,η]/t² = ∂_f∂_s(Z/t²)[a,η/t²],
U_fu[a,η]=∂_f∂_s Uhat[a,η/t²].
The factors O(N²) are paid by taking a larger fixed integration-by-
parts order. The η² terms use two such factors, and remain smaller.
This accounts for every mixed term before taking a limit.

Combining (4.2), (5.9), and these bounds gives the exact asymptotic
for the actual second control:
N ζ=-(1/2)L_h^-1 H_h(K_h^±)+O(t²/N).                    (6.2)
It is this term, not the rapidly small first tuning derivative,
that survives in the full observed second response.

For the unretuned complete compensated field, the calculation in
accepted N37 P§§5–7 gives
N{U_f[g0]+U_ff[a,a]}
       =(±i/2)E_h[r/conjugate(q_h)]+O_Y(1/N).            (6.3)
We check its h uniformity, rather than quoting it from the fixed-body
statement. Its commutator uses the local complete symbol of Λ_h,
now uniformly controlled by (2.8)–(2.9). Its complex tests are the
actual E_h observation kernel divided by conjugate(q_h), and form
a uniformly bounded C⁸ family by (2.7) and the q_h lower bounds.
The finite phases and amplitudes have the uniform bounds in §3.
Its full smoothing radiation term is included in (2.9).
The direct estimates N37(6c.4), (6.4), (6.6), (7.1) consequently have
one constant at this finite design for all small h. The observer
used here is the original O_η and real complete FF4 sphere; the
kernel proof (2.7) supplies this norm directly and does not assert
that N37's chosen tube happens to contain O_η.

Finally insert (6.2) and (6.3) into (4.3), keeping V_hζ. Since
t²V_h is uniformly bounded,
(N/2)Q
 =(±i/4)E_h[r/conjugate(q_h)]
                  -(1/4)V_hL_h^-1 H_h(K_h^±)+O_Y(1/N),
which is S6 and the operator S2. This proves both its finite-h
meaning and its fixed-design uniform budget. It does not replace
the six-column term by a prescribed complex coefficient.

The bounds for g follow from the complete local order-one operator
in (2.9). A convenient finite Sobolev estimate is
H^(m+3)→H^(m+2)→C^m on the fixed two-dimensional patch, with larger
cutoffs. Together with Leibniz's rule and the uniformly smooth
separated correction, it gives ||g0||_(C^m)≤C_(m,r)N^(m+3).
The rapidly small correction g-g0 preserves that bound.

## 7. One actual physical realization and its complete cost

The phase construction has uniformly nonzero L² carrier size:
||a_(h,N)^±||²_(L²)
  =(1/2)Σ_j integral (a_(h,j)^±)²dS+O(1/N)≥c_r²>0.       (7.1)
All mixed terms are controlled by the uniform noncritical phase
bounds, and the positive tensor margin supplies the lower bound.

If W=DF_h(0)[a] were zero in Y, its full FF4 would vanish. Outgoing
uniqueness and continuation would force the homogeneous derivative
field to vanish throughout G_Dh. Its exposed boundary value is
-q_h a; q_h is nonzero on the support and a is nonzero by (7.1).
This is a contradiction. The tuning trace, supported elsewhere,
cannot cancel that boundary value. Thus m_(h,N)>0. Its upper bound
is C_LN^-L for every fixed L uniformly in h. The source-defined
s=s_(h,N)=sqrt(Nm_(h,N)) therefore tends to zero faster than every
fixed inverse power, uniformly in h; no lower bound or monotonicity
is used.

Use the actual f=sa+s²g/2. Its C² norm is bounded by
C(sN²+s²N⁵). It lies in the independent forward ball for all large
N, uniformly in h. The exact Taylor polynomial of the retuned map
through order s² is sW+s²Q/2. Its remaining terms consist of the
mixed Hessian term s³D²F[a,g]/2, the pure-g Hessian term
s⁴D²F[g,g]/8, and the entire cubic C² Taylor remainder. Thus
||Rem||_Y≤C_r{s³N⁷+s⁴N^10+(sN²+s²N⁵)³}.                (7.2)
For sN³≤1 this is at most C'_r s³N⁷. Dividing by ε=s²/N
gives C'_r sN⁸. Meanwhile ||sW||_Y/ε≤s. Combining this with
S6 proves S8. The exponent8 is stated deliberately: the incorporated
uniform forward estimate has C² input, so N37's C¹-based N^6
remainder is not copied here.

The ambient graph acts only in the fixed exposed collar, and the
control map only in its fixed cavity collar. The forward construction
is identity near every mouth, route, rounding and B. Both are
orientation-preserving diffeomorphisms for the stated small norms.
They carry the whole original material, wall and own exterior to
the new ones, preserving all three connectedness conditions and
one-sidedness. They also preserve connected B minus material.
The gap bound δ/2 is the one actually proved in Appendix F.

There is no need to fit f into the minimum global ch² reach near
an untouched rounding. The local ambient supports have fixed positive
geometric clearances. The control increment is at most
Ct²(sN²+s²N⁵); it is in the accepted O(h³) root neighborhood for
small h because t²=o(h³) and the independent f radius is fixed.

The exposed C^m estimate is immediate from S7. The stronger expansion
of the actual controls follows by Taylor-expanding s_h(f):
|u_h(f)-u_h|/t²≤C_L sN^-L+C_r s²/N+C_r s³N⁷.             (7.3)
The first coefficient uses (6.1), the second uses (6.2), and the
same mixed-term calculation as (7.2) applies to the uniformly C³
rescaled control map. All physical control-profile derivatives on
their fixed support are bounded independently of h. Thus their
displacement is smaller than the leading exposed oscillation for
large N; no free actuator is being hidden in the geometry estimate.

Finally ||g||_(L²)≤C_rN³ and (7.1) imply
||f||_(L²)≥s c_r-(s²/2)C_rN³≥(c_r/2)s.
Consequently ||f||_(L²)/ε≥(c_r/2)N/s. This is a lower bound on
the actual constructed exposed displacement, not an inference from
an upper bound. It proves the divergent normalized geometric cost.
Uniform high-frequency decay therefore does not furnish an affordable
prescribed-ε inverse or a common iteration budget.

## 8. Which signed statement is true, and the actual obstruction to absorption

Linearity of (S1) in K gives S9 immediately. The circulation is
essential for positivity of both K_h^±. Its zero divergence removes
the ordinary N37 imaginary term, but it does not remove H_h(K0_h).
Thus the two actual increments have a common finite-column offset
unless that full matrix moment vanishes. This is the first logical
difference from the unretuned physical map.

The tuning map V_h is injective over R⁶. Indeed V_hv=0 in Y
would, by FF4 uniqueness, imply q_h τ_h(v)=0 on the complete wall.
If τ_h(v) is nonzero, it is nonzero on an open part of its protected
smooth cavity patch. There q_h would vanish with the already zero
Dirichlet trace. Extending by zero through that patch yields a
distributional Helmholtz solution: both the value and normal
derivative jumps are zero. Interior elliptic regularity and unique
continuation force U_Dh to vanish on the connected own exterior.
That contradicts the unit incident plane and outgoing scattered
field. Thus τ_h(v)=0.

The six normal profiles themselves are independent at u_h. The
actual cavity wall there is the radial graph
x0+R[1+f_(u_h)(ω)]ω. The Eulerian velocity induced by v is the
radial vector R f_v(ω)ω. Its material-normal projection multiplies
f_v by a nowhere-zero smooth radial-normal factor. The six functions
χ(ω)Y(ω)^TT_αY(ω) are independent on their open support, exactly as
in accepted be009's invertible six-control Gram proof. Hence v=0.
This proves injectivity at the actual root, not just in its h=0 limit.

It follows that the column correction in S2 is zero exactly when
H_h(K)=0. These are six real equations because L_h is invertible;
a degeneracy of the exterior columns cannot make them disappear.

Consider an additional real low-frequency exposed correction b at
the normalized output scale. Its retuned first derivative is
DF_h(0)[b]=-E_h[q_h b]-V_h L_h^-1 Re integral bκ_hκ_h^T dS.
If it canceled a nonzero tuning-column field while preserving the
specified pure N37 field, equality of the two observed outgoing
fields and uniqueness would hold in the entire exterior. Taking
the trace on the exposed support gives q_h b=0. Since q_h has
a positive lower bound there, b=0. The remaining tuning field
then vanishes only if its six-vector is zero. Thus an actual
allowed real exposed correction cannot absorb the drift at no
change to the claimed imaginary field.

There IS further actual tensor freedom: K can be changed by a
tensor with div(KJ_h)=0, subject to retaining nonnegativity. Whether
that freedom solves H_h(K)=0 is a new coupled positive-tensor
moment problem. The pure signed realizability class furnished by
this mechanism is precisely the profiles for which there are
positive tensors of the constructed smooth phase-decomposable
type with both divergence equations and both matrix-moment
equations. We have not proved it equals all mean-zero profiles,
nor proved it is smaller for the selected actual design.
For the particular λK0±L_r pair, simultaneous vanishing is exactly
H_h(K0)=H_h(L_r)=0. Choosing λ freely cannot cure a nonzero common
moment while preserving both equations.

A diagnostic local symbol check guards against declaring the
correction identically zero by algebra: on a flat chart take constant
nonzero real q and a varying real test coefficient κ. Then B=∇κ⊗∇κ.
For an oscillation in the first coordinate and κ varying in the
second, (5.7) gives the positive quadratic average
(1/2)integral a_amplitude²|∂_2κ|²/|dφ|.
The same sign follows by expanding -sqrt(N²-∂_2²).
This is a symbol consistency test, NOT a physical CB example;
constant q has no vortex, and these κ are not assigned lift data.
It refutes only an alleged universal algebraic cancellation.
No nonzero moment or impossibility theorem for the actual design
is inferred from it.

## 9. Source status, result boundary, and natural stopping point

The exact result of this candidate is (S2) with a full fixed-design
uniform realization budget, together with the extra real moment
condition for a pure signed direction. The complete localized
high-frequency kernel is paid in §2 using the full accepted
aperture measures; it is not paid by a generic full resonant inverse,
by C¹ conormal closeness alone, or by fixed-h N37 constants.

The unpaid arrow is now specific: prove the required zero matrix
moments for allowed positive carrier tensors on this actual design,
or otherwise determine the target's compatibility with the displayed
linked correction. The actual target selection/inverse work assigned
to N46 is not redone. No exact second wall or pair follows from
the normalized sequences, and their amplitudes have no lower bound.

The entire object, including Appendix F, remains AUTHOR_UNVERIFIED.
TASK forbids a native gate and an automatic successor. This packet,
its native awareness publication and the natural round report are
the authorized stopping boundary.

# Appendix F. Complete internal forward argument

The text below is the entire proof of author source
3b40def940d3f9b1, read in full this round and incorporated as part
of THIS proof obligation. It is not a verified predecessor. Its
own historical source header and section numbers are preserved.
Its arbitrary fixed be009 design is specialized here to the final
accepted0344 design, with the protected patch and common observer
specified above. No mathematical assertion in it inherits acceptance
from being copied. New §3 gives the additional normalized product
inverse and local tuning-conormal consequence actually used above.

# Complete localized nonlinear forward proof attempt

execution_backend: PHAROS. stage11r2b, round35.
**AUTHOR_UNVERIFIED. No native gate.** This proof is one internal
argument for S.md; no new intermediate claim is used as a verified
predecessor. All constants below may depend on the frozen finite
design and its separated patch. They never depend on small h.

## 1. Accepted input at the actual root, and the localized small factor

Use precisely the reference space of **be009316fe50f7a8**:

    V_h={v∈H¹(B_T): v=0 a.e. on D_(h,0)},
    ℓ_j(v)=∫_(K0) φ_j v,
    W_h={v∈V_h: ℓ_1(v)=ℓ_2(v)=ℓ_3(v)=0}.

Here B_T is one fixed enclosing ball, K0 is the fixed reference
cavity, and the real φ_j are the three L²-orthonormal cavity
eigenfunctions extended by zero. Thus ℓ_i(φ_j)=δ_ij. All spaces
carry the ambient H¹ norm; their duals use that norm. Bilinear
forms and moments have no complex conjugation. Conjugation is
inserted explicitly in energy identities.

The accepted proof, §§3–5, supplies the exact ambient controls
T_u, their fixed separated supports, the full form B_h(0,u),
the uniform inverse of B_h(0,u)|_(W_h×W_h) on a fixed small
complex u ball, and moment-normalized lifts w_j(h,0,u) in φ_j+W_h.
This is an inverse on the ENTIRE zero-moment space. The cavity
kernel is exactly three dimensional and all remaining cavity,
tube, exterior and spherical modes belong to this complement.

At the actual real root u_h, write B_h^0=B_h(0,u_h),
w_j^0=w_j(h,0,u_h), Z_h^0=(B_h^0(w_i^0,w_j^0)), and v_h^0∈W_h
for the complementary solution with the original incident load.
The following are accepted inputs from be009 §§4–8:

    ||(B_h^0|W_h)^-1||≤C,
    ||w_j^0||_(H¹)+||v_h^0||_(H¹)≤C,
    Re Z_h^0=t² A_m,
    L_h=D_u Re Z_h(0,u_h):R⁶→Sym₃(R),
    ||L_h||+||L_h^-1||≤C.                              (1.1)

The last bound at u_h, rather than at zero, follows also directly
from the accepted uniformly bounded second u derivatives and
|u_h|=O(h³). We use the Frobenius norm on Sym₃, identified with
R⁶ by the seed's fixed orthonormal basis.

The full aperture set A_h⊂Γ_C is a union of shrinking mouth
neighborhoods, of total area ≤C h² and diameter ≤C h at each
fixed center. At this SAME root the accepted measures

    μ_(h,j)^0=t^-1 Tr_(Γ_C) w_j^0 dS

are supported on A_h and obey

    sup_h ||μ_(h,j)^0||_TV≤C,
    μ_(h,j)^0(A_(h,p))→r_(p,j).                         (1.2)

The physical and reference fields agree near Γ_C because T_u
is identity there. The complete exterior representation is

    t^-1 w_j^0(x)=∫_(A_h) P_y^C(x)dμ_(h,j)^0(y),
                                            x∈G_C.      (1.3)

The accepted far-field limit is H_j^m=Σ_p r_(p,j)P_(y_p)^C,
with full ordinary far-field columns F^m and strictly positive
G^m=(F^m)*F^m. Consequently, for h small,

    ||t^-1 F_h^0||_(C⁰(S²))≤C,
    λ_min((t^-1F_h^0)*(t^-1F_h^0))≥g_m/2,
    g_m=λ_min G^m>0.                                  (1.4)

The accepted exact baseline radiation identity is
Z_h^0/t²=A_m-ik(t^-1F_h^0)*(t^-1F_h^0). Thus its normalized
matrix is also bounded above, with no inverse estimate being
assumed for the unnormalized full operator.

All the asymptotic work establishing (1.2)–(1.4) is already
inside the accepted seed. In particular its ch² complex-control
ball and Cauchy estimate were used to transfer the relative
aperture law to u_h=O(h³). We neither infer these estimates from
an absolute error divided by t nor replace u_h by a closed-cavity
root. No f derivative of that limiting argument will be taken.

Now derive the local input needed for this new proof. Choose the
fixed neighborhood N of P⁺ sufficiently small that its closure
is separated from fixed neighborhoods of all mouth centers,
the cavity, the complete routes and tuning supports. For h small
A_h lies in those fixed mouth neighborhoods. On the fluid side
of N, the kernel P_y^C(x) and its first x derivatives are uniformly
bounded for y in those neighborhoods, including x at the smooth
zero wall. This is an off-diagonal assertion on ONE fixed wall C.
Accepted 9c6765dbbdd8695f, Part I §2, explicitly proves joint
smoothness of the complete Dirichlet Green kernel away from
pole collisions, including boundary derivatives in separated
variables, and identifies its Poisson kernel as ∂_(ν_y)G_C(x,y).
The fixed solid torus C satisfies its smooth complete-wall
and connected-exterior hypotheses. Compact separated sets
therefore give the claimed uniform bound. The construction
can also be described in the present coordinates: the outgoing
Dirichlet Green
kernel is Φ_k(x-y) minus the fixed outgoing solution that cancels
its boundary values. Away from x=y its differentiated fundamental
kernel is smooth. Localize the y source in a mouth neighborhood.
The resulting field solves homogeneous Helmholtz and has zero
Dirichlet data on a larger patch about N. The fixed-boundary
Dirichlet estimates of accepted **9c6765dbbdd8695f**, Part I §0,
and the fixed source construction in be009 §1 bound its derivatives
on smaller patches; differentiating the separated source yields
the same conclusion for kernel parameters. In particular there
is no estimate at a degenerating junction or on the kernel diagonal.

Integrating these bounded kernels against (1.2) in (1.3) gives

    ||w_j^0||_(H¹(N))≤C t.                             (1.5)

Inside material the field is extended by zero. Its trace at the
fixed wall in N is zero, so this extension has the same H¹ bound
and has no jump contribution to its first weak derivative. The
norm in (1.5) is exactly the local norm needed in a coefficient
form pairing. This proves the localized t factor internally;
the exposed-conormal claim in unaccepted A42 is not a premise.

We will also use the accepted exterior columns on any fixed
surface separated from Γ_C. Formula (1.3), its full far field,
and bounded variation give their O(t) bound there directly.

## 2. One actual ambient chart and the complete pulled-back forms

Take normal coordinates y+sν_C(y) over a neighborhood of the
closure of P⁺, with a fixed radius smaller than the separation
used in §1. A fixed cutoff in s, and a tangential cutoff equal
to one near the closure of P, define a bounded linear map

    f↦V_f∈C²_c(N;R³),
    V_f(y)=f(y)ν_C(y) on Γ_C,
    ||V_f||_(C^j)≤C||f||_(C^j), j=0,1,2.               (2.1)

Set Φ_f=Id+V_f. If C||f||_(C¹)<1/2, its inverse at x' is the
unique solution of x=x'-V_f(x), by contraction on R³. Its
derivative is invertible everywhere and its determinant positive.
For smooth f it and its inverse are smooth. The path Id+τV_f,
0≤τ≤1, has these properties, so it is an ambient isotopy.

Write T_u=Id+W_u for the seed's fixed radial-cutoff map. W_u is
linear in u. Reduce fixed radii so the neighborhoods carrying
V_f and W_u, together with their images, are disjoint. Then,
for real parameters,

    Θ_(f,u)=Φ_f∘T_u=Id+V_f+W_u.                        (2.2)

Both maps fix every tube, mouth and rounding neighborhood; their
supports are the prescribed outer patch and the original tuning
patch. They are identity near B, near the observer K, and near
the truncation sphere. Ambient isotopy proves all CB conditions
for the image material. Since the map fixes B, it also maps the
accepted connected B\closure(D_(h,0)) onto the complete new
region B\closure(D_h(f,u)). No fluid component is discarded.

For a fixed sufficiently small positive a<δ/4 define an auxiliary
solid torus C_a by increasing C's meridional radius b to b+a.
It is an evaluation surface, not another physical obstacle in
the construction. Choose the support height in (2.1) and the f
ball so the entire support is strictly inside C_a and every image
material is contained in C_a. T_u already keeps the material
inside C. Thus dist(closure(D_h(f,u)),∂B)≥δ-a≥δ/2 and the fixed
real K remains fluid. The value a can be reduced for the complex
observation argument in §4; after that it is fixed before h.

On the reference V_h put, with J=det DΘ and
A=J(DΘ)^-1(DΘ)^-T,

    B_h(f,u)(v,z)=∫_(B_T)(A∇v·∇z-k²Jvz)
                        -<Λ_T Tr v,Tr z>,
    L_p(z)=<∂_r p-Λ_Tp,Tr z>.                           (2.3)

Λ_T is the COMPLETE outgoing sphere DtN, without any angular
cutoff. This is the weak-form construction in accepted 9c6765,
Part II.1, written bilinearly as in the seed. The fixed physical
plane and identity near the sphere make L_p exactly constant.
No derivative of the incident plane is inserted into the load.

The determinant and inverse matrices in (2.3) are holomorphic
functions of (f,u) on a fixed small complex neighborhood in
E_C×C⁶. One can see this without a complex physical body:
DΘ=I+DV_f+DW_u has an operator-norm convergent inverse series,
and its determinant is a finite polynomial. These coefficient
functions on real reference points define the complex forms.
Their derivative bounds in L∞ use only ||f||_(C¹) and |u|.
They are also bounded by the chosen C² norm. Formula (2.2)
avoids evaluating a nonanalytic spatial cutoff at complex points.

The supports are disjoint, so relative to B_h^0 one has the exact
decomposition

    B_h(f,u)-B_h^0=Δ_f B_h+Δ_u B_h,
    Δ_f B_h=B_h(f,u_h)-B_h(0,u_h),
    Δ_u B_h=B_h(0,u)-B_h(0,u_h).                         (2.4)

The first term is supported in N and is independent of u; the
second is on the fixed cavity tuning support and is independent
of f. All form derivative norms are controlled by fixed matrix
series. In particular

    |Δ_f B_h(v,z)|≤C||f||_(C²)||v||_(H¹(N))||z||_(H¹(N)),
    |Δ_u B_h(v,z)|≤C |u-u_h| ||v||_(H¹)||z||_(H¹).       (2.5)

These estimates use the ambient integrals; they require no
h-dependent chart near a mouth. On a sufficiently small fixed
complex (f,u) neighborhood of (0,u_h), (1.1), (2.5) and the
Neumann series on W_h give

    Q_h(f,u)=(B_h(f,u)|W_h)^-1,
    ||Q_h(f,u)||≤C.                                    (2.6)

This is a Neumann argument ONLY for the complete complement,
whose bound is already uniform. No use is made of the large
inverse of the full resonant outgoing operator.

The reference moments remain exactly fixed. Define the new
lifts by ℓ_i(w_j)=δ_ij and B_h(f,u)(w_j,z)=0 for every z∈W_h;
define v_h∈W_h by B_h(f,u)(v_h,z)=L_p(z) for every z∈W_h.
Equation (2.6) gives their unique construction and holomorphic
dependence. These are complete functions on the full reference
domain, not a prescribed three-dimensional replacement field.

## 3. The exact estimate with two localized factors

Set u=u_h+t²s. Take |s|<s_* and ||f||_(C²)<r_*, for independent
positive constants sufficiently small for §2. Since u_h=O(h³)
and t²=o(h²), this rescaled parameter set is also contained in
the seed's ch² complex-control ball for all sufficiently small h.
We do not apply an f-dependent version of the seed's receiver
estimate; the following argument pays that dependence directly.

Write B=B_h(f,u_h+t²s), ΔB=B-B_h^0. The lift difference
d_j=w_j-w_j^0 belongs to W_h and satisfies exactly

    B(d_j,z)=-ΔB(w_j^0,z), z∈W_h.                       (3.1)

Using (1.1), (1.5), (2.5), and (2.6) gives

    ||d_j||_(H¹)≤C(t||f||_(C²)+t²|s|),
    ||w_j||_(H¹)≤C,
    ||w_j||_(H¹(N))≤Ct.                               (3.2)

The last bound follows from (1.5) and the first bound, with r_*,
s_* fixed and t≤1. It is valid throughout the complex product
ball. The local O(t) factor has thus been propagated to a full
parameter neighborhood, instead of being differentiated only
at its center.

Let Z_ij=B(w_i,w_j). Orthogonality and unchanged moments imply

    B(w_i,w_j)=B(w_i,w_j^0),
    B_h^0(w_i,w_j^0)=B_h^0(w_i^0,w_j^0).

Indeed w_j-w_j^0 and w_i-w_i^0 are in W_h, and both forms are
symmetric. Subtracting these two identities yields the exact
Schur resolvent identity

    Z_ij-Z_ij^0=ΔB(w_i,w_j^0).                         (3.3)

The outer term in (2.4) is now paired with TWO locally small
lifts. Its bound is Ct²||f||_(C²) by (1.5), (3.2), and (2.5).
The tuning term costs Ct²|s| by the global lift bounds. Thus

    ||Z-Z_h^0||≤Ct²(||f||_(C²)+|s|).                    (3.4)

This is the required nonlinear two-transmission estimate. It
does not assume that an h-dependent asymptotic can be
differentiated, and it does not assume uniform boundedness of
the normalized Schur matrix. That boundedness follows from
(3.4) and the accepted baseline Z_h^0/t².

The complementary field obeys, with e=v_h-v_h^0,

    B(e,z)=-ΔB(v_h^0,z),
    ||e||_(H¹)≤C(||f||_(C²)+t²|s|),
    ||v_h||_(H¹)≤C.                                   (3.5)

It is retained throughout. Its bound uses no suppressed
background or independent incident source.

All complete aperture traces are also controlled at nonlinear
parameters. The trace from ambient H¹(B_T) to L⁴(Γ_C) has a
fixed norm; it is the usual H^(1/2) trace followed by the
two-dimensional Sobolev embedding, as used in be009 §§4–7.
Since |A_h|≤Ch², Hölder and (3.2) imply

    t^-1||Tr_(A_h)(w_j-w_j^0)||_(L¹)
       ≤C h^(3/2)(||f||_(C²)+t|s|).                    (3.6)

Both maps are identity near A_h, so this is the actual physical
aperture trace with its actual physical area, not a transported
surrogate density. At real f the artificial housing C_f=Φ_f(C)
has all the actual lift trace supported on this same A_h. The
lift is homogeneous and outgoing on G_(C_f); hence its exact
exterior representation is the full Poisson solution for that
moving housing with those complete traces. No individual mouth
load is declared independent.

For the needed mixed-derivative bounds, consider the following
holomorphic maps on the independent product ball:

    (w_j-w_j^0)/t in H¹(B_T),
    v_h in H¹(B_T),
    M_h(f,s)=Z_h(f,u_h+t²s)/t²,
    t^-1 Tr_(A_h)(w_j-w_j^0) in L¹(A_h).                (3.7)

Equations (3.2)–(3.6) bound these uniformly, with an extra
h^(3/2) in the last map. Cauchy's estimate on any smaller
product ball bounds all their mixed parameter derivatives
through order four by constants independent of h; the last
map keeps its h^(3/2) factor. For explicit Banach-space meaning,
restrict a map to ζ_1a_1+...+ζ_qa_q in E_C and to finitely many
s directions. The polydisc Cauchy formula gives the coefficient
bound for any q≤4 and unit directions, after radii are chosen
so the sum lies in the larger ball. Polarization and the
convergent operator power series give the Fréchet derivatives
and their continuity. This proves the stated estimates for
arbitrary directions, not just for a fixed finite family.

No factor h^-2 is lost at this step. If an unscaled u derivative
were requested, such uniform normalization would not follow.
Here ∂_s=t²∂_u is built into the actual map, and the original
ch² estimate has been used only to justify the accepted
baseline relative trace, plus the containment noted above.

## 4. A fixed full observation operator, preserving the original Y

We justify a receiver map that estimates the ENTIRE observation
norm from ambient H¹, uniformly in h and the new parameters.
This also handles a graph that moves outward from Γ_C.

The accepted proof be009 §1 chose η using the kernel

    Φ_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/(4π sqrt((z-y)·(z-y)))

with its positive real branch, and positive separation between
Γ_C and the complex 2η-neighborhood of K. On the compact
closure of O_(3η/2) this construction has a strictly positive
margin in Re((z-y)·(z-y)) for y∈Γ_C. By continuity, reducing
the positive a in §2 keeps that margin for y∈Γ_(C_a).
This reduction is fixed before h. Thus the same fundamental
kernel, all required y derivatives and their holomorphic z
dependence are bounded on O_(3η/2)×Γ_(C_a).

On the one fixed smooth torus C_a, accepted edce6d1507222d53,
part 1, and the full weak inverse of 9c6765, Part I §0, provide
the complete outgoing Dirichlet solver E_a and DtN Λ_a. No
interior eigenvalue restriction is imposed. Its Poisson kernel
on the complex observation set is given by

    P_y^a(z)=∂_(ν_y)Φ_k(z-y)
                    -Λ_a[Φ_k(z-·)|Γ_(C_a)](y).         (4.1)

The fixed boundary regularity estimates applied to the smooth
boundary function in (4.1) give a uniform bound in any fixed
sufficiently high y Sobolev norm. A bounded complex-linear
solver preserves Banach-valued holomorphy; hence this is a
single-valued extension to the entire original O_η. Duality
against H^(1/2) boundary data gives

    ||E_a a_0||_Y≤C||a_0||_(H^(1/2)(Γ_(C_a))).          (4.2)

For the far-field part, continue the same fixed solution to
the enclosing sphere and use its full Green representation.
The far-field kernel is exp(-ikθ·x) and its normal derivative
on that fixed sphere. It bounds all directions θ continuously;
there is no angular truncation. The factor 4π in Y is retained.
These are the same fixed-kernel arguments as be009 §1 applied
to a nearby fixed evaluation surface, not a new analytic
continuation through the moving material.

Define the bounded linear observation operator

    O_a z=E_a(Tr_(Γ_(C_a))z),
    ||O_a z||_Y≤C||z||_(H¹(B_T)).                       (4.3)

For a field that is homogeneous and outgoing outside C_a this
is its actual exterior field and far field. The ambient maps
are identity on that region. Every lift has these properties,
even for the complex coefficient parameters: tests supported
there have zero cavity moments, the form is Euclidean there,
and its outer sphere condition is the complete outgoing one.
Let V_a be the fixed actual total field of C_a for the unit p.
The complementary field has the same plane on the outer
sphere and is homogeneous outside C_a, so its actual observed
total field is V_a+O_a v_h.

At the baseline, (1.3) and the separated fixed surface imply
||O_a w_j^0||_Y≤Ct. Consequently (3.2), (3.5), and (4.3) give
uniform bounds, and uniform mixed derivatives through order
four on smaller balls, for

    H_h(f,s)=t^-1 O_a w_h(f,s),
    V_h^obs(f,s)=V_a+O_a v_h(f,s),
    b̂_h(f,s)=t^-1 L_p(w_h(f,s)),
    M_h(f,s)=t^-2 Z_h(f,u_h+t²s).                       (4.4)

V_h^obs is an affine field; V_h^obs minus any fixed value is
outgoing, and its bound here is relative to the fixed V_a.
For b̂_h, the accepted baseline is bounded by (1.4) and the
plane Wronskian; its difference is bounded by applying the
fixed continuous L_p to (w_h-w_h^0)/t. In particular the large
global norm of w_h^0/t in the cavity is NEVER used in (4.4).
Only the baseline receiver, and the complete H¹ difference
paid by (3.1), are divided by t.

This argument pays all nonlinear receiver changes, including
those due to the altered outer boundary, without estimating
them by an unchanged kernel on the wrong exterior. It also
preserves the fixed complex width; no shrinking observation
norm or real-to-complex interpolation has been substituted.

## 5. The simultaneous real six-control branch

Define on the real product ball, with entrywise real part,

    R_h(f,s)=Re M_h(f,s)-A_m.                            (5.1)

It maps E×R⁶ to Sym₃(R). By §3 it has uniform derivatives
through order four on smaller independent balls. Its values
and derivatives are REAL on real parameters. The exact seed
root and the rescaling give

    R_h(0,0)=0,
    D_s R_h(0,0)=L_h,
    ||R_h(f,0)||≤C||f||_(C²),
    ||D_sR_h(f,s)-L_h||≤C(||f||_(C²)+|s|).              (5.2)

The last estimate follows by integrating the bounded second
derivative along a line in the product ball. In particular no
h-dependent inverse-function radius has been assumed.

Let K_L bound ||L_h^-1||. Choose a positive s₀ within the
smaller product ball, then r₀>0, so

    K_L C(r₀+s₀)≤1/2,
    K_L C r₀≤s₀/4.                                    (5.3)

These choices are independent of h. For ||f||<r₀, the map

    s↦s-L_h^-1 R_h(f,s)                                (5.4)

has Lipschitz constant at most 1/2 on the closed |s|≤s₀ ball,
and takes it into itself by (5.2)–(5.3). It therefore has a
unique real fixed point s_h(f) there. Also s_h(0)=0 and

    |s_h(f)|≤2K_L||R_h(f,0)||≤C||f||_(C²).              (5.5)

Set u_h(f)=u_h+t²s_h(f). Equations (S1) and (S2) now hold
exactly. This is the actual small branch of the full outgoing
Schur equation; all six real entries are solved simultaneously.

For completeness, the differentiability and its uniform budget
can be read directly from (5.1), not inferred from separate
directional implicit solutions. D_sR_h is invertible throughout
the product ball with inverse norm ≤2K_L, by (5.2)–(5.3).
The difference of two fixed-point equations first gives local
Lipschitz dependence of s_h on f. Subtract their first-order
Taylor equations and divide by the increment; the uniform
quadratic remainder and that Lipschitz bound give the Fréchet
derivative

    Ds_h[a]=-(D_sR_h)^-1 D_fR_h[a].                     (5.6)

All quantities are continuous. Write z_a=(a,Ds_h[a]) in the
product space. Differentiating (5.6), or subtracting its two
parameter equations using the continuous second derivatives,
gives

    D²s_h[a,b]=-(D_sR_h)^-1 D²R_h[z_a,z_b].             (5.7)

The third derivative is

    D³s_h[a,b,c]=-(D_sR_h)^-1 {
       D³R_h[z_a,z_b,z_c]
       +D²R_h[(0,D²s_h[a,b]),z_c]
       +D²R_h[(0,D²s_h[a,c]),z_b]
       +D²R_h[(0,D²s_h[b,c]),z_a]}.                    (5.8)

The bounded fourth derivatives from §3 ensure continuity of
these differentiated expressions; third continuous derivatives
would already suffice. Equations (5.6)–(5.8) bound all three
multilinear maps by constants independent of h. Multiplying
by t² proves (S3). The argument applies on the full smaller
E ball, not just to one path through zero.

In particular |u_h(f)|≤C h³ for small h uniformly on that ball,
because t²=o(h³). It lies in the same accepted small-control
region, and no new geometry or tuning profile has been added.

Composing the final map of (3.7) with s_h(f), and using
(5.5)–(5.8), gives exactly

    ||μ_h(f)-μ_h(0)||_TV≤C h^(3/2)||f||_(C²),
    ||D^jμ_h(f)||≤C h^(3/2), j=1,2,3.                  (5.9)

The baseline total variation is bounded by (1.2), so (S8)
follows. This is where all actual aperture traces, including
their mixed exposed/tuning changes, enter the nonlinear budget.

## 6. Exact original load, full radiation, and physical reconstruction

We re-establish the carrying identities on the actual new
family; they are not imported from the infinitesimal A42 result.
The arguments are the exact full-form mechanism of accepted
be009 §5. For every z∈V_h the moment decomposition is

    z=Σ_i ℓ_i(z)w_i+z_⊥, z_⊥∈W_h.

It follows from symmetry and orthogonality that

    B(w_j,z)=Σ_i Z_ij ℓ_i(z),
    B(v_h,z)=L_p(z)-Σ_i b_i ℓ_i(z),
    b_i=L_p(w_i).                                      (6.1)

For real parameters put w_i^phys=w_i∘Θ^-1 and similarly for
v_h. The physical source density representing ℓ_i is

    σ_i=(φ_i/J)∘Θ^-1,

supported in the moved cavity. The outer f deformation is
identity there; the u deformation transports it exactly.
Equation (6.1) therefore retains the full source equations

    -(Δ+k²)w_j^phys=Σ_i Z_ij σ_i,
    -(Δ+k²)v_h^phys=-Σ_i b_i σ_i.                       (6.2)

The lifts are outgoing; v_h carries the same original incident
plane. If Zα=b then

    U=v_h^phys+Σ_j w_j^phys α_j                         (6.3)

has cancellation of EVERY source in (6.2), zero trace on the
complete material wall, and scattered part outgoing with the
coefficient-one p. It is consequently the actual sound-soft
total field by the complete exterior uniqueness in accepted
edce6d1507222d53, part 1. This identifies the full field, not
only its observed restriction.

Let F_h^lift be the ordinary far-field columns of w_h^phys.
The unchanged complete sphere Wronskian gives

    b_j=L_p(w_j)=4π(F_h^lift)_j(-d).                   (6.4)

This identity is evaluated outside the full material and all
moment sources. It uses the original fixed p and is unchanged
by their interior transport. No separately prescribed incident
load appears at the mouths or the cavity.

For a complex vector a, let w_a=Σ_j a_j w_j. Since the moments
are real linear functionals with real densities,
ℓ_i(conjugate(w_a))=conjugate(a_i). Thus (6.1) gives

    B(w_a,conjugate(w_a))=a*Za.

For REAL geometric parameters the volume coefficients A,J
are real. The imaginary part is therefore exactly the full
outgoing flux at the sphere, with the negative sign in (2.3):

    a*[(Z-Z*)/(2i)]a=-k||F_h^lift a||_(L²(S²))².

Polarization, followed by the bilinear symmetry Z^T=Z, gives

    (Z-Z*)/(2i)=-k(F_h^lift)*F_h^lift,
    G_h=(F_h^lift)*F_h^lift is real symmetric,
    Z=Re Z-ikG_h.                                      (6.5)

The star includes integration over the ENTIRE unit sphere;
all off-diagonal entries are retained. These formulas hold at
every real parameter in the product neighborhood, before or
after retuning. They account for the full optical dependence
of G_h and b_h on the same physical source and geometry.

Let F̂_h=t^-1F_h^lift be the far-field component of H_h in
(4.4). The receiver estimates give

    ||F̂_h(f,s)-F̂_h(0,0)||_(C⁰(S²))
                          ≤C(||f||_(C²)+t|s|).         (6.6)

The L² version follows by the sphere area bound. Hence

    ||F̂_h*F̂_h-(F̂_h^0)*F̂_h^0||
        ≤(2||F̂_h^0||_(L²)+||F̂_h-F̂_h^0||_(L²))
                                      ||F̂_h-F̂_h^0||_(L²).

Shrink the fixed product ball so this is at most g_m/4.
Together with (1.4), this proves

    Ĝ_h=F̂_h*F̂_h=t^-2G_h≥(g_m/4)I.                    (6.7)

This is a proved finite-h estimate on a whole parameter ball,
not an assumed normalized matrix bound or a limit differentiated
without justification. On the retuned branch,

    M_h=A_m-ikĜ_h,
    ||M_h^-1||≤4/(k g_m).                              (6.8)

Indeed |a*M_ha|≥k(g_m/4)|a|² follows by taking its imaginary
part, and Cauchy–Schwarz yields the inverse bound. Neither the
raw matrix Z=t²M nor the full outgoing inverse is asserted
uniformly invertible without the indicated normalization.

Define

    c_h=M_h^-1 b̂_h,
    α_h=t^-1c_h.                                       (6.9)

Then Z_hα_h=b_h exactly. Using (4.4), (6.3), and (6.9), the
complete observed actual field is

    U_(D_h(f,u_h(f)))=V_h^obs(f,s_h(f))
                         +H_h(f,s_h(f))c_h(f)          (6.10)

on O_η and in the full scattered far field. In (6.10), V_h^obs is
the complete complementary total field, including its fixed
unit incident plane. The resonant term is the full three-column
field; c_h is forced by the actual load, not chosen independently.
The globally large cavity amplitudes α_h remain present in
(6.3); only their actual receiver factors are small.

## 7. Uniform C³ estimates for the entire actual map

On the chosen real f ball, §4 and (5.6)–(5.8) give uniform C³
bounds for H_h, V_h^obs−V_a, b̂_h and M_h after composition with
s_h(f). The bound for an affine total field is interpreted
relative to the fixed V_a, which remains in (6.10) itself.
Formula (6.8) bounds the matrix inverse on the entire ball.
Its first derivative is

    D(M^-1)[a]=-M^-1(DM[a])M^-1.

Differentiating this expression twice more produces finite
sums of products of M^-1 and derivatives of M through order
three. Each factor has a uniform bound already proved. Thus
c_h=M_h^-1b̂_h has a uniform C³ budget. Applying the full
product rule to (6.10) proves

    sup_f ||D^j U_(D_h(f,u_h(f)))||_(E^j→Y)≤C,
                                             j=1,2,3.  (7.1)

The differentiation is in the exact fixed observation pair.
The background's incident plane has derivative zero, and all
other background changes are retained. Integrating the first
derivative along the segment 0 to f gives the first bound in
(S5). The estimates on the larger product neighborhoods were
proved before shrinking to the final r_m ball, so (7.1) is
uniform up to every point of that open ball.

Only first spatial derivatives of the ambient graph were used
in the weak-form coefficient estimates. The C² input norm is
a fixed conservative choice that also controls the local wall
geometry. Strong observation comes from the fixed separated
operator O_a, not from a C³ conormal estimate on the whole
degenerating wall. Thus there is no hidden demand on a higher
spatial derivative of f and no h-dependent regularity index.

## 8. The full linear and quadratic terms, with all feedback

We specify these terms so (S6) cannot be interpreted as freezing
the load, background, receiver, imaginary Schur part or tuning.
All derivatives in the rest of this section are at f=0 unless
another base is displayed. They can equally be taken at an
arbitrary point of the smaller independent ball.

First the actual real-control derivatives are determined by
the whole implicit equation. For a direction a∈E write
u_1[a]=Du_h(0)[a] and u_2[a,b]=D²u_h(0)[a,b]. Holding f and u
as independent variables when taking partial derivatives gives

    u_1[a]=-L_h^-1 Re Z_f[a],
    u_2[a,b]=-L_h^-1 Re{
        Z_ff[a,b]+Z_fu[a,u_1[b]]+Z_uf[u_1[a],b]
                              +Z_uu[u_1[a],u_1[b]]}.   (8.1)

All Z derivatives in (8.1) are derivatives of the complete
Schur construction of §§2–3. There is no loss of the u_2
effect in the subsequent field derivatives.

For comparison with physical wall motion, for smooth a the
first f derivative also has the exact boundary formula

    Z_f[a]_ij=∫_P a κ_i κ_j dS,
    κ_j=∂_(ν_C)w_j^0|P.                               (8.2)

To verify the sign and applicability, differentiate lift
orthogonality; derivatives of the lifts have zero moments.
The remaining derivative of the volume form is the divergence
of

    V_a(∇w_i·∇w_j-k²w_iw_j)
          -(V_a·∇w_i)∇w_j-(V_a·∇w_j)∇w_i

on its support, where both lifts are homogeneous. The support
misses every moment source. At the fluid boundary its outward
normal is -ν_C; the zero Dirichlet traces make this flux
+a κ_iκ_j. The compact support removes all other terms.
This proves (8.2), first for smooth directions and then in E
by the bounded weak-form derivative. From (1.5) and fixed local
boundary estimates, κ_j=O(t) on P. Equations (8.1)–(8.2) are
the same physical first-order retuning scale as A42, proved
here internally and extended nonlinearly by §5.

For the quadratic terms it is useful to work with exact forms
and avoid a coordinate-dependent second shape convention.
Let B̄(f)=B_h(f,u_h(f)). Its first two total derivatives are

    B_1[a]=B_f[a]+B_u[u_1[a]],
    B_2[a,b]=B_ff[a,b]+B_fu[a,u_1[b]]
       +B_uf[u_1[a],b]+B_uu[u_1[a],u_1[b]]
                                      +B_u[u_2[a,b]].   (8.3)

The mixed partial form terms vanish for the disjoint ambient
supports in (2.4), but are displayed to specify the complete
chain rule. The mixed partials of the Schur matrix in (8.1)
generally do not vanish, because its lifts depend on both
parameters. The coefficient B_ff and the last term B_u[u_2]
in (8.3) both remain.

For each lift, its first and second pulled-back derivatives
w_(j,1)[a], w_(j,2)[a,b] lie in W_h and are defined by the
ENTIRE complementary equations

    B_h^0(w_(j,1)[a],z)=-B_1[a](w_j^0,z),
    B_h^0(w_(j,2)[a,b],z)
       =-B_2[a,b](w_j^0,z)
        -B_1[a](w_(j,1)[b],z)
        -B_1[b](w_(j,1)[a],z), z∈W_h.                  (8.4)

The background derivatives v_1,v_2 satisfy the identical
equations with w_j^0 replaced by v_h^0 and its derivatives.
Their right side has no derivative of L_p because L_p is
exactly fixed. These equations include every complement mode.

For use in the field formula define along the retuned branch
H=H_h, V=V_h^obs, M=M_h, β=b̂_h, c=M^-1β. Subscripts 1 and 2
denote their first and second total derivatives. Then

    H_1=t^-1 O_a w_1,       H_2=t^-1 O_a w_2,
    V_1=O_a v_1,           V_2=O_a v_2,
    β_1=t^-1 L_p(w_1),     β_2=t^-1 L_p(w_2).           (8.5)

The normalized Schur derivatives are M_1=t^-2Z_1 and
M_2=t^-2Z_2. For example their exact form expressions are

    (Z_1[a])_ij=B_1[a](w_i^0,w_j^0),
    (Z_2[a,b])_ij=B_2[a,b](w_i^0,w_j^0)
       +B_1[a](w_(i,1)[b],w_j^0)
       +B_1[a](w_i^0,w_(j,1)[b]).                     (8.6)

They are symmetric in a,b, as follows either by differentiating
the analytic Z twice or from (8.4). Along the branch Re M_1
and Re M_2 vanish, while the entire imaginary derivatives are
those of -kĜ_h. Explicitly, if F=F̂_h,

    Ĝ_1[a]=F_1[a]*F+F*F_1[a],
    Ĝ_2[a,b]=F_2[a,b]*F+F*F_2[a,b]
                  +F_1[a]*F_1[b]+F_1[b]*F_1[a].        (8.7)

Likewise β_j=4πF_j(-d) at both derivative orders. Thus the
load, receiver and radiation derivatives in these expressions
are correlated by the actual optical identities; none is a
free finite-dimensional input.

Differentiating Mc=β gives

    c_1[a]=M^-1(β_1[a]-M_1[a]c),
    c_2[a,b]=M^-1{β_2[a,b]-M_2[a,b]c
                  -M_1[a]c_1[b]-M_1[b]c_1[a]}.         (8.8)

The ACTUAL linear and quadratic field coefficients are therefore

    U_1[a]=V_1[a]+H_1[a]c+Hc_1[a],
    U_2[a,b]=V_2[a,b]+H_2[a,b]c
                +H_1[a]c_1[b]+H_1[b]c_1[a]+Hc_2[a,b]. (8.9)

Equations (8.1)–(8.9) determine every term from the complete
finite-h variational problem. They include the physical
second acceleration of the six controls, all geometric
coefficient terms, all load and Gram terms, both receiver
derivatives and the full complementary background.

For smooth directions the first formula also agrees with the
usual outgoing Eulerian shape solution E_(D_h)[-q_h ρ_a],
where ρ_a is a on P and is the actual normal velocity induced
by u_1[a] on the original tuning supports. This follows by
differentiating the zero wall trace and fixed incident problem,
as proved in accepted 9c6765, Part I §1. We need no boundary
quotient by q_h and no nonvanishing assumption on that field.

Finally, for any f₀ and increment a whose segment remains in
the r_m ball, the integral remainder for the Banach-valued
C³ map is

    U(f₀+a)-U(f₀)-DU(f₀)[a]-(1/2)D²U(f₀)[a,a]
      =(1/2)∫_0^1(1-τ)²D³U(f₀+τa)[a,a,a]dτ.           (8.10)

The integral is in the fixed Y space and has norm at most
C||a||_(C²)³/6 by (7.1). Taking f₀=0 proves (S6); the same
constant gives the asserted uniform statement on a smaller
independent ball. The complete quadratic polynomial is (8.9),
not a polynomial of frozen limiting coefficients.

## 9. Uniform choices, stress tests, and boundary of the conclusion

All choices have the required order. First freeze the accepted
finite design, original k,d,p, B,C,K,η,A_m, all routes and six
profiles. Then choose P,P⁺, the separated ambient collar,
cutoffs, and the auxiliary evaluation torus C_a. Next choose
fixed coefficient and complementary-inverse neighborhoods;
use (1.5) and the exact identity (3.3) to obtain normalized
bounds there. Choose independent real implicit radii using
(5.3), and reduce them for the positive FULL Gram using
(6.6)–(6.7). Finally choose h_m small enough for the finitely
many accepted baseline inequalities, exact geometry, and
u_h+t²s containment. No f ball is chosen after h.

The proof survives the following concrete failure tests.

* If one tries the same argument on a cavity cap, (1.5) is
  replaced by an O(1) lift norm there. The outer part of
  (3.3) then has only O(||f||), so dividing by t² fails.
  The present theorem does not provide that stronger result.
* If arbitrary unscaled u changes are allowed, the tuning
  contribution in (3.3) is O(|u-u_h|), with no t² factor.
  The proof therefore genuinely uses actual retuning of size
  t², not a free large six-control excursion.
* If the full complementary inverse or the least full Gram
  eigenvalue degenerates as the finite design changes, the
  chosen r_m and constants can degenerate. The theorem has
  no uniform-m claim and does not solve the actual residual
  versus r_m comparison.
* Weak convergence on the distant collar alone would not
  prove (1.5). The accepted complete aperture variation and
  off-diagonal fixed-wall kernel are the additional input.
* Keeping only the first derivative of Z would not control
  its higher normalized derivatives. Equations (3.1)–(3.7)
  hold on a whole independent complex parameter ball before
  any derivative is taken, which is the missing distinction.

These are checks of this argument's assumptions, not new
physical counterexamples. No failed estimate is promoted into
an impossibility theorem. In particular a raw full-operator
Neumann radius proportional to its resonant inverse is a
sufficient generic certificate; its smallness is not a
necessary radius for this localized channel.

The source-specific fixed-outer-target range obstruction of
A42 is compatible with all the present bounds: a uniformly
bounded forward map need not have a target-specific inverse.
No new argument for that unaccepted obstruction is required
or used here. Nothing here supplies a real outer-wall
divisibility condition, target controllability, an affordable
correction of the seed's residual, an iteration, or a legal
exact pair. The optional exposed zero construction is not a
predecessor. This completes the proposed forward theorem at
author level, with its full physical source and observation
norm retained, pending any separately authorized whole-object
correctness examination.



# COMPLETE ARTIFACT: RESULT.md

# Bounded retuned phase probe: result

execution_backend: PHAROS. stage11r2b round36.
AUTHOR_UNVERIFIED_COMPLETE. No gate; no new fact.

The full candidate computes a new finite-column term:
Rcal_h(K)=(i/4)E_h[div(KJ_h)/conjugate(q_h)]
                       -(1/4)V_h L_h^-1 H_h(K),
H_h(K)_ij=Re integral K:
 { |q_h|²∇(κ_i/|q_h|)⊙∇(κ_j/|q_h|)
                     -κ_iκ_j∇arg(q_h)⊗∇arg(q_h) }dS.
Here κ_i are the COMPLETE actual sourced lifts' exposed conormals,
L_h is the actual six-real Schur derivative and V_h the original-plane
tuning response. The term is fixed by the same physical root. No
matrix entry, third mode, original load, background or radiative
remainder is removed.

The chosen positive tensors K_h^±=λK0_h±L_(h,r) consequently realize
Bcal_h±Pcal_h(r), relative to the SAME base body, rather than an
automatically balanced pair. Their common drift is
-(λ/4)V_hL_h^-1H_h(K0_h). Pure N37 fields require the additional six
real matrix moments H_h(K_h^±)=0. The proof shows V_h is injective
and that a real exposed low-frequency correction cannot remove a
nonzero tuning drift while keeping the requested imaginary field.
Whether allowed positive divergence-free tensor adjustments can
solve the moments on this actual design remains OPEN. The candidate
does not assert that those moments are nonzero or impossible.

The full high-frequency h budget is an affirmative AUTHOR claim,
proved rather than assumed in P§2. For supported boundary input,
subtract its fixed-housing solution, solve the COMPLETE aperture
functional on the uniform zero-moment complement, and retain the
full Schur return. This gives
Λ_h(local)=Λ_C(local)+a uniformly smooth kernel,
E_h(Y←P)=E_C(Y←P)+a uniformly smooth Y-valued input kernel.
The rank-three correction to the constrained lift DtN is also
computed exactly. These identities provide the complete symbol,
radiative remainder and continuum observation-test estimates.

The whole earlier R35 forward proof is incorporated INSIDE P as
Appendix F, with its author status preserved; it is not treated as
a fact. New P§3 also pays the normalized product inverse and the
local tuning-conormal bound needed by the COMPLETE compensator
g=H_geom a²-2a Re[(∂ν DF_h(0)a)/q_h].
Every first/second retuning derivative and mixed term is retained
before its high-frequency size is estimated.

For the source-defined amplitude ε=m_(h,N), s=sqrt(Nm_(h,N)), the
actual retuned physical graph has normalized Y error
C_r/N+s+C_r sN^8,
uniform in small h for ONE frozen accepted0344 design and one fixed
smooth actual-area-mean-zero profile. It has no prescribed-ε or
changing-design conclusion. The normalized exposed L² geometric
cost is at least c_r N/s and diverges. Full CB connectedness,
coefficient-one p, original observer and all FF4 remain.

Route worth continuing: yes, only at this newly computed retuned
operator and tensor-moment interface. The next mathematical step
would be to assess those actual moments or the actual target
against the linked operator; it is not to import the unretuned
signed field as if retuning were invisible. N46's target inverse
and selection work is not duplicated.

The highest scrutiny points for a later whole-object reader are:
the full aperture lifting identity P(2.2), uniform Y/kernel transfer
P(2.6)–(2.8), the constrained lift source identity P(2.10)/(5.2),
the tensor coefficient and factor in P(5.6)–(5.9), and the incorporation
of the unaccepted forward proof as an internal obligation. No
independent opinion or native correctness verdict is claimed.
No target inverse, Gevrey schedule, second wall or original pair.



# COMPLETE ARTIFACT: SOURCE_READINGS.md

# Personal source readings and dependency ledger

execution_backend: PHAROS. stage11r2b round36, 2026-10-22 UTC.
This is an access/provenance ledger, not a correctness verdict.

TASK.md was read in full at entry and after the draft. The assignment
remained the actual retuned signed-phase task, with no gate, helper,
new actor, automatic successor, or change to original data or 2D.
../../PROBLEM.md was read in full. Current shared
../../expert_guidance/GUIDANCE.md lines1–92,175–210 and242–275 were
read; the last range contains the actual Do not cite section.
This is not a claim to have read the complete historical guidance.

Read own local-memory tails for rounds33–35, then indexed native
gm_search and fact_search before the new proof. The first broad
search display was truncated; it was not treated as a complete read.
Targeted results were retained in tool storage and their summaries
were extracted separately. Native gm_get read main warning
aae95ac07ab40186 in full. This warning is the consumer boundary
addressed by the new calculation. Indexed verification retrieval
identified accepted N37's native record; the accepted fact itself
was fetched directly. No shared store was scanned.

Accepted carrying sources personally read in this round:

* be009316fe50f7a8: full native statement; native proof ranges
  1–125,194–527,714–944. These cover the fixed complex Y operator,
  finite protected geometry and six controls, entire complement,
  exact outgoing root, moment sources, original load/full Gram,
  complete aperture measures at that root and normalized receivers.
  The proof's curved transmission derivation528–713 was not reread
  this round; its accepted complete aperture conclusion is used
  with the personally read714–833 carrying proof and accepted
  statement. This is not a claim to have personally reread all1096
  lines in this round. The previous R35 ledger records that earlier
  full reading, without substituting it for the present ranges.

* 0344a2af43a272ae: full native statement; proof396–end, including
  final finite design, exact same-root sources and measures, actual
  exposed C¹ transfer, fixed positive winding annulus and geometry
  ledger. The earlier row-selection/source-condition proof1–395 is
  not used as a new proof obligation and was not reread this round.
  Its accepted existence conclusion is used exactly as stated.

* 91c17995419db195: full native statement; the entire NEW repaired
  proof1–976 personally read in bounded ranges, including actual
  area/divergence inversion, finite phases, full operator
  localization and radiative remainder, exact Fourier estimates,
  whole observation tests, physical scale and geometric costs.
  Its historical C127/source appendix977–end was fetched but not
  personally reread in this round. Historical C127 method credit
  remains intact; no library reproof or false primary-source read
  is claimed. The new calculation uses its accepted complete
  operator method, then separately proves all required h uniformity.

The native accepted facts preserve old AUTHOR headers as immutable
statement/proof text. Their accepted native fact identity, not those
historical headers, determines predecessor status.

The entire R35 S/P/RESULT/SOURCE_READINGS was read locally; its full
P was incorporated verbatim into new P as Appendix F. Native gm_get
of 3b40def940d3f9b1 reconfirmed status=unverified and fact_id=null.
It is an internal proof obligation, not a predecessor. The new
uniform source kernel, matrix moment and retuned compensation
arguments are not attributed to that old source. New P§3 explains
the exact specialization to the accepted0344 finite design.

Native 9c6765dbbdd8695f and edce6d1507222d53 statements were fetched
and read for the fixed-domain/source inputs used in Appendix F.
No generic-transversality or two-wall theorem is invoked. Their
carrying proof portions were personally read in R35 as documented
in that preserved ledger; they were not reread wholesale here.
New P reconstructs the current constrained lift and full kernel
identities directly using be009, rather than assigning a new
uniform theorem to either old fact.

No new external theorem is imported. N37's accepted proof contains
its exact Grubb/Taylor calculus convention and proofs; those are
used through the accepted native result and explicitly adapted
in new P§5. No new primary-paper or web reading is claimed.
No fact_submit or external_refs submission is made.

Query-memory and direct-proving skills were read and applied.
The construct-counterexamples instructions were read for the
algebraic cancellation test. The flat-symbol test is explicitly
not a physical counterexample and not evidence that the selected
design has a nonzero drift. It only checks the computed coefficient
and prevents a universal algebraic cancellation claim.

A42, R2A18, A45/R16, N41 and N46 are boundary awareness from TASK
and indexed memory, not unaccepted mathematical premises. No
sibling private memory, helper file, root strategy or control file
was accessed. The output is one full author packet and its exact
native awareness binding, plus the required natural report.

No mathematical computation was needed or run. File assembly,
reading and hashes are provenance operations, not mathematical
verification. No installed CLI version or model/account change is
inferred from configuration. Actual tools were native Pharos
fact_get/fact_search/gm_search/gm_get/gm_add and local file tools.



# COMPLETE ARTIFACT: SELF_AUDIT.md

# Self-audit of the entire candidate

execution_backend: PHAROS. stage11r2b round36.
AUTHOR_UNVERIFIED. This checklist is author review, not a verifier.

The original preassigned k,d, coefficient-one plane, complete CB
geometry, connected own exterior, original B/K/O_η and full complex
FF4 are retained. Exactly the final accepted0344 finite design is
used. No mode, row, cavity, channel, port or physical source is added.
All h statements concern one finite design; no ε-dependent design
uniformity is inferred.

Source and status: be009/0344/N37 are accepted facts despite their
preserved historical AUTHOR headings. R35 remains unaccepted and
its ENTIRE proof is incorporated as an internal part of this new
one. The new object has no accepted subpiece or native verdict.
The requested no-gate boundary is respected.

Exact derivatives: u_1 and u_2 include all Z_ff,Z_fu,Z_uf,Z_uu terms;
the path acceleration also includes u_1[g]. The observed field
retains U_f[g], U_ff, both mixed terms, U_uu and U_u times that
acceleration. The compensator uses the ACTUAL retuned first field.
The full background/load/receiver/Gram derivatives, including both
F_1 cross terms and the actual volume-source transport under u,
remain printed inside P and Appendix F.

Sign/factor checks: material-normal Schur derivative is
+integral a κ_iκ_j. Area differentiation cancels one of the two
curvature contributions in the Hessian. The symmetric kernel
has diagonal Hessian2B, the -|ξ| symbol gives B:Q, cosine averaging
gives1/2, and the physical s²/2 coefficient gives the final1/4.
All tensor products use bilinear complex multiplication. Physical
area and its actual q-coordinate density are retained.

Uniformity: the new §2 explicitly proves the full localized
kernel bound from actual complete aperture traces, complete
zero-moment inverse and full normalized Schur return. It does
not use fixed-h N37 constants by continuity, an unweighted full
resonant inverse, or small far-field error to infer local regularity.
The full observation kernel is bounded directly in the SAME Y.
The normalized tuning response t_h²V_h, not raw V_h, is bounded.
All high-frequency mixed terms are estimated in (f,s) coordinates,
s=(u-u_h)/t_h², before their disappearance is claimed.

The proof uses the same original source to define every carrier
scale. m_(h,N)>0 is proved using the exposed nonzero boundary trace.
Only upper superpolynomial bounds are supplied; no lower bound,
monotonicity or arbitrary prescribed-ε schedule is asserted.
The nonlinear error is C sN^8 after normalization, reflecting C²
input. N37's C¹ exponent6 is not reused. The normalized actual
exposed L² geometric cost has a divergent LOWER bound.

Pure-sign limitation: the common circulation drift is printed,
not discarded. Its vanishing and profile-dependent correction
are distinct conditions. V_h is proved injective at the actual
six-control root; a real exposed correction cannot hide tuning
trace on disjoint supports. Zero-divergence tensor freedom is
identified as an actual remaining possibility, not treated as
six free complex amplitudes. No nonzero drift or impossibility
for this design is inferred from the flat symbol consistency test.

Potential scrutiny points remain the new uniform aperture lifting,
the moment-source identity in the constrained lift derivative,
the full symbol remainder of the symmetric quadratic kernel,
and the incorporated unaccepted nonlinear forward proof. The
author finds no unresolved estimate INSIDE the stated response
candidate, but correctness remains wholly unverified.

The task's target inverse/actual target compatibility question is
left to its assigned worker. No Gevrey, iteration, exact second
wall or original counterpair is claimed. A42/N41/R16 rejection
boundaries and C127/C093–095 credit remain. No subagent, gate,
outside message, upload, fact/strategy edit, Goal/model/account
change, 2D action or automatic successor occurred. The natural
round report is mandatory and accompanies the native publication.

