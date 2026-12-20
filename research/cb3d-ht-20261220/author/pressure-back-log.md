# A logarithmic gain for the backward volume and the radial separation

Author calculation for the physical radial half-turn problem. All lengths below are normalized to $k=1$. The principal inputs are [polar.md](polar.md), the signed first-sine calculation of [pressure-back.md](pressure-back.md), and the planar maximal estimate in §5 of [pressure-back-escape.md](pressure-back-escape.md). We also use the test and coordinate constructions of [pressure-back-all.md](pressure-back-all.md). We do not assume any rate in a previous compactness argument.

## 1. Result

Keep the exact legal materials, prescribed coefficient-one plane at fixed $k,d$, Sommerfeld condition and full complex far-field equality of polar.md, with positive radial graphs paired by a half-turn and zero a regular value of the difference of the radii. No restriction on the number of seams or a uniform chart estimate is imposed. Put
\[
 \epsilon=1-\pi^2/W^2,\qquad R=1/\epsilon,\qquad \alpha=\sqrt N/R
\]
where $W=\max |b-a|$, $N=\int_Q r|w|^2dx$, and $\mathcal V$ is the weighted volume of polar.md. Here $Q$ denotes the difference room, $w$ its true field and $a,b$ the paired radii. We claim that for all sufficiently small positive $\epsilon$, all exact matches satisfy
\[
             N\ge c R^2\log R,\qquad
                     \mathcal V\ge c' R^2\log R .                  \tag{L1}
\]
In particular for the normalized maximum radius $L=k L_{\rm phys}$,
\[
 k W_{\rm phys}>\pi+c''\left(
                \frac{|A_{\rm phys}|}{L_{\rm phys}^3}
                      +\frac{(\log L)^{1/3}}{L}\right).           \tag{L2}
\]
The constants are numerical. The proof quantifies an obstruction to the first nonzero layer. A small total transverse gradient cannot produce the area of filled shadow required by its pressure. A large jump must pass through intermediate amplitudes. We control the area at those amplitudes by testing the actual filled shadow, then control the higher amplitudes by a planar support inequality.

Suppose to the contrary for (L1) that along a sequence of matches $R\to\infty$ and
\[
                        \alpha^2=o(\log R).                          \tag{L3}
\]
This is the sequential negation of a positive numerical lower bound. By (E5), $\alpha\ge c_1>0$. Only the preliminary comparison $N\asymp\mathcal V$ and the upper bound (L3) are needed besides the energy and localization estimates.

### 1.1. Scales used in the proof

On the sphere with metric multiplied by $R$ use area $dQ=R\,d\omega$ and scaled gradient $\nabla_Q$, as in §2 of pressure-back-all.md with a single $S=R$. Set $s=r/R$, $t=1/s$. Fix a large numerical $T>2$ such that the portion of $N$ in (P2) occurs at $t<T/2$ for small $\epsilon$. Put
\[
 \lambda_0=10^{-4},\quad K=R^{\lambda_0},\qquad
     a_*=K^{-1/10^6},\quad h=K^{-1/4},\quad w_*=K^{-1},
                 \quad Q_*=K^{1/1000},\quad \eta=Q_*^{-1}.          \tag{L4}
\]
Here $a_*$ is a lower time, $h$ a time step, $w_*$ a short averaging duration, $K$ a frequency bound and $Q_*$ a radius in the scaled angle. We may use $\alpha+\alpha^{-1}=K^{o(1)}$ by (L3), (E5). Constants below can depend on fixed $T$ but not on the geometries. Let
\[
               q=\sqrt R\,|\omega_\perp|,\qquad
               f_R(\omega)=R(1+\omega_3).
\]
Use only the backward cap via a fixed smooth cutoff $\chi$ supported on $\omega_3<-1/4$ and equal to one on $\omega_3\le-1/2$. Cutoffs in $q$ will always refer to this hemisphere, extended by zero elsewhere.

## 2. Radial tests at finite scale

