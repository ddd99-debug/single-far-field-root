# A weak real phase forced by a second-level gap

HM author consequence of throat-reflect.md, using only the
geometry of throat-sign.md and its actual mixed transmission.
Fix $c>0$ and consider matches with
$$
                 \lambda_2(C)\ge1+c\epsilon^3 .
$$
Use the first Dirichlet ground state $\varphi_1$ and the fixed
radial cutoff $\eta$ of throat-reflect.md §3. It is enough to
use the even spectrum when the apparatus preserves $J$.

For any real projection $w=\Re(\alpha U_A)$, let $\mathcal W$
be the corresponding real projection of the even exterior
continuation on $|X|>\epsilon$. Define in physical units
$$
 N=\|w\|_{L^2(C)},\quad
 M_0=\sup_{|X|=1/2}|\mathcal W|,\quad
 T=\sup_{\mathcal D\cap B_{2\epsilon}}|w|.
$$
Here $M_0$ is the amplitude of this one real projection.
It is not increased by a constant or by the other phase.
Let $H$ solve $(\Delta+1)H=0$ in $B_{1/2}$ with Dirichlet
values $\mathcal W$ on its sphere.

**Theorem.** There is a real projection with $|\alpha|=1$
and
$$
                \int_C\eta w\varphi_1=0 .
$$
For every such projection, with constants depending only on
$c$ and the fixed cutoff, all sufficiently small matching members
satisfy
$$
 \begin{split}
 N&\le C_c\epsilon M_0,\qquad
 T+|H(0)|+\epsilon|\nabla H(0)|\le C_c\epsilon^2 M_0,\\
 |\mathcal W(X)-H(X)|&\le
         C_c\epsilon^3 M_0/|X|\qquad (2\epsilon\le |X|\le1/2).
 \end{split}                                                   \tag{P1}
$$
In particular both real projections cannot be assumed to have
the superpolynomial inner growth of (N2) in throat-sign.md.
The theorem uses orthogonality of a single linear combination
of the true quadratures. It gives no permission to vary the
incident wave.

## 1. What the hidden chamber forces on each sphere

Each small matching member has a positive chamber component
reaching some absolute distance from the origin. In fact
throat-sign.md gives $|C|\ge c_1>0$. Choose a positive
point in $C$ at radius greater than some fixed small $\rho_0>0$.
It is joined to a window by a path in the mixed domain,
since the mixed domain is open connected and its two halves
communicate only there. For every $\epsilon<r<\rho_0$ there
is thus an open patch of the sphere of radius $r$ in $MC$,
in the negative half-space, where $M$ denotes reflection.
The equator in contrast is in $E$. Any path on the closed
negative hemisphere from this patch to the equator must
meet a point where $\mathcal W=0$. Indeed $A$ is absent
from that hemisphere at $r>\epsilon$. Entering $E$ crosses
a boundary of $E$ on the other material, where the true
common total vanishes on approach from $E$. The continued
field is regular throughout the hemisphere.

Consequently on each such sphere $\mathcal W$ cannot be
$C^2$-close to a nonzero tangential affine function in the
following relative sense. If $g\perp e_x$ and $b\in\mathbb R$,
then
$$
 |b|+|g|\le C
       \|\mathcal W(r\omega)-b-g\cdot\omega\|_{C^2(S^2)} .
                                                               \tag{P2}
$$
For if $|b|\ge2|g|$ and the error is sufficiently small there
are no zeros. Otherwise the error is small compared with $|g|$.
The angular function then has exactly one maximum and one
minimum and no other critical points. To check this, the
tangential gradient of $g\cdot\omega$ has magnitude bounded
below by a positive multiple of $|g|$ outside two fixed small
geodesic caps about $\pm g/|g|$. Inside those convex caps
the Hessian is strictly signed with uniform margin, preserved
by the perturbation. Each cap has at most one critical point,
and the global extrema supply both. Evenness in $x$ puts each
unique extremum on the equator.
The hidden open patch contains a nonzero value since the
critical set is finite. Every positive component contains a
positive maximum and every negative one a negative minimum
by continuity and compactness. The component of that nonzero
value therefore contains a path to the equator without a zero,
contrary to the preceding property. This proves (P2) also for
an affine function nearly tangent to zero.

## 2. A local bound for arbitrary real projections

Comparison with $j_0(r)=\sin r/r$ and interior estimates give
$\|H\|_{C^2(B_{1/4})}\le C M_0$. The filling exists uniquely
by the positive radial solution comparison or coercivity in the
small ball. It is even in $x$ and thus $\nabla H(0)\perp e_x$.
Let $G=|\nabla H(0)|$, $b=H(0)$. On $|X|=2\epsilon$ the
difference $\mathcal W-H$ has sup norm at most
$$
              P_0=T+|b|+2\epsilon G+C\epsilon^2 M_0
$$
by reflection and Taylor's theorem. The difference vanishes
on the sphere of radius $1/2$. The positive comparison
$C P_0\epsilon\cos(r)/r$ on the annulus gives
$$
 |\mathcal W-H|\le C P_0\epsilon/r .
