# Bounded sphere actual-conormal probe: question and outcome

Worker stage11b, continuation round16. execution_backend: PHAROS.
Status: DOCUMENTED FAILURE TO SETTLE THE PROBE; all new reasoning is
AUTHOR_UNVERIFIED. No fact_submit is authorized or made.
This is not a new theorem, a verified zero, or an original counterexample.

Fix the original real wavenumber k>0 and direction d in S^2 before
choosing an obstacle. The incident field is p(x)=exp(ik d·x), with
coefficient exactly one. For a>0 let D=B_a(0). Its complete sound-soft
total field U=p+s solves (Delta+k^2)U=0 in R^3\closure(D), has zero
trace on the whole sphere, and has outgoing s. The normal nu points
from material to exterior. Put z=ka and t=d·y/a for y on the sphere.
Write j_l,y_l for the spherical Bessel functions, h_l=j_l+i y_l for
the outgoing spherical Hankel function, and P_l for the Legendre
polynomial normalized by P_l(1)=1.

The precise physical question is whether
\[
 B_z(t)=-\frac{i}{z^2}\sum_{l=0}^\infty
                (2l+1)i^l\frac{P_l(t)}{h_l(z)}
\]
has a zero at any real (z,t) in (0,infinity)×[-1,1], or whether it is
nonzero on this entire set. The actual conormal is q(y)=k B_z(t).
All modes, all real positive scales, and both endpoints are included.

Outcome: neither alternative has been established. P.md gives the
full-field normalization, complete explicit tail control, the precise
failure of two proposed noncancellation arguments, the scope of a
primary high-frequency estimate, and the still-unpaid condition for
one decisive all-mode winding test. No candidate physical zero or
candidate parameter rectangle has been identified.

The accepted native inputs are cited only at their actual scopes:
9c6765dbbdd8695f gives generic SHAPES for each fixed original plane;
e069ec44db95bf21 forces an actual conormal-zero circle for an original
exposed-X matching pair. The accepted c9b870abbc056ca4 includes exact
sphere singleton fibers and the explicit C139 P1/P2 input. None
asserts everywhere nonvanishing of the sphere conormal.

For a fixed sphere and frequency, the good-direction set is all S^2
if B_z has no real zero, and empty if B_z has any real zero. An
interior t-zero gives a latitude circle for every direction; an
endpoint zero gives a pole and still prevents transversality. A
finite pole-only zero set nevertheless excludes X by the weaker
consumer of e069. A zero circle is merely a necessary condition for
X, never an actual second obstacle; exact sphere uniqueness remains
accepted. This probe belongs to the U-side necessary-input test,
not to the original-counterexample allocation.

