# NIB29. Obstruction to regular inverse occupation at low neighbors

Use $P_{\sigma,m}(z)=z f_{\sigma,m}(z)^2$ from NOR26-analytic, holomorphic of norm at most 1 and vanishing at zero. The argument uses only these properties of the tests. For a true low edge NDT28-phase and NOR26-analytic require, outside exceptions in their stated sampling, some sign with the two values of $P_\sigma$ nearly opposite and nearly unimodular. This is a phase statement about the two actual endpoint coordinates. We quantify why a proper inverse collection over the *small terminal projection*, even with many sheets and positive partial participation, cannot give these neighbors. We use a separate hypothesis on the sampling when applying the obstruction.

Let $y=\Phi_m(\zeta)$ at a harmonic contact, $\zeta$ uniform on the unit circle, and $|y|\le\ell_m$. Consider any joint subprobability of $(\zeta,z)$ with $|z|\le1$ satisfying the following bound, or the bound after discarding an error of total probability $\epsilon_m$. For almost every $\zeta$ the submeasure of $z$ relative to $d\arg\zeta/(2\pi)$ is dominated by
\[
                 C_m\frac1{D}\sum_{i=1}^D\delta_{z_i(y)},           \tag{1}
\]
where $D$ is arbitrary and the $z_i$ are a finite holomorphic correspondence with values in the closed disk on some connected domain containing the relevant $y$. Branching is allowed, and one counts all sheets with multiplicities, without a global enumeration. For $P_\sigma$ on the boundary use its radial values where defined. The $z_i$ take values in the open disk except possibly for constant sheets. Constant boundary sheets may be assigned any fixed values of $P_\sigma$ in the closed disk. Assume a Harnack constant $H_m$ from some reference point $y_0$ to all the relevant $y$, meaning $h(y)\le H_m h(y_0)$ for every positive harmonic function on that domain. Then for $0<q<1/10$ the probability of
\[
       |P_\sigma(\zeta)|\ge1-q,\qquad
       |P_\sigma(\zeta)+P_\sigma(z)|\le q
                            \quad\text{for some }\sigma             \tag{2}
\]
is at most
\[
                  \epsilon_m+C\,q\,C_m H_m .                       \tag{3}
\]
A domain containing a fixed disk about zero allows $H_m\le2$ with $y_0=0$ for large $m$. The result still applies on this disk with the center deleted if the correspondence is proper of finite degree just on the punctured disk. Bounded harmonic traces below extend across the missing center. The same estimate holds for mixtures of correspondence laws with a common bound on $C_m H_m$.

### Proof

Fix $\sigma$, let $r=1-q$, and use a uniform grid of $\lceil 8/q\rceil$ unit directions $a$. Put
\[
         L_a(t)=\Re\frac{1+r\bar a t}{1-r\bar a t}
                        =\frac{1-r^2|t|^2}{|1-r\bar a t|^2}.
\]
For $|t|\le1$ the sum $\sum_a L_a(t)$ is at most $C/q$. For example average the convergent geometric series over the grid, leaving only multiples of its size, and use $r^{\lceil8/q\rceil}\le e^{-8}$. Also $L_a(t)\ge c/q$ on $|t-a|\le4q$. The identity $P_\sigma(0)=0$ gives
\[
     \Pr\{|P_\sigma(\zeta)+a|\le 3q\}\le C q
\]
by the mean value of $L_{-a}(P_\sigma)$ in the disk and bounded radial convergence. For each $a$ the normalized trace
\[
          T_a(y)=\frac1D\sum_i L_a(P_\sigma(z_i(y)))
\]
is positive harmonic on the domain. Indeed it is locally the real part of a sum of bounded holomorphic branches with symmetric enumeration, extending across critical values by removability. It is globally bounded by $2/q$.

On (2) there is a grid point with $|P_\sigma(\zeta)+a|\le 3q$ and $|P_\sigma(z)-a|\le4q$. For this grid point (1) bounds the conditional mass of the second event by $C q C_m T_a(y)\le C q C_m H_m T_a(y_0)$. Integrate on the first event and sum over the grid. Since $\sum_a T_a(y_0)\le C/q$, this proves (3) for one sign. A union bound and reinstating the single discarded mass give (3).

In particular arbitrary cancellation among unsynchronized inverse branches gives no escape if a positive relative fraction must synchronize in such a family and $q C_m H_m\to0$. For actual graphs the conclusion only applies if (1) (or its integrated-kernel version) is established. A fixed branch continued from an initial chart need not sample inverse sheets uniformly over the terminal $y$, and a measured inverse crossing of $K_m$ can destroy the bounded holomorphic-disk hypothesis.

