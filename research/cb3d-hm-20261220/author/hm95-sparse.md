# Uniform interaction of arbitrarily many separated mirror-plane sites

Native HM author estimate. Let $0<k_-\le k\le k_+<\infty$ be real. Let $y_1,\dots,y_N\in\mathbb R^2$ satisfy $|y_i-y_j|\ge L$ when $i\ne j$. The three-dimensional centers will be $(0,y_j)$, all on the same plane. The number of points, the diameter, the aspect ratio of the configuration and all individual phases of the data are unrestricted. Write
$$
    r_{ij}=|y_i-y_j|,\qquad \omega_{ij}=(y_i-y_j)/r_{ij},
       \qquad b(L)=\frac{\log(2L)}{L^2}\quad(L\ge2).
$$

## 1. The scalar matrix

For $a\in C^1(S^1;\mathbb C)$ set
$$
  (T_a c)_i=\sum_{j\ne i}
     e^{ik r_{ij}} r_{ij}^{-2}a(\omega_{ij})c_j .
$$
Uniformly in all the stated configurations and frequencies,
$$
       \|T_a\|_{\ell^2\to\ell^2}
       \le C L^{-2}\big(\log(2L)\|a\|_\infty+\|a'\|_\infty\big).
                                                               \tag{S1}
$$
Here the derivative uses the angular variable in radians. In particular the bound for each fixed smooth amplitude is $O(b(L))$, hence $O_\alpha(L^{-\alpha})$ for every $\alpha<2$.

**Packing.** In every annulus $R\le r_{ij}<2R$, $R\ge L$, the number of indices $j$ at fixed $i$ is at most $C R^2/L^2$ by the disjoint disks of radius $L/2$ about those points. The identical estimate holds for columns. Thus kernels bounded in modulus by $r_{ij}^{-3}$ have operator norm at most $C L^{-3}$ by absolute row and column sums on dyadic annuli. For $r_{ij}^{-2}$ restricted to $r_{ij}\le 2M$, $M\ge L$, the corresponding bound is
$$
                     C L^{-2}(1+\log(M/L)).                      \tag{S2}
$$
Applying this last absolute estimate up to the diameter could lose uniformity.

**Planar oscillatory tail.** Fix a smooth real cutoff $\chi$ from zero on $[0,1]$ to one on $[2,\infty)$, with $0\le\chi\le1$. Put
$$
   q(r)=\chi(r/M)(1-\chi(r/B)),\qquad
   K(z)=q(|z|)\,e^{ik|z|}|z|^{-2}a(z/|z|),
$$
taking zero near the origin. Take $M\ge2$ and $B\ge2M$. For convolution on $\mathbb R^2$,
$$
               \|K*\,\|_{L^2\to L^2}\le C M^{-1/2}\|a\|_{C^1},
                                                               \tag{S3}
$$
with $C$ independent of $B$. Indeed the symbol is
$$
      \int_{S^1}a(\omega)\int_0^\infty
             \frac{q(r)}{r}\,e^{ir(k-\xi\cdot\omega)}\,dr\,d\omega .
$$
If $|\xi|<k_-/2$, integrate once in $r$ using $|k-\xi\cdot\omega|\ge k_-/2$ and $\|(q/r)'\|_1\le C/M$. Otherwise the angular integral of $a(\omega)e^{-ir\xi\cdot\omega}$ has modulus at most $C\|a\|_{C^1}(1+r|\xi|)^{-1/2}$. For a direct proof rotate the angle and write $t=r|\xi|$. For $t>2$ the arcs $|\sin\theta|\le t^{-1/2}$ have length $O(t^{-1/2})$. On their complement integration by parts using the phase $-t\cos\theta$ costs $O(t^{-1/2})$ in endpoint terms, $O(t^{-1}\log t)$ in the amplitude derivative and $O(t^{-1/2})$ in the derivative of the reciprocal sine. Smaller $t$ uses the absolute estimate. Now integrate against $dr/r$ from $M$ to infinity, obtaining (S3) by Plancherel. No infinite integral is used before the uniform estimate on compactly supported kernels.

**Compression to the sites.** Fix a nonnegative radial smooth bump $\psi$ of integral one supported in a disk of radius $\delta<1/4$ with $k_+\delta<1/4$. Define the map
$$
                    Jc=\sum_i c_i\psi(\,\cdot-y_i).
$$
The supports are disjoint and $\|J\|=\|\psi\|_2$. The diagonal of $J^*(K*)J$ vanishes. For $i\ne j$ its entry is the average of $K(y_i-y_j+v-w)$ against $\psi(v)\psi(w)$. With $r=r_{ij}$ and $\omega=\omega_{ij}$ we have
$$
 |r\omega+v-w|=r+\omega\cdot(v-w)+O(r^{-1}),\qquad
       \frac{r\omega+v-w}{|r\omega+v-w|}=\omega+O(r^{-1}).
$$
Also $|q'(r)|\le C/r$ everywhere and the same bound holds up to fixed small shifts of $r\ge L$. Expanding the amplitude while keeping the linear phase exactly gives
$$
 (J^*(K*)J)_{ij}
       =d(k)\,q(r)\,e^{ikr}r^{-2}a(\omega)
                              +O(\|a\|_{C^1} r^{-3}),            \tag{S4}
$$
where
$$
 d(k)=\left|\int e^{ik\omega\cdot v}\psi(v)\,dv\right|^2
                     \ge\cos^2(1/4)>0 .
$$
Radiality makes $d(k)$ independent of $\omega$. Absolute summation of the error is now legitimate by packing. Taking $M=L^4$ and $B$ greater than both $2M$ and every pair distance, (S3)–(S4) bound the part with factor $\chi(r/M)$ by $C L^{-2}\|a\|_{C^1}$. Use (S2) on the remaining part. This proves (S1). In particular no phase error of size $O(1)$ was discarded by smoothing point masses.

## 2. The vertical derivative in three dimensions

Let $\Phi_k(Z)=e^{ik|Z|}/(4\pi |Z|)$. Use local coordinates $X=(x,u)$ at a receiving center and $Y=(y,v)$ at a source center, with $x,y\in\mathbb R$ vertical and $u,v\in\mathbb R^2$ horizontal. Let $K_0$ be any fixed closed ball about zero in three dimensions containing all source and target offsets. Two different bounded radii can be enlarged to one. For complex finite measures $\mu_j$ on $K_0$ define the off-diagonal fields
$$
   H_i(X)=\sum_{j\ne i}\int_{K_0}
       \partial_x\Phi_k(x-y,y_i-y_j+u-v)\,d\mu_j(Y).
                                                               \tag{S5}
$$
Here $\partial_x$ denotes the vertical derivative of the first argument, so differentiation with respect to the source vertical coordinate has the opposite sign. For every fixed nonnegative integer $s$,
$$
  \left(\sum_i\|H_i\|_{C^s(K_0)}^2\right)^{1/2}
      \le C_{s,K_0}\,b(L)
                 \left(\sum_j\|\mu_j\|_{\rm TV}^2\right)^{1/2}
                                                               \tag{S6}
$$
for all sufficiently large $L$ depending on the ball, uniformly in $N$ and $k$. A stronger formulation replaces $\mu_j$ by any bounded linear functional on $C^q(K_0)$ for a fixed nonnegative integer $q$, with its dual norm on the right and constant depending also on $q$. In particular any fixed finite number of extra source and observation derivatives is allowed. The orders here are spatial derivatives. No differentiation in the frequency is asserted.

**Proof of (S6).** With $r=r_{ij}$, $\omega=\omega_{ij}$ and $D=|(x-y,r\omega+u-v)|$, the exact kernel is
$$
                 \frac{(x-y)(ik-D^{-1})e^{ikD}}{4\pi D^2}.
$$
Put $\tau=1/r$ and $d=D/r$. Then
$$
  d=\left(1+2\tau\omega\cdot(u-v)+
                   \tau^2(|u-v|^2+(x-y)^2)\right)^{1/2},
  \qquad
  D-r=\frac{2\omega\cdot(u-v)+\tau(|u-v|^2+(x-y)^2)}{d+1}.
$$
These are smooth functions of $(\tau,\omega,X,Y)$ on a fixed compact neighborhood of $\tau=0$ for the bounded offsets. Substitution and one Taylor step at $\tau=0$ give
$$
 \begin{split}
    \partial_x\Phi_k(x-y,r\omega+u-v)
      ={}& \frac{ik}{4\pi} e^{ikr}r^{-2}
                 (x-y)e^{ik\omega\cdot u}e^{-ik\omega\cdot v}\\
          &+e^{ikr}r^{-3}E(k,\tau,\omega,X,Y).
 \end{split}                                                     \tag{S7}
$$
The mixed $C^s_X C^q_Y$ norm of $E$ is uniformly bounded for every fixed $s,q$. The remainders in (S5) therefore obey (S6) even with $C L^{-3}$ by the absolute packing bound applied to the scalar norms of the source functionals.

The leading term is the difference of two products of an output factor and an input factor. Write each as $P(\omega,X)Q(\omega,Y)$, taking
$$
 \begin{array}{c|c}
 P& Q\\ \hline
 x e^{ik\omega\cdot u}&e^{-ik\omega\cdot v}\\
 e^{ik\omega\cdot u}&y e^{-ik\omega\cdot v}.
 \end{array}
$$
Expand both functions in Fourier series of $\theta=\arg\omega$. By repeated integration by parts their coefficients satisfy, for every integer $p$,
$$
      \|P_l\|_{C^s(K_0)}\le C_p(1+|l|)^{-p},\qquad
      \|Q_n\|_{C^q(K_0)}\le C_p(1+|n|)^{-p}.
$$
At the pair of indices $l,n$ the site output is precisely
$$
        P_l(X)\,\big(T_{\exp(i(l+n)\theta)}c_n\big)_i,
               \qquad (c_n)_j=\mu_j(Q_n)
$$
apart from the common scalar in (S7). Formula (S1) bounds its $\ell^2(C^s)$ norm by
$$
    C_p b(L)\frac{1+|l+n|}{(1+|l|)^p(1+|n|)^p}
                         \|(\|\mu_j\|_{(C^q)^*})_j\|_{\ell^2}.
$$
Sum this absolutely, for example at $p=4$, to obtain (S6). This argument takes the supremum over offsets and derivatives **inside** the site norm. It uses the scalar $\ell^2$ theorem only on genuine scalar sequences.

In the leading term the same proof works with additional smooth angular factors depending on the receiving site or the source site separately, provided the indicated Fourier coefficient bounds are uniform for the respective factors. An additional common factor $a(\omega)\in C^1$ is handled inside (S1). Reflected sources are handled by reflecting their measures within the ball. Finite sums of such terms satisfy the corresponding estimate with the sum of the input bounds.

## 3. Graph sources and negative hemispheres

Suppose $\sigma_j$ are positive measures on the local source charts, with total mass bounded by $A$ uniformly. The maps $Y_j$ into $K_0$ and the functions $\rho_j\in L^2(d\sigma_j)$ can be different at every site. For the pushforward measure $\mu_j=(Y_j)_*(\rho_j\,d\sigma_j)$,
$$
                \|\mu_j\|_{\rm TV}\le A^{1/2}\|\rho_j\|_{L^2(d\sigma_j)} .
$$
Bounded measurable coefficients in this formula cost their supremum. If several derivatives in the source variable of the kernel occur with such densities, use the corresponding functionals on $C^q$ by pairing with these derivatives. For a vertical graph $Y_j(v)=(g_j(v),v)$ one may take $d\sigma_j=dv$ on any measurable subset of a fixed disk. In particular $\nu_y\,dS=dv$ for a roof oriented upward. If the input norm uses $dS$, a factor $\nu_y$ still suffices since $\int|\nu_y|^2dS\le\int dv$. With plain $dS$ and no normal factor it suffices to have bounded graph areas, as for a fixed finite family and bounded $C^1$ perturbations of its compact graphs.

Let $S_R^-=\{X:|X|=R,\ x<0\}$ be a fixed negative hemisphere. Take the ball in (S6) to contain its closure and the corresponding closed half-ball. By restriction,
$$
 \begin{split}
 \left(\sum_i\|H_i\|_{H^2(S_R^-)}^2\right)^{1/2}
      &\le C b(L)
                \left(\sum_j\|\rho_j\|_{L^2(d\sigma_j)}^2\right)^{1/2},\\
 \left(\sum_i\|\partial_\nu H_i\|_{H^2(S_R^-)}^2\right)^{1/2}
      &\le C b(L)
                \left(\sum_j\|\rho_j\|_{L^2(d\sigma_j)}^2\right)^{1/2}.
 \end{split}                                                     \tag{S8}
$$
Indeed the first bound uses $s=2$ and the second $s=3$. Surface derivatives of fixed order are controlled by the corresponding ambient derivatives on this fixed smooth hemisphere. The same bound holds in volume $H^2$ on the half-ball, on a fixed annulus, or on arbitrary open subsets of the ball using the ambient weak derivative norms. Fixed uniformly bounded offsets, sitewise choices of the observations and uniformly bounded changes of local frames are absorbed by (S6) and the chain rule. All these statements concern the incident interaction arriving from **other** centers. Any local response maps used after this estimate need separate bounds.

## 4. Counterchecks on uniformity

* Even $a=1$ does not admit a general $C L^{-2}$ estimate without a further factor depending on $L$. Fix a frequency and take the $n$ by $n$ square lattice multiplied by a scale $L_n\to\infty$. Choose $L_n\ge n$ an integer for which every pair phase has real part at least $1/2$. Such arbitrarily large integers exist for each $n$ by placing all integer multiples of the finite tuple of phases $k|p-q|$ modulo $2\pi$ in finitely many sufficiently small torus boxes and taking arbitrarily large differences in one infinite box. On the normalized constant vector the real quadratic form is at least $c L_n^{-2}\log n$. For example use displacements $(a,b)$ with $1\le a\le n/2$, $0\le b\le a$, having at least $n^2/4$ ordered pairs apiece and squared distance at most $2L_n^2 a^2$. This refutes the pure $L^{-2}$ bound without claiming optimality of the logarithm in (S1).
* The data at a site can be chosen independently of all other sites. Arbitrary **pair-dependent** coefficients are a different problem. Multiplication of each entry by the bounded phase $e^{-ik r_{ij}}$ would erase all cancellation and give unbounded norm at fixed $L$ on growing square lattices.
* Containment of a graph in a ball alone does not bound an unweighted $L^2(dS)$ density as a measure uniformly. For instance in a tiny fixed source chart put $y=\delta\sin(nv_1)$ over a small disk. Its area grows unboundedly. For two fixed separated centers choose a receiving patch in the negative hemisphere on which the kernel at source zero has nonzero vertical derivative of the fundamental solution. By continuity, after shrinking the patch, disk and fixed $\delta>0$, a common real projection of the kernel in (S5) is bounded below by a positive constant on all these pairs. The density constant equal to inverse square root of the area has unit surface $L^2$ norm, yet produces an output of size at least a constant times the square root of the area there. The measure formulation and the projected-area estimate avoid this problem.
