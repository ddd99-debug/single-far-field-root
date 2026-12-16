# NLD38-3. Localized entropy, sharp active depths and the reverse radial bound

Use NLD38-2, a single sign, scale $N$, and pole infinity in the physical plane. New smooth comparison compacta are used only to estimate the **original** short tests. The gates, fields and full wall problem are unchanged.

## Smooth upper comparison

In $w=1/x$ the function $f$ of NLD38-2 is continuous subharmonic on the finite plane and constant near $w=0$. For each $N$ let $R_N=\exp(N^3)$. Choose a smooth proper subharmonic upper bound $F$ on this plane, constant in a fixed disk about zero, with
\[
       f\le F,\qquad F-f<1/4\quad (|w|\le R_N).
\]
Convolve with a sufficiently small smooth nonnegative radial approximate identity. Averaging raises a subharmonic function, and uniform approximation on this compact disk is possible. Add a sufficiently small positive multiple of a smooth nonnegative nondecreasing convex function of $|w|^2$ that vanishes near zero and tends to infinity. Use the same comparison on this whole block. Use $\Omega_q,\Phi_q,G_q,\mu,\omega_q,P_q,\lambda_q$ of NLD38-2 with $F$ in place of $f$, transferring back to physical $x$ when convenient. Thus $g_q(z)=G_q(z,\infty)=-\log |Z_q(z)|$. Here $\mu=\Delta F/(2\pi)$ in the inverted coordinate, or its pushforward on the physical punctured plane. Regular values have smooth compact boundary. The sublevel component is simply connected by the maximum principle, and the pole is an interior point. Critical levels will never need boundary differentiability.

For $q$ between $N/2$ and $3N$ the compacta have uniformly small physical outer radius $\ell_q\to0$ and $D_0=1+\log(1/\operatorname{cap}K_{3N}^{\rm orig})=o(\log N)$, where the last compactum is the original one-sign compactum. The upper radius assertion follows from uniform approximation on every fixed bounded $w$ disk. The capacities for $F$ are bounded below by that of the original compactum at $3N$, by inclusion. On the physical support of $\mu$ in each domain the Green function is at most $C D_0$ by the logarithmic potential estimate, since that support stays away from the pole by a fixed distance. Consequently at **all** angles using the integral version of $\lambda_q$,
\[
                   \lambda_q\ge c N/D_0 .                              \tag{1}
\]
Indeed $P_q(z,\zeta)\ge(1-|Z_q(z)|)/2\ge c g_q(z)/D_0$ on the support. Apply (1) of NLD38-2 at infinity. The elementary NLR37-grid barrier also applies:
\[
       F\le q-c N(1-|Z_q|)/D_0 \qquad (|x|\le 2) .                     \tag{2}
\]
Use a fixed outer circle and the uniform compact bound for $F$ there. The original test is controlled by $F$ on the small physical disk, and is bounded on the rest of this fixed region.

The physical joint path up to $T_*$ of NLD38-1 enters $|x|<R_N^{-1}$ in either projection with probability $O(D_0/N^3)$. For either projection stop on the small circle or at $T_*$. Use the harmonic function $\log |x|$ on the stopped range, with localization, and the positive-part bound $C+g_{3N}^{\rm orig}(x)$ as in that note, using the common upper-level compactum if desired. The initial points remain in a compact punctured annulus. Thus deletion of these visits costs $o(1)$ even after multiplication by $N$. On the remaining trajectories a physical first short hit at $u$ by $X$ precedes the first $F$ exit of $X$ at $u+1$. This follows from the entire preceding path and the compact bound where the short test was cut off.

## A charge restricted to paths already in a tube

Use an actual projected path completed as planar Brownian motion when necessary. Let $\tau$ be an entrance time of the **joint** motion, possibly infinite and made infinite if not reached by $T_*$. At level $q$ let $\nu_q(\zeta)d\omega_q$ be the subprobability law of the $F$ exit angle where $\tau$ occurred no later than this exit, with the bounded positive initial measure included. Uniformly
\[
          0\le\nu_q\le C_0,\qquad \int \nu_q\,d\omega_q\le p,\qquad
          {\bf E}_0(\nu_s\mid\zeta_q)\le\nu_q\quad (s<q),             \tag{3}
\]
where $p$ bounds the total entering mass, $C_0\ge1$ is fixed, and $\mathbf E_0$ in angular identities denotes the Markov chain from pole infinity. The first bound is domination by the ordinary Poisson exit law of a projection from compact starts. The last follows by transporting the already admitted subprobability and adding new admissions. The projection has the Brownian strong Markov law in its clock at its exit from each domain, including with the joint stopped filtration as in N243. Equivalently one can use bounded harmonic functions and optional sampling for the transport identity. Use the true universal motion to $T_*$ and then ordinary planar continuation for the definition of all the angles.

