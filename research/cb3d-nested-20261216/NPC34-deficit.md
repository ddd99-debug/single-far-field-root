# NPC34-03. Second-order characteristic capacity deficit for arbitrary angular corrections

Use the geometry, normalized parabolic measure $dx\,dy\,d\vartheta/(2\pi)$ and $A_0,\Lambda$ from NPC34-01. This note has a different derivative and a horizon-dependent penalty. It retains the spatial test on the entire physical exterior of $A$ with controls on the complete wall of $B$. The purpose of the derivative modification is to cover arbitrary $L^2$ amendments, without differentiating rough data near the singular parabolic axis.

Fix a length $l>0$ and $P=2\pi/k$. Use the free variable $J$ in the weighted $L^2$ space for $A_0$ and reconstruct
\[
 W=\bar p g=-\int_x^\infty J(t,y,\vartheta)\,dt-l J(x,y,\vartheta),
 \qquad
 \mathcal A J=\frac1P\int_0^P J(x+s,y,\vartheta)\,ds .                   \tag{1}
\]
This is injective. In fact writing $B_l W(x)=\int_0^\infty e^{-s/l}W(x+s)\,ds/l$, one has $J=(B_l W-W)/l$ since $B_l W=-\int_x^\infty J$. The latter identity follows by Fubini using the finite resistance and the elementary exponential integral. For an absolutely continuous decaying field $W$ with finite energy of NPC34-01 this equals $B_l W_x$. The same formula $J=(B_l W-W)/l$ reconstructs every compactly supported locally square-integrable $W$ for which the weighted $J$ is square integrable. The field $g$ defined by (1) has the local $L^2$ bound of NPC34-01 up to a fixed factor, since $r\le C A_0(r)$ for the new local term.

Take $R=T+C$ with fixed $C>0$ enclosing the complete support of the wave controls. For a fixed penalty $\lambda>0$ put
\[
  E_{\lambda,T}(g)=\fint d\vartheta\int\!\int
      A_0(r)\left[|J|^2+\lambda\,{\bf1}_{r<R-P}|\mathcal A J|^2\right]dx\,dy .
                                                                         \tag{2}
\]
Let $K_{\lambda,T}$ be the least cost in (2) with $\Gamma S(t)(p+g)=0$ for $|t|<T$, equivalently the wave supremum as in NPC34-01 with the dual of (2). The averaging is bounded by Jensen and monotonicity of $A_0$. We use
\[
     C_R=\frac{R}{\Lambda(R)},\qquad
     \mathcal D=\inf_{\eta\in\mathcal H}\|\eta\|_{L^2(S^2)}^2,
\]
with $\mathcal H$ the set of actual matched incident amendments from N229. Then for a nonmatching pure experiment, writing $1/\infty=0$,
\[
 \begin{split}
 \frac{(\beta-1)(1+k^2l^2)}{4\pi\mathcal D}
 &\ \le\ \liminf_{T\to\infty}\log T\, (1-K_{\lambda,T}/C_R)\\
 &\ \le\ \limsup_{T\to\infty}\log T\, (1-K_{\lambda,T}/C_R)\\
 &\ \le\ \frac{(\beta-1)(1+k^2l^2)}{4\pi\mathcal D}
                   +\frac{\beta-1}{\lambda}.                            \tag{3}
 \end{split}
\]
Thus the lower and upper limits have the same limit as $\lambda\to\infty$. For a pure match $K_{\lambda,T}=O_\lambda(1)$, so the scaled deficit diverges and the same iterated expression is infinite. No exact inner limit for a fixed positive $\lambda$ is required. This estimates the first term after complete leading-capacity saturation without assuming a spectral gap to approximate angular data.

## Admissible upper costs

For every $T$ take
\[
 J_0(x,y)=\frac{{\bf1}_{0<y<2R,\ r>R}}{2\Lambda(R) A_0(r)}.
\]
Its reconstructed $W$ is $-1$ for $r<R$ and the averaged penalty is zero. Thus it gives a feasible correction of cost $C_R$. For a pure match the actual scattered field extended as in NPC34-01 gives a bound independent of $T$ for fixed $\lambda$, by averaging and monotonicity.

