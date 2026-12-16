# N329. Separation on a real axial access in the two-root collar

Work in the degree-two setting of N325, on the actual signed axis $a\in i\mathbb R$. Choose either endpoint $a_*$ of the missing axial set and the exterior half-ray $a_*+v r,\ r>0$, $v=i$ or $-i$, on that side. Assume clearance $\operatorname{dist}(a_*+v r,L)\ge c r$ near the end. The two opposite positions are invariant as an unordered pair under $t\mapsto-\bar t$, since the genuine reduced curves, the active inequality and the actual disk chart have this symmetry. In particular if one goes far from a fixed symmetric compact set containing the other, both are on the imaginary axis. The intersection of $D$ with the axis is precisely two open half-rays: in the $z+i\rho$ convention a conjugation-equivariant disk uniformization identifies the real diameter with the real part of the domain including infinity, by injectivity and the inverse symmetry.

Assume at least one opposite position stays in a fixed compact part of $D$ on the whole final approach. The choice of this position need not be continuous. Then the following hold.

* If the two missing axial endpoints are distinct, the other position leaves **every** compact subset of $D$ as $r\downarrow0$. In other words no sequence has both in a fixed compact subset.
* The same conclusion holds for coinciding endpoints if every sufficiently close axial opposite point belongs to the same half-ray as the approach. In particular this last proviso holds on the split alternative of N301: each individual graph is real on the real diameter and is of the same sign as its input there, by continuation from its own rim and nonvanishing.
* Without either proviso, recurrent pairs in a fixed compact set require a nonconstant limiting multiset with a nonzero determinant as below. One limiting position approaches $a_*$ **on the opposite half-ray** and the other has an ordinary limit. The subtracted trace converges on that opposite half-ray. This statement does not identify the traces on different accesses.

## 1. A nonzero first variation would force a turn in the wrong direction

Suppose there are arbitrarily late positions with both roots in a fixed compact subset. Choose such a sequence, and take all the limits of N325 with $a=a_*+v r_n w$. The two disk coordinates are strictly inside and nonzero at $w=1$ in the limit, so the same holds on the entire open scaling sector. Indeed a root on the unit circle would be a constant of modulus one by the maximum principle on its local branched graph, propagating to $1$ by holomorphic uniqueness. The nonzero product uses Hurwitz. Thus on each compact part the limiting physical positions lie in a compact subset of $D$, although no **common** compact bound for the whole ray is given. On the whole positive ray at least one remains in the original fixed compact set. This suffices for N325 §1 and for the uniform bounds
\[
        |\Gamma|\le C,\qquad |n(w)|\le C w\quad(w>0)
\]
in N325 §2. Constancy of the limiting multiset is excluded by N325 §4: the limit on a neighborhood of the start and the first expansion there are all that argument needs. The formula (3) of N325 holds in the form
\[
 \begin{gathered}
 J=j(b)-j(c),\quad K=K_1(b)-K_2(c),\quad E=K-J\Gamma,\qquad
 U=n+w\Gamma,\quad W=wE+JU=wK+Jn,\\
 C_*=\det(U,E)=\mathrm{constant},\qquad
                 \det(d\Gamma,W)=0 .                               \tag{1}
 \end{gathered}
\]
Use a continuous labeling on an ordinary segment. The square of $C_*$ continues independently of label, and the same is true of $J^2$. Here $W$ is a temporary vector, not the physical cosine. All profiles and rational functions are those of N325.

First, neither limiting physical position can be unbounded on this positive ray. Otherwise arbitrarily long intervals of one of the two imaginary half-rays must be traversed continuously by a position while the other stays compact. To see this, outside a sufficiently large radius the large value is separated from the compact set, and both roots have to be imaginary by symmetry. On each such connected excursion the sign of the imaginary coordinate and the actual determination in the real parameter are fixed. The excursions start or end at a fixed radius, or one can begin them at a fixed interior parameter if it already exceeds that radius. Using this argument between $w=1$ and the arbitrarily large values, choose one ray and turn occurring to arbitrarily large radius. The coincidence then keeps the selected $\Gamma_i$ bounded on the entire tail of that imaginary ray.

This contradicts (1) of N323, also valid with the constant subtraction in N325. Along $t=\pm i y$, $y$ positive real large, divide the growing-plane component (take the $+h$ entry) by its nonzero constant and the square root. The remainder is holomorphic on the double exterior with logarithmic growth $O(\sqrt{|y|}+\log |y|)$. Its real part on the ray would equal $-\cos(h y)+O(y^{-1/2})$ by boundedness of that component after the constant phase has been removed. The half-sum of this remainder and its reflected conjugate is holomorphic in the double exterior, nonzero and has order at least $cR$ zeros up to $y=R$ on that ray by sign changes. In the coordinate $\sqrt y$ the circular log mean is convex in log radius and bounded above by $O(\sqrt R+\log R)$ at radius $2\sqrt R$, with a fixed affine lower bound. The change of its slope counts zeros by the argument principle. Thus there are only $O(\sqrt R+\log R)$ such zeros outside a fixed circle. This excludes the escape. The two-exponential test is being used on a limiting *physical* profile.