Fix $H$ with $B_0=\log H\ge 1$ on the whole block and set $m_q=\min(H,1+\lambda_q)$ as before. There is a nonnegative angular function
\[
    {\cal F}_q=\nu_q\log m_q+
          C B_0\nu_q(1-\log(\nu_q/C_0)),\qquad
                    I_\nu(q)=\int{\cal F}_q\,d\omega_q                 \tag{4}
\]
with zero understood at zero density, whose reverse drift satisfies
\[
 \begin{split}
     {\cal F}_q-{\bf E}_0({\cal F}_s\mid\zeta_q)
                 &\ge c\,\nu_q R(s,q;\zeta_q),\\
     0\le I_\nu(q)&\le C' B_0 p\log(e C_0/p),                         \tag{5}
 \end{split}
\]
for $0<p\le C_0$. Here $R$ is (3) of NLD38-2. Moreover under the actual joint exit law,
\[
 \Pr\{\tau\le \tau_s^F,\ \log(m_s/m_q)>\delta\}
                \le C_\delta(I_\nu(q)-I_\nu(s)),\qquad \delta>0,      \tag{6}
\]
where the arguments of $m$ are the corresponding angles and $\tau_s^F$ denotes this projection's exit time at $s$.

Here is a proof retaining the effect of new admissions. In the reverse conditional law given $\zeta_q$ put $U=\log(m_s/m_q)$ and $r=\nu_s/\nu_q$ where the denominator is positive. Write $E$ for this conditional expectation. Then $E e^U\le1$, $EU=-R$, $Er\le1$, $|U|\le B_0$. The elementary bound $e^U-1-U\ge c U^2/B_0$ gives $E U^2\le C B_0 R$. Taking $\eta=c'/B_0$ for a sufficiently small absolute $c'$ gives $E(e^{\eta U}-1)\le-\eta R/2$. Young's inequality $r\eta U\le e^{\eta U}-1+r\log r-r+1$ gives
\[
 \tfrac12\nu_q R\le \nu_q\log m_q-E(\nu_s\log m_s)
                    +\eta^{-1}\nu_q E(r\log r-r+1).
\]
The last conditional entropy without $\eta^{-1}$ is bounded by
\[
 \nu_q(1-\log(\nu_q/C_0))
            -E[\nu_s(1-\log(\nu_s/C_0))]
\]
because $(\nu_q-E\nu_s)\log(\nu_q/C_0)\le0$. Choosing $C$ in (4) larger leaves also a positive multiple of $B_0\nu_q E(r\log r-r+1)$ on the right-hand side of the first bound in (5). The integral bound is concavity. If $\nu_q=0$, (3) gives $\nu_s=0$ conditionally. Finally $E\mathbf1_{\{U>\delta\}}\le C_\delta R$ by $e^U-1-U$. With the weight $r$, use $r\le2$ or $r\le C(r\log r-r+1)$ on its complement. Transport of the previously admitted paths gives (6). All conditional arguments are on the uniform-angle chain; one does not replace its reverse kernel by a kernel for a path selected by a future record.

Write $\mathcal E= C' B_0 p\log(e C_0/p)$ for the upper bound in (5). We record the following consequences with costs in **integrated level width** $dq$, on subintervals staying in the block, with constants allowed to depend on fixed deficits and fixed errors.

