# Two square high-mode blocks and the six-support exclusion

HM author extension. We use rings.md, ring-projection.md, ring-five.md and ring-five-regularity.md. The conclusion is that **six or fewer** distinct concentric interior support circles with arbitrary complex $J$-even distributions cannot produce a legal distinct mirror pair of rings.md §1. Both circles $a,b$ must be the indicated transverse graph crossings with finite nonzero slopes. No angular regularity of the density is assumed. This argument also gives a necessary tie of decay rates for any number of supports when some density has finite positive exponential root at a tested right-angle rim.

## 1. Orders at the two circles

Pad with zero densities to six distinct supports if necessary. Let $l_a,l_b$ be the least orders of nonzero plane radial derivatives of the **complex** field at the respective rims, so both are at least two. If $l_a+l_b\ge6$, select six initial zero rows in two groups at $a,b$. Their complex source matrix has the inverse estimate of rings.md §3 with these possibly unequal group sizes. Indeed the same extracted powers, the Vandermonde minors of the chosen sizes and the strictly ordered ratios $ab/c_j^2$ give the unique dominant allocation. Every density then has factorial Fourier bounds by the actual plane rows. The compact-cut conclusion of rings.md §4 applies.

If $l_a+l_b=5$, one rim has order three and the other two. The latter is right-angle, and at that rim the two real second rows are independent by (E1), since a cancellation would require order at least six there in addition to the other zero rows. Thus the $J$-even argument proving (B1) applies. Use the five common zero rows and one prescribed second row at this rim. The proof of (B3) in ring-five.md §2 is unchanged with six columns in two groups of three, scaling with $ab/c_4^2<\Lambda<ab/c_3^2$. The extra prescribed zero row has no effect under radial multiplication of the modal functions. The designated second row still has unchanged input under this multiplication. The resulting scalar transfer has the same constant leading derivative and analytic integral remainders as in (B3)–(B4). Hence ring-five-regularity.md and the growth proof of ring-five.md §5 give the same contradiction. No compatibility equation at an order-three rim is needed.

It remains to treat $l_a=l_b=2$. Here the two real second rows are independent at **each** rim by (E1), since cancellation at that rim alone would already require a total of at least eight. Equations (B1) apply separately at the two rims.

## 2. One free scalar at each end

Use $t=i\phi$ as in ring-five.md. Take any
$$
                ab/c_4^2<\Lambda<ab/c_3^2 .
$$
For each real projection retain the two zero rows and the second row at **each** circle. In the positive Fourier tail multiply all $a$ rows by $\Lambda^{-n}$ and leave the $b$ rows unchanged. For the negative modes we will work locally on a shifted angular germ, as specified below. Use the scaled unknown density coefficients of ring-five.md §2 with the first three assigned to $a$ and the last three to $b$. The resulting matrix is of integral form (B2) with two invertible constant blocks. In addition its off-diagonal blocks are exponentially small. Its inverse has the same properties by (B2) and the elementary resolvent identity subtracting the block diagonal inverse.

For any row at $a$ denote the angular variable after shifting by $t_a=t+\log\Lambda$ so the physical argument is $t=t_a-\log\Lambda$. At $b$ let $t_b=t$. Use a common dummy variable $T$ for the two shifted functions, namely
$$
       \widetilde u_a(T)=u_a(T-\log\Lambda),\qquad
       \widetilde u_b(T)=u_b(T),
