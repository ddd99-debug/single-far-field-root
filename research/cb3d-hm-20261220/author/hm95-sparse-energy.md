# Both signs of the long-range interaction with general angular weights

Native HM author supplement to [hm95-sparse.md](hm95-sparse.md). The kernel here is of order $r^{-1}$. The result keeps its entire large contribution as two positive spectral integrals and bounds the error independently of the number and diameter of the sites. Only the short-range remainder is estimated by absolute summation.

## 1. Statement and conventions

Take the finite set $y_j\in\mathbb R^2$ of separation at least $L$, $r_{ij}=|y_i-y_j|$, $\omega_{ij}=(y_i-y_j)/r_{ij}$, and $k$ in a fixed compact subinterval of $(0,\infty)$, as in (S1). Let $\mu_j,\nu_i$ be complex finite measures supported in local coordinates in one fixed ball of $\mathbb R^3$. Write $X=(x,u)$, $Y=(y,v)$ with $u,v\in\mathbb R^2$, and use
$$
  \|\mu\|_{\mathcal M}^2=\sum_j\|\mu_j\|_{\rm TV}^2,\qquad
  \widehat\mu_j(0,\xi)=\int e^{-i\xi\cdot v}\,d\mu_j(y,v),\qquad
  M_\mu(\xi)=\sum_j e^{-i\xi\cdot y_j}\widehat\mu_j(0,\xi).
$$
Thus $M_\mu$ uses just the horizontal projections. For $h\in C^\infty(S^1;\mathbb C)$ put
$$
 \mathcal B_h(\nu,\mu)=
   \sum_{i\ne j}\iint h(\omega_{ij})
      \Phi_k(x-y,y_i-y_j+u-v)\, d\overline{\nu_i}(X)\,d\mu_j(Y),
 \qquad \Phi_k(Z)=\frac{e^{ik|Z|}}{4\pi|Z|}.
$$
In particular one can take point masses at the local origin. The direction is **from source to receiver**.

Fix a smooth function $\chi$ on $\mathbb R$, valued in $[0,1]$, one on $[-1,1]$ and zero off $[-2,2]$. For all sufficiently large $L$ we have
$$
 \boxed{\displaystyle
 \mathcal B_h(\nu,\mu)=
     \frac{1}{2(2\pi)^2}\int_{\mathbb R^2}
     \frac{\chi(L(|\xi|-k))\,h(\xi/|\xi|)}
                   {\sqrt{|\xi|^2-k^2-i0}}\,
     \overline{M_\nu(\xi)}M_\mu(\xi)\,d\xi
       +O\!\left(L^{-1/2}\|\nu\|_{\mathcal M}\|\mu\|_{\mathcal M}\right).
       }                                                       \tag{S9}
$$
The error in (S9) for the original pairing has constant at most $C\|h\|_{C^{10}}$. The square root is positive outside the circle and negative imaginary inside. The integral is locally integrable at the circle for each finite collection.

In particular suppose $h$ is real and nonnegative, and the two projected families agree, meaning the horizontal pushforwards of $\mu_i,\nu_i$ are equal at each site. Then
$$
 \begin{split}
      \Re\mathcal B_h(\nu,\mu)&\ge -C L^{-1/2}\|\nu\|_{\mathcal M}\|\mu\|_{\mathcal M},\\
      \Im\mathcal B_h(\nu,\mu)&\ge -C L^{-1/2}\|\nu\|_{\mathcal M}\|\mu\|_{\mathcal M}.
 \end{split}                                                    \tag{S10}
$$
Indeed the exterior of the circle gives a real nonnegative integral and its interior a purely imaginary integral with nonnegative imaginary part. The weight need not be even. In particular (S10) applies with $\mu=\nu$. A field received at a single horizontal slice may also be tested against the horizontal projections of the actual three-dimensional sources at that slice. The equal-projection condition then holds without equality of the three-dimensional measures.

**Other versions with the same leading integral.** In place of $h(\omega_{ij})\Phi_k$ one may use any of the following kernels inside the same off-diagonal pairing.