Write $w^\#=w+w\circ\mathscr R$ for the sum of the two disjoint rooms, $Z$ for the exterior total extended by zero into the union $O$, $F^s=Z-p$, $\beta=(\Delta+1)Z$ and $b_*=\max(a,b)$. Use
\[
  Y=\chi w^\#/\alpha,\qquad
  J=\frac{s\chi}{-2i\alpha} e^{ir}(F^s_r-iF^s),\qquad
  H=\frac{s}{\alpha}e^{ir}F^s .
\]
In particular $J$ includes $\chi$ but $H$ does not. From (E3) and the angular energy estimates of polar.md,
\[
 \begin{split}
 &\int_0^\infty \|J(t)\|_2^2\,\frac{dt}{t^2}\le C,\qquad
       \int \big(s^3|Y|^2+s|\nabla_QY|^2\big)\,dr\,dQ\le C,\\
 &\int_{\{\omega_3<-1/4\}} (b_*/R)^3dQ\le C\alpha^2 .              \tag{L5}
 \end{split}
\]
For the derivative of $\chi$ use $|\nabla_Q\chi|\le C/\sqrt R$ and angular Poincaré for each room, or the stronger weighted bound for the angular derivative of the uncut field. Indeed $\int r |w^\#|^2\,dr\,d\omega\le C N/R$. The last inequality is the radial store of $\mathcal V$ in the backward cap. Each radial interval in $w^\#$ has length at most four.

Use the chart isometry $\mathcal I=\mathcal I_R$ into the finite orthogonal sum $\mathcal H$ of planar $L^2$ spaces constructed in §4 of pressure-back-all.md, now at this one scale. The commutator (A11) is bounded by $C R^{-1/8}$ from order two to order zero. Write $\mathcal S(t)$ for the componentwise free Schrödinger group and $\Pi_K$ for orthogonal Fourier projection onto planar frequencies $|\xi|\le K$. Define
\[
                  \Gamma(r)=-\pi^{-1} s e^{ir}\mathcal I Y(r).
\]
From (L5) and the cutoff estimates for $\mathcal I$,
\[
       \int_{\{a_*\le R/r\le2T\}}\|\Gamma(r)\|_{H^1}^2\,dr
                                                    \le C/a_* .    \tag{L6}
\]
At each planar point in each summand, $\Gamma$ and its first spatial derivatives are supported on a set of radial length at most four. All Hilbert inner products are linear in the first entry.

### 2.1. Weak evolution with an explicit error

Let $\psi$ be a real smooth time cutoff supported in $[a_*,2T]$ with $|\partial_t^j\psi|\le C_j K^j$ for $0\le j\le4$. For $\|g\|_{\mathcal H}\le1$,
\[
 \begin{split}
   -\int\psi'(t)\,
         \langle\mathcal I J(t),\mathcal S(t)\Pi_K g\rangle\,dt
     =\int\psi(R/r)
          \langle\Gamma(r),\mathcal S(R/r)\Pi_Kg\rangle\,dr
                                           + O(R^{-1/20}).          \tag{L7}
 \end{split}
\]
We verify the error to permit accumulating many tests. Use (A3)–(A4) at $S=R$ with Hilbert-space test
$\Phi(t)=\psi(t)\chi\mathcal I^*\mathcal S(t)\Pi_K g$.
In bilinear formulas use its complex conjugate. Its time derivatives to order four and angular derivatives to order five have summed $L^2$ norms at most $C K^{13}$ by the frequency cutoff and product rule. Multiplication by $\chi$ adds a commutator of order $O(R^{-1/2})$ from order one to zero, in addition to (A11). The uncut $J$ of (A5) has $L^2(dt\,dQ)$ norm bounded by a constant for $t<2T$ by (E3). Also
$\|H/R\|_{L^2(dt\,dQ)}\le C$ on the test window since $dt=t^2|ds|$ and $r\ge R/(2T)$, using $\int(1+r)^{-2}|F^s|^2dx\le C N$. Thus the two substitutions following (A5) are uniform here: coefficients $t,t^2$ and their derivatives are bounded for $0<t<2T$. The error in the left side after cancelling the free Schrödinger terms is $O(R^{-1/8} K^{13})$. The test is propagated with the same sign as the homogeneous equation.

For the right side we specify the costs in (A8), using the **uncut** normalized field $Y^0=w^\#/\alpha$ and the cutoff in the test. Work on rays meeting $a_*/2\le t\le 3T$ in the room, enlarging this window by a fixed factor to cut the field off in $r$ for the selector. On contributing rays the whole room satisfies $cR\le r\le C R/a_*$. For $a_0,b_0,d_0,e_0$ of (A9) taken for $Y^0$, the bounds there now hold with
\[
          \|a_0\|_2+\|b_0\|_2+\|d_0\|_2\le C,\qquad
                               \|e_0\|_2\le C R^{-1/2}.
\]
For example the radial deficit on each ray is compared to the deficit of $r^{3/2}Y^0$ by division by $b_*^3$, with error $C(a_0^2+b_0^2)/b_*$. Use $b_*\ge cR$ and $\int e_v^2d\omega\le 2N/R$ for the two rooms. The upper radius need not be comparable to $R$ for these estimates.

