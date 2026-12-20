# The complete exterior pressure is outside the actual range, including unbounded aperture costs

Author all-tail obstruction for the finite analytic outer geometries (S1)–(S2) of [rooms-seed.md](rooms-seed.md). We use the coefficient-one plane $p=e^{iz}$, $k=1$ and the outgoing fundamental solution $\Phi(X)=e^{i|X|}/(4\pi |X|)$. The argument needs neither a prescribed resonance nor a known upper bound on the input. It applies to all sufficiently large even $m$, **held fixed** in the quantitative estimate. It also applies after arbitrary hidden-wall changes preserving that negative room and outer shape.

## 1. A fixed real patch and an actual entire-surface residual

Use the task's $Z=U_O[p]$ and $\beta=\partial_n Z$ on $\Sigma$, with $n$ from $Q_-$ to $E$. For $a\in L^2(I)$ let $w$ solve the negative impedance problem, and $Ta=\partial_n w$ on $\Sigma$. Define the Hilbert trace space $V$ as the completion of $C_c^\infty(\Sigma)$ in the sum-of-squares norm of the extensions by zero to $H^{1/2}(\partial Q_-)$ and to $H^{1/2}(\partial O)$. Write $Y_0=V^*$, using antiduals with pairing linear in the datum, and let
\[
                   e(a)=\|Ta-\beta\|_{Y_0}.
\]
The normal traces are bounded in this norm by Green's formula and the $H^1$ estimates. For $Z$ one uses the negative of the exterior-domain normal on $\Sigma$. We prove, with constants allowed to depend on the finite member,
\[
 \inf_{\|a\|_2\le M_0} e(a)
       \ \ge\ \exp[-C(1+\log(2+M_0))^{P_0}]\ >0
             \qquad(0\le M_0<\infty).                            \tag{A1}
\]
In fact it suffices to measure the residual on a fixed portion of $\Sigma$ bounded away from its seam, by using the corresponding subspace of $V$ below. This estimate is independent of any angular truncation. The constants need not work uniformly as $m$ increases.

Set $d_0=D/4$, so the entire negative real wall $\Gamma_-$ lies in $|x|<d_0/2$ for the members considered. On $x<0$ form $W_a$ equal to $Z$ in $E$, to $w$ in $Q_-$ and to zero in the rest, and extend it evenly in $x$. The zero traces on the intervening walls give $H^1_{\rm loc}$ by gluing, followed by even extension. There is no imposed matching of normal derivatives. The extension agrees with $Z$ at infinity, since $O$ and $p$ are $M$-invariant and the exterior problem has a unique solution. Thus
\[
        \mu=(-\Delta-1)(W_a-p)
\]
is compactly supported, of $H^{-1}(\mathbb R^3)$ norm at most $C(1+\|a\|_2)$, and $W_a=p+\Phi*\mu$ by outgoing uniqueness. Indeed a fixed cutoff of a test function equal to one on a neighborhood of $\bar O$ suffices to bound the distribution by local energy. Convolution solves the inhomogeneous equation and is outgoing outside the compact source. Its local $H^1$ bound from $H^{-1}$ follows by cutting off $\Phi$ on a sufficiently large ball, obtaining a Fourier multiplier of size $O((1+|\xi|^2)^{-1})$ since applying $-\Delta-1$ gives a delta plus a smooth compact term.

Choose an even smooth cutoff $\chi(x)$ equal to zero for $|x|\le 2d_0/3$ and one for $|x|\ge d_0$. Split $\mu=\mu_{\rm near}+\mu_{\rm far}$ with $\mu_{\rm far}=\chi\mu$. Then
\[
 \operatorname{supp}\mu_{\rm near}\subset\bar O\cap\{|x|\le d_0\},
 \quad \|\mu_{\rm near}\|_{H^{-1}}\le C(1+\|a\|_2),
 \quad \|\mu_{\rm far}\|_{H^{-1}}\le C e(a).
 \tag{A2}
\]
In the negative half on the support of $\chi$, the only interface is the smooth interior of $\Sigma$. Its source is $Ta-\beta$, from the two opposite integration normals. The other half gives its reflected copy. Multiplication by $\chi$ puts the test traces strictly inside $\Sigma$, with $V$ norm bounded by the ambient $H^1$ norm. This proves (A2) without extending a critical-index trace by zero across an edge. Any contribution on or near the rim is left in $\mu_{\rm near}$.

Define $G=p+\Phi*\mu_{\rm near}$. On a small real back patch
\[
 \Sigma_b=\{(-g(y,z),y,z): |y|,|z|<b_0\}\subset\Sigma
\]
with $b_0>0$ fixed and small, $W_a$ has zero trace. Hence
\[
                      \|G\|_{L^2(\Sigma_b)}\le C e(a)              \tag{A3}
\]
by (A2), the local convolution bound and the trace theorem. No approximation to the incident plane or to $Z$ was introduced.

