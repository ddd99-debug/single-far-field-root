# A near-$L^2$ aperture budget from the measured pressure, independent of closure height

HM author contribution. This uses the **joint physical return** in (4). Use the notation and hypotheses of aperture-cone.md, in units $k=1$. Keep the negative geometry, including the graph collar across the aperture rim, fixed. The required local condition is that a fixed neighborhood of $\{0\}\times\bar I$ misses $\bar\Sigma$ and the room there lies below a smooth graph. On the outside collar the graph is the known negative wall $\Gamma_-$ of bounded slope. Over $I$ it is the arbitrary positive returning graph. This holds for the two-circle geometry and does not require that the entire negative room consist of vertical intervals. We impose **no common upper or lower height, slope or higher derivative bounds** on the positive graphs. We use the genuine complex mode and its actual $\beta$, or any one fixed real projection of both throughout. In the latter case project the recovered $g,h$ after (6). Extend $g,h$ by zero to the plane.

Let $P_0$ be the horizontal Fourier projector to $|\xi|<2$ and $P_j$ to $2^j\le|\xi|<2^{j+1}$ for $j\ge1$, with the unitary Fourier transform. All graph closures giving the real matching satisfy
$$
 \boxed{\ \sup_{j\ge0}\left(\|P_j h\|_2+2^j\|P_j g\|_2\right)
                                             \le C_{\rm ap}.\ }      \tag{D1}
$$
The constant uses only $S,B,L$ of aperture-cone.md, fixed local cutoffs and the slope of the **negative** collar. It need not use $\|a\|_2$, any opening resonance, or an assumed bound on the unknown positive chamber. In particular $h$ is uniformly bounded in $B^0_{2,\infty}(\mathbb R^2)$ and $g$ in $B^1_{2,\infty}(\mathbb R^2)$. Section 4 gives the resulting test of (5) with only a square-root logarithmic loss, and the corresponding estimate on $A_n$. This is an a priori bound on all potential matches. It is not a replacement of $L^2$ by a larger admissible space in the equivalence of ports.md.

## 1. A local energy bound even for tall returns

Write $w$ for the true Dirichlet mode in $Q$. Using $S,B,L,M,R,D$ as in aperture-cone.md put
$$
            E=\int_{Q_-}|w_x|^2,\qquad E_0=L S/4-B .
$$
The identities (A1)–(A3) there give
$$
 \begin{split}
 M&\le LE,\qquad 0<D\le S,\qquad
 \int_{\Gamma_-} n_x |q|^2\le S,\\
              2E+B&\le R\le\sqrt{LES}\le E+LS/4 .
 \end{split}
$$
Hence $E\le E_0$ and $\|w\|_{L^2(Q_-)}^2\le L^2 E_0$ by the vertical integral of the zero extension. Take $s=1$ in (A1). On $Q_+\cap\{x<3\}$,
$$
       \int|\partial_x(w/(1+x))|^2
           \le D-2R+M\le S-2B+L E_0=:C_1 .
$$
Indeed the factor $1+x$ relative to the volume term in (A1) is at most four. Integrate up each positive fiber from the disk. For $x\le3$ the squared value of $w$ is bounded by $32|g|^2+96\int_0^{\min(3,f)}|\partial_x(w/(1+x))|^2$. Consequently
$$
       \|w\|_{L^2(Q\cap\{x<3\})}^2
                \le L^2E_0+96LE_0+288 C_1=:C_2 .
$$
A cutoff equal to one on $x\le2$, zero on $x\ge3$ and of derivative at most two gives $\|\nabla w\|_{L^2(Q\cap\{x<2\})}^2\le5 C_2$ by the identity $\|\nabla(\eta w)\|_2^2=\|\eta w\|_2^2+\|w\nabla\eta\|_2^2$. All these estimates are necessary. An impossible sign already rules out the return.

## 2. A vertical increment using the true wall

Take $0\le\chi\le1$ smooth, one near $\{0\}\times\bar I$ and supported in the local graph neighborhood with $|x|<1$ and a fixed margin to its exterior. Put $W=\widetilde{\chi w}$, zero extended to space. Within $Q$,
$$
         (-\Delta-1)W=F=-2\nabla\chi\cdot\nabla w-(\Delta\chi)w .
