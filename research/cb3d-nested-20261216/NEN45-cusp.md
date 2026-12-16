# NEN45-6. Exclusion of the finite same-side opening including singular compact profiles

Under precisely the cleared one-sheet degree-two assumptions of N333, with one persistent compact companion, the actual other root cannot satisfy
\[
                   y(x)/x\longrightarrow e^{2T},
                    \qquad 0<T<\infty
\]
on the same axial access. We use NEN45-1 through NEN45-5. This is not an exclusion of an arbitrary opening, of opposite accesses or of a collar lacking a persistent compact member.

## 1. The remaining parametrization and two analytic estimates

By NEN45-4 we need only treat a real analytic compact profile at its limiting parameter. From its first nonconstant Taylor coefficient choose a real first coordinate with positive leading term, and cancel this leading term by a linear operation in the second. By nonaffineness the second has finite order. Rescale and change the real analytic parameter, taking an analytic root of the leading unit in the first coordinate. The two actual scalar anchors thus have the form
\[
       A(s)=u(s)^l+O(e^s),\qquad
       B(s)=b(u(s))+O(e^s),\qquad b(u)=u^m(1+O(u)),\qquad m>l\ge1.    \tag{1}
\]
All coefficients are real, $s\to-\infty$, $u(s)\to0$. The parameter extends holomorphically and tends uniformly to zero in some fixed narrower strip by boundedness and normal families. The errors have the same estimates there after narrowing by (1) of NEN45-4. Both actual anchors obey the linear transfer NEN45-3 §1, including after the affine changes just made.

We choose a multiple of eight $p>64(m+2)^2$ throughout. A scalar $g$ below will be either $u$ or $u^l$. Its local oscillations cannot be exponentially small on the entire final half-line. Otherwise overlap implies exponential convergence to zero in local norm and then uniformly by bounded derivatives. This applies also to $u$ if $u^l$ is exponentially small. It would contradict NEN45-1 by (1). Apply the convergent-case selection (2) of NEN45-4 to $g$, and write $s_n$ for the centers, $h=h_n$ for the local oscillation norm and $g_0$ for the mean on its unit interval. Suppress $n$ in the moving quantities. Thus
\[
   X(t)=(g(s_n+t)-g_0)/h,\qquad
   \|X\|_{L^p[0,1]}=1,\qquad \int_0^1X=0 .
\]
On translated unit intervals $j$ with $|j|<d_n-2$, $\|X\|_p\le C(1+|j|)e^{\epsilon_n(|j|+2)}$, where $\epsilon_n\to0$ and $|\log h|=o(d_n)$.

Here are two technical rules used in passing to normalized equations.

* On real intervals $|t|\le M|\log h|$, for fixed $M$ and every $\delta>0$, $|X|+|X'|\le C_{\delta,M}h^{-\delta}$. Indeed its local $L^p$ bounds are $h^{-o(1)}$ and its derivatives of any fixed order $k$ are $O_k(h^{-1})$ from the original strip. Interpolation gives the claim by increasing $k$. Explicitly use a fixed smooth averaging kernel on length $h^{2/k}$ with vanishing moments through $k-1$, differentiating the kernel at cost at most $C h^{-2(1+1/p)/k}$ and using Taylor remainder with derivative cost $C h^{-1} h^{2(k-1)/k}$.
* The normalized scalar inputs below are affine combinations of the translated anchors with coefficients bounded by a fixed inverse power of $h$. It suffices to establish their local polynomial times $e^{C\epsilon_n |j|}$ bounds in the appropriate $L^q$ out to $M|\log h|$, with arbitrarily large fixed $M$, because outside this range the crude inverse power bound is absorbed by $e^{|j|/4}$ for large enough $M$. Thus (2) of NEN45-3 applies with the entire tail. The linear equation error on fixed windows, including its first derivative, tends to zero by $|\log h|=o(|s_n|)$. It is permissible to replace these inputs on fixed windows by expressions differing by $o(1)$ in $W^{1,q}$, for the negative-frequency bounds there. After strong local convergence, the exact limiting multiplier and polynomial growth follow as in NEN45-4 §2. In particular any nonconstant limiting scalar and its quadratic power in the limiting kernel are impossible by NEN45-2.

## 2. Incompatible quarter turns

