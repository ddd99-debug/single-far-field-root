# The first signed term in the different-degree comparison

HM author result. This argument uses the actual derivative of the
physical parabolic potential at zero. It removes the restrictions on
the turning potential in the real-circle and interval results of
diamond-gauge.md, diamond-end.md and diamond-twin.md. The angular
operator is tested on *two* real Mellin weights separated by one
half. No real spectral gap at a turning point is needed.

Use the collar, smooth germs and nontrivial flat exposed displacement
of diamond-gauge.md, with no finite angular rank hypothesis and just
the narrow holomorphic sector on the buried side. For two smooth
nonzero real solutions of different degrees $m<l$ let their leading
angular coefficients be $u,v$ in that order. Recall
$$
 h=l-m,\quad t_0=(l+m)/2,\quad d=(m+1)(l+1),\quad
 P=p(\partial_\phi^2+\mu),\quad p=2c^{-2},\quad
 \mu=k^2a_{\rm rim}^2+1/4,\quad c=\sqrt{a_{\rm rim}}.
$$
All $k>0$ are allowed. Here $h$ is an integer, not the graph.

**Theorem.** Such a pair is impossible in either of the following
situations.

1. Both $u,v$ are nowhere zero on the real angular circle.
2. There is an open interval bounded by consecutive zeros of $u$
   such that $v$ has no zero on the whole closed interval. The
   endpoints of the interval can represent the same angular point.

In particular $v$ must vanish somewhere. If $u$ has zeros, every
closed arc between consecutive zeros of $u$ must contain a zero of
$v$. There is no assertion of interlacing in the opposite direction.
The equal-degree reduction for the true $J$-symmetric physical pair
is that of hm-20261220/diamond-angles.md. This theorem tests the
resulting actual two pressure coefficients, without assuming a
second real pair can be prescribed. It does not use equality in the
hidden fluid.

## 1. The two scales

Choose signs so $u,v>0$ on the circle or open interval at issue.
On the circle use $\phi=\theta,\ J=1$. On the interval take
$\theta=\log((\phi-\alpha)/(\beta-\phi))\in\mathbb R$,
$J=d\phi/d\theta$ as in diamond-end.md. Write
$$
 \rho=(u/v)^{1/h},\quad r=\rho s,\quad D=s\partial_s,\quad
 g=uv,\quad B=(g/J)^{1/2}\rho^{t_0},\quad W=J\sqrt\rho.
$$
The original trace parameter is $r$. Differentiation in the
original angle at fixed $r$ becomes
$J^{-1}(\partial_\theta-(\partial_\theta\log\rho)D)$.
Let $a,b_\pm,K$ be the actual four graph inputs of
diamond-variable.md, evaluated at $r=\rho s$. The notation
$a$ denotes the positive displacement $H(r)=-h_{\rm graph}(r)$,
$b_\pm=H(\pm ir)$, and $K=h_{\rm graph}(-r)$. Put
$$
 Z=-i b_++i b_-,\quad E=a+K-Z,\quad X=a+K+Z,\quad
 Y=Z-2a-b_+-b_-,\quad U=Y+E=K-a-b_+-b_- .
$$
Their holomorphy and nontriviality are proved as in
diamond-variable.md and diamond-end.md §1. In particular solving
by $v$ gives a common positive root through the endpoints in
the interval case.

Choose
$$
 q=n-\tfrac12=4j+\tfrac12,\qquad R=q^{-1-\epsilon},\qquad
 \|f\|_q^2=\int |f|^2 s^{-2q}ds/s\,d\theta,\qquad
 N=\|WB a\|_q+\|WB b_+\|_q+\|WB b_-\|_q .
