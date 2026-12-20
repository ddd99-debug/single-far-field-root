# Does one prescribed unit plane and its complete complex far field determine every legal three-dimensional Dirichlet obstacle?

## Author-side checks of the retained frequency sector and common-fluid witness

I checked [directed-caps.md](directed-caps.md) §§1, 4, 5 against §7 of [pressure-tilted-flux.md](pressure-tilted-flux.md) and (19), (42) of [tilted-integrated.md](tilted-integrated.md), denoted by D. The checked directed-caps file had SHA-256 `032a45c514922e19101be28688958d6dd9e4a9a0962514130674ee893e1a0a65`. I use (325) as the input of §§2–3 of the draft. I find that (332)–(333) and the resulting (327)–(328) follow with the stated physical scope. Two minor wording issues concern the plane multiplier and the meaning of frequency width. This is an internal check.

### 1. Applying the tilted estimate

Use $\rho=b_{R^2}$ and $L=4096 R^{5/2}$. In (F18) the quantity named $M$ is $\|b_Lw\|_\infty$, while in (325) it is $\|b_Lw\|_2$. Keep the former as $M_\infty$ in (332). The vectors in the cap coordinates are $v=\xi+\zeta e$ and $n$ expressed in the same orthonormal frame. The score is the linear function with gradient $\sqrt{5/4}\,n$. Thus the projection $\chi_-$ in (F18) is in the direction of **$n$**, irrespective of how small $n\cdot e>0$ may be. A translation of coordinates changes Fourier phase and does not rotate either support condition.

The following gives an independent check of the steps of (F18) used in (332). The equations are $(\Delta+1)F=\beta$, $F=-G*\beta$, with the actual outgoing sign. Set $\delta=R^{-2}$, $\gamma=R^{-1/2}$. The inverse kernel of $(1-\Psi_\delta(v))/(1-|v|^2)$ has absolute bound $C|X|^{-1}\exp(-c\sqrt{\delta |X|})$. For the uniform constant near the removed shell it is important that $\psi$ is even. In the radial sine integral the odd pole at $s=1$ cancels to an integral of $\sin(|X|t)/t$ with a bounded-variation cutoff. Derivatives of positive order $j$ of the odd extension of the frequency coefficient have $L^1$ norm bounded by $C^{j+1}(j!)^2\delta^{-j}$, yielding the exponential by integration by parts. The occupied radial length bound gives room volume $O(D^2)$ in every ball of radius $D\ge1$. For centers of radius $>2D$ use the angular aperture $O(D/|x|)$, and for other centers use $r\le3D$. By D(2) with a doubled ball cutoff and D(3) on the unit ball, the weighted convolution bound is $C R^2 M_\infty$. The iterate with $\chi_-(D)$ additionally costs at most $C\gamma^{-3}$ since its kernel is bounded by $Ce^{-c\sqrt{\gamma |X|}}$. In each case the ratio loss of $\rho$ is absorbed by the kernel.

For $\chi_-(D)F$ itself let $X=x-y'$ be observation minus source and $d'=|X|$. In the outgoing integral of (F19) the phase is
\[
                       v\cdot X+t(1-|v|^2),\qquad t\ge0 .
\]
When $n\cdot X\ge-\gamma d'/8$ the derivative along $X/d'$ is at least $d'/2$ through $t=d'/8$. Beyond this, the derivative along $n$ is at least $\gamma t$ because the support has $n\cdot v\le-\gamma$. Thus the inverse phase coordinate scaled by $\gamma^2(d'+t)$ has positive-order derivative bounds $\gamma C^{j+1}j!$ on each slice, by the quadratic inverse on a fixed disk. This cancels the inverse powers per derivative of the Gevrey profile and gives the kernel bound $C\gamma^{-4}e^{-c\gamma\sqrt{d'}}$ after integration in $t$. In the opposite cone the sources are **higher** in score.

Indeed put $u=|x-x_*|/R^2$, $D=256\gamma^{-1}R^2(1+u)$. On $d'\le2D$,
\[
               |y'-x_*|/L\le u/(4096\sqrt R)+(1+u)/8 .
\]
Consequently $\rho(x)/b_L(y')\le Ce^{-c u^{.15}}$. On $d'\le D$ the global kernel bound $C\gamma^{-3}$ and the doubled-ball pressure estimate cost at most $C R^{13/2} M_\infty$. For $d'\ge D$ one has $\gamma\sqrt{d'}\ge(d')^{.3}$, enough for the weight and unit covers on the first cone. In the other cone $n\cdot(y'-x_*)\ge\gamma d'/16$. On a ball of radius $c\gamma d'$ about this source the score exceeds the maximum. By D(19) the radii are also above the eligibility threshold.

The use of D(22) here is its local contraction proof. The displayed bound of D(22) had an initial growth assumption that is unnecessary for this step. Applying D(13) with the ineligible angular cover gives contraction factor $C R^{.47}l/(\gamma d')$ for $l=\lfloor(d')^{.20}\rfloor$ nested cutoffs, bounded by $C(d')^{-.412}$ since $d'\ge R^{5/2}$. The weighted initial norm is at most $C(d')^{3/2}e^{C(d')^{.15}}M_\infty$. The contraction and D(2) thus suffice for summable pressure tails. This proves the cited application with no bound on $Z$, no (304) and no use of the conditional D(26). Combining the three estimates by
\[
    F-P_1(D)F=F_{\rm off}+\chi_-(D)F-\chi_-(D)F_{\rm off}
\]
gives (332), with slack in the power eight.

