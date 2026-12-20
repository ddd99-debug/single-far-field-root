# Author checks on the infinite jet construction and two global obstructions

This is an author-side cross-check of helix-limit.md, version

    2262d0d7691ce2bc7333d409656531f1b78c274c2aa5a8557f57e5ee6bdf567a

It is not an independent-verifier verdict. I examine the dependence on high derivatives in (Y6)–(Y7), the finite exact solves in (Y11), the sequence of scales, and the remaining equation (Y12). I use (Y1)–(Y3), (HL1)–(HL11), (HT1)–(HT5), the local shifted inverses of focus-edge.md and the actual connected geometry of mirror-tree.md at their stated scopes. I check the exponents and row conventions at their interfaces. This note does not certify a separate new derivation of the statistical sampling, the full attachment construction or every finite radial rank statement.

**Outcome.** I find no break in the indicated closure from these finite inputs to the mixed jets. The mixed conclusion leaves a full physical obstruction. In §4 I strengthen the nonzero sequence in (Y12) to an exterior completion with nonzero values at every point of a punctured outer collar. For the actual finite tree there is also a separate positive-side component of the filled-envelope difference. Sections 5–7 prove the limiting Dirichlet spectrum needed to obstruct exact equality for this construction even if the exterior collar were solved. This second argument uses the small balls and thin attachments. It is not an obstruction to every possible geometry.

## 1. The finite inputs and (Y6)–(Y7)

Write $\nu_i=(2i+1)2/3$. The derivative count $P_0$ sufficient for (Y3) on $0\le i\le9$ depends on the first ten exponents, a weight strictly above $\nu_9$, and a finite count in the angular estimates. It does not depend on the number of modes or later interpolation count $K$. The sizes of the coefficient bounds, low frequency threshold and actual profiles can depend on the chosen reference after $K$ is set. The smaller control neighborhood may be chosen then. This order of choices is important.

For the two real components the signed indices are $1+m$ and $1-m$ before conjugating the latter. In (HL5) the first gap for $m\ne0$ is two by
$$
           a_{1+m}(-\nu_i)-a_{1-m}(-\nu_i)=m/(1-\nu_i).
$$
At $m=0$ the gap of four duplicates the leading real power in row $i-3$. Subtracting that real row gives the coefficient at gap six
$$
     (k^2-3/4)\left(\frac1{21}
                       -\frac1{(1-\nu_i)(5-\nu_i)}\right).
$$
This cannot vanish at the chosen $k$, since the exceptional exponents would be $8,-2$. All the real low rows including $i=0,1$ must be kept in this subtraction. The reconstruction in (HL5)–(HL6) accounts for them. Reality of the height requires conjugate coefficients at opposite orders.

The canonical signed tests in (HT2) have zero free lower negative coefficients in the physical strip convention. This differs from the scaled convention of (AC8) in rooms-oblique-any.md. In the physical convention each polynomial coefficient of a relative power $q$ in either the positive or negative branch has degree at most $q$ in $n$, since $n^2$ costs at least two powers of radius in the strip equation. The Green constant term at $(i,j)$ requires the two relative powers to sum to $\nu_i-\nu_j$. Thus the triangular matrix and its inverse have entries bounded by $C_J(1+|n|)^{\nu_i-\nu_j}$ for $j\le i$. The diagonal before multiplying by the constants of (HT2) is one by the unit angular norm and flux $2\nu_i$. The factors $2\nu_i/(c_1c_i)$ are real, nonzero and fixed. This proves the admissibility of this chart for (SA7) of rooms-oblique-scale.md and bounds the change of the first ten rows from (F31) by a fixed polynomial of $1+L$.

For (Y6), in the fixed chart let the vertical displacement use an angular cutoff supported near the Dirichlet ray of (W1) and equal to one on a smaller angular neighborhood of that ray. Its $b$th derivatives can cost $t^{-b}$ on the transition. There $|1-\rho|\le C t$. Taylor's inequality on the flat graph function and its fixed derivatives bounds that cost by a sufficiently high fixed seminorm, and leaves any prescribed finite order of vanishing if more derivatives are used. The first derivative of the displacement needs only the first graph derivative for this argument. Thus the Jacobian stays invertible with a fixed margin on the low ball. Higher derivatives of its inverse cost only finite polynomials in the higher norms since its denominator is bounded away from zero. The same applies to the pullback by the local angular translation, whose transition is fixed away from the rim.

