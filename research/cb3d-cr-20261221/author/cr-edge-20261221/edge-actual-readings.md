# Actual Fourier readings of the pressure, with a power of growing bandwidth

## HP1. Removing the triangular mixtures

Use HS, including all its physical assumptions and its choice of the base member before increasing the grade. The graph coordinate $s$ there is fixed in an open neighborhood of the rim for all the variations. Take the actual same-direction conormal on the **exposed** face, restricted from the chamber. Its sign is chosen so that the derivative into the chamber on the second straight ray has positive leading factor at $n=2$. This differs by at most a fixed sign from the outward convention. Multiply by the analytic conjugating factor and divide by the common physical unit factor in the scaled chart, normalized to one at the edge. Equivalently one may use the ordinary physical conormal after the same constant scale and sign normalization. The variants differ from the inward $S$ derivative of $W$ by a scalar analytic multiplier equal to one at zero. On the second ray let $s_2=T$.

Write $D_n(\theta)$ for $\epsilon_n$ times the pair of **ordinary log-free coefficients at the indicated power** $s_2^{n-1}$ in this pressure, taking the coefficient of $(\log s_2)^0$ when there are logs at that power. The entire expansion, including logs, is used in the calculation. Since $\partial_S(r^n\sin(n\phi))=\epsilon_n n s_2^{n-1}$ on that ray, $D_n$ has leading part $n y_n$. A change of pressure to the discrepancy against the given true exterior has the same derivative up to sign. The exterior is fixed. One can also take the physical scaled arm parameter $q$ instead of $s_2$, as shown at the end.

**Theorem HP.** For every $1/2<\sigma<1$ there is an $\varepsilon>0$ such that for all sufficiently large even $M$ the conclusion (HS.4) holds for the actual map
$$
     P\longmapsto
         \left(
             \frac{\delta^{n-1}}{n}\frac{\pi}{2}
                     \int\psi\cdot\dot D_n\,d\theta
         \right)_{2\le n\le M,\ n\ {\rm even},\ \psi},
             \qquad \delta=M^{-\sigma},
                                                               \tag{HP.1}
$$
where $\psi$ comprises all the orthonormal even real Fourier readings on both components through $\lfloor M^\varepsilon\rfloor$. There are no lower-grade readings outside these frequencies in the definition of (HP.1). Only a buried variation with the same three retuning controls and the dual frame is used.

This is a finite, growing set of real readings on a fixed room. The inverse is for the derivative. In particular it does not produce a uniform inverse for every angular frequency at a fixed grade.

## HP2. Analytic size of the triangular change

For any pair $V$ satisfying the homogeneous equation with the same zero sides near the rim, let $\mathcal C_{n,\psi}(V)$ use the local cylinder in HS1. For analytic $\psi$ the recursion gives
$$
    \mathcal C_{n,\psi}(V)
       =\frac{\pi}{2}\left(\int \psi\cdot D_n(V)\,d\theta
            +\sum_{\substack{2\le l<n\\ l\ {\rm even}}}
                        \int (T_{nl}\psi)\cdot D_l(V)\,d\theta\right).
                                                               \tag{HP.2}
$$
Here $T_{nl}$ acts on angular functions, not Fourier coefficients separately. The same identity applies to the derivative $Y_*$, since it solves the homogeneous equation and has zero traces in some neighborhood of zero. We give a quantitative construction of (HP.2) rather than inverting an unspecified triangular matrix.

Put $\Delta=n-l$ and fix a small $\xi>0$. Use a parameter $L\ge1$ for reciprocal strip width, independent of the log variable. The input angular norm in this step is supremum on a strip of half-width $a$, inside a fixed analytic strip of the signed graph. On a narrower strip of half-width
$$
                    a'=a-\frac{c_1\Delta}{L n^{1+\xi}}>0
