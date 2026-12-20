# Arbitrarily long compatible jets in the same pure-plane mixed experiment

HM author theorem. This is a finite-order result with a deliberately nonzero first missed term. Fix the order **before** choosing the material. The body need not have a uniform diameter or curvature bound as the order increases. The conclusion does not pass to infinite order.

## 1. Statement

For any real unit direction, any wavenumber fixed in advance and any integer $m_0>0$, there are smooth legal mirror and half-turn pairs with one hidden common-fluid component as in focus-edge.md with the following property. Use only the prescribed unit plane in the mixed problem on the negative own fluid joined to the actual positive half-chamber. Then on the **whole circular exposed rim**, the mixed field has, through order $m_0$, exactly the jets of a nonzero multiple of a real analytic local solution of Helmholtz which vanishes on the two model surfaces. The physical surfaces have the same full jets as those models. Both quadratures are tested. The field is regular to this order from the mixed side. On the reflected exposed surface the field has a nonzero term at an explicitly chosen higher noninteger order. In particular the true far fields are different on these pairs. The construction gives an obstruction to all tests purporting to exclude the first mixed-edge condition or some fixed number of additional compatibility orders for every such pure-plane experiment.

The following proof uses the actual cloud and tree construction of focus.md, rooms-oblique-cloud.md and the mirror-tree papers. The local transfer and analytic angular shifts are those of focus-edge.md §§2–4. It uses the finite-order radial interpolation and high-order singular tests in the companion proofs. We give the infinite-dimensional step in detail. A separate version for just two orders, with a calculation of the order shifts when the first regular coefficient is not kept fixed, is in focus-two.md.

## 2. Reference and coefficients to be fixed

Write $\nu_j=(2j+1)2/3$, $\phi_j=(2/\alpha)^{1/2}\cos(\nu_j\theta)$, $\alpha=3\pi/4$. Choose $N>2$ with
$$
          p=\nu_N>m_0+2,\quad p\notin\mathbb Z,\qquad
                    \Delta=p-2>0 .
$$
Here $\Delta$ denotes an exponent gap when used without variables. Choose a dimensionless $k>0$ with $k^2+1/4$ irrational. The final positive length rescaling restores the prescribed wavenumber. Take the fixed radial graph and collar of focus-two.md, with no spectral requirement. In the straight coordinates of guide-primal.md the conformal variables obey
$$
      \varrho=\xi\eta,\qquad x=(\xi^2-\eta^2)/2,\qquad
         \xi=1+(S+X)/2,\quad \eta=1+(S-X)/2 .
$$
Let $F$ be the local real analytic solution of
$$
          F''(s)+s^{-1}F'(s)+k^2 s^2 F(s)=0,\quad
                         F(1)=0,\quad F'(1)=1 .
$$
The field
$$
                        U_{\rm loc}=c_* F(\xi) F(\eta)             \tag{F28}
$$
is even in $x$, zero on the two paraboloids $\eta=1,\xi=1$, and solves the three-dimensional equation. Indeed the meridian Laplacian in $\xi,\eta$, including the cylindrical weight, is $(\partial_\xi^2+\xi^{-1}\partial_\xi+\partial_\eta^2+\eta^{-1}\partial_\eta)/(\xi^2+\eta^2)$. Normalize the nonzero real $c_*$ so that the coefficient at power two in $\sqrt{\varrho}\,U_{\rm loc}$ is one. This is possible since the leading product is $(S^2-X^2)/4$ before scaling. The reference data are the entire **real** coefficient vector of this solution through all $j<N$. In particular no angular modulation of a lower regular term is left free. There is no noninteger term in (F28).

Use the radial interpolation lemma to choose a smooth even rotational Herglotz incident field whose mixed solution at the reference graph has these lower coefficients and a pure imaginary nonzero coefficient at $p$. This is a reference only. Work with the real normalized mixed total of the actual experiment in the sense of division by a positive gain as in focus-edge.md, retaining its full complex values. Our unknown is a real graph displacement. The equation is the vanishing of the entire vector of **differences** from (F28) at the exponents $\nu_j,\ j<N$. We solve it without allowing defects in its integer rows.

