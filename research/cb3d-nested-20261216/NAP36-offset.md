# NAP36-6. No middle edge for unequal real height centers, including opposite real directions

N221 can be strengthened to two arbitrary fixed nonzero real centers. A different obstruction is needed when the two centers differ; the centered Gaussian there no longer has the required sign. We use two localized test functions and the variation in the growing complex window.

Use the same actual one-puncture fields and all chart, access and price hypotheses of N221, or its path relaxation NAP36-2, with real centers $R_1,R_2$ instead of $R,R$. Assume $\min(|R_1|,|R_2|)>32r$ for the fixed radius parameter $r>0$, use $L>4(\max_i|R_i|+24r+1)$, and write
\[
            D_{i,a}=\{u:|u-R_i|<a\},\qquad d=R_2-R_1.
\]
The charts are $(su,x(u))$ on $D_{1,24r}$ and $(sv,y(v))$ on $D_{2,24r}$. Both real centers and their initial paths have the price control for the two actual signs in N221.

**Claim.** There cannot be a sequence $u_0\to R_1$, $v_0\to R_2$ lying on one-dimensional actual joint components at $(x(u_0),y(v_0))$, on any admissible radial determination. There is no bound on intermediate branching. This concerns fixed centers and a common scale $s\to\infty$, not a ratio tending to infinity.

## 1. Expansion and real shifts

Write $h=\sigma ik/2$ as in N221. On the two separated height disks choose logarithms on each individually, using the same choices for both signs. In N221 (1) use the difference of these logarithms in the large-height ratio. Thus $w_h$ is holomorphic on the smaller fixed products and
\[
           w_h=v-u+O(s^{-1}),\qquad
           w_h-w_{-h}=\frac{\log v-\log u}{hs}+o(s^{-2}).            \tag{1}
\]
All actual joint zeros on the product through radii $5r$ satisfy $\Im(v-u)=o(1)$. In the growing disk $\Re(hu)\ge c>0$ they satisfy
\[
                    w_h=t+O(s^{-3+o(1)}),\qquad
                t=\frac{i\pi N}{2hs}\in\mathbb R,\quad N\text{ odd}. \tag{2}
\]
The scalar equation for that sign is simple in $v$ there. These assertions follow from exactly the two separate high expansions of N221 §§1–2. To detail the changes, the growth exponent is still $\Re(hu)$ because the horizontal access starts at a real height of either sign, and the vertical displacement from the real axis is unchanged. The heights stay away from zero and the $O(s)$ integration strips cover both radial turns. The functions $B,J,r_{xy},r_{yx}$ have the same bounds and sign parity; the logarithm in (1) is bounded and does not have to vanish at the centers. Its real part is $\log|v|-\log|u|$. On dividing and squaring the actual growing terms the factor is still $-1$, from coordinate interchange, independently of the choice of either square root. A change in a logarithm shifts the integer in (2) by an even number. The argument also gives the same $O(s)$ Jensen count and two projection area bounds on the product through radius $4r$ as in N221 §3: use the second test point $R_2-7ir$ when counting over the first center, and exchange for the other count.

If $d=0$, N221 applies verbatim, choosing equal log branches. Its final estimate on $\Re\log(1+t/u)$ now has the reversed sign when the common center is negative, still a strict common sign after multiplication by $t$. We henceforth assume $d\ne0$.

## 2. Two holomorphic traces

