# B004 — test of A009's actual fixed-B ray against its full target

AUTHOR_RESEARCH counterattack, not independent acceptance of A005–A009.
Those files were read FULL. The distinction below concerns their stated
actual output and does not deny their nonzero local response construction.

## 1. Physical ray and target

A009 holds B physically fixed and uses a supported actual corrugation of A.
Its proposed normalized whole outgoing/Cauchy increment is

    G_A=(i/4) T_A[rho_A/conjugate(q_A)],
    rho_A=div(M_A J_A),

with no lost angular modes. On the fixed B wall the corresponding complete
Cauchy increment is the outgoing continuation of this same field. Its target
would be minus the ACTUAL original residual F=F_A-F_B, equivalently the
negative complete fixed-B Cauchy mismatch. This target is not a free trace.

## 2. The ray is outside the single-wall first-jet range, but not the optical tangent

A007 correctly distinguishes two facts. If rho_A is nonzero, far-field
uniqueness shows G_A is not an EXACT ordinary real first-jet direction at A:
its source is perpendicular to q_A rather than a real multiple of q_A.
Nevertheless its divergence form gives

    ell_A(G_A)=0,
    ell_A(v)=Im v(d)-2c Re integral conjugate(F_A) v,
    c=k/(16 pi^2).

Here the complete mixed flux formula is ell_A(T_A z)=Im integral q_A-bar z;
for this z the integral is (1/4) integral rho_A=0. No norm estimate using
unbounded point evaluation on L2 is made.

For the TWO ACTUAL base responses, the exact optical identity implies

    ell_A(F_A-F_B)=-c||F_A-F_B||^2.                    (4.1)

Hence if F is nonzero, G_A cannot equal -F, nor any nonzero real multiple of
F. The same applies to every finite positive combination of such fixed-A
generated rays. This remains true even though these rays are not exact real
first jets. Escaping that smaller range does not escape the actual lossless
tangent constraint.

This is an APPLICATION of the old optical chord obstruction to the newly
specified nonlinear ray, not a new obstruction to CB matching. It does NOT
preclude a strict descent direction, a curved finite path, or simultaneous
two-wall motion with its necessary common response drift. In particular
it does not justify discarding A009's full Cauchy estimate.

## 3. What is actually paid and what is not

A005 and A008 give author derivations for a full outgoing norm limit and a
polynomial strong-forward remainder. A009 strengthens the observation norm
before choosing its amplitude, so it does not infer strong B traces by
unstable continuation from a small far field. That distinction is correct.
The physical A_N keep their original positive separation from FIXED B and
approach the same A in all smooth norms; this is not a diagonal pair limit.

The normalized whole moving-B trace is a different object. When B moves,
the first term h_B(q_B+Lambda_B f) is present on its wall and need not be
small at the far-field quadratic scale. A009 explicitly retains that failure.
It therefore establishes no same-scale joint moving-wall Cauchy correction.

B's two-wall target test remains B002–B003: use the actual signed cone and
its residual-generated polar. Neither the existence of a nonzero local ray
nor A007's exact first-jet separation proves that this paired cone contains
the needed residual direction. The first unpaid useful-correction arrow
is unchanged. No actual near-root or terminal contribution follows.

## Reproduction and status

Reproduce (4.1) by substituting Im F_j(d)=c||F_j||^2 and expanding the full
L2 square. Check the COMPLETE boundary source before invoking outgoing
uniqueness. This uses actual p, both actual F_j and no arbitrary-load example.
Known identity applied to a specific new trial: REUSE/METHOD_DIAGNOSTIC.
NOT_SUBMITTED; NOT_FORMALIZED.
