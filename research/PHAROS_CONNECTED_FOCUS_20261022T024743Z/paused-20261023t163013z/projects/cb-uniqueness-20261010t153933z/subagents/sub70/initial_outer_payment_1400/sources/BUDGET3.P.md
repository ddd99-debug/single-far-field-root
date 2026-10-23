# Proof, source binding, and same-state audit

execution_backend: PHAROS. AUTHOR_RESEARCH / UNVERIFIED.
All new steps belong to this one proof. R2, closureadjoint R4 and helper
advice are leads, not accepted predecessors. No fact_submit is used.

## P.1. What is taken from accepted facts

Use fact ac6edaca56e3ddfa for the literal finite positive-h output,
its complete first outer path, source moduli, unchanged inner material,
actual exposed charts, and fixed X/Y+ observations. Its underlying
same-root aperture representation and full three-column system are
in fact affc6ad13adab66d. The outgoing weak inverse, complete Green
kernel, scalar conormal and shape identities are from
9c6765dbbdd8695f. The normalized complement and localized-lift
technique is also explicitly proved in edd0edcc980e8fcc P.1.
Only its static algebra is used below; its retuned nonlinear map is
not substituted for N37's fixed-knob map.

Fact 3079f11ab880c409 supplies the weak-topology inner annihilator
λ_D=i(Q-Λ_B^-T), T=U_D|Σ, Q=∂ν_B U_D, including its nonvanishing.
We rederive every strong quantitative assertion needed here.
Fact 91c17995419db195 supplies the actual balanced phase tensor,
complete compensation and arbitrary-amplitude estimates in its proof.
Fact 51343c4890a489e9 supplies the conditional endpoint/allowances;
its trajectory hypotheses are not supplied by this proof.

Rüland–Salo, Quantitative Runge Approximation and Inverse Problems,
arXiv:1708.06307v1 (2017), Theorems 2–3, Proposition 3.3 and §4,
is the methodological source. Their setting is a real symmetric
uniformly elliptic operator on bounded Lipschitz D1 compactly inside
D2, connected D2\closure(D1), a nonempty boundary-control patch,
and zero not a Dirichlet eigenvalue on D2. Their controls are arbitrary
H^(1/2) Dirichlet data on that patch. Theorem 3 assumes the target
solves the PDE on an intermediate larger domain and yields a
polynomial-in-accuracy boundary cost. Those hypotheses do not describe
our outgoing, real-multiplier, area-balanced controls. We import no
conclusion of their theorem. The useful proof mechanism is moving the
target pairing to a paid exterior separator and using a singular-value
cutoff; it is rebuilt in P.2–P.5.

The exact author PDF was read through the proofs on pp.1–8. The arXiv
record was checked and listed only v1 dated 21 August 2017. The theorem
search returned unrelated hits, so it was not used as theorem evidence.

## P.2. Complete outgoing operators and forward constants

Let S_R denote the sphere of radius R. All its DtN operators retain
every spherical harmonic multiplier. The physical truncation sphere
is S_(45/k). For the actual zero-material H¹ space V on its interior,
the outgoing form is
 B^+(u,v)=∫(∇u·∇v-k²uv)-<T_(45/k)^+u,v>,                 (P1)
written complex bilinearly; inserting conjugation in the test variable
gives the equivalent Hilbert anti-dual formulation. The incoming
form is the conjugate form. No physical shell Dirichlet inverse occurs.

The three actual moment functionals and the full common nullspace W
are those of native affc, transported to the actual physical D.
Let Q_W be the inverse of B^+ restricted to W×W, and let w_j be the
moment-normalized lifts, B^+(w_j,W)=0. Put w=(w_1,w_2,w_3) and
 Z=(B^+(w_i,w_j))=t_h² M.
The accepted same-root Gram margin gives
 ||Q_W||≤Qcap, ||M^-1||≤R_M:=2/(k g_K).                  (P2)
Every remaining cavity, channel, exterior and sphere mode belongs
to W. The exact solution for an arbitrary load F on V is
 R_D^+F=Q_W(F restricted W)+w t_h^-2 M^-1 β(F),
 β(F)=(F(w_j))_j.                                       (P3)
To verify (P3), decompose a test into its three moment components
and W. Cross terms vanish by B-orthogonality; the W equation and
the full three equations give F on both summands. This is an
identity for the entire weak inverse, not a reduced PDE.

If the native reference form was written on another enclosing
sphere, restriction and complete outgoing extension through the
fixed obstacle-free annulus identify its physical solutions with
(P1). Include the two H¹/dual norm-conversion bounds in Qcap and
the lift bounds below. These are full sphere solution maps, with
no new small-h threshold. Incoming constants are the same by
conjugation. All constants here concern the already selected h.

We now give the localized estimates used for the adjoint. Choose a
finite union N of fluid collars and path tubes inside radius45/k:
it includes a larger exposed collar about supp χ and the portions
of the future propagation paths inside that sphere. Outside the
protected wall cap its closure lies in G_(Cδ); it is separated from
every aperture mouth. Such paths exist in the connected exterior
of the housing torus. They are mathematical propagation paths, not
an asserted continuation of U_B inside B.

The exact normalized aperture measures obey
 μ_h,j=t_h^-1 Tr_(Γδ)w_j dS,
 ||μ_h,j||TV≤M_TV,  w_j/t_h=∫P_δ,y dμ_h,j(y) on G_(Cδ).   (P4)
This is native affc (6.4), with the same six roots and all mouths.
Define complete, separated, source-kernel bounds
 K_N=sup_(y in actual aperture caps)||P_δ,y||H¹(N),
 K_45=sup_(y in actual aperture caps)||Tr_S45 P_δ,y||H^(1/2).
They are finite. At the exposed cap the complete kernel is smooth
up to its zero wall because source and observation patches are
separated; elsewhere the path tubes have positive source distance.
Thus one can take
 L_N=√3 M_TV K_N, T_45=√3 M_TV K_45,
 ||w||_(C³→H¹(N))≤t_h L_N,
 ||Tr_S45 w||_(C³→H^(1/2))≤t_h T_45.                     (P5)
The finite factor √3 can instead be included in the chosen matrix
norm; it is displayed to avoid silently replacing three columns by one.