For an actual amendment $\eta\in\mathcal H$ let $s=U_\eta^0-p$, using the physical amended total extended by zero through $A$. Truncate $s$ by a bounded smooth cutoff $\xi_R$ equal to one up to $R$ and zero after $R+1$. Write $W_1=\bar p\,\xi_R s$ and $J_1=(B_l W_1-W_1)/l$. Then
\[
  E_{\lambda,T}(\xi_R s)
     = \frac{4\pi}{1+k^2 l^2}\|\eta\|_2^2\,T\log^\beta T
                                  +o_\lambda(T\log^\beta T).            \tag{4}
\]
For smooth densities the two remote terms after division by $p$ are
$r^{-1}e^{-ikx}b_-(\omega)$ and $r^{-1}e^{iky}b_+(\omega)$ with
$\|b_-\|^2=4\pi^2\|\eta\|^2/k^2$. For $r\to\infty$, away from the cutoff transition, the first is multiplied at leading order by $-ik/(1+ikl)$ in $J_1$, while the second has zero leading term. Averaging $J_1$ over $P$ kills the remaining leading term. For a precise integration argument scale $r=Tu$ and use $dx\,dy=2r\,dr\,dc$ with $c=z/r$. For fixed $0<u<1$, angle off the two poles and each fixed shift $s'\ge0$, $r(x+s',y)/r\to1$ and the angular argument tends to the same angle. The exponentials in $x,y$ change by the stated shift phases. The exponentially averaged limits follow by domination since the smooth demodulated field is bounded by $C/(1+r)$, and so are its averages. The same bound permits dominated convergence in the scaled cost including the transition. The factors $2r\,dr\,dc\,d\vartheta/(2\pi)$ give the constant in (4).

For a rough density approximate only its incident correction by smooth densities, keeping the actual scatter fixed. In the square-root of the cost the error is at most
$C_{\lambda,l}\sqrt{T\log^\beta T}\|\eta-\eta_n\|$. Indeed for the undifferentiated $W_1$ norm with weight $A_0$ use $A_0/r\le C\log^\beta T$ for $1\le r\le R+1$ and the Herglotz $L^2$ ball estimate in NWC33-02. On the fixed small ball the uniform Herglotz bound suffices, and the term in the material can be kept fixed. Both averaging operators are contractions for the $A_0$ norm. This proves (4) for every actual density.

The cross term between $J_0$ and $J_1$ costs $o(C_R)$: the overlap is in $R<r<R+1$, where $|J_1|$ is uniformly bounded by the ordinary $L^2$ angular integral estimate and the outgoing decay. Its absolute integral against $A_0 J_0$ is a priori $O(C_R)$, and the bound is little-oh since the actual Herglotz field tends uniformly to zero there. To see this decay approximate its angular density in $L^1$ by smooth densities and use their ordinary stationary phase estimates. The penalty gives no cross term. Now combine $(1-c)J_0+cJ_1$ with real $c$ of order $1/\log T$. It is feasible because its total is $cU_\eta$ through $r<R$ on $G_A$. Choosing
\[
               c=\frac{(\beta-1)(1+k^2 l^2)}
                             {4\pi\|\eta\|^2\log T}
\]
and expanding the energy gives the first inequality in (3), upon taking the infimum of the density norm. For the empty case just use $J_0$.

## Wave lower bound with the subleading endpoint retained

