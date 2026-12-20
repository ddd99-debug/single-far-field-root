# An outgoing problem on the inner graph alone

HM author proof. Only the measured plane is incident. The purpose is to let the two large exposed caps, the fold and most of the far side of the body vary freely. The inner graph below includes the **entire positive closing wall of the hidden chamber**. Removing that part of it would change the operator.

## 1. The true restriction

Write $x$ for the normal to the mirror, $u=(y,z)$, $p=e^{ikd'\cdot u}$, $|d'|=1$. Take a bounded smooth disk $D_0$ in the mirror and a real $f\in C^\infty(\bar D_0)$ with $f|_{\partial D_0}=0$. Here and below a smooth disk can have a noncircular contour. Define
$$
 h=f\ \text{in }D_0,\quad h=0\ \text{off }D_0,\qquad
 L_f=\{x<h(u)\}.
$$
Assume this domain lies in $G_A$, with its graph over $D_0$ part of the real wall and the plane off $\bar D_0$ in the unbounded common fluid. Assume the graph extends smoothly as an own wall through the rim with a lower-fluid collar. The circular example has $D_0=\{r<a\}$. Notice the part $0<x<f$ over the inner disk in $L_f$.

At a match the physical $U=U_A$ vanishes on the graph, and $V=\partial_x U$ vanishes on the exterior plane by reflection. Since the **entire** plane input is independent of $x$, $V$ is outgoing. It belongs to $H^1$ locally through this truncated boundary, by genuine wall smoothness, not just by regularity of a mixed graph problem. It is nonzero. Otherwise $U$ is constant along the negative half-rays in $L_f$, hence equals $p$ there by the decay on each ray, which contradicts its zero graph trace.

Write $b=\nabla f$ and $\zeta=V(f(u),u)$. The outward normal from $L_f$ on the graph is $(1,-b)/J$, $J=\sqrt{1+|b|^2}$. For any Helmholtz $W$ with $W_x=V$ the chain rule gives
$$
  (\Delta_u+k^2) W(f(u),u)=\operatorname{div}_u(b\zeta)-J\partial_\nu V .
 \tag{O1}
$$
Indeed differentiating gives $(|b|^2-1)V_x+2b\cdot\nabla_u V+(\operatorname{div} b)V$ with the derivatives on the right taken before restriction. In particular the physical $V$ must be a nonzero member of the following homogeneous outgoing kernel
$$
 (\Delta+k^2)V=0\text{ in }L_f,\qquad
 V=0\text{ on the exterior plane},\qquad
 J\partial_\nu V=\operatorname{div}_u(b\zeta)\text{ on }D_0 .
 \tag{O2}
$$
The drift and its divergence both matter. No x derivative of the unknown scattered field has been set to zero in the fluid.

## 2. The kernel is finite, with isolated frequencies

Truncate by a sufficiently large centered hemispherical end at radius $R$. In the volume use $H^1$ with zero trace on the exterior flat part. The spherical condition is the outgoing sphere DtN of the **odd extension**. For the graph term, extend the trace $\zeta$ by zero across the rim in the $u$ plane, obtaining $H^{1/2}(\mathbb R^2)$ by the Lipschitz graph trace theorem with a cutoff. Extend $b$ smoothly to a compact neighborhood. Use the weak form with the two boundary terms subtracted,
$$
 \int(\nabla V\cdot\nabla\bar v-k^2V\bar v)
   -\langle\operatorname{div}(b\zeta),v_h\rangle
   -\langle\Lambda_k^- V_R,v_R\rangle .
 \tag{O3}
$$
Here $v_h$ is the same zero-extended graph trace and $V_R,v_R$ are hemisphere traces, extended oddly for the pair and with a factor $1/2$ if the full sphere integral is used. The divergence term is $H^{-1/2},H^{1/2}$ duality. In the physical case this form vanishes by ordinary integration by parts. The smooth derivative $V$ is zero at the rim by continuity from the visible plane. There is no line load. The real part of the graph pairing with $v=V$ is $\frac12\int \operatorname{div} b\,|\zeta|^2$ by smooth approximation in full-plane $H^{1/2}$, which also proves the identity for the entire energy space.

The DtN coefficients are $\lambda_l=k h_l^{(1)\prime}(kR)/h_l^{(1)}(kR)$ on odd harmonics under $M$. They satisfy $\lambda_l=-(l+1)/R+O(1)$ locally uniformly in complex $k$ near the closed first quadrant away from their poles. To check this, factor the spherical Hankel function at $s=kR$ as a nonzero constant times
$$
 e^{is}s^{-l-1}\sum_{n=0}^l
 \frac{(-2is)^n}{n!}\prod_{j=0}^{n-1}\frac{l-j}{2l-j}.
$$
This is the elementary terminating solution of the radial equation, verified by substitution and outgoing behavior. The sum tends normally to $e^{-is}$ with its derivatives. The singularity of the logarithmic-derivative coefficient at zero is removable. At positive real $k$ the Wronskian excludes zeros. At $\Im k>0$ in the first quadrant an outgoing zero would give a decaying exterior sphere eigenfunction, impossible by the real or imaginary energy identity. Thus the coefficients define an analytic map on a connected open neighborhood of the quadrant, and differences at two frequencies give compact form perturbations by trace compactness. One may use finitely many low orders and uniform convergence in the $H^{1/2}$ to $H^{-1/2}$ operator norm for the difference tail.

At $k=iK$ the negative DtN term is nonnegative by decaying exterior energy, the mass has coefficient $K^2$, and the remaining real trace term is infinitesimally bounded relative to the gradient with an $L^2$ remainder by trace compactness. This gives coercivity for large $K$. By compact differences all frequencies in the neighborhood are Fredholm of index zero. The noninvertible points are isolated. Indeed near any one point split the domain into the kernel there and a closed complement, and split the range into the image and a finite-dimensional complement. The block between the two large spaces stays invertible. The reduced square matrix has an analytic determinant. An accumulation would force the determinant to vanish identically nearby, propagating along the connected region by the same local argument, contrary to coercivity. Thus for a fixed inner graph there are only finitely many possible matching frequencies in any bounded real interval, **independently of the rest of the material**, even if the rest is chosen afresh at each frequency. Invertibility for a given graph and frequency does not require nonresonance of any difference chamber.

## 3. A primitive retains the exact incident wave

There is an explicit linear injection of the kernel into planar Helmholtz solutions on $D_0$. Oddly reflect $V$ at the free end, take a radial cutoff zero on a large ball and one outside a larger ball, and apply $\Delta+k^2$. This gives a smooth compactly supported odd source $s$. The vertical primitive $s_0(x,u)=\int_{-\infty}^x s(t,u)\,dt$ is smooth, compactly supported and even. Consequently $W=-\Phi_k*s_0$ is even outgoing with $W_x=V$ on the negative end, by entire outgoing uniqueness. Continue this primitive throughout the subgraph by integration along each vertical line from a fixed far negative plane. The Helmholtz residual has zero $x$ derivative and vanishes initially. On the connected half-space end the continued primitive agrees with the same outgoing $W$ by continuation. It belongs locally to $H^1$ up to the graph, by integration of the tangential weak derivatives of $V$ over bounded fiber intervals. More explicitly on any bounded horizontal region start from the same fixed plane below all graphs, differentiate at fixed interior $x$ and use Cauchy–Schwarz before integrating in $x,u$. On compact subpatches of the graph, (O1) holds weakly and implies
$$
 \mathcal B V=-W(f(u),u),\qquad
  (\Delta_u+k^2)\mathcal B V=0\quad\text{on }D_0 .
$$
To see the weak identity without assuming classical oblique regularity, apply (O1) on $f-\epsilon$ with the same $b$. The translated traces converge in local $L^2$ and the conormal of $V$ converges in distributions by Green testing with a fixed smooth graph test extended in the vertical direction. The same cutoff argument for compact patches on the exterior plane gives $W_x=0$ there.

If $\mathcal B V=0$, the outgoing $W$ has homogeneous mixed data. To see that its weak mixed equation has no edge source, test first away from the rim. Approximate bounded compactly supported $H^1$ tests vanishing on the graph by cutting off near the smooth rim with logarithmic cutoffs of squared gradient norm $O(1/|\log\epsilon|)$, then use truncation for general tests. On patches away from the rim the weak Green identity follows from the zero trace of tests on the Dirichlet side and the zero derivative on the plane. Thus the usual imaginary flux, even reflection at infinity and Rellich give $W=0$, hence $V=0$.

For the true $V$ the primitive is exactly $U-p$. Indeed its $x$ derivative agrees and both scattered terms decay at negative infinity on each fixed line. Thus
$$
                 \mathcal B V=e^{ikd'\cdot u}\quad\text{on }D_0 .
 \tag{O4}
$$
Conversely this equation gives the actual mixed-graph total $W+p$ with derivative in the kernel, by the zero graph trace, exterior-plane Neumann trace and outgoing uniqueness. It does **not** give smoothness through the rim or the remaining zero cap. Condition (O4) distinguishes a plane from an arbitrary superposition of horizontal incidences. There are at most $\dim\ker$ possible directions at fixed $f,k$, by independence of distinct planar exponentials on every open planar set. This bound holds even if each direction uses its own outer completion. A compact near-null vector of a chamber product gives no solution of (O2)–(O4).

As a check, if $D_0$ is a round disk and $f$ is radial about its center, rotations preserve (O2) and transport the primitive traces. A single plane in the image would give every direction, impossible in finite dimension. This conclusion fixes only the graph in $D_0$. It imposes no symmetry on the complete body or on the other face, and uses the **tangential** incidence. A cylindrical harmonic of one angular order would not give this argument. For all graphs sufficiently close to this radial graph in $C^2$ on the fixed closed disk the same exclusion holds at fixed $k$. We give a stronger form next.

## 4. Stability, and no common regularity on the two complete bodies

First consider smooth $f_j\to f$ in $C^2(\bar D_0)$ with the same zero rim, and $k_j\to k>0,\ d'_j\to d'$. Use a vertical translation by $h_j-h$ cut off in $x$ well inside the fixed truncation to pull the domains back to $L_f$. It is bi-Lipschitz, converges in $W^{1,\infty}$ to the identity and fixes the exterior plane. On this common space the mixed problem for $U_j$ has uniformly bounded solutions. Indeed the mixed form (Dirichlet on the graph and Neumann on the plane) uses the **even** DtN at infinity, is coercive up to compact terms by the sphere calculation, and has zero kernel by radiation uniqueness. The volume coefficients converge in $L^\infty$, the DtN in operator norm and the incident sphere loads in the trace dual. Thus the mixed totals converge in $H^1$. Their derivatives in $x$ are uniformly bounded in $L^2$. If the original matches exist, these derivatives solve (O3). The real-part identity and trace compactness give a uniform bound on their $H^1$ norms by their $L^2$ norms. The graph divergence pairings converge in operator norm by $C^1$ convergence of $b_j$, using a bounded extension operator on the fixed smooth disk and multiplication on $H^{1/2}$. The pulled-back derivatives converge weakly in $H^1$ to the derivative of the limiting mixed total. Therefore (O2)–(O4) hold at the limit. In particular if (O4) is impossible for $f$, an entire neighborhood in this topology is excluded regardless of the remaining geometry.

There is also a **uniform nonlinear gap with no uniform slopes**. Assume the interval housing of dilation.md with fixed $D$ containing $\bar D_0$ in its interior. Extend the chosen $f$ smoothly to a collar outside $\partial D_0$, with $f>0$ there. Suppose that for this $f$ the plane is not in the image in (O4). Choose the lower graph $f_j$ of an actual legal body with $f_j\to f$ **uniformly only** on $\bar D_0$ and that closed collar, extending across the rim in this convergence. Require $f_j>0$ off the collar and $D_0$ within the footprint. Require also that every compact subset of the open exterior planar region $\mathbb R^2\setminus\bar D_0$ have a neighborhood in common fluid, eventually, reaching infinity through fixed free neighborhoods there. For instance impose a fixed positive lower bound on $f_j$ away from the collar in the footprint, including the approach to its fold. In the circular case the complementary planar region is connected. One can simply fix a positive clearance function there, tending to zero at $\partial D_0$. No sign or derivative requirement on the inner part of $f_j$ beyond uniform approximation is needed.

Then neither the full far difference nor the constant-phase visible derivative test on a fixed exterior plane patch can tend to zero. Indeed take the bounded zero-extended totals from (U1) and pass to a local weak $H^1$ limit. It solves Helmholtz on $L_f$, including the part above $I$, since compact subsets there are eventually fluid. It solves the equation also throughout a one-sided collar of the extended smooth graph across the outer rim. Its trace is zero on that whole graph by the one-dimensional trace estimate used in (U3), this time from $f_j$ to $f$. It is therefore smooth to the true limiting wall from below, including at the rim, by local Dirichlet regularity. The free-end field is the prescribed plane plus an outgoing wave. By the same real Cauchy and outgoing argument as for (U3), either vanishing measurement gives evenness at the end, hence zero $x$ derivative on the whole visible plane by the free paths. This gives (O2)–(O4) for the limit, impossible. The sequential assertion implies a uniform positive gap for all bodies close enough in the stated height norm with the fixed exterior clearance function. The upper graph is not specified.

Applied to radial lower graphs of the form of the initial template, this excludes sufficiently close **nonrotational** lower graphs, with arbitrarily varying upper graphs, by the true atom count. Both exposed and hidden geometry may lose rotational symmetry and any uniform derivative bound. For a check at formally compatible jets, take (G) with $\epsilon=0$ as the limiting lower graph on the inner disk and collar. Then all sufficiently small nonzero $\epsilon$ are excluded even if the back germ used in (D) is discarded. The proof does not assert a neighborhood uniform over unbounded sizes.

## 5. What a real kernel would still have to do

For a genuine solution, in transverse polar coordinates near an orthogonal rim the mixed angle is $3\pi/4$. The separated Neumann–Dirichlet exponents are $(2j+1)2/3$. A term of order $2/3$ prevents the energy derivative $V$ used above. Removal of that obstruction does not remove, for example, a term of order $10/3$. The full physical wall is smooth. Thus (O4) alone cannot be used as a criterion for matching. For any candidate kernel giving the exact plane one still needs the primitive total to vanish on the **entire** second exposed face in the negative fluid and to join the physical solution across the rim. In the graph model the negative field in the common exterior would then be even-reflected across the visible plane, with neither a source nor a new boundary at the hidden disk. No such kernel and complete second zero face have been constructed.
