# Proof, §§4–6: relative transmission through the actual curved tubes

This is the new physical part of the AUTHOR_UNVERIFIED candidate.
The argument is for each fixed finite routing and compact β box.
It proves an exponentially normalized statement; an absolute
norm-resolvent approximation is not used in its place.

## 4. A common exponential estimate with the complete receiver

Use dimensionless z=kx, so the homogeneous channel equation is
(Δ_z+1)w=0. Constants can depend on fixed k and on all finite geometry.
Write r_p=a_p h(1+β_p h). Fix M>4. For small h, cut each tube at
s=M r_p and s=ℓ_p-M r_p, inside its protected straight end collars.
The receiver consists of ALL outer stubs, all rounded outer junctions,
and the complete exterior of the housing up to the outgoing sphere.
It is one receiver, so inter-mouth exterior interactions are included.

For every actual homogeneous outgoing receiver solution with arbitrary
admissible traces on these cuts and zero material trace,

    Re a_rec(u,u)>=c ||u||_H¹(receiver)².                    (4.1)

Here a_rec includes the complete outer DtN and has no imposed condition
on the artificial inlet cuts. This assertion is about the solution
subspace, not the whole receiver H¹ space. To prove it, reflect the
field across each cut into an additional strip of length r_p and cut
it off in the next such strip. Transverse Dirichlet Poincare gives
r_p^-2∫|u|²<=C∫|∇u|² on these strips, so the ambient extension has
a uniform H¹ bound. The gradient-plus-outer-trace reference energy
controls that norm, as in §2.

If (4.1) failed, normalize receiver solutions to H¹ norm one and take
a weak ambient limit. It is supported outside the filled housing, has
zero housing trace, and solves the homogeneous outgoing problem away
from the finitely many limiting mouth points. A cutoff excluding a
ball of radius ε about a point has gradient squared integral O(ε);
first apply this to smooth tests and then use H¹ density. Thus the
weak equation extends through every mouth point. The limit is zero
by the complete exterior uniqueness proved in §2. Compact mass and
DtN correction forms vanish along the normalized sequence, contrary
to the positive reference energy. This proves (4.1), uniformly for
the finite receiver family as h→0.

The inlet fluxes of each lift on |u|<=c h² have magnitude O(h³).
Indeed, outside the cavity φ_a=0 and
||w_a-φ_a||_H¹<=C h^(3/2). Rescale an inlet strip by r_p and values by
r_p. Transverse Poincare bounds its full scaled H¹ norm; local
homogeneous elliptic estimates, including the smooth zero side wall,
bound H² on a smaller strip. The trace flux therefore scales as r_p³.
Every transverse mode is included in this estimate. The pullback
coefficients are exactly Euclidean in these strips, since controls
are supported away from all channels.

On tube p put

    B_h=μ/h-C_*,
    b_(p,h)=B_h/(ℓ_p-2M r_p),
    weight_p(s)=exp(b_(p,h)(s-M r_p)).

Use the common terminal weight exp(B_h) on the entire receiver.
The weights equal one at all inlet cuts and match at all receiver
interfaces. The constant C_* is fixed sufficiently large, depending
on M, the finite curves and β box. Since a_p=ℓ_p,

    b_(p,h)=μ/r_p-O(1),
    μ/r_p-b_(p,h)>=c_*>0,                                 (4.2)

where c_* can be made large enough to dominate the fixed curvature
constants. Both bounds hold uniformly on the β box.

In a relatively parallel normal frame the tube metric is
diag(g_p²,r_p²,r_p²), with

    g_p(s,t)=1-r_p c_p(s)·t,       |t|<1,

where c_p is the two-component curvature. Such a frame is obtained by
solving E_i'=-(γ''·E_i)γ'; it is orthonormal by differentiation of its
inner products and exists on the whole finite interval. The disk
cross section is invariant under frame rotation. Hence no torsion
or twisting coefficient is dropped.

Test the homogeneous equation with weight² times the conjugated
field on every tube and receiver. Conormals cancel at every common
cut. With U=weight u the axial part becomes

    g_p^-1 |∂s U|² - b_(p,h)² g_p^-1 |U|².

The transverse and mass parts are
g_p r_p^-2|∇_t U|²-g_p|U|². Since g_p=1+O(r_p), transverse Poincare
and (4.2) give

    a positive axial term + c h^-1 |U|²,

after retaining the nonnegative transverse excess above its first
eigenvalue. The O(r_p) metric error in the transverse threshold is
O(1/h), which is paid by C_*, without any exp(ε/h) loss.
The entire receiver contributes (4.1) times exp(2B_h). The sum of
inlet flux bounds supplies the right-hand side. Therefore

    Σ_p ||weight_p w_a||²_L²(tube p) <= C h^4,
    ||w_a||_H¹(receiver) <= C h^(3/2) exp(-μ/h),
    ||Tr_(S_L)w_a||_L¹ <= C h³ exp(-μ/h).                  (4.3)

