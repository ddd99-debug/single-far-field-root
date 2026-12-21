# Annuli of bounded scaled bending at a failed two-phase continuation

Author extension of WC. The labels WC and FBX refer throughout to the manuscript of review-unattained. This extension is not covered by its verdict. The envelope, incidence and outgoing problem are fixed here.

## AB1. A mass estimate with no fixed curvature bound

Keep (WC.1) and (WC.2), reducing the common angular interval as necessary. In a fixed tube use the WC coordinates $-u=r\cos\beta,\ a=r\sin\beta,\ \ell=\log(r/R)$. Write $D$ and $D^2$ for the ambient Euclidean gradient and Hessian. Suppose the individual fluid of each legal comparison fills the region from its buried graph $\beta=\beta_0(r,\theta)$ to $3\pi/4$ for $0<r<r_c$, with no additional wall there. Use $|\beta_0|\le\epsilon/2<1/10$ in the interval of (WC.2). Assume just
$$
           r |D\beta_0|+r^2|D^2\beta_0|\le K<\infty               \tag{AB.1}
$$
there, viewing $\beta_0$ as independent of $\beta$. Bound the indicated extension throughout the stated angular region. All constants may depend on $K$. As always, each actual individual wall is smooth through the join with the prescribed positive arm. No common small radius at which these individual tangents approximate their limiting plane is assumed.

For the same three choices of $w,e$ and $L=2+\|w\|_{L^2(V\cap Q)}$ in WC1, for every $\gamma>0$ there is a $c_\gamma>0$ such that
$$
                             e\ge c_\gamma L^{-\gamma}.          \tag{AB.2}
$$
This applies to the one fixed FBX exterior. In particular it does not suffice to lose just an unweighted curvature bound on thinner annuli while keeping (AB.1), the angular allowance, a clear sector, and a mass growing at most as some power of reciprocal error. The conclusion concerns the Robin pair, the full eigenfunction fit, and the actual cut trace separately. For the different far-field estimate see AB6.

To see that the *local graph condition* allows unbounded curvature, start on any one smooth graph and add to $\beta_0$ a sufficiently small constant times $\psi(r/r_j)$ on a single annulus per graph, $r_j\downarrow0$, with $\psi$ a nonzero smooth bump in $(1,2)$. Each join is untouched on a smaller neighborhood. In the scaled meridian the perturbed arcs tend to a bent arc, so the meridional normal curvature at some point is of order $1/r_j$. The scaled bounds stay uniform. Such changes are effected by an angular cutoff flow supported away from the cut and the seam on each member, with small amplitude and with the reflected change for the other material. They preserve the room and mirror model. This example makes no spectral or accuracy assertion.

## AB2. Local correction on the annulus

Use the order of choice of parameters in WC3–4. First choose the weight constants below, then the required log length $T$, then $R$ so small that $|\ell|<T+4$ lies in the fixed tube, with the stated failure (WC.2) in $|\ell|<1/2$. From now on these radii are fixed. All local estimates that are not used to choose the weight may depend arbitrarily on this compact annulus.

In particular, (WC.4) is needed only on $|\ell|<T+2$ from the wall to a fixed angle slightly above $7\pi/10$ and below $3\pi/4$. For $U_A$ use the fixed-envelope transposition estimate of WC2 directly. In the other cases one can correct the jumps without a cap reaching the rim. On $|\ell|<T+3$ choose a slightly larger angular top below $3\pi/4$. In coordinates $(\ell,(\beta-\beta_0)/(\beta_{\rm top}-\beta_0),\theta)$ round the four artificial meridian corners off the smaller region, keeping the physical lower graph on $|\ell|\le T+5/2$. This gives caps of uniform $C^{1,1}$ character now, since the inner radius is positive and fixed and (AB.1) bounds both charts and inverse charts through two derivatives there. They include a margin above the upper cutoff. The caps are contained in $|x|<R e^{T+4}$, so by zero extension and one-dimensional Poincaré the first Dirichlet level exceeds two for the chosen small $R$. Apply the WC2 construction to the actual jumps on the portion of the cut in this cap. Specifically the zero-boundary inverse of $-\Delta-1$ maps $L^2$ to $H^2$ with uniform annular constants. Testing the inverse against the jumps of value and normal derivative bounds the correcting volume function by $C_{\rm ann}e$ in $L^2$. Subtraction gives a homogeneous field $W$ with zero physical trace as proved in WC2. Tests supported off the artificial boundaries see no additional boundary terms. No extension of this corrected field into the missing core is used.

