# Transferring the normalized error to a buried patch at logarithmic cost

## HTF1. Quantity transferred

Use the fixed positive geometry and the constant impedance $i\,\mathrm{Id}$ of HS1 in [flow-phase-descent.md](flow-phase-descent.md). We use its notation $v,t,\tau$, and $P+i\tau Q_0=\partial_\nu v$ on the buried wall. Keep the chart bounds there, including a fixed patch compact in the open buried face. Only fixed finite orders are needed in the present argument. Assume $g\in H^1_0(\Sigma)^2$, as follows in the circular right-angle setting from the edge expansion in (R1)–(R7) for the actual pressure. The proof only uses the first-order linear vanishing with bounded first tangential derivatives. One can equally impose this finite regularity directly.

For $0<\tau\ll1$ define
$$
        m=\|t/\tau\|_{H^{-1}(\Sigma)^2},\qquad
        H^{-1}=(H^1_0)^* .
$$
Use both complex components, with the full first Sobolev norm including the $L^2$ term on the tests. Thus $0<m\le1$. If $K$ is a fixed closed reference subpatch with nonempty interior in the buried patch, transported with the graph, then for every fixed $B<\infty$,
$$
       \inf_{|c|\le B}\|Q_0-c J P\|_{C^0(K)}
                               \ \ge\ c_1\exp(-C_1/m).           \tag{HTF.1}
$$
Here $J$ is the positive quarter turn of real pairs. Constants can depend on $B$ and the patch. In particular when the normalized error satisfies $m\ge B_*/|\log\tau|$ with sufficiently large $B_*$, the right side exceeds any one preassigned small power $\tau^\eta$ at all sufficiently small states, by choosing $B_*$ after $\eta$.

The argument uses an inward foliation meeting the other face orthogonally. We include a volume term in the denominator of the energy quotient, so a Dirichlet resonance anywhere along the foliation is allowed.

## HTF2. Initial data for the quotient

For any real $|c|\le B$ put
$$
      Y=\Im v/\tau,\qquad W=Y-cJ\Re v,\qquad
      \sigma=\|\partial_\nu W\|_{C^0(K)} .
$$
These fields are real pairs solving Helmholtz in $Q$, zero on $I$. The $H^1$ bound on $W$ is uniform by HS2. On $\Sigma$ the exact relations are
$$
      W=\Im t/\tau-cJ\Re t,\qquad
      \partial_\nu W=-\Re t/\tau-cJ(g+\Im t).                     \tag{HTF.2}
$$
Thus $\|\partial_\nu W\|_2\le C$. With
$$
                 h_0=\|\gamma W\|_2^2+\|W\|_{L^2(Q)}^2
$$
we claim
$$
              m\le C\sqrt{h_0},\qquad
        \int_Q(|\nabla W|^2+|W|^2)\le C\sqrt{h_0}.                \tag{HTF.3}
$$

First, a homogeneous Helmholtz field with zero trace on $I$ as here satisfies
$$
                  \|\partial_\nu W|_\Sigma\|_{H^{-1}}
                                                  \le C\sqrt{h_0}.
$$
For a smooth compactly supported test $\psi$ on $\Sigma$ solve $(-\Delta+1)\Psi=0$ in $Q$ with that trace and zero on $I$. Its energy norm is bounded by $C\|\psi\|_{H^1(\Sigma)}$ by the trace lift, using extension by zero on the boundary. The normal derivative has the same bound in $L^2$ by the Rellich identity. More explicitly, use a smooth vector field with strictly positive scalar product with the outward normals on both faces, using their sum at the seam and a partition of unity. In the divergence of $(|\nabla\Psi|^2+|\Psi|^2)X-2\Re((X\cdot\nabla\bar\Psi)\nabla\Psi)$ the volume terms have the energy bound. On the boundary the normal square has coefficient $-X\cdot\nu$ and the mixed term can be absorbed using the tangential derivative bound. For each such test the solution is $H^2$ up to the right-angle edge since its Dirichlet data vanish on a neighborhood of the edge. This also follows by odd reflection across one side in its normal coordinates, where the reflected second boundary is $C^{1,1}$ by orthogonality, and applying the boundary estimate of HR3 with the reflected Lipschitz coefficients. The $H^2$ bound need not be uniform in the test. Green's identity with $W$ now estimates the pairing against $\psi$ by
$$
       \|\gamma W\|_2\|\partial_\nu\Psi\|_2
                         +2\|W\|_{L^2(Q)}\|\Psi\|_{L^2(Q)} .
