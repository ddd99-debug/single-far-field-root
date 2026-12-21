# A growing list of nonlinear blocks on the same material

## HD1. Multi-scale conclusion

Use the geometry, frame, true plane, full doublet and analytic signed start of HE. As in HW it can and will be chosen with the two leading pairs close, after fixed real nonsingular normalizations, to $(1,\cos\theta)$ in $C^3$. Thus in particular
$$
                  (\omega')^2-\omega\omega''\ge c>0,
              \qquad (\omega')^2+\omega^2\ge c>0.
                                                               \tag{HD.1}
$$
Only an open condition is needed. To obtain it, F3 in U2 gives the initial normalized exterior direction with convergence in each fixed angular order by the azimuthal expansion there. U2 uses $O(b)$ starting error in each prescribed finite angular norm and the low norms of the M3 corrections can be made small by decreasing $b$ before the selection. Include the needed fixed $C^3$ direction norm in the protected orders in N5 and U9, using their local extraction continuity. Finally use SN at sufficiently high fixed grade with that finite tolerance. The leading pairs then agree after the fixed sign conversion. The inequalities follow since $\omega=-\sin\theta$ for the limiting pair and a constant invertible real change multiplies $\omega$ by its nonzero determinant. We give an actual sequence of nonlinear corrections for **each** large final grade $M$. In this result we do not require exact preservation of the low prefix. We make its movement exponentially small at a rate which suffices for HT.

**Theorem HD.** Fix $3/4<\sigma<1$ and use even $M$. There exists a fixed $\beta<1$, $\beta>\sigma$, for which the following holds. Put
$$
             J=2\lceil M^\beta/2\rceil,\quad
             K=\lceil M^\sigma\log M\rceil,\quad
             \delta=M^{-\sigma}.
$$
For every sufficiently large $M$ start with the same fixed member and use a finite succession of real changes to both faces and exact retunings. One can realize all of (i)–(iv).

(i) The final actual readings $d_n$ and $e_n$ of (HE.1) vanish in every cosine mode through $K$ on both components for their respective lists of indices in $[J,M]$. Already at each completed step they vanish throughout the part of this block reached by then. The number of successive enlargements can tend to infinity with $M$.

(ii) For a fixed $c_0>0$ put $R=c_0\delta$. At $2\le n<J$ the change from the original physical readings satisfies
$$
          R^n\|\Delta d_n\|_{L^2}
                  + R^{n+4}\|\Delta e_n\|_{L^2}
                                 \le C e^{-c J}
                                                               \tag{HD.2}
$$
where the absent tests are omitted. This low estimate uses the full angular functions.

(iii) The sum of all real movements along this sequence, in each fixed smooth order, is at most $C_a e^{-c J}$. One can preserve the analytic positive margins and obtain a fixed angular strip in the real collar on both sides as in HQ3. In a signed disk of radius $R$ the analytic cubic bound holds with a fixed constant on that angular strip. The jets of the wall through $J+6$ do not change. The frame and spectral requirements and all physical conditions of HE hold.

(iv) The resulting $M,K,R$ meet
$$
                MR^2\to0,\qquad KR\to\infty .
$$
The error of (HD.2) is below the tolerance of (HT.3) with $S=K$ for large $M$. Thus any use of the criterion of HT with this tolerance still requires the **initial** readings below $J$. The construction makes no such claim about this initial prefix.

The enlargement of one block to the next will require changing the radius by a large fixed factor. This limits how small $\beta$ can be, even though it is strictly below one, and the constants of the initial member cannot be varied without checking the estimates. The result does not select a signed analytic start paying the remaining prefix.

## HD2. Scales and uniform hypotheses for one step

We prove HD in this chapter and the following chapters HI and HV. The key point in the linear estimate is that including the second low-order term on the right side of (HJ.1) can remove the log equation altogether under (HD.1). This permits detecting grades above $J$ without first making the much smaller contour of HW1. We will still need the actual logs as readings in the exterior. Use the algebraic formulas of HE2–HE3 and the strip bounds in the proof of HW3.

Take a step with upper limit $2J\le N\le M$ and radius $d$, in the range
$$
            \delta\le d\le M^{-\sigma+\epsilon_0}
                                                               \tag{HD.3}
$$
where $\epsilon_0>0$ is fixed sufficiently small in terms of $\sigma$. We may assume $\beta\ge(1+\sigma)/2$. Write $h$ for the available larger radius.

Use these assumptions, with all constants uniform. They will be verified inductively.

1. Use the chart of HQ3 on both arms. On a fixed collar in the physical arm variable the real graphs have fixed analytic angular width with the first few real derivatives, and differ from the initial signed member by at most $e^{-c_1 J}$ in, say, order eight on that strip. Away from the edge use the same small real smooth priors on fixed charts. The global doublet and frame, its three remote controls and its spectral and inverse neighborhoods remain the ones of HE. The actual fields in a fixed collar have uniform energy bounds after small angular translation. After straightening by the real signed graphs they differ from the corresponding initial fields by $C e^{-c_1 J}$ in these energies on a smaller fixed angular strip. One can decrease $c_1>0$ by a fixed factor here and below. These energy assertions follow by the inverse estimates and the shifted form argument of HS3, using the graph charts in a fixed collar and small real changes elsewhere. For the angle translation take a smooth cutoff strictly inside the original fixed collar. The original and perturbed operators are compared in the same real flattening variables with coefficients differing by the stated exponentially small amount for all such small complex shifts. On the real problem the transported frames solve the same fixed-moment normalization. In the exterior use the truncation sphere beyond the changes, as in HE2. The particular conjugations and flattenings of HS2 satisfy the same estimates. All real smooth orders fixed before $M$ are bounded.
2. The signed graph is analytic on a disk of radius at least $C_*h$ with the same fixed angular strip and a uniform cubic bound, where $C_*$ can be a sufficiently large fixed constant. On this disk with the constant radius factor reduced by two its difference from the initial signed member satisfies the same cubic bound times $e^{-c_1 J}$. Its jet through $J+6$ is unchanged throughout the circle. We use
$$
     d/h\le\lambda,\qquad \delta\le h\le M^{-\sigma+2\epsilon_0}.
                                                               \tag{HD.4}
$$
Here $\lambda$ can be chosen sufficiently small **independently** of $M,J,N$. It will be fixed after deriving the estimates.

We record consequences used for constants below. A fixed $\gamma>0$ depending only on $\sigma$ may be chosen so that
$$
 \begin{split}
       h\sqrt M\log M&\le M^{-\gamma},\qquad
       h K\log M/\sqrt J\le M^{-\gamma},\\
       K&=o(J),\qquad h^{-1}\le M.
 \end{split}                                                     \tag{HD.5}
$$
Indeed choose $\epsilon_0<\min((\sigma-1/2)/8,1/16)$ and use $J\ge M^{(1+\sigma)/2}$. The estimates will only be used for $c_1$ bounded below by a positive constant, which can be fixed in advance.

## HD3. Uniform graded estimates at the larger radius

We state the estimates with their details because an application of HE to the current domain without new uniform bounds would not justify the enlargement.

Straighten as in HS2 in either quadrant. Compress the working $h$ by a fixed factor if necessary. The chart coefficients, including Green and pressure factors and the analytic coordinate changes, have ordinary Taylor bounds $C^{j+1} h^{-j}$ in relative degree $j$. For (HS.5) the same bound holds after taking out the radial powers in that equation. All these statements are Cauchy estimates on the stated analytic disk. For the differential operator use the scaled form in radius divided by $h$, just as in (HT.5)–(HT.6), now in the conformal chart. In particular the second-order perturbation and its first scaled derivatives are uniformly small on $r\le h$. Through relative order $J$ all these coefficients agree with those of the original fixed member and satisfy $C^{j+1}$ without the factor $h^{-j}$. This follows from the unchanged physical jets, allowing for up to two differentiations in the coefficients. Coefficient differences on the scaled disk have the additional factor $C e^{-c_1 J}$, by the assumptions and the analytic formulas for the inverse chart.

**Uniform expansion.** For analytic cylinder inputs bounded on a fixed strip by $e^{C K}$ and grades $2\le n\le N$ the normalized products of (HS.18) on the scale $d$ have, in a fixed smaller strip,
$$
 \begin{split}
      \|A_{n,i}\|&\le C^{i+1} h^{-i} e^{C K}
                                 \quad(0\le i\le 2N),\\
      \|\mathcal E_{n,\psi}\|_{L^1}
                    &\le C^N e^{C K}(C d/h)^{2N}
 \end{split}                                                     \tag{HD.6}
$$
on every fixed compact positive $t$ interval used in the interpolation. Here and below one can take fixed polynomial factors in $M$ into $e^{C K}$. For the regular field coefficients of relative index $i$ after the leading two the bound is $C^{i+1}h^{-i}M^C$ with the same polynomial convention for logs as in (HS.19). For the **difference** of the regular-field coefficients from the original ones the latter bound has the additional factor $e^{-c_1 J}$ after decreasing $c_1$.

For a proof use the scaled recurrence with radius $h$. In the singular construction up to $n+2$ use the same free constants and divided log norm as in HS3. Use $\log r$ as the variable throughout, not $\log(r/h)$. For a shift of order $j\le J$ the gain $h^j$ before derivatives is included when bounding the scaled coefficients. Each of the at most $j$ angular derivatives costs at most $CM$ on a fixed strip divided over all $O(M)$ steps. One can use the sharper $C(1+n)$ in this first construction by dividing only over $n+2$. Thus the inverse estimates of (HS.8), with these gains and $h\sqrt M\le1$, give scaled bounds $C^{i+1}e^{CK}$ at every such relative index $i$, as long as the factorial ratios over all steps are included. 
 For a shift $j>J$ the individual cost is bounded by $C^j M^C\le C_2^j$ even without using any gain from the pencil inversion. Indeed one shift involves only a fixed number of derivatives and the same fixed analytic bound in scaled radius. Thus products of these extra factors also cost at most exponential in the total increment. Endpoint estimates are as in (HS.17), with at most a fixed polynomial in $M$ harmless.

Take the singular cutoff at a small fixed fraction of $h$, off the frame and retuning patches. The residual, energy of the regular subtraction and remote adjustments are all bounded by
$$
                        M^C C^{n+1} e^{CK} h^{-n}.               \tag{HD.7}
$$
Use the scaled coefficients just estimated in (HS.9), with the analytic operator tail from radius $h$ and the polynomial cost $h^{-C}$. Then use the uniform shifted inverse in assumption 1. Changing this cutoff leaves the true singular solution unchanged as in HW4. The proof of (HS.11) now gives $M^C C^{n+1}e^{C K} s^{-n}$ on $r\asymp s$ for $s$ up to a fixed small fraction of $h$. The nonleading log factors at smaller radii cost only a polynomial in $h^{-1}$ after combining $r^{-1/A}$ with the factor $(r/h)^i$, $i\ge1$.

On circles and lines with target increment $i$ use (HS.12) with Mellin cutoff at a smaller fixed fraction of $h$. The estimate at (HS.13), **after scaling out $h^{-i}$**, is now $M^C C^{n+i+1}e^{CK}$. To verify it the derivative cost in the recurrence is $C(1+n+i)$ by dividing the available angular strip over this many units. At a visited center of real part $x$ the step cost is at most
$$
         C^j h^j\,\frac{(1+n+i)^2}{1+|x|}\qquad(j\le J).
$$
 This is the weighted-pencil estimate in HS4 for the shifted lines, also valid uniformly at large imaginary argument as in that proof. Use $j\ge2$, $h^2(1+n+i)\le C$ and the same factorial ratios over distinct centers as in (HS.13). For $j>J$ use $C^j M^C\le C_2^j$ instead, with the gain from the terminal unshifted integral for shifts past the initial half-plane. The geometric factor for that tail is obtained by taking the Mellin cutoff at a sufficiently small fixed fraction of $h$. Any extra half power from a line, the final unshifted pencil and the powers of $h^{-1}$ from fixed derivatives cost only a fixed polynomial in $M$. This proves the estimate, and the same line shift and residues as in HS4 give the coefficients and remainder.

For the regular field alone use $n=0$ and no $e^{C K}$ cost. For its difference, subtract the two Mellin equations and iterate the same estimates. The initial annular bounds for the difference have the extra $e^{-c_1 J}$ by the real translated energy assumption and the annular equation, using the same small coefficient difference and its derivatives for the $H^2$ estimate as in (HS.11). In each subsequent term either the input has that small factor or one of the coefficient differences does. This includes the commutator on the cutoff annulus and the geometric tail, by the scaled Cauchy estimates of HD3. A fixed polynomial cost in $M$ covers the choice of position of the difference. Thus the asserted difference bound holds.

Taking the product as in HS5 proves (HD.6). In the coefficient estimate use the first singular construction through $i\le n$, since all regular corrections have finite energy. For $i>n$ absorb $C^n$ into $C^i$. In the error estimate sum omitted products on the stated compact interval by a geometric series when $\lambda$ is sufficiently small. Use (HS.15) with the new line bound for both factors and Cauchy–Schwarz for the product of errors.

## HD4. The actual pressure tests on the current member

Consider the normalized rows $d^{n-1}/n$ times the ordinary readings in the chamber, or times the exterior divided readings $e_n/\nu_n$, for the specified grades in $J\le n\le N$. Use the fixed sign and scalar normalizations of HW3. The formula for $\nu_n$ and the unit triangular transformations still hold because the local low jets used to derive them have not changed. If $\psi^0$ is a dual vector of norm one using the cosine frequencies through $K$, extend by zero to grades below $J$. Use HP2–HP3 or HE3 with normalization radius $d$ to obtain $\psi$ on the full appropriate list through $N$. With the angular $L^2$ strip norm of HW3 one has
$$
 \begin{split}
       \|\psi\|_{\ell^2\|\cdot\|_a}&\le C e^{K a},\\
       \|\psi-\psi^0\|_{\ell^2\|\cdot\|_a}
                  &\le C e^{K a} M^{-\gamma_1}
 \end{split}                                                     \tag{HD.8}
$$
on $0\le a\le a_0$ for some fixed $a_0,\gamma_1>0$. In addition the portion of $\psi$ at $n<J/2$ is bounded by $e^{-c_2 J}$ even on a fixed smaller strip.

Indeed repeat the symbolic calculation of (HW.2) for a descending step from $n$ to $l$, $\Delta=n-l$. Use the strip loss $c\Delta/((n+K)\log M)$ with a fixed sufficiently small $c$. At $\Delta\le J/2$ every chart coefficient involved is one of the original ones, since even for the log reading only $\Delta+4$ degrees are needed. Including normalization, the step costs
$$
               (C d (n+K)\log M/\sqrt n)^\Delta .
$$

For $\Delta>J/2$ the normalized bound is
$$
                            (C d/h)^\Delta .
$$
To check it, $n\ge J/2$ and $h(n+K)\log M/\sqrt n\le C$ by (HD.5). Use the proof of (HP.3) in scaled degrees, including $h^j$ for shifts of size $j\le J$ and the bound $C^j M^C\le C_2^j$ for any individual larger shift just as in HD3. This works for the regular and singular recurrences, analytic pressure factors and the cylinder pairing. The coordinate change to the physical ray uses a factor $1+O(h^2)$ after removing its linear term on the scaled disk. Powers up to $M+4$ are bounded there since $M h^2\le1$. Its log substitutions obey the same bounds by the divided polynomial norm. Thus coefficients from a change of parameter cost at most $C^{j+1} h^{-j}$ in ordinary degree, with the convention on logs of HD3. The symbol adjoint uses the remaining strip loss as in HP2, with derivative order at most $\Delta+4$ for the first transformation of the exterior rows. The extra four units here cost at most $C M^C$ besides an absolute constant by $h^{-1}\le M$ and are absorbed in $C^\Delta$. No log saving from HW2 is required at these larger shifts.

For a complete path from initial grade $p\ge J$, short steps may have $n<J/2$ later on. Their costs, up to $C^\Delta$ factors, are bounded by
$$
               M^{-\gamma\Delta}\max(1,J/n)^{\Delta/2}
$$
by (HD.5). The product of the last factors over all such steps is at most exponential in the **total** drop $D$, since for each step one may replace $\Delta\log\max(1,J/n)$ by the integral of $\log^+(J/x)$ on $(l,n)$.
 The intervals are disjoint, and the integral over the last $D$ units below $p$ is at most $D$ by $p\ge J$. As in HW3, the strip losses fit in a fixed strip and cost no more than $e^{C D}$ on the initial Fourier input in addition to $e^{K a}$. After counting all paths and summing in $\ell^2$, the part with a large step costs $e^{-c_2 J}$ on a fixed strip by taking $\lambda$ sufficiently small and using $K=o(J)$. The same holds for every path reaching an index below $J/2$. Paths with no large step and positive total drop cost at most $C M^{-2\gamma}e^{K a}$ since the first drop is at least two. This proves (HD.8).

For later use the same proof gives a crude upper bound $e^{C N}$ on a fixed strip if an input list includes **all** grades below $J$. Indeed then the integral estimate in the last argument can be replaced by the bound $J$ for the entire integral. This uses the same analyticity of the angular inputs. None of these transformations uses the infinite list of pressure tests on a fixed angular space.
