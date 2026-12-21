# Author check on the quadratic density threshold

This note concerns the Kelvin test system of kelvin.md, lattice.md (L2)–(L4) and dense.md §§2–3 in the sibling directory mt-20261221. It uses the normalization of those files, in particular $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$, and the exact Helmholtz correction (L3). It gives independent arguments for a quadratic list and for a separate nonzero physical center reading. The nonlinear receiver and chart are external dependencies. No assertion of equality of the two actual far fields is made.

## 1. Assignment by the seam coordinate

Write $\gamma_m=\sin(\pi/(12(m+1)))$, $c_m=(1-\gamma_m^2)^{1/2}$. For each large integer $i$ choose $m_i$ subject to $2^{m_i}\le i^{1/4}$. Take $\rho_i^\pm$ by the prescribed physical progression in lattice.md §1, rounding to make $\rho_i^-$ as close as possible to $\sqrt i/\gamma_{m_i}$. Use
$$
 w_i^\pm=(\gamma_{m_i}\rho_i^\pm)^2,\qquad
 \Delta_i=\rho_i^+-\rho_i^- .
$$
The mean value theorem gives $|w_i^\pm-i|\le Cr^3 i^{-1/4}$ and $\Delta_i\asymp r^3/(\rho_i^-)^2$. Every pair is distinct by the integer spacing of the centers for a fixed direction and disjoint progressions for distinct directions. Each fixed $m$ can be kept at positive natural lower density. Moreover a positive-density subsequence may tend to the central direction with divergent second reciprocal sum. For example use even $i$ for the exponent of 2 in $i/2$, replaced by zero when it exceeds the bound. For odd $i$ use $\lfloor\log\log i\rfloor$ from a sufficiently large start. On the odd subsequence
$$
 \sum (\rho_i^-)^{-2}\ \ge\ c\sum_{\rm odd}\frac1{i(\log\log i)^2}=\infty .
$$
On every fixed $m$ the number below radius $R$ is at least $c_m'R^2$ for large $R$. All radii at most $R$ in the full list number $O(R^2)$. All these statements are unaffected by adding a single central row at a large fixed Kelvin radius $\rho_*$.

## 2. A dual that also separates a central row

Use the function $B(w)$ from dense.md §1 with the present pairs. Put $D_i(w)=(w-w_i^-)(w-w_i^+)$ and $B_i=B/D_i$. For $P=0,1,s,s^{-4}$ consider
$$
 G(t,s)=e^{-Dt-At^2-Cs^2} B(s^2)
 \left(P(s)+\sum_{j\ge i_0}
 \frac{\alpha_j+\delta_j(s^2-w_j^-)}{D_j(s^2)}\right),\qquad
 M=\sup_j j(|\alpha_j|+|\delta_j|).
$$
Here $D>0$, then $C>0$ and $A$ sufficiently large can be fixed once. The apparent pole at $s=0$ is removable because $B$ has a double zero at zero. In fact $B(w)/w^2$ has a nonzero value at zero with uniform bounds in both directions for small $r$. The estimates of dense.md §1 apply since $\sup_{|w-j|\ge1/8\ \forall j}\sum j^{-1/4}/|w-j|<\infty$. In particular the factor multiplying the exponential is bounded by
$C_1(1+M)(1+|s|)\exp(2\pi|\Im(s^2)|)$ for complex $s$. For $P=0$ omit the 1 from $1+M$.

For real $t\ge |x|$ use the harmonic function
$$
 W=x\,\operatorname{avg}_{\omega\in S^2}
 G(t+ix\omega_1,s+ix\omega_2)
$$
and its boundary value $h(u,s)$ extended oddly as in lattice.md §3.2. Indeed $t^2-x^2\omega_1^2\ge x^2\omega_2^2$, so the bound inside the mean is controlled by a polynomial times
$$
 e^{-Dt-(A-C)x^2\omega_2^2-Cs^2+4\pi|s x\omega_2|}.
