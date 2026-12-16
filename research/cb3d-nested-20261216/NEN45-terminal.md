# NEN45-4. Only a singular compact profile can accompany a finite same-side opening

Work under the precise assumptions of N333, one actual compact companion, degree two, cleared axial access and actual same-side joint root $y(x)/x\to e^{2T}$ with $0<T<\infty$. Then:

* The ordinary compact companion has a limit $b_*$ and the actual anchor has a finite limit.
* The limiting physical two-component profile at $b_*$ cannot be contained in a regular complex curve germ. In particular the simultaneous profile velocity there vanishes. This conclusion includes exclusion of regular curve germs with arbitrarily high finite contact with their tangent. A stationary parametrization of a regular curve is also excluded.
* With the real quadratures used below the germ must in fact take values in the real plane on the real axial parameter.

We give the deduction, including the choice of normalization. The estimates NEN45-1 to NEN45-3 and the actual signed plane and error estimates of N323 are used.

## 1. Compact profile and normalization intervals

In logarithmic time $s=\log x$ write $b(s)$ for the unique compact companion, parameterized in its fixed real axial direction. It is bounded, real and continuous on the final interval, and holomorphic with uniform bounds on a fixed narrower strip, by the separated-root proof of NEN45-1 using the compact inverse chart for this root. The turn is fixed by continuous choice there, using a bounded real interval of ordinary parameters. The common weighted cosine anchor in N333 can be expressed in two real quadratures by N335. Denote that pair by $A(s)$, after a fixed affine change if needed. N325 §1 gives
\[
                 A(s)=\Gamma(b(s))+O(e^s),                          \tag{1}
\]
where the compact limiting profile includes the sign, fixed factors and additive choices. The error has the same bound in each fixed derivative by the sector argument of N327 and Cauchy's inequalities. In detail use the compact tube formula for the subtracted trace on a small relative disk about each $x$, via the short radial access plus a segment of length $O(x)$. The compact root and bounded anchor persist by uniform separation and the primitive estimate, so the test derivative and subtracted trace change by $O(x)$ there. No continuation along a variable length sequence is used for this estimate. The limiting profile is analytic and not contained in any affine complex line, by the two actual signed planes and sublinear logarithmic error in N323 combined with the subtraction in N325.

On any translated bounded interval $b(s+\cdot)-b(s)\to0$ uniformly as $s\to-\infty$. Indeed any normal subsequence has constant profile value by (1) and N339, hence is constant by discreteness of the fiber. If $b$ does not converge, its cluster set is a nondegenerate interval. Its interior is mapped into the real plane by (1). Inside it choose a smaller interval about a point of nonzero velocity and nonzero curvature, possible by analytic nonaffineness. On this smaller interval the profile lies on a graph in real linear coordinates. If $b$ converges and the real analytic parameter curve does not map a neighborhood of its limit to the real plane, the imaginary part of one coordinate has a finite-order zero there. By (1), $b(s)-b_*=O(e^{c s})$ for some $c>0$, contradicting NEN45-1. If the limiting complex image germ is contained in a regular curve and its real image lies in the real plane, we can again use a real analytic graph by choosing a real first coordinate nonzero on the tangent line. The line has a nonzero real direction from the first nonconstant coefficient. The graph is real on the parameter range and then on a real interval by analytic uniqueness. Use the tangent and normal as coordinates, translating the center and reversing one sign as necessary.

Thus in either case where we seek a contradiction the profile graph can be written as in NEN45-3, with some finite $m\ge2$. In the nonconvergent case the chosen point can always be taken with $m=2$. Denote by $a(s),w(s)$ the first and second transformed coordinates of the actual $A(s)$. On intervals where $b$ belongs to this graph neighborhood we have $w(s)=\psi(a(s))+O(e^s)$, including fixed derivatives. Choose $p$ as in NEN45-3 and put
\[
              D(s)=\|a-\mathrm{avg}_{[s,s+1]}a\|_{L^p[s,s+1]} .
\]
We require centers $s_n\to-\infty$ and interval radii $d_n\to\infty$ in the graph neighborhood, with
\[
 \begin{split}
 h_n=D(s_n)>0,\qquad &h_n\to0,\quad
             |\log h_n|=o(d_n),\quad d_n\le |s_n|/2,\\
        &D(s_n+t)\le h_n e^{\epsilon_n|t|}\quad\text{on the admissible times},
           \qquad\epsilon_n\downarrow0 .                           \tag{2}
 \end{split}
\]
Here admissible times include all the translated intervals of radius $d_n$. In the convergent case, exponential decay of $D$ would give exponential decay of both coordinates' local oscillations by the graph relation and the Lipschitz bound for $\psi$, excluded in NEN45-1. Thus for any $\epsilon\downarrow0$ we can take arbitrarily negative $s$ with $D(s)>e^{-\epsilon |s|/4}$. Maximize $D(t)e^{-\epsilon |s-t|}$ over the final half-line below a fixed cutoff. This maximum exists by boundedness and is attained within $|s|/3$ of $s$ for such late choices. The maximizing time supplies (2).