$$
Its $L^2$ norm (extended by zero) is at most $C_F=(2\sqrt5\|\nabla\chi\|_\infty+\|\Delta\chi\|_\infty)\sqrt{C_2}$. Also $\|\nabla W\|_2\le C_W=(\sqrt5+\|\nabla\chi\|_\infty)\sqrt{C_2}$.

For $0<t<t_0\le1$ smaller than the fixed margin, the downward translate $W_t(x,u)=W(x+t,u)$ belongs to $H^1_0(Q)$ after restriction, and its zero extension is just $W_t$ itself. Indeed the translate stays in the graph neighborhood, and moving downward from any nonzero point stays below that graph. This argument uses no derivative of the positive wall. Testing by $W-W_t$ and using translation invariance of both full norms gives
$$
 \begin{split}
    \|\nabla(W_t-W)\|_2^2
       &=\|W_t-W\|_2^2+2\Re\int_Q F\overline{(W-W_t)}\\
       &\le t( C_W^2+2 C_F C_W )=:t C_3 .
 \end{split}                                                        \tag{D2}
$$
Here $\|W_t-W\|_2\le t\|W_x\|_2$. In particular the estimate is at the critical half-derivative in the vertical variable. One cannot directly take its endpoint $L^2$ trace.

## 3. Passing to the trace with the full negative source

In $x<0$ the distributional equation for $W$ has load
$$
        F+\chi q\,dS_{\Gamma_-}.
$$
The sign is from the outward derivative in the negative graph room. The second term only uses the fixed collar. Write it in graph coordinates as $Q_0(u)\,du$ at depth $\tau(u)=-f(u)>0$ there. Then
$$
      \|Q_0\|_2\le J_0\sqrt S,\qquad
      J_0=\sup_{\text{negative collar}}\sqrt{1+|\nabla f|^2}
$$
since $n_x\,dS=du$. No plane measure is included. In particular this calculation would fail if the moving positive-wall density times its unknown area factor were used instead. The one-sided planar values and derivatives of $W$ are $g,h$. This holds also as convergence of the horizontal Fourier projections for each fixed body. Smoothness and bounded first derivatives up to the genuine wall on this compact patch give dominated convergence after zero extension, since the plane meets the wall on a set of planar measure zero. No bound uniform over bodies is needed for that limit.

Fix a band $R_0=2^j\ge2$ sufficiently large that $\ell=1/R_0<t_0$. In this section $R_0$ denotes a frequency scale, unrelated to $R$ of aperture-cone.md. Write $H(x,\xi)=\widehat W(x,\xi)$, $d=(|\xi|^2-1)^{1/2}$ on the band, and
$$
 Y(s)=\binom{H_x(-s,\xi)}{-d H(-s,\xi)},\qquad
 J=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$
Thus $\sqrt3 R_0/2\le d\le2R_0$. The exact vertical equation is $Y'=d JY+(\mathcal A,0)^\top$, with $\mathcal A$ the Fourier transform of the load in depth coordinates. In particular
$$
    Y(s)=e^{s d J}Y(0)+E(s),\qquad
    E(s)=\int_0^s e^{(s-v)dJ}\binom{\mathcal A(dv,\xi)}{0}.
$$
These identities hold almost everywhere on the band and in $s$. Indeed at each fixed horizontal frequency the compact load gives an integrable volume term and a finite measure in depth, so the formula follows by variation of constants in distributions, with the indicated one-sided initial values. Possible atoms inside the depth interval affect only slice representatives.

For $0<s\le 2\ell$ the $L^2$ norm on the band satisfies
$$
               \|E(s)\|_2\le e^4(\sqrt{2\ell}\,C_F+J_0\sqrt S).
$$
For the volume term use the matrix norm and Plancherel. For the graph term expand the matrix exponential. At order $m$, before the multiplier $d^m J^m/m!$, the scalar Fourier transform is that of
$$
             {\bf1}_{0<\tau(u)<s}\,(s-\tau(u))^m Q_0(u).
$$
Its $L^2$ norm is at most $s^m J_0\sqrt S$. Summing proves the bound and avoids any false assumption of an integrable $L^2$ density in each horizontal slice.

For $0<s<\ell$, the matrix $e^{s d J}(e^{\ell d J}-{\rm Id})$ has smallest singular value at least
$$
                         c_* =e^{-2}(1-e^{-\sqrt3/2}).
$$
This follows by diagonalizing $J$. On the other hand
$$
        \int_0^\ell\|Y(s+\ell)-Y(s)\|_2^2\,ds\le\ell C_3
