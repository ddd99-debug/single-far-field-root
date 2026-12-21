# Near-half-plane control and failure of matching

## ZC9. Complex bound with opening tending to $\pi$

For one resulting member put
$$
    \beta(t)=t^{1/4}
             +\sup_{j\ge1}(1+j)^{-1/3}
                    \min(t/r_j,r_j/t)^{1/4},\qquad t>0 .
$$
This is continuous, tends to zero at zero, and changes by at most the factor $A^{1/4}$ in either direction when the argument changes by a factor in $[A^{-1},A]$, $A\ge1$. The first two properties follow by first discarding a uniformly small tail in the supremum. In the reference variable $s$ take the region
$$
     t=|s|\ll1,\qquad |\arg s|<\pi/2-\beta(t),
                         \qquad |\Im\theta|<c_0\Re s               \tag{ZC.20}
$$
for a small fixed $c_0>0$. Here $\Re s\gtrsim t\beta(t)$, and $s$ differs from the reference $u$ by the exponentially flat factor in V1. In using $s$ as a local complex variable the inverse of this reference change exists by the contraction argument of V3, on a sector even slightly wider than (ZC.20). There is uniform damping
$$
                |T_l e^{-d|l|s}|\le e^{-c_1 |l|\Re s}
$$
since $\sigma$ is exponentially flat in $1/\sqrt t$ and $d\ge d_{\min}>0$.

First estimate the products of cross-group factors from ZC3. On this sector, for every positive $R$,
$$
  \log^+ |B_R(s)|\le C(1+|\log\beta(t)|)\min(t/R,R/t)^2 .           \tag{ZC.21}
$$
For ratios away from one expand the quotient about $1$ or $-1$; for ratios in $[1/2,2]$ the modulus of $s^2+R^2$ is bounded below by $c\beta(t)(t^2+R^2)$ by the angle condition. The needed denominators in the products are bounded from below as in ZC3. Moreover
$$
 \begin{split}
   t\sum_j m_j\min(t/r_j,r_j/t)^2
    &\le C\sum_j j^{-1}\min(t/r_j,r_j/t)\\
    &\le C\beta(t)^3\sum_j\min(t/r_j,r_j/t)^{1/4}
     \le C'\beta(t)^3 .
 \end{split}
$$
The first inequality uses (ZC.4), the second the definition of $\beta$, and the last the geometric scale separation on either side of $t$. Thus the product of **any** of the cross-group factors occurring in one profile, including the extra first reading, is bounded in modulus by $\exp(C\beta(t)^2/t)$. Each other reading occurs at most once in such a profile.

Next bound the two sinc powers by $\exp(C/\tau)$ from the integral formula for sinc and $|\Im\log v|\le\pi/2$. Including the radial exponential in (ZC.6), the bound becomes
$$
        \exp\big[(C-c(\sqrt{|v|}+1/\sqrt{|v|}))/\tau\big] .        \tag{ZC.22}
$$
For $t/r_j$ outside a sufficiently large fixed compact subinterval of $(0,\infty)$ this is at most one even reserving half the negative term to absorb any fixed power of $v,1/v,1/\tau$. When $t/r_j$ is in that subinterval,
$$
                        t/\tau\le C/j\le C'\beta(t)^3 .
$$
The positive log in (ZC.22) then costs at most $C\beta(t)^3/t$. The remaining fixed powers in the profiles, including the divisor $v$, the polynomials in $(v-1)/\tau$ and those from $\langle K_i |l|\rangle^4$, cost at most fixed powers of $1/t$ after summing in angle by the damping in (ZC.20) and Cauchy–Schwarz against the amplitude norm. Here $K_i$ is bounded above, $\Re s\gtrsim t^{5/4}$ and $1/\tau=O(1/t)$ on the comparable scales. The single initial profile at $R_*$ has a fixed radial weight as in Y9; it obeys the same bound, including its later products (ZC.7).

Let $P_{\rm line}$ be the full new scalar over the reference, with line movements only. By the summability in ZC8 the bounds prove absolute locally uniform holomorphic convergence on (ZC.20), also with the deletions in ZC8, and give
$$
                t\log^+|P_{\rm line}|\le C\beta(t)^2 .            \tag{ZC.23}
