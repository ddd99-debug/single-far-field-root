# Actual own-fluid union and the first unpaid comparison

Author stage11r2b, controlled round04, 2026-10-14. AUTHOR_UNVERIFIED.
This is a working whole-method derivation. No native submission is authorized.
The frozen round02 endpoint packet and accepted round03 packet are unchanged.

## 1. Lawful local gluing, including all four sectors

Use the original pair, fixed coefficient-one incident plane and exposed
orthogonal edge of accepted e134fee5ad2d6fa8. Let Phi(t,X,Y) be the actual
tube, and put y1=Y-f1(t,X), y2=X+f2(t,Y). After shrinking the tube,
(t,y1,y2) is a smooth chart. Its inverse in physical space is denoted Psi.
The local own fluids are y1>0 and y2>0. The local common positive quadrant
is connected and meets E, hence lies in E. Consequently the actual fields
define ONE field U on

    O = Psi({y1>0 or y2>0}).                              (F1)

Set U=U1 on y1>0 and U=U2 on y2>0. Equality on the overlap follows only
from equality on E. This is a smooth Helmholtz solution on O, real
analytic at each interior physical point. It asserts no equality on any
other component of G1 intersect G2. The missing sector y1<0,y2<0 remains
material for both obstacles and is NOT part of O.

The positive half of wall 1 (y1=0,y2>0) is an interior zero sheet of U2;
its value, all derivatives and conormal trace agree with U1's boundary
limits. The analogous statement holds for wall 2. On the negative half
of wall 1 (y1=0,y2<0) only the actual U1-side Cauchy traces are supplied;
on the negative half of wall 2 only U2-side traces are supplied. No
opposite-material Cauchy solution has been paid. Both negative half
walls are the boundary of O. At the edge their full jets agree by the
accepted common-jet entrance.

Let V=U composed with Psi, J=abs(det D Psi), and
A=J (D Psi)^(-1)(D Psi)^(-T). The complete flattened equation is

    div(A grad V) + k^2 J V = 0 in {y1>0 or y2>0}.        (F2)

A is real smooth symmetric and uniformly positive definite on a fixed
small chart; J is real smooth positive. The equality is the change of
variables of the weak Helmholtz equation, with every metric coefficient
retained. Analyticity in physical interior points does not make A, J,
the edge trace or the wall graphs analytic in these smooth coordinates.

Extend U by zero only as a distribution across the missing sector, writing
U0=1_O U in a smaller physical neighborhood. For compactly supported
smooth test functions phi, Green's identity gives exactly

    (Delta+k^2) U0 = q1 dS|Sigma1_minus
                           + q2 dS|Sigma2_minus.         (F3)

Here Sigma1_minus is y1=0,y2<0, Sigma2_minus is y2=0,y1<0,
and qi is the original material-to-own-fluid conormal source. The sign
is plus because the outward normal of O on that half wall is -nu_i.
There is no source on a positive wall half: it is an interior nodal
sheet with matching Cauchy traces. There is no line source at the edge:
the zero-trace extension is H1_loc, the actual fields and gradients are
bounded, and an excised edge-tube flux tends to zero with its area.

Thus an interior estimate applied to U0 has the TWO explicit surface
sources in (F3). A boundary estimate applied directly to O instead sees
a reentrant angle 3pi/2, not a C1 boundary. Applying an own-fluid smooth
boundary estimate separately remains lawful.

## 2. What a full-field continuation estimate would still have to pay

At a regular-C genuine zero-arc endpoint, let n and the lower source
matrix Ji(t) have exactly the meaning in frozen round02
ENDPOINT_STATEMENT.md. The rank-two branch and its superpolynomial
transfer cost are author-level conclusions there, not accepted facts.
Any proposed full-field or full-Cauchy estimate must first identify how
its observation norm is bounded by the finite lower source observation
|Ji(t)v|. The full conormal trace contains, on the zero-arc side,

    q1(t,r) = n A(t) r^(n-1) + O(r^n),
    q2(t,r) = -n(-1)^(n/2) A(t) r^(n-1) + O(r^n),       (F4)

with all lower coefficients zero there and flat at the endpoint. The
nonzero endpoint vectors (A(0),A'(0)) are not measured by Ji. A frequency
bound for U or a Cauchy norm of the ENTIRE qi therefore does not itself
give the required bound for Ji. This conversion is the first unpaid
comparison, before any use of a three-ball or Carleman constant.

The accepted local diagnostic in 2c98210dc59fde04, proof Section 10,
already provides exact own-fluid Helmholtz solutions on such a union
with smooth nonanalytic wall germs and no analytic full-neighborhood
extension. It is only a local diagnostic and does not realize the
current endpoint or a global scattering counterpair. Its relevance is
solely that analytic filling of the missing sector is unavailable as
a general theorem from these local hypotheses.

Next tests: read an exact boundary frequency theorem at its real domain
scope, and derive complete current transport across all real nodal sheets
without dividing by a physical amplitude at its zeros.