$$
by (D2), Plancherel and $d\le|\xi|$. Subtract the two representations and take the root mean square in $s$. We obtain
$$
   \left(\|P_jh\|_2^2+\tfrac34 R_0^2\|P_jg\|_2^2\right)^{1/2}
      \le c_*^{-1}\big(\sqrt{C_3}
                      +2e^4(\sqrt{2\ell}\,C_F+J_0\sqrt S)\big).
$$

For completeness let $R_*$ be the first admissible dyadic scale. On the remaining ball $|\xi|<R_*$ integrate $H_{xx}=(|\xi|^2-1)H-\widehat{\rm load}$ from $-s$ to zero and average for $0<s<1$. The low-frequency norm of $h$ is at most $C_W+(1+R_*^2)\sqrt{C_2}+C_F+J_0\sqrt S$ by Plancherel and the zeroth graph estimate. The norm of $g$ is at most $\sqrt{LE_0}$. This completes (D1) with computable upper bounds.

## 4. Whole-pressure and spherical tests

For the complex data $a=h-i g$, let $v$ be the zero extension of $T^*\psi$ from $I$. By (D1),
$$
    |\langle\beta,\psi\rangle|
       \le C_{\rm ap}\sum_{j\ge0}\|P_jv\|_2 .                         \tag{D3}
$$
This is a direct spectral test using only the fixed negative problem and known quantities, without a positive height bound. Its right side is finite. In fact
$$
             \|v\|_{H^{1/2}(\mathbb R^2)}\le C_T \|\psi\|_2
$$
with the constant of that fixed geometry. First take smooth $\psi$ supported inside $\Sigma$. The reverse impedance solution representing $T^*\psi$ up to sign in ports.md has volume $L^2$ norm bounded by $C\|\psi\|_2$. Test it by Green against the forward solution with arbitrary $L^2$ volume load and zero input, using the full pressure estimate for those loads. In a fixed neighborhood of $\bar I$ away from $\Sigma$, localize with a cutoff. The energy test has zero real Robin contribution and the remaining wall is Dirichlet, giving the local $H^1$ bound. Extend by zero in the lower half-space through the fixed negative wall, with the cutoff equal to one by the disk. The flat trace theorem gives the asserted whole-plane bound, and density finishes the proof.

For $\|v\|_2>0$, split the sum in (D3) at a band of order $2\log_2(2+C_T\|\psi\|_2/\|v\|_2)$, using Cauchy–Schwarz on both parts and the half-derivative weight on the upper one. Thus
$$
   |\langle\beta,\psi\rangle|
   \le C C_{\rm ap}\|T^*\psi\|_2
       \sqrt{1+\log(2+C_T\|\psi\|_2/\|T^*\psi\|_2)} .                 \tag{D4}
$$
The zero case follows from (D3). Testing on the singular span $s_j\ge e^{-t}$, where $\|\psi\|_2/\|T^*\psi\|_2\le e^t$, yields the **a priori** cumulative bound
$$
                     P(t)\le C C_{\rm ap}
                            \sqrt{1+t+\log(2+C_T)}
                     \qquad(t\ge0)                                  \tag{D5}
$$
for the truncated Picard expression in k-threshold.md. The complex reverse impedance test uses the full complex mode. The same inequality is not inferred by taking a real part of an impedance equation with its coefficients unchanged.

For the spherical tests of k-reentry.md, $K$ includes the full annulus in the plane around $\bar I$. Thus the trace $\mathcal H^*q$ on the aperture extended by zero has $H^{1/2}(\mathbb R^2)$ norm at most $C\mathcal W(q)$, by cutting off the $K$ total of (K4) around the disk, using its zero extension into $K$ and (P4)'s direct bound. For $q\in Y_n$ this is at most $C e^{Cn}\|\mathcal H^*q\|_2$. Pairing with $h$ as in (D3)–(D4) gives
$$
       |\langle D_{\rm FF},q\rangle|
             \le C C_{\rm ap}\sqrt{1+n}\,\|\mathcal H^*q\|_2,\qquad
       A_n\le C C_{\rm ap}\sqrt{1+n}.                                \tag{D6}
$$
Here $D_{\rm FF}=F_O-F_K$, to distinguish it from the stress $D$. There is also a direct real-projection version of the first inequality: replace the left side by $2|\int_\Sigma \beta_\eta U_K[p_q]|$ and use the projected $C_{{\rm ap},\eta}$. This follows by (B8)'s bilinear identity before taking absolute values, without assuming the projected field to be outgoing.

