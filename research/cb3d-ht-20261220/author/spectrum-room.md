# When a single edge jet actually closes the pressure equation

**Question.** At the one prescribed $k>0$, $d\in S^2$ and the one prescribed coefficient-one incident plane $p=e^{ikd\cdot X}$, does the full complex FF4 column distinguish all [legal smooth sound-soft materials](../problem.md)? We give new sufficient conditions for exact matching in the half-turn construction. In particular the statements below are both directions of local tests using the *actual* pressure or the *actual* two totals. We have not realized the required jet. These are author arguments, not a claim of a CB counterexample.

## 1. The two implications

Use either [half-turn template](core.md). Thus $B=RA$ for the half-turn about the incident axis, $O=A\cup B$, the common fluid $E$ is connected, and the open difference room $Q=B\setminus\overline A$ is connected with boundary faces
\[
       H=\partial A\cap B,\qquad \Sigma=\partial B\cap G_A
\]
and their common rim. Let $P$ be **one** rim point where the two walls are perpendicular. There is no angle condition elsewhere for the implications. Write
\[
  \mathcal E_Q=\{w\in H^1_0(Q;\mathbb C):(\Delta+k^2)w=0\text{ weakly in }Q\}.
\]
There is no restriction on its dimension. For a normal graph $h(Y)$ over its tangent plane at $P$ use the following Taylor remainder condition at that point:
\[
       |h(Y)-T_{N-1}h(Y)|\le C^{N+1}(N!)^{1/\gamma}|Y|^N
          \quad(N\ge1,\ |Y|<r_0),\qquad \gamma>0 .                         \tag{R1}
\]
Ordinary local Gevrey order $1+1/\gamma$ suffices. This hypothesis does not require analyticity of an actual graph or even convergence of its Taylor series. No derivative growth control is assumed at any other base point.

**I. One genuine room jet.** Suppose both walls have (R1) at $P$ for some $\gamma>1$. Then the physical columns match if and only if some $w\in\mathcal E_Q$ satisfies
\[
        \|w-U_A\|_{L^2(Q\cap B_r(P))}=O_N(r^N)\quad\text{for every }N .       \tag{R2}
\]
Equivalently one may ask for a possibly different member of the **same** eigenspace for each order, with constants and neighborhoods depending on that order. For a smooth room state, equality at $P$ of all tangential jets of its conormal on $H$ with the true $q_A=\partial_{N_A}U_A$, using the same normal, is sufficient. Necessity holds for the physically matched room state. The more general (R2) does not require corner smoothness of the trial eigenfunction. If the columns do not match, some finite order in (R2) is unattainable in this fixed room. We give no common order over varying geometries.

**II. Two true field jets.** Suppose instead both graphs have (R1) for $\gamma>2$. Equality of the full one-sided Cartesian jets of $U_A$ and $U_B$ at $P$ by itself gives equality of their physical columns. Thus in this regime the one-point equality is necessary and sufficient, with no room state supplied. In half-turn coordinates it is equality with the $R$-transported jet of $U_A$ at $RP$. For an arbitrary legal pair, the sufficient implication in II works at any exposed transverse point whose local common fluid opening is at least $\pi/2$. The opening is the angle of the actual fluid sector. No position of the incident direction relative to the crossing is required.

The distinction from merely writing a full-wall compatibility criterion is the propagation from (R2) at **one point** to the original, exact, entire hidden-face pressure matching. A formal expansion solving local equations but not belonging to $\mathcal E_Q$ does not suffice in I. In II an actual jet of each *own* physical solution is required. In particular neither result solves the task of finding the required geometry.

## 2. Pointwise estimates from the smooth-side caps

Translate $P$ to zero, write $r=|X|$ and $n_j=2^j$. Under (R1) the analytic caps of [spectrum-germ.md](spectrum-germ.md), §§2–4, apply with
\[
                           r_j=\delta n_j^{-1/\gamma}
\]
for sufficiently small $\delta$. We recall the quantitative content for a physical own solution $u$.