$$
Use $0<s<R$ initially. Select an unbounded sequence of these
weights with $(C/R)^q q^i=o(N)$ for every fixed $C,i$. This is
the large moment proof in diamond-variable.md for the Hilbert
space of angular functions, applied with the fixed multiplier
$WB$. The product is holomorphic in the radial sector and uniformly
flat, and a nonzero scalar projection suffices.
On the line $WB$ decays exponentially at both ends. The same
Mellin comparison as there gives $\|WB Z\|_q\ge c_0 N$.
For the rest of the proof all four inputs may be multiplied by
one common smooth cutoff equal to one at $s<R/2$ and zero at
$s>3R/4$. The notation remains unchanged and subsequent norms
are on $0<s<\infty$. The lost norms are negligible even after
fixed powers of $1/R$ by the strict moment margin.

## 2. Retaining the next order of the kernel

For an angular operator $S$ write
$$
 \mathcal B_S f=
 -\frac14\left(\frac{S u}{(m+1)u}
              -\frac{S v}{(l+1)v}\right) f
 +\frac14\big(\mathcal I_m u^{-1} S u-
                    \mathcal I_l v^{-1} S v\big)f,\qquad
 \mathcal I_m=(D+m)^{-1},
$$
where the last two products are operator conjugations and the
inverse means $\int_0^1 x^{m-1}f(xs,\theta)\,dx$. In these
operators angular derivatives are still the physical ones just
specified. Let
$$
              T=4k^2c-P/c .
$$
The exact two rows of (D3) in hm-20261220/diamond.md imply
$$
 \mathcal B_P X-\mathcal B_T(r U)=e,\qquad
       \|WB E\|_q=o(N),\qquad
       \|B J^2 e/(sW)\|_q=o(N).                          \tag{S1}
$$
We give the expansion here and the bounds in diamond-sign-tail.md.

Indeed each local value, after dividing by $r^{m_i-1}A_i$, is
its respective input $a,K,-i b_+,i b_-$ multiplied by
$1+b_i(\sigma r)^2+c_i(\sigma r)^3+O(r^4)$, with
$\sigma=1,-1,i,-i$ respectively,
$$
 b_i=-\frac{P A_i}{4(m_i+1)A_i},\qquad
 c_i=-\frac{T A_i}{4(m_i+1)A_i}.
$$
Thus the unsummed local row is
$E+r^2 b_i X-r^3 c_i U$ up to fourth-order terms.

For the kernel of a potential $V_*$, the first insertion is
$\tfrac12\int_0^{(r+y)/2} V_*(v)\,dv$ before the subtraction
at $-r$. Its difference at $r,-r$, including $r$ from the
change $y=\pm rx$, is
$$
         r^2 V_*(0)/2 \ \pm\ r^3 x V_*'(0)/4
$$
through order three. For the real and imaginary traces the two
potentials are $V(t)$ and $-V(it)$, respectively, with values
$P/2,-P/2$ and derivatives $T,-i T$. Their constant terms after
subtraction use $a+K+Z=X$, whereas the linear variation uses
$a-K+b_++b_-=-U$. Thus the next term with derivative $T$ has
exactly the same form as the constant term with $P$, applied to
$-rU$ after removing $r^2$. Here $r\mathcal I_{m_i+1} f
=\mathcal I_{m_i}(r f)$. Subtracting the rows proves the
algebraic part of (S1). In particular omitting the variation of
the kernel would not give (S1).

## 3. A real angular operator and a positive radial coefficient

Define
$$
 \Lambda(D)=(D+m)(D+l),\qquad
 \sigma=\frac{(l+1)u'/u-(m+1)v'/v}{h},\qquad
 Q=\sigma'+\sigma^2+\mu,\qquad Q_0=J^2 Q ,
$$
with primes denoting original angular derivatives. Let
$$
 L_0=-\partial_\theta^2+V_0,\qquad
 V_0=-\mu\quad\text{on the circle},\qquad
 V_0=1/4-\mu J^2\quad\text{on the line}.
$$
Both $V_0,Q_0$ are real bounded. On the circle $Q_0$ is nonzero
as a function because $Q=A''/A+\mu$ for positive periodic
$A=(u^{l+1}/v^{m+1})^{1/h}$.
On the line it is bounded away from zero at infinity by the
positive limits in diamond-end.md §4. Its zeros in either case
are isolated by real analyticity, with no order restriction.

