# NCY43-06. Single physical tilted high anchor at an actual signed record, to better than inverse height

Keep the low input $a=\psi(x)$ and the high endpoint $Q$ in NCY43-05. On the event considered the low clock law is dominated in the sense of absolute continuity by a Poisson mixture satisfying NCY43-02 and the high clock by a $t$-transform reaching its pole. Write $P\ge1$ for NNT42's fixed exponent. Fix one sign $h=\pm k/2$, $\sigma=\operatorname{sign} h$, put
\[
 \delta=1/(100P),\quad \gamma=1/(10P),\quad \beta=1/(3P),
       \quad R=S^{1-\delta},\quad M=S^{1-2\delta}.
\]
Choose $L$ uniformly in $[S,2S]$, independently of the path. Consider the first hit $\sigma\Re Q=L$ from an ordinary tail start, and restrict to paths with $|Q|\le C_0 S$ on the prefix, for fixed $C_0>3$. Take a fixed test $T$ of large finite modulus. Except for an event of probability tending to zero, at this hit the actual odd anchor $E_h(T,a)=\sqrt{T-a}\,W_h(T,a)$ satisfies
\[
 E_h(T,a)=\epsilon\,\sqrt{Q-a}\,e^{h(Q+a)}
    \exp\left\{\frac{b}{h}
       \left[h^2(T-Q)-\frac1{4(T-a)}+\frac1{4(Q-a)}\right]
                  +O(S^{-1-\beta/2})\right\},\qquad \epsilon=\pm1 . \tag{1}
\]
The coefficient $b$ is $0$ or the derivative with respect to $Q$ of a locally chosen holomorphic low coordinate on a disk of radius $cR$ accompanying the hit, with $|b|\le C S^{-1-\beta}$. The same estimate applies after adding a bounded regular term at $T$ by enlarging the error. For the signed physical coordinates $h$ is real. The sign $\epsilon$ accounts for the chosen determinations and square roots. This is a **one-sign** assertion at a time. Neither a common $b$ after transport to the opposite gate nor two-end synchronization is asserted.

The assertion is localizable to any countably chosen final interval on which $|Q|>2T_0$, as in NCY43-05. All estimates with high probability may be taken under the dominating high or low law on events where the relevant properties hold. They remain true under absolute continuity after restriction to the joint event. For the earlier compact initial portion the two signed running maxima and high costs are fixed bounded random variables, irrelevant as $S\to\infty$.

## 1. Two possible regimes at the previous gate

Let $\tau_0$ be first contact with $\sigma\Re Q=L-M$, $\tau$ that with $L$. Write $Q_0=Q(\tau_0)$. With probability tending to one on the event considered, the intervening excursion stays in $|Q-Q_0|<R/100$. Indeed ordinary Brownian motion starting at $Q_0$ misses the indicated line before leaving this disk with probability tending uniformly to zero, by rescaling and hitting the real-coordinate line, since $M/R\to0$. In this disk the high $t$-transform changes the probabilities by a bounded factor, by $g(Q)=\log |Q|+O(1)$ there. Earlier killing can only remove entire successful prefixes.

First suppose the Euclidean disk-coordinate depth $t(x)=S^{-K}$ has not yet been touched at $\tau_0$, with $K$ a sufficiently large fixed constant, say $200$. Use the buffered disks in NCY43-05, now chosen with initial positions on each segment and enough additional room that any point of the segment has normalized $|z|\le1/2$ in NCY43-04. Use the full list up to the *first* hit of $S^{-K}$, independently of $L$. For almost every path this list has polylogarithmic length, and the real intervals excluded by NCY43-04 have total length $o(S)$, also after shifting by $M$ and reflecting to the chosen gate. Dominated convergence on the independent uniform choice of $L$ gives an $o(1)$ exceptional probability. In what follows choose the Taylor precision of NCY43-04 as high as desired depending on $K,P,d$, in particular for errors of order $S^{-100}$ or smaller after the substitutions below. The count bound is unaffected.

### A coherent approximant