First suppose
\[
              \text{there is no }\lambda\in\mathbb C
                         \text{ with }\lambda^l=\lambda^m=i.         \tag{2}
\]
This includes all cases in which one reduced exponent is even. Take $g=u$, put $R=|u_0|+h$, and first use the two uncentered normalized true inputs $P_l=A/R^l,\ P_m=B/R^m$ after translation. Their local bounds in $L^{p/l},L^{p/m}$ with the required tails follow from the selection and (1). We show $u(s_n+\cdot)/R$ is locally bounded on a fixed narrower strip about every fixed real interval. We spell out the complex transfer since merely using pointwise high-frequency asymptotics would lose concentrating packets.

Write $\varphi(r)=\phi(s_n+r)-s_n$ as in NEN45-4. For $r=t-i v$, $0<v\le v_0$, $t$ in a fixed bounded interval, either scalar input $P$ with exponent $q=p/l$ or $p/m$ satisfies
\[
 |P(r)-iP(\varphi(r))|
 \le C v^{-1/q}
      + C \int_0^v \bigl(|P(t-iw)|+|P(\varphi(t-iw))|\bigr)\,dw .     \tag{3}
\]
The constants may be chosen independently of any further reduction of $v_0$ from a fixed sufficiently small value. To verify this, use (1) of NEN45-3 after integration by parts. The lower endpoint contributes $P(r)$. Writing the integration variable $z=r+t'$ gives a kernel with simple part $-1/[\pi(z-\varphi(r))]$ and a remainder analytic plus analytic times $\log|z-\varphi(r)|$ near the moving singularity, with the same coefficients on both sides. Away from this singularity the kernel is holomorphic, with uniform exponential tail for large real $z$. Split the integral at fixed real endpoints outside the moving segment. The distant tail uses real $z$ throughout, allowing the fixed smooth cutoff in the input. For the near part continue the principal value by deforming the contour into the lower strip with its lower endpoint at $r$ and passing through $\varphi(r)$. All local inputs are analytic there. The logarithm on the two pieces means respectively $\log(\varphi(r)-z)$ and $\log(z-\varphi(r))$ initially, and the pole uses the symmetric principal value, or the average of two indentations.

