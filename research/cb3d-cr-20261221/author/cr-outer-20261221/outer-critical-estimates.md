# Estimates for a whole group at critical spacing

## ZC4. Uniform low-order comparisons

We refine the true geometric comparisons of Y4–Y13. Hold a fixed sufficiently high finite neighborhood in real and shifted graph norms for these refinements, independently of the group number. In particular it covers the finitely many extra angular derivatives $p$ in Y14. These estimates are made at the **starting** all-order member before each new group; at a fixed group the openness argument of Y13 is still used.

First, the low-order pressure Taylor estimates of Y3 are available with **uniform constants**, even as the angular width margin for a later insertion gets small. Here is an independent proof of that assertion. At any prescribed fixed order of differentiation in $s$, on each of the two shifted lines as in Y2, any fixed number of angular derivatives of the pressure has bound $C s^{-b}$ for some $b$ independent of that angular order. To see this, first obtain angular derivatives of the pulled-back field in the energy norm in a fixed smaller collar by the angular difference quotient proof of Y5. Alternatively translate the coefficients with a fixed cutoff in that method and differentiate the inverse identity. The coefficients have uniform required smooth bounds and the shifted inverses are uniformly bounded. Then on a ball of radius comparable to $s$ at the observation, apply the scaled smooth estimates up to the boundary to the vector of these angular derivatives, as in Y5. All angular derivatives being estimated have already been put in the vector before scaling. The scaled system has bounded coefficients through the required fixed orders, with small off-diagonal principal coefficients after multiplication of successive components by small fixed factors. This proves the assertion.

For $|l|>1/s$ the preceding bounds, with sufficiently many additional angular derivatives, make the sum of the Fourier coefficients of the shifted pressure, through any chosen low derivatives, $O(s^N)$ for any chosen fixed $N$. Indeed each extra derivative gives a power of $|l|^{-1}$ while the power $b$ remains fixed. If preferred, for mixed derivatives of the unshifted functions evaluated on the shifted lines use the chain rule with finitely many additional angular derivatives. For $|l|\le1/s$ the continuation of a frequency costs at most a bounded factor since $\chi(s)=O(s)$. Use the ordinary finite Taylor expansion of the real pressure from E with high fixed angular bounds and expand $e^{\mp l\chi(s)}$ in its Taylor series through the chosen degree. Its omitted terms are bounded by a constant times $|ls|$ to the next power. The required sums are bounded by the high real angular norms of the coefficients and their real remainders. The resulting angular Taylor polynomials can be summed over all modes with only high inverse-frequency errors. Thus for any of the fixed low orders in the estimates we have Y3 uniformly. This requires only finitely many previously maintained graph bounds. For superpolynomial smallness at a **single insertion** use the original argument in Y3 with its positive margin.

Second, (Y.12) can be used with exponent **four** in place of two. In fact through the specified finite scaled orders the differences of coefficients from the rotational model are $O(a^4)$ at distance $a$ from the edge. The first six jets are common, the shifted coordinates use the same $\chi$ and the angular dependence of the meridian coefficients begins in the shifted wall terms of order at least seven. The fixed factors in the two displacement directions are both rotational. Uniform bounds for these statements follow from ordinary Taylor estimates in the shifted chart, or the Fourier estimate just given. At scale $\ell$ the local comparison on the two test balls is exactly that of Y6 with exponent four. In the further dyadic sum it is now necessary to retain the edge factors, since for $a\ge C(R+\ell)$ the summands are bounded by
$$
                 C(Rs)^{3/4}a^{4-3-3/2}.
$$
They are summable dyadically from the lower endpoint. For $a\lesssim R+\ell$ use the decreasing $a^{-3}$ and $D_a\le D_\ell$. This proves the comparison with power four; the remote terms $O((Rs)^{3/4})$ are also covered. For the refined diagonal estimate in Y6, the comparison with one point and a local annular test uses on the larger annuli both the point bound $C R^{3/4} a^{-3/2-3/4}$ and the local-test bound $C(R/a)^{3/2+3/4}$, so the same dyadic exponent $-1/2$ suffices. All other steps of that diagonal estimate are unchanged.

## ZC5. Internal block inverse in a critical group