* Use $h((y_i-y_j+u-v)/|y_i-y_j+u-v|)\Phi_k$.
* Use $P(-i\nabla_u/k)\Phi_k$ for any fixed polynomial $P$ on $\mathbb R^2$ such that $P(\omega)=h(\omega)$ on $S^1$. The differential operator acts on the receiving variable. Nonnegativity on the **circle alone** is sufficient for (S10), regardless of the sign of the symbol elsewhere. For example $P(\zeta)=1-((1+d\cdot\zeta)/2)^n$ kills the plane in direction $d\in S^1$ and satisfies the circle condition for every fixed positive integer $n$.
* Use a fixed smooth compactly supported horizontal multiplier $H_k(\xi)$ on the plane kernel $\Phi_k(0,\cdot)$ with $H_k(k\omega)=h(\omega)$. Uniform constants apply when the multiplier supports and smooth norms are uniformly bounded. Additional vertical offset errors of the form treated in §3 below do not change the conclusion.

The first and second alternatives include fixed bounded offsets at each site. The estimates are for fixed weights or uniform smooth families. The size of a filter and the spacing cannot be varied independently of the constants.

## 2. The plane multiplier and the two positive integrals

Use the Fourier transform $\widehat f(\xi)=\int e^{-i\xi\cdot u}f(u)\,du$. The exact plane trace of the three-dimensional outgoing kernel has transform
$$
         m_k(\xi)=\frac{1}{2\sqrt{|\xi|^2-k^2-i0}}.               \tag{S11}
$$
For verification first take $k+i\varepsilon$, $\varepsilon>0$. The horizontal transform solves
$$
     (-\partial_x^2+|\xi|^2-(k+i\varepsilon)^2)\widehat\Phi
                        =\delta_0(x).
$$
The decaying solutions on both sides give $e^{-|x|\gamma}/(2\gamma)$, with $\gamma^2=|\xi|^2-(k+i\varepsilon)^2$ and $\Re\gamma>0$. At $x=0$ the physical formula is integrable for $\varepsilon>0$ and passes to the limit as a tempered distribution by domination against rapidly decaying tests. The Fourier formula converges by the analogous domination with a local inverse square root at the threshold. In fact $\bigl||\xi|^2-(k+i\varepsilon)^2\bigr|\ge k_-\,\bigl||\xi|-k\bigr|$ by factoring the two roots, with $k_->0$ the fixed lower frequency. This proves (S11), including the sign on each side. No singular measure on the threshold circle is added.

Choose a smooth real radial cutoff $\kappa(|\xi|)$ of compact support away from zero, identically one on a fixed neighborhood of the whole frequency interval. Write
$$
     H_k^0(\xi)=\kappa(|\xi|)h(\xi/|\xi|),\qquad
     K_h=\mathcal F^{-1}(H_k^0 m_k).
$$
We first prove (S9) for the plane kernel $K_h(y_i-y_j+u-v)$. Its symbol is integrable, so all the spatial measure pairings in this step can be interchanged with the Fourier integral.

Split the symbol at width $\delta=L^{-1}$ by multiplying by $\chi((|\xi|-k)/\delta)$ and its complement. For large $L$ the factor $\kappa$ is one on the first support. Summing the first contribution over **all** ordered pairs, including the diagonal, gives exactly the integral in (S9). Removing the diagonal costs at most
$$
    C\sqrt\delta\sum_i\|\mu_i\|_{\rm TV}\|\nu_i\|_{\rm TV}
              \le C\sqrt\delta\,\|\mu\|_{\mathcal M}\|\nu\|_{\mathcal M}.
$$
Indeed the annular integral of the inverse square root in (S11) is $O(\sqrt\delta)$ uniformly in $k$. This argument uses the diagonal only for a kernel with integrable compactly supported symbol. It never evaluates the physical Green singularity on a point source.

For the complementary symbol the $L^1(\mathbb R^2)$ norm of each derivative of order three is at most $C\delta^{-5/2}$. To see this, away from the threshold the costs are uniformly bounded. Near it set $s=\bigl||\xi|-k\bigr|$. Each term is bounded by $C s^{-1/2-3}$ on $s\ge\delta$, since each derivative of the transition cutoff costs $O(1/s)$ there on its support. Integrate over the radial variable and the bounded circle. Three Fourier integrations by parts then give the kernel bound $C\delta^{-5/2}|z|^{-3}$ at horizontal displacement $z\ne0$. At the actual off-diagonal displacements $|z|=|y_i-y_j+u-v|\ge r_{ij}/2$ for large $L$. The packing estimate of (S2) applied with exponent three therefore bounds the complementary off-diagonal pairing by
$$
       C \delta^{-5/2} L^{-3}\|\mu\|_{\mathcal M}\|\nu\|_{\mathcal M}.
$$
With the chosen $\delta$ both errors have the required order. This establishes the spectral formula for $K_h$, including its real part, without a pointwise sign claim for the spatial kernel.