The last bound uses an ambient receiver extension, the fixed-sphere
L⁴ trace estimate, and total aperture area O(h²). Constants include
exp(C_*), which is fixed before h. All finite exterior interactions
and all rounded terminal pieces occur inside this same estimate.

These estimates hold on the complex tuning ball |u|<=c h²: the
geometry and coefficients on every channel and on the receiver are
unchanged by those controls. Only the previously bounded inlet flux
depends on u. There is no assertion that a complex u is a physical
material.

## 5. Curvature transport, including its prefactor and the entire tail

Fix a tube and write r=r_p, ℓ=ℓ_p, c=c_p, g=1-r c(s)·t.
For a field w in tube coordinates put U=g^(1/2)w. Direct
differentiation of

    -Δ_z=-g^-1∂s(g^-1∂s)
                         -r^-2 g^-1 div_t(g∇_t)

gives the conjugated operator

    H_r=-∂s g^-2∂s-r^-2Δ_t+V_r,
    V_r=-|c|²/(4g²)-r(c''·t)/(2g³)
                         -5r²(c'·t)²/(4g^4).              (5.1)

The omitted constant factor r in the unitary map changes no equation
or Green identity. V_r and its needed fixed s derivatives are bounded
because this curve is fixed and smooth. It vanishes where the curve
is straight. The geometry here is the embedded Euclidean tube; (5.1)
is only a coordinate expression for its actual Laplacian.

Let L_⊥=-Δ_D-μ² restricted to ψ_1^⊥ in L²(D).
It has a positive inverse, with norm at most (λ_2-μ²)^-1. The disk
ground state is radial: rotations preserve its positive normalized
eigenfunction and simplicity follows from the variational ground
state and the strong maximum principle. Therefore

    <ψ_1,(c·t)ψ_1>=0.

Define the full transverse correction

    χ(s,t)=2μ² L_⊥^-1[(c(s)·t)ψ_1(t)],
    κ_r=sqrt(μ²/r²-1),
    V_+(s,t)=exp(κ_r s)[ψ_1(t)+rχ(s,t)].                   (5.2)

The inverse in (5.2) includes every transverse eigenfunction in the
orthogonal complement. Its right side is orthogonal to ψ_1.
Elliptic Dirichlet regularity on the disk bounds χ in H², and its
fixed s derivatives, by the corresponding curvature bounds. χ
vanishes on the disk boundary and is zero on the straight end collars.

Substitute (5.2) in (H_r-1)V_+. The terms of order r^-1 are exactly

    exp(κ_r s) r^-1
             [L_⊥χ-2μ²(c·t)ψ_1],

and cancel. To check that the remaining error is bounded, use
g^-2=1+2r c·t+O(r²), κ_r²=μ²/r²-1,
∂s(g^-2)=O(r), and rκ_r=O(1). Terms from χ_s and χ_ss, from V_r,
and from the O(r²) metric remainder are all O(1) after the
exponential is removed. Thus

    R_r=(H_r-1)V_+,
    ||exp(-κ_r s)R_r||_L²((0,ℓ)×D)<=C.                    (5.3)

R_r is supported away from the straight end collars. This explicit
cancellation is why curvature produces no unknown order-one
transmission multiplier. Merely writing g=1+O(h) would not give that
conclusion at an exponentially small scale.

Apply the bilinear Green identity to U and V_+ between the two
straight cuts. U solves (H_r-1)U=0. By (4.2) the exponential
exp(κ_r s) differs from the energy weight by a bounded factor
on this fixed interval. Since physical tube measure is comparable
to r² ds dt, (4.3) implies

    ||exp(κ_r s)U||_L²(ds dt)<=C h.

Multiplying (5.3) by this bound and by r² shows that the residual
term in the Green identity is O(h³). At either cut g=1 and χ=0.
Expand the ACTUAL field there in the complete disk basis. The
Wronskian with exp(κ_r s)ψ_1 extracts precisely the first coefficient
decaying in the positive s direction, and annihilates its reflected
coefficient and every other transverse mode.

Write A_inlet for that decaying coefficient referenced to s=0,
and A_out for the incoming-to-exit coefficient referenced to s=ℓ.
The endpoint Wronskians differ by

    -2κ_r r²[A_out exp(κ_rℓ)-A_inlet].

Since κ_r r² is bounded above and below by positive multiples of h,
we have proved

    A_out exp(κ_rℓ)=A_inlet+O(h²).                         (5.4)

This proof controls the whole field U in the residual pairing. It
does not presume that the actual solution equals its first mode.
If the leading inlet coefficient is zero, (5.4) remains an absolute
normalized estimate; no division by a possibly zero Y_a(ξ_p) occurs.

The high incoming modes at the exit must also be controlled.
Choose a fixed positive length s_0 of straight tube in the protected
outer collar. On that interval the complete modal solutions are
A_j exp(-κ_j(s-ℓ))+B_j exp(κ_j(s-ℓ)), with
κ_j=sqrt(λ_j/r²-1). The two-end DtN blocks, on the full energy trace
sequence space, are

    κ_j [[coth(κ_j s_0),-csch(κ_j s_0)],
          [-csch(κ_j s_0),coth(κ_j s_0)]].

At interior cuts, scaled elliptic trace estimates following (4.3)
bound the complete endpoint trace and conormal sequences by the same
first-mode exponential times a fixed power of h^-1. Solving these
two equations yields the incoming high-mode sequence from the
upstream trace with exp(-κ_j s_0), and from the downstream trace
with a round-trip exp(-2κ_j s_0). After division by the first-mode
exponential, all j>=2 together have norm at most

    C h^-N exp[-(sqrt(λ_2)-μ)s_0/(2r)]                    (5.5)

in the natural H^(1/2) trace norm at any fixed scaled exit slice.
To obtain the single operator bound, use csch(x)<=C exp(-x) for x>=1;
the remaining powers of κ_j are absorbed by half of the exponential.
The supremum over ALL j is then bounded by the displayed spectral gap.
The factor 1/2 permits fixed shifts of the slice and endpoints.
Thus (5.5) tends to zero. The reflected B_j at the exit are retained
and will form the full exit cell, rather than being discarded.

Finally, with a_p=ℓ_p and r_p=a_p h(1+β_p h),

    κ_(p,h)ℓ_p=μ/h-μβ_p+O(h),                             (5.6)

uniformly on the finite β box. Equations (5.4) and (5.6) pay both the
action and amplitude comparison. Curvature contributes a bounded
O(h) relative transport correction when the leading inlet is nonzero.
The known factor a_p³ below is an endpoint scale factor; equal leading
actions alone would not have supplied it.

## 6. Complete entrance/exit cells and the SAME positive-h root

Define the disk energy space E exactly as in S.md. Its first
summand is the energy of the decaying extension into a straight
semi-infinite tube; the second is the energy of the zero-extended
trace in a half-space. The functionals 1 and ψ_1 are bounded by
its L² control. Thus D_0+Λ_half is coercive E→E' and invertible.

For the entrance, attach the lower half-space to the positive tube
and use the lower-half-space background -t_3. Its trace equation is

    -1+Λ_half f_in=-D_0 f_in.

Its harmonic solution is nonnegative. Indeed its negative part,
after cutoffs, is an admissible finite-energy test: the background
is nonnegative in the lower half-space, and the correction is in
the homogeneous Sobolev energy class with its L^6 bound. Testing
gives zero negative-part energy. The nonzero background and the
strong maximum principle give a positive interior trace. Therefore
A_in=<f_in,ψ_1>>0.

For the exit, the negative tube is attached to the upper half-space.
Prescribe the growing component exp(-μ t_3)ψ_1 in the negative tube.
The complete trace equation is

    D_0 f_out-2μψ_1=-Λ_half f_out.

Symmetry of the full energy inverse gives

    ∫_D f_out=2μ<ψ_1,(D_0+Λ_half)^-1 1>=2μ A_in.          (6.1)

These cells include all transverse modes. Their finite-energy
corrections are unique: the difference has zero wall, no prescribed
linear or growing part, and lies in the energy class; cutoff energy
testing makes it zero.

At u=0, extend w_a-φ_a through material by zero and beyond the fixed
outer sphere with a bounded cutoff extension. Its gradient squared
norm is O(h³). Blow up an inner endpoint by its radius r_p in z
coordinates and divide values by r_p. This is bounded in the
homogeneous H¹ energy class and in L^6 on the rescaled R³. The
sphere tends to its tangent plane and the rounding width relative
to the radius tends to zero. In these coordinates

    φ_a/r_p → (q/k)Y_a(ξ_p) min(t_3,0).

The scaled Helmholtz mass term tends to zero. The lift's full volume
forcing is O(h³) times the cavity functions and also tends to zero
after this local scaling. No other mouth is at finite scaled distance.
Interior tests identify every weak limit with the entrance problem
and the displayed linear background. Zero-extension energy membership
preserves the zero side-wall condition. Compact tests and density in
the limiting Lipschitz cell avoid any unproved uniform corner estimate.
Energy uniqueness identifies the whole limit.

On any fixed positive scaled tube slice, compact trace convergence
and local elliptic estimates therefore identify the first decaying
coefficient, using its value and derivative projections, as

    A_inlet/r_p → -(q/k)Y_a(ξ_p)A_in.                     (6.2)

This projection cancels the reflected coefficient exactly. There is
no need to identify an inlet value alone with a one-way amplitude.
The local argument applies simultaneously to all three moments.

Combine (6.2), (5.4) and (5.6), then divide the outer receiver field
near mouth p by r_p exp(-κ_(p,h)ℓ_p). The receiver estimate (4.3)
gives bounded local energy extensions. After blowup, the limiting
half-space part has finite energy. Its negative-tube incoming part
is exactly

    -(q/k)Y_a(ξ_p) A_in exp(-μ t_3)ψ_1.

Every other incoming transverse mode vanishes by (5.5). On a fixed
negative slice, the remaining complete trace is in E; its modal
extension decays toward negative infinity and has finite energy.
Subtracting the displayed growing part leaves precisely the exit
cell's correction class. The other physical mouths escape to
infinity under this blowup; the full receiver energy and L^6
extension prevent an additional constant or non-energy background.
Energy uniqueness gives the complete exit cell limit.

Compact L² trace convergence holds on each fixed rescaled disk.
The true sphere is a C¹-small graph there. The rounded fringe has
vanishing rescaled area and bounded L⁴ trace, so its L¹ contribution
vanishes. Restoring physical area r_p²/k² and using (6.1) proves

    ∫_(aperture p)Tr w_a^phys dS
       =[-qη/k³] r_p³ exp(-κ_(p,h)ℓ_p)Y_a(ξ_p)
                           +o(h³ exp(-μ/h)).              (6.3)

Here an o term is asserted per entry; when Y_a(ξ_p)=0 its normalized
limit is zero. Since the system is finite, (6.3) is an operator
statement on C³, uniformly on compact β boxes. Together with (4.3),
it gives the total-variation bound and the entire mass law at u=0.
It retains the same exterior interactions used to prove (4.3);
none have been replaced by an independent terminal impedance.

The trace in (4.3) is Banach-valued holomorphic on |u|<=c h², with
L¹ norm at most C t_h. Cauchy's estimate in each of the six fixed
coordinates gives

    ||D_u Tr_(S_L)w_a||_(R^6→L¹)<=C t_h/h²

on the half-sized complex ball. The actual real tuning root from
§2 has |u_h(A)|<=C_A h³, inside that ball. Hence

    ||Tr w_a(u_h(A))-Tr w_a(0)||_L¹<=C_A h t_h.            (6.4)

This transfers the whole mass and variation estimates to the SAME
real root. An absolute O(h³) error would not suffice at this step.

For completeness, let μ_(h,a)=t_h^-1 Tr w_a(u_h)dS,
let d_h be the largest physical aperture distance from its center,
and put

    e_mass(h)=max_a Σ_p |μ_(h,a)(aperture p)
                       -γ a_p³ exp(μβ_p)Y_a(ξ_p)|,
    M_TV=sup_(small h) max_a ||μ_(h,a)||_TV.

Then d_h=O(h), e_mass(h)→0, and the exact exterior Poisson
representation yields

    ||t_h^-1 w^phys-H||_(C³→X)
          <=sqrt(3)[K_0 e_mass(h)+K_1 d_h M_TV].            (6.5)

The identical bound with K_(∞,0),K_(∞,1) holds into C^0(S²)
for ordinary far fields, and with their fixed derivative analogues
into C^j. This uses weak concentration with a bounded variation
norm, not convergence of a smooth trace to a Dirac mass in total
variation. It controls the whole field, including all angular
orders, on the fixed complex collar.

If G=F*F>0, write g=λ_min G,
δ_G=||t_h^-2G_h-G||_op and δ_b=||t_h^-1b_h-b||_2.
For δ_G<=g/2 and (A-ikG)c=b, the exact system at u_h(A) gives

    ||t_h α_h-c||_2
           <=2/(kg)[δ_b+kδ_G||c||_2]=e_c(h).               (6.6)

If e_H is the right side of (6.5), the complete field bound is

    ||U_D-(V+Hc)||_X
        <=C K_0 h³+e_H||c||_2+(||H||_(C³→X)+e_H)e_c(h).    (6.7)

The same exact far-field columns define b_h,G_h and their limits.
In particular δ_G can be bounded by
(2||F||+||t_h^-1F_h-F||)||t_h^-1F_h-F|| in L² operator norm,
and δ_b by 4π times the C^0 operator error. All Gram cross terms
survive. This completes the physical transfer part of the candidate.
