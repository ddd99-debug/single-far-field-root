# NRP30. Signed angular tests for each replacement, with the errors summed over all marks

Use the physical one-puncture alternative, $m=Ln$ with fixed $L>1$, and the selection, projected motion and old-high counting law of N213, N215, N217, N219. Write $\mathbb E_*$ for its expectation, $\mathcal F$ for the earlier history, $Y$ for the chosen actual old high over $X_n$, and $A$ for the initial event that $Y$ is the unique label above 1. We always include $A$ in the estimates that sum over the other initial labels $Z$. Put $d=\operatorname{cap}K_m$, $s=-\log d=o(\log m)$, $z(y)=\Phi_m^{-1}(y)$, $a_0=2/k$ and $B(u)=\tanh(\pi u/(4a_0))$. Use the true continuation of every separate mark, without assuming a bound on the number of labels near zero.

As in N215, stop the marked $X,Y$ edge at the earlier $K_m$ contact, denoted by $*$, take $D=\{|Y_*|\le1\}$, and let $\zeta$ be the terminal disk angle of $Y$ after auxiliary completion if necessary. Continue $X$ separately to its own contact and use the original labels over this projection for $Y_m,Z_m$. The auxiliary $Y$ completion may be sampled independently of the later $X$ motion conditional on the joint stop. We use **actual replacement**
\[
       R_Z=\{|Y_m|\le1,\ |Z_m|>1,\ 
                  \text{there is just one high at }X_m\}.
\]
These events are disjoint over $Z$ and contained in $D$, since on $D^c$ the $X$ contact is first and $Y_m=Y_*$ is high. Ties in the *high count* cost a power-small probability by NFA28-gap after the old normalization. No comparison to the history on which $Y$ itself returns high after first becoming small is needed.

Use the bounded test $\mathcal B_m(Z)=B(Z/m)$ within $|\Im(Z/m)|\le b$ for a fixed $a_0<b<2a_0$, and any uniformly bounded cutoff agreeing there, for example zero elsewhere. For each fixed $q\ge1$, integer $0\le p<q$, and arbitrary earlier-history-measurable choices of disk analytic functions $H_Z$, one **per** previous low mark with $\|H_Z\|_\infty\le1$,
\[
 \mathbb E_*\mathbf1_A\sum_Z
  \left|\mathbb E_*\!\left[
    \mathbf1_{R_Z}\zeta^{-p}H_Z(\zeta)\mathcal B_m(Z_m)^q
                     \mid\mathcal F\right]\right|\le C_{p,q} m^{-c_{p,q}}
                                                                    \tag{1}
\]
for some positive exponent. This includes the full positive angular test with $p=0$ and the negative angular orders through $q-1$; it is not a claim for $p=q$.

## 1. Preliminary integrability and crossing estimates

All estimates in the proof may first use the original $X$ law on $A$ and then divide by $\alpha_n$. This factor is $O(\log m)$ by NFA28-gap and the lower price, and is absorbed into any stated power error by decreasing the exponent. On $A$ the old history selects just one primary $Y$ and does not duplicate the list of $Z$.

Here are integrability facts used below. With the original unweighted law, at the $X$ contact let
\[
        M_m(X_m)=\sum_{a\text{ over }X_m}\log^+(2|a|).
\]
Its $L^r$ norms are $O_r(1+\log m)$ for every fixed finite $r\ge1$. Indeed the total above $1/2$ other than the largest is bounded by $C(1+\log m+\log(1+A_m))$ by NPA27-product (6),(7), where $A_m$ has bounded mean. To control the largest, on $|a|=T\ge C m$ the radial estimate of NMA26-price gives $F_m(a)\le C\exp(-c(m+\sqrt T))$ when $|\Im a|\ge C'(m+\sqrt T)$ with $C'$ large. The proof divides both determinations of the growing sign by the prescribed plane and uses the annular product estimate, with the cost $m+C\sqrt T$ and the same integrable radial length factor at every $T$. On the rest of the circle $F_m(a)\le 3 f_m(1)$ by the subharmonic comparison from infinity. Thus
\[
 \mu_m\{|a|>2T\}\le (\log2)^{-1} f_m(T)
     \le C e^{-c(m+\sqrt T)}+C(\log m)(m/T+1/\sqrt T)
\]
by reciprocity. Integrating the log tail gives the asserted moment bounds. The Poisson majorant of the subharmonic sum $\sum \log^+(2|a|)$ in the exterior exists by the truncated reciprocity argument in N213 (2), now at cutoff $1/2$. It is the uniformly integrable conditional martingale of this terminal sum along the projection. Thus $\sup_t\#\{|a(t)|\ge1\}$ up to the $X$ contact has at most these same $L^r$ bounds (for $r>1$) up to fixed constants, by the maximal inequality.

