# MAIN09 — pay the weak original-source trace in the regulator limit

2026-10-14. Main AUTHOR_UNVERIFIED, same existing N02 question. No new
assignment, fact or submission. This extends the C¹-v statement of
MAIN08 to H¹ responses by an actual uniform trace estimate. It does NOT
restore the corrected false assertion that old f_a is bounded or its
response C¹. MAIN08 v01/v02 and its correction remain preserved.

## 1. The positive amplitude measure has a uniform H¹ trace bound

Use precisely accepted a47's complete zero-extended amplitude equation

 nu=(Delta+k²)rho=a dx+sigma>=0,
 sigma=2|a_R|H²|R+|q|dS|Gamma_-+|r|dS|Gamma_+.

The compactly supported rho is Lipschitz. Write L=||grad rho||_infinity,
R0=||rho||_infinity. For smooth compactly supported complex z, ordinary
distributional integration by parts gives

 int |z|² dnu=-2 Re int conjugate(z)grad rho.grad z
                                       +k² int rho|z|²
 <=2L ||z||_2||grad z||_2+k² R0||z||_2²
 <=C ||z||_(H¹(R³))².                              (1)

Since BOTH a dx and sigma are nonnegative submeasures, each satisfies
the same bound. Thus the maps taking a smooth function to its values
in L²(nu), L²(a dx), L²(sigma) extend continuously from C_c^infinity
to H¹(R³). Define their traces by this completion; no pointwise value
of a general H¹ representative on an arbitrary null set is assumed.
The a dx trace agrees with the Lebesgue representative: take an a.e.
convergent subsequence of smooth H¹ approximants and use the L²(a dx)
convergence. On each smooth wall or regular interior sheet, the sigma
trace agrees with the ordinary H¹ surface trace, by local flattening
and the one-dimensional fundamental-theorem trace estimate. The entire
remaining singular set carries no sigma measure by accepted a47.

This is a FULL-shell estimate, not a regular-nodal-patch substitute.
It retains both complete walls and all their critical sets through the
accepted classification. It does not require any mode to vanish on R.

## 2. Uniform control of the approximating positive measures

Let G_e(t)=t arctan(t/e)/2 as in MAIN08, and

 dm_e=e³|grad rho|²/(rho²+e²)² dx.

The direct actual-U calculation in MAIN08 gives throughout R³

 Delta G_e(rho)=G_e'(rho)(a-k²rho)dx+dm_e,
 0<=G_e'<=pi/4, G_e'(0)=0.

Testing this equality with |z|² yields

 int|z|² dm_e
 =-2 Re int conjugate(z)G_e'(rho)grad rho.grad z
                     -int G_e'(rho)(a-k²rho)|z|²
 <=(pi/2)L||z||_2||grad z||_2+(pi/4)k²R0||z||_2²
 <=C1||z||_H¹²,                                    (2)

uniformly for e>0. The negative a term is used only in this upper bound;
it remains in the exact preceding equality. These are positive ordinary
volume measures for fixed e, so the resulting trace is simply the usual
Lebesgue value. The constants are fixed-field constants, not uniform
over a geometric class.

MAIN08 proved m_e -> (pi/4)sigma on continuous tests. Equations(1)--(2)
upgrade its weighted integral limit to EVERY fixed z in H¹(R³):

 lim_(e->0) int |z|² dm_e=(pi/4)||Tr_sigma z||².      (3)

Indeed choose smooth z_j->z in H¹. The difference between integrals of
|z|² and |z_j|² against m_e is bounded, uniformly in e, by
C1||z-z_j||_H¹(||z||_H¹+||z_j||_H¹), using Cauchy--Schwarz and(2).
The analogous sigma difference is controlled by(1). Take e->0 for
fixed j, then j->infinity. This proves the entire limit, not a chosen
subsequence, without assuming uniform pointwise convergence at nodes.
Polarization also gives the corresponding sesquilinear limit for two
fixed H¹ functions, with all their original traces.

## 3. Complete potential and form limit on the shell

For v in H¹(Omega), apply a bounded H¹ extension operator to obtain z on a neighborhood
of the closed smooth shell, multiplied by a cutoff. Such an extension
is constructed in finite smooth wall charts by reflection and a partition
of unity; the two disjoint complete walls cause no overlap ambiguity.
The resulting sigma trace is independent of the extension because its
interior and boundary traces agree with those of v. In particular this
does not insert a PDE continuation through material.

Keep the exact positive V_e from MAIN08. Its first scaled term obeys

 0<= e mu|v|²/(rho²+e²)<=a|v|²/2,

and the right side is integrable by(1). Dominated convergence therefore
removes it. The k² e³ term tends to0 by the ordinary L² norm. By(3),

 lim e int_Omega V_e|v|²=(pi/4)||Tr_sigma v||².       (4)

For each fixed e, r_e=sqrt(rho²+e²) is smooth and bounded below on the
closed shell; multiplication/division by it preserves H¹. The identity

 E_e(v)-P_e(v)=Q(v)

extends from smooth v to H¹ by density, since every coefficient for
this fixed e is bounded and the complete boundary derivative of r_e
is0. Thus

 lim e E_e(v)=lim e P_e(v)
 = (pi/4)[2 int_R |a_R||Tr_R v|²
       +int_Gamma- |q||Tr_-v|²+int_Gamma+ |r||Tr_+v|²].         (5)

Both sides are meaningful finite quantities by(1). The same estimates
give E_e(v)=O(1/e) for fixed v; they do NOT give o(1/e). Their exact
finite difference remains Q(v), with no favorable sign supplied.

## 4. Return to the OLD canonical source without an invented regularity gain

N01 reconstructs the original f_a=a psi_a as an L¹ density and an H^-1
functional, its actual outgoing inner-zero response v_a in local H¹,
and the complete resonant decomposition. For this source, the present
argument permits(5) directly, without f_a boundedness or C¹ regularity.
The actual F_a(v_a) pairing is legitimate by(1) and bounded psi_a:
int a|psi_a v_a| is bounded by the L²(a dx) norms. It agrees with the
continuous H^-1/H¹ pairing constructed by density. The outer response
has its actual H^(1/2) trace and weak normal derivative, and the entire
Green identity is

 Q(v_a)=Re F_a(v_a)+Re <Lambda_+ t_a,t_a>,            (6)

with the duality interpreted as int conjugate(t_a)Lambda_+t_a for
smooth traces. All original shell modes remain; zero-mode compatibility
does not replace this actual outgoing response by a zero-wall inverse.

Consequently, a bound E_e(v_a)=o(1/e) would force
int_Gamma+ |r||t_a|²=0 and the complete interior-sheet trace term zero.
Accepted2c98 makes r nonzero almost everywhere on its complete wall;
hence t_a=0 as an H^(1/2) trace. Actual exterior Dirichlet uniqueness
then gives nonradiation. The required small-o bound is NOT established.
The trace estimate actually proved is only O(1/e), exactly compatible
with a nonzero full outer cost. Interior vortex logarithms can remain
even when the leading measure in(5) vanishes.

The old and new source comparison f_mu=rho f_a plus MAIN06's complete
correction remains unchanged. This note pays the previously missing
weak trace interface; it neither identifies those two sources nor
proves an opposite original-plane return. General N/X/CB/SC OPEN.
