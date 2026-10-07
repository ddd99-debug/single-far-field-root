Run_id: 20260908T165126Z_eb374a6767fb. Statement: Fix \(k>0\), \(d\in S^2\), distinct real points \(a_1,a_2\in\mathbb R^3\),
and nonzero complex numbers \(c_1,c_2\). Define
\[
 r_j(x)=|x-a_j|,\qquad
 U(x)=e^{ikd\cdot x}
       +c_1\frac{e^{ikr_1(x)}}{r_1(x)}
       +c_2\frac{e^{ikr_2(x)}}{r_2(x)}
       \quad(x\ne a_1,a_2).                              \tag{1.1}
\]

**Theorem.** The zero set of \(U\) contains no nonempty embedded
\(C^1\) two-dimensional surface patch disjoint from the two centers.
There is no restriction on the direction of the center axis relative
to \(d\), or on the nonzero complex coefficients.

Consequently this exact two-monopole ansatz cannot be the physical total
field of any bounded nonempty open \(C^\infty\) sound-soft obstacle
\(D\) containing \(a_1,a_2\), with connected exterior and zero Dirichlet
data on its entire boundary. The obstacle and its boundary need not be
connected. The incident plane in this statement always has coefficient
one.

The earlier one-center finite-multipole result already covers the
degenerate case with one coefficient zero. The new theorem treats two
distinct active centers. It does not claim the same conclusion for
three or more active centers, finite higher multipoles at multiple
centers, complex centers, or infinite outgoing expansions.. Proof:
# Two distinct real monopole centers cannot produce a plane-wave zero surface

Contract A_INDEPENDENT_RELAY_V1_20260908. A-only independent author candidate,
2026-09-09. No native verifier is called by this packet.
The original unrestricted obstacle problem remains open.

## 1. Complete scoped statement

Fix \(k>0\), \(d\in S^2\), distinct real points \(a_1,a_2\in\mathbb R^3\),
and nonzero complex numbers \(c_1,c_2\). Define
\[
 r_j(x)=|x-a_j|,\qquad
 U(x)=e^{ikd\cdot x}
       +c_1\frac{e^{ikr_1(x)}}{r_1(x)}
       +c_2\frac{e^{ikr_2(x)}}{r_2(x)}
       \quad(x\ne a_1,a_2).                              \tag{1.1}
\]

**Theorem.** The zero set of \(U\) contains no nonempty embedded
\(C^1\) two-dimensional surface patch disjoint from the two centers.
There is no restriction on the direction of the center axis relative
to \(d\), or on the nonzero complex coefficients.

Consequently this exact two-monopole ansatz cannot be the physical total
field of any bounded nonempty open \(C^\infty\) sound-soft obstacle
\(D\) containing \(a_1,a_2\), with connected exterior and zero Dirichlet
data on its entire boundary. The obstacle and its boundary need not be
connected. The incident plane in this statement always has coefficient
one.

The earlier one-center finite-multipole result already covers the
degenerate case with one coefficient zero. The new theorem treats two
distinct active centers. It does not claim the same conclusion for
three or more active centers, finite higher multipoles at multiple
centers, complex centers, or infinite outgoing expansions.

## 2. Two auxiliary algebraic facts, with their precise use

A Nash function here means a real analytic function satisfying a
nonzero polynomial relation with its coordinates. Real and complex
polynomial coefficients may be arbitrary constants.