For a load F(v)=<g,Tr_S45 v>, put L_g=||g||H^(-1/2).
Let C_tr be the full trace norm at S45. Equations (P3)-(P5) give
 ||R_D^+F||H¹(N)≤(C_tr Qcap+L_N R_M T_45)L_g,
 ||Tr_S45 R_D^+F||H^(1/2)
       ≤(C_tr² Qcap+T_45² R_M)L_g.                      (P6)
Restriction of the complementary solution has norm at most its
full H¹ norm; all reference conversion factors are included in Qcap.
The global resonant term is still bounded only by
 ||w||_(C³→H¹) R_M T_45 t_h^-1 L_g.                     (P7)
It has not been removed from the solution.

To represent every ξ in the real dual of X, let
 O_48:H^(1/2)(S48)→X, O_48g=Obs E_(ball48)^+g.
Its complete sphere kernel, with the master H² derivatives and full
FF4 derivatives, gives a norm C_obs. Let ψ_ξ=O_48*ξ in H^(-1/2)(S48).
Then ||ψ_ξ||≤C_obs||ξ||. Define the free incoming single layer
 H_ξ(x)=∫_(S48) exp(-ik|x-y|)/(4π|x-y|) ψ_ξ(y)dS_y.        (P8)
For distributions the integral is its Sobolev pairing. It is smooth
and homogeneous inside S48. Put
 g_ξ=(∂r-T_45^-)H_ξ on S45.
The separation 3/k and the full sphere DtN give explicit finite
kernel/trace bounds C_H,C_load with
 ||H_ξ||H¹(B_(47.4/k))≤C_H||ψ_ξ||,
 ||g_ξ||H^(-1/2)(S45)≤C_load||ψ_ξ||.                     (P9)
For C_load take the sum of the separated free-layer normal-trace
norm and ||T_45^-|| times its value-trace norm. These are forward
maps with known spherical/fundamental kernels.

Solve inside45 using the COMPLETE incoming inverse and load g_ξ.
Outside45 set
 v_ξ=H_ξ+E_(ball45)^-[Tr_S45(v_ξ-H_ξ)].
Values and normal derivatives match by the load equation. Thus v_ξ
is the unique incoming field with zero whole D wall and source
-(ψ_ξ)δ_S48; its jump is -ψ_ξ. This construction avoids introducing
an unpriced new sphere56 inverse.

Let C_ext^- be the complete incoming sphere45 Dirichlet-to-H¹ norm
on the exterior portions of the selected paths and the collar of S47.
Using (P6),(P9) gives, for example,
 V_N=(C_tr Qcap+L_N R_M T_45)C_load C_obs,
 V_S=(C_tr² Qcap+T_45²R_M)C_load C_obs,
 V_ext=C_H C_obs+C_ext^-(V_S+C_H,tr C_obs).                (P10)
C_H,tr is the separated H_ξ trace bound at45. The sum
V_*=V_N+V_ext bounds v_ξ on the whole propagation set by V_*||ξ||.

The unit-plane total field is obtained from (P3) with the original
load g_p=∂r p-T_45^+p. Put L_p=||g_p||H^(-1/2).
Its inside bound is U_N=(C_tr Qcap+L_N R_M T_45)L_p, its sphere
trace bound is U_S=(C_tr² Qcap+T_45²R_M)L_p, and its outside
bound is the actual plane norm plus
C_ext^+(U_S+||p||H^(1/2)(S45)).
Call their sum U_*. No physical loading has changed.

Let C_cap,j be the local boundary elliptic and trace constant taking
the H¹ norm on the larger exposed collar to the C^j conormal on
supp χ. It is obtained by finitely many tangential differentiations,
the equation for the second normal derivative, and surface Sobolev
embedding on the fixed smooth housing patch. The PDE and homogeneous
Dirichlet condition hold in this collar and all sources are separated.
Native 9c gives this boundary regularity mechanism. Hence, with
a_ξ=∂ν_D v_ξ,
 ||a_ξ||Cj(supp χ)≤A_j||ξ||, A_j=C_cap,j V_N.             (P11)
One may instead use the generic complete inverse bound throughout.
The local formulas expose why this linear exterior price need not
carry its t_h^-2 norm. They do not prove favorable dependence on n,
on the protected q-chart radius, or on subsequent moved geometries.

## P.3. Exact real adjoint and quantitative phase locking

For smooth g, Green's identity for the complete incoming v_ξ gives
 ξ(Obs E_D^+g)=Re∫Γ g conjugate(a_ξ)dS.                   (P12)
The full far-field part is already in ψ_ξ=O_48*ξ.
The identity is first checked for smooth sphere data and then extended
by the bounded source/trace operators above. It does not replace an
arbitrary master-X dual by just an incoming volume density.

Put
 A_ξ=Re(q conjugate(a_ξ)),
 B_ξ=Im(a_ξ/q), c_ξ=mχ^-1∫χ²B_ξ dS.
The division occurs only on the protected support. Direct substitution
of (1) into (P12) gives
 Aχ*ξ=(χ A_ξ,-(χ/4)(B_ξ-c_ξ)).                           (P13)
Indeed Re[-i conjugate(a/q)]=-Im(a/q); this fixes the phase sign.
The second slot is orthogonal to χ in real L², exactly because the
mean uses χ² and actual dS. It follows that
 t_ξ²:=||Aχ*ξ||²
 =||χ A_ξ||L²²+(1/16)||χ(B_ξ-c_ξ)||L²².                 (P14)

Let qmin=min_suppχ|q|>0 and qmax=max_suppχ|q|.
On P0, χ=1, and
 a_ξ-ic_ξq=A_ξ/conjugate(q)+i q(B_ξ-c_ξ).
Consequently
 d_ξ:=||a_ξ-ic_ξq||L²(P0)
       ≤C_lock t_ξ, C_lock=qmin^-1+4qmax.                (P15)
There is no H⁴-test interpolation loss here: the independent
coefficient space was L² from the outset. The eventual physical
profiles will be smooth for a different reason in P.5.

Also |c_ξ|≤C_c||ξ|| with C_c=A_0/qmin, by its weighted average
and (P11). Direct a priori bounds give d_ξ≤D0||ξ||, where one
may take D0=area(P0)^(1/2)(A_0+C_c qmax).
On the actual fluid below S48 define
 y_ξ=v_ξ-ic_ξU_D.