Thus $D_0=W-Z^c$ is homogeneous inside the region through the interface. It has $L^2$ and smaller-region $H^1$ bounds $C_{\rm ann}L$ including near the graph, and bounds $C_{\rm ann}e$ on the observed interior band $5\pi/8\le\beta\le7\pi/10$. For the latter band use the exterior-side comparison inside a slightly larger exterior band and the interior estimates. Near the buried graph use the zero boundary condition of $W$ and the bounded derivatives of the fixed continuation on this compact annulus. The cap proof takes place at each actual geometry with the actual pressures. The norm bound for the Robin jump comes from applying the full fixed operator before restricting to the annulus.

## AB3. Weight and boundary signs for arbitrary finite scaled bounds

Put $t=\beta-\beta_0$, so $0\le t\le 4$ and
$$
              1\le r|\nabla t|\le C,\qquad r^2|D^2t|\le C .
$$
The exact lower bound uses the angular component $r^{-1}$ of the gradient. The upper bounds follow from (AB.1) and the cylindrical frame, with $\rho$ bounded away from zero. Increase $C$ so it controls the corresponding scaled derivatives of $\ell$ as well. Take a smooth nonnegative radial penalty $p(\ell)$ zero on $[-1,1]$ with $|p'|+|p''|\le 1/100$, and put
$$
                 f=(e^{\lambda t}-1)/\lambda-p(\ell),
                 \quad P=e^{\lambda t},\quad G=\nabla f .
$$
The large constant $\lambda$ is independent of $T,R$. We have
$$
 \begin{split}
  &G=P\nabla t-p'\nabla\ell,\quad
       |G-P\nabla t|\le 1/(100r),\\
  &D^2 f=\lambda P\nabla t\otimes\nabla t+E,\qquad
       |E|+|\mathrm{tr}\,E|\le C_* P/r^2.
 \end{split}
$$
Choose $C_*\ge1$ from these bounds first, $a=10(C_*+1)$, then $\lambda=100(a+C_*+1)$. Use
$$
                  h=\lambda P|\nabla t|^2+aP/r^2 .
$$
In particular $(h-\Delta f)r^2/P$ lies between $a-C_*$ and $a+C_*$. Therefore $4D^2 f+2(h-\Delta f)\mathrm{Id}\ge P r^{-2}\mathrm{Id}$. Also $|\nabla t\cdot G|\ge |\nabla t|\,|G|/2$ by the first line and $P\ge1$. It follows that
$$
   4D^2 f(G,G)-2(h-\Delta f)|G|^2\ \ge P r^{-2}|G|^2 .
$$
On the lower face the outer normal is $-\nabla t/|\nabla t|$. Consequently $\partial_n f<0$ independently of the radial oscillation of the graph. Both inequalities of WC.7 hold, with a uniform lower bound for $|G|$ on the fixed annulus. The derivative of $h$ needs only second derivatives of $t$. No derivatives of $E$ are required.

For completeness the integration by parts is applied to $v=e^{\tau f}z$, with $z=0$ on the graph and supported away from artificial boundaries. Expand the square using $A=\Delta+\tau^2|G|^2$ and $B=-2\tau G\cdot\nabla$. In $2\Re(Av,Bv)$ the boundary term is $-2\tau\int\partial_n f|\partial_n v|^2\ge0$. The gradient and mass terms are respectively $\tau(4D^2 f-2\Delta f\,\mathrm{Id})$ and $\tau^3(4D^2 f(G,G)+2\Delta f |G|^2)$. Bound $\|Av\|^2$ below by $-2\tau\Re(Av,hv)-\tau^2\|hv\|^2$ and integrate once. This gives the two positive forms just proved plus errors bounded by $C_{\rm ann}(\tau\|\nabla v\|\|v\|+\tau^2\|v\|^2)$. They are absorbed, as is the remaining conjugated multiplication $1-\tau\Delta f$ in squared norm, by increasing $\tau$. This proves (WC.5) in the new class.

## AB4. Cost and contradiction

