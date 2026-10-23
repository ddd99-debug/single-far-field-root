# N52 carrying argument — AUTHOR_UNVERIFIED

This is one proposed proof, not a collection of accepted new lemmas.
Only fact_ids affc6ad13adab66d, be009316fe50f7a8 and
3079f11ab880c409 are mathematical predecessors. The quantities and
physical problem are defined in S.md. Fixed finite designs are frozen
before h tends to zero. All differentiation below holds h fixed.

## 1. Exact radius-following charts for the smoothed minimum

Work first in dimensionless z=kx coordinates. Fix a compact β box
with an open margin around the accepted path. The finite routes have
positive disjoint tubular neighborhoods, straight end collars, and
positive distance from the six tuning supports and the protected
exposed neighborhoods. Take h small enough that all mouth balls of
radius C_m h lie in those disjoint end collars. We construct the
velocity for one β coordinate; the supports for different routes
can be disjoint. Write r=ℓ h(1+hβ), ε=h²/100 and
ζ=r_β/r=h/(1+hβ).
Thus |ζ|≤Ch, |r_β|≤Ch², and all fixed β derivatives of these
quantities have the same or smaller bounds.

In the normal disk coordinates of a route, let ρ be transverse
distance. In a neighborhood of its wall use the transverse dilation
V0=ζ ρ∂ρ, with a radial cutoff equal to one there and supported at
ρ≤C r. Its C0 and C1 bounds are Ch² and Ch. For the actual defining
function G=(ρ²-r²)/(2r), direct differentiation gives

 (∂β+V0)G=ζG.                                             (1.1)

In the middle of the tube the wall is G=0, so this is its exact
wall velocity. Curvilinear disk coordinates have uniformly bounded
route coefficients and derivatives before radius scaling; the same
C0/C1 bounds follow in ambient coordinates. Only the fixed route
frame is used, not a first transverse mode.

At a straight end let a be the fixed adjacent wall defining function
(the cavity sphere or the housing). Its axial derivative is bounded
away from zero, while its transverse derivative is O(ρ) on the
mouth ball, because the route meets that wall normally. Replace V0
there by V0+c∂s, where c=-da(V0)/(∂s a). This makes da(V0)=0
throughout the end neighborhood and changes the velocity by O(h³)
in C0 and O(h²) in C1. The tube is straight there and G is
independent of s, so (1.1) is unchanged. Extend this axial correction
with a cutoff inside the straight collar, away from the rounded
wall. On that cutoff region the only possible active wall is G=0,
and an axial velocity remains tangent to it. On the fixed wall a=0
the vector field is tangent. This preserves that wall as a set.

Near a rounded junction, exactly a and G are active. The literal
smoothed minimum is m_ε(a,G), with nonnegative derivatives m_a,m_G
whose sum is one. Where both are active, |a-G|≤2ε. On its zero
level this implies |a|+|G|≤Cε, since convolution changes min(a,G)
by at most Cε. Let χ be one on |a-G|≤2ε and zero on
|a-G|≥4ε. The two gradients are independent at the junction. Choose
the smooth dual vector X satisfying da(X)=0 and dG(X)=1. Its size
is bounded and its jth spatial derivative costs at most C_j h^-j.
Also choose η equal to one near zero and supported in a fixed bounded
interval. This confines the correction to |m_ε(a,G)|≤Cε; it is
essential for its ambient C1 bound away from the wall.
The actual corrected velocity is

 Vβ=V0-η(m_ε(a,G)/ε)χ((a-G)/ε) ζG X.                    (1.2)

On the active rounded zero level, (∂β+Vβ)a=0 and
(∂β+Vβ)G=0. Thus (∂β+Vβ)m_ε(a,G)=0 exactly. In the transition
of χ, only one of a,G can be the active minimum at the wall.
If it is G then G=0 (the convolution has zero mean), so the
correction vanishes on the wall and (1.1) is zero there. If it is
a, the whole velocity is tangent to a. This verifies the same
wall equation in every region. Partitioning with the middle-tube
velocity keeps that equation, and the partition can be chosen in
regions where the two velocities already agree on the active wall.
No smoothed corner is replaced by a sharp corner.

On the support of the junction correction near the wall,
|G|≤Cε and |ζG|≤Ch³. A spatial derivative of its cutoff costs
ε^-1=O(h^-2). Therefore its C1 norm is at most Ch. The other
product derivatives, such as ζ∇G and ζG DX, are no larger.
For each fixed number of β derivatives this conclusion persists:
∂βG=O(h²), so (∂βG)/ε=O(1); derivatives of the cutoff argument
are bounded, and after one spatial derivative cost O(h^-2).
The differentiated numerator remains O(h³) or O(h²) before the
spatial derivative, with the latter always multiplied by ζ.
Equivalently, differentiate the displayed product (1.2), using
∂β^a G=O(h²) for a≥1 in the active band and
∂β^a ζ=O(h) for a≥0. This gives

 ||∂β^a Vβ||_C0≤C_a h²,
 ||∂β^a Vβ||_C1≤C_a h,
 ||∂β^a Vβ||_Cj≤C_aj(h^(2-j)+h^(3-2j)), j≥2.           (1.3)

