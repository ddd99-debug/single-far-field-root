# R004 A: reconstruction of NEW_PROBE on actual one-sided charts

RH_MODE=RETHLAS_ONLY. AUTHOR_RESEARCH. This pays the local chart premise
and preserves the precise failure of a stronger zero-constant argument.
It does not present an extra invariant as a branch exclusion.

## Hypotheses and dependencies

Use the same actual X, connected normalized S, canonical R, and original
two phases of R002 M004. Use the exact forms/primitives and constants of
R003 M002 and B/SOURCE_ACTION_002. The full original source traces are
the logarithmic plus regular formulas of R002 N2b and M008. These bodies
were read in full; all regular terms and the original p remain present.

Write P=(z-a0)(w-conjugate(a0)). At a finite point of closure(Omega),
P is nonzero because a0 lies strictly inside the material. Choose a
holomorphic local logarithm L0 on a whole sufficiently small ball.

## 1. Bounded primitives on the genuine reference product chart

At each source coordinate choose a smooth tubular map from an open
rectangle of tangential/normal variables into a neighborhood of the
smooth Jordan curve. The fluid part corresponds to positive normal
coordinate. At an interior coordinate take an ordinary disk. Shrink
to a smaller product chart whose closure lies inside the larger such
chart. The maps and their inverses have bounded first derivatives.

Two fluid points in the smaller chart can therefore be joined in the
larger fluid product by the image of a straight segment in flattened
coordinates. Its length is at most a fixed constant times their
Euclidean distance. If a boundary endpoint is used, approximate it
from positive normal coordinate. No path crosses material, and no
boundary path or rectifiable path on S is assumed.

The reference fields are

    u0=V-H L0/(4pi),  v0=V#-H# L0/(4pi).

R002's source integrals give a C1 extension to the one-sided product
closure. Indeed the source logarithms are separate sums, never products
of two singular logarithms. A source-local derivative has one Cauchy
kernel. Subtracting the smooth density at the nearest contour point
makes the local quotient uniformly bounded; further source derivatives
can be transferred to the density by integration by parts. The other
characteristic variable is a smooth parameter in these estimates.
Consequently coefficients of omega=alpha(u0,v0) and of
gamma=alpha(u0,H#)-alpha(v0,H) are bounded and continuous in the larger
one-sided chart.

On the reference lift (z,w,L0), the actual global primitives Psi,Sigma
restrict to single-valued holomorphic functions. Integrating their
bounded differential coefficients along the foregoing short paths
gives a uniform Lipschitz bound for their differences. Fixing one
interior point fixes their finite values, hence bounds Psi and Sigma
uniformly on the smaller chart and yields unique continuous boundary
traces. This argument also bounds J=Sigma-2B and does not alter B.

The constants in these bounds depend on the reference lift and its
actual original normalization. They need not be uniform across
arbitrarily many deck sheets. That uniformity is not used below.

## 2. Exact integer and quadratic equation

On any connected portion of the SAME S inside the ball,

    n=(R-L0)/(2pi i)

is an integer and constant. The actual source and M002 deck identities
give, with psi0 and j0 the reference primitive restrictions,

    u0-i nH/2=0,  v0-i nH#/2=0,
    psi0-i n j0/2-n^2 K/4=0.                           (P1)

All signs follow from the positive z deck U -> U-iH/2 and
Psi(T_nQ)=Psi(Q)-i nJ(Q)/2-n^2K(Q)/4. For n nonzero,

    |H|+|H#| <= 2(|u0|+|v0|)/|n|,
    K=4psi0/n^2-2i j0/n.                               (P2)

Thus the entire triple tends to zero at any finite base accumulation
of unbounded actual n. No integer is selected after the limiting point.

## 3. The precise conditional isolated-zero barrier

If b is an isolated common zero of the ENTIRE triple H,H#,K in a full
complex neighborhood, choose a sphere about b on which their summed
moduli have positive minimum m. Take its whole closure inside the
smaller chart from section 1, so (P2) gives C/|n| on its true exterior
part. Fix an anchor on the same connected S outside the ball.

For any actual point inside, follow a path on S to that anchor until
its first sphere exit. The local integer stays constant before exit,
and that exit lies in the true fluid product. Hence |n|<=C/m if nonzero.
The bounded L0 then bounds R throughout the interior. Finite angular
arrival traces inherit this bound from their actual tails. This is
exactly NEW_PROBE's claimed conditional barrier, with the required
one-sided product paths now explicit.

The assumption is isolation in the full complex sphere; isolation only
on the source torus does not supply m. No conclusion establishes that
all relevant triple zeros are isolated for the original source.

## 4. Component constant and cubic flatness

On any smooth connected common component, dK=alpha(H,H#)=0. Constancy
there follows by path integration, and extends by continuity to its
local closure. To pass between smooth branches of a singular analytic
component one may normalize the curve and use connectedness of its
local irreducible normalization; no smoothness of the source torus is
confused with complex analyticity.

Where a common component has a reduced local defining function chi
and H=chi h, H#=chi g, direct expansion gives

    dK=chi^2 alpha(h,g).

If its actual constant is kappa, use holomorphic coordinates (chi,tau)
and integrate the chi derivative to obtain K-kappa=chi^3 k0, with
holomorphic k0. The multiplicative coefficient is not renormalizable.

## 5. Why zero constant still gives no local no-access theorem

Give the proposed argument every favorable local condition: suppose
one has a smooth common component, h is bounded away from zero, its
actual constant kappa is zero, and an actual high-sheet sequence in
the above one-sided chart tends to it. The first phase equation gives
chi=O(1/n), and cubic flatness gives n^2 K=O(1/n). Thus (P1) yields

    j0=O(1/n),  psi0-i n j0/2=O(1/n).                  (P3)

The reference value of J tends to zero, but n j0 need not tend to
zero. It may balance a nonzero limiting psi0. This is the first unpaid
line of a further-primitives closure: deleting n j0 from (P3) is no
more justified than deleting n DH in the old endpoint-jet attempt.

The full coefficients of j0 are built from u0,v0 and their source
derivatives; their regular remainders have not disappeared. Without
a source-specific estimate that makes the scaled term vanish, no
contradiction with (P1) follows. Adding the zero condition J(b)=0 to
the description is not reported as a terminal advance.

## Scope and reproduction

These arguments reconstruct NEW_PROBE(1)-(6), including the genuine
product charts. They preserve all actual constants, phases, source
jumps and arrival integers. They prove neither corner-only tail
exclusion nor mixed-face exclusion. General N2, X2 and CB2D remain
unresolved. Reproduce the product path estimate, the exact deck signs,
the first-exit integer argument, and the scaled term in (P3).