## 3. Recovering the geometric direction from the Fourier direction

We show that replacing $K_h$ by the original weighted three-dimensional Green kernel in (S9) costs only $C b(L)\|\mu\|_{\mathcal M}\|\nu\|_{\mathcal M}$ where $b(L)=L^{-2}\log(2L)$. A pointwise $O(r^{-2})$ bound would be insufficient for this step.

Put $r=r_{ij}$, $\omega=\omega_{ij}$, $a=x-y$, $z=u-v$. For bounded offsets the exact spherical kernel has expansion
$$
 \begin{split}
  \Phi_k(a,r\omega+z)
     &=\frac{e^{ikr}}{4\pi r} e^{ik\omega\cdot z}
          \left(1+\frac{B(\omega,a,z)}{r}\right)+O(r^{-3}),\\
  B(\omega,a,z)
     &=-\omega\cdot z+\frac{ik}{2}
                  \big(|z|^2-(\omega\cdot z)^2+a^2\big).
 \end{split}                                                     \tag{S12}
$$
The estimate holds through any fixed number of spatial derivatives in the offsets. Indeed with $D=|(a,r\omega+z)|$, the functions $D/r$ and $D-r$ are smooth in $1/r$ at zero as in (S7). The linear term of $r/D$ is $-\omega\cdot z$ and that of $D-r$ is the quadratic term multiplying $ik$ in $B$. Taylor's formula gives (S12). Multiplying by $h((r\omega+z)/|r\omega+z|)$ adds only a smooth angular coefficient linear in $z$ at relative order one. Applying $P(-i\nabla_u/k)$ instead multiplies the leading exponential by $P(\omega)$ and again leaves a relative order-one polynomial of degree at most two in the offsets, with smooth angular coefficients.

For the plane comparison let $\psi=\mathcal F^{-1} H_k^0$, so that $K_h=\psi*\Phi_k(0,\cdot)$. More generally one can use any of the compact smooth multipliers $H_k$ in §1, with $\psi=\mathcal F^{-1}H_k$. The kernel $\psi$ is rapidly decreasing with uniform bounds at every fixed finite order used here. Then
$$
 K_h(r\omega+z)=\frac{e^{ikr}}{4\pi r}e^{ik\omega\cdot z}
       \left(h(\omega)+
        \frac{1}{r}\int \psi(w)e^{-ik\omega\cdot w}
                             B(\omega,0,z-w)\,dw\right)+O(r^{-3}).
                                                               \tag{S13}
$$
In this formula the leading coefficient is exactly $\widehat\psi(k\omega)=h(\omega)$, with the same source-to-receiver direction. For justification insert a smooth cutoff of $w/r$ equal to one on $|w|\le r/4$ and zero on $|w|\ge r/2$. On its support $|r\omega+z-w|\ge r/3$ for large $r$. The Taylor error in (S12) with $z-w$ in place of $z$ is at most $C r^{-3}(1+|w|)^4$ there. This follows also by differentiating $r/|r\omega+z-w|$ and the phase difference twice with respect to $1/r$ along the segment to zero. The second derivatives of the reciprocal factor cost at most two powers of $|z-w|$, those of the phase difference at most three, and the square of its first derivative at most four. The integral of this error is $O(r^{-3})$. Off the cutoff the rapid decrease of $\psi$ gives any inverse power of $r$, using local integrability of $|r\omega+z-w|^{-1}$ in its unit disk and its boundedness outside. The same argument handles the tails of the displayed moment integrals. For extra spatial derivatives in (S13) one may move derivatives on the outer tail to the cut-off $\psi$ in the convolution. On the inner portion differentiate the Taylor estimate with a fixed additional polynomial cost in $|w|$.

Subtract (S13) from any of the versions in (S12) with leading factor $h(\omega)$. The difference is an $O(r^{-3})$ error plus terms of the form
$$
        e^{ikr}r^{-2}\,a_1(\omega)
            P_1(X)e^{ik\omega\cdot u}\,P_2(Y)e^{-ik\omega\cdot v}
                                                               \tag{S14}
$$
with smooth $a_1$ and polynomials $P_1,P_2$ of bounded degree. The coefficient in (S13) has exactly this finite structure by polynomial expansion in $z=u-v$ and integration of the moments of $\psi$. The same bounded-derivative assertion follows from the rapid decay of those moments. Each pair in (S14) is treated by (S1) and the angular Fourier factorization used for (S6). In detail the two local factors have Fourier coefficients bounded uniformly by $C(1+|n|)^{-4}$ over all offsets. After integrating them against the two families of measures, each pair of Fourier indices $l,n$ is bounded by
$$
  C b(L)(1+|l+n|)(1+|l|)^{-4}(1+|n|)^{-4}
                       \|\nu\|_{\mathcal M}\|\mu\|_{\mathcal M}