$$
Density proves the claim.

By the symmetry of $V$ in HS2,
$\int_\Sigma Jg\cdot\Re t=0$. Test the second equation of (HTF.2) against $Jg$. It gives
$$
      |c|\,\left|\|g\|_2^2+\int_\Sigma g\cdot\Im t\right|
                                        \le C\sqrt{h_0}.
$$
The second factor is bounded below for small $\tau$, since $g\ne0$. Thus $|c|\le C\sqrt{h_0}$ and both equations of (HTF.2) give the first part of (HTF.3). For the second use the Green energy identity with $W$ and the $L^2$ bound on $\partial_\nu W$ on $\Sigma$. The volume term $2\|W\|^2$ is bounded by $C\sqrt{h_0}$ by the earlier uniform bounds. These arguments are weak identities in the mixed space of functions zero on $I$ and require no extra trace at the seam.

## HTF3. Orthogonal collar surfaces

Construct an inward coordinate $r$ on the closed $\Sigma$ collar, with $r=0$ on $\Sigma$, $\nabla r\ne0$ and
$$
                       \partial_{\nu_I}r=0
$$
on the adjacent portion of $I$. Start with a smooth inward defining function $r_0$ of $\Sigma$ extended through the edge. The quotient $(\partial_{\nu_I}r_0)/r_0$ on $I$ near the seam is smooth with the required finite bounds by the first-order zero of the numerator from orthogonality and the simple vanishing of $r_0$ there. Finitely many extra orders for division suffice, by integrating the derivative in $r_0$ on $I$. Choose a smooth $\psi$ with normal derivative on $I$ equal to minus this quotient in a smaller collar. For instance extend the quotient along a normal tube and multiply by signed normal distance and a cutoff, using the indicated sign. Set $r=r_0 e^\psi$. This gives the desired coordinate with uniform bounds and margins on the compact chart class. Its inward flow vector $\nabla r/|\nabla r|^2$ is tangent to $I$. Thus $S_s=\{r=s\}$ is a smooth inward family with normal speed $V=|\nabla r|^{-1}$ bounded above and below by positive constants. On the remaining room $D_s$ obtained by deleting $0\le r<s$ the outward normal on $S_s$ is opposite this motion. The surfaces meet $I$ orthogonally at every $s$ of the short interval.

For $0\le s\le s_*$ set
$$
 \begin{split}
   H(s)&=\int_{S_s} V^{-1}|W|^2+\int_{D_s}|W|^2,\\
   D(s)&=\int_{D_s}(|\nabla W|^2+|W|^2),\qquad N(s)=D(s)/H(s).
 \end{split}
$$
The notation $D_s$ always denotes a domain, $D(s)$ the energy. Since $m>0$, (HTF.3) and interior uniqueness imply $H(s)>0$. The starting values satisfy $H(0)\asymp h_0\ge c m^2$, $N(0)\le C/m$. The volume term in $H$ is essential in what follows.

At $s>0$ the field is smooth up to the portion of $I$ concerned, and the moving surface equations give
$$
 \begin{split}
    H'&=-2D+O(H),\\
    D'&=-\int_{S_s}V(|\nabla W|^2+|W|^2)
                  \ \le\ -2\int_{S_s}V|\partial_\nu W|^2+C D .
                                                                    \tag{HTF.4}
 \end{split}
$$
For the first formula the leading term is $-2\int_{S_s}W\cdot\partial_\nu W$, with the other terms bounded by $C H$ from the differentiated surface density, speed and volume. By the equation the boundary pairing equals $D-2\int_{D_s}|W|^2$. For the inequality integrate the Rellich identity as in HF2 with a vector field equal to $V\nu$ on $S_s$ and tangent to the remaining wall $I$. Such a field is given by the negative of the collar flow times a cutoff into the collar. The wall contribution is zero since $W$ vanishes and the vector is tangent there. This yields
$$
   \left|\int_{S_s}V\big(|\nabla_{\rm tan} W|^2
                         -|\partial_\nu W|^2-|W|^2\big)\right|
                                                          \le C D ,