There is a different useful bound for the number of **distinct** old marks ever active in this count after $\tau_n$:
\[
      \mathbb E_*\mathbf1_A\sum_Z
             \mathbf1_{\{\sup_{[\tau_n,\tau_m]}|Z|\ge1\}}
            \le C(\log m)/\alpha_n .                                \tag{2}
\]
Indeed, stop each separate $\log^+(2|Z|)$ at its first visit to $|Z|\ge1$ and compare its value to the conditional expected terminal value there by subharmonicity. The majorant just proved supplies optional integrability. The encounter costs at least $\log2$. Sum the terminal contributions by injection of the continued marks and monotone convergence. In particular countably many eligible marks can be tested with different bounded analytic multipliers after their separate first activations.

We use height cutoffs with $0<\eta\ll1$, to be chosen according to $p,q$. In unscaled coordinates put $\Xi(a)$ equal to 1 on
\[
             |\Im a|\le b m,\qquad |\Re a|\le m^{1+\eta},
\]
zero outside a rectangle enlarged to $b' m,2m^{1+\eta}$ with $b<b'<2a_0$, smooth with first and second derivatives $O(1/m)$ and $O(1/m^2)$. On its derivative bands $F_m(a)\le C\exp(-c m^{\eta})$. For the horizontal parts this follows from the preceding growing sign estimate with the strict margin over $a_0$ and $\sqrt{|a|}=o(m)$. For the vertical parts use the horizontal-band estimates starting strictly above $a_0$ and the harmonic rectangle argument of NST29-moments §1, with length comparable to $m^\eta$ in the scaled variable, extending the horizontal rectangle a fixed fraction beyond the $|\Re a|$ range. The same proof shows that terminal count outside the inner rectangle is $O(\exp(-c' m^\eta))$ for the real-end part: take a circle of radius, for example, $\frac12 m^{1+\eta}$, bound its entire trace by these two comparisons and use the radial reciprocal formula. The horizontal part on the remaining bounded range obeys the same estimate by testing the Riesz measure with a smooth nonnegative cutoff on a slightly larger off-strip region. The corresponding assertions hold at $n$ too when its heights are tested on this later larger scale. These estimates keep the incident plane in the propagation of the two actual scattered profiles.

## 2. First joint motion

Let $\chi(a)$ be a smooth radial cutoff, zero for $|a|\le1$, one for $|a|\ge2$. Test on $[\tau_n,*]$ by the products
\[
     T_Z(Y)=\Xi(Y)\, z(Y)^{-p}H_Z(z(Y)),\qquad
     Q(Z)=\chi(Z)\,\Xi(Z)\,B(Z/m)^q .
\]
The first argument stays exterior until this stop. Throughout the support, $|z(Y)|^{-p}\le C (m^{1+\eta}/d)^p=:K$, by exterior distortion and the elementary upper bound for $g_m$ at small points. The factor $T_Z$ is holomorphic except on the large cutoff bands. For the derivative estimates up to the stop, on the full disk replace $\Xi(\Phi_m(z))z^{-p}$ by the reciprocal power with its pole smoothly cut off at radius $r=c d/m^{1+\eta}$, agreeing with $z^{-p}$ on the support. The product $T_Z$ is a bounded smooth function in the disk interior. On the support of $\nabla\Xi(\Phi_m(z))$, $|z|=O(d/m)$ and $|H_Z'|=O(1)$ by the interior bound. The coefficients of its nonholomorphic derivatives and Laplacian in $Y$ are bounded by a fixed power of $m$ there. For the conditional bracket claim it is simpler to use the product rule: the bounded analytic $H_Z$ costs $O(1)$ in expected bracket, with multiplier $O(K)$. The derivative of the cutoff reciprocal and that of $\Xi(\Phi_m(z))$ multiplied by $|z|^{-p}$ have a polynomial bound on their supports. For the reciprocal derivative on $|z|\ge r$ the desired integrated estimate follows by disk Green from any starting point, at most $C K^2(1+|\log r|)$ by integration of $|z|^{-2p-2}$ there. The extra logarithm is harmless. The terms differentiating $\Xi$ are only used with the full occupation estimate on its bands, as detailed next.

In the product drift the following estimates suffice and also avoid a uniform conditional claim about visits to the large cutoff. Before normalization by $\alpha_n$, the absolute drift and bracket from $\Delta T_Z$ and the **antiholomorphic** part of $dT_Z$ are exponentially small in total even with any fixed polynomial weights per active mark. Indeed $\Xi$ is the only source, the derivatives on its bands have polynomial size, and the chosen $Y$ there has occupation in its clock bounded by $C F_m(a)dA(a)$ by the area formula of NHJ27-clocks. One can stop all motions additionally when the Poisson majorant of $M_m$ first exceeds $m^\eta$, so at any time there are at most $C m^\eta$ marks multiplying these derivatives. The probability of this extra stop is smaller than any fixed negative power by the moment bound of §1. Products at the extra stop and at the actual stop on that event are discarded using their polynomial bound times the supremum count and the same moment estimate. Equivalently, all the estimates below can be applied before this extra stop. The same exponential bound controls the part of the bracket of $T_Z$ coming from differentiating $\Xi$.

For explicitness the **remaining** sum of expected brackets of $T_Z$ while $Q$ or its derivatives can be nonzero is bounded by
\[
                    C K^2 (1+\log m)^{C_1}/\alpha_n .               \tag{3}
\]
Indeed use (2) and start each bracket at first activation. For the reciprocal term just invoked, the disk Green kernel from any point is bounded by $\log(2/|z-z_0|)$, so its integral against $|z|^{-2p-2}$ on each annulus $u<|z|<2u$ is at most $C u^{-2p}(1+|\log u|)$ by rescaling. Sum dyadically for $p>0$; for $p=0$ this derivative is zero. These estimates use the disk clock stopped no later than exit and include no singularity at infinity. All martingale products can first be stopped short of the disk boundary, then passed by dominated convergence. In fact the finite upper contour and a nonzero terminal value of the projections suffice for the coordinate limits.

The derivatives $\Delta Q,\partial_{\bar Z}Q$ are supported on the exponentially inexpensive large cutoff and on $1\le |Z|\le2$ where both have size $\le C_q m^{-q}$. The total expected occupation there in the $Z$ clocks is at most $C f_m/\alpha_n$ by N211 (5) with the area formula. The original $X$ start is on a sufficiently large smooth annulus to dominate the occupation on this compact active range, as in NHJ27-clocks (choose it larger than the uniform bound of $|X|$ when $|Z|\ge1$). Thus the total absolute drift of $Q$ is at most $C m^{-q}(1+\log m)^C/\alpha_n$, and the bracket from the antiholomorphic derivative has the same bound with $m^{-2q}$. The full brackets of $Q$ summed over activations are at most polynomial in $m$ by Itô applied to $|Q|^2$, the drift estimate and (2). Only cross terms with an antiholomorphic derivative survive in the product drift, by local holomorphic projection of both labels on the common normalization. Using Cauchy–Schwarz with (3), the total absolute drift of the products has expectation
\[
                         \le K m^{-q}(1+\log m)^C/\alpha_n
                                     +O(e^{-c m^\eta}).
\]
All bounded analytic multipliers may be selected by the initial history. The same proof holds after multiplying each summand by a separate unit scalar fixed by that history. At $\tau_n$ each $Q(Z_n)=0$. Optional sampling and the phase choices therefore give the sum of absolute conditional mean errors with the displayed bound. After $*$ the $T_Z$ factors can be frozen and the same $Q$ estimate used until $\tau_m$ on the $X$ path alone. This proves the power-small conditional bound for
\[
                            T_Z(Y_*) Q(Z_m)                           \tag{4}
\]
summed over all $Z$, since $\eta$ is small and $q>p$. Localization by finite partial lists and the estimates in §1 justify passage through a countable enumeration.

## 3. Removing the cutoffs and auxiliary continuation

On $D$ the auxiliary angular completion gives the conditional expectation of $\zeta^{-p}H_Z(\zeta)$ from the disk point $w=z(Y_*)$. It differs from $w^{-p}H_Z(w)$ by at most
\[
                   C_p(1+|w|^{-p})\sqrt{g_m(Y_*)}.
\]
Indeed subtract the constant multiplier $w^{-p}$ and use $\mathbb E|\zeta-w|^2=1-|w|^2$ from the disk Poisson law. On $D$ the reciprocal bound is $m^{o(1)}$, and N215 §1 gives power-small mean of $\mathbf1_D g_m(Y_*)$. Thus the cost in (4) is power-small by Cauchy–Schwarz and the count moments. NFA28-gap discards $1<|Z_m|<2$ and terminal excess counts above 1. The larger cutoff can be removed at exponential cost by §1. On the rest, a high $Z_m$ necessarily replaces the old $Y$ and is the sole high. This proves the desired identification on $D$.

On $D^c$ one has $Y_*=Y_m>1$ in modulus, and every term of (4) requires $|Z_m|>1$. Fix a small $\gamma>0$. For $|Y_m|\le m^\gamma$ the power-small excess count from NFA28-gap pays the factor $m^{\gamma p+o(1)}$ by choosing $\gamma$ sufficiently small. For $|Y_m|>m^\gamma$ put $U=|Y_m|$, $V=|Z_m|$ on the active cutoffs. Outside exponentially small angular cost ($A_m>e^m$), NPA27-product (3),(7) at a small fixed inner cutoff gives $U V\le C m^{1+\eta}$, since the larger height exceeds its fixed threshold, both are $\le C m^{1+\eta}$ and the radial price is $O(m)$. On the cutoff strip $|B(Z_m/m)|\le C\min(1,V/m)$, so (4) costs per summand
\[
                  C d^{-p} U^p (V/m)^q
                         \le C d^{-p}m^{q\eta-\gamma(q-p)} .
\]
Choose $\eta$ smaller after $\gamma$. The expected count and the normalization cost only logarithms. These estimates give (1) with an absolute power saving for each fixed pair.

The proof supplies uniformity over separate earlier-history-dependent analytic tests. It does not license an arbitrary bounded measurable angular mask in this identity. The role of the actual incident plane includes the exponential movement bounds in the large cutoff region, N217 and the full-list estimates of NPA27-product. The calculation does not substitute an arbitrary mixed incident field there.