Use the logarithmic-derivative majorant in §3.1 of pressure-back-all.md for $\Phi$, of $L^2(dQ)$ norm at most $C K^{13}$, and regularize with $\delta=R^{-1/4}$. The time cutoff in Kato may have first derivative $C/a_*$, physical radial derivative at most $C/(a_*R)$. After the normalization in (A4), volume is $s^2dr\,dQ$ before the test factor $1/s$. Here $s\le C/a_*$, $1/s\le3T$ on the relevant test window. Each physical angular derivative costs at most $C R^{-1/2}$ and $\partial_r$ on a smooth function of $t$ costs at most $C/R$ times its time derivative. Thus the Kato lost term and selected angular terms of (A8) are bounded together by
\[
 C a_*^{-4} K^{26}
        \left(\delta +R^{-1/2}+ R^{-1}(1+\delta^{-1})\right).
\]
Indeed the mass error is bounded by $C a_*^{-2}\int B(\delta B+e_0)dQ$ with the majorant $B$, and the angular derivative on the weighted selector costs $C(B+\delta^{-1}d_0)$ in scaled units. The radial substitution of the first sine costs no more than the same bound, using $|\partial_r s^2|\le C/(Ra_*)$, $W-\pi=O(R^{-1})$ and (B14)–(B16). This proves (L7) with the indicated margin by (L4). The estimate was obtained at the actual upper conormal after annihilating the lower endpoint.


### 2.2. Freezing the time of a distributed source

We use the following quantitative version of (E17) and (A15). Let $u(r),v(r)$ lie in $[-2T,2T]$ and satisfy $|u-v|\le h$. For any radial set $J_0$ in the range of (L6),
\[
 \begin{split}
 \left\|\int_{J_0}\big(\mathcal S(u(r))-\mathcal S(v(r))\big)\Gamma(r)\,dr\right\|
      &\le C h^{1/12}\left(\int_{J_0}\|\Gamma(r)\|_{H^1}^2dr\right)^{1/2},\\
 \left\|(1-\Pi_K)\int_{J_0}\mathcal S(u(r))\Gamma(r)\,dr\right\|
      &\le C K^{-1/6}\left(\int_{J_0}\|\Gamma(r)\|_{H^1}^2dr\right)^{1/2}.
 \end{split}                                                       \tag{L8}
\]
The norm of the full propagated integral without a difference or high-pass cutoff is at most $C$ times the same square root. The estimates remain true with any scalar factor of modulus at most one multiplying $\Gamma(r)$.