## 2. An actual complex ray in the source-free region

For $X\in\mathbb C^3$ with $-\operatorname{Re}x>d_0+|\operatorname{Im}X|$, $G$ is holomorphic. Indeed for real $Y$ near the source set, $(X-Y)\cdot(X-Y)$ has positive real part, with the dot denoting the complex bilinear form. Pair the principal-square-root outgoing kernel with the compact distribution after a real cutoff equal to one near its support. Local differentiation in $X$ is valid in $H^1$ of the source variables and hence in the pairing. Use
\[
 \vartheta=\pi/m,\qquad
 y=0,\quad z=Z_* e^{-i\vartheta}t,\quad v=(1+t^m)^{1/m},\qquad
 X(t)=(-P(v,(0,z)),0,z)                                      \tag{A4}
\]
for $t\ge0$, taking the continuous root from 1 and the expression (S1) with ordinary complex squares. For $t=e^{i\vartheta}s'$ with $s'$ real and small the arc lies on the real patch $\Sigma_b$.

For all $t\ge0$ the arc remains strictly in the indicated tube. In fact $v\ge\max(1,t)$ and
\[
 |N|\le C(v/v_o)^{2m-2},\qquad
 K\le e^{-c m^3 v^4},\qquad |W-1|\le C e^{-m}v^5 e^{-v^2}.
\]
In particular $1-K+KN$ stays near 1 even at large $t$. If $a_t=D(v+1/4)(v+3/4)$, these bounds give $x=-a_t+O(e^{-m}v^7 e^{-v^2})$ uniformly for large $m$. Consequently
\[
 -\operatorname{Re}x\ge0.4D(1+t^2),\qquad
 |\operatorname{Im}X(t)|\le 0.1D(1+t^2)
\]
by taking $m$ large enough that $Z_*t\sin\vartheta$ satisfies the required bound with a strict margin. The gap exceeds $d_0$.

