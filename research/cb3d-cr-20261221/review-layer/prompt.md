Run_id: 20261221T104520Z_0de133b84e4b. Statement: Fix the following one-seam envelope in the unit-frequency experiment $p=e^{iz}$ with coefficient exactly one. With $M$ reversing $x$, let $O$ be the interior of the closed union of a legal material and its reflection. A legal material is a bounded nonempty path-connected open set with compact connected smooth one-sided embedded complete wall and connected own exterior. Assume the exterior $E$ of $O$ is the connected common fluid, $\partial O$ consists of two connected smooth faces $\Sigma\subset\{x<0\},M\Sigma$ with one smooth compact closed seam $\Gamma$ in $x=0$, and the exterior sector is a right angle at every point of the seam. As in the one-room mirror geometry, $\partial A$ of the starting material is $M\Sigma$, a buried face continuing it smoothly across the seam into $x<0$, and the seam itself. Here the actual starting material is used only to supply a smooth germ. The total $Z$ on $E$ solves $(\Delta+1)Z=0$ with zero Dirichlet trace, $Z-p$ Sommerfeld outgoing. Use the actual $L^2$ pressure components $g_1,g_2$ on $\Sigma$ of the normal derivative of $Z$ into $E$. Fix any one operator $C=R+iH$ on $L^2(\Sigma)$ where $R,H$ are complex linear extensions of bounded real symmetric operators and $H\ge c\,\mathrm{Id}>0$.

Prove that every such fixed envelope admits a smooth one-parameter family of legal mirror completions $A_\delta,MA_\delta$ for all sufficiently small $\delta>0$, with common exterior $E$ and just one chamber $Q_\delta=MA_\delta\setminus\bar A_\delta\subset\{x<0\}$. All changes are confined to the buried face and reflected copy, locally in the parameter supported off the seam. Let $v_j$ solve the true chamber Helmholtz equation with zero trace on the buried face and $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$ for the outer normal of $Q_\delta$, $\gamma$ denoting trace. Put $V_{ij}=\int_\Sigma g_i\gamma v_j,\ \Phi=-\Im\operatorname{tr}V$. For this same impedance and experiment, prove
$$
 \Phi=L\delta^2+o(\delta^2),\qquad
 d\Phi/d\delta=2L\delta+o(\delta),\qquad L=\sum_j\langle g_j,Hg_j\rangle>0
$$
and $\|V\|_2\asymp\sqrt\Phi$. The path therefore reaches each positive smaller level by actual strict descent. Compute its fixed-coordinate cumulative costs and show that its limit does not give two legal different materials. The result concerns the infimum under *unrestricted* changes of the buried wall and leaves the existence of a legal zero undecided.
. Proof:
# theorem thm:all_levels_with_loss_of_geometry

## statement
Fix the following one-seam envelope in the unit-frequency experiment $p=e^{iz}$ with coefficient exactly one. With $M$ reversing $x$, let $O$ be the interior of the closed union of a legal material and its reflection. A legal material is a bounded nonempty path-connected open set with compact connected smooth one-sided embedded complete wall and connected own exterior. Assume the exterior $E$ of $O$ is the connected common fluid, $\partial O$ consists of two connected smooth faces $\Sigma\subset\{x<0\},M\Sigma$ with one smooth compact closed seam $\Gamma$ in $x=0$, and the exterior sector is a right angle at every point of the seam. As in the one-room mirror geometry, $\partial A$ of the starting material is $M\Sigma$, a buried face continuing it smoothly across the seam into $x<0$, and the seam itself. Here the actual starting material is used only to supply a smooth germ. The total $Z$ on $E$ solves $(\Delta+1)Z=0$ with zero Dirichlet trace, $Z-p$ Sommerfeld outgoing. Use the actual $L^2$ pressure components $g_1,g_2$ on $\Sigma$ of the normal derivative of $Z$ into $E$. Fix any one operator $C=R+iH$ on $L^2(\Sigma)$ where $R,H$ are complex linear extensions of bounded real symmetric operators and $H\ge c\,\mathrm{Id}>0$.