Indeed use (E18) with $\gamma=5/6$ over this fixed time range. This is the consequence of [Du–Guth–Li, Theorem 1.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v186-n2-p05-p.pdf#page=2) detailed in §5 of pressure-back-escape.md. In the dual argument of (E17), disjoint gradient supports of the summands are replaced by radial length at most four at each planar point. Integrate the pointwise product of $|\nabla\Gamma|$ and the time supremum of the test first in $r$, using Cauchy–Schwarz over the occupied length, and then spatially and across the planar summands. On dyadic frequencies $M\ge1$ this gives the cost $C M^{-1/6}$ after transferring one derivative. For the difference one may instead integrate the time derivative over a length at most $h$, costing $C h M^{11/6}$ after that same transfer and the maximal bound. Sum the smaller cost by splitting at $M=h^{-1/2}$. The low frequencies below one cost $O(h)$ for the difference by unitarity and a further time derivative to bound the supremum, and $O(1)$ without a difference. This proves (L8).

## 3. A finite sequence of disjoint-aperture tests

Choose equally spaced times $t_i=t_0+ih$, with $a_*<t_0<2a_*$ and $i=0,\ldots,m$, stopping at the first $t_m\ge T$. We choose $t_0$ so that
\[
 \begin{split}
  &w_*^{-1}\int_{t_0}^{t_0+w_*}\|J(t)\|_2^2dt\le C a_*,\\
  &\int_{\mathcal G}\|J(t)\|_2^2dt\le C w_*/h,\\
  &\int_{\{R/r\in\mathcal G\}}
       \left(\|\Gamma(r)\|_{H^1}^2+s^3\|Y(r)\|_2^2\right)dr
                                        \le C a_*^{-1} w_*/h ,
 \end{split}                                                       \tag{L9}
\]
where $\mathcal G$ is the union of the windows $|t-t_i|\le 2w_*$. In the third estimate (L6) also holds with the lower endpoint $a_*/2$. Choose $t_0$ uniformly in the indicated interval: its length is much larger than $h$, so the probability for each time to lie in a window is $O(w_*/h)$. For the first window use $\int_{a_*}^{3a_*}\|J\|^2dt\le C a_*^2$ by (L5). Averaging and enlarging constants gives a common choice for the three bounds.

Define angular functions and positive numbers for $i\ge1$ by
\[
 \begin{gathered}
 P_i=-\frac1\pi\int_{\{t_{i-1}<R/r\le t_i\}}s e^{ir}Y(r)\,dr,\qquad
     D_i=\{\omega:P_i(\omega)\ne0\},\\
 B_i=\frac1{\alpha t_i},\qquad g_i=\|P_i\|_{H^1_Q}/B_i .
 \end{gathered}
\]
Use $|D|$ for area in $dQ$. At most two $D_i$ contain a given point for all sufficiently large $R$, since an occupied interval has time length $O(1/R)\ll h$ on this range. We have
\[
 \begin{gathered}
    \sum B_i^2|D_i|\le C,\qquad
    \sum g_i^2\le C\alpha^2,\qquad
    \sum\|P_i\|_{H^1_Q}^2\le C/a_* ,\\
       \sum |D_i|\le C\alpha^2,\qquad
                         \sum\|P_i\|_2\le C\alpha .                 \tag{L10}
 \end{gathered}
\]
For the first bound use $b_*/R\ge1/t_i\ge 1/(2T)$ on $D_i$ and the last line of (L5). For the gradient and mass bounds apply radial Cauchy–Schwarz over length at most four, noting $s t_i\le2$ in the bin, and use (L5). For the last assertion use the planar support inequality (B9) in a uniformly comparable chart on the backward cap, so $\|P_i\|_2\le C|D_i|^{1/2}\|\nabla_Q P_i\|_2$; sum by Cauchy–Schwarz with $B_i$. For example the orthogonal projection onto the transverse plane scaled by $\sqrt R$ is uniformly comparable on this cap. The functions may be extended by zero in a slightly larger chart.

### 3.1. Propagation to each averaging window

Take smooth nonnegative functions $\psi_i$ of unit integral in $(t_i,t_i+w_*)$, each a rescaled copy of one fixed bump. Define vectors in the planar direct sum by
\[
   M_i=\int\psi_i(t)\mathcal S(-t)\mathcal I J(t)\,dt,\quad
   X_0=\Pi_K M_0,\qquad X_i=X_0+\sum_{j=1}^i
                                  \mathcal S(-t_j)\mathcal I P_j.
\]
Then
\[
 \|X_0\|^2\le C a_*,\qquad
       \|\Pi_K M_i-X_i\|\le C K^{-1/100}.                           \tag{L11}
\]
The first assertion is (L9). For the second, in (L7) take the primitive of $\psi_0-\psi_i$ vanishing to the left of the first averaging window. This equals the interval indicator of $(t_0,t_i]$ except on the two averaging windows. Replacing it by that indicator costs at most $C(a_*^{-1}w_*/h)^{1/2}$ in norm by (L8)–(L9). Freezing the propagation at the right endpoint of each bin then costs $C h^{1/12}a_*^{-1/2}$ by (L8), applied once to the whole union. Removing the projection from the sum costs $C K^{-1/6}a_*^{-1/2}$ by (L8). The left side in (L7) pairs $\Pi_K(M_i-M_0)$ with the arbitrary test vector. These estimates imply (L11).

If an angular $H^1_Q$ function $g$ vanishes off $\bigcup_{j\le i}D_j$, then
\[
 \left|\langle\mathcal S(t_i) X_i,\mathcal I g\rangle
           + B_i\int b_0(\omega) Z_i(\omega)\bar g(\omega)\,dQ\right|
     \le C K^{-1/100}\|g\|_2+C K^{-1/4}\|g\|_{H^1_Q},               \tag{L12}
\]
where, only for the remainder of this proof,
\[
     b_0(\omega)=\chi(\omega)(1-\omega_3)/2,\qquad
     Z_i(\omega)=\int\psi_i(t)(t_i/t)\,e^{i f_R(\omega)/t}\,dt .
\]
Indeed by (L11) use $\Pi_K M_i$ in the pairing. By (L9), $\|M_i\|\le C h^{-1/2}$. Removing $\Pi_K$ on the test therefore costs $C h^{-1/2}K^{-1}\|g\|_{H^1_Q}$. Replacing $\mathcal S(t-t_i)\mathcal I g$ in the averaging integral by $\mathcal I g$ costs at most $C\sqrt{w_*/h}\|g\|_{H^1_Q}$ by strong continuity with one derivative and (L9). The isometry leaves the physical pairing with $J$. At times in this window the directions in the specified support are inside the true union, since a larger radius on the same ray belonged to a room. Hence $J=-b_0 e^{if_R/t}/(\alpha t)$ there. This proves (L12). In particular
\[
 |Z_i|\le1,\qquad
             \Re\big(b_0 Z_i e^{-if_R/t_i}\big)\ge9/10
                    \quad(q\le 8Q_*,\ \omega_3<0)                  \tag{L13}
\]
for large $R$, since $f_R\le C Q_*^2$ on this cap and
$w_* Q_*^2/a_*^2=o(1)$.


## 4. Energy growth on a block of bins

Put $E_i=\|X_i\|^2$. For any contiguous block $J_0=\{l,\ldots,n\}$, the actual jump law and (L12) tested by $P_i$ give
\[
       E_n-E_{l-1}\le
              2\sum_{i\in J_0} B_i
                \int_{\{q\le2Q_*\}}|P_i|\,dQ + O(K^{-1/2000}).       \tag{L14}
\]
Indeed expand $E_i-E_{i-1}=2\Re\langle\mathcal S(t_i)X_i,\mathcal I P_i\rangle-\|P_i\|_2^2$ and discard the nonpositive term. Summed (L12) errors are at most
$C K^{-1/100}\alpha+C K^{-1/4}(h a_*)^{-1/2}$ by (L10). For the angular part outside the cap use a smooth cutoff zero through $Q_*$ and one from $2Q_*$ upward, with derivative $O(1/Q_*)$ in the scaled metric. On its support in the backward hemisphere $|\nabla_Q f_R|=q$ and
\[
                   \operatorname{div}_Q
                \frac{\nabla_Q f_R}{|\nabla_Q f_R|^2}=0 .
\]
This follows by differentiating in polar angle. Integrate each exponential in $Z_i$ by parts, using this vector and the factor $t/i_{\mathbb C}$, where $i_{\mathbb C}^2=-1$. The product $B_i(t_i/t)t$ is $1/\alpha$. Sobolev gradients vanish almost everywhere off $D_i$. The resulting bound for the sum in modulus is
\[
   \frac{C}{\alpha Q_*}
     \sum_i |D_i|^{1/2}\|P_i\|_{H^1_Q}
                  \le C a_*^{-1/2}/Q_* .
\]
This establishes (L14) by (L4) and does not require the incident plane to have small angular phase variation on the whole backward hemisphere.

Suppose the block lies in a dyadic time band, so that $B=B_n\le B_i\le2B$ on the block. Set
\[
  g=\left(\sum_{i\in J_0} g_i^2\right)^{1/2},\qquad
  D_i^+=\{|P_i|>\eta B_i\},\qquad
                A=\sum_{i\in J_0}|D_i^+\cap\{q\le4Q_*\}|.
\]
We claim
\[
 \begin{split}
       E_n-E_{l-1}&\le C g B^2 A+C K^{-1/2000},\\
             B^2 A&\le C E_n+C K^{-1/2000}.                        \tag{L15}
 \end{split}
\]

For the first inequality split $|P_i|$ at $\eta B_i$. The lower term costs at most $C\eta\sum B_i^2|D_i|$ in (L14). Multiply the excess $(|P_i|-\eta B_i)_+$ by a smooth cap cutoff that is one on $q\le2Q_*$ and zero past $4Q_*$, with derivative $O(1/Q_*)$. The $L^1$ norm of the result is at most
$C |D_i^+\cap\{q\le4Q_*\}|\|P_i\|_{H^1_Q}$
by (B9) and Cauchy–Schwarz. Insert this into (L14).

For the second inequality choose a smooth backward cutoff $\zeta$, equal to one on $q\le4Q_*$ and zero past $8Q_*$, with derivative $O(1/Q_*)$. Use (L12) at the end of the block with
\[
   g_{\rm test}=e^{if_R/t_n}u,\qquad
   u=\zeta\min\left(1,\sum_{i\in J_0}\frac{|P_i|}{\eta B_i}\right).
\]
Here $0\le u\le1$ and $\int u\,dQ\ge A/2$ since the overlap is at most two. Its support is in the passed directions. Using this overlap again, (L10), and $\|\nabla_Q f_R\|\le 8Q_*$ pointwise on the cap, we get
\[
 \|g_{\rm test}\|_2\le C\alpha,\qquad
        \|g_{\rm test}\|_{H^1_Q}
                         \le C\alpha(1+\eta^{-1}+Q_*/a_*).
                                                                    \tag{L16}
\]
By (L12)–(L13),
\[
     \tfrac9{10} B\int u\,dQ
       \le \sqrt{E_n}\left(\int u\,dQ\right)^{1/2}
              +C\alpha\big(K^{-1/100}+K^{-1/4}(1+\eta^{-1}+Q_*/a_*)\big).
\]
Multiply by $B$ and absorb by the square inequality. As $B\alpha\le a_*^{-1}$ this proves (L15).

Thus for $g$ below a sufficiently small numerical $g_*>0$,
\[
                  E_n\le(1+C g) E_{l-1}+C K^{-1/2000}.             \tag{L17}
\]
The factor close to one is important when there are many time bands.

### 4.1. A large single jump

Now take a single bin $i$, allowing arbitrary $g_i$. We improve the second inequality of (L15) by replacing $E_i$ with the energy **before** this jump:
\[
 B_i^2 |D_i^+\cap\{q\le4Q_*\}|
       \le C(1+g_i^2) E_{i-1}+C K^{-1/2000}.                        \tag{L18}
\]
The transition in modulus, rather than a choice of phase for the room field, is used here.

Put $v=|P_i|/B_i$. In (L12) use $e^{if_R/t_i}u_0$ where
\[
                u_0=\zeta \min(1,v/\eta)\,b(v)
\]
and $b$ is a nonnegative smooth function bounded by one, equal to one through $2/5$ and zero from $3/5$ upward. These tests satisfy (L16). Since
$\mathcal S(t_i)X_i=\mathcal S(t_i)X_{i-1}+\mathcal I P_i$,
the last term on this test is at most $(3/5)B_i\int u_0$ in modulus. Thus (L13) leaves at least $(3/10)B_i\int u_0$ to be controlled by the preceding field and the error. As in (L15),
\[
                   B_i^2\int u_0\,dQ\le C E_{i-1}+C K^{-1/200}.     \tag{L19}
\]
Here the larger exponent follows directly from (L16), since $B_i\alpha\le a_*^{-1}$. This controls the area where $\eta<v\le 2/5$ inside $q\le4Q_*$.

To control the larger values let $b_1(v)$ equal zero for $v\le1/5$, one for $v\ge2/5$, and interpolate smoothly in between with bounded derivative. For $u_1=\zeta^2 b_1(v)$, the planar inequality $\|u_1\|_2\le C\|\nabla_Q u_1\|_1$ holds on the backward chart. In Euclidean coordinates bound a compactly supported function at a point by the integral of its absolute derivative along the horizontal line and also by the analogous vertical integral. Multiply the bounds and integrate to prove the inequality. Uniform metric comparability transfers it to this chart. Therefore
\[
  |D_i\cap\{q\le4Q_*,\ v\ge2/5\}|^{1/2}
      \le C g_i\left(\int u_0\,dQ\right)^{1/2}
                              + C |D_i|/Q_* .
\]
Indeed $u_0=\zeta$ on the derivative support of $b_1(v)$, and $|\nabla_Q v|\le|\nabla_Q P_i|/B_i$. The second term comes from the derivative of the cutoff. Square the estimate, multiply by $B_i^2$, and use (L19) and (L10). The cutoff error is at most $C\alpha^2/Q_*^2$, and $g_i^2\le C\alpha^2$. This proves (L18). Combining (L18) with the first inequality of (L15) gives
\[
        E_i\le (1+C g_i(1+g_i^2)) E_{i-1}
                                      + C K^{-1/3000}.             \tag{L20}
\]
The small sacrifice in the error exponent absorbs the factor $g_i=K^{o(1)}$.

## 5. Summing the blocks and detecting the physical mass

Group consecutive bin endpoints into dyadic time bands. Isolate each bin with $g_i>g_*$ and apply (L20). In the remaining stretches form successive maximal consecutive subblocks with $\sum g_i^2\le g_*^2$ and apply (L17). In each stretch every two neighboring subblocks together have squared sum greater than $g_*^2$. By (L10) the total number of blocks is $O(\alpha^2+1+\log(1/a_*))$. The logarithm of the product of all the growth factors is at most
\[
          C\alpha^2+C\alpha\sqrt{\alpha^2+1+\log(1/a_*)}
                                               =o(\log K).         \tag{L21}
\]
For the isolated bins use $\log(1+C g_i(1+g_i^2))\le C' g_i^2$ for $g_i>g_*$. For the others use Cauchy–Schwarz on their $g$ values. The last equality follows from (L3) since $\lambda_0$ is fixed. Thus at every block end
\[
                    E_n\le K^{o(1)}(C a_*+C K^{-1/3000})
                                        \le K^{-1/(2\cdot10^6)}    \tag{L22}
\]
for all large $R$. The number of accumulated error terms is only $O(1+\log K)$.

For each block use the second inequality of (L15) at that block end, including isolated bins. With the notation of that inequality,
\[
 \sum_{i\in J_0}\|\mathbf1_{\{q\le 2Q_*\}}P_i\|_2^2
      \le C\eta^2\sum_{i\in J_0}B_i^2|D_i|+C g^2 B^2 A .
\]
This follows by the same truncation and support estimate as in the first part of (L15), this time in $L^2$. Sum over all blocks using (L10), (L15) and (L22). In particular
\[
              \sum_i\|\mathbf1_{\{q\le 2Q_*\}}P_i\|_2^2
                                           =o((\log R)^{-1}).      \tag{L23}
\]

We finally check that the source in these bins cannot have such small mass. By (P2) a fixed positive fraction of $N$ lies on backward directions with $q\le C_0$ and $t<T/2$. By (E4) the part in that region with $s>C_1(1+\alpha^2)$ has fraction $O(1/C_1)$. Choose $C_1$ sufficiently large and fixed. Hence
\[
             \int s^3 |Y|^2\,dr\,dQ\ge c
\]
on $q\le C_0$ in the backward hemisphere, $t<T/2$, $s\le C_1(1+\alpha^2)$. Here $\chi=1$, and the integral is the normalized room mass including also its rotated copy. All these times are between $t_0$ and $t_m$ for large $R$. Discard the averaging windows $\mathcal G$ in (L9) at cost $o(1)$. Any remaining contributing point has its whole radial interval strictly in the same bin, since the time length is $O(1/R)\ll w_*$. On each such ray the first sine calculation of (E8) gives
\[
 \left|\ |P_i|-\frac{b_*}{R\sqrt{2\pi}}\|Y\|_{L^2(dr)}\right|
       \le C(1+\alpha^2)
         \left[e_0+R^{-1} a_0\right],
\]
where $a_0,e_0$ refer to $Y$ as in §2.1 on this cap. The squared errors summed in $dQ$ are $O((1+\alpha^2)^2/R)$, since each of these rays contributes a whole interval to only one bin. Thus the left side of (L23) is at least $c'/(1+\alpha^2)$ for large $R$ by comparison of $s^2$ and $s^3$ on this region. This contradicts (L23) by (L3), proving (L1).

For (L2) combine $\mathcal V\le 6 |A|$ in normalized units and $|A|\le C\epsilon L^3$ by (P1). Then $L\epsilon\ge c(\log(1/\epsilon))^{1/3}$. If $\epsilon<L^{-1/2}$ this bounds $L\epsilon$ below by $c'(\log L)^{1/3}$. If $\epsilon\ge L^{-1/2}$ the same bound follows directly. Since $L>\pi$, the complementary regime of $\epsilon$ bounded below is also covered after changing the numerical constant. Use $W-\pi\ge (\pi/2)\epsilon$, combine with the volume fraction bound, and lower the constant once to get the strict sign.

The transition argument removes the need for an exact first time in a continuum of jumps. The outgoing energy bound, single physical illumination and radial occupancy are essential. In particular a decaying mixed incident field need not give (L12)–(L13). The bounds still permit arbitrarily large $N/R^2$ and arbitrarily large $L/R$, and do not decide the unrestricted half-turn question. This is an author calculation, without a formal verdict.
