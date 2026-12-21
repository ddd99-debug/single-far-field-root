# Recalibration of the entire first curvature response, including the outgoing terms

This MT author argument uses **extension-curvature.md** §§1–3, **extension-low.md** §1, and **extension-sum.md**. It concerns an old finite legal obstacle with a planar patch, a fixed phase, one physical incident plane and a prescribed nonzero quadratic wall direction. There are two different conclusions:

* In the unchanged planar Kelvin coordinates the curvature derivative is unbounded, even under the three-row feedback of (G1).
* After changing the test norm and transporting the height controls, the **affine expression in that curvature derivative** admits a right inverse independent of truncation degree. This includes every radial term of the fixed-frequency singular kernel and all contributions from the finite exterior.

The expression is made of first and second derivatives of the actual physical solution at the old material. Its inversion is not an inverse theorem at a new nonzero curvature. No bound on all higher curvature derivatives or on the finite curvature remainder is asserted.

## 1. Setup and main estimate

Use (F1) with $q_1=\Re(\eta q)$, and use the real quadratic direction $h$ of (G1) for any fixed symmetric matrix. Write $\mathcal Q$ for the real projected pressure map on physical graph heights, and use $L_{p,r}$ as in (F3). All controls will be smooth, supported in a fixed planar chart, flat at the center. For a pair of such controls define
$$
 \mathcal A_\epsilon(f,g)
   =D\mathcal Q(0)f+
                \epsilon\{D^2\mathcal Q(0)[h,f]+D\mathcal Q(0)g\}.
                                                                  \tag{J1}
$$
For example the braces arise by differentiating the response to a velocity $f+\epsilon g$ along the base displacement $\epsilon h$, at zero. Here $\epsilon$ is any bounded real scalar. We keep the frequency one and the single illumination throughout.

**Claim.** For sufficiently small $r>0$ there is an injective map $p\mapsto F_p$ of real test polynomials into explicitly given functions, with norm
$$
       \|p\|_*=\|W F_p\|_2,\qquad
       W=|\xi_1|^2 R^{(B-3)/2}e^{-\Psi(R)},\qquad R=|\xi|.
$$
Here $B,\Psi,\lambda$ are as in the Kelvin construction, with $\lambda>1$ and $B$ an even integer at least eight. There is a real linear selection $v\mapsto(f_v,g_v)$ of smooth controls, continuous from the completion into every fixed smooth norm for fixed $r$, such that
$$
 \left|-\frac{L_{p,r}(\mathcal A_\epsilon(f_v,g_v))}{b r}
                     -\langle F_p,F_v\rangle_{W^2}\right|
                         \le o(1)\|p\|_*\|v\|_* .                  \tag{J2}
$$
The error tends to zero with $r$, uniformly over polynomial degrees and bounded $\epsilon$. Hence for the completion of all polynomials, or the completion of any fixed subspace of tested polynomials, the normalized response map into the real dual is invertible with operator norm of the inverse at most two, by the Riesz identification and geometric series. The same bound holds upon simultaneous restriction to any finite block of tests and controls. Tests against a prescribed analytic pressure germ $g_0$ have $|L_{p,r}(g_0)|\le C_{g_0}r\|p\|_*$, by the compact estimate below and (F3)–(F5). Thus this bound concerns actual coefficient readouts, without assuming that the prescribed target is in the range.

## 2. The radial and angular singular terms to be calibrated

In a small planar patch put $Z=(Z_1,Z_2)$, $z=Z_1+iZ_2$, $\rho=|Z|$, $\xi=rZ/\rho^2$, $\theta=\arg z$, $R=r/\rho$. Write $\Lambda$ for the exterior Dirichlet-to-normal operator. We need the test functional for the real kernel of
$$
                      \Lambda-\epsilon\Lambda h\Lambda .
$$
Statements about kernels here are off the diagonal at the pole, applied to flat data. The local differential terms vanish on such data by continuity of every fixed jet. Analytic remainder kernels on fixed disks have tested bound $C r\|p\|_*$, as will follow from (J6).

