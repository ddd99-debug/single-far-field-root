# No finite limiting ratio of the wall offsets at the true flat mirror crossing

Author argument. It uses the physical moment growth (B3) of **balance.md**, the local interpolation estimate (B8) there, the cylinder estimates of **signed.md**, and the midpoint and free transfer constructions of **edge-plane-turn.md**. The ordinary bound (U9) by itself would only exclude a range of ratios. Here we prove the inverse estimate required for every real finite ratio, including the case of a spectral value on the continuous spectrum of the angular strip.

## 1. Statement and reduction

Keep the geometry, normalization, physical field and true reflected zero sheet (U1) of **edge-plane-turn.md**. In particular $H$ has zero jet at $P$, the wall is $a=H(u,s)$ with fluid $a>H$, $V=\Re(\eta U_A)$ for one fixed phase, $V_{au}(P)\ne0$, and $V(a,H(a,s),s)=0$ for $a>\gamma(s)$ locally. The latter is a **true** wall condition, as follows for an exposed mirror match, not just a formal identity.

For every fixed $c\in\mathbb R$ there is a constant $\epsilon_c>0$ such that in every neighborhood there are points $u>0$ with
$$
                   |H(-u,s)-c H(u,s)|>\epsilon_c |H(u,s)| .      \tag{A1}
$$
In particular a uniform finite limiting ratio in this relative sense is impossible. The formulation tests zeros of the denominator too. It does not assume the offset is nonzero along an entire punctured neighborhood.

For $c=1$ this follows from (U2) of **edge-plane-turn.md**. Fix $c\ne1$, write $a_c=(1-c)/2$, and suppose for contradiction that the reverse weak inequality holds throughout a small half-neighborhood for a sufficiently small fixed $\epsilon_c<|1-c|/2$. Let $H_e,D,w,Q,L,g$ be as in (U3)–(U5) of that note. Taking $u\downarrow0$ gives
$$
           H(0,s)=0,\qquad \gamma(s)=0,\qquad
              H_e(0,s)=\partial_u H_e(0,s)=0 .                   \tag{A2}
$$
The midpoint coordinates are now exactly $b=a-H_e(u,s),y=u,\ell=s$. Their differential is orthogonal on the whole axis $b=y=0$. Comparison of the point on the graph with its rotated point therefore preserves both the radius and its polar angle from the $s$ axis. By (U1), for $u>0$,
$$
           w(u,0,s)=u H(u,s)\big(Q_u(P)+o(1)\big),\qquad
           L(u,s)=u D(u,s)\big(Q_u(P)+o(1)\big).
$$
Indeed $Q(u,H(u,s),s)=0$, and $q_o/u\to Q_u(P)$ after choosing positive slope as there. Since $|D-a_c H|\le\epsilon_c |H|/2$ and $|D|\ge |a_c||H|/2$, on a sufficiently small neighborhood we have
$$
                |L-a_c w(u,0,s)|\le C_c\epsilon_c |L| .          \tag{A3}
$$
These inequalities remain true where $H=0$. The constants $C_c$ in this comparison can be taken independent of $\epsilon_c$ and of the body after shrinking the box.

The rest of the proof estimates this residual. For a fixed real $a_c$, abbreviated $a_*$ in the analytic parts below, we will freely choose a fixed nonintegral shift in the radial exponent. The exponential growth test (U3) only involves integer moments; we will compare to an integer at the end.

## 2. The free cylinder inverse estimate

Use $t,\vartheta,\phi,z$ as in §3 of **edge-plane-turn.md**. Thus $\theta_b=\sin\vartheta\sin\phi$, $\theta_u=\sin\vartheta\cos\phi$, $\theta_s=\cos\vartheta$, $d_\theta=\sin\vartheta=\operatorname{sech}z$, and $|dz|=d\vartheta/d_\theta$. For large integers $n$ set
$$
      \tau=n+\rho,\quad 0<\rho<1,\qquad
      \omega_n(z)=(1+\cosh z/n)^\beta .
$$
Here $\rho$ will avoid finitely many values and $\beta>0$ will be small and fixed. The trace norm $\|\cdot\|_*$ now means $L^2(\omega_n^2\,dt\,dz)$ on one edge or on the middle line $\phi=\pi/2$. Let $Z_0$ solve the homogeneous free cylinder equation with equal smooth Dirichlet values $G$ on both edges, as in (U9), even across $u=0$ and vanishing at the two angular poles. Denote its middle value by $Y_0$. We will prove
$$
                       \|G\|_*\le C_{a_*}\|G-a_*Y_0\|_* .         \tag{A4}