$$
using (S1) for $a_1(\omega)e^{i(l+n)\arg\omega}$. This is summable. The $O(r^{-3})$ error is absolutely summable in the operator sense by packing. For the original pairing and the offset-direction weight one needs just $\|h\|_{C^{10}}$ in the constants. Indeed ten integrations by parts in the inverse transform give $|\psi(w)|\le C\|h\|_{C^{10}}(1+|w|)^{-10}$ for $H_k^0$. The fourth moment suffices for the Taylor error, and one angular derivative of the degree-two moment coefficients costs at most three powers of $|w|$. The other local Fourier factors in (S14) are independent of $h$. This completes (S9) and all the stated replacements. In particular the estimate uses oscillation in the correction, even though the ultimate lower bound is for a real quantity.

## 4. Site-dependent angular data and graph tests

Here is a useful matrix version of the same estimate. For smooth angular scalar factors $a_i,c_j$ with a common bound on sufficiently many derivatives, insert $\overline{a_i(\omega_{ij})}c_j(\omega_{ij})$ into the off-diagonal integrand of $\mathcal B_h$. Then (S9) holds with $M_\nu,M_\mu$ replaced respectively by
$$
   M_{\nu,a}(\xi)=\sum_i e^{-i\xi\cdot y_i}
                           a_i(\xi/|\xi|)\widehat\nu_i(0,\xi),
   \qquad
   M_{\mu,c}(\xi)=\sum_j e^{-i\xi\cdot y_j}
                           c_j(\xi/|\xi|)\widehat\mu_j(0,\xi) .
                                                               \tag{S15}
$$
The proof expands the two factors at every site in angular Fourier series. Apply (S9) to each pair using the coefficients as scalar multiples of the site measures and using the common weight $h(\omega)e^{i(n-l)\arg\omega}$. The constant in (S9) for this term is at most $C\|h\|_{C^{10}}(1+|n-l|)^{10}$. Thus a uniform $C^{13}$ bound on each of the two site factors suffices by summing against $(1+|l|)^{-13}(1+|n|)^{-13}$. Absolute summation proves (S15). For equal factors and equal projected measures, both lower bounds (S10) persist. A fixed finite sum of such paired factors is allowed, with the corresponding sum of positive integrals.

For the typical graph test take $\mu_j$ to be the sum of $m_j(v)\,dv$ on the two sheets $y=\pm f_j(v)$ and $\nu_j$ to be $2m_j(v)\,dv$ on one fixed horizontal slice or another bounded graph over the same region. Their projected measures are identical. For uniformly bounded footprints $D_j$,
$$
       \|\mu_j\|_{\rm TV},\,\|\nu_j\|_{\rm TV}
                    \le 2 |D_j|^{1/2}\|m_j\|_{L^2(dv)} .
$$
Thus either signed error in (S10) is bounded below by $-C L^{-1/2}\sum_j\|m_j\|_2^2$. This statement keeps the two true sheets in the incoming Green field. If the weight is implemented by a spatial differential filter, it differentiates the incoming field **before** replacing the receiving vertical coordinate by a function of the horizontal offset.

