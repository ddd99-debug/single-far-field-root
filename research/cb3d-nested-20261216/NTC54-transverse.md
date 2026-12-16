# NTC54-2. Sharp transverse energy from below and cancellation of the full mixed stress

Let the actual pure field and the target coordinates be as in NTC54-1. On the meridian use $X=Dw$, $\mathcal E=w_*(\rho XX^t\,d\rho dz)$, $n=e^{i\theta}$, $l=in$, and write $E_{nl}=n^t\mathcal E l$. As $t\downarrow0$, for some fixed $\delta>0$ one has
\[
 \begin{split}
    4\pi^2 E_l(t,\theta)&\ge 3\mathscr P/t^3-C t^{-3+\delta},
                                                      \tag{1}\\
    \int_{r<t<2r}|4\pi^2 E_l-3\mathscr P/t^3|\,dA
                      &\le C r^{-1+\delta},            \tag{2}\\
    \int_0^{2\pi}|4\pi^2 t^2 E_{nl}(t,\theta)+\Im F|\,d\theta
                      &\le C t^\delta .                \tag{3}
 \end{split}
\]
Here $dA=t\,dt d\theta$. Inequality (1) holds at every regular target off the axis with the full inverse list, and (3) through a full-measure set of radii. The mixed term in (3) thus cancels the angular trace-free term of NFA53-5 to positive power in angular $L^1$. In (2) the possible spikes at folds are included. The proof does not treat their individual sizes as bounded.

## 1. A regular packet of actual inverses

Use the physical variables of NFA53-6, $R$ the physical radius, $x=1-\mu$, $\tau=x(2-x)$ and
\[
       s=w-1=e^{ikRx}Q(1/R,x)/R=h e^{i\psi},\qquad a(x)=|f(x)|.
\]
In this proof $a$ is the far amplitude modulus, not the parameter of NTC54-1. The phase only occurs on positive levels via its differential or its value modulo $2\pi$. Off the two poles $\rho\,d\rho dz=R^2\,dR dx$ in absolute measure. Choose $\eta=t^\gamma$ with $\gamma>0$ sufficiently small. As in NFA53-8 §2 remove intervals of width $O(\eta)$ about the finitely many zeros of $f$ and of $(x^2|f|^2)'$ in $[0,2]$, and the endpoints. On the remaining intervals $a, |(xa)'|\ge c\eta^m$ for some finite $m$. For $R\ge C\eta^{-m}$ the level $h=t$ there consists of a unique graph $R_t(x)$, with $h_R<0$. The proof by implicit differentiation in NFA53-8 gives
\[
  y=tR_t=a+O_{C^2}(t\eta^{-M}),\qquad
  \psi_t'=k(xa)'/t+O_{C^1}(\eta^{-M}),\qquad
  |\psi_t'|\ge c\eta^m/t,\qquad
  \psi_t(x)=\psi(R_t(x),x).
\]
In estimates below $M$ can increase finitely many times, and $\gamma$ is chosen small after all these exponents have been fixed. The graph can use local phase branches joined on each interval.