$$
It suffices to prove this at every time Fourier parameter with a common constant, since the weight is independent of $t$. Put
$$
   x=\tau+\tfrac12,\quad y=|\xi|,\quad \zeta=x+iy,\qquad
   T(\zeta)=-\partial_z^2-(\zeta^2-1/4)\operatorname{sech}^2 z .
$$
Conjugation gives the other sign of the Fourier parameter. In this part write $g_0,Y$ for the Fourier transforms of $G,Y_0$ and $h=g_0-a_*Y$. They lie in the weighted space by smooth continuity and vanishing at the angular poles. With $l_0=\pi/2$, use the entire function
$$
         C(t')=\cosh(l_0\sqrt{t'}),\qquad
         f_*(t')=\frac1{C(t')-a_*} .
$$
If $a_*\ge1$ it has a unique nonnegative pole $t_0\ge0$, simple also when $a_*=1$. Put $b_*=1/C'(t_0)$ in this case. Define
$$
 H_*(t')=
 \begin{cases}
       f_*(t'),&a_*<1,\\
       f_*(t')-b_* /(t'-t_0),&a_*\ge1 .
 \end{cases}
$$
We construct an operator $H_*(T(\zeta))$, bounded uniformly on $L^2(\omega_n^2 dz)$, with the identities
$$
 \begin{cases}
    Y=H_*(T(\zeta))h,&a_*<1,\\
    (T(\zeta)-t_0)\big(Y-H_*(T(\zeta))h\big)=b_* h,&a_*\ge1 .
 \end{cases}                                                     \tag{A5}
$$
The second line is a differential identity, not an inverse on the continuous spectrum. We will estimate its decaying solution with the extra weak weight at the poles. This separation is essential at $c\le-1$.

## 3. Meromorphic series and uniform unweighted bounds

### 3.1. The scalar series

Take the nonzero roots with $\Re p>0$ of $\cos(l_0 p)=a_*$. They are positive real for $|a_*|\le1$ and occur in conjugate pairs otherwise. Apart from at most one isolated positive root, group them as $p=P+\delta$, $q=P-\delta$ with $P$ advancing in steps of four. For $-1<a_*<1$ take $P=4m$, $m\ge1$, and $0<\delta<2$ solving $\cos(l_0\delta)=a_*$; include the isolated positive root $\delta$. For $a_*\ge1$ use $P=4m$, $m\ge1$, and $\delta=i\,\operatorname{arcosh}(a_*)/l_0$. For $a_*\le-1$ use $P=4m+2$, $m\ge0$, and $\delta=i\,\operatorname{arcosh}(-a_*)/l_0$. The case $\delta=0$ means the root is double. The omitted purely imaginary pair or zero at $a_*\ge1$ is just the removed nonnegative pole.

The expansion for $H_*$ has single terms
$$
             \frac{c_p}{t'+p^2},\qquad
                       c_p=\frac{2p}{l_0\sin(l_0p)}
$$
with each pair added before summing. At a double root take the limit of the paired expression. Indeed integrate $1/((C(\lambda)-a_*)(\lambda-t'))$ over growing circles $|\lambda|=R^2$. Choose $R$ on an arithmetic progression a fixed distance from all real parts of the roots in the $\sqrt{-\lambda}$ plane and from their negatives. Near that real axis the denominator $C-a_*$ stays bounded away from zero there for large $R$ (the portion with bounded imaginary part has real part within $O(1/R)$ of $\pm R$); outside a sufficiently wide fixed strip its reciprocal decays exponentially in $|\Im\sqrt{-\lambda}|$. The integral tends to zero since the bounded strip has angular length $O(1/R)$ and the exponential integrates to $O(1/R)$. The residue theorem gives the asserted expansion, including the removed pole before subtraction. The paired term is, up to a constant depending only on $a_*$ and the chosen progression,
$$
                         \frac{t'-pq}{(t'+p^2)(t'+q^2)} .        \tag{A6}
$$
This follows by subtracting $p/(t'+p^2)$ and $q/(t'+q^2)$ and dividing by $\sin(l_0\delta)$, with the same finite limit when $\delta=0$. Thus the pairing is locally normally summable away from poles. A circle splitting a real pair leaves one term of size $O(1/R)$ and has the same limit.

### 3.2. Resolvent continuation, including complex roots

Let $R_p(\zeta)=(T(\zeta)+p^2)^{-1}$, $\Re p>0$. It is meromorphic in $\zeta$ with poles at most simple and only at
$$
                      \zeta=\pm(p+j+\tfrac12),\qquad j\ge0.       \tag{A7}
$$
We give the details for complex $p$, since real self-adjointness would not suffice. Let $V_0=\operatorname{sech}^2 z$, $B_p=-\partial_z^2+p^2$ and $K_p=\sqrt{V_0} B_p^{-1}\sqrt{V_0}$. The latter is analytic in trace norm for $\Re p>0$. To see this use
$$
 K_p=B A_p B^*,\qquad B=\sqrt{V_0} B_1^{-1/2},\qquad
                     \widehat A_p(\xi')=\frac{1+(\xi')^2}{p^2+(\xi')^2}.
$$
Here $B$ is Hilbert–Schmidt by the square-integrability of the multiplication and Fourier factors, and $A_p$ is analytic in operator norm. For real $p>0$, the compact positive $K_p$ has the nonzero eigenvalues $1/((p+j)(p+j+1))$ with multiplicity one. This follows by the invertible correspondence of the eigenvalue equation with a negative eigenvalue $-p^2$ of the real operator $T(\zeta)$, using the factorization proved in §3 of **edge-plane-turn.md**. Indeed an eigenvalue $\mu>0$ gives $\zeta^2-1/4=\mu^{-1}$, hence $\zeta=p+j+1/2$ on the positive ray. The inverse map applies $B_p^{-1}\sqrt{V_0}$ to the compact eigenvector. Each eigenspace has dimension one by the ladder or the one-dimensional Wronskian. The Fredholm determinant therefore satisfies
$$
 \det(I-(\zeta^2-1/4)K_p)
   =\prod_{j\ge0}\left(1-\frac{\zeta^2-1/4}{(p+j)(p+j+1)}\right).
                                                                    \tag{A8}
$$
Both sides are analytic for $\Re p>0$, so this identity extends to complex $p$. All zeros are simple for fixed $p$. The usual resolvent formula
$$
 R_p=B_p^{-1}+(\zeta^2-1/4) B_p^{-1}\sqrt{V_0}
       (I-(\zeta^2-1/4)K_p)^{-1}\sqrt{V_0} B_p^{-1}
$$
now proves (A7).

We need a growth bound for maximum principles, only for each **fixed** $p$. The singular values of $B$ are $O(1/j)$ by $BB^*=K_1$, so those of $K_p$ are $O_p(1/j^2)$ by the singular value product inequality. With $R=2+|\zeta|$, the norm of the determinant times the inverse of the middle Fredholm expression is at most
$$
              \prod_{j\ge1}(1+C_p R^2/j^2)\le e^{C'_p R}.
$$
For clarity the bound follows in finite dimensions by bounding the adjugate by the product of all but the smallest singular value, and using $s_j(I+A)\le 1+s_j(A)$. Passing by singular-value truncation gives the trace-class version and the entire adjugate by local uniform convergence away from the isolated determinant zeros, followed by the ordinary maximum principle across small disks. The determinant itself can equivalently be obtained by these trace-norm approximations. Outside a fixed small distance from the roots of (A8) its reciprocal is at most $\exp(C_p R\log R)$. For $j>C_p' R$ sum the logarithms of the perturbations of one, at cost $O_p(R)$. For the other $O_p(R)$ factors use the product $(p+j+1/2-\zeta)(p+j+1/2+\zeta)$ in the numerator to bound each inverse by $C_p R^2$. These facts give growth at most $\exp(C_p R\log R)$ off the pole disks and the corresponding bound after removal of the poles by the maximum principle on the disks.

### 3.3. Uniform bounds in the quadrant

The real parts of the roots $p$ in §3.1 give finitely many residue classes modulo one and finitely many possible imaginary parts. Use a bounded analytic multiplier in the first quadrant, for example the product, over the finitely many classes $b\bmod1$ of $p+1/2$ **with nonnegative imaginary part** (retaining the imaginary part), of
$$
                         (1-e^{2\pi i(\zeta-b)})^2 .
$$
It cancels all poles there, including possible doubles. Choose $\rho\in(0,1)$ so that $\rho+1/2$ avoids the real parts of these classes modulo one. Along $\zeta=n+\rho+1/2+iy$, $y\ge0$, the multiplier is bounded below by a positive constant independent of $n,y$. The negative poles in (A7) have strictly negative real part. Any finite number of small exclusions in the choice of $\rho$ is harmless.

Consider finite paired sums obtained by substituting $T(\zeta)$ for $t'$ in §3.1, with the indicated double resolvents if needed. The product of each finite sum with this multiplier is analytic in the first quadrant, continuous on its edges, of at most $\exp(C_N R\log R)$ growth for the particular finite sum. On either edge it has uniformly bounded norm, independently of the truncation. To verify this use the self-adjoint real or imaginary parameter operator. On the nonnegative spectrum the paired terms are $O((1+P^2)^{-1})$ uniformly, by (A6) and the omission of the nonnegative pole. At a negative spectral value $-b_0^2$ with $b_0=\zeta-1/2-j>0$ on the positive real axis, a paired term away from $|P-b_0|\le 2|\delta|+2$ is bounded by $C/(1+|P-b_0|^2)$ by factoring the two denominators. There are boundedly many terms nearby. The same factorization gives a uniform bound on these after the multiplier: $|p+b_0|,|q+b_0|$ are comparable to $1+b_0$ for large $b_0$, and each small real divisor $|p-b_0|$ or $|q-b_0|$ is canceled by a zero of the multiplier; a nonreal divisor has a fixed positive lower bound. Fixed small indices are covered by the same cancellations or compactness. An isolated term has the same bound. The identical reasoning gives uniform boundedness of the multiplied individual operators $|p| R_p$ on the edges.

For a matrix element, the quadrant maximum principle now gives the same uniform bounds inside. Indeed first damp by $\exp(-\epsilon e^{-i\pi b'/4}\zeta^{b'})$, $1<b'<2$, and use quarter-disks, then let $\epsilon\downarrow0$. The strict inequality $\cos(\pi b'/4)>0$ absorbs the stated growth. This proves, on the chosen vertical lines,
$$
         \|H_*(T(\zeta))\|_{2\to2}\le C,\qquad
         \|R_p(\zeta)\|_{2\to2}\le C/(1+|p|).                   \tag{A9}
$$
Here the full sum exists locally normally off its poles: for bounded $\zeta$ and large $P$, the individual $R_p$ are $O(P^{-2})$ by ordinary inversion, and (A6) is a sum of $O(1)R_p$ and $O(P^2)R_pR_q$. No uniform growth claim in the truncation was needed for the damping.

### 3.4. Verifying the transfer identity

For real $\zeta$ away from the discrete poles the self-adjoint spectral theorem and (U10) of **edge-plane-turn.md** give $Y=C(T)^{-1}g_0$, with the scalar multiplier interpreted on the real spectrum. Thus (A5) is just a bounded scalar identity after multiplying by $t'-t_0$ in the second case. At a continuous-spectrum value $t'=t_0$ the identity after multiplication is valid by continuity. These statements extend meromorphically in $\zeta$ by testing against compactly supported smooth functions, moving $T(\zeta)-t_0$ to the test function in the differential identity. In detail the free transfer operator in (U10) is locally meromorphic in the full parameter: on compact sets the $p$-th term differs from $pB_p^{-1}$ by $O(p^{-3})$ for large odd $p$, while the alternating free series converges in operator norm by unimodality and a tail bound $C/p$ via the Fourier transform in $z$. The identity first uses fixed input $g_0$ independent of the complex parameter. Analytic continuation gives the operator identity and then it can be applied separately to each input. All the chosen vertical lines avoid also the free poles since $\rho$ is nonintegral. This proves (A5) in the distributional sense.

## 4. Weighted bounds and the continuous-spectrum residual

### 4.1. The regular part

Set $L_n=\log n$. We show that (A9) for $H_*$ persists in the norm with weight $\omega_n$. This weight is bounded uniformly for $|z|\le L_n+C_0$ for any fixed $C_0$, and $|\omega_n'|\le\beta\omega_n$. Choose $C_0$ sufficiently large and $\beta>0$ small depending only on the fixed root families. For $|z|>L_n+C_0$, uniformly in $y\ge0$, the expression $T(\zeta)+p^2$ is coercive there after an allowed constant phase rotation. More precisely, for each $p$ choose $|\theta_p|<\pi/2$ so that
$$
 \Re e^{i\theta_p}\ge c,\qquad
 \Re(e^{i\theta_p}p^2)\ge c(1+|p|)^2 .
$$
This is possible since $\Re p>0$, using zero rotation for large roots and individual choices for finitely many small ones. The negative part of
$\Re(-e^{i\theta_p}(\zeta^2-1/4))$ is at most $C x^2$ by completing the square in $y$. Hence after multiplication by $\operatorname{sech}^2 z$ it is small in this tail.

Write $\|\cdot\|_{\omega,b}$ for weighted norm restricted to $|z|>L_n+b$. With $v=R_p f$ and $m_p=1+|p|$, the cutoff energy estimate gives, for any fixed $b\ge C_0$,
$$
     \|v\|_{\omega,b+1}
          \le C m_p^{-2}\|f\|_{\omega,b}
                              + C_b m_p^{-1}\|v\|_2 .             \tag{A10}
$$
Indeed test with $\omega_n^2$ times the square of a cutoff increasing from zero to one on the indicated unit layer, times $\bar v$, and take the rotated real part. Derivatives of the weight are absorbed by taking $\beta$ small. The transition weight is bounded by a constant depending on $b$. Truncating the weight at a large constant first justifies this calculation before weighted integrability is known. One can replace the last norm in (A10) by the weighted norm on the transition region. Iteration on finitely many nested layers therefore gives
$$
       \|R_p f\|_{\omega,b+4}
          \le C_b(m_p^{-2}\|f\|_{\omega,b}+m_p^{-4}\|R_p f\|_2).
                                                                    \tag{A11}
$$

For each paired term in (A6) use its expression as $O(1)R_p+O(m_p^2)R_p R_q$. Apply (A11) first at $b=C_0$, then for the composition at $b=C_0+4$. With (A9) this gives a weighted bound $C(1+P^2)^{-1}\|\omega_n f\|_2$ for that paired term on $|z|>L_n+C_0+8$. The isolated terms have finite bounds. Summation in the tail, together with (A9) for the whole unweighted sum on the complementary region, gives
$$
                     \|\omega_n H_*(T(\zeta)) f\|_2
                                      \le C\|\omega_n f\|_2.     \tag{A12}
$$

### 4.2. A decaying solution at the omitted pole

For $a_*\ge1$ we need the following estimate for fixed $t_0\ge0$, all large $x=n+\rho+1/2$ and all $y\ge0$:
$$
    (T(x+iy)-t_0)v=f,\qquad \omega_n v,\omega_n f\in L^2
       \quad\Longrightarrow\quad
                     \|\omega_n v\|_2\le C\|\omega_n f\|_2 .      \tag{A13}
$$
The extra weight is essential for the following proof. With the stated hypotheses $v$ is locally $H^2$, and also unweighted $H^2$ for fixed parameters. This estimate does not assert existence for arbitrary data at a continuous spectral value.

Put $Z_*=\log(x+y)+C_*$ with a large fixed $C_*$. On $z\ge Z_*$ rewrite the equation as $v''+t_0 v=F$, where $F=-f-((x+iy)^2-1/4)\operatorname{sech}^2 z\,v$. The solution decaying in weighted norm is the integral from $z$ to infinity with kernel $\sin(\sqrt{t_0}(s-z))/\sqrt{t_0}$, interpreted as $s-z$ at zero. Indeed that integral solves the equation and no nonzero homogeneous solution is square integrable on this end. The ratio $\omega_n(z)/\omega_n(s)\le C e^{-\beta(s-z)}$ there, so the kernel bounded by $s-z$ and its derivative bounded by one give the weighted $L^2$ and endpoint bounds by Young and Cauchy–Schwarz. The potential in $F$ is $O(e^{-2C_*})$, absorbed by choosing $C_*$ large. The same holds on the negative end, giving
$$
 \|\omega_n v\|_{|z|>Z_*}
    +\sum_\pm \omega_n(\pm Z_*)\big(|v(\pm Z_*)|+|v'(\pm Z_*)|\big)
                                      \le C\|\omega_n f\|_2 .    \tag{A14}
$$

First suppose $0\le y\le x$. The weight is bounded on $|z|\le Z_*$. On the positive side let $z_0=0$ for $y\le1$ and $z_0=\log y$ otherwise. On $[z_0,Z_*]$ put
$$
             k(z)=(t_0+x^2\operatorname{sech}^2z)^{1/2},
       \qquad \theta' (z)=k(z),\qquad m(\theta)=k(z)^{1/2}v(z).
$$
On this interval, uniformly,
$$
  \int\frac{dz}{k}\le C,\quad |k'|+|k''|\le Ck,\qquad
  \int\frac{|\,(x+iy)^2-1/4-x^2\,|\operatorname{sech}^2 z}{k}\,dz
                                                            \le C .
$$
For the first use $k\ge x\operatorname{sech}z$ and $e^{Z_*}/x\le2e^{C_*}$. For the last use $\int_{z_0}^\infty\operatorname{sech}z\,dz\le C/(1+y)$. The equation in $\theta$ has principal part $m_{\theta\theta}+m$; the coefficient multiplying $m$ in the perturbation has $L^1(d\theta)$ norm bounded by the last integral plus $C\int (|k''|/k^2+|k'|^2/k^3)\,dz$. This follows by twice differentiating $v=k^{-1/2}m$. The forcing is $-f/k^{3/2}$ in the transformed equation, with $L^1(d\theta)$ norm at most $\|f\|_2(\int dz/k)^{1/2}$. Since $k(Z_*)$ is bounded above and bounded away from zero, the integral equation with the sine and cosine propagator, (A14) and Gronwall give $\sup |m|\le C\|\omega_n f\|_2$. The bound on $\int dz/k$ yields the same $L^2$ bound on $v$ in this interval and by reflection on the negative side.

If $1<y\le x$ the central interval $|z|\le\log y$ remains. The imaginary part of the global unweighted equation gives
$$
        2xy\int \operatorname{sech}^2 z\, |v|^2 dz
                                      \le\|f\|_2\|v\|_2 .
$$
Its coefficient on that central interval is bounded below by a fixed positive number, since $x/y\ge1$. Combining with the preceding outer estimates and absorbing proves (A13) in this range.

For $x<y\le2x$ the same imaginary part controls $|z|\le Z_*$ directly, with constants depending on $C_*$, and the weight there is bounded. Finally for $y>2x$, choose $C'>0$ large and fixed. On the finite-width transition $\log y-C'\le |z|\le Z_*$ the equation has uniformly bounded coefficients, so (A14) and the ordinary first-order system estimate give weighted bounds on $v,v'$ in $L^2$ and at the two inner endpoints. The weight ratio on each transition is bounded by $e^{\beta\,\text{length}}$. On $|z|\le\log y-C'$ the real part of the potential in $T-t_0$ is
$$
           (y^2-x^2+1/4)\operatorname{sech}^2 z-t_0\ge 2
$$
by increasing $C'$ as a function of $t_0$. Multiply by $\omega_n^2\bar v$ and integrate. The endpoint terms are bounded as just proved and the derivative of the weight is absorbed by small $\beta$. This completes (A13).

Apply (A12) to (A5), and for $a_*\ge1$ apply (A13) to $v=Y-H_*(T(\zeta))h$, already in weighted $L^2$ by the pole vanishing of the angular data and (A12). This gives $\|\omega_n Y\|_2\le C\|\omega_n h\|_2$ in both cases. As $g_0=h+a_*Y$, integration over $\xi$ proves (A4).

## 5. The singular trace weight under the physical perturbation

We include details for the new pole weight because an unweighted estimate alone does not imply (A4) for the perturbed trace. Make $\beta$ smaller if necessary so $0<\beta<1/8$. Use the coordinates of (A2). All the coefficient bounds of §4 of **edge-plane-turn.md** hold, including the $d_\theta$ on the principal deviation. Take
$$
         T_c=\log n+T_1,\qquad T_1\ge0
$$
with fixed $T_1$ to be chosen later. Write $Z=e^{\tau t}\chi w$ with the usual transition at $T_c$, $G$ its transformed trace on one edge, and $Y_c=Z-Z_0$ for the difference from the homogeneous free solution with the same data. As in (U11),
$$
       P_\tau^0 Y_c=f-k^2e^{-2t} Z-\mathcal E_\tau Z .             \tag{A15}
$$
Here $f$ includes the cutoff commutator and the midpoint source of (U4), and the coefficient perturbations are cut off below $T_c-1$. All estimates in this section have constants independent of $T_1\ge0$ for sufficiently large $n$. The shift $\rho$ is fixed in $(0,1)$, so all zero Dirichlet inverse and adjoint Rellich estimates from §4 of **edge-plane-turn.md** hold with changed constants by the fixed spectral gap. In particular
$$
                \|Z\|_2\le C(\|G\|_*+n^{-1}\|f\|_2).              \tag{A16}
$$

We claim
$$
 \|Y_c|_{\phi=\pi/2}\|_*
      \le C n^2\|f\|_2+
            (C n^2 e^{-2T_c}+o(1))\|G\|_* .                     \tag{A17}
$$
The small $o(1)$ permits arbitrary fixed powers of $n$ in terms multiplied by the flat perturbation. To justify these powers we give the weighted estimates explicitly.

First, $\|Z/d_\theta^\beta\|_2\le C(1+n)^C(\|G\|_*+\|f\|_2)$. A direct argument uses the angular height $x_b=\theta_b$. Test the full equation against $x_b\bar Z$ and take real parts. The divergence matrix is real symmetric, with bounded derivative, so the cutoff gradient term integrates again against $|Z|^2/2$, costing bounded volume and boundary terms. The remaining first-order terms have size $O(n)$ and are absorbed against the weighted gradient energy. This gives
$$
         \int x_b|\nabla Z|^2
              \le C(n^2\|Z\|_2^2+\|G\|_*^2+\|f\|_2^2).
$$
In coordinates $(x_b,\theta_u)$ near either pole the Hardy inequality
$$
      \int |B|^2/d_\theta\le C\int x_b|\nabla B|^2
$$
for a function supported in the chart follows by integration against the divergence of the plane polar vector field with components $(2\sin^2\phi,\sin(2\phi)/2)$, as in (T7) of **edge-plane-relative.md**. Its divergence is $1/d_\theta$, it vanishes on $x_b=0$, and $d_\theta$ times its squared length is bounded by $C x_b$. Euclidean chart norms are equivalent to the smooth metric norms there. Using fixed chart cutoffs proves the claimed bound since $2\beta<1$.

Next consider the free zero Dirichlet adjoint solution $v$ for a right side $J/d_\theta^{1+\beta}$, with $J$ smooth compactly supported in the interior. We have
$$
 \begin{split}
       \|v\|_2&\le C n \|J\|_2,\\
       \|d_\theta^\beta\nabla v\|_2+
       \|v/d_\theta^{1-\beta}\|_2+
       \|d_\theta^{1+\beta}\nabla^2 v\|_2+
       \|d_\theta^{1+\beta}\partial_\nu v\|_{2,\partial\mathcal C}
                                   &\le C(1+n)^C\|J\|_2 .         \tag{A18}
 \end{split}
$$
For the first estimate use duality against the ordinary free inverse $H^2$ estimate. On each unit slab with a fixed enlargement, a zero Dirichlet function of $H^2$ has Hölder exponent $1/4$ with norm controlled by its $H^2$ norm and vanishes at each angular pole. Its quotient by $d_\theta^{1+\beta}$ is therefore square integrable, since the spherical measure near that pole is comparable to $d_\theta\,dd_\theta\,d\phi$ and $\beta<1/4$. Summing the squared bounds over slabs gives the assertion.

For the weighted first derivative, test the equation with $d_\theta^{2\beta}\bar v$. The angular Dirichlet inequality in $\phi$ implies
$$
         \|v/d_\theta^{1-\beta}\|_2\le\|d_\theta^\beta\nabla v\|_2.
$$
Therefore the cross term from differentiating the weight costs at most $2\beta$ times the weighted gradient square. The source costs at most $\|J\|_2\|v/d_\theta^{1-\beta}\|_2$, the drift has zero real part and the remaining term costs $C n^2\|v\|_2^2$. This proves the first derivative bounds. To get the remaining two estimates apply the ordinary $H^2$ Dirichlet estimate to $d_\theta^{1+\beta} v$. The new gradient coefficient is $O(d_\theta^\beta)$, and the second derivative of the weight is $O(d_\theta^{\beta-1})$. The trace derivative has no term involving the boundary value of $v$. These tests can first be made cutting away the poles and then passing to the limit. For each fixed interior $J$ the unweighted $H^2$ solution exists, the weighted products and derivatives just used are locally square integrable, and the vanishing of the test at the poles removes the small-circle boundary terms. Equivalently the first energy identity follows by smooth approximation of the bounded weight, using $\|v/d_\theta\|_2\le\|\nabla v\|_2$ for each fixed $J$ and then the weighted bound for the uniform estimate.

Pair (A15) with this adjoint. Integrating the perturbation twice puts the factor $d_\theta$ on the second derivatives and conormal of $v$, just as in (U12); the extra $d_\theta^\beta$ is supplied by the bound on $Z/d_\theta^\beta$ in volume and $\|G/d_\theta^\beta\|_{L^2(dt\,d\vartheta)}\le\|G\|_*$ on each edge. Terms containing only $v$ or $\nabla v$ use (A18) and the same bounds. Since every fixed power of $n$ is absorbed by the flat coefficients, duality yields, for each $J_0>0$,
$$
 \|Y_c/d_\theta^{1+\beta}\|_2
    \le C n(\|f\|_2+e^{-2T_c}\|Z\|_2)
                   + C_{J_0} n^{-J_0}(\|G\|_*+\|f\|_2).          \tag{A19}
$$

Finally estimate the weighted gradient on the cone $\pi/4<\phi<3\pi/4$. On a slightly larger cone the norm of $d_\theta^{1-\beta}\nabla Z$ is bounded by a polynomial in $n$ times $\|G\|_*+\|f\|_2$. Indeed test the actual equation against $d_\theta^{2-2\beta}\bar Z$ times a squared wider cone cutoff. The square-root weight with cutoff has derivative $O(d_\theta^{-\beta})$, paid by the first bound of this section. Testing (A15) with $d_\theta^{-2\beta}\bar Y_c$ times a squared cone cutoff then gives
$$
 \begin{split}
  \|d_\theta^{-\beta}\nabla Y_c\|_{2,\mathrm{cone}}
      \le {}& C n\|Y_c/d_\theta^{1+\beta}\|_2+
              C(\|f\|_2+e^{-2T_c}\|Z\|_2)\\
       &+ C_{J_0}n^{-J_0}(\|G\|_*+\|f\|_2).
 \end{split}                                                      \tag{A20}
$$
For clarity the differentiated square-root cutoff costs $C d_\theta^{-1-\beta}$, paid by (A19). In the principal perturbation integrate by parts once. The factor $d_\theta$ leaves $d_\theta^{1-\beta}\nabla Z$ paired with the desired gradient or with $Y_c/d_\theta^{1+\beta}$. A lower derivative on $Z$ without the extra principal factor is paired with $Y_c/d_\theta^{1+\beta}$ by the same estimate. All coefficients here have arbitrary decay in $n$. The unweighted sources use $\|Y_c/d_\theta^{2\beta}\|_2\le\|Y_c/d_\theta^{1+\beta}\|_2$ and Cauchy–Schwarz. Additional cone cutoffs excluding the polar disks have derivatives $O(1/d_\theta)$ on their transition and obey the same bounds.

The one-dimensional trace in $\phi$ around $\pi/2$ bounds the required $*$ norm by $C(\|Y_c/d_\theta^{1+\beta}\|_2+\|d_\theta^{-\beta}\nabla Y_c\|_{2,\mathrm{cone}})$, since $\omega_n\le C d_\theta^{-\beta}$. Equations (A16), (A19), (A20) prove (A17).

## 6. Absorption and contradiction

In the exact coordinates from (A2) let $\Lambda=e^{\tau t}\chi L$ on the $\phi=0$ edge and $Y_{\rm ph}=Z|_{\phi=\pi/2}$. The pointwise inequality (A3) takes the precise form
$$
             \|\Lambda-a_*Y_{\rm ph}\|_*
                      \le C_c\epsilon_c\|\Lambda\|_* .            \tag{A21}
$$
Here the edge and meridian measures, weights and radial cutoffs are identical. In particular there is no uncontrolled ratio of radii at the poles. The midpoint estimate (U6) and volume error (U4) give, for any $J_0>0$,
$$
      \|G-\Lambda\|_*+\|f\|_2
             \le C(T_1)^n n^n+C_{J_0} n^{-J_0}\|\Lambda\|_* .    \tag{A22}
$$
Indeed all radii in $I_L$ are within $O(r^4)$ of the original radius, so the exponential weights are comparable on $t\ge T_c+3$ as in (U14). By Cauchy–Schwarz on ordinary unit slabs, $e^{\tau t} I_L\le C e^{-2t}\|\Lambda\|_*$. The factor $|u|^{1/4}$ left by (U6) is square integrable in the angular weight $d_\theta^{-1-2\beta}d\vartheta$ since $\beta<1/4$. The source in the thin midpoint strip costs arbitrarily small powers of $r$ times $I_L$ by (U4) and (B8), and the cutoff slabs cost $C(T_1)^n n^n$, absorbing any fixed polynomial from the shift. The choice of $T_1$ is fixed before taking $n$ large.

Use the free inverse (A4) and compare $Y_0$ with $Y_{\rm ph}$ by (A17). The result, with constants independent of $T_1$ and of the choice of small $\epsilon_c$, is
$$
 \begin{split}
 \|G\|_*
  &\le C_{a_*}\big(\|G-\Lambda\|_*+
            C_c\epsilon_c\|\Lambda\|_*+
                   |a_*|\|Y_{\rm ph}-Y_0\|_*\big)\\
  &\le C'(T_1)^n n^n+
     (C'\epsilon_c+o(1))\|\Lambda\|_*+
     (C'' e^{-2T_1}+o(1))\|G\|_* .
 \end{split}
$$
Choose $T_1$ large, then $\epsilon_c>0$ small and the box sufficiently small to ensure (A3). Constants on the cutoff terms and the sufficiently large threshold for $n$ may depend on this box and the body. The coefficients constraining $\epsilon_c$ depend only on $c$ and the chosen shift and weight. By (A22) we can absorb to obtain $\|\Lambda\|_*\le C_2^n n^n$. On $t\ge T_c+1$ the physical moment $B_n$ is bounded by a constant times $\|\Lambda\|_*$ using the factor $e^{-\rho t}$ and ordinary angular Cauchy–Schwarz; on the remaining portion it costs at most $C_3^n n^n$. This contradicts (U3) since $\sum 1/n=\infty$.

We have proved (A1) for every finite real $c$. The proof used the full pressure moment condition from the original single-plane problem and (U1) on the true exposed sheet. It gives no lower bound for an absolute displacement and does not presume $H$ or its mirror has a fixed sign. It does not rule out an asymptotically varying ratio with no single finite limit.