Prove that every such fixed envelope admits a smooth one-parameter family of legal mirror completions $A_\delta,MA_\delta$ for all sufficiently small $\delta>0$, with common exterior $E$ and just one chamber $Q_\delta=MA_\delta\setminus\bar A_\delta\subset\{x<0\}$. All changes are confined to the buried face and reflected copy, locally in the parameter supported off the seam. Let $v_j$ solve the true chamber Helmholtz equation with zero trace on the buried face and $\partial_\nu v_j+C\gamma v_j=g_j$ on $\Sigma$ for the outer normal of $Q_\delta$, $\gamma$ denoting trace. Put $V_{ij}=\int_\Sigma g_i\gamma v_j,\ \Phi=-\Im\operatorname{tr}V$. For this same impedance and experiment, prove
$$
 \Phi=L\delta^2+o(\delta^2),\qquad
 d\Phi/d\delta=2L\delta+o(\delta),\qquad L=\sum_j\langle g_j,Hg_j\rangle>0
$$
and $\|V\|_2\asymp\sqrt\Phi$. The path therefore reaches each positive smaller level by actual strict descent. Compute its fixed-coordinate cumulative costs and show that its limit does not give two legal different materials. The result concerns the infimum under *unrestricted* changes of the buried wall and leaves the existence of a legal zero undecided.

## proof
### The actual buried face

Use the compact surface with boundary $\bar\Sigma$. Start with inward normal coordinates, writing $\widehat F(P,n)=P-n\nu(P)$ for small distance $n$ into $O$ from this face. Extend the face smoothly a little past $\Gamma$. In a seam collar use the geodesic distance $s$ into the face and a local or periodic arclength coordinate $\theta$ on $\Gamma$. By orthogonality the smooth full wall of the starting material has the equation $s=H_0(n,\theta)$ in these coordinates, for $n$ close to zero of both signs, with $H_0=O(n^2)$. The part at $n<0$ is the exposed face $M\Sigma$. Replace the map by
$$
 F(s,\theta,n)=\widehat F(s+\chi(s) H_0(n,\theta),\theta,n)
$$
in the collar, $\chi$ one near zero and cut off in a fixed smaller collar. Keep the ordinary map elsewhere. It is an embedding for sufficiently small fixed $|n|$ by the tubular neighborhood theorem, compactness and the derivative of the shift. On the edge its two positive coordinate directions $s,n$ point into $x<0$ with $x$ component $-1/\sqrt2$, by the two reflected orthogonal faces. The local exterior is $s>0,n<0$. The positive quadrant $s,n>0$ lies inside the envelope, with $x<0$, and the axis $s=0,n>0$ is the starting buried germ. The rest of the thin layer inward from the face lies in $O\cap\{x<0\}$ by compactness.

Choose a fixed plane curve in dimensionless coordinates $(S,N)$ starting at $(0,0)$, ascending vertically for a positive length $a$, bending monotonically to the right and terminating in the horizontal ray $N=1$, $S\ge b_0$. Use a smooth tangent $(\sin\vartheta,\cos\vartheta)$ with $\vartheta$ going from zero to $\pi/2$, strictly increasing during the bend and constant on the end segments. Scale the curve to the prescribed terminal height. For $S>0$ write $N=d(S)$ for the height, with $a\le d\le1$. In the scaled layer use the interior
$$
  P\in\Sigma,\qquad 0<n<\delta d(s/\delta),
 \tag{Lyr1}
$$
with height simply $\delta$ off the seam collar. Its image under $F$ is $Q_\delta$. The new face $I_\delta$ is the image of the scaled curve including its vertical portion $s=0,\ 0<n\le a\delta$, continued at height $n=\delta$ away from the collar. This is smooth even where height as a function of $s$ is singular. The vertical segment gives exact agreement with the starting germ. Uniformly in this representation the volume density in $(P,n)$ with base measure $dS_P$ is $1+O(n)$ since the shift is $O(n^2)$.

Set $A_\delta=O\setminus\overline{Q_\delta}$. Its entire boundary is $I_\delta\cup M\Sigma\cup\Gamma$. Indeed open points of $\Sigma$ have a full one-sided layer on the $O$ side, so are exterior points of $A_\delta$, and at the rim the new material is locally on $s<0$ by the vertical segment. All other points follow from the smooth single-face charts. The boundary is compact embedded one-sided, connected since the new face has the connectivity of the old exposed face and joins the reflected one, and smooth by the germ agreement. The connected layer contains a normal product of thickness $a\delta$ over the connected open face. The whole exterior is $E\cup\Sigma\cup Q_\delta$ and is connected. The material is nonempty by the unchanged common-material sector. It is connected because the material component adjacent to a smooth boundary point is unique and locally constant on this connected boundary and each component must have a boundary point. These smooth open domains are path-connected. The reflected layer has the opposite sign of $x$ with the closures meeting only at the rim. Thus reflection gives precisely the other exterior, $Q_\delta$ is exactly the asserted difference chamber and the common fluid is exactly $E$. The symmetric difference has volume
$$
       2|Q_\delta|=2\delta|\Sigma|+O(\delta^2)
