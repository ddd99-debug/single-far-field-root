# Detecting the missing incoming component on a delocalized resonant band

We work at $k=1,d=e_z$, with FF4 and the normalization and pressure conventions of core.md and localized.md. Here the cells do **not** concentrate. We prove a uniform obstruction for the tuned whole-band family of spectrum-band.md, including every complex choice of modal coefficients. The mechanism is that a volume test launched outwards from inside the material can detect an incorrect slow oscillation on the exterior wall. The opposite propagation on the inner side cannot be discarded.

## 1. An outgoing test on a visible torus patch

Use $X=x/a$ in scaled coordinates, write $c=9/5$, and use the radius $c$ major circle. Let $\sigma(X)$ be distance to that circle and write $X=X(\sigma,\theta,\phi)$ using the prompt's torus formula with $L=c$. For the following argument the entire envelope is within $|\sigma-1|\le C/a$ **on its boundary**, and contains the tube $\sigma<1-C/a$. Fix a rectangle $P$ with closure in $|\theta|<\pi/4$, $0<\phi<\pi$. In it require one smooth outer graph $s=a+v_+(\theta,\phi)$ with $v_+\to b_0=\pi/2$ uniformly, and one inner graph $s=a+v_-$ with $v_-\to-b_0$ uniformly. Both are in physical coordinates.

For every $D\in C_c^\infty(P)$ choose a smooth compact amplitude $b$ supported in $1/3<\sigma<1/2$, angles in $P$. With $f_a(y)=a^{-1}b(y/a)\exp(ia\sigma(y/a))$ we obtain, uniformly on $\partial O$,
\[
 T_a(x)=\int \Phi(x-y)f_a(y)\,dy
       =e^{is(x)}D(\theta,\phi)+o(1),\qquad
 \int p(y)f_a(y)\,dy=O(a^{-N})\quad(\text{each }N).
 \tag{14}
\]
Pairings here are bilinear. The second assertion follows by repeated integration by parts, since $d+\nabla\sigma$ never vanishes on the support.

For the first, the integral becomes
$a\int e^{ia(|X-Y|+\sigma(Y))} b(Y)/(4\pi |X-Y|)\,dY$.
There is uniform separation on the compact scaled windows in question. Critical points in $Y$ require $X=Y+t\nabla\sigma(Y)$ for $t>0$. These rays preserve both angles and move into increasing $\sigma$, since $\cos\theta>0$ and the cylindrical radius increases. Thus they meet the boundary only in the selected angles. Outside a slightly enlarged rectangle still in the visible region the full phase is uniformly nonstationary. Near critical points use $\sigma(Y)=r$ and the two angles of $Y$ as variables. At fixed $r$ the Hessian of the phase in the two angular variables at the shared angles is diagonal with entries
\[
   \frac{r\,\sigma(X)}{\sigma(X)-r},\qquad
   \frac{(c+r\cos\theta)(c+\sigma(X)\cos\theta)}{\sigma(X)-r}.
\]
This follows by twice differentiating the squared distance. With $J_r=r(c+r\cos\theta)$ the leading angular integral, including the prefactor, gives
\[
          e^{ia\sigma(X)}\frac{i}{2}
          \int b(r,\theta,\phi)\sqrt{J_r/J_{\sigma(X)}}\,dr .
\]
Indeed near the critical angles replace the difference of phase and $\sigma(X)$ by $|z|^2/2$ using the positive square root of the integrated Taylor Hessian in the angle increments. This is a smooth change of variables with determinant at the critical point equal to the square root of the displayed Hessian determinant. In polar coordinates $t=|z|^2/2$, the angular average of the new compact amplitude is smooth up to zero with bounded derivatives by Taylor expansion and cancellation of odd powers. Two integrations by parts in $t$ give $2\pi i/a$ times the value at zero and a uniform $O(a^{-2})$ remainder before multiplication by $a$. On the remaining compact set integrate by parts in all $Y$ variables. These arguments use smooth cutoffs about the diagonal of shared angles, with $r$ in a fixed interior interval. Taking $b=(2/i)D\sqrt{J_1/J_r}\,\chi(r)$ for $\chi$ of integral one supported in $(1/3,1/2)$ proves (14).

