# NHQ46-04. A decaying energy obstruction at power peaks with a finite angular dilation

Use the **two-sided** maxima of NHQ46-02. Suppose some label has $|X-Y|\le C e^{-s}$ along a subsequence. By NHQ46-03 we may pass to a fixed atom $\xi$, use $X(w)=\xi e^{-tw}$, $t=e^{-s}$ and retain a finite dilation $\ell>1$. The original peak coordinate is now $1+i b_t$ with $b_t$ bounded. Put $x_t(w)=\psi(X(w))$, $a_t=x'_t(1)$ and take any locally uniform univalent limit on $\Re w>0$,
\[
                 \Psi(w)=\lim\frac{x_t(w)-x_t(1)}{a_t}.
\]
Existence after extraction follows from ordinary normalized univalent distortion on disk exhaustions. The derivatives do not vanish, $a_t\to0$ by N353, and $\Psi(1)=0$, $\Psi'(1)=1$.

Here is a restriction on such a blowup. Suppose either

* $\sup_{v>1}|\Psi(v)|=\infty$ on the positive real parameter ray, or
* $\xi$ is one of the two genuine axis directions, with $x_t(w)$ on the straight axial ray for real $w$.

Then it is **impossible** that, for $\chi(\tau)=\Psi(e^\tau)$ and $\kappa=\chi''/\chi'$,
\[
             \Im\kappa(\tau)\to0,\qquad \kappa'(\tau)\to0
                                      \quad(\tau\to+\infty).          \tag{1}
\]
The endpoint in (1) is the remote end of the *blown-up parameter*, not a smoothness assertion at the actual missing point. This excludes, for example, the real power and logarithmic chart limits on an axial atom, irrespective of the existence or size of any compact companion. No assumption of axial physical clearance is needed in the second case. We do not obtain (1) for every limiting univalent map.

## 1. Limiting regular two-entry field on the whole half-plane product

On the actual cosine with its regular axis NRS-8 take the unweighted normalization
\[
     W_t(w,v)=\frac{\sqrt{a_t}}{U}\,W^0(x_t(w),x_t(v))
\]
on compact simply connected exhaustions of the product. Here and below we may fix coherent local signs, as the absolute estimates are unchanged. Write $Z_t$ for the same column with the normalized weight $\sqrt{(x_t(v)-x_t(w))/a_t}$. We claim there is a locally uniform analytic limit $W_*$ after subselection. Moreover its weighted version $Z_*$ satisfies
\[
     |Z_*(w,v)|\le C_{c,J} R^{-\alpha},
     \qquad w/R,v/R\in J,\quad |w-v|\ge cR,\quad R\ge R_0(J),       \tag{2}
\]
for each compact $J$ in the right half-plane and $c>0$.

Indeed for two terminal arguments in a fixed compact set separated in the parameter plane, the two bent legs of N353 have the chart clearance used in N357. In the equal-radius case one uses the angular separation instead of a radial gap: if the terminal radii differ by less than a small constant times the larger boundary depth, the initial angular separation is at least a fixed constant times that depth. Take the opposite bends increasing this separation on travelling backwards. At any two backwards radii the angular separation then controls both boundary depths, or one radius is sufficiently small that the radial difference does. For a radial terminal gap one uses exactly N353. On the sets in (2) the constants depend on $J,c$ only for all sufficiently small $t$ depending on $R$. This follows from $1-|X(w)|\sim t\Re w$ and the angular separation $t|\Im(w-v)|$ at fixed $w,v$.

Use (3) of NAP36-kernel and (1) of N357 with $\epsilon<\alpha$. At a terminal depth $s-\log\Re w$, backward time $\tau$ on its leg gives $s-u\ge\log\Re w+\tau$ for the current depth $u$. The price divided by $U$ is at most $(\Re w)^{-\alpha}e^{-\alpha\tau}$ for $u\le s$ by NHQ46-02. When $u>s$ on a fixed compact window, (4) of that result gives a fixed bound instead. All compact initial pieces cost $o(1)$ after normalization since $\log U\ge\alpha s+c_1 T$. The estimates on the other leg use $\Re v$. Thus $Z_t$ is locally bounded off the diagonal, and for the range (2) we obtain the bound there after letting $t\to0$. For the unweighted family use local uniform convergence of the normalized chart differences off the diagonal and the maximum principle in a small circle in the second parameter about the first. This proves normality across the diagonal. In particular no arbitrary singular solution of the limiting equation is being admitted.

