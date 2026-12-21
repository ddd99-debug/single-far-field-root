# Higher rows, transverse equations and their scalar compatibility tests

## L1. The relevant face coefficients

Use the finite physical leading expression $\mathcal A_n$ of K3. For solving the principal system only, make the replacement
$$
                     c_Q\ \mapsto\ c_E=c,\qquad d_Q\ \mapsto\ 0
                                                                    \tag{L.1}
$$
in its coefficient data, recomputing all polynomials from the free data. All other true free data can be retained. We call the resulting linear map the principal system. On a matched configuration it gives the same result. More generally the replacement costs a finite differential expression bounded by the low discrepancies and their derivatives times the controls and their derivatives, with polynomially bounded coefficients on bounded sets by K4. This is a quadratic error when applying the system to solve for corrections, as in H5. The use of (L.1) never changes the fields in an actual residual evaluation.

Fix even $m\ge 6$ and use the **positive** quadrant $(p,q)=(u,a)$ for the following calculation, even when considering a test of an order absent from the symmetric exterior. Use the regular exterior polynomial through degree seven and the singular test starting at degree $-m$. Both walls have the same graph in this quadrant. The test has exchange parity
$$
                              \tau_m=(-1)^{m/2+1}.
$$
Define $M_j(V)$ by pairing against $\psi$, using the coefficient of relative order $j$ in the product of increasing derivatives on $q=h(p)$ times the conormal graph factor, integrated against $V$ on the circle. The leading power of the product is $s^{-m}$, so the moment for $M_j$ is of index $m-j$. Here we use $j=0,2,3,5$, for which no logarithm enters. As in J5 the test may be constructed by homogeneous Laurent polynomials through relative degree three. At degree four a log is allowed. The relative fifth source uses only the coefficients up to relative order three by the equation and by the cubic start of the wall, hence it contains no log. At this odd correction order there is no angular resonance. When $m\ge8$ the Laurent inversion of J5 still applies at relative order five. A degree-four correction of the test cannot contribute to the relative fifth product because the first regular correction is zero, and shifting from a straight ray starts at relative degree two. For the same reason the regular sixth free harmonic has no effect on $M_5$. The case $m=6$ at order five was used in J6.

In the chamber take the formal negated $p$ reflection of these test coefficients through relative order three and for the order-five term. This choice obeys the chamber equations and traces at those orders. At relative order four use the chamber angular recursion with possible logarithms, preserving exchange parity $\tau_m$ in the chamber at that relative order. This is possible because the operator and graph corrections of even relative order through four are symmetric under exchange and those of odd relative order through three are antisymmetric. In particular the quartic wall coefficients are opposite. For the regular field use H3 and (L.1), with negated reflection through the relevant terms. It need not have the same sixth coefficient as the exterior, since the separate harmonic does not enter these four products.

Consequently the individual **face** contributions to $(m\pi/2)\dot y_m$ for $l=m-j$ are
$$
 \begin{split}
     E &: \quad 2M_j(P_l-U_l) \qquad (m=2\bmod4),\\
     Q &: \quad -(-1)^j M_j(P_l+U_l)-\tau_m M_j(P_l-U_l).
 \end{split}                                                       \tag{L.2}
$$
Indeed the product on $I$ is the positive quadrant product at $-s$ and the one on $\Sigma$ uses exchange parity, as in J6. In addition the relative-four product on the two chamber sides has ratio $\tau_m$, even including its possible log terms, since the regular polynomial through relative order four has the parity in H3 at $d=0$. The relative-one products vanish.