At the selected disk containing the point of contact with $L-M$, (2) of NCY43-04, applied until exit, keeps the inverse path within the buffered low disk on the intervening excursion. For this use the stronger event that the excursion stays within $R/(\log S)^3$, which has the same probability conclusion since $M(\log S)^3/R\to0$. To see that a *single* approximating inverse branch can be used, any distinct bounded inverse branches over the disk have nonvanishing difference by exclusion of the square-free discriminant. Their difference is bounded by a constant on $|Q-Q_0|<2R$. If the two branches are within $2S^{-A}$ anywhere on the excursion, Harnack applied to the logarithm of a larger constant divided by the modulus of the difference puts them within $C S^{-cA}$ throughout $|Q-Q_0|<R/2$ with an absolute $c>0$. The continuous trajectory is covered by finitely many closed tests of (1) of NCY43-04. The intersecting-test chains join all indices used, so summing at most $C\log S$ such differences proves the required coherence, with $A$ increased once. Take the approximant $z(Q)$ selected at the start. By a fixed shrink to $|Q-Q_0|<c_0R$ its values have modulus $<1$, since it starts within $1/2+o(1)$ and has derivative $O(1/R)$. On this disk the corresponding physical low function $a_*(Q)$ satisfies
\[
        |a_*'|\le C t_0^{3/4} / R\le C S^{-1-\beta},                \tag{2}
\]
where $t_0$ denotes the depth of the buffered disk. This uses $t_0\le C S^{-1/P}$ from $|Q_0|\ge S/2$ and the NNT42 bound, together with NCY43-02. The approximant agrees with the actual low endpoint in normalized disk position to arbitrarily high power accuracy throughout the excursion. On the whole smaller disk in $Q$ it has a true high root $Q'$ differing from $Q$ by an arbitrarily high inverse power: the polynomial equation of NCY43-04 is exact on the approximant, and the true equation is monic in $Q$, with the stated Taylor accuracy. This statement does not choose a label on the disk.

At either end the actual low point and the approximating low point may be joined by a segment of arbitrarily high power smallness in the normalized disk. At every intermediate point there is still a genuine high root within $S^{-100}$ of the corresponding endpoint $Q$. Indeed varying the monic equation's coefficients on this segment costs at most a polynomial in $S$ times the normalized displacement by Cauchy on the buffered disk. Evaluate the displaced polynomial at the known root and take the $d$th root of its modulus. The mixed derivative equation on this tiny segment shows that the test derivative norm at the initial approximant has the same upper log price as (1) of NCY43-05 with $H=|h|(L-M)$, up to $O(1)$. The transfer back at the final endpoint is given below.

## 2. From the local approximant to the true anchor

On the approximant use the holomorphic function $Z(q,Q)=Z_h(q,a_*(Q))$, with $q$ in the fixed exterior annulus $T_0\le |q|\le C_1 S$ and $C_1>C_0+2$ enlarged if needed. Put $N=\sup |Z_q|$ there and $p(Q)=\sqrt{Q-a_*}\exp(h(Q+a_*))$. By the nearby genuine root and the NNT42 entire sine bound,
\[
 \sup |Z|\le C \sqrt S\,e^{\Re(hQ)}+CSN,\qquad
                      Z_{qQ}=a_*' V(q-a_*)Z .                      \tag{3}
\]
The root at $Q'$ gives the first term; the sine part is exponentially smaller on this whole smaller disk by $\Re(hQ)\ge cS$. No free-field derivative identity was used for the exterior response.

Move vertically from $Q_0$ on its signed line as far as necessary inside a buffered rectangle, then horizontally in the growing sign. The vertical range can be chosen $o(R)$ containing both endpoint imaginary parts and a margin $M$. By (2), (3) and Gronwall the log cost on the initial vertical segment is at most $|h|(L-M)+O(S^{1-\gamma}+R S^{-\beta})$, whose error is $o(M)$. Along each horizontal segment the homogeneous growth rate is $O(S^{-\beta})$ and the inhomogeneous contribution is bounded by integrating $C S^{-1-\beta}\sqrt S \exp(\Re(hQ))$ against that growth. It follows after advancing $M/2$ and up to a fixed fraction of $M$ beyond the final point that
\[
                           N\le C S^{-1-\beta}|p(Q)|.
\]
At $q=Q$, the distance to a genuine $Q'$ is at most $S^{-100}$, so
\[
                     Z(Q,Q)=\epsilon p(Q)(1+O(S^{-90})).
\]
The sign is constant on the connected smaller rectangle by continuity, since the two possibilities are disjoint. Consequently throughout the $q$ annulus $Z=\epsilon p(1+O(S^{-\beta}))$. The entire rectangle is used only for the approximant, not for the unknown moving inverse.

