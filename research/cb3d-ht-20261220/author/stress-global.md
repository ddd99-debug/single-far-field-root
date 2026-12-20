# Stress test of the inner-envelope construction and a finite-order extension

Author-side calculation for [spectrum-global.md](spectrum-global.md), principally §§2–6 and the real deformation interface of §§9–10. No verification was submitted. The construction concerns an actual inner-envelope Dirichlet field at the one prescribed unit plane. The original CB alternative is open.

**Outcome.** The weighted inverse survives the tests below. Its uniformity is over all longitudinal orders at a fixed finite target weight. It also permits **arbitrarily high prescribed finite smoothness** at the selected seam while keeping the two physical far fields unequal. A different geometry and a different inverse bound may be required for each requested regularity. This distinction matters for the sufficient smoothness hypothesis of [roots-inner.md](roots-inner.md).

Sections 6–9 also address the strengthened fixed-reference construction. They include a lower bound on normalized local mass under a geometric collar assumption, the extra attenuation through a housing of small channel volume, and a version with no fixed fluid passage to the axis.

Within §§1–5, section numbers and (G)-labels refer to the base calculation with real and imaginary weights $2,10/3$. We give an independent check of the operator estimates and of the changes needed at higher orders. We use the physical geometry and channel supply of §§7–10 as inputs, without claiming an independent complete review of those sections.

## 1. Normal sector and weighted inverse

Use the even-in-$x$ sector $|\theta|<3\pi/4$, $x=r\sin\theta$, $\rho=L-r\cos\theta$, with longitudinal coordinate $\varphi$ from $(z,y)=\rho(\cos\varphi,\sin\varphi)$. Its Dirichlet angular frequencies in the even subspace are
\[
  \nu_j=\frac{4j+2}{3},\qquad \chi_j(\theta)=\cos(\nu_j\theta)
                   \qquad(j=0,1,\ldots).
\]
For the longitudinal mode $\cos(n\varphi)$ the gauge $\sqrt\rho$ gives $\Delta_\perp+V_n$, where $V_n(\rho)=1+(1/4-n^2)/\rho^2$. This gauge is used only in annuli where $\rho$ is separated from zero. The chamber problem away from the edge is the ordinary three-dimensional one, including its axial regularity.

### 1.1. Which data are imposed

Fix $d>0$. In a sector rescaled to radius one set $t=-\log r$ and $F=r^2 f$. If $\sum_s s^{2-d}\|f\|_{L^\infty(r\asymp s)}<\infty$, then the sum of interval suprema of $e^{dt}F$ on intervals of length $\log 2$ is finite. For $w_j''-\nu_j^2 w_j=F_j$ and $\nu_j<d$, the only solution of order $O(e^{-dt})$ is
\[
             \int_t^\infty
                 \frac{\sinh(\nu_j(s-t))}{\nu_j}F_j(s)\,ds.
\]
Both the sign of the right side and uniqueness follow by differentiating twice and noting that neither homogeneous exponential is allowed. In particular the outer value of a low mode is determined, not also prescribed. For $\nu_j\ge d$ the ordinary Dirichlet kernel on the half-line has the minus sign in §2 of the base calculation. At $\nu_j=d$ the weighted recent and old contributions are bounded by the integral of $e^{ds}|F_j(s)|$; the limit of the weighted solution exists. Replacing the dyadic sum by a supremum would fail here, since a forcing $F_j=e^{-dt}$ gives a $t e^{-dt}$ term. At the strictly higher modes the weighted Green integral is controlled for large $j$ by $C/\{\nu_j(\nu_j-d)\}$ times the supremum of $e^{ds}F$, summable in $j$. Each of those weighted contributions tends to zero by splitting the source into a bounded initial interval and a small tail. The homogeneous series with bounded compatible data is bounded near $t=0$ by the maximum principle for the harmonic extension and has uniform decay after the first unit of $t$ by angular mode summation.

The potential on a sector of radius $\epsilon/(1+n)$ in rescaled variables is $O(\epsilon^2)$ uniformly in $n$. Its product with a function of weight $d$ has summed source norm at most $C_d\epsilon^2$ times the weighted supremum, since the remaining radial factor is $r^2$. Thus the prescribed-high-mode problem is invertible by a contraction for sufficiently small fixed $\epsilon$. There are as many missing real trace components as indices with $\nu_j<d$. Equality of the full traces of an actual energy solution and the weighted solution implies equality throughout this small sector by Dirichlet coercivity there. The weighted construction with the compatible data used here has finite energy. Near zero this follows by dyadic Caccioppoli or scaled gradient bounds with costs $O(r^{2d})$ in squared energy on an annulus, and at the outer arc the changed part of the Dirichlet data is only a finite sum of smooth zero-endpoint modes. This justifies the defect test also at a threshold $d=\nu_j$.

### 1.2. Frequency-uniform part

Let $\beta\ge2$ be a fixed weight. A unit source in the norm $Y_{\beta,n}$ gives an ordinary physical forcing bounded by $C r^{\beta-2}$ on its fixed support, since the gauge is bounded above and below there. For large $n$ set
\[
         W_n=n^{-2}(r^2+A^2/n^2)^{(\beta-2)/2}.
\]
All constants below may depend on the fixed weight. The bounds on first and second derivatives relative to $W_n$ are $C_\beta n/A$ and $C_\beta n^2/A^2$. For the physical radial operator the term $\rho^{-1}\partial_\rho$ contributes at most $C_\beta n W_n/(A\rho)$. Since the whole chamber has bounded $\rho$, choose $A$ large, then $n$ large, to dominate both errors and the unit potential by a fraction of $n^2W_n/\rho^2$. The result is a supersolution for the unit forcing. Comparison is on the physical mode before multiplication by $\sqrt\rho$. At the axis the regular nonconstant angular mode vanishes. One can compare first on $\rho>\delta$ and let $\delta\downarrow0$ for that fixed mode, since $W_n$ is positive and the mode continuous at the unforced regular axis, also at the smooth polar caps. For boundedly many $n$ the coercive chamber and a positive comparison function on its containing ball give the required supremum.

On $r\ge\epsilon/(1+n)$ one has $W_n\le C_{\beta,\epsilon}r^\beta$. This gives the correct normalized full trace at the rescaling radius. Inside that radius the construction of §1.1 controls all low defects after multiplication by $[(1+n)/\epsilon]^\beta$, and the full weighted supremum when they vanish. For the derivative bound use the local **three-dimensional** Schauder estimate for the mode times its exponential, in interior and boundary patches of radius comparable with the local annulus radius. Then there is no $n^2$ coefficient in the operator. The three-dimensional cylindrical chart has uniform scaled coefficients since $\rho$ is bounded below. The prescribed norm of the forcing includes its longitudinal oscillation. Bounds on overlapping patches imply the scaled Hölder bounds on the annulus, controlling more distant pairs by the supremum. This proves the uniform version of (G4) for each such $\beta$.

For the localization operator used in (G13), multiplication of a homogeneous mode by a cutoff in a fixed larger annulus and the coercive $c n^2$ term there give the estimate with factor $C/(nd)$ for a collar gap $d$. Taking order $n$ successive gaps of size $M/n$ for fixed large $M$ inside the available width gives $e^{-c n}$ decay. The constants are independent of that number of steps. Fixed-patch elliptic estimates then give the derivatives of the localized commutator. The scaled source norm on its support uses only finitely many fixed annuli, hence this works for every fixed larger $\beta$. The real and imaginary parts of the **homogeneous error** need no common phase. The two norms can be estimated separately after choosing an angular exponential weight below the localization exponent.

## 2. Increasing both weights

Fix an integer $k_0\ge0$ unrelated to the physical frequency. Take
\[
       P=3k_0+1,\qquad M=P+1,\qquad
       \beta_R=\nu_P=4k_0+2,\qquad
       \beta_I=\nu_M=4k_0+10/3.                                  \tag{S1}
\]
There are now $P$ real and $M$ imaginary lower defects for every longitudinal index, giving $2P+1$ real scalar conditions. We use the same number of real profile parameters per index. No positivity or lower singular-value bound is asserted uniformly as $P$ increases.

### 2.1. The reference field without assuming a full expansion

For either $\beta=\beta_R,\beta_I$ the small local sector construction with $n=0$, weight $d=\beta$ and outer high trace $\cos(\beta\theta)$ has leading coefficient $1+O_\beta(\epsilon^2)$ in the rescaled radius. The bound for the coefficient follows from the weighted solution estimate on its difference with the harmonic monomial, including the threshold limit. Normalize to coefficient one in the original radius.

Choose a still smaller matching sector and use the defect map on it at the auxiliary weight
\[
                              d=\beta+1/6 .
\]
This finite-dimensional map is continuous on the space of local homogeneous energy solutions in mass on a larger sector. Indeed the outer matching circle is at a positive radius, so its trace is controlled in supremum by ordinary interior and zero-face estimates on a slightly larger annulus. The high-trace solution and the finite lower projections are bounded operations as in §1.1. Two homogeneous functions with identical such defects differ by $O(r^{\beta+1/6})$. Thus no bookkeeping of logarithms caused by all *lower* modes of arbitrary approximants is required.

The duality argument in §2 of the base calculation approximates our local homogeneous solution in that larger mass norm by global chamber solutions with data on the open polar annuli. In detail an annihilating volume functional extends by zero, its coercive zero-wall adjoint solution has vanishing conormal as well as zero trace on the data patches, and continuation gives zero outside the tube because the complement there is connected. Against a local solution on an enlarged tube, a cutoff equal to one on the adjoint support permits the two weak pairings in opposite orders and gives zero. One can average over rotations and reflection of $x$ to retain precisely the reference symmetry. Since the defect images of the smooth cap data form a real linear subspace of a finite-dimensional space, the image is closed. Hence the identical defects can be obtained exactly with supported smooth real data for each phase. This realizes the required leading order and coefficient in both components of the reference. Those cap data are intermediate reference data only.