Three further checks give the polynomial dependence claimed.

1. Local energy is bounded by (F16). At each differentiated angular order the same inverse or local difference estimate applies, with differentiated coefficients multiplying earlier energy derivatives. Induction gives polynomial dependence. In the small functional neighborhood only the principal and low norms enter absorption.
2. For transverse second derivatives in the dyadic estimate use single-face balls of radius comparable to the distance to the rim. Their rescaled ellipticity and first coefficient derivative bounds are fixed by the low ball. Commutators with higher derivatives multiply lower-order terms on enlarged bands. Each finite use of this estimate introduces sums and products of polynomial costs. Strip inversion uses fixed weights and mixed exponents. Finite resonant polynomial solves and higher derivatives of output functions use only a fixed finite list of earlier angular derivatives. Thus the large norm of an old graph is not in a small denominator.
3. In (HL3) subtract the finite singular series through all nonpositive powers and, if needed, further positive powers before using the weak inverse. The residual multiplied by $t$ is in volume $L^2$ with polynomial bounds: every unremoved strip term starts at strictly positive power, and the flat error can be taken above any fixed power by the Taylor estimates. On graph-zero tests the weight is paid by angular Poincaré. Thus the correction is bounded in local energy with the same type of polynomial costs. To estimate the uncorrected test on $t>u$, transverse derivatives of the term $t^{-\nu_i+a}(\log t)^b$ have squared volume integral at most a constant times
$$
              \int_u^{t_0} t^{-2\nu_i+2a-1}(1+|\log t|)^{2b}\,dt
               \ \le\ C u^{-2\nu_i}(1+|\log u|)^{2b+1}.
$$
Here $a\ge0$ and $0<u<t_0<1$. Angular derivatives add at most fixed polynomial powers of $1+|n|$. A cutoff derivative on $t\asymp u$ costs $O(1/u)$, which gives no worse bound, including for the correction by angular Poincaré. These estimates prove (Y7). They also explain why applying a high-order coefficient trace bound to a changing rough wall would have been unnecessary.

## 2. Moving band and exact finite solve

At $L=\lceil|\log s|^3\rceil$ the polynomial dependence on $L$ is harmless for each fixed stage. Under the total $s^{-1/4}$ allowance of (Y6), including the finitely many polynomial factors in each estimate, a scaled unit low target produces at most $s^{14-10-1/4}$ on the scaled high block. This uses the actual support $t\gtrsim (1+L)^{-1}$ of the fixed lower columns when applying (Y7). For a scaled high target the maximum cost of the negative moments into the profile norm is $O_J(s^{-8})$: the height and width give two powers and the largest primitive gap is six. The low leakage is therefore at most $s^{10+2-8-1/4}$ using (HT4). The high residual is bounded at each row before the polynomial losses by
$$
                      s^{\nu_i+2-8}(1+s^{12-\nu_i}),
$$
which is $O(s^6)$ for every $i\ge10$. The low leakage estimate uses the vanishing negative rows and the moment (HL11) if the order-fourteen term occurs. The latter cannot be discarded by smoothness alone. In later substeps the small discrepancies are paid by (Y8) with polynomial costs. These estimates give the stated Neumann inverse for the combined **projected** derivative. The inverse is chosen by fixed synthesis and inversion of the square product, so conjugation by angular shifts preserves the choice.

The $C^p$ cost $C_{p,J}s^{-12-p}$ in (Y10) covers both groups, since the high profiles include the factor $s^{1-p}$ times the profile cost and the fixed low group costs $s^{-10}$ times a polynomial in $1+L$. On a displacement supported off $t<c s$, the cutoff extension with an additional derivative loss $s^{-1}$ keeps the weak form change below $C s^{-14}\|z\|_2$. On the complex ball $\|z\|_2\le s^{16}$ this is $O(s^2)$. Pulling back the **total** leaves the incident data at infinity unchanged. The change of the total solves the old equation with compact load equal to minus the form change applied to the new bounded total. This assertion includes principal coefficient changes, whose load may only be an energy dual.

