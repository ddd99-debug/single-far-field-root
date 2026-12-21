# A transform obstruction to every completion of the selected envelopes

## LS1. The conclusion

Use U and Y in their original units, the fixed-strip construction AS and the continuation and finite-rank tests used in AS7. We make the accuracy choices in LS5 below, within that construction.

**Theorem LS.** The actual sequence in U and Y can be taken with **no matching one-room completion of any of its envelopes**. There is no restriction on the replacement buried graph, spectrum, depth, topology within the one-room model, or size of the fields. In particular the all-order seam match, complete doublet and infinitely many exact full-angular readings all coexist with this obstruction. It uses the ordinary radius twelve and the original radial profiles of V and Y. It does not prescribe a nonzero measurement or introduce an angular or radial marker. The conclusion concerns this selection, not an arbitrary envelope inferred from the output norms of U and Y alone.

Here is why a further argument beyond AS7 is needed. For a hypothetical replacement matching the same outer envelope, the continuation theorem still forces the **positive** physical arm to be analytic through the seam. The original negative arm need not be the replacement and its finite angular degree cannot be used. Instead we show that under this analyticity assumption the positive graph itself would have finite angular degree near the seam, contradicting FT. The proof uses the shapes of the actual positive pulses. At a given angular mode their radial profiles have separated singularities in a one-variable transform. Isolating a singularity requires estimates on the entire infinite tail, not just a comparison of formal Taylor series.

## LS2. The scalar functions

Use the scaled variables of V, with $s=U_*$ on the rotational reference. Write
$$
                         X=s^{-1/2}>0
$$
in this chapter. This $X$ is **not** the scaled physical axial coordinate of V. A meridian scale $\delta$ of a V pulse gives $a=\sqrt\delta$. For each fixed angular Fourier mode $l$, multiply the coefficient of the positive reference displacement by $\exp(|l|\sigma(s))$, with $\sigma=\log(R_*/R_c)$ as in Y2. This removes the common angular regularization of (V.1) from all the pulses. The seed in U10, including the V4 witness, has finite angular bandwidth. We use only modes outside that bandwidth. In a fixed collar the resulting scalar is a sum of the following actual terms.

* The V2 moment terms, including the moment corrections of the jets, are linear combinations of
$$
            M_{a,n,k}(X)=(aX)^n\log^k(aX)
                            \exp[-aX-1/(aX)],\qquad
                  n=0,2,4,\ldots,\quad k=0,1,\ldots .            \tag{LS.1}
$$
Indeed the argument of the scaled profile is $s/\delta=(aX)^{-2}$. The sign and factor in the logarithm are included in the scalar amplitude.
* The V2 jet terms before their moment corrections are multiples of
$$
             J_{a,q}(X)=(aX)^{-2q}
                         \exp[-e^{-aX}/(aX)],\qquad q\ge7 .       \tag{LS.2}
$$
The factor $\delta^q$ is in the amplitude, and positive signed graph amplitudes are used.
* A Y term at reading radius $R$, after expanding its finite polynomial factors, is a sum of multiples of
$$
  L_{\lambda,\beta,\gamma,d}(X)
      = X^{2d}\exp[-\lambda X-\beta/X-\gamma/X^2],\qquad
  \lambda=4\tau^{-2}\sqrt R,\quad \beta=4\tau^{-2}/\sqrt R .       \tag{LS.3}
$$
Here $d$ is an integer, possibly negative, and $\gamma\ge0$ is the slope parameter of that control times $|l|$. Indeed $t=(s/R-1)/\tau$, $1/(s/R)=RX^2$, and the powers $t^p$ of Y7 and (Y.20) are Laurent polynomials in $X^2$. The factor $\exp(8/\tau^2)$ is in the amplitude. All repeated changes at the old readings are retained separately.

The choices in LS5 give only finitely many V scales counting occurrences above any positive threshold, and only finitely many **distinct** line rates $\lambda$ above such a threshold. The latter can occur infinitely often. We take the line rates disjoint from the V scales $a$. There is no separation requirement on integer multiples of V scales. Combine identical V terms at a common scale by summing their amplitudes. In the iteration a Fourier truncation of the scalar can delete an earlier contribution at $l$. In the core it never changes its radial form or adds an angular frequency there. Thus these formulas refer to the surviving terms. Absolute convergence with the bounds below makes such deletion legitimate.

