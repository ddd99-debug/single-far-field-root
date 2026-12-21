# Every divergent family of tilted sections must have infinite angular rank

## FT1. Statement

Use the physical one-room circular mirror geometry of CP1 with the specified incident wave and no hidden common fluid. Work on the positive exposed face of $A$ with axis $x$ and $z_{\rm phys}+iy_{\rm phys}=\rho e^{i\theta}$. In this chapter $\lambda>0$ is **any fixed number**. Set
$$
            v=x+\lambda(\rho-b).
$$
Near the seam the positive face has a smooth chart
$$
            \rho=R(v,\theta),\qquad R(0,\theta)=b,\quad v>0 .     \tag{FT1}
$$
Indeed $\rho=b+x+O(x^2)$ uniformly in angle. For $\lambda=1$ this is the graph of the question with $v=\sqrt2\,u$ and $R=b+u/\sqrt2+H_A(u,\theta)/\sqrt2$.

**Theorem FT.** Suppose there is a physical mirror match. Choose any closed angular interval $J$ with nonempty interior, and any finite-dimensional space $V$ of continuous angular functions on $J$, real or complex. Then for the actual sections
$$
                 \Delta(v)=\operatorname{dist}_{C(J)}
                                     (R(v,\cdot)|_J,V)
$$
there exist $v_0,C>0$ such that the following hold.

1. For distinct $v_i\in(0,v_0)$ and positive integers $m_i$ with
$$
                  \partial_v^j R(v_i,\cdot)|_J\in V
                           \quad (0\le j<m_i)
$$
one has $\sum_i m_i v_i\le C$.
2. For $0<r<v_0/2$,
$$
               \int_r^{2r}\log^+\!\frac1{\Delta(v)}\,dv\le C ,
         \qquad
                 \sup_{r\le v\le2r}\Delta(v)\ge e^{-C/r}.        \tag{FT2}
$$
Here $\log^+$ is the positive part of the logarithm and the log integrand is $+\infty$ at zero distance.

In particular, if $v_i\downarrow0$ and $\sum_i v_i=\infty$, the actual angular functions of those sections span an infinite-dimensional space even when restricted to an arbitrary fixed open arc. The conclusion applies directly to $H_A$ at $\lambda=1$, by adding the constants to $V$. It excludes a representation by **any finite collection of angular shapes**, even one required only on that sequence and that arc. The shapes need not be trigonometric polynomials or analytic. The corresponding exclusion for an open two-variable patch follows below without any radial density assumption.

The proof combines a real geodesic estimate on the actual field with a global use of boundedness at the axis. In particular we do not assume that the coordinates $(v,\theta)$ remain regular on the whole face or that the surface is star-shaped or convex. The strict positivity of $\lambda$ is used. The case $\lambda=0$ is not claimed.

## FT2. An automatic tangent disk for an exposed patch

Assume a match. Rellich, equality on the common exterior and the one-room gluing give the true weighted total $Y=\sqrt{\rho/b}\,Z$ as in K1. A connected open exposed face is analytic and contains no nonempty rotational patch by RF, including its original continuation and pure-wave argument. Its analyticity also follows directly from the analytic nodal surface argument of L1 since the opposite field is defined through the open face. The face in $x>0$ is connected, as it contains a connected collar of the sole seam and another component would be both open and closed in the connected complete physical wall. It is closed relative to $x>0$.

Put
$$
 u=(\rho-b+x)/\sqrt2,\qquad a=(\rho-b-x)/\sqrt2,\qquad
 v=c u+d_* a,\quad c=(1+\lambda)/\sqrt2,\quad d_*=(\lambda-1)/\sqrt2 .
$$
Consider one nonzero real physical projection. Its transverse jets on the seam cannot all vanish identically on an open angular interval. Otherwise all derivatives including angular derivatives would vanish at an interior point of that interval. This contradicts the finite-order argument in DP3 on the physical smooth boundary of $A$. The projection is nontrivial by the own outgoing condition and the incident projection on an unbounded sequence of planes. In particular on a subinterval of the interior of $J$ there is a first nonzero degree $j$ of the transverse field jet, with all lower coefficients vanishing on the interval and leading coefficient nonzero throughout a smaller closed interval $J_0$ with interior. The leading homogeneous polynomial is harmonic by the equation, and zero on the limiting axes by the smooth boundary and its reflection. Its derivative in $a$ on $a=0$ is $C(\theta)u^{j-1}$ with $|C|$ bounded below on $J_0$, since a nonzero homogeneous harmonic polynomial with zero trace on that line has this form of normal derivative.

