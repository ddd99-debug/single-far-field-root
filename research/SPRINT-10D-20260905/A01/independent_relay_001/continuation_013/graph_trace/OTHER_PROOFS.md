# Further exact graph tests, whole walls and the physical bridge

These arguments use the conventions of CORE_PROOF.md. All statements are
scoped author candidates; no pending verification is a premise.

## 1. Two vertical frequencies, including a repeated root

### Statement

Let W be an analytic solution of (Delta+k^2)W=0 in a neighborhood of a
real graph z=f(y), where f is C2, real, f(0)=0 and grad f(0)=0. Suppose

    (partial_z-i c1)(partial_z-i c2)W=0,
    c1,c2 real, c1+c2!=0.                              (1)

Then W(y,f(y))=0 near zero forces W=0 near zero. This includes any two
strictly positive vertical frequencies, and includes c1=c2>0. The zero
on the graph need not be regular. No finite-order bound in the transverse
variables is imposed.

For a sphere distribution, the precise spectral hypothesis is
((s-c1)(s-c2))w=0. Mere set-theoretic support on two latitude circles
does not suffice: arbitrary derivatives normal to those circles need
not obey this multiplication equation. A repeated root does allow the
corresponding first generalized vertical component. This distinction
prevents an unjustified extension to arbitrary angular distributions.

### Proof

Write V(y)=W_z(y,f(y)) and G=|grad f|^2. The exact chain rule, Helmholtz
equation and (1) give the following identity even before the trace is zero:

    [Delta_y+k^2+c1 c2(1+G)] W(y,f(y))
       =[2 grad f dot grad+Delta f-i(c1+c2)(1+G)]V.    (2)

To check it, the Laplacian of the trace plus k^2 times the trace is
2 grad f dot grad V+(Delta f)V-(1+G)W_zz on the graph. Equation (1)
is W_zz=i(c1+c2)W_z+c1c2 W, giving (2). Thus the zero trace implies

    [2 grad f dot grad+Delta f-i(c1+c2)(1+G)]V=0.       (3)

There is a finite first nonzero homogeneous term of V unless W=0.
Here is a proof that does not assume analyticity of the C2 graph. If
c1!=c2, the vertical ODE gives W=e^{ic1z}A1(y)+e^{ic2z}A2(y), with
analytic A1,A2. The exact zero trace yields
A2=-e^{i(c1-c2)f}A1 and V=i(c1-c2)e^{ic1f}A1. Unless W=0, A1 has a
finite first nonzero Taylor polynomial. If c1=c2=c, write
W=e^{icz}(A(y)+zB(y)); then A=-fB and V=e^{icf}B, with B analytic.
Again either W=0 or B has a finite first nonzero Taylor polynomial.
Since f(0)=0 and grad f(0)=0, multiplication by these C2 exponential
factors preserves that leading homogeneous term and its first derivatives.

Let V_m be the nonzero term of least degree m. Set H=D^2f(0), a real
symmetric matrix. The leading equation in (3), obtained by y=t x and
dividing by t^m as t tends to zero, is

    [2(Hy) dot grad+tr H-i(c1+c2)]V_m=0.               (4)

Choose real orthogonal coordinates diagonalizing H, with eigenvalues
h1,h2. On the monomial y1^a y2^b the bracket has eigenvalue
2(a h1+b h2)+h1+h2-i(c1+c2), which is never zero. Each coefficient of
V_m is therefore zero, a contradiction. This proves the assertion for
all Taylor degrees simultaneously, not by a finite jet scan.

### A complete bounded-wall consequence

If such a W is entire and nonzero, it cannot vanish on the ENTIRE C2
boundary of any nonempty bounded open set. A maximum of the z coordinate
on its compact closure is a boundary point with horizontal tangent.
Locally the boundary is a C2 critical graph; the theorem applies there,
then analytic continuation gives W=0. No regular-normal-derivative or
Dirichlet-simplicity assumption is needed for this consequence.

### Sharp exact opposing tests

The sum condition is essential: W=sin(kz), with c1=k,c2=-k, vanishes
on the exact critical plane z=0. Its support contains opposite poles.