Suppose the positive graph $H_+$ is jointly analytic through zero. Then the scalar just defined has the property
$$
                    f_l(X)=A_l(X^{-2})+O_l(e^{-cX})
                                  \qquad (X\to+\infty),           \tag{LS.4}
$$
where $A_l$ is analytic at zero and $c>0$ can be chosen independent of $l$. In fact $s$ and the reference graph coordinate $u$ differ by an exponentially flat term $O(e^{-c_0/\sqrt u})$, as do the change of first coordinate under the displacement and its change of second coordinate beyond the ordinary scalar displacement. These bounds follow directly from $E$ in V1 and the nonzero linear relation between the axial coordinate and $u$ at the seam. Also $\sigma$ has this bound. The reference is rotational and analytic at the seam. Thus, for $|l|$ beyond the seed bandwidth and $l\ne0$, $A_l$ is the $l$th angular coefficient of $H_+(s,\theta)$ in its **physical graph variable**, with fixed scaling as in V. This uses only a bounded first derivative of that graph to estimate the flat substitutions and the assumed analyticity to identify the analytic part.

## LS3. Estimates of the transform

We give the details for infinite sums. Use
$$
               \mathcal T F(p)=\int_1^\infty e^{pX}F(X)\,dX,
                              \qquad \Re p<0 .                    \tag{LS.5}
$$
The pulse functions themselves are defined for all $X\ge1$. Their sum need only represent the physical coefficient for $X$ large. Changing a bounded initial interval adds an entire function. For each single term one may also integrate up the vertical ray $X=1+i y$, $y\ge0$, when $\Im p>0$. Indeed on the intersection $\Re p<0,\Im p>0$ rotate the ray by a quarter circle about 1. On the large arc the exponential decays in its radius uniformly in the arc angle and each term has at most polynomial and logarithmic growth. Use the branch of $\log X$ real on the positive axis. All functions are holomorphic in the right half-plane.

Here are uniform estimates for the vertical integrals, with $N\ge0$ factors of $X$ inserted for $\partial_p^N$. Fix $0<h\le1$, and use
$$
             h\le\Re p\le h^{-1},\qquad 0<\Im p\le h^{-1}.
$$
The estimates below apply under the indicated separations. On compact subsets of the open upper half-plane, without a positive lower bound on $\Re p$, the same bounds with compact-dependent constants hold without separations. This follows from the same proof using $|p-\lambda|\ge\Im p$ at real rates and keeping $e^{\Re p}$ bounded.

For (LS.1), when $0<a\le1$ and $|p-a|\ge h/2$ the bound is
$$
              C_{n,k,N,h}\,a^{-N-2}.                            \tag{LS.6}
$$
Indeed up to $y=1/a$ one has $a\le |aX|\le2$, $|\exp[-1/(aX)]|\le1$, and the log power is at most $C_k a^{-1}$. For $y\ge1/a$ remove the exponential $e^{(p-a)X}$ and integrate by parts $n+N+2$ times. The $j$th derivative in $y$ of the remaining factor is bounded by
$$
             C a^n y^{n+N-j}(1+\log(a y))^k
$$
there. This follows by the product rule since $|1/(aX)|\le1$. Each integration contributes at most $2/h$. Evaluation at the lower endpoint and integration of the final $y^{-2}$ times log powers give (LS.6). At infinity the boundary terms vanish for every $\Im p>0$.

For (LS.2), whenever $a<h/(2N+6)$ the bound is
$$
              C_{q,N,h}\,a^{-q-N-1}.                            \tag{LS.7}
$$
In fact for $t=aX$ one has
$$
   |\exp(-e^{-t}/t)|\le e\,\exp(-\Re(1/t)),
$$
by $(1-e^{-t})/t=\int_0^1 e^{-\xi t}\,d\xi$. On the vertical ray $\Re(1/t)=a/|t|^2$, so $|t|^{-2q}\exp(-\Re(1/t))\le C_q a^{-q}$. This proves the estimate up to $y=1/a$. On the rest of the ray expand the last exponential in (LS.2) through power $N+1$ of $-e^{-t}/t$. The remainder after multiplication by $t^{-2q}$ is bounded by $C|t|^{-2q-N-2}$. Its integral with the $X^N$ factor costs at most $C a^{-N-1}$. In each retained term of index $j$ the exponential is $e^{(p-ja)X}$ and $|p-ja|\ge h/2$. The same integration by parts, now $N+2$ times on the power $X^N(aX)^{-2q-j}$, gives the stated estimate.