Put $b_0=500/r^2$, $p=b_0\log s$, and take the two entire functions
\[
            W_0(t)=e^{-p(t-d)^2},\qquad
            W_1(t)=(t-d)W_0(t).
\]
Let $\chi$ be the smooth cutoff of N221 §3 supported in $(-2r,2r)$ and one on $[-r,r]$. On $D_{1,r}$ define
\[
        T_{h,j}(u)=\sum_{|v-R_2|<4r}
                     \chi(\Re(v-u)-d)\, W_j(w_h),\qquad j=0,1 .
\]
Count the whole normalized analytic relation with its reduced marked multiplicities, as in N221. The imaginary-difference bound keeps every active term off the $v$ boundary. On the transition of $\chi$ the modulus of each weight is at most $s^{-400}$ by (1) and $\Im(v-u)=o(1)$. On the rest it is at most $s^{o(1)}$. The same $L^1$ argument with the two projection areas proves that there are holomorphic functions $Q_{h,j}$ on $D_{1,r}$ satisfying
\[
     \|Q_{h,j}-T_{h,j}\|_1\le s^{-380},\qquad
            \sup_{D_{1,3r/4}}|Q_{h,j}|\le s^{1+o(1)}.                \tag{3}
\]
In detail the smooth derivative is supported only on the cutoff, with summand bounded by $Cs^{-400}(1+|dv/du|)$; the sums of the integrals of $1$ and $|dv/du|^2$ are $O(s)$ by the area estimates. Critical points give no added distributional term by local boundedness and shrinking-circle removal. Subtracting the Cauchy transform of the derivative gives (3).

Choose $\eta>0$ as small as in N221 §4, and take the two disks $B_h$ of radius $2\eta$ centered at $R_1-\sigma 3i\eta$. For $u\in B_h$ the list of all shifts (2) satisfying $|t-d|\le3r/4$ is constant, with multiplicity. Indeed it continues by local simplicity, compact containment in the $v$ disk and the locally constant integer. Other active terms have $|\Re(v-u)-d|\ge2r/3$ and total contribution $O(s^{-100})$ for both weights and either sign. Write
\[
           c_{h,j}=\sum_t W_j(t),\qquad M_h=c_{h,0},\qquad
                               M=\max_h M_h ,
\]
where these sums use the retained shifts and are real.

The hypothesized central incidence implies $M\ge s^{-o(1)}$. To verify this follow the joint Brownian argument of N221 §4 from $u_0,v_0$ up to exit from the two radius $r/2$ disks. The uniformly small imaginary part of $v-u-d$ gives by the equality of real and imaginary brackets that $v-u-d=o_{\Pr}(1)$ up to exit. This can also be seen by applying the martingale maximal inequality after stopping and using the second moment of the imaginary part. A Brownian $u$ path can visit the inner half of the prescribed growing disk with fixed positive probability before exit from its radius $r/4$ disk. Thus some point in this window has $v-u=d+o(1)$, whence $t=d+o(1)$ and $W_0(t)=s^{-o(1)}$.

On $B_h$, (2) and the derivatives of both weights give
\[
                  T_{h,j}=c_{h,j}+O(s^{-3+o(1)}M).
\]
Use (3), the holomorphic mean estimate and the same three radii $\eta,8\eta,r/2$ of N221 with $\log16/\log(r/(2\eta))<1/12$. On the inner disk the error for $Q_{h,j}$ is $O(s^{-3+o(1)}M)$, and the outer bound is $s^{1+o(1)}$. Hence
\[
               |Q_{h,j}-c_{h,j}|\le s^{-5/2} M
                            \qquad\text{on both } B_h,B_{-h}.        \tag{4}
\]
This conclusion holds for both signs and both weights. In particular (3)–(4) force the imaginary parts of $T_{-h,j}$ to have $L^1$ norm $o(M/s)$ on $B_h$.

## 3. Variation in the horizontal displacement

Use a sign with $M_h=M$, passing to a subsequence with that sign fixed. For its retained list, (1)–(2) give on $B_h$
\[
          w_{-h}=t-\frac{\log(u+t)-\log u}{hs}+O(s^{-2}),
                  \qquad F_u(t)=\log|u+t|-\log|u|.                  \tag{5}
\]
The logarithms stay in their own chosen disks since the retained shifts deviate from $d$ by at most $3r/4$. The constant term coming from differing arguments of the logarithms for opposite real centers contributes only to the **real** increment in (5). The imaginary part of that increment is $2\sigma F_u(t)/(ks)$.