* There are holomorphic $v_j$ on complex balls of radius $a r_j$, uniformly bounded there. Successive differences on fixed smaller balls of that scale are bounded by $C e^{-c n_j}$ and the Taylor coefficients tend to those of the actual one-sided jet of $u$.
* On the real own fluid up to its boundary in a smaller ball at that scale, $|u-v_j|\le C e^{-c n_j}$.
* For any such bounded sequence of analytic functions, with the same exponential comparison between successive scales and with **zero** Taylor limits, the functions themselves are $O(e^{-c' n_j})$ on a fixed further shrink.

These statements need no match. For the power in (R1), truncate the wall at $n_j-1$. The real error is at most $C(C\delta)^{n_j}$, and the complex polynomial has uniform quadratic height bound on $|Y|\le4r_j$ by the same polarization and geometric sum, now using $m^{1/\gamma}|Y|\le4\delta$ for $m<n_j$. The cap solve, uniform analytic continuation by scaling and derivative induction, then comparison on a real box and identification of the jets work without any other change. For a real point of the true fluid in the discrepancy strip one uses the bounded first derivatives of the extensions and the exponentially small width. For the last assertion, the degree $l$ term of a zero-limit sequence on a complex line at scale $j$ is bounded by
\[
          C\sum_{m\ge j} e^{-c n_m}(C' r_j/r_m)^l
\]
by telescoping from infinity and Cauchy. For $l\le\epsilon n_j$ this is exponentially small because $\log(r_j/r_m)=(m-j)(\log 2)/\gamma$. For larger $l$ use the geometric tail of the uniformly bounded analytic series on a smaller ball. This proves the assertion, uniformly over directions. The procedure applies to finitely many analytic compositions of these functions with analogous graph polynomials.

For II apply it to the two sequences of caps in the same ambient coordinates and take their difference. The common jet gives zero Taylor limits, so
\[
              |U_A-U_B|\le C e^{-c r^{-\gamma}}
                     \quad\text{in the local common fluid}.                \tag{R3}
\]
Use the largest $j$ for which the point is inside the prescribed smaller ball, so $n_j\asymp r^{-\gamma}$. Comparison concerns the two separately solved fields. Equality in any other component has not been assumed.

For I set $V=w-U_A$ in $Q$. We first show
\[
                   |U_A|\le C e^{-c r^{-\gamma}}
                           \quad\text{on }\Sigma\text{ near }P .             \tag{R4}
\]
In fact $V$ has trace $-U_A$ on $\Sigma$. Its trace has vanishing $L^2$ norm to every order near $P$ by (R2) and the $H^1$ hypothesis. In a smooth corner chart this follows by multiplying by a cutoff at scale $r$ and integrating the normal derivative of the squared modulus in a quadrant. The squared trace norm is bounded by $C\|V\|_{L^2(Q\cap B_{C r})}(\|\nabla V\|_{L^2(Q\cap B_{C r})}+r^{-1}\|V\|_{L^2(Q\cap B_{C r})})$. Thus the formal restriction of $U_A$ to the $B$ graph has zero jet at $P$. Otherwise its first nonzero homogeneous term would be bounded below on an open cone of the exposed half of that graph, contrary to the trace bound. A smooth extension of $U_A$ through its own wall may be used to read this Taylor jet.

Compose the $A$ cap solutions with the degree $n_j-1$ truncations of the $B$ graph. These compositions have the boundedness and exponential difference properties on smaller balls by (R1), the complex graph estimates and the cap derivative bounds. Their Taylor limits vanish by the preceding trace argument. They are exponentially small there by the last assertion above. Replacing the truncated graphs by the actual $B$ graph costs an exponentially small error, as does replacing the caps by $U_A$ at the real exposed points. This proves (R4). No analytic continuation of the actual $B$ wall is being used.

## 3. From the small trace to a small true room solution

In a smooth chart $(a,b,s)$ for the corner use the two positive defining functions for $Q$ with gradients $N_A,-N_B$ at zero and seam coordinate with unit tangent gradient. Thus $H=\{a=0,b>0\}$ and $\Sigma=\{a>0,b=0\}$ locally. This chart is uniformly comparable to the original coordinates at small radii. Lift the trace of $V$ on $\Sigma$ by
\[
                    L(a,b,s)=-U_A(a,0,s)
\]
in these coordinates. It also vanishes on $H$ by the true Dirichlet condition and continuity. The function and its derivatives through order two obey $C e^{-c' r^{-\gamma}}$. For the derivatives on $b=0$ use (R4) on a disk at a comparable distance to zero with smooth bounded higher derivatives. For an order $m$ difference the step equal to the supremum bound to the power $1/(m+1)$ gives that same power as an upper bound up to a constant, by the bounded next derivative. Near $a=0$ take forward differences into $a\ge0$. Extension constant in $b$ and the smooth chart preserve the estimates with decreased exponent. Consequently $W=V-L$ has zero traces on both faces, is flat in the sense of (R2), and has
\[
                         |(\Delta+k^2)W|\le C e^{-c' r^{-\gamma}} .          \tag{R5}
\]

Here is the local regularity needed to integrate the estimate (C3) of [spectrum-point.md](spectrum-point.md), §2, on this corner. In the chart the principal matrix of the equation at zero is the identity by orthogonality. A localized $H^1$ zero-trace solution with $L^2$ source is $H^2$ up to the corner. Indeed multiply by a cutoff in a sufficiently small chart and extend the resulting $H^1_0$ function to the whole quadrant $\{a>0,b>0\}\times\mathbb R$ in chart coordinates. Extend the operator there as $\Delta+\sum b_{ij}\partial_{ij}$ plus bounded lower terms, with $\sup|b_{ij}|$ arbitrarily small by shrinking, and coefficients Lipschitz. The differentiated localization terms are in $L^2$. For large $\Lambda>0$ the inverse of $\Delta-\Lambda$ on the quadrant is given by odd reflection in the two flat planes and Fourier transformation, with
\[
          \|D^2 f\|+\sqrt{\Lambda}\|Df\|+\Lambda\|f\|
                   \le C\|(\Delta-\Lambda) f\|
\]
in $H^2\cap H^1_0$. Small principal error and large $\Lambda$ invert the perturbed shifted operator by the Neumann series on that domain. The weak solution for this same shifted equation is unique by coercivity, integrating the Lipschitz principal perturbation once and absorbing its first order terms with $\Lambda$. Applying this to the localized equation with the known $-\Lambda$ times the localized function included in the source proves $H^2$. An $H^2$ zero-trace function here is approximable in $H^2$ locally by smooth functions with the same zero trace, by odd reflections and symmetric convolution in these coordinates. There is no measure on a flat face in the second derivatives of the odd extension, since the trace and its tangential derivatives vanish and the first normal derivative agrees.

Apply the tilted estimate (C3) with the inward bisector in place of the fixed tilt direction. For either outward face normal $\nu$, $|\nu\cdot X|\le C r^2$ and the bisector has strictly negative dot product with $\nu$. Thus both boundary terms have the favorable sign. For smooth zero-trace approximants all integrations hold in this corner by excision of an edge tube and passage to its limit at fixed inner and outer cutoffs. Pass by $H^2$ approximation. The inner cutoff may then be removed separately at each fixed power. Indeed Caccioppoli on annuli gives
\[
  \|\nabla W\|_{L^2(r<|X|<2r)}
       \le C\left(r^{-1}\|W\|_{L^2(r/2<|X|<4r)}
                      + r\|(\Delta+k^2)W\|_{L^2(r/2<|X|<4r)}\right),
\]
with integrals in $Q$, by the zero traces and the cutoff energy identity. These terms vanish to every order by (R2) and (R5).

The resulting estimate near the point is, for large powers $m$,
\[
       \|W\|_{L^2(Q\cap B_\rho)}
                            \le (C \rho\,m^{1/\gamma})^m .                 \tag{R6}
\]
For the constants, (C3) uses $\varphi=-\log r+\sqrt r+K\,n\cdot X$ with $n$ the bisector. The left controls $\rho^{-2m}\|W\|^2_{L^2(Q\cap B_\rho)}$ since $\varphi\ge-\log r$ locally. The right, with a fixed outer cutoff, is at most a constant to the power $2m+2$ times
\[
                1+\int_0^{r_0} r^{5-2m}e^{-2c' r^{-\gamma}}\,\frac{dr}{r}
                    \le C_1^{2m+2}m^{2m/\gamma}.
\]
This follows directly by maximizing $r^{-2m}e^{-c'r^{-\gamma}}$. Choose $m=\lfloor\delta_0\rho^{-\gamma}\rfloor$ for small fixed $\delta_0>0$. Adding $L$ now gives the true homogeneous difference estimate
\[
                    \|V\|_{L^2(Q\cap B_\rho)}
                               \le C e^{-c_1\rho^{-\gamma}} .              \tag{R7}
\]
The use of the room equation and the whole zero trace on $H$ will next allow an aperture corresponding to $\gamma>1$, rather than the two-sided corner threshold $\gamma>2$.

## 4. A power estimate with one or two angular factors

We give the uniqueness argument for (R7) and (R3). This is the step for which the different exponents are needed. The solution is homogeneous, and the large weight below must not see any uncontrolled boundary.

In case I take $n=1$ and put $X_1=X\cdot N_A$, $X_2=-X\cdot N_B$ in the original rigid frame, so the tangent quadrant of $Q$ is $X_1,X_2>0$. In case II take $n=2$ and choose orthogonal unit vectors $a_1,a_2$ in the transverse plane such that $X\cdot a_i>0$ cuts out an inner right-angle wedge of the tangent common fluid sector. This is possible at opening at least $\pi/2$. Choose numbers
\[
             n<\sigma<\gamma,\qquad 1<m<\sigma/n,\qquad p_*= \sigma+nm .
\]
For a small fixed $\epsilon>0$, write $\omega=X/r$ and define
\[
  u_i=a_i\cdot\omega-\epsilon,\qquad
  \phi=r^{-\sigma}\prod_{i=1}^n u_i^m
       =r^{-p_*}\prod_{i=1}^n(a_i\cdot X-\epsilon r)^m
                      \quad\text{where all }u_i>0 .                        \tag{R8}
\]
In case I the single $a_1$ is the unit vector for the linear form
$(X_2+\kappa X_1)/\sqrt{1+\kappa^2}$ with $\kappa=\epsilon/4$.

For case II the closed angular support $u_i\ge0$ away from the origin lies inside the actual common fluid after a radial shrink, with a margin proportional to $r$. In case I it avoids $\Sigma$ because $X_2=O(r^2)$ there. On the only possible boundary $H$ one has $\partial_\nu\phi\le0$, for $\nu$ pointing out of $Q$. Indeed $a_1\cdot\nu\le-\kappa/2$ and $\omega\cdot\nu=O(r)$ there. Logarithmic differentiation in (R8) gives a negative term of size at least a fixed multiple of $\kappa/(ru_1)$, with the curvature errors absorbed for small $r$. This face has true zero trace for $V$.

Here are uniform bounds allowing use of (R8) arbitrarily close to its angular zeros. Set
\[
    L=r^{-1}\big(1+\sum_i u_i^{-1}\big),\quad
    c_i=(a_i-\epsilon\omega)/u_i,\quad
    b_*=m\sum_i c_i-p_*\omega .
\]
Thus $r\nabla\log\phi=b_*$, $b_*\cdot\omega=-\sigma$ and $c_i\cdot\omega=1$. We claim
\[
 \begin{split}
      &|\nabla\phi|\asymp\phi L,\qquad
          |\nabla^j\phi|\le C_j\phi L^j\quad(1\le j\le4),\\
      &D^2\phi(N,N)+D^2\phi(T,T)\ge c\phi L^2
               \quad\text{for }N=\nabla\phi/|\nabla\phi|,\quad
                           |T|=1,\ T\perp N .                              \tag{R9}
 \end{split}
\]
The first lower bound follows for bounded $\sum u_i^{-1}$ from the radial component, and for large sum by orthogonality of the $a_i$ and smallness of $\epsilon$. The derivative bounds follow by the product rule. For the second line let $v$ be a unit vector perpendicular to $N,T$. Then
\[
\begin{split}
 \frac{r^2}{\phi}\left(D^2\phi(N,N)+D^2\phi(T,T)\right)
   &=p_*(p_*-2nm)+m^2\left|\sum_i c_i\right|^2-m\sum_i|c_i|^2\\
   &\quad +m\sum_i(c_i\cdot v)^2-2p_*(\omega\cdot v)^2\\
   &\quad -m\epsilon\sum_i u_i^{-1}\big(1+(\omega\cdot v)^2\big).
\end{split}                                                               \tag{R10}
\]
To verify it, differentiate the logarithm. The contribution from the $i$-th linear-minus-radial factor to $r^2D^2\log\phi$ is
$-m c_i c_i^t-m\epsilon u_i^{-1}(I-\omega\omega^t)$, and the radial power contributes $-p_*(I-2\omega\omega^t)$. Add $b_*b_*^t$ and trace over the plane perpendicular to $v$. In (R10), $p_*>2nm$ and $p_*\,\omega\cdot v=m\sum_i c_i\cdot v$, so the second line is nonnegative. The cross terms between different $c_i$ have magnitude at most $3\epsilon/(u_i u_j)$ before the constant multipliers. Since $|c_i|\asymp u_i^{-1}$, $m>1$ and $u_i\le1$, the remaining positive terms dominate $1+\sum u_i^{-2}$ when $\epsilon$ is sufficiently small. This proves (R9).

For smooth cutoffs supported in $\phi>1$, away from zero and away from all other boundaries, impose zero trace on $H$ if that face is present. For the resulting function $f$ we have
\[
           \tau^3\int \phi^3 L^4 |e^{\tau\phi} f|^2\,dX
                   \le C\int |e^{\tau\phi}(\Delta+k^2) f|^2\,dX
                     \qquad(\tau\ge\tau_0).                               \tag{R11}
\]
We supply the calculation. Set $Z=e^{\tau\phi} f$, $S=\Delta+\tau^2|\nabla\phi|^2$, $B=-2\tau\nabla\phi\cdot\nabla-\tau\Delta\phi$, and write $H_\phi=D^2\phi$. The mixed term of $\|SZ+BZ\|^2$ is
\[
 4\tau\int H_\phi(\nabla Z,\nabla\bar Z)
 +4\tau^3\int H_\phi(\nabla\phi,\nabla\phi)|Z|^2
 -\tau\int\Delta^2\phi\,|Z|^2
 -2\tau\int_{\partial}\partial_\nu\phi\,|\partial_\nu Z|^2 .
\]
This is the Euclidean integration of (C4) in [spectrum-point.md](spectrum-point.md). The boundary contribution is nonnegative in the present support. Choose
\[
                 g=H_\phi(N,N)-(c/2)\phi L^2
\]
using the constant in (R9). Then $H_\phi+gI$ dominates $(c/2)\phi L^2$ on directions perpendicular to $N$ and is bounded in norm by $C\phi L^2$. Also $|\Delta g|\le C\phi L^4$ by (R9), $|\nabla^jL|\le C_jL^{j+1}$ for $j=1,2$, and differentiation of the normalized gradient. Replace $H_\phi$ in the gradient term by $H_\phi+gI$ and use
\[
 -\int g|\nabla Z|^2=\Re\int g\bar Z SZ
              -\tau^2\int g|\nabla\phi|^2|Z|^2
              -\tfrac12\int\Delta g\,|Z|^2 .
\]
The cubic term now dominates $c'\tau^3\int\phi^3L^4 |Z|^2$. The mixed term involving $SZ$ costs at most $\frac12\|SZ\|^2+C\tau^2\int\phi^2 L^4 |Z|^2$. The fourth derivative errors cost at most $C\tau\int\phi L^4|Z|^2$. By completing the square with the positive tangential part, the remaining negative gradient cost is at most $C\tau\int \phi L^2|N\cdot\nabla Z|^2$. Using $BZ$ and the first line of (R9), this is bounded by $C\tau^{-1}\|BZ\|^2+C\tau\int \phi L^4|Z|^2$ for $\phi>1$. All these costs and the squared lower-order $k^2$ cost are absorbed by large fixed $\tau$. This proves (R11). The argument also holds for $H^2$ zero-trace functions in these cutoffs by approximation.

## 5. Vanishing and the physical conclusion

In I use (R11) for the homogeneous $V=w-U_A$ in $Q$, in II for $V=U_A-U_B$ on the exposed common sector. In either case it has $L^2$ bound $C e^{-c\rho^{-\gamma}}$ in the radius-$\rho$ neighborhood, by (R7) or (R3). The same holds for its gradient on dyadic annuli in the angular support with decreased exponent. Indeed an enlarged angular support $a_i\cdot\omega>\epsilon/2$ still avoids the other boundary or boundaries, and on $H$ in I the trace is zero. Annular Caccioppoli with an additional angular cutoff costs $O(\rho^{-1})$ in norm.

Choose a fixed outer radial cutoff equal to one near zero, and an inner one excluding $r<\eta$. Multiply by a smooth cutoff of **the weight itself**, zero for $\phi\le 2$ and one for $\phi\ge 3$, extending by zero outside the cone. These give $f$ after multiplication with $V$. In $\phi\ge1$ every $u_i\ge r^{\sigma/m}$ since the other factors are at most one. Thus all derivatives of the cutoffs needed at the inner end have only polynomial costs in $1/r$ and $1/\eta$. Also $\phi\le r^{-\sigma}$. For each fixed $\tau$ the inner cutoff errors vanish as $\eta\downarrow0$ by $\gamma>\sigma$ and the annular exponential estimates. On the remaining derivative supports $\phi\le C_*$, with $C_*$ fixed by the outer radius and the interval $[2,3]$. The weighted source norm there is at most $C e^{C_*\tau}$ by summability of the polynomial factors times the annular decay. This use of the weight cutoff avoids multiplying an uncontrolled angular cutoff cost by an unbounded weight.

The left of (R11), restricted to a small open region where both remaining cutoffs equal one and $\phi>C_*+1$, forces $V=0$ there by letting $\tau$ tend to infinity. Such a region exists along any interior ray of the selected cone with the stated fluid side. In I the tilt still leaves a cone of rays strictly in $Q$. In II it is the smaller cone inside $E$. Ordinary interior unique continuation proves $V=0$ throughout the respective connected component.

In II this already gives equality at the end and hence equality of the columns. In I it gives $w=U_A$ throughout the connected difference room. Thus $U_A$ has zero trace on $\Sigma$ by the eigenfunction condition. Each point of $\Sigma$ is in $G_A$, so the trace is that of an actual interior solution there. On $S_A=\partial A\cap G_B$ the same field has the physical zero trace. Consequently its restriction to $E$ solves the homogeneous exterior Dirichlet *total-field* problem for the outer envelope $O$, with the prescribed incident $p$ and the outgoing correction inherited from $A$. The envelope is Lipschitz and $R$-invariant. By uniqueness and invariance of $p$, this restricted total is $R$-even. On $E$, $U_B=U_A\circ R$ by covariance of the original own-exterior solution. The columns therefore agree. Equivalently the room pressure equality on the whole of $H$ is now exact, since $w=U_A$ in the room up to its smooth open face. No field was patched by hand in an inaccessible component.

Conversely an actual match gives $U_A=U_B$ on $E$, hence the same jets at every exposed seam point by limits. The restriction of $U_A$ to $Q$ has zero trace on its entire Lipschitz boundary, belongs to $\mathcal E_Q$ and gives (R2). This proves the two tests. For the smooth conormal version of I, the Taylor series of $w-U_A$ at $P$ has zero trace and zero normal data on $H$ formally. In graph coordinates its Helmholtz equation recursively forces every coefficient to vanish, giving (R2). The normal here points from $A$ into $Q$, so reversing the chosen room normal without changing the sign of its derivative would be incorrect.

Finally $\mathcal E_Q$ is finite dimensional by compactness of $H^1_0(Q)$ in $L^2(Q)$. The subsets for which $\|w-U_A\|_{L^2(Q\cap B_r)}=O(r^N)$ at a specified order are affine subspaces if nonempty, since the corresponding growth bound is a vector-space condition on the difference. These subspaces are nested. If every order is attained, dimension stabilizes at its minimum and all subsequent subspaces coincide. Thus one member attains (R2). This use of finite dimensionality is **after** the one-point propagation proof, not a replacement for it.

## 6. Scope and tests of the thresholds

* A single compatible Taylor family, numerical smallness, survival of several angular orders, or a sequence of different rooms tuned to higher orders does not imply (R2) in one room. The bidirectional implications make no common quantitative assertion about such a sequence. Conversely a genuine singular corner mode is not rejected for lack of an assumed smooth expansion. The norm test itself applies to it.
* The power thresholds in the angular argument reflect the available boundaries. As a check, on a straight quadrant $0<\arg Z<\pi/2$, $Z=x+i y$, the harmonic function $\Im\exp(-Z^{-\delta})$ for $0<\delta<1$ is zero on $y=0$ and flat uniformly at the corner with $O(e^{-c |Z|^{-\delta}})$, while nonzero inside. For $0<\delta<2$, dropping this boundary condition, $\exp[-e^{i\delta\pi/4} Z^{-\delta}]$ has the corresponding uniform bound in that quadrant. Multiplying either by $e^{iks}$ in the third straight coordinate gives a genuine local Helmholtz solution. Thus the homogeneous local vanishing step cannot on its own use arbitrary smaller power exponents. These are not physical incident-plus-outgoing counterexamples and do not address the equality endpoints $\gamma=1$ or $2$.
* Literal equality of jets in II can be checked using the real own solutions, with all hidden fluids kept separate. For I the only incident is $p$ through its own solution $U_A$, and the final step uses $R$-invariance of that exact $p$. A mixed incident can supply a genuine room eigenfunction but its matching jets do not supply the jet of $U_A$ for this plane. Neither proof permits replacement by approximating the plane on finitely many modes.
* The cap estimates are pointwise assumptions on the two material graphs. A solution of a shape equation with uncontrolled flat perturbations of a reference surface might not satisfy them. We do not infer analyticity through an arbitrary smooth intersection. The result is different from [log-wedge.md](log-wedge.md), where an analytic reentrant corner and a *single inner-envelope* field with Peano jets are used. Here I compares a true own field and an actual energy-space eigenfunction on a right-angle room, and II compares the two true own fields directly.

## 7. Extension to every transverse angle

The following version is useful without assuming orthogonality. Let $\theta_Q\in(0,\pi)$ be the opening of the tangent **difference room** in its normal section at $P$, and $\theta_E=\pi-\theta_Q$ the opening of the common fluid there. In I and II, respectively, the exact same conclusions hold under (R1) with
\[
        \boxed{\quad
          \gamma>\max(1,\pi/(2\theta_Q))\quad\text{in I},\qquad
          \gamma>\pi/\theta_E\quad\text{in II}.
                 \quad}                                                     \tag{R12}
\]
For II the sector must be exposed as before. This includes arbitrary legal pairs for that implication. For I the connected-room and envelope assumptions remain as in §1. The exponents are sufficient, with no conclusion about equality in either threshold. We prove both changes needed for (R12).

### 7.1. The initial corner estimate at an arbitrary opening smaller than $\pi$

The pointwise caps and the estimate (R4) only used transversality. Work in the tangent wedge $K$ of $Q$ with its actual opening $\theta_Q$. There is a smooth chart from the true corner to this wedge with derivative the identity at the point. Use the two signed defining distances and the arclength-direction linear coordinate, and compose with the inverse of the corresponding linear map at zero. The two normals at the point are linearly independent. The trace lifting in §3 can still use the signed defining coordinates. In the $K$ chart the transformed equation has principal matrix arbitrarily close to the identity on a sufficiently small neighborhood.

For the shifted Laplacian estimate in §3 the same $H^2$ inverse bound holds on $K$ by convexity. Here are details. Write $K=\{X\cdot n_i>0,\ i=1,2\}$ for the two inward unit normals. Exhaust by smooth bounded strictly convex subdomains, for example large sublevels in $K$ of $|X|^2+1/(X\cdot n_1)+1/(X\cdot n_2)$. For the zero Dirichlet solution of $(\Delta-\Lambda)f=g$ on such a subdomain,
\[
       \int (|\Delta f|^2-|D^2 f|^2)
                     =\int_{\partial}\mathcal H\,|\partial_\nu f|^2\ge0
\]
with $\mathcal H$ the sum of outward principal curvatures in the positive convex convention. The identity follows by integrating the divergence of $\Delta f\,\nabla\bar f-D^2 f\,\nabla\bar f$ and using the zero trace. Use smooth data first, with smooth-side regularity by flattening and the tangential derivative argument of [spectrum-germ.md](spectrum-germ.md), §3. Also $\|g\|^2=\|\Delta f\|^2+2\Lambda\|Df\|^2+\Lambda^2\|f\|^2$. Approximation and weak compactness under exhaustion give the same bound on $K$. Use zero extensions for $H^1_0$ and the uniform bounds for the second derivatives on each interior compact subdomain, then exhaust for the global $L^2$ bound on $D^2 f$. The weak limit solves the equation by compact test functions and is unique by the shifted energy. This proves the shifted inverse estimate used for the small principal perturbation in §3.

For the integrations with zero traces one may avoid reflection at a nonright angle. In the straight wedge let $\rho$ be distance to its edge and $\vartheta$ the transverse angle. For a compactly localized $H^2$ function $f$ with zero traces on both faces one has
\[
              \int_K \left(\frac{|\nabla f|^2}{\rho^2}
                 +\frac{|f|^2}{\rho^4}\right)\,dX\ \le C\int_K|D^2 f|^2\,dX .
\]
Indeed on each angular interval at fixed positive $\rho$ and edge coordinate, the gradient vector in Cartesian components lies at the two endpoints in the two distinct normal lines. The one-dimensional Poincaré bound of its norm by the norm of its derivative holds because the only constant vector in both lines is zero. This follows also by subtracting the angular mean and bounding its distances to the two lines by the derivative norm. The angular derivative of the gradient is bounded by $\rho|D^2 f|$. Then use the scalar zero-endpoint Poincaré inequality on $f$. These statements hold for almost every section by trace and slicing away from the edge. Cutting off at $\rho<\eta$ now costs $o(1)$ in $H^2$ by the displayed integrability. Approximate away from the edge on smooth face charts. This justifies the same tilted estimate with the inner bisector and all conclusions through (R7).

### 7.2. An angular harmonic function gives the aperture exponent

For II put $\vartheta_0=\theta_E$ and for I with $\theta_Q<\pi/2$ put $\vartheta_0=2\theta_Q$. In the latter case we double the **angle in the weight only**, never a physical solution. Thus $0<\vartheta_0\le\pi$. Put
\[
      \alpha=\pi/\vartheta_0,\qquad
      \alpha<\sigma<\gamma,\quad 1<m<\sigma/\alpha,\quad
      p_*=\sigma+\alpha m .
\]
Let $P_\perp$ denote projection onto the real two-dimensional normal plane. In II take the positive first coordinate of this plane along the bisector of the common sector. In I take it along the tangent ray of $H$ into the room, and the second coordinate along the normal from $H$ into the room. In polar coordinates $Y=(\rho,\vartheta)$ of this plane put
\[
 \mathcal U(Y)=\rho^\alpha\cos(\alpha\vartheta)
              \quad (|\vartheta|<\vartheta_0/2).
\]
This is a positive harmonic function on the indicated open sector. For a fixed unit vector $d_0$ strictly inside the original sector choose the bisector in II, and an angle strictly between $0$ and $\theta_Q$ in I. With $\epsilon>0$ small use
\[
      Y=P_\perp X-\epsilon r d_0,\qquad
                         \phi=r^{-p_*}\mathcal U(Y)^m                      \tag{R13}
\]
on the support where $Y$ lies in the indicated sector. In II both physical faces are avoided by a margin proportional to $r$, since translating the cone by $\epsilon r d_0$ increases the defining positive linear heights. In I only the $\Sigma$ face must be avoided, and its corresponding positive height also increases. On $H$ the second component of $Y/r$ is $-\epsilon(d_0)_2+O(r)<0$. The direction of $\nabla_Y\mathcal U$ makes angle $-(\alpha-1)\vartheta$ with the positive first coordinate axis. Thus its second component is at least a fixed positive fraction, depending on $\epsilon$ and the angle, of its length there. Indeed $\alpha>1$ in this case, the angle $\vartheta$ on this face is negative and bounded away from zero, and $(\alpha-1)|\vartheta|<\pi/2$. The outward normal of $H$ is minus the second coordinate direction up to $O(r)$. Terms from differentiating $r$ in the shift and the radial power cost only $O(r)$ relatively because $\omega\cdot\nu=O(r)$ there. Hence $\partial_\nu\phi\le0$. For I with $\theta_Q\ge\pi/2$ retain the one-factor weight (R8), now with $X_1$ along the inward normal of $H$ and $X_2$ along its tangent ray into the room. The $\Sigma$ ray has nonpositive $X_2$ component so is still avoided. This covers the remaining case with $\gamma>1$.

We verify the crucial estimate (R9) for (R13). At $Y_*=P_\perp\omega-\epsilon d_0$ put $g=\nabla\log\mathcal U(Y_*)$, $G=D^2\log\mathcal U(Y_*)$, extended by zero in the edge direction. Directly
\[
    |g|=\frac{\alpha}{|Y_*|\cos(\alpha\vartheta)},\qquad
    \operatorname{tr}G=-|g|^2,\qquad
    -G\ge\alpha^{-1}g\otimes g .                                           \tag{R14}
\]
The last inequality is concavity of $\mathcal U^{1/\alpha}=\rho f(\vartheta)$ on the sector. Its radial Hessian row is zero and $f''+f=(1-\alpha)\sec^2(\alpha\vartheta) f\le0$ for $f=\cos(\alpha\vartheta)^{1/\alpha}$. The trace uses harmonicity. The derivatives of $\log\mathcal U$ of each positive fixed order $j$ are bounded by $C_j |g|^j$ by the polar expression.

Set $\widetilde g=r\nabla_X\log\mathcal U(Y)$ and $\widetilde G=r^2D_X^2\log\mathcal U(Y)$. The chain rule gives
\[
 \begin{split}
     \widetilde g&=(I-\epsilon\omega d_0^t)g,\qquad
                                \widetilde g\cdot\omega=\alpha,\\
     \widetilde G&=(I-\epsilon\omega d_0^t)G(I-\epsilon d_0\omega^t)
                 -\epsilon(d_0\cdot g)(I-\omega\omega^t).
 \end{split}
\]
The omitted orthogonal projections act as identity on the transverse $g,G$. Thus $\operatorname{tr}\widetilde G=-|\widetilde g|^2+O(\epsilon)|\widetilde g|^2$ and
$-\widetilde G(v,v)\ge\alpha^{-1}(\widetilde g\cdot v)^2-C\epsilon|\widetilde g|^2$ for unit $v$. These estimates are uniform up to the angular edges because $|g|\ge c>0$. Take $L=r^{-1}(1+|g|)$. As in §4, $r\nabla\log\phi=m\widetilde g-p_*\omega$ has nonzero radial component $-\sigma$, and for large $|g|$ its norm is comparable to $|g|$. All derivative upper bounds of (R9) and $|\nabla^j L|\le C_j L^{j+1}$ for $j=1,2$ follow from (R14) and the chain rule.

For $v$ normal to the span of $N,T$ in (R9), the logarithmic Hessian trace now gives
\[
\begin{split}
 \frac{r^2}{\phi}\big(D^2\phi(N,N)+D^2\phi(T,T)\big)
   &\ge p_*(p_*-2\alpha m)
       +(m(m-1)-C\epsilon)|\widetilde g|^2\\
   &\quad+(m/\alpha)(\widetilde g\cdot v)^2-2p_*(\omega\cdot v)^2 .
\end{split}
\]
Indeed this is the trace of the rank-one square of $m\widetilde g-p_*\omega$ plus $m\widetilde G-p_*(I-2\omega\omega^t)$ on that plane. Since $p_*>2\alpha m$ and $p_*\,\omega\cdot v=m\widetilde g\cdot v$, the last line is nonnegative. The first gives the required strict bound for small $\epsilon$. Finally on $\phi\ge1$ one has $\mathcal U(Y_*)\ge r^{\sigma/m}$ and $|g|=\alpha |Y_*|^{\alpha-1}/\mathcal U(Y_*)\le C r^{-\sigma/m}$. The cutoff derivatives have polynomial costs as required in §5, and $\phi\le C r^{-\sigma}$. Applying (R11) and §5 proves (R12).

For the angular thresholds in II and in the acute-room part of I one can check the power on straight sectors just as in §6. Center the argument of $Z$ at the bisector in II or the $H$ ray in I, and use $\exp(-Z^{-\delta})$ in II or its imaginary part in I, with $\delta<\pi/\vartheta_0$. The required exponential bound is uniform and the imaginary part vanishes on the real $H$ ray. This tests the homogeneous local uniqueness step only.

## 8. A finite-order consequence independent of the Peano constants

The argument also gives a quantitative cost at the *actual* prescribed plane. Use the threshold $\alpha_*$ in (R12) for the chosen case and fix
\[
            \alpha_*<\sigma<\gamma,\qquad \lambda=1-\sigma/\gamma>0 .
\]
In I replace (R2) by a single order $N$ with arbitrary constant and arbitrary small neighborhood, and put $M=1+\|w\|_{H^1(Q)}$. In II suppose the actual jets agree in all degrees $<N$, and put $M=1$. There exists a fixed interior ball $K_0$ of the appropriate sector, independent of $N$ and the order-approximation constant, such that
\[
  \|V\|_{L^2(K_0)}\le C M e^{-c N^\lambda},\qquad
  V=\begin{cases} w-U_A & \text{in I},\\ U_A-U_B&\text{in II}.\end{cases}     \tag{R15}
\]
For the actual columns this gives
\[
       \|F_A-F_B\|_{L^\infty(S^2)}
             \le
       \begin{cases}
          C M N^{-b_0} &\text{in I on the two templates},\\
          C e^{-c N^\lambda} &\text{in II},
       \end{cases}
                 \qquad b_0>0 .                                           \tag{R16}
\]
The constants depend on the geometry, fixed-angle charts, cap bounds, true field bounds and the continuation paths specified below. They are not asserted to be uniform for arbitrary varying shapes. In particular the first estimate is not a way to certify a zero from a small finite residual. We give the proof to distinguish (R15) from a bound involving the uncontrolled constant in a Peano hypothesis.

### 8.1. Uniform truncation of the cap and power arguments

For II the cap difference has zero limiting coefficients through degree $N-1$. The proof in §2 of the zero-coefficient estimate needs only the first $\lfloor\epsilon n_j\rfloor$ terms at scale $j$. Hence (R3) holds for
\[
                     r\ge A_0 N^{-1/\gamma}
\]
inside the small chart, with constants independent of $N$, choosing $A_0$ large. In what follows annular enlargements by a fixed factor are allowed by increasing $A_0$.

For I the trace interpolation in §2 shows that the Taylor series of $U_A$ on the $B$ graph is zero through degree at least $\lfloor N/4\rfloor$ for large $N$. Indeed the squared $L^2$ trace is $O(r^{N-1})$, while a nonzero homogeneous term of degree $l$ gives a lower bound proportional to $r^{2l+2}$ on a subcone. The constant here may depend on the particular order assumption. It is used only to deduce vanishing of the coefficients.

We spell out a consequence of the cap estimates to recover (R6) with uniform constants for powers up to a fixed fraction of $N$. Write $g=U_A|_\Sigma$ as a real-parameter graph trace. As in §2 its analytic approximants $g_j$ are uniformly bounded on balls of size $a r_j$, differ successively by $C e^{-c n_j}$ on smaller balls, and approximate $g$ on the exposed real part with that same type of error. If their limiting coefficients are zero through degree $D-1$, then for $1\le m\le D$,
\[
                      |g|\le C(C r m^{1/\gamma})^m                         \tag{R17}
\]
in the real exposed chart. To check it, take the largest $j$ with $r$ in the prescribed smaller ball at scale $j$, using equivalence of graph and ambient radii. By telescoping and Cauchy all real directional derivatives of order $m$ of $g_j$, divided by $m!$, on that smaller ball are bounded by
\[
             C^{m+1}\left(1+\sum_{l} e^{-c n_l}r_l^{-m}\right)
                        \le C'^{\,m+1}m^{m/\gamma}.
\]
This uses the terms through scale $j$ in the telescoping sum; the full positive majorant is convenient. For any fixed $m$, passing to the limit of derivatives at zero therefore gives the corresponding Taylor limits. More directly, to estimate the lower Taylor terms of $g_j$ at the evaluation point use their zero limits and telescope from $j$ to infinity. Their total is $O(e^{-c' n_j})$ provided $m\le\epsilon n_j$, by the same ratio estimate as in §2. This exponential and the real error are bounded by $C(C r m^{1/\gamma})^m$ by maximizing $r^{-m}e^{-c''r^{-\gamma}}$. Taylor's theorem gives (R17). For $m>\epsilon n_j$ the same inequality follows by increasing $C$ since $r m^{1/\gamma}$ is bounded below. No high-order derivative bound on the genuine trace was used.

The first and second derivatives of the trace in the coordinates of §3 satisfy (R17) for $3m\le D$, with adjusted constants. Use the estimate at order $3m$ on a coordinate disk of size comparable to $r$ and a one-sided difference stencil of step $(C' r m^{1/\gamma})^m$. For $r m^{1/\gamma}$ below a sufficiently small fixed number and $m$ large this step is less than the disk margin, since $m^{1/\gamma} 2^{-m}$ is small. The difference estimate with a bounded third derivative gives the stated bound. Outside that range use bounded derivatives, and bounded small $m$ can be handled by reducing the step by a fixed factor. For the order argument it suffices to take large $m$. The lift $L$ and $(\Delta+k^2)W$ in §3 thus have these power bounds as well. Here $W=V-L$.

Now use the tilted estimate for powers $m\le c_0 N$ with sufficiently small fixed $c_0$. The inner cutoff is removed at each such fixed power by (R2) at order $N$ and Caccioppoli. For clarity, the lift has $L^2$ norm $O_m(r^{2m+3/2})$ on these small balls by (R17) at order $2m$, choosing $c_0$ smaller if necessary. For $W$ use this and the bound on $V$ at order $N$, while its source is $O_m(r^m)$. Thus the weighted inner cutoff costs tend to zero for that power. The source integral in (C3) is bounded by $C^{2m+2}m^{2m/\gamma}$ by inserting (R17) at order $m$ and integrating $r^5\,dr/r$. The outer cutoff costs at most $C^{2m+2}M^2$. Hence (R6) holds with the additional factor $M$ on its right for every sufficiently large power up to $c_0 N$. Using also (R17) on the lift and optimizing $m$ proves (R7) with the factor $M$ for $\rho\ge A_0N^{-1/\gamma}$ in the chart, with a sufficiently large fixed $A_0$.

### 8.2. The angular weight with a finite inner cutoff

In (R11) now keep the inner cutoff at $\eta=2A_0N^{-1/\gamma}$ and take $\tau=a_0 N^\lambda$, $a_0>0$ sufficiently small. The inner errors cost at most a fixed polynomial in $N$ times
\[
                C M\exp(C a_0 N^\lambda \eta^{-\sigma}
                                      -c\eta^{-\gamma}).
\]
This is $O(M e^{-c' N})$ by the choice of $\lambda$ and $a_0$. The other errors are at most $CM e^{C_*\tau}$ just as in §5. On a fixed interior ball where $\phi>C_*+1$ and the cutoffs equal one, (R11) yields (R15). This use of the order assumption has lost no constant from its radius of validity. Bounded small values of $N$ can be included by adjusting $C$.

### 8.3. From the interior ball to physical FF4

We include the geometry of the continuation cost. For the homogeneous field on three concentric balls of radii $s,2s,4s$ with bounded largest radius one has
\[
         \|V\|_{L^2(B_{2s})}\le C
           \|V\|_{L^2(B_s)}^\vartheta
           \|V\|_{L^2(B_{4s})}^{1-\vartheta},\qquad 0<\vartheta<1 ,
\]
with constants uniform in $s$. Indeed lift by $e^{k t}$ to four-dimensional harmonic functions. The squared $L^2$ norms on concentric four-balls are log convex in the log radius by the orthogonal homogeneous harmonic expansion. Use radii $s,3s,4s$, bounding the inner and outer lifted norms from above by $C s^{1/2}$ times their three-dimensional counterparts and the middle one from below by $c s^{1/2}$ times the radius-$2s$ norm. This proves the inequality for complex fields. Along a chain with the next ball contained in the doubled current ball and each quadrupled ball in the physical domain, (R15) thus gives a bound $C M\exp(-c\vartheta^l N^\lambda)$ on the next ball after $l$ steps, using a uniform bound $CM$ on all quadrupled balls. The multiplicative constants stay bounded by the geometric sum of exponents.

In II use finitely many such chains within $E$ from $K_0$ to cover a fixed shell enclosing both obstacles. This is possible by connectedness of the unbounded component, compactness of the target shell and positive clearances of finitely many paths. The requisite $L^2$ bounds are those of the two actual totals on the fixed compact paths and shell. Interior estimates give the same exponential scale for the value and first derivatives on the middle sphere. The difference is outgoing since the given incident planes cancel. The sphere Green representation yields the second bound of (R16), uniformly in observation direction.

For I the chains are in $Q$. Each boundary point $Y$ of this fixed Lipschitz room has an interior approach $Y_t$ at distance $t$ from $Y$ with a whole ball of radius $c t$ in $Q$. It is possible to get there with at most $C_1+C_2\log(1/t)$ steps, $0<t<t_0$. Indeed take finitely many smaller Lipschitz graph charts with a common positive thickness. Move upward along a graph vertical direction in each chart, using balls of radius $c t$ with their quadruples inside the chart on the correct side. Reducing the height by a fixed factor sufficiently close to one gives the required overlaps. The top points of this construction range over compact inner sets reachable by finitely many fixed chains from $K_0$, since $Q$ is connected. Consequently on $B_{c t}(Y_t)$ the bound is
\[
                 \|V\|_{L^2}\le C M \exp(-c_1 t^{b_1}N^\lambda)
\]
for some $b_1>0$.

On the whole fixed room $\|w\|_{H^2(Q)}\le C M$ by the local argument of §7.1 with finitely many edge charts, the smooth face estimates and the eigenfunction equation. The same bound for $V$ uses also the true own-exterior smoothness of $U_A$. In particular $V$ is Hölder continuous on the closed room with exponent $1/2$ and bound $C M$ by the three-dimensional Sobolev estimate. One may work in the smooth quadrant charts, extending $H^2$ functions separately across each coordinate plane by $3f(-x)-2f(-2x)$ on the missing side to preserve the value and first derivative. Thus on $\Sigma$
\[
    |U_A(Y)|=|V(Y)|
       \le CM\big(t^{1/2}+t^{-3/2}e^{-c_1 t^{b_1}N^\lambda}\big).
\]
Take $t=N^{-\lambda/(2b_1)}$ for large $N$ to get $CM N^{-b_2}$ for some $b_2>0$.

The trace $g$ of $U_A$ on $\partial O$ equals this small quantity in modulus on $\Sigma$ and is zero on $S_A$. It is continuous across the rim and has bounded $H^1$ norm on the Lipschitz boundary, by the two smooth restrictions with matching values and the bounded first derivatives of the true total on the fixed compact region. Hence $\|g\|_{H^{1/2}(\partial O)}\le C M N^{-b_2/2}$ by interpolation in Lipschitz charts, or by splitting the difference seminorm at the ratio of the $L^2$ and $H^1$ bounds. The outgoing field $U_A-U_A\circ R$ in $E$ has trace $g-g\circ R$ and far field $F_A-F_B$ by covariance.

For completeness the fixed outgoing trace-to-far-field bound used here follows from exterior uniqueness. Enclose $O$ in a ball, and measure the $H^1$ norm of an outgoing solution on the exterior truncated at a strictly larger radius. If no bound by the $H^{1/2}$ trace existed, normalize that norm to one with traces tending to zero. Weak $H^1$ and strong $L^2$ compactness on the bounded Lipschitz truncation yield a limit with zero trace. On an intermediate surrounding sphere interior estimates give convergence of values and first derivatives, so the outgoing Green representation gives an outgoing limit and smooth convergence near the outer truncation sphere. Exterior uniqueness makes the limit zero. The $H^1$ norms near the obstacle now tend to zero as well. Subtract $H^1$ lifts of the small traces with norms tending to zero and test the equation with the resulting zero-trace difference times a squared cutoff equal to one near the obstacle. The gradient bound follows by Cauchy and the strong $L^2$ convergence. Such lifts are available on Lipschitz graph charts by flattening, using the half-space Fourier multiplier $\exp[-x_n(1+|\xi|^2)^{1/2}]$ for extension and a partition of unity. The resulting contradiction proves the fixed $H^1$ estimate. Interior estimates on the intermediate sphere and its outgoing representation then bound the FF4 supremum by that same trace norm. This proves (R16) in I.

For a varying family, (R15) uses the uniformity of the local graph bounds, radii, cap bounds, corner charts, angular margins and finitely many true-field norms used in the trace and cutoff estimates. For (R16) one additionally needs the stated chain parameters and compact field bounds, the room boundary and regularity constants in I and its outer-envelope outgoing trace estimate. None of these are supplied for an arbitrary degenerating design. In particular the exponents are not uniform as a tested corner opening approaches a threshold in (R12).

### 8.4. Absorbing the room norm for large $N$

On a fixed room one can remove $M$ in both estimates of I for sufficiently large $N$. The restriction of $\mathcal E_Q$ to $K_0$ is injective by interior unique continuation. Thus on this space $\|w\|_{H^1(Q)}\le C_Q\|w\|_{L^2(K_0)}$ by finite dimensionality. Use (R15) and the fixed $L^2$ norm of $U_A$ on $K_0$ to get
\[
       M\le 1+C_Q\|U_A\|_{L^2(K_0)}+C_Q C M e^{-cN^\lambda}.
\]
Absorb the last term when its coefficient is less than $1/2$. The relevant family constant would be the uniform interior observability bound $C_Q$, not merely an eigenvalue multiplicity or a spectral gap.