For a weak source $F$ acting off that tube, (SA6) gives the transformed coefficient as $F^\flat(Z_{i,-n})/(4\pi\nu_i)$ before the constants in (HT2). A cutoff equal to one near its support makes the test admissible. The identity follows by the bilateral Green formula for smooth loads and then approximation by smooth densities in the dual on the support region, or directly by testing in the variational form off the tube. Coefficient extraction is continuous at fixed $s$ on the unchanged smaller tube. Thus (Y7) suffices for the finite solve. The worst surviving power of the test norm is $\nu_9-10=8/3$ on low indices and zero on high indices, since (Y5) uses exactly $s^{\nu_i}$ there. The permitted polynomial factors and finite square sums therefore leave room in the stated $s^{-5}$ bound for the projected scaled change. Alternatively (SA10) with $r\asymp s$ bounds even the full square sum. This use of the weak identity requires no high derivatives of the new graph.

Cauchy's formula on complex lines through any point of the half-radius ball costs at most $C s^{-32}$ for two derivatives, and polarization is independent of the dimension. Hence $C s^{-37}\le s^{-40}$ for small $s$, proving the bound used in (Y11). With $a=\|r\|_2$, the correction map on the ball of radius $2a$ has norm at most $a+2s^{-40}a^2$ and Lipschitz constant at most $2s^{-40}a$. The initial bound $a\le s^{\nu_J-1}$ and the later exponential bounds give the required strict margins and $2a<s^{16}/2$. The case $a=0$ needs no update.

For complex angular shifts, a large operator norm of the diagonal shift by itself would give a spurious loss. Instead the shifted maps are conjugate as germs at zero by continuing the real rotation equality for **both real components**. The signed indices $1\pm m$ and the compensating phases of the two components in helix-start.md give the same shift of the relative array. In each translated ball run the same fixed-point iteration from zero. Inductively the translated iterate equals the diagonal shift of the original one: the next evaluation uses the identity along the segment from zero to the previous iterate, whose two endpoints are already in the respective balls. Both scaled segments remain in the balls. No membership of the image of the entire original ball in the translated ball is assumed. Thus the limit is one real update with the uniform translated bounds.

## 3. Tail and successive scales

At a fixed stage the largest finite list of post-solve seminorms needed for (Y6) is fixed in advance. A unit bound for $z$ and (Y10) give polynomial bounds in $R_l$ for each such seminorm of the graph after substep $l$, even if the corresponding **higher** norm increment is large. Indeed $R_{l+1}\ge R_l^2$ and the previous finite sum is bounded by a fixed multiple of the final power. The exponents do not depend on $B$ or $R_0$. The low-ball requirement is separately enforced by summability at the fixed low order. Substitution into (Y6) gives polynomial bounds on the unprojected outputs. At the next substep take $B$ so large that the required polynomial products in $R_{l-1}$ cost at most $R_l^{1/8}$, then increase $R_0$ for constants and logarithms. This is consistent with the pre-solve $R_l^{1/4}$ allowance.

The projected coefficients vanish exactly after each solve. For either sign of Fourier index the corresponding end of the shift strip bounds its tail. After a strip loss $\delta_l$, the derivatives through the fixed count $q$ cost at most
$$
      C_J R_l^b(1+\delta_l^{-1})^{q+2}e^{-\delta_l L_l/2}.
$$
Since $\delta_l L_l/\log R_{l+1}\ge
\delta B^{2l}(\log R_0)^2/(B(l+2)^2)$ this implies (Y8), including its domination of each prescribed finite inverse power at the next solve. It is crucial here that the solve is exact on the retained block. A residual merely quadratic at the previous scale would not justify an arbitrarily large $B$.

For $p\le d_J=\lfloor \nu_J/2\rfloor$ the first actual update costs at most $C_{p,J}s_0^{\nu_J-13-p}$ and the later ones form a summable series by the preceding inequality. At fixed $J$ all higher **fixed** orders also converge since the exponential beats each polynomial eventually. Thus first within each stage, and then across stages by the summable budgets and $d_J\to\infty$, the graphs converge in all fixed differentiability norms, retaining a positive strip. Flatness is preserved by convergence of each finite jet. Every fixed coefficient equation holds at all sufficiently late stage ends and passes to the final member by continuity of the bounded mixed inverse, the strip solves and Taylor's inequality on flat differences. After subtracting the model, applying the finite strip result at arbitrarily large weights gives decay of every derivative to every prescribed order: on dyadic bands scale to unit size, take sufficiently many local derivative estimates for embedding and allow the corresponding fixed powers of $t^{-1}$. Thus the conclusion is equality of one-sided smooth jets. This argument supplies no analyticity through the rim.