$$
Take $A>C+8\pi^2/C$. Derivatives of fixed order only cost polynomial factors, by Cauchy on disks of radii $(1+t+|s|)^{-1}$ in the arguments. This proves all decay and trace hypotheses for the Green argument of dense.md §2. Write $v_*$ there with $T_y=1+|y|$. In particular $\|h/v_*\|_2\le C'(1+M)$. The dual annihilates all allowed polynomial terms except possibly $u,us$. Both are included because we allow a temporary enlargement through degree two as in dense.md.

By the diagonal identity the exact pairing with $Q_\rho$ is
$$
 \tfrac12\rho^3\left(G(c_m\rho,\gamma_m\rho)
 +\int_0^1 L_\rho(v)v^{-3}G(c_m\rho/v,\gamma_m\rho/v)\,dv\right).
$$
For $w$ in $|w-i|\le1/4$ put $s=\sqrt w$, $\rho=s/\gamma_m$, $t=c_m\rho$ with $m=m_i$. Normalize by $\tfrac12\rho^3e^{-Dt-At^2-Cw}B_i(w)$ and take the value and divided difference on the two nodes in $w$. The direct term gives $(\alpha_i,\delta_i)$. The normalized integral is holomorphic and bounded on this disk by
$$
 C r^2 |\rho|^{-2} (1+\sqrt i+M)
 \int_0^1 v^{-5/2} e^{-c|\rho|^2(v^{-2}-1)}\,dv
 \le C' r^2 i^{-2}(1+\sqrt i+M).
$$
Here the extra $v^{-1}$ covers the polynomial seed. The bound follows since $|\Im(w/v^2)|\le1/(4v^2)$ and the real part of $At^2+Cw$ is at least $c|\rho|^2$. The integral estimate uses $y=v^{-2}-1$. For differences of two choices of coefficients at common seed the factor $1+\sqrt i+M$ is replaced by the sequence norm of the difference. Cauchy bounds the divided difference with the same type of estimate. Thus one can force all the pairings to zero by a correction with $M=O(r^2)$, or for $P=0$ force one paired target $(1,1)$ or $(0,\Delta_i)$ and zero elsewhere at cost $\le C e^{C(\rho_i^-)^2}$. The latter follows by applying Cauchy to the direct inverse normalization on the indicated disk, with analytic target $1$ or $\sqrt w/\gamma_m-\rho_i^-$. Sequence inversion in both cases uses a Neumann series of ratio $O(r^2)$.


For zero targets and seeds $1,s$, the moments against $u,us$ form an invertible matrix with bounded inverse. To see this, as $r\to0$ the product $B(w)$ tends locally uniformly to $\sin^2(\pi w)$ and the correction tends to zero. These assertions and the estimates above give convergence of the moments. The limiting $s$ factors are $F(s)=e^{-Cs^2}\sin^2(\pi s^2)$ and $sF(s)$. For the $u$ moment the integration in $s$ removes the imaginary translation by a contour shift. For the $us$ moment the extra imaginary term is odd in $\omega_2$ and disappears on averaging. The remaining $t$ integral is a common nonzero multiple of
$$
 \int_0^\infty t^2 e^{-Dt-At^2}\,dt
 \cdot\tfrac12\int_{-1}^1(1+ib)^{-3}\,db .
$$
This uses contour rotation on $|\arg t|\le\pi/4$, where even the endpoints have the $e^{-Dt}$ decay in modulus with $t$ replaced by its positive real part. The last factor is $1/4$. Thus the two diagonal moments are nonzero by positivity of the integrals of $F,s^2F$, and the crossed moments vanish. These two tests both annihilate the central $Q_*$, since their $G(t,0)$ vanish identically, including the correction.

