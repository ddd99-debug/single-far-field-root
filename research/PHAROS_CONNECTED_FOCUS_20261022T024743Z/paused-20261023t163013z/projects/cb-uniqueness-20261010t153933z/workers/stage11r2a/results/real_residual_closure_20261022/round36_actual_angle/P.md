# Complete author argument for the frozen-state probe

Status: AUTHOR_UNVERIFIED. This is an internal proof of one bounded
partial result; no new statement below is a verified predecessor.

## P1. Binding and inputs

The current state is the literal pair in S1 of this packet, obtained
from fact_id 4137c40c3effdb9e, conclusion (iii). That fact gives its
positive actual residual, its positive current response, its actual
angle lower bound, and strict margins in all five ordinary tests.
Its conclusion (iv) and HP7 give complete real ordinary variations
with finite fixed-body costs. Its SP4 supplies the exact passive
interpolation formula, and SP6 binds the source endpoint and the
same roots to fact_id 428d11a65fe08077.

Only the following established inputs are used:

* 4137c40c3effdb9e: the literal state, the complete finite source
  definitions, passive formula, strict margins and ordinary variation.
* 428d11a65fe08077: the full moment/saddle construction, its same-root
  exact source identities, root inverse and fixed-positive-h cost
  construction. Its C0 convergence is NOT differentiated.
* 9c6765dbbdd8695f, I.0--I.1 and II: complete own-exterior inverse,
  actual shape derivative and finite-order strong pullback regularity.
* edce6d1507222d53, parts 1--2: complete Green pairing and optical
  identity with the original coefficient-one plane and FF4.

N59 GM07247d312d6022ab is a read methodological source. Its derivative
bookkeeping guided the comparison, but its assertions are not premises.
The identities needed here are derived below. METHOD_RETURNS_SYNTHESIS_1158
is advice, with the same status. No result on ac6's independently chosen
physical instance is substituted. No external theorem is newly invoked.

## P2. Actual optical identities and a strict angular defect

For any actual legal E and outgoing W with smooth complete trace f_W,
edce6d1507222d53 part 1, with center o=0, states

 ∫_∂E f_W conjugate(q_E)
   =F_W(d)-iβ∫_S² F_W conjugate(F_E).                   (P2.1)

Its imaginary part is ℓ_E(W). If f_W=q_E w for w real, the
left side is ∫w|q_E|², which is real. Therefore ℓ_E(C(w))=0.
This uses the whole boundary, without dividing by q_E, deleting its
zeros, or assigning complex boundary values independently.

The same fact gives

 Im F_E(d)=γ||F_E||²_L².                               (P2.2)

Subtract P2.2 for D from P2.2 for B^+, and expand the squared
difference. The resulting equalities are

 ℓ_D(R)=γ||F_B+ -F_D||²=Π,
 ℓ_B+(R)=-γ||F_B+ -F_D||²=-Π.                         (P2.3)

The response V has actual outer trace q_B+ f[b^+], with f[b^+] real,
so P2.1 on B^+ gives ℓ_B+(V)=0.

Π is strictly positive. If ΔF vanished, the outgoing difference
would vanish outside a containing sphere by the complete outgoing
harmonic expansion/Rellich argument contained in 9c I.0. It would
then vanish on the fixed exterior observation annulus. Both components
of R would be zero, contrary to the positive residual in 4137. No
identification of fields in a bounded common-fluid component is used.

Cauchy--Schwarz in L²(S²), followed by the declared H² point-evaluation
bound, proves

 |ℓ_E(W)|≤[C_ev+β||F_E||_L²]||W||_X=C_E||W||_X.

Let R_perp=R-(R,V)V/v². Then
||R_perp||=e sqrt(1-θ²) and ℓ_B+(R_perp)=-Π.
This proves the first quantitative bound of S4. Its right side is
strictly positive, hence θ<1; θ>0 was already occupied at this actual
state. For every real w,

 ℓ_D(C(w)+κR)=κΠ,

which proves the second bound of S4. Neither statement depends on a
source-model error estimate.

