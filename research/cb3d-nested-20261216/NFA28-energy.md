# NFA28. What the angular identities force at positive thickness

Continue with the symmetric full marked incidence of N207, on the one-puncture alternative only. Write $U=g_n(x), V=g_n(y)$ and $z=\Phi_n^{-1}(x),w=\Phi_n^{-1}(y)$ on its normalization in the exterior product, and set $D=1+\log(1/\ell_n)$, $d=\operatorname{cap}(K_n)$, $T=\log(1/d)$. In particular $T=D+O(1)$. Denote the two-threshold Green trace by
\[
     F(s,t)=P(t-s,s)=\int_{U=s}(V-t)_+
                        \frac{|d\arg z|}{2\pi}\qquad(s,t>0).
\]
All fluxes are integrated on the marked normalization with actual multiplicity. The exterior incidence has no constant projections. Dirichlet integrals on it use local conformal coordinates with Euclidean gradients and area in the same coordinate.

At all sufficiently large $n$, let $f_n=f_n(1)$, $\alpha_n=\mu_n\{|y|>1\}$ of NMA26. Then, for some $c>0$,
\[
 \left| F(0+,h)-f_n-(T-h)\alpha_n\right|\le C n^{-c}
                \quad(0\le h\le T+\tfrac14\log n),                  \tag{1}
\]
where $F(0+,h)=\lim_{\delta\downarrow0} F(\delta,\delta+h)$. One has $\alpha_n\le1+O(n^{-c})$, $f_n\sim\alpha_n\log n$, and $f_n/D\to\infty$.

Define the signed cross integral on the low square by
\[
 E_n(h)=\lim_{\delta\downarrow0}\frac1{2\pi}
      \int_{\delta<U<\delta+h,\ \delta<V<\delta+h}
                         \nabla U\cdot\nabla V\, dA .
\]
The limits exist in the stated cutoff convention. We obtain
\[
 \begin{split}
 E_n(h)&= f_n+(T-2h)\alpha_n-F(h,h)+O(n^{-c}),\\
 E_n(h)&\ge h\left(\frac{f_n}{D+C_0}-2\alpha_n\right)-C n^{-c}
                               &&(0<h\le D+C_0).                   \tag{2}
 \end{split}
\]
Here $C_0$ is fixed sufficiently large as in N207. In particular $E_n(h)/h\to+\infty$ uniformly even for $n^{-c/2}\le h\le D+C_0$. This sign is forced. Taking the absolute value of the mixed integrand before integration would lose it.

There are also definite consequences on the other squares and on actual counts. For $h=D+C_0$, the cross integral over $U,V\ge h$ is zero, the integrals over each mixed strip $0<U<h,\ V>h$ and $U>h,\ 0<V<h$ with the same cutoff convention equal $-f_n+O(1)$, and $E_n(h)=f_n+O(D)$. For positive thickness the signed orientation can be measured by projecting onto the first angular parameter. Orient contours $U=u$ by increasing $\theta=\arg z$, away from isolated critical points. Then
\[
 \begin{split}
  \frac1{2\pi}\int_{\delta<U,V<\delta+h}\nabla U\cdot\nabla V\,dA
      &=\int_\delta^{\delta+h}
        \int_{\substack{U=u\\ \delta<V<\delta+h}}
                           \frac{d\arg w}{2\pi}\,du,\\
  E_n(h)&\le \liminf_{\delta\downarrow0}\int_\delta^{\delta+h}
      \int\#\{y:\delta<g_n(y)<\delta+h,\ 
                   x=\Phi_n(e^{-u+i\theta})\}
                        \frac{d\theta}{2\pi}\,du .                   \tag{3}
 \end{split}
\]
Thus the concentration cannot be explained just by counting a few boundary labels with tiny weights and no angular transport. The bulk of the sector must support large **positive** angular transport per unit thickness, although the integration in (3) might still be dominated by a thinner part of the band.

## Proof