We use AG2 in the coordinates $u,a$, whose metric is $(du^2+da^2)/\rho^2$. The proof of (AG2) applies unchanged in these orthogonal meridian coordinates. For complete circles take
$$
              D=\{u>B a^2,\ u^2+a^2<r_*^2\}
$$
on the **real** meridian for sufficiently large $B$ and small $r_*$. Indeed the reflected true fluid side is $u>H_A(a,\theta)$ for both signs of $a$, and $H_A=O(a^2)$ uniformly. Thus this simply connected set is available without a rotation hypothesis on any wall. The edge jets and all their smooth estimates come from the reflected physical field in this set.

Take $M>0$ fixed, and complex $v,a$ satisfying
$$
        0<|v|<r_0,\qquad \Re v>D_0 |v|^2,\qquad
                 |a|\le M |v|^2,\qquad u=(v-d_*a)/c .             \tag{FT3}
$$
For sufficiently large $D_0$ and small $r_0$ the real endpoints with coordinates $u+ia$ and $\overline{u-ia}$ are joined by a short geodesic inside $D$. Their real $u$ coordinates are at least $(\Re v)/c-C_M |v|^2$ and their moduli are at most $C_\lambda |v|$ after decreasing $r_0$. The short geodesic differs from the chord by $O_\lambda(|v|^2)$ by the coordinate proof in AG3. Taking $D_0$ large gives strict inclusion throughout. Hence the full projection is holomorphic in $v,a$ for each real $\theta$, with uniform power expansions to any finite order on (FT3). This follows from AG2 and the forced Taylor remainder argument of AG4, using the meridian jets in $u,a$ and the segment bound just proved. It requires no angular strip up to the wall.

Write $h_2(\theta)=[u^2] H_A$. The actual zero trace determines the pure $u^{j+1}$ term of the next homogeneous polynomial as $-C h_2 u^{j+1}$. Substitution on (FT3) thus gives for the chosen projection
$$
     C(\theta)c^{1-j}v^{j-1}\big(a-h_2(\theta)v^2/c^2\big)
                           +O(|v|^{j+2}).                        \tag{FT4}
$$
Use $M$ larger than the supremum of $|h_2|/c^2$ plus one. By Rouché's theorem there is exactly one simple root in $|a|<M |v|^2$ for every small $v$ in (FT3), uniformly on $J_0$. It depends holomorphically on $v$ and agrees for positive real $v$ with the actual exposed face by its zero trace. Thus
$$
                   R(v,\theta)=b+(v-d_*a)/(c\sqrt2)+a/\sqrt2
$$
at that root is a bounded holomorphic function of $v$ on the same tangent region, for every $\theta\in J_0$. In particular the same disk $|v-v_c|<v_c$ with sufficiently small $v_c>0$ works for the whole arc. This statement was deduced from matching.

## FT3. Transport of a finite angular space across folds

We show that even on this one arc the real functions $R(v,\cdot)$ for all small positive $v$ cannot belong to one finite-dimensional angular space. Suppose they do. Choose a basis of their restrictions from finitely many real slices. These basis functions extend to real analytic periodic functions $B_1,\ldots,B_d$ on the full circle since the exposed face is analytic and the chart is regular on the whole small collar. The representation then holds on the full circle for each of the real slices by the identity theorem in $\theta$. Complex linear spans may be used throughout.

Write $\mathcal S$ for the connected positive face. It meets the positive $x$ axis, and its intersections with that axis are isolated. Indeed in the plane $x=0$ the only boundary is the seam circle. Points just inside the circle in the plane are material by the specified side, so the axis origin is in $A$. A ray in increasing $x$ must leave the bounded material. Any accumulation of axial boundary points at positive $x$ would put an interval of that line on the analytic surface, by restriction of an analytic local defining equation. Such an interval would continue on the whole positive axis, since a finite endpoint belongs to the relatively closed face and the same analytic argument extends it. This is impossible by boundedness. Compactness and the gap about the origin now give a finite nonempty set of axial points. Removing them from the connected open surface leaves it connected, by local paths around points in two dimensions. Denote the remaining surface by $\mathcal S^*$.

