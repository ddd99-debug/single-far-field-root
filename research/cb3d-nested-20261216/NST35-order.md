# NST35-2. Absence of unbounded simultaneous stars forces lower order at least one half

Use the physical single axial puncture premises of NST35-1. Write
\[
   S(n)=-\log\ell_n,\qquad G(t)=\log M(e^t),\qquad v=\log n.
\]
The first quantity uses the fixed two-sign test and the entire compactum. The other is the logarithmic maximum of the actual height projection in N119. We prove the following alternative.

* Either there are simultaneous stars of unbounded size with the geometric, phase and cost estimates of NST35-1, with all $|A_i|\le C n$ for one fixed $C$ but no prescribed horizontal subwindows.
* Or
\[
 \liminf_{r\to\infty}\frac{\log\log M(r)}{\log r}\ \ge\ \tfrac12.   \tag{1}
\]
In the second case, writing $J_*(t)=\max_{|x|=e^{-t}}\log J(x)$, one also has
\[
 \liminf_{t\to\infty}\frac{\log\log J_*(t)}t\ge1,\qquad
                  S(n)\le(1+o(1))\log\log n .                     \tag{2}
\]
All logarithms in (1)–(2) are eventually defined and positive. The stars have the common low center and distinct low leaves; repeated high germs are permitted. This is not an exclusion of the second case.

## 1. Sampling every logarithmic radius

The circle maximum $J_*(t)$ is finite continuous, convex for large $t$ and tends to infinity. Indeed the test log is subharmonic in the punctured small disk by the full compact test family and the mark convention of N183. Harmonic comparison on concentric annuli proves convexity. Unboundedness and $S(n)=o(\log n)$ are the fixed-test conclusions of N183, N187 from the physical expansion. The outermost point of the superlevel and of its filling have the same modulus, so for all large $n$ the inverse of $J_*$ is exactly $S(n)$. In particular $S$ is increasing and concave there. Therefore
\[
 S(n+\Delta)-S(n-\Delta)\le C S(n)\Delta/n
                               \qquad (0<\Delta<n/4)                \tag{3}
\]
for large $n$, by the secant from one fixed initial argument.

We will use all sufficiently large real levels except for a set with relative length $O(N^{-c})$ on $[N,2N]$, for some $c>0$. Such levels will be called usable in this note. For this version of NST35-1 one needs neither the weak high-bank limit nor the fixed-ratio selection in N213.

In detail, the proof of N217 with the final interval $16n^{3/4}$ removes just a power-small fraction of every dyadic block for its clock estimate (4). In that estimate the integral over the block is bounded by
\[
          C N^{3/4}\int_{1\le |y|\le 10N^{1.01}}
                            F_{2N}(y)\,dA(y)\le C N^{2.77}\log N ,
\]
where the constant in the enlarged band can be raised. This is the radial mean comparison of NMA26-reciprocal and the every-level $O(\log N)$ bound of NFA28-gap. Hence the clock is at most $n^{1.79}$ after excluding a fraction $O(N^{-0.02}\log N)$. All subsequent probability estimates in N217 hold at each of the remaining levels: they use this clock, the every-level angular bounds of NFA28-gap, the propagated true scattered profiles on the short final interval and the two exact plane signs. They need no weak convergence. The stops with threshold between $n-16n^{3/4}$ and $n$ have comparable $\ell_j$ by (3). Thus the disk-start comparison in NST35-1 applies.

To obtain $|A_i|\le C n$ with a fixed $C$ at these levels, recall the annular cone argument of NMA26-price, NHJ27-clocks (3). For every sufficiently large fixed $M_0$, its contour estimate at $|y|=M_0 n$ gives $f_n(M_0 n)\le C_1\alpha_n+O(e^{-cn})$. Explicitly the outer mean is at most $\frac12 f_n(M_0n/2)+O(e^{-cn})$ by the fixed imaginary cone and Poisson comparison there, and $f_n(M_0 n/2)\le f_n(M_0n)+(\log 2)\alpha_n$ by the radial slope formula. For fixed $C>2M_0$ use $|y|=C n$, $|\Im y|\ge4n/k$ in the same physical estimate. The excluded angular fraction is $O(1/C)$, so
\[
           f_n(C n)\le C_2 \alpha_n/C+O(e^{-cn})
\]
for large $n$ depending on $C$. Thus the expected count beyond $2 C n$ is at most $(\log 2)^{-1} f_n(C n)$, less than $\alpha_n/4$ for sufficiently large fixed $C$. Together with the excess-count bound of NFA28-gap this replaces the window law in NST35-1 §1. The retained heights satisfy its sign and size conclusions with a larger fixed constant. All remaining steps of that proof hold on these usable levels, with uniform constants.

For every large real $n$ one can choose a usable $n'\ge n$ with
\[
              n'/n=1+O(n^{-c'}),\qquad S(n')=S(n)+o(1).              \tag{4}
\]
Indeed an interval of length $n^{1-c/2}$ to the right cannot be entirely excluded, using both affected dyadic blocks. Now use (3). In particular this selection need not jump over a significant interval of logarithmic radii however fast the profile grows.

