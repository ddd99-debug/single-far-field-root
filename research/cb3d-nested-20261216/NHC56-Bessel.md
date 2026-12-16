# NHC56-4. The high Laurent tail as a translated angular source at a singular input

Use NHC56-1 to 3 with N464. Use both entries $\sigma=\pm1$, so $F_\sigma(s)=e^{-\sigma iks}V_\sigma(s,s)$ is the outgoing upper axial subtraction for the positive sign and its analytic conjugate for the negative sign. Both vanish at infinity. Put $q_\sigma(t)=e^{\sigma ikt}F_\sigma(t)$. Then $Q_\sigma$ is the contour (2) of NHC56-1 with density $q_\sigma$, and the two cosines use the **same geometric kernel**. A simultaneous lift is fixed along each low radial leg; the sign convention for $\sqrt v$ may be chosen once. A change of the sign of the two entries multiplies their whole list by $-1$.

Let $\xi$ be an angular input for which the integral $H_0(\xi)$ of NHC56-3 is finite. This excludes only a null set and ensures existence of $x_*=\psi^*(\xi)\in L$. Write $x_s=\psi(s\xi)$. We keep the angle $\xi$ in the notation because two approaches to the same physical point need not have equal determinations. Choose an integer $m$ as in NHC56-3.

## 1. A functional on the translated low continuum

For $g$ holomorphic on a neighborhood of $x_*-L$ define
\[
       T_{\xi,m,\sigma}[g]=\lim_{s\uparrow1}
              Q_\sigma[(x_s-t)^{m-1/2} g(x_s-t)].                  \tag{1}
\]
For each $s$ choose the same branch used in the high cosine expansion (3) of NHC56-3. Such a branch is defined inside any sufficiently close contour $\Gamma_r$ with $r>s$ and is transported continuously along the ray. Then (1) exists and is bounded by a constant times the supremum of $g$ on each prescribed neighborhood of $x_*-L$, with a constant that may depend on that neighborhood and on $\xi$.

Indeed choose $r_c<1$ sufficiently close to one and $s$ sufficiently close to one so the translated closed inside of $\Gamma_{r_c}$ is in the chosen neighborhood. Deform the initial contour to that curve and the slit of NHC56-3. The outer curve is compactly separated from $x_s$ and the moving factors have limits there on the cut. In the slit, $|F_\sigma(\psi(u\xi))|\le C(1-u)^{-P}$ by NHC56-1, and the power $m-1/2$ gives the slit majorant
\[
         C H_0(\xi)^{m-1/2}
            (1-u)^{m/2-1/4-P}|\psi'(u\xi)|\,du .
\]
This is integrable by Cauchy–Schwarz. This proves the limit, the stated continuity, and uniformity for uniformly bounded holomorphic families on each such neighborhood. In particular the Cauchy transform
\[
                B_{\xi,m,\sigma}(w)
                       =T_{\xi,m,\sigma}[(w-u)^{-1}]               \tag{2}
\]
is holomorphic on $\mathbb C\setminus(x_*-L)$. Here $u$ is the argument of the functional. We use analytic functionals, not a measure or a finite-order distribution on the physical fractal set.

## 2. Exact Bessel coefficients

Denote by $b_{\sigma,l}(x_s)$ the Laurent coefficients of NHC56-2. For $n\ge0$ one has
\[
 b_{\sigma,-n}(x_s)
     =(-1)^n(2n-1)!!\, k^{-n}
        Q_\sigma[(x_s-t)^{-1/2} J_n(k(x_s-t))],                     \tag{3}
\]
with $(-1)!!=1$. To check it, in $L(v,u)$ of NHC56-3 take the coefficient of $v^{-n}$ using the convergent series at a sufficiently large $v$ circle. It equals
\[
 \sum_{h\ge0} \frac{(-k^2)^h u^{2h+n}}{(2h)!}
             \binom{h-1/2}{h+n}
           =(-1)^n(2n-1)!! k^{-n} J_n(ku).
\]
For the equality expand the binomial product and use
$J_n(z)=\sum_{h\ge0}(-1)^h (z/2)^{2h+n}/(h!(h+n)!)$.
Thus for each $n\ge m$ there is a limit $b_{\sigma,-n}^*(\xi)$ given by (3) with the functional replaced by $T_{\xi,m,\sigma}[J_n(ku)/u^m]$. No limiting value of the singular order zero is used.

Let $\mathsf T_n$ be the Chebyshev polynomial defined by $\mathsf T_n(\cos\theta)=\cos(n\theta)$. Then the following identity holds as entire functions of $\mu$:
\[
 (ik)^m T_{\xi,m,\sigma}[e^{ik\mu u}]
      =2\sum_{n\ge m} i^n\,\mathsf T_n^{(m)}(\mu)
                \frac{(-1)^n k^n}{(2n-1)!!}\, b_{\sigma,-n}^*(\xi).
                                                                    \tag{4}
\]
Indeed $e^{iz\mu}=J_0(z)+2\sum_{n\ge1}i^n J_n(z)\mathsf T_n(\mu)$ by expanding the exponential on $\mu=(w+w^{-1})/2$ and grouping Laurent coefficients. The series converges locally normally in both variables by the factorials. Differentiate $m$ times in $\mu$, divide by $u^m$ with $z=ku$, and apply (1). The remaining series still converges normally on compact sets, by the order at zero and the same factorial bound. This proves (4). It shows why changing finitely many low orders will not affect the edge argument below.

## 3. A local formula for the original source at an exposed edge

Fix $t_0\in\partial L$, $t_0\ne x_*$. For $z\in D$ sufficiently close to $t_0$ the transform (2) at $w=x_*-z$ satisfies, on any specified small connected exterior approach,
\[
        B_{\xi,m,\sigma}(x_*-z)
              =E_\sigma(z)\ \pm (x_*-z)^{m-1/2} q_\sigma(z),        \tag{5}
\]
where $E_\sigma$ extends holomorphically through a neighborhood of $t_0$ and the square root is a nonzero local branch there. The sign is fixed on the connected approach; it need not be prescribed to use (5).

To see this, take the slit so short that the entire physical slit stays in a small ball about $x_*$ disjoint from a neighborhood of $t_0$. This is possible by the existence of the radial limit. The outer contour is disjoint from $t_0$ as well. At finite $s$ evaluate the prelimit functional at $w_s=x_s-z$. The integrand, apart from its constant factor, is
\[
                   q_\sigma(t)\frac{(x_s-t)^{m-1/2}}{t-z}.
\]
The initial contour can be taken with $z$ outside its enclosed region. Its deformation to $\Gamma_{r_c}$ and the slit now crosses a simple pole at $t=z$. For $z$ in the indicated approach this is outside the slit and strictly inside the larger physical curve. On the slit annulus the chosen branch is single-valued (the slit joins $x_s$ to that larger curve, and a loop around the inner continuum has index zero at $x_s$). The residue has exactly the square-root coefficient in (5). The remaining integrals converge to holomorphic functions on a full neighborhood of $t_0$ by the majorant in Section 1 and separation of their denominators. For each fixed $z\in D$ the evaluation at the moving $w_s$ tends to (2) by local uniformity off $x_*-L$. This proves (5), without claiming that the original axial trace extends at the selected point.