## A block of exact angular models and its failure

This construction only tests a proposed inference from the strip structure to low neighbors. It is an analytic model without the Helmholtz system. In contrast with an independently assigned terminal high set, one can impose the unscaled pure exponential identity on a genuine single high graph at all scales of a large finite block. Use
\[
 \Omega_j=\{y:\log |y|+k|\Im y|<2j\}\cup\{0\}
\]
as in NHF29-test. This is a bounded star domain enclosed by a Jordan curve since on each ray the defining function increases strictly. Write $F_j:\mathbb D\to\Omega_j$ for its Riemann map normalized at zero with $F_j'(0)>0$. For a fixed odd $N>1$ and $A>0$ on the block take
\[
 y=A/x^N,\qquad s=\sqrt A\,x^{-(N-1)/2},\qquad
       \Phi_j(z)=\left(\frac{A}{F_j(z^N)}\right)^{1/N}.
\]
Choose the meromorphic branch with principal term $d_j/z$, $d_j=(A/F_j'(0))^{1/N}$. It exists since $F_j(w)/w$ has no zeros, is univalent by taking $N$th powers and using its rotation rule, and maps the disk onto $\{x:A/x^N\in\Omega_j\}$ including infinity. The physical variables here only name coordinates. The graph has $s^2=xy$. With $A_j(z)=1/\sqrt{z\Phi_j(z)}$ positive at zero, define
\[
 f_{\sigma,j}(z)=-s A_j(z)\exp(\sigma ik y/2-j),\qquad
 P_{\sigma,j}=z f_{\sigma,j}^2=y\exp(\sigma ik y-2j),
 \quad x=\Phi_j(z),\quad y=F_j(z^N).
\]
The $f$ are holomorphic in the disk and continuous on its closure, and bounded by 1 by the defining bank boundary. At every terminal one sign has modulus 1. The logarithmic shift of the terminal bank is exact. The graph and unnormalized products $e^{2j}P_{\sigma,j}$ at the same $x$ agree across levels. In particular if $j<l$, then $\Phi_l^{-1}\circ\Phi_j$ is univalent fixing zero, and its $N$th power is $F_l^{-1}\circ F_j(z^N)$.

The $N$ inverses over any $y\in\Omega_j\setminus\{0\}$ have common disk depth $-\log|F_j^{-1}(y)|/N$, hence total depth precisely the Green function of $\Omega_j$ with pole at 0. The normalized individual weights vanish for $N\to\infty$. Along growing blocks with $j\to\infty$ the scaled maps $F_j/j$ converge locally uniformly to the strip map $4a_0\operatorname{arctanh}(w)/\pi$, $a_0=2/k$. Indeed the scaled domains contain a fixed disk about 0 and their distance to the nearest boundary point stays bounded, so the conformal radii are bounded above and below by the one-quarter theorem. Distortion gives compactness. Their kernel is the strip since the defining inequality holds eventually on every compact subset of it and fails eventually on every compact subset exterior to its closure. One can take the inverse maps on these compact subsets by exhaustion. The nonconstant limits of both maps have image in the open strip and open disk respectively by openness, and the two compositions pass to the identity. Thus even scaled Green convergence and exact unsquared phase are compatible with analytic subordination *on finite blocks*. There is no claim of one monomial giving the required growth for all scales. For example take levels in $[m,2m]$, $N$ odd of size $m^3$ and $A=e^{-N\sqrt{\log m}}$. Then $d_j=e^{-\sqrt{\log m}+o(1)}$. The compacta lie in $|x|\le C d_j$ by the enclosed fixed disk after scaling.

When one tries to use the swapped relation for low neighbors over a small $y$, **all** $N$ inverse values of $z$ are a proper holomorphic family throughout, say, $|y|<1$. The pressure there is identical at these inverse points, $P_{\sigma,j}=y\exp(\sigma ik y-2j)$, exponentially small. Thus no terminal point with $|y|\le C d_j$ can synchronize with any of those neighbors. More generally (3) prohibits repairing this failure on a positive proportion of the inverse sheets by substituting arbitrary bounded analytic disk anchors that still vanish at the disk origin. The curve has no claimed physical oval, scattering property or correct low-edge propagation. It only demonstrates why saturation of the high graph and the separate inverse law cannot by themselves prove that an honest low extension is available.