For $P=s^{-4}$ with zero paired targets, $G(t,0)=e^{-Dt-At^2}(B(w)/w^2)|_{w=0}$. The pairing with $Q_*$ is nonzero with a fixed lower bound for small $r$, since it has this property for $r=0$ and (L3) is continuous. Subtract the first two tests to remove the $u,us$ moments. Thus for every finite sum $q$ including these polynomial rows, the pairs and the optional central row, the polynomial coefficients of $u,us$ and the coefficient $b_*$ all have absolute value $\le C\|v_*q\|_2$. The single-pair targets then give
$$
 |b_i^-+b_i^+|+|\Delta_i b_i^+|\le C e^{C(\rho_i^-)^2}\|v_*q\|_2.
$$
In particular the central coefficient functional is uniformly bounded on this test space. Once the norm equivalence is established it is bounded on the physical Hilbert completion as well.


## 3. Common half-plane estimate at the critical order

Here are details of the frequency argument independent of an iteration in shrinking sectors. Normalize $\|v_*q\|_2\le1$. Fourier variables are $(k,l)$ dual to $(u,s)$. Put
$$
 D_0=\sqrt{k^2+l^2},\qquad \mu=kD_0,\qquad
 \zeta=i\mu,\qquad z=(D_0+ik)/\sqrt2,\qquad b=(D_0-ik)/\sqrt2 .
$$
Then $z^2=l^2/2+\zeta$, $b^2=l^2/2-\zeta$. Each uncorrected Fourier term is $\rho^3 b e^{-z c_m\rho-il\gamma_m\rho}$. Let $F(\zeta,l)$ denote the full finite pole transform **without the factor $b$**, using $z=\sqrt{l^2/2+\zeta}$ in the open right half-plane. Each term therefore uses the same correction as the diagonal formula of §2 with $G(t,s)=e^{-zt-ils}$, omitting the factor $1/2$ and inserting its coefficient. This is holomorphic, including across each compact subinterval of the imaginary axis away from $l=\zeta=0$.

For $1<\lambda_0<\lambda$ take a seam packet $\phi(l)$ supported on $|l-L|\le1$, with
$$
 |\phi^{(n)}|\le M C_0^{n+1} n!\log^{\lambda_0 n}(e+n).
$$
Write $F_\phi=\int\phi F\,dl$. On $X=\Re\zeta>0$, $T'=|L|+\sqrt{|\zeta|}\gg1$, put $d=X/T'$. Then
$$
 |F_\phi|\le C M \exp\!\left[C\exp(C \min(1,d)^{-1/\lambda})\right]. \tag{E1}
$$
Indeed the Cauchy solution for the packet is the $l$ integral against $\phi$ of
$$
 e^{-zt-ils}\frac{\sinh(bx)}{b}.
$$
The quotient is entire in $b^2$. Since $\Re z\asymp T'$ and
$(\Re z)^2-|\Re b|^2=\bigl(|l^2/2+\zeta|-|l^2/2-\zeta|+2X\bigr)/2\ge X$,
the exponent margin on the real packet is $\ge cd$. For a complex perturbation of $l$ of modulus $h\le h_0$ the margin is at least $cd-C h$, decreasing $c$ if needed. If $|b|\gtrsim T'$ this follows from the bounded derivatives. When $|b|$ is a sufficiently small fraction of $T'$, the margin is already a positive fraction of $T'$ and remains so since the square changes by at most $O(T'h)$. The same estimates apply after a fixed first derivative in the space variables with polynomial losses in $T'$ and $t$.