For the first part the tested singular kernel is $r^{-2}R^3\mathcal V_r p$, where for a finite homogeneous sum $F=\sum_{k\ge0} F_k$ of nonnegative integer degrees
$$
     \mathcal V_r F=\sum_k F_k(\xi) S_{k+1}(\rho),\quad
     S_{k+1}(z)=\sum_{l\ge0}s_l(k)z^{2l},\quad
 s_l(k)=\frac{1}{2^l l!\prod_{j=0}^{l-1}(2k+1-2j)} .             \tag{J3}
$$
This follows from (K2)–(K3) and the same local half-sphere Green formula as in (F16). On the fixed outer hemisphere the test and first derivatives cost $C r\|p\|_*$ by (J6) and the proof of (K6). The field and its derivatives there for an input supported in a smaller disk are controlled by a constant times the input's $L^1$ norm by the separated Green formula. Thus the outer term has the required error size.

For the second part (G4) gives derivatives of orders zero and two of the real part of the two-dimensional outgoing fundamental solution $\Gamma$. After applying (F3), multiply this tested singular part, including $-\epsilon$, by $r^2/R^3$ to put it on the same scale as (J3). The result has the form
$$
    R^{-3}\left[
        a_0\,\Re\Gamma(\rho)
     +\sum_{m\ne0} a_m R^n e^{im\theta} B_n(\rho)\right],
              \qquad n=|m|,                                      \tag{J4}
$$
with finitely many angular modes and $a_{-m}=\overline{a_m}$. The $a_m$ depend linearly on the test, the scale and the chosen direction (including $\epsilon$). This is also a recipe for computing them: perform (F3)–(F5) on (G4), replace every pair $\partial_z\partial_{\bar z}$ on $\Gamma$ by $-1/4$ times the function, and use the leading pure derivatives of the logarithm in (F8). Thus each remaining derivative has a single angular order, and for $n\ge1$ the radial factor has leading coefficient one after taking out $R^n$. For every fixed $n\le2$ we have
$$
                 |a_m|\le C r^{3-n}\|p\|_* .
$$
Indeed the row of degree $k$ in (F3) supplies $r^{k+1}$ and $r^2$ comes from rescaling the kernel. Each pure derivative of the remaining fixed order $n$ costs $r^{-n}$ in extracting the leading term. The Taylor coefficient divisors are harmless. Before reduction to the pure derivative, the tangential derivative of order $(i,j)$ in (F5) costs the coefficient divisor $1/(i!j!)$. The number of terms per degree is polynomial, and (J6) below gives the needed ordinary coefficient bounds. This estimate on the low modes does not enter the proof of (J6).

For $n\ge3$ set $d_n=\lfloor(n-3)/2\rfloor$. The radial expansion is
$$
 B_n(\rho)=\sum_{l=0}^{d_n} b_{nl}\rho^{2l}
       +O(C^n \rho^{2d_n+2}(1+|\log\rho|)),\qquad
 b_{nl}=\frac{1}{4^l l!\prod_{j=1}^l(n-j)} .
$$
For $n=1,2$ it suffices that $B_n$ is bounded near zero. To check the expansion, pure derivatives of order $n$ on $z^l\log z$ for $l<n$ have the coefficient $(-1)^{n-l-1}l!(n-l-1)!$.
 Combine this with (F8) and normalize by $(-1)^n(n-1)!/(4\pi)$ for $\partial_z^n\Re\Gamma$. The omitted analytic power terms with $l<n$ vanish upon pure differentiation. For the terms starting at $l=n$ of both series use Cauchy estimates on disks of radius $\rho/4$ in the two independent complex coordinates. The normalization absorbs the factorial and leaves relative bound $C^n \rho^{2n}(1+|\log\rho|)$ for small $\rho$. This proves the stated estimates.

## 3. Construction of the joint norm

For $n\ge3$ set $t_{n0}=1$ and recursively
$$
       t_{nl}=b_{nl}-\sum_{j<l} t_{nj}s_{l-j}(n-3-2j),
                        \qquad l\le d_n .