## 4. Unique real projected exterior graph and the remaining flat function

There is a direct way to identify the missing wall equation and to construct a stronger failing completion than a nonzero sequence. Retain the mixed solution just constructed, on the actual apparatus. Normalize by the positive gain or leave it in place. Put $\rho=1+\delta$, $x=\delta X$, and work at $\delta>0$ small with $X$ in a fixed short neighborhood of $-1$, so these are interior points of the mixed fluid. Set
$$
       F(\delta,X,\ell)=\delta^{-2}
              e^{-\mathrm i\ell}U_{\rm mix}(\delta X,(1+\delta)e_\ell),
       \qquad e_\ell=(\sin\ell,\cos\ell).                         \tag{LC1}
$$
The logarithmic mode controls and the flat remainder prove that this function is smooth up to $\delta=0$ and has the same jets as the analytic model after the same operation. More directly, the zeroth and first radial Taylor terms of the numerator vanish; Taylor's formula with integral remainder in $\delta$ along the displayed ray gives smooth division by $\delta^2$ with parameters $X,\ell$. Derivatives of a flat difference divided by $\delta^2$ are still flat. The leading order-two harmonic term gives
$$
              F(0,X,\ell)=c(1-X^2),\qquad c\in\mathbb R\setminus\{0\}.
                                                                    \tag{LC2}
$$
Indeed the leading angular polynomial is a real multiple of $S^2-X_0^2$ in (W1), whose chart agrees to first order with $\rho-1,x$. The factor $\sqrt\rho$ is one at the rim, and the helical character has been removed.

By (LC2) the derivative of $\Re F$ in $X$ is bounded away from zero with fixed sign on a sufficiently small neighborhood of $-1$, uniformly in $\ell,\delta$. The two endpoint values have opposite signs. Hence there is a unique smooth root
$$
                \Re F(\delta,X_*(\delta,\ell),\ell)=0,
                       \qquad X_*(0,\ell)=-1 .                   \tag{LC3}
$$
The local implicit functions glue by uniqueness around the entire circle. The corresponding root of the analytic model is $X_{\rm par}=-1-\delta/2$ from $x=-(\rho^2-1)/2$. Consequently $X_*-X_{\rm par}$ is flat at $\delta=0$: evaluate $\Re F$ at the model root and divide by the averaged $\partial_X\Re F$ between the two roots, a smooth denominator of fixed sign. At $\delta>0$ the root is jointly real analytic since the original Helmholtz solution is analytic at those interior points.

Any real exterior graph with the prescribed jets solving (Y12) must therefore be
$$
                  f_{\rm ext}(u)=-\delta X_*(\delta,\ell)
                                                                    \tag{LC4}
$$
throughout a sufficiently small outer collar. It is positive there and fits the parabolic jets. For fixed mixed data the remaining local equation is the vanishing of
$$
               \mathcal I(\delta,\ell)=
                          \Im F(\delta,X_*(\delta,\ell),\ell).      \tag{LC5}
$$
This is smooth and flat at $\delta=0$, real analytic at every positive $\delta$ in the collar. Its vanishing on an open subset there would propagate through that connected punctured collar. Vanishing of all its boundary jets does not give that open subset. The local phase $e^{-\mathrm i\ell}$ in (LC1) is solely for selecting a real graph from a proposed **complex zero**. It is not an admissible variable replacement of the constant phase in the original mirror-plane test (8).

For a failing completion take, on a smaller collar,
$$
        f_{\rm ext}(u)=-\delta X_*(\delta,\ell)
                         +e^{-1/\delta^2} h(\delta,\ell),
                        \qquad 1<h<2,                             \tag{LC6}
$$
with $h$ smooth up to $\delta=0$. The displacement of $X$ from the projected root is $-\delta^{-1}e^{-1/\delta^2}h$. Thus $\Re F$ is nonzero by the uniform derivative sign for **every** point of the collar. In fact $|U_{\rm mix}|$ at the proposed reflected graph is bounded below there by $c_0\delta e^{-1/\delta^2}$ for some $c_0>0$. This construction does not alter the mixed field: the unused lower face at $\rho>1$ is strictly above the plane, while the mixed domain there uses only $x<0$. Insert (LC6) by a smooth radial cutoff in a slightly larger collar. Since both it and the old outside model agree to all orders at the rim, the change can be made small in any fixed finite list of norms, keeping the positive gap, the fold, visibility and all remote attachment clearances.