1. At $q$ a posterior failure $R(q-A,q)>\delta$, for fixed $A,\delta>0$, has integrated mass on admitted angles at most $C_{A,\delta}\mathcal E$. Indeed integrate (5) and telescope the translates by $A$.
2. The large-deficit test (8) of NLD38-2, all integer $1\le A\le N/2$, costs at most $C_b\mathcal E$ on the ranges where $q-A\ge N/2$. Apply the reverse skip proof there to the chain from infinity. When counting a skipped block of length $A$, its expected weight in the $\nu$ densities, conditional at the leading angle, is at most $A\nu_q$ by (3). The reverse drift of (4) at that jump pays this by (5) and (7) of NLD38-2. Intermediate steps have nonnegative expected drift. This proves the weighted assertion for each unit lattice, then integrate its translates.
3. For $q-s$ in a fixed bounded interval with $s<q$, the event of (6) costs at most $C_\delta(q-s)\mathcal E$ in integrated width at fixed translate. Integrating in the translate proves the analogous bound for time spent at such smaller levels.

## Sharp posterior depth at fixed deficits

Use $t=g_q(z)$ for logarithmic depth. At small depths $1-|Z_q(z)|$ and $t$ are equivalent. At a fixed aperture $|Z_q(z)-\zeta|\le C_* t$, suppose $F(z)\ge s=q-A$ for fixed $A>0$. For each fixed small $\epsilon>0$, if $R(s,q;\zeta)$ is sufficiently small depending only on $\epsilon,C_*$, then for all large $N$, with $H\to\infty$,
\[
                      m_q(\zeta)t\le(1+\epsilon) A .                  \tag{7}
\]
Only $t\le t_*$ for a fixed small $t_*$ is considered. For finitely many fixed deficits this estimate holds simultaneously outside admitted integrated mass $O(\mathcal E)$. To see the sharp constant, use the exact identity
\[
           \int G_q(z,X_s)\,d\omega_s = g_q(z)                       \tag{8}
\]
when $z\notin\Omega_s$. In the disk of $q$, the Green potential on the left equals $g_q-g_s$, with $g_s$ extended by zero, as follows by stopping the Green function or from its distributional Laplacian and zero outer boundary values. At regular levels all the relevant boundaries are smooth, and (8) holds continuously also at the inner boundary by the local integrability of the logarithmic kernel against a smooth density. In (7) we may and do use regular levels $s,q$ outside a null set, by the smooth proper approximation and Sard's theorem. This restriction does not affect integrations over fixed translates.

Put $w=Z_q(z)$, $V=Z_q(X_s)$. Uniformly for $0<r_0<1/8$,
\[
       \Pr_0\{|V-w|\le r_0 t\}\le C r_0^\gamma t .                   \tag{9}
\]
Indeed a disk of fixed small radius times $t$ about $w$ is first reached with probability at most $C t$ from zero by stopping $G_{\mathbb D}(\cdot,w)$ from zero on the circle: the Green function is bounded below there and its initial value is $t$. From this larger circle there is a fixed chance of a winding subloop at each separated annular scale before reaching the next inner circle. Since $w$ is outside $Z_q(\Omega_s)$ each such winding loop must meet its complement. This proves (9). It bounds the part of (8) from $|V-w|<r_0t$ by $C r_0^\gamma(1+\log(1/r_0))t$ by dyadic summation. On the rest the explicit kernel satisfies
\[
            G_q(z,X_s)\le C(C_*,r_0)t\,P_q(X_s,\zeta).
\]
Use $\log(1+x)\le x$ on the ratio formula with denominator $|V-w|^2$, and $|V-\zeta|\le C(C_*,r_0)|V-w|$.

By (3) of NLD38-2,
\[
          {\bf E}_0[(1-m_s/m_q)_+\mid\zeta_q=\zeta]
                       \le C \sqrt{R(s,q;\zeta)} .
\]
Indeed $a-1-\log a\ge c(1-a)^2$ for $0<a\le1$, and its conditional mean at $m_s/m_q$ is at most $R$. Apply (4) of NLD38-2 with $F$ and use $\lambda_s\ge m_s-1$. By (8), (9) and the last two estimates the result is
\[
  A\ge t\left[m_q\left(1-C r_0^\gamma(1+\log(1/r_0))
                     -C(C_*,r_0)\sqrt R\right)-1\right].
\]
Choose $r_0$ small, then the posterior error small, and use (1). This proves (7). The coarser all-deficit estimate is retained for much larger depths.

## A lower depth from forward motion