It solves homogeneous Helmholtz, vanishes on the ENTIRE D wall,
and its H¹ norm on the propagation region is at most
 A0||ξ||, A0=V_*+C_c U_*.                               (P16)
We do not impose an outgoing or incoming condition on y_ξ there.

## P.4. Quantitative wall crossing and the paid target pairing

Choose a ball Q_b centered on P0, meeting no other wall sheet, whose
wall cap is compactly contained in P0. Require k rad(Q_b)<1/4.
Its two sides contain fixed material and fluid balls. Zero-extension
of y_ξ across its zero-Dirichlet cap is H¹, and distributionally
 (Δ+k²) y_tilde=(a_ξ-ic_ξq)δ_Γ in Q_b.                  (P17)
The sign follows by integrating with the fluid boundary normal -ν_D.
The physical cap trace constant C_cap,tr bounds the source H^-1 norm
by C_cap,tr d_ξ.

On the auxiliary ball, the Dirichlet form is coercive. Zero extension
to the containing cube gives ||u||L²≤2 rad(Q_b)||∇u||/π; hence its
mass term is less than half its gradient term. Solve for z_ξ in
H0¹(Q_b) with source (P17), obtaining
 ||z_ξ||H¹≤C_sol C_cap,tr d_ξ=:C_z d_ξ.                  (P18)
C_sol can be chosen as twice the square of the equivalence between
the H¹ norm and gradient norm in that cube. This is an auxiliary
coercive ball, not a nonresonance assumption on the physical shell.

The function h_ξ=y_tilde-z_ξ is homogeneous throughout Q_b.
On a material-side ball it equals -z_ξ. Its large-ball norm is
at most A_h||ξ||, with A_h=A0+C_z D0, including the fixed
restriction/zero-extension factors.

For completeness the propagation inequality is explicit. If u solves
Helmholtz in a three-dimensional ball, H(x,t)=exp(kt)u(x) is harmonic
in four real variables. Its orthogonal homogeneous harmonic expansion
gives
 ||H||L²(B_r^4)²=Σ_(l≥0)c_l r^(2l+4), c_l≥0.
Cauchy–Schwarz in this sum yields
 ||H||L²(B_2r^4)≤||H||L²(B_r^4)^(1/2)||H||L²(B_4r^4)^(1/2). (P19)
If ||u||L²(B_r^3(x))≤a and ||u||L²(B_4r^3(x))≤A, comparison
with the cylinders inside the four-balls gives
 ||u||L²(B_(3r/2)^3(x))≤2 exp(3kr) sqrt(aA).              (P20)
For the upper comparisons integrate over |t|<r and |t|<4r.
For the lower one use B_(3r/2)^3×(-r/2,r/2)⊂B_2r^4.
This proves the stated constant without a hidden additional exponent.

Choose paths and a finite cover of the collar
V'={46.8/k<|x|<47.2/k} before ξ or W. The first finite chain lies
in Q_b for h_ξ and connects its material ball to a fluid ball.
After this crossing all chains lie in the actual G_D, and can be
chosen in G_(Cδ) after leaving the exposed cap. Every 4r-ball must
lie in the indicated homogeneous region, and centers are spaced at
most r/2. A common r is any positive value smaller than one sixteenth
of the minimum path/source/wall clearance and the local crossing
margins. Subdivide each fixed path into at most ceil(2 length/r)+1
steps. Add finite paths covering V'. All choices are finite at this
one fixed design; no path is routed through an unknown U_B material
continuation.

For this frozen toroidal housing the paths need not be left as an
unspecified connectivity choice. Shrink Q_b so its material/fluid
balls can be centered at x0±(rad(Q_b)/4)ν(x0). Write
t_path=rad(Q_b)/4, shrinking Q_b further so t_path<1/(100k).
From the fluid-side center, follow the parallel torus of minor
radius (a0-δ)+t_path at the same azimuth while its meridian angle
moves to zero. This stays at distance t_path from Cδ: the radius
is smaller than the major radius32/k. Its length is at most
π[(a0-δ)+t_path]. Then follow the outward radial segment to S47.
Great-circle arcs on S47, with short radial segments, reach the
whole collar V'. These paths have length less than200/k and stay
below radius47.2/k. All but the cap crossing lie in the known
G_(Cδ) subset of the actual G_D. A common radius can be chosen
below min{rad(Q_b)/100,t_path/16,1/(100k)} and the fixed cap
source-clearance bound. A cubic-grid cover of V' has at most
(1+1000/(kr))^3 selected balls. Thus, enlarging the actual finite
step count if needed, one may use
 J=ceil(4 rad(Q_b)/r)+ceil(400/(kr))+10.                 (P20a)
This deliberately coarse upper count depends on the exposed cap,
not on a path through a thin hidden channel. Constants for shorter
chains are converted to this common exponent as described next.

The price recursion is concrete. Start with coefficient C_z and
exponent1 for the initial small norm d_ξ. Each step replaces
(C,b) by (2 exp(3kr) sqrt(A_h C), b/2) in the crossing ball.
At the first fluid ball add z_ξ back. If the current exponent is b,
replace C by C+C_z D0^(1-b), since d_ξ≤D0||ξ||.
Each later fluid step uses A0 instead of A_h in the same recursion.
For a shorter branch with exponent b≥β, multiply its coefficient
by D0^(b-β) to use a common exponent β. Choose J at least the
largest total number of square-root steps, for example (P20a), and
put β=2^-J. Sum the squared
coefficients over the finite cover.

Finally a cutoff supported in V', equal to one on
V={46.9/k<|x|<47.1/k}, with gradient at most 2/σ,
σ=0.1/k, gives the energy factor
 C_int=(1+2k²+16/σ²)^(1/2).
The preceding finite recursion, cover and C_int define C_prop and give
 ||y_ξ||H¹(V)≤C_prop ||ξ||^(1-β)d_ξ^β
 ≤C_prop C_lock^β ||ξ||^(1-β)t_ξ^β.                     (P21)
Every inverse, radius, path length and cover factor in this constant
has been specified. If d_ξ=0 the argument gives y_ξ=0 on V.