$$
Then $|t_{nl}|\le 3^l$ by the displayed formulas, as each of the other coefficient arrays has magnitude at most one. Define
$$
  F_p=p+\sum_{|m|=n\ge3} a_m e^{im\theta} R^{n-3}
                     \sum_{l=0}^{d_n}t_{nl}(r/R)^{2l}.           \tag{J5}
$$
Here and below the sum ranges over all signed order indices $m$ with $n=|m|\ge3$. Each angular term has nonnegative integer homogeneous degree $k=n-3-2l$, strictly less than $n$. Since a homogeneous polynomial of degree $k$ has angular frequencies of absolute value at most $k$, its contribution cannot cancel these terms at the same degree. Distinct radial powers and angular modes are independent. This proves injectivity.

The key estimates, with $v_0$ for the regularized Kelvin weight $v$ of (K1) in the next display only, are
$$
 \begin{split}
    |F_p(z)| &\le C v_0(\xi)^{-1}\|p\|_*,
       \qquad R\ge1,\quad |z-\xi|\le c,\\
    \sup_{|z|\le A}|p(z)|&\le C_A\|p\|_* \quad (A\text{ fixed}),\\
    (2n+1)!!\,|a_m|&\le C_\delta\delta^n\|p\|_*
                             \quad(n\ge3,\ \delta>0).
 \end{split}                                                     \tag{J6}
$$
The powers and angular functions for complex arguments are given by the square root of the bilinear square and $(\xi_1\pm i\xi_2)/R$. We prove (J6) for arbitrary coefficients $a_m$ linearly independent of any relation to $p$, with the norm of their sum. This prevents using an estimate for a summand in its own, possibly much larger, weighted norm.

### Proof of (J6)

Use the proof of (H1)–(H6) in **extension-sum.md**, with $G=R^4 F_p$ and initially $M_0=\|(1+R)^{-4}v G\|_2$, where $v$ denotes the regularized weight of (K1). We detail each change for the lower radial powers. Since
$$
 \Delta[R^{n+1-2j} e^{im\theta}]
     =(1-2j)(2n+1-2j)R^{n-1-2j}e^{im\theta},
$$
all the required recursions hold as distributions, by the vanishing inner boundary terms since the powers stay positive. Thus in (H3) the term of angular order $m$ acquires the factor
$$
    1+\sum_{l=1}^{d_n}
        \frac{t_{nl}(-r^2|\omega|^2)^l}
                  {\prod_{j=0}^{l-1}(1-2j)(2n+1-2j)}
$$
away from frequency zero. On the test annulus $2\tau<|\omega|<4\tau$ its distance from one is below $1/2$ for sufficiently small $\tau$, uniformly when $r\le1$. The proof of (H4) by a harmonic monomial times a radial cutoff applies unchanged since the tested radial integral with positive weight retains at least half its leading size. This gives the last line of (J6) with $M_0$.

For the high Fourier tail in (H5) use each individual radial term and put $b'=n-2l\ge3$. The physical degree is $b'+1$ and the frequency homogeneity is $-b'-3$. For derivative order $j\le b'$ its high-frequency integral is bounded by $C^n |c_m|$, where $c_m$ is as in (H3). For $j>b'$ the direct derivative off zero has bound $C^{n+j+1}j!|a_m| R^{b'+1-j}$ by complex disks of radius a fixed fraction of $R$. Subtract the low-frequency convolution: for $j=b'+1$ convolve the direct bounded derivative, and for $j>b'+1$ use the compact-frequency integral because the differentiated Fourier term is homogeneous of degree above $-2$. These are exactly the two estimates of (H5), with extra factors $C^n$ absorbed by taking $\delta$ small. There are at most $n$ terms per signed angular frequency. Hence we have the same globally bounded high-frequency tail and the same analytic estimate on $R\ge1$. The strip comparison of §2 there now gives $M_0\le C\|p\|_*$.