$$
we have
$$
             \|T_{nl}\psi\|_{a'}
                   \le (C L n^{1/2+\xi})^\Delta\|\psi\|_a .
                                                               \tag{HP.3}
$$
The constant $c_1>0$ can be arbitrarily small and fixed, at the price of a larger $C$.

To prove this, form the regular expansion by prescribing all the even $D_l$ successively. At each even degree the new angular sine has nonzero derivative $l$ after the stated sign, so this is possible even with earlier logs. At odd degrees there is no kernel. For the contribution of the $l$th pressure take leading homogeneous angular term $\sin(l\phi)d(\theta)/l$, and all subsequent prescribed pressures zero. The singular expansion starts with $\sin(n\phi)\psi$. In extracting the constant pairing the total relative degree of the two corrections and of the analytic Green density is $\Delta$. The argument requires estimates on these two short expansions only.

Let $B=L n^{1+\xi}$ and take the regular input as a single Fourier monomial $d=e^{ik\theta}$ on a selected component, extracting the exponential throughout. After extraction replace $\partial_\theta$ by $\partial_\theta+ik$ on that expansion. The output symbol before integration by parts is polynomial in $k$, which may now be taken complex with $|k|\le B$. Each relative increase $j$ in (HS.5) has at most $j$ angular differentiations. In the scaled cylinder flux a term with an angular differentiation has a positive relative increase as well. Indeed the unscaled flux has one surface radius factor and the unscaled angular derivative has no transverse inverse radius. The meridian chart's angular derivatives even vanish to degree five. The pressure derivative at the second ray uses just the trace derivative times its analytic factor. Consequently the final degree in $k$ is at most $\Delta$.

Use the weighted pencil estimates of HS3 on each expansion, with the trace improvement used in (HS.17), and spend a fixed small multiple of $c_1/B$ per unit of relative increase in strip loss. A source shifted by $j$ costs at most $C^{j+1} B^2$ times the earlier weighted value, and the inverse at frequency $v$ costs $C/|v|$ for the value. The same bound holds for the endpoint derivative divided by $|v|$ by the sine-series estimate of HS4. All frequencies in this calculation satisfy $l\le |v|\le n$. The regular pressure normalization adds a homogeneous sine chosen so that its signed endpoint derivative cancels the previously computed value of the ordinary pressure coefficient. For the current forced term this has the same estimate by the divided derivative bound. Contributions from multiplication of older terms by the analytic pressure factor have at most $C^{j+1}$ cost at a shift of $j$, since the derivative frequency ratio is at most one there. This extra operation can have $j=1$ but does not use the factor $B^2/|v|$.

Along a path to relative degree $d\le\Delta$, at most $d/2$ shifts cost $C^{j+1} B^2/|v|$. The product of the ratios $n/|v|$ is bounded by $C^\Delta$. For a path descending from $n$ this follows as in HS3. For a path starting at $l$ and ascending one uses instead the bound $C^\Delta$: if $l\ge n/2$ all ratios are at most two, otherwise $n\le2\Delta$ and one uses the whole factorial product. Thus in both cases the bound $C^\Delta$ suffices.
 There are at most exponentially many paths in $\Delta$. The initial factor $1/l$ in the regular expansion pays for one derivative in the cylinder, up to $n/l\le1+\Delta$. If that derivative is angular it may cost $B/l$, which is also admissible since $B/l\le(1+\Delta) B/\sqrt n$ and it uses at least one degree of the cylinder coefficient. Radial logarithmic differentiation is bounded in the divided norm of HS3, and the constant term of a product of log polynomials uses only their ordinary constants. Cauchy's inequality bounds all fixed chart and flux coefficients by $C^{j+1}$ at relative order $j$. These estimates prove the symbol bound
$$
                        (C B/\sqrt n)^\Delta\|\psi\|_a
$$
on the intermediate strip of width $a-c_1\Delta/(2B)$ for $|k|\le B$. This also proves (HP.2) algebraically by taking the adjoint in the angular variable.

Explicitly, expand the symbol in $ik$. The $r$th coefficient has an additional factor $B^{-r}$ by Cauchy's estimate in $k$. Transfer the $r$ derivatives of the Fourier monomial onto that coefficient by integration by parts. The remaining strip loss $c_1\Delta/(2B)$ costs at most $r!(2B/(c_1\Delta))^r$ by Cauchy's inequality. Since $r\le\Delta$, the total additional cost is at most $C^\Delta$ including the sum over $r$. This proves (HP.3).

## HP3. Inversion in two angular norms

Normalize by $\delta^{n-1}/n$ as in (HP.1). A dual coefficient at index $n$ contributes to the lower index $l$ by
$$
                         \frac{l}{n}\,\delta^{n-l} T_{nl}.
$$
The strictly triangular part is nilpotent. In the finite inverse sum over descending paths, the total strip loss in (HP.3) is bounded by
$$
              \frac{c_1}{L}\sum_{i=2}^\infty i^{-1-\xi}
$$
since $\Delta/n^{1+\xi}\le\sum_{i=l+1}^n i^{-1-\xi}$ and these index intervals are disjoint on any path. Start from a small fixed strip for $L=1$ or its division by $L$ in general. Choose $c_1$ small so that a fixed fraction remains.

Take $K=\lfloor M^\varepsilon\rfloor$, $L=1+K$, and write $\psi^0_n$ for a real dual vector of Fourier tests as in (HP.1) with combined norm one. Let $\psi_n$ be the resulting inverse coefficients so the functional is exactly the sum of the scaled $\mathcal C_{n,\psi_n}$ on the derivative. With $\ell^2$ over indices and supremum on the remaining strip of width $c_2/L$, (HP.3) gives
$$
         \|\psi^0\|\le C\sqrt L,\qquad
         \|\psi-\psi^0\|\le C\sqrt L\,
                              (\delta L M^{1/2+\xi})^2 .       \tag{HP.4}
$$
Indeed the first estimate is a Fourier sum, and the second uses at most $2^d$ paths at total drop $d$, each costing at most $(C\delta L M^{1/2+\xi})^d$. The first drop has size two. Summing this scalar majorant over $d$ bounds the $\ell^2$ norm by the triangle inequality. We choose $\xi,\varepsilon>0$ so that $\xi+\varepsilon<\sigma-1/2$. Independently the same calculation with $L=1$ on a fixed initial strip gives $\|\psi\|\le C e^{C K}$ on a fixed smaller strip, by the initial Fourier bound. Both bounds concern the same inverse since the inversion is finite and algebraic.

## HP4. Polynomial angular losses

For use on the **real angle** in the contour argument of HS6 we give the necessary replacements for the factor $e^{C\Lambda}$ of HS. Let $L=1+K$ and let the analytic input at one grade instead have supremum $\Gamma_n$ in the strip of width $c_2/L$. The entire argument in HS3–HS5 gives
$$
       \|A_{n,i}\| \ \le\
         C^{i+1} L^{2i+C_3}(1+M)^{i/2} \Gamma_n
                                                               \tag{HP.5}
$$
on a smaller strip of width $c_3/L$, with $C_3$ fixed. The omitted remainder in (HS.18) is still bounded in $L^1$ by $\Gamma_n e^{-c M\log M}$ for sufficiently small positive $\varepsilon$.
Here are details. At each step of (HS.8) the angular cost gains at most $L^2$ by Cauchy's estimate with the narrower strip. This contributes $L^i$ over a total shift $i$ and applies as well in (HS.17). A bounded number of fixed extra derivatives costs $L^{C_4}$ with fixed $C_4$. Leave the radii $h_n,h$ unchanged. In (HS.9) and (HS.11) this gives $L^{n+C_5} \Gamma_n$ in place of $e^{C\Lambda}$ after increasing a fixed constant $C_5$, since the finite cutoff uses $i\le n+2$. This includes the fixed derivatives in the regular energy, angular translation and annulus estimates. In (HS.14) each visited pencil now costs the additional $L^2$, so that at index $i$ the total in (HS.16) is at most $L^{n+i+C_6} \Gamma_n$. Use it only for $i>n$ and use (HS.17) through $n$. This proves (HP.5) after the product with the fixed $W$. In the order $2M$ remainders the extra power is at most $L^{4M+C_7} \Gamma_n$ and in the finite products it is bounded termwise as in (HP.5). It is paid by $(\delta\sqrt M)^{2M}$ when $2\varepsilon<\sigma-1/2$. This proves the stated remainder bound. Throughout the proof a translated shift is taken only on a smaller input strip, so no extension of narrow-strip data to a fixed strip was assumed for (HP.5).

For fixed $I$, $i\le I,\ i\le n$, the sharper (HS.21) now has right side
$$
                       C_I L^{C_I}(1+n)^{\lfloor i/4\rfloor} \Gamma_n .
$$
For (HS.22) retain the same first term and replace the input factor in the second term by $L^{C_I} \Gamma_n$. Indeed the maximal terms at four and eight still have no angular derivative on the data. Only finitely many differentiations are used at the other terms. The powers in these estimates are fixed before choosing $\varepsilon$.

## HP5. The real measurement estimate

Run HS6 with $\psi$ from (HP.4). Put $\gamma=2\sigma-1$ and fix $\xi=\gamma/8$. Choose $I$ with $\gamma I/4>60$. All constants and polynomial powers through this fixed order can be fixed before taking $\varepsilon$ small. On the $I+4$ turns, in real $\theta$, (HP.5) bounds the discarded tail by $M^{-30}$ for sufficiently small $\varepsilon$, since $L^2\delta\sqrt M\le C M^{-\gamma/4}$ and $\|\Gamma\|_{\ell^2}\le C\sqrt L$ by (HP.4).

If the contour lower bound fails, (HS.24) follows unchanged. Equations (HS.25)–(HS.28) then hold with $E_K$ replaced by $C_I L^{C_I}$ after increasing the fixed exponent. The reason is that these are finite norm inequalities for linear differential expressions, using the improved estimates just proved at orders four and eight. Their derivations never applied a Fourier truncation to the products or the low-order relations. Thus for $n\ge8$ they give
$$
                 \|\omega'\psi_n\|_{\ell^2_n L^2_\theta}
                             \le C_I M^{-\gamma}L^{C_I}.
$$
Replace $\psi_n$ here by $\psi_n^0$. By (HP.4) this adds at most $C L^{5/2} M^{-\gamma+2\xi}$. The Fourier concentration estimate of HS6 for $\omega'$ costs at most an additional fixed power of $L$. Choose $\varepsilon$ small enough so that the resulting total tends to zero. For $n=2,4,6$ the $H^4$ bound needed for interpolation costs at most $C L^{5}$ from (HP.4) and Cauchy. With $\varepsilon$ sufficiently small, this again proves that the parallel term tends to zero in $H^2$. Apply (HS.29) to the other term. Finally (HP.4) gives vanishing of the low $\psi_n^0$ too. This contradicts their combined normalization with the higher tests.

For the remaining transfer and profile interpolation of HS7 use the **second**, fixed-strip, bound in HP3. Every input estimate in HS3–HS5 used only its analytic norm on the initial strip, so the finite expression there has upper bound $C^M e^{C K}$ on a fixed smaller strip and the fixed larger rectangle in $\log t$. This is at most $C_8^M$. Use the actual remainder estimate in HP4 on the real support. Thus the same transpose argument and right inverse apply to (HP.1).

If using $q$ instead of $s_2$, substitute $s_2=q f(q,\theta)$ where $f(0,\theta)=1$ and $f=1+O(q^3)$ analytically. A trace coefficient of degree $a-1$ with log degree $j$ carries the factor $f^{a-1}(\log f)^j$ in contributing to the ordinary physical coefficient. At relative index $r\ge1$ its Taylor coefficient, including the $1/j!$ convention for the logs, has size at most
$$
                         C^{r+1}(1+a)^{r/3}.
$$
To see this use the circle of radius $c(1+a)^{-1/3}$, on which $f^{a-1}$ and the log factors are uniformly bounded. The same estimate holds on a fixed smaller angular strip. In the regular prescription of HP2 these optional shifts thus cost at most $(C B/\sqrt n)^r$ and have no test derivatives. Their inclusion does not change (HP.3). This proves the physical-parameter version as well.

For a fixed $M$ the retuned chart and the selected measurements are differentiable near zero in the finite profile parameters. This follows from the bordered system and the ordinary finite expansions, or by (HS.2), (HP.2) and the local constant pairing on unchanged charts. A nonsingular minor of (HP.1) therefore gives a genuine open set of nearby readings at fixed $M$. The radius of this last nonlinear set is not asserted uniform here. In particular neither this finite rank statement nor the growing bandwidth provides the exact disappearance of a discrepancy on an open face.