$$
Indeed fixed powers of $1/t$ are absorbed since $t\log(1/t)=o(\beta(t)^2)$. On each remaining compact positive chart, including the pole, take a fixed small complex neighborhood with $\Re s>c>0$ and with the two angular bases in $T_l$ of modulus below $\exp(d_{\min}c/2)$ as in Y9. Both displacement directions are analytic there. All cross products are bounded uniformly on a smaller neighborhood: finitely many factors have poles away from the real chart, and $\sum m_j r_j^2<\infty$ controls the rest. The large-$v$ decay in (ZC.22) absorbs all growing profile powers for the late groups. This proves the same absolute convergence on the open arm. For the component convention of ZC8 the uniform bounds on the absolute angular sums for each update give convergence even when its surviving modes are chosen later by deletion. The earlier V part and the new central terms retain V3, with its absolute convergence convention.

We now pass to the **physical** graph. Write $u_0$ for the reference seam coordinate. The old scalar has the bound of V3 on this sector and the first direction contributes an exponentially flat change of $u_0$. The second direction changes $u_0$ by $\ell_2 P_{\rm line}$ with
$$
     \ell_2=(R_c/R_{**}-1)/2,\qquad
         |\ell_2|\le C \exp[-c\beta(t)/t] .                        \tag{ZC.24}
$$
Indeed on the rotational analytic reference $X=u_0/\sqrt2+O(u_0^2)$, so $\Re(1/X)\ge c\beta(t)/t$ by the width of the region and the estimate on $u_0-s$. The resulting square root in (ZC.5) has the branch close to $R_c$. This is the reason for the faster flat factor in the second vector; (ZC.23) is absorbed by (ZC.24). The total difference $u_{\rm phys}-s$ is thus exponentially flat, bounded by $C\exp[-c/\sqrt t]$ on (ZC.20). On a slightly narrower sector and angular strip the same holds for its first derivative in $s$ by Cauchy's estimate on disks of radius $c'\beta(t)t$. In detail, for $u_{\rm phys}$ with $\pi/2-|\arg u_{\rm phys}|>C_0\beta(|u_{\rm phys}|)$ and $|\Im\theta|<c_2\Re u_{\rm phys}$ choose $C_0$ large and $c_2$ small; disks about it of twice the indicated radius stay in (ZC.20) by comparability of $\beta$ on comparable arguments. The inverse for $s$ exists there by contraction for small radius, varying holomorphically by local uniqueness. The physical height in these coordinates is the old graph part plus $(1+\ell_2)P_{\rm line}$. Its bound is (ZC.3) with $\eta=C_0\beta$, by (ZC.23). This also proves (ZC.2). The real open face is analytic by the real charts and the compact convergence proved above. The absence of rotational patches now follows by the retained witness and V4.

## ZC10. Nonmatching and the consequence for other completions

The two real normalized modes used in the readings form a basis of the complete eigenspace at one. If the far fields agreed, the ordinary mirror gluing equivalence would give a real pair of chamber eigenfunctions with full pressure equality. They would be obtained from the constructed pair by a constant real matrix. This statement is unchanged by the common invertible real normalization in U and the positive scalar factor on the wall. On the equality circles, divide both pressures by $2s$ and let the radii decrease to zero. The matrix must fix $c(\theta)$ for every angle by (Y.5). These vectors span the real plane by the preserved low bounds. Thus the matrix is the identity, contradicting the nonzero additional reading. This proves strict nonmatching and hence strict positivity of the Robin loss by the Robin equivalence.

If the graph obeyed (PD.1), PD1 with the fixed two modes and (ZC.1) would force a match. This proves that failure of the disk condition is necessary for the actual examples here. More generally, applying the dichotomy in AD1 of the automatic-disk chapter to this one probe excludes every matching completion of its outer envelope in that theorem's class. For this last consequence no assumption of a disk continuation for the probe is being made: the inputs to AD1 are precisely (ZC.1) and a single strict discrepancy. Each individual example is an admissible pair; the separate limiting comparison of U is not used in either nonmatching argument.