Now take $H_0>e^{4\lambda}$ and $D_*>0$ with $\gamma D_*>2H_0$. Choose $T$ sufficiently large that the stipulated penalty rises to at least $D_*+H_0+2$ by $|\ell|=T$ and stays above that value to the ends. Such a smooth function is obtained by translating and integrating a slow smooth cutoff on either side. Choose $R$ as in AB2. Then $f\le-D_*$ on the artificial radial transition, $f\le H_0$ throughout, and $f\ge t$ on $|\ell|\le1$.

Use the WC4 cutoff $\eta$ and $z=\eta(D_0+\zeta(\tau t)Z^c)$, with $\zeta(0)=1$ supported in $t\tau\le1$ for nonnegative argument. On the thin lift $e^{\tau f}$ is uniformly bounded for $\tau\ge\lambda$, and the squared second derivative cost is $O_{\rm ann}(\tau^3)$ by (AB.1) on the fixed annulus and the volume $O_{\rm ann}(1/\tau)$. Thus we obtain
$$
 \int e^{2\tau f}|\eta D_0|^2\le C_{\rm ann}
 \left(1+\tau^{-3}(e^{-2\tau D_*}L^2+e^{2\tau H_0}e^2)\right),
$$
where $e$ in the last squared factor is the measured error. If $eL^\gamma\to0$, take $\tau=\log(1/e)/(2H_0)$ using positive upper bounds in case of zeros. The right side is bounded, giving bounded mass on the middle plateau and convergence $D_0\to0$ in the interior where $t$ is bounded below by a positive number below the observed angle. Fix the witness radius and angular coordinate of (WC.2). The wall angles there have a subsequential limit $\beta_*$. At the same radius and coordinate, for any small fixed $d>0$ the point with angle $\beta_*+d$ has a uniform interior ball for late indices by the derivative bounds on the fixed annulus. Interior convergence there gives $W\to Z^c$ at that point. Zero trace and a uniform local boundary $H^2$ bound from the plateau mass give $|Z^c(r,\beta_*+d,\theta)|\le C_{\rm ann} d^{1/4}$. Shrinking $d$ contradicts the defining strict inequality at the witness. This proves (AB.2).

Only the fixed resolved annulus for each $\gamma$ needs (AB.1). In particular the argument also works with a sequence of usable annuli containing witnesses and with log widths tending to infinity, provided the bounds hold with the same $K$ there uniformly over the comparisons and the stated angular sector remains free. It has no such conclusion if the relevant annuli move to the vertex along the very sequence of errors with no uniform control of the constants.

## AB5. A quantitative cost in the whole room

For (AB.1) with its local constant held fixed, consider a separately varying bi-Lipschitz bound $K\ge2$ for a homeomorphism $\bar Q_0\to\bar Q$ in DB1, where $Q_0$ is one fixed reference room. Below $K$ denotes **only this global bound**. In addition to the fixed geometry an arbitrary fixed upper bound and coercivity margin for the impedance may enter the constants. For each of the three measurements, $0<e\le1$, we have
$$
 \log(2+\|w\|_{L^2(Q)})\le \exp(C K^2\log K),\qquad
 \log\log(\exp(2)/e)\le C' K^2\log K .                  \tag{AB.3}
$$
In particular the integrated spatial Lipschitz seminorm of an ambient flow from the reference room, denoted by $\mathcal L$, obeys
$$
 \liminf_{e\downarrow0}
       \frac{\mathcal L}{\log\log\log(1/e)}\ \ge\ \tfrac12          \tag{AB.4}
$$
along comparisons satisfying the fixed local hypotheses. This holds also for sums of logarithms of step distortions. It is a weak rate but excludes even sufficiently slowly growing total costs. We do not require the intermediate rooms to satisfy a common curvature condition. The endpoints and the prescribed orientation are the ones in AB1. For an error measured only at infinity AB6 will lose one further logarithm.

**Energy and one observation ball.** Set $M=2+\|w\|_{L^2(Q)}$ and $v=w/M$. Then $\|v\|_{H^1(Q)}\le C$ independently of the room. For chamber modes use the energy equality. For the Robin combination the pressure is fixed and the trace and normal derivative on the cut have bounded $L^2$ norms by the individual positive identities and the upper operator bound. Green's real identity gives the claim. For the physical total, the fixed exterior has bounded total mass on any fixed enclosing ball by the transposition estimate of WC2. The actual total and its first derivatives on a surrounding sphere are bounded by interior estimates there. Use Green's identity out to that sphere on the **entire** fluid of $A$ and zero values on its full wall to bound the squared gradient by the squared mass plus a bounded term. This avoids a bound on the physical conormal on the moving material wall.

