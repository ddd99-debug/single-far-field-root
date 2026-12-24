# Buried-wall comparison under force and independently optimized phase tests

**Scope.** Use the notation of statement.md, point.md and transport.md. This establishes an obstruction to deriving a contradiction by comparing the two sides of a chamber. It does not establish that an envelope trial passing all the tests exists. Work with arbitrary complex chamber modes smooth up to their closed chambers; this includes every physical candidate. The same computations with only energy regularity require the edge cutoffs in radiation.md. No identity of the two hidden fields is used.

## 1. Transfer of the calibrated quantities

Fix one label $j$ at a time, put $Q=Q_j$ and $e=e_j$. The new full-wall density $q$ on $\Gamma_j$ is $r$ on $\Sigma_j$ and $\partial_{\nu_j}e$ on $\Lambda_j=\Gamma_j\cap\Omega$. In the notation below $D$ is either $\Omega$ with density $r$ or $j$ with density $q$. Normals point out of $D$. On the exposed and buried parts of $\partial Q$ the chamber normal derivatives are respectively $r$ and $-q$. Omit sets of surface measure zero. All integrations are summed over components. Write $w=e-p$ in $Q$. With the positive outgoing kernel,
\[
 S^+_{\partial\Omega} r-S^+_{\Gamma_j}q=\widetilde e
\]
by the distributional Helmholtz equation for zero extension and outgoing uniqueness. In particular the far-field density $F=-\widehat{r\,dS}(k\omega)$, $M$, and $d\pi$ are unchanged. Also
\[
 \int_{\partial\Omega}n|r|^2=\int_{\Gamma_j}\nu_j|q|^2,\qquad
 H_{\Omega,o}-H_{j,o}=2k^2\int_Q |e|^2 .
\]
Indeed integrate the real translation and dilation stresses of $e$ in $Q$; the dilation divergence is $-|\nabla e|^2+3k^2|e|^2$ and the Dirichlet energy equality applies. Thus the **vector defect** of (F) is invariant even without force calibration. On imposing (F), its strictly negative projection is carried by both walls with exactly the same value. The optical balance $\int f_D=\int d\pi$ also transfers, since $\int f_D=-\Im M_D$.

## 2. Independent optimization strengthens the comparison in the wrong direction

Assume optical balance. Fix a common center $o$ off the walls, and use the phase classes of transport.md on the respective closed exteriors. Define
\[
 I_D(\psi)=B_{D,o}-2k\left[\int_{\partial D}(R-\psi)f_D+\int b\,d\pi\right],
 \qquad
 T_D=\inf_\psi I_D(\psi)-\operatorname{cap}(\bar D).
\]
This is the slack in (T), with the **infimum** because the transport benefit is subtracted. $I_D$ can be evaluated even for nonphysical densities.

For every phase allowed on $\overline{G_j}$ its restriction to $\bar E$ is allowed; distances can only increase, and the asymptotic intercept $b$ is identical. Then
\[
 I_j(\psi)-I_\Omega(\psi|_{\bar E})
 = \int_Q \bigl(|\nabla w|^2+k^2|w|^2-2k\nabla\psi\cdot J_w\bigr)
 \ge \int_Q |\nabla |w||^2 .                                      \tag{1}
\]
In detail, the multiplier
$2\Re\{(X\cdot\nabla\bar w+(1+ikR)\bar w)\nabla w\}-X(|\nabla w|^2-k^2|w|^2)$
has divergence $|\nabla w|^2+k^2|w|^2-2kY\cdot J_w$. Since $w=-p$ on both face sets, the outward boundary integral in $Q$ equals $B_{j,o}-B_{\Omega,o}$ by the face formula in radiation.md (outer face contributes the negative of the corresponding $B$ surface integrand). There is no pole mass for this bounded multiplier. Next
\[
 \int_{\partial\Omega}(R-\psi)f_\Omega-
 \int_{\Gamma_j}(R-\psi)f_j
 =\int_Q(Y-\nabla\psi)\cdot J_w
\]
by conservation; common faces cancel. These signs give (1). The modulus bound uses $|\nabla\psi|\le1$, as in transport.md.

