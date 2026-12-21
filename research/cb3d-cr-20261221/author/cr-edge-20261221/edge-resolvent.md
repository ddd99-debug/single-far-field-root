# Both confocal indicial sequences and the improved displacement threshold

## KR1. Scope

**Theorem KR.** In the physical setting of Theorem K, replace (K2) by the weaker hypothesis
$$
 |H(-x,\theta)|\le C\exp\!\left(-\frac{c}{x\log(1/x)}\right)
           \qquad (0<x<x_*,\ \theta\in S^1),                    \tag{KR1}
$$
where $H$ is the actual transverse graph after the confocal change (K1). Then a physical mirror match is still impossible.

Here $x$ in (KR1) is the scalar distance parameter on the buried arm. The condition measures the whole displacement, including its angular mean. The proof uses no estimate on angular analyticity. It permits arbitrary sign changes of the displacement and zeros of the pressure coefficient. The argument below replaces K4 and modifies the reciprocal variable in K5. It uses both families of exponents satisfying $2\cos(\pi P/2)=1$.

Suppose there is a match. Use K1–K3 with
$$
          \delta(x)=C_1\exp[-c_1/(x\log(1/x))],
          \qquad C_1>C,\quad 0<c_1<c .
$$
Those steps need only that $\delta$ is a strict increasing majorant, that $\delta(x)/x$ increases for small positive $x$, and that $\delta$ is smooth and flat at zero. Thus for **each** fixed angular index (K8) gives a holomorphic $D$ in (K6), including local neighborhoods of each nonzero point of the two curved edges. It is flat to all orders with bounded derivatives, and
$$
     D(z_+(x))+D(z_-(x))-D(x)=O(\delta(x)),
               \qquad z_\pm(x)=\delta(x)\pm ix.                 \tag{KR2}
$$
These estimates follow from the true field on full fluid circles as in (K3)–(K9).

## KR2. Two sequences of moments

Set $t=1/x$, $T_0(t)=t$ and
$$
        T_\pm(t)=\frac{\pm i}{z_\pm(x)} .
$$
For large $t_0$ these are disjoint curves in a horizontal strip, oriented by increasing $t\ge t_0$, with strictly increasing real parts and $T_+$ above the real axis, $T_-$ below. All three lie within $|\arg T|<\pi/8$. For each fixed derivative order, including zero, the differences $T_\pm(t)-t$ and their derivatives are bounded by
$$
             C\exp[-c\,t/\log(e+t)].                             \tag{KR3}
$$
Constants here and below may decrease in the exponent and increase outside. This follows by differentiation, since polynomial losses can be absorbed in (KR3).

Define a complex measure $\mu$ with densities relative to complex $dT$ on the three curves respectively
$$
   A(T)=T^{-1}D(i/T),\qquad B(T)=T^{-1}D(-i/T),
       \qquad -C_0(T)=-T^{-1}D(1/T).                            \tag{KR4}
$$
Use $b_+(t),b_-(t),b_0(t)$ for the densities relative to real $dt$, including the factors $T_j'(t)$. Each is rapidly decreasing with its fixed-order derivatives. From (KR2) and (KR3),
$$
             \left|\sum_j b_j(t)\right|
                          \le C\exp[-c\,t/\log(e+t)].             \tag{KR5}
$$
One does not have this estimate on the individual densities.

Let
$$
       H_\mu(s)=\int T^s\,d\mu(T)
$$
with the principal powers. This is entire by rapid decay. Write $\alpha=2/3,\ \beta=10/3$. For $P=\alpha+4n$ or $\beta+4n$, $n=0,1,\ldots$, substitution of $q=\pm i/T$ or $q=1/T$ gives, with $x_0=1/t_0$,
$$
 \begin{split}
 H_\mu(P)
 &= e^{i\pi P/2}\int_0^{z_+(x_0)}q^{-P-1}D(q)\,dq
       +e^{-i\pi P/2}\int_0^{z_-(x_0)}q^{-P-1}D(q)\,dq
       -\int_0^{x_0}q^{-P-1}D(q)\,dq .
 \end{split}
$$
The first two paths deform onto the last followed by fixed paths to their endpoints away from zero, as justified in (K13). The radial term cancels for both sequences. Hence
$$
                |H_\mu(P)|\le C R^P                              \tag{KR6}
$$
for fixed finite $R\ge1$. We next recover an analogous geometric bound at every nonnegative integer.

## KR3. A half-plane estimate

We give the details for later use in two different half-planes. Suppose $a$ belongs to a half-plane $\Re a>A_0$, $\Im a>A_0$ or $\Im a<-A_0$ with $A_0$ sufficiently large. Let $K_a(T)$ and $\partial_T K_a(T)$ be bounded by $C(1+|a|+t)^M$ on the line segments joining $t$ to $T_\pm(t)$, where $M$ is fixed and nonnegative. For any integer $m\ge1$,
$$
 \begin{split}
 \left|\int(T/a)^m K_a(T)\,d\mu(T)\right|
 &\le C(1+m)(1+|a|)^M (2/|a|)^m
           \int_{t_0}^\infty t^{m+M}e^{-ct/\log(e+t)}\,dt .      \tag{KR7}
 \end{split}