To recover the polynomial use (H6) with all radial terms after convolution by the radial cutoff. Their derivatives of order $j<n$ vanish at zero by rotation covariance. For $j\ge n$ and $l>0$ we have $j>b'+1$, so the compact-frequency bound just given applies. For $l=0$ use the original proof of (H6), with $j=n,n+1$ handled by the integrable convolution of the direct derivative, using $j!|a_m|\le C^{j+1}M_0$. Thus the Taylor derivatives at zero of the entire low-frequency sum have bounds $C^{j+1}M_0$. Division by the monomial $(\xi_1+i\xi_2)^2(\xi_1-i\xi_2)^2$ as there gives the second line of (J6).

It follows also that for each homogeneous piece $(F_p)_k$ one has
$$
    \sup_{\theta}|(F_p)_k(\cos\theta,\sin\theta)|
                     \le C_A A^{-k}\|p\|_*
$$
for any fixed $A>1$, with the same estimate after allowing $\theta$ in any fixed horizontal strip. Indeed the polynomial part follows by (J6) and Cauchy. In the other terms $n\ge k+3$, so the extra factors $C^n$ from the angular frequencies and $t_{nl}$ are harmless by the last line of (J6). In particular $F_p$ is bounded near zero for real nonzero $R$, though its degree-zero terms may depend on angle.

## 4. Comparing the true singular kernel with the norm

On $R\ge r^{1-\beta}$ the operator (J3) has
$$
                  \|(\mathcal V_r-I) F_p\|_+
                          \le C r^{2\beta}\|p\|_* .             \tag{J7}
$$
Here the regularized norm is restricted to the indicated set. The proof of (K4) needs only the coefficient bounds just proved and the real evaluation bound of (J6). More explicitly, on $R\le2$ the error is $O((r/R)^2)\|p\|_*$. For $R\ge2$ the beta integral in (K4) sums over homogeneous **degrees** $k\ge j$ for radial power $j$, using $(F_p)_k(t\xi)=t^k(F_p)_k(\xi)$ for $t>0$. Polynomiality was not required. The low powers are estimated separately by the homogeneous coefficient bounds, and $F_p(t\xi)$ by (J6) for $tR\ge1$. This gives exactly the integrable bound there. In particular one need not pass through any estimate of the old polynomial norm in terms of the new norm.

By the triangular definition of $t_{nl}$, $\mathcal V_r$ applied to the angular terms in (J5) reproduces (J4) through radial power $2d_n$ at $n\ge3$. The remaining error per mode is bounded by
$$
 C^n |a_m|\,r^{2d_n+2}\,
                  R^{n-3-2d_n-2}(1+|\log(r/R)|) .
$$
Indeed use the previous estimate on $B_n$ and the absolutely convergent tail of the $S$ series at each $l\le d_n$. The exponent of $R$ is $-1$ or $-2$. Summing by (J6) gives $o(1)\|p\|_*$ in $\|\cdot\|_+$: the worst small-$R$ behavior before the logarithm is $C r^2 R^{-2}$ on this range. The three omitted absolute orders $0,1,2$ are bounded by $C(r^3 R^{-3}(1+|\log(r/R)|)+r^2R^{-2}+r R^{-1})\|p\|_*$ using §2. These too are $o(1)$ in that norm by polar integration above $r^{1-\beta}$. We have proved that the tested real singular density for $\Lambda-\epsilon\Lambda h\Lambda$ on $0<|Z|\le r^\beta$ has the form
$$
                r^{-2}R^3(F_p+E_p),\qquad
                         \|E_p\|_+=o(1)\|p\|_* .               \tag{J8}
$$
Here we separated fixed-disk analytic remainders whose tested kernels are $O(r)\|p\|_*$ in physical coordinates, as detailed in §2. The singular parts are real. The corresponding imaginary parts of $\Lambda$ and $\Lambda h\Lambda$ have only analytic remainders when applied to flat data and then evaluated on the inner disk as Taylor germs. For $\Lambda$ this follows by taking the imaginary part of the reflected free kernel and the analytic correction at the planar patch. For the second kernel use (F8) and (G4). Local differential terms, if retained, vanish on these flat data.

