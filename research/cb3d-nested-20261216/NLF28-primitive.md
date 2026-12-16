# NLF28. A primitive test which excludes a whole normal segment on the true axial mark

Work in the actual one-puncture setting of N207. The test here defines a **different** compactum from N183. No angular measure or high-contact theorem for the previous compacta is transferred to it. The useful property is a deterministic exclusion on every small interior tangent disk of the primitive sublevel set, without any uniformity of boundary derivatives.

## The primitive on a fixed radial mark

For each sign $\sigma$ of the true plane and its continued conjugate, and one fixed choice $m=\pm1$ of mark on the diagonal, set
\[
       F_{\sigma,m}(t)=U_\sigma(t,t;s=mt).
\]
This is a nonzero holomorphic function on $\mathbb C^*$ with a possible isolated singularity at zero. Nontriviality for the physical positive or negative half-axis follows from unit plane incidence and the actual outgoing remainder there. The construction applies when at least one $F_{\sigma,m}$ has an essential singularity at zero. This is the unresolved one-puncture case if the full angular coefficient order has not already been disposed of. Alternatively keep it as an explicit premise of this test.

Choose an analytic multiplier $a_{\sigma,m}$, equal to one at zero and nonzero on a fixed small disk, so that $a_{\sigma,m}F_{\sigma,m}$ has zero residue. For an essential singularity this can be done by $a=1+c t^j$ with $j\ge1$ and a nonzero Laurent coefficient of $F$ at $-j-1$. The two signs are conjugate on the physical diagonal half-axis of this mark, so use the conjugate multipliers and primitives. Let $P_\sigma$ be single-valued local primitives
\[
                    P_\sigma'=a_{\sigma,m}F_{\sigma,m}.
\]
The primitive exists on a small punctured disk since the residue vanishes. Constants may be chosen compatibly with conjugation. Use the filled superlevel compactum $K$ in that disk for
$\max_\sigma |P_\sigma|\ge e^n$, adjoining zero as in N183. For $n$ large the compactum is a full continuum, shrinks into zero and has $\max_\sigma|P_\sigma|=e^n$ on its nonzero boundary. Indeed the strict superlevels cannot have any component compactly contained in the punctured disk, their closures cannot reach the fixed outer circle, and every equality point is approached by the strict superlevel of some attaining sign. The essential singularity ensures unbounded values. In the exterior of $K$ within the small disk both moduli are below the level.

## Statement

There are positive constants $r_*,\epsilon_*$ for the fixed experiment and the chosen primitives, independent of $n$, with the following property. Let $x\in\partial K$, $x\ne0$, and let
\[
       \xi(t)=p+R e^{i\alpha} t,\quad |t|<1,\qquad \xi(1)=x,
\]
be any disk in the exterior of $K$, with $R<r_*$ and its closure in the small multiplier disk. Let $y=\xi(y_0)$ with
\[
       |y_0-r|\le\epsilon_*(1-r),\qquad -1/2\le r<1
\]
for some real $r$. Then $(x,y)$ cannot be an actual joint zero on the radial mark continued from $s=mx$ as $y$ moves from $x$ along that chord. In particular, when $x$ is a closest boundary point for $y$ and $|x-y|$ is small, take $p=y$, $r=0$. The assertion applies without smoothness of $\partial K$ at $x$. It does not cover a different radial mark or an arbitrary curved path from $x$ to $y$.

## A half-plane estimate for the kernel

Take a sign attaining the maximum at $x$, abbreviate $a=a_{\sigma,m}$, $P=P_\sigma$, and set $f(t)=P(\xi(t))/P(x)$. Thus $|f|\le1$ on the disk and $f(1)=1$, with analytic extension near 1. For $|\eta|=1$ use the Herglotz representation
\[
       f'(t)=-\int\frac{2\eta}{(\eta-t)^2}\,d\mu(\eta),
       \qquad d\mu=(1-\Re f)\frac{d\theta}{2\pi}
                       \quad \text{in radial boundary values}.
\]
This follows by the Poisson formula for the bounded harmonic function $1-\Re f$ and harmonic conjugation. The measure is positive and nonzero by nonconstancy. Near $\eta=1$ the density is $O(|1-\eta|^2)$ by the boundary maximum and analytic extension there.