For the finite assertion, take D' inside the observation sphere and
put R'=Obs(U_B+ -U_D'). Equation P2.3, applied to B^+,D', gives

 ℓ_B+(R')=-γ||F_R'||².                                (P2.4)

If R'=cR, P2.4 and P2.3 imply cΠ=c²Π; Π>0 gives c=0 or1.
For R'=cR+E, expansion instead gives the exact signed identity

 [ℓ_B+ +βc Re〈ΔF,F_(·)〉](E)+γ||F_E||²
                      =c(1-c)Π.                     (P2.5)

The linear functional on the left has norm at most C_c, while
||F_E||_L²≤||E||_X. Thus C_c||E||+γ||E||²≥c(1-c)Π.
The positive root of this increasing quadratic is ρ_c in S5.

This is an actual obstruction to an EXACT scalar residual replay.
It is compatible with an O(e²) physical correction to an O(e) desired
contraction. No lower bound comparable to e has been inferred.

## P3. The normalized angle and the two signs

Along an inner motion B^+, its field, its actual conormal, its profile
and V all stay fixed. The derivative of e²=(R,R) is 2(R,C), so
e'=(r,C). Differentiate θ=(R,V)/(ev):

 θ'=(C,V)/(ev)-θ(r,C)/e=(t-θr,C)/e.

This proves S6. The vector g is perpendicular to r and
||g||=sqrt(1-θ²)>0 by P2. If both walls moved, the omitted term would
instead be (r-θt,V')/v. It vanishes here because the outer body is
literally fixed, not because a mixed derivative is neglected.

For C=-aR+bV, the first optical equation is
-aΠ+bβ Re〈ΔF,F_V〉=0, since subtracting the two functionals in S2
gives ℓ_D(V)-ℓ_B+(V)=β Re〈ΔF,F_V〉. Moreover

 (g,C)/e=b(v/e)(1-θ²),
 (R,C)=-a e²+b(R,V).

Positive angle derivative forces b>0. Eliminate a using Π>0.
Strict negative norm derivative is then exactly S7. This proves a
necessary optical test for the residual/response plane. It does not
assert that an arbitrary vector satisfying that scalar test has a
physical preimage.

## P4. The entire passive finite-source tangent

Let K:C^m→X denote z↦Obs Σz_pP_p. This complex-linear map is injective.
Indeed, Kz=0 implies the corresponding outgoing field vanishes on the
observation annulus. Unique continuation in the connected G_C makes it
zero there. Its distributional Dirichlet trace is Σz_pδ_y_p; distinct
points give linearly independent point distributions. Thus z=0.
The same argument using zero far field proves that the m-column
ordinary far-field Gram G_at=(〈F_p,F_q〉) is positive definite.

The passivity numerator is a real-linear functional of ξ and
D_rad(ξ)=k ξ*G_at ξ>0. At the current nonzero ξ, N>0 because ρ>0.
For η=ρξ,

 Q(η)=ρN(ξ)-ρ²D_rad(ξ)=0,
 DQ(η)[η]=N(η)-2D_rad(η)=-D_rad(η)<0.                 (P4.1)

The last inequality establishes regularity of Q=0 at η.

For reference, with n_at=i(b_p)_p, one has
N(z)=Re(z*n_at). If z_c=(2k)^-1 G_at^-1 n_at, then

 Q(z)=k[z_c*G_at z_c-(z-z_c)*G_at(z-z_c)].             (P4.2)

Thus the nonzero part of this source constraint is a genuine ellipsoid
in 2m real coordinates. Formula P4.2 is not a statement about the
physical body or an inverse-scattering uniqueness assertion.

Differentiation of P(ξ)=N(ξ)ξ/D_rad(ξ) gives

 DP(ξ)[δξ]=ρδξ+δρ ξ,
 δρ={-Im Σconjugate(δξ_p)b_p
            -2kρ Re〈Σξ_pF_p,Σδξ_pF_p〉}/D_rad(ξ).     (P4.3)

Because Q(P(ξ))=0, the image is in ker DQ(η). Conversely, if
δη∈ker DQ(η), take δξ=δη/ρ. Substituting in P4.3 gives δρ=0,
hence DP(ξ)[δξ]=δη. The image is exactly that hyperplane.

DP(ξ)[δξ]=0 implies δξ=-(δρ/ρ)ξ, a COMMON REAL multiple of ξ.
Conversely P(tξ)=P(ξ) for real t>0, so this line is in the kernel.
Every complex δξ_p is realized by the real first two row entries;
the third entries are independently arbitrary and do not enter P.
The row map therefore has kernel dimension m+1 and rank 2m-1.
Injectivity of K transfers that rank to the observed source response.

This calculation explicitly includes the passive factor. Holding ρ
fixed while changing a row would give a different, generally nonpassive
map and the incorrect rank 2m.

To include independent symmetric target variations, write the full
three-column model equation

 (A+E-ikG)c_E=b,   A+E real symmetric.

Taking the imaginary part of c_E* times this equation gives

 -Im(c_E*b)-k c_E*G c_E=0.

Because the rows are real, η_p=a_p^T c_E obeys
c_E*b=Σconjugate(η_p)b_p and c_E*G c_E=||Ση_pF_p||².
Thus Q(η)=0 even after arbitrary E. Every E derivative lies in
ker DQ(η), which the row derivatives already fill. The rank is
unchanged. Dimension subtraction gives the m+7-dimensional kernel
on the full (3m+6)-dimensional parameter domain.

This is the exact meaning of "no extra source tangent from the six
target entries." They can reparameterize directions already in the
range; their physical realization can still have important geometry
and discrepancy derivatives. Neither effect is set to zero.

The derivative of the target matrix is fully specified. Put
Q_2=[e_1,e_2], where e_j are the standard real coordinate vectors, and

 R_2=[Re b/ρ-kG e_2, Im b/ρ+kG e_1],
 A=R_2 Q_2^T+Q_2 R_2^T-Q_2(Q_2^T R_2)Q_2^T.         (P4.4)

This is the complete interpolation formula of 4137 SP4, including
the third row and every Gram cross term. Its derivative has the same
linear expression with

 R_2'=[Re b'/ρ-ρ'Re b/ρ²-kG'e_2,
       Im b'/ρ-ρ'Im b/ρ²+kG'e_1],
 b'=4πF'(-d), G'=F'*F+F*F'.                           (P4.5)

At E=0 the model coefficient derivative is consequently

 c_mod'=ρ'c0-(A-ikG)^-1 E' c,
 S_mod'=H'c+H c_mod'.                                (P4.6)

Equations P4.3--P4.6 leave no adjustable passive scalar, Gram entry
or load outside the row/target law.

## P5. Literal row motions at the old positive scale

We now construct the local physical family claimed in S11--S12.
It is not obtained by invoking a new small-h selection.

Let a_min=min_p|a_p|>0. The accepted finite design has positive
separation among all entry directions, its protected control patch,
its radial entry collars, all routes, the unintended walls, and its
outer endpoint collars. Choose disjoint spherical disks around the
entry directions whose closures miss the control patch and are
smaller than one quarter of those finite angular separations.
Restrict |z|<a_min/4 and, further, so that all new entry directions
remain in the inner halves of those disks.

In each disk the old direction ξ_p and the new direction ξ_p(z)
are non-antipodal. A smooth local rotation taking ξ_p to ξ_p(z) is
given by Rodrigues' formula with vector ξ_p×ξ_p(z) and denominator
1+ξ_p·ξ_p(z). The denominator has a fixed positive lower bound.
Take the local matrix logarithm of this near-identity rotation and
extend its rotation field with a radial collar cutoff,
constant on the old straight normal entry segment and zero near the
unchanged middle route. Disjoint supports let these fields be added.
Their flows preserve the reference ball K0 as a set, fix the
protected six-control collar, and equal the identity outside their
entry collars. They rotate the initial straight radial segments and
preserve their being normal to the sphere.

Apply these maps to the old centerlines only to specify new
centerlines. Their unchanged middle and outer segments and their
positive clearances ensure embedded, disjoint, normal-ended routes
for a sufficiently small open parameter ball. All finite derivatives
of the routes, their exact arclengths and their tubular charts are
obtained by differentiating the displayed rotation/flow formulas
and the positive-speed arclength integral. This does not declare an
ambiently stretched tube circular.

For each new centerline rebuild the literal circular distance tube,
with the calibrated radius S11, and then use the original smoothed
minimum at width h_*²/100. Differentiate the exact calibration:

 β_p'=(1/μ_disk)[(a_p·z_p')/|a_p|²-3ℓ_p'/ℓ_p],
 r_p'=h_*ℓ_p'+h_*²(β_pℓ_p'+ℓ_pβ_p')                 (P5.1)

at z=0. At other small parameters replace a_p by a_p+z_p.
For the active tube function one has

 G_p'=(dist²)'/(2r_p)
             -(1+dist²/r_p²)r_p'/2.                  (P5.2)

The fixed housing and cavity defining functions have zero parameter
derivative. Their gradient angles with the tube functions remain
positive on a sufficiently small parameter ball, and the original
no-triple-contact and extension margins persist. Hence the complete
zero level is a smooth embedded wall.

Construct its full ambient velocity by the exact recipe in accepted
428 P7: on single active pieces solve dG(W)=-G'; at a junction solve
both active equations with W=H^T(HH^T)^-1 b. Here H has the two
spatial gradient rows and b their negative parameter derivatives.
The inner cavity equation has right side zero, so the velocity
preserves K0 as a set. Partitions preserving these linear equations
extend the field through all rims and collars. Supports miss the
six-control support and the observation sphere. All mouths and
rounded fringes are included.

This velocity transports the already defined circular domains. Its
flow is not used to replace circular tubes by affine images. At zero
parameter every route, extension, radius and smoothing datum is the
old one, so the untuned body is identical to the old source endpoint.

## P6. Complete saddle, roots and physical derivatives

Pull the family just constructed to the old untuned domain by its
complete ambient flow Φ_z. The three physical moment integrals on K0
pull back with densities

 φ_j(Φ_z(x)) det DΦ_z(x).

Differentiate both composition and determinant. K0 is preserved as
a set, so this is a fixed-support smooth density and has no omitted
moving characteristic function. The six-control map is the original
T_u and is composed after the untuned flow.

Write the entire constrained saddle as

 T(z,u)=[B(z,u) L(z)^T; L(z) 0].

B is the full pulled outgoing weak form on the 45/k truncation,
with all fluid regions retained; L is the full three-moment map.
The original-plane load is unchanged near that sphere. On this
fixed space, the lifts have right sides (0,e_j), and the background
has right side (load_p,0). At the old state the saddle inverse is
bounded by the accepted complement and moment right-inverse bounds.

The coefficient functions are
det DΦ (DΦ)^-1(DΦ)^-T and det DΦ, with the additional original T_u
composition. Matrix inverse, determinant and product differentiation
give finite bounds for all parameter derivatives in every fixed
spatial norm. A Neumann neighborhood gives a bounded saddle inverse.
For each first parameter derivative,

 (T^-1)'=-T^-1 T' T^-1.                               (P6.1)

Higher/mixed versions follow by differentiating T T^-1=I, with
every product retained. Thus Z(z,u), obtained from the complete
lifts and form, is smooth. This proof uses the full complement,
not only the three small resonant coefficients.

At the old root u_* the six-by-six real matrix J=D_u Re Z is
invertible, by 428's root construction. The right side target is
A(a+z)+E. The local implicit solution is unique, equals u_* at
z=E=0, and has

 u'=J^-1[ϑ²(A'+E')-Re Z_z[z']].                       (P6.2)