For (LS.3) let $d_+=\max(d,0)$, $D=1+\beta+\gamma$. Whenever $|p-\lambda|\ge h/2$ the bound is
$$
               C_{d,N,h}D^{\,2d_++N+1}.                          \tag{LS.8}
$$
On $y\ge D$, after removing the factor $e^{(p-\lambda)X}$, the derivatives of order $j$ of the remaining factors are bounded by $C_{d,j,N} y^{2d+N-j}$. This uses $\beta/|X|,\gamma/|X|^2\le1$. Integrate by parts $2d_++N+2$ times. On $0\le y\le D$ take absolute values, keeping the harmless factor $e^\gamma$ from $e^{-\gamma/X^2}$ if necessary. In (LS.8) we allow this extra factor in the constant, since $\gamma$ has a fixed upper bound for each $l$. No derivative order or exponential in $\beta$ is needed.

The constants can always be enlarged as $h$ decreases. In these estimates we can formulate the separation with any smaller positive bound by decreasing $h$. If $a$ is fixed and (LS.7) does not apply, the same finite expansion on $y\ge 1/a$ shows that the $N$th derivative stays bounded at a positive boundary point unless it encounters one of the harmonics $ja$, $j\ge1$. Even there the corresponding term is absolutely integrable if $2q+j>N+1$.

Assume that the bounds (LS.6)–(LS.8) multiplied by the absolute amplitudes are summable for every fixed $l,N,h$ (with the small-scale restriction of (LS.7) and with (LS.8) for all occurrences, including repeated rates). The constants are taken large enough also for the compact upper-half-plane estimates, for example on $|\Re p|\le h^{-1}$, $h\le\Im p\le h^{-1}$. We check this selection in LS5. The real-ray series of the pulses is absolutely uniformly convergent on $X\ge1$. Indeed (LS.1) is bounded by a constant depending on $n,k$ by the real exponential factors, (LS.2) by a constant depending on $q$, and (LS.3) by a constant times $1+\lambda^{-2d_+}$ for bounded $d$, with this last constant allowed to depend on $d$. For the line terms $\beta\lambda=16\tau^{-4}$, so this is covered by the bounds above with enlarged constants. Thus we have termwise integration on the real ray for $\Re p<0$. The vertical-ray series of integrals defines its holomorphic continuation to the upper half-plane by locally uniform convergence. No pointwise convergence of the full pulse sum on the infinite vertical ray is assumed.

## LS4. Detection at a small rate

Under (LS.4) the upper continuation of $\mathcal T f_l$ has bounded derivatives of every fixed order on approaching each real point $p_0$ with $0<p_0<c$. Indeed the exponentially small remainder gives a holomorphic function on $\Re p<c$ by the real integral. For the analytic part start at a sufficiently large real $X_0$ and rotate its contour first to the positive imaginary direction from $X_0$, and then locally toward a ray in the second quadrant. For example choose angle $3\pi/4$ and take $X_0$ large enough that throughout this deformation $|X|\ge X_0/\sqrt2$ is in the convergent region of the series in $X^{-2}$. For $p$ near $p_0$ the last ray gives exponential decay. The rotations agree in successive overlaps by the arc estimate as in LS3, the last rotation first made for $\Im p>0$ with $\Re p>0$. This proves the claimed upper-side continuation through $p_0$.

Fix a mode outside the seed. At $p=a+i\eta$ with $\eta\downarrow0$ and $0<a<c$ one detects every nonzero combined moment polynomial at scale $a$. Choose its largest $n$ and, at that $n$, largest $k$ with nonzero coefficient. In its vertical integral the leading term has nonzero coefficient times
$$
                     \eta^{-n-1}(\log(1/\eta))^k .