Taking the infimum on the smaller body's phase class, without requiring that the optimizer on $\bar E$ extend, yields
\[
 T_j\ \ge\ T_\Omega+\operatorname{cap}(\bar\Omega)-\operatorname{cap}(\bar j)
                 +\int_Q|\nabla |e-p||^2 .                       \tag{2}
\]
The capacity difference is nonnegative by extending the envelope equilibrium potential by one into $Q$. It is strictly positive when $Q$ is nonempty: equality would make that extension a minimizer in $G_j$, hence harmonic there, equal to one on an open set and thus on the connected exterior, contrary to $L^6$. Existence follows by the Dirichlet principle in the homogeneous energy space after fixing the value one inside the bounded set (closed convex constraint in $\dot H^1(\mathbb R^3)\hookrightarrow L^6$). The empty chamber gives no strict comparison.

In particular, if an envelope trial passes (T), the transferred trial passes the independently optimized (T) on each own wall and also passes (S) there. Adding any multiple of the force defect does not change (2). None of these implications assumes $S^+_{\partial\Omega}r=p$ in $\Omega$.

For clarity, the support estimate in transport.md is exact **for its prescribed trace** $a=d\cdot X$. Indeed in direction $\omega\ne d$ a support point $\xi$ of $\bar D$ for $\omega-d$ admits an unobstructed ray along $\omega$ since $(\omega-d)\cdot\omega>0$. More directly the segment from $\xi$ to $o+t\omega$ lies strictly in the outer half-space after its initial point for all large $t$. For $\omega=d$ choose any support point for $d$. Thus the maximal extension has $b_a(\omega)=-h_{\bar D-o}(\omega-d)$ by the Euclidean lower bound and these straight paths. Its value $I_D-\operatorname{cap}(\bar D)$ is exactly the slack in (S), and dominates $T_D$. This does not imply it minimizes $I_D$ among other traces.

## 3. What the point test transfers, including the pole correction

Exclude centers on either wall. Put
\[
 D_D^\#=2\Re L^\#_{D,o}-H^\#_{D,o}-2k^2\int_D(1-c^2)/R,
 \qquad V_D=D_D^\#-4\pi\mathbf1_D(o).
\]
Using the vector field in point.md on $w$ in $Q$ gives
\[
 V_j-V_\Omega
 =2\int_Q |(I-Y\otimes Y)\nabla w|^2/R
   +4\pi\mathbf1_Q(o)|w(o)|^2 .                                \tag{3}
\]
Indeed the signed wall flux on the chamber is $V_j-V_\Omega$, since the integration of $-\partial_n(1/R)$ on a domain boundary contributes $+4\pi$ inside that domain and the surface expression for $V$ is minus the flux. If the pole lies in $Q$, the excision flux toward the pole is $-4\pi|w(o)|^2$; move it to the other side. Integrable terms need no principal value.

* For $o\in j$, both (P) slacks are the $V$'s. For $o\in E$, subtract $4\pi|S^+r(o)|^2$ on the envelope and $4\pi|S^+q(o)|^2$ on the own exterior. They are equal by zero extension. In both cases the transferred slack cannot decrease.
* For $o\in Q$, the physically predicted scattered value on the own exterior is $w(o)$. Subtracting its point cost on that wall again leaves exactly the nonnegative angular energy in (3). But the **trial layer** there need not predict this value. Write $\delta=S^+_{\partial\Omega}r(o)-p(o)$. Then $S^+_{\Gamma_j}q(o)=\delta-w(o)$. If the literal layer cost in (P-out) is subtracted, the change relative to the envelope (P) slack is instead
\[
 2\int_Q |(I-Y\otimes Y)\nabla w|^2/R+
 4\pi\bigl(2\Re(\bar w(o)\delta)-|\delta|^2\bigr).
\]
No sign is asserted for the displayed correction on trial states. It vanishes for a match, but discarding it for arbitrary trials would assume a missing reproduction property.

Thus phase reoptimization, force calibration and physical pole accounting all preserve the forward implication from the envelope to the buried tests. The missing step is an independent **upper** bound against the envelope slack, or a genuine trial-layer obstruction in the last correction. The force identity and the transfer calculation do not supply one. The argument uses a single density on all exposed faces assembled from chamber modes. A separated common reflector has an extra wall density not supplied by this assembly. For a mixed incident field the residual after subtracting $p$ need not be outgoing, so the pure exterior phase and momentum equalities cannot be imposed, even though the bounded chamber bookkeeping remains valid.