For two parameters α,β the complete second derivative is

 u_αβ=J^-1{ϑ² A_αβ-
 Re[Z_αβ+Z_αu u_β+Z_βu u_α+Z_uu[u_α,u_β]]},          (P6.3)

where A_αβ includes the target E if it is nonlinear in the chosen
path. For coordinate directions E is linear and contributes zero
there. All entries are evaluated at the same root. In particular
Z_z is not set to zero during moving rims or moment transport.

At every real nearby parameter the exact Green/symmetry argument of
428 P6, applied to these complete lifts, gives
Z^T=Z, Im Z=-k F_lift*F_lift and
b_lift=4πF_lift(-d). The three-moment decomposition gives
U_D=v_bg+w^phys α, Zα=b_lift. This algebra is exact on the
nearby family; it does not require a limiting transmission estimate.
After normalization by the unchanged ϑ it is precisely S13.

Differentiate S13 and the inverse matrix identity. This yields
S14, including all two terms of Ghat', the changing original load,
all three actual coefficients and the background derivative.
The volume-forced lift and background equations cancel in their
sum before and after differentiation, since the sum is U_D for
each parameter. Hence its derivative is a complete outgoing
Helmholtz field outside the actual body. It has boundary value
-q_D w for the actual real normal velocity w of the complete
composed ambient map. The exact shape result of 9c I.1 identifies
-Obs S_h' with Obs E_D(q_D w). This proves compatibility of S14
with S3, including the physical optical annihilation.