We use finite analytic semialgebraic stratification and the fact that
projections of semialgebraic sets are semialgebraic. These are stated in
Zaitsev, *Formal and finite order equivalences*, Proposition 3.2 and
Theorem 3.4, printed page 3. The analytic-semialgebraic graph criterion
for a Nash function is Ishikawa--Yamashita, *Leibniz complexity of Nash
functions on differentiations*, Lemma 2.2, printed pages 4--5. Their
applicable statements were checked in the primary manuscripts.
[Zaitsev](https://arxiv.org/pdf/0912.1869),
[Ishikawa--Yamashita](https://arxiv.org/pdf/1509.08261).

**Lemma 2.1 (extract a Nash patch).**
Let \(X\subset\mathbb R^3\) be a connected semialgebraic open set, and
let \(A\) be a real analytic semialgebraic function on \(X\) that is
not identically zero. Every embedded \(C^1\) two-dimensional surface
patch contained in \(\{A=0\}\) has a smaller nonempty subpatch admitting
Nash local parametrizations.

**Proof.** Stratify \(\{A=0\}\) into finitely many analytic semialgebraic
manifolds. No stratum has dimension three: such a stratum would be
open, contradicting nontriviality of \(A\) on connected \(X\).
Each stratum is a countable union of compact subsets, using relatively
compact coordinate neighborhoods and compact exhaustions. Their
intersections with a small closed coordinate disk of the given surface
are closed and cover it. Baire's theorem gives a nonempty relatively
open part of that disk contained in one compact subset, hence in one
stratum. Shrink into the disk's interior. A stratum of dimension less
than two cannot contain that \(C^1\) surface patch, by tangent-space
dimension. The stratum therefore has dimension two, and the inclusion
of the patch into it is locally open by the inverse function theorem.

At a point of this stratum, project onto its tangent two-plane. On a
sufficiently small semialgebraic neighborhood this is an analytic
diffeomorphism onto an open semialgebraic set. Its inverse graph is
semialgebraic by projection of the original semialgebraic graph. After
restriction to a small coordinate ball, the graph criterion makes its
coordinate functions Nash. Shrink this chart into the original open
surface subpatch. QED.

**Lemma 2.2 (algebraic exponential).**
If \(H,G\) are holomorphic Nash germs and \(e^H=G\), then \(H\) is
constant. In particular, if real analytic Nash functions \(h,g\) on a
connected real coordinate ball obey \(e^{ikh}=g\), then \(h\) is constant.
This special case is covered by Huang--Yuan, *Submanifolds of Hermitian
symmetric spaces*, Lemma 2.2, printed page 5.
[Huang--Yuan](https://arxiv.org/pdf/1410.3556).

For completeness, restrict a hypothetically nonconstant \(H\) to a
generic complex line. The algebraic functions \(H,G\) become meromorphic
on a common compact normalized algebraic covering of that line's
Riemann sphere. The identity gives \(dG/G=dH\) by meromorphic
continuation. A nonconstant meromorphic \(H\) on a compact surface has
a pole; there \(dH\) has pole order at least two, whereas \(dG/G\) has
only simple poles. This is impossible. Real Nash germs extend
holomorphically with their polynomial identities, and the real-open
exponential identity extends holomorphically, proving the last claim.

In both uses below, a nontrivial algebraic constraint is established
BEFORE invoking Lemma 2.1. No algebraicity or analyticity of an arbitrary
initial zero surface is assumed.

## 3. The necessary rank condition

Write
\[
 p=e^{ikz},\quad z=d\cdot x,\qquad
 u_1=c_1e^{ikr}/r,\quad u_2=c_2e^{iks}/s,
 \quad r=r_1,\ s=r_2.                                   \tag{3.1}
\]
If \(U=p+u_1+u_2\) vanishes on an embedded \(C^1\) surface \(S\),
both differentials \(d(\operatorname{Re}U)\) and
\(d(\operatorname{Im}U)\) annihilate its two-dimensional tangent
space. Thus
\[
 \operatorname{rank}_{\mathbb R}
       d(\operatorname{Re}U,\operatorname{Im}U)\le1
       \quad\text{at every point of }S.                  \tag{3.2}
\]
This is invariant under any real coordinate change. We will use (3.2)
together with the exact zero equation and \(|p|=1\), not in place of them.

## 4. Center axis not parallel to the incident direction

Assume \(a_2-a_1\) is not parallel to \(d\), and put
\[
 Q=a_1+\operatorname{span}(a_2-a_1,d).
 \tag{4.1}
\]
This is a real plane containing both centers.
An open surface patch contained in \(Q\) would be locally open in that
plane. The restriction of \(U\) is real analytic on
\(Q\setminus\{a_1,a_2\}\), which is connected, and would therefore
vanish on the entire punctured plane. Along a ray in that plane at
infinity, however, \(|p|=1\) and \(u_1+u_2=O(|x|^{-1})\).
This is impossible.

Any putative zero surface therefore has a nonempty subpatch off \(Q\).
There \((z,r,s)\) are local real coordinates. Indeed
\[
 \det(\nabla z,\nabla r,\nabla s)
 =d\cdot\frac{(x-a_1)\times(x-a_2)}{rs}
 \ne0\quad(x\notin Q).                                  \tag{4.2}
\]
In these coordinates the three complex derivatives are
\[
 U_z=ikp\ne0,\qquad
 U_r=(ik-r^{-1})u_1,\qquad
 U_s=(ik-s^{-1})u_2.                                    \tag{4.3}
\]
Condition (3.2) implies that \(U_r/U_z\) and \(U_s/U_z\) are real.
Put \(v_1=u_1/p,\ v_2=u_2/p\). The zero equation is
\(v_1+v_2=-1\). Write \(v_1=X+iY\), so \(v_2=-1-X-iY\).
The two real-ratio conditions are exactly
\[
 Y+\frac{X}{kr}=0,\qquad
 -Y-\frac{1+X}{ks}=0.                                   \tag{4.4}
\]
If \(r=s\), these equations are inconsistent. Otherwise they give
\[
 v_1=\frac{r-i/k}{s-r},\qquad
 v_2=-\frac{s-i/k}{s-r}.                                 \tag{4.5}
\]

Let \(A=|c_1|^2>0\). Taking the modulus of the first identity and using
\(|p|=1\) gives the necessary algebraic constraint
\[
 \mathcal A(x)
   :=A(s-r)^2-r^2(r^2+k^{-2})=0.                         \tag{4.6}
\]
It is a real analytic semialgebraic function on the connected open set
\(X_0=\mathbb R^3\setminus\{a_1,a_2\}\).
It is not identically zero. In fact \(|s-r|\le|a_2-a_1|\), while
\(r\to\infty\) makes the negative term in (4.6) grow like \(-r^4\).

Apply Lemma 2.1 inside the zero subpatch off \(Q\) (and with \(r\ne s\)).
The smaller subpatch has Nash coordinates; all of \(z,r,s\) are Nash
functions on it. Formula (4.5) gives two exact phase identities there:
\[
 e^{ik(r-z)}=\frac{r(r-i/k)}{c_1(s-r)},\qquad
 e^{ik(s-z)}=-\frac{s(s-i/k)}{c_2(s-r)}.                  \tag{4.7}
\]
Both right sides are holomorphic Nash germs after shrinking the chart;
their real denominators are nonzero on the chosen patch.
Lemma 2.2 forces \(r-z\) and \(s-z\) to be constant.

This is incompatible with a two-dimensional patch in the local
coordinates \((z,r,s)\): the two independent linear constraints
\(r-z=b_1,\ s-z=b_2\) leave a one-dimensional affine line.
Equivalently their two independent differentials would annihilate the
two-dimensional tangent space. This proves the theorem in the
nonparallel case.

## 5. Center axis parallel to the incident direction

Relabel the two centers if necessary and put
\[
 L=|a_2-a_1|>0,\quad a_2-a_1=Ld,\quad
 m=(a_1+a_2)/2.
 \tag{5.1}
\]
The original incident plane is unchanged. The two distances satisfy
\[
 z=d\cdot x=d\cdot m+\frac{r^2-s^2}{2L}.                 \tag{5.2}
\]
The field is independent of azimuth about the center axis. Off this
axis, \((r,s,\varphi)\) are local real coordinates, because
\(dr,ds\) are independent there. An embedded two-dimensional surface
cannot be contained in the axis, so a putative zero surface has an
off-axis subpatch. On it the strict triangle inequality gives
\[
 |r-s|<L.                                               \tag{5.3}
\]

The rank condition (3.2), together with azimuthal independence, implies
\[
 \operatorname{Im}(U_r\overline{U_s})=0.                 \tag{5.4}
\]
Using \(p=-u_1-u_2\) and the two derivatives of (5.2), the actual
derivatives on the zero surface are
\[
 \begin{aligned}
 U_r&=\left[-r^{-1}+ik(1-r/L)\right]u_1
                 -ik(r/L)u_2,\\
 U_s&=ik(s/L)u_1
       +\left[-s^{-1}+ik(1+s/L)\right]u_2.
 \end{aligned}                                         \tag{5.5}
\]
Put
\[
 A=|c_1|^2,\quad B=|c_2|^2,\quad w=u_1\overline{u_2},
 \quad
 M=r^2+s^2+L(s-r),\quad
 N=L/k+krs(L+s-r).                                     \tag{5.6}
\]
Direct multiplication of (5.5), with no asymptotic expansion, gives
\[
 \frac{Lrs}{k}\operatorname{Im}(U_r\overline{U_s})
 =A\frac{s^2}{r^2}+B\frac{r^2}{s^2}
                   +M\operatorname{Re}w+N\operatorname{Im}w.
 \tag{5.7}
\]
The attached exact Laurent-polynomial program verifies every coefficient
of this identity using rational arithmetic only.
The coefficient to be divided by is strictly positive:
\[
 N=L/k+krs(L+s-r)>0.                                   \tag{5.8}
\]
Indeed \(s-r\ge-L\) everywhere by the distance inequality, so \(N\ge L/k\);
the strict inequality (5.3) also applies on the subpatch.

The zero equation and \(|p|=1\) determine
\[
 R(r,s):=\operatorname{Re}w
       =\frac{1-A/r^2-B/s^2}{2}.                        \tag{5.9}
\]
Equations (5.4), (5.7), and (5.8) then determine
\[
 I(r,s):=\operatorname{Im}w
 =-\frac{A s^2/r^2+B r^2/s^2+M R(r,s)}{N}.              \tag{5.10}
\]
These are real rational functions of \(r,s\) on the region in question.
Since \(|w|^2=AB/(r^2s^2)\), the surface is contained in
\[
 \mathcal B(x)
 :=R(r,s)^2+I(r,s)^2-\frac{AB}{r^2s^2}=0.               \tag{5.11}
\]
This function is real analytic and semialgebraic on all of
\(X_0=\mathbb R^3\setminus\{a_1,a_2\}\): the distances are Nash there,
and all denominators \(r,s,N\) are nonzero.

The function \(\mathcal B\) is not identically zero for ANY positive
\(A,B\). To check this explicitly, take points in the perpendicular
bisector plane with \(r=s=t\to\infty\). Then
\[
 R(t,t)=\frac{1-(A+B)/t^2}{2},\qquad
 A+B+2t^2R(t,t)=t^2,\qquad
 I(t,t)=-\frac{t^2}{L/k+kLt^2}.
 \tag{5.12}
\]
Consequently
\[
 \mathcal B(x)\longrightarrow\frac14+\frac1{k^2L^2}>0.
 \tag{5.13}
\]
This check excludes a degenerate coefficient choice making the
algebraic constraint vacuous.

Lemma 2.1 now produces a Nash subpatch of the putative off-axis surface.
On that patch, (5.9)-(5.10) and the definition of \(w\) yield
\[
 e^{ik(r-s)}
       =\frac{rs}{c_1\overline{c_2}}\big(R(r,s)+iI(r,s)\big).
 \tag{5.14}
\]
The right side is Nash, so Lemma 2.2 forces \(r-s=v_0\) to be constant.
Dividing the original zero equation by \(e^{ikr}\) now gives a second
Nash phase identity
\[
 e^{ik(z-r)}
       =-\frac{c_1}{r}-\frac{c_2e^{-ikv_0}}{s}.
 \tag{5.15}
\]
It follows that \(z-r=b_0\) is also constant.

But (5.2) and \(s=r-v_0\) give
\[
 z-r=d\cdot m+(v_0/L-1)r-\frac{v_0^2}{2L}.
 \tag{5.16}
\]
By (5.3), \(|v_0|<L\), so the coefficient \(v_0/L-1\) is nonzero.
Thus \(r\) is constant, and \(s\) is constant as well. Off the axis,
\(dr,ds\) are independent; their common level set has dimension one.
It cannot contain the extracted two-dimensional surface patch.
This proves the parallel case and completes the no-surface theorem.

## 6. Whole-boundary physical realization is excluded in this family

Each term \(e^{ik|x-a|}/|x-a|\) solves
\((\Delta+k^2)u=0\) away from its real center. Its outgoing expansion is
\[
 \frac{e^{ik|x-a|}}{|x-a|}
 =\frac{e^{ik|x|}}{|x|}
       e^{-ik\widehat x\cdot a}+O(|x|^{-2}),
 \tag{6.1}
\]
and its radial Sommerfeld remainder is \(O(|x|^{-2})\), uniformly in
direction. Thus (1.1) has the exact fixed coefficient-one plane and a
global outgoing Helmholtz scattered field away from the two points.

If both points are inside a bounded smooth open obstacle \(D\), the
formula is smooth across every boundary point and throughout its
exterior. The asserted whole-boundary Dirichlet condition would contain
an embedded smooth two-dimensional zero patch, forbidden by the theorem.
Hence no choice of the two complex amplitudes and no such complete
smooth enclosing boundary realizes the proposed physical construction.
Connectedness of the exterior is retained for the original admissible
class; the local no-surface contradiction is stronger and does not
need it.

No approximation argument is used. In particular, this exclusion is
not extended to smooth limits of finite source fields. The previously
read M1 packet supplies an exact infinite spherical expansion with a
complete nodal sphere, despite no finite truncation having a zero
surface. That obstruction to exchanging finite and infinite source
limits remains fully applicable.

## 7. What was tested and what is still missing

The single modulus equation in the parallel case contains the
transcendental cross-phase \(e^{ik(r-s)}\); by itself it does not make a
zero surface algebraic. The new step is the real/imaginary differential
rank condition, which solves for the imaginary cross-term with the
strictly positive denominator \(N\). Both its sign and the
nontriviality of the resulting algebraic constraint were checked.

The simpler coordinate proof from Section 4 cannot be applied when the
center axis is parallel to \(d\), because the three coordinate
differentials then have rank at most two everywhere. Section 5 is a
separate exact repair of that degeneracy. In the nonparallel case,
the exceptional plane is separately excluded by analytic continuation
and outgoing decay; it is not ignored.

The attached program checks the long parallel cross-term identity and
the shorter nonparallel ratio identities by exact coefficient
arithmetic. Its output is not a numerical boundary residual and is not
used in place of the algebraic-surface proof.

No conclusion is obtained here for arbitrary finitely many real centers
or higher multipoles at multiple centers. With additional active sources,
the pairwise cross-terms are no longer fixed by the one modulus equation
and the rank equations in the way used in (4.5) or (5.9)-(5.10).
Those are the exact unproved next arrows, rather than an assumed
extension of this two-source theorem.

This is a complete scoped author candidate for the minimal two-monopole
model. It is not a full inverse-obstacle uniqueness theorem or an
equal-data physical counterexample. No native verifier, recursive
worker, installation, paid API, B action, or publication was used.


# Complete exact algebra certificate

```python
"""Exact coefficient checks over a rational Laurent-polynomial ring.

Standard-library Python only. No sampling, floating point, or external CAS.
The analytic surface argument is in TWO_MONOPOLE_NO_SURFACE.md.
"""
from fractions import Fraction
import sys

NAMES = ("k", "L", "r", "s", "x1", "y1", "x2", "y2", "t", "A", "B")
ZERO_EXP = (0,) * len(NAMES)


class P:
    def __init__(self, value=0):
        if isinstance(value, P):
            self.terms = dict(value.terms)
        elif isinstance(value, dict):
            self.terms = {e: Fraction(c) for e, c in value.items() if c}
        else:
            self.terms = {} if not value else {ZERO_EXP: Fraction(value)}

    def __add__(self, other):
        other = P(other)
        out = dict(self.terms)
        for exponent, coefficient in other.terms.items():
            out[exponent] = out.get(exponent, Fraction(0)) + coefficient
        return P(out)

    __radd__ = __add__

    def __neg__(self):
        return P({e: -c for e, c in self.terms.items()})

    def __sub__(self, other):
        return self + (-P(other))

    def __rsub__(self, other):
        return P(other) - self

    def __mul__(self, other):
        other = P(other)
        out = {}
        for e, c in self.terms.items():
            for f, d in other.terms.items():
                exponent = tuple(a + b for a, b in zip(e, f))
                out[exponent] = out.get(exponent, Fraction(0)) + c * d
        return P(out)

    __rmul__ = __mul__

    def __pow__(self, power):
        if power < 0:
            if len(self.terms) != 1:
                raise ValueError("Only monomials may be inverted")
            exponent, coefficient = next(iter(self.terms.items()))
            return P({tuple(power * a for a in exponent): coefficient ** power})
        result = P(1)
        for _ in range(power):
            result = result * self
        return result

    def substitute(self, replacements):
        result = P()
        for exponent, coefficient in self.terms.items():
            term = P(coefficient)
            for name, power in zip(NAMES, exponent):
                if power:
                    term = term * replacements.get(name, variable(name)) ** power
            result = result + term
        return result


def variable(name):
    exponent = list(ZERO_EXP)
    exponent[NAMES.index(name)] = 1
    return P({tuple(exponent): 1})


def add(z, w):
    return (z[0] + w[0], z[1] + w[1])


def multiply(z, w):
    return (z[0] * w[0] - z[1] * w[1],
            z[0] * w[1] + z[1] * w[0])


def conjugate(z):
    return (z[0], -z[1])


def check(label, expression):
    count = len(expression.terms)
    print(f"{label}: residual has {count} nonzero Laurent coefficients")
    assert count == 0, label


symbols = {name: variable(name) for name in NAMES}
k, L, r, s, x1, y1, x2, y2, t, A, B = (symbols[n] for n in NAMES)
one, zero = P(1), P(0)
u1, u2 = (x1, y1), (x2, y2)

ar = (-r**-1, k * (1 - r * L**-1))
br = (zero, -k * r * L**-1)
cs = (zero, k * s * L**-1)
ds = (-s**-1, k * (1 + s * L**-1))
Ur = add(multiply(ar, u1), multiply(br, u2))
Us = add(multiply(cs, u1), multiply(ds, u2))
lhs = L * r * s * k**-1 * multiply(Ur, conjugate(Us))[1]
w = multiply(u1, conjugate(u2))
M = r**2 + s**2 + L * (s - r)
N = L * k**-1 + k * r * s * (L + s - r)
rhs = (s**2 * (x1**2 + y1**2)
       + r**2 * (x2**2 + y2**2) + M * w[0] + N * w[1])

print(f"Python {sys.version.split()[0]}")
print("Arithmetic: fractions.Fraction, exact rational Laurent coefficients")
check("Parallel rank identity", lhs - rhs)

R = Fraction(1, 2) * (1 - A * r**-2 - B * s**-2)
H = A * s**2 * r**-2 + B * r**2 * s**-2 + M * R
check("Equidistant numerator H(t,t)=t^2",
      H.substitute({"r": t, "s": t}) - t**2)
check("Equidistant denominator N(t,t)=L/k+kLt^2",
      N.substitute({"r": t, "s": t}) - (L * k**-1 + k * L * t**2))

v1numerator = (r, -k**-1)
v2numerator = (-s, k**-1)
sum_numerators = add(v1numerator, v2numerator)
check("Nonparallel ratio numerators sum to -(s-r)", sum_numerators[0] + s - r)
check("Nonparallel ratio imaginary sum", sum_numerators[1])
check("Nonparallel first real-gradient condition",
      multiply((one, (k * r)**-1), v1numerator)[1])
check("Nonparallel second real-gradient condition",
      multiply((one, (k * s)**-1), v2numerator)[1])
check("First ratio modulus numerator",
      multiply(v1numerator, conjugate(v1numerator))[0] - r**2 - k**-2)
check("Second ratio modulus numerator",
      multiply(v2numerator, conjugate(v2numerator))[0] - s**2 - k**-2)
print("All exact algebra checks passed.")

```


# Fresh independent scope

Verify the complete scoped theorem and both auxiliary lemmas independently. No preceding verdict is a premise. In particular check the Nash-patch extraction from an arbitrary C1 surface, all exceptional geometric loci, real rank conditions, positive denominator N, and the two independent phase constraints in both geometric cases. This claim covers exactly two distinct active real monopole centers, not arbitrary finite or infinite physical outgoing expansions and not the unrestricted inverse-obstacle Goal. The attached exact program supplements but does not replace the proof.


Use AGENTS.md to verify the above proof for the statement.