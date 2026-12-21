# Compression for both physical phases at the highest logarithms of each power

## HC1. The rows and scope

Use HL, K1–K3, L1–L2 and LM at an actual matching jet background of sufficiently high finite grade (or at all orders). We assume the true leading coefficient $c$ and $\omega=\Im(\bar c c')$ have the evenness and nondegeneracy of LM1. In particular $c$ is even, $\omega$ is odd, and $|c|$ and $|\omega/\sin\theta|$ have positive lower bounds. The wall velocities are real, even in $\theta$ and have zero jets through order $M+3$. We will also treat the corresponding complexified estimates on a sufficiently small fixed strip with nonvanishing margins. All graph coefficients through five and the field scaling are as in HL1.

In the singular face part of $(n\pi/2)\dot y_n$ keep at each relative order $0\le i\le n$ the coefficient of
$$
                          s^{-n+i}(\log s)^{\lfloor i/4\rfloor}.
                                                              \tag{HC.1}
$$
Thus we retain the highest log allowed by the recurrence at **every** power down to $s^0$, including both transverse orders two and three, with the actual angular differentiations and both phases. Relative order $1\bmod 4$ contributes zero. All face coefficients through relative three are retained. The resulting integral rows are called $H_n^E,H_n^Q$. The integrals can be taken on the half-line for the finite expressions with Gaussian profiles below or cut off as at the end of HL6.

**Theorem HC.** Let $M\ge 10$ be even. On the buried face alone one can prescribe $H_n^Q$ for $8\le n\le M$ even, keeping $H_2^Q,H_4^Q,H_6^Q$ zero. In a second version using a **single signed analytic** velocity one can simultaneously prescribe these chamber rows and $H_n^E$ for $10\le n\le M$, $n=2\bmod4$, keeping all available rows below eight zero. Both prescriptions are of the full complex pair on the angular circle. They admit the following estimates.

* Scale by $s=\delta t$ and use physical speeds $h(s,\theta)=P(t,\theta)$ with $\delta>0$ sufficiently small and fixed. In the buried-only version the profile is on $s>0$ in $h(-s,\theta)$. The output normalization is multiplication of row $n$ by $\delta^{n-1}$. If $F$ is the normalized prescribed vector, one may take
$$
 \begin{split}
 \sup_{|t|\le1/2}\|P(t,\cdot)\|_j+
 \sup_{t\in\mathbb R}\|\partial_t^dP(t,\cdot)\|_j
       &\le C_{j,d}(\delta)\,M^{C_d} C^M\|F\|_{j+j_*}.
 \end{split}                                                     \tag{HC.2}
$$
Here $\|\cdot\|_j$ means fixed real angular $C^j$ norms, or such norms on a sufficiently small fixed strip, with the maximum over row labels. The integer $j_*$ is fixed independently of $M,j,d$. The base $C$ is independent also of $\delta$ for all sufficiently small $\delta$ (with $b>0$ fixed). The profiles are entire in $t$ and depend real linearly on the rows. In the buried-only version the unused continuation past the edge need not represent any graph speed there, and one uses zero on the exposed part.
* For targets supported on $M-6<n\le M$ with unscaled norms at most $C_{0,j}C_0^M$, these estimates give summable costs on a common signed analytic disk and in each fixed real order on choosing $\delta$ small enough, as in HL6. In the buried-only version the real estimates on the separate piece apply through any fixed order once $M$ is sufficiently large.

These are estimates on the specified portion of the actual linear derivative. They do not estimate the lower log coefficients at the various powers, the lower free responses in the inner pairing, or the global and retuning errors. No control of the full matching equations is inferred here.

## HC2. Computing the retained coefficients

At each $4j$ put $\ell=n-4j$ and use $A^\sigma_{n,j}$ in (HL.1). At the two following nonzero orders, $4j+2$ and $4j+3$, the log power $j$ of the singular function comes from the relative-two and relative-three corrections for the test of order $\ell$, times $A^\sigma_{n,j}$. Indeed choose exchange parity $\epsilon_n$ at every relative degree in the exterior, and $\epsilon_n(-1)^i$ at degree $i$ in the chamber. The first follows by symmetry. For the second, the two chamber graph coefficients of order $k$ are in ratio $(-1)^{k+1}$ and the term of degree $k$ in the angular potential has exchange parity $(-1)^k$. As in LM2, the recursion therefore permits that parity at every degree, by projection. The possible homogeneous angular sine at relative two has the opposite parity. When $\ell=2$ the degree at relative two is zero and the angular Dirichlet problem there is invertible. Relative three is nonresonant. By HL2 there is no term of log degree $j$ at $4j+1$. Consequently the two corrections are as stated even when the singular test has lower logarithms, since differentiation of a radial log cannot increase its power. Through degree three relative to a given leading term the graph has no first-order correction. These arguments use exactly the singular conventions with the free sine of opposite parity omitted. If a previous order has coefficient zero this assertion still applies, with the corresponding top terms zero. In particular $A^\sigma_{n,j}=0$ at $\ell=2$ for $n>2$.

For a real moment $V(\theta)$ use the operators
$$
 \begin{split}
   M_0^\ell(V)&=2\ell c V,\\
   M_2^\ell(V)&=\frac{\ell}{2(\ell-1)}L_0(cV)
                                      -\frac\ell6 V L_0c,\\
   M_3^\ell(V)&=-\sqrt2\left(\frac{\ell}{2(\ell-1)}Y(cV)
                                      -\frac\ell6 V Yc\right)
                                    +2\ell(\ell-8)h_4 cV,
 \end{split}                                                     \tag{HC.3}
$$
where $Y=\partial_\theta^2+1/4$, $L_0=b^2+Y$ and $h_4=-\sqrt2/192$. Use $M_3^\ell$ only when $\ell\ge4$.

The first two formulas are (L.3) at order $\ell$, including $\ell=2$ by the degree-zero correction of (HL.3), for which the cosine is constant. The order-two cubic graph correction does not affect the derivative at the ray. At order three the potential terms have exactly the ratio in L2 with $Y$ in place of $L_0$, since the relative-three equations use the linear part of $(1+(p+q)/\sqrt2)^{-2}$ and no relative-one term. The calculation works also for $\ell=4$ by the two nonzero divisors in BL2. To check the remaining term, the fourth-order graph correction to the exterior regular field is
$$
       -2h_4 c\,r^5(\cos 5\phi+\sin 5\phi).
$$
That to the singular test with leading positive sine has angular factor
$$
        -\ell h_4\psi\,[\cos((3-\ell)\phi)+\sin((3-\ell)\phi)] .
$$
These cancel the two traces, since $\sin((3-\ell)\pi/2)=\epsilon_\ell$. Their derivative products at the first ray contribute $-10\ell h_4 c V-2\ell(3-\ell)h_4 cV$. The derivative of the leading term evaluated on the moved ray has no linear correction in the graph angle, and the conormal factor first changes at relative four. This proves (HC.3), including the displayed parallel part.

The regular pressure through relative three uses only $c$ and the vanishing fourth free coefficient, and all its logarithms are absent at the grades in question. Thus the retained terms at $4j+a$, $a=0,2,3$, are $A^\sigma_{n,j}M_a^\ell$ applied to moments against $s^{-\ell+a}(\log s)^j$ of the following velocities:
$$
   \begin{array}{ll}
        E :& -2 h(s,\theta)\qquad (n=2\bmod 4),\\
        Q :& -(-1)^a h(-s,\theta)+\epsilon_n h(s,\theta).
   \end{array}                                                    \tag{HC.4}
$$
For the chamber use (L.2) on the first three relative corrections of the $\ell$ test and the signed velocities in (K.6). Here $\epsilon_\ell=\epsilon_n$. For $\ell=2$ the constant term at angular degree zero reflects in the same manner as (HL.3), and has zero derivative on the ray. No power is included past $s^0$. Although the singular angular function at relative order $n$ can contain a constant-degree logarithmic term, the above prescription covers what is needed. For $n=2\bmod4$ that order follows from the correction at $\ell=2$, and for $n=0\bmod4$ the coefficient at relative order $n$ of log power $n/4$ vanishes because the zero-degree angular Dirichlet problem is invertible. In the latter case there is no $M_0^0$ term.

## HC3. A finite set of scalar kernels

For each sign take $X=t^{-4}$, $D=-\sigma(2b^2/(15\pi))\delta^4$, $L=\log(\delta t)$ as in HL3. Use the sums over $\ell=n-4j\ge 2$
$$
 \begin{split}
    g_n&=\sum \frac\ell n C_{n,j},&
    f_n&=\sum\frac{\ell(n-1)}{n(\ell-1)} C_{n,j},&
    z_n&=\sum \frac{\ell^2}{n^2} C_{n,j},\\
    C_{n,j}&=A^\sigma_{n,j}\delta^{4j}t^{-\ell}L^j .
 \end{split}                                                      \tag{HC.5}
$$
These are scalar kernels with indices, not angular functions. In particular $g_n$ is just (HL.6). The normalized rows of HC1 are linear combinations of moments with these kernels. Write $[K]_{n,a}$ for the integral over $t>0$ against the velocities in (HC.4) with $P(\pm t)$ in place of $h(\pm s)$. Put
$$
   G_n=[g_n]_{n,0},\quad
   R_n=[t^2g_n]_{n,2},\quad T_n=[t^2f_n]_{n,2},\quad
   U_n=[t^3g_n]_{n,3},\quad V_n=[t^3 f_n]_{n,3},\quad
   W_n=[t^3 z_n]_{n,3}.
$$
The last three are not used for $n=2$. By (HC.3)–(HC.4) the normalized row divided further by $n$ is
$$
 \begin{split}
       2 c G_n
           &+\delta^2\left(\frac{L_0(cT_n)}{2(n-1)}
                                       -\frac{R_n L_0c}{6}\right)\\
           &+\delta^3\left[-\sqrt2\left(\frac{Y(c V_n)}{2(n-1)}
                                 -\frac{U_n Yc}{6}\right)
                           +2h_4 c(n W_n-8 U_n)\right].
 \end{split}                                                      \tag{HC.6}
$$
The odd order is absent for $n=2$.

## HC4. The scalar rank, including all index collisions

First use one sign and the **same** test velocity on one ray for all moment labels, disregarding the factors in (HC.4). Group kernels by their leading power $t^{-k}$. Call $y=D L/X$. After removing $t^{-k}$, the odd group $k=n-3$ consists of
$$
                       t^3 g_n,\quad t^3 f_n,\quad t^3 z_n
$$
with that factor removed, and the even group $k=n-2$ consists of
$$
                       g_{n-2},\quad t^2g_n,\quad t^2f_n
                                                               \tag{HC.7}
$$
with the same rule. Use all even indices through $M$, including fictitious exterior indices when specifying scalar moments. The even group $k=0$ contains just $t^2 g_2=t^2 f_2=1$ and the last $k=M$ has only $g_M$.

In either three-entry list retain the first entry at $n=4,6$, the first two at $n=8,10$ and all three at $n\ge12$. This is a basis for each list. To see it put
$$
      C_n=\frac{(n-4)(n+2)(n-6)}{4(n-1)(n-3)},\qquad
                        B_n=C_n C_{n-4}/2 \quad(n\ge 8).
$$
Take $C_2=0$ by exception, and $B_2=B_4=B_6=0$. The order-zero coefficients in $y$ are one. The next coefficients of $g_n$ after removal of $t^{-n}$ are $C_n,B_n$. This follows from the first two transitions in (HL.1), with exact truncation for $n=4,6,8,10$. For $f_n$ these coefficients carry the additional factors $(n-1)/(n-5),(n-1)/(n-9)$ respectively, and for $z_n$ they carry $(n-4)/n,(n-8)/n$.

The assertions for $n=4,6$ follow at once. For $n=8,10$ use $C_n-C_{n-2}=4/7$ in the even group and $4C_n/(n-5)>0$ in the odd group. No coefficients beyond first order in $y$ occur in these groups. At $n\ge12$ the odd determinant on the columns of orders zero, one, two is
$$
                     \frac{128 C_n B_n}{n(n-5)(n-9)}>0 .
$$
The even determinant is
$$
 \begin{split}
 \Delta_n
      &= (C_n-C_{n-2})\frac{8 B_n}{n-9}
                   -(B_n-B_{n-2})\frac{4 C_n}{n-5}\\
      &=\frac{2 C_n}{(n-5)(n-9)}
       \left((n-1)C_n C_{n-4}
                  -2(n-5) C_{n-2} C_{n-4}
                          +(n-9)C_{n-2} C_{n-6}\right).
 \end{split}                                                      \tag{HC.8}
$$
For clarity, multiply the parenthesis by $16(n-3)(n-5)^2(n-7)$. Expansion gives the polynomial in $x=n-12$ with coefficients
$$
    53760,\ 90720,\ 82752,\ 43224,\ 12192,\ 1440
$$
in the basis $\binom{x}{j}$ for $j=0,\ldots,5$. Thus both determinants are positive, tending respectively to $1$ and $3/8$ at infinity.

We establish a uniform analytic estimate on the matrices obtained by a further change of factor. Write $Z=X+D L$, $w=D L/Z$, so $y=w/(1-w)$. Each retained kernel has the form
$$
                 Z^{k/4} F_{n,a}(w)
                                                              \tag{HC.9}
$$
for a label $a$ in its group. All $F_{n,a}$ are holomorphic and **uniformly bounded in $n$** on a fixed small disk in $w$. For $g_n$ this follows from (HL.9). For $z_n$ use the square of the operator $(4X\partial_X+q)/(4r+q)$ in (HL.6), always holding the second argument fixed. Formula (HL.7) and Cauchy estimates on a smaller complex disk give the same uniform bound after dividing by $Z^{n/4}$. Here $n=4r+q$ as in HL3. Indeed on factoring out $(X+H)^r$, $X\partial_X$ at fixed $H$ becomes $r/(1+y)-y\partial_y$, where $y=H/X$ before substitution.

For $f_n$ one can instead omit the derivative in (HL.6), replacing $d_r$ there by
$$
                        \widetilde d_r
                =d_r\,\frac{4r+q-1}{4r+q}\frac{q}{q-1} .
$$
The new ratios $\widetilde d_r/\widetilde d_j$ give exactly the factor in (HC.5). In the expectation (HL.8) use the product variable there multiplied by an independent variable distributed as follows. It equals one with probability $(q-1)/q$ and has the beta distribution of parameters $((q-1)/4,1)$ with probability $1/q$. Its moment of order $j$ is $(q-1)(4j+q)/[q(4j+q-1)]$. The additional variable preserves the leading density estimates near one of HL3, because the point mass is positive and the continuous part gains one order there by convolution of negative logarithms. Thus the proof of (HL.7) gives the uniform bound also for this third kernel (including the second term of (HL.8) for $q=4$). The case $n=2$ is immediate. Factors $t^a$ merely change the extracted power of $Z$ and insert a bounded factor $(1-w)^{-a/4}$.

Within each group the change from $t^{-k}$ to $Z^{k/4}$ and $y$ to $w$ acts on the first one, two or three coefficient columns by a common triangular matrix of determinant one. In fact the new function is the old polynomial evaluated at $w/(1-w)$ times $(1-w)^{k/4}$. The nonzero determinant bounds just proved are unchanged. Cauchy estimates in (HC.9) now bound the entries above as well. Thus a uniformly bounded invertible row operation with uniformly bounded inverse puts the Taylor coefficients of each group of size $d$ in the form
$$
               F^*_{k,j}(w)=w^j+O(w^d),\qquad 0\le j<d\le3,
                                                              \tag{HC.10}
$$
with uniform holomorphic bounds on a common disk.

## HC5. A uniform three-fold estimate

Use the logarithmic contour $Z=e^{iv}$, $0\le v\le24\pi$, on which $X$ is solved near $Z$ as in HL4. More explicitly $L=\log\delta-\tfrac14(iv+\log(1-w))$ and
$$
                       w=D e^{-iv} L .
$$
For $\delta$ sufficiently small this is a contraction on a fixed small disk, with $|w|\le C|D|(1+|\log\delta|)$. Put $L_*=\log\delta-iv/4$. Normalize the $j$th kernel after (HC.10) by dividing by $D^j$. Its principal expression on this path is
$$
                            e^{i(k/4-j)v} L_*^j.                \tag{HC.11}
$$
The synthesis map of these expressions from Euclidean coefficient vectors to $L^2(0,24\pi)$ has lower bound $c(1+|\log\delta|)^{-2}$ independent of $M$. Indeed collect the Fourier series for each $j=0,1,2$ separately, giving functions of period $8\pi$ with orthogonal terms for that $j$. At the three points $v+8\pi a$ for $a=0,1,2$ the values of the total sum are the values of a quadratic at $L_*(v)-2\pi i a$. Lagrange interpolation on these separated points has norm bounded by $C(1+|\log\delta|)^2$. Integration over $0\le v\le8\pi$ proves the lower bound.

The difference of the normalized synthesis map from (HC.11) has norm bounded by $C|D|(1+|\log\delta|)^3$. In the terms of order $j$ use $|L-L_*|\le C|D|(1+|\log\delta|)$ and Fourier orthogonality. For the remainders group terms by $j,d$ and Taylor index $p\ge d>j$. Their coefficients varying with $k$ have absolute value at most $C_1^{p+1}$ by the uniform holomorphic bound. For each such $p$ sum the orthogonal Fourier terms first and then multiply by $D^{-j}w(v)^p$. This costs at most
$$
         C_2^{p+1}|D|^{p-j}(1+|\log\delta|)^p
$$
in operator norm. The sum is bounded as asserted since $j\le2$. Hence the synthesis of the actual retained scalar kernels has lower bound
$$
                c |D|^2(1+|\log\delta|)^{-2}
                                                              \tag{HC.12}
$$
on this path. The displayed factor allows for undoing the normalization by $D^j$.

Apply the propagation argument in HL4 on a larger fixed rectangle in $\log X$, from a real interval $I$ about one to the contour. It applies verbatim since the extra factors in (HC.5) are polynomially bounded in the index, and $|D|(1+|\log\delta|)$ is bounded. All analytic upper estimates on the rectangle are $C^M$ with $C$ independent of small $\delta$. The resulting real-interval lower bound is
$$
                             c_I(\delta)e^{-C_I M}.             \tag{HC.13}
$$
One can take $c_I(\delta)$ at least a fixed positive multiple of a fixed positive power of $\delta$, by (HC.12). This proves quantitative independence for the one-ray lists of HC4.

## HC6. Restoring the signed velocities and building the profile

In the buried-only version the signs of the velocities multiply individual scalar rows by $\pm 1$ and do not affect the one-ray bound. In the signed version take the retained scalar labels of HC4 for $E$ and $Q$, including the fictitious $E$ labels calculated with $-2P(t)$ at every even index. On the negative ray in the dual combination there are only the $Q$ labels, each with its sign in (HC.4). Thus (HC.13) first controls their coefficients. Their contributions on the positive ray are bounded by $C^M$ times that coefficient norm. After subtraction the positive ray controls the exterior labels by the same argument with the other sign. This gives the joint lower bound $c'_I(\delta)e^{-C'_I M}$ in the two real intervals, with $C'_I$ independent of small $\delta$.