## 2. Consequence for the full modal trace

Suppose $|Q|=O(a^2)$, and that along every subsequence of indices admitting unit modes, each selection of unit complex kernel elements $w$ has a subsequence for which
\[
    \sqrt{s\rho}\, w(s,\theta,\phi)
            \longrightarrow \chi_0(v)F(\theta,\phi),\quad
    v=s-a,\quad \rho=ca+s\cos\theta,                         \tag{15}
\]
strongly in the zero-extended $L^2(dv\,d\theta\,d\phi)$ on the fixed patch and bounded transverse windows. Here $\chi_0=(2/\pi)^{1/2}\cos v$ on $(-b_0,b_0)$ and zero off it, and $F$ is not identically zero on $P$ in $L^2$. Only this local assertion is needed.

Then for some $c_*>0$, for all large $a$,
\[
                   e(w)\ge c_*a^2
             \quad(w\in E_Q+iE_Q).                             \tag{16}
\]
Indeed (9) and the volume bound give $\|r(w)\|_{\rm TV}\le C a\|w\|_2$. Suppose $e(w)=o(a^2)$. By (11), $M=\|w\|_2\ge c' a$. Take a subsequence in (15) for $u=w/M$. As $f_a$ is supported inside $O$, (10), Fubini and (14) yield
\[
       \frac1a\langle r(u), e^{is}D\rangle=o(1) .
\]
Here the error from $\beta/M$ is $O(e(w)/(aM))$ and the uniform kernel error costs $o(1)$ by the variation bound. Replace $e^{is}$ by $e^{ia+ib_0}$ on the patch. Thus $a^{-1}\langle r(u),D\rangle\to0$.

On the other hand, extend $D$ by multiplying it by $\eta(v)$ supported near $b_0$ and equal to one on a neighborhood of $b_0$. By (9) and face separation,
\[
   \frac1a\langle r(u),D\rangle
   =-\frac1a\int_Q u\, L(D\eta)\,dx
   \longrightarrow
   \chi_0'(b_0-)\int_P F D\sqrt{c+\cos\theta}\,d\theta\,d\phi.
\]
In fact $L(D\eta)=D(\eta''+\eta)+O(a^{-1})$ by the orthogonal metric with factors $1,s,\rho$. In the integral $\sqrt{s\rho}/a\to\sqrt{c+\cos\theta}$. Integration by parts on $(-b_0,b_0)$ gives the indicated one-sided derivative, which is nonzero. As $D$ was arbitrary this contradicts (15). No quantitative boundary trace convergence of the full high angular tail has been assumed.

For the double eigenvalue of spectrum-band.md the mode convergence there gives (15) with $F=f(\theta)\sin\phi$ and $f$ a nonzero solution of a second-order equation. This also holds for complex sequences by compactness on the real and imaginary parts, allowing one limit part to be zero. The volume and graph hypotheses follow from (D) and the end cap construction. Hence (16) applies at the exact resonant shapes, independent of whether any global eigenvector passes all reflected jet conditions. It persists under deformations for which the same hypotheses are verified. In particular at each fixed shape sufficiently small smooth paired perturbations preserving the doublet can be included in the family before choosing the uniform constant. Choose their sizes so that all normalized perturbed modes are within $1/a$ of the old two-dimensional unit sphere in zero-extended $L^2$, graph heights on the patch change by at most $1/a$ in physical units and the envelope and volume bounds persist with fixed enlarged constants. This gives the subsequence property for the enlarged family. This choice is possible by form continuity under bi-Lipschitz maps tending to identity in $W^{1,\infty}$ and the positive finite-shape gap, or by direct $H^1$ compactness on a fixed enclosing ball and the pullback variational equation. This is not an estimate uniform in an arbitrary perturbation radius.

The argument uses the absence of an incoming component in the selected normal directions for the prescribed plane. The proof would change if the extra incidence had coherent weight on those directions. In particular, a common local corner germ is insufficient to manufacture such a component at infinity.