The positive-part symmetry in N207 gives $F(s,t)=F(t,s)$ and also separate convexity and monotonic decrease by the trace formula. Alternatively integration by parts with the two positive parts gives
\[
       F(s,t)=-\frac1{2\pi}\int_{U>s,\ V>t}\nabla U\cdot\nabla V\,dA. \tag{4}
\]
Their overlapping supports are compact in the exterior product by the physical escape bound. The angular measure formula for the level Laplacian holds also at isolated critical points by local power coordinates. These formulas yield existence of the monotone limits at a face, possibly infinite at first. Continuity at positive arguments follows from finite separate convexity or the compact positive-part formula. For ordinary positive $s,t$ the derivative version is
\[
    N(t-s,s)=C(s,t)+C(t,s),\quad
 C(s,t)=\int\#\{y:V>t,\ x=\Phi_n(e^{-s+i\theta})\}
                                      \frac{d\theta}{2\pi}.
\]
This follows by differentiation along the equal increment in both variables and the two trace formulas. At equal arguments the one-sided ties in N207 must be retained. In particular control of $C(0+,h)$ would not give control of $C(h,0+)$.

For (1), use N209 for the part $|y|<1/4$ of $F(\delta,\delta+h)$, dominated by the nonnegative weight at $h=0$. The angular integral over $1/4\le |y|\le n^{1/2}$ tends in upper limit to $O((D+\log n)n^{-c_1})$ by NFA28-gap (1). Here are the details of this limit and the high part. For almost every angle the terminal $x$ is nonzero. Every finite punctured band of labels persists there in local power charts, with multiplicities and no unbounded accumulation. The count on each closed comparison band thus has limsup at most its terminal count on the closed band. Counts above any fixed threshold are integrably dominated as $\delta\downarrow0$ at fixed $n$. Indeed the NPA27-product estimate with test radius and lower cutoff sufficiently small and fixed applies along $x=\Phi_n(r e^{i\theta})$ for $r$ near $1$. The radial propagator bound in that note applies up to every such $r$, with the same full radial length bound $C_B(1+\sqrt{A_n(\theta)})$. Its right side bounds the count by $C_B(1+\log n+\log(1+A_n))$, integrable since the angular mean of $A_n$ is bounded. This proves the limsup assertion. The same reasoning gives convergence of counts above $n^{1/2}$ up to an error bounded by the terminal count at exactly that modulus, also $O(n^{-c_1})$ in mean.

For $|y|>n^{1/2}$, uniformly in the stated $h$ range and for small $\delta$,
\[
       (g_n(y)-\delta-h)_+
          =\log|y|+T-\delta-h+O(\ell_n n^{-1/2}).
\]
This is the conformal expansion at infinity with a uniform error from N183. The full angular integral of $\sum \log^+|y|$ at radius $e^{-\delta}$ tends exactly to $f_n$ by the truncated reciprocal formula of NMA26-reciprocal at $B=1$ and monotone convergence on the opposite fixed circle. This step avoids assuming uniform integrability of the largest logarithm just from the count. The omitted intermediate logarithms cost a power-small error as above. It follows that the high count contributes $\alpha_n$ up to a power-small error. Retaining a slightly smaller $c$ to absorb $\log n$ factors proves (1) and finiteness.

The four rectangle differences of (4) give
\[
 E_n(h)=2 F(0+,h)-F(0+,0)-F(h,h).
\]
This yields the first formula of (2). On $H=V-U=0$, N207 gives $U\le D+C_0$. There
\[
           U-(U-h)_+\ge h\, U/(D+C_0)
                         \quad (0<h\le D+C_0).
\]
Integrate against $|d\arg(w/z)|/(2\pi)$, using the monotone limit of (1) of N207. In particular $F(h,h)=0$ at $h=D+C_0$. We obtain the second formula of (2) and the claims on the mixed rectangles by (1),(4). The error in the mixed rectangles is $O(1)$ since $|T-D|=O(1)$ and $\alpha_n\le 1+o(1)$.

Finally in the holomorphic logarithmic chart $\log z=-U+i\theta$ the derivative $d\arg w/d\theta$ on $U=u$ equals $\partial_U V$ by the Cauchy–Riemann equations. This proves the signed coarea formula (3) on the compact truncated square. The integral of $|\nabla U|^2$ there equals the double integral of the angular counts with all multiplicities by the same coordinates or a local power substitution. The $|\nabla V|^2$ integral is equal by interchange symmetry. The Cauchy–Schwarz inequality gives the last estimate of (3) after taking the lower limit. No finiteness of the untruncated individual energies is needed.

## Limitation

The angular slope on one face is controlled through (1) at every fixed positive displacement. A large positive, nearly co-oriented sector of the correspondence is still compatible with that control. The low square is exactly where this orientation must compensate the negative mixed-strip integrals. A contradiction requires an upper estimate for this positive angular transport or an additional obstruction linking it to the physical incidences. No such estimate follows merely by sending $\delta$ and the thickness to zero in the opposite order. 