If $C_*\ne0$, (1) requires $|E|\gtrsim1/w$ for all small positive $w$. Hence one position, denoted by $c(w)$, tends to $a_*$. Here are details at finite boundary points. If a position leaves the original compact set while approaching a boundary point, it and the other position must be imaginary, since the compact set is taken symmetric. Only the two axial endpoints are possible. Near an endpoint different from $a_*$, the $K_i$ stay bounded along all such visits because $dK_i=j'\Gamma_i\,dt$ and $j'$ is bounded there. More explicitly, if visits accumulate on the endpoint, every sufficiently near point of its half-ray between a fixed ordinary position and those values is covered by such excursions, by the same continuity and separation used at infinity. The profile is bounded there on the visited determinations, and hence on both by boundedness of the known half-sum difference. Thus integration from a fixed interior point gives bounded primitives on the visits, using the single-valued cosine contribution in N325 §1. Everywhere away from the two ends and infinity the relevant positions now remain in compact sets, also when they are a nonreal conjugate pair. This proves the required convergence to $a_*$. On a final interval $c$ is separated from $b$, is real in the axial parameter, and stays on one half-ray, while $b$ is also real in that parameter and belongs to a fixed compact subset of $D$.

## 2. Projective speed at a turning point

Still assume $C_*\ne0$. On this final interval $w|b'(w)|$ is bounded. In fact the limiting monic coefficients for the opposite disk coordinates are bounded on disks of radii proportional to $w$. The two limiting disk values are separated by a fixed amount since one stays compact and the other approaches the circle. The elementary derivative formula and the bounded inverse chart derivative at the compact value give the assertion. No derivative bound for the other inverse chart is used.

The vector $W$ is nonzero for $w>0$ since $U,E$ are independent. Its projective value equals both $[\Gamma_1'(b)]$ and $[\Gamma_2'(c)]$ by (1), interpreted at vanishing derivatives by removing their common scalar zeros. These holomorphic projective maps are regular at every ordinary parameter, including the zeros after that removal. It follows that at a turn $b'=0$ **or** $c'=0$, $\det(W,W')=0$. But
\[
           W'=E+J'U,\qquad
           \det(W,W')=C_*(J-wJ').
\]
In particular $c'$ cannot vanish for small $w$: otherwise $wJ'=w j'(b)b'$ would be bounded while $|J|\to\infty$. Write $c=a_*+v_1 t(w)$ with $t>0$ real and $v_1=\pm i$. Necessarily $t'>0$ on this interval, by $t\to0$ and nonvanishing. At any turn of $b$ one would have
\[
 \frac1w=\frac{J'}{J}=
   \frac{-j'(c)v_1 t'}{j(b)-j(c)}
                       =-\frac{t'}{t}(1+O(t)).
\]
The real parts have opposite signs. Thus $b$ also has no turn and has a finite interior limit by monotonicity and compactness.

It follows that $\Gamma_2(a_*+v_1 t)$ has a finite limit as $t\downarrow0$: on the whole interval it equals $\Gamma_1(b(w))$. This also holds for the subtracted cosine without the square-root half-sum, since the latter tends to zero. For $v_1=v$, the cosine primitive in N327 thus converges at the same access, up to the change of anchor and normalization. Indeed $Z^0$ uses one sign on fixed paths at the limit and $Y(x,y)$ in N327 is this choice up to a fixed factor at $0<x<y$ on that half-ray. N327 implies convergence of $F$ on the original ray. Then $-n'(w)=\Gamma$ is constant, which forces the limiting multiset to be constant, already excluded. This proves the asserted restriction for $C_*\ne0$.

## 3. Zero determinant cannot account for every recurrence

If there is a sequence with both positions compact but no such sequence and subsequential limit giving $C_*\ne0$, every such scaled limit is nonconstant with $C_*=0$. The argument of N325 §3 gives
\[
                      J^2=\gamma w^2,\qquad \gamma\ne0 .            \tag{2}
\]
The important point is that this statement holds for the scaled limit of **every** compact return sequence, including ones obtained at a later chosen level.

On the original ray consider the continuous function
\[
                   D_0(r)=|j(b_r)-j(c_r)|^2 .
\]
At any sufficiently large fixed level $M$, both original positions at $D_0=M$ are in a common compact subset of $D$ depending on $M$. Indeed one is in the given compact set. Outside a slightly larger symmetric compact set the other must be imaginary. At a finite axial endpoint different from $a_*$ its $j$ is bounded, while at infinity and $a_*$ its $j$ tends to infinity. These exclude all escapes at that fixed level for $M$ larger than the finite-end bounds. Taking the level also above the bound on the original recurrent sequence, (2) implies
\[
                           rD_0'(r)>M
\]
at every sufficiently late hit of that level. Otherwise choose a violating sequence and take a scaled limit there. The signed squared difference is holomorphic through branching; uniform convergence and Cauchy in the scaled variable give convergence of the real derivative of its modulus where it is nonzero, to $2M$ at $w=1$. This proves the assertion.

Thus the level cannot be crossed repeatedly: all crossings for small $r$ are upward with increasing $r$. Recurrence below it gives $D_0\le M$ on a final interval. But on any compact return sequence (2) makes $D_0(r_n w)$ tend to $|\gamma| w^2$ at **each** fixed positive $w$, a contradiction by taking $w$ sufficiently large. This proves the result.

This argument still allows one position escaping every compact set, both positions lacking a persistent interior member, a narrow access without the clearance used here, and the explicitly retained other-side possibility. It makes no assertion about the toroidal or many-sheet cases. The square-root coefficient and the exterior plane are used in N323 and §1. The same-side implication additionally uses actual regularity of the three-dimensional field at the complex axis.