$$
On $r=L\epsilon$ for fixed $L\ge8$ and small $\epsilon$,
rescaled interior estimates give a $C^2(S^2)$ bound $C P_0/L$
on its trace. Apply (P2) with $g=L\epsilon\nabla H(0)$.
The remainder in the angular $C^2$ Taylor bound of $H$ is
$\le C(L\epsilon)^2 M_0$. Absorbing for large $L$ yields
$$
 |b|+L\epsilon G+
       \sup_{|X|=L\epsilon}|\mathcal W|
          \le C\big((L\epsilon)^2 M_0+T/L\big).              \tag{P3}
$$
The constants are independent of $L$, with the radius threshold
taken small enough for each $L$.

On the positive side the comparison in throat-sign.md §3 gives
$|w|\le C(N x+ T\epsilon/r)$ for $2\epsilon<r<1/2$.
It uses only the actual positive chamber norm, the genuine
Dirichlet faces and the inner sphere values. Compare on the
whole mixed domain inside $B_{L\epsilon}$ with a multiple of
$j_0(r)$, using the real transmission, homogeneous wall values
and the natural Neumann boundary. Thus
$$
       T\le C((L\epsilon)^2 M_0+L\epsilon N+T/L).
$$
Choose one fixed sufficiently large $L$, giving for every
real projection
$$
          T+|b|+\epsilon G\le C\epsilon(N+\epsilon M_0).
                                                               \tag{P4}
$$

## 3. The gap and the choice of the phase

The indicated orthogonality is one real linear constraint on
two real coefficients. Any normalized choice gives a nonzero
field by propagation to the incident plane. Suppose there were
a sequence of such projections with $N/(\epsilon M_0)\to\infty$,
including an infinite ratio if $M_0=0$. We have $N>0$ by
continuation from the open chamber. Scale to
$$
          W(X)=w(\epsilon X)/(\epsilon N)
$$
on the true scaled mixed domain. It is locally bounded in
sup and energy on each open half with the separate zero
extensions. Indeed (P4) bounds the core, and on the positive
side the preceding annular estimate gives
$|W|\le C(x+1/r)$ for $r>2$ on every fixed scaled annulus.
On the negative side use the filling difference bound and
(P3). For every fixed $L$ sufficiently large,
$$
 \limsup |b|/(\epsilon N)\le C/L,\qquad
 \limsup G/N\le C/L^2 .
$$
Taking $L$ arbitrarily large gives zero for both limits.
The quadratic Taylor remainder divided by $\epsilon N$ tends
to zero at every fixed scaled radius. Hence on the negative
half the scaled limit bound is $C/r$, uniformly on each fixed
annulus with $r>2$, with a common constant. The energy bounds
follow from the sign identity in throat-reflect.md §1.

Apply the proof of throat-reflect.md §1 to $W_+,W_-$
with their **common** normalization. That proof needs just
the two local bounds and energy estimate, the real transmission
comparison and disjointness. After passing to a subsequence
and possibly reversing signs, $W_-\to0$ locally in sup and
energy. On the full scaled exterior $r>2$ the even extension
therefore tends, on a further subsequence, to a nonnegative
harmonic function by interior compactness. It has a zero on
every sphere of fixed radius greater than two by §1 and uniform
convergence. Thus it is zero by the strong minimum principle,
and convergence is smooth on each compact annulus. This argument
needs no estimate of a spherical coefficient relative to the
other real phase.

The reflected energy argument of throat-reflect.md §2 now
applies verbatim to $W$. It gives
$\|\chi Z_+\|_{H^1(C')}=o(1)$ in the notation there,
where $C'$ is the scaled chamber and $Z=W\circ M$ there.
Take the **signed** Dirichlet test
$$
       f=(V_+-\chi Z_+)_+-\eta(\epsilon X)V_-,
       \qquad V=W|_{C'} .
$$
The positive term has energy excess at most $o(1)$ in scaled
units by that same argument. The negative one has energy
excess $o(1)$ by the elementary cutoff identity and local
smallness, with no division by its own sign norm. Their
supports in the sense of positive values are disjoint.
After returning to original coordinates with amplitude factor
$\epsilon$ (thus comparing with $w/N$), this gives $f_*$ with
$$
 \|f_*\|_2^2=1+O(\epsilon^5),\qquad
 \int_C(|\nabla f_*|^2-f_*^2)\le o(\epsilon^3),\qquad
 |(f_*,\varphi_1)|\le C\epsilon^{5/2}.
$$
For the last estimate $f_*$ differs from $\eta w/N$ only
in $B_{4\epsilon}$ by terms bounded by $C\epsilon$.
The first estimate uses the same local bound, and the energy
scaling gives the second.

The second spectral gap and nonnegativity of the first eigenvalue
give the lower bound
$$
    c\epsilon^3\|f_*\|_2^2-(1+c\epsilon^3)|(f_*,\varphi_1)|^2
$$
for that energy excess, a contradiction. Thus $N\le C_c\epsilon M_0$,
and (P4) and the annular comparison give the rest of (P1).
The choice of sign made in taking a subsequence does not affect
orthogonality. All tests preserve evenness under $J$ whenever the
apparatus does.

## 4. A limitation of the spherical argument

A nonzero quadratic harmonic in the tangential-incidence symmetry
class can already have a spherical sign component that does not
touch the equator. For example $3x^2-|X|^2$ has this property.
Thus (P2) does not have an unrestricted quadratic analogue. The
estimate does not prove that the weak projection is zero. Nor
can its smallness be replaced by a conclusion about the complex
magnitude near the aperture: the other projection is essential
in the true outgoing condition.