For an outgoing W homogeneous on |x|>46/k, apply Green's identity
outside S47 and split at the source S48. The outgoing/outgoing
Wronskian of W and conjugate(v_ξ) vanishes at infinity. Its jump is
-conjugate(ψ_ξ). Therefore
 ξ(Obs W)=Re∫S47[W ∂r conjugate(v_ξ)-∂rW conjugate(v_ξ)]
 =Re∫S47[W ∂r conjugate(y_ξ)-∂rW conjugate(y_ξ)]
       +c_ξ ell_D(W).                                  (P22)
The target traces are bounded by C_Z||W||Y+ using a fixed collar
about S47. The value and weak conormal traces of y_ξ are bounded
by C_y||y_ξ||H¹(V). Set
 C_Run=C_Z C_y C_prop C_lock^β.                          (P23)
For ell_D(W)=0, (P21)-(P22) prove (7).
No inward continuation of the moved B or exterior-to-wall smallness
estimate has been used. Only the target's already paid real exterior
domain occurs in this pairing.

To obtain (3), write U_D=p+s_D in (2). Green's representation gives
the plane part F_W(d), with the FF4 normalization. The leading
outgoing/incoming Wronskian of W and conjugate(s_D) at infinity is
-2iγ∫F_W conjugate(F_D). Its imaginary part is (3).
Point evaluation is bounded on the stated sphere H². More explicitly,
with the function/gradient/Hessian convention its squared eigenvalue
weight is 1+[l(l+1)]², so
 C_eval²=Σ_(l≥0)(2l+1)/(4π{1+[l(l+1)]²})<∞.
Thus ||ell_D||X*≤C_eval+2γ||F_D||L². All angular modes remain.

## P.5. One smooth profile at all orders from the exact kernels

For L² inputs, (1) can be defined directly as a Bochner integral of
complete separated Poisson observations. This avoids an unnecessary
claim of an H¹ boundary solution for arbitrary L² Dirichlet data.
For smooth inputs it equals the actual outgoing solution.

Let P_y^X=Obs P_D(·,y), and put
 Hχ=mχ^-1∫Γ χ(y)² P_y^X/conjugate(q(y)) dS_y.
The two real-operator kernels are
 K1(y)=χ(y)q(y)P_y^X,
 K2(y)=-(i/4)χ(y)[P_y^X/conjugate(q(y))-Hχ].               (P24)
They are smooth X-valued functions of y, compactly supported in
the protected annulus. In particular Aχ is compact from H to X:
approximating these kernels uniformly by finitely many simple
X-valued functions gives finite-rank operator approximants.
No angular truncation or resonant-mode removal is involved.

The physical image of Aχ*ξ under (u,v)↦(χu,Qχv) has kernels
 χK1 and χK2, because ∫χK2dS=0.
Equivalently its two physical profiles are
 χ² A_ξ and -(χ²/4)(B_ξ-c_ξ).                            (P25)
These are smooth on the entire wall by zero extension and have
the exact support and physical mean required by N37.

An explicit derivative upper bound D_j follows from P.2. Let Q_j,
V_j,H_j^χ bound covariant derivatives of exact order j of q,1/q,χ²
on the protected support, and A_j be (P11). Then a sufficient choice is
 D_j=Σ_(l=0)^j Σ_(i+s+t=l) l!/(i!s!t!) H_i^χ
                          (Q_s+V_s/4) A_t
                  +(C_c/4)Σ_(l=0)^j H_l^χ.             (P26)
Tensor product norms use the fixed metric; include any declared
chart-to-covariant equivalence factors. It follows that
 ||physical(Aχ*ξ)||_(Cj⊕Cj)≤D_j||ξ||.
The complete-kernel formula (P24) is an equivalent direct definition
of D_j. Thus these constants can be bounded by localized complete
forward estimates; they are not the price of a hidden inverse.

Let V0=closure Ran Aχ in real X. Compactness gives singular systems
for all its positive singular values σ_l, with right vectors φ_l
in H and left vectors ψ_l in V0. The identity
 φ_l=σ_l^-1 Aχ*ψ_l
makes them smooth after the physical map. We do not assume Aχ
injective; its input kernel is irrelevant.

For ell_D(W)=0, (7) implies ξ(Obs W)=0 whenever Aχ*ξ=0.
Hilbert orthogonal decomposition therefore puts Obs W in V0.
For α>0 define
 u_α=Σ_(σ_l≥α) <Obs W,ψ_l>_R φ_l/σ_l,
 h_α=Obs W-Aχu_α.
Only finitely many terms occur. Orthogonality gives
 ||u_α||H≤E/α, ||Aχ*h_α||H≤α||h_α||X,
 ||h_α||X²=<Obs W,h_α>_R.
Apply (7) with ξ=h_α to obtain
 ||h_α||X≤C_Run M α^β.                                  (P27)
The vector
 η_α=Σ_(σ_l≥α)<Obs W,ψ_l>_R ψ_l/σ_l²
has norm ≤E α^-2 and u_α=Aχ*η_α. Equation (P26) consequently gives
the all-order physical profile bound (5). There is no smoothing
scale or derivative-dependent control selection. Formula (4) pays
the desired error even when δ_run≥C_Run M. This proves (4)-(6).

The low-order price can be sharpened without changing the profile.
On a fixed finite smooth atlas of Γ, with compact cutoffs, one has
 ||f||C²≤C_int,2[||f||L²+sqrt(||f||L² ||f||C5)].          (P27a)
Here is a proof and constant recipe. Choose a fixed smooth compact
kernel of mass one whose moments through degree four vanish, except
the zeroth. It can be constructed as a finite linear combination
of three dilations of one radial bump: solve the nonsingular
three-by-three system for its moments of degrees0,2,4; odd moments
vanish by symmetry. Its signed coefficients and derivative norms
are finite fixed constants. In a chart, its scale-ρ convolution
has derivatives through order2 bounded by Cρ^-3||f||L².
Taylor expansion through the canceled moments bounds the C²
remainder by Cρ³||f||C5 for 0<ρ≤1. Apply these estimates to each
cutoff chart function. When (||f||L²/||f||C5)^(1/6) fits the fixed
chart scale, select that ρ. Otherwise use the fixed cap, and its
second term is bounded by a constant times ||f||L². The finite
chart product, Jacobian, derivative-conversion and kernel constants
give C_int,2. This proves (P27a) for complex or real functions.
This convolution is used only to prove an inequality; the selected
physical profiles, their support, and their mean are unchanged.

