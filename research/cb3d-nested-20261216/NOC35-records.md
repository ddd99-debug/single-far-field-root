# NOC35-01. A genuine height stop and both profile records on its actual high branch

We work only in the remaining one-axial-puncture alternative, with the genuine simultaneous marked normalization of N119, N183, N201 and N213. Heights in this note are $x$ (projected) and $a$ (over $x$). Both physical signs are required, the second being the reflected conjugate of the first. No further incident wave is allowed. We use the **fixed** short tests
\[
 J_\sigma(x)=\max_{1\le |t|\le2,\ \rm marks}
                 |\sqrt{t-x}\, U_\sigma(t,x)|,\qquad \sigma=\pm1
\]
in $0<|x|\le1/4$ and put $J=\max_\sigma J_\sigma$. Write $K_n$ for the filled compactum cut out by $J\ge e^n$ and zero, and write $K_v^\sigma$ for the analogous one-sign test at log level $v$. Define the **height** compactum $B_s$ by filling
\[
             \{0\}\cup\{x:\text{some marked } |a|\ge s
                                      \text{ over }x\}.
\]
For large $s$ this is contained in $|x|<1/4$. The unfilled set is closed by the local upper bound over compact punctured sets and properness on compact coordinate bands. Away from zero its boundary has maximum height exactly $s$, because a strict inequality persists by openness of the projection. The superlevel with zero adjoined is connected: a component of the strict superlevel not accumulating at zero would have a maximum strictly above $s$ at an interior point, contradicting the maximum principle on a nonconstant local height branch. All equality points are in the closure of the strict superlevel by the same principle. This proves the compactum assertion. Filling never changes a first contact from the exterior.

Start planar Brownian motion $X$ from the smooth rotation invariant exterior annulus of N213, with all heights there bounded. Denote first times on $B_s,K_n,K_v^\sigma$ by $\theta_s,\tau_n,\tau_v^\sigma$. The boundary laws at $K_n$ are the usual ones from infinity, as follows by the mean property outside the compactum. Write $\alpha_n$ for the expected number of roots above $1$ on this contact, counting every marked sheet. For the full normalization we have
\[
   f_n=\mathbb E\sum_{a\ {\rm over}\ X_{\tau_n}}\log^+|a|
          \sim\alpha_n\log n,\qquad
   \alpha_n\le1+O(n^{-c}),\quad
   \alpha_n\log n\gg D_n,\qquad D_n=1+\log(1/\ell_n)
\]
by NMA26-price and NFA28-gap. We select $n\to\infty$ along N213 such that, also at every fixed positive rational multiple $q n$,
\[
    \alpha_{qn}/\alpha_n\to1,\qquad
    \text{the normalized full high law of }a/(qn)
              \text{ converges to the two strip banks }|\Im w|=2/k.    \tag{1}
\]
Only support on the two banks is used in (1). Such simultaneous selection follows by the level deletions in N213 §1 and NDT28 followed by diagonalization. Explicitly $v=\log n$ is measured by $dv/v$, which preserves the vanishing relative exceptional measure under any fixed additive shift at large $v$. The monotone $f_n=O(\log n)$ has ratio $1+o(1)$ across any fixed finite list of multiplicative shifts along suitable levels, by the same translated log difference estimate there. The above asymptotic for $f_n$ gives (1).