The η cutoff has the same ε scale and the same derivative estimates
as χ. On their joint support both |G| and |a| are O(ε), including
off the zero level. Without η, a transition with a≈G≫ε would lose
the claimed O(h) C1 estimate. Cutoffs away from the active band have
scale r and preserve these
bounds. Extend tangentially into the cavity/housing mouth balls
and by zero outside the route neighborhoods. The resulting field
is globally smooth, preserves K0 and Γ as sets, and is zero on the
observer and the protected exposed neighborhoods. Integrate it
over a bounded β interval. The ODE for its first spatial derivative
gives ||DΨ||+||DΨ^-1||≤2 exp(C h), and differentiation in the
parameters gives

 ||∂β^a(DΨ-I)||+||∂β^a(DΨ^-1-I)||≤C_a h, |a|≥1,        (1.4)

with the analogous parameter-zero displacement bounds. The fixed
finite β box is covered by finitely many such charts; constants
are independent of h. Distinct route fields have disjoint supports.
These are real smooth charts. Nothing in this argument extends β
to a complex geometric variable. The six T_u supports are disjoint
and their coefficient holomorphy is used separately below.

The choice of a band moving with the dilation is essential. The
velocity -F_β∇F/|∇F|² alone differentiates a moving O(h²) cutoff
as if its full O(h²) motion needed correction there, giving only an
O(1) C1 bound. In (1.2) the uncanceled term is ζG=O(h³), so its
gradient costs O(h), even though the smoothing width remains h².

## 2. Differentiated full complementary equations and the same roots

Pull the actual radius family back by §1. Its zero-material space
is fixed locally in β; the original cavity moments pull back to
functionals l_j(β). They are not held constant by fiat. Since the
chart preserves K0 as a set, their densities there are
φ_j(Ψβ(z)) det DΨβ(z). Their derivatives are supported in the
inner mouth balls of volume O(h³). On those balls φ_j=O(h),
∇φ_j=O(1), the parameter velocity is O(h²), and its divergence is
O(h). Thus each fixed positive parameter derivative of the density
is O(h²). Higher derivatives follow by differentiating the transport
equation for that density: every additional transport derivative
has velocity O(h²), spatial cutoff scale at worst h² only in the
correction of size h³, and the bounds (1.3). In particular, for the
two parameter orders used below,

 ||l_j^(a)||_(H1→C)≤C h^(7/2), a=1,2.                   (2.1)

One can also get (2.1) directly from the first two derivatives of
φ_j∘Ψβ det DΨβ. At second order, a derivative of div Vβ is
O(h) by (1.3), while Vβ·∇div Vβ is O(h) on the h² junction band.
The factors φ_j=O(h), Dφ_j·Vβ=O(h²) give the same bound. There
is no derivative of a moving characteristic function of K0.

Let B(β,u) be the complete pulled bilinear outgoing weak form,
with full DtN at 45/k. Its β derivatives have coefficients bounded
by Ch through order two, by (1.4), and are supported in the union
N_h of route neighborhoods and mouth balls. Therefore

 |B^(a)(z,t)|≤C h ||z||_H1(N_h)||t||_H1(N_h), a=1,2.     (2.2)

The sphere and the original plane load do not change. The accepted
uniform complementary inverse and the lifted moment right inverse
remain uniformly bounded. The pulled moment Gram can be inverted
on a fixed neighborhood because it is the identity plus O(h).
For |u|≤c h², be009(4.2) gives
||w_j-φ_j||_H1≤Ch^(3/2). Since the part of φ_j in N_h has H1
norm O(h^(3/2)),

 ||w_j||_H1(N_h)≤Ch^(3/2), ||Z||≤C h².                  (2.3)

Here and below the physical fixed control support is disjoint from
N_h, so complex u affects solutions but not the tube/receiver metric.