By the genuine mixed equation and the vanishing of $a_t$, the limit solves
\[
  (Z_*)_{wv}=\frac{\Psi'(w)\Psi'(v)}{4(\Psi(v)-\Psi(w))^2}Z_* .
\]
By (2) of NHQ46-03 and NNT42 (1) the root with this finite dilation supplies
\[
                            W_*(w,\ell w)=0 .                       \tag{3}
\]
In fact the prescribed entire terms are bounded at the bounded physical positions and their factor $\sqrt{a_t}/U$ tends to zero. One may select values of the multigraph pointwise to pass to this limit. No branch labeling on all of the parameter plane is needed.

## 2. Nontriviality, including the possibly bounded axial ray

In the shifted chart the remote anchored limit $f$ of NHQ46-02 is still nonzero and satisfies its two half-plane bounds. Choose $w_0>0$ with $f(w_0)\ne0$. If $\Psi$ is unbounded along the real ray, take $v\to+\infty$ with $|\Psi(v)|\to\infty$. In the Riemann identity for $(w_0,v)$ the second endpoint and second leg are $O(v^{-\alpha})$ in the limit by the estimates above. On the first leg the normalized integral tends to zero as $v\to\infty$. Indeed, for fixed bounded backward times the physical displacement and velocity on this leg are $O(|a_t|)$ by Koebe at $w_0$, whereas the terminal gap divided by $|a_t|$ tends to $|\Psi(v)-\Psi(w_0)|$. The regular series argument at the end of N357 applies by first taking $t$ small for each $v$. The tails are uniformly dominated by $C_{w_0} e^{-(\alpha-\epsilon)\tau}$. The first anchored endpoint has limiting norm $\|f(w_0)\|$, which proves $W_*\not\equiv0$.

On the genuine axis the following reverse rectangle works even if $\Psi$ is bounded there. Suppose $W_*\equiv0$. Fix $V>2w_0+2$ and let
\[
   x=x_t(w_0),\qquad a=x_t(V),\qquad b=x_t(2V),\qquad c=\psi(r_*\xi).
\]
They are ordered on one straight ray in this order. Apply the Riemann formula on the disjoint rectangle $[a,x]\times[b,c]$ for terminal value $Z(x,c)$. The data on $[a,x]\times\{b\}$ are $o_V(U)$ by the assumed limit, i.e. the ratio tends to zero at fixed $V$. The data on $\{a\}\times[b,c]$ are uniformly $\le C U V^{-\alpha}+o_V(U)$ with $C$ independent of $V$. To see this, apply the forward estimate above with one parameter $V$ and the other $\ge2V$: there is uniform radial gap and both levels are $\le s-\log V$. Through the fixed compact part use the remote test or fixed compact paths with the low anchor, equivalently use N357 until the radius $2r_*$ and a bounded test transport on the remaining segment. For this last transport integrate the mixed equation on the bounded test arc with fixed separation from the final low collar. The normalized bound adds at most $C V^{-\alpha}\int_{s_0}^{s-\log V} L(u)e^{-\alpha(s-\log V-u)}du$ times a fixed factor and a compact error. For example, choosing a later fixed neighborhood of the collar one uses the weighted supremum in $u$ with exponent $\alpha$, absorbing the integral since $L(u)\to0$. All earlier contributions on that compact path are bounded.