Fix $0<\gamma<2/k$. Define the event $E_\gamma=\{\theta_{\gamma n}\le\tau_n\}$. Then
\[
                         \Pr(E_\gamma)\sim\alpha_n .                  \tag{2}
\]
Conditionally on $E_\gamma$, with probability tending to one there is just one attaining mark at this first height stop, including multiplicity. Its normalized height $a/n$ is asymptotically uniform on $|a/n|=\gamma$. More precisely, let
\[
 R_{\sigma,n}(t)=n^{-1}\sup_{u\le t,\ |X_u|\le1/4}
                                         \log^+ J_\sigma(X_u).
\]
An empty supremum here means zero. In the conditional law at $\theta_{\gamma n}$ the marked endpoint and the two separate records converge jointly to
\[
 \left(
      W_{\mathfrak t_\gamma},
      \ \frac k2\sup_{0\le v\le\mathfrak t_\gamma}(-\Im W_v),
      \ \frac k2\sup_{0\le v\le\mathfrak t_\gamma}(\Im W_v)
 \right),\qquad
           \mathfrak t_\gamma=\inf\{v:|W_v|=\gamma\},                 \tag{3}
\]
where $W$ is ordinary planar Brownian motion from zero. The same joint law holds at **any finite list** of smaller fixed positive radii in the same history, with the *same* $W$ stopped on each of the corresponding circles. The marks in that list are on the very same continued high branch with probability tending to one. The two maxima in (3) are records, not the two current test values.

## 1. Uniform control on the projected history

Here are details needed to use a height stop in place of a profile stop. For each fixed $C>0$, with failure probability $O(n^{-2})$ one has up to $\tau_{Cn}$, whenever $0<|X_t|<r_*$ for a sufficiently small fixed $r_*$,
\[
 \begin{split}
 \log^+\big(|G_\sigma(w,X_t)|+|H_\sigma(w,X_t)|\big)
     &\le nR_{\sigma,n}(t)+o(n)+C_1\sqrt{|w|}
                                +C_1\log(e|w|),\quad |w|\ge1/4,      \tag{4}\\
           G_\sigma(w,x)&=\sqrt{w-x}\,s_\sigma(w,x),\qquad
           H_\sigma=\partial_w G_\sigma .
 \end{split}
\]
The bound is simultaneous on both determinations. Here the integration variable $t$ denotes Brownian time and $w$ is a test height. The $o(n)$ can be taken $O(\sqrt n+\log n)$.

To prove this, use the actual scattered mixed equation on a two-turn logarithmic strip of $w$ containing $1/4\le |w|\le T$ with margins, $T\ge4$ dyadic, $|x|<2r_*$, $r_*<1/100$. It reads
\[
       \partial_x H=V(w,x)\left[G(1,x)+\int_1^w H(v,x)\,dv\right],
                \qquad V=-k^2/4+\frac1{4(w-x)^2}.
\]
Only the forced term involves the anchor at $1$. The homogeneous evolution $W(x_2,x_1)$ and its inverse are bounded by $\exp(C_2\sqrt T)$ on an enlarged finite logarithmic strip, as in NMA26-price and NPA27-product. Indeed the ordered $x$ integrals and the ordered $w$ integrals along initial subarcs of paths of length $O(T)$ supply separate factorials. The coefficients are holomorphic on the whole $x$ disk. The fixed frame $W(0,x)$ therefore removes the homogeneous term. This frame is single valued even though the scattered term uses a transported determination.

For each sign stop also when its own short test first reaches $e^j$ for $j$ a nonnegative multiple of $\sqrt n$ through the first one exceeding $Cn$. For small $j$ one can start with $j=\sqrt n$, since the entry circle has a fixed bounded price. The stochastic integral of the forced term in the fixed frame, with indicator $|X|<2r_*$, has expected squared maximum in strip area norm at most
\[
                            C D_{Cn} e^{2j+C_3\sqrt T}.
\]
Indeed the forcing on this portion has magnitude $\le e^j+C$ before the stop. The expected occupation time in the small disk up to $\tau_{Cn}$ is $O(D_{Cn})$: the projected Green density from the exterior annulus on this disk is a fixed multiple of $g_{Cn}(x)$ as in NHJ27-clocks, bounded there by $C+D_{Cn}$ using exterior distortion. Itô isometry and the $L^2$ maximal inequality, integrated on the strip, give the displayed bound, with polynomial area losses absorbed in the exponential. On any excursion within the small disk the frame integral is the increment of this same stochastic integral. This is an identity on all open excursions by applying the local equation from rational times to the next departure and taking limits. No filtration assumption at a last entrance is needed. The entrance state is bounded by $e^{C\sqrt T}$ by R2243 on the fixed punctured entry circle. Interior area estimates and undoing the frame, as in the last part of NPA27-product, thus bound all the current $H$ values. More explicitly the norm estimate gives uniform pointwise bounds on slightly smaller strips by the disk mean inequality. On undoing the frame one uses the homogeneous evolution on the smaller strip with the same ordered-integral estimate. Obtain $G$ by integrating from its anchor. A slack factor $n^3(1+\log T)^2$ in the square-root bounds makes the summed loss over the two signs, the grid and the dyadic radii $O(n^{-2})$. Choosing the smallest grid value strictly above the running record proves (4). The angular ranges can be enlarged by a fixed number of turns for the interior estimates.