The sealed housing does not move in this local family. Therefore
S_mod'=H'c+Hc_mod' has no background-housing term. Define the exact
difference E_h=S_h-S_mod on the common observation. Subtract its
derivative, with the indicated sign, to obtain S15. No derivative
estimate for E_h has entered the proof.

## P7. Explicit local radius and the complete geometry price

The following choices specify a positive local parameter ball at
the old n,h_*; they do not optimize it. All constants are finite
functions of the old data and the displayed formulas.

First take a preliminary closed geometric parameter ball satisfying
the row lower bound, direction/collar separations and distance-tube
conditions of P5 with half the old margins. The old smoothing width
is positive. In the old finite atlas, let v_j bound the C^j
derivatives of the explicit untuned velocities for unit parameter
speed. A smoothed-min derivative of order q is bounded by its fixed
kernel constant times (h_*²/100)^(1-q). The gradient-matrix inverses,
radius derivatives P5.1, distance derivatives P5.2 and cutoff
derivatives provide v_j by a finite product/sum expression.

Use 428 P7's flow recurrence for B_j:
B_1(s)≤exp(s v_1), B_0(s)≤s v_0, and for j≥2,

 B_j(s)≤exp(sv_1)∫_0^s Σ_(partitions π, |π|≥2)
              v_|π| Π_(blocks E of π) B_|E|(t) dt.    (P7.1)