$$
by (Lyr1), since only a strip of area $O(\delta)$ has modified height.

### A uniform variational estimate with one parameter derivative

In the space of $H^1(Q_\delta)$ functions vanishing on $I_\delta$, use the gradient norm. Integrate down each fiber from its zero upper trace. Fubini and Cauchy–Schwarz, with the uniform volume comparisons and bounded $\partial_n F$, yield
$$
 \|w\|_{L^2(Q_\delta)}\le K\delta\|\nabla w\|_2,\qquad
 \|\gamma w\|_2\le K\delta^{1/2}\|\nabla w\|_2.                  \tag{Lyr2}
$$
The upper trace on the smoothly graphed part gives the fiber value for almost every $P$, by local traces away from $s=0$. The omitted vertical side does not enter either integral. The weak form
$$
 \int_{Q_\delta}(\nabla v\cdot\nabla\bar w-v\bar w)
       +\int_\Sigma (C\gamma v)\overline{\gamma w}
$$
has real part at $v=w$ bounded below by half the gradient norm squared for small $\delta$. Thus for any $g\in L^2(\Sigma)$ the solution has $\|\nabla v\|_2\le K'\sqrt\delta\|g\|_2$ by the coercive form theorem. Denote its trace by $T_\delta g$.

For $|t|$ small map $Q_\delta$ to $Q_{e^t\delta}$ in the same chart by
$$
 n'=e^t n,\qquad
 s'=s\{1+(e^t-1)\xi(s/\delta)\zeta(n/\delta)\},
 \qquad\theta'=\theta .
$$
Here $\xi=1$ for $s/\delta\le b_0+1$ and is zero beyond $b_0+2$, $\zeta=0$ near zero and one at and above $a$. Take smooth cutoffs. Off the collar only $n$ changes. This is the identity on $\Sigma$ and scales both coordinates on the bend. On the vertical part it scales the normal coordinate, and on the horizontal part it maps the full ray to the new horizontal ray by a strictly increasing parametrization. For a fixed small parameter interval the differential differs from the identity by $O(|t|)$ in smooth local charts, uniformly in $\delta$, since each factor $1/\delta$ from the transition in the $s'$ formula is accompanied by $s=O(\delta)$. The map is invertible fiberwise at fixed $n$, carries both boundaries with the stipulated sides, and has bounded differential and inverse. Its parameter derivatives through order two have the same uniform boundedness for the maps and spatial differentials. This proves smooth local motion with actual normal change supported off the seam, including compact support relative to the open buried wall for each positive parameter.

Pull back the variational form via this map. The face term and right side are unchanged. The bulk matrices are the Jacobian times the inverse differential times its transpose for energy and the Jacobian for mass. Their first parameter derivatives are uniformly bounded. By (Lyr2) the differentiated form is uniformly bounded in the gradient norm and the inverse of the original form is uniformly bounded too. Differentiating the pulled-back inverse at $t=0$ therefore gives
$$
 \|T_\delta\|_{2\to2}
        +\|\delta\,\partial_\delta T_\delta\|_{2\to2}\le K''\delta.
 \tag{Lyr3}
$$
The derivative of the trace is taken on the same physical face.

First fix a smooth $g$ supported compactly in $\Sigma$. For small $\delta$ put $v_{\rm app}(F(P,n))=(\delta-n)g(P)$. It vanishes on the whole new face and has outward derivative $g$ on $\Sigma$, since $\partial_n F|_{n=0}=-\nu$. Its Helmholtz residual is bounded pointwise by a constant depending on $g$ and the fixed chart. At parameter $t$ use the same formula at thickness $e^t\delta$. The pulled-back volume residual and its $t$ derivative are both uniformly bounded pointwise. In fact the support is away from the bend and the only change in the volume charts there is $n\mapsto e^tn$. Its boundary residual is $e^t\delta Cg$. Testing these two residuals, including the pulled volume Jacobian and its derivative, gives a dual norm $O_g(\delta^{3/2})$ both before and after one parameter derivative, by (Lyr2) and the layer volume. Inverting the pulled form as above proves gradient error and differentiated gradient error $O_g(\delta^{3/2})$. Thus
$$
 T_\delta g=\delta g+O_{L^2,g}(\delta^2),\qquad
 \delta\,\partial_\delta T_\delta g=\delta g+O_{L^2,g}(\delta^2).
$$
By (Lyr3) and density, after division by $\delta$ both expressions converge strongly to $g$ for every fixed $L^2$ datum. This statement uses strong convergence, with no operator norm claim on the differences from the identity.