Here is the continuation principle used twice below. In any regular chart $(v,\theta)$ on $\mathcal S^*$, view $\rho$ as a function of those coordinates. The determinant
$$
       \det\big[\partial_\theta^k (B_1,\ldots,B_d,\rho)\big]_{k=0}^d
                    =0\qquad(v\ \text{held fixed})              \tag{FT5}
$$
holds in all these charts. In fact it holds on the starting collar. The angular derivative at fixed $v$ is a quotient of analytic vector fields and scalar functions on the surface. More explicitly use the analytic unit normal $\nu$ consistent with the wall orientation, $X=\nu\times\nabla v$, and $p=d\theta(X)$. Both $X,p$ are analytic away from the axis, since the angular one-form is single-valued there. On the regular set $p\ne0$, the derivative is $X/p$. Clearing a fixed high power of $p$ in (FT5) gives an analytic identity on the connected $\mathcal S^*$, proving the assertion across all folds. At a regular patch (FT5) means that for fixed $v$ the local angular function belongs to the span of the same $B_j$. Indeed the $d$-row Wronskian of the basis is not identically zero on any angular interval. For analytic independent germs this follows by choosing a basis of successively increasing vanishing orders at a point, whose Wronskian has nonzero leading determinant by the Vandermonde formula for the falling factorials. Where the Wronskian is nonzero, the scalar order-$d$ linear equation (FT5) has the $B_j$ as a full basis. Angular analyticity continues the representation across isolated zeros.

We will also use this principle for any fixed linear functional $\Lambda$ on such a finite span. On a regular patch with nonzero basis Wronskian one recovers the coefficients of $\rho$ by solving the first $d$ angular derivative equations, of orders zero through $d-1$. Thus an equation $\Lambda(\rho)=L(v)$ for a fixed affine function $L$ continues to all regular patches by multiplying first by the basis Wronskian and then by a high power of $p$. This argument only requires the finite-space identity and functional equation on one open starting patch each. In particular a new, possibly smaller basis discovered near an axis point can be used to continue back to the seam.

## FT4. An axial germ and its signed-radius involution

Choose an axial point $x=x_0>0$. Use transverse coordinates $Y=(z_{\rm phys},y_{\rm phys})$, $e(\theta)=(\cos\theta,\sin\theta)$, and write
$$
            u_0=x-x_0,\qquad w=v-(x_0-\lambda b)
                                   =u_0+\lambda\rho .            \tag{FT6}
$$
Here $Y$ denotes a coordinate pair only in the axial calculation. First suppose the axial direction is tangent. After a transverse rotation the surface is $Y_1=P(u_0,Y_2)$, where $P$ is analytic with zero constant and linear terms. Isolation of the axial point gives
$$
                       P(u_0,0)=c_0 u_0^m+O(u_0^{m+1}),
                          \qquad c_0\ne0,\quad m\ge2 .
$$
The equation
$$
                 \rho\cos\theta=P(w-\lambda\rho,\rho\sin\theta)
$$
on a suitable interval away from $\cos\theta=0$ has an analytic solution with $\rho=c_0 w^m/\cos\theta+O(w^{m+1})$. Choose the interval and one sign of $w$ giving positive $\rho$. This gives regular surface coordinates for nonzero small $w$, because the equation is simple in $\rho$. By FT3 the angular coefficient $c_0/\cos\theta$ must be a linear combination of the global analytic $B_j$ on an interval. To read off a Taylor coefficient at $w=0$, evaluate the representation at $d$ angles with invertible value matrix, so the scalar coefficients are analytic through zero. Such angles exist on every interval by independence. Multiplying by $\cos\theta$ and continuing around the circle now gives a contradiction at a zero of the cosine.

The intersection is therefore transverse. Write
$$
         u_0=P(Y),\qquad P(0)=0,\qquad \nabla P(0)=g,\qquad
         L(\theta)=\lambda+g\cdot e(\theta).