For fixed such $m$, some $0<\gamma<1/8$ gives holomorphic continuation of the arc and $F(t)=G(X(t))$ to every disk
\[
                   |t'-t|< 2\gamma(1+t),\qquad t\ge0,
\]
with a uniform positive margin in the tube. On compact real intervals this follows by compactness, the strict inequalities and the nonzero denominators. At infinity use a sufficiently narrow sector about the positive real axis where $v=t'(1+t'^{-m})^{1/m}=t'+O_m(|t'|^{1-m})$, $\operatorname{Re}(v^2-v_o^2)^2\ge c|t'|^4$ and $\operatorname{Re}v^2\ge c|t'|^2$. There $x=-D(t')^2(1+O_m(1/|t'|))$, so the same tube condition holds with a margin proportional to $|t'|^2$. The branches agree along the real axis and on overlapping disks. For $0\le t\le R$, $R\ge1$, this gives
\[
  |F(t')|\le B_R=C(2+M_0)\exp[C(1+R)^2],
      \qquad |t'-t|\le\gamma(1+t),\quad \|a\|_2\le M_0 .           \tag{A5}
\]
Indeed the kernels and their first real source derivatives have this bound after the fixed cutoff, by the uniform tube margin and $|X(t')|\le C(1+R)^2$.

At **real** $R$ large, a different estimate holds. For all real $Y$ in a fixed neighborhood of the compact slab source the principal square root satisfies
\[
  \sqrt{(X(R)-Y)\cdot(X(R)-Y)}
      = a_R+Y_x+O_m(1),\qquad a_R\sim D R^2 .
\]
Here $x+a_R\to0$, and the transverse squares are $O(R^2)$ before division by the leading length. Thus the imaginary part is bounded, and the kernel and its first source derivatives are $O_m(R^{-2})$. In contrast
\[
                  |p(X(R))|=\exp(Z_*\sin\vartheta\,R).
\]
It follows that for a fixed sufficiently large $C_m$ and $R=C_m(1+\log(2+M_0))$,
\[
                       |F(R)|\ge1 .                              \tag{A6}
\]
This is where the actual plane wave and the outgoing representation are used. For $e(a)=0$, (A3) alone forces $F\equiv0$ by continuation of its zero germ from the real patch, contradicting (A6).

## 3. Quantitative propagation and full dual tests

Assume $0<e(a)<1$, since larger errors are harmless. The derivative of $G$ along the back graph on $\Sigma_b$ is bounded by $C(2+M_0)$ from (A2) and the fixed separation. Averaging on a parameter disk of radius $c\sqrt{e(a)/(2+M_0)}$ about each point of a smaller patch, with $c$ fixed small, gives
\[
 \sup_{\text{smaller patch}} |G|
       \le C(2+M_0)^{1/2}e(a)^{1/2}.
\]
Indeed the contribution of the average is bounded by $C e(a)$ divided by that radius and the variation by $C(2+M_0)$ times it. We may shrink $\gamma$ so $F(e^{i\vartheta}s')$ has this bound for $|s'|\le\gamma/2$. Enlarge the fixed constant in $B_R$ so the ratio to $B_R$ here is at most $e(a)^{1/2}$.

For the function $F(e^{i\vartheta}\zeta)/B_R$, apply the subharmonic maximum principle on the rectangles $|\operatorname{Re}\zeta|<r$, $0<\pm\operatorname{Im}\zeta<r$ with $r=\gamma/2$. A harmonic weight on the upper rectangle is
\[
  \cos\big(\pi\,\operatorname{Re}\zeta/(2r)\big)
     \frac{\sinh(\pi(r-\operatorname{Im}\zeta)/(2r))}{\sinh(\pi/2)}.
\]
It vanishes on the three remote sides and is between zero and one on the real base. The reflected weight is used below. Comparing log modulus with this weight times $\tfrac12\log e(a)$ gives $|F|/B_R\le e(a)^{c_0}$ on $|t'|\le\gamma/4$ for a constant $c_0>0$.

Start $t_0=0$, $r_j=\gamma(1+t_j)$, $t_{j+1}=t_j+r_j/4$. The disk of radius $r_{j+1}/4$ about $t_{j+1}$ lies in the disk of radius $2r_j/3$ about $t_j$. The three-circles bound with radii $r_j/4,2r_j/3,r_j$ multiplies the exponent of $e(a)$ by $\lambda=\log(3/2)/\log4>0$ per step. Use the last $j$ with $t_j\le R$. Then $R$ lies in the small disk and $j\le\log(1+R)/\log(1+\gamma/4)$. By (A5)–(A6),
\[
  1\le B_R\, e(a)^{c_0\lambda^j},\qquad
  -\log e(a)\le C\, (1+R)^{|\log\lambda|/\log(1+\gamma/4)}
                            \log B_R .
\]
This proves (A1), for instance with $P_0=2+|\log\lambda|/\log(1+\gamma/4)$. The cost gives a rigorous lower bound. Its sharpness is unknown.

For completeness one obtains full dual tests without spectral truncation. In the above Hilbert pairing the adjoint applied to a trace $\psi\in V$ is $-v|_I$, where $v$ has trace $\psi$ on $\Sigma$, zero trace on $\Gamma_-$ and $(\partial_\nu+i)v=0$ on $I$. Existence follows by lifting the wall trace, then the conjugate of the mixed problem in [rooms-return.md](rooms-return.md). Green pairing of $\partial_\nu w\,\bar v-w\partial_\nu\bar v$ gives $\langle Ta,\psi\rangle+\int_I a\bar v=0$. Hence $T^*$ is injective by Cauchy uniqueness on $I$, so the range of $T$ is dense. $T$ itself is injective by Cauchy uniqueness on any interior patch of $\Sigma$.

Let $a_j$ minimize $e(a)$ on $\|a\|_2\le j$ for integer $j\ge1$, which exists by weak compactness and weak lower semicontinuity. Let $\psi_j$ be the unit Riesz test of $\beta-Ta_j$ in $V$, with positive pairing. Equivalently one may use the regularized solution
\[
 a_j=(T^*T+\tau_j)^{-1}T^*\beta,\qquad \|a_j\|_2=j
\]
under the Hilbert identification of $Y_0$ with $V$. Such $\tau_j>0$ exists because the norm is continuous decreasing to zero at infinity and unbounded toward zero. A bounded subsequence there would have a weak limit solving $T^*(Ta-\beta)=0$, impossible by density and (A1). Strict decrease follows by the positive spectral calculus and $T^*\beta\ne0$. The regularized normal equation gives the constrained minimum. By the projection inequality on the convex image of the ball,
\[
 \operatorname{Re}\langle\beta,\psi_j\rangle
        = e(a_j)+j\|T^*\psi_j\|,\qquad
 0<\|T^*\psi_j\|\le\|\beta\|_{Y_0}/j .
\]
Thus these tests violate (5) for every constant, with the positive difference bounded below by (A1) at budget $j$. In the invariant setting all tests and input minimizers can be taken $J$-even, by symmetry and the uniqueness implied by strict convexity of the regularized form. None of this uses a finite phase count or a finite observation matrix.

The same proof uses only the real arc patch, the large-complex continuation of its explicit formula, and the real support separation in (A2). It requires no continuation of a solution through the remaining material. Changing the outer seam alone, even changing all its jets, cannot remove the obstruction as long as those hypotheses and the reflection construction persist. The box-limit estimate (S5) separately covers deformations removing this particular complex arc when the stated box convergence remains. The mechanism does not exclude arbitrary analytic back caps at a fixed positive distance from these classes.
