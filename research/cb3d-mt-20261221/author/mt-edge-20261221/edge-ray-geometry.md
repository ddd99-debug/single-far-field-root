# Real and reflected actuator contacts for an off-axis ball

These are author calculations for the single-ray test. They construct a legal receiver geometry and locate the real and reflected sources for the spherical continuation in edge-ray-reflection.md. They do not solve the coupled physical trace equations.

## 1. Inversion in adapted meridian coordinates

Use a line $L$ in the mirror and orthogonal Cartesian coordinates $(x,y,t)$ with $L$ the $t$ axis and $M$ changing the sign of $x$. Write $x=\rho\cos\phi$, $y=\rho\sin\phi$. Let the ball center be $O=(0,h,0)$ with $0<h<R$, so the marked intersections with $L$ have $t=\pm\sqrt{R^2-h^2}$. Put
$$
 \delta=R^2-h^2,\qquad U=\delta+\rho^2+t^2,\qquad \tau=t/U .
$$
Here $U$ is a real coordinate, distinct from a total field. At $\rho>0$ these are coordinates on the half-plane with $t=\tau U$ and $\rho=\sqrt{U-\delta-\tau^2 U^2}$. Let $q=R^2/|X-O|^2$ and $X'=O+q(X-O)$. Direct expansion gives
$$
 U(X')=qU(X),\qquad \tau(X')=\tau(X). \tag{R1}
$$
Indeed $U=R^2+2O\cdot(X-O)+|X-O|^2$ in the chosen coordinates. The same formula holds with $h$ the transverse norm of a center rotated about $L$.

For a point $X$ outside the ball one has $q<1$. In particular on $t=0$ every physical source has reflected radius strictly **smaller** than the physical radius, regardless of azimuth. Thus a compact projected disk $D$ away from the axis that must contain all image points cannot have its lowest radius at $t=0$ attained by an exterior real contact there. Even an isotropic inward continuation to concentric radius $R^2/R_I$ based on a nearest external distance $R_I$ would fail at such a real contact. If $D$ contains a concentric projected inner disk of radius $b<h$, then a real contact at its leftmost $t=0$ radius costs $R_I\le2h-b$, whereas $R^2\le b R_I$ would require $R^2\le b(2h-b)\le h^2$.

More generally, suppose that all physical contacts and their images lie in $\bar D$, the physical ones at a fixed positive distance from the ball, and that every boundary point of $D$ is projected from one of the two kinds. On a connected interval section of $\bar D$ at fixed $\tau$ the lowest overall $U$ can be an image only and the highest a physical contact only. A section consisting of a single point is impossible by (R1). If $\bar D$ has connected sections in these coordinates, each extremum of $\tau$ has a nontrivial boundary interval. These two intervals will be called the platforms. In particular a strictly curved oval in the adapted coordinates would not work.

## 2. A smooth example with a full set of contacts

Use length units $R=1$, $h=\sqrt{.99}$. Put $\chi(z)=\exp(1-1/z)$ for $z>0$, zero for $z\le0$, and set
$$
 \begin{split}
 C(U)&=\chi((.2-U)/.04),\qquad E(U)=\chi((U-3.8)/.2),\\
 J(\tau)&=\chi((|\tau|-.14)/.01),\\
 D&=\{C(U)+E(U)+J(\tau)<1\}.
 \end{split} \tag{R2}
$$
The profile $J$ is smooth even at zero because it is identically zero nearby. The closure lies in $.16\le U\le4$, $|\tau|\le.15$, in particular strictly away from $\rho=0$. The center projection $(1,0)$ is interior. For fixed $|\tau|\le.15$ the closed sections are $[L(\tau),H(\tau)]$ with $.16\le L\le.2$, $3.8\le H\le4$; at the extreme values $\tau=\pm.15$ the entire section lies on the boundary. The domain is a smooth topological disk. Indeed every nonzero summand increases strictly in its outward coordinate, the level is regular, and ordinary radial lines in $(U,\tau)$ from $(1,0)$ cross the boundary once and transversely.

Use independent physical charts indexed by $\sigma=\pm1$, with $.48\le q\le.52$, $.30\le U\le4$, $|\tau|\le.15$. They are given by
$$
 t=\tau U,\quad y=(U+.98-1/q)/(2h),\quad
 x=\sigma\sqrt{U-.01-\tau^2U^2-y^2}. \tag{R3}