For the undifferentiated solution the cost before integration is $\le Ct e^{-cdt}$ with $|x|\le t$. Cauchy applied to its multiplier excluding $e^{-ils}$ at radius $\min(h_0,n/(1+t))$ bounds the $n$-th derivative by $C^{n+1}t e^{-cdt}(n+1+t)^n$. Integrating by parts $n$ times gives the additional factor $C[(C'(t+1+n\log^{\lambda_0}(e+n)))/|s|]^n$. For $|s|\ge C''(1+t)$ take $n=\lfloor c'|s|/\log^{\lambda_0}(e+|s|)\rfloor$ to get $\exp(-c'|s|/\log^{\lambda_0}(e+|s|))$ up to constants. Thus the odd boundary extension is an admissible Green dual, with norm and exceptional moments bounded by the right side of (E1). Indeed the far $s$ cost is absorbed by $\lambda_0<\lambda$, and for $|s|\le C''(1+t)$ one splits the $t$ integral at $\exp(C\min(1,d)^{-1/\lambda})$, beyond which the factor $e^{-cdt}$ absorbs $e^{\Psi(C'''(1+t))}$ and the polynomial weights. The diagonal identity and §2 prove (E1).

Fix a large frequency scale $T$. We estimate $F_\phi$ at $\zeta=\delta T+i\mu$, with fixed small $\delta>0$, $|L|\le C_1T$, $|\mu|\le C_1 T^2$, and either $|L|\ge c_1T$ or $|\mu|\ge c_1T^2$. Put $r_0=0$ in the first case, $r_0=\epsilon T$ otherwise. Use the analytic function
$$
 H(\zeta)=\zeta-r_0^4/\zeta-a\sqrt{\zeta+T^2}
$$
omitting the reciprocal term when $r_0=0$. Work in the domain
$X>0,\ |\zeta|>r_0^2,\ \Re H>0$. Choose $\epsilon$ sufficiently small, then $a$ sufficiently small in terms of $\delta,c_1,C_1$. It follows that $\Re H\ge c\delta T$ at the evaluation point. Throughout the closed domain $X\ge ca(T+\sqrt{|\zeta|})$ and $T'\asymp T+\sqrt{|\zeta|}$. In particular (E1) applies uniformly. The finite boundary lies on $\Re H=0$.


Use a smooth partition of unity $\chi_j$ on $|\zeta|$ subordinate to $T+\sqrt{|\zeta|}\asymp T_j=2^jT$, $j\ge0$, with overlap bounded, $|\bar\partial\chi_j|\le C/T_j^2$, using the constant inner cutoff near zero. Write $F_j$ for $F_\phi$ omitting the groups with $\rho_i^-\le N_j=\epsilon' T_j$, including the optional center among the omissions when its radius is at most $N_j$. Each omitted group is at most
$$
 C M\exp(C\rho_i^2-cT_j\rho_i)
 \le CM\exp(-c'T_j\rho_i)
$$
on the corresponding support, by §2, the mean value theorem for paired terms, $\Re z\asymp T_j$ and (L3). Here $\epsilon'$ is sufficiently small fixed. This estimates the first $\rho$ derivative as well before multiplying by the paired coefficient. Polynomial factors are absorbed by the indicated exponent, and the number of radii up to $R$ is $O(R^2)$. Consequently on overlaps $|F_j-F_{j'}|\le C M e^{-c''T_j^2}$ since the differing radii are comparable to $\epsilon'T_j$. For small fixed $\kappa>0$ put
$$
 U(\zeta)=e^{\kappa H(\zeta)}\sum_j\chi_j(\zeta) F_j(\zeta).
$$
It has bounded support for each finite list. Its boundary values on the indicated domain are bounded by $CM$. Its $\bar\partial$ inside is bounded by $CM e^{-c''' T_j^2}$ on each support, from the difference estimate and $\Re H\le C T_j^2$. The Cauchy transform of the area density $\bar\partial U$ extended by zero outside is uniformly $O(M)$, since the kernel $1/(\pi\zeta)$ is locally integrable and the sum of area norms is $O(M)$. This transform is continuous and tends to zero at infinity. Subtract it, apply the maximum principle on the domain and then restore it. This proves $|U|\le CM$ there. At the target point the omitted groups have sum $\le CMe^{-cT}$ because their radii are bounded below by a fixed positive constant. We conclude
$$
 |F_\phi(\delta T+i\mu)|\le CM e^{-cT}. \tag{E2}
$$
No $\beta>2$ condition entered this estimate.


## 4. From (E1)–(E2) to the local version of (K1)

For the inverse transform use the cutoff $\chi(l/T)\chi(\mu/T^2)$ with $\chi=1$ on $[-1,1]$, zero off $[-2,2]$ and the derivative bounds of §3 with exponent $\lambda_0$. It can be constructed by the summable convolution of kelvin.md §1, taking one derivative on each of the first $n$ box factors. At scale one the cutoff in $(k,l)$ is constant near zero, and $\mu=k\sqrt{k^2+l^2}$ is analytic with uniform Cauchy bounds on the compact transition region. The same derivative bounds hold for its composition. Indeed in an $n$-th order Taylor expansion of $\chi$ each normalized derivative through order $n$ costs at most $C^{n+1}\log^{\lambda_0 n}(e+n)$ and the coefficients of any power through $n$ of the nonconstant part of the analytic inner expansion cost at most $C_1^{n+1}$ by Cauchy on a fixed disk. Integration by parts as above gives, on imaginary shifts of size $\le c/T$, inverse kernels $K_T$ bounded by
$$
 C T^2\exp[-c\,T|y|/\log^{\lambda_0}(e+T|y|)] . \tag{E3}
$$

Use the difference of scales $2T,T$ for a high band. The support has $|l|\le C T$, $|\mu|\le C T^2$ and either $|l|\ge cT$ or $|\mu|\ge cT^2$. Split $l$ into bounded-overlap unit packets with the same derivative estimates. Such a partition is given by convolving the unit tiling indicators with one fixed nonnegative bump, reducing the tiling size for the desired support. For each packet change $k$ to $\mu$, using
$$
 k=\mu\,\left[(l^2+\sqrt{l^4+4\mu^2})/2\right]^{-1/2}.
$$
All factors $b,\partial_\mu k,k$ are analytic for $0\le-\Im\mu\le\delta T$ on the indicated supports and fixed small complex neighborhoods of the real $l$ packets. They have sizes $\le CT,C/T,CT$, respectively, by scaling and separation from the branch locus. At the complex spatial point $y+i\theta$, the exponential $e^{i(k,l)\cdot(y+i\theta)}$ there has size at most $\exp(C(1+|y|)+CT|\theta|)$, since $|\Im k|\le C$ by the derivative bounds. Consequently the product of these factors with the $l$ cutoff and packet is an admissible $\phi$ in §3 with $M\le C\exp(C(1+|y|)+CT|\theta|)$. Near a possible zero frequency the difference of cutoffs vanishes identically, so these bounds are only needed on the indicated supports and a small neighborhood.


For clarity split the difference of cutoff products as
$$
 [\chi(l/(2T))-\chi(l/T)]\chi(\mu/(4T^2))
 +\chi(l/T)[\chi(\mu/(4T^2))-\chi(\mu/T^2)].
$$
For each resulting function $\psi(\mu/T^2)$ use an almost analytic extension to $\mu=\mu_0-iy'T$, $0<y'\le\delta$. In scale-one variables $v+i\tau=\mu/T^2$ use
$$
 \widetilde\psi(v+i\tau)=
 \sum_{n\ge0}\frac{\psi^{(n)}(v)}{n!}(i\tau)^n
 \chi(C_2\tau\log^{\lambda_0}(e+n)).
$$
Take $C_2$ large enough that every term on its support is bounded by $C2^{-n}$. The extension preserves the real support and is bounded. Its $\bar\partial_\mu$ has modulus at most $C\exp[-\exp(c(T/y')^{1/\lambda_0})]$. In fact the derivatives on the formal series cancel except for differences between consecutive cutoffs and derivatives of these cutoffs. These occur only for $n\ge\exp(c_0|\tau|^{-1/\lambda_0})$ and cost at most a polynomial in $n$ times $2^{-n}$, after increasing $C_2$ once. The same estimates show $C^1$ matching at zero.

Contour displacement to $-\Im\mu=\delta T$ now costs the area integral of this error times the bounds in (E1), with $d\asymp y'$ on the support. Since $\lambda_0<\lambda$, the error absorbs (E1) and any polynomial factors and leaves $\exp(-cT)$ times the packet size $M$. The shifted line has the same estimate by (E2). The displacement can be done first at fixed real $l$ before integrating in $l$ and applying the packet estimates. Integrals for finite lists are classical on this region, away from zero. Along the top edge the transform is the Fourier transform of the pole part. The polynomial Fourier distribution has no high bands. Summing the $O(T)$ packets gives
$$
 |[(K_{2T}-K_T)*q](y+i\theta)|\le
 C\exp(C(1+|y|)+CT|\theta|-cT).
$$
Thus at $T=C_3(1+|y|)$ with large fixed $C_3$, the difference between $q$ and $K_T*q$ is bounded by $Ce^{-c'T}$ for $|\theta|\le c'/T$. At real points the equality by summation follows from Fourier inversion. For complex points use normal convergence and uniqueness on the real plane, since the original finite pole parts have a common strip by the positive lower bound on their radii.


The weight ratio at $y$ and $y'$ is bounded above by a polynomial in $1+T|y-y'|$ times $e^{\Phi(|y-y'|)}$ in either direction. This follows from the subadditivity in (K1) and
$1+|y'|\le(1+|y|)(1+|y-y'|)$. This cost is absorbed in (E3). Hence for unit norm
$$
 |q(y+i\theta)|\le C(1+|y|)v_*(y)^{-1},
 \qquad |\theta|\le c/(1+|y|).
$$
For the real norm estimate, Cauchy–Schwarz with the remaining integrable majorant in (E3) bounds $|v_*q|^2$ by a variable-scale convolution of $|v_*q|^2$ plus $Ce^{-c'T}$. The integral of the convolution kernel in $y$ over $|y_1|\le h/(1+|y|)$ is $O(h)$ uniformly in $y'$ for $0<h<1$. For $|y-y'|\le1$ the scales are comparable and scaling gives a strip of width $O(h)$. For $|y-y'|>1$ the majorant is bounded by $C(1+|y-y'|)^{-4}$ and the strip has width at most $2h$. The remainder has the same integral bound. Taking $h$ sufficiently small proves $\|v_*q\|_2\asymp\|Wq\|_2$, since outside this strip $v_*$ is bounded by a fixed multiple of the original Kelvin weight. These inequalities persist on the completion by local normal convergence. In the radial remainder estimate (K4) the real integral with $1/2\le t\le1$ uses Minkowski and $\|v_*(y)q(ty)\|_2\le C\|v_*q\|_2$, immediate by dilation. One should not use the pointwise bound with its extra factor $1+|y|$ to prove square integrability of the last near-diagonal term. In (K5) the analytic radius must also be reduced by a factor $1+R$ at large $R$.

## 5. Meaning of the optional center row

The extra $Q_*$ uses a genuine center point $P+(r/\rho_*)e_z$ and its exact functional is $r\partial_x\Re U_A$ there by lattice.md §5. Its homogeneous Taylor terms are legitimate by the identical mirror-invariance test in that section. If the nonlinear equations are solved by the uniform contraction and calibration in the main manuscript, the target on this row can be changed from zero to $r^J$ for a sufficiently large fixed $J$. The perturbation of the target functional is $r^J b_*$, of norm $O(r^J)$ by §§2–4. It vanishes on all pure polynomial rows, so all finite-degree normalizations are unchanged. It is independent of the auxiliary parameters and has zero derivative in the controls. Once $J$ is chosen larger than the finite powers charged to the constant defect, the same contraction and calibration apply, giving the nonzero actual center value $r^{J-1}$. This last application is conditional on the physical estimates of that manuscript, not a standalone construction of a scattered field from the auxiliary harmonic functions.