Fix an annulus of AB2 just once. There is a closed observation ball inside the room on the buried side of a compact open cut patch, a fixed positive distance from both faces, on which
$$
                           \|v\|_{L^2}\le C M^{-\alpha}            \tag{AB.5}
$$
for a fixed $\alpha>0$. Indeed one may take a fixed small ball straddling the cut inside the open angle of AB2 near $\beta=\pi/2$. The cut is fixed and the buried face stays in $|\beta|\le1/10$. The corrected field $W$ there has $L^2$ norm $O(M)$ on the ball and $O(1)$ in a fixed subball on its exterior side by (WC.4), since $e\le1$. Propagation through a fixed finite chain of interior balls for $W/M$ proves the bound in a subball on the other side. The correcting difference from $v$ on that side has $L^2$ norm $O(M^{-1})$, and for the physical field is zero.

We give the propagation details to specify the exponent. For any Helmholtz solution $v$ and a ball of radius $8r$ in its domain, with $r$ below a fixed upper bound,
$$
            \|v\|_{L^2(B_{4r})}\le C
            \|v\|_{L^2(B_r)}^\sigma\|v\|_{L^2(B_{8r})}^{1-\sigma},
 \qquad \sigma=\log(8/5)/\log 8>0 .                               \tag{AB.6}
$$
Lift to the harmonic function $v(X)e^t$ in four dimensions. Its squared ball integral is a sum with nonnegative coefficients of powers of the radius, by homogeneous harmonic expansion and spherical orthogonality. Thus the norm at radius $5r$ is bounded by the log-convex interpolation between $r$ and $8r$, using an interior limit if needed. At $5r$ the four-dimensional norm dominates $c\sqrt r$ times the three-dimensional norm at $4r$, by integrating in $|t|<r$. The two other norms cost at most $C\sqrt r$ times their three-dimensional counterparts. This proves (AB.6), valid also for complex fields.

**Finding volume in the interior.** For large $M$ the mass of $v$ is at least $1/2$ in norm. Under the map $T$ of the reference room we have
$$
  \|v\|_{L^6(Q)}\le K^{1/2}\|v\circ T\|_{L^6(Q_0)}
                         \le C K^3 .
$$
The second estimate uses the fixed three-dimensional Sobolev inequality, volume distortion $K^3$ and one derivative factor $K$. The boundary strip of reference thickness $d$ has volume at most $C d$ by the fixed Lipschitz charts. Thus the $L^2$ norm of $v$ in its image is at most $C K^4 d^{1/3}$. Take $d=c K^{-12}$ with $c>0$ small enough. In the image of the remaining portion the norm is at least $1/4$. Since volume is bounded, some interior point $X_*$ there has $|v(X_*)|\ge c_0>0$. Its distance from the boundary is at least $d/K$.

**Counting the balls.** The observation center $X_0$ has a fixed clearance, so its preimage has distance at least $c_1/K$ from the boundary. A path between the two preimages in the fixed room can be chosen with
$$
  \int_{\text{path}}\frac{ds}{\mathrm{dist}(\cdot,\partial Q_0)}
              \le C\log K,\qquad
       \mathrm{dist}(\cdot,\partial Q_0)\ge c_2 d .
$$
Indeed in finitely many smaller Lipschitz charts at the boundary move vertically toward the interior to a fixed chart depth. The distance is bounded below by a uniform positive multiple of the initial distance plus distance traveled, up to that depth. This follows from the Lipschitz cone and the margins to the sides of the larger charts. The resulting endpoints, and points already away from the boundary, belong to a fixed compact subset of the connected open room. Cover this compact set by finitely many interior balls and join their centers to an interior base point by fixed compact polygonal paths. This gives bounded additional cost. Under $T$ the integral costs at most $C K^2\log K$, and the minimum clearance is at least $c_2 d/K$.

On the transported path take at each center a ball of radius $r=\kappa\,\mathrm{dist}(\cdot,\partial Q)$ with fixed $\kappa<1/16$ small enough that the initial ball fits in the observation ball. Advance by arclength $r$ or stop at the endpoint if nearer along the path. The next radius is at most $(1+\kappa)r$, so the next ball is contained in the current $4r$ ball. The current $8r$ ball stays inside. Every full step costs at least $\kappa/(1+\kappa)$ in the displayed integral on the transported path, by the distance Lipschitz bound. Thus at most $N\le C K^2\log K$ steps are needed. The terminal radius is bounded below by $c_3 K^{-13}$.