For a regular inverse on that graph the contributions to $t^3 E_l$ and $t^2 E_{nl}$ are respectively
\[
  \frac{L_t(x)}{|\psi_t'(x)|},\quad
  \frac{B_t(x)}{|\psi_t'(x)|},\qquad
  L_t=\frac{t^4 R_t^2|\nabla\psi|^2}{|h_R|},\quad
  B_t=\frac{t^2 R_t^2\nabla h\cdot\nabla\psi}{|h_R|}.
\]
Indeed the two projected physical gradients are $\nabla h$ and $t\nabla\psi$, and the target Jacobian from $(R,x)$ in absolute value is $t|h_R\psi_t'|$. In the orthonormal physical frame of increasing $R,x$ the expansions at the graph are
\[
 \begin{split}
 R_t^2\nabla h &=(-a,\sqrt\tau\,a')+O(t\eta^{-M}),\\
 \nabla\psi &= k(x,\sqrt\tau)+O(t\eta^{-M}).
 \end{split}
\]
They follow from differentiating $|Q|/R$ and $kRx+\arg Q$ in the physical variables before evaluation. The lower bounds on $a,y,\tau$ ensure all needed reciprocal powers and first derivatives in $x$ cost at most a fixed power of $\eta^{-1}$. In particular
\[
   L_t=2k^2 x a^3+O_{C^1}(t\eta^{-M}),\qquad
   B_t=k a(-xa+\tau a')+O_{C^1}(t\eta^{-M}).                             \tag{4}
\]

For either numerator sum the displayed contributions over the crossings $\psi_t(x)\equiv\theta\bmod 2\pi$ on each retained interval. In the phase variable these are sums at mesh $2\pi$ of the numerator divided by $|\psi_t'|$. The difference from the corresponding integral divided by $2\pi$ is bounded by a constant times the supremum plus total variation of that quotient, giving $O(t\eta^{-M'})$ uniformly in the shift. This estimate follows by bounding the oscillation on every full mesh cell by its variation and treating the two partial end cells separately. Change variables back to $x$ in the integral. Endpoint ambiguities at a partition point have the same error bound. The leading terms of (4) are bounded on the whole interval since $a a'=(|f|^2)'/2$ wherever $a>0$. Returning the omitted intervals to these integrals costs $O(\eta)$.

It follows that the packet alone supplies
\[
 \begin{split}
  t^3 E_l^{\rm packet}
        &=\frac{k^2}{\pi}\int_0^2 x a^3 dx+O(t^\delta)
          =\frac{3\mathscr P}{4\pi^2}+O(t^\delta),\\
  t^2 E_{nl}^{\rm packet}
        &=\frac{k}{2\pi}\int_0^2 a(-xa+\tau a')dx+O(t^\delta)
          =-\frac{\Im F}{4\pi^2}+O(t^\delta).
 \end{split}
\]
The last evaluation uses $x+\tau'/2=1$, zero endpoint factors and the actual optical identity $\Im F=k\int_{\mathbb S^2}|f|^2d\omega$. That identity also follows by integrating the current of $U-p$ over the exterior, whose outgoing flux is the latter integral and whose conormal flux into the exterior at the wall is $\Im F$ since the incident normal flux integrates to zero. Since all other transverse terms are nonnegative, (1) follows.

## 2. Bounding the omitted mixed terms, including compact points

For a.e. $t$ and any measurable part $B$ of the omitted level with the corresponding restricted inverse sums, coarea gives
\[
       t^2\int_0^{2\pi}|E_{nl}^{B}(t,\theta)|\,d\theta
                    \le t\int_{B}\rho\, |h\nabla\psi|\,d\ell .        \tag{5}
\]
Use the absolute value before summing the inverse terms, and $|\nabla h\cdot h\nabla\psi|\le |\nabla h|\,|h\nabla\psi|$ before coarea. The argument works also with the varying sets here by regarding their definitions as functions of $t=h$.

On a fixed compact portion the scalar $|s|^2$ is real analytic near its zeros, including across the free axis, since the level stays away from the wall $|s|=1$. It is nonconstant by continuation to the nontrivial decaying end. The two independent directional derivative boxes of NFA53-8 §1 therefore give a uniform length bound for a.e. small level on this portion. Since $|h\nabla\psi|\le|\nabla s|$, the contribution in (5) is $O(t)$.

Outside a large fixed ball, $|h\nabla\psi|\le C/R$. Therefore
\[
                     \rho\, |h\nabla\psi|\,d\ell
                           \le C(|dR|+R|dx|).
\]
Use the two projection counts from NFA53-6 §2. In each fixed neighborhood of a zero of $f$, the number of roots for fixed $R$ and for fixed $x$ is uniformly bounded. Outside those fixed neighborhoods $|Q|$ is bounded below for large $R$, so for small $t$ the level is just the large graph there, with no lower portion. Lower portions in the fixed zero neighborhoods with $R\le C\eta^{-m}$ have total cost $O(t\eta^{-m})$ in (5). On the shrinking neighborhoods of zeros one has $R\le C(\eta/t+t^{-1/2})$ from $tR\le C\eta+C/R$. The same counts now give cost $O(\eta+\sqrt t)$. At the remaining deleted angles where $a$ stays bounded below, the large graph has $|R_t'|+R_t=O(1/t)$ and the angle length is $O(\eta)$, giving $O(\eta)$ in (5). This proves (3) after decreasing $\delta$ if necessary.

## 3. Transverse total variation

In the outer tail $R^2|\nabla s|^2=2k^2 x a^2+O(R^{-1})$ uniformly. Hence
\[
 \begin{split}
 4\pi^2\int_r^{2r}t\,\langle E_n+E_l\rangle dt
      &=\int_{r<|s|<2r}|\nabla s|^2d^3X\\
      &=\frac{3\mathscr P}{2r}+O(1+|\log r|).
 \end{split}
\]
To see the remainder, replacing each cutoff $h>\lambda$ by $R<a/\lambda$ in the leading term, for $\lambda=r,2r$, changes the integral by $O(1)$. In $u=\lambda R$ the changed set has $u|u-a|\le C\lambda$. For $a\le C_0\sqrt\lambda$ its length is $O(\sqrt\lambda)$ and the prefactor is $O(a^2/\lambda)$. Otherwise the length is $O(\lambda/a)$, for a fixed sufficiently large $C_0$. This gives uniform bounds after the weight in both cases. The $O(R^{-1})$ term integrates up to radius $C/r$, and the compact portion has bounded total energy. Since $E_n$ has finite integral in the pure experiment, the signed integral of $4\pi^2 E_l-3\mathscr P/t^3$ on this annulus is $O(1+|\log r|)$. The negative part is bounded by (1), proving (2) with $0<\delta<1$ after an adjustment.

The packet and discarded-part estimates require $|Q|$ with an actual outgoing radial expansion. For two overlapping amplitudes even the integral of $E_n$ diverges by NFA53-7. No extrapolation from a finite observation set is involved.