$$
For example after multiplication by $\eta^{n+1}(\log(1/\eta))^{-k}$ and substitution $y=v/\eta$, the limit for unit amplitude is $i^{n+1}a^n\int_0^\infty e^{-v}v^n\,dv$. This follows from dominated convergence, using the bound by a fixed polynomial and integrable log powers times $e^{-v}$. All lower moment terms at $a$ are smaller in this comparison. The jets are bounded at derivative order zero, by their decay on the vertical line for each fixed scale and (LS.7) for the small scales. All other moments and all line terms are bounded by (LS.6) and (LS.8) since there is a positive gap from $a$ to every other distinct fundamental scale. The line rates are disjoint from the moment scales. This is a contradiction. Therefore all combined moment amplitudes at $0<a<c$ vanish.

Suppose some combined jet term remains at any such scale. Choose the **smallest** $q$ among all surviving jets with rate $a<c$, and fix a scale $a$ with a nonzero amplitude at that $q$. Consider the derivative of order $N=2q$ at $p=a+i\eta$. The first harmonic of (LS.2) contributes, per unit amplitude,
$$
          -a^{-2q-1}\int_{1}^{1+i\infty}\frac{e^{i\eta X}}{X}\,dX
               = -a^{-2q-1}\log(1/\eta)+O_a(1).
$$
For the equality integrate on $X=1+i y$ and compare with $e^{-\eta y}/y$ for $y\ge1$. The zero harmonic has a bounded Abel limit since its exponential frequency is separated from zero at $p=a$. All higher harmonics of this term are absolutely integrable after the indicated differentiation. The same estimates hold for a larger $q$ at that scale without a log divergence. At a smaller scale $a'$ a harmonic equal to $a$ must have index $j\ge2$. By minimality of $q$ the corresponding power has $2q'+j\ge 2q+2$, so it too is integrable. Larger fundamental scales cannot contribute a coincident harmonic. This checks the finitely many scales away from zero using the final observation of LS3. The remaining small-scale tail is bounded by (LS.7) and all non-jet terms by (LS.6) and (LS.8). The log divergence is impossible. Hence **no** combined jet amplitude at $a<c$ survives.

Only a finite list of V pulses with $a\ge c$ is now needed, with finite angular bandwidth independent of $l$. For modes beyond that additional bandwidth, the scalar sum has only line terms. These are flat to every order as a sum on the real ray in $s$ by the absolute asymptotic estimates of AS6. Equivalently the large-$X$ bounds in LS3 can be used with added powers of $X$ in the absolute real estimates and enlarged constants in LS5. Thus (LS.4) has $A_l=0$ for all those modes. Since $H_+$ is assumed jointly analytic, a single collar works for their vanishing. We have proved finite angular degree for the actual physical positive graph on this collar.

Finally assume a match by any proposed one-room completion. As in AS7, the actual exterior field, its leading pair and the sector estimates of AS imply analyticity of the positive graph at the seam by B, M and N of the edge chapters. The exterior and its true pure incident wave are unchanged. The finite angular degree just proved contradicts FT with $\lambda=1$ on the positive side. This proves LS subject to the simultaneous estimates below.

## LS5. Simultaneous choices in the physical iteration

We verify the convergence assumptions without constraining the required seam targets or pressure equations. Use $h=1/j$ with positive integers $j$ for the transform estimates, and enlarge constants at these indices as stated in LS3. Require the sums of the absolute costs in (LS.6)–(LS.8), also including the real suprema just used, for each fixed $N,j,l$. At each stage only finitely many new costs require a smallness bound. Older finite stages can have arbitrary finite costs. We give details of how to choose this diagonal sequence.

**V terms.** At a fixed grade there are finitely many table entries. In V2 a dual for a moment of index $i$ has scalar amplitudes $O(\delta^{i-1}(1+|\log\delta|)^C)$ times the angular amplitude. A jet of order $q$ has coefficient $O(\delta^q)$ times its angular amplitude in (LS.2), and its compensating dual terms have coefficients $O(\delta^q(1+|\log\delta|)^C)$ times that same amplitude in (LS.1). The constants from the dual basis are fixed at that grade. Thus at any fixed grade the costs above, even with $a^{-q}$ in (LS.7), are bounded by fixed powers of $1/\delta$ times the input norms. In M3 or Y16 each finite-grade correction has a polynomial cost in its iteration bandwidth times the actual residual. The recurrences of AS4–AS5 give superpolynomial decay, and summable changes in any prescribed finite list of these costs. As with the high real graph norms, the initial thresholds can be increased to make the total of this list arbitrarily small. For an already fixed start the summed costs over that finite-grade iteration are finite for **each** fixed $N,j,l$, by the superpolynomial decay.