Since 0≤χ≤1 and P_(χ-perp) is an orthogonal projection,
the physical map has product L² norm at most one. Thus for our
pair the sum of L² norms is ≤√2 Eα^-1, whereas the sum of C5
norms is ≤D_5 Eα^-2. Apply (P27a) to both and use Cauchy–Schwarz
on the two square-root terms. Because α≤1 this gives
 ||f_D||C²+||r||C²
 ≤C_int,2(√2+2^(1/4)√D_5)Eα^(-3/2).                   (P27b)
It is the promised (6a). Higher-order bounds remain (5) for the
same profile; no order-dependent cutoff is introduced.

This spectral construction is an upper price bound. It neither
estimates a favorable lower singular value nor presumes actual
numerical access to the frozen spectrum. Its α and Cj upper bounds
are already expressed solely in forward, geometric and target norms.

## P.6. Actual optical scalar, real outer motion, and strong scope

Write T=U_D|Σ=-z and Q=∂ν_B U_D. Since U_D and U_B have the same
incident plane, in G_B their difference is E_B^+T. Hence
 Q=q_B+Λ_B^+T.
The outgoing energy identity with full FF4 gives, for smooth g,
 Im∫Σ conjugate(g)Λ_B^+g=γ||T_Bg||L²².
Green reciprocity identifies (Λ_B^+)*=Λ_B^-; polarization therefore
gives the smoothing radiation operator identity
 (Λ_B^+-Λ_B^-)/(2i)=γ T_B*T_B.                           (P28)
It extends to L² in the displayed smoothing difference; no elliptic
DtN individually is asserted bounded L²→L².

The accepted nonzero inner annihilator becomes
 λ_D=i(Q-Λ_B^-T)
    =iq_B+2γT_B*F_R.                                    (P29)
For any smooth boundary g, (2) transported to Σ yields
 ell_D(E_Bg)=Re∫Σg conjugate(λ_D)dS.
In particular ell_D(E_Bψ)=1 for ψ=λ_D/||λ_D||².

The shell identity, retaining the zero trace on the complete inner
wall, gives
 ell_D(R)=γ||F_R||²=:Π>0.                               (P30)
It also follows directly from (3) and the optical identities for
the two actual unit-plane scattering fields. R is nonzero by ac6;
if F_R were zero, complete exterior uniqueness would force R=0.

For A_B f=Obs E_B(q_Bf) with f real,
 ell_D(A_B f)=∫Σ f b, b=Re(q_B conjugate(λ_D)).
Using (P29) proves the formula for b and, in turn, κ in (10).
The exact scalar correction and charged projection in (11) satisfy
ell_D(Wτ)=κ-τκ-(1-τ)κ=0. Applying P.5 to -Wτ proves (13),
with all signs matching the true physical direction -A_B f_B.

The forward bounds in (14) follow from the triangle inequality.
For j≥0 the additional ordinary price is exactly bounded by
 ||v_B||Cj≤τ|κ| ||b||Cj/||b||L²² when b≠0.              (P31)
The functions b and all their derivatives are actual smooth
outgoing-kernel expressions in (P29). No assertion of a lower
bound on this divisor is made.

The operator norms in (14) admit fully forward kernel bounds:
 C_BX≤[∫Σ||P_B,y^X||X²dS]^(1/2),
 C_BY≤[∫Σ||P_B,y^Y+||Y+²dS]^(1/2),
 C_BT≤[∫Σ||F_(P_B,y)||L²(S²)²dS]^(1/2).                (P32)
The separated kernels include all observer derivatives and full
sphere area. They can be formed from the same actual outer
weak inverse and its local boundary estimates.

Now ||T_B*F_R||L²≤C_BT e gives the first inequality in (16).
The exact identity
 ∫mλ b=2γ Re∫ F_(E_B(q_Bmλ)) conjugate(F_R)
and ||q_Bmλ/e||L²≤Aλ give the second one.
Equations (17) follow without the complete inner inverse.
If the sufficient lower bound for d_D is not positive, d_D itself
is still strictly positive by the native annihilator result;
one must retain its actual value rather than declare zero.

For completeness define H_B as in S. The restriction of ell_D
to it is nonzero, since E_Bψ has functional value one. To see
that the smooth balanced inner range is dense in ker ell_D on H_B,
take a sequence of smooth E_Bg approximating any element of that
kernel. Subtract their scalar ell_D values times E_Bψ. These
smooth corrected fields still converge and satisfy compatibility.
Each extends to |x|>46/k and P.5 approximates it in X. This proves
the claimed inner strong closure without citing a stronger A36 scope.

All physical ordinary columns have ell_D value ∫f b.
If b=0 they remain in that hyperplane. If b≠0, the one smooth
column A_B b has nonzero value ||b||². Adding it to the hyperplane
spans a dense subspace of H_B. This proves (18).
The Hilbert distance to the kernel of a nonzero functional is its
absolute value divided by the functional norm, which proves (19).
For b=0, κ=Π/e. This is a true positive incompatibility for exact
linear matching. Its comparison with a fixed tolerance remains
a separate numerical/analytic question.

A useful necessary estimate, distinct from the upper certificate,
is the following. Any profiles with error at most δ0 in approximating
-Gλ satisfy
 |∫v_B b-κ|≤δ0 ||ell_D restricted H_B||.
Thus, for any chosen outer profile norm N and its dual norm,
 ||v_B||N≥[|κ|-δ0||ell_D restricted H_B||]_+/||b||N*.     (P33)
When b=0 and the numerator is positive, that tolerance is impossible.
We do not claim its numerator is positive at δ0=1/8 on the frozen
instance. A failed sufficient upper bound cannot replace this test.


## P.7. Native source occupancy and the exact normalized target

This section reconstructs the required source bounds from native ac6
and affc; the earlier R2 source derivation is not an accepted premise.

Let B0 be the original outer torus, Cδ its paid inward torus,
Γδ=∂Cδ, W0 the actual continuation of U_B0 on G_(Cδ), and
g=W0|Γδ. The executed path is Y_u=Y0+u f ν0, 0≤u≤a_H.
The current Σ is its endpoint. All these are the original native
objects, including the once-chosen real polynomial f.