### The descent on one and the same physical exterior

The two real $g_j$ are linearly independent. Any annihilating real combination would give zero Cauchy data on an open face. Extension by zero and continuation force the combination of the real and imaginary parts of $Z$ to vanish everywhere in $E$, contradicting the same nonzero combination of $\cos z,\sin z$ at infinity. Testing the weak equations against the solutions gives $\Phi=\sum_j\langle T_\delta g_j,H T_\delta g_j\rangle$, with conjugation on the first entry. Strong convergence and its derivative version give the two asserted formulas with $L>0$. Also $V/\delta$ tends to the positive definite real Gram matrix. In particular on this path the two pressure projections have the size of the full trace. No adjustment of impedance or illumination is made.

Take one sufficiently small *finite* $\delta_0>0$. For $0<\delta\le\delta_0$ we have, for example, $L\delta\le\partial_\delta\Phi\le3L\delta$. Decrease $\delta$ continuously or solve for the unique thicknesses $\delta_j$ with $\Phi(\delta_j)=2^{-j}\Phi(\delta_0)$. The ratios tend to $2^{-1/2}$ and this is a genuine decrease after each actual recomputation. Each positive step uses a geometric path supported off the edge, with no common positive support clearance required across different steps.

For clarity, equality of far fields at any one of these thicknesses would imply equality of the two actual totals on $E$ by Rellich and continuation, hence equality there with $Z$ by the two exposed Dirichlet data and exterior uniqueness. The real components in the chamber would have zero trace and conormal $g_j$ on $\Sigma$ by interior smoothness across this face. Their weak identities up to the seam also follow by Green's formula, since the total of $A_\delta$ is smooth up to its own wall. By the inverse above they would both have trace $T_\delta g_j=0$, impossible. Nothing here requires a limit passage in the true exterior problems.

### The exact derivative cost of the degenerating bend

Fix as abstract buried surface the smooth surface $\bar\Sigma$ with edge. Use a collar parameter $r$ on this reference surface equal to the original face distance. Parametrize the chosen planar curve once as $(S(q),N(q))$ for $q\ge0$, vertical unit speed near zero, and $(q,1)$ for sufficiently large $q$. This reparametrization is possible. Use arclength first and then smoothly correct the constant shift of the eventual horizontal coordinate over a sufficiently long interval to keep positive speed. Define the embeddings in the fixed reference collar by
$$
 P_\delta(r,\theta)=F(\delta S(r/\delta),\theta,\delta N(r/\delta)),
$$
and by $F(P,\delta)$ elsewhere. On the reflected exposed part keep the original parametrization, taking signed continuation through the edge coordinate in the unaltered germ. These are smooth embeddings on the entire fixed abstract wall. In a fixed finite smooth atlas, for every integer $m\ge0$ and sufficiently small $\delta$,
$$
 c_m\delta^{1-m}\le\|\delta\partial_\delta P_\delta\|_{C^m}
                       \le C_m\delta^{1-m}.
 \tag{Lyr4}
$$

Indeed the scaled profile in the bend for the logarithmic derivative is $\delta(S-qS',N-qN')$, composed with the smooth differential of $F$. On the horizontal tail it is just $\delta(0,1)$. This proves the upper bounds by differentiation. At a fixed seam angle, in the component along the initial inward normal to $\Sigma$, the expression divided by $\delta$ converges on bounded $q$ intervals in every fixed norm to $N-qN'$. This function vanishes near zero and equals one on the tail, so no derivative order is identically zero. As $\partial_r=\delta^{-1}\partial_q$ there, the lower bounds follow. The same scale of lower and upper bounds holds for $P_\delta-P_{\delta'}$ when $\delta'/\delta$ tends to $2^{-1/2}$ as in the halving sequence. In that case the limiting profile in this component is $N(q)-2^{-1/2}N(\sqrt2 q)$, again zero near zero and nonzero constant on the tail.

Thus in the indicated reference the total $C^0$ cost is finite, and every cost from $C^1$ up diverges, both continuously and for the successive halvings. The geometric failure is independent of the chart. The symmetric difference tends to zero, the only set limit of either closure is the closed envelope, and its two exposed faces meet at a genuine corner. The distance of any point in the removed layer to the new closure is $O(\delta)$ by moving up its short fiber, which proves the closure assertion. There is neither a positive asymmetric volume margin nor a legal distinct pair in the limit. This example separates a real descent through all levels from a proof of convergence in the required class.


Use AGENTS.md to verify the above proof for the statement.