Let $\mathcal L=Z_q/Z$, $\mathcal D=Z_Q/Z$. Cauchy on a disk of radius $c M$ gives $|\mathcal L_Q|\le C S^{-1-\beta}/M$ uniformly in $q$. The logarithmic derivative of the last diagonal identity, and integration in $q$ of $\mathcal D_q=\mathcal L_Q$, give $\mathcal D=h+O(S^{-1})$ uniformly at the endpoint and on a smaller disk there: the length cost is $O(S^{-\beta}/M)=O(S^{-1})$ because $2\delta<\beta$. The exact mixed equation now gives
\[
               \mathcal L=\frac{a_*'}h V(q-a_*)+
                                  O(S^{-2-\beta+2\delta}).
\]
Integrate from $Q$ to $T$ along exterior paths of length $O(S)$. The rational part integrates exactly as in (1). This proves the anchor formula on the approximant with $b=a_*'$ and room in the error.

On the short return segment to the true endpoint of §1 integrate (3) in the physical low variable with $Q$ fixed, using the nearby exact roots throughout. It changes $Z_q$ by $O(S^{-90}|p|)$ by Gronwall. The value at $q=Q$ is given up to the same relative precision at each point by a true root, with a constant sign by continuity. Integrating the derivative difference to $T$ transfers (1) to the true endpoint, with the true $a$ inserted. This last step is needed since small changes in a low singular point alone do not bound the field variation there.

## 3. If the low depth reached $S^{-K}$ earlier

In this case freeze the high derivative from the **first** such low contact. On the preceding prefix apply NCY43-05 with running signed maximum $|h|(L-M)$; this bounds the initial high derivative by $\exp(|h|(L-M)+o(M))$. We give the stochastic argument for the suffix to avoid an assumption of finite total variation.

Use the Poisson-conditioned disk law of the low coordinate at each admitted angle and the Cayley path proof of NCY43-03. Write $a=M_a+D_a$ as conformal local martingale plus drift. Almost surely from the first contact with depth $S^{-K}$ until exit one has
\[
     [M_a]_{\rm remaining}\le S^{-K},\qquad
                     {\rm Var}(D_a)_{\rm remaining}\le S^{-K/2}     \tag{4}
\]
for large $S$, with either real quadratic variation convention. Indeed on the $n$th Cayley band the disk depth is $2^{-n/2}$ times upper and lower polynomial factors in $n$. The inverse Cayley derivative there is $O(2^{-n}\operatorname{poly}(n))$, the physical derivative at most $t(x)^{-1/4}$, and the vertical drift at most $2^{-n/2}\operatorname{poly}(n)$. The physical clock and drift over that band are thus at most $2^{-3n/4}$ and $2^{-3n/8}$ times polynomial factors respectively. The first contact occurs at $n=2K\log_2 S+O(\log\log S)$, so summing proves (4). These path estimates are used by stopping at their deterministic bounds.

On a slightly enlarged fixed exterior annulus take the $L^2$ area norm of $B=Z_{h,q}(q,a)$ in $q$. It is holomorphic in the low slot on every current chart and satisfies
\[
                  dB= V(q-a)Z_h(q,a)\, da .
\]
The instantaneous integrand has norm at most
\[
                       C S^3(e^{|h|L}+\|B\|_2).
\]
To check this, the actual root $Q$ before the hit is bounded within the enlarged annulus with fixed margin and has $|Z_h(Q,a)|\le C\sqrt S\, e^{|h|L}$ by the true exponents. Use interior evaluation of $B$ on the path from $Q$ to a fixed remote test at cost $O(S)\|B\|_2$. From that test to the interior circle use compact turns, then integrate radially to each $q$ in the enlarged annulus. Cauchy–Schwarz on the rays and subsequent area integration give the displayed polynomial loss, including both boundary collars without any boundary point evaluation. The coefficient $V$ is uniformly bounded on this domain.

Stop also at $\|B\|_2=S^{-10}e^{|h|L}$, and at violation of the path buffers. On the event with the stated small initial cost, initial norm is below half this bound. Under (4) the drift variation is $O(S^{3-K/2}e^{|h|L})$ and the martingale maximum has second moment at most $C S^{6-K}e^{2|h|L}$ by the Hilbert space square estimate. Thus hitting the norm cutoff costs $o(1)$ for $K=200$. This applies for each deterministic $L$, also on the independent uniform average, by stopping and conditioning at the low contact. The pole clock and the low clock are not treated as independent. Interior evaluation yields $|Z_{h,q}|\le C S^{-10} e^{|h|L}$ on the smaller annulus. Integrating from the actual high root at the hit to $T$ proves (1) with $b=0$.

All the estimates retain the spherical outgoing signs and the entire part of the pure physical solution. The leading contact value used in (3) would change for a genuinely mixed incident field. The fact that $b$ is small is insufficient by itself to discard the displayed correction at inverse-height precision.