$$
Solving $w=\lambda\rho+P(\rho e(\theta))$ gives a germ $\rho(w,\theta)$ with leading term $w/L(\theta)$ wherever $L\ne0$. It is physical on the appropriate side, and the same regular-chart argument forces $1/L$ to be a linear combination of the $B_j$ on an interval. Hence $L$ cannot have a real zero by continuation of the product. Since $\lambda>0$, this gives $\lambda>|g|$. Thus we have the analytic germ with signed $\rho$ uniformly around the circle, physical for small positive $w$. All its Taylor coefficients in $w$ belong to the same finite-dimensional span.

Put $z=e^{i\theta}$ and view $e(\theta)$ as the Laurent-polynomial pair
$$
                 e(z)=((z+z^{-1})/2,(z-z^{-1})/(2i)).
$$
Each Taylor coefficient of $\rho(w,z)$ is rational in $z$ with possible poles only at zero, infinity and the zeros of $L(z)=\lambda+g\cdot e(z)$. This follows by recursion in the scalar implicit equation, dividing only by $L$. The space $V_*$ spanned by all these rational coefficients is finite dimensional, so the pole orders at all those points are uniformly bounded. Its functions are analytic on the real circle. For small real $w$ the angular functions of the cap belong to $V_*$, by uniform convergence of their Taylor series and closedness of the finite-dimensional space.

Define a formal series over the rational functions of $z$ by
$$
                       F(w,z)=w-2\lambda\rho(w,z).
$$
Representing the same point by $-\rho$ and $-e$ gives the exact identity
$$
                       F(F(w,z),-z)=w.                           \tag{FT7}
$$
Indeed the new tilted variable is $u_0-\lambda\rho=F(w,z)$ and the implicit solution at that variable with direction $-e$ is $-\rho$. This proves the germ identity first for real angles, hence coefficientwise for rational functions.

## FT5. Two impossible alternatives at the cap

If $g\ne0$, there is a finite nonzero complex $z_0$ such that $L(-z_0)=0$. Indeed multiplication by $z$ gives a quadratic with nonzero leading and constant coefficients. Then $L(z_0)=2\lambda\ne0$. Every coefficient of $F(w,z)$ is regular at $z_0$. The coefficient of degree one in $F(w,-z)$ is $1-2\lambda/L(-z)$, which has a pole there. Let $D>0$ be the maximum of the pole orders there of all coefficients of $F(w,-z)$, finite by FT4. Multiply (FT7) by $(z-z_0)^D$ and set $z=z_0$ coefficientwise. This gives
$$
                     G(F(w,z_0))=0,\qquad
       G(w)=\left.(z-z_0)^D F(w,-z)\right|_{z=z_0}\ne0 .
$$
All substitutions are finite at each degree since $F$ has zero constant term in $w$. A nonzero formal power series cannot annihilate a nonzero series of positive order by composition, as seen from the first nonzero terms. Therefore $F(w,z_0)=0$.

Evaluation at $z_0$ is a well-defined linear functional $\Lambda$ on $V_*$. Applying it to the finite-dimensional analytic germ in FT4 gives the **actual** identity on a cap patch
$$
                      \Lambda(\rho)=\frac{w}{2\lambda}
                                =\frac{v-x_0+\lambda b}{2\lambda}.
$$
This use of evaluation means applying a linear functional on a finite span. No convergence of a complex angular continuation of the original field at $z_0$ is presumed. Apply both continuation principles of FT3 with a basis of $V_*$ starting at the cap. They imply the same space membership and the same affine identity near the seam. Passing to $v=0$ there is legitimate by the real uniform limit and finite-dimensional closedness, and the limiting function is the constant $b$. It has $\Lambda$-value $b$ by rational identity. This would give
$$
                      b=(\lambda b-x_0)/(2\lambda),
$$
contrary to $x_0>0$, $b>0$, $\lambda>0$.

If $g=0$, every coefficient is a Laurent polynomial with uniformly bounded positive and negative degrees. The linear coefficient of $F$ is $-1$. Write $F=\sum_{m\ge1,k}a_{mk}w^m z^k$. If there were any angular dependence then, by reality on the real circle, some positive $k$ would occur. The number
$$
                    \alpha=\max_{k>0,\ a_{mk}\ne0} k/(m-1)