One can avoid accidental local rigid symmetries while imposing (LC6). For instance vary $h$ in an open subset of the Fréchet space of smooth functions on a closed collar, with the strict bounds stated there. On every fixed open subpatch at positive $\delta$, gradients and values at finitely many points can be varied freely to first order by smooth bumps because the multiplier of $h$ is strictly positive. The tangency equations for a rigid field $V+\omega\times(x,y,z)$ at each point are linear in the six coefficients and polynomial in the graph jets. At six distinct horizontal points in any such patch their determinant is not the zero polynomial: prescribe horizontal tangents at three noncollinear projections to get $V_x=\omega_y=\omega_z=0$. At two more projections with distinct $z$ use normal $(1,1,0)$ to get $V_y=\omega_x=0$. At the last point use normal $(1,0,1)$ to get $V_z=0$. Thus nonzero determinant somewhere on the patch is open dense. Apply Baire to a countable patch basis; the same construction in the cutoff transition uses its nonzero multiplier there and the original protected completion elsewhere. This reasoning does not rely on a symmetry of the distinguished meridian. The rest of the apparatus can retain the choices of mirror-tree.md.

Finally, if the true complete far fields agreed, covariance and Rellich would imply $U_A(X)=U_A(MX)$ on the connected unbounded common fluid $E$. The whole visible plane outside the circle would have zero normal derivative there. The restriction to the mixed domain with the actual positive cap would be exactly $U_{\rm mix}$ by mixed uniqueness. At the reflected exterior graph in (LC6) the point is in $G_A$ on an exposed $B$ face adjacent to $E$, so this restriction would vanish there by the true $A$ wall condition and evenness. This contradicts (LC6). The single-real projection test (8) for any **fixed** phase follows by the separate argument: its vanishing on an open visible patch would give zero Cauchy data for that real projection of $U_A-U_A\circ M$. Real unique continuation through $E$ makes the complex difference a fixed phase times a real field. The incident waves cancel, so this difference is outgoing, has zero imaginary flux on a large sphere and vanishes by Rellich. This would imply the already excluded equality. None of these implications establishes that $U_{\rm mix}$ is the own field in the absence of matching.

## 5. The additional component of the actual filled-envelope difference

There is a separate obstruction for the small-ball, thin-tree realization. We describe it before the final tiny perturbations and give stability below. Use the notation of mirror-tree.md. The central solid $A_0$ is between $f(u)$ and $g(u)$ on $\rho<2$ with $g>|f|$. The lower height is positive on $\rho<a$ and $1<\rho<2$, negative on $a<\rho<1$. The two central zero circles are at $a,1$. Put $B_0=MA_0$ and call the unbounded exterior component of the pair $E_0$, with $E_0^\pm=E_0\cap\{\pm x>0\}$. The hidden component is $H_0=\{\rho<a,\ -f<x<f\}$. Use $A$ for the completed solid with the **negative** tree and $B=MA$ for the one with the positive tree. The tube thickness below will be denoted by $\epsilon$, unrelated to the radial distance $\delta$ of §4.

For the actual bodies let $O=\mathbb R^3\setminus\bar E$, $Q=O\cap G_A$, and $\Sigma=\partial E\cap\partial B\cap G_A$, as in the prompt. We use **open** components. In particular a circle of simultaneous contact does not connect two open domains. Before attachment, vertical intervals give
$$
 \begin{split}
     Q_0^-&=\{\rho<2,\ -g(u)<x<F(u)\},\\
     F(u)&=\begin{cases}
          \min(f(u),0),&\rho\le1,\\
          -f(u),&1<\rho<2 ,
          \end{cases}\\
     Q_0^+&=\{\rho<a,\ 0<x<f(u)\},\qquad
                  I=\{x=0,\ \rho<a\}.                             \tag{LC7}
 \end{split}