$$
which proves (HTF.4).

Cauchy–Schwarz and the volume term in $H$ imply
$$
            \int_{S_s}V|\partial_\nu W|^2
                      \ge (D-2\int_{D_s}|W|^2)^2/H
                      \ge D^2/H-4D .
$$
It follows that $N'\le C N$. The formulas integrate down to zero by continuity of the collar $L^2$ traces of an $H^1$ field and absolute continuity of the volume integrals. Consequently
$$
                     H(s_*)\ge c m^2\exp(-C/m).                  \tag{HTF.5}
$$
This estimate applies with no nonresonance assumption on $D_s$.

## HTF4. Reaching the observation patch

For completeness we give the fixed-scale continuation bound
$$
                  H(s_*)\le C \sigma^\gamma,\qquad \gamma>0,     \tag{HTF.6}
$$
for $\sigma\le1$, uniformly on the same chart class. The constants need no sharp exponent since $s_*>0$ is fixed.

In a small ball meeting just the interior of $K$ extend $W$ by zero through $I$. The resulting equation has a surface source of $H^{-1}$ norm at most $C\sigma$ by the measured normal data and the local trace bound. Solve away this source in that ball with zero outer values, using the small-ball Poincaré inequality for a bounded inverse. The difference is homogeneous Helmholtz in the ball, with bounded energy and $O(\sigma)$ norm on a fixed smaller ball outside the room. By harmonic lifting and three-ball interpolation in this ball and then along fixed interior chains, $W$ is bounded by $C\sigma^{\gamma_0}$ in $L^2$ on any prescribed compact interior part with fixed clearance. The needed chains are uniform for a compact family, as in HR6, by passage to a limiting path and a finite cover.

One must also control points adjacent to $I$ on the retained part, including the ends of $S_{s_*}$. These are separated from $\bar\Sigma$ by a fixed positive distance if the retained region starts at $s_*/2$. Use ordinary normal coordinates at $I$ and odd reflection of the harmonic lift $e^t W$ through the zero wall, keeping the extra coordinate $t$. The lifted divergence matrix extends by reflection with the mixed signs, remains uniformly Lipschitz by the vanishing of the mixed normal entries on the wall and is uniformly positive definite. The extension is a solution by subtracting the reflected test, which has zero wall trace.

Here is the three-ball fact for this step. After a bounded linear normalization at a center the local lifted equation has $A(0)=1_{\rm mat}$. The proof of (HC.6) in [flow-hardy.md](flow-hardy.md), with full balls instead of a cone, gives for a real component the weighted spherical mass $H_b$ and frequency $N_b$,
$$
   (\log(H_b/r^3))'=2 N_b/r+O(1),\qquad N_b'\ge-C N_b .
$$
The proof uses only Lipschitz coefficients, local $H^2$ regularity and the divergence equation. The real and imaginary components can be handled by summing the mass and energy identities before Cauchy–Schwarz. If a mass could vanish one may first add a constant component and then let it tend to zero. For fixed ratios of three sufficiently small radii the logarithmic increment between the first two, up to a bounded additive error, is bounded by a fixed multiple of the increment between the last two, by comparing the frequencies on the two intervals. Rearrangement gives the ordinary multiplicative three-sphere estimate with a fixed positive interpolation exponent. Integrating the mass estimate, or taking the inner and outer radii in short intervals by averaging and using that $H_b/r^3$ can decrease by at most a bounded factor, gives the three-ball estimate on fixed intermediate ratios. Bounded linear normalizations are handled by choosing sufficiently separated ratios. The result propagates a power of the smallness from interior regions to full smaller balls in each of these reflected charts by a finite chain.

Compactness and the fixed separation from $\bar\Sigma$ give a finite uniform cover of the retained region. Thus its volume norm is bounded by a positive power of $\sigma$. Caccioppoli on a slightly smaller region, including in the reflected charts, gives the same for local energy and hence the $L^2$ trace on $S_{s_*}$. This proves (HTF.6). Combining it with (HTF.5), and absorbing the polynomial factor in the exponential, proves (HTF.1), including when $\sigma>1$ after decreasing $c_1$.