For each of these improved solutions $u_\beta^0$ one has
\[
 u_\beta^0=r^\beta\cos(\beta\theta)
   +d_\beta r^{\beta+4/3}\cos((\beta+4/3)\theta)
   -\frac{V_0(L)}{4(\beta+1)}r^{\beta+2}\cos(\beta\theta)
   +o(r^{\beta+2}).                                               \tag{S2}
\]
Here and below the stated remainders also hold for scaled first derivatives up to the open rays. To check this, put the bounded potential times the solution on the right of the angular equations. A source $O(r^\beta)$ gives all the homogeneous powers below $\beta+2$ and an $O(r^{\beta+2})$ remainder by splitting the Green integrals, since $\beta+2$ is not an angular frequency. The assumed order excludes all powers below $\beta$. The constant potential on the leading term is cancelled by the indicated particular term since $(\beta+2)^2-\beta^2=4(\beta+1)$. The remaining forcing is $O(r^{\beta+1})$, and one may now take the remainder weight $\beta+2+\eta$ for fixed $0<\eta<1/3$ below the next angular exponent. Scaled annular estimates for the subtracted equation give the derivative bounds, including second derivatives and scaled Hölder estimates. This argument is independent of the number of suppressed lower modes.

### 2.2. Higher singular duals and the logarithmic resonances

Fix a longitudinal frequency $n$ and any one of the needed angular frequencies $\nu=\nu_j$, $0\le j<M$. In a small wedge write
\[
            V_n(L-r\cos\theta)=\sum_{l\ge0}r^l V_{l,n}(\theta).
\]
These are smooth even coefficients, with $V_{0,n}=V_n(L)$. Build a finite singular parametrix
\[
           Z_{\rm app}=\sum_{k=0}^{K} r^{k-\nu}Q_k(\log r,\theta),
                \qquad K>\nu+4,
\]
where each $Q_k$ is a polynomial in the first variable $t$ with smooth even Dirichlet angular coefficients. Put $Q_0=\cos(\nu\theta)$, $Q_1=0$, and solve
\[
    \big[\partial_\theta^2+(\partial_t+k-\nu)^2\big]Q_k
         =-\sum_{l=0}^{k-2}V_{l,n}(\theta)Q_{k-2-l},
                        \qquad 2\le k\le K.                       \tag{S3}
\]
This is possible without selecting any homogeneous negative powers other than the starting power. Indeed on the angular complement of the kernel of $\partial_\theta^2+(k-\nu)^2$ solve successively from the highest polynomial coefficient downwards. The Dirichlet angular inverse on that complement takes smooth data to smooth functions by the ordinary one-dimensional equation. If an angular kernel occurs, $|k-\nu|$ is a positive angular eigenfrequency. On that projection solve $(\partial_t^2+2(k-\nu)\partial_t)q=p(t)$ for a polynomial, taking its constant coefficient zero. The equation for $q'$ is triangular with nonzero constant diagonal $2(k-\nu)$. At $k=\nu$ the angular operator is invertible, since zero is not a Dirichlet frequency. These steps allow logarithms from genuine higher resonances.

Crucially
\[
                 Q_2=-\frac{V_n(L)}{4(1-\nu)}\cos(\nu\theta).
\]
The denominator is never zero. Even if some other angular eigenfrequency were resonant, the right side at $k=2$ is purely the original angular mode and the displayed solution is valid. Every term $k\ge3$, including any finite logarithmic power, is strictly $o(r^2)$ relative to the leading singular radial factor.

Cut the parametrix off inside the gauge collar. Its residual under (G2) is $O(r^{K-1-\nu}(1+|\log r|)^J)$ near zero for some finite $J$, by (S3), with the remaining cutoff terms smooth away from the edge. This is an ordinary mass source. Divide by the gauge on its support, insert the longitudinal mode and solve for the opposite-source zero-Dirichlet energy correction on the whole chamber. This construction uses the residual in the **punctured** domain. It does not claim the negative powers themselves are energy functions or that their full distributional derivatives through the edge vanish. Regularity at the chamber axis is supplied by the actual three-dimensional correction.

The energy correction, in gauge, has order $O(r^{2/3})$. Apply the small-sector comparison with $d=2/3$ and no suppressed powers to its smooth trace on the matching arc. Its residual satisfies the summed condition, so the weighted solution agrees with the energy solution. For $\nu=2/3$ the correction further has form $c_n r^{2/3}\cos(2\theta/3)+o(r^{4/3})$, by the same Green splitting applied to the residual plus the bounded potential times the correction. For all larger $\nu$ the order $2/3$ is already $o(r^{2-\nu})$. Annular estimates again give the same statements for scaled first derivatives. Thus the resulting homogeneous singular dual satisfies, at fixed $n$,
\[
 Z_{\nu,n}=r^{-\nu}\left[
   \cos(\nu\theta)
   \left(1+\mathbf1_{\{\nu=2/3\}}c_n r^{4/3}
                 -\frac{V_n(L)}{4(1-\nu)}r^2\right)+o(r^2)\right].  \tag{S4}
\]
This locates the regular $2/3$ correction exactly and shows why the higher logarithmic terms do not pollute the first comparison. For arbitrarily large $\nu$ it would be incorrect just to subtract the two displayed singular powers and assert a finite-energy residual. The remaining terms of (S3) are used before taking that correction.

### 2.3. Fixed-frequency rank with one real velocity

For a real displacement of the two straight faces, equal normal velocities on the reflected pair and factor $\cos(n\varphi)$, use a profile compactly supported in $0<r<s_1/2$. The Eulerian response to each reference component has boundary value $-h\partial_\nu u_\beta^0$ with the same real normal speed $h$. The material derivative differs by $\sqrt\rho\,H\cdot\nabla(u_\beta^0/\sqrt\rho)$, which vanishes near zero for such profiles. This follows by differentiating the pullback identity, with the original operator applied to the transport term cancelling the differentiated operator on the reference solution. The division by $\sqrt\rho$ in the second factor produces no extra wall term because the reference trace is zero.

