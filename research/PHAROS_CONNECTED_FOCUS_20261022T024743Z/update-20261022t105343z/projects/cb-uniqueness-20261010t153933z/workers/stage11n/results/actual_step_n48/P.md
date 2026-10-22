# Integrated proof of the actual two-material strong step

execution_backend: PHAROS. stage11n round48. AUTHOR_UNVERIFIED.
All new statements below are internal parts of this one argument.
Accepted premises are cited by fact_id. N47 is not a predecessor.

## 0. Why a fixed positive h is sufficient here

The accepted facts used are 0344a2af43a272ae (the complete exposed
same-body seed), be009316fe50f7a8 (its complete physical construction
and strong observation), 3079f11ab880c409 (the complete finite-body
adjoint/range theorem), 91c17995419db195 (the full fixed-body/profile
phase sequence), and 9c6765dbbdd8695f (the complete weak inverse,
shape differentiation, Green representation and finite regularity).
Fact 710f3a7e2925744b is a comparison: its reference-area L² descent
is not the strong-residual statement proved here.

There is no need in this problem to bound the physical inverse as h
tends to zero. We first choose a single legal positive-h body, then
select smooth profiles and use its finite complete inverse. The
N47 unretuned limiting Schur/endpoint adjoint is consequently not
used. Its specific canonical scalar and target ARE retained.
The target continuation and transport needed from N47 are proved
below, including the analytic source estimate. The finite-h
restricted-control argument is also included. This avoids adopting
an unverified limiting statement as a premise.

Every inner solution space below contains the whole actual fluid,
including all channels, the entire cavity, and all other hidden
fluid. Its zero trace is imposed on the entire actual material wall.
The original three-dimensional cavity kernel has already been paid
by the accepted seed; it is not removed from the actual fixed-h
forward operator. There is no new tuning or incident adjustment.

## 1. Complete outer inverse and the local analytic input

Fix a large sphere S_R enclosing the complete outer deformation
region. For Σ=∂B use
V={u∈H¹(B_R\closure(B)):Tr_Σu=0}.
The outgoing weak form is
A_0[u,v]=∫(∇u·∇conjugate(v)-k²u conjugate(v))
                 -<Λ_R^+Tr_Ru,Tr_Rconjugate(v)>.          (1.1)
The pairing is bilinear before the displayed conjugation. The
full sphere operator is retained.

The bounded inverse and finite boundary estimates are the precise
ones in accepted9c6765dbbdd8695f, Part I §§0–2. Its proof compares
Λ_R^+ with the Laplace multipliers -(l+1)/R, uses their compact
difference, and uses
Im(Λ_R^+)_l=1/[kR²|h_l^(1)(kR)|²]>0
for EVERY spherical harmonic. The nullspace is zero by the full
radiation identity and continuation, and the Fredholm index is zero.
This is a complete outgoing inverse at the preassigned k. It needs
no condition on the interior Dirichlet spectrum. Conjugation supplies
the incoming inverse. Denote the maximum inverse norm by M_ext.

A smooth normal cutoff supported in a fixed collar of Σ extends a
constant displacement t to an ambient map. It is the identity near
S_R and near C. Pulling back to the fixed domain gives coefficients
J_t=det DΦ_t and A_t=J_t DΦ_t^-1 DΦ_t^-T. Their changes in the weak
operator norm are bounded by C_form|t|. For |t|<t_pre with
M_ext C_form t_pre<1/2, both inverses are bounded by 2M_ext.
An H^(1/2) boundary lift therefore gives
||E_t^±f||_H¹(B_R\B_t)≤C_ext||f∘(Id+tN)||_H^(1/2)(Σ).    (1.2)
The exact total-field load is
ℓ_p(v)=<(∂_r-Λ_R^+)p,Tr_Rconjugate(v)>,
which does not depend on t. The physical normals and areas are
N_t(y+tN)=N(y), dS_t=J_t^ΣdS,
J_t^Σ=det(I+tD_ΣN), 1/2≤J_t^Σ≤2.                         (1.3)

Here and below an analytic chart norm A_r is the maximum supremum
norm on a finite compatible family of complex coordinate
neighborhoods of radius r over fixed compact smaller real charts
covering Σ. The atlas and domains are invariant under complex
conjugation. The parallel pullbacks identify the corresponding
spaces for Σ_t. Holomorphic functions on overlapping charts agree
under the analytic coordinate changes. Cauchy's formula bounds all
derivatives on smaller radii by this norm. Products satisfy
||fg||_A_r≤||f||_A_r||g||_A_r, and
f#(z)=conjugate(f(conjugate(z))) preserves the norm.

We use the following precise external estimate.
Martin Costabel, Monique Dauge, Serge Nicaise, Corner Singularities
and Analytic Regularity for Linear Elliptic Systems, Part I: Smooth
domains (2010), Theorem 2.7.1(i), equation (2.68), states the local
finite analytic estimate for a second-order elliptic system with
analytic coefficients and analytic covering boundary operators.
In the Dirichlet specialization, if Ω_i=U_i∩Ω are nested bounded
patches with closure(U_1)⊂U_2 and all original boundary in Ω_2 in an
analytic boundary portion, then, for n≥2,
|u|_H^n(Ω_1)/n!≤A^(n+1){
 ||u||_H¹(Ω_2)+Σ_(j=0)^(n-2)
 [|Lu|_H^j(Ω_2)+||Du||_H^(j+3/2)(Γ_2)]/j!}.             (1.4)
Here D is the order-zero boundary trace; the general theorem also
has the order-one boundary term ||Tu||_H^(j+1/2).
The symbols |·| are top-order Sobolev seminorms. Definition2.2.31
defines covering by invertibility on decaying tangent half-space
solutions. Remark2.6.8, with Propositions2.6.6–2.6.7 and their proofs,
gives dependence on the local H² constant, chart size, inverse
normal principal coefficient, and analytic coefficient majorants.
This is the exact primary source used; related arXiv:1002.1772v3,
Proposition2.1, is not substituted for this variable-coefficient
statement.