In the nonconvergent case take arbitrarily late passages across a fixed closed subinterval inside the regular graph interval, with $b$ staying in that subinterval between the crossings of its endpoints. Their lengths tend to infinity by local slow variation. On each such passage $I$, for any fixed $\epsilon>0$ and sufficiently late passages there must be a point with
\[
               D(s)>e^{-\epsilon\,\mathrm{dist}(s,\partial I)/4}.
\]
Otherwise sum the local differences of consecutive means on a half-unit mesh, each bounded by a fixed multiple of the neighboring $D$'s by overlap. The putative exponential envelope is summable from both ends, and the supremum of $D$ tends to zero by N339. This would force zero difference between the two endpoint means in the limit, impossible by the nonzero change of the first coordinate and local slow variation. Maximize as above on the passage to get (2), taking a radius at most half the distance to its ends. For precision, the maximizing point lies within a third of the initial distance to the ends for late passages, and $|\log h_n|$ is at most $\epsilon/4$ times the initial distance. Choose $\epsilon\to0$ successively. To ensure the first coordinate tends to the chosen graph center, make the closed subintervals shrink to that point as $\epsilon\to0$, choosing the passages late enough separately for each subinterval. A single fixed larger regular graph is used throughout.

## 2. Exact limiting equations

Put $a_{0,n}=\mathrm{avg}_{[s_n,s_n+1]}a$, $C_n=1+|a_{0,n}|/h_n$. Thus $a_{0,n}\to0$. Translate by $s_n$ and set
\[
 X_n(t)=\frac{a(s_n+t)-a_{0,n}}{h_n},\qquad
 V_n(t)=\frac{w(s_n+t)-\psi(a_{0,n})-\psi'(a_{0,n})h_nX_n(t)}
                    {h_n^2(h_n C_n)^{m-2}} .
\]
Write $\phi_n(t)=\phi(t+s_n)-s_n$. The two actual normalized inputs satisfy (1) of NEN45-3 with error tending to zero locally with fixed derivatives, by (2). The first inputs have local $L^p$ norms on unit intervals indexed by $j$ bounded by $C(1+|j|)e^{\epsilon_n(|j|+2)}$ for $|j|\le d_n-2$, by overlapping means. The second have the corresponding polynomial and exponential bounds of order $m$ in $L^{p/m}$, since
\[
             V_n=\Psi_n(X_n)+O(e^{s_n+t} h_n^{-m})
\]
there, including fixed derivatives of the additive error. Outside these intervals, for the fixed cutoffs of NEN45-3, the crude sup bounds $C h_n^{-m}$ are harmless by (2), including in the exponential tail of the kernel. These estimates thus also give a fixed summable exponent for the tails in NEN45-3 §1, say $1/4$ in place of $1/2$ for the input growth. The negative Fourier parts required in that note are uniformly bounded for the pairs $X_n+iX_n\circ\phi_n$ and $V_n+iV_n\circ\phi_n$. Replacing $V_n$ locally by $\Psi_n(X_n)$ preserves that assertion by the derivative estimate. The uniform smallness of $h_n |X_n|$ and $h_n |X_n\circ\phi_n|$ on fixed windows follows from N339. Hence NEN45-3 applies.

Take a locally strongly $L^p$ convergent subsequence, with $X_n\to X$. The average on $[0,1]$ is zero and the $L^p$ norm there is one, so $X$ is nonconstant. Taking also a limit of $a_{0,n}/h_n$ in the extended real line, the second inputs converge locally in $L^{p/m}$ to
\[
       V=\begin{cases}
          \gamma[(X+c)^m-c^m-m c^{m-1} X]/(1+|c|)^{m-2}
                   & a_{0,n}/h_n\to c\text{ finite},\\
          \gamma \binom m2 (\pm 1)^{m-2}X^2
                   & a_{0,n}/h_n\to\pm\infty .
        \end{cases}
\]
Use the uniform polynomial bound for $\Psi_n$ and strong convergence. The limiting functions grow at most polynomially in local norms by (2).

Both obey the constant-opening equation (1) of NEN45-3 with $L=2T$ and zero right side in distributions. Indeed the principal Hilbert parts in (2) of that note converge locally since $\phi_n\to t+2T$ smoothly and their inverse derivatives are bounded. For the remainder the localized logarithmic kernels are continuous in the displacement in local integral norm after the indicated change of variables; the smooth tails are uniformly summable. Equivalently first approximate the two inputs on a fixed large interval in the relevant $L^q$ by smooth inputs and use the uniform estimate (2) of that note. For constant $L=2T$ the multiplier is the product in N333, with the same sign choices up to a nonzero constant and a time shift. This follows either by the integral order used in NEN45-3 §1 applied to exponentials, or directly from the two integrals (3) and the subsequent mean in N333. The linear factor contributed by the Abel extraction has a simple zero at zero and no other real zeros. Constants are solutions. Thus $X+c$ and $(X+c)^m$ in the finite case, or $X$ and $X^2$ in the infinite case, satisfy the hypotheses of NEN45-2. This contradicts nonconstancy.

The exclusions follow. Neither the clearance and finite-ratio scenario nor regularity of the terminal complex profile is asserted for a general obstacle. For a genuine cusp the two quadratures need not be an analytic function of one real value, and the area estimate cannot simply be repeated. The actual radiation signs and pure planes enter through the nonaffine profile and N339. Substitution of a smooth mixed incident packet does not preserve their growth or those deductions.