$$
Indeed for $\rho<a$ the gap between $A_0$ and $B_0$ is filled into the envelope. For $a<\rho<1$ the two intervals overlap, and the portion below $f$ in that envelope lies in $G_{A_0}$. For $\rho>1$ the gap reaches infinity so only the negative $B_0$ interval remains in $Q_0$. The open region $Q_0^-$ is connected, being the interval region between two continuous graphs of positive gap throughout the open disk; the fold itself gives no additional fiber. At $\rho=a,1$ the strict intervals below the endpoints have the same description.

There is one stem of $A$ from its lower wall in the overlap to the opposite wall $x=-g$ of $B_0$, then a connected thickened tree **outside** the old central envelope in $E_0^-$. The mirror stem of $B$ crosses $x=g$ from the interior of $A_0$ into $E_0^+$. There are no other contacts with that old envelope on the exterior parts of the tree. The rooted tree construction and the exterior path detours in mirror-tree.md §§2–3 show that
$$
       E\cap E_0^-=E_0^-\setminus\bar A,\qquad
       E\cap E_0^+=E_0^+\setminus\bar B .
$$
The hidden gap and the plane aperture are unchanged. Thus the following decomposition holds:
$$
 \begin{split}
      Q &= Q^{\rm cen}\ \dot\cup\ Q^{\rm sat},\\
      Q^{\rm cen}
        &=(Q_0^-\cap G_A)\ \cup\ I\ \cup\ Q_0^+,\\
      Q^{\rm sat}
        &=B\cap E_0^+\ \subset\ \{x>\eta\}
                          \quad\text{for some fixed }\eta>0.
 \end{split}                                                       \tag{LC8}
$$
To check interfaces, on the negative side all material added to the old exterior is material of $A$ itself, so none enters $Q$. The central negative region loses just the closed through-stem portion of $A$ joining its two boundary disks. At the negative cut through $\partial B_0$ the cut disk lies inside $A$ and the circle on its wall. Neither belongs to $G_A$. The rest of that exposed $B_0$ wall stays on $\partial E$. On the positive side outside the old central envelope, precisely the open reflected tree belongs to $Q$. The old face crossed there is $\partial A_0$, still the true own wall. Its cut disk and boundary circle are excluded from $G_A$. The remainder of the attaching stem on the inner side of that disk lies in $A_0$. No connecting passage to $I$ appears. Fixed positive separation of the entire added exterior tree from the mirror plane gives the stated $\eta$ for the fixed apparatus.

Both pieces in (LC8) are connected. In $Q_0^-$ the relative frontier of the through-stem is a connected open annulus, with the two edge circles on the excluded boundary faces. Perturb a compact path in the old negative region to meet that frontier transversely in finitely many points. Replace each deleted subarc by a compact path on the annulus joining its entry and exit, offset into the surviving region in a small collar. This connects the remaining negative region; the root and stem were kept away from $I$ and the positive hidden half. That half remains attached through $I$, which is interior in the union $Q^{\rm cen}$. The reflected exterior tree is connected by construction after its single transverse cut, and its only face against the old central solid is the cut disk. Hence $Q^{\rm sat}$ is a whole additional component of $Q$, not another bounded component of **common** fluid.

Up to the transverse exit circle $\mathcal C$ the boundary of $Q^{\rm sat}$ consists exactly of
$$
   D_{\rm cut}\subset\partial A\cap B,\qquad
   \Sigma^{\rm sat}=\partial B\cap E_0^+\subset\Sigma\cap\{x>0\}.
                                                                    \tag{LC9}
$$
The disk $D_{\rm cut}$ is the open portion of the old positive $A$ face under the stem, and $\Sigma^{\rm sat}$ is the whole outside wall of the cut tree, including its branch and ball faces. They are smooth and meet transversely on $\mathcal C$, so this component is a bounded Lipschitz domain. The rest of $\Sigma$ consists of the negative exposed $B$ faces on the central component; the crossing circles are not open interface pieces. In particular the mixed domain used in the construction, consisting of the negative own fluid plus the true positive hidden half through $I$, does not include $Q^{\rm sat}$. A pressure test using only negative exposed faces cannot be silently treated as the test on all of $\Sigma$.

## 6. A strict spectral gap for the cut tree

Fix the number, centers and radii of all balls and the finite embedded tree **before** sending the tube radius $\epsilon$ to zero. Let $D_j=B_{a_j}(Y_j)$ be the nonempty list of reflected open balls in $E_0^+$. They have disjoint closures and positive clearance from the old central solids. Choose
$$
                  k\max_j a_j<\pi .
