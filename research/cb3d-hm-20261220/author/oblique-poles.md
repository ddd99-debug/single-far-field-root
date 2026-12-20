# Local removal of all real graph poles in a frequency band

HM author theorem. This uses the graph problem of oblique.md §§1–2. The proof treats a nonselfadjoint boundary condition. The exceptional frequencies for a fixed graph need not be simple a priori. The conclusion is stronger than discreteness in frequency. It is still a perturbation theorem. It does not rule out a tuned pole on a particular graph.

## 1. Statement and physical scope

Write $X=(x,u)$ with $u\in\mathbb R^2$, let $D$ be a bounded smooth disk, and let $f\in C^\infty(\bar D;\mathbb R)$ vanish on its rim. Use $L_f=\{x<f(u)\}$ with the graph height set to zero off $D$. Write
$$
 b=\nabla f,\qquad A=1+|b|^2,\qquad c=\Delta f,\qquad Z=Y(f(u),u).
$$
Planar derivatives of a trace always include the graph displacement. The homogeneous graph problem consists of the outgoing Helmholtz equation $(\Delta_X+k^2)Y=0$ in $L_f$, Dirichlet zero on the exterior plane and
$$
 PY=A\,Y_x|_f-2b\cdot\nabla Z-cZ=0\quad\text{on }D.               \tag{P1}
$$
Use the entire energy space and the weak form (O3), with no extra conditions at the edge. Call a noninvertible frequency a pole. At complex frequencies near the positive axis the end condition is the one continued by the sphere outgoing coefficients.

Fix any closed subdisk $K\Subset D$ with nonempty interior. Take real $h\in\mathcal X=C^\infty_K(\mathbb R^2)$ supported in $K$, with the smooth topology. The following results hold without assumptions on $b$ inside or outside $K$.

* For every compact positive band $[k_-,k_+]$, near each graph the perturbations having a real pole in this band lie in the zero set of a scalar real analytic function of the perturbation which vanishes identically on **no open subset** of the neighborhood. One may use a nonzero constant function where there are no such poles. Graphs with no poles in the band are open dense.
* Pole-free graphs for **all** $k>0$ form a residual set. Moreover there exist arbitrarily small $h$ such that along $f+t h$, $0\le t\le1$, for each compact positive band only finitely many real $t$ have a pole there. In particular on this same deformation at most countably many parameters have **any** positive real pole. This also works on a two-sided parameter interval.
* If $f,D$ are invariant under the reflection $J$ of one planar variable, one can require $J$ symmetry of the perturbations with support in $K\cup JK$. The claim then rules out poles of both parities.

For clarity, at $k=0$ there is also generic invertibility, proved separately at the end. No uniform exclusion as $k\to\infty$ is claimed for one neighborhood.

The necessary physical condition from oblique.md applies to the specified unit plane, at **any** tangential direction. Indeed, if the actual total $U$ in the own exterior is mirror even in the unbounded common fluid and the graph and fluid conditions there hold, then $Y=U_x$ is outgoing, is zero on the visible plane, and satisfies (P1) by differentiating the zero trace twice tangentially and using the equation. It belongs to the energy space by smoothness to the genuine wall. It is nonzero because otherwise $U$ is the prescribed nonzero plane along every negative vertical ray to the graph. This reasoning uses the exact $x$ independence of the incident field. Generic pole exclusion is not a distinction between a plane and every mixed tangential illumination. A surviving pole would still have to satisfy (O4) for the specific plane and meet all remaining physical requirements.

In the hidden-disk example $K$ can lie entirely in the interior of the real positive closing wall. Small perturbations then keep the external envelope, $\beta,T,C_-$, both intersections and all their jets, and can preserve the half-turn pairing. The conclusion excludes a residual family of actual completions, simultaneously at all positive frequencies, for any fixed remainder of the material. It does not say the pressure $\beta$ fails to be in the range of $T$.

## 2. Transpose, regularity and coordinate changes