Use the actual three lifts w_h,j, their normalized physical measures
μ_h,j=t_h^-1 Tr_Γδ(w_h,j)dS, and the actual complementary trace
ν_bg=Tr_Γδ(v_h^bg-U_Cδ)dS. Retain the complete linked system
 Hhat_h=w_h/t_h, Fhat_h=Hhat_h^infinity,
 Ghat_h=Fhat_h*Fhat_h, bhat_h=4πFhat_h(-d),
 c_h=(A_n-ikGhat_h)^-1 bhat_h.
Here infinity is ordinary FF4/(4π), exactly as in the native system.
Set
 Ξ_h=g dS-ν_bg-Σ_(j=1)^3 c_h,j μ_h,j.                    (P34)
The exact field and actual outer datum are
 U_D=W0-Eδ Ξ_h, z_u=-W0|Σ_u+(Eδ Ξ_h)|Σ_u.               (P35)
Indeed U_Cδ+Eδg=W0 on G_(Cδ) by outgoing uniqueness, and the
lift/complement forcing cancellation gives the first equality.
Thus the coefficient vector, all aperture spreads and the background
have not been replaced by an arbitrary source.

Here is a source-defined estimate at every fixed order. Let Kδ be a
fixed compact real neighborhood of the whole executed outer path in
G_(Cδ), with its positive source clearance. Choose K_j,0,K_j,1
bounding Pδ,y and its first source derivative into C^j(Kδ).
The smooth complete Poisson kernel gives these bounds directly.

Let H_n be the complete finite model source columns after the deleted
row, all original tiny real perturbations and the fixed feedback row.
For the periodic Banach-valued integrand Jδ Pδ,Yδ fδ^t, four
integrations by parts with (1-∂θ²-∂φ²)² bound the Fourier coefficient
at l by M_j,4(1+|l|²)^-2. The shifted n×n rule retains only l=nq.
The convergent sum Σ_(q≠0)|q|^-4 therefore gives an error
C_Q,j s_grid^4. The native row perturbations and feedback have
total norm ≤(1+C_ζ)s_grid^8, while deleting the old row costs
at most V_*s_grid². Consequently
 ||H_n-H0||Cj(Kδ)≤D_src,j s_grid²,
 D_src,j=C_Q,j+K_j,0(V_*+1+C_ζ),                         (P36)
using s_grid≤1. This preserves signed periodic cancellation before
taking absolute bounds. H0 is the complete continuum three-column
map and H0c0=Eδg, c0=(1,i,0)^t.

Native affc's exact passive quotient
 ρ(H)=-Im(c0*b(H))/(k||H^infinity c0||²)
has a finite derivative bound C_ρ on its native source neighborhood,
whose denominator is bounded below by half its positive continuum
value. Its source observation norm includes the continuous far-field
evaluation at -d. With the corresponding bound D_src,obs,
 |ρ_n-1|≤C_ρ D_src,obs s_grid², c_n=ρ_n c0, 3/4<ρ_n<5/4.
Hence, if G_j=||Eδg||Cj(Kδ),
 ||Eδg-H_n c_n||Cj(Kδ)≤A_src,j s_grid²,
 A_src,j=C_ρ D_src,obs G_j+(5√2/4)D_src,j.               (P37)

The already paid nonnegative native ac6 moduli are
 e_H^+=√3[K_0^+ e_mass+K_1^+ d_ap M_TV],
 e_c=2(Δ_b+kΔ_G C_c)/(k g_K),
 Eplus=C_bg K_0^+ h³+e_H^+ C_c+(H_K+e_H^+)e_c
                      ≤s_grid² ell ηang/32.             (P38)
Choose the finite positive forward upper bounds K_0^+,K_1^+,H_K
strictly positive. Let H_j bound all complete model columns into
C^j(Kδ), and set
 L_j=max{1,K_j,0/K_0^+,K_j,1/K_1^+,H_j/H_K}.
The same aperture measures give
 e_H^j≤L_j e_H^+.
Subtracting the complete normalized matrix equations gives
 c_h-c_n=(A_n-ikGhat_h)^-1
             [(bhat_h-b_n)+ik(Ghat_h-G_n)c_n].
The actual Gram margin Δ_G≤g_K/2 bounds this by e_c, including
its third component. Therefore the physical source error satisfies
 ||U_D-(U_Cδ+H_n c_n)||Cj(Kδ)≤L_j Eplus.                 (P39)
This follows term by term from the three positive terms in (P38).
It does not infer higher-order wall control from a small exterior
norm for arbitrary fields. No additional h threshold is selected.

Native ac6 gives
 e_seed≥(1-ηang/16)s_grid² ell,
 e_seed≤c_+ s_grid² ell, c_+=1+ηang/16,
 a_H≤t0 e_seed/v0, t0=1/4.
Its Taylor bound and already paid reserve give on the whole first path
 e_u≥e_seed-u v0-M_H u²
     ≥(47/64)e_seed≥c_- s_grid² ell,
 c_-=(47/64)(1-ηang/16).                                (P40)
We used the coarser v_- in its reserve; no favorable unproved angle
or new residual was substituted.

Since W0|Σ0=0, define the known finite composition constants C_Y,j
and W_j=sup_u||fν0·∇W0 composed Y_u||Cj. From (P35)-(P40),
 ||z_u/e_u||Cj≤Z_j,
 Z_j={C_Y,j[A_src,j+L_j ell ηang/32]
                  +t0 c_+ ell W_j/v0}/(c_- ell).        (P41)
All source and coordinate constants are fixed before the target
inverse. This gives (9) without defining a class by successful control.

The required relative Y+ bound is simpler and uses native ac6's
outer Taylor estimate directly. Put V_plus=||Obs E_B0(q0 f)||Y+.
From R_u=R_seed-u V0+O_Y+(M_H u²) and (P40), one may take
 L_R={||L||Y+/ell+ηang/16
                +(t0 c_+/v0)V_plus
                +M_H t0² c_+² s_grid² ell/v0²}/c_-.     (P42)
Here V_plus is the just-defined complete Y+ norm.
This is an exterior relative bound on the actual first output.
It does not continue the moved U_B through its material.