## 3. Finite strip expansions and choice of rows

Work locally with the pulled-back solution. The potential in (C2) after taking the character $n$ is a real analytic function of $S,X$, polynomial of degree at most two in $n$. Write $\tau=\log t$. The cutoff strip argument of (C3) gives an expansion through any fixed weight $\beta$ slightly larger than $p$, with an error in $t^\beta H^2(d\tau\,d\theta)$ including any prescribed finite number of angular derivatives. The graph change is flat to all orders. For the finite estimates it suffices to impose enough zero jets and smallness in sufficiently many finite norms. Here is the precise mechanism, including how to handle integer differences between exponents.

In the strip equation the potential starts at relative order two. Beginning with the unweighted strip energy and local second derivatives, raise the weight in finitely many steps of less than two, avoiding the finite set of exponents $\nu_j+b$ with nonnegative integer $b$ below the desired weight. Before a shift, multiply already extracted terms by the Taylor polynomial of the potential with its strip factor $t^2$, retaining orders below the new weight. Remove the corresponding particular terms by solving
$$
         [(\partial_\tau+q)^2+\partial_\theta^2]P(\tau,\theta)
                              =R(\tau,\theta)
$$
with the mixed endpoints, for each power $t^q$. The data are polynomials in $\tau$. On the complement of the angular kernel use descending degrees with the inverse of $\partial_\theta^2+q^2$. In a resonant angular line use $\partial_\tau^2+2q\partial_\tau$ and set the integration constant to zero. Here $q>0$. The remaining free coefficient at that order is assigned to the $\nu_j=q$ row. The remainder of the old strip solution times $t^2$ is in the new weighted space. All omitted powers have a strict margin to the weight. The cutoff errors are supported in a fixed annulus. Apply the weighted inverse and comparison of the free powers as in (C3). At each step reserve two extra azimuthal derivatives for the potential, and for the flat pullback errors use their Taylor estimates from sufficiently high jets and the original annulus estimate (E3). This proves the stated expansion with bounded coefficient operators, also for small complex pullbacks. Fixed higher strip and physical derivative estimates follow as at (F27) by tangential differentiation and the equation on translated strips. These arguments justify the pointwise traces on rays with all fixed derivative orders needed below. The free coefficients and their first and second shape estimates are holomorphic in the same finite perturbation ball by energy-space Cauchy formulas as in guide-primal.md. One first fixes $N,\beta$ and the required finite angular orders, then takes the initial number of derivatives and graph norm sufficiently large. No increasing regularity assumption in the Newton steps is needed.

Apply this construction to the difference from the local reference, in the reference coordinates. The flat-coefficient error on the local reference is of arbitrarily high order. Denote the resulting first $N$ free coefficients by $a_j$ and the next one by $B$. If all $a_j=0$, the local expansion is
$$
             \sqrt{\varrho}\,(U-U_{\rm loc})
                 = B(\ell)t^p\phi_N(\theta)+O(t^\beta),            \tag{F29}
$$
in the pulled-back coordinates, where the field here is divided by the gain. For general nearby data there are also the explicit finite terms linearly generated by $a_j$ and their angular derivatives through order $\beta$. This linearity follows from the fixed potential jets and the polynomial strip solves. In particular writing $q$ for the outward graph pressure there is a splitting
$$
 q=q_{\rm loc}+q_a+c_N B(\ell)t^{p-1}+e,\qquad c_N=\phi'_N(\alpha)\ne0 ,
 \quad \|e\|_{L^2(dt/t,\ t\asymp r)}\le C r^{\beta-1},              \tag{F30}