Use the large fixed half-ball truncation of (O3), with its graph boundary replacing the part of the horizontal face over $D$. Choose the radius well outside all perturbations under consideration. Omit complex conjugation on the second factor so the form is complex bilinear. Denote it by $B_{f,k}(Y,\psi)$. On the graph its term is
$$
 -\langle\operatorname{div}(b Z),\psi|_f\rangle .
$$
The sphere operator is symmetric for the bilinear pairing by real spherical harmonics. The transpose therefore uses the same **outgoing** end, and the same zero trace on the exterior plane. On smooth interior parts of the graph its boundary condition is
$$
 \sqrt A\,\partial_\nu\psi+b\cdot\nabla(\psi|_f)
                  =A\,\psi_x|_f=0 .                              \tag{P2}
$$
Here the outward normal is $(1,-b)/\sqrt A$. The primal conormal times $\sqrt A$ is $A Y_x|_f-b\cdot\nabla Z$, which gives (P1). Both graph forms use full-plane $H^{1/2}$ traces extended by zero from the disk. No integration over the rim is needed in (P2).

We use the local Fredholm conclusions of oblique.md §2. To recall the justification, the real part of the graph pairing with conjugated self-test is $\frac12\int c|Z|^2$ before its minus sign, by approximation of the zero-extended trace. This is infinitesimally form bounded by trace compactness. The odd exterior DtN has eigenvalues $-(l+1)/R+O(1)$ locally uniformly on the first quadrant and a neighborhood of it away from sphere poles, with analytic dependence and the removable value at zero, as seen from the terminating spherical Hankel polynomials. Pairwise differences are compact as trace forms. At large imaginary $k=iK'$ the negative DtN is nonnegative and the energy form is coercive. The compact perturbation and finite-dimensional reduction therefore give index zero and only isolated poles for each graph. In particular the two kernels have the same finite dimension.

For complex $k\ne0$ in a small neighborhood of a compact positive interval, odd reflection in the outer region gives a spherical expansion solely in outgoing Hankel waves. This follows from the sphere condition. A cutoff equal to one near infinity and zero up to the exterior sphere gives a smooth compact shell source upon applying $\Delta_X+k^2$. Convolution with $-e^{ik|X|}/(4\pi|X|)$ recovers the cutoff field. Indeed it has the outgoing expansion outside the source by the sphere expansion of the kernel, continued analytically in $k$ from positive $k$ (or by the radial Green equation in each harmonic). The difference is entire regular and outgoing, hence zero by the nonzero regular/outgoing Wronskian at nonzero $k$. Thus Cartesian derivatives also have purely outgoing expansions there, by moving derivatives onto the compact source. A simultaneous incoming and outgoing expansion gives zero by the incoming/outgoing Wronskian. This last argument is valid even when one of the waves grows. In particular a nonzero outgoing odd field cannot have $\partial_x$ identically zero throughout the subgraph, since its odd extension has zero value on the exterior plane and then zero Cauchy data there.

Use a vertical displacement $x\mapsto x+\vartheta(x)h(u)$, where the cutoff is one near all graph values and the map is the identity near the sphere. For sufficiently small $C^2$ perturbations this is a bi-Lipschitz identification preserving the exterior plane condition. Pullback gives a bounded operator on fixed form spaces with coefficients analytic in $h$ in the $C^2$ norm and jointly analytic in $k$. For the volume this is the ordinary inverse matrix and Jacobian formula. For the graph, the surface Jacobian is already included and the paired drift is linear in $\nabla(f+h)$ acting by multiplication on $H^{1/2}$. The sphere term is unchanged. These expressions also give a complex extension in $h$ near zero without using complex domains.

### Local smooth estimates used below

Only compact subpatches strictly inside the graph are involved. Flatten by $w=x-f(u)<0$. The dimension-three operator and graph boundary operators become
$$
 L=A\partial_w^2-2b\cdot\nabla_u\partial_w-c\partial_w+\Delta_u+k^2,
 \quad P=A\partial_w-2b\cdot\nabla_u-c,\quad P^t=A\partial_w .
 \tag{P3}