Consequently one can assign all the retained scalar moments arbitrarily by a single real profile, with the bounds of (HC.2) and no angular derivatives lost in this scalar step. Here are details about applying the construction in HL5. The uniform upper bounds on the two complex disks at $t=\pm 1$ and on the rest of the positive half-line are as in HL5, since all extra factors in (HC.5) are at most polynomial in $M$ times $1+t^3$ in absolute value. For the paired intervals use the polynomial in $t$ of degree at most $2LM+1$ constructed by the two Taylor approximations in $t^2$ in HL5. For the buried-only case one Taylor expansion suffices. The multiplication by $t^{2HM}e^{HM(1-t^2)}$ and comparison of the positive central term to the tail and Taylor errors in (HL.15) apply with this new real lower bound. Choose the same order of constants $H=A L$, then $I$ small, then $L$ large. With $A,I,L$ independent of $\delta$ the only change is that the comparison is automatic for $M$ above a threshold depending on $\delta$, because of $c'_I(\delta)$. At each fixed $\delta$ enlarge $L$ for the finitely many smaller $M$ as necessary, absorbing the cost into $C_{j,d}(\delta)$ of (HC.2). For buried-only profiles one may include a fixed nonnegative cutoff supported in $(1/3,2)$, identically one on the central interval $|t^2-1|\le1/4$. It only decreases the tail error and gives a smooth buried speed with zero exposed variation. For the signed version a smooth cutoff equal to one near zero and on both central intervals is also permissible for the local integrals. In each case the entire profile before any cutoff satisfies the stated bounds. The right inverse is a matrix independent of angle, so applies to angular data pointwise in every indicated norm.

