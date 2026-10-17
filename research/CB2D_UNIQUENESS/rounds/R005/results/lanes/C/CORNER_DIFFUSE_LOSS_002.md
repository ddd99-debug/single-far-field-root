# C / R005 / corner-only losses must have unequal singular-continuous parts

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. Conditional consequence of the same actual source component and the new root atomic-balance calculation. This is not C or N2 closure.

## Statement and exact hypotheses

Assume the original strict nested equal-data pair, its SAME connected normalized S and canonical R, and R003's actual disk cover pi based at a physical outer-wall point. Assume additionally mu(Mixed)=0. Let g be the Green function at infinity of G=C\cl(D_-), constructed exactly in R003 M006 as

    g(z)=log|z-a0|-h(z),

where h is the bounded harmonic extension of log|z-a0| to the compactified exterior. Pull back g(z) and g(conjugate(w)) to the disk. Their positive Herglotz measures tau_z and tau_w are purely singular. If the actual-source atomic balance of root M_ATOMIC_COORDINATE_BALANCE_001 holds, then

    (tau_z)_atom=(tau_w)_atom,
    (tau_z)_sc != (tau_w)_sc.                             (1)

Here sc denotes the singular-continuous part. In particular the positive defect cannot be supported by matched atoms alone. This does NOT say the matched atomic part vanishes. The two singular-continuous parts have equal total masses but different distributions; in particular both have positive total mass.

## Dependencies and full proof

R002 M004 supplies the same S, original compact physical Gamma_+ loop, and logarithmic winding (1,-1). R003 angular and M006 bodies were read completely, including their actual-mu and positive g definitions. Root M_ATOMIC_COORDINATE_BALANCE_001 was also read completely; this note does not independently promote it. Its equality is at the SAME disk point, which is essential. No unbounded source-kernel integral is used here.

Because g>0 and harmonic on G, its two disk pullbacks are positive harmonic. Their representing measures exist by the elementary circle-measure proof in the root atomic draft. At almost every actual angular arrival, both coordinates lie on their source boundaries under corner-only, and continuity gives g(z_b)=g(conjugate(w_b))=0. The finite-measure Poisson differentiation theorem therefore makes both representing measures purely singular.

The positive logarithmic coordinate Re L_z=log(|z-a0|/rho) differs from g(z) by h(z)-log rho, which is bounded harmonic. A bounded harmonic disk function is the Poisson integral of an L-infinity boundary function, so this subtraction changes only the absolutely continuous representing part. The singular parts, in particular every atom, are unchanged. The same holds for w. Root atomic balance therefore gives the first equality in (1).

Suppose for contradiction that the singular-continuous parts were also equal. Then tau_z=tau_w, hence

    g(z(pi(zeta)))=g(conjugate(w(pi(zeta))))             (2)

throughout the disk. Surjectivity of the cover makes this equality hold throughout S.

We now use the physical closed outer wall, not a coordinate projection properness assumption. The bounded h extends harmonically through infinity in the inverted coordinate. Its holomorphic differential h_x-i h_y has zero period around a large circle, since near infinity its primitive has a convergent negative-power expansion plus a constant. Every loop of G is homologous to an integer multiple of that circle. Therefore h has a single-valued harmonic conjugate on G; write H for a holomorphic function with Re H=h.

A local holomorphic complex Green potential is

    Ghol(z)=log(z-a0)-H(z).

It gains +2pi i around the positively oriented original Gamma_+ loop. Its reflected counterpart Ghol#(w), with real part g(conjugate(w)), gains -2pi i along the same physical loop because w=conjugate(z) traverses the conjugate loop clockwise. Both H compositions have zero period. Consequently their difference has increment

    +4pi i                                                     (3)

along that actual closed loop of S. The original full wall and its normalization lift are exactly the R002 starting loop; the calculation does not introduce a replacement curve.

But (2) says that the real part of the difference of the two local holomorphic Green potentials is identically zero. Their derivative must therefore vanish identically. Its integral around every closed loop is zero, contradicting (3). This proves the second inequality in (1).

At the physical base point the two positive harmonics both equal g(z0), so tau_z(T)=tau_w(T). Their common atomic part has the same total mass. The remaining singular-continuous masses are consequently equal. Since the measures differ, these masses are positive. This proves the final statement.

## First unpaid line and limitation

The first unpaid line of this route is exclusion of the unequal continuous singular losses by the full actual source equations. Atomic balance and period topology do not exclude that residual. No estimate on the actual integer N follows from (1) alone. M remains a separate unresolved obligation, and X2 is not treated.

Reproduce the subtraction of the bounded harmonic h, the unchanged singular parts, and the +2pi/-2pi periods on the original physical loop. No exterior conformal mapping or finite topology of S is needed, and no assumption E|N|<infinity is used.