$$
where $q_{\rm loc}$ is the real pressure of (F28) on the reference wall, $q_{\rm loc}=\phi_1'(\alpha)t+O(t^2)$. Take $0<\beta-p<1/6$. The term $q_a$ is bounded on the collar by $C t^{-1/3}\sum_{j<N}\|a_j\|_{C^b}$ for a fixed finite integer $b$ depending only on the strip recursion. Log terms occur only above the leading power. Multiplication by a flat metric error in the normal derivative can be placed in $e$. Use a cutoff for the model terms away from the small collar. The remainder estimate holds with any fixed finite number of angular derivatives given the corresponding finite data bounds.

For each Fourier order $n$, use the $N$ dual singular tests of principal powers $-\nu_j$, with no **more** singular leading powers. In the normalized coefficient chart their bilinear Green pairings with the regular difference give an invertible triangular row transformation $T_n$ of $(a_{j,n})_{j<N}$. The following description does not require that a less singular coefficient of a dual test have a particular fixed convention. In the same strip recursion the finite parts have only increasing powers and logs above $-\nu_j$. Negative free coefficients at lower absolute orders are allowed. Pair the finite expansions on a small tube and take the constant term of the angular flux. Terms of nonzero power or log degree cannot change this constant. Indeed the flux has a finite limit by Green away from the edge, with integrable flat errors for the comparison field. The limit may equivalently be taken on a sequence of strip slices using the remainder estimates. Remainders must be taken past the absolute values of the finitely many negative powers in products with a singular factor. The positive row $\nu_l>\nu_j$ gives zero. The equal row gives $2\nu_j$ with the sign and unit angular convention of (C6). Divide by this constant at each row. This proves triangularity with diagonal one. The finite Taylor coefficients are polynomial in $n$ in the fixed negative-power convention. With the scaled wedge convention they may also involve powers of $|n|$ and $\log|n|$ from the change of scale, still polynomially bounded for $|n|\ge1$. The same holds for $T_n^{-1}$ by finite triangular elimination. At $n=0$ use the fixed convention. These real changes are the same for conjugate characters. The local flux uses $e^{-in\ell}d\ell/(2\pi)$ throughout. No global outgoing coefficient enters $T_n$.

Use as output the two real components of each row of
$$
          \mathcal R_{j,n}=(1+|n|)^{\lambda-\nu_j}
                         [T_n(a_{l,n})_{l<N}]_j,\qquad
                         \lambda=\nu_0 .                          \tag{F31}