The actual q_B and all fixed derivatives follow from the complete
native outer forward neighborhood. Let Q_j bound its derivatives
and Z_j those in (P41), enlarged to bound each exact order. In fixed
surface coordinates define
 d_j=Σ_(l=0)^j binom(j,l)Q_l Q_(j-l) for j≥1,
 n_j=Σ_(l=0)^j binom(j,l)Z_l Q_(j-l),
 I_0=λ^-2,
 I_j=λ^-2 Σ_(l=1)^j binom(j,l)d_l I_(j-l).
Differentiating (|q_B|²+λ²)(|q_B|²+λ²)^-1=1 proves the
reciprocal bound I_j. With the finite coordinate-to-physical factors,
 B_j(λ)=C_atlas,j Σ_(l=0)^j Σ_(i=0)^l binom(l,i)n_i I_(l-i) (P43)
bounds ||mλ/e||Cj. This is valid even at conormal zeros; no division
by q_B is made.

Finally
 z-q_Bmλ={λ²z+i q_B Im(z conjugate(q_B))}/(|q_B|²+λ²)     (P44)
is the exact remaining target. Equations (P34)-(P44) account for its
complete source and all fixed-order ordinary costs. They never
replace it by the leading real continuum term.

## P.8. From the priced profiles to the full physical ledger

The independent box b_j in (15) is now defined by an explicit bound.
The actual chosen profiles satisfy it; their useful relative accuracy
is conditional only on the displayed scalar debit. We next price
their physical realization without claiming that its parameter
intersection is nonempty at a useful fixed damping.

Native N37 gives a linear tensor L_r, supported in A1, with
div(L_r J)=r and fixed C^j bounds, where
J=Im(conjugate(q)∇Γq). Its neutral tensor K0 is positive on A0.
Let κ0 be the minimum eigenvalue of K0 on A1. Choosing
λ0≥1+||L||_(C0→C0)b_0/κ0 makes λ0K0+L_r uniformly positive
on the target support. The fixed finite positive decomposition in
the actual q chart supplies the same finite noncolliding phases
for every profile in this box. Square-root differentiation of its
positive coefficients bounds each amplitude derivative by finite
products of the tensor derivative bounds and the retained positivity
margin. Denote the resulting bounds by H_j. They are determined
by b_0,...,b_j and the native finite decomposition.

The entire scaled tensor is e(λ0K0+L_r). Its amplitudes are
sqrt(e) times those just chosen; both its neutral part and the
nonzero-divergence part scale. The complete compensator is quadratic,
 g_N=H_D h_N²+2h_N Re[Λ_D(q h_N)/q].
Thus h_(e,N)=sqrt(e)h_N, g_(e,N)=e g_N exactly.
Every cross-carrier DtN term remains in this formula.

The native order-one full DtN estimate, Sobolev embedding and
Leibniz rule give ||g_N||Cj≤G_j N^(j+3).
For the complete master X observation, the native weak averaging
proof can be tested against every X-dual via its complete separated
Poisson conormal kernel. The C8 test norm is bounded by P.2's
forward constants; native N37 P.6d–6e then gives
 ||N Z_N-(i/2)Obs E_D(r/conjugate q)||X≤C_av/N,
 Z_N=DO_D(0)g_N+D²O_D(0)[h_N,h_N].                      (P45)
The amplitude C8 factors, all physical areas, and complete-kernel
derivatives stay in C_av. This is a bounded dual test of that proof,
not an identification of its complex-collar norm with the master X.

The affine phases in the q chart have fixed nonzero covectors.
Repeated integration by parts against the smooth master observation
kernels, with their physical area densities and derivatives, gives
 M_N:=sup_box||Obs E_D(qh_N)||X≤C_L N^-L                 (P46)
for each fixed L. Each C_L uses finitely many b_j and forward
kernel derivatives. No lower decay or monotonicity is assumed.

For each actual body E choose its fixed normal extension T_E to an
ambient collar, identity near sphere45/k. For the inner carrier and
ordinary profile the exposed collar may be used; its constants still
include all cutoff derivatives. Define E_E,j as the norm of this
extension to dimensionless ambient C^j with scale L0=1/k.
The exact pulled form on the ENTIRE fluid is
 B_E(ρ)[u,v]=∫[det F F^-1F^-T ∇u·∇conjugate(v)
                         -k²det F u conjugate(v)]
                         -<T_45^+u,v>,
 F=I+D(T_Eρ).                                          (P47)
The original plane load is unchanged. If
 K_E C_coeff,E ||D(T_Eρ)||∞≤1/2,
the complete inverse is ≤2K_E. Its analytic inverse on a smaller
C¹ coefficient ball gives the first three bounded shape derivatives
of the full observed map O_E(ρ)=Obs(U_(Eρ)-U_E).
All modes in (P3), including its global resonant term, remain in
(P47). We do not replace this full bound by (P6).

Put s=sqrt(εN), x_N=s h_N+s²g_N/2, ε=θe. The arbitrary-amplitude
estimate native91c P(8.2), or its exact Taylor expansion in (P47), is
 ||O_D(x_N)-s Obs W_N-(s²/2)Obs Z_N||X
 ≤C[s³N^5+s^4N^8+(sN+s²N^4)^3].                        (P48)
The mixed Hessian term is s³D²O[h,g]/2 and the pure-g term is
s^4D²O[g,g]/8. If sN³≤1, (P48) is ≤C_rem s³N^5.
This condition is additional to staying in the complete inverse ball.

For y=εf_D, the integral identity
 O_D(x+y)-O_D(x)-DO_D(0)y
 =∫_0^1[DO_D(x+t y)-DO_D(0)]y dt
bounds every ordinary/carrier and ordinary/compensator interaction by
C ε b_1[||x||C¹+εb_1]. The outer remainder is ≤C ε²b_1²
and its derivative uses the actual -E_B(q_Bf_B). There is no
cross-body Hessian because the residual is the difference of the
two independently solved forward problems on the fixed observer.

Insert u s and u²ε in these formulas for the path (20), use (P45),
and divide by ε. This proves (21), including its linear oscillation
M_N sqrt(N/ε), its averaging error C_av/N, its full Taylor term
C_rem sqrt(ε)N^(13/2), and every mixed ordinary term.