$$
On nested bounded flat cylinders away from all edges, for either boundary condition the $H^{s+1}$ norm on the smaller cylinder is bounded by a constant times the $H^1$ norm on the larger one and the $H^s$ norms there of the volume and boundary loads ($s$ a nonnegative integer). Here and below a boundary load is measured on the graph in the $u$ variables.

One proof is by tangential differences. The volume principal matrix in $(w,u)$ has blocks $A,-b^\top,-b,I$ and is uniformly positive on the patch. For compactly localized functions the graph drift in the form and its transpose have real part bounded by a constant times the squared $L^2$ trace. Using the one-dimensional trace inequality on normal fibers gives coercivity up to a volume $L^2$ remainder. Apply a tangential difference quotient to the local weak equation and use the square of an interior cutoff times that quotient as test, with conjugation. The cutoff can meet the flat top. Terms with one differentiated volume coefficient are bounded by a constant times the original $H^1$ norm times the localized test norm. A differentiated drift coefficient yields a tangential divergence of a smooth uniformly bounded multiplier times the old trace, or the corresponding transposed term. This obeys the same bound by $H^{1/2},H^{-1/2}$ duality. Cutoff derivatives in the volume cost the $L^2$ norm of the quotient times its localized gradient norm and a squared $L^2$ remainder. For the first-order graph form the real part after localization contributes the drift divergence and a cutoff term bounded by
$\int |\chi|\,|\nabla\chi|\,|v|^2$ for the quotient $v$. To control this last term take a cutoff $\chi$ equal to the square of a smooth cutoff, hence $|\nabla\chi|^2\le C\chi$. Equivalently integrate $\chi|\nabla\chi|\,|v|^2$ from an interior normal level with a smooth normal cutoff. Since $\chi|\nabla\chi|\le C\chi$, the normal derivative term is bounded by $C\|v\|_2\|\chi\nabla v\|_2$ plus $C\|v\|_2^2$, and can be absorbed with an arbitrarily small gradient coefficient. The quotient has bounded $L^2$ norm by the old tangential first derivative. The differentiated loads are controlled by their indicated norms and the trace bound. This proves a uniform localized $H^1$ estimate for the quotient. Iteration on nested cylinders gives all tangential derivatives through order $s$ in $H^1$, since each commutator contains only previous tangential orders with at most one volume gradient or the same trace pairing. Finally solve (P3) for $\partial_w^2$ and induct on the normal order. These arguments justify smoothness and local estimates without any assertion of smoothness at the actual rim.

## 3. Shape coupling and the exceptional equation

For a primal kernel vector $V$ and a transposed kernel vector $\psi$ put
$$
 \zeta=V|_f,\qquad Q=\psi_{xx},\qquad q=Q|_f .
$$
At fixed $k$ and for a real vertical velocity $h$ supported in the interior patch, the variation between these two vectors is
$$
             B'_f[h](V,\psi)=\int h A \zeta q\,du .                 \tag{P4}
$$
Indeed one can keep the ambient functions fixed locally in the derivative, since the added transported derivatives vanish in the pairing by the two kernel conditions. Use smooth local extensions across the boundary, available by §2. With $S=\psi|_f$, the volume variation is
$\int h[(\nabla\zeta-bV_x)\cdot\nabla S-k^2\zeta S]$. The graph term is $\int b\zeta\cdot\nabla S$ on the patch. Its variation is $\int(\nabla h\,\zeta+b h V_x)\cdot\nabla S$, since $\psi_x|_f=0$. The sum is $-\int h\zeta(\Delta_u+k^2)S=\int h A\zeta q$, by the chain rule and (P2).

For a local Helmholtz solution $W$, the chain rule gives
$$
 (\Delta_u+k^2)(W|_f)=-P(W_x).                                   \tag{P5}