We record explicitly how the omitted low scalar labels in HC4 are recovered. For each exterior group the linear relations of kernels are relations of moments, because the velocity is common. In both versions for the chamber the omitted odd labels are recovered in this same way, as the odd group uses just one index $n$. The even chamber group $n=4,6$ has a velocity sign difference between $G_{n-2}$ and $R_n,T_n$ on the positive ray. The even chamber group $n=8,10$ has the same issue in the expression of $T_n$ in terms of $G_{n-2},R_n$. Write the kernel identity as
$$
                  t^2 f_n=\lambda g_{n-2}+\mu t^2 g_n .
$$
For $n=4,6$ take $\lambda=1,\mu=0$, and also use the identical formula for $t^2g_n$. When $n=8,10$ the constants are determined by the two coefficients of orders zero and one in $y$ in HC4. The chamber moment identity has the extra summand
$$
       \lambda(\epsilon_n-\epsilon_{n-2})
                      \int_0^\infty g_{n-2}^{-}(t)P(t)\,dt .
$$
It is absent in the buried-only version. In the signed version the integral is a known linear combination of exterior moments. Indeed for $n=4,6,8$ the kernel is just $t^{-(n-2)}$. For $n=10$ it belongs to the two-dimensional span of the exterior kernels $g_8^+$ and $t^2g_{10}^+$, since the first log coefficient of $g_8^-$ is that of $g_8^+$ with sign reversed and the two exterior kernels span both powers by HC4. The conversion does not divide by the scale since both signs use opposite $D$'s of equal magnitude. Thus all omitted labels in the signed version are given by fixed bounded coefficients. There is no reliance on independence of the two signs of the log chains on a single ray.