**Payment.** Iterating (AB.6) from (AB.5), the norm in the last ball is at most $C_4 M^{-\alpha\sigma^N}$. Indeed the whole-room norm is bounded by one, and the constants accumulate in a geometric sum in their logarithms. The terminal norm is at least $c_4 K^{-39/2}$ by the interior mean estimate for the lifted harmonic function and the value at $X_*$. Therefore
$$
             \log M\le C_5(1+\log K)\sigma^{-N},
$$
which gives the first estimate of (AB.3), enlarging the constant for bounded $M$. Apply (AB.2) with $\gamma=1$ and $L\le M$ to obtain the second. Finally put $K=\max(2,\exp\mathcal L)$ and take one further logarithm. This gives $\log\log\log(1/e)\le 2\mathcal L+\log(1+\mathcal L)+O(1)$ for sufficiently small $e$, proving (AB.4).

For example on endpoints with a common local class, $e\le C 2^{-n/2}$ implies $\mathcal L\ge(1/2-o(1))\log\log n$. For a prescribed reference no connecting map is automatic, and a varying choice of starting room in the finite descent theorems does not give lengths from that reference. In particular (AB.4) cannot be subtracted from a length spent inside a single short finite descent with a different starting room.

## AB6. Charging an error measured only in the far field

Here we supply the additional argument needed for that different measurement. Continue with the same fixed envelope and AB1 hypotheses. Write $\varepsilon=\|F_A-F_{MA}\|_{L^2(\mathbb S^2)}$ in FF4 units. We show for sufficiently small positive $\varepsilon$
$$
          \log\log\log(1/\varepsilon)\le C K^2\log K,\qquad
          \liminf_{\varepsilon\downarrow0}
          \frac{\mathcal L}{\log\log\log\log(1/\varepsilon)}
                 \ge \frac12 .                                    \tag{AB.7}
$$
These rates are weaker than (AB.3)–(AB.4). Using the surface discrepancy directly in place of the far-field norm would miss a stability loss.

**An outgoing estimate.** Choose fixed concentric enclosing balls with radii successively $R_0,2R_0,4R_0,8R_0$, with all materials in $B_{R_0/2}$. If an outgoing field has $H^1$ norm bounded by a fixed constant on the first annulus $R_0<|X|<2R_0$ and far-field norm at most $\delta$ sufficiently small, its $L^2$ norm on $4R_0<|X|<8R_0$ is at most
$$
                         C\exp(-c\sqrt{\log(1/\delta)}).            \tag{AB.8}
$$
Indeed expand in orthonormal spherical harmonics times outgoing spherical Hankel functions. Their coefficients have $\ell^2$ norm at most $\delta/(4\pi)$ by the large radius phase and FF4. Degrees $l\le n$ cost at most $\exp(C(n+1)\log(n+2))$ in the annular norm by the finite radial polynomial for $h_l^{(1)}$. For the tail the ratio of the two radial norms is $O(2^{-l})$. Here are details to avoid a uniform asymptotic assumption. For $|r h_l^{(1)}|^2=\sum_{j=0}^l A_j r^{-2j}$ the recurrence of DP2 gives $A_0=1$ and
$$
                   A_{j+1}/A_j
       =\frac{(2j+1)(l-j)(l+j+1)}{2(j+1)} .
$$
Consequently the last term dominates the sum up to a factor uniform on the fixed radii for all sufficiently large $l$, since every successive ratio including $r^{-2}$ is at least $l/(2(8R_0)^2)$. This proves the norm comparison, and the finitely many remaining degrees can be absorbed. Orthogonality and $n=\lfloor\sqrt{\log(1/\delta)}\rfloor$ give (AB.8).

**A mass bound without small cut data.** Set $M=2+\|U_A\|_{L^2(B_{2R_0}\cap G_A)}$. The normalized $v=U_A/M$ has bounded energy in this ball. Indeed on the outer sphere the radial derivative is the outgoing operator applied to the trace plus the fixed incident load divided by $M$. Its real quadratic form is nonpositive by the same polynomial formula. Testing and the trace bound in a fixed spherical collar absorb the load and give the asserted bound, with zero extension through the actual smooth wall. The same polynomial bounds the scattered mass in the larger fixed annuli by its inner annular mass. For this last assertion $r^2|h_l^{(1)}|^2$ is nonincreasing; radial intervals have bounded length ratios. Use smaller interior annuli when gradient bounds are needed.