$$
This uses only two differentiations and (P3), with no boundary condition on $W$. In particular $Q$ satisfies (P1) on all interior graph patches, since $W=\psi_x$ has zero graph trace. It need not be in the global energy space. For any kernel basis $V_i$, the vectors $(\zeta_i(u))_i$ span the full coordinate space as $u$ ranges over **any** open subpatch. Otherwise a nonzero combination has zero trace and by (P1) zero normal derivative, contradicting Cauchy uniqueness. The same holds for the $q_j$ from a transposed basis. Indeed $q=0$ together with $\psi_x=0$ gives zero Cauchy data for $\psi_x$, hence $\psi_x=0$ in the domain and $\psi=0$ as noted in §2.

For common kernel dimension $m$ there exist $m$ points where both square evaluation matrices are invertible. Each nonzero determinant condition is open dense on the product of $m$ copies of the patch, by choosing independent columns successively in arbitrary prescribed open subpatches. Consequently for some real smooth $h$ the matrix in (P4) is invertible. Take positive normalized bumps near these same points. Its limit is a product of the two evaluation matrices with a positive invertible diagonal in between.

### Reduction to a persistent pair

Fix a base graph and the band of §1. Choose disjoint small symmetric complex disks centered on its finitely many real poles in the band, avoiding zero and any sphere pole. On the complement in the band and the disk boundaries invertibility persists for all small perturbations by compactness. In each disk use analytic finite-dimensional reduction. Choose complements of the two null spaces at the center in the domain and test space. The block on the complements is invertible and stays so after shrinking the disk and perturbation neighborhood. Elimination gives a finite square determinant $d(h,k)$ vanishing exactly at poles. The number of zeros with multiplicity is constant by the argument principle. Their monic polynomial $p_h$ has analytic coefficients, by integrating $k^j d_k/d$ on the contour to obtain power sums and using the elementary symmetric identities.

For each disk use the resultant of $p_h(z)$ and $\overline{p_h(\bar z)}$, and take the product of their squared absolute values over the disks for real $h$. This is our real analytic scalar, with the empty product equal to one. Equivalently each resultant is the product of the second polynomial over all roots of the first, hence a polynomial in the coefficients by symmetry. Any real pole in the band forces a zero. The converse is not needed.

Suppose this scalar were zero on a nonempty open perturbation set. Choose a point there maximizing the total number of distinct roots. After localizing, the distinct roots in the disks have individual disjoint contours which each continue to enclose just one distinct root with its fixed multiplicity. A split would violate maximality. The roots depend analytically along perturbations by the contour mean. On some nonempty open subset, some two labels in the same disk satisfy
$$
                        k_1=\overline{k_2} .                      \tag{P6}
$$
Indeed finitely many closed pair conditions cover the open set. The labels may be the same. Further localize at minimal sum of the two geometric kernel dimensions, so both dimensions are constant by upper semicontinuity. Primal and transpose bases can then be chosen differentiably by a fixed invertible minor of the reduction and the invertible complementary block. All these differentiations on real smooth paths have first derivatives bounded in a fixed finite-order perturbation norm at the graph in question. In particular, contour formulas, inverse blocks and minor inversions at a fixed graph give such bounds in the $C^2$ norm for the roots, pulled-back kernel vectors in $H^1$ and the corresponding frequency pairings.

Differentiate each kernel equation following its root. For all real $h$ supported on the patch we have the matrix identity
$$
    \left(\int h A\zeta_i q_j\right)_{ij}
        =-k'[h]\left(\partial_k B_{f,k}(V_i,\psi_j)\right)_{ij}.   \tag{P7}
$$
Here the current graph, including its base perturbation, is again denoted $f$. By the invertible example after (P5) the matrix on the right multiplying $-k'[h]$ is invertible. But real bumps approaching a single point give on the left a matrix of rank at most one, nonzero at some points by the local span properties. All these matrices lie in the complex line through that fixed invertible matrix. Hence $m=1$ for each label, with $C_i=\partial_k B_{f,k_i}(V_i,\psi_i)\ne0$ for $i=1,2$. The subscripts from now on refer to the two poles. Equations (P6)–(P7) imply on the whole perturbation patch, at every graph of the open family,
$$
           \frac{\zeta_1 q_1}{C_1}
             =\overline{\left(\frac{\zeta_2 q_2}{C_2}\right)} .    \tag{P8}