Strict positivity of the normal spectrum in the staged flat theorem
cannot be replaced by nonnegativity for distributions. At k=1, the
single derivative-atom field

    W=(z-3x/4) exp(i(4x+3z)/5)                        (5)

solves Helmholtz because (4/5)(-3/4)+3/5=0. It has one carrier
omega=(4/5,0,3/5), with an angular tangential derivative producing the
linear prefactor. Its exact real zero set is the plane z=3x/4.
The unit normal (-3/5,0,4/5) has zero carrier component. Its slope is
exactly (3/5)/(4/5)=3/4, the equality case of the staged cap slope bound.
This is a true global zero-plane countertest, not an LG counterexample:
the tangent-normal frequency is zero, not positive, and the graph has
nonzero slope in the positive-frequency coordinates. It cannot contain
the whole boundary of a bounded open set: a vertical interior line has
two distinct boundary endpoints, whereas this plane allows only one
zero height on that line.

## 2. A concrete three-level jet counterattack and its first failed term

This example tests the limitation of (1), not the full LG conclusion.
Set k=1, u=1/pi and c=(1/3,2/3,1). Let sigma_c be normalized uniform
measure on the latitude s=c (the last is the north-pole atom). Its field
is B_c(r,z)=J0(sqrt(1-c^2)r)e^{icz}. Choose

    a1=-9u^2-(15/2)i u,
    a2=18u^2+12i u,
    a3=-9u^2-(9/2)i u,
    W=sum_j a_j B_(c_j).                             (6)

This is an actual finite complex measure on three latitudes in s>=1/3.
The exact moments are M0=sum a=0, M1=sum ca=i/pi and
M2=sum c^2 a=-2/pi^2. Consequently W(0)=0, W_z(0)=-1/pi,
W_zz(0)=2/pi^2, W_xx(0)=W_yy(0)=-1/pi^2, and every other first/second
derivative required by axial symmetry is zero. These match the complete
order-two jet of sin(|x+pi e_z|)/|x+pi e_z| at zero.

On the actual spherical graph f(r)=sqrt(pi^2-r^2)-pi, the r^0 and r^2
trace coefficients vanish. Expansion of J0 and the exponential gives
the FIRST nonzero possible remaining coefficient, at r^4, exactly as

    -29/(96pi^2)+3/(8pi^4)
         +i[1/(2pi^3)-5/(144pi)].                     (7)

The imaginary part is strictly positive; the retained Arb enclosure is
0.005073340612995901830482987221190569155250... . The exact rational
symbolic calculation and a direct interval evaluation are in
check_graph_mechanisms.py. Thus the spherical trace is NOT identically
zero. This example realizes the finite-jet warning explicitly with
three heights; it does not supply an exact curved zero wall.

For reproducibility, the r^4 coefficient before substituting moments is
(M0-2M2+M4)/64+i(M1-M3)/(8pi)-M2/(8pi^2)-i M1/(8pi^3).
The three frequencies obey c^3-2c^2+(11/9)c-2/9=0, giving the moments
M3=-4/pi^2-11i/(9pi), M4=-50/(9pi^2)-20i/(9pi), and hence (7).

## 3. No spherical zero wall at any radius for a proper angular support

### Statement

Let g be any finite-order distribution on the unit sphere whose support
misses a nonempty relatively open set. If W_g vanishes on a nonempty
open patch of ANY real sphere of radius R>0, with any center, then g=0.
No simplicity or multiplicity restriction on k^2 is assumed.

### Proof

Translation multiplies g by a nonvanishing smooth exponential and does
not change its support, so put the center at zero. The trace is analytic
on the connected physical sphere; an open zero patch implies zero on
the whole sphere. Choose a real orthonormal spherical-harmonic basis
Y_(l,m) for ordinary surface area and set g_(l,m)=g(Y_(l,m)). For each
degree l,m, direct integration of the plane-wave kernel, or separation
of its regular radial ODE and its leading Taylor term at zero, gives

    [W_g(R theta)]_(l,m)=4pi i^l j_l(kR) g_(l,m)      (8)