$$
and likewise for other rows. On the positive modes write $u_{R,n}^\circ$ for these weighted coefficients, $R=a,b$. The analogue of (B3) is
$$
 (1+s)^{-\sigma_R n} Y_{R,n}^\circ(s,0)
       = A_{R,n}(s) u_{R,n}^\circ
         +E_{R,n}(s) u_{R',n}^\circ+e_{R,n}(s),                    \tag{G1}
$$
where $R'$ is the opposite rim and $\sigma_a=1,\sigma_b=-1$. The self term has all the properties of $A_n$ in (B3), including its three initial derivatives. The cross term is exponentially small uniformly on a small complex disk in $s$, with zero derivatives through degree two. This follows by multiplying the extracted radial columns into the inverse. In the other block the columns or the inverse entries have an extra exponential factor strictly below one, from the strict inequalities on $\Lambda$. The error is factorially bounded. The cosine and sine split and the use of both quadratures are exactly those of (B3).

### Continuation at the first of the two right boundaries

Consider for each shifted row its **positive Fourier series**, which converges in a left half-plane. Take the smallest right abscissa of convergence $T_*$ among both rims and the two real quadratures of the shifted second rows. If this is finite, consider any rim realizing that abscissa. Its own unshifted physical circle is strictly to the left of that line in its shifted coordinate, because the original data have a positive analytic strip. Its own negative modes therefore converge near the line. The positive modes of the opposite rim, multiplied by the cross coefficient in (G1), converge in a strictly larger half-plane. The same holds after each fixed number of derivatives, or with the shifted radial argument on a smaller disk. There is **no need** for the two original full physical strips after shifting to overlap. Only the opposite positive series enters the identity on the chosen rim. The original physical germ of that rim is inside the convergence half-plane needed for this cross term.

Thus (B3)–(B6) hold locally at the proposed line for that rim, with an additional term holomorphic through the line added to the forcing and to the analytic radial germ. The latter has zero derivatives through degree two in the extracted radial data. The local arguments of ring-five-regularity.md apply verbatim. In particular the square-root inverse path is arbitrarily short inside this additional domain, and the regular and singular leading plane terms in the wave-polynomial test are unchanged in kind. Both second rows extend. At each finite angular line one can take a finite cover of a period and shrink to preserve overlaps by the identity theorem. Subtract the own negative and low modes there to conclude that the positive series has a larger right abscissa by contour shifting. This contradicts the minimum abscissa for any rim realizing it.

Consequently all four positive series are entire in the angular variable. Evenness before shifting supplies the entire negative series. We emphasize that at this point only the absence of a finite right boundary has been proved, with no growth estimate assumed.

### Growth

In §5 of ring-five.md replace $M(x)$ by the maximum over **all four shifted second rows** of the sup norm on $\Re T=x$. Its logarithm is convex as a finite maximum of convex functions. The shifted forms of (B13) hold with this $M(x)$ for sufficiently large $x$, since the cross sequences and their fixed polynomial multiples are exponentially small and hence square summable. The self multipliers and the factorial forcing obey exactly the same bounds as before. The identity (B14) holds separately at either shifted argument with its own value of $K$.

If $\log M(x)$ were not bounded above by a constant times $e^x$ as $x$ grows, take the normal maximizing sequence constructed in that section. At each maximum choose one of the four realizing rows. The uniformly rescaled functions of that row have the same limit $e^z$ by comparison with the joint maximum. One can pass to a fixed-row subsequence. The left and right sides of (B14), divided by the squared scale times the square of that row at the maximum, then have limits $5$ and $15$ respectively. This is impossible. Thus all shifted rows have factorial Fourier bounds, also after undoing the fixed shifts. The two-block inverse gives factorial bounds for all six original densities after both projections. As in rings.md §4 this forbids a physical completion. This proves the six-support assertion.

## 3. Necessary tie of the largest exponential rates

For any finite number of supports, fix a right-angle rim $R$ where the two real second rows are independent and (B1) holds. Let
$$
        \tau_j=\limsup_{n\to+\infty}|\lambda_{j,n}|^{1/n},
 \qquad e_{a,j}=(a/c_j)\tau_j,\qquad e_{b,j}=(c_j/b)\tau_j .
$$
Assume the maximum of $e_{R,j}$ is positive. It must be attained on at least **four** different supports.

In fact consider $m\le3$ supports attaining the positive maximum $e$ and treat all the others as a forcing holomorphic on the positive side through the line $\Re t=-\log e$. This uses (S4), the strict exponential gap and, for local radial germs, a sufficiently small disk about the rim. The physical negative modes of the tested rim have no obstruction on this side. At least one real projected density on at least one of the tested supports realizes that same positive root, since the densities are even and the two projections recover them. The regular sine terms have factorial bounds.

For $m\le2$ use $m$ initial zero rows at that rim only. The cosine columns after scaling the unknowns by $(\min(R,c_j)/\max(R,c_j))^n/\sqrt{\pi n}$ and extracting the radial power have a bounded inverse at large $n$ by the same constant Vandermonde determinant. Thus all $m$ tested contributions have a strictly smaller root, contradictory. For $m=3$ the two zero rows and the second row form just such a square matrix. If both second rows had a strictly smaller root, the same argument would apply. Otherwise their first common right boundary is exactly the stated line. Now (B3)–(B6) hold with the other supports included in the holomorphic forcing. The local continuation proof again enlarges that strip, a contradiction. This proves the tie condition.

When both rims satisfy these hypotheses and the densities have a positive root on at least one carrier, the maximizing sets at the two rims have at most one common index, because $e_{a,j}/e_{b,j}=ab/c_j^2$ is strictly decreasing on the positive entries. This explains the obstruction through six and also shows the first failure of this counting argument at seven. The two-block proof in §2 additionally treats sequences of zero exponential root at all carriers, where positive-root counting alone is vacuous.
