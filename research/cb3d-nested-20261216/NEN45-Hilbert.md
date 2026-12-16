# NEN45-3. Compactness for a real analytic graph under the actual endpoint Hilbert transform

Use the notation of NEN45-1. This note concerns a real analytic graph $w=\psi(a)$ with $\psi(0)=\psi'(0)=0$ and
\[
                  \psi(a)=\gamma a^m+O(a^{m+1}),\qquad
                \gamma>0,\quad m\in\mathbb Z,\quad m\ge2 .
\]
Here $a$ is a real coordinate of a trace, not the complex endpoint. The single-valued analytic graph hypothesis is important.

## 1. Exact leading Hilbert term

Take a real scalar component $A(s)$ of the N333 anchor, or any bounded linear combination plus a constant. Cut it off smoothly to a constant beyond a fixed upper time. With the actual map $\phi$ from NEN45-1 and $L=\phi(r)-r$, it obeys
\[
  \mathcal B_L A(r):=-\int_0^\infty K_L(t) A'(r+t)\,dt=O(e^{r/2}),
  \quad K_L(t)=\frac{\sqrt{e^L-1}}\pi
       \int_1^{\min(e^L,e^t)}
       \frac{du}{\sqrt{(u-1)(e^L-u)(e^t-u)}} .                       \tag{1}
\]
The error has the same bound with any fixed finite number of $r$ derivatives. Indeed insert the differentiated Abel formula in NEN45-1 into the segment formula N327 (2). In physical variables the unweighted diagonal is
$-\int_x^\infty (d/dz)A(\log z)\,dz/\sqrt{z-x}$ plus an $O(1)$ error, including the signed entire pair. Its log derivatives have the same error since the remaining fixed-end kernels are smooth, the change of the weight contributes $O(z)$ at zero, and the smooth Volterra errors differentiate as in NEN45-1. Removing the cos factor on the segment costs $O(e^{2r})$ after weighting by $\sqrt{y-x}$, with the same derivative bounds. Integrating in the other order gives (1). All derivative estimates here are in the single variable $r$, using the uniform bounds on the derivatives of the opening.

On bounded ranges $0<L_1\le L\le L_2$, $K_L(0)=1$, and at $t=L$ there is an expansion
\[
             K_L(t)=-c(t,L)\log |t-L|+d(t,L),\qquad c(L,L)=1/\pi,
\]
with real analytic coefficients across both sides. Indeed $K$ is the real part of
$\pi^{-1}\int_0^1 [u(1-u)(1-\xi u)]^{-1/2}du$ with $\xi=(e^t-1)/(e^L-1)$ and a boundary determination across $\xi>1$. The usual logarithmic series at $\xi=1$ also follows from the regular singular equation $\xi(1-\xi)f''+(1-2\xi)f'-f/4=0$ by the repeated indicial root zero. Its leading coefficient is given by the integral near $u=1$. At infinity all fixed derivatives decay as $O(e^{-t/2})$.

Hence, on a bounded interval after translation in $r$, writing $Hf(s)=\operatorname{pv}\int f(u)\,du/[\pi(s-u)]$,
\[
                  \mathcal B_L A=A+H(A\circ\phi)+R[A].               \tag{2}
\]
Here the Hilbert term can always be smoothly localized to a larger bounded interval. For each $1<q<\infty$ the remainder has a uniform local $W^{1,q}$ bound under a uniform bound on the local $L^q$ norms of $A$ growing at most $C(1+|j|)^C e^{\epsilon |j|}$ on unit intervals indexed by $j$, $\epsilon<1/2$ fixed. For (2) integrate by parts in (1). The endpoint at zero gives $A(r)$. The differentiated logarithm gives the local Hilbert term at $\phi(r)$; replacing its variable by $\phi(u)$ has a smooth difference kernel because $\phi'\to1$ and fixed higher derivatives are bounded. Remaining logarithmic singularities have one derivative bounded in $L^q$ by the Hilbert transform bound, including differentiation with respect to $L$. The lower jump at $t=0$ in the remaining kernel gives only a bounded order-zero term upon differentiation. The exponential tail is summable with all required derivatives. Periodic Hilbert transforms on a fixed long circle can replace localized line transforms since their kernels differ by smooth terms. In particular, if (1) is bounded locally in $W^{1,q}$, the complex boundary function $A+iA\circ\phi$ has negative Fourier part bounded locally in $W^{1,q}$. More precisely, multiply both by a smooth real cutoff inside the larger interval and periodize. The commutator of this cutoff and the localized Hilbert transform has a smooth kernel. On negative frequencies $I+iH$ vanishes, and (2) gives the claim. The same argument allows a subtracted constant, which (1) annihilates exactly.