There is also a direct verification of the imaginary sign for a polynomial $P$ nonnegative on the full closed disk. In taking the imaginary part of the quadratic form with identical measures one uses
$$
 \frac{(P(-i\nabla_u/k)\Phi_k)(X)
       -\overline{(P(-i\nabla_u/k)\Phi_k)(-X)}}{2i}
      =P(-i\nabla_u/k)\Im\Phi_k(X)
      =\frac{k}{16\pi^2}\int_{S^2}P(\omega')e^{ik\omega\cdot X}\,d\omega ,
                                                               \tag{S16}
$$
for $X\ne0$, with $\omega'$ horizontal. The first equality uses both conjugation and reflection since the polynomial need not be even. The plane projection of the two sheets of this sphere at zero vertical offset gives the whole interior-disk multiplier $P(\xi/k)/\sqrt{k^2-|\xi|^2}$ with factor $1/(2(2\pi)^2)$. This checks the interior sign and normalization. Passing to only a thin annulus with the on-circle value of $P$ uses the estimates of §§2–3. The real exterior-circle term comes from (S11) and is not obtained by taking the pointwise real part of a spatially weighted kernel.


## 5. A pair of positive angular measures using only the grazing radiation amplitudes

In (S9) one may in fact replace $M_\mu$ by
$$
    M_\mu^\circ(\xi)=\sum_j e^{-i\xi\cdot y_j}
                  F_{\mu_j}(0,\xi/|\xi|),\qquad
       F_{\mu_j}(0,\omega)=\int e^{-ik\omega\cdot v}\,d\mu_j(y,v),
                                                               \tag{S17}
$$
and likewise for $\nu$. These are exactly the source far amplitudes on the horizontal unit circle in the FF4 convention. The error bound remains valid. This replacement would not follow from a termwise $O(L^{-1})$ estimate in the Fourier integral, since the number of sites is arbitrary.

In fact the expansion (S12), including the oscillatory estimate (S14), first gives
$$
 \begin{split}
 \mathcal B_h(\nu,\mu)
    &=\sum_{i\ne j}\frac{e^{ik r_{ij}}}{4\pi r_{ij}}
                 h(\omega_{ij})\,
          \overline{F_{\nu_i}(0,\omega_{ij})} F_{\mu_j}(0,\omega_{ij})\\
    &\quad+O\big(\|h\|_{C^{10}} b(L)
                            \|\nu\|_{\mathcal M}\|\mu\|_{\mathcal M}\big).
 \end{split}                                                     \tag{S18}
$$
The first line is a point-mass pairing with the site factors of (S15). Take scalar point masses of strengths $\|\nu_i\|_{\rm TV}$ and $\|\mu_j\|_{\rm TV}$ and divide each corresponding factor by this strength, using zero for a zero mass. The normalized factors have all fixed angular derivatives bounded uniformly because all offsets and frequencies stay bounded. The site-factor theorem now gives (S17). In particular (S10) holds already under equality of the two grazing radiation amplitudes at each site, without requiring the horizontal measures themselves to agree. The variant with a filtering polynomial has the same conclusion with constants depending on the polynomial.

For $\mu=\nu$ define nonnegative measures on $S^1$ by
$$
 \begin{split}
 d\mathfrak m_\mu^+(\omega)
   &=\frac{d\omega}{2(2\pi)^2}
      \int_{s>k}
       \frac{\chi(L(s-k))\,|M_\mu^\circ(s\omega)|^2s\,ds}{\sqrt{s^2-k^2}},\\
 d\mathfrak m_\mu^-(\omega)
   &=\frac{d\omega}{2(2\pi)^2}
      \int_{0<s<k}
       \frac{\chi(L(s-k))\,|M_\mu^\circ(s\omega)|^2s\,ds}{\sqrt{k^2-s^2}} .
 \end{split}
$$
Then the **same two measures** work for all smooth complex weights,
$$
      \mathcal B_h(\mu,\mu)
           =\int h\,d\mathfrak m_\mu^+
                +i\int h\,d\mathfrak m_\mu^-
            +O\big(\|h\|_{C^{10}}L^{-1/2}\|\mu\|_{\mathcal M}^2\big).
                                                               \tag{S19}
$$
If along a sequence $L\to\infty$ the site mass norms are bounded and the unweighted complex pairings are bounded, both measures have bounded total mass by (S19) at $h=1$. A common weakly convergent subsequence therefore represents all the limiting smooth angular tests by two positive measures. This implication does not assume convergence of any individual site's incident field.

The hypothesis on the unweighted pairing here cannot be discarded. For example take the $n$ by $n$ square lattice $y_j=L j$ with point sources at the local origin of strengths $n^{-1}e^{ik d\cdot y_j}$, $d\in S^1$. The site norm is one. At $\xi=k d+\eta/(Ln)$, with $|\eta|\le c$ for a sufficiently small absolute $c$, every phase in the sum is close to one and $|M_\mu^\circ(\xi)|\ge n/2$. Choose two small fixed boxes in the $\eta$ coordinates, one with $d\cdot\eta$ bounded strictly above zero and one bounded strictly below, both in this ball. For all large $n$ their images lie respectively outside and inside the circle, with $\chi=1$ and $\bigl||\xi|^2-k^2\bigr|\le C/(Ln)$. Each box gives at least $c'\sqrt n/L^{3/2}$ to the corresponding positive integral, by its area of order $(Ln)^{-2}$. Thus both components can grow arbitrarily large at a fixed sufficiently large spacing. Estimate (S19) preserves this growth and controls the negative errors.