In this reverse rectangle both initial-leg kernels have uniformly bounded total variation, including as $t\to0$ and then $V\to\infty$. In fact $\theta=(x-\zeta)(c-\eta)/((x-c)(\zeta-\eta))$ is nonpositive real and monotone on each initial leg by the order along a line. Each $F_n(\theta)$ of NAP36-kernel is between zero and one and monotone there, by the beta integral of $(1-\theta u)^{-1/2}$ against the probability density proportional to $u^{-1/2}(1-u)^{n-1/2}$ on $(0,1)$. The other factor $A^n=((x-\zeta)(c-\eta))^n$ has variation at most $C^n$ there, by bounded length and constant argument. Sum with the two factorials of the true kernel. Consequently $\|f(w_0)\|\le C V^{-\alpha}$ for all large fixed $V$, impossible. This second proof needs the true straight axis but no bound on the inverse-chart derivative there.

## 3. The decaying strip

Put $T_0=(\log\ell)/2$, $w=e^{\tau-\eta}$, $v=e^{\tau+\eta}$, $0<\eta<T_0$. Write
\[
    B(\tau,\eta)=
      \frac{\chi'(\tau-\eta)\chi'(\tau+\eta)}
           {(\chi(\tau+\eta)-\chi(\tau-\eta))^2},\qquad
    P(\tau,\eta)=Z_*(w,v)/\sqrt\eta .
\]
Then
\[
   P_{\tau\tau}-P_{\eta\eta}-\eta^{-1} P_\eta+
       \big(1/(4\eta^2)-B(\tau,\eta)\big)P=0,\qquad
                 P(\tau,T_0)=0 .
\]
The regular unweighted limit and the holomorphic square root of the divided difference give smoothness through $\eta=0$; symmetry also gives $P_\eta(\tau,0)=0$. In fact $P,P_\tau,P_\eta=O(e^{-\alpha\tau})$ on this entire closed interval as $\tau\to\infty$. Apply (2) to fixed-size complex neighborhoods of $\tau,\eta$ away from $\eta=0$ and use a small fixed circle about zero for the regular $P$ there, then Cauchy estimates.

Assume (1) and put $\gamma(\tau)=\Re\kappa(\tau)$. This is bounded by distortion on fixed strip disks for $\chi$, and $\gamma'\to0$. Uniformly on $[0,T_0]$,
\[
   \frac{1}{4\eta^2}-B(\tau,\eta)
       =V_\gamma(\eta)+o(1),\qquad
   V_\gamma(\eta)=\frac{1}{4\eta^2}
             -\frac{\gamma^2}{4\sinh^2(\gamma\eta)}\ge0 ,
\]
with the removable conventions at $\eta=0$ and $\gamma=0$. Indeed each translated normalized map $(\chi(\tau+z)-\chi(\tau))/\chi'(\tau)$ is univalent on the strip and normal on compact subsets. Along any subsequence with $\gamma\to\gamma_0$, every limit has constant logarithmic derivative of its first derivative equal to $\gamma_0$ on the real line by (1), hence is $(e^{\gamma_0 z}-1)/\gamma_0$ with the linear convention at zero. This gives the assertion including the removable difference at zero by holomorphy. Also $\partial_\tau V_{\gamma(\tau)}=o(1)$ uniformly.

For each entry take
\[
 E(\tau)=\tfrac12\int_0^{T_0}
             (|P_\tau|^2+|P_\eta|^2+V_{\gamma(\tau)}|P|^2)\eta d\eta .
\]
The Dirichlet endpoint implies $\int|P|^2\eta d\eta\le C_{T_0}\int|P_\eta|^2\eta d\eta$ by Cauchy–Schwarz from $\eta$ to $T_0$ with the integrable logarithm. Differentiation and integration by parts now yield $|E'|\le o(1)E$, even for complex maps, since the coefficient error is $o(1)$ and there is no boundary term. But $E=O(e^{-2\alpha\tau})$. Integration from any sufficiently late time forces $E$ to vanish there, hence on the late half-strip. The two-variable identity theorem gives $W_*\equiv0$, contrary to §2.

This uses the original incident signs via the genuine pressure and root estimates, not a substitution of a freely chosen limit solution. Two gaps remain substantial. Physical coalescence need not be a disk contact, and the moving chart kernel may fail (1). The argument has not ruled out arbitrary rough approaches, ordinary exits or the full finite alternative.