## 5. Transported controls and proof of (J2)

Put $q_h=\Re[\eta\Lambda(hq)]$ and take a smooth cutoff $\chi_*(|Z|/r^\beta)$ equal to one on the inner half-disk and zero beyond the indicated disk. Define the profiles with this common cutoff $\chi$ by
$$
     A_v(Z)=\frac{\chi}{b r}\xi_1^2 R^{B+2} e^{-2\Psi(R)}F_v(\xi),
               \qquad f_v=q_1 A_v,\quad g_v=q_h A_v .
$$
The factor $q_1$ retains the genuine old pressure zero in the input. The transport term uses the negative of its variation. In contrast, division by an unadjusted pressure could create a pole on its zero set.

For fixed $r$ the profiles are continuous linear maps to smooth flat heights by (J6) and the bounded homogeneous pieces on compact punctured disks. At infinity each fixed number of physical derivatives costs only a fixed polynomial in $R,r^{-1}$ times the decaying $e^{-\Psi}$ by Cauchy on the fixed complex neighborhoods. In particular the heights have a flat estimate with any fixed smaller exponent than the one in the height weight after this loss. Homogeneous piece estimates on bounded punctured annuli apply also to all fixed derivatives by the angular and radial expansions. These bounds extend the definition by completion without inserting nonpolynomial singular fields into physical space. Uniformly in $r$,
$$
         \|f_v\|_{L^1}\le C r^2\|v\|_* ,\qquad
         \|g_v\|_{L^1}\le C r\,\|v\|_* .
$$
Use $dZ=r^2 R^{-4}d\xi$, $|q_1|\le C r/R$ and bounded $q_h$; the small-$R$ powers are integrable even at $R=0$ because $B\ge8$. These are estimates on variations, not a finite-size wall deformation.

At the observed germ (F6) gives
$$
  -\mathcal A_\epsilon(f_v,g_v)
   =\Re\left\{\eta\left[
          (\Lambda-\epsilon\Lambda h\Lambda)(q f_v)
                -\epsilon\Lambda(f_v\Lambda(hq)-q g_v)\right]\right\}
$$
as an identity of Taylor series. The real projection of the density in the last term vanishes identically by the definitions. Its imaginary part feeds only the smooth analytic kernel in the neighborhood under consideration. The analytic remainders have tested contribution $O(r^2)\|p\|_*\|v\|_*$ by the two $L^1$ estimates and §2.

For the remaining real part insert (J8). Since $q_1=b r\,\xi_1/R^2+O(r^2/R^2)$, after dividing by $br$ the leading integral is
$$
                  \int \chi W^2(F_p+E_p)F_v\,d\xi .
$$
The density error from $q_1^2$ after this normalization is bounded in absolute value by
$$
             C R^{B-3}e^{-2\Psi(R)}
                    (r|\xi_1|^3+r^2 \xi_1^2).
$$
It costs $O(r)\|p\|_*\|v\|_*$ by Cauchy–Schwarz, since the regularized norms of $F_p,F_v$ are bounded by the estimates of §3. For $R\ge1$ this follows from the strip argument for $R^4F_p$; for $R<1$ use the bounded homogeneous expansion. The error with $E_p$ is $o(1)$ by (J8). The cutoff differs from one only for $R<2r^{1-\beta}$ where the homogeneous pieces give uniform boundedness and an integrable weight. This proves (J2).

## Limits of the result

The right inverse acts on the affine combination (J1) with the given transported velocities. It does not assert boundedness of the separate derivative in the old norm. It controls precisely one nonlocal correction kernel through all **radial** orders, using the two-dimensional Helmholtz equation of (G4). A second curvature variation can produce compositions with different singular kernels. Uniform estimates for the full response at an actual nonzero curvature, and compatibility of its independent rows with that moving wall, are not proved. This proof does not alter the endpoint exponent or produce a matched pair.