In particular at all these times $\lambda_*(X)\le C' n$ for the actual derivative price of N196. On the plateau this follows from (4) since $R_{\sigma,n}\le C$. Beyond the plateau the excess radial term of N196 dominates the square root and logarithm by derivative comparison. N201 thus gives, for every fixed $d>0$ and sufficiently large $n$, **at most one** mark with $|a|\ge dn$ at any of these times. The location requirement $|X|<r_*$ whenever such a mark exists is automatic by escape in R2243.

## 2. Price of hitting the height circle

The terminal event at $K_n$ that a mark has $|a|\ge\gamma n$ has probability $\alpha_n(1+o(1))$ by (1) and the power-small excess count of NFA28-gap. This event implies $E_\gamma$. For the reverse inequality use the subharmonic trace
\[
            H_0(x)=\sum_{a\ {\rm over}\ x}\log^+ |a|.
\]
It is bounded above along the path up to $\tau_n$ by the uniformly integrable martingale of its terminal value, by the Poisson majorant in N213 §2. Thus $\Pr(E_\gamma)\log(\gamma n)\le f_n$, proving (2). Ties have probability $o(\alpha_n)$ by (1), since the height maximum at a first hit is exactly $\gamma n$. The simultaneous estimate (4) proves uniqueness of the attaining mark except on an event negligible relative to (2). This proof also works for $K_{qn}$ and $0<\gamma<2q/k$ with the same asymptotic probability by (1).

## 3. Removing the unknown initial profile price

Fix a small rational $\eta>0$ and $0<\delta<\min(\gamma,2\eta/k)$. The event
\[
                     E_0=\{\theta_{\delta n}\le \tau_{\eta n}\}
\]
has probability $\alpha_n(1+o(1))$. It is known at the first $\delta n$ contact, where, conditionally with probability tending to one, the chosen attaining mark $a$ is unique and both derivative profiles out to any fixed multiple of $n$ cost at most $\eta n+o(n)$ in log by (4). Choose a measurable mark arbitrarily on the exceptional contacts. The good initial cost is measurable at this time. The future of $X$ is unrestricted.

Run the continued normalization until $|a|$ reaches $dn$ or $\gamma n$, with $0<d<\delta$. It exists almost surely in this finite band, by the ordinary argument of N135: the projected motion stays in a small disk by R2243, nonzero limits hold by polarity, and compact normalized charts continue at regular values. The $a$ clock is planar Brownian motion, also for a start at a critical point by conformal time change (the critical values are polar for the projected start from the exterior). Its lower exit probability is
\[
                      \frac{\log(\gamma/\delta)}{\log(\gamma/d)}.     \tag{5}
\]
In particular we can make this arbitrarily small at fixed $\delta$ by decreasing $d$.

