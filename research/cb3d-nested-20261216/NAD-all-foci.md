# N-AD. All Hopf angular orders and unrestricted physical foci

This proof extends NAD-1 and NAD-2 to the angular orders needed when the focus is not on the physical axis. It keeps the coefficient-one incident plane and the true field on its own exterior. It is a research result, not an exclusion of a second physical wall.

## Positive density with centrifugal term

Let $r>0$, $m$ a nonnegative integer, $n\ge0$ any real number and $\tau\in\mathbb R$. Consider the scalar equation with $D=r\partial_r$
\[
 D^2g+Qg=0,\qquad Q=r^2/4-\tau r-m^2/4+inr/2.                 \tag{1}
\]
Normalize the outgoing solution by
\[
 g(r)=e^{ir/2}r^{-(n+1)/2-i\tau}(1+O(r^{-1})).
\]
In this equation $r$ is a dimensionless **parabolic variable**, not the physical radius. For every $m$ the squared modulus of this solution is strictly completely monotone. More precisely, with $F=|g|^2$,
\[
 F(r)=\int_0^\infty e^{-rs}K(s)\,ds,\qquad
 K=e^{2\tau\arctan s}P(s),\qquad
 P(s)=\frac{s^n}{\Gamma(n+1)}(1+O(s^2))\quad (s\downarrow0).
\]
For $m\ge1$, $P$ is the increasing or constant positive solution of
\[
  \big(s(1+s^2)P'\big)'=
 \left((m^2-1)s+\frac{n^2}{s}+\frac{4\tau^2s}{1+s^2}\right)P . \tag{2}
\]
For $m=0$ the conclusion about $F$ follows from the normalized positive density of NAD-1, valid also at $n=0$ and for nonintegral $n\ge0$ as in NAD-2. No positivity of the coefficient on the right of (2) is required in the zero-order case.

Here is a construction that does not assume a Laplace representation to start with. For $m\ge1$ solve the regular-singular equation (2) near zero with the indicated leading coefficient. Substitution $P=s^n p(s)$ gives a convergent even Frobenius series with divisors $2j(2j+2n)$ for its positive degrees $2j$. To check convergence directly, multiply (2) by $s(1+s^2)$ before collecting coefficients. All remaining terms after the leading Euler operator use only two previous coefficients with multipliers bounded by $C(j+1)^2$ at order $2j$. After division the recurrence is bounded geometrically. This also covers $n=0$ with the regular solution. The quantity $s(1+s^2)P'$ starts at zero and is nondecreasing while $P>0$, so positivity persists everywhere. At infinity the vector $(P,sP')$ satisfies a first-order equation in $\log s$ with bounded coefficients for $s\ge1$, so $P$ grows at most polynomially. Differentiation of (2) gives the corresponding derivative bounds.

