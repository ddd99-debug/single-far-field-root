# Low angular inversion for the simultaneous system

## HC1. Independent shared two-component inputs to the repeated logs

Use HA.5 and first consider the four labels
$$
        H_{4k+2,k},\quad H_{4k+5,k}\qquad (k=2,3).
$$
In rows $m=2,6$ of the chamber they realize the **common** arbitrary input pair $P^b=(P^b_1,P^b_2)$ by
$$
                           B_m^*P^b.                              \tag{HC.1}
$$
The star here is formal transpose on the real circle. In row four there are known additional terms. The four labels
$$
        H_{4k,k},\quad H_{4k+3,k}\qquad (k=2,3)
$$
then give $(C_4^4)^*P^a$ for an arbitrary pair in that row, without affecting the other two rows. All eight labels are invisible to **every** half-space row, by HB1. We prove the assertion in detail.

For either group take $d$ to be the first degree $4k+2$ or $4k$ in HB4, and denote its nonzero scalar multiplier by $\sigma_k$, leaving out $B_m$ or $C_4^4$. The label of index $j=d$ gives $\sigma_k d(1,\mu_0)H_{d,k}$. At $j=d+3$ take the regular correction through relative three in HB4. The common input pair before the operator transpose is the increasing derivative product in L2 with pole index $-d$, the leading test negated to yield $\sin(d\varphi)$, and the odd relative sign reversed for the chamber. Indeed the relative-two and three equations and endpoint solution in L2 use only the two radial divisors there and the odd angular inverse. Those divisors are nonzero for $-d$ and the even-integer endpoint trigonometric identities still hold. The parity convention at relative two is the same. The reciprocal of $G$ changes the product at relative three only by division by $c_1$ and known parallel terms since there is no relative one. Thus, under projection $D\mapsto c_1D_2-c_2D_1$, the relative-three label gives a nonzero constant multiple of
$$
          \omega (H_{d+3,k}/c_1)'
                      +\frac{d+4}{6}\omega'(H_{d+3,k}/c_1) .     \tag{HC.2}
$$
Here the projection is applied **before** $B_m^*$ or $(C_4^4)^*$. The two distinct $d$ give (LM.8), solved by endpoint interpolation and one primitive as in LM3, then one leading label supplies the parallel input. This proves the asserted arbitrariness with bounds by finitely many derivatives on closed strips. The second group does not enter (HC.1) because its indices are below $4k+2$ or just one above it. In the other direction all extra terms in the fourth row are retained.

These calculations use only the displayed log powers at the indicated orders. A higher log in the same branch cannot yet occur through relative three, and $\log(r/s)=O(s^4)$ on this wall. Differentiating a log itself only lowers its power. The pole-free part of a chamber test is excluded by the last two bullets of HB4: the two larger indices in use around $4k+4$ are $4k+3$ and $4k+5$, and the multiplier in (HA.5) has no relative one. The presence of the latter gap is necessary for (HC.1).

## HC2. Real components at two and six

Use $V_1,\ldots,V_6$ successively to satisfy the six real half-space equations. These ordinary moments enter triangularly with nonzero diagonal $m$ by (HA.5). Leave $V_0$ free and include also $D_{-1}=H_{1,1}$ as a parameter in this solve. No other moment is used at this point except the two groups in HC1. The unknowns here are smooth even functions. Since the two chamber poles $m=2,6$ agree with their half-space counterparts through degree zero, subtract the corresponding half-space rows from the first chamber components. The ordinary moments cancel identically. The chamber test has no degree-one log, and the remaining pair of equations is
$$
               -A_m^*D_{-1}+B_m^* P^b_1=F_m,\qquad m=2,6.       \tag{HC.3}
$$
Indeed the coefficient of $s\log s$ on the first chamber component is zero and on the half-space component is $A_m$, by HB1–HB3. In writing (HC.3) we have included all previously prescribed right sides in $F_m$.

This is a finite-codimensional ordinary differential system on the even circle. From the degree-two equation express $D_{-1}''$ using $(P^b_1)^{(8)}$ and lower derivatives. Differentiate this substitution up to four times in the degree-six equation. The coefficient of $(P^b_1)^{(12)}$ becomes $b_6-b_2/640\ne0$ by (HB.1) and (HB.6). Thus we have a regular first-order system in derivatives up to one and eleven, respectively. A standard finite-dimensional matching on $[0,\pi]$ gives a linear solution operator modulo finitely many continuous scalar tests. For clarity, prescribe that all odd derivatives in the state vanish at both endpoints. The reflection symmetry of the equations and uniqueness imply smooth even continuation. Integrate for arbitrary allowed initial values, require the terminal conditions in the cokernel of the homogeneous shooting matrix, and use a fixed vector space complement of its kernel for the initial correction. The same argument works with angular holomorphic extension and derivative estimates on a sufficiently small closed strip by integration on bounded paths, differentiating only finitely many times. The coefficients are fixed independently of the physical room.

## HC3. Transverse components at two and six