Write the exact saddle equations on the pulled space:
B(w_j,t)=Σ_i Z_ij l_i(t), l_i(w_j)=δ_ij.
Differentiating gives

 B(w_j',t)=-B'(w_j,t)+Σ_i Z_ij' l_i(t)
                              +Σ_i Z_ij l_i'(t),
 l_i(w_j')=-l_i'(w_j).                                   (2.4)

Decompose w_j' into its moment vector a_i=-l_i'(w_j) and its
zero-moment part. Equations (2.1)–(2.3) and the complementary
inverse bound give
||w_j'||_H1≤C[h h^(3/2)+h² h^(7/2)+h^(7/2)]≤Ch^(5/2).
Symmetry of B gives the exact Schur derivative with moving moments:

 Z_ij'=B'(w_i,w_j)-Σ_l Z_lj l_l'(w_i)
                         -Σ_l Z_il l_l'(w_j).            (2.5)

The first term is O(h·h³)=O(h^4); the other two are O(h^(11/2)).
Now differentiate (2.4) a second time. Terms B''w_j have size
h^(5/2); terms B'w_j', Z'l_i', Z l_i'', and the differentiated
moment vector are smaller, using the first derivative just obtained.
Thus w_j'' has H1 norm at most Ch^(5/2), also for mixed derivatives.
Differentiating (2.5) then gives D_β²Z=O(h^4). In particular
the leading real mouth self-energy is not deleted. This proves

 ||D_β Z||+||D_β² Z||≤C h^4, |u|≤c h²/2.                (2.6)

The complex u estimate here is an estimate for coefficients and
solutions on real radius domains. Cauchy's formula in u, on nested
balls of radius proportional to h², additionally gives
||D_u D_β Z||≤C h². The accepted D_u²Z bound is uniform.

Differentiate the ACTUAL six real root equation. With
J_h=D_u Re Z on its root, its inverse is uniformly bounded by affc:

 u_h'=J_h^-1[t_h² A_τ'-D_β Re Z β_τ'].                   (2.7)

All parameters here are the actual τ parameters, not normalized
root increments t_h²s used in exposed-wall problems. The fixed
source functions have bounded β',β'',A',A'' on the interval.
Since t_h²=o(h^4), (2.6) proves u_h'=O(h^4). Differentiate (2.7),
or the root equation, once more. The new terms are D_β²Z(β',β'),
D_βZ β'', 2D_βD_uZ(β',u'), D_u²Z(u',u'), and t_h²A''.
Their sizes, respectively, are O(h^4), O(h^4), O(h^6), O(h^8),
and o(h^4). Thus u_h''=O(h^4). The same branch and all six entries
are retained; no new root is selected at a later τ.

## 3. Weighted parameter estimates with the entire receiver

This section is the new normalized bound. An unweighted full inverse
would lose t_h^-2 and is not used. Keep u in a fixed smaller complex
ball |u|≤c h². Take straight cuts at s_p=Mℓ_p h and
s_p=ℓ_p-Mℓ_p h. These positions are independent of β. Increase
the fixed M so the charts of §1 have pure transverse dilation at
both cuts. For small h the cuts are in the fixed straight collars.
The middle-tube maps preserve s. Put

 B_h=μ/h-C_*, b_p=B_h/(ℓ_p-2Mℓ_p h),
 wgt_p(s)=exp[b_p(s-Mℓ_p h)].                            (3.1)

Both cuts and weights are fixed during β differentiation. Choose
C_* using the compact β box, route curvatures and M. Then
μ/r_p-b_p has a fixed positive lower bound large enough for the
curvature error in be009 §6. We use one common exp(B_h) weight on
the WHOLE receiver: all outer stubs and mouths plus the complete
exterior of C up to the weak sphere.

Here is the extra inhomogeneous receiver fact needed for derivatives.
On the receiver with zero Dirichlet data at its artificial cuts,
the outgoing weak inverse has a norm bounded independently of h,β.
To prove it, extend by zero across the zero-trace cuts. A unit
approximate null sequence has an ambient weak limit supported in
G_C, zero on Γ except possibly at finitely many mouth points.
Cutoffs around each point with Dirichlet energy O(radius) remove
those points from the weak equation, exactly as in the accepted
receiver argument. The limit is a zero-wall outgoing solution on
G_C and hence zero. Compact mass and outgoing-minus-Laplace terms
then vanish. The positive Laplace energy controls the ambient H1
norm, contradicting its normalization. This also proves the bound
uniformly on compact β boxes. No cavity is part of this receiver.

For a receiver field z satisfying an inhomogeneous equation with
functional F and arbitrary cut trace, subtract the zero-cut solution
r=Q_rec F. The difference is a homogeneous receiver solution and
therefore satisfies the accepted sesquilinear coercivity. Boundedness
of the receiver form and ||r||_H1≤C||F|| give, by expanding z=(z-r)+r
and applying 2ab≤ηa²+η^-1b²,

 Re B_rec(z,conj z)≥c||z||_H1(rec)²-C||F||_(H1_0,cuts')². (3.2)

This is the needed extension of homogeneous receiver coercivity.
It is not an assertion that the Helmholtz form is positive on all
receiver test functions.

Let z be a lift or one of its first two pulled β derivatives.
In a tube put Z=wgt z. With physical volume factors included, define
its positive weighted energy by the sum of the axial energy of Z,
the transverse spectral excess above the disk ground eigenvalue,
h^-1||Z||²_L2(tubes), and exp(2B_h)||z||²_H1(rec).
Fixed equivalent pulled-coordinate measures may be used. Denote
the square root by E_h(z). The spectral excess is nonnegative and
contains EVERY higher disk mode. The exact curved metric differs
from diag(1,r_p²,r_p²) by O(h); the fixed deficit in (3.1) absorbs
that perturbation. The proof of be009(6.4), with these fixed cuts,
therefore bounds the weighted real form below by c E_h(z)², apart
from the inhomogeneous receiver term of (3.2) and inlet fluxes.

Two elementary consequences of this definition are

 ||Z||_L2≤C h^(1/2)E_h(z),
 ||∇Z||_L2(tubes)≤C h^(-1/2)E_h(z).                    (3.3)

For the second, separate the disk ground component from its
orthogonal complement. Its transverse energy is μ²/r_p² times its
L2 norm; multiplication of the h^-1 L2 term by h^-1 bounds it.
The full higher-mode energy equals its excess plus that same
ground threshold times its L2 norm. The axial energy is already in
E_h. This proves (3.3) for the entire solution, not a one-mode ansatz.

On the pulled tube, each differentiated form coefficient has size
Ch by §1. Conjugating by the weight replaces a gradient by
∇Z±b_p Z e_s, with |b_p|≤C/h. The derivative forcing therefore
satisfies, for a=1,2,

 |B^(a)(z,wgt² conj t)|
 ≤C[h||∇Z||||∇T||+h|b_p|(||Z||||∇T||+||∇Z||||T||)
                           +h b_p²||Z||||T||+h||Z||||T||]
 ≤C E_h(z)E_h(t).                                       (3.4)

The receiver contribution has constant weight and costs at most
Ch exp(2B_h)||z||_H1(rec)||t||_H1(rec). Formula (3.4) also covers
all metric cross coefficients. This is precisely where O(h) in
C1 is essential: an O(1) coefficient derivative would leave a
factor h^-1 in the ground-channel terms.

The accepted lift energy at the inlet, and (2.4) for its derivatives,
bound their H1 norms on a straight strip of length comparable to r_p
by Ch^(3/2). On rescaling that strip by r_p and dividing field values
by r_p, these norms are bounded. The first two differentiated
equations have uniformly bounded scaled coefficients and forcing
there (the radius map is pure dilation). Interior estimates, also
up to the zero disk side wall on a smaller strip, bound the value
and conormal traces. Thus every full inlet flux pairing occurring
in the differentiated weighted identity is bounded by Ch³:
value scales as h, derivative as 1, and cut area as h². Terms with
differentiated conormal coefficients have the additional Ch factor.
The moment volume forcings are confined to K0, outside these strips.

For order zero the accepted weighted argument gives E_h(w_j)≤Ch^(3/2).
For a derivative z=∂β^a w_j, |a|=1 or 2, the tube/receiver equation
has exact forcing -Σ_(0<b≤a) binom(a,b)B^(b)∂β^(a-b)w_j.
The sum includes all mixed terms and matches across the cuts, since
the pulled charts and their fluxes agree on both sides. On the
receiver its functional norm is at most
Ch Σ_(|c|<|a|)||∂β^c w_j||_H1(rec).
Using (3.2)–(3.4) in its weighted energy identity yields

 E_h(z)²≤C h³+C Σ_(|c|<|a|)E_h(∂β^c w_j)E_h(z)
                         +C h²Σ_(|c|<|a|)E_h(∂β^c w_j)².

Absorb the linear products by 2ab≤ηa²+η^-1b². Induction proves

 E_h(∂β^a w_j)≤C h^(3/2), |a|≤2,
 ||∂β^a w_j||_H1(rec)≤C h^(3/2) exp(-μ/h).              (3.5)

The factor exp(C_*) is a fixed constant. This estimate includes
all receiver interactions and reflected modes. It did not
differentiate the accepted C0 cell limit or claim β holomorphy.

Use the uniform receiver extension across the artificial cuts and
the fixed housing H1→L4 trace bound. All traces on Γ are supported
on caps of total area O(h²). Hölder therefore gives an L1 factor
O(h^(3/2)), and (3.5) gives the bound Ct_h for each pulled trace
derivative through order two. In the exact Poisson observation,
pull back both that trace and the physical area:

 Hhat_h(β,u)(x)=t_h^-1 ∫Γ P_(Ψβ y)(x)
                    Tr(w_j^phys∘Ψβ)(y) J_ΓΨβ(y) dS_y.  (3.6)

Outside the caps the integrand trace is zero. Source derivatives
of the full Y_plus/FF4 kernel are bounded by affc(1.6). Parameter
derivatives of Ψβ and its surface Jacobian are bounded by (1.3)–(1.4).
Differentiating (3.6) twice retains density, moving-cap transport,
and physical-area derivatives and gives

 ||D_β^a Hhat_h(β,u)||_Y_plus≤C, |a|≤2.                 (3.7)

The same proof holds uniformly on the complex u ball: u changes
only the inlet data, already bounded by (2.3). Holomorphy in u is
the accepted fixed-space coefficient holomorphy. Cauchy's formula
in the variable v=u/h² on a fixed smaller complex ball gives
bounded v derivatives of (3.7), including mixed β,v derivatives.
This use of Cauchy does not involve a complex moving radius.

## 4. From a proved normalized C2 bound to the actual C1 transfer

Let H_h^0(β)=Hhat_h(β,0) and let ε0(h) be the uniform C0 error
on a compact β neighborhood slightly larger than the path. Its
convergence to zero follows from be009's complete aperture mass
convergence and affc's separated Y_plus kernel estimate. It is not
a new rate assumption. For a unit coordinate direction e and a
point at fixed positive distance from that neighborhood's boundary,
Taylor's integral formula and (3.7) give, for 0<d<d0,

 ||D_e(H_h^0-H)(β)||≤2ε0(h)/d+C d.                      (4.1)

Here H(β)=Σ_p exp(μ(β_p-β_p(0)))P_y_p r_p^T has bounded second
derivatives on that box. Take d=sqrt(ε0(h)) once it is below d0;
if ε0=0 the functions agree on a neighborhood and their derivatives
agree. There are finitely many coordinates, so

 ||D_β H_h^0-D_β H||≤C sqrt(ε0(h)).                     (4.2)

This interpolation uses the NEW uniform second derivative estimate
(3.7). Uniform C0 approximation and mere fixed-h smoothness would
not imply (4.2).

Define mathcal_H_h(β,v)=Hhat_h(β,h²v), and set
v_root(τ)=u_h(τ)/h². This six-vector is distinct from the
complementary field v_h. The root estimates give
|v_root|≤Ch and |v_root'|≤Ch². Cauchy bounds in v, including the mixed
D_βD_v bound from §3, show
||mathcal_H_h(β,v_root)-H_h^0(β)||≤Ch,
||D_βmathcal_H_h(β,v_root)-D_βH_h^0(β)||≤Ch.
The chain rule, with the actual β'(τ), gives

 δ0≤C(ε0+h), δ1≤C(sqrt(ε0)+h).                         (4.3)

The same proof applies to a finite product of Y_plus and any fixed
spatial C^j conormal norm on the protected neighborhoods T: its
complete off-diagonal source kernels have finite derivatives after
the design is fixed. Constants may deteriorate with n or j. No
common factorial bound or regularity width follows merely from
these separate finite-order estimates.

For the complementary field, differentiate its full equations
instead of a small-background estimate. On the pulled space they are
B(v,t)=L_p(t)-Σ_i b_i l_i(t), l_i(v)=0.
Thus its derivative has moment vector -l_i'(v), and on the
zero-moment space its forcing is -B'(v,t)-Σ_i b_i l_i'(t).
The accepted ||v-V||_H1≤Ch^(3/2) and the smooth fixed V imply
||v||_H1(N_h)≤Ch^(3/2): V is zero inside C, and its part in the
outer mouth balls has volume O(h³). Equations (2.1),(2.2) and the
complementary inverse therefore give

 ||D_β v||_H1≤Ch^(5/2).                                 (4.4)

The original load is fixed; b and all its derivatives still occur
in the full saddle equation, though b' multiplies l and disappears
only when testing on the zero-moment subspace. The complete v is
never discarded. At Γ the fixed V has zero trace and its material
derivative under a tangential Γ map is also zero. Hölder on the
O(h²) caps turns (4.4) into an L1 trace derivative bound Ch^4.
The Jacobian derivative in (3.6) multiplies the accepted Ch³
background trace by Ch; its source transport term costs Ch² times
that trace. Therefore
||D_β(v^phys-V)||_Y_plus≤Ch^4.
The accepted complex-u estimate for v^phys-V is Ch³ in this norm,
so Cauchy's formula gives ||D_u(v^phys-V)||_Y_plus≤Ch. Combining
with the actual u_h'=O(h^4) proves

 b1=sup_τ||(v_h^phys)'||_Y_plus≤Ch^4.                    (4.5)

Finally the full normalized identities, valid at every real τ, are
M_h c_h=bhat_h, M_h=A_τ-ikGhat_h and
U_Dτ=v_h^phys+Hhat_h c_h. Since h is fixed, t_h has no τ derivative.
Differentiating gives exactly the equations in S part 3. Far-field
H²(S²) controls evaluation at -d; hence load derivatives are bounded
by the same column derivative norms. The product rule gives
Ghat_h'=(Fhat_h')*Fhat_h+Fhat_h*Fhat_h'. All nine entries and both
terms are used. In particular no third coefficient is set to zero
for the actual finite-h solution.

The complete source formulas give
||H_τ'||+||A_τ'||+|c_τ'|≤Cs², c_τ=ρ_τc0.
For H' this uses |x'|≤Cs² and the O(s²) size of each changed row.
For ρ' and A' differentiate their exact quotient and interpolation
formulas, whose denominators have a fixed positive bound. The
positive complete Gram gives uniform bounds for M_h^-1 and M_τ^-1.
Subtract the two exact matrix equations and then their derivatives:

 |c_h-c_τ|≤Cδ0,
 |c_h'-c_τ'|≤C(δ1+s²δ0),
 ||R_h'-R_src'||_Y_plus≤b1+C(δ1+s²δ0)=ω1(h).            (4.6)

For example, the Gram derivative difference is bounded by
C(δ1+s²δ0+δ0δ1); the last term is absorbed when δ0≤1. The inverse
difference multiplies c_τ'=O(s²), and the A_τ' term has the same
size. This proves (4.6) with the actual A_τ' and linked original
load; changing A_τ' to zero would describe another physical map.
All quantities on the right now tend to zero by proved estimates.

For completeness the cancellation of physical moment sources survives
this differentiation. The lift forcing is Σ_i Z_ij σ_i and the
complementary forcing is -Σ_i b_i σ_i, with the original σ_i pulled
by the actual T_u and radius coordinates. In U=wα+v their derivative
is (Z'α+Zα'-b')σ+(Zα-b)σ'. Both terms vanish by the differentiated
full three-equation system. No source-coordinate derivative, kernel
component or complementary volume forcing has been suppressed.

## 5. The first surviving source defect is a nonzero dipole

This second expansion is needed for the remainder's Y_plus/X ratio.
An X-only upper bound would not supply that ratio. Put
T(θ,φ)=J(θ)P_Y(θ,φ) f(θ,φ)^T, with values in the full column
Y_plus space. The separated kernels give bounded derivatives of
every fixed order. Write (θbar,φbar)=(θ_*+π,π).
The two far rows have source coordinates
(θbar-s/2,φbar-s/2) and (θbar-3s/2,φbar-s/2).
Their perturbed whole column fields therefore satisfy

 P_y_p0 r_p0^T-P_y_w r_w^T=s³ ∂θT(θbar,φbar)+O(s^4)
                         =s³D1+O(s^4).                 (5.1)

Indeed the unperturbed rows are s²T at those points. Integrating
∂θT over their separation s and Taylor expanding that derivative
at (θbar,φbar) gives s³D1 and an O(s^4) error. The total real row
perturbation is at most s^8 and is smaller. The deleted row here is
coefficient bookkeeping only; it is not a physical channel restored
by this argument.

Let E_τ=H_τ-H0. The raw periodic quadrature error is O(s^4) by the
complete accepted affc calculation. The unchanged feedback row is
O(s^8). Each nearby balancing row has norm O(s²), while x,x' are
O(s²). Therefore the EXACT combination of column formulas gives

 E_τ+(1-τ)E_τ'
 =H_raw-H0-P_y_p0 r_p0^T+P_y_w r_w^T
   +P_y_* (Re ζ_feedback,Im ζ_feedback,0)
   +Σ_(p=±)[x_p+(1-τ)x_p']P_y_p r_p^T
 =-s³D1+O_Y_plus(s^4).                                  (5.2)

The symbol ζ_feedback in (5.2) is the fixed feedback coefficient,
not the logarithmic radius derivative ζ of §1.
There is no derivative of a grid-dependent O(s³) remainder here.
Every differentiated term in (5.2) is an exact finite source term.
Separately H_τ'=P_y_w r_w^T+Σ_± x_±'P_y_± r_±^T
=s²D+O(s³). Differentiating the actual passive quotient gives
ρ_τ'=s²ρ0'[D]+O(s³), hence R_src'=-s²L+O_Y_plus(s³).

The real-smooth map Tsrc(H)=Pg-ρ(H)Hc0 has Tsrc(H0)=0 and
DTsrc(H0)[E]=-E c0-ρ0'[E]Pg. Its second derivative is bounded
on the accepted fixed source neighborhood. Since E_τ,E_τ'=O(s²),
Taylor's integral formula, also applied to its first derivative,
gives

 R_src+(1-τ)R_src'
 =-[E_τ+(1-τ)E_τ']c0
            -ρ0'[E_τ+(1-τ)E_τ']Pg+O_Y_plus(s^4)
 =s³L1+O_Y_plus(s^4).                                   (5.3)

This includes the derivative of the passive factor, the full
original load, and the complete Gram. The constants in (5.1)–(5.3)
are independent of sufficiently large even n; all housing data and
θ_* were chosen before n.

We check L1≠0 in X rather than assuming that an upper remainder
bound is attained. The coefficient of ∂θP_Y in D1c0 is
J(θbar)g(θbar), which is nonzero. If L1 vanished in X, its field
would vanish on the observation annulus and hence in connected
G_C by unique continuation. On each wall patch avoiding ybar,
the point column and its source derivative have zero trace.
Thus ρ0'[D1]g would vanish there, forcing ρ0'[D1]=0 because g is
nonzero analytic. It would follow that D1c0=0 throughout G_C.
Its conormal near ybar is
Jg ∂θ,y K_y|ybar+(Jg)'K_ybar.
The first term has a nonzero directional r^-4 leading singularity:
differentiate the accepted real term 1/(2π dist_Γ(x,y)^3) in the
nonzero tangential direction Y_θ, and approach ybar along that
direction. Its coefficient is nonzero. The derivative of the
O(r^-2) remainder is O(r^-3), as is the entire second term.
They cannot cancel the r^-4 coefficient. This contradiction proves
L1_X=||L1||_X>0. The same argument with a monopole is the accepted
proof that L_X=||L||_X>0. Define L1_+=||L1||_Y_plus, finite and
at least L1_X by restriction of the annulus norm.

## 6. Actual weak compatibility and the ordinary remainder

Fix one selected positive h and the first accepted updated state
a=3/4. The path is a smooth family of complete physical domains.
Let V_a be its complete ambient velocity, including T_u_h'. By
differentiating the original zero Dirichlet trace, the Eulerian
derivative U_Da' has boundary value -q_Da(V_a·ν_a), is homogeneous
in the exterior, and has zero incident derivative. Outgoing
uniqueness therefore gives
R_h'(a)=Obs E_Da^+[q_Da(V_a·ν_a)]. Define the real ordinary control
f_src=(1-a)V_a·ν_a. Then O_a(f_src,0)=(1-a)R_h'(a) exactly.
This is a derivative at the stated current body, not a nonlinear
secant inserted into an old frozen operator.

The actual weak scalar functional in S can be evaluated on the
complete wall ∂D_a for this outgoing field. Green's identity gives
ell_D(E_Da^+(q_Da f_src))
  =Im∫∂D_a q_Da f_src conj(q_Da)=0.
All wall components, zeros of q, and physical area remain. No
division by q, phase profile, or free compatibility assumption is
used. The identity is first for smooth fields and then for weak
traces by continuity of the exact exterior Dirichlet maps.

For the target correction, reconstruct the scalar argument from
accepted 3079f11ab880c409, rather than use N50 as a predecessor.
On ∂B, exterior uniqueness gives
U_Da-U_B=E_B^+T, Q=q_B+Λ_B^+T, and the FF4 map F_B satisfies
F_B T=-F_R. Polarizing the complete flux identity gives
J_B=(Λ_B^+-Λ_B^-)/(2i)=γ F_B*F_B, γ=k/(16π²).
Consequently λ_D=i q_B-2J_B T. With χ_B=i q_B and
m_B=||q_B||²_L²(∂B)>0,

 |d_D-m_B|≤2γ||F_Bχ_B||_L² ||F_R||_L²≤C_d e_a.          (6.1)

The positivity m_B>0 follows since zero Cauchy data for U_B on its
complete wall would contradict its coefficient-one incident plane.
Taking e_a≤m_B/(2C_d) pays d_D≥m_B/2; if C_d=0 this restriction
is vacuous. The outgoing/incoming Green identity gives
ell_D(Z0)=d_D and the actual defect identity is
ell_D(R)=γ||F_R||². Both use the complete FF4 convention.
The Wronskian is conserved between ∂B and the fixed sphere S0,
where the physical fields are defined. Thus, with the exact α of S,

 ell_D(Z_a)=0, ||αZ0||_Y_plus≤C_α e_a²,
 C_α=2γ||Z0||_Y_plus/m_B.                               (6.2)

The observer directly controls the full radiation norm in (6.1);
no inward trace recovery or extension through a new material occurs.

Let ω0(h)=sup_τ||R_h-R_src||_Y_plus, bounded by the accepted E_plus(h).
Equations (4.6), (5.3) and (6.2) give the actual remainder estimate

 ||W_a+s³L1||_Y_plus
 ≤C_src s^4+ω0(h)+(1-a)ω1(h)+C_α e_a².                 (6.3)

This is an estimate of the remainder of one specified real
complete-wall control, not an equivalence with an unknown price.
The accepted path estimate bounds e_a by (33/32)s²L_X and below
by (7/32)s²L_X. All new h conditions are eventual at fixed n.
Select n,h as in the ledger so the right side of (6.3) is at most
s³L1_X/4. It follows that

 (3/4)s³L1_X≤||W_a||_X≤(5/4)s³L1_X,
 ||W_a||_Y_plus≤s³(L1_++L1_X/4),
 ||W_a||_Y_plus/||W_a||_X≤2(1+L1_+/L1_X).              (6.4)

The lower bound is what pays the ratio. The selection also gives
(40/7)s L1_X/L_X≤1/16, so ||W_a||_X≤e_a/16. Exact compatibility
of both terms gives ell_D(W_a)=0. This retains the actual nonzero
remainder instead of setting it to zero after a leading cancellation.

## 7. Complete physical ledger and the limits of this tangent

The real ambient map from the initial body is the radius flow
composed with T_u_h(τ) and T_u_h(0)^-1. Its velocity is the sum
of the transported radius velocity and (∂τT_u_h)∘T_u_h^-1. The
supports are disjoint, but the composition and normal conversion
are still included. Equations (1.3),(2.7) give the ambient velocity
bounds in S part 6, with fixed k conversion factors. Integrating
||DV||≤Ch gives ||DΦ||,||DΦ^-1||≤exp(Ch). For j≥2, if B_j
is a supremum for the jth spatial derivative of Φ, its flow equation
gives the finite recursion

 B_j≤exp(∫||DV||) [B_j(0)+∫Σ_(π partition, |π|≥2)
                      ||D^|π|V|| Π_(Q∈π) B_|Q|].       (7.1)

Initial higher jets are zero for the radius identity map; the fixed
T_u maps add their explicit cutoff/profile jet polynomials. Reverse
time for the inverse map. Integrating the same product-rule bounds
pays the cumulative C^j cost, not only an endpoint displacement.
Every coefficient is finite for the one selected h_*.

Normals and chart transformations have their actual full-wall
bounds. From the complete rounded atlas, each fixed jth derivative
of the normal is at most C_j h_*^-2j, including the junctions.
Thus the product V·ν and multiplication by 1-a give
||f_src||_Cj≤C_j h_*^(2-2j). With A_wall the finite actual wall
area and C_atlas,j its norm-conversion constant,
||f_src||_Hj≤C_atlas,j A_wall^(1/2)Σ_(l≤j)||f_src||_Cl.
These are real, finite complete-wall costs; they need not be small
in high order. A small ambient C1 norm is not silently identified
with a small normal-graph C1 norm at a sharply rounded corner.

The same actual family is that of affc, so its complete geometry
proof applies: radii ≥c_m h_*/k, reach ≥c_m h_*²/k, distance to
the fixed B at least δ, and connected material, full boundary and
own exterior. The ambient charts preserve these conclusions and
the original cavity/channel number; they do not define new bodies.
Partition a parameter interval by its finite integrated C0/C1
velocity until each piece has C0 motion below one quarter of the
complete tubular radius and small C1 map change. Nearest-normal
projection then supplies finitely many regraphs. Differentiate the
inverse/projection identities to charge their finite C^j costs.
This is the same finite regraph mechanism used by the accepted path.

On the protected exposed housing neighborhoods T, both velocities
are identically zero in an open ambient neighborhood. The ordinary
height there is exactly zero, in any prescribed local measuring
width that fits in T. This establishes its local condition (G)
without a global Gevrey claim about the remote rounded walls.
The actual conormal nevertheless changes:
q_h,τ=q_C+∂ν P[Σ_j c_h,j μ_h,j+ν_bg,h] on T.
Its derivative contains c_h', the three differentiated measures,
the background and the transport terms of (3.6). Fixed-order
versions of §§3–4 and the separated conormal kernels bound all
their needed finite derivatives. The actual zero center ξ_τ
satisfies ξ_τ'=-(Dq_h,τ)^-1 ∂τq_h,τ. Higher inverse-chart and
area-density derivatives follow by differentiating q∘q^-1=id and
J·J^-1=1, starting with the accepted positive singular-value and
area margins. All are finite at this design and h. They do not
freeze q, its chart, or its physical area. A later profile's exact
mean transport would be r_τ∘Ψ_τ=(r_a∘Ψ_a)J_a/J_τ, with these
same actual densities; no such phase profile is used here.

This finishes the proposed tangent/remainder theorem. The ordinary
control has a full finite cost ledger and a small actual compatible
remainder with a proved larger-domain ratio. No comparison has been
proved between its remote high-order costs and a prescribed H
allowance. An invocation of an unaccepted local price theorem would
require its reconstruction or acceptance and its own constants at
this current state. A priced tangent is also not a finite nonlinear
step. The accepted finite secants, R24's eligibility question, and
R40's same-order full-family problem retain their separate scopes.
