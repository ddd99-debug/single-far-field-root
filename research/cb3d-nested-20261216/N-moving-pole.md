# N279. Simultaneous movable-pole lower bound and the geometry of saturation

This note concerns the one-sheet finite-Green branch of NRS-8 with the inner signed meridian meeting the axis and both signed walls in the open domain of physical continuation. In particular a full genuine entrance collar of the inner wall suffices; there is no assumption on the regularity of the omitted continuum. The conclusions are quantitative lower bounds, and a conditional restriction in the event of exact saturation. We do not impose an external auxiliary incident field.

Let $D=\mathbb C\setminus L$ with $L$ the full nondegenerate compact continuum of N260. Include infinity to uniformize $D$ by a disk coordinate $x=x(a)$ taking infinity to 0. In the opposite slot $c=-\rho+iz$ take $y=\overline{x(-\bar c)}$. Let $O_A,O_B$ be the images of the signed exteriors, with the pole included. Then $0\in O_B\Subset O_A\Subset\mathbb D$. The disks $O_A,O_B$ here need not be round; their boundaries are simple analytic curves. The two signed sections are disks since the inner body meets the axis, and so does the outer body by inclusion and the common axial symmetry. Analyticity of their real walls inside the physical continuation follows from the regular real zero-arc argument, including N117 at the axis. On those walls $y=\bar x$.

Take the normalization $S$ of the union of projected common curve components containing the two wall germs, retaining each component just once. This can be taken using the tensor condition of NRS-8, in the product of the two finite domains. Each projection is nonconstant and near ordinary wall points the physical common germ lifts to this normalization. Isolated singular points of an analytic curve do not affect the integrations along its arcs. We need no properness at the two missing zero coordinates of the punctured disks. For any auxiliary point $p\in O_B$ set
\[
   G_p(x)=\log\left|\frac{1-\bar p x}{x-p}\right|,\qquad
   m_p=\min(G_p(x),G_{\bar p}(y)).
\]
Away from simultaneous poles, the minimum is finite, positive and superharmonic; near a sole pole it is the other harmonic member. A simultaneous pole can only lie off the two real walls, and no cardinality assumption about the exceptional parameters is needed. At a common pole the minimum is superharmonic with a positive logarithmic singularity, by the ordinary minimum rule for positive superharmonic functions. Denote its full Laplacian mass by $Q_p=(-\Delta m_p)(S)$, possibly infinite.

Use the unit normal $n_i$ toward $O_i$ on $\partial O_i$ and arclength in the uniformizing disk. Then for every $p\in O_B$
\[
 Q_p\ \ge\ 8\pi+
     4\sum_{i=A,B}\int_{\partial O_i}(-\partial_{n_i}G_p)_+\,ds .     \tag{1}
\]
In addition any regular portion of a tie off the two signed wall germs carries its own positive charge if the two harmonic functions are different as germs.

Indeed the opposite graph is the holomorphic Schwarz germ with boundary value $\bar x$, so the normal derivative of the second function along the graph in the first variable is minus that of the first. The tie density is $2|\partial_{n_i}G_p|$. The divergence theorem in $O_i$ gives signed integral $2\pi$ for its inward normal. The portions where the derivative vanishes contribute zero to this lower bound. The same computation on either real wall gives (1), including if a single component carries both ovals. Away from poles the off-wall assertion is the jump formula for two harmonic functions; critical zeros of a nonidentically zero harmonic difference are approached by regular ones.

Suppose one can prove $Q_p\le8\pi$ simultaneously for all points of a countable dense subset $\mathcal P$ of $O_B$. These are upper bounds on the **entire** charge, not only on the selected sources of NGR-1. Then:

* The domain $O_B$ is geodesically convex for the disk metric; the closed hyperbolic tangent half-plane on the $O_A$ side of each point of $\partial O_A$ contains $O_B$ as well.
* For every point of the normalization off the two real wall germs, with $x\ne\bar y$, the open domain $O_B$ lies entirely on one side of the hyperbolic perpendicular bisector of $x,\bar y$. In particular the active ordering of the two Green values is strict and independent of the pole throughout $O_B$, allowing a sole infinite value.

For the first assertion (1) gives nonnegative derivatives everywhere for every pole in $\mathcal P$, then for all $p\in O_B$ by continuity. At a fixed wall point $x_0$ use the disk automorphism $z\mapsto (z-x_0)/(1-\bar x_0 z)$. The unit normal transforms by a positive multiple, and the sign in question at zero is that of the Euclidean inner product of this normal with the transformed pole. This follows directly by differentiating $G_p$ at 0. The diameter perpendicular to the normal is the hyperbolic tangent. Thus the required half-planes contain $O_B$, strictly so for points of this open set. Consequently the hyperbolic segment between any two points of $O_B$ lies in every such open half-plane for $\partial O_B$. To see strict containment just send the corresponding tangent line to a diameter; two points on the same side cannot be joined by a geodesic crossing the diameter twice or touching it tangentially. The segment cannot meet $\partial O_B$ and so remains inside.

For each selected pole a harmonic difference on a component cannot vanish identically, by its wall integral. There can be no extra regular ties and hence no extra ties except possibly singularities of the wall union itself: at a point physically away from both walls the zero set of the difference, if nonempty away from poles, contains nearby regular arcs. In particular for $x\ne\bar y$ no such tie is possible. For a fixed normalized point with $x\ne\bar y$, the difference is continuous as a function of pole away from $x,\bar y$, and has fixed sign on small neighborhoods of those poles taken individually. To rule out a sign change between selected poles, use the stronger fact that the difference for any $p$ cannot have a regular off-wall zero on $S$: such a zero persists for nearby poles by the implicit function theorem and contradicts density of $\mathcal P$. Identical vanishing is again impossible by (1)'s signed wall calculation. Thus arbitrary $p$ also cannot have a tie at this point. Equality of hyperbolic distances is equivalent to equality of Green values since $G_p=-\log\tanh(\operatorname{dist}(p,\cdot)/2)$ for the curvature $-1$ convention. This proves the second assertion.

## Boundary consequence

Choose $0<r<1$ with $\{|p|\le r\}\subset O_B$. Consider any joint sequence of ordinary off-real points in $S$ with $x\to \xi,\ \bar y\to\eta$ on the unit circle, $G_0(x)\le G_0(\bar y)$ throughout. Under the same upper bounds one obtains
\[
 \liminf \frac{\log(1/|y|)}{\log(1/|x|)}
   \ \ge\ \sup_{|p|=r}\frac{|\eta-p|^2}{|\xi-p|^2}
   \ \ge\ 1+\frac{r|\xi-\eta|^2}{(1-r)^2} .                         \tag{2}
\]
Indeed by the pole independence $G_p(x)\le G_p(\bar y)$ for all such poles, and $G_p(w)/G_0(w)$ tends to $(1-|p|^2)/|\zeta-p|^2$ as $w\to\zeta$ on the unit circle, by the explicit formula. Taking $p=r\xi$ gives the last inequality. In fact the gain can be linear by using $p=r(\xi-\eta)/|\xi-\eta|$ for distinct limits, giving a lower bound $1+2r|\xi-\eta|/(1+r)^2$.

Failure of either geometric test forces more than $8\pi$ of true charge for an open set of auxiliary pole locations, since a negative derivative or a regular off-real tie persists on an open set. This involves the same common complex curves at every pole, not new incident fields. It is not an unconditional geometric restriction without the total upper bound. In particular a graph budget for only one pole, or the observation that one entry dies faster than the other, does not give (2).