in the ordinary-area normalization: the left coefficient is the integral
of W_g(R theta)Y_(l,m)(theta) over the sphere. The scalar multiplier is nonzero except
at the zeros of j_l. Formula (8) remains valid for distributions, by
pairing the smooth kernel against each harmonic before applying g.
Completeness of the harmonics for distributions follows, for example,
from repeated spherical-Laplacian estimates on smooth test functions
and their convergent harmonic expansions.

Only finitely many l can have j_l(kR)=0. Indeed such a zero would give
the nonzero regular radial function v(r)=j_l(kr), v(R)=0, satisfying

    integral_0^R [r^2|v'|^2+l(l+1)|v|^2]dr
            =k^2 integral_0^R r^2|v|^2dr.             (9)

The boundary term at zero vanishes by regularity v=O(r^l). If
l(l+1)>=k^2R^2, the inequality r^2<R^2 on the interior and the
nonnegative derivative term make (9) impossible. Thus all but finitely
many g_(l,m) vanish. The distribution g is a finite spherical-harmonic
sum, hence an analytic function. Its missing open support patch forces
that function to be zero, and analytic continuation gives g=0.

This proves exact LG for a spherical graph patch whenever its associated
angular support is proper. It handles every radius and every possible
finite collection of resonant harmonic degrees, extending the staged
first-radial-sphere test without a general simplicity assertion.

## 4. A direct entire-wave bridge to the physical problem is impossible

### Statement with original admissibility

Let D be any nonempty admissible obstacle from the original problem,
with connected exterior, coefficient-one incident plane p_d and physical
outgoing sound-soft total field U_D. There is NO entire Helmholtz
solution E which agrees with U_D on any nonempty open subset of G_D.
This includes a proposed entire strict-cap representation of U_D on an
open difference region lying in G_D.

### Proof

Both E and U_D are analytic Helmholtz solutions in the connected open
set G_D. Coincidence on an open subset therefore gives E=U_D throughout
G_D. Set V=E-p_d. This is an entire Helmholtz solution and equals the
outgoing scattered field outside a ball containing D.

An entire outgoing Helmholtz solution is zero. To verify that standard
fact explicitly, project V(r theta) onto each spherical harmonic. The
regular radial ODE at r=0 makes its coefficient A_(l,m) j_l(kr).
Outgoing Sommerfeld radiation outside a ball makes the same coefficient
B_(l,m) h_l^(1)(kr). The regular j_l is half the sum of the outgoing
and incoming Hankel functions; their Wronskian is nonzero on r>0.
Hence the two radial expressions can agree on an interval only if both
coefficients are zero. This holds at every l,m, so V=0 by harmonic
completeness. Equivalently this is the usual entire-outgoing uniqueness
lemma; no cancellation among a finite set of far-field modes is used.

Thus E=p_d. Taking the boundary trace from G_D would give p_d=0 on
partial D, but |p_d(x)|=1 at every real x and the nonempty bounded smooth
obstacle has nonempty boundary. This contradiction proves the statement.

The theorem does not imply original uniqueness A. Two physical total
fields with equal far fields may share a non-entire analytic continuation
whose singularities remain inside the obstacles. What it DOES rule out
is the suggested direct identification with an entire strict-cap wave,
even on an open piece of an exterior difference region. Such an equality
would be false, not merely a missing convenient assumption. A different
indirect implication from an entire-wave theorem would require its own
explicit argument; none is claimed here.

## 5. Combined endpoint boundary

CORE_PROOF proves (LG) for definite quadratic graphs and arbitrary
finite-order cap distributions, with a genuine full-sphere measure
counterattack when the pole restriction is removed. This file proves
the two-frequency theorem and complete bounded-wall consequence, the
sharp derivative-atom plane example, an explicit finite-jet failure,
the all-radius spherical-wall theorem, and the direct physical bridge
obstruction. The bounded helper proves additional exact single-atom
polynomial graph cases with all amplitude degrees.

The one first open LG arrow is the arbitrary positive-branch distribution
on a general exact real analytic critical graph outside these classes.
No counterexample satisfying ALL LG hypotheses has been found. A local
counterexample, if found later, would still require a whole bounded wall
to settle the auxiliary bounded-wall question. An auxiliary wall result
would still not by itself resolve the original physical alternatives.
Neither original A nor B is proved by this packet.