$$
The right side uses the **conjugate of the outgoing transpose trace**, not one more outgoing trace at the first frequency.

## 4. The trace variation through order minus one

We prove the additional local identity forced by (P8). For every label and for $Y=V$ or $Y=Q$, let $Z=Y|_f$ and let $Y'$ be the Eulerian derivative following the root, evaluated at fixed physical points. On any interior graph patch the equations are
$$
 (\Delta_X+k^2)Y'=-2kk'[h]Y,\qquad
       P Y'=(\Delta_u+k^2)(h Z),\qquad
       \dot Z=Y'|_f+h Y_x|_f .                                   \tag{P9}
$$
For the middle equation, the variation of $P Y=0$ at a fixed ambient $Y$ is
$hP(Y_x)-2\nabla h\cdot\nabla Z-(\Delta h)Z$. Use (P5). This computation also applies to $Q$ because its graph condition is valid throughout the family. Only local regularity is needed. In particular the transposed kernel vector itself has Eulerian derivative satisfying $\psi'_x|_f=-h q$ from (P2).

For justification of local differentiation, pull the solutions to the same flattened patch. Their forms and boundary coefficients are smooth along the parameter and differentiable in the fixed energy spaces. Tangential estimates of §2 on nested smaller patches applied to their difference quotients give local convergence of those quotients in each fixed finite derivative norm. In detail, first bound the original solutions in every such norm on smaller patches using the homogeneous equations with the nearby smooth coefficients. Their difference equations with coefficients frozen at the central graph then upgrade $H^1$ convergence by the estimate of §2, since the coefficient differences and their fixed derivatives go to zero. Divide the difference equations by the parameter and apply the same estimate after subtracting their limiting linearized equation. The resulting load differences tend to zero in every fixed order, by the original convergence and smooth dependence of the coefficients. Subtracting the transport term gives the fixed-point derivative. For $h$ varying, $Y'$ on a fixed smaller patch has $H^1$ norm bounded by $C\|h\|_{C^m}$ for a fixed finite $m$. For $V'$ this follows from the energy derivative and the smooth transport term. For $Q'=\partial_x^2\psi'$ use (P3) for the transpose through order three on a smaller patch, using the smooth original solution and $\psi'_x|_f=-h q$. We can enlarge $m$ to cover both orders and the scalar variations in (P7). These bounds involve no norm through the rim of any second derivative of a transposed field.

Take a real cutoff $\chi$ compactly supported in the patch and a fixed nonzero $\xi\in\mathbb R^2$. Use the complexified velocity
$$
             h_\lambda=\chi(u)e^{i\lambda\xi\cdot u},\qquad
                   \lambda\longrightarrow+\infty .
$$
Every derivative on real perturbations here is extended complex linearly by combining the cosine and sine tests. For the conjugated branch in (P8) this means forming the conjugated derivative for real tests **before** complex extension. Thus all four traces, in the order $\zeta_1,q_1,\bar\zeta_2,\bar q_2$, satisfy (P9) at the same $k=k_1$ for the local calculation. The end condition of the conjugated fields is incoming, which will not affect this calculation.

Put
$$
 D_\xi=\sqrt{A|\xi|^2-(b\cdot\xi)^2},\qquad
 r_\xi=(D_\xi+i b\cdot\xi)/A,\qquad l=-r_\xi .
$$
We claim that for $a=\chi Z$ the demodulated trace $e^{-i\lambda\xi\cdot u}Y'|_f$ has, against any fixed smooth compact test on the interior patch, an expansion
$$
 \lambda l a
 +\big(L_1 a+L_0 a\big)
 +\lambda^{-1}\left(
     -\tfrac12\sum_{p,s=1}^2\partial_{\xi_p}\partial_{\xi_s} l
                          \,\partial_{u_p}\partial_{u_s}a
      +M_1 a+M_0 a\right)+O(\lambda^{-2}).                         \tag{P10}