Subtract $\mu_0$ times the first component from the second in these two chamber rows. The contributions from $D_{-1},P^b_1$ are now known. The as-yet unused freedom $V_0$ induces the ordinary labels $V_1,\ldots,V_6$ through the homogeneous half-space equations. At angular order $m-j$ in $s\partial_q K_m$ the coefficient of $s^{-j}$ for $m-j=2h\ge0$ is
$$
             P_{m,j}=m\,\frac{(m-h-1)!}{4^h h!(m-1)!}\,Y^h
                        \quad\text{modulo lower orders}.         \tag{HC.4}
$$
For $j\ge0$ this is (HB.2). If $m-j$ is odd the order is strictly below $m-j$ by the degree count in HB3. Choose the same no-extra-free-sine convention for the odd half-space poles when taking the top constant-potential chain. For even $m=2,4,6$ the induced labels have highest terms
$$
             V_2\sim-Y V_0/4,\qquad V_4\sim Y^2 V_0/64,\qquad
                           V_6\sim-Y^3 V_0/2304 .                \tag{HC.5}
$$
In fact summing $P_{m,j}V_j$ to zero gives these entries, and the odd labels have order strictly below their index acting on $V_0$.

The transverse response from a label $V_j$ is the commutator of the corresponding transposed ordinary pole coefficient with $\mu_0$, acting on $V_j$, plus terms of order at most $m-j-2$ on that label from $\mu(s)-\mu_0$. This follows directly from (HA.5), including at $j=0$. Consequently at order $m-1$ on $V_0$ one multiplies each term of (HC.4) by $m-j$, lowers the derivative count by one, includes $\mu_0'$, and composes the principal coefficient of (HC.5). At $m=2$ the scalar is $2(1/2)=1$. At $m=6$ it is
$$
           2(3/10)/64-4(3/320)/4+6/3840=1/640 .
$$
The resulting two equations thus have the form
$$
       B_m^*P^b_2+a_m\mu_0' V_0^{(m-1)}
                  +\sum_{i=0}^{m-2} d_{mi}(\theta)V_0^{(i)}
                      =F_m,\qquad (a_2,a_6)=(1,1/640),           \tag{HC.6}
$$
with updated right sides. The coefficients are fixed and analytic on a small strip.

Use the first equation to substitute for $(P^b_2)^{(8)}$, then its derivatives up to four in the second equation. The coefficient of $V_0^{(5)}$ is $(1/640-b_6/b_2)\mu_0'$. It vanishes simply at $0,\pi$ and nowhere else on a small strip modulo periods. The first-order system for derivatives through seven and four respectively thus has at most a simple pole at each endpoint.

Here are the finite tests and estimates for that system. Near each endpoint in the signed local variable $x$ write it as
$$
                        x X'=D(x)X+f(x)
$$
with holomorphic coefficients and even or odd component parities determined by their derivative orders. This follows also by reflecting the original equations. Keep parity-compatible Taylor coefficients of $X$ through a fixed order $K$ as unknowns, imposing the resulting Taylor equations through that order. Choose $K$ so large that on the chosen endpoint disks $\sup\|D\|<K/2$. Given such a polynomial $X_0$, its remainder equation has source $g=f+D X_0-x X_0'$ vanishing through degree $K$. The unique solution $U=X-X_0$ of order at least $K+1$ is obtained by contraction:
$$
          U(x)=\int_0^1[D(tx)U(tx)+g(tx)]\,\frac{dt}{t}.
$$
Use the supremum norm of $U(x)/x^{K+1}$ on the intersection of the disk and the strip, or on the real interval. Finite derivatives are controlled by differentiating in $x$ in the divided equation; the top unknown derivative has contraction constant at most $\sup\|D\|/(K+1)$ and the quotient of $g$ uses finitely many derivatives by Taylor's formula. Picard iteration gives these bounds through any requested finite order. The solution has the prescribed parities. Continue from each side through the regular interior, equating the states at the center. Together with the Taylor equations this is one finite linear system on the two endpoint polynomials with fixed matrix. For arbitrary right sides one can first subtract the Taylor terms through $K$ from $g$ inside the integral, so the affine endpoint construction is defined even before imposing the finite equations. Fixed projection and inversion on complements give finitely many continuous linear tests and a linear solution whenever they vanish. Analytic continuation in the regular region uses bounded paths within the strip and overlapping regular neighborhoods. This proves the estimates in closed strips without requiring nonresonant indicial eigenvalues.

Finally satisfy the fourth chamber row by $(C_4^4)^*P^a$ after subtracting all other known contributions. This is an ordinary elliptic scalar equation of order eight in each component by (HB.4), with finite tests and solution by the regular argument of HC2. Thus through degree six the simultaneous solve uses a finite list of continuous scalar tests on the smooth even data. All procedures use only a fixed finite derivative loss at a fixed output order, on real intervals and on small closed strips. They can be extended to arbitrary right sides by successively subtracting representatives of independent tests, as in BL2. Trigonometric representatives exist by smooth density. Redundant scalar rows are deleted.