At a smooth regular level $s$, $\lambda_s$ is exactly $|\nabla F|/|\nabla g_s|$ on the physical boundary in its angle parametrization. To verify this directly apply Green's formula to $s-F$ against the harmonic extension of smooth boundary data in the inverted bounded domain. It identifies $\lambda_s d\omega_s$ with $|\nabla F|\,ds_{\rm arc}/(2\pi)$ by (2) of NLD38-2. The harmonic measure is $|\nabla g_s|\,ds_{\rm arc}/(2\pi)$ with the same normalization. For all $p<q$, $x\in\Omega_p$, one has
\[
       g_q(x)\ \ge\ \int_p^q {\bf E}_x\frac{1}{\lambda_s(\zeta_s)}\,ds .      \tag{10}
\]
Here $\zeta_s$ are future exits of the same single Brownian motion from $x$, and only regular levels enter on the right.

For completeness the regular derivative follows locally with only smooth boundary estimates. As $h\downarrow0$ at a regular $s$, the inner domain $\Omega_{s-h}$ has boundary obtained by moving the smooth boundary of $\Omega_s$ inward by $h/|\nabla F|+O(h^2)$. There are no critical levels close to $s$ by properness and regularity. Thus $g_s/h$ on this moved boundary tends uniformly to the old continuous boundary values $|\nabla g_s|/|\nabla F|$ at nearest points, by Taylor's formula and smooth Dirichlet regularity. The quotient $(g_s-g_{s-h})/h$ is harmonic on $\Omega_{s-h}$ including at the pole after cancellation. Compare it by the maximum principle to the harmonic extension of the old continuous boundary values. This gives the left derivative $\mathbf E_x(1/\lambda_s)$ at each fixed interior point. The increasing function $s\mapsto g_s(x)$ dominates the integral of its almost everywhere derivative, giving (10). Any jumps or singular increase would only improve this lower bound.

Here is a useful stopping version with all choices specified. Take $p=q-C_1$ for a fixed $C_1>0$. Use an actual stopping time $\sigma$ for each choice of levels, before the first $F$ hit at $p$ by the projection in question and after admission at $\tau$. These latter conditions may be imposed on events known at $\sigma$. Denote the stopped value by $x$. For each fixed small $\delta>0$ there is a constant $C_\delta$ such that outside an admitted set of integrated width $O_{\delta,C_1}(\mathcal E)$ one can choose a completion angle $\zeta$ at $q$ with all the following properties:

* It satisfies the desired finite list of (7) and the simultaneous large-deficit bound (8) of NLD38-2 for a fixed positive $b$. The aperture $C_*$ in those tests may be any fixed constant, chosen after $C_\delta$.
* If $|Z_q(x)|>1/2$, its angular distance from $\arg Z_q(x)$ is at most $C_\delta(1-|Z_q(x)|)$.
* Either $m_q(\zeta)\ge H/2$ or
\[
                         m_q(\zeta) g_q(x)\ge(1-\delta) C_1.          \tag{11}
\]

Indeed condition at $\sigma$. Under the future planar law, (10) and Markov give conditional probability at least $c\delta$ that the integral of $1/\lambda_s(\zeta_s)$ along the future exits, $p<s<q$, is at most $(1+\delta/4)g_q(x)$. Choose the aperture constant for the completion so that the Poisson mass outside it is below $c\delta/4$. Exclude completions failing the posterior bounds and those with $\log(m_s/m_q)>\delta/8$ on more than a $\delta/8$ fraction of $p<s<q$. The three integrated estimates after (6) and Markov's inequality show that the mass of stopped states where these exclusions take conditional probability at least $c\delta/4$ is $O_{\delta,C_1}(\mathcal E)$. This reasoning uses only domination by the full admitted marginal law of the future levels, since $\sigma$ is after admission and before $p$. On a remaining completion with $m_q<H/2$, the retained smaller levels have $m_s<H$, $\lambda_s\le m_s\le e^{\delta/8}m_q$. The integral is thus at least $(1-\delta/8)e^{-\delta/8} C_1/m_q$, proving (11). The conditional choice may include any further angular failures of known small integrated mass, with the corresponding addition to the exceptional bound. No independence of the two physical projections is needed.

All these angular estimates use only the subharmonic tests and the projected Brownian laws. They do not replace the three-dimensional wave identities at a joint zero.