$$
Here $L_j,M_j$ are linear differential operators of order at most $j$ with smooth coefficients on the patch, identical for the four traces. Only the common first-order nature of the term in parentheses at degree zero matters. The additional transport in $\dot Z$ is given separately in (P9).

### Proof of the expansion

Work in the fixed coordinates of (P3). Set $\tau=\lambda w$ and seek a localized approximate response
$$
 e^{i\lambda\xi\cdot u}\sum_{j=0}^N\lambda^{1-j}F_j(u,\tau),\qquad
                 F_j=e^{r_\xi\tau}\,p_j(u,\tau),
$$
where $p_j$ is polynomial in $\tau$. Multiply by a fixed normal cutoff equal to one close to the boundary. The error from its derivatives is rapidly decreasing since $\Re r_\xi>0$ uniformly on the patch. After demodulation the volume and boundary operators respectively split as
$$
 \begin{aligned}
 &\lambda^2 L^{(2)}+\lambda L^{(1)}+L^{(0)},\\
 &L^{(2)}=A\partial_\tau^2-2i b\cdot\xi\,\partial_\tau-|\xi|^2,\quad
 L^{(1)}=-2b\cdot\nabla_u\partial_\tau-c\partial_\tau+2i\xi\cdot\nabla_u,
 \quad L^{(0)}=\Delta_u+k^2,\\
 &\lambda P^{(1)}+P^{(0)},\qquad
 P^{(1)}=A\partial_\tau-2i b\cdot\xi,\qquad P^{(0)}=-2b\cdot\nabla_u-c .
 \end{aligned}
$$
Use zero for negative subscripts. Solve successively
$$
 \begin{aligned}
 L^{(2)}F_j&=-L^{(1)}F_{j-1}-L^{(0)}F_{j-2},\\
 (P^{(1)}F_j)|_0&=g_j-(P^{(0)}F_{j-1})|_0,\qquad
 (g_0,g_1,g_2)=(-|\xi|^2a,2i\xi\cdot\nabla a,(\Delta_u+k^2)a),
 \end{aligned}
$$
and take $g_j=0$ for $j>2$. On polynomials after removing $e^{r_\xi\tau}$ the leading volume operator is $A\partial_\tau^2+2D_\xi\partial_\tau$. It is onto the polynomials, with a constant kernel. The boundary coefficient for that constant is $D_\xi-i b\cdot\xi\ne0$. Thus the coefficients exist uniquely and are differential expressions of order at most $j$ in $a$ supported on its support. At the boundary $F_0=l a$ by $-|\xi|^2/(D_\xi-i b\cdot\xi)=-r_\xi$.

For the second-order part of $F_2|_0$ retain exclusively terms with two derivatives on the amplitude. Derivatives on coefficients or the exponent, the $c$ terms and $k^2$ terms cannot contribute to this order by the recursion. Freeze $b$ at the point, take $c=k^2=0$ and test on $a=e^{i\eta\cdot u}$ for independent real $\eta$. The constant-coefficient decaying solution has exact trace $l(\lambda\xi+\eta)e^{i(\lambda\xi+\eta)\cdot u}$. Its expansion in $\lambda^{-1}$ satisfies the same recursion uniquely, since its normal factor is $e^{r_{\xi+\eta/\lambda}\tau}$. The coefficient sought is $\frac12\,\partial_\xi^2 l[\eta,\eta]a$ on this exponential, proving the displayed differential expression on arbitrary amplitudes.

To estimate the omitted terms, at each fixed integer order $s$ the volume and graph residuals of the finite sum for the homogeneous volume equation and the second equation of (P9) are $O(\lambda^{s+2-N})$ and $O(\lambda^{s+1-N})$ in $H^s$. This follows from the first unpaid powers and boundedness of every fixed polynomial times the decaying exponent for $\tau\le0$. The exact response has the additional smooth volume load $-2kk'[h_\lambda]Y$ of size $O_s(\lambda^m)$ in every fixed derivative norm. The difference of exact and approximate responses has local $H^1$ norm $O_N(\lambda^{m+2})$, by the fixed-order bound above and the explicit finite sum. Fix $s>m+5$ and then $N>s+4$. The estimate of §2 applied to the difference gives $O_{s,N}(\lambda^{m+2})$ in local $H^{s+1}$ on a smaller patch. Pair its trace with a smooth test times $e^{-i\lambda\xi\cdot u}$, integrating by parts $s$ times in a fixed direction parallel to $\xi$. This contributes $O(\lambda^{-2})$ or less. The terms $j\ge3$ of the finite sum also contribute $O(\lambda^{-2})$. This proves (P10) without imposing a global inverse estimate at a pole.