These are **prior constraints** at finite order, independent of positive graph height and slope. On any one true match the costs must of course stay bounded all the way to infinity, but that fact alone uses an unknown bound. In particular (D4) is not (5) with a proved finite constant for an arbitrary proposed geometry.

## 5. A local sharpness test

The uniform increment argument by itself cannot give a full $L^2$ trace bound. In a fixed small box about zero take $0<\delta\ll1$, $\epsilon=\sqrt{\delta/2}$, and the exact Helmholtz field
$$
    w_\delta=e^{iz}\big(\Re\sqrt{\delta-x+iy}-\epsilon\big)
      \quad\text{below}\quad
    x=\delta-\epsilon^2+\frac{y^2}{4\epsilon^2}.
$$
Use the principal square root. Its cut is outside that lower region, the field is harmonic in the transverse variables, and it vanishes on the smooth positive graph. Its local volume $H^1$ norms stay bounded because the squared gradient costs at most $C/|\delta-x+iy|+C$. The weighted graph pressure integral is also bounded: $n_x dS=dy\,dz$ and the pressure squared is $1/[4(\epsilon^2+y^2/(4\epsilon^2))]$. Apply any fixed smooth cutoff supported in the box and equal to one near zero. The resulting volume load has bounded $L^2$ norm and the proof of (D2) applies unchanged. But the derivative on the plane near zero is $-\tfrac12 e^{iz}\Re(\delta+iy)^{-1/2}$. Its squared norm on the fixed patch grows comparably to $\log(1/\delta)$. Even the norm below frequency $1/\delta$ has this squared order: the cutoff derivative datum has planar gradient norm $O(1/\delta)$ by direct differentiation, so the squared upper tail beyond that frequency is bounded. This checks the square-root logarithm in the low-frequency norm for the local mechanism. The cutoff example is not a matching chamber and does not settle whether a different global argument could bound the entire $L^2$ input in advance.

## 6. Strengthening the loss to a double logarithm