## HC7. Solving the two physical components

Use all the retained exterior scalar labels first and then the chamber labels. In each family take zero targets at the low indices through six, and for exterior fictitious equations set the targets zero also. The fictitious exterior equations simply use (HC.6) with velocity $-2P$ as above. Set all retained labels needed through index six equal to zero, including $G_2,G_4,G_6$ and the constant kernel at index two. The relations of HC6 then make the low rows zero in both families.

At $n=8,10$ put $R_n=0$, and take $T_n$ as determined in HC6 by the earlier $G_{n-2}$ and the known exterior data. At $n\ge12$ one can put $R_n=T_n=0$ regardless of earlier data. At each $n\ge8$ both $U_n,V_n$ are available. At $n=8,10$ use the value of $W_n$ dictated by the two others. At $n\ge12$ set $W_n=0$. Only the parallel part of (HC.6) uses $W_n$.

For a complex pair $B$ use the projection $\Im(\bar c B)$ and subtract the known even part. Its remaining odd contribution in (HC.6) is
$$
       -\sqrt2\delta^3\left[
                  \omega\left(\frac{V_n}{n-1}\right)'
                   +\omega'\left(\frac{V_n}{2(n-1)}
                                      -\frac{U_n}{6}\right)\right].
                                                              \tag{HC.14}