Define $K,F$ by the formulas above and $J=(n/2)\int_r^\infty F(u)\,du$ for $n>0$, while $J=1/2$ for $n=0$. Write $Q_R=\Re Q$, $Q_I=\Im Q$. Then
\[
 DJ=-Q_I F,\qquad
 D^3F+4Q_R DF+2(D Q_R)F=-4Q_I J.                              \tag{3}
\]
For the second relation, set $S=s\partial_s+1$. Substituting $K$ in (2) gives
\[
 s(S^2-m^2)K+(sK')'-4\tau(S-\tfrac12)K-\frac{n^2}{s}K=0,
\]
with the final term omitted for $n=0$. Transform by $r\int e^{-rs}(\cdot)\,ds$. The Laplace transform takes $S$ to $-D$ and $r\mathcal L[sG]=\mathcal L[SG]$. The second term becomes $r^2\mathcal L[sK']$ because $sK'(0+)=0$. For $n>0$ use $\mathcal L[K/s]=\int_r^\infty F(u)\,du$. These steps are integrable even when $0<n<1$. Rearranging proves (3).

The first two asymptotic terms of $K$ at zero give
\[
 F=r^{-n-1}(1+2\tau(n+1)/r+O(r^{-2})),\quad
 J=\tfrac12 r^{-n}(1+2\tau n/r+O(r^{-2})).
\]
The expansions can be differentiated to every needed finite order by Laplace scaling. The expression
\[
 2F D^2F-(DF)^2+4Q_R F^2-4J^2
\]
has zero derivative by (3), and tends to zero at infinity by those expansions. Thus it vanishes identically. Take $g=\sqrt F\,e^{i\phi}$ with $D\phi=J/F$. The preceding identity and $DJ=-Q_I F$ are exactly the real and imaginary equations of (1). Since $J/F=r/2-\tau+O(1/r)$, the constant phase may be chosen to give the outgoing normalization. This proves the strict positive-density conclusion by construction.

For uniqueness and analytic dependence one may use the nonzero scalar multiple of the normalized branch
\[
 e^{ir/2}r^{m/2}
 \int_0^\infty e^{-rt}t^{a-1}(1+it)^{m-a}\,dt,\qquad
 a=(m+n+1)/2+i\tau .
\]
Indeed for $f=t^{a-1}(1+it)^{m-a}$ one has $(t(1+it)f)'=(a+i(m+1)t)f$. Integration by parts proves (1), and the integral has the stated leading asymptotic multiplied by $\Gamma(a)$. For $n>0$ a second solution from reduction of order has leading oscillation $e^{-ir/2}$ and modulus order $r^{(n-1)/2}$, which is not in $L^2(dr)$. This follows by integration by parts in $e^{-ir}$ in the primitive of $1/(r g^2)$ as in NAD-1. The error is $o(r^n)$ in that primitive even for $0<n<1$, because after two integrations by parts the residual integral is bounded there. For $n=0$ use the conjugate solution. This proves uniqueness of the normalized outgoing branch. For $\lambda=k(\tau-in/2)$ the logarithmic derivative $M_{x,m}(\lambda)=x\partial_x\log g(kx)$ is therefore holomorphic on the open lower half-plane by this integral. The positive density and the positive flux $J$ give $\Re M_{x,m}<0$ and $\Im M_{x,m}>0$ on its closure. Both Pick kernels in NAD-2 apply for each fixed $m$ and all positive absorption depths jointly.

## Application on the whole lifted exterior slice

Let the focus $c$ now be **any** physical point, $d=e_3$, and use
\[
 \mathcal H(a,b)=(a\bar b,(|a|^2-|b|^2)/2),\qquad
 x=|b|^2,\quad y=|a|^2,\qquad (a,b)\in\mathbb C^2.
\]
Here the complex first component means two real spatial coordinates. Let $v(a,b)=u(c+\mathcal H(a,b))$, and let $p_c$ denote the corresponding pullback of the actual plane $e^{ik d\cdot X}$. Set
\[
 X_A(c)=\max_{X\in\bar A}\big(|X-c|-d\cdot(X-c)\big).
\]
For $x>X_A(c)$ the whole complementary $a$-plane and the full angle $\vartheta=\arg b$ are in the lifted exterior. Use either $\psi=v-p_c$ for $n=0$, or $\psi=Q_{j_1}\cdots Q_{j_n}v$ for a positive integer $n$ with at least one derivative index in the two real $a$ directions, in the notation of 75-FH4. One can also apply any such word to $v-p_c$ without the index restriction. The equation is
\[
 ((x\partial_x)'+ k^2x/4+(4x)^{-1}\partial_\vartheta^2
            +ink/2-\mathcal B)\psi=0,\qquad
 \mathcal B=-\tfrac14(\Delta_a+k^2|a|^2).
\]
It follows directly from the Hopf identity and the oscillator commutator of 75-FH4. The plane in this normalization is $e^{ikd\cdot c}e^{ik(y-x)/2}$, so the indicated $a$ derivatives kill it.

For each joint spectral projection of $\mathcal B$ and the angle modes, the squared $L^2(da\,d\vartheta)$ norm of the projected slice is either zero throughout or strictly completely monotone in $x>X_A(c)$. Indeed on the angular mode with integer label $\ell$ and $\mathcal B$ eigenparameter $\lambda_0$ in the spectral representation, one obtains (1) with $m=|\ell|$, $r=kx$ and $\tau=\lambda_0/k$. Use any selfadjoint extension from the real compactly supported smooth domain in the $a$-plane. The actual slices lie in its closure by the radial cutoff commutator estimate. The demodulated scattered wave is a symbol of order $-2$ in the four real lift variables by the compact physical layer. Each $Q$ gains one inverse power. With $n\ge1$ this gives square integrability in $dx\,da\,d\vartheta$ on $x>x_0>X_A(c)$. At $n=0$, $(\partial_x-ik/2)(v-p_c)=O(x^{-1/2}(x+y)^{-3/2})$ instead, which is square integrable there. For fixed $x$ intervals both the slices and their first two $x$ derivatives lie in $L^2(da\,d\vartheta)$; this follows from the same symbol expansion and the angular parametrization of $b$. Thus exactly the admissible scalar branch is selected a.e., and the positive-mixture argument of NAD-1 proves the assertion. Finite superpositions with the same $n$ at different foci obey the same assertion on the common complete-slice interval.

This provides signs for unrestricted foci without averaging away the angular momentum generated by moving a focus off axis. In particular the real-translation sign reversals of 75-focus-FT2 involve a different operation on wall-crossing zero extensions and are not contradicted. A genuine additional smooth incident wave still produces an incoming spherical term violating the full Hilbert-space decay used here. No positivity after an arbitrary restriction to the part of a slice cut by the other true wall follows from the proof.