$$
Indeed combine the three densities at common parameter $t$. The value at $t$ of the integrand function multiplies their sum (KR5). Bound each difference to that value by the derivative on its joining segment times the length (KR3), where $t/2<|T|<2t$ and the individual densities are bounded. This proves (KR7).

Take $m$ to be the largest positive multiple of four below $\epsilon |a|/\log(e+|a|)$ for large $|a|$, with fixed sufficiently small $\epsilon>0$. Then the right side in (KR7) is bounded by
$$
                        C e^{-c'|a|/\log(e+|a|)} .                \tag{KR8}
$$
To check this, retain half the exponential in the integral for integration and bound the supremum of the other half times $t^{m+M}$ by $[C(m+M)\log(e+m+M)]^{m+M}$ as in J3. After taking out the fixed $M$ powers the bound is polynomial in $1+|a|$ times $(C'\epsilon)^m$. This gives (KR8).

A holomorphic function in any of these half-planes with the uniform estimate (KR8) at infinity must vanish. To see it, shrink the half-plane by an inward translation so that the function extends near every finite boundary point of the new half-plane and is bounded there and inside. Normalize its supremum to be at most one. If the function is nonzero choose an interior nonzero value and map the unit disk conformally onto this half-plane, sending zero to the chosen point. The circular means of the logarithm of the modulus are bounded below by the logarithm at the center by subharmonicity. Fatou's lemma applied to the nonnegative negative logarithm therefore gives a finite boundary integral of the negative logarithm against harmonic measure. In the real coordinate $y$ along the line that measure has density comparable to $(1+y^2)^{-1}$ by the fractional linear map. Estimate (KR8) contradicts finiteness since $\int^\infty dy/(y\log y)$ diverges. This proves the uniqueness assertion.

## KR4. The two-sequence kernel

On $|\arg v|<\pi$ with principal powers set
$$
                 \mathcal K(v)=\frac{v^\alpha-v^\beta}{1-v^4}.
$$
The singularity at $1$ is removable and the other poles in the sector are $\pm i$. For $\Re a>A_0$ sufficiently large define
$$
 \begin{split}
 I(a)&=\int \mathcal K(T/a)\,d\mu(T),\\
 J(a)&=\sum_{n=0}^{\infty}
    \left[H_\mu(\alpha+4n)a^{-\alpha-4n}
               -H_\mu(\beta+4n)a^{-\beta-4n}\right].
 \end{split}                                                       \tag{KR9}
$$
Both functions are holomorphic there. The series converges by (KR6). On all joining segments of KR3 one has $|\arg(T/a)|<3\pi/4$, $|a\pm iT|\ge1$ and $|a+T|\ge c(|a|+t)$ for large enough $A_0$. The kernel and its derivative in $T$ have the polynomial bound of KR3. In fact the factor $(1-v^{\beta-\alpha})/(1-v)$ and its derivative are bounded near $1$, and polynomially bounded away from $1$ in this smaller sector. The remaining denominator is $(1+v)(1+v^2)$ controlled by these distance estimates. Negative powers of $|v|$ in differentiating at small $v$ cost at most polynomial powers of $|a|$ since $t\ge t_0$. These bounds also justify local differentiation under the integral.

If $J_{<N}$ is the sum through $n=N-1$, finite geometric division yields exactly
$$
 I(a)-J_{<N}(a)=\int(T/a)^{4N}\mathcal K(T/a)\,d\mu(T).
$$
The choice $4N=m$ of KR3 gives (KR8). The series tail satisfies the same estimate by (KR6) with $|a|>2R$. Thus $I-J$ satisfies (KR8) throughout the large right half-plane, including directions approaching its vertical edges. We obtain
$$
                       I(a)=J(a) \qquad(\Re a>A_0).             \tag{KR10}
$$
Using both sequences removes the pole at $v=1$, so this argument works across the entire positive direction.

## KR5. Integers from Mellin integration

For real $a>0$ use the same integral to define $I(a)$ also for small $a$. Since $\alpha+\beta=4$, on $|\arg v|\le\pi/8$ we have
$$
            |\mathcal K(v)|\le C\min\{|v|^\alpha,|v|^{-\alpha}\}.
$$
It follows that $I(a)=O(a^\alpha)$ at zero and $O(a^{-\alpha})$ at infinity. Absolute Fubini and rotation of the $v=T/a$ ray to the positive axis give
$$
 \int_0^\infty a^{s-1}I(a)\,da
    = H_\mu(s)\int_0^\infty v^{-s-1}\mathcal K(v)\,dv
    = H_\mu(s)\frac{\pi\sqrt3}{2(2\cos(\pi s/2)-1)}
                    \qquad(|\Re s|<\alpha).                     \tag{KR11}
$$
For the rotation the end arcs vanish by the preceding estimate. For evaluation put $u=v^4$, $X=(\alpha-s)/4$, $Y=(\beta-s)/4$. The integral is
$$
 \frac14\int_0^\infty\frac{u^{X-1}-u^{Y-1}}{1-u}\,du
           =\frac{\pi}{4}\big[\cot(\pi X)-\cot(\pi Y)\big].
$$
Indeed split at one, invert the second part and expand $(1-u)^{-1}$ on $(0,1)$, obtaining the difference of the converging sums $\sum_{n\ge0}[(n+X)^{-1}-(n+1-X)^{-1}]$ and the analogous expression with $Y$. The sum is $\pi\cot(\pi X)$ by the elementary cotangent partial fractions, also obtained by integrating $\pi\cot(\pi z)X/(z^2-X^2)$ on expanding half-integer squares and summing residues. Since $\sin(\pi(Y-X))=\sqrt3/2$ and $\sin(\pi X)\sin(\pi Y)=(2\cos(\pi s/2)-1)/4$, this proves (KR11).

Split the left integral at a fixed $A_1>\max(A_0,2R,1)$. Its initial part is holomorphic for $\Re s>-\alpha$. The tail, using (KR10), continues meromorphically there as
$$
 \sum_{P=\alpha+4n}\frac{H_\mu(P)A_1^{s-P}}{P-s}
         -\sum_{P=\beta+4n}\frac{H_\mu(P)A_1^{s-P}}{P-s},
                  \qquad n\ge0 .
$$
The sums converge locally normally away from the listed poles by (KR6). Thus (KR11) holds meromorphically in that half-plane. At each integer $j\ge0$, the denominators $|P-j|$ are at least $1/3$, so the continued tail is bounded by $C A_1^j$. The initial part satisfies the same bound using $\int_0^{A_1}|I(a)|\,da/a<\infty$. The reciprocal multiplier on the right in (KR11) is uniformly bounded at all these integers. Consequently
$$
                     |H_\mu(j)|\le C' A_1^j \qquad (j\ge0).      \tag{KR12}
$$

## KR6. Three jumps and return to the physical wall

Set
$$
 C_\mu(w)=\frac1{2\pi i}\int\frac{d\mu(T)}{T-w},
 \qquad
 L_\mu(w)=-\frac1{2\pi i}\sum_{j\ge0}\frac{H_\mu(j)}{w^{j+1}} .
$$
The series converges when $|w|>A_1$. In each of the two half-planes $\pm\Im w>A_2$ with $A_2$ larger than $2A_1$ and the strip height plus one, the kernel $1/(T-w)$ and its $T$ derivative are bounded on all joining segments. Truncating the series at $j=m-1$, the exact integral remainder has integrand $(T/w)^m/(T-w)$ with factor $(2\pi i)^{-1}$. Apply (KR7)–(KR8) and the geometric tail from (KR12) in each of the two half-planes. Hence $C_\mu=L_\mu$ there. By analytic continuation this equality holds at large real part above $T_+$ and below $T_-$, respectively.

As in K5 the upper-minus-lower Cauchy jump across each oriented curve is its analytic density (KR4). In this case use $w=\pm i/q$ near the upper and lower curved edges of (K6). For $q=i/w$ near real large positive $w$, the derivative of $\Re q-\delta(|\Im q|)$ in the upward direction is positive along the upper graph since $\delta'=o(1)$. For $q=-i/w$ it is negative along the lower graph. Thus the thin missing upper band of (K6) maps between $T_+$ and the real axis, and the lower one between $T_-$ and the real axis. Each density extends locally across its curve at every finite large parameter by the strict physical clearance used for (K6). The jumps continue $A$ into the upper band by $L_\mu-C_\mu$ and $B$ into the lower by $C_\mu-L_\mu$. The central jump $-C_0$ then gives
$$
                        A(w)+B(w)=C_0(w)\quad(w\gg1\ \mathrm{real}).
$$
The uniform boundedness argument in K5 applies unchanged to each curve separately by (KR3), (KR4) and the bounded derivatives of $D$. Therefore $D$ continues to a punctured right half-disk with neighborhoods of both limiting rays away from zero and at most polynomial growth, now with $D(q)=O(|q|^{-1})$ in the new bands. We have proved $D(ix)+D(-ix)=D(x)$ there for every small positive $x$.

The twelve-quarter-turn recurrence and the Volterra inversion of K5 force $D=F=0$. The proof in K6 applies to all projected modes. In particular (KR1) implies the hypothesis of J4 since $x^{-1}/\log(1/x)$ dominates $x^{-2/3}/\log(1/x)$ even after the smooth comparison of coordinates in K6. The exact incidence and radiation forbid a flat full field, the exposed wall contains an open paraboloid patch, and its analytic continuation contradicts boundedness. This proves Theorem KR.

The threshold here arises from the harmonic measure divergence in KR3. Faster-than-polynomial decay of a smooth flat graph alone need not imply (KR1). Neither flatness alone nor a bound just on the angular variation at this rate has been converted into (KR1).
