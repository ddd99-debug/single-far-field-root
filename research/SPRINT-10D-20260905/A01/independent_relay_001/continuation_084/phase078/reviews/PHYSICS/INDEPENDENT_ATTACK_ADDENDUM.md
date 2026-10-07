# Independent attack addendum: nonconstant phase and exact physical difference

No author draft read. These are reviewer-generated tests awaiting external review.

## A stronger complete-wall resonant mode

The radial resonant shell in INITIAL_JUDGMENT has a globally constant phase density. That makes it too weak against any proposed inference which ALSO uses the phase restrictions imposed by actual plane-wave scattering. Preserve that limitation; do not silently claim the radial density is an actual physical wall density.

An exact auxiliary repair removes this elementary weakness. Let alpha be a root of tan(alpha)=alpha in (pi,3pi/2), which exists by continuity and satisfies cos(alpha) != 0. Put a=alpha/k and

    v(x)=j_1(k|x|) (x_1+i x_2)/|x|,
    j_1(t)=sin(t)/t^2-cos(t)/t.

The origin is removable: j_1(kr)/r=k/3+O(r^2), so v is a real-analytic complex Helmholtz solution on B_a. Direct separation or the l=1 radial ODE proves Lv=0. On the ENTIRE sphere S_a,

    v=0,   q=partial_n v=k cos(alpha) (omega_1+i omega_2).

The derivative identity j_1'(alpha)=j_0(alpha)=cos(alpha) follows by differentiating and using sin(alpha)=alpha cos(alpha). Zero extension has complete source -q delta_S and vanishes in the exterior. For every theta in S^2 its surface plane-wave moment is zero, either by Green's identity using v|S=0 or by the explicit identity

    integral_S (omega_1+i omega_2) exp(-ik theta dot x) dS
      = -4pi i a^2 j_1(ka)(theta_1+i theta_2)=0.

The phase of q is not constant on ANY nonempty relatively open sphere patch. If exp(-i beta)q were real on such a patch, then -sin(beta) omega_1+cos(beta) omega_2=0 there. A nontrivial linear functional vanishes on a great circle with empty relative interior, a contradiction. This complete closed source therefore survives a local phase-nonrigidity test while retaining exactly zero exterior field.

Scope: this is still NOT an actual physical obstacle wall for incidence p_d. Adding its compact zero extension to p_d preserves the original exterior Cauchy pair, but the exterior wall value stays p_d != 0. The missing wall equation has not been solved. The construction refutes only an overbroad source elimination statement depending on zero far field, whole zero interior value, and nonconstant phase density.

## Direct identity for a hypothetical original pair

Suppose D_1,D_2 are actual original admissible obstacles and their physical fields have equal full far fields. Define tilde U_j=U_j in G_j and 0 in closure(D_j), and set z=tilde U_1-tilde U_2. Actual sound-soft traces imply tilde U_j is H^1_loc; normal n_j is outward from D_j into G_j; set q_j=partial_(n_j) U_j from G_j. Integration by parts on each actual exterior gives the exact entire-space distribution identity

    L z = q_1 delta_(boundary D_1) - q_2 delta_(boundary D_2).

No values inside either obstacle are evaluated. Contributions on coincident wall portions combine as distributions. The identity is not a finite face decomposition and permits infinitely many intersections. Equal far fields and exterior uniqueness imply z=0 outside a sufficiently large ball, hence this is a compact nonradiating source difference. Its complete plane-wave moments vanish for every observation direction.

This arrow uses the original pair directly and requires no third obstacle A. It is necessary, but the complete-sphere constructions show why the source moment statement by itself does not eliminate q_1 delta_S1-q_2 delta_S2. The unproved information is that each density is the ACTUAL normal trace produced by the same coefficient-one plane wave on its own connected exterior, simultaneously with its whole original material wall. Arbitrary shell densities cannot be substituted.

Dependencies: smooth trace integration by parts; equality of fields in the unbounded common exterior from the outgoing difference, Rellich and unique continuation. This note supplies no independent proof of those standard scattering foundations and makes no new accepted claim on their authority. The explicit auxiliary calculations are elementary and self-contained.

## Exact first unsupported bridge under attack

Compact nonradiating source difference supported on two genuine zero walls, with the two densities tied to the SAME physical incident wave => the two solids coincide.

It remains possible that the full physical constraints force this bridge. The auxiliary sources do not refute that original assertion. A closure proof must expose precisely which use of the actual two physical Cauchy relations removes the kernel illustrated here.