If (13)≤1/8 and (21)≤1/8, the actual endpoint obeys
 ||R_new-(1-θ)R||X≤θe/4,
 (1-5θ/4)e≤||R_new||X≤(1-3θ/4)e.                        (P49)
The whole path has the analogous bound relative to (1-u²θ)R.
This is a conditional physical implication, not an executed update.

Differentiating (20) in u and integrating gives exactly the upper
costs (22). The paths are smooth ambient diffeomorphisms when their
C¹ displacement derivative is below1/4. Fixed C²/reach/gap margins
preserve embeddedness, one-sidedness, every connectedness condition,
positive marked channel clearances and strict separation.
Carrier/ordinary supports and the outer collar can be separated
using the actual gap.

The remaining ledger is explicit:
 * D(Φ^-1)=(DΦ composed Φ^-1)^-1; successive chain
   differentiation expresses order-j inverse derivatives as finite
   sums over partitions involving lower inverse derivatives and
   derivatives of Φ through j. Differentiating in path time prices
   their variation by the cost through j+1 and the same finite bounds.
 * ν_new composed Φ=F^-Tν/|F^-Tν| and
   J_surf=det F |F^-Tν|. These exact formulas price normals,
   metric, area and reciprocal area at order j by the cost at j+1.
 * Nearest-normal regraph coordinates have invertible derivative in
   the retained reach/C² ball. The preceding inverse recursion gives
   an order-j regraph price using at most j+2 derivatives.
 * The complete resolvent derivative is
   d(B_E^-1)=-B_E^-1(dB_E)B_E^-1.
   Its full H¹-operator variation is bounded by 4K_E² times the
   coefficient variation. Applying it to the fixed plane load
   prices the complete pulled field, including hidden cavities.
 * Local boundary regularity on EVERY wall collar, including rounded
   lips and channels, followed by tangential differentiation prices
   full field and conormal derivatives. A conservative order-j
   estimate uses path order j+6 and the full inverse, full atlas,
   coefficient and load bounds. The scalar conormal is exactly
   q_new composed Φ=|F^-Tν| ∂ν(U_new composed Φ).
   The surface-area factor is separate. No exposed-only bound is
   substituted for a complete-wall conormal estimate.

These are finite source/forward constants at every fixed order;
the proof does not assert favorable h dependence for the global
field/conormal terms.

To check the subpower selector, for any a0>0 choose an integer L
with a0(L-1/2)>1. The trial N=ceil(ε^-a0) satisfies
sqrt(N)M_N≤ε for sufficiently small ε by (P46), and exceeds the
logarithmic floor. Thus the selected N is at most that trial.
For each fixed j and 0<a<1/2 take a0 smaller than both
(1/2-a)/(j+1/2) and (1-a)/(j+4). Equation (22) then gives the
claimed C_E,j,a ε^a bound. The SAME N works for all fixed j;
there is no infinite intersection of smallness thresholds.

This recovers the price-to-cost implication internally from the
accepted mechanism. It does not make the actual e small.
In particular, at θ=1/4 the four terms in (21) still must fit their
reserved tolerances, and (22) must meet the actual separate allowances.
Equations (23)-(24) are precisely the P30/P31 comparisons with the
new explicit envelope (15) substituted.

## P.9. Failure tests and the remaining joint inequality

The three most tempting shortcuts were tested directly.

(1) Removing the optical scalar by phase balancing alone is false
for the actual residual: all balanced inner outputs have ell_D=0,
whereas ell_D(R)=Π>0 by (P30). The ordinary q_B column changes this
only through its actual b. If b=0, the exact obstruction is (19).
Neither a larger-domain target norm nor a spectral cutoff removes it.

(2) Finite forward bounds do not yield a useful uniform inverse price
without the quantitative exponent and constants. Our proof pays them
through (P15)-(P27). Nevertheless the scalar divisor in (P31) can
be very small, and the explicitly constructed upper price can be
very large. This is not a proven lower bound for the actual target.
The exact lower test is (P33). We have not verified its positive
numerator at accuracy1/8, nor constructed b=0 on the frozen pair.

(3) A small exterior price does not eliminate the whole-path inverse
and field costs. Formula (P7) already retains the global t_h^-1
response to a sphere/localized load; the unrestricted complete
inverse has the t_h^-2 certificate. Actual mean-zero phase data
do not automatically annihilate the three complex moments
 ∫Γ r ∂νw_j/conjugate(q) dS.
Only their unweighted physical mean is forced to vanish.
We add no new moment constraints or fictitious cancellations.

For comparison, a purely logical budget anti-test is immediate:
the sufficient inequalities permit a positive fixed residual lower
scale s_grid²ell, a complete inverse certificate increasing like
t_h^-2, and a carrier term A_H sqrt(θe)N^(5/2).
As t_h decreases at fixed grid, its allowed amplitude in (23)
decreases like t_h^4. Thus those upper certificates alone cannot
justify the inference that better small-h source accuracy pays the
same-state carrier allowance. This is not a new physical h family
or an impossibility result; h remains frozen throughout this round.

Reducing θ is also not a cumulative certificate. In (24),
 θ^a/[1-(1-3θ/4)^a] is asymptotic to (4/(3a))θ^(a-1),
which increases as θ decreases for a<1/2.
Under (P49), a summable damping sequence has a positive residual
lower product, since log(1-x)≥-x/(1-5/16) for 0≤x≤5/16.
Thus merely choosing each microstep small does not establish the
required renewed nonstalling path.

Two direct attempts at the frozen intersection remain unresolved.
First, τ=0 gives the explicit outer-only optical test (17), but the
native ac6 entrance inequalities do not state its comparison with
1/32 or with the new Runge price. Second, τ=1 pays exact scalar
compatibility if b≠0, but neither its divisor lower bound nor the
resulting b_j-versus-(23)/(24) comparison is supplied. Intermediate
τ values give a precise tradeoff via (11)-(15); they do not make
one of these tests automatic.

There is no counterexample here to affordable correction by the
whole permitted physical control class. The unresolved arrow is
the JOINT frozen-instance scalar, frequency, nonlinear and cumulative
budget comparison, followed by its stability on actual renewed states.
No new h, n, seed, observer, material-wall continuation or optical
debit has been used to bypass it.