$$
is positive and attained since $k$ is bounded and $m\ge2$ in this maximum. For positive real $R\to\infty$ the coefficientwise limits of
$$
            R^\alpha F(R^{-\alpha}w,R),\qquad
            R^\alpha F(R^{-\alpha}w,-R)
$$
are polynomials. Only the linear term and the finitely many terms with $k=\alpha(m-1)$ survive. For each fixed $m$ the selected $k$ is unique, so the two limiting polynomials both have degree at least two. But (FT7) gives their composition equal to $w$, since composition commutes with coefficientwise limits at zero constant term. This contradicts multiplication of degrees. Thus the cap is rotational on an open patch, contrary to RF.

We have shown that in a physical match the real slices near the seam span an infinite-dimensional space on **every** fixed open arc. In fact the same proof excludes a finite-dimensional representation on any regular open patch where a global analytic periodic basis is available. The seam argument supplies such a basis automatically from the actual full sections, irrespective of the original regularity of $V$.

## FT6. Sparse slices and a lower bound for approximation

Return to the arc $J_0$ of FT2. Since the slices there have infinite rank, there is a linear combination of finitely many point evaluations on that arc annihilating $V|_{J_0}$ and nonzero on one small positive slice. Indeed take a basis of the restricted space and insert one independent slice. The evaluation vectors span the dimension of this enlarged space, otherwise some nonzero combination would vanish at every point. Take the linear combination of the evaluations isolating the last basis element. We can choose that slice within any fixed small collar. In particular the scalar
$$
                     f(v)=\sum_{j=1}^l c_j R(v,\theta_j)
$$
is bounded and holomorphic in the tangent region (FT3), is not identically zero, and for real small $v>0$ satisfies $|f(v)|\le C\Delta(v)$. Membership of the first $m_i$ slice derivatives gives a zero of order at least $m_i$ at $v_i$.

Choose a small $v_c>0$ with $f(v_c)\ne0$ and $|v-v_c|<v_c$ contained in the tangent region. Let $F_0(t)=f(v_c(1-t))/M_0$ be bounded by one on the unit disk. Jensen's formula gives the zero bound
$$
             \sum_{\zeta:F_0(\zeta)=0}(1-|\zeta|)
                       \le -\log|F_0(0)| ,
$$
counting multiplicity. With $v_0<v_c/4$ this proves assertion 1.

For completeness the logarithmic bound used for assertion 2 is
$$
       \int_{1-2\epsilon}^{1-\epsilon}-\log|F_0(t)|\,dt
                    \le C(-\log|F_0(0)|)
                       \qquad (0<\epsilon<1/4).                 \tag{FT8}
$$
Factor out the zeros with $|\zeta|\le1-\epsilon/2$ using their finite unit-disk Blaschke factors. The remaining analytic function is bounded by one by the maximum principle applied at radii tending to one, and zero-free on the disk of radius $1-\epsilon/2$. Its negative log modulus is nonnegative harmonic there, with center value at most $-\log|F_0(0)|$. Harnack's inequality bounds its contribution to the integral by a constant times that quantity. For each removed factor the integrand is $\log |(1-\bar\zeta t)/(t-\zeta)|$, at most its value for the positive real zero $|\zeta|$ by the identity of squared moduli with difference $(1-|\zeta|^2)(1-t^2)$. Put $\delta=1-|\zeta|$ and $s=1-t$. Its integral is bounded by
$$
             \int_\epsilon^{2\epsilon}
                       \log\!\left(1+\frac{2\min(s,\delta)}
                                              {|s-\delta|}\right)ds
                        \le C\delta .
$$
For $\delta\ge4\epsilon$ this follows by direct boundedness. Otherwise $\epsilon/2\le\delta<4\epsilon$ and scaling by $\delta$ reduces it to the integral of a logarithmic singularity on a bounded interval. Summing by Jensen proves (FT8). Returning to $v$ and using $|f|\le C\Delta$ proves (FT2), including its supremum assertion by averaging.

This concludes the proof. The obstruction is geometric and uses the incoming plane and radiation through the actual matching implications, especially RF and the nonflat real projection. The estimates are for each fixed angular space, interval, tilt and candidate. They do not assert uniformity under increasing angular rank or a varying geometry. An infinite angular span alone gives no matching construction.