## 5. The phase relation is impossible on an open family

Differentiate (P8). The terms from varying $C_i$ are fixed smooth trace products times scalars growing at most polynomially in $\lambda$. They disappear through order minus one after the demodulated pairing by integration by parts. The transport terms in $\dot Z$ contribute only at degree zero, where they cancel by (P1) on the two factors and (P8). More explicitly,
$$
   q V_x|_f+\zeta Q_x|_f=(2 b\cdot\nabla(\zeta q)+2c\zeta q)/A .
$$
Now apply (P10). Every shared zeroth- or first-order amplitude operator cancels from the two sides by (P8) and its first derivatives. For example the sum of the two differentiated terms in the first pair is proportionate to
$q_1\partial_j(\chi\zeta_1)+\zeta_1\partial_j(\chi q_1)
=\chi\partial_j(\zeta_1 q_1)+2(\partial_j\chi)\zeta_1 q_1$.
The terms with derivatives on $\chi$ in the Hessian expression cancel for the same reason. Multiply the remaining equality by $\lambda$ and let it tend to infinity. On any smaller patch with $\chi=1$ we obtain, for all $\xi\ne0$,
$$
  \partial_\xi^2 l:
   \left[
     \frac{q_1\nabla^2\zeta_1+\zeta_1\nabla^2 q_1}{C_1}
      -\frac{\bar q_2\nabla^2\bar\zeta_2+
                    \bar\zeta_2\nabla^2\bar q_2}{\bar C_2}
   \right]=0 .                                                   \tag{P11}
$$
The equality of smooth functions follows by arbitrary testing. Here the colon in the displayed equation denotes the bilinear matrix contraction. The Hessian of $l$ with respect to $\xi$ is the negative of the Hessian of $D_\xi$ divided by $A$. Since $A I-bb^\top$ is positive definite, the latter Hessian is rank one, has kernel spanned by $\xi$, and is positive on its orthogonal complement. As $\xi$ varies these matrices span the symmetric two-by-two matrices, so the bracket vanishes.

There is an open subpatch where none of the four traces vanishes, by the local span property. Form their logarithmic gradients $a_j=\nabla Z_j/Z_j$ with $(Z_1,Z_2,Z_3,Z_4)=(\zeta_1,q_1,\bar\zeta_2,\bar q_2)$. No global choice of arguments is required. The first two derivatives of (P8), with (P11), give
$$
 a_1+a_2=a_3+a_4,\qquad
 a_1a_2^\top+a_2a_1^\top=a_3a_4^\top+a_4a_3^\top.
$$
Thus $(a_1-a_2)(a_1-a_2)^\top=(a_3-a_4)(a_3-a_4)^\top$. Equality of two such complex symmetric dyads forces the two vectors to agree up to sign by inspecting a nonzero diagonal entry, or both to vanish. Pointwise either $a_1=a_3$ or $a_1=a_4$. These closed alternatives cover the subpatch, so one holds on a nonempty smaller open disk. Consequently $\zeta_1$ equals a nonzero constant times $\bar\zeta_2$ or $\bar q_2$ there.

All four fields satisfy the same local graph condition (P1) and Helmholtz equation at $k_1$ after the indicated conjugation. The proportional traces therefore give proportional normal derivatives. Zero extension of the difference across the open patch and unique continuation yield
$$
         V_1=\text{constant}\cdot\bar V_2
          \quad\text{or}\quad
         V_1=\text{constant}\cdot\bar Q_2 \qquad\text{in }L_f .