Move this contour back to the real axis except for the segment at the lower endpoint and the two sides of the cut from $\varphi(r)$ to $\varphi(t)$ along $\varphi(t-iw)$. The pole contributes $-iP(\varphi(r))$: for the positively oriented left-to-right lower contour, returning to the upper contour adds $+i\pi$ times the residue for the averaged indentations. The cut of the logarithmic term contributes a bounded analytic factor times $P$ on that cut, because the two logarithm values differ by a fixed imaginary constant. At the lower endpoint the kernel is bounded by separation. On the real contour the log singularities have uniformly bounded local integral norms of every finite order, and the pole has local $L^{q'}$ norm $O(v^{-1/q})$, since $|\Im\varphi(t-iv)|\asymp v$ and $\varphi'\to1$ in the strip. This gives (3), provided the continued equation has bounded right side. For that last point the scalar residual is itself holomorphic on a fixed strip about a larger real interval. One may evaluate the near contour by linearly parametrizing between endpoints and removing the pole by subtraction, so it has crude bound $C h^{-C}$ there by local strip bounds and the real tail. The real residual on the larger interval is $O(e^{s_n/2}h^{-C})$. The two-constants inequality in a half disk, also in the lower half, gives $o(1)$ uniformly on a smaller strip about the desired interval. This justifies the continuation without a holomorphic cutoff at remote times.

For fixed $t$ put $U=u(s_n+\cdot)/R$, $\delta=2/p$, and
\[
        M_t=\sup_{0<v\le v_0}
          v^\delta\max(|U(t-iv)|,|U(\varphi(t-iv))|).
\]
For each $n$ this is finite, attained when positive. At a maximizing $v$, write $x=U(t-iv)$, $y=U(\varphi(t-iv))$. By (1) and (3), for $d=l,m$,
\[
       v^{d\delta}|x^d-iy^d|\le
             C+C v_0 M_t^d+o(1) M_t^d.                            \tag{4}
\]
Indeed $d\delta<1$, the integral in (3) is bounded by $C M_t^d v^{1-d\delta}$ plus a bounded error, and both true parameters tend uniformly to zero before division by $R$. By (2) the maximum of $|x^l-iy^l|^{1/l}, |x^m-iy^m|^{1/m}$ is at least a fixed positive multiple of $\max(|x|,|y|)$ by compactness on the unit sphere. Thus taking $v_0$ small gives a uniform bound on $M_t$. Conjugation gives the analogous upper half bound. The estimate $|U(t\pm iv)|\le C v^{-\delta}$, with $\delta<1$, implies a uniform bound through the real axis by holomorphic submean on smaller disks. This proves the assertion.

If $R/h$ is bounded on a subsequence, pass to holomorphic limits and a limit of $u_0/h$. The limiting powers $U^l,U^m$ obey the same conic multiplier, yet $U$ is real nonconstant on the real line by the unit normalization of $X$. This contradicts NEN45-5. If $R/h\to\infty$, the normalized parameter $u/u_0$ tends to one on smaller strips by the real local bounds and normality. Replace the two inputs by the centered true pair
\[
 \frac{A-u_0^l}{l u_0^{l-1} h},\qquad
 \frac{B-b(u_0)-\lambda_0(A-u_0^l)}
             {m(m-l)u_0^{m-2} h^2/2},\qquad
          \lambda_0=\frac{b'(u_0)}{l u_0^{l-1}} .
\]
The local bounds persist by Taylor with remainders bounded by $C(|X|+|X|^l)$ and $C(|X|^2+|X|^m)$ respectively, plus negligible errors. For the second bound use the derivative cancellation at $u_0$ and $b''(u)=O(|u|^{m-2})$ on real segments, treating $l=1$ separately in the linear term. On smaller fixed complex strips these inputs are $X(1+o(1))+o(1)$ and $X^2(1+o(1))+o(1)$ uniformly, by $u/u_0\to1$. Reapply (3)–(4) with $X$ and exponents $1,2$, which satisfy the incompatibility (2). Thus $X$ too is locally bounded holomorphically and its nonconstant limit and square give the same contradiction.

## 3. Matched quarter turns

If (2) fails the reduced exponents $l/\gcd(l,m),m/\gcd(l,m)$ are both odd. Put $r=m/l>1$, $g=u^l$, $a_0=g_0$, $R=|a_0|+h$, $C=R/h$. For real $u$,
\[
            u^m=G(u^l),\qquad G(a)=\operatorname{sgn}(a)|a|^r .
\]
This also holds when both unreduced powers are even, since $u^l$ then takes nonnegative values. The first centered normalized true input is $(A-a_0)/h=X+o(1)$ with derivative control. Choose a fixed small $\kappa>0$ with $(1-\kappa)/l>4\kappa$. Pass to one of two subsequences.

If $C\ge h^{-\kappa}$, on $|t|\le M|\log h|$ we have $g/a_0=1+O(h^{\kappa-\delta})$ by §1 for arbitrarily small $\delta>0$. The parameter $u$ stays on a single real branch, and $b(u)=\psi(g)$ on this branch, with $|\psi^{(j)}(a)|\le C_j |a_0|^{r-j}$ for $j\le3$ and $|\psi''(a_0)|\gtrsim |a_0|^{r-2}$. This follows by differentiating the power parametrization on $|a/a_0-1|\le1/2$ since $r>1$. The second normalized actual input
\[
             \frac{B-\psi(a_0)-\psi'(a_0)(A-a_0)}
                         {\psi''(a_0)h^2/2}
\]
equals $X^2+o(1)$ in $C^1$ on that range by Taylor, the error bounded by $O(h^\kappa h^{-3\delta})$ plus the exponentially small terms of (1). The tail rule in §1 applies. Use NEN45-3 with the exact quadratic graph and then NEN45-2 as in NEN45-4. This is impossible.

If $C\le h^{-\kappa}$, use instead
\[
 \frac{B-G(a_0)-G'(a_0)(A-a_0)}{h^2 R^{r-2}}
         =\Psi(X)+o(1),\qquad
 \Psi(x)=\frac{G(a_0+hx)-G(a_0)-hxG'(a_0)}{h^2R^{r-2}} .             \tag{5}
\]
The error is $o(1)$ also in $C^1$ on the same real intervals. For the value, the omitted terms cost at most $C' C^2 R^{1/l}(1+|X|)^{r+1/l}$. For the derivative of the omitted analytic tail $O(u^{m+1})$ use the bound $C'|u|^{m+1-l}|(u^l)'|$, valid also at zero. This costs at most $C' C R^{1/l}(1+|X|)^{r+1/l}|X'|$ after division. Choose $\delta$ small relative to $\kappa$ and $m$ and use the first rule of §1. The normalized inputs thus have the required local bounds by the polynomial bound $|\Psi(x)|\le C'(1+|x|)^{m+1}$, uniform in $C$. For instance for $|x|\le |a_0|/(2h)$ and $C\ge2$ use Taylor away from zero, and otherwise use the homogeneous formula directly.

Here is the precise extension of NEN45-3 §§2–4 needed for the noninteger $r$ in (5). The proof there works with $w=\Psi(x)+i\Psi(y)$, $z=x+iy$ and the following coefficients in its notation:
\[
 \zeta=z+(a_0/h)(1+i),\quad R_z=|\zeta|,\quad D=\Re\zeta-\Im\zeta,\quad
 B_z=\Re\zeta+\Im\zeta,\quad
 \chi=(\zeta^2-\zeta(0)^2)/C .
\]
In place of (3) there we have
\[
         Q=(\Re\chi)W_{\bar z}
            \asymp (D B_z/C)^2 (R_z/C)^{r-3}.                      \tag{6}
\]
Indeed $G'(a)=r|a|^{r-1}$. The difference of the $(r-1)$-st powers of the absolute values of the two real coordinates of $\zeta$ equals $D B_z$ times a factor comparable to $R_z^{r-3}$, by scaling to the unit circle and the positive limit of the quotient at equality. Take the continuous value at $R_z=0$. No flattening or uniform second derivative of $G$ at zero is used. The $C^1$ map $W$ suffices for Stokes. In the primitive along $D$ the factor $D^2(D^2+B_z^2)^{(r-3)/2}$ increases with $|D|$ also for $1<r<3$, so the same bound $C'|z|Q$ holds. This primitive and the exact differential may be taken $C^1$: away from the origin (6) uses the continuous derivative difference of the two powers, and its integration along $D$ across either coordinate zero has integrable derivatives of order $|\Re\zeta|^{r-2},|\Im\zeta|^{r-2}$. Explicitly the integral is a sum of polynomial factors times primitives of $|D\pm B_z|^{r-1}$ and $D |D\pm B_z|^{r-1}$, hence $C^1$ including zero. The uniform polynomial bounds on $W,\nabla W,Q$ follow for $C\ge2$ by Taylor on $|z|\le(C-1)/2$ and otherwise using $C\le 1+2|z|$ on the complementary region, with degrees bounded by $m+4$.

The analogue of the trace quantity in NEN45-3 §4 is
\[
                (\Re\chi)|\Re\chi|(R_z/C)^{(r-5)/2}.
\]
Its gradient is bounded by $C'\sqrt Q$ by the same differentiation, including for negative exponents since $(r-5)/2>-2$. At $R_z=0$ use the continuous value. It has a uniform polynomial bound by $|\Re\chi|\le C'|z|R_z/C$ and $R_z/C\le C'(1+|z|)$. On $R_z\ge\delta C$ the bound of every finite trace norm again yields uniform integrability of $|\Re\chi|^p$, since the inverse factor when needed grows at most as $(1+|z|)^2$ in the estimate for $|\Re\chi|^2$ and $p>4$. The region $R_z<\delta C$ uses exactly the small factor in that note. All analytic primitive and Hilbert bounds are unchanged since $\chi$ is a quadratic polynomial with uniformly bounded coefficients. These verifications give strong local $L^p$ convergence of a subsequence of $X$ by NEN45-3. In applying that result the second exponent can be taken to be $p/(m+1)$ in place of $p/m$, which is still greater than four.

Finally if $a_0/h\to c$ finite, (5) converges to
\[
       \frac{G(c+X)-G(c)-XG'(c)}{(1+|c|)^{r-2}}
\]
in local $L^{p/(m+1)}$, writing $X$ now for the nonconstant strong limit. Hence $c+X$ and $G(c+X)$ obey the same limiting linear equation, contradicting NEN45-5 with the reduced odd powers. If $|a_0|/h\to\infty$, (5) has limit a nonzero constant times $X^2$ after passing to a sign, by Taylor on bounded $X$ and the uniform polynomial bound. This contradicts NEN45-2. The same local multiplier and tail justifications as in NEN45-4 apply in all cases.

## Scope

The quarter turn in (3) is the real regular-axis kernel of the actual weighted three-dimensional equation, with the moving points kept. The pressure at a moving zero is encoded by the exact Dirichlet condition and the energy work term in NEN45-1. The entire signed term has not been discarded in obtaining the forced subexponential normalization or in N339. It is negligible only after that normalization in (1) of NEN45-3 and its complex continuation. The signed planes against the two sublinear errors are used in N323 and N339; a mixed wave need not obey that separation. No geometry of a genuine arbitrary pair has been shown to force the persistent ordinary companion, a cleared straight access or the finite ratio. This is a conditional exclusion within the one-sheet alternative, not a verdict for the original stage.