Uniform Taylor expansion now gives
\[
           \Im T_{-h,j}(u)=\frac{2\sigma}{ks}
                   \sum_t W_j'(t)F_u(t)+O\big(s^{-2}(\log s)^2 M\big)
                              +O(s^{-100}).                         \tag{6}
\]
Indeed the derivative and second derivative on an $O(1/s)$ segment about a real retained $t$ are bounded by $C(\log s)^2 W_0(t)$ for both weights. Each $F_u(t)$ is harmonic as a function of $u$ on this disk. From (3),(4),(6), the mean value inequality gives for each fixed interior $u\in B_h$
\[
                          \sum_t W_j'(t)F_u(t)=o(M),\qquad j=0,1.    \tag{7}
\]
No pointwise estimate on the Cauchy transform at a chosen point is being assumed.

The real Gaussian masses concentrate at $d$: for fixed $\delta>0$ the crude $O(s)$ count does not alone imply this for small $\delta$. We therefore justify the needed concentration separately. Simplicity of the single growing scalar equation on each radial determination gives **bounded multiplicity per integer** in (2) inside the retained window. In fact two solutions on the same mark for a given $t$ must be within $O(s^{-3+o(1)})$ in $v$, since $\partial_v w_h=1+O(1/s)$ by (1) and Cauchy on the larger product. The rescaled scalar equation on the $1/s$ disk about either one has a simple isolated zero uniformly by the expansion in N221 §2 and Rouché on a fixed small rescaled circle. This bounds the multiplicity, though it still allows $O(s)$ different shifts.

For full concentration we may **increase the fixed Gaussian constant** $b_0$ by an arbitrary fixed factor. We need concentration only in one fixed sufficiently small neighborhood of $d$. Choose the two points $u_1,u_2$ below first, and a fixed $\delta>0$ for their sign estimates, and take $b_0$ so large that $b_0\delta^2>10$, keeping $b_0\ge500/r^2$. All estimates (3)–(7) persist unchanged and the bound $M\ge s^{-o(1)}$ remains true. Thus
\[
             \sum_{|t-d|\ge\delta} (1+p)W_0(t)=o(M) .                \tag{8}
\]
This uses the $O(s)$ count and needs no further sparsity of the list. To avoid dependence on the sign selected by the larger mass, make the choices of $u_1,u_2,\delta$ for each of the two possible windows and increase $b_0$ before selecting that sign and $M$.

For each window choose two interior points such that
\[
    F_{u_1}(d)F_{u_2}(d)\ne0,\qquad
    K(t)=F_{u_1}(t)-\frac{F_{u_1}(d)}{F_{u_2}(d)}F_{u_2}(t),
                              \qquad K'(d)\ne0 .
\]
Such choices exist. The function $F_u(d)$ is not identically zero on any open disk since $d\ne0$. If the ratio $\Re(1/(u+d))/F_u(d)$ were constant $\kappa$ on its nonzero set, taking a holomorphic derivative of the corresponding identity of real parts would give
\[
                 -1/(u+d)^2=\kappa(1/(u+d)-1/u),
\]
an impossible rational identity by its pole at $-d$. This includes the case $R_2=-R_1$ where $F_{R_1}(d)$ itself vanishes. Choose $\delta$ so small that $F_{u_1}(t)$ keeps a fixed nonzero sign with magnitude bounded below and $(t-d)K(t)$ has one sign and magnitude at least $c(t-d)^2$ for $|t-d|<\delta$.

Use (7) for $W_0'(t)=-2p(t-d)W_0(t)$ with these two evaluations, subtracting the indicated multiple. By (8) and the sign of $(t-d)K(t)$ it follows that
\[
                        p\sum_t (t-d)^2 W_0(t)=o(M).
\]
On the other hand $W_1'(t)=(1-2p(t-d)^2)W_0(t)$. Applying (7) to $W_1$ at $u_1$ now gives $\sum_t W_0(t)F_{u_1}(t)=o(M)$, contradicting (8), the strict sign near $d$ and $\sum_tW_0(t)=M$. This completes the proof.

The nonconstant coefficient in (5) comes from the three-dimensional radial amplitude and the two genuine plane signs. A mere imaginary-height comparison without the logarithmic term would give no such obstruction. The conclusion requires actual low incidence in the product, not just two independently accessible windows.