For -Δ-k² with Dirichlet trace, the tangent decaying mode at
nonzero tangential frequency is c exp(-|ξ'|s); its boundary trace is
c. Thus the covering condition holds. On the fixed analytic charts
of the parallel tori, the coefficients and their analytic
majorants are uniform for |t|<t_pre. Finite H² estimates follow
from the fixed weak inverse and the tangential difference-quotient
estimates of accepted9c; the normal equation recovers the last
two normal derivatives. The outgoing sphere condition is used
for (1.2), not as a local analytic boundary condition.

For boundary data holomorphic with norm H on A_r, Cauchy estimates
give, on smaller charts,
||f||_H^(j+3/2)≤C H K_r^(j+2)(j+2)!.
Insert this and (1.2) into (1.4), then use two additional derivatives
and Sobolev embedding. Enlarging the exponential constant absorbs
the finite polynomial factors. We obtain
sup|∂^α E_t^±f|≤C_r H L_r^|α| |α|!.                      (1.5)
The constants are uniform in t and linear in H. Applying the same
estimate to the normal derivative gives an A_(r') bound for
Λ_t^±f on a smaller fixed radius r'>0.

Taylor series at the complete wall extend the fields through it by
a fixed positive radius. Choose a finite system of nested wall
boxes so that overlaps used to glue them contain real fluid
subsets. On those subsets the extensions are the same actual
solution. Analytic uniqueness glues them; the equation extends as
well. Smaller ordinary balls with real centers in this two-sided
collar have factorial bounds. The series on complex balls converge
normally since
Σ_(|α|=n)|∂^αu(x)(z-x)^α/α!|
 ≤C H(3L max_i|z_i-x_i|)^n.
Their convex overlaps contain real points, so a smaller complete
ambient complex tube is covered by one holomorphic solution.
These arguments construct an extension and a bound, not just a
formal boundary jet.

For later far-field estimates use the full sphere representation
F_w(ζ)=∫_(S_R)[w(y)∂_(n_y)e^(-ikζ·y)
                              -e^(-ikζ·y)∂_(n_y)w(y)]dS. (1.6)
The coefficient is precisely FF4. The kernel and its finite
derivatives are bounded on Q_v by constants involving exp(kRv)
and sqrt(1+2v²). The complete Cauchy data on S_R are controlled
by the full inverse and fixed interior estimates. Thus all
analytic lift bounds also hold for the full complex FF4 norm.

## 2. Canonical preparation, target continuation, and density error

Choose a_o>0 inside the normal tube and with 8a_o<δ/8. The accepted
seed error U_(D_h)-W is already holomorphic on O_η and homogeneous
on this whole collar. Fixed complex chart composition and Cauchy
bounds control its analytic traces and the finite derivatives used
below. After the finite radius choices in this section, choose one
C_seed so their norms are bounded by
e=C_seed(Q_des+E_des(h)).
This constant uses only the original outer data, never the design.

Set q_B=∂_NU_B|Σ,
β_B=Im(conjugate(q_B)Λ_B^-q_B),
p_q=k||F_(E_B^+q_B)||²_L²(S²)/(16π²).
The function q_B is not identically zero. Otherwise U_B would have
zero Cauchy data on the whole wall, its zero extension through a
patch would solve Helmholtz, and continuation would contradict
U_B=p+O(1/|x|) at infinity. The outgoing field E_B^+q_B is therefore
nonzero; the full Rellich implication gives p_q>0.
Bilinear transpose symmetry and incoming conjugation give
∫_Σβ_B=-p_q.                                             (2.1)
This uses the complete flux identity, in exactly the normalization
of accepted3079f11ab880c409, equations (9) and (13).

The actual field W satisfies W|Σ=0. In fixed smaller analytic
chart radii, Taylor expansion of W and the seed estimate give
hat T=tq_B+O(e+t²), hat Q=q_B+O(e+t).                      (2.2)
Here hats mean pullback from Σ_t to Σ; O denotes a bound in the
specified common analytic norm, with a fixed outer constant.

The incoming field v^-=E_B^-q_B has the continuation supplied by
§1. On Σ_t its trace is q_B+O(t). Consequently
E_t^-T-tv^-
is the full incoming solution whose boundary datum is O(e+t²).
Its analytic lifting and normal derivative bounds prove
hat(Λ_t^-T)=tΛ_B^-q_B+O(e+t²).                            (2.3)
The outgoing version gives the corresponding complete far-field
estimate. No frozen DtN is used for the moving wall.

Products, the Schwarz conjugation operation in A_r, and (1.3)
now yield, on a smaller fixed analytic radius ρ>0,
||hat Δ-tβ_B||_A_ρ≤C_Δ(e+t²),
|∫_(Σ_t)Δ+t p_q|≤C_Δ(e+t²),
||hat Δ||_A_ρ≤C_1(e+t), Π≤C_2(e+t)².                    (2.4)
The radius ρ is selected independently of t, the design and h.

Let c_elig≤min{1,p_q/(4C_Δ)}, and impose t≤p_q/(4C_Δ).
For e≤c_elig t, (2.4) gives
∫_(Σ_t)Δ≤-p_qt/2,
∫_(Σ_t)Δ²≥p_q²t²/[8 area(Σ)].                           (2.5)
Therefore σ in (S1) is a real analytic function on the WHOLE torus,
with
∫_(Σ_t)σΔ=Π,
||hat σ||_A_ρ≤8 area(Σ) C_2 C_1(e+t)³/(p_q²t²)
                                                    ≤C_σt. (2.6)
Its denominator is a positive real scalar, not a spatial analytic
function; division introduces no complex spatial poles.

Only a finite number of analytic losses has occurred: seed traces,
the incoming solve, the products defining Δ and σ, and the outgoing
lifts of T and Qσ. Use §1 for those final lifts and take b>0 small
enough that all of them extend through |u|<4b, uniformly for
0≤t≤min(t_pre,b/4). Choose τ_B>0 so they extend boundedly to a
neighborhood of the closed τ_B tube of |u|≤2b. All choices precede
the design. One can take b<a_o/16 and reduce it further as needed.
The bound for a complete lift is linear in its analytic datum.

The field identity
U_(B_t)-U_D=E_t^+(-T)
holds on G_(B_t) by actual exterior uniqueness: the two incident
planes cancel. Thus
Z=(U_(B_t)-W)-(U_D-W)-E_t^+(Qσ),
U_(B_t)-W=E_t^+(-W|Σ_t).                                 (2.7)
All terms have just been continued, with their actual exterior
identifications. The target therefore has a single homogeneous
outgoing continuation through |u|<2b and to the chosen complex
tube. The deeper torus S_t={u=t-3a}, a=b/32, is inside this region,
with a positive margin on its inward side. The union of this
complete annular continuation and the original exterior is all
G_(B_(S_t)), where B_(S_t) is the solid torus bounded by S_t.
This verifies the entire target domain needed for density.

The real output K_47 and its fourfold complex tube lie in |u|<b
and in O_η, since t≤b/4, a=b/32 and
4τ_47≤min{a,η,τ_B}/16. Cauchy estimates and (1.6) consequently give
||R||_47+||Z||_47≤C_R t                                  (2.8)
under e≤c_elig t.

Now retain the ACTUAL outer conormal q_o. From the second equality
in (2.7), its continued correction to W has analytic size O(t).
Taking a normal derivative of that continuation gives
hat q_o=q_B+O(t) on a further fixed radius ρ_M>0. Choose ρ_M
smaller than the already fixed radius ρ for σ. Together with (2.2),
||hat Q-hat q_o||_A_ρ_M≤C_q(e+t)≤2C_qt.                 (2.9)
The radius ρ_M depends only on the preceding outer continuation.
Restricting σ to it preserves the bound C_σt. We do not claim that
a new outgoing lift from this radius reaches the whole old O_47.

The true outer derivative will be -E_t^+(q_oσ), so its discrepancy
from the canonical Q-density is
M=E_t^+((Q-q_o)σ).
The analytic product estimate, (2.6), (2.9), and §1's complete
outgoing lift give fixed L_M,τ_M>0 and C_mis<∞ such that
Σ_(|α|≤m)sup_(dist(z,{|u-t|≤L_M})<τ_M)|∂^αM(z)|
                   +sup_(ζ∈Q_v)|F_M(ζ)|≤C_mis t².       (2.10)
The continued solution exists on a larger domain than this tube,
so the derivative bounds follow from positive Cauchy reserves.
These constants are independent of design and h. Section 3 takes
the minimum with these two new widths BEFORE defining O_out.
This is a full collar and complex-FF4 estimate with a stated
radius, not pointwise replacement of q_o by Q.

## 3. Actual nonconstant outer fields on one common positive collar

The continuation of the old target alone says nothing about the
field after changing the outer material. We prove the additional
analytic-family estimate now.

Use profiles s on Σ_t whose pullbacks belong to the unit ball of
the final A_ρ space, real on the real wall. The profiles σ above
will belong to this ball after imposing C_σt≤1. In fixed normal
coordinates near Σ_t define
Φ_(z,s)(x+rN_t(x))=x+[r+zχ(r)s(x)]N_t(x),                 (3.1)
with a smooth real cutoff χ equal to one on a smaller complete
normal collar, and with compact support separated from C and S_R.
The parameter z is complex for estimates; only real z gives
physical materials. The extension is bounded C¹→W^(1,∞), uniformly
over the stated analytic profile ball and over 0≤t≤t_pre after
one reduction of t_pre.

On the fixed real reference exterior B_R\B_t use the complete
weak space with zero trace on Σ_t. The coefficient functions are
J_z=det DΦ_(z,s), A_z=J_z DΦ_(z,s)^-1 DΦ_(z,s)^-T.
The transpose in the complex extension is not Hermitian.
They are holomorphic in z, and
||A(z)-A(0)||_(V→V')≤C_A|z|
on a fixed disk, with a uniform C_A. The full load is still ℓ_p
from §1, since the map is the identity near S_R. Choose z_*>0 so
2M_ext C_A(2z_*)<1/2 and so the chart and geometric safety bounds
hold for |z|<2z_*. The complete inverse is then given by a Neumann
series and is bounded uniformly in H¹. Its solution u_z is
holomorphic in z as an H¹ function, for each fixed s.

Near the complete wall the cutoff equals one. The coefficients
there are analytic in the spatial variables, with one factorial
majorant for all |z|≤2z_* and all profiles in the unit A_ρ ball.
Their finite derivatives are uniformly controlled on smaller
charts by Cauchy estimates. Uniform local H² estimates follow
by perturbing the fixed estimates in §1 and absorbing the
small leading-coefficient change. The normal principal coefficient
stays invertible. The Dirichlet covering condition persists:
the two normal roots of the scalar tangent symbol are separated
on the unit tangential cotangent sphere at z=0; a sufficiently
small uniform coefficient change leaves one decaying root,
whose trace is nonzero. This checks Definition2.2.31 even for
the small complex coefficient family. The matrices have analytic
complex entries, which is allowed in the system estimate (1.4).

Apply (1.4) with zero Dirichlet trace and homogeneous equation
to the pulled-back total field. We obtain factorial spatial
bounds with constants independent of s,z,t. They extend u_z
through the whole reference wall by one positive width.
Dependence on z remains holomorphic in each finite spatial
derivative: Cauchy integrals for u_z hold in H¹, uniform higher
Sobolev bounds permit the same identities distributionally
and then pointwise, and the normally convergent spatial Taylor
series preserves them. Thus these local extensions are jointly
holomorphic in z and complex spatial coordinates.

On the region where χ=1, (3.1) is itself an analytic coordinate
map. Its complex local inverses exist on smaller fixed boxes,
uniformly in s,z,t, by the uniform nonzero Jacobian and Cauchy
bounds. Composing the extended pulled-back field with this inverse
gives an Eulerian field in the original physical coordinates.
For real z on a real exterior open subset this is the actual
U_(B_(t,zs)). Overlap identities hold there. Identity first in
the spatial variables and then in z makes the entire compatible
atlas single-valued. The same identity argument shows that the
Eulerian extension solves the ORIGINAL constant-coefficient
Helmholtz equation throughout its common domain.

Consequently there are L_step,τ_step>0 such that, uniformly in the
stated family, the physical continuation contains the closed
real collar |u-t|≤L_step and its τ_step complex tube. Choose these
with a positive reserve for every chart inverse and gluing
overlap; the fields are bounded on a slightly larger domain.
Set L_s=min{L_step,L_M} and τ_s=min{τ_step,τ_M}.
Choose a_out,η_ph,τ_out exactly as in (S3), after this construction and before
t, the design or h is fixed. Their fourfold margins fit in this
family domain and inside O_47. This is the single new output
collar; it will remain unchanged.

The outer-sphere trace and normal trace are holomorphic in z and
uniformly bounded, by the complete weak inverse, the outgoing
sphere condition and interior estimates in a fixed sphere collar.
Formula (1.6) gives the same assertion for every ζ∈Q_v.
Therefore
z↦U_(B_(t,zs))-U_(B_t)
is a bounded holomorphic map into the field-and-FF4 Banach space
defined by ||·||_out. The spatial derivative part is controlled
on O_out by the reserved complex margins. Cauchy's estimate in
the parameter disk gives, for real |z|≤z_*/2,
||U_(B_(t,zs))-U_(B_t)-z w_s||_out≤C_out z²,              (3.2)
with a finite outer C_out independent of design and h.

To identify w_s, differentiate the exact zero boundary condition:
its Eulerian trace on Σ_t is -s q_o. Outside a fixed sphere it
is outgoing, and the original incident plane has derivative zero.
The full uniqueness from §1 therefore gives
w_s=-E_t^+(q_o s).                                       (3.3)
The equality extends to O_out by analytic identity. In particular
for s=σ, (3.2) is an estimate for the complete ACTUAL updated
outer field, on a domain fixed before the step. It does not follow
merely from approximation of Z.

## 4. A lower bound for R and the noncircular choice of parameters

Let q_max=max_Σ|q_B|>0, and choose y_0 attaining it.
Equation (2.2) has a fixed constant C_T so
|T(y_0+tN(y_0))-tq_B(y_0)|≤C_T(e+t²).
Decrease c_elig to at most q_max/(4C_T), and require
t≤q_max/(4C_T). Then e≤c_elig t implies
|T(y_0+tN(y_0))|≥q_max t/2.                              (4.1)
The point lies on Σ_t, hence in K_out, and the actual U_(B_t)
vanishes there. Put c_L=q_max/2. The continued residual is the
actual residual at this point, so
||R||_out≥|R(y_0+tN)|=|T(y_0+tN)|≥c_Lt.                  (4.2)
This estimate contains no design-dependent constant.

Now take t_0 to satisfy every preceding outer smallness restriction
and also
t_0≤1/C_σ, t_0≤c_L/(8C_mis).
If C_mis=0 the latter restriction is omitted. All constants in
these inequalities were constructed from outer data and the
predeclared radii before the design. The output domain is inside
the tube in (2.10), which gives
||M||_out≤C_mis t²≤c_Lt/8≤||R||_out/8.                   (4.3)

Fix t∈(0,t_0]. The arbitrary-accuracy quantifier of accepted0344
supplies one final exposed finite design with
C_seed Q_des<c_elig t/2. Freeze this final design. Its accepted
E_des(h) tends to zero, so choose one h>0 satisfying the other
half of the error budget and all of its geometric and zero
thresholds. The accepted source matrix, all channels and all
three modes determine its original u_h. They are now frozen.
This order makes (4.2) and (4.3) honest comparisons with an
actual, nonzero residual; no choice of physical damping has
yet been made.


## 5. The actual finite-h adjoint on the deeper surface

The complete shell Ω_S=B_(S_t)\closure(D) is connected. Indeed a
monotone change of the minor-radius coordinate maps the original B
to B_(S_t), is the identity on C, and extends to an ambient
diffeomorphism. The change t-3a is smaller than a fixed fraction of
δ. A smooth interpolation with derivative bounded below by 1/2
can therefore be made entirely outside C. It fixes D, and carries
the accepted connected shell B\closure(D) onto Ω_S.

After h has been fixed, accepted0344 supplies an actual transverse
zero of q_D on an exposed disk whose larger neighborhood misses
every mouth and tuning support. Restrict its inverse-function
coordinate (Re q_D,Im q_D) to a disk about that zero. Choose the
nested radial annuli of accepted91c17995419db195 inside this disk,
and choose nonempty P compactly contained in the middle annulus.
All these are on the same actual wall. This selection may depend
on the already frozen h. The task does not require preserving a
profile price as h changes. The canonical outer target is unchanged.

Let q=q_D, and consider real f,r supported in P, ∫r dS=0. Set
a(f,r)=-qf+i r/(4conjugate(q)),
K_S(f,r)=Tr_(S_t)E_D^+a(f,r).                             (5.1)
The factor 1/4 is the physical normalization of accepted N37;
rescaling the real mean-zero variable does not alter its range.
All area integrals here are induced physical area on ∂D.

We spell out the supported-control restriction of accepted A36,
fact3079f11ab880c409. In its statement ordinary profiles can live
on the whole wall, whereas here they must miss the six knobs.
For λ∈H^(-1/2)(S_t;C), let v_λ be the complete incoming source
solution on G_D with
(Δ+k²)v_λ=-λδ_(S_t), v_λ|∂D=0,
[v_λ]=0, [∂_(N_S)v_λ]_(out-in)=-λ.
This is the actual full inverse and source problem in that fact.
Its conormal a_λ on ∂D is smooth, since S_t is separated from ∂D.
The complete bilinear Green identity, whose outer
outgoing/outgoing Wronskian is zero after conjugating the incoming
adjoint, gives
Re<Tr_(S_t)E_D^+a,conjugate(λ)>
 =Re∫_(∂D)a conjugate(a_λ).                              (5.2)
Inserting (5.1) gives
-∫_P f Re(q conjugate(a_λ))
                     +(1/4)∫_P r Im(a_λ/q).             (5.3)

If λ annihilates these supported controls, arbitrary real f on P
give Re(a_λ/q)=0 on P. For the phase term choose one real
ψ∈C∞_c(P) of integral one and test
r=φ-(∫φ)ψ for every real φ∈C∞_c(P).
It follows that Im(a_λ/q)=c is one real constant on P. Hence
a_λ=icq there. Both Dirichlet traces of v_λ and icU_D vanish there.
Their difference has zero Cauchy data on a smaller patch. Its zero
extension through that patch has no distributional surface source;
interior Helmholtz analyticity and continuation on the complete
connected Ω_S give v_λ=icU_D throughout Ω_S.

Put T_S=U_D|S_t, Q_S=∂_(N_S)U_D|S_t and
λ_S=i(Q_S-Λ_S^-T_S).
The exterior part of v_λ is icE_S^-T_S. Its actual derivative
jump is -λ, so λ=cλ_S. Conversely the field equal to icU_D in
Ω_S and icE_S^-T_S outside S_t has this jump and zero trace on
the complete ∂D. It is exactly the incoming adjoint, and (5.3)
vanishes because ∫r=0. Thus
Ann_R Ran K_S=R λ_S.                                    (5.4)
The density λ_S is nonzero: if it vanished, U_D and E_S^-T_S
would have identical Cauchy data on S_t and hence agree on the
whole exterior, contradicting p+O(1/|x|)=O(1/|x|) at infinity.
No use of ordinary controls outside P was made.

Every continuous real functional on H^(1/2)(S_t;C) is represented
by a density in H^(-1/2) with the pairing in (5.2). Real Hilbert
space separation therefore gives
closure Ran K_S={z:Re<z,conjugate(λ_S)>=0}.                (5.5)
This is a closure assertion with a finite-h operator, not a price
bound. The full actual source, every conormal zero and all fluid
components connected through the channels remain in (5.2)–(5.5).

## 6. Canonical compatibility, full observation, and finite profiles

Integrate the imaginary part of the Helmholtz energy of U_D over
the ENTIRE B_t\closure(D). The trace on the full inner material
boundary is zero; the real volume coefficients contribute no
imaginary term. Consequently
Im∫_(Σ_t)conjugate(T)Q=0.                                (6.1)
For λ_t=i(Q-Λ_t^-T) and
ell_t(z)=Re∫_(Σ_t)z conjugate(λ_t), the full reciprocity and
radiation identities of accepted A36 give
ell_t(T)=-Π, ell_t(Qσ)=∫_(Σ_t)σΔ=Π.                      (6.2)
These signs also follow directly from
conjugate(λ_t)=-i conjugate(Q)+iΛ_t^+conjugate(T).
Since Z|Σ_t=-T-Qσ, ell_t(Z|Σ_t)=0.

The original-plane work is explicit:
Q=q_o+Λ_t^+T,
q_o=∂_(N_t)p-Λ_t^+(p|Σ_t),
Im∫_(Σ_t)conjugate(T)q_o=-Π.                             (6.3)
This is the actual original p, and q_o is the actual outer
conormal. It has not been replaced by a free incoming coefficient.

For any complete enclosing surface L in the proved continuation
region define T_L=U_D|L, Q_L=∂_(N_L)U_D|L and
λ_L=i(Q_L-Λ_L^-T_L).
For an outgoing homogeneous Z on its entire exterior,
transpose reciprocity gives
Re∫_L Z conjugate(λ_L)
 =-Im∫_L[(∂_(N_L)Z)conjugate(U_D)
                                -Z∂_(N_L)conjugate(U_D)]. (6.4)
Apply Green's identity to Z and conjugate(U_D) on the complete
annulus between S_t and Σ_t. Both fields are homogeneous on that
annulus by §2, and neither has a source jump at either surface.
The volume integrand
(ΔZ)conjugate(U_D)-ZΔconjugate(U_D)
is zero. The outward normals of the annulus are N_t and -N_S.
Thus the right side of (6.4) is equal at the two surfaces, and
Re∫_(S_t)Z conjugate(λ_S)=0.                             (6.5)
Writing U_D=p+s_D splits the integrand in (6.4) into
(∂NZ)bar p-Z∂Nbar p and
(∂NZ)bar s_D-Z∂Nbar s_D.
Both contributions are retained with both boundary signs. Each
transports because its two fields solve Helmholtz in this annulus.
No unit-plane contribution has been declared outgoing or deleted.

We now upgrade this actual trace compatibility to the declared
full output norm using separation. Points of K_out have
u∈[t-a_out/2,t+a_out/2]. Points of S_t have u=t-3a.
The minor-radius function is 1-Lipschitz in this tube, so their
real separation is
d_S≥3a-a_out/2>0.
For z∈O_out and y∈S_t,
Re((z-y)·(z-y))≥(d_S-τ_out)²-τ_out²
                         =d_S²-2d_Sτ_out>d_S²/2.        (6.6)
This pays the complex source separation explicitly.

Let Φ_k(z-y)=exp(ik sqrt((z-y)·(z-y)))/
[4π sqrt((z-y)·(z-y))] with the positive-real branch.
The full exterior Poisson kernel of B_(S_t) is
P_y^S(z)=∂_(N_S,y)Φ_k(z-y)
                       -Λ_S^+[Φ_k(z-·)|S_t](y).          (6.7)
This is the complete Green/Poisson representation of accepted9c
and be009, not an inverse of a possibly resonant single-layer
trace. The fixed complete inverse and finite regularity bound
every required source Sobolev norm of (6.7). Bounded complex-linear
maps preserve its holomorphy in z. The kernel for F_(E_S^+z)
on Q_v is given by the entire sphere formula (1.6).
In particular the number
C_obs=1+Σ_(|α|≤m)sup_(z∈O_out)
          ||∂_z^αP_.^S(z)||_H^(-1/2)(S_t)
       +sup_(ζ∈Q_v)||F_(P_.^S)(ζ)||_H^(-1/2)(S_t)         (6.8)
is finite, and
||E_S^+z||_out≤C_obs||z||_H^(1/2)(S_t).                   (6.9)
The positive margin in (6.6) also gives a holomorphic neighborhood
of the observation set, as needed for its derivatives.

The complete fields Z and E_D^+a both are homogeneous and
outgoing on G_(B_(S_t)), so they are the outgoing solutions
of their S_t traces by uniqueness. By (6.5) and (5.5), choose
ONE real smooth pair f,r supported in P with ∫r dS=0 such that
||K_S(f,r)-Z|S_t||_H^(1/2)
                             <c_L t/(16C_obs).
Then
||E_D^+a(f,r)-Z||_out<c_Lt/16≤||R||_out/16.               (6.10)
This is stronger than (S6). All their C^j norms are finite.
No estimate comparing their size with t or with design accuracy
is claimed or needed. They are selected only once, and are
frozen before any carrier frequency.

Notice that P was chosen inside an actual q-coordinate annulus
AFTER the positive h was frozen. This permits direct application
of the literal N37 statement. We do not assert that these profiles
are the h-independent profiles of the unverified N47 limiting
selection. This change concerns which permitted controls are
chosen, not the actual outer scalar, target, physical family,
six knobs, or observation domain.

## 7. Full fixed-body phase sequence and the ordinary mixed terms

Use the actual q-coordinate annuli just selected. They are strictly
inside the protected exposed disk and miss every mouth, route and
tuning support. On them q=q_D has a positive lower bound.
The physical area is the one on ∂D, equal there to the exposed
housing area. In q-polar coordinates it has its actual smooth
density μ(R,ϑ)R dR dϑ; ∫r dS=0 is the condition required by
accepted91c17995419db195. It is not an unweighted coordinate mean.

Here is its precise scope being used. On this fixed body and
annulus, N37 constructs positive tensors K_r^± and a finite
phase/amplitude list so that
K_r^±=Σ_l(a_l^±)²|∇φ_l|^-1(I-e_l⊗e_l),
div_(∂D)(K_r^±J)=±r, J=Im(conjugate(q)∇q),
e_l=∇φ_l/|∇φ_l|.
All individual and mixed phases φ_l±φ_j are noncritical on
their appropriate supports. Both signs use the original q.
The graph H_N^± and its TOTAL compensator G_N^± are exactly
(S7), with the complete outgoing Λ_D. These are real.
Its calculation includes every pair of carriers in G_N and
in the quadratic response. In particular its local identity
for the compensated second derivative Z_N is
Z_N|∂D=2i H_N Im(conjugate(q)Λ_D(q H_N))/conjugate(q),
and its full averaging/observation conclusion is
||N Z_N^±∓(i/2)E_D^+(r/conjugate(q))||_Xph≤C_r/N.         (7.1)
This is the accepted REPAIRED N37 proof, §§6a–6e and 7:
its exact affine phases in the q chart, explicit C8 test
budget and complete observation kernels pay (7.1). The
older rejected calculus appeal is not a premise here.
The two factors 1/2 from skew transposition and real cosine
averaging are retained. Dividing the physical t_N² Z_N/2 by
θ_N=t_N²/N gives the required i/4, not i/2 or i.

We check the observation space rather than assume that N37's
norm is interchangeable with (S4). Choose a complete outward
normal offset Γ'_D of ∂D, at a positive distance smaller than
its fixed tubular radius, smaller than δ/16, and enclosing
every small inner graph. This is possible because h>0 is fixed.
It lies strictly inside B_t. The whole K_47 is at distance
greater than δ/2 from it. By η_ph≤δ/128, the full outgoing
representation from Γ'_D has its positive-real square-root
branch on a neighborhood of
{x+iy:x∈K_47, |y|≤2η_ph}.
Its kernels are smooth in the entire real source variable and
holomorphic in observation, and all required source derivatives
are bounded. The full fixed inverse and (1.6) give the same
bounds for Q_v. This is exactly the fixed-body complete norm
in N37. No real or complex angular direction has been dropped.

There is a fixed C_emb<∞ such that
||w||_out≤C_emb||w||_Xph                                  (7.2)
for every consistently represented outgoing field here.
Indeed at z∈O_out a coordinate polydisk of radius
r_c=min{a/(64sqrt(3)),η_ph/(8sqrt(3))}
has real parts in K_47 and imaginary parts of norm <η_ph.
The inequalities a_out≤a/8 and τ_out≤min(a_out/128,η_ph/64)
give these positive reserves. Cauchy's formula bounds each
∂^αw by α!r_c^-|α| times the Xph field supremum. Add the
finitely many derivatives and the identical far-field term.

N37 now supplies, with m_N,t_N,θ_N as in (S8),
m_N>0, m_N=O_L(N^-L) for every fixed L,
x_N:=t_N H_N^++(t_N²/2)G_N^+,
||x_N||_C^j≤C_(j,r)[t_N N^j+t_N²N^(j+3)]→0,
||[U_(D_(x_N))-U_D]/θ_N
               -(i/4)E_D^+(r/conjugate(q))||_Xph
              ≤C_r/N+t_N+C_r t_NN^6→0.                  (7.3)
Every constant is for this actual fixed D, r, annulus and
observer. There is no lower decay rate or monotonicity
assumption on m_N. Its positivity follows from the nonzero
carrier and the complete far-field injectivity, exactly as
in the accepted fact. This remains true at r=0: the positive
baseline circulation tensor is retained, so the carrier is
nonzero even though its normalized phase response is zero.

We must still justify adding θ_N f to the same physical wall.
This is not obtained by adding two independently solved fields.
For a small real C¹ graph ρ over the fixed ∂D, extend it by a
normal cutoff inside Γ'_D and away from S_R. On the COMPLETE
fixed space
V_D={u∈H¹(B_R\closure(D)):Tr_(∂D)u=0}
the pulled coefficients are
J_ρ=det DΨ_ρ, A_ρ=J_ρ DΨ_ρ^-1 DΨ_ρ^-T,
and the equation is
A_D(ρ)u_ρ=ℓ_p.                                          (7.4)
The outgoing sphere operator and the entire original load
ℓ_p are unchanged. In particular this space is not a cavity
complement or a three-mode quotient; all actual fluid is used.

The fixed inverse exists by accepted9c. Since
||A_D(ρ)-A_D(0)||≤C_D||ρ||_C¹,
a Neumann series gives a holomorphic inverse on a complex
C¹ ball of some radius b_D>0. The radius and inverse norm may
be arbitrarily costly as h decreases, but they are finite
after the choices in §4. The fixed complete representation
from Γ'_D and (1.6) make
O_D(ρ)=U_(D_ρ)-U_D
a holomorphic map from this ball to Xph. Consequently on a
smaller ball it has a finite second derivative bound M_2:
||D²O_D(ρ)[v,w]||_Xph≤M_2||v||_C¹||w||_C¹.              (7.5)
This is the same full finite-body forward construction
carried in accepted N37, proof §4, with the observation
domain checked above.

The actual shape derivative is
DO_D(0)f=-E_D^+(qf),                                    (7.6)
by differentiating the exact zero trace in (7.4) and using
the complete outgoing uniqueness; the plane load is fixed.
For large N the entire segment x_N+sθ_N f, 0≤s≤1, lies in
the smaller ball. The fundamental theorem of calculus and
(7.5) give the explicit mixed estimate
||O_D(x_N+θ_N f)-O_D(x_N)-θ_N DO_D(0)f||_Xph
 ≤M_2θ_N||f||_C¹(||x_N||_C¹+θ_N||f||_C¹).               (7.7)
This includes all ordinary–carrier cross terms, all
ordinary–compensator terms, and all their higher nonlinear
interactions. Their normalized bound tends to zero because
f is already fixed and ||x_N||_C¹→0.
The separate pure-carrier mixed terms are the full ones
already included in (7.3), not discarded by (7.7).

Combining (7.2), (7.3), (7.6) and (7.7), for the SINGLE graph
ρ_N=x_N+θ_N f we have
U_(D'_N)-U_D=θ_N A+e_(D,N),
A=E_D^+[-qf+i r/(4conjugate(q))],
||e_(D,N)||_out/θ_N
 ≤C_emb{C_r/N+t_N+C_r t_NN^6
       +M_2||f||_C¹(||x_N||_C¹+θ_N||f||_C¹)}→0.         (7.8)
Every compensator quotient uses the CURRENT base conormal
q_D of the fixed actual body; no limiting q or conormal of
a retuned map is used. The exact supported physical mean
and factor 1/4 have both been retained.

## 8. Two actual legal materials and the strong contraction

The full graph ρ_N tends to zero in every fixed C^j by (7.3).
It is supported entirely in the exposed annulus, hence is
identically zero at every original tuning support and every
mouth. For large N it lies inside the fixed inner geometric
and inverse neighborhoods. The outer graph θ_Nσ tends to
zero in each fixed C^j and lies inside the family in §3.

Choose the inner graph extension inside a collar of width
less than min{reach(∂D)/4,δ/16}; choose the outer extension
in a collar of width less than δ/16. These collars are
disjoint. For large N their displacements are each below
δ/8 and their Jacobians have positive lower bounds.
Their composition is a single smooth ambient diffeomorphism
which maps the original nested pair (D,B_t) to (D'_N,B'_N).
Material connectedness, connected entire boundary,
one-sided smooth embedding, own-exterior connectedness and
connectedness of the entire shell are all preserved.
The initial gap is at least δ; subtracting the two
displacement bounds gives a boundary distance at least
3δ/4, in particular the claimed δ/2. Strict nesting and
distinctness follow.

Both materials actually change. Since (4.1) makes T nonzero,
Π>0 by complete outgoing injectivity. Equations (2.5)–(2.6)
then make σ nonzero, so θ_Nσ is nonzero. N37 also gives
||H_N^+||_L²≥c_r>0 for large N.
The compensator correction has L² norm at most C_r t_N²N³,
which is o(t_N), and θ_N||f||_L²/t_N
=(t_N/N)||f||_L²→0.
Therefore ||ρ_N||_L²≥(c_r/2)t_N>0 for all sufficiently
large N. This includes the neutral r=0 case.

The continuation of the complete actual outer field is
provided by §3 for θ=θ_N. The complete actual inner
field on the output domain is provided by §7 and agrees
with its field on the entire real collar. Thus R'_N is a
well-defined outgoing homogeneous difference on the whole
declared complex domain with the full FF4 representation.

Equations (3.2)–(3.3) give
U_(B'_N)-U_(B_t)=-θ_N E_t^+(q_oσ)+e_(B,N),
||e_(B,N)||_out≤C_out θ_N².                              (8.1)
Subtract (7.8). Because Z=R-E_t^+(Qσ), the SIGNED exact
first-order combination is
-E_t^+(q_oσ)-A
 =-R+E_t^+((Q-q_o)σ)-(A-Z)=-R+M-(A-Z).                  (8.2)
Thus the outer graph has the positive sign +θ_Nσ and the
ordinary inner graph has +θ_N f with the positive N37
phase corresponding to r. Reversing the outer sign would
not give this identity.

The complete residual satisfies
R'_N-(1-θ_N)R
 =θ_N[M-(A-Z)]+e_(B,N)-e_(D,N).                          (8.3)
The four bounds needed for (S10) can now be paid in a
noncircular order:
* (4.3) gave ||M||_out≤||R||_out/8 before design selection.
* (6.10) gave ||A-Z||_out≤||R||_out/8 before frequency.
* Choose N large so the right side of (7.8) is at most
  ||R||_out/8; all its constants and ||R||_out>0 are fixed.
* Choose N large so C_out θ_N≤||R||_out/8.

At the same time require θ_N<min{z_*/2,1/4}, the inner
graph ball and all geometric thresholds. Each requirement
holds for EVERY sufficiently large N, by the convergence
and superalgebraic estimates in (7.3). The maximum of their
finite thresholds is a single admissible integer threshold.
No prescribed amplitude, inverse law N(θ), or design-uniform
price is used.

The triangle inequality in (8.3) gives
||R'_N-(1-θ_N)R||_out≤(1/2)θ_N||R||_out.
Its upper and lower reverse-triangle consequences are
exactly (S11). In particular the resulting residual stays
strictly positive. This is a strict decrease of the entire
complex collar/FF4 norm between the ACTUAL original-plane
fields; it is not only a reference-wall L² decrease.

The large normalized geometric cost of the carrier,
of order N/t_N, is allowed in this one-step statement.
The actual unnormalized C^j displacement tends to zero,
and every fixed complete inverse constant has entered the
frequency choice above. This distinction pays the
one-step calculation without asserting summable costs.

## 9. The N47 zero-target branch, checked against actual R

For completeness retain the limiting branch asked about
in the task. The accepted be009 proof (8.5)–(8.8), carried
by accepted0344 for the replaced exposed design, gives at
a fixed design
U_(D_h)→U_*=U_C+Hc
in the original Y, with its same original load, all three
columns, full Gram and exact root. Here H is the finite
physical-area endpoint Poisson column map and c is the
accepted coefficient vector. This convergence is a
complete actual source statement, not a choice of source.

At fixed t>0, Cauchy bounds give T_h→T_* and Q_h→Q_*
in the fixed analytic input charts of §2. The complete
incoming map is bounded there, so Δ_h→Δ_*.
The full outgoing representation gives Π_h→Π_*.
The common lower bound (2.5) passes to the limit.
Division by these scalar denominators then gives
σ_h→σ_* on a smaller fixed analytic radius.
The bounded full outgoing lift of the difference of
Q_hσ_h and Q_*σ_* yields
Z_h→Z_*=U_(B_t)-U_*-E_t^+(Q_*σ_*)
in ||·||_47, hence in ||·||_out.                          (9.1)
All radius losses here were reserved in §2; this argument
does not alter the output domain.

If Z_*=0, choose the positive h still smaller BEFORE
freezing it so that ||Z_h||_out≤c_Lt/8. With f=r=0, the
linear inner response A is zero and
||A-Z_h||_out≤c_Lt/8≤||R_h||_out/8
by the independent outer-family lower bound (4.2).
Use N37's nonzero neutral circulation at that fixed h.
Its normalized response is zero and its actual graph
is nonzero, so §§7–8 apply unchanged. This branch produces
a positive strict residual decrease, not an exact pair.

If Z_*≠0, or its value is not decided, §§5–8 directly
supply finite-h profiles. Their argument never divides
by ||Z_*|| or infers nonzero R from it. No relative
approximation to a nonzero vanishing Z_h is needed.

## 10. Scope and the first remaining downstream problem

This proves one integrated AUTHOR candidate for the
existence statement in S. It uses the actual canonical
target, the actual outer conormal, the complete source
and inverse on each whole body, and a single predeclared
positive output collar for the new fields. The six original
knobs remain at their original u_h.

The new work is the actual strong physical step, including
the O(t²) conormal discrepancy versus the c_Lt residual,
the moved outer analytic-family estimate, the full mixed
inner estimate, the native admissible sequence, and their
one common geometric/domain comparison. Neither R35's
retuned budget nor R36/R18/A48 is an input.

There is no estimate saying the updated pair is again an
eligible member of the original seed family, no paid
successive target/control cost, no positive limiting
analytic width, and no summability or nonstalling theorem.
A repeatable construction and an exact limiting equal-FF4
pair remain independent problems. No original counterexample
or general CB uniqueness theorem has been established.
