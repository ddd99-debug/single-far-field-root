# A finite crossing with a hidden disk and a compatible circular rim

HM author proof. All coordinates below are physical at $k=1$. Write $r=|u|$, $v=(1-r^2/b^2)^{1/2}$, $\tau=2/\sqrt{15}$, $a=b\sqrt{15}/4$, $a_i=b\sqrt7/4$. Put $Y=y/b$, $Z_0=z/b$. In the question's initial design use
$$
 X_0(t,u)=b\tau(t+1/4)(t+3/4),\qquad f=X_0(-v,u),\quad g=X_0(v,u).
$$
A point in the ball $\xi^2+|u|^2<b^2$ maps to $((\xi/b+1-r^2/b^2+3/16)b\tau,u)$, a global diffeomorphism with determinant $\tau$. This proves all the material, wall and own-exterior requirements at the fold as well. We have $g>0$, $g+f=2b\tau(v^2+3/16)>0$ and $g-f=2b\tau v$. The sign of $f$ is negative precisely in $a_i<r<a$, where the two open materials overlap in $f<x<-f$. The overlap is a solid open ring, the only wall intersections are the two circles $x=0$ at $a_i,a$, and
$$
 f_r|_{a}=1,\qquad f_r|_{a_i}=-\sqrt7/(3\sqrt{15}).
$$
The bare reference is excluded. Indeed it and its reflection rotate about the $x$ axis. Rotating equality would give infinitely many incident directions with equality. On the same bounded nonempty $Q$ below the corresponding true totals are Dirichlet modes. Every finite selection of distinct planes is independent there by continuation to the own infinity and the growing-ball mean square of the incident sum. Compact Dirichlet embedding rules this out. This is the direct two-rotating-body part of R191. No unrestricted extension of that theorem to a partially rotating surface is used.

The trial change (2) is a diffeomorphism by positive fiber scaling, commutes with $M,J$ when its exponent is even in $y$, and preserves both zero contours and the outer slope since the scale there is one. It does not automatically solve the edge equations. We instead make the following small change in signed boundary coordinates. In particular it can still be made on an exact ball with a smooth fold.

## The chosen shape

For $s=t+1/4$ set
$$
 L(s)=\exp\{(2\delta)^{1/3}-(\delta/|s|)^{1/3}\},\quad L(0)=0,
 \qquad
 X(t,u)=b\tau s(1/2-s+2sL(s))(1+\epsilon Y^2 Z_0 L(s)).
 \tag{G}
$$
Use $f=X(-v,u),g=X(v,u)$ and $A=\{r<b,\ f<x<g\}$. Choose $0<\delta$ small, then $0<\epsilon$ small. All strict smallness conditions below are simultaneous open inequalities or hold for all sufficiently small such parameters.

On the parameter sphere $t^2+Y^2+Z_0^2=1$ the scaled first coordinate converges in $C^1$ to $X_0/b$. Indeed $L$ and $sL'$ stay bounded, tend to $1,0$ away from zero and $s^2(L-1)$ tends to zero in $C^1$ by splitting near zero. The perturbation involving $\epsilon$ costs $O(\epsilon)$ in $C^1$. The resulting map is a smooth embedding. For example extend the first-coordinate displacement in a fixed tubular chart of the old sphere, cut off normally and add it to the identity. Its derivative has norm less than one for the displacement, giving a global diffeomorphism. At $v=0$ the signed coordinate derivative of $X$ is strictly positive, so there is no tip. The two graphs in the open footprint remain strictly ordered, by this derivative near zero and compactness elsewhere. The bounded side is the stated fiber interval. The star inequalities are also strict. With center $x=b/2$, the requisite inequalities on the two faces follow initially from
$$
 (f-r f_r)/b=\tau(35/16-v^2-1/v),\qquad
 (g-r g_r)/b=\tau(35/16-v^2+1/v).
$$
The maximum of the former is $<0.16$ and the minimum of the latter $>1.12$. At the fold the unit normal points radially out. Compactness and $C^1$ closeness retain a positive bound on the support function about this center in scaled units.