Apply N135 on this band with scale $n$ and the actual prescribed signs. Its inner radius may here be $1/4$, testing $1\le |w|\le2$ in the interior. To see this without changing its weight estimates, rescale both heights by a fixed large factor, for example $40$. Then the inner radius becomes $10$, the fixed interior margin is more than one, and the mixed equation has the same form with the visibly rescaled fixed frequency. The constant weight factor on the entries has logarithm $O(1)$. The plane exponent in original units is unchanged. The initial fourth norm at any required fixed cone ratio has log at most $\eta n+o(n)$ by (4). Uniformly in the future histories up to this band exit, in probability conditioned on $E_0$,
\[
 R_{\sigma,n}(t)\le
       \max\left(\eta,\ \sup_{\theta_{\delta n}\le u\le t}
                   \frac{-\sigma k\Im a(u)}{2n}\right)+o_{\Pr}(1).
                                                                         \tag{6}
\]
The short total adds only a bounded plane. The uniformity of N135 permits the random initial marks with the stated initial bound. Because $\max(\eta,k\gamma/2)<1$, this history has not reached $K_n$ by the band exit except with probability $o(1)$. Filling is harmless since a path from the exterior first contacts a nonzero level point. Conversely (4) at the marked height itself and the two exact equations $G_\sigma(a,X)=-\sqrt{a-X}\,\exp(\sigma ik(a+X)/2)$ show on this history
\[
 R_{\sigma,n}(t)\ge
        \max\left(0,\ \sup_{\theta_{\delta n}\le u\le t}
                         \frac{-\sigma k\Im a(u)}{2n}\right)-o_{\Pr}(1).
                                                                         \tag{7}
\]
Here (4) is used only up to $\tau_n$, and its unconditional error is negligible after division by $\Pr(E_0)$.

If the upper band exit occurs, that very mark gives the first $\gamma n$ contact. Otherwise some other mark already had height $\gamma n$ while this one had height at least $dn$, contradicting the uniqueness following (4). Exactly the same argument identifies every intervening fixed height circle with its first visit by this mark. Consequently
\[
           \limsup_n\Pr(E_0\setminus E_\gamma)/\alpha_n
                          \le \log(\gamma/\delta)/\log(\gamma/d).
\]
Sending $d$ down to zero proves $\Pr(E_0\triangle E_\gamma)=o(\alpha_n)$ by (2) and the price of $E_0$. For any fixed $\delta,\eta$ as above the continuation can therefore be compared to unrestricted Brownian motion from a point of modulus $\delta$ in normalized height, up to the first $\gamma$ circle, with errors bounded by (5) and a vanishing conditional probability. One may couple in that clock by continuing independently after an early band exit. The scaled records on the path differ from the corresponding running vertical maxima by at most $\eta+o_{\Pr}(1)$ from (6) and (7). Let $d\downarrow0$, then $\eta,\delta\downarrow0$. Brownian motion started at any point on the shrinking $\delta$ circle converges to that started at zero, uniformly in the initial argument for the stopped paths at any fixed finite list of positive radii. This follows by translation coupling and almost sure immediate crossing at a first hit of a circle. This proves (3) and the joint assertion.

## 4. A two-sign compactum comparison

For any positive fixed $\gamma,c_+,c_-$, with no restriction relating their sizes, we obtain along the same levels
\[
 \frac{\Pr\{\theta_{\gamma n}<\tau^+_{c_+ n}\wedge\tau^-_{c_- n}\}}
             {\alpha_n}
 \ \longrightarrow\
 \Pr_0\left\{ W\text{ reaches }|W|=\gamma\text{ before leaving }
                     -2c_+/k<\Im W<2c_-/k\right\}.                    \tag{8}
\]
Choose a reference level $C n$ with fixed rational $C>\max(c_+,c_-,k\gamma/2)$, use (2) and (3) there, and return to normalization by $n$. The event on the left is contained in the reference success set. On that set the two inequalities concern the exact records already treated. Equality at a threshold has zero limiting probability because a Brownian path immediately crosses a horizontal line after a first hit except at the terminal circle, whose hitting distribution has no atoms. This gives (8). One can also retain the angular window of the first height hit at any continuity arc.

The advance here is that the entire selected segment starts without an assumed low derivative price, and the observable on the two sides of (8) uses an **actual first height** and the two actual absolute physical tests. It is conditional on the one-point continuation alternative and the earlier real-plane inputs. An added Herglotz incident term has no supplied bound in the complex directions in (6) and (7). The result does not imply that $\alpha_n\to1$ or that all unconditioned first height contacts have a comparable earlier profile cost. Taking $C\to\infty$ after the $n$ limit in (8) need not describe the histories whose price divided by $n$ diverges.