Use the same norms (Y.21), (Y.23), the maximum over this group, and the versions with the fixed extra angular derivatives in Y14. In estimates below $K$ can stand for any $K_i$, within a factor two. For observation $R=R_j$ let $P(s)=(p_Q+p_E)/(4s)$ and take $P=P(R),\ \omega=\det(P,P')$, using prime for the angle derivative. **Replace** $\lambda$ in (Y.7), (Y.22)–(Y.23) by
$$
        \lambda=\det(P,\partial_s P(R))/R
                =-\omega'/6+O(r).                                  \tag{ZC.8}
$$
These formulas on the shifts evaluate the derivatives at fixed angle before continuation. All lower bounds needed in (Y.23) are unchanged, and $\lambda$ is even. The estimates for the remainder in (ZC.8) hold also in the fixed angular orders on the shifted charts.

We first detail the gain from this replacement. Write $L$ for a dyadic size of $\ell$ in Y4 and use $Q$ as in (Y.9). In (Y.9), with (ZC.8), the error in the transverse projection is bounded by
$$
                      C(r+L)L^2+O_N(r^N) .                          \tag{ZC.9}
$$
In fact, for $P(s)$ use Taylor expansion with the **exact** radial derivative at $R$; the determinant with the second radial derivative differs from $\lambda$ by $O(r)$ by (Y.5). The first angular derivative of $P(s)$ differs from that at $R$ by $O((r+L)|s-R|)$ since $\partial_s P(s)=O(s)$, also in the fixed angular norms. The corresponding bound for the second angular term is more than sufficient. For each of the individual pressures, all the finite Taylor coefficients of its difference from the mean, through these orders at $R$, are $O_N(r^N)$ because their real jets agree at the all-order starting point. These statements on the shifts follow either from ZC4 applied to the finite Taylor polynomials or directly by Taylor expansion along $s$, with angular argument shifted by $\pm i\chi(s)$, and along the real angular difference. In the latter calculation the linear and quadratic terms separate with $Q=q\pm i(\chi(s)-\chi(R))$, up to the stated remainder by Taylor's formula for $\chi$. This argument does not pass outside the variable strip. As in Y12 fixed derivatives in $q$ cost $C/L$ each in the estimate for the smooth remainder. For the small errors involving the individual pressure differences, first separate their constant terms at the observation. Exactly as in Y13 these terms cancel against the common homogeneous principal kernel. The other terms have at least a power of $L$ or the corresponding first-order differences and the constant remainder uses only the weaker kernel. Thus an arbitrarily high **fixed** order $N$ suffices in (ZC.9), since the costs below in $1/K,1/r,m$ are polynomial. The finite-order constants can all be made uniform by ZC4.

Here are the bounds for a single source at $R_i$, retaining the dependence needed when summing over sources:
$$
         A_{ij}=1+\log^+\frac{r}{|R_i-R_j|+K_i},\qquad
         \sum_i A_{ij}\le C m+C|\log\epsilon_0| .                 \tag{ZC.10}
$$
The sum follows from $|R_i-R_j|\gtrsim r |i-j|/m$, by summing $\log(m/n)$ for $1\le n\le m$, with the extra diagonal $\log(m/\epsilon_0)$. In (Y.26) write $a$ for the power called $j$ there. Then the sums for $a=1,2,3$ respectively are bounded by
$$
                           C,\quad C K A_{ij},\quad C K r .         \tag{ZC.11}
$$
For $a=0$ the principal subtraction of Y12 gives $C\langle k\rangle/K$ with a uniform constant. Here $k=K_i|l|$. To verify (ZC.11), at $L<K_i$ retain the diagonal vanishing terms as in YB3 or the high-order zero at a companion observation, giving the same summable estimates in $L/K_i$ there. At $L\ge K_i$ use the profile integration width $C K_i$ as in Y12. When also $L<c|R_i-R_j|$ we gain a further $(1+|R_i-R_j|/K_i)^{-2}$ by the real tails of ZC3 since the profile is then integrated at $|s-R_i|\gtrsim |R_i-R_j|$. This absorbs the number of such shells. Above this threshold and below $r$ count the shells with the bound $C K_i$ for $a=2$. The region above $r$ uses the edge factors exactly as in Y12. This proves all three bounds. For $a=0$ the same argument as Y12 on $L<K_i/\langle k\rangle$ has constants uniform in $\tau$, since the scaled profiles and their needed derivatives satisfy ZC3 in $t$. Off the diagonal the high zero suffices instead. Likewise the same argument as (Y.27) gives
$$
              C r\, \mu(k) A_{ij}, \qquad \mu(k)=\min(k,1),       \tag{ZC.12}
$$
for the rotational minus flat kernel applied with $\sin Q$. For $k<1$ subtract the constant from $e^{ilq}$ by (Y.14). The extra $L/K_i$ after division by $k$ leaves $O(r)$ per shell for $K_i\le L\le r$, with precisely the preceding tail gain below $c|R_i-R_j|$. The inner and outer sums are as in (Y.27). This subtraction is performed on the whole angular integral, with the full radial factors retained.

We count each error by its cost **in the input correction** of (Y.23). For the longitudinal row the errors due to geometry and the sources cost $O(r)$ per source. Indeed (Y.13) has factor $R+L$, with the diagonal remainder after principal subtraction bounded as in Y6; the normalized $a=0,1$ estimates just proved apply. The smooth longitudinal source error from Y3 has an extra power of $L$ apart from the negligible observation constants.

For the transverse row the projection error (ZC.9) costs $O(K r A_{ij})$ before division by $K$, by (ZC.11). The remote matrix terms, including retuning, have bound $C K r^{3/2}$ before division by $K$, by Y5 and the effective width $K$. The nonrotational error on the remaining weights $\sin Q, 2-2\cos Q, s^2-R^2$ is bounded by
$$
                           C(r^4+K r^{3/2})                        \tag{ZC.13}
$$
before division by $K$. Indeed these weights are $O(L)$ on the collar, and ZC4 supplies the extra factor $(r+L)^4$. For $L\le r$ apply the first bound of (ZC.11); for $L\ge r$ the shell estimate is at most $C K L^{-1}(r/L)^{3/2}L^4$. This bound would not follow for the small shells from the original exponent two in (Y.12). Since $K\gtrsim r^2$, the contribution after division is $O(r^{3/2})$.

The rotational error on $\omega\sin Q$ costs $C r A_{ij}$ by (ZC.12) and the odd-output convention of Y10. The corresponding error on $\lambda (s^2-R^2)/2$ is **exactly** a multiple of $\lambda$. The scalar multiplier estimate for it is
$$
                  C(r^2+r K A_{ij}+K r)
$$
using (Y.13) and $(r+L)^2 L$ in (ZC.11). It therefore costs $O(r)$ in the radial input by division by $R$, since $K A_{ij}\le C r$. The error on the quadratic angular weight costs $O(r A_{ij})$ by (Y.13) and (ZC.11) after division by $K$. We can now replace the coefficient $\omega'/2$ on the flat quadratic term by $-3\lambda$ with cost $O(r A_{ij})$ by (ZC.8) and the bound for $a=2$. Passing from the angular weights to $Q,Q^2$ on the complete flat kernel costs $O(r)$ after division by $K$ as in Y12 and YB3, using the bound for $a=3$ and the periodized tails. The replacement of $\sigma(s)-\sigma(R_j)$ by zero in the resulting transforms is harmless by YB3, with arbitrary fixed powers from flatness, since now $1/\tau\le 1/r$. All of the multiplier bounds used here allow the fixed number of additional angular derivatives as in Y14.

It remains to count the flat terms. They have **exactly** the entries (YB.7) with (ZC.8), with no error from other-group factors since those are in the profiles. By YB4 the off-diagonal entries have cost $C\epsilon_0^2/|i-j|^2$ for the direct terms and $C\tau^2$ for the reflected terms. On the diagonal (Y.18) gives the principal entries and the remaining cost is at most $C\tau(1+|\log\tau|)$ as in YB5. The $D_K$ operators in these estimates are taken at the observation, which changes the comparison of frequency weights by at most a factor two. The exact multiplication by $\lambda$ on the radial and quadratic terms and the oddness before multiplication by $\omega$ on the angular terms justify the same inverse conventions as in YB5.

In total the input correction norm for the new group alone is bounded by
$$
          C\epsilon_0(1+|\log\epsilon_0|)
               +C m r+C r|\log\epsilon_0|+o_{r\to0}(1).           \tag{ZC.14}
$$
The final small term may use that the previous list is fixed. The constants in the other terms are uniform in the insertion by the finite bounds specified in ZC2, ZC3 and ZC4. In particular the use of these bounds does not require a fixed positive *decrement* in $d$ across all stages. Choose $\epsilon_0$ small once, and then $r$ sufficiently small for this insertion. By (ZC.4) the error is strictly contractive with uniform room. This proves the required internal inverse.