There is a further gain because the tests in (D3) themselves solve the negative chamber equation near the whole aperture. In the two-circle geometry of k-threshold.md the following hold, still with constants fixed by the negative problem and the measured pressure:
$$
 \begin{split}
 |\langle\beta,\psi\rangle|
   &\le C C_{\rm ap}\|T^*\psi\|_2
     \sqrt{1+\log\big(1+\log(2+C_T'\|\psi\|_2/\|T^*\psi\|_2)\big)},\\
 P(t)&\le C C_{\rm ap}\sqrt{1+\log(2+t)},\\
 A_n&\le C C_{\rm ap}\sqrt{1+\log(2+n)} .
 \end{split}                                                        \tag{D7}
$$
There is the same gain for the real-projection version of the spherical test in §4. These estimates require the local disk tube geometry and transversality of k-threshold.md §2. That proof can be used independently of the equivalences in the rest of k-threshold.md.

Indeed, for a nonzero trace $v$ of §4, normalize its $L^2$ norm to one and take the same normalization of the reverse impedance solution $V$ (choosing sign so $V|_I=v$). Its local $H^1$ norm on the fixed negative tube is bounded by $M=2+C_T'\|\psi\|_2/\|T^*\psi\|_2$. For $0<\tau<\tau_0$ we have
$$
         \|V\|_{H^1(Q_-\cap\{\rho<\tau\})}
                    \le C\tau^{-C} M^{C\tau^\gamma}.                  \tag{D8}
$$
Here $\rho=\operatorname{dist}(\,\cdot\,,\bar I)$ as in (T3). We justify the changes from that estimate. The negative part of every chain there lies in $Q_-$ near the disk, with the same smooth half-ball estimates at the fixed Dirichlet graph. To start from a subdisk of radius comparable to $\tau$, rescale to unit size and reflect $V$ evenly. Its homogeneous equation with mass $\tau^2$ now has the sole source $-2i\tau V|_{\rm plane}$ for $-(\Delta+\tau^2)$ on the plane, by the reverse Robin condition. Multiply that density by a fixed planar cutoff equal to one near the subdisk center and subtract its free outgoing single layer. This even correction has bounded volume and trace norms on the unit ball controlled by $C$ times the scaled trace norm. The bounds follow by integration of $C/|X-Y|$ on the plane for the trace, and of $C/|X-Y|^2$ in space for the volume. The remainder is even and solves the homogeneous equation on a smaller full ball, with its trace small relative to the ambient bound as in the proof of (T3). Apply the even Cauchy step and add back the correction. Thus the same fixed-power inequality starts each chain, allowing the same fixed inverse powers of $\tau$ for rescaling. In the energy identity for the cutoff on the negative tube, the Robin term has zero real part. The slab Poincaré bound holds by integrating up from the cutoff's zero at $x=-2\tau$, with no condition at zero. This gives the same iteration for $m(\tau)$ as in (T3), proving (D8). One may first use compactly supported smooth $\psi$ on $\Sigma$ and then pass by the bounded local estimates of §4.

Choose $\tau$ a small fixed multiple of $(1+\log M)^{-1/\gamma}$. Cutting off within this tube, identically one near the disk, costs at most $C/\tau$ in the $H^1$ bound. Zero extension through the graph and the trace inequality give
$$
                  \|v\|_{H^{1/2}(\mathbb R^2)}
                           \le C(1+\log M)^C
$$
in the chosen normalization. Use this new ratio of norms in the dyadic split of §4 to prove the first line of (D7), then argue on the same truncated singular span for the second. For the third line apply (T3) directly to the scaled $K$ test with unit disk trace. Its ambient bound is at most $C e^{Cn}$ by (P4), so the same cutoff gives half-derivative norm at most $C(2+n)^C$. The split now costs only $\sqrt{1+\log(2+n)}$ as claimed.

With these constants $P(t)^2\le C C_{\rm ap}^2(1+\log(2+t))$ implies a prior estimate $R(m)\le C\exp(-c\exp(c' m^2/C_{\rm ap}^2))$ at sufficiently large budgets on any putative match with nonzero data, by the unit-band tail sum in k-threshold.md §4 and truncation at $t$ exponential in $m^2/C_{\rm ap}^2$. It still does not replace the exact equality required at some finite budget.

## 7. The absolute-value and capacity budget without a height bound

The same near-plane energy argument also removes the upper height bound from (B5)–(B9) of aperture-budget.md, retaining the known shifted datum $h_\Sigma$. This variant needs no smooth negative collar beyond the hypotheses used in aperture-cone.md and the zero-extension identities in aperture-budget.md.

Choose a fixed smooth $0\le\eta(x)\le1$, equal to one for $x\le1$ and zero for $x\ge2$. Put
$$
 W=\widetilde{\eta w},\quad L_*=\widetilde{(\eta-\eta'')w-2\eta'w_x},
 \quad \mathcal B=\overline{Q_-}\cup([0,2]\times\bar I),\quad
 H_*=\sqrt{C_2}\big(1+\|\eta''\|_\infty+2\sqrt5\|\eta'\|_\infty\big).
$$
Here the symbols $C_2$ and $w_x$ use §1, so $\|L_*\|_2\le H_*$ regardless of closure height. The exact distributional equation and the convex regularization for its modulus give
$$
     -\Delta W=L_*+\eta q\,dS,\qquad
           \Delta|W|\ge \eta|q|\,dS-|L_*| .
$$
Indeed inside the room the smooth convex regularization has Laplacian bounded below by $-|L_*|$. Its value and normal derivative at a zero face vanish before taking the limit, and the open-face expansion recovers the positive $\eta|q|$ charge as in (B2). This works also where the cutoff has already vanished. The aperture traces of $W$ remain $g,h$ and $\eta q=\beta$ on all of $\Sigma$. Consequently
$$
 \int_{\partial Q}\eta|q|\le\|L_*\|_1,\qquad
 N*(\eta|q|\,dS)+|W|\le N*|L_*|,\qquad
 h=\tfrac12\mathcal P\big(\operatorname{sgn}(x)[L_*+\eta q\,dS]\big).
$$
Apply the planar Poisson and Newton calculation of (B5) with these sources. Explicitly all the conclusions (B5)–(B9) hold in unit coordinates with $\mathcal Q,V,k^2H_2$ replaced by $\mathcal B,|\mathcal B|,H_*$ respectively, and $\sqrt L H_1$ replaced by $\sqrt{LE_0}$. The shifted estimate still deletes exactly the known $\Sigma$ contribution, since the cutoff is identically one on the entire negative side. In particular the bound on the total variation of $h$ and its capacity domination do not deteriorate merely because the true closing wall rises arbitrarily far above the disk. No cancellation of different quadrature signs has been used.