For the high pulse at grade $m$ in N2 the moment indices are at least $m-5$ and the jet orders at least $m-1$. At $a=\sqrt\epsilon$ the summed costs of these amplitudes for fixed transform order $N$ are bounded by a constant at that grade and a fixed log power times
$$
                         a^{2m-12-N-2}+a^{m-1-N-1}.
$$
For the second term use $a^{2q} a^{-q-N-1}$, and for the first include the jet dual corrections, which are smaller. The amplitude list stays bounded in the high angular norm in N4. Both exponents are positive for all sufficiently high grades at a fixed $N$. The pulse list can be combined at its single scale before taking this bound. In particular the choice of $\epsilon$ in (N.5) permits arbitrarily small costs at those grades even if the constants depend on $m$. The background corrections of N4 have the finite-grade polynomial costs just treated. To include a given finite list, include the polynomial orders in the required induction exponent before taking the small stopping exponent and large starting power of N4. The finite list of derivatives in the linear error is unchanged. The V terms in each grade therefore meet all these requirements as in the norm choices of AS6. These choices also allow all the scales to tend to zero with only finitely many occurrences above each threshold.

**Line terms.** At a finite reading list all of the factors from the old radii and the polynomial degrees in (LS.3) are fixed, and a bound of the form (LS.8) for each fixed $l,N,j$ costs a fixed constant times the control amplitude. The exponent $\gamma$ is uniformly bounded for fixed $l$. This gives summable costs in each finite-grade iteration at fixed list as before, and arbitrary additional smallness in a finite list of those costs in the passage to higher grades. The line controls in the intermediate step of Y17 have the same polynomial cost times the error as there. The high pulse itself uses the central table, with no direct line component.

For the insertion at a new smallest $R$ in Y18, first keep the previous radii fixed. At any old reading the new factor in (Y.20) is a polynomial in $X^2$ of degree sixteen with coefficients bounded uniformly for $R$ small. Thus its increased degree in (LS.8) costs only a new fixed constant at the old radius. This statement concerns **new changes** at the old reading. Already used profile terms in the reference scalar are not multiplied again. At the new reading the product over earlier radii is a polynomial in $X^{-2}$ with bounded coefficients for $R$ small. The only positive degree in $X^2$ comes from $RX^2$, so $d_+\le1$ there. All Laurent coefficients before the control amplitudes have at most polynomial costs in $1/R$ at fixed $l$, by the four powers of $t$ in Y7 and their coefficient bounds. The $\beta$ cost in (LS.8) is also polynomial in $1/R$. Consequently the initial finite solve of Y18 at (Y.32) can make any prescribed finite list of those costs arbitrarily small. Indeed the starting errors beat every fixed inverse power of that index and all the inverse costs just described are polynomial. This estimate deals in particular with the repetitions at prior rates, whose polynomial degrees over *all* insertions need not be bounded.

At each all-order run use summable geometric tolerances for the previously protected costs and successively include every fixed $(N,j,l)$ at grades high enough for the high-pulse bound. Number the runs by the insertion index, allowing the initial run without readings. Start the next insertion at a sufficiently high retained grade for the first finitely many costs in this enumeration, increasing their number to infinity. Allocate summable tolerances also across runs. For each fixed triple all earlier runs have finite cost in that triple, by the within-run estimates, and the later ones have summable costs. The angular truncations of the component series can only delete terms in any chosen mode on the core. Thus these estimates imply the stated absolute bounds on the surviving series. The angular factors of (AS3) do not increase any real amplitude cost here.

Finally take the radial exponents $D_0$ and $A$ in the ordinary response scales and in (N.5) to be integers as large as needed. Then every possible V rate lies in the fixed countable set $\{n^{-p/2}: n,p\in\mathbb N\}$. One can equally include any fixed countable choices of initial scales. After fixing $\tau$ for a new reading choose $R$ sufficiently small as required by Y18 while avoiding the countable set for $4\tau^{-2}\sqrt R$ and making that rate smaller than half all previous line rates. All insertion estimates hold for sufficiently small $R$ at fixed previous list and fixed $\tau$. This proves the claimed disjointness and local finiteness of rates. Only ordinary scale and accuracy choices are involved. No pressure, phase or jet value is imposed beyond the original simultaneous equations of U and Y.