The imaginary flux of the normalized total through the enclosing sphere is zero by the real equation and its homogeneous Dirichlet wall. The normalized scattered part has flux $\|F_A\|_2^2/(16\pi^2 M^2)$ there by radiation. Cross terms with the normalized incident wave are $O(1/M)$ by the spherical trace bound and the bounded outgoing operator into the dual trace space. Thus its far-field norm is $O(M^{-1/2})$. By (AB.8), adding back the bounded plane divided by $M$, $v$ costs at most $C\exp(-c\sqrt{\log M})$ on the far annulus for large $M$.

We verify that for large $M$ a definite fraction of normalized mass lies in the room. Otherwise there is a sequence $M\to\infty$ with room mass tending to zero. Zero extensions are bounded in $H^1(B_{2R_0})$, compact in $L^2$ there. Every compact subset of the fixed $E$ has vanishing limit by the far annular bound, interior continuation and connectedness, using the larger annular bounds. The whole remaining fluid in the ball lies in the room up to a null interface. This contradicts normalized mass tending to one. Consequently the volume argument of AB5 applies with a smaller fixed positive mass margin.

On the fixed observation ball in the room, propagate from the far annulus through the fixed exterior and then across the fixed open cut as in AB5. The finite chain independent of the room lies in the actual fluid using AB1 in the final balls. This costs at most $C\exp(-c'\sqrt{\log M})$ for $v$ by (AB.6). The room chain from that ball to $X_*$ then gives
$$
               c K^{-39/2}\le C \exp(-c'\sigma^N\sqrt{\log M}).
$$
After taking logarithms and squaring the resulting bound, we still have $\log M\le\exp(C K^2\log K)$.

**From the odd field to the actual cut.** Put $D=(U_A-U_{MA})/M$ on $E$. The incident wave cancels exactly. The normalized total bounds and reflection give bounded energy in the fixed exterior truncation and (AB.8) applies with $\delta=\varepsilon/M$. With $L=\log(1/\varepsilon)$ sufficiently large its far annular norm is at most $C\exp(-c\sqrt L)$.

There exists $a>0$, depending only on the fixed exterior, with
$$
                         \|\gamma D\|_{L^2(\partial O)}
                                   \le C L^{-a}.                 \tag{AB.9}
$$
Use a finite Lipschitz atlas of the fixed boundary, working on smaller base disks, and in each chart translate the graph vertically into the exterior by distances between $h$ and $2h$. The translated points have clearance at least $c h$. A vertical path to fixed depth followed by paths in a compact connected portion of the exterior leads to a fixed small ball in the far annulus. Choose compact paths and margins by finite interior coverings as in AB5, using a slightly larger bounded truncation if necessary. The distance integral up to the translated point costs $C(1+|\log h|)$. Thus (AB.6) on a chain of at most that many balls gives a uniform pointwise bound
$$
                C h^{-3/2}\exp(-c h^{A}\sqrt L)
$$
there, for some fixed $A>0$, by the final interior point estimate. For the trace use vertical absolute continuity. The squared norm in a chart is bounded by twice the squared translated-value norm averaged in $h<t<2h$ plus $C h\|\nabla D\|_2^2$. This follows by integrating the vertical derivative and Cauchy–Schwarz, with graph area comparable to base area. Set $h=L^{-1/(4A)}$ and use the energy bound to obtain (AB.9), for instance with $a=1/(8A)$. This uses the Lipschitz edge charts themselves, with no uniformity in the varying buried wall.

On the cut $\gamma U_{MA}=0$, so $\|U_A|_\Sigma\|_2\le C M L^{-a}$. On the other hand (AB.2) at $\gamma=1$ forces this actual discrepancy to be at least $c/M$. Hence $L^a\le C M^2$. Inserting the last mass bound gives (AB.7), with the extra logarithm as stated. A zero discrepancy is already ruled out by FBX or (AB.2) and the physical equivalence. No analytic continuation of the outgoing far field with uniform constants through a moving wall has been used.
