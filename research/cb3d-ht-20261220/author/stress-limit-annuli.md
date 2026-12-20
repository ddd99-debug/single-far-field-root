# Does the full complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## Transverse annuli at a room maximum

Author-side countercheck of [directed-limit.md](directed-limit.md), §5 through the transverse annulus contradiction in (338)–(340). The checked excerpt was lines 93–131, with SHA-256 308f6c787c7d0364eeff4a320f451ecb8103865c6adcddd07883209c31e30daa after joining the lines with LF and a final LF. D denotes [tilted-integrated.md](tilted-integrated.md). This check is restricted to a fixed positive lower bound $a_0$ on the transverse projection of $n$.

The contradiction works. The explicit extension following (340) in the revised draft is justified. The **statement** D(22) assumes a score scale at least $R^{.49}$ and so cannot simply be invoked at $R^{.48}$. Its cutoff argument does work here. In fact a partition can be dispensed with. Each relevant slice of the smaller ball fits in one ineligible disk at the original radius $R^{.49}$. The direct verification is in §4 below.

### 1. The center for all radial operations

Let $x_j=s e_j$ be the room point, $P(x_j)\ge P_*-R^{.475}$, $s=|x_j|$, and
\[
       W_j(x)=\frac{\rho(x_j)}{H} w(x)
\]
in the original physical coordinates of the normalized problem. The origin here is always the common center of the radial graphs. The factor is constant in $x$. Neither the varying weight nor a translation of the radial center is inserted into the room equation, zero traces, or interval inequality. The notation $W_j$ here distinguishes this function from the translated function $w_j$ of §1 of the draft.

The radius estimates of the draft give $s/S\to1$, $s\gg R$ and $|W_j(x_j)|\ge\eta$. For $|x-x_j|\le10\sqrt R$ the weight ratio is at most
$\exp((10\sqrt R/R^2)^{.15})\le2$ eventually, by subadditivity of the power. Hence $|W_j(x)|\le2$ on that ball. This is a local envelope independent of the unnormalized amplitudes elsewhere.

Take a cutoff $\chi$ equal to one on $B_{3\sqrt R}(x_j)$, zero outside $B_{5\sqrt R}(x_j)$, with gradient $O(R^{-1/2})$. Its angular projection about the original center has unit-sphere area $O(R/s^2)$, since for each contributing point $r\omega$,
\[
  |r-s|\le5\sqrt R,\qquad s|\omega-e_j|\le10\sqrt R.
\]
Each contributing radial interval has length at most four, with $r/s=1+o(1)$ throughout the ball. Thus the physical occupied volume inside the ball is $O(R)$. Apply D(13) to $u=r W_j$ and drop its nonnegative integrated radial difference. Under $dx=r^2dr\,d\omega$ its angular term is exactly $\int|\nabla_{\rm tan}(\chi W_j)|^2dx$. The right side is $O(R^{-1})O(R)=O(1)$, proving (339). This step uses no constant Cartesian direction in place of the radial tangent planes.

### 2. Fixed angular chart and the angular Laplacian

Use one and the same conformal chart for all the annuli of a given $j$. For $y\in e_j^\perp$, put
\[
  \omega(y)=\frac{(1-|y|^2/(4s^2))e_j+y/s}{1+|y|^2/(4s^2)},
       \qquad \Lambda(y)=\big(1+|y|^2/(4s^2)\big)^{-1}.
\]
The metric of the sphere of radius $s$ is $\Lambda^2dy^2$. At physical radius $r$ it is $(r/s)^2\Lambda^2dy^2$. In particular
\[
 dx=(r/s)^2\Lambda^2\,dy\,dr,\quad
 \Delta_s=\Lambda^{-2}\Delta_y,\qquad
 |\nabla_{\rm tan}W_j|^2dx
       =|\nabla_y[W_j(r\omega(y))]|^2\,dy\,dr .                   \tag{A}
\]
The energy identity is exact since the transverse dimension is two. On every patch $|y|\le C D$ and $|r-s|\le D$ with $R^{.48}\le D\le R^{.49}$ and $C$ fixed, the volume density tends uniformly to one. The patch is inside $B_{3\sqrt R}(x_j)$ for all sufficiently large $R$, as $R^{.49}=o(\sqrt R)$ even after any fixed enlargement.