$$
Take the real basis $1,B_*$ with $B_*$ the pure imaginary nonzero reference coefficient at $p$. The normalized output and its derivatives are bounded in every fixed required angular Sobolev order with sufficiently many input derivatives, since the transform has only fixed polynomial growth. In particular the original $a_j$ norms in (F30) on a strip narrowed by $d>0$ are at most $C d^{-b'}$ times the $L^2$ strip norm of (F31), by (C16) with a larger fixed exponent. The shape differential of (F31) on a profile supported off the rim pairs $q$ times that profile against the scaled normal derivative of the actual global singular test as in (C6). The factor outside the integral is now $(1+|n|)^{\lambda-\nu_j}/(2\nu_j)$.

## 4. The high control columns

For clarity we list the precise estimates on the singular tests used in this step. Write $M=|m|$ for the input order, $s=Mt$ and $1<s<2$. On this annulus remove the carrier $e^{-in\ell}$ of the output test, multiply by $(1+|n|)^{\lambda-\nu_j}$ and divide by $M^{\lambda+1}$. For $|n-m|\le M/2$ the result has a **real reference profile** $Q^{\rm mod}_{j,n,M}(s)$ plus an error $O(M^{-K})$ with six azimuthal derivatives, for any chosen finite $K$ with the corresponding fixed regularity order. Here the real profile is independent of $\ell$, of the current shape and of the far apparatus. It obeys
$$
   Q^{\rm mod}_{j,n,M}(s)=\kappa_j K_{\nu_j}(s)/s+
                 O\big((1+|n-m|)/M\big),\qquad \kappa_j\ne0.       \tag{F32}
$$
It is the finite scaled wedge sum in the general high-order singular-test construction, including the reference metric factor. Use exactly its negative-power convention for $T_n$. It suffices to retain a fixed $K>\Delta+3$. These estimates are for **all** nearby small flat perturbations, using the local inverse (F16) and the same complex shifts. In the fixed convention with other prescribed lower free powers one must first make the triangular change of rows. Only the scaled convention is used for (F32).

For off-diagonal estimates on the active supports $t\gtrsim (1+M)^{-1}$ we use a rough polynomial bound $C(1+|n|+M)^b$ in $L^2$ for the test after removal of its character, with as many fixed angular derivatives as needed and a fixed power $b=b(N,K)$ independent of that number. The proof of (F26) applies to any finite negative list: use all cutoff negative terms and solve the energy residual, whose strip forcing has positive order after the last subtraction (include the order zero particular term if it occurs). Logs of $t$ through a fixed finite degree on such annuli cost an extra fixed power of $1+M$. To see the independence of the angular derivative count, differentiate after the local rotation (F17) equal to the translation on both the singular cutoff and all active supports, removing the density phase. It does not differentiate the character of the singular input. The same finite polynomial estimate holds for the residual, inverse and local trace at translated parameters, hence for their derivatives by Cauchy on a smaller parameter disk. This also follows from the direct fixed-order rotation estimates of rooms-oblique-two.md. One can reserve two nested localized rotations for this purpose. All norms refer to finitely many derivatives chosen before the smallness tolerances.

For a real profile $a\in C_c^\infty((1,2))$ define real functionals
$$
 \begin{split}
 L_{j,M}(a)&=\frac1{2\sqrt2\,\nu_j}\int_1^2
     a(s) M q_{\rm loc}(s/M)
                (1-s/(\sqrt2 M)) Q^{\rm mod}_{j,m,M}(s)\,ds,\\
 L_j(a)&=\frac{\kappa_j\phi_1'(\alpha)}{2\sqrt2\,\nu_j}
                        \int_1^2 a(s)K_{\nu_j}(s)\,ds,\\
 B_j(a)&=\frac{\kappa_j c_N}{2\sqrt2\,\nu_j}
                         \int_1^2 a(s)s^\Delta K_{\nu_j}(s)\,ds .
 \end{split}                                                       \tag{F33}
$$
All constants include the actual projected area $du=\varrho\,dt\,d\ell/\sqrt2$. At high orders $L_{j,M}\to L_j$. We claim the $2N$ rows $L_j,B_j$ are independent. Analyticity permits comparison at infinity. In the expansion of $K_\nu(s)$ after removing the common positive factor $\sqrt{\pi/(2s)}e^{-s}$, the coefficient of $s^{-l}$ is a polynomial of degree $l$ in $\nu^2$ with nonzero leading coefficient. The expansion and differentiation follow by the integral proof of focus-two.md §3. Substitution into the ODE gives the recursion
$$
       a_0=1,\qquad a_l=\frac{4\nu^2-(2l-1)^2}{8l}a_{l-1}.
$$
Consequently every nonzero coefficient vector in either list has a first nonzero asymptotic term among the first $N$ terms by the Vandermonde determinant. The two lists have disjoint exponents after the factor $s^\Delta$, since $\Delta$ is not an integer. This proves the claim.

Choose a fixed $2N$ dimensional space of real test profiles on which this square matrix is invertible. For all sufficiently large $M$ replace $L_j$ by $L_{j,M}$ in that matrix. Using its inverse gives $2N$ real profiles $h_{l,M},b_{l,M}$, $l<N$, uniformly bounded in every fixed smooth norm, such that
$$
  L_{j,M}(h_{l,M})=\delta_{jl},\quad B_j(h_{l,M})=0,\qquad
  L_{j,M}(b_{l,M})=0,\quad B_j(b_{l,M})=\delta_{jl}.
$$
Take input columns with character $e^{im\ell}$ and heights
$$
          M^{1-\lambda}h_{l,M}(Mt),\qquad
          M^{1-\lambda+\Delta}b_{l,M}(Mt).                         \tag{F34}
$$
At low orders use the individual radial rank lemma, including the invertible change of rows (F31), on a fixed subannulus away from the edge. The two conjugate characters use identical real profiles.

Here is the important difference from controlling only noninteger rows. For the pressure $q_{\rm loc}$ the model response vanishes at **every** $n\ne m$ by angular integration. No Taylor approximation in $n-m$ is needed for this large term. At $n=m$ it is the first real unit column or zero by the exact functional $L_{j,M}$, including the factor $M^\Delta$ multiplying the zero response. The omitted dual error contributes at most $C M^{\Delta-K}(1+|n-m|)^{-6}$ by six angular derivatives in the near-diagonal region. Uncontrolled variation of a lower real term as a function of azimuth would invalidate this argument.

For the pressure $c_N B(\ell)t^{p-1}$ the second group of columns gives multiplication by $B(\ell)$ in the corresponding output, up to $O((1+|n-m|)/M)$ before azimuthal integration using (F32). The first group is smaller by $M^{-\Delta}$. The remainder in (F30) costs $O(M^{p-\beta})$ by Cauchy–Schwarz on the fixed scaled support. These estimates hold with six angular derivatives on the non-carrier factors. Thus the near-diagonal errors have entry bounds
$$
                 C M^{-\epsilon_*}(1+|n-m|)^{-5}
$$
for some fixed $\epsilon_*>0$. Use the two holomorphic companions of the real rows exactly as in guide-control.md. Off the near-diagonal region use the rough polynomial bound above and integrate the demodulated angle more than $b+\lceil\Delta\rceil+10$ times. The resulting bound is at most $C(1+|n-m|)^{-5}$ since $|n|+M\le5|n-m|$ there. These estimates also apply to the discarded tail of the leading multiplication operator. All constants allow dependence on $N$ and the fixed charts, but not on the number of Fourier columns subsequently retained.

## 5. Closing the Fourier system

Let $P_L$ be the character cutoff through order $L$ on each of the $2N$ real components, and $\mathscr S$ the synthesis just constructed. With the $q_a$ term omitted, the full derivative matrix on these columns differs from identity by at most $1/4$ in the unweighted $\ell^2$ operator norm on every block after the following choices. First take the low-mode threshold sufficiently large, using the row and column sums of the high estimates. The leading matrices have real columns $1,B(\ell)$ in the reference basis $1,B_*$ for each row. These are uniformly close to identity by smallness in the coefficient chart. Finally keep the finitely many low columns close in full $\ell^2$ by their uniform tail bounds and continuity at finite entries. This uses exactly the two local inputs of focus-edge.md and its localized shift. At the reference $q_a=0$. At nearby data the contribution of $q_a$ on the block, after a strip loss $d>0$, has operator norm
$$
            \le C(1+L)^b d^{-b}|\mathcal R|_\sigma                \tag{F35}
$$
for a possibly larger fixed $b$. Indeed (F30) and the inverse of (F31) bound $q_a$ in wall $L^2$ by the data norm times a fixed power of $1/d$. On each support the individual test bounds and heights cost a fixed power of $1+L$, and there are $O_N(1+L)$ entries in a row and column. All bounds apply after the complexified shift of §3 of focus-edge.md. No use of an infinite unweighted inverse of (F31) has been made.

To avoid confusing differentiability and frequency cutoffs, the finite parameters can be selected as follows. First set $p,\beta,K$ and the negative-power convention, then the polynomial bounds for negative and positive strip transformations and test traces. Fix the angular derivative count in the off-diagonal estimate. Take a finite graph regularity order $P$ and initial tangential estimates sufficient for those bounds, all the primal weight shifts, (F31) and six further derivatives. This is possible since the polynomial on the rough trace bound does not increase with the angular derivative count. The bounds on the $C^P$ norm of the first $L$ synthesized columns are again polynomial by (F34), of order at most $P+\lceil\Delta\rceil+4$ on unit coefficient vectors. Use the corresponding norm for the local comparison and strip estimates.

We spell out the final use of the inverse. Choose the initial strip $\sigma_0>0$ small and fix the control estimates before choosing the input tolerance. Put $d_j=\sigma_0/(j+10)^2$, $\sigma_{j+1}=\sigma_j-2d_j$, $L_j=\lceil L_0(3/2)^j\rceil$. If $r_j=|\mathcal R_j|_{\sigma_j}\le e^{-L_jd_j}$, then (F35) gives a total error at most $1/2$ on the intermediate strip by increasing $L_0$. The inverse of $P_{L_j}D\mathcal R\,\mathscr S P_{L_j}$ on this block has norm at most two there. This is an estimate in the shifted norm by conjugating the matrix at each shift as in (C14), since (F31) commutes with the shifts. Apply its negative to $P_{L_j}\mathcal R_j$ and synthesize the height. The $C^P$ size is at most $C(1+L_j)^{b''}r_j$ in the intermediate strip for some fixed exponent. The linear residual has no coefficients through $L_j$. Applying (C16) to the tail and the bounded second derivative of the transformed coefficient map to the nonlinear error gives
$$
                r_{j+1}\le C(1+L_j)^{2b''}e^{-2L_j d_j}.
$$
The same exponent comparison as in (C18) closes the induction and the updates are summable at every smooth order. Take $L_0$ large before imposing the initial tolerance for both local inputs and the passive change. The localized pullback of the radial reference is unchanged under the initial strip rotations; the normalized initial residual is therefore bounded by that tolerance times a fixed constant. Obtain the tolerance using focus.md §5, rooms-oblique-cloud.md and the true attachments in the mirror-tree proofs, as in focus-edge.md §4. The resulting iterations use one fixed finite apparatus, with no exchange of a varying cloud limit and the zero residual.

At the smooth limit every transformed row vanishes, hence all original $a_j$ vanish by triangularity and the nonzero weights. $B$ stays uniformly close to $B_*$, so is nowhere zero. The geometry check for the infinitely flat controlling heights is unchanged, including the passive nonrotation test because at each positive $t$ only finitely many profiles of (F34) are active. Restore the original gain, then the original physical frequency and direction.

## 6. Where matching fails

Equation (F29) gives exactly the requested jets through order $m_0$ by the derivative bounds of §3. It also implies a nonzero leading term proportional to $B t^p\phi_N(\pi/4)$ along the reflected physical parabolic face. Indeed $\cos((2N+1)\pi/6)$ is nonzero precisely when $\nu_N$ is nonintegral. The reference product vanishes on that face, and both the actual wall and the reflected face differ from their models by flat terms only. Moving the ray by that amount changes the value by a flat term, by the bounded gradient. The visible ray likewise has the nonintegral term with $\phi_N(0)\ne0$. Thus the matched continuation fails both the second zero face and smooth own-wall regularity. For the true unit plane this follows from uniqueness of the connected mixed problem as in focus-edge.md. Any hidden branch has been retained in forming the mixed solution on the positive cap side.

These examples specify the jets of a real local solution times a scalar. They do not impose independence of two leading local jet vectors. The actual two real projections on an open set of fluid are independent by continuation to the plane and the decaying correction. The construction uses their distinct phases at a higher noninteger exponent for real control. The proof gives no uniform inverse estimate or limiting geometry as $N\to\infty$, and supplies no zero test for the other exposed faces or extra crossings. In particular it cannot be iterated in the jet index to yield a smooth physical comparison.