Set
$$
    \Psi=B(X+r U/c),\qquad
    \mathcal A(D)=Q_0+\frac{d}{\Lambda(D)}L_0,\qquad
    \kappa=\frac{4k^2c}{p}>0.
$$
Then
$$
 \mathcal A(D)\Psi=
       \kappa\left(1-\frac{d}{\Lambda(D)}\right)sW^2 B U+e_1,
 \qquad \|e_1/(sW)\|_q=o(N),\qquad \|W\Psi\|_q\asymp N .
                                                               \tag{S2}
$$
To see this multiply (S1) by $-4 d J^2 B/(h p)$.
The factorization (F1)–(F2) of diamond-gauge.md and the
coordinate changes there and in diamond-end.md show
$$
 -\frac{4 d J^2 B}{h p}\mathcal B_P f
              =\mathcal A(D)(B f).
$$
This is the identity for the operator divided by $\Lambda(D)$,
which commutes with all these angular operations. In particular
$\rho$ was chosen before taking the Mellin transform and there
is no exponential norm loss. Directly
$$
 -\frac{4d}{h}\mathcal B_1
       =1-\frac{d}{\Lambda(D)} .
$$
Now insert $T=4k^2c-P/c$ to obtain (S2), including its positive
sign and coefficient. The norm comparison follows from
$X=2Z+E$, $U=Y+E$, the estimate on $E$ and $r=O(R)$.
All angular operations may be computed on compact subintervals
before applying the resulting norm estimates. The cutoff solution
and its fixed radial and $\theta$ derivatives belong to the weighted
spaces by flatness of the inputs and the endpoint decay of $B$.

## 4. The three-ray multiplier

For $z=q+i\tau$ put
$$
                    F(z)=1-\cot(\pi z/4).
$$
On this line it is a bounded Fourier multiplier. The three-ray
comparison of diamond-weight.md §3, with the same proof for
real $q=4j+1/2$, yields
$$
                   \|WB(Y-F(D)Z)\|_q=o(N).                \tag{S3}
$$
Indeed on the homogeneous triple generated from its middle
value, $Z$ has coefficient $2\sin(\pi z/2)$ and $Y$ has
coefficient $2(\sin(\pi z/2)-1-\cos(\pi z/2))$. Their ratio
is $F(z)$. The boundary errors for the sharp cutoff at $R$ are
$O(R^{-q})$ in transformed $L^2$ by solving from the stable
end of the three rays. Passing to the common smooth cutoff costs
$O((2/R)^q)$ in the original norms. The bounded multiplier
acts on the full log radial line.

Thus (S2) implies
$$
 \mathcal A(D)\Psi=\tfrac{\kappa}{2}s W^2 F(D)\Psi+e_2,
              \qquad \|e_2/(sW)\|_q=o(N).                  \tag{S4}
$$
In fact $B U=B(Y+E)$ differs from $F(D)\Psi/2$
by $o(N)$ after the $W$ weight. The term with $d/\Lambda(D)$
in (S2) is also negligible: upon moving $s$ out of the inverse
its symbol is $d/\Lambda(q+1+i\tau)=O(q^{-2})$. Throughout,
the angular weights commute with these radial multipliers.
In the stronger weight $n=q+1/2$ we use (S2), not (S4), to
obtain
$$
                 \|\mathcal A(D)\Psi\|_n\le C\sqrt R\,N .
                                                               \tag{S5}
$$
Here the leading input $sW^2 B U$ is supported in $s<R$.
The error in (S2) is likewise directly estimated for $s<R$,
with the negligible cutoff tail for $s\ge R$ justified separately
in diamond-sign-tail.md.

## 5. The shifted sign

Use complex pairings linear in the first argument. Take the real
part of the inner product at weight $n$ with $M(D)\Psi$, where
$$
                       M(z)=\tan(z-n).