Use reverse time for the inverse. The six-control composition and
the derivatives P6.2--P6.3 give the analogous complete costs K_j.
Every K_j is fixed before selecting a particular successful sign.

Here is one concrete way to select the root neighborhood. Let J_0
bound ||J^-1|| at zero; choose a positive u-ball inside the old
six-control uniqueness chart. On a smaller preliminary product box
bound the Lipschitz change of D_u Re Z by L_J times the total
parameter/u distance. Reduce its u-radius r_u so
J_0 L_J r_u≤1/8. Bound the parameter derivative of the full root
equation by K_F using P4.5 and the saddle recurrence P6.1. Choose
the parameter radius r_p so

 r_p≤r_geo/2,
 J_0 L_J r_p≤1/8,
 J_0 K_F r_p≤r_u/4.                                   (P7.2)

Shrink the preliminary saddle box so
M_T0 ||T-T_0||≤1/4, where M_T0=||T_0^-1||.
These are explicit coefficient inequalities. The map
u↦u-J(0)^-1[Re Z-ϑ²(A+E)] is then a contraction with
Lipschitz constant at most1/4 and takes the u-ball into itself.
This proves the claimed old-root local branch and bounds
|u-u_*|≤2J_0 K_F |(z,E)|. Constants may be enlarged to include
each fixed higher derivative.

The complete physical map is
T_u(z,E) ∘ Φ_z ∘ T_u*^-1. Its normal and physical-area pullbacks are

 ν_new∘Ψ=DΨ^-T ν_D/|DΨ^-T ν_D|,
 dS_new∘Ψ=det DΨ |DΨ^-T ν_D| dS_D.                    (P7.3)

Product/inverse recurrences from P7.1 bound their changes and each
fixed C^j derivative by K_j |(z,E)|. All bounds concern the complete
wall. The outer map, field and conormal have exactly zero change.