$$
No edge regularity of $Q_2$ is used. In the odd exterior extension $V_1$ is outgoing and the right side is incoming at the **same** $k_1$ by (P6). This contradicts the Wronskian argument of §2. The persistent-pair assumption is false. Thus the analytic scalar in §3 has zero set of empty interior.

## 6. Simultaneous parameter choices

In a band, invertibility at every frequency is open by compactness. Density follows from the preceding scalar near any graph. Countable intersection over bands $[1/n,n]$, $n=1,2,\dots$, gives the residual assertion in the complete metrizable smooth space $\mathcal X$.

Here are details of the common straight path claim. For each band cover $\mathcal X$ by countably many open sets on each of which the analytic scalar is defined and its zero set has empty interior. Countability is possible since the smooth space on a compact set is second countable, for instance by embedding via all derivatives into a countable product of separable continuous function spaces on a box. The closure in $\mathcal X$ of each of these local zero sets is nowhere dense, since its intersection with its defining open set is closed there with empty interior, and the boundary of that open set is nowhere dense. For every nonzero rational $t$ the map $h\mapsto t h$ is a homeomorphism. By Baire choose $h$ arbitrarily small avoiding all these closed exceptional sets after multiplication by any nonzero rational. On each real interval of parameters with $t h$ in one of the defining open sets, its scalar is analytic in $t$ and cannot vanish identically on a subinterval by the rational choices. The exceptional $t$ for each band therefore have no accumulation even at $0$ or the endpoints of a compact parameter interval, by using a chart there. This proves finiteness on compact intervals. One obtains at most countably many exceptional $t$ for the entire positive axis.

If only $J$-even deformations are allowed, restrict the form and transpose to each parity separately. They are direct summands, with the same coercive start and index zero. Choose an interior patch disjoint from its $J$ image, contained inside $K$, and add reflected copies of every test velocity. In (P4) the two products are even in either parity, so each localized matrix integral has the same factor two, which cancels in (P8). The proof of (P10) near the first patch is local and allows arbitrary polynomial-size distant contributions to the energy norm, including the reflected one. Thus the argument works in each parity. Take their common open dense sets in each band, or use the countable path selection with both collections of charts. This proves the symmetric version.

At zero frequency no use of (P6) is required for generic invertibility. At a fixed pole (P4) has an invertible matrix for some velocity. In the reduced form at that fixed frequency the two off-diagonal blocks coupling the kernels to the invertible complement vanish at the base point. The derivative of the reduced kernel block is therefore exactly (P4). It yields invertibility for all sufficiently small nonzero amplitudes in that direction. The local span argument at zero uses harmonic decay in place of radiation, or just odd reflection and Cauchy uniqueness for $x$-independent fields. This proves density at zero, with openness by continuity. One may include this fixed-frequency determinant among the countable path tests.

## 7. What this does not eliminate

The theorem controls a whole band and real local velocities, not just an abstract perturbation of a matrix of modes. It leaves a specific limitation. At one **fixed** potential pole, (P7) need not hold along any open family. There is no justification for differentiating (P8) about an arbitrary isolated match unless a persistent-pair hypothesis has been supplied. A perturbation that removes the pole can destroy the sought physical equality. In particular the theorem cannot decide (O4) at every remaining pole.

A tempting injectivity argument for the transposed problem would set $W=\psi_x$ and invoke radiating mixed uniqueness, because $W=0$ on the graph and $W_x=0$ on the exterior plane. Its missing premise is finite local energy for $W$. In the flat normal wedge take polar angle $\theta$ from the exterior plane into the lower fluid and opening $3\pi/4$. With mirror coordinate $x=-r\sin\theta$, the exact harmonic function $\psi=r^{1/3}\sin(\theta/3)$ has zero trace on $\theta=0$ and $\psi_x=-(1/3)r^{-2/3}\cos(2\theta/3)$ vanishes at $3\pi/4$. It is $\psi$ that has finite local energy here. The derivative belongs locally to $L^2$ but not $H^1$. This example checks the edge regularity inference only, not the existence of a global pole at positive frequency.