### 2. The common projection

Fix one sufficiently large numerical $K$ permitted in (325), then choose $C_0$, for example $100(1+K)^2$. On $\operatorname{supp}\Pi_+$ we have $|\xi|\le4K/\sqrt R$ and $|\zeta-1|\le4/R$. In particular $\zeta>0$ eventually and
\[
 n\cdot v\ge -4K/\sqrt R,\qquad
 \big||v|-1\big|\le \big||v|^2-1\big|\le(16K^2+8+16/R)/R .
\]
On $\operatorname{supp}P_1$ the two bounds hold with $2$ and $2/R$ in place of the respective constants. Thus smooth half-size plateaus in both conditions of (326) contain both supports. This gives $\Pi_+\Pi=\Pi_+$ and $P_1\Pi=P_1$ as exact multiplier identities. One need not put $\Pi_-$ in the plateau. The argument is independent of the size of the positive radial component of the score.

For all $b_a$ in the statement one has
\[
       b_a(x)/b_a(x')\le\exp\big((|x-x'|/a)^{.15}\big)
\]
by the Lipschitz bound on $\sqrt{1+|x-x_*|^2/a^2}$ and subadditivity of the power $.15$. Also
\[
   \|b_L/b_{2L}\|_2\le C L^{3/2}
\]
by scaling and the strictly positive leading decay constant $1-2^{-.15}$. The inverse kernels for $\Pi_+$ have uniformly bounded weighted absolute integrals at length $L$. In physical coordinates along $e$ they are modulated scaled kernels at lengths $\sqrt R/K$ and $R$ with fixed rescaled Gevrey decay. For $P_1,\Pi$ the coarser bound $C e^{-c\sqrt{|Y|/R^2}}$ follows since both symbols stay on a fixed compact annulus with derivative costs $C(CR^2)^j(j!)^2$. Its weighted integral is $O(R^6)$ at length $2L$ after the rescaling $Y=R^2Y_0$.

At fixed geometry $Z$ is bounded and has zero trace on the entire upper graph, so all these convolutions are defined both on distributions and by absolute integration. With $J=\|b_{2L}\Pi(D)Z\|_\infty$ one gets, for $M\ge1$,
\[
 c\sqrt R\,M\le\|b_L\Pi_+(D)\Pi(D)Z\|_2
       \le C\|b_L\Pi(D)Z\|_2\le C L^{3/2}J .
\]
For $M<1$ insert the additive one of the draft. Local submean on the harmonic lift of the zero-extended room, and comparability of $b_L$ on unit balls, give $M_\infty\le CM$. There is no switch from a weighted $L^2$ norm directly to an unweighted supremum.

The clean justification for the incident term is the exact multiplier identity $P_1(D)p=P_1(d)p$. In fact $n\cdot d=-2/\sqrt5$ and this value of the multiplier is zero eventually. The sole fact $|p|=1$ used with a general $L^1$ kernel bound would initially give $O(R^6)$, also sufficient for the final absorption. No incident wave other than the prescribed one enters. Now $F=Z-p$, and
\[
    P_1(D)F=P_1(D)\Pi(D)Z-P_1(d)p.
\]
Weighted Young at length $2L$ with $\rho\le b_L\le b_{2L}$ yields
\[
 \|\rho Z\|_\infty+\|\rho w\|_\infty
   \le C(1+R^8 M+R^6 J)\le C R^{12}(1+J).
\]
Here $R^8 L^{3/2} R^{-1/2}=4096^{3/2}R^{45/4}$, below $R^{12}$ in power. This proves (333).

### 3. Scope and witnesses

The two signs of the sine test use the same physical complex solution. Indeed at length $\pi$ the transform of $\sin(z-t_a)$ is $e^{-i\sigma t_a}(-i\sigma\pi/2)$, so the factors of (331) give $e^{-i\sigma t_a}$, equal to $-e^{-i\sigma t_b}$. The width comment in §5 is precise for shrinking the **longitudinal interval** $|\zeta-\sigma|$ in the argument used. At width $R^{-2}$ the square-root measure gain from (329) becomes $R^{-1}$ and the elliptic multiplier on the straight product cap is still $O_K(R^{-1})$. One should distinguish this from prescribing a curved strip in $|v|-1$.

At the witness in D(42) the nonzero own total is either a room value or the common total. An own-fluid point on the other wall would have zero value by the common trace. Since $\rho\ge e^{-1}e^{-(|x-x_*|/R^2)^{.15}}$, the left side of (333) dominates $c e^{c_*R^{.01}\log R}$. Each fixed polynomial cost is absorbed by decreasing the positive exponential constant. Thus (327) follows. Applying the kernel bound in the forward direction gives $J\le C R^6\|b_{2L}Z\|_\infty$. After one more decrease of the constant this ensures a point with (328) since $b_{2L}\le e^{-(|x-x_*|/(2L))^{.15}}$. The new point lies in the common unbounded exterior because the zero extension vanishes on the closed union and radial paths connect the remaining fluid to infinity. No equality of the filtered and actual witness locations is needed. This inference does not restrict the Fourier support of the measured far field or rule out large upward and grazing responses.