If all low defects of the material responses vanish, the Eulerian responses have the respective orders $\beta_R,\beta_I$ near zero. Pair each component with its lower duals (S4) by Green's formula outside $r=\epsilon'$. The omitted flux is $O((\epsilon')^{\beta-\nu})$, tending to zero since these are strictly lower frequencies. The only wall terms are at the velocity support, and the reflected rays give equal contributions. Both gauge factors cancel the physical $\rho$ in the wall area element. The products of normal derivatives below therefore use radial measure $dr$, up to nonzero constants independent of the point on a ray. This is a kernel inclusion from the defects to the pairings, sufficient for rank. It does not require the matching-sector radius to lie below every fixed finite-frequency displacement support.

For each pair $(\beta,\nu)$ in the list, normalize the nonzero leading factor of the product of normal derivatives to one. Equations (S2), (S4) give its expansion
\[
        r^{\beta-\nu-2}
           \left(1+c_{\beta,\nu}r^{4/3}
              + T_{\beta,\nu} r^2+o(r^2)\right),
       \qquad
        T_{\beta,\nu}=
             -\frac{V_0(L)}{4(\beta+1)}
             -\frac{V_n(L)}{4(1-\nu)}.                             \tag{S5}
\]
The unspecified coefficient can depend on $n$. In particular **no relative $2/3$ term** occurs. On each straight ray the normal derivative is $\pm r^{-1}\partial_\theta$, so the particular corrections parallel to the leading angular modes contribute their displayed factors without a further radial multiplier.

The leading exponents are $4l/3-2$ for $l=1,\ldots,M$. For $l\le P$ two rows have this leading exponent, the real row with $j=P-l$ and the imaginary row with $j+1=M-l$. The largest group consists of a single imaginary row. Assume an identically vanishing linear combination on a short ray interval $0<r<s$. Take the smallest exponent with surviving coefficients. A singleton is impossible. In a pair the coefficients must be opposites. Other rows begin at least $4/3$ later, so they may affect the relative $4/3$ coefficient but cannot affect the relative **two** coefficient, by the absence of relative $2/3$ terms in (S5). The two normalized coefficients of order two would therefore have to coincide. Their difference, multiplied by four, is
\[
 \begin{split}
   a V_0(L)+b_j V_n(L),\qquad
   a&=\frac1{\beta_I+1}-\frac1{\beta_R+1},\\
   b_j&=\frac1{1-\nu_{j+1}}-\frac1{1-\nu_j}. 
 \end{split}                                                       \tag{S6}
\]
This never vanishes for the given $0<L<1/5$. In fact $a<0$ and $|a|\le4/39$. For $j=0$ we have $b_0=-4$, so the sum is negative if $n=0$, and positive for $n\ge1$ since $V_n<-2V_0$ in the specified range. For $j\ge1$ we have $b_j>0$ and $b_j>|a|$, as is seen by comparing the denominators
$(\nu_j-1)(\nu_{j+1}-1)$ and $(\beta_R+1)(\beta_I+1)$ with the same numerator $4/3$. Thus the sum is positive for $n=0$ and negative otherwise. For $P=1$, division of (S6) by four recovers exactly $-V_0/39-V_n$.

This contradiction proves independence of all $P+M$ row functionals on a single space of real compact profiles. Kernel inclusion makes the defect map onto the real row space, so finitely many real controls can be chosen at each fixed frequency. A radial velocity rather than normal velocity only changes the common nonzero projection on the two straight rays.

### 2.4. Uniform large-frequency rank

Use radial velocities $r b(nr)\cos(n\varphi)$ on both rays with real $b\in C_c^\infty(1,2)$. At $n$ large the supports lie inside $r<s_1/2$, above the defect arc. In the variable $t=nr$ multiply each response by $n^\beta$. The boundary data tend to a fixed nonzero real multiple of $t^\beta b(t)$, by (S2). The scaled meridional equation tends on compact annuli to
\[
                       (\Delta_\perp-L^{-2})v=0.
\]
At each fixed $\beta$ the scaled physical solutions are uniformly bounded by the maximum principle for the high-$n$ physical mode. The support lies where the gauge is bounded away from zero. Multiplying by the gauge on the rest of the chamber preserves an upper bound. Limits up to the straight sides on compact annuli follow by elliptic estimates. Uniqueness in the infinite wedge follows from the angular ODE: a zero-side bounded homogeneous solution would have only the regular $I_\nu$ mode at zero, and this grows at infinity. Equivalently the decaying $K_\nu$ solution is unbounded at zero. Thus the convergence holds without an extra subsequence condition on the data.

The material and Eulerian solutions agree on the small defect sector because the ideal profile vanishes there. On that sector the uniformly convergent weighted iteration from §1.1 passes to its constant-potential limit. In the limit a prescribed higher mode cannot generate lower modes. The defect therefore reads off a nonzero multiple of the lower regular value at $t=\epsilon$, with the fixed factor $\epsilon^{-\beta}$ coming from the original normalization. The projection of the side data in the angular equation has nonzero coefficient proportional to $t^{\beta-2}b(t)$, by integration by parts, since the two angular endpoint derivatives of $\cos(\nu\theta)$ are nonzero and opposite. The radial Green kernel below the support is a constant times $I_\nu(\epsilon/L)K_\nu(t/L)$ against $t\,dt$. The limiting rows against the one real profile $b(t)\,dt$ are consequently proportional to
\[
 \begin{array}{ll}
        t^{\beta_R-1}K_{\nu_j}(t/L), &0\le j<P,\\
        t^{\beta_I-1}K_{\nu_j}(t/L), &0\le j<M .
 \end{array}                                                       \tag{S7}
\]

For completeness the required large-argument expansion follows from the positive integral
$K_\nu(x)=\int_0^\infty e^{-x\cosh v}\cosh(\nu v)\,dv$. Set $s=x(\cosh v-1)$. Then
\[
  K_\nu(x)=\frac{e^{-x}}{\sqrt{2x}}
       \int_0^\infty e^{-s}s^{-1/2}
        \frac{\cosh(\nu\,\operatorname{arcosh}(1+s/x))}
             {\sqrt{1+s/(2x)}}\,ds .
\]
The fraction as a function of $y=s/x$ is analytic at zero, since $\operatorname{arcosh}(1+y)^2=2y+O(y^2)$ is analytic there by inversion of $\cosh(\sqrt u)-1$. The coefficient of $y^l$ is a polynomial in $\nu^2$ of degree exactly $l$ with leading coefficient $2^l/(2l)!$. Indeed the numerator series in the squared inverse has exactly this top contribution and the denominator has constant term one. For each fixed finite number of terms one may integrate the Taylor expansion for $s<c x$ with a remainder bounded by the next power. The tail $s\ge c x$ is exponentially small up to a polynomial in $x$, since the fraction grows at most polynomially in $1+y$ at fixed $\nu$. It follows that
\[
 K_\nu(x)=e^{-x}\sqrt{\frac{\pi}{2x}}
       \left(\sum_{l=0}^{N-1} p_l(\nu^2)x^{-l}+O(x^{-N})\right),
\]
where $p_l$ has degree $l$ with leading coefficient
$2^l\Gamma(l+1/2)/((2l)!\sqrt\pi)\ne0$.

Within each group of (S7), the first as many coefficients as rows form a nonsingular evaluation matrix by the Vandermonde determinant at distinct $\nu_j^2$. Every nonzero combination in that group thus has a first nonzero asymptotic power after removal of the common exponential and square-root factor. Between the two groups the exponents differ by $4/3$ modulo integers, so these first nonzero powers cannot cancel. Analyticity for positive $t$ shows independence even on $(1,2)$. This subsumes the original three rows (G8). Selecting $P+M$ fixed real compact test profiles with invertible limiting matrix gives uniformly bounded inverses at sufficiently large $n$, by convergence of the finitely many entries. Section 2.3 treats the finite residual list.

## 3. Real velocities and the nonlinear map

### 3.1. What the weighted norms guarantee

On a dyadic annulus of radius $s$ put
\[
       h_s=s^{-1}\|H\|_{C_s^{2,\gamma}},\qquad
       u_s=s^{-\beta}\|u\|_{C_s^{2,\gamma}}.
\]
Here the notation first applies to a single complete angular mode, including its exponential. The quantity $s^{-1}$ converts the physical displacement to a displacement on a unit annulus. Under conjugation and the pulled-back equation, the coefficient differences on that unit annulus are analytic functions of the scaled displacement and first derivatives, with terms linear in the second derivatives and coefficients analytic in the lower jets. Their vanishing at zero gives, for the source difference, a bound by $C h_s u_s$ in the scaled norm $s^{2-\beta}C_s^{0,\gamma}$ and a quadratic remainder $C h_s^2 u_s$. The cylindrical coefficients and gauge are controlled since the whole annulus lies at positive cylindrical radius. One may use cylindrical components and their bounded connection coefficients to avoid treating the frame as an extra independent Fourier series.

For full angular series expand products by convolution and use $e^{\tau|j+l|}\le e^{\tau|j|}e^{\tau|l|}$. At least one displacement factor supplies an annulus **sum**, while the field supplies an annulus supremum. This gives (G11) and local Lipschitz bounds in both weights. The change of coordinates and the differential operator are real. Otherwise the term from a real component of weight $\beta_R$ could fail to take values in the imaginary space of weight $\beta_I$. The non-real part of the true outgoing inverse is treated by localization of a homogeneous solution in (G13), not by applying this componentwise lower-order argument to that inverse.

The abstract norm (G10) by itself does **not** imply a $C^2$ or analytic wall. A cutoff times $r^{1+\delta}$, $0<\delta<1$, with a smooth angular factor nonzero on a face, is a countertest. Its norm is finite since $\sum_s s^\delta<\infty$, but its ordinary second derivative is unbounded near the edge. This is relevant to any change of the preliminary displacement class. In the actual construction the analytic profiles vanish at least to order four along the straightening variable and the preliminary wall deviation is of order at least six, with all the fixed higher derivatives available on the wall itself. Multiplying by a smooth angular cutoff in the bulk loses powers on differentiation but still leaves a $C^2$ coordinate change. The coordinate change is not required to have the high physical wall regularity. At higher orders one must take derivatives of the **actual solution in the physical fluid** to recover regularity, as done in §4 below.

### 3.2. Approximation and the seam interface

The compact controls for the finitely many low orders may be selected inside $r<s_1/2$ by §2.3. Thus the physical collar cutoff need not change their normal data. For high orders the same compact velocity on each ray can be written as $\xi b(n\xi)$, $\xi=-\sqrt2 x$, with odd extension of $b$. For the bulk extension use the angular cutoff near both rays where $|\xi|\asymp r$. On $r\le\epsilon/(1+n)$ the ideal compact profile then vanishes if $\sqrt2\epsilon<1$. Real entire odd approximants of exponential type with $b'(0)=0$ are obtained by truncating the Fourier transform with even smooth cutoffs and correcting that one derivative. The convergence is in all fixed Schwartz seminorms. In particular for $ns\le1$ the difference of the summands in (G10), after division by the scalar mode coefficient, is at most $C\varepsilon (ns)^3$, using vanishing through degree two and small derivatives through degree three. For $ns\ge1$ it is bounded by $C\varepsilon (ns)^{-2}$ by taking enough decay seminorms. These bounds include the scaled Hölder derivatives. The radial part of $P_n$ in (G9) has supremum at most one on the real collar, and scaled derivatives through order three cost at most a fixed power of $1+ns$. These estimates are summable uniformly in $n$. The number of columns per mode is a fixed finite $P+M$ even in the generalized construction.

The radial and vector factors of (G9) before analytic approximation leave the compact-profile limiting matrices unchanged because they converge smoothly to the unweighted factors on $nr\in[1,2]$. At the finite low orders one first divides out their nonzero wall factors on the compact supports. Small analytic preparation errors in (G10) then preserve uniform invertibility by (G4), (G11) and the Neumann estimate. The profile ceasing to vanish on the small defect sector after approximation is harmless: the limiting trace calculation was only used for the compact profiles, and this perturbation is estimated in the full source norm.

At the actual preliminary wall, write its deviation on the inner collar as $e(x,\varphi)=O(|x|^p)$, $p\ge6$, with the same scaled bounds up to order three on a strip wider than $\tau$. From
\[
        f(\rho)=\log(\rho/L)-(\rho^2-L^2)/(2L^2)
\]
one has $f'(L)=0$, $f''(L)=-2/L^2$, $f(L+|x|)\le-c x^2$. The error $f(L+|x|+e)-f(L+|x|)$ and its scaled derivatives are $O(|x|^{p+1})$. On the entire interpolation segment the real part remains bounded above by $-c x^2/2$ after shrinking the collar. The difference of the two radial exponentials, including scaled derivatives through order three, is bounded by
\[
          C n |x|^{p+1}(1+n x^2)^3 e^{-c n x^2/2}
                    \le C' |x|^{p-1}.
\]
This applies to the multiplier **before** inserting $\cos(n\varphi)$. Cauchy estimates or shifting the angular contour in the wider strip gives an absolutely summable bound on its shifted Fourier coefficients with the desired weight and fixed derivative factors. The carrier itself costs the prescribed $e^{\tau n}$ and powers of $1+n|x|$, allowed by the real Schwartz bounds on the profiles. The correction is therefore small as an operator into (G10), even though a naive exponential estimate on the perturbed radius could have lost the angular weight. This uses the sign of the quadratic term of $f$.

The physical left-wall cutoff is evaluated at $\sqrt2|x|$ on the reference ray. For the extension into the bulk use the cutoff at $r$, with the angular multiplier described above. The two prescriptions coincide exactly on the reference ray. Using $\sqrt2|x|$ as the only radial cutoff throughout the bulk would allow some $|x|<r/\sqrt2$ points to extend outside $r<s_1$. Near the seam the cutoff equals one in either prescription. The analytic expression used on the continued exterior wall therefore agrees with the expression on the adjacent inner wall. At the second seam it is flat by the factor $D$, which need only be analytic in the **open** exterior face and near the first seam. Analyticity of the joined wall at both seams is not needed.

### 3.3. Genuine inverse before normalization

For the diagonal family the block operator $BL$ is an isomorphism on the exponentially weighted real mode sequences, since the per-mode bounds on it and its inverse are uniform. Given a source $f$ choose $\mathbf a=-(BL)^{-1} Bf$. The combined source $f+L\mathbf a$ has zero defects. Only this combined source is fed through the estimate of $P$ into $X$, so no bounded map $P:Y\to X$ on arbitrary sources is presumed. With localization of the true inverse discrepancy as in (G13), the fixed point (G14) then follows algebraically from
\[
    w=P\big(f_0+(I+K)S(H,u^0+w)\big)
\]
on the collar: subtract $L\mathbf a$ inside the argument of the right inverse. The term $K L\mathbf a$ is retained. Every input to $K$ is supported in the prescribed small collar. The source discrepancy $K$ couples the phases only after homogeneous localization to the larger annulus.

Uniform smallness of the true inverse discrepancy for unit compact sources in mass gives smallness in these norms through §1.2, since $Y$ controls the mass of each test source and the discrepancy solves a homogeneous equation throughout the larger tube. No division by $\sigma$ is made in that inverse estimate. Division by the positive scale applies only to the incident solution and the supply of $f_0$. The choice of tolerances in the contraction may depend on the two weights, the new real reference solution, and the number of controls. At each fixed choice, the chamber excitation and the subsequent small smooth geometric adjustments in §§7–10 of the base calculation ask only for arbitrarily small **fixed** errors of this type. They do not require a tolerance uniform in the prescribed differentiability order. This is the relevant interface to the true radiation problem.

## 4. Consequence for every prescribed finite smoothness order

Subject to the physical supply and assembly of §§7–10 of the base calculation, take any finite integer $N\ge0$ and choose $k_0$ with $\beta_R=4k_0+2>N$. Use (S1) and the $P+M$ real controls at each mode. The resulting true inner-envelope field of the newly selected geometry has, with a positive scale $\sigma$,
\[
 \begin{split}
    \sigma^{-1}\sqrt\rho\,\Re U_C
       &= r^{\beta_R}a(\varphi)\cos(\beta_R\theta)+o(r^{\beta_R}),\\
    \sigma^{-1}\sqrt\rho\,\Im U_C
       &= r^{\beta_I}b(\varphi)\cos(\beta_I\theta)+o(r^{\beta_I}),
 \end{split}                                                       \tag{S8}
\]
where both coefficients are positive on the whole circle. The assertions are on closed angular subintervals of the open tangent wedge, with the corresponding absolute upper bounds everywhere up to the actual walls. In fact the threshold coefficient limits of §1.1 pass through the mode sum by its weighted summable majorant. The norm of the contraction correction can be taken small relative to the two normalized leading coefficients. The pullback is $o(r)$ away from the identity uniformly and the gauge ratios tend to one. Thus the leading coefficients in the physical coordinates have the same limits. No multiplication of the incident plane by the reporting scale is involved after returning to the true solution.

Here is why (S8) gives full one-sided $C^N$ regularity in a neighborhood of the edge, a stronger statement than smooth dependence of the coefficients on the longitudinal variable. In physical space take successively smaller annuli of distance comparable with $r$ to the edge. The wall germs are fixed smooth faces meeting transversely. A ball of radius $c r$ on such an annulus meets at most one wall if $c$ is sufficiently small. Indeed simultaneous distance $O(c r)$ to both faces implies distance $O(c r)$ to their transverse intersection by the local defining coordinates. Scaled boundary charts in these balls have uniformly bounded derivatives of every **fixed** order by the physical smoothness of the walls. Interior estimates and the corresponding homogeneous zero-Dirichlet boundary estimates on a smaller ball give, for $0\le j\le N$,
\[
             |\nabla^j U_C|\le C_{j,\text{geometry}} r^{\beta_R-j}.
\]
For example one can rescale to a fixed radius, apply successively the local elliptic estimates with zero boundary data and smooth uniformly bounded coefficients, and rescale back. The upper bound on the field in the larger ball is $O(r^{\beta_R})$ by the full weighted construction. This argument makes no high-derivative claim for the artificial angular cutoff in the pullback. All the indicated derivatives extend continuously to the edge with zero value. This is the one-sided smoothness convention of roots-inner.md at finite order.

These materials have **unequal far fields**. The two own exteriors overlap in the connected exterior of the union envelope in the assembled construction. At equal far fields the two genuine solutions would coincide there by outgoing uniqueness and continuation. They would glue on the union of their own exteriors to the true inner-envelope field, since that union is the exterior of the intersection in this transverse geometry and the two inner face traces are zero. Along the ray $\theta=0$ near the edge, in the common fluid, the restriction of the imaginary part of the smooth own solution would then have a Taylor expansion through degree $\lceil\beta_I\rceil$. The lower Taylor coefficients must all vanish by (S8), which would bound its size by $O(r^{\lceil\beta_I\rceil})$. This contradicts the positive coefficient at the genuinely nonintegral exponent $\beta_I=4k_0+10/3$. The same argument shows that the true inner-envelope solution itself does not have that higher smoothness at the edge.

Thus the implication from one-sided smoothness of every order in roots-inner.md cannot in general be replaced by any prescribed finite smoothness assumption, even with the analytic orthogonal wall germs, the connected exterior continuation, and the actual unit incident plane. This is a family indexed by $N$. In particular the procedure neither constructs a smooth-to-all-orders example nor yields a compact sequence of legal pairs with uniform inverse, geometric, transmission or lower-amplitude estimates as $N\to\infty$.

## 5. Remaining tests and limitations

* If a third phase-coupling term had appeared in the **real** local differential operator, the two different weights in (S1) would not be preserved by the simple product argument. Genuine coupling occurs only through the localized exterior operator and the supplied background field. This distinction is used in (G14).
* Setting only the first few angular Fourier modes to zero, or replacing the summable dyadic norm at threshold by a supremum, does not prove (S8). At each chosen transverse order the construction solves the whole infinite longitudinal array.
* The rank computation here says nothing about a uniformly bounded family as the target exponent increases. In particular the finite Vandermonde matrices, the choice of $\epsilon$, the analytic profile approximations and the physical scale may all deteriorate. There is no passage from finite cancellation to a solution of the original inverse problem.

## 6. The stronger fixed-reference variant of §11

The later §11 of spectrum-global.md keeps a nondegenerate analytic two-phase reference rather than increasing both leading orders as in §§2–4 above. Here are additional checks for that version. Write $S,T$ for its parabolic variables,
\[
      \rho=ST,\qquad x=(S^2-T^2)/2,\qquad
      h=S^2+T^2,\qquad g=\sqrt\rho .
\]
Use the radius $r$ and angle $\theta$ of the **coordinate** plane centered at $S=T=\sqrt L$, with the negative diagonal as $\theta=0$. The Euclidean meridional lengths are multiplied by $\sqrt h$. Both $h$ and $g$ are uniformly invertible in the collar. The left ray is $S=\sqrt L,\ T=\sqrt L+r$, so $-x=\sqrt L\,r+r^2/2$, and $\rho^2=L(L-2x)$. In particular $r$ is Euclidean length in the coordinate chart rather than physical arclength. The two-dimensional conformal change gives the gauged modal operator
\[
   \Delta_{S,T}+V_n^*,\qquad
   V_n^*=S^2+T^2+(1/4-n^2)(S^{-2}+T^{-2}),\qquad
   W_n=V_n^*(\sqrt L,\sqrt L)=2L V_n(L).
\]
The area factor $h$ cancels in the meridional equation paired against volume tests. For boundary pairings the normal arclength factor and normal derivative factor cancel for the Green test, leaving any velocity conversion common to the two phases.

For $p_\lambda''+(f_0-\lambda)p_\lambda=0$ with its unit initial slope and zero initial value at $\sqrt L$, the degree-three term of its power series has coefficient $(\lambda-f_0(\sqrt L))/6$. The degree-five term has top $\lambda^2$ coefficient $1/120$. The symmetrized products at parameters $1,-1$ minus the zero-parameter product have leading term
\[
       (u^5v+uv^5)/120-u^3v^3/36,\qquad
       u=S-\sqrt L,\quad v=T-\sqrt L .
\]
This polynomial is harmonic and nonzero. The first product starts with $uv=r^2\cos(2\theta)/2$. The selected fields thus genuinely start at $p=2,6$. The analytic Taylor terms of relative degrees one and two are as used in §11.1. No homogeneous even transverse Dirichlet polynomial of the corresponding degrees is available. The finite auxiliary defect argument of §2.1 above equally applies to prescribing such a reference through a much higher target weight $d$.

### 6.1. Reweighted nonlinear products

At a fixed $d>8$ let $N_n=1+|n|$ for a signed Fourier index, and use $N_n^{p-d}$ times the $X_d,Y_d$ norms for the unknown differences and sources in phase $p=2,6$. Both the source and solution in (G4) are rescaled identically. For a displacement of scaled size $h_s$ at frequency $n$ and annulus $s$, the source acting on the fixed axisymmetric order-$p$ reference costs at most
\[
               C h_s (N_n s)^{p-d}
                   \le C h_s\max(1,(N_n s)^{2-d}).
\]
The axisymmetric reference does not itself have to belong to the difference space. Multiplication of a reweighted factor by an ordinary analytic factor of frequency $m$ costs at most
\[
       (N_n/N_{n+m})^{d-p}
                    \exp[-\tau(|n|+|m|-|n+m|)] .
\]
For equal signs the ratio is at most one. Otherwise $N_n/N_{n+m}\le1+2\min(|n|,|m|)$, and the exponential is $e^{-2\tau\min(|n|,|m|)}$. This is uniformly bounded at fixed $d,\tau$. For the perturbed profiles in (G20) use also
\[
 \frac{\max(1,(N_{n+m}s)^{2-d})}{\max(1,(N_ns)^{2-d})}
                  \le\max(1,(N_n/N_{n+m})^{d-2}).
\]
The same Fourier product estimate follows. These inequalities control repeated products with the ordinary analytic norm on the other factors, with constants raised at most to the number of factors. The inverse-Jacobian series converges on a sufficiently small ball. In particular the two-frequency interaction $m=-n$ at arbitrarily high $n$ does not cause a loss, even though the output frequency is zero. Taking the vanishing order of the odd velocity profiles greater than $d+5$ preserves the summability of the small-annulus series with the additional factor in (G20). The real displacements still preserve the phases in the local operator.

### 6.2. Rank check

The expansion (S4) holds with $W_n$ in place of $V_n(L)$ by the same construction. For the two starting orders $2,6$ the leading kernel powers $p-2-\nu_j$ coincide only for $(2,j)$ and $(6,j+3)$. The difference of the relative second coefficients of these two rows is
\[
             -W_0/21+ W_n/((\nu_j-1)(\nu_j+3)).
\]
At $n=0$ a zero would require $\nu_j=4$ or $-6$, neither possible. At $n\ge1$ both terms are negative for $j\ge1$, whereas for $j=0$ the positive term dominates. The only possible lower correction before relative degree two is at degree $4/3$ from the $j=0$ dual. The coefficient comparison used in §2.3 still applies because all group spacings are multiples of $4/3$.

For large $n$, the reweighted $d$-defects of a displacement of size $r b(nr)$ applied to an order-$p$ component have the original rescaling size $n^{d-p}$ cancelled by $N_n^{p-d}$. The limiting functions are proportional to $t^{p-1}K_{\nu_j}(\sqrt{2/L}\,t)$ for $p=2,6$. Here the integer shift between the two groups makes the separate fractional-power-at-infinity proof in §2.4 inapplicable. The **small**-$t$ proof in §11.3 works. Indeed reduction of order from $I_\nu(c t)=C t^\nu(1+c^2t^2/(4(\nu+1))+O(t^4))$ uses the primitive of $1/(t I_\nu(c t)^2)$. It gives a singular solution with relative coefficient $c^2/(4(1-\nu))$ at degree two and with possible regular relative term $2\nu$. For integer $\nu$ the first logarithm can occur only at that latter degree, at least four in our list. For $\nu=2/3$ the earlier regular term has relative order $4/3$. The singular coefficient of $K_\nu$ is nonzero because it is unbounded at zero. Thus the colliding pair has nonzero relative second difference $c^2(1/(1-\nu_j)-1/(1-\nu_j-4))/4$ and no other row can cancel it. This checks the real block inverse at all frequencies.

## 7. A quantitative obstruction to a uniform limit of the fixed-reference construction

There is an additional test on §11 which needs **no uniform passage from the chamber to the exterior**. It uses only the field in the chamber. It also does not assume a uniform upper bound on that field. The proof below uses the angular mean and the logarithmic branch of the specific comparison in (G19).

### 7.1. Statement and geometry of the estimate

Consider any sequence of the fixed-reference experiments at increasing integer orders $N$. Keep $L$ and the parabolic comparison fixed. Let $\mathcal F_N$ denote the true fluid of the corresponding inner envelope. Let $U_N$ be its true total, initially unscaled, and $\sigma_N>0$ the comparison scale. The following are the uniform geometric hypotheses for this estimate.

1. A fixed parabolic tube about the entire circle has fluid agreeing with the reference wedge $|\theta|<\alpha/2$, $\alpha=3\pi/2$, outside the two angular strips
\[
        |\theta\mp\alpha/2|\le\delta_N(r),\qquad
        \delta_N(r)=(B r)^N                                      \tag{S9}
\]
for $0<r<R_0$, all $\varphi$, with fixed $B\ge1$. Shrink $R_0$ to have $B R_0<1/4$ and to remain in the smooth coordinate chart. The angles are taken modulo $2\pi$. We impose no uniform bounds on derivatives of the perturbed wall in those strips. We assume the individual Dirichlet fields have local energy and zero face trace as for the given Lipschitz envelopes.
2. On the true fluid portion of this tube,
\[
       \Re U_N-\sigma_N\, U_{\rm ref}=O_N(r^N),
                  \qquad U_{\rm ref}=\Re U_*                      \tag{S10}
\]
with no uniform constant on the right. This is implied by the individual §11 jet conclusions with a higher matching order. Here the reference is the actual analytic expression on the whole small tube.
3. Within the chamber the common fluid contains a fixed rotationally invariant passage from a small bisector annulus of the wedge to a ball centered at an interior point $x_0<0$ of the $x$ axis. Precisely, take a compact path at positive $\rho$ from a point in that annulus to a point of that ball near its axis. A fixed positive-width neighborhood of every rotation about $x$ of this path, and a fixed ball about $(x_0,0,0)$, must be fluid for all the members. The annulus in (S9) can be chosen as small as required in the proof. This is just an interior region of the chamber for a construction retaining the fixed meridian away from the seam. No aperture to the remote sphere is part of the assumption. One can move $x_0$ slightly within the ball as needed.

Let $\mathcal M_N$ be the $L^2$ norm of the unscaled true field on the fluid part of the fixed tube and the indicated fixed interior passage and axis ball, using a slightly larger neighborhood of the chosen compact path if necessary. Then there exist constants $c,C>0$ independent of $N$ for which
\[
                 \mathcal M_N\ \ge\ c\,\sigma_N e^{C N}
                \qquad\text{for all sufficiently large }N.        \tag{S11}
\]
In particular a uniform high-order geometric bound of the form (S9), a retained chamber passage and subexponential growth of the **normalized interior mass** cannot all hold together. This does not give a positive lower bound on the unscaled pressure or on the incident scale $\sigma_N$. Nor does an individual $O_N(r^N)$ jet bound on the wall give (S9) with uniform $B,R_0$.

### 7.2. The zeroth longitudinal mode on a fixed sector

Extend $\Re U_N$ by zero in the material, writing the result as $u$. On a slightly smaller full tube the zero extension has the uniform estimate
\[
               \|\nabla u\|_2\le C\mathcal M_N .
\]
Indeed test the homogeneous physical equation in the fluid by a fixed squared cutoff times $u$ and use the zero face data. Also $\mu=(\Delta+1)u$ there is a signed measure supported on the wall, with
\[
       |\mu|(\{s<r<2s\})\le C s^{-1}\mathcal M_N                 \tag{S12}
\]
on every small annulus. For this estimate the positive and negative parts give positive distributions $(\Delta+1)u_\pm$. To verify positivity use a convex smooth approximation $F_\epsilon$ of the positive part with value and derivative zero at zero, zero on the negative half-line, and $|F_\epsilon(t)-t F_\epsilon'(t)|\le C\epsilon$. Testing with $\chi F_\epsilon'(u)$, $\chi\ge0$ compactly supported, gives positivity in the limit by convexity. Apply also to $-u$. Hence total variation of their difference on a compact annulus is bounded by $\int |u|\,|(\Delta+1)\chi|$ with $\chi=1$ there. Its larger annular support has volume $O(s^2)$ and second derivative bounds $C/s^2$, giving (S12). This estimate needs no uniform smoothness of the actual wall.

Define
\[
     v(S,T)=\frac{g}{2\pi}\int_0^{2\pi}u(S,T,\varphi)\,d\varphi,
              \qquad v_*(S,T)=\sigma_N g U_{\rm ref}(S,T).
\]
On the **whole** small meridional disk, $\Delta_{S,T}v+V_0^*v=\mu_0$, with $\mu_0$ the pushforward of $\mu/(2\pi g)$ under the meridional map, in the sense of testing with functions independent of $\varphi$. Indeed the volume element is $\rho h\,dS\,dT\,d\varphi$, and testing the physical equation with $\eta(S,T)/\sqrt\rho$ cancels both the gauge and conformal factor. The measure $\mu_0$ satisfies (S12) up to a constant and is supported in the two strips in (S9). The reference satisfies the homogeneous meridional equation. These statements use only the **angular average**, not invariance of the actual field or of the actual walls.

Use $t=\log r$ and choose a radial cutoff $\chi$ equal to one at small radii and supported inside the smaller tube. Consider
\[
                w(t,\theta)=\chi(r)(v-v_*)\quad (|\theta|<\alpha/2)
\]
on the fixed infinite strip in $t$. Extend by zero beyond the outer cutoff. Put $\lambda=\lfloor N/3\rfloor+1/6$. For each $N$ individually $e^{-\lambda t}w\in L^2(dt\,d\theta)$. In the fluid this follows from (S10). On a piece of the fixed wedge occupied by actual material the discrepancy is $-v_*$, bounded by $C\sigma_N\delta_N(r)$ since the reference vanishes on the fixed rays and that piece must lie in the angular strips. These bounds suffice without uniform Taylor constants.

Let $e_j(\theta)=\sqrt{2/\alpha}\sin(\nu_j'(\theta+\alpha/2))$, $\nu_j'=2j/3$ for $j\ge1$. We include the **whole** Dirichlet basis in this calculation. Let $w_j$ be the angular projection of $w$ and $w_\pm(t)$ its two traces on the fixed sides. In distributions on the line,
\[
 \begin{split}
   (\partial_t^2-(\nu_j')^2) w_j
      &=\big(-r^2 V_0^* w+F\big)_j + m_j
               +e'_j(\alpha/2)w_+-e'_j(-\alpha/2)w_-,\\
   F&=[\partial_t^2,\chi](v-v_*) .
 \end{split}                                                       \tag{S13}
\]
Here $m_j$ is the pushforward to $t$ of $\chi e_j\,\mu_0$ on the sector. No extra factor $r^2$ multiplies this measure: the area element $dS\,dT=r^2dt\,d\theta$ cancels the $r^{-2}$ in $\Delta_{S,T}$. Extend $e_j$ by zero outside the angular interval for the weak test. It is continuous and piecewise smooth, hence can be approximated on any fixed annulus simultaneously uniformly and in $H^1$. Integrating once more in $\theta$ gives exactly the endpoint terms in (S13). In particular an actual wall crossing the fixed rays has not been treated as zero boundary data on the fixed rays.

For brevity write $M_N^*=\mathcal M_N+\sigma_N$. There is a fixed $D>1$ such that
\[
 \begin{split}
   \|e^{-\lambda t}F\|_{L^2(dt\,d\theta)}
       +\sum_\pm\|e^{-\lambda t}w_\pm\|_{L^2(dt)}
                              &\le C D^N M_N^*,\\
   \|e^{-\lambda t}m_j\|_{\rm TV}
                              &\le C D^N M_N^*\sqrt{\nu_j'} .
 \end{split}                                                       \tag{S14}
\]
The cutoff term uses the fixed positive-distance annulus and the energy estimate. For the endpoints use $v_*=0$ on the fixed sides. In the material direction beyond each ray the zero extension vanishes once the angular offset is $2\delta_N(r)$. By one-dimensional angular integration and Cauchy–Schwarz for almost every $r$,
\[
          |v(t,\pm\alpha/2)|^2
              \le C\delta_N(r)\int_{\text{angle circle}}
                                         |\partial_\theta v|^2\,d\theta .
\]
Here the angular integration may be over the entire angle circle. Its integral in $dt$ is controlled by the fixed local energy. The supremum of $r^{-\lambda}\delta_N(r)^{1/2}$ on the support is at most $D^N$. For the measure term use
$|e_j|\le C\min(1,\nu_j'\delta_N)\le C\sqrt{\nu_j'\delta_N}$ on the two strips. On a dyadic annulus $s<r<2s$ the estimate is bounded by $C\sqrt{\nu_j'}\mathcal M_N (2B)^{N/2}s^{N/2-\lambda-1}$ by (S12). Summation gives (S14), since the exponent is positive and bounded away from zero for large $N$. This square-root gain on the angular eigenfunction is useful: using its untruncated derivative bound alone with a measure source would lose summability at high index.

### 7.3. Uniform inverse in the mode sum

Conjugate (S13) by $e^{-\lambda t}$ and transform in $t$. For $\nu=\nu'_j$ the multiplier of the inverse is
\[
       K_j(\xi)=\big((\lambda+i\xi)^2-\nu^2\big)^{-1}.
\]
Put $a=|\lambda-\nu|\ge1/6$ and $b=\lambda+\nu$. Then
\[
       \|K_j\|_\infty=\frac1{ab}\le\frac C\lambda,\qquad
       \int_{\mathbb R}|K_j|^2\,d\xi=\frac{\pi}{ab(a+b)} .
\]
The second formula follows by partial fractions of $1/((a^2+\xi^2)(b^2+\xi^2))$. These Fourier identities apply in tempered distributions, since after the conjugation $w_j$ is in $L^2$ and all right hand terms are $L^2$ functions or finite measures. The multiplier being inverted has no real zero, so there is no unaccounted homogeneous solution.

For the endpoint terms of (S13) the factor $|e'_j|\le C\nu$ is allowed, since
\[
       \sum_{j\ge1}\frac{\nu^2}{a^2b^2}
                      \le\sum_{j\ge1}\frac1{a^2}\le C
\]
uniformly by the fixed spacing and gap. For the measure terms use the Fourier supremum bound by the total variation in (S14). The squared multipliers are summable with the additional weight $\nu$ since
\[
                   \sum_{j\ge1}\frac{\nu}{ab(a+b)}\le C .
\]
Indeed the terms for $\nu\le2\lambda$ are each $O(1/\lambda)$, and for $\nu>2\lambda$ they are $O(1/\nu^2)$. For the ordinary area terms use the uniform supremum bound on $K_j$ and Parseval in both coordinates. Thus
\[
 \|e^{-\lambda t}w\|_2
   \le C D^N M_N^*
     +\frac C\lambda\|r^2 V_0^*\|_\infty\,\|e^{-\lambda t}w\|_2 .
\]
Absorb the last term for large $N$. Choose a fixed positive $r_1$ so small that $\chi=1$ on $r_1<r<2r_1$ and $D(2r_1)^{1/3}<1$. There the unweighted $L^2(dt\,d\theta)$ norm of $w$ is bounded by $C M_N^* e^{-cN}$ for some fixed $c>0$. Take a small closed angular interval around the bisector inside the true fluid for every rotation. Write $\mathcal U_N$ for the rotational mean of $\Re U_N$ about the $x$ axis on such common fluid, so $\mathcal U_N=v/g$ there. The gauge and all local Jacobian factors are bounded above and below on this fixed annulus. In particular, on a small fixed physical ball $B_*$ in this bisector region,
\[
             \|\mathcal U_N-\sigma_N U_{\rm ref}\|_{L^2(B_*)}
                           \le C M_N^* e^{-cN} .                   \tag{S15}
\]
The choice of $r_1$ only uses the tube constants. If the given passage starts at a different small bisector radius one may simply connect the two inside the fixed tube.

### 7.4. A closed comparison loop in the chamber

Inside the fixed rotationally invariant part of the passage away from the axis,
$h_N=\mathcal U_N-\sigma_N U_{\rm ref}$ solves the ordinary three-dimensional Helmholtz equation. The positive-root branches of $S,T$ are single-valued there. On a fixed slightly larger passage about the chosen compact path the $L^2$ norm of $h_N$ is bounded by $C M_N^*$ by Jensen over the rotations and smoothness of the reference on compact subsets at positive $\rho$. Here and below constants may depend on this passage but never on $N$.

Choose $x_0<0$ in the interior of the axis ball as specified more precisely below. Choose a fixed small $b>0$. Propagating (S15) to a small ball about $(x_0,b,0)$ gives the same estimate with possibly smaller $c>0$. To see this directly, lift $h_N$ to the harmonic $e^\xi h_N(X)$ in four variables. Normalized concentric $L^2$ ball norms of this lift are log-convex in the log radius, by expansion into homogeneous harmonic polynomials, orthogonality and Hölder's inequality. Smallness in a physical ball of radius $a$ bounds the lifted norm on the corresponding four-dimensional ball of radius $a$. Use the known bound on the ball of radius $4a$ to obtain an exponential bound at radius $2a$. Restricting the integral to the product of a three-ball of radius $3a/2$ and $|\xi|<a/2$ gives the required three-dimensional estimate for the next center displaced by at most $a/2$. A finite fixed chain of these balls suffices. The path within the axis ball can be taken at positive $\rho$ throughout this argument.

On the slice $X=(x_0,\rho,0)$, the same exponential estimate now holds in supremum norm on a small **complex** disk about $\rho=b$. Indeed interior bounds for the value and first derivatives on a smaller ball follow from the harmonic lift. Apply the interior Green formula on a sphere of radius $a'$ inside this smaller ball. For $|\rho-b|<a'/4$ the bilinear squared distance of the complex evaluation point to each real sphere point is within $2a'|\rho-b|+|\rho-b|^2$ of $(a')^2$. The square root with positive real branch thus exists, and the free kernel $e^{iR}/(4\pi R)$ and its source normal derivative are uniformly bounded holomorphic functions of $\rho$. The Green formula proves the assertion. The same reasoning about the center $(x_0,0,0)$ gives a single-valued holomorphic continuation of **$\mathcal U_N$ alone** with bound $C M_N^*$ on a fixed disk $|\rho|<a_0$. The latter uses only the interior axis ball, so $b$ can be chosen small compared to $a_0$ before forming the finite chain.

It remains to verify that the reference cannot return to its original value on a loop in this last disk. In the notation of (G19), put $f(s)=p_0(s)/\sqrt s$. Since $uv=r^2\cos(2\theta)/2$ in the parabolic offsets, the real reference is
\[
            U_{\rm ref}=2f(S)f(T),\qquad
            f''+s^{-1}f'+s^2 f=0 .
\]
The series $j(s)=\sum_{q\ge0}(-1)^q(s^4/16)^q/(q!)^2$ solves this equation and is positive on $0\le s\le\sqrt L$ by the alternating series bound at $L=1/10$. A second solution there is $j(s)\int ds/(s j(s)^2)$, equal near zero to $j(s)(\log s+\text{analytic germ})$. The coefficient $c_{\log}$ of this second solution in $f$ is nonzero. Otherwise $f(\sqrt L)=0$ would force $f$ to vanish identically, contrary to $p_0'(\sqrt L)=1$.

Move $x_0$ within the axis ball so that $f(\sqrt{-2x_0})\ne0$, possible by isolated zeros. At this fixed $x_0$ the formulas
\[
       T(\rho)=\sqrt{\sqrt{x_0^2+\rho^2}-x_0},\qquad
       S(\rho)=\rho/T(\rho)
\]
give a holomorphic nonvanishing $T$ and an $S$ with a simple zero at zero. Take $b$ small enough for the preceding local representations. Continuing the reference counterclockwise once around $|\rho|=b$ changes its value at $b$ by
\[
                     \Delta=4\pi i\, c_{\log} j(S(b))f(T(b))\ne0 .
\]
On a fixed finite sequence of overlapping disks around this circle avoiding zero, the chosen continuing branches of $U_{\rm ref}$ are bounded, and the actual mean remains single-valued with the previously proved bound. Hence every continuing branch of $h_N$ there has bound $C M_N^*$. Starting with the small complex disk at $b$, propagate the exponential bound for $h_N$ once around by the three-circle inequality, which follows by the maximum principle for the logarithm of the modulus against an affine function of the log radius. For example, choose the step shorter than half the small disk radius, using concentric radii in ratio $1:2:4$ all within the permitted disks. The number of steps is fixed independently of $N$. The returned value at $b$ is therefore bounded by $C M_N^* e^{-c'N}$ for some $c'>0$. Subtract the initial value to obtain
\[
                        \sigma_N |\Delta|
                              \le C(\mathcal M_N+\sigma_N)e^{-c'N}.
\]
Absorbing the term proportional to $\sigma_N$ on the right for large $N$ proves (S11).

### 7.5. Scope of this obstruction

The contradiction used to get the lower bound is between regularity of the actual mean at the physical axis and the specific logarithmic branch of the reference. It does not use a bound on exterior continuation through a shrinking aperture. No uniform bound on the physical field or pressure was assumed in deriving (S11). Only the stated interior geometry, true homogeneous equation, zero traces and individual high-order matching were used. In particular this proof does not preclude any of the individual finite-order constructions. The geometric constants, the passage, the ratio of the interior mass to the comparison scale, or several of them at once could deteriorate. It gives no all-orders compactness assertion or equality of full far fields.

## 8. An absolute estimate for true incident experiments in a housing with small openings

There is a second cost in the geometric setting of §§7–12 of the construction. We make explicit a version in which no true-field bound is an input, even if the number of channels varies with the prescribed order.

### 8.1. A uniform exterior bound from a coarse volume condition

Write $s=|X|$ for the physical distance from the origin. Fix
\[
             0<s_0<s_1<\pi,\qquad s_1<R .
\]
Suppose the tube and interior passage used in §7 above, including the axis ball, are inside $B_{s_0}$. For the scattering core $C_N$ and its fluid $\mathcal F_N$, assume
\[
 \overline C_N\subset B_{R+\varepsilon_0},
 \qquad
 \eta_N=|\mathcal F_N\cap\{s_0<s<R\}|\le\varepsilon_0 .            \tag{S16}
\]
For all sufficiently small fixed $\varepsilon_0>0$ depending on the radii, the true plane-wave fields $U_N$ have a uniform local $H^1$ bound on a fixed large ball, using zero extension. As usual each individual scattering problem must be well posed with the Dirichlet energy formulation. No fixed shape or limiting number of channels is required.

To prove the bound, otherwise take a sequence with $\varepsilon_0\to0$ and unbounded energy norms on $B_{R+4}$, dividing each field by that norm. The normalized incident coefficients tend to zero. The fields extended by zero are weakly compact in $H^1$ and strongly compact in $L^2$ on this ball. They are bounded also on $B_{R+5}$. Indeed a fixed free annulus around $S_{R+2}$ gives uniform interior estimates for values and gradients on that sphere. The exterior Green representation of the outgoing part from that sphere bounds the fields and derivatives on the required additional annulus, with the normalized incident terms bounded. Pass to a subsequence on the larger ball as well.

The limit vanishes almost everywhere on $s_0<s<R$ by the shrinking volume and bounded $L^6$ norms. Outside $B_R$ its equation follows by interior tests, its trace at $S_R$ is zero by the preceding annulus, and the outgoing representation passes to the limit since the data on $S_{R+2}$ converge smoothly by interior estimates. Exterior Dirichlet uniqueness on the sphere gives zero there. The interior limit belongs to $H^1_0(B_{s_0})$, but one cannot presume its equation throughout $B_{s_0}$. Instead take a fixed cutoff $\chi$ equal to one on $B_{s_0}$ supported in $B_{s_1}$. For the normalized zero extensions $u_j$ the exact test by $\chi^2\overline{u_j}$ gives
\[
         \|\nabla(\chi u_j)\|_2^2
             =\|\chi u_j\|_2^2+\|u_j\nabla\chi\|_2^2 .
\]
The last norm tends to zero by strong mass convergence. Since $\lambda_1(B_{s_1})=\pi^2/s_1^2>1$, the entire inner mass tends to zero. The same test using a cutoff on $B_{R+5}$ equal to one on $B_{R+4}$ now contradicts the normalization. This proves the uniform bound, in particular independently of any scale $\sigma_N$. This argument extends the compactness test of §8.1 of the construction to arbitrary configurations in the central ball and changing channel counts.

### 8.2. Attenuation from the complete channel section

Define the actual open area on a sphere by
\[
              A_N(s)=\mathcal H^2(S_s\cap\mathcal F_N).
\]
Under (S9)–(S10), the passage assumption of §7 and (S16), there are positive constants independent of $N$ with
\[
 \boxed{\displaystyle
 \sigma_N\ \le\ C\exp\!\left(-cN
                     -c'\int_{s_0}^{s_1}\frac{ds}{\sqrt{A_N(s)}}\right)
       \ \le\ C\exp\!\left(-cN-\frac{c''}{\sqrt{\eta_N}}\right) .}
                                                                    \tag{S17}
\]
These statements concern large $N$. If the integral diverges, the same proof would force zero field in the inner tube, incompatible with (S10) and $\sigma_N>0$.

Use $H(s)=\sin(s)/s$, smooth and strictly positive on $\overline B_{s_1}$, with $H(0)=1$. Write $V=U_N/H$, zero extended. In the fluid $\operatorname{div}(H^2\nabla V)=0$, with zero wall data. If
\[
               E(s)=\int_{B_s}H^2|\nabla V|^2\,dX,
\]
testing by radial cutoffs times $\overline V$, followed by radial differentiation or approximation of the ball indicator, gives for almost every $s$
\[
              E(s)=\Re\int_{S_s}H^2\overline V\,\partial_s V\,dS,
        \qquad E'(s)=\int_{S_s}H^2|\nabla V|^2\,dS .
\]
Both identities use only the individual energy and zero-trace formulation. No regularity of the sphere intersections is used. For almost every $s$ the sphere restriction has a tangential derivative in $L^2$ and vanishes almost everywhere in the material.

On spheres in this fixed interval,
\[
              \|V\|_2
             \le C(\|\nabla_{\tan}V\|_1+s^{-1}\|V\|_1)
             \le C\sqrt{A_N(s)}
                         \big(\|\nabla_{\tan} V\|_2+s^{-1}\|V\|_2\big).
\]
For the first inequality take smooth coordinate cutoffs on the sphere and use $\|w\|_2^2\le\|\partial_1 w\|_1\|\partial_2 w\|_1$ for compactly supported smooth functions in the plane. This planar bound follows by estimating $|w|$ independently by each coordinate line integral and integrating the product. Approximation and scaling give the stated sphere inequality. The second inequality uses the vanishing of weak gradients almost everywhere on the zero set. Consequently at every such radius with $A_N(s)\le a_*$, where $a_*>0$ is a sufficiently small fixed threshold, Cauchy–Schwarz and the two identities imply
\[
                      E(s)\le C\sqrt{A_N(s)}\, E'(s).
\]

There is a fixed positive-volume material subset inside $B_{s_0}$ by (S9), taking an annular patch strictly in the material angle. The Poincaré inequality in $B_{s_0}$ with this fixed zero set gives $\mathcal M_N\le C E(s_0)^{1/2}$, for instance by subtracting the ball mean and estimating that mean on the zero set. Here $E(s_0)>0$ follows also directly from (S10) and the nonzero quadratic term. Thus $A_N(s)>0$ for almost every $s\in(s_0,s_1)$, and integration of the logarithmic derivative gives
\[
                E(s_0)\le C E(s_1)
                    \exp\!\left(-c'\int_{s_0}^{s_1}
                                                  \frac{ds}{\sqrt{A_N(s)}}\right) .
\]
Radii with $A_N(s)>a_*$ cost only a constant factor because their contribution to the integral is bounded. By §8.1, $E(s_1)$ is uniformly bounded. Combine with (S11) and absorb the factor from the square root into $c'$. Finally Hölder or Jensen gives
\[
             \int_{s_0}^{s_1}A_N(s)^{-1/2}\,ds
                \ge (s_1-s_0)^{3/2}\left(\int_{s_0}^{s_1}A_N(s)\,ds\right)^{-1/2}
                \ge (s_1-s_0)^{3/2}\eta_N^{-1/2} .
\]
This proves (S17).

### 8.3. Interpretation and limits

Condition (S16) concerns only the inner scattering core, not the appended lobe of the chamber difference. It can be enforced for a small fixed chamber inside a housing of radius six by choosing the finitely many channels at each order thin enough in total volume and keeping the later modifications to the core small. The bound explicitly retains the uniform geometric hypothesis (S9) for the term $cN$. It is not asserted that arbitrary successive choices of the implicit-function parameters in the construction have that uniformity. Without (S9) the attenuation estimate for the interior mass still holds under (S16) whenever the required positive-volume zero set stays fixed. With no passage from the bisector region to the axis ball the proof of the $cN$ term is unavailable. Both terms are consistent with arbitrarily small, strictly positive reporting scales for individual finite experiments. Neither implies a contradiction for a general exact pair of materials.

## 9. A weaker bound without a retained interior passage

This variant removes the fixed fluid passage even from the chamber to the axis. It trades it for a one-sided **material** thickness condition and gives a power lower bound. It covers the possibility that the true fluid pinches off before approaching the axis.

### 9.1. Statement

Keep (S9)–(S10), without hypothesis 3 of §7.1. Take a small fixed bisector point $P=(0,0,s_a)$ in the inner annulus selected in §7.3, with $0<s_a<L$. Put
\[
            I=\{(0,0,s):0\le s\le s_a\}.
\]
Choose a sufficiently small fixed $\beta>0$ with $s_a+16\beta<L$, so that $B_{4\beta}(P)$ is in the common interior annulus, strictly inside the wedge for large $N$. The tube $\mathcal T=\{\operatorname{dist}(X,I)<8\beta\}$ **need not be fluid**. Assume only that for some $\tau>0$, at every $Y\in\partial C_N$ with $\operatorname{dist}(Y,I)\le3\beta$,
\[
       |B_t(Y)\cap\overline C_N|\ge \tau |B_t|,
                              \qquad 0<t\le\beta .                 \tag{S18}
\]
Let $\mathcal A_N$ be the $L^2$ norm of the unscaled total on the fluid part of the original fixed parabolic tube and $\mathcal T$. There are constants $c,\gamma>0$ independent of $N$ such that
\[
                    \mathcal A_N\ge c\,\sigma_N N^\gamma          \tag{S19}
\]
for all sufficiently large $N$. This conclusion does not use a uniform true-field bound or a uniform width for any aperture. Under (S16), with these local regions inside $B_{s_0}$, the same proof as §8 replaces the right side of the first inequality in (S17) by
$C N^{-\gamma}\exp(-c'\int_{s_0}^{s_1}A_N(s)^{-1/2}\,ds)$.

### 9.2. From the angular mean to the full local field

Write $u=\Re U_N$ extended by zero and $A^*=\mathcal A_N+\sigma_N$. On a fixed smaller interior ball about $P$,
\[
                \|u-\sigma_N U_{\rm ref}\|_{L^2}
                           \le C A^* e^{-c\sqrt N}.               \tag{S20}
\]
Indeed repeat §§7.2–7.3 for the Fourier coefficient with factor $e^{-in\varphi}$ in the angular mean. Subtract the reference only for $n=0$. The measure is the pushforward with the extra factor $e^{-in\varphi}$ of modulus one. The angular meridian traces use the identical estimate by Jensen. The only change to the inverse estimate is
\[
                 V_n^*=S^2+T^2+(1/4-n^2)(S^{-2}+T^{-2})
\]
in (S13). Its contribution to the bound to be absorbed is at most $C(1+n^2)/\lambda$ times the weighted norm. Thus for $|n|\le c_0\sqrt N$ with $c_0$ sufficiently small, the estimates hold uniformly, with $C A^*e^{-cN}$ on the inner annulus for every such coefficient. Initial weighted integrability uses (S10) individually, exactly as before.

For the remaining coefficients use the full rotation of a smaller closed bisector region strictly in the common fluid. Every point of it has a fixed surrounding ball in the fluid inside the tube. Interior estimates and the spherical Green representation used in §7.4 continue the physical field holomorphically to complex evaluations in a fixed neighborhood of each such real point, bounded by $C\mathcal A_N$. For example a complex displacement of Euclidean modulus less than a quarter of the representation sphere radius gives the same nonzero squared-distance estimate. With $(z,y)=\rho(\cos\varphi,\sin\varphi)$ this gives a complex strip in $\varphi$ of fixed width, uniformly on the smaller closed meridian region. The branches agree by uniqueness on real overlaps. Shifting the coefficient integral within this strip bounds each remaining Fourier coefficient by $C\mathcal A_N e^{-c|n|}$. Summing both ranges by Parseval gives (S20). This estimate avoids assuming smallness of the full field from smallness of its mean.

In $\mathcal T$ away from the physical axis, $S,T$ are positive and both uniformly less than $\sqrt L$, since $\sqrt{x^2+\rho^2}+|x|<s_a+16\beta<L$. On $0<s<\sqrt L$,
\[
         f(s)=c_{\log}j(s)\int_{\sqrt L}^s\frac{dt}{t j(t)^2},
         \qquad c_{\log}>0 .
\]
The sign follows from $f'(\sqrt L)>0$. Thus in this whole tube at $\rho>0$,
\[
            U_{\rm ref}\ge c_*>0,\qquad
            |U_{\rm ref}|\le C(1+|\log\rho|)^2 .                 \tag{S21}
\]
The upper bound uses $ST=\rho$ and the upper bounds for both variables. In particular the reference has finite $L^2$ norm there, even though it has no regular continuation through the axis.

### 9.3. Estimates up to a possible first obstruction

First, (S18) implies
\[
                    |u(X)|\le C \mathcal A_N |X-Y|^\zeta         \tag{S22}
\]
for some $\zeta>0$ uniform at the indicated material boundary points, with $X$ in nearby fluid. To see this, use either positive part $W=u_\pm$ in §7.2. The lift $e^\xi W(X)$ is subharmonic on the full four-dimensional tube, with the physical function extended by zero. The submean bound on fixed interior balls first bounds its value at $\xi=0$ by $C\mathcal A_N$ in a neighborhood of the indicated boundary points. This argument applies at fluid points, or almost everywhere for essential suprema. For $X\in B_{t/4}(Y)$ the lifted ball of radius $t/2$ centered at $(X,0)$ contains $(B_{t/8}(Y)\cap\overline C_N)\times(-t/8,t/8)$, a zero set of relative volume at least $c\tau$. Hence
\[
          \operatorname*{ess\,sup}_{B_{t/4}(Y)}W
             \le e^{t/2}(1-c\tau)\operatorname*{ess\,sup}_{B_t(Y)}W .
\]
Iterating from a fixed sufficiently small radius gives (S22). No curvature estimate on the true wall has entered this argument.

Second, suppose a path beginning at $P$ first has a portion of bounded length with distance at least $\beta$ from both material and axis, then a straight terminal portion parametrized by the remaining distance $t$ to its endpoint, $0<t\le\beta$, on which both distances are at least $t$. Take these portions inside the $2\beta$ neighborhood of $I$. At the point $X_\delta$ of the terminal portion with $t=\delta$ there is a fixed $\kappa>0$ for which
\[
    \sup_{B_{\kappa\delta}(X_\delta)}
                  |u-\sigma_N U_{\rm ref}|
           \le C A^* \delta^{-3/2}
                      \exp(-c\sqrt N\,\delta^p)                  \tag{S23}
\]
with some fixed $p>0$ and all $0<\delta<\beta/2$. The constants are uniform for these paths. In fact $u-\sigma_N U_{\rm ref}$ solves the homogeneous equation on every ball in question and has $L^2$ norm at most $C A^*$ there by (S21). Use the lifted three-ball argument of §7.4 with **normalized** $L^2$ norms, starting from (S20). On the first portion use finitely many fixed-radius balls. On the terminal portion use radii $\lambda_0 t$ with $\lambda_0>0$ small and decrease $t$ by the factor $1-\lambda_0/4$ each step. The fourfold balls stay in the fluid and avoid the axis. The middle-radius bound transfers to the next small ball, with a uniform norm comparison constant. Stop at $t=\delta$, shortening the last step if needed. The number of steps is bounded by $C_1+C_2\log(1/\delta)$. At each step the normalized norm on a larger ball is at most $B=C A^*\delta^{-3/2}$. If a small norm is $b$, the next is at most $C b^\vartheta B^{1-\vartheta}$ with fixed $\vartheta\in(0,1)$. Iteration retains a fraction $\vartheta^{C_1+C_2\log(1/\delta)}$ of the initial exponent, while the product of comparison constants is bounded by $C^{1/(1-\vartheta)}$. Interior estimates from the harmonic lift on a smaller last ball give (S23).

### 9.4. Either the material is reached or the logarithmic branch is reached

Write $P_s=(0,0,s)$ and $d(s)=\operatorname{dist}(P_s,\overline C_N)$. Start at $s_a$ with $d(s_a)>2\beta$ and move along $I$ toward the origin.

* If $d(s)=\beta$ is first reached at $s\ge\beta$, choose a nearest wall point $Y$. Use the segment from $P_s$ to $Y$ as terminal portion. At remaining distance $t$ its distance to the material is at least $t$, by the triangle inequality, and its axis distance is at least $s-(\beta-t)\ge t$. At $X_\delta$, (S21)–(S23) give
\[
             c_*\sigma_N
                \le C \mathcal A_N \delta^\zeta
                          +C A^*\delta^{-3/2}e^{-c\sqrt N\,\delta^p}.
                                                                    \tag{S24}
\]
* Otherwise use the segment from $P_\beta$ to the origin. Since $d(\beta)>\beta$, one has $d(t)\ge t$ there. If $d(0)\le16\delta$, the point $P_\delta$ is within $17\delta$ of the material and hence of the boundary. For sufficiently small $\delta$ such a boundary point is covered by (S18). Applying (S22) there and (S23) at $P_\delta$ again gives (S24).
* In the remaining case $B_{16\delta}(0)$ is entirely fluid. The real solution $u$ restricted to $(0,0,w)$ has a single-valued holomorphic extension to $|w|<2\delta$ bounded by $C\mathcal A_N\delta^{-3/2}$. This follows from the Green formula on the sphere of radius $10\delta$ and the interior estimates on its scale. On the real ray $w>0$, $S=T=\sqrt w$. Near zero,
\[
             U_{\rm ref}(0,0,w)
                =2 j(\sqrt w)^2
                        \left(\tfrac12 c_{\log}\log w+a(w)\right)^2
\]
where $a$ and $j(\sqrt w)$ are holomorphic near zero and real on the positive axis. Indeed $j(s)$ is a series in $s^4$ and integrating $(j(s)^{-2}-1)/s$ gives another such series. One circuit around $|w|=\delta$ changes the reference value at $\delta$ by a number whose real part is $-2\pi^2 c_{\log}^2 j(\sqrt\delta)^2$, bounded away from zero. The difference $u-\sigma_N U_{\rm ref}$ has the small bound of (S23) on a complex disk about $\delta$ of radius $c\delta$, by the same Green argument inside its final physical ball. Along the circuit each branch is bounded by $C A^*\delta^{-3/2}$, using $(1+|\log\delta|)^2\le C\delta^{-3/2}$. After rescaling $w/\delta$ a **fixed** number of three-circle steps suffices to return, as in §7.4. Subtraction of the two values proves (S24) even without its first right hand term.

Take $\delta=N^{-a}$ with $a>0$ so small that $ap<1/2$. The second coefficient on the right of (S24) is then smaller than every fixed negative power of $N$. Absorb its part proportional to $\sigma_N$ on the left. The resulting estimate is (S19) with $\gamma=a\zeta$. This proof allows the actual fluid to encounter material anywhere along the tested region, including at distances from the axis varying with $N$. It does not resolve the case of arbitrarily thin material intrusions with no lower-density bound. Nor does the power estimate preclude choosing successively smaller scales at finite orders.