$$
They are smooth coordinates because $x$ is separated from zero and $q$ is recovered by the distance to the center. In fact $|y|<.85\rho$. For this claim bound the square by checking
$4h^2(.85)^2(U-.01-.15^2 U^2)>(U+.98-1/q)^2$.
It suffices to check $q=.48,.52$ by convexity in $1/q$ of the right side and $U=.30,4$ by concavity of the difference in $U$. Direct substitution gives strict inequalities. The charts are exchanged by $M$, and every point has distance at least $1/\sqrt{.52}$ from $O$.

Choose any finite number of distinct $q_i\in(.49,.51)$ and sufficiently small $\epsilon_i>0$ so $[q_i-\epsilon_i,q_i+\epsilon_i]$ are mutually disjoint in $(.48,.52)$. In each chart take the open bodies
$$
 C(qU)+E(U)+J(\tau)+((q-q_i)/\epsilon_i)^2<1. \tag{R4}
$$
A point of their closures has $.16/q\le U\le4$, hence remains in the displayed charts. Each level is regular. A nonzero $C(qU)$ or $E(U)$ gives a nonzero $U$ derivative, since the two terms have disjoint positive regions. Otherwise use the $\tau$ or $q$ derivative. These are smooth closed-ball shapes after taking closures. For example use the coordinate $w=U$ at $U\ge 1.5$ and $w=qU$ at $U\le.6$, interpolating by $w=U(q+(1-q)\eta(U))$ for a nondecreasing smooth cutoff $\eta$ between the indicated regions. This coordinate is strictly increasing in $U$, and the first two summands in (R4) become $C(w)+E(w)$. Radial lines in $(w,\tau,q)$ about $(1,0,q_i)$ again intersect the level transversely once.


For $(U,\tau,q)$ in (R4) or on its boundary,
$$
 L(\tau)\le qU\le U\le H(\tau).
$$
This follows directly from the monotone left and right summands. Thus both the physical projection $(U,\tau)$ and its inverse projection $(qU,\tau)$ are in $\bar D$. On the outer boundary $U=H(\tau)$, $|\tau|<.15$, select $q=q_i$, obtaining a physical contact. On the inner boundary $U=L(\tau)$ select the physical precursor $U_{\rm phys}=L(\tau)/q_i$ at $q_i$, obtaining an inverse contact. At the extreme $\tau$ the two contact intervals for this $i$ are
$$
           [.2/q_i,3.8],\qquad [.2,3.8 q_i],
$$
and their union is the whole platform. These statements concern each $i$ separately and each sign branch. The folds are quadratic in $q-q_i$: near a physical contact the left summand of (R4) vanishes identically and the remaining projected defining function is $E(U)+J(\tau)-1$. Near an inverse contact use $(V,\tau)=(qU,\tau)$ and the right summand vanishes identically, leaving $C(V)+J(\tau)-1$. The quadratic term is the last summand in (R4). At the common platform interiors both assertions hold, and the projections of the two types must be treated together.

## 3. Containment of every image segment

Let $Y=X'$ be the inversion of a point in a closed body (R4). Write $V=U(Y)=qU$, and $Y_\lambda=O+\lambda(Y-O)$, $0\le\lambda\le1$. Then
$$
 U_\lambda=1+(V-1-q)\lambda+q\lambda^2,\qquad
 \frac{d}{d\lambda}\tau(Y_\lambda)=
       \frac{t(Y)(1-q\lambda^2)}{U_\lambda^2}. \tag{R5}
$$
In particular the absolute $\tau$ value is nonincreasing from the image toward $O$, so the permitted interval $[L,H]$ only expands. By convexity $U_\lambda\le\max(1,V)$. If $V\le 1-q$ the quadratic is decreasing on $[0,1]$, hence $U_\lambda\ge V$. If $V>1-q$, monotonicity in $V$ at fixed $\lambda$ gives $U_\lambda\ge1-q\ge.48$. These lower bounds keep $U_\lambda$ in the permitted interval. Every segment is inside $\bar D$, with its interior strictly inside. At $t(Y)=0$ strictness on the interior follows from the same bounds and strict radial increase toward the center when $V$ is close to the lower edge.


## 4. Connections and transverse perturbation

For each sign chart one can join the pieces by a chain of short tubes centered on
$$
                         U=1.2,\quad \tau=0,\quad q\nearrow1.