Use the existing positive old reach, channel core clearance and
gap. The normal-cylinder injectivity argument in 4137 HP7 gives
a finite geometric Lipschitz test that retains, for example,
three quarters of the old reach and core clearance. In that
argument the least chart singular value and off-diagonal compact
separation are taken on the old complete normal cylinder. Require
the C¹ cylinder change below one eighth of the former and its C⁰
change below one fourth of the latter. Gap decreases by at most
K_0 |(z,E)|. Supports stay within44/k.

For the FULL physical weak inverse use
M_full≤C_data[1+2/(k g_*ϑ²)] from 4137/428 at the old state.
If c_form K_1 is the pulled weak coefficient Lipschitz bound, require

 M_full c_form K_1 r_p≤1/4.                            (P7.4)

The inverse is then at most4M_full/3 in the old physical coordinates.
Also impose the D_ref version
K_s B_1^6 c_form K_1 r_p≤1/4 from 4137 HP7; this pays both
fixed-reference H¹ composition factors. The old inverse tests of
C_ord are therefore preserved with their strict slack. These
bounds retain all cavity, channel, mouth and hidden-fluid modes.

Fixed-chart elliptic estimates on every complete wall collar,
applied to the full pulled difference equation, bound H⁴ field
and C¹ actual conormal changes by K_field r_p and K_q r_p.
Their constants include M_full, the complete atlas and the
normal factor P7.3. Higher fixed orders use the same
differentiated equation and finite coefficient bounds.

Let m_ν>0 denote the actual strict slack of each of the finitely
many C_ord inequalities at the current pair, and let L_ν be the
finite Lipschitz bound for that inequality furnished by these
formulas and P8 below. For the residual and angle functions use
the neighborhood ||R_new-R||≤e/4, where norm normalization is
Lipschitz with constant at most4/e. Finish the radius selection by

 r_final=(1/2)min{r_p, e/(4P_1),
       every normal-cylinder/gap tolerance,
       m_ν/(2 max(1,L_ν)) for all class tests ν}.       (P7.5)

Every entry is positive at the frozen state. For a fixed smooth
parameter path inside this ball the complete ambient, inverse,
normal, area, field, conormal and regraph costs of order j are
bounded by a finite K_j times its parameter length. A finite
regraph partition uses parameter length times its C¹ velocity
and the positive complete reach, as in 428 P7. No summability
or residual-relative uniformity is inferred.

## P8. Full physical first and second derivative prices

Here are explicit prices for unit parameter speed. On the local
root-composed ball let M_T bound the saddle inverse, K_1 and K_2
the total first and second saddle coefficient derivatives after
the already paid root derivatives, and L_p the unchanged incident
load norm. Let C_obs be the fixed full outgoing sphere-to-Y_plus
norm. The observation sphere lies outside every support, so
there is no observation-coordinate derivative.

The three lifts and the background have first derivative bounds

 N_1=C_obs sqrt(3) M_T² K_1/ϑ,
 B_1=C_obs L_p M_T² K_1,                              (P8.1)

and second derivative bounds

 N_2=C_obs sqrt(3)(2M_T³K_1²+M_T²K_2)/ϑ,
 B_2=C_obs L_p(2M_T³K_1²+M_T²K_2).                   (P8.2)

They follow from P6.1 twice, with fixed saddle right sides.
The B_j symbols in P8.1--P8.2 are local field-price symbols,
not the ambient B_j recurrence in P7.1.

Let H_* bound ||Hhat||_Y_plus, c_* bound |chat|, g_h>0 satisfy
Ghat≥g_h I, and Γ_h=1/(kg_h). Such bounds hold after shrinking
the local ball because the old normalized Gram is positive.
Let A_1,A_2 bound derivatives of the target A+E, c_F=1/(4π),
and C_b bound the map Hhat↦4πHhat^infinity(-d).
Define

 G_1=2c_F²H_*N_1,
 G_2=2c_F²(H_*N_2+N_1²),
 c_1=Γ_h[C_b N_1+(A_1+kG_1)c_*],
 c_2=Γ_h[C_b N_2+(A_2+kG_2)c_*
                              +2(A_1+kG_1)c_1],
 P_1=B_1+N_1 c_*+H_*c_1,
 P_2=B_2+N_2 c_*+2N_1 c_1+H_*c_2.                    (P8.3)