$$
This is compatible with the sufficiently small fixed radius in focus.md. For the smooth thickening before the optional final generic perturbations put $V_\epsilon=Q^{\rm sat}$. Then
$$
               \lim_{\epsilon\downarrow0}\lambda_1^D(V_\epsilon)
                          = \min_j\frac{\pi^2}{a_j^2}>k^2 .         \tag{LC10}
$$
Only the first ordinary Dirichlet eigenvalue is needed. This is a three-dimensional volume statement, with no symmetry restriction.

In fact the inclusion and excess bounds of mirror-tree.md give
$$
       \bigcup_j D_j\ \subset\ V_\epsilon\ \subset\
          \left(\bigcup_j\overline D_j\right)
                   \cup\{X:\operatorname{dist}(X,K)<C\epsilon\},
$$
where $K$ is a fixed finite union of compact piecewise smooth curves including the cut end of the reflected tree. One may include the entire stem in $K$. The smoothing is outward, and all junction modifications are confined to the indicated neighborhoods. Every domain is contained in one fixed bounded ball $B_*$ for this limit. Domain monotonicity gives the upper bound. For a ball of radius $a$, the ground eigenvalue is $\pi^2/a^2$: for smooth compactly supported test functions apply the one-dimensional Dirichlet inequality to $r u(r,\omega)$ on $0<r<a$ and integrate in direction. The equality $\int |(ru)'|^2 dr=\int r^2|u'|^2 dr$ follows by integrating the cross term. Angular energy is nonnegative, and the smooth radial extension of $\sin(\pi r/a)/r$ gives equality in the Dirichlet space.

For the lower bound take a subsequence approaching the lower limit and normalized ground states $v_\epsilon$, extended by zero to $H^1_0(B_*)$. The upper bound gives a uniform energy bound. By weak compactness and the compact embedding into $L^2(B_*)$, a subsequence converges weakly in $H^1$ and strongly in $L^2$ to $v$ with $\|v\|_2=1$. Every compact subset outside $\bigcup_j\overline D_j\cup K$ misses the domains eventually. Since $K$ has zero volume, $v$ vanishes almost everywhere off the closed balls. For each ball take a smooth cutoff equal to one near it and disjoint from the other closed balls. The localized $H^1$ function is zero on the exterior side of its sphere, so the inside trace is also zero by the trace theorem across a smooth surface. Its restriction belongs to $H^1_0(D_j)$. Consequently
$$
 \liminf_{\epsilon\downarrow0}\lambda_1^D(V_\epsilon)\ge\int_{B_*}|\nabla v|^2
         \ge\sum_j\frac{\pi^2}{a_j^2}\int_{D_j}|v|^2
         \ge\min_j\frac{\pi^2}{a_j^2}.
$$
No thin-tube mode can carry a missing fraction of the normalized volume mass. This proof does not replace the original physical scatterers by point interactions.

For each fixed cloud choose $\epsilon$ small enough for both the local mixed approximation and a strict margin in (LC10), then **freeze** this positive radius. All subsequent smooth generic perturbations near the exit and satellites can be chosen sufficiently small to preserve the gap. Here is a justification also preserving the component description. At the fixed configuration, away from the transverse circle use the usual smooth normal charts on the two bounding walls. Near the circle take two smooth defining functions $F_1,F_2$ with independent gradients, one for each wall. For small normal deformations interpolate the defining functions smoothly in a parameter $t$ retaining these gradients' independence and preserving the signs on the respective sides. This can be done globally in small tubular neighborhoods by interpolating signed distance coordinates minus the graph heights of the changes. Solve
$$
        V_t\cdot\nabla F_i(t,X)=-\partial_t F_i(t,X)
$$
for both equations in the intersection neighborhood using their invertible Gram matrix, and for one equation in a single-face neighborhood. Use a subordinate partition with the single-face neighborhoods avoiding the other wall, and zero away from the moving sets. The compactly supported vector field is small in $C^1$ for small $C^2$ perturbations at this fixed configuration. Its flow maps each wall and its assigned side to the corresponding deformed wall and side. Disjoint compact parts retain clearances. This proves the stable cut and component picture locally and gives a map $\Phi$ of the cut domain with singular values of $D\Phi$ between $1-\eta$ and $1+\eta$, $\eta$ arbitrarily small. The Rayleigh quotient then gives
$$
       \lambda_1^D(\Phi V_\epsilon)
           \ge\frac{(1-\eta)^3}{(1+\eta)^5}
                         \lambda_1^D(V_\epsilon)>k^2