For the real interval from $r$ to 1 define $t_r(q)=r+(1-r)q$, $0<q<1$, $d\nu=dq/(\pi\sqrt{q(1-q)})$. Then
\[
 I(\eta,r)=\int\frac{\eta}{(\eta-t_r(q))^2}\,d\nu
     =\frac{\eta(\eta-(1+r)/2)}
                 {(\eta-1)^{3/2}(\eta-r)^{3/2}}.                     \tag{1}
\]
The powers are continued from infinity with the product asymptotic to $\eta^3$. Formula (1) follows by differentiating the elementary arcsine integral for $1/(\eta-t)$. For $\eta=e^{2iu}$, $0<u\le\pi/2$, define $\alpha_t$ as the argument of
$(1-t)\cos u+i(1+t)\sin u$. Then
\[
 \arg I=\alpha_{(1+r)/2}-\tfrac32(\pi/2+\alpha_r),\qquad
 0\le \alpha_{(1+r)/2}-\alpha_r
       \le \arctan(2/\sqrt5)<\pi/4 .
\]
Indeed the ratio of the two tangents is $(3+r)/(1+r)\le5$ and the maximum difference of the corresponding angles is $\arctan(2/\sqrt5)$. Thus the argument lies between $-\pi$ and $-\pi/2-c_0$ with a fixed $c_0>0$. The lower semicircle follows by conjugation. In particular $\Re I\le-c|I|$.

There is moreover a uniform absolute-integral comparison
\[
       \int |\eta-t_r(q)|^{-2}\,d\nu\le C |I(\eta,r)|.               \tag{2}
\]
The two endpoint vectors $\eta-1,\eta-r$ differ in argument by at most $\pi/2$, by the same angles. If their moduli are $A,B$, the integral is at most twice the integral with the denominator $((1-q)B+qA)^2$. The latter equals $(A+B)/(2(AB)^{3/2})$ by the same elementary integral, while $|\eta-(1+r)/2|\ge(A+B)/(2\sqrt2)$. This proves (2). For $y_0$ in the stated neighborhood,
\[
 |t_{y_0}(q)-t_r(q)|\le\epsilon_*(1-r)(1-q)
                        \le 3\epsilon_*|\eta-t_r(q)|.
\]
The last inequality uses $1-r\le3|\eta-r|$ for $-1/2\le r<1$ and the endpoint angle bound. Hence replacing the path in (1) by $t_{y_0}$ costs $O(\epsilon_*)|I|$ by (2).

## Physical chord

The true regular axial formula on this chord is (4) of NMT27-chord, or (3) of NCV23-axis. The segment belongs to the disk away from zero except for the regular endpoint $x$. There is no path winding about zero. After multiplication by the nonzero number $R e^{i\alpha}a(x)/P(x)$ the actual value is
\[
 \int f'(t_{y_0}(q))\,
       \frac{a(x)}{a(\xi(t_{y_0}(q)))}\,
       \cosh\!\left(k(x-y)\sqrt{q(1-q)}\right)\,d\nu .
\]
The last two factors together equal $1+O(R+k^2R^2)$ uniformly, since the multiplier and its inverse have bounded derivative on a smaller fixed disk. Take this smaller disk from the outset. The Herglotz integral may be interchanged with this integral by (2) and the quadratic density bound near $\eta=1$. The resulting expression differs from $-2\int I(\eta,r)d\mu$ by at most
\[
                    C(\epsilon_*+R+k^2R^2)\int |I|\,d\mu.
\]
With $\epsilon_*,r_*$ sufficiently small, the real part is strictly positive. This proves nonvanishing on the required radial mark, including the genuine $k$ and the three-dimensional axial weight.

The lemma concerns a scalar sign chosen by the primitive maximum. It also applies to a mixed illumination admitting the same regular diagonal continuation, so a pure separation would require an additional global step. The excluded chord cannot be substituted for all conformal radial chords in a general exterior.