$$
On the $n$ line this is $i\tanh\tau$. It is bounded holomorphic
between the $q$ and $n$ lines and on a slightly larger strip.
Acting on $\Psi$ the two definitions on those lines give the
same function. Indeed in the Mellin variable the transform of
the smooth cutoff input has rapid decay on vertical lines,
uniform on this compact range of real parts for fixed $n$ by
flatness and integration by parts. Move the line in the inverse
integral, testing against angular Hilbert vectors if needed.
In particular $\|W M(D)\Psi\|_q\le C N$.

In the pairing of (S4) one factor $s$ precisely shifts both
weights from $n$ to $q$. The error pairing is $o(N^2)$ since
$\|e_2/(sW)\|_q=o(N)$. On the $q$ line
$$
       \Re\big(F(q+i\tau)\overline{M(q+i\tau)}\big)
                                      \ \ge c_1>0             \tag{S6}
$$
uniformly. To verify it write $a_0=\pi q/2\bmod 2\pi=\pi/4$,
$b=\pi\tau/2$. The real part is
$$
 \frac{\sinh b\,\sinh(2\tau)
        -\sin(1)\big(\cosh b-\cos a_0-\sin a_0\big)}
      {(\cosh b-\cos a_0)(\cosh(2\tau)+\cos(1))}.
$$
The denominators are positive. For $b\ge0$,
$\cosh b-1\le (b/2)\sinh b$, and $\sinh(2\tau)\ge 2\tau$
when $\tau\ge0$. As $\cos a_0+\sin a_0>1$, the numerator is
strictly positive. The expression is even and tends to one at
both ends. This proves (S6).
Consequently Plancherel in $\log s$ on the right side of (S4)
gives, for large $n$,
$$
 \Re\langle\mathcal A(D)\Psi,M(D)\Psi\rangle_n\ge c_2 N^2 .
                                                               \tag{S7}
$$
This uses $k>0$ essentially through $\kappa>0$.

## 6. The unshifted sign

We first show, uniformly for $z=n+i\tau$ at large $n$, that
$$
     \langle L_0 f,f\rangle\ge
                    -C \|\mathcal A(z) f\|_2^2 .             \tag{S8}
$$
If the inequality failed for arbitrarily large $n$ and constants
$C\to\infty$, normalize counterexamples to $\|f\|_2=1$.
The negative form implies $\|f'\|_2$ uniformly bounded and
$\|\mathcal A(z)f\|_2\to0$ because $V_0$ is bounded below.
Thus $Q_0 f\to0$ in $H^{-1}$ since
$|d/\Lambda(z)|=O(n^{-2})$ and $L_0:H^1\to H^{-1}$ is bounded.
A subsequence converges strongly in $L^2$ locally by compactness.
Its limit is supported on the discrete zero set of $Q_0$, hence
is zero. This is impossible on the circle. On the line the
negative form also implies
$\mu\int J^2 |f|^2>1/4$ since $V_0=1/4-\mu J^2$.
Local convergence to zero and $J\to0$ at infinity contradict
this last inequality. This proves (S8).

Finally on the $n$ line the real multiplier $Q_0$ contributes
zero to the real part of the pairing. The coefficient of the
form of $L_0$ in the real part is
$$
   -d(2n+m+l)\frac{\tau\tanh\tau}{|\Lambda(n+i\tau)|^2},
$$
which is nonpositive and of modulus $O(n^{-2})$ uniformly in
$\tau$.
By (S8), Plancherel and (S5) we conclude
$$
 \Re\langle\mathcal A(D)\Psi,M(D)\Psi\rangle_n
       \le C n^{-2}\|\mathcal A(D)\Psi\|_n^2
       \le C R n^{-2}N^2 .
$$
This contradicts (S7) and proves the theorem, subject only to
the quantitative remainder estimates proved in the companion
diamond-sign-tail.md.

The proof does not require angular coercivity for a fixed real
frequency. Even if $Q_0$ vanishes to high order, (S8) uses only
a compactness argument on the negative form directions. If
$Q_0$ vanished identically, that step would fail. A common simple
zero of both coefficients or a zero of $v$ in the open interval
can also prevent the endpoint argument. These cases cannot be
discarded by invoking the signed multiplier alone.