$$
The coordinate chart extends along this line to a neighborhood of $q=1$ by (R3), where the chain meets the main sphere normally in the coordinate sense of being transverse to the face $q=1$. The chain crosses all bodies of that sign on their two flat coordinate faces $q=q_i\pm\epsilon_i$ in regions where all other summands in (R4) vanish. For $.48\le q\le1$ along the line the physical and image projections and the whole segment in (R5) stay strictly inside $D$. In fact $V=1.2q$ and $U_\lambda$ is at least
$1-(1-.2q)^2/(4q)>.57$, and at most $1.2$. These margins persist under sufficiently small perturbations. Thus introduce a narrow cylinder in the two transverse coordinates in each gap, overlapping the bodies at the ends. Round each circular junction locally and retain the entire central ball. To see the smoothing directly, near a junction one coordinate is the signed face distance $q-q_{\rm end}$ with the sign chosen positive outside, another the transverse cylinder radius minus its small positive radius. Locally the union is the region where at least one coordinate is negative. Replace the minimum by its convolution with a compactly supported nonnegative even smooth kernel of small radius in the two coordinates. The resulting function is at most the minimum by concavity, agrees with it away from a small neighborhood of the diagonal, and its derivative in the common $(1,1)$ direction is one. Its zero set is therefore regular and differs from the original corner only near the junction. This construction keeps the core ball and does not reach any of the folds. The segment containment persists by compactness of the line with the stated margins. Use reflected tubes on the second branch.

The result has a connected interior, compact smooth one-sided connected boundary and connected exterior. Indeed one joins successive disjoint ball pieces by one tube per gap. Each operation deletes a disk from each of two distinct connected spherical boundaries and joins the boundary circles by an annulus. The attachment graph is a tree. The resulting smooth embedded sphere separates space into the bounded material side and the connected unbounded side. The whole construction is invariant under $M$.

For a small nonzero rotation of the entire body about $L$, the center becomes $O'=(h\sin\epsilon,h\cos\epsilon,0)$. The core radius and both axis intersections are unchanged. All meridian projections, segment containment and net clearances are unchanged. Near the two points of $L$ the two core spheres about $O'$ and $MO'$ intersect transversely since the two normals have nonzero opposite $x$ components and common nonzero components in the mirror plane. In particular this is a geometric way to achieve a crossing at these points. It does not establish survival of the axial trace condition under the rotation. In the symmetric starting geometry the ball patches are coincident, and the physical pressure compatibility discussed in the companion notes is necessary for such a perturbation.

## 5. A second numerical range, including the prescribed right-angle normal

The same construction also works uniformly when $.5\le h^2\le.54$ in the units $R=1$. Use
$$
 C(U)=\chi((.58-U)/.02),\quad E(U)=\chi((U-4.5)/.3),\quad
 J(\tau)=\chi((|\tau|-.05)/.01)
$$
instead of (R2). Now $L(\tau)\in[.56,.58]$, $H(\tau)\in[4.5,4.8]$, $|\tau|\le.06$. The axis is excluded because $U-\delta-\tau^2U^2>0$ throughout these bounds. Use $.39<q<.41$ for the disjoint contact bands, replacing the formula in (R3) by $y=(U+2h^2-1-1/q)/(2h)$ and $\rho^2=U-\delta-\tau^2U^2$. For $U\in[.56/.41,4.8]$ one has $|y|<.94\rho$. A direct check uses
$$
 2(.94)^2(U-.5-.06^2 U^2)>(U+c)^2
$$
at both endpoints in $U$ and $c=-1/.39,\ .08-1/.41$. Concavity in $U$ and convexity of the right side in $c$ give the whole range. The plateau intervals cover since $.39^2\cdot4.5>.58$. In the pullback defining $w$ for (R4), take the transition from $w=qU$ to $w=U$ between $U=1.6$ and $U=2.5$, so both cutoff terms are zero there. On the image segments the lower bound for $V>1-q$ is now $1-q\ge.59>.58$. Use connecting tubes near $U=1.8,\tau=0$, where the angular chart remains valid to $q=1$ by direct substitution. The segment lower bound there is $1-(1-.8q)^2/(4q)>.69$ for $.39\le q\le1$. All other parts of §§2–4 apply with these changes.

For a designated oblique direction $e=c e_z+\gamma e_y$, $c=\sqrt{1-\gamma^2}$, the requested normal $\nu=(e_z-e_x)/\sqrt2$ has $\nu\cdot e=c/\sqrt2$. With $h^2=(1+\gamma^2)/2$ the normal at the positive intersection has that same axial component, and a rotation about $L$ gives precisely the indicated normal. This is still only a geometric assignment. After such a rotation the principal cancellation for a center in the mirror needs to be recalculated.