## 2. A harmonic-measure estimate at the puncture

For every fixed $0<p<1/2$ and $0<r<1$,
\[
             \omega_n\{x:|x|\le r\ell_n\}\le C_p r^p.               \tag{5}
\]
Here $\omega_n$ is harmonic measure from infinity on the full exterior, with no regularity assumption on its boundary beyond the continuum facts of N183. For completeness put $d=\operatorname{cap}K_n$ and $F=d/\Phi_n$ on the unit disk. It is univalent with $F(0)=0$, $F'(0)=1$ and $|F(z)|\le |z|/(1-|z|)^2$ by the distortion theorem. Its circular means of $|F|^p$ are bounded by a constant depending only on $p$. Indeed Green's formula gives at radius $u<1$
\[
 \int |F(u e^{i\theta})|^p\,\frac{d\theta}{2\pi}
  =\frac{p^2}{2\pi}\int_{|z|<u}\log\frac{u}{|z|}\,
                                    |F(z)|^{p-2}|F'(z)|^2\,dA(z).
\]
The simple zero at zero introduces no atom for $p>0$. Substitute $w=F(z)$. At $|w|\ge1$, distortion gives $|z|\ge c_0$ and $1-|z|\le |w|^{-1/2}$, so the logarithm is at most $C|w|^{-1/2}$. At $|w|<1$ it is at most $C+\log(1/|w|)$. Both integrals converge for the indicated $p$. Fatou on radial limits, $d\asymp\ell_n$, and Markov now prove (5).

At each usable level the high event of §1 has probability $\ge c\alpha_n$ and there is a high of modulus $\ge c_1 n$ there after the power-small exclusions of N217. Choose $r=c_p\alpha_n^{1/p}$, reducing the constant so that (5) removes less than half that event. At a resulting point $|x|\ge r\ell_n$ the maximum height at radius $1/|x|$ is at least $c_1 n$. Eventual monotonicity of $G$ gives
\[
       G\left(S(n)+C_p+\frac1p\log(1/\alpha_n)\right)\ge v-C_p .
                                                                        \tag{6}
\]
This argument uses a genuine nonzero joint height at a real angular contact. It does not assume a label at any first-profile circle maximum.

## 3. Backward iteration through every radius

Suppose there is no unbounded sequence of simultaneous stars as stated. Write $C_*$ for a fixed sufficiently large constant containing the shift of the input count in NST35-1 (7). Then on all usable levels,
\[
    \alpha_n\,G(S(n)-C_*)\le C S(n),\qquad
    \alpha_n\ge c\,G(S(n)-C_*)/v .                                 \tag{7}
\]
The first assertion is (2),(7) of NST35-1 in the version proved above. The second follows from NMA26-price (3), monotonicity and $f_n\sim\alpha_n v$. Also $G(t)/t\to\infty$ by N119, so $\alpha_n\to0$ at those levels and $v/G(S(n)-C_*)\to\infty$.

Take any sufficiently large $s$, put $n=J_*(s+C_*)$, $v(s)=\log J_*(s+C_*)$, and use (4) with this $n$. Since $S(n')\ge s+C_*$, (7) at $n'$ implies
\[
 G(s)^2\le C(s+1)v(s),\qquad
 \frac{v(s)}{G(s)}\longrightarrow\infty,\qquad
             \alpha_{n'}\ge c'\,G(s)/v(s).
\]
Apply (6) at $n'$ and use $S(n')\le s+C_*+1$. For a constant $C_p'$,
\[
       T(s)=s+C_p'+\frac1p\log\frac{v(s)}{G(s)},\qquad
                     G(T(s))\ge v(s)-C_p'.                        \tag{8}
\]
In particular $T$ is continuous on a sufficiently late ray, tends to infinity there, and $T(s)-s\to+\infty$. For each $p'<p$ and large $s$, (8) gives
\[
               \log G(T(s))-\log G(s)\ge p'(T(s)-s).               \tag{9}
\]
The use of a continuous step is important. A forward iteration alone would give no bound inside very large gaps. Fix $s_0$ sufficiently large that (9) holds and $T(s)>s+1$ thereafter. For any $t>T(s_0)$ there exists $s\ge s_0$ with $T(s)=t$ by the intermediate value theorem, whether or not $T$ is monotone. Iterate this choice **backwards**, stopping in the compact interval $[s_0,T(s_0)]$. Each step decreases by at least one. Summing (9) gives $\log G(t)\ge p't-O_{p'}(1)$ for every large $t$. Since $p'<p<1/2$ were arbitrary, this proves (1). Finally $G(s)^2\le C(s+1)v(s)$ implies $\liminf (\log v(s))/s\ge1$, proving both assertions of (2) after the fixed shift.

This argument does not assume finite upper order and does not bound the step length from above. Order at least one half for the joint height, and the much faster required physical short profile, remain possible in this calculation. No claim of a matched pair or an exclusion of that growth regime is made.