For $\theta(r)=\psi((r-s)/D)$ write $m_D=\int\theta^2r^{-2}|u|^2\,dr$ on the unit sphere. Test the radial equation for $u$ by $\theta^2\bar u$ times a real angular test. The test trace is zero on both faces. Integrating first the angular derivative of the angular test, or equivalently taking the weak Laplacian of $m_D$, gives
\[
 \frac12\Delta_{S^2}m_D
   =\int\theta^2r^{-2}|\nabla_\omega u|^2\,dr
      +\int\left(|(\theta u)_r|^2-\theta^2|u|^2
                                      -|\theta'|^2|u|^2\right)dr.
\]
In particular the radial derivative term is for $u=r W_j$. The last integral is bounded below by
$-\int(R^{-1}\theta^2+|\theta'|^2)|u|^2\,dr$
by the interval inequality. Dividing by $s^2$ uses the known bound on $W_j$ and at most four units of radial support only in the band where the test or its derivative is nonzero. Since $D\le\sqrt R$, we obtain
\[
         0\le m_D\le C,\qquad
         \Delta_s m_D\ge-C/D^2,\qquad
         \Delta_y m_D(\omega(y))\ge-C/D^2                         \tag{B}
\]
in distributions. This verifies (340), including the radial weight in the chart.

### 3. Uniform high part of the annulus

A direct proof of the high value works without using a limiting slab. The submean inequality for the squared modulus of the harmonic lift $e^tW_j(x)$, zero-extended from the rooms as in D §10, gives
\[
                   \int_{B_1(x_j)}|W_j|^2\,dx\ge c\eta^2 .
\]
The physical ball lies in $|y|\le3$, $|r-s|\le1$ for large $R$. By (A) the truncated profile $\int_{|r-s|\le1}|W_j(r\omega(y))|^2dr$ has a value at least $c'\eta^2$ at some $y_j$ with $|y_j|\le3$. This is a common lower bound for $m_D$ there for every $D$ in the stated range since $\theta=1$ on this fixed interval.

By (B), $m_D+C'|y-y_j|^2/D^2$ is subharmonic in the chart for an appropriate constant. The submean on $B_{c_1D/2}(y_j)$ preserves half the high value if $c_1$ is a sufficiently small fixed constant. This disk lies inside $|y|\le c_1D$ eventually. With $c_3>0$ still smaller, the upper bound in (B) shows
\[
                 \int_{c_3D<|y|<c_1D}m_D\,dy\ge c_2D^2             \tag{C}
\]
for a fixed $c_2>0$. All constants are independent of $D$ and $j$ with $\eta$ fixed. One can take a point of continuity in the submean argument by fixed-geometry regularity, or a Lebesgue point for the finitely many annuli used at each $j$.

### 4. Low part and the range issue in D(22)

Write $P(x)=\alpha n\cdot x$, $\alpha=\sqrt5/2$, $n_\perp=n-(n\cdot e_j)e_j$ with $|n_\perp|\ge a_0$. Take the disk
\[
             B_D(C_1 D n_\perp/|n_\perp|)
\]
in this chart, where $C_1>1+6/a_0$ is fixed. For its points and $|r-s|\le D$,
\[
 P(r\omega(y))-P(x_j)=
       \alpha\left(n_\perp\cdot y+(n\cdot e_j)(r-s)\right)
                                    +O((C_1+2)^2D^2/s).
\]
The first contribution inside the parentheses is at least $a_0(C_1-1)D$, the second at least $-D$. The remainder is $o(D)$, and $R^{.475}/D\le R^{-.005}$. Hence $P(x)\ge P_*+cD$ uniformly throughout the physical patch.

For each such physical $x$ put $\vartheta=x/|x|$. Fix $0<\kappa<1/4$ so small that $\alpha\kappa<c/2$. For every radius $r'$ meeting $B_{\kappa D}(x)$,
\[
   r'\ge c_0 R,\qquad
   P(r'\vartheta)\ge P(x)-\alpha\kappa D>P_*.
\]
The pair $(r',\vartheta)$ is therefore ineligible by the original winning definition D(19). Moreover every $r'\omega'$ in that ball satisfies
\[
              r'|\omega'-\vartheta|\le2\kappa D<R^{.49}.
\]
Thus the slice of *any* cutoff room function supported in this ball already lies inside that single original disk. On its nonzero set $b_*(\omega')\ge r'$. Nothing requires the full original disk to be above the plane. Ineligibility concerns its center and excludes a low Rayleigh quotient even for a test supported in a smaller subset. There is no need to alter the definition of eligibility or use a new winning point.

It follows from D(13) that for a spatial cutoff $\xi$ supported in this ball,
\[
    (R^{-.94}-R^{-1})\|\xi W_j\|_{L^2(dx)}^2
                        \le\int |\nabla\xi|^2|W_j|^2dx .
\]
The complex test on each fixed radius may also be split into real components for the Rayleigh estimate. Use $N_0=\lfloor R^{.004}\rfloor$ nested cutoffs between radii $\kappa D$ and $\kappa D/2$. The norm ratio per step is bounded by $C N_0 R^{.47}/D\le C R^{-.006}$. The starting norm is bounded by $C D^{3/2}$ since the entire ball lies within $10\sqrt R$ of $x_j$. Hence every final norm is smaller than any fixed inverse power of $R$ for all large $R$. A polynomial number of unit balls with centers on the high-score patch suffices to cover it. By (A) this proves
\[
                \int_{B_D(C_1D n_\perp/|n_\perp|)}m_D\,dy=o(D^2)    \tag{D}
\]
uniformly over the full range of scales. This derivation justifies the reference to the **proof** of D(22) despite the different lower bound on the score scale.

### 5. Disjoint energy charges

On $A_D=\{c_3D<|y|<(C_1+2)D\}$ use the two subregions of (C), (D). Their areas are fixed positive fractions after scaling to $D=1$, and their means differ by a fixed positive amount for large $R$. The connected scaled annulus has a fixed Poincaré constant. Since the squared gradient integral is invariant under this two-dimensional scaling, we obtain
\[
          c_4\le\int_{A_D}|\nabla_y m_D|^2dy
              \le C\int_{A_D}\int_{|r-s|\le D}
                           |\nabla_y W_j(r\omega(y))|^2\,dr\,dy .
\]
The upper bound uses Cauchy in the radial integral defining the derivative of $m_D$, followed by (B). By (A) the right side is exactly a constant times the physical tangential energy on the corresponding patch. Choose $D=R^{.48}q^m\le R^{.49}$ with $q>(C_1+2)/c_3$ fixed and $m\ge0$ integral. There are $1+\lfloor .01\log R/\log q\rfloor$ such annuli. They are disjoint in the same angular chart, so the overlapping radial bands cause no repeated energy charges. All lie inside the region of (339). Their lower bounds contradict that estimate.

This proves the part of (338) assigned here. No conclusion for a transverse component tending to zero is drawn from the annuli alone.