Use the negative-sign pulse of NWC33-01 with a fixed smooth spatial load, $a=a_-$, $a_*=a(-d)\ne0$. Take real envelopes $\chi_T$ equal to one on
$[2/\log^2 T,1-2/\log^2 T]$, zero outside $[1/\log^2 T,1-1/\log^2 T]$, bounded by one and with $j$-th derivatives $O_j(\log^{2j}T)$. All fixed-order expansion and compact errors of NWC33-01 remain valid allowing fixed powers of $\log T$ in their estimates: the bounds used there involve only finitely many Schwartz seminorms for each requested order. In particular
\[
 |\langle V_-,p\rangle|^2
     =4\pi^2 T^2 |a_*|^2 k^{-2}\left(1+O(\log^{-2}T)\right).
\]
By (1) the unpenalized dual source in the $J$ variable, up to a common sign, is
\[
                        Q_{V_-}+\pi l r\bar p V_- .
\]
Write $w=A_0^{-1}$. Using NPC34-02 (3), in the weighted $L^2(w\,dx\,dy\,d\vartheta/(2\pi))$ this source is the sum
\[
   C(y)=\frac{\pi}{ik}a_*\chi_T(y/(2T)),\qquad
   B(x,y,\vartheta)=\pi(l-1/(ik))e^{-ikx}a(\omega)\chi_T(r/T),          \tag{5}
\]
up to error $o(\sqrt{T/\log^\beta T})$ in the interior $r<R$ and error $o(\sqrt{T\Lambda(T)}/\log T)$ in the exterior $r>R$. Here and below the exterior source is just $C$ up to the error.

For completeness, the oscillatory primitive remainder in (3) of NPC34-02 is $O(T^{-1/2}\log^N T)$ uniformly for some fixed $N$. In scaled $s=x/T$, $Y=y/T$ the first and second angular derivatives with respect to $s$ on the envelope support are bounded respectively by $C\log^N T(1+s^{-1/2})$ and $C\log^N T(1+s^{-3/2})$, by differentiation of the displayed unit direction there and $s+Y\ge2/\log^2 T$. Integrate absolutely up to $s=1/T$, then once by parts. The next term of the smooth expansion contributes a further $O(T^{-1}\log^N T)$ by the bounded variation argument. The remaining field error of $L^2$ size $O(T^{-3/2}\log^N T)$ is negligible in the dual by the local estimate from (1). The integrals of $w$ needed for the two regions are $O(T/\log^\beta T)$ within the ball and $O(T\Lambda(T))$ beyond the ball on the support $0<y<2R$. These justify (5) with the stated precision.

The constant $C$ inside the ball is paid for by the additional averaging term, not by the main norm. Indeed on each $y$ line use $C$ as a test on $r<R-P$ for $\mathcal A J$. Its adjoint under flat $dx$ represents $C$ on $r<R$ apart from $x<P$ and a fixed-width shell at radius $R$. The $w$ measure of these exceptions in the ball is $O(1)+O(\log^{-\beta}T)$ by the finite resistance and the polar integral respectively. Their dual norms are negligible. By Cauchy–Schwarz in the product of the two energy spaces, an upper bound on the squared dual norm is therefore the sum of the following contributions:
\[
 \begin{array}{ll}
 r>R:&
       4\pi^2 k^{-2}|a_*|^2 T\Lambda(T)
                           (1+o(1/\log T)),\\
 r<R,\ \text{main}:&
       \pi(l^2+k^{-2})\|a\|^2\,T/\log^\beta T
                           +o(T/\log^\beta T),\\
 r<R,\ \text{averaged}:&
       4\pi^2 k^{-2}|a_*|^2\lambda^{-1}T/\log^\beta T
                           +o_\lambda(T/\log^\beta T).
 \end{array}
\]
The first uses $\int_{x>2R-y}w\,dx=2\Lambda(R)$ on the support of $C$. The other two follow from polar coordinates and $\int_0^R r w(r)\,dr\sim T/\log^\beta T$ with bounded cutoffs tending to one a.e. after scaling. Division of the numerator by this bound yields
\[
 \limsup_T\log T(1-K_{\lambda,T}/C_R)
   \le(\beta-1)\left[
      \frac{(1+k^2l^2)\|a\|^2}{4\pi |a_*|^2}+\frac1\lambda\right].
\]
Finally NWC33-02 gives $\sup |a_*|^2/\|a\|^2=\mathcal D$, including the infinite case. This proves (3).

The two signs enter differently: the incoming carrier survives in $J_1$ and is killed by its period average, while the outgoing carrier is killed at leading order already in $J_1$. A positive-sign pulse after demodulation typically has a primitive of order $T$ in place of the bounded interior oscillation in (5). Ignoring that order would incorrectly manufacture an unbounded pure cost. The R998 example lies on the finite positive deficit side since its amendment is nonzero and the affine set is closed.