$$
for sufficiently small $\eta$. A uniform size of permitted perturbation as $\epsilon\to0$ is not needed. The infinite central controls and (LC6) are in a collar disjoint from this cut chamber and its bounding surfaces, so after the indicated choices they leave this gap unchanged. The displayed eigenvalue limit is used only in selecting the allowed radius and perturbation margin; one should not infer it for an arbitrary thick stem or a later change with no such size bound.

## 7. Consequences for the physical field and the complete pressure row

If the complete complex far fields of the two actual obstacles were equal, Rellich gives $U_A=U_B$ on $E$. On $\Sigma^{\rm sat}$, the true $B$ wall condition and approach from $E$ force $U_A=0$. This is an interior surface of $G_A$ off the crossing circle. On $D_{\rm cut}$ the actual $A$ wall already gives zero. Thus
$$
          U_A|_{Q^{\rm sat}}\in H^1_0(Q^{\rm sat}),
          \qquad (\Delta+k^2)U_A=0 \text{ there}.
$$
The energy regularity follows from interior regularity and ordinary boundary regularity of the smooth own wall, including near the crossing. Both open traces vanish and the circle has surface measure zero. The strict spectral gap forces this restriction to be identically zero by testing with its conjugate. Continuation on the connected own exterior would make $U_A$ identically zero there, contradicting the nonzero incident plane and outgoing correction. Thus **this thin, small-ball apparatus is excluded even independently of (LC5)**. This conclusion is stable under completions keeping the satellite component, its two types of boundary and the strict gap.

There is a direct pressure interpretation. In (LC8), any representation by the physical Dirichlet fields with a port at $I$ must also supply the homogeneous solution in the component $Q^{\rm sat}$ with no port. With the zero Dirichlet data required on its whole boundary, that solution is zero by (LC10), so its normal derivative on $\Sigma^{\rm sat}$ is identically zero. Denote the mixed central pressure transfer by $T_-$ on its actual negative exposed interfaces. The extended necessary transfer to **all** exposed $B$ pieces has an additional zero component:
$$
                 T_{\rm full}a=(T_-a,0).
$$
Let $Z$ be the actual exterior total of the filled envelope, with the prescribed plane, and $\beta=\partial_n Z$ on $\Sigma$, $n$ pointing from $Q$ into $E$. The boundary is smooth on each compact patch of $\Sigma^{\rm sat}$; the exterior wall condition there is Dirichlet. One cannot have $\beta$ identically zero on any nonempty open patch there. Otherwise extend $Z$ by zero across that smooth patch using its zero Cauchy data. The distributional equation has no surface source, so interior continuation and connectedness of $E$ imply $Z=0$ throughout $E$, impossible for a unit incident plane.

Choose any smooth nonnegative $\chi$ compactly supported in an open satellite patch, positive on a smaller open patch. Use the test $\psi=\chi\beta$ there and zero elsewhere with the sesquilinear $L^2$ pairing. Then
$$
         T_{\rm full}^*\psi=0,\qquad
         |\langle\beta,\psi\rangle|
                    =\int\chi|\beta|^2\,dS>0 .                   \tag{LC11}
$$
For the bilinear pairing use $\chi\bar\beta$ instead. Smoothness only on the test support is needed. Equivalently one can localize the target space to a compact smooth subpatch with an open interior, in which case the whole $L^2$ residual there equals the positive norm of $\beta$ independently of the port input. This is an explicit failure of the necessary whole-interface estimate (5) for all input budgets. It does not assert failure of the operator on the negative faces **alone**, nor does it establish a global full-surface trace regularity theorem at all edges.

The obstruction is specific to a component disconnected from the aperture and nonresonant by the proved strict gap. It cannot be exported to a body lacking this component, or one with a larger satellite cavity of different spectrum, solely from mixed edge smoothness. Equation (LC5) remains relevant to other geometries with a free exterior graph, but here even satisfying it would not remove (LC11).