$$
This expression follows by the product rule, including the full two angular derivatives in (HC.3) and $\Im(\bar c c'')=\omega'$. The two functions $X_1=V_n/(n-1)$ and $X_2=V_n/(2(n-1))-U_n/6$ are independent. For any real even right side $f$ solve $\omega X_1'+\omega' X_2=f$ by taking $X_2=a+b_1\cos\theta$ interpolating $f/\omega'$ at $0,\pi$, and integrating $(f-\omega' X_2)/\omega$ from zero. The integrand is regular odd and periodic, giving an even periodic primitive. At the simple zeros the division is bounded in any fixed order by one more derivative, by integrating the first derivative of the numerator on the segment from that zero. This holds also on a small fixed closed strip with the assumed margins, using the holomorphic complexifications of the two real components. The cost for $U_n,V_n$ is thus polynomial in $n$ times a constant depending on $\delta$ and the fixed background. Finally $2cG_n$ in (HC.6) restores the parallel component by the real projection divided by $2|c|^2$, with the same nonvanishing margin.

This does not incur a growing chain of angular derivative losses. Only the equations at $8,10$ use omitted labels recovered from preceding equations, and exterior data are used in these low chamber equations only. At each step we need at most two extra angular derivatives to evaluate the even part, one in the transverse solution, and two for the odd component of the parallel projection. For example $j_*=30$ suffices for the finitely many linked low steps and every higher one. All remaining factors are bounded by a fixed polynomial in $M$ times $C_j(\delta)$. Applying HC6 proves (HC.2). For the high targets in HC1 the normalized data have the additional factor at most $\delta^{M-6}$ for $0<\delta<1$. On returning to physical scale a derivative of fixed order $d$ costs $\delta^{-d}$. This proves the summability assertion.

The proof treats the $\lfloor i/4\rfloor$ coefficients by their true combinations, and in particular it controls arbitrarily many powers of the logarithm without assigning them independently. It supplies no small relative bound on the **other** coefficients. Even a fixed small factor multiplying a generic exponential cost cannot justify a perturbation of this inverse uniformly in grade. The actual extension to lower logs and bulk terms remains open.