Two cylinder observations will be useful. When the only lower free changes occur at degree $m-2$, their contribution to the inner pairing at grade $m$ is zero. The leading degree $m-2$ harmonic has parity $-\tau_m$, and its degree $m$ particular term determined by the order-two relative correction has that same opposite parity. The order-two test correction has parity $\tau_m$, so the cross integrals at total degree zero vanish. Changing the angular endpoints by $O(r^2)$ in the product of the two straight Dirichlet harmonics costs $o(1)$ after multiplication by $r^{-2}$. This uses the zero free convention at the current grade, and holds also for a chamber in which the lower harmonic is not symmetric. Second, when $m=0\bmod4$, changing the single signed jet $h_{m-1}$ directly has no such inner contribution to $\dot y_m^Q$. Its two graph variations in the chamber are identical, so the induced degree-$m$ trace corrections to the leading regular term are symmetric. A symmetric cosine solves this trace change with zero free sine. It pairs to zero against the antisymmetric leading test. The arm cutoff correction in K3 also vanishes for this jet. Higher jets have no direct inner effect at grade $m$. Thus these observations cover all the inner terms of the new directions used in L3–L4 below, while general earlier controls acting on higher grades must still use K3 in full.

## L2. A universal third-derivative term

Put $\omega=\Im(\bar c c')$ and write $M_j^\perp(V)=\Im(\bar c M_j(V))$. The following identities hold, with $m$ implicit in $M_j$:
$$
 \begin{split}
  M_0(V)&=2m c V,\\
  M_2(V)&=\frac{m}{2(m-1)}L_0(cV)-\frac m6 V L_0c,\\
  M_3(V)&=-\sqrt2\,M_2(V)+\kappa_m cV,\\
  M_2^\perp(V)&=\frac m{m-1}
            (\omega V'-\gamma_m\omega' V),\qquad \gamma_m=(m-4)/6 .
 \end{split}                                                       \tag{L.3}
$$
The constant $\kappa_m$ is real, smooth in $b^2$. The needed part of $M_5$ for $m\ge8$ is
$$
 M_5^\perp(V)
     =2^{-5/2}a_m[4\omega V'''+(6+b_m/a_m)\omega' V'']
                              +\alpha V'+\beta V ,
 \qquad
 a_m=-\frac{m}{(m-3)(m-1)},\quad b_m=\frac{2m}{3(m-1)} .             \tag{L.4}
$$
Here $\alpha,\beta$ are smooth, $\alpha$ odd and $\beta$ even. All unshown terms are fixed by the finite product rule in K3. Crucially
$$
                      4\gamma_m+6+b_m/a_m=16/3.                   \tag{L.5}
$$

The first two formulas are the leading product and the order-two computation of P3 or J5, using the sine normalization. The projection uses $\Im(\bar c c'')=\omega'$. To verify the higher constants, temporarily write $P=p/\sqrt2$, $Q=q/\sqrt2$ as in J6, with $\varphi=\arg(P+iQ)$. In these coordinates give the two leading harmonics coefficient one and use $P$ as the face parameter. The coefficient at relative order $j$ so computed must be multiplied by $2^{-j/2}$, by homogeneity including the two derivatives. The lower angular operator is now $2b^2+2(1+P+Q)^{-2}(\partial_\theta^2+1/4)$. Denote a highest angular derivative pair by $D=\partial_\theta^2$ in this calculation only.

For the regular field the coefficients of $D$ in the increasing derivative at relative orders two and three are $-1/3$ and $2/3$. The first follows from (G.7), the second by solving the degree-five equation with highest angular source $8(P^2Q+PQ^2)$ and zero ray values, giving $2(P^4Q+PQ^4)/3$. For the singular test the corresponding coefficients are $m/(2(m-1))$ and $-m/(m-1)$. Here are the details including the next iteration of the same calculation. The order-two relative term for $D$ is the sine harmonic of angular frequency $m$ times radial power $2-m$ divided by $2(m-1)$. At relative order three, omit the common radial power and use the angular functions
$$
 \begin{split}
   B_+ &=\sin((m+1)\varphi)-\cos((m+1)\varphi),\\
   B_- &=\sin((m-1)\varphi)+\cos((m-1)\varphi),\\
   B_3 &=\cos((m-3)\varphi)-\sin((m-3)\varphi).
 \end{split}
$$
The coefficients are
$$
       -1/[4(m-1)],\qquad -1/[2(m-2)],\qquad m/[4(m-2)(m-1)] .
$$
Indeed the source is $4(\cos\varphi+\sin\varphi)\sin(m\varphi)$, the first two terms use the divisors $(m-3)^2-(m\pm1)^2$, and the last term kills the ray traces. Differentiating at zero gives the asserted order-three coefficient. This proves the third formula of (L.3), since the angular derivative terms at this order have the common ratio $-2$ before the $2^{-j/2}$ conversion. All remaining terms there are real scalar multiples of the product of undifferentiated data.

At relative order five the $D^2$ source is $-2$ times the just computed order-three term plus $4(\cos\varphi+\sin\varphi)$ times the order-two term. Thus the three coefficients after dividing by the new angular divisors are
$$
     E_+=-\frac1{8(m-2)(m-1)},\qquad
     E_-=-\frac{2m-3}{8(m-3)(m-2)(m-1)},\qquad
     E_3=\frac m{8(m-4)(m-2)(m-1)} .
$$
Add $(E_+-E_--E_3)(\cos((m-5)\varphi)+\sin((m-5)\varphi))$ for the two ray values. Differentiation at zero gives
$$
        2(m-2)E_++4E_--2(m-4)E_3=-m/[2(m-3)(m-1)].
$$
This is multiplied by the regular leading derivative coefficient two, giving $a_m$. The two order-two times order-three products give $b_m$. There are no wall corrections to the highest angular terms at these orders. Every geometry substitution costs at least two relative degrees and no angular differentiation, and the graph is rotational through the relevant jets. For example a fifth-order term with four angular derivatives already uses two operator insertions of relative orders two and three. A term using four derivatives on the regular factor alone supplies no derivative on the control $V$. Hence the terms of total angular order four in the adjoint product are $a_m(cV)^{(4)}+b_m(Vc'')''$ and a multiple of $V c^{(4)}$, before scaling. Of the lower terms the only ones with $V''$ are parallel to $c$. This proves (L.4) and (L.5).

## L3. Scalar tests for the higher equations

The functions $c$ are even, with $|c|$ and $|\omega/\sin\theta|$ bounded away from zero as in W2. For $\gamma>0$ write
$$
                 \mathcal L_\gamma V=\omega V'-\gamma\omega'V .
$$
If $\gamma$ is not an even integer, use the scalar functional $\ell_\gamma$ of (C.2), with this exponent. The proof of C2 applies verbatim. The even solution is unique if the scalar vanishes.

If $\gamma$ is a positive even integer there are instead two endpoint tests. In the notation of (C.4) require the coefficient of $x^\gamma$ in the even Taylor expansion of $B$ to vanish at each endpoint. Indeed the integral for the local primitive has a logarithm precisely from that coefficient. If it vanishes, the same (C.4) with this summand omitted gives a regular solution near each end for $q>\gamma$. One may add any multiple of $|\omega|^\gamma$ there. This homogeneous term is smooth and even in the present case. On $(0,\pi)$ choose the primitive with $V(\pi/2)=0$, matching the two regular endpoint solutions by addition of the appropriate homogeneous multiples. Reflection gives a regular even periodic solution. This fixes a linear bounded choice with the same finite derivative and strip estimates as in J8. One can also compute the two constants by matching at fixed interior points, where the homogeneous solutions are bounded away from zero.

Composition of these tests with $M_5^\perp(D)$ gives independent real scalar directions in $D$ for every $m\ge8$. In the nonresonant case of one scalar, integrate by parts on smooth functions supported compactly in $(0,\pi)$. With $x=\theta$ near zero and $\omega=w x+O(x^3)$, $w\ne0$, the resulting density is
$$
  2^{-5/2} a_m |w|^{-\gamma_m}
      (\gamma_m+1)(\gamma_m+2)
               (4\gamma_m+6+b_m/a_m)x^{-3-\gamma_m}
                             +O(x^{-1-\gamma_m}) .                \tag{L.6}
$$
The coefficient follows by transferring the derivatives in (L.4) to the weights. The lower terms have the lower order indicated since $\alpha$ is odd. This is nonzero by (L.5). In the resonant case the coefficient of the freely prescribed $x^{\gamma_m+2}$ term of even $D$ in the endpoint test is a nonzero factor times
$$
          (\gamma_m+2)(\gamma_m+1)(4\gamma_m+6+b_m/a_m).
$$
This follows by applying (L.4) to $x^{\gamma_m+2}$ near the endpoint. At the right endpoint the possible sign reversal does not affect nonvanishing. Values of those jets can be assigned independently at the two endpoints.

For $m=0\bmod4$, let $k=m-2$ and $\lambda=k/6$. We can impose **in addition**
$$
                          \ell_\lambda(M_2^{k,\perp}(D))=0,         \tag{L.7}
$$
where a superscript $k$ means use order $k$ instead of $m$ in (L.3). In fact $\lambda$ is not an even integer. On compactly supported $D$ the left side is
$$
      \frac{k}{k-1}(\lambda-\gamma_k)
              \int_0^\pi D\,\frac{\omega'}{\omega}|\omega|^{-\lambda}
                                                       \,d\theta  \tag{L.8}
$$
by integration by parts. Its nonzero leading singular power $x^{-1-\lambda}$ is different from (L.6). This proves independence for one scalar, and in the resonant case it is independent of the endpoint tests since a compact interior function changes neither of them. The resulting finite-dimensional choices can always be made in the space of real even trigonometric polynomials. Approximate the finitely many smooth functions giving an invertible matrix in high enough angular norms. All the tests are continuous in such fixed norms by the Taylor-subtraction argument of C2, including for nearby $\omega$. In particular the chosen matrices remain invertible on a neighborhood of any given admissible $c$. For a uniform family with $c$ sufficiently close to $1+i\cos\theta$ in the relevant finite norms the same choices work. The finite-part test at exponent $\lambda$ here has deliberately been imposed without multiplication by $b^2$.

## L4. Adding a grade divisible by four

Let $m=8,12,\ldots$, $k=m-2$, and suppose the principal equations through $k$, including $T_{m+2}$, have been solved for a desired infinitesimal correction. Compute their response on $D_m$ by K3 in full. We describe adjustments leaving those earlier answers unchanged and solving for any required extra response on $D_m$. In the formulas set all unlisted directions to zero, taking superposition with earlier directions if some indices coincide. Use
$$
 \begin{array}{c|rrrr}
          j&m-5&m-4&m-2&m\\ \hline
         P_j&D&D/\sqrt2&Y/2-\kappa_k D/(4k)&0\\
         U_j&0&0&Y&X .
 \end{array}                                                       \tag{L.9}
$$
Here $D$ satisfies (L.7). At grades below $m-4$ only the index $m-5$ could enter, but it exceeds the last such even field degree. The grade $m-4$ is unchanged by the missing relative first term and by cancellation of $P_{m-4}$ on its two sides. The exterior rows through the one involving $y_{m-6}^E$ do not change either. At $k$ the relative third, second and zeroth terms of (L.2)–(L.3) show
$$
       \dot R_k=0,\qquad
       \frac{k\pi}{2}\dot y_k^E=
                    -\sqrt2 M_2^k(D)+\kappa_k cD-2k cY .          \tag{L.10}
$$
Indeed the difference response multiplied by $k\pi/2$ is
$$
     2M_3^k(D)+4M_2^k(D/\sqrt2)
                  +4M_0^k(Y/2-\kappa_kD/(4k))-2M_0^k(Y)=0 .
$$
There is no inner change at this grade. Equation (L.7) is exactly the transverse condition for compensating $\beta_k\dot y_k^E$ in $T_{m+2}$ by (K.3) using jets $h_{m-1},h_{m+1}$. Indeed
$$
        \Im(\bar c\Lambda_k(f;c))=\mathcal L_{k/6}f/(k+3).
$$
Solve for $f$ by C2, and for the real $g$ by projection onto $c$ and division by $2|c|^2$. These two compensating jet changes are bounded by a fixed multiple of $b^2$ times the size of (L.10) with a finite angular loss. They preserve the earlier exterior rows.

At grade $m$ the cylinder observations of L1 show that neither the common lower free change at $k$ nor the jet compensation contributes to the current inner term. The relative-four product on the two chamber sides is antisymmetric, so $P_{m-4}$ cancels even at that order. The resulting extra response is
$$
                 \frac{m\pi}{2}\dot D_m
                      =2M_5(D)-2M_2(Y)-2M_0(X).                  \tag{L.11}
$$
For any desired right side choose $D$ by the one or two scalar tests of L3 to make the transverse equation solvable, imposing (L.7) simultaneously. Solve for $Y$ by L3 and (L.3), then for $X$ by real projection. Use these results also in (L.10) and the compensating jet equations. This supplies all new rows without an inverse power of $b$.

## L5. Adding a grade equal to two modulo four

Let $m=10,14,\ldots$. After solving the preceding grades take the additional directions
$$
 \begin{array}{c|rrrr}
          j&m-5&m-3&m-2&m\\ \hline
         P_j&0&V&Y&X\\
         U_j&D&0&0&0 .
 \end{array}                                                       \tag{L.12}
$$
All earlier rows are unchanged. At $m-4$ the only possible term has relative order one. At $m-2$ the term at relative order three cancels for $U_{m-5}$, the order one is absent, and $P_{m-2}$ cancels by antisymmetry. The earlier exterior rows use only data through $m-4$. By (L.2) the additional response is
$$
                  \frac{m\pi}{2}\dot R_m
                =4M_0(X)+4M_2(Y)+2M_3(V)-4M_5(D).                \tag{L.13}
$$
First take $V=0$ and solve for $D,Y,X$ by the $M_5$ tests in L3, the transport and real projection. On adding a free $V$, change $Y$ by $V/\sqrt2$ and $X$ by $-\kappa_m V/(4m)$. This leaves (L.13) unchanged and changes the individual exterior response by
$$
              \frac{m\pi}{2}\Delta\dot y_m^E
                              =-\sqrt2 M_2(V)+\kappa_m cV .        \tag{L.14}
$$
For fixed $b>0$, use (K.2) and (L.8) with $k=m$ to choose this $V$ as a scalar times a fixed polynomial supplying the compatibility of the desired $T_{m+4}$ response. Then take the two direct jet changes of (K.3), now at orders $m+1,m+3$, to obtain that response. The prescribed lower grades and (L.13) are unaffected. This solves the new grade. The direct use of (L.14) costs an inverse power of $b^2$. For the uniform small-$b$ starting theorem below only $m=10$ needs a different construction, supplied in the next chapter.

## L6. Quantitative use of the principal solve

At each fixed final grade $n$, use J8 for the rows through six under (L.1), then L4 or L5 for each successive grade. At every step all effects of the earlier controls on the new rows are computed by K3. The special tables only prescribe how to add the missing responses, and do not discard the earlier effects. These tables and their compensating jets give a linear right inverse of the principal system. All orders in this assertion are finite, and for now the constants may depend on $b>0$. It is sufficient that the low data lie in the pivot neighborhoods of J and that the transport tests chosen in L3 remain invertible.

The angular estimates used in J8 continue to hold. For input trigonometric polynomials of bandwidth $N$, bounded in low norms as required for the Wronskian and scalar pivots, with all other required fixed norms bounded by powers of $N$, the answer has norm at most $C N^L$ times the size of the prescribed trigonometric residuals on a strip of width $a/N$. This follows successively from J8, the real scalar inverses, the endpoint and primitive formulas of L3 and fixed finite differential operations. For clarity, finite-data factors in the latter may cost powers of $N$, while nonvanishing divisions by $|c|^2$ and the signed endpoint factors of $\omega$ use the uniform closeness in $C^2$ and the holomorphic trigonometric estimate of W2. High derivatives needed for finite-part tests cost only fixed powers by Cauchy estimates. The input residual size may be measured on the real axis, since extending a bandwidth $N$ residual costs a bounded factor on the indicated strip. Truncating functions individually rather than preserving products is justified exactly as in J8 by using the exact low derivatives of the truncated data and estimating the differences by tails. For the scalar tests depending on derivatives of $c$ of high but fixed order, we will keep closeness in that order to the chosen reference in each application. These estimates concern right inverses of the finite principal expressions. An actual solution with the physical fields also requires controlling (K.5), the true high frequencies and the nonlinear errors.