## 2. Compactness statement

Let $p$ be a multiple of eight with $p>32(m+1)$, and let $h_n\downarrow0$, $a_{0,n}\to0$, $C_n=1+|a_{0,n}|/h_n$. Use
\[
 \Psi_n(x)=\frac{\psi(a_{0,n}+h_n x)-\psi(a_{0,n})-h_n x\psi'(a_{0,n})}
                       {h_n^2(h_n C_n)^{m-2}} .
\]
For real smooth pairs $x_n,y_n$ on an interval set
\[
         z_n=x_n+i y_n,\qquad w_n=\Psi_n(x_n)+i\Psi_n(y_n).
\]
Assume local uniform $L^p$ bounds for $z_n$, $h_n|z_n|\to0$ locally uniformly, and, after every smooth compactly supported real cutoff, local negative Fourier bounds as in §1 for $z_n,w_n$ in $W^{1,p},W^{1,p/m}$ respectively. Then $z_n$ is relatively compact locally in $L^p$. In particular this conclusion retains the full norm at the normalizing exponent, including arbitrarily high frequencies. All estimates below are local on successively smaller intervals and the subscript $n$ is occasionally suppressed.

Localize both inputs by a common fixed smooth cutoff that is one on a neighborhood of the interval to be estimated and use a long circle. The negative Fourier parts have the asserted bounds globally there. The full $L^p,L^{p/m}$ bounds follow since on the relevant values $|\Psi_n(x)|\le C |x|^2(1+|x|)^{m-2}$. Extend $z$ harmonically by the Poisson kernel into the upper strip with periodic coordinate $s+it$. Its values satisfy $h_n |z|=o(1)$ uniformly, its $L^p$ norms along horizontal sections are bounded, and $\bar\partial z$ has bounded $L^p$ norm there because only the negative part contributes. At the bottom the graph identity is used only where the cutoffs equal one.

## 3. A calibrated area estimate

Define $W(z)=\Psi_n(\Re z)+i\Psi_n(\Im z)$. Its antiholomorphic derivative is real,
$W_{\bar z}=(\Psi_n'(x)-\Psi_n'(y))/2$. We construct a holomorphic $\chi(z)$, normalized by $\Re\chi(0)=0$ and $\chi(0)=0$, such that
\[
              Q(z)=(\Re\chi(z))W_{\bar z}(z)\ge0 .
\]
If $m$ is even take $\chi=(1+i)z$. If $m$ is odd, let $j(t)$ be the real analytic involution near zero defined by $\psi'(j(t))=\psi'(t)$ with $j'(0)=-1$. It is obtained by taking the analytic $(m-1)$-st root of $\psi'(t)/(m\gamma)$ with derivative one and negating it. The diagonal and the real analytic arc $v=j(u)$ in the complex $u+iv$ plane are straightened simultaneously by a holomorphic germ $f(\xi)=\xi+O(\xi^2)$. To verify, reflection in the diagonal preserves the second curve as $j^2=1$. Its conjugation of Schwarz reflection in the second curve equals that same reflection by uniqueness on the curve. The two commuting reflections therefore generate a finite group. Average the germs composed on the left with the inverses of their real derivatives at zero to obtain $f$ conjugating each to its linear reflection. In the even case take $f$ to be the identity. Put
\[
   \zeta=f(a_{0,n}(1+i)+h_n z)/h_n,\quad
   D=\Re\zeta-\Im\zeta,\quad B=\Re\zeta+\Im\zeta,\quad R=|\zeta|.
\]
For odd $m$ take $\chi=(\zeta^2-\zeta(0)^2)/C_n$, so $\Re\chi=DB/C_n$. Uniformly where $h_n|z|=o(1)$, the following estimates hold:
\[
 Q\asymp (\Re\chi)^2 (R/C_n)^\beta,\qquad
 \beta=m-2\ \text{for even }m,\qquad \beta=m-3\ \text{for odd }m.    \tag{3}
\]
For even $m$ the difference of the two derivatives of $\psi$ is comparable with sign to $(u-v)(u^2+v^2)^{(m-2)/2}$ by integration of $\psi''$. For odd $m$ use the analytic root above and factor the difference of its even powers. The two factors are uniformly comparable with sign to the straightened sum and difference by analytic division with positive nonzero factors. The remaining even-power quotient is comparable to $(u^2+v^2)^{(m-3)/2}$. These computations give (3) including all normalization powers. Also $|\chi(z)|\le C(|z|+|z|^2)$, uniformly, and its primitive $\Phi$ with $\Phi(0)=0$ satisfies $|\Phi(z)|\le C(|z|^2+|z|^3)$.

We claim for every smooth cutoff $\rho$ in a small strip touching the bottom inside the graph interval,
\[
                   \int \rho^2 Q(z)|\nabla z|^2\le C_\rho .          \tag{4}
\]
First the bottom integral $\int\rho^2\Phi(z)\partial_s w\,ds$ is uniformly bounded. We give the analytic estimate to keep track of a derivative at arbitrarily high frequencies. Split $z=z_++z_-$ into nonnegative and negative modes and do likewise for $w$. The term with $w_-'$ is bounded by Hölder. In the other term expand
$\Phi(z)=\sum_{j\ge0}z_-^j\Phi^{(j)}(z_+)/j!$.
For any fixed sufficiently large radius $R_0$ Cauchy's inequality bounds the $L^4$ norm of the analytic factor $\Phi^{(j)}(z_+)/j!$ by $C_{R_0}R_0^{-j}$ since $h_n|z_+|=o(1)$, $z_-$ is uniformly bounded and $z_+$ is uniformly in $L^p$. Choose $R_0>2(1+\sup|z_-|)$. For periodic analytic functions $F,G$,
\[
 \|\partial_s^{-1}(F\,\partial_s G)\|_2\le C\|F\|_4\|G\|_4
\]
where the primitive uses zero mean. Indeed the primitive in the disk has derivative $FG'$ and zero constant. Its squared Hardy norm is a constant times $\int |FG'|^2\log(1/r)\,dA$ by Fourier integration. Bound this by the integrals with $(FG)'$ and twice the absolute cross term. The cross term is at most the geometric mean of the integrals with $FF'$ and $GG'$ by Cauchy–Schwarz, and these use the squares $F^2,G^2$. This proves the inequality. Integrate against $\rho^2 z_-^j$ by parts and sum geometrically, using the uniform $W^{1,p}$ bound. 

The exterior derivative of the real form $\omega=-\frac12\Im(\Phi(z)dW(z))$ is $Q(z)\,dx\,dy$ (here $x=\Re z,y=\Im z$). For the cutoff calculation replace it by a primitive $\omega_0$ satisfying $|\omega_0|\le C|z|Q(z)$. In $D,B$ coordinates integrate the area density including the positive Jacobian from $0$ to $D$ at fixed $B$, and multiply by $dB$. Formula (3) and $\beta\ge0$ give the bound since $R$ decreases toward the diagonal and $|D|\le C|z|$. This primitive differs from $\omega$ by an exact differential of a function with uniform polynomial bound of degree at most $m+3$, by integration from zero, using $|\nabla W|\le C(1+|z|)^{m-1}$. Use a slightly enlarged small disk of definition for these changes of variable. The bottom integral of $\rho^2\omega_0$ is therefore bounded by the preceding bottom estimate and integration by parts. Stokes now bounds $\int\rho^2 Q(z)J_z$ above by a constant plus $C\int |\rho\nabla\rho| |z|Q(z)|\nabla z|$. Since $J_z=|\partial z|^2-|\bar\partial z|^2$, the uniform $L^p$ bounds on $z,\bar\partial z$ and polynomial bounds on $Q$ allow absorption by Cauchy–Schwarz, proving (4).

## 4. Trace compactness and exclusion of spikes

Write $u=\Re\chi(z)$ at the boundary or in the strip. On any compact subinterval of the graph interval the $u$ are precompact in measure. To see this, first cut off $|z|$ beyond a fixed large number and flatten $u$ to zero on $|u|\le\epsilon$ by smooth cutoffs. Every derivative of this modified scalar as a function of $z$ is uniformly bounded for these fixed choices, and where the first derivative is supported $Q$ has a positive lower bound depending only on those choices. Indeed $R/C_n$ there cannot approach zero, by $|u|\le C R$ and $C_n\to\infty$ implying $R/C_n\to\sqrt2$ for bounded $z$. Thus (4) bounds its local $H^1$ norm in the strip. The trace estimate gives compactness in $L^2$ on the bottom, and the discarded part is small in measure by the $L^p$ bound and the arbitrary choice of $\epsilon$.

In fact $|u|^p$ is uniformly integrable there. In the strip put
\[
 G=u|u|(R/C_n)^\lambda,\qquad
 \lambda=\begin{cases}
       \beta/2 & (m\ \mathrm{even}),\\
       \beta/2-1 & (m\ \mathrm{odd}).
     \end{cases}
\]
At $R=0$ take the continuous value. Then $|\nabla_z G|\le C\sqrt Q$. For even $m$ use $|u|\le C R$ and $|\nabla_z u|\le C$, and for odd $m$ use $|u|\le C R^2/C_n$, $|\nabla_z u|\le C R/C_n$. These bounds include $m=3$. The function $G$ has a uniform polynomial bound in $|z|$ (for $m=3$ use $|u|\le C|z|R/C_n$). Therefore (4) bounds its local $H^1$ norm, and the bottom traces are bounded in every finite $L^q$ by the one-dimensional $H^{1/2}$ trace embedding. On $R\ge\delta C_n$ this controls $|u|^p$ in some $L^{1+\epsilon}$ for fixed $\delta>0$, since the only negative exponent occurs for $m=3$, when $|u|^2\le C |G|(1+|z|)$. On $R<\delta C_n$ with large $|z|$ we have $|z|\ge c C_n$ and $|u|\le C\delta |z|$ for small fixed $\delta$, by the centered definition of $\zeta$. This suffices for uniform integrability by taking $\delta$ small.

The negative-frequency part of $\chi(z)$ is bounded in $H^{1/2}$ on the full localization circle. To see this, apply the analytic expansion of §3 to $\chi$ in place of $\Phi$. For any $f\in H^1$ (the Sobolev space) and analytic $F\in L^2$, the matrix taking its nonnegative coefficients to the negative coefficients of $fF$ with weight $\sqrt{\ell}$ at $-\ell$ has squared Hilbert–Schmidt norm $\sum_{\ell\ge1,k\ge0}\ell|\widehat f(-k-\ell)|^2\le C\|f\|_{H^1}^2$. Use $f=z_-^j$ and sum the geometric bounds. Localization by a further smooth cutoff preserves this negative-part bound by the same estimate. Thus on a smaller interval the imaginary part is also precompact in $L^p$: use the periodic $L^p$ Hilbert transform on the real part after cutoff, allowing the negative part just controlled and the bounded mean. We have proved local $L^p$ compactness of $\chi(z_n)$.

Take a subsequence with $c_n=a_{0,n}/h_n\to c$ in the extended real line and $z_n\rightharpoonup z_*$ locally in $L^p$. Fixed powers of $z_n$ through order $p$ converge to the corresponding powers of $z_*$ in distributions. Indeed the negative parts converge uniformly after subselection, and the analytic parts converge coefficient by coefficient. For each power up to order $p$, its analytic coefficients use finite sums for each fixed index, and its $L^1$ norm is bounded. Thus convergence holds against continuous functions, including after multiplication by the uniformly converging negative-part factors. The localizations can be chosen equal to one on each test interval. If $m$ is even the result is immediate since $\chi$ is linear. For odd $m$, uniformly on actual values,
\[
    \chi(z_n)=\frac{z_n^2+2c_n(1+i)z_n}{1+|c_n|}
             +o(1)\left(|z_n|+\frac{|z_n|^2}{1+|c_n|}\right).
\]
This follows by analytic expansion with $f'(0)=1$, using $h_n |z_n|=o(1)$ to control the difference. If $c$ is finite this and the distributional identities give strong $L^1$ convergence of $(z_n+c(1+i))^2$ to $(z_*+c(1+i))^2$. Taking moduli and using weak convergence proves strong local $L^2$ convergence. If $|c|=\infty$ the quadratic correction already tends to zero in $L^2$, so the same conclusion follows.

It remains to rule out loss in degree $p$. For finite $c$, large $|z_n|$ is controlled directly by $|\chi(z_n)|$ by the quadratic estimate, giving uniform integrability. If $|c|=\infty$ the same control holds except where
\[
                    |z_n+2c_n(1+i)|<\delta |z_n|
\]
for a small fixed $\delta>0$. Here $\Re z_n^p\ge |z_n|^p/2$ since $p$ is a multiple of eight and the exceptional angle lies near a diagonal direction. These exceptional sets leave every bounded range of $|z_n|$ and have vanishing measure. On their complements $\Re z_n^p$ is uniformly integrable and converges in measure to $\Re z_*^p$ (with zero substituted on exceptional sets). Distributional convergence of the whole powers against nonnegative smooth cutoffs now forces the exceptional $p$-mass to vanish on smaller intervals. Thus the local convergence is strong in $L^p$ as required.

The compactness argument needs no uniform upper bound on logarithmic frequencies after normalization. The sign in (3) does require a single-valued real analytic graph. It does not apply unchanged to a cusp with two branches or to arbitrary approximate pairs.