The imaginary part of Mhat gives ||Mhat^-1||≤Γ_h. The full
product rules in S14 prove
||DS_h||≤P_1, ||D²S_h||≤P_2. Mixed parameter versions retain
both first-derivative products. The first-order physical
remainder on a segment is at most P_2 |parameter|²/2.

These are actual finite prices, not rate estimates. In particular
N_1 retains ϑ^-1, and P7.4 retains the full inverse's ϑ^-2.
No bound for E_h' that is small relative to e follows by
subtracting two separately large prices or by differentiating
the old C0 transfer tolerance.

## P9. Exact sign test, price of a formal candidate, and the stop point

The actual family derivative C is a real-linear map on R^(3m+6).
Define A,B from S16. For a vector zeta of parameter speeds,

 e'=A·zeta,   θ'=B·zeta/e.                            (P9.1)

If A=0 no strict first-order norm decrease is possible in this
family. If A≠0, set B_perp=B-(A·B/|A|²)A.
When B_perp≠0, the explicit vector

 zeta_0=-A/|A|²+
       [1+(A·B)/|A|²] B_perp/|B_perp|²                (P9.2)

has A·zeta_0=-1 and B·zeta_0=1.
When B_perp=0, B=λA; the two strict signs are compatible exactly
when λ<0. This proves S17 including all degenerate cases.

This algebra does NOT occupy B_perp≠0. It records exactly the
quantity that the physical source derivatives must certify.
For scale, if P9.2 were available, the path speed e zeta_0 would
give e'=-e and θ'=1 at its starting point, but its complete
order-j geometry price would be at least accounted for by
K_j e|zeta_0| and its quadratic field error by
(P_2/2)e²|zeta_0|². A finite useful step would require both the
local-radius test and an explicit bound on eP_2|zeta_0|²,
in addition to the angle and class reserves. One fixed positive
e and finite constants establish no asymptotic assertion as
future residuals decrease.

The attempt to prove the required signs has two concrete failures.

1. Passive/Gram/root freedom by itself.
   P4 proves a complete 2m-1-dimensional source range and the
   m+7-dimensional kernel. The root targets supply no extra
   model source rank. The third-row and common-scale directions
   have C_mod=0 exactly. On them P9.1 is entirely

    A·zeta=-(r,E_h'[zeta]),
    B·zeta=-(g,E_h'[zeta]).

   The old absolute error gives neither sign. In particular,
   source-null directions cannot be advertised as independent
   angle controls. They could still act physically through the
   displayed discrepancy; this proof does not show that they fail.

2. A non-null row combination chosen from the model.
   Even if a model combination has both signed pairings, S15
   subtracts (r,E_h') and (g,E_h'). The fixed old h and n have
   no accepted signed bound for those two numbers. At the same
   time the model's rank alone does not determine the projection
   of the ACTUAL g onto its finite tangent. These are separate
   issues. Proving a moving-cell derivative bound, by itself,
   would not evaluate that projection. Conversely a formal
   projected model direction does not bound the physical debit.

A concrete finite-dimensional stress test prevents a false shortcut.
In Euclidean R² take
r=(1,1)/sqrt(2), t=(sqrt(3)/2,1/2) and a response range span{(1,0)}.
Then θ=(sqrt(3)+1)/(2sqrt(2)) is strictly between0 and1,
g_1=(sqrt(3)-1)/4>0, and r_1>0. Every velocity in this range
that decreases the norm has negative first coordinate and therefore
DECREASES the angle. Positive angle and a nonzero real response do
not imply the simultaneous signs. This is only a counterexample to
that linear-algebra inference, not a physical CB counterexample and
not a proof that N58 occupies this bad rank case.

The actual occupied obstructions remain P2, which are independent
of this stress test. The positive source-angle construction has not
been completed and has not been refuted for the complete physical
family. The next useful calculation is a SIGNED two-functional
estimate for S14 on this very member, with its complete cost; neither
a new seed nor another a_def contraction supplies it.
