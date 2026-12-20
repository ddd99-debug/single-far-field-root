# What any higher source mode can actually pay

HM author estimates. Use the real five- and six-carrier trials of rings.md, or any fixed finite number $N$ of distinct carriers there. We give an all-tail bound for a weighted test, then a constructive countercheck to using the optical identity without the disk term. The target is a real body as in (1) with a hidden graph over $r<a$ and aperture derivative zero from (S1). No slope or upper height restriction enters.

For the formulas below use length units $k=1$. Write $\lambda_m$ for the vector of complex Fourier coefficients at order $m\in\mathbb Z$, put $n=|m|$, and define
$$
 \begin{split}
    F_m(r)&=i^n J_n(r)+\sum_j L_m(r,c_j)\lambda_{j,m},\\
    D_m&=\int_0^a (|F'_m|^2+(n^2/r^2-1)|F_m|^2)\, r\,dr,\\
    I_m&=\tfrac12\int_{-1}^1
          \left|\sum_j J_n(c_j\sqrt{1-t^2})\lambda_{j,m}\right|^2\,dt
              -\Im\left[(-i)^n\sum_j J_n(c_j)\lambda_{j,m}\right].
 \end{split}                                                       \tag{S6}
$$
All $F_m$ refer to the **total** plane trace. In the optical formula the weights are from the **scattered** FF4. For a true wall,
$$
                      \sum_m I_m=0,\qquad \sum_m D_m<0 .            \tag{S7}
$$
Indeed the first equality follows from the optical theorem with $\Im F_\infty(e_3)=(16\pi^2)^{-1}\int |F_\infty|^2$. One direct derivation uses $\Im\int_{\partial B_R}\bar U U_r=0$ by the zero wall, the same identity for $p$, and the outgoing asymptotic. The imaginary part of the cross terms equals the imaginary part of $\int(\bar p\,v_r-v\,\partial_r\bar p)=-F_\infty(e_3)$ by exterior Green representation with the outgoing kernel. Insert (S1), use $t=\omega_x$ and azimuth from $e_3$, and divide the expression by $4\pi$. The Bessel formula follows by angular integration, valid also for distributional densities.

For the strict inequality apply conservation of the $x$ momentum
$$
              2\Re(\bar U_x\nabla U)-e_x(|\nabla U|^2-|U|^2)
$$
to $0<x<f(u),\ r<a$. The top contributes $\int n_x|\partial_n U|^2>0$ by the real graph and Cauchy uniqueness, and the bottom gives $2\pi\sum D_m$ because $U_x=0$ there. This is also required for each nonzero real projection separately by the same argument. It is precisely a hidden return condition, even though the vertical derivative at the aperture itself is zero. It would be incorrect to require the sign separately on each azimuth.

## 1. The joint price

For any fixed $\gamma>0$, there is a constant $C$ depending on the configuration and $\gamma$ for which, at all sufficiently large $n$,
$$
     I_m+\gamma D_m
       \ge C^{-n}|\lambda_m|^2-\frac{C^n}{(n!)^2}.                 \tag{S8}
$$
No restriction to the rows (S2) is needed. Pick $N$ distinct fixed testing radii $0<s_1<\cdots<s_N<a$. The matrix $(L_m(s_i,c_j))$ becomes
$$
             ((c_j^2-s_i^2)^{-1/2})+O(1/n)
$$
by dividing row $i$ by $d_n s_i^n$ and column $j$ by $c_j^{-n}$ per (S4). The limiting determinant is nonzero. To see this reverse the order of the columns and take out $c_j^{-1}$, leaving the kernel $\sum_{l\ge0}d_l s_i^{2l}c_j^{-2l}$. Every finite-series determinant is a sum by Cauchy–Binet of products of two ordered generalized Vandermonde determinants and positive coefficients. The two determinants for each set of exponents have like nonzero sign. Indeed a nonzero combination of $N$ increasing powers has at most $N-1$ positive roots by dividing by the smallest power, differentiating and using induction and Rolle's theorem. The sign is therefore constant on the connected ordered positive cone. The term for $0,\ldots,N-1$ alone is bounded below independently of truncation. This proves invertibility with cost at most exponential in $n$ before scaling.

For $n>\sqrt2 a+1$ the hidden integral $D_m$ controls the ordinary one-dimensional $H^1$ norm on compact interior subintervals and thus all these point evaluations. The incident rows are bounded by $C_1^n/n!$ from the Bessel series. Hence $|\lambda_m|\le C_2^n(\sqrt{D_m}+C_1^n/n!)$. The negative term of $I_m$ costs at most $C_3^n|\lambda_m|/n!$. Completing squares gives (S8). In particular a computed finite surplus for the joint test cannot be canceled by charging arbitrarily large norms to ever higher modes. An explicit certificate needs numerical thresholds and constants in addition to (S8).

## 2. An exact false positive for the optical test alone

Take five generic radii such that the four rings $1,2,4,5$ realize the nonsingular matrices for $p=2$ in rings.md. Use those four for a particular solution of (S2). The fifth ring supplies a homogeneous direction $v^{(n)}$ at every order with $v^{(n)}_3=1$ (indexing the ordered radii from one). Its other entries satisfy
$$
 v_j^{(n)}=
 \begin{cases}
 (c_j/c_3)^n(u_j+O(n^{-1})),&j=1,2,\\
 (c_3/c_j)^n(u_j+O(n^{-1})),&j=4,5.
 \end{cases}                                                       \tag{S9}
$$
To verify this put the indicated powers into the two-endpoint system for the unknowns and strip the row factors of §3 of rings.md. Divide the inner rows by the factors at $c_3$ for $a$ and the outer rows by those at $c_3$ for $b$. In the two complementary off-diagonal blocks the remaining ratios are $(c_j/c_3)^{2n}$ for the smaller radii and $(c_3/c_j)^{2n}$ for the larger. Both diagonal limits are nonsingular. In particular putting $u_3=1$ and $z_j=(b^2-c_j^2)^{-1/2}$, the outer block gives
$$
         \sum_{j=3}^5 z_j u_j=\sum_{j=3}^5 z_j^3 u_j=0,
                \qquad C_*=\sum_{j=3}^5 u_j\ne0 .
$$
The last inequality is the ordered Vandermonde test with exponents $0,1,3$.

Thus the far profile of this direction before multiplication by $(-i)^n$ is
$$
     \sum_j v_j^{(n)}J_n(c_j\sqrt{1-t^2})
       =\frac{(c_3/2)^n}{n!}(1-t^2)^{n/2}
                                     (C_*+O(1/n))
$$
uniformly, by the Bessel power series. The quotient of squared endpoint value at $t=0$ by mean squared norm on $[-1,1]$ is at least $c\sqrt n$, by $(1-t^2)^n\le e^{-nt^2}$. Minimizing the optical form over a complex multiple of this direction at that order therefore gains at least $c'\sqrt n$ for large $n$. Explicitly the linear functional from the endpoint has modulus the indicated endpoint value on the unit direction. The cross term from any fixed analytic baseline is $o(1)$ in the normalized far norm at that order, by Cauchy–Schwarz and decay of its far coefficients. The infimum of $|z|^2+\Re(bz)$ is $-|b|^2/4$.

Start, if desired, by adding to the four-ring solution the sum with middle coefficients $\lambda_{3,\pm n}=e^{-\delta n}$ for every $n\ge1$ and any fixed $\delta>0$, using (S9). These densities remain analytic, and the middle density no longer has a factorial bound. The baseline satisfies (S2) exactly and has a finite optical sum. Change just one sufficiently high order and its equal $J$ partner by an arbitrary complex multiple of the homogeneous direction. The optical sum has negative minimum and is unbounded above, so a finite coefficient makes it exactly zero. This preserves the prescribed unit plane, the two complete circles to the order (S2), and the exponential nonfactorial middle tail. No angular cutoff appears in this statement.

One can force actual failure of the disk sign simultaneously. On the minimizing real ray in the complex scalar coordinate take the farther zero of the total optical quadratic. Its normalized far amplitude has size at least $c n^{1/4}$ for large $n$. In source coordinates the change is at least $c n^{1/2}n!/(c_3/2)^n$. Thus (S8) makes the combined form tend to positive infinity on this sequence, since the other modes have a fixed finite sum. Hence the hidden sign is wrong on every sufficiently late exact optical repair. This supplies an exact test of the missing physical condition. It does not claim that *all* optical solutions on five arbitrary carriers fail. The optical sign and the hidden sign refer to the same incident wave and the same candidate.

In this calculation a candidate may be housed strictly in common material before checking its traces. For example use a signed-sphere graph with footprint radius $B>b$, having $v_a=\sqrt{1-a^2/B^2}>v_b=\sqrt{1-b^2/B^2}>0$, and initial height $X=L(t+v_a)(t+v_b)$, $t^2+r^2/B^2=1$, $L>0$. Both the sum and difference of the two branch heights are positive away from the fold, with the usual sign change only in the lower one. On the wall scale $x$ by a positive smooth factor in $u$ agreeing at $r=a,b$ with the inverse absolute radial slopes of the lower sheet. This gives slopes $-1,1$. It is a global fiber diffeomorphism and can break axial symmetry by angular dependence away from the two circles or by higher derivatives there, keeping $J$. The carrier circles remain strictly in the overlap. This housing checks location only. In particular it does not supply a zero wall for the synthetic field.