The two simple zeros of the lower branch stay exactly at $v=1/4,3/4$, since $L(-1/2)=1$. No other zero is created. The sign, the strict lower bounds for $g$ and $g+f$, and transversality persist. The outer jet of $f$ to **every** order is now that of
$$
 x=b\tau(1/16-v^2)= (r^2-a^2)/(2a).
$$
The inner slope changes by $o(1)$ and stays negative. On the outer circle the two walls meet at a right angle and each meets the mirror at $\pi/4$. There is no finite-order mismatch built into these outer jets. In fact in parabolic coordinates $s_1=|X_{\rm phys}|-x$, $t_1=|X_{\rm phys}|+x$, $\theta=\arg(z+iy)$, the model sheets are $s_1=a$ and $t_1=a$. The Laplacian is
$$
 \tfrac4{s_1+t_1}[\partial_{s_1}s_1\partial_{s_1}+\partial_{t_1}t_1\partial_{t_1}]
       +(s_1t_1)^{-1}\partial_\theta^2
$$
in divergence notation. For every $m\ge0$ solve $(tF_m')'+(t/4-m^2/(4t))F_m=0$ with $F_m(a)=0$, $F_m'(a)=1$. The products $F_m(s_1)F_m(t_1)\cos(m\theta)$ are genuine analytic local mirror-even and $J$-even Helmholtz fields vanishing on both model sheets. In particular $m=0,1$ supply independent complete formal jets for (G). They supply neither an actual field on the changed walls nor a condition on its incoming spectrum.

There is no open piece invariant infinitesimally under any nonzero rigid motion. Each connected signed side $s>0$, $s<0$ on the parameter sphere is analytic. Tangency on an open patch propagates to that side, hence by the jets to formal tangency of the motion to the paraboloid at a rim point. Substitution into the paraboloid equation is polynomial and gives exact tangency everywhere. Writing the motion $d+\omega\times X_{\rm phys}$ and taking its scalar product with $(a,-y,-z)$ there, the cubic terms force $\omega_y=\omega_z=0$, then the affine terms give $d=0$. Rotation about $x$ fails on both actual sides by the $Y^2 Z_0$ term, which also breaks $z$ reflection. The stated $J$ symmetry remains. The departure from the parabolic germ on either side has order a power times $\exp[-(\delta/|s|)^{1/3}]$ on $Y=0$. In particular it does not meet a one-point bound $C\exp[-c/(|s|\log(1/|s|))]$ against that germ. We check the distinct obstruction of analytic arcs in escape.md, before treating any geometry as a candidate.

## Components, values and orientations

For $r<b$ the outer complement consists of the two unbounded ends $|x|>g$, together with $|x|<f$ wherever $f>0$. The gap with $a<r<b$ connects to the open outside $r>b$ at $x=0$ and belongs to $E$, as do both ends. At $r=b$ only the two fold values are excluded from the common fluid. The remaining gap is exactly
$$
 H=\{r<a_i,\ |x|<f\}.
$$
It contains $I=\{x=0,\ r<a_i\}$. The closing circle has no fluid point through which this gap could connect out. Neither individual exterior is disconnected. Two positive radial graphs from any **common** center would have common fluid star-exterior along every outward ray, excluding this $H$.

Filling the gap gives the open $O$ with fibers $(-g,g)$ for $r<a$, and two separate material intervals for $a<r<b$. The point $x=0,r=a$ lies on the boundary. In $O\cap G_A$ this gives the connected chamber with
$$
 Q_-:\quad -g<x<\begin{cases}
 0 &r<a_i,\\
 f &a_i\le r\le a,\\
 -f&a<r<b,
 \end{cases}
 \qquad Q_+:\quad 0<x<f,\quad r<a_i .
$$
One adjoins $I$ to recover $Q$. Its negative room includes the negative half of $H$ and the part of B outside $\bar A$, with the intermediate B wall in the fluid of A where appropriate. $\Sigma$ consists of $x=-g$ joined at the fold to $x=-f$ for $r>a$. It lies in $x<0$, has boundary $C_o$, and its outward normal from $Q_-$ points into $E$. The other open wall is $\Gamma_-=\{x=f,\ a_i<r<a\}$. The positive wall $\Gamma_+=\Gamma_h$ is the complete inner graph over $I$. Both are A walls with chamber normals into A. At $I$ the outward normals are $+e_x,-e_x$ respectively. At $C_i$ the partition has complementary positive angles, at $C_o$ the room has angle $\pi/2$. The union envelope has a reentrant edge there. The closed disk and the closed exposed B face are disjoint compact sets.

Any sufficiently small smooth normal change compactly supported in the interior of $\Gamma_h$ keeps the sign, the clearance to all other faces, the fold and both rims. The changed half of $H$ lies in the filled interval. Thus $O,E,Q_-,I,\beta,T,C_-$ are fixed. The actual exterior of A and $U_A$ need not stay fixed. On the annular lower face one can change $Q_-$ with $O$ fixed away from the rims. A change on an exposed patch changes the envelope and requires recomputation of its solution. Faces on opposite sides of the mirror are paired. Compactly supported changes are in the smooth category only.

## A finite scale, not a small-body test

Write $du=dy\,dz$. The exact values are
$$
 |I|=7\pi b^2/16,\quad |H|=2\int_{r<a_i} f\,du,\quad
 |A\triangle B|=2\int_{r<b}(g-f)\,du+4\int_{a_i<r<a} f\,du .
$$
At zero perturbation the last two are $4\pi\tau b^3(59/3072)$ and $8\pi\tau b^3(1/3-1/96)$. This follows by $r\,dr=-b^2 v\,dv$. Choose the parameters to retain at least $99\%$ of each, $\min g>0.09b$, $\min(g+f)>0.18b$, $\min f>-0.04b$, $\max_{r<a_i} f<0.1 b$, $1.12b<\max g<1.15 b$, and inner slope magnitude $>0.2$. The outer and inner radii differ by more than $0.30b$. Require the derivative of the scaled signed coordinate at the fold $>0.45$. These bounds hold by strict inequalities in the limit.

Use the same unit-shape $Q^{(1)}$ and let $\lambda_j$ be **all** its Dirichlet eigenvalues, with multiplicity. For a deterministic nonresonant experiment only, choose $b^2$ as the midpoint of the leftmost largest gap in $[196,225]$ cut by these levels. This uses an exact existence choice. There are at most $5\cdot9^2=405$ levels in the interval, since the unit room lies in the box $(-1.15,0.1)\times(-1,1)^2$ and separation of variables and domain monotonicity bound the three indices at 225 by $5,9,9$. The full scaled spectrum is at distance at least $29/(812\cdot225)$ from 1. Below 1 there are at least two $J$-even modes. In fact the unit room contains $(-0.78,0)\times(-0.42,0.42)^2$, and the $(1,1,1),(1,1,2)$ Dirichlet modes of this box have levels at most $\pi^2(0.78^{-2}+5\cdot0.84^{-2})<196$. Use their zero extensions in min-max. The hidden chamber lies in a slab of thickness $<0.2b\le3<\pi$ so its first level is strictly higher than 1. The real hidden rank is four by ports.md. The finite unit radius of the physical half-turn cylinder is at least $b$ and the mirror half-thickness exceeds $\pi$. Neither the small-orbit regime of R69 or R1421 nor the half-slab aperture regime in 60-MB2–3 yields this exclusion.

For this one experiment $C_+C_-a=a$ has only $a=0$. The pressure test in escape.md is for **every** $b$ and does not use this spectral choice. One can instead set $b^2=\lambda_2^{J+}$, the second $J$-even level counted with multiplicity, to obtain a true nonzero return at 1. We make no multiplicity claim for that choice. For a level of multiplicity exactly two in the correct symmetry see the independent box construction in rooms-seed.md, with its own recalculated data.

Finally $JA=A$ implies $MA=RA$ where $R=MJ$. Composing the unique own solution with either symmetry leaves $p$ fixed and rotates the observation direction by its inverse. If $Pe_3=d$ is an orthogonal rotation, then the scaled body $k^{-1}PD$ has field $U_D(kP^\top X)$, and its FF4 amplitude is $k^{-1}F_D(P^\top\omega)$. The volume and area scale by $k^{-3},k^{-2}$. This calculation preserves exactly the prescribed incident coefficient.
