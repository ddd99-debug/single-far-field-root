# NHQ46-03. Full angular dilation spectrum on the active multigraph, with bounded variation

Work in the expanding collar of NNT42. Use any fixed boundary directions $\xi,\eta$ and set $\xi'=\eta/\xi$. For the entire multiset of active disk labels $Y_j(X)$, put
\[
 h_j=\frac{\xi'X+Y_j}{2(\xi'X-Y_j)},\quad
 p_j=(1-\bar\xi X)h_j .
\]
For each pair of directions there is one **fixed multiset** $p_1^*,\ldots,p_d^*$ in $[0,(\lambda-1)^{-1}]$ such that as $t\downarrow0$
\[
       \{p_j(\xi e^{-tw})\}_{j=1}^d\longrightarrow\{p_j^*\}_{j=1}^d
                       \quad(\Re w>0),                              \tag{1}
\]
locally uniformly. Along the radius every elementary symmetric function of the $p_j$ has bounded variation near the endpoint, even when some values merge infinitely often. The finite slopes are consequently
\[
     Y_j(\xi e^{-tw})=\eta\exp[-t(1+1/p_j^*)w+o(t)]
                           \qquad(p_j^*>0).                         \tag{2}
\]
For $p_j^*=0$ one instead has $|\xi'X-Y_j|/t\to\infty$. Individual separated finite slopes have bounded variation of the normalized radial displacement $(1-\bar\eta Y_j)/(1-\bar\xi X)$, allowing a vanishing error as in (2). For nonseparated slopes (1) and the symmetric variation suffice. This extends the radial observation of NEN45-7 to arbitrary degree, nonreal and ramified branches, and does not select a single continuation from angular data.

## Proof

Expansion gives $\Re h_j>0$. For every real $c\ge0$ the symmetric holomorphic trace
\[
 H_c(X)=\sum_{j=1}^d
       \frac{h_j(X)}{1+c(1-\bar\xi X)h_j(X)}
\]
has positive real part. Indeed the reciprocal of a single summand is $1/h_j+c(1-\bar\xi X)$, of positive real part. Removability at ramification follows from symmetry and local boundedness. This parameter family is needed: a single atom of the sum does not identify the individual slopes.

For any holomorphic $H$ with positive real part on the outer annulus, $(1-\bar\xi X)H(X)$ tends nontangentially to a finite nonnegative real number and has bounded variation on the radius. To recall the details, the outer measure of $\Re H$ is finite by bounded circular means (affine in log radius). Subtract the analytic disk Poisson integral
$\int (\zeta+X)/(\zeta-X)\,d\sigma(\zeta)$ with that real boundary measure. The remaining real harmonic function has zero outer measure and extends across the outer circle by reflection, as seen also by its annular Fourier modes. Locally its harmonic conjugate is smooth up to an additive constant. For the integral part the nontangential limit after multiplication is $2\sigma(\{\xi\})$ by bounded convergence. On the radius $X=r\xi$, the radial derivative of the multiplied kernel is bounded by
\[
              C+C|\zeta-\xi|/(1-r+|\zeta-\xi|)^2 .
\]
The integral of the bound over $r$ is uniformly bounded, proving variation even for the complex quantity.

We have therefore fixed limits $m_c$ for $\sum_j p_j/(1+cp_j)$ independent of $w$ in (1), locally uniformly. Also $|p_j|$ are uniformly bounded on each such compact window by $|Y_j/X|\le e^{-(\lambda-1)t\Re w}$. For any subsequential limiting multiset and all sufficiently small fixed $c\ge0$ the rational function $\sum p_j/(1+cp_j)$ equals $m_c$. Its Taylor coefficients determine all nonconstant power sums, hence the multiset including zeros. Comparing any two windows at sufficiently small $c$ proves that the multiset is the same everywhere. For each of its members $p^*$ we have $\Re(p^*/w)\ge0$ for **all** $\Re w>0$ by positivity of the corresponding $h_j$ and (1). Thus $p^*\ge0$ is real; the upper bound follows on the real radius by expansion. Uniformity on compact windows follows by the same argument for a varying sequence $w_t$ in a compact set. Equations (2) and the zero-slope assertion follow by inverting the quotient.

For bounded variation write $D(c)=\prod_j(1+cp_j)=1+\sum_{m=1}^d e_m c^m$. On the radius the values $S(c)=D'(c)/D(c)=(1-\bar\xi X)H_c$ have bounded variation. Pick $d$ positive constants $c_i$ such that the linear system $D'(c_i)-S(c_i)D(c_i)=0$ in the $e_m$ is invertible at the limiting multiset. Such points exist: the homogeneous polynomial $B$, of degree at most $d$ and with zero constant coefficient, would otherwise have $(B/D_*)'=0$ for all small positive $c$, hence be zero. The linear inverse stays bounded near the limit and proves bounded variation of all $e_m$. An isolated simple member is then an analytic function of the coefficients. Inverting the quotient near a positive simple limit proves the individual assertion.

## Application to pressure maxima and limitation

For a fixed rotation $\xi'$ there are at most countably many $\xi$ carrying a positive member, since $(1-\bar\xi X)H_0$ has nonzero limit only at atoms and $H_0$ is independent of $\xi$ for this fixed rotation. More quantitatively, if $X_n=e^{-t_n}\xi_n$, $t_n\to0$, and $|\xi' X_n-Y_j(X_n)|\le C t_n$, then $t_n\Re H_0(X_n)\gtrsim1$ by expansion. A subsequence satisfies $|\xi_n-\xi|\lesssim t_n$ for one of finitely many atoms of mass bounded below. Indeed the normalized Poisson kernel $t_n P_{X_n}(\zeta)$ is bounded and at most $C'/A^2$ outside $|\zeta-\xi_n|\le A t_n$. Those shrinking arcs must each have a fixed positive mass; along a convergent subsequence of centers the limiting atom must eventually be inside each arc after at most a fixed enlargement, since the mass in the punctured shrinking neighborhood tends to zero.

Thus in NHQ46-02 a companion at **comparable angular distance** $|X-Y|\le C t$ forces the entire retained blowup at one of finitely many fixed atoms, with the full finite dilation multiset (2). When centering at the atom rather than the peak one translates $w$ by a bounded imaginary amount; (2) uses the atom chart. The physical closeness of N359 by itself does not imply this angular premise. In particular the argument imposes no boundary smoothness on $L$.
