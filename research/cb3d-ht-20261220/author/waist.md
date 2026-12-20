# Two physical phases on each side of a shrinking waist

In the original three-dimensional Dirichlet problem with the one unit plane we obtain a spectral obstruction to completing two crossing radial branches. It does not prescribe their complex pressures, take a uniform analyticity radius or control any of their derivatives. It applies in particular to searches that change the two equatorial Cauchy rows eliminated in [the fold computation](fold.md). This is a proper subproblem of the half-turn question.

## Statement

Normalize $k=1$, $d=e_3$, $R(x,y,z)=(-x,-y,z)$ and use the full FF4 column of $p=e^{iz}$. Let $A,B=RA$ be distinct smooth radial graphs, with radii in a fixed $[a,b]$, $0<a<b<\infty$, and with the transverse seam geometry of the question. More than one exposed transverse circle or more than one room is allowed; take a finite union of transverse smooth closed curves as the full meeting set. Put
\[
 Q=B\setminus\bar A,\qquad Q^\pm=Q\cap\{\pm z>0\}.
\]
All Dirichlet levels below use $H^1_0$ on the indicated open set, with multiplicity. No regularity of the cut domain is needed. A *shrinking waist* means a sequence on which $Q\cap\{z=0\}$ lies within distance $\delta\downarrow0$ of a fixed smooth circle in that plane. It suffices to have such containment near a fixed compact set of zero $H^1$ capacity. For example, the equatorial radii $R_0/(1\pm\epsilon\cos\theta)$ have this property as $\epsilon\to0$ at fixed $R_0$. No relation between the wall slopes and $\delta$ is assumed.

If the full complex far fields agree along the sequence, then **on each half separately**
\[
 \limsup\lambda_1(Q^\pm)<1,\qquad
 \operatorname{dist}\big(1,\operatorname{spec}_{\rm Dir}(Q^\pm)\big)\to0
       \quad\text{with at least two levels tending to 1}.            \tag{65}
\]
The last phrase means that for each fixed open interval containing 1 there are at least two levels in it for all sufficiently late members. In particular $\limsup\lambda_3(Q^\pm)\le1$. More sharply, cutting at the waist also gives **at least four** Dirichlet levels tending to 1 in the original uncut $Q$. The first conclusion of (65) does not assume a bound on the multiplicity near 1. It rules out two nearly decoupled first states accounting for the two real phases in a half.

A consequence is an explicit exclusion. Let $j_l^{\rm sph}$ denote the spherical Bessel function regular at zero and let $z_{l,i}$ denote its $i$-th positive zero. If
\[
       b\le \min(z_{4,1},z_{2,2}),                                    \tag{66}
\]
there are **no** matches at sufficiently small waist width, for any fixed $a>0$. This includes $b=8$ and some $b>8$. A stronger version uses the third odd sector level of a half-annulus with radii $a,b$ in place of (66). No small-source or incident-spectrum hypothesis enters. For each fixed $a,b$ a four-level cluster is necessary in the full chamber even outside the excluded size range. This does not rule out a search at larger size which actually supplies the clusters.

The local ingredient, valid even without pinching, is a uniform lower bound on the two real quadratures in every fixed **pair of angular cones**. It is important here to use the union with the half-turn image. A single cone can miss $Q$.

## 1. The true plane reaches every pair of cones

For an open set $C$ of unit directions use $\mathcal C$ for the cone through $C\cup RC$ with positive radii. With $w=U_A|_Q$ extended by zero off $Q$, at any match
\[
        \|w\|_{H^1(\mathbb R^3)}\le M,\qquad
        \inf_{\alpha\in\mathbb R}
           \|\Re(e^{i\alpha}w)\|_{L^2(\mathcal C)}\ge c_C>0            \tag{67}
\]
for every fixed nonempty open $C$. The bounds depend only on the radial bounds and, for the lower one, the chosen cone. 

Indeed the unbounded common fluid is the exterior of the larger radial envelope $O=A\cup B$. Continuation from that exterior gives the zero trace on the other face of each room, so $w$ is a Dirichlet mode in $Q$ at one. The uniform local bound on $U_A$ follows from the star-shaped estimate of [the closing test](channel.md), §2, using a fixed source cutoff and a fixed enclosing radius. In brief, add the incident plane times a radial cutoff (one on a larger enclosing ball) to the outgoing correction. The resulting zero-trace $v$ solves $(\Delta+1)v=f$ in the exterior with bounded fixed annular source. With $T$ past this source use $Mv=X\cdot\nabla v+(1-i\max(|X|,T))v$ in the divergence of
\[
         2\Re(\overline{Mv}\nabla v)+X(|v|^2-|\nabla v|^2).
\]
Its integral is the source pairing plus the $H^1$ squared norm up to $T$ and $\int_{|X|>T}|\nabla v-i\hat Xv|^2$. The wall contribution is $-(X\cdot\nu_A)|\partial_{\nu_A}v|^2\le0$ using the normal out of the material; the contribution at infinity tends to zero by the outgoing expansion. Cauchy–Schwarz gives the bound. No uniform star-shapedness constant is needed. Zero extension of the restriction to the chamber is in $H^1$ by the traces.

Denote by $\beta$ the outward-from-material pressure measure of the true exterior total for $O$. As in [the physical test](core.md), the common exterior field is precisely this total. On the open $\partial B$ faces it has derivative $\partial_n w$ from the chamber with normal pointing out of it. On the other open faces it is the rotation of this density. For the fundamental solution $S=e^{i|\cdot|}/(4\pi|\cdot|)$ acting by convolution,
\[
                        S\beta=p\quad\text{inside }O.             \tag{68}
\]
This follows by the zero extension and whole-space outgoing uniqueness. For the estimates, $L=\Delta+1$ applied to a zero-extended real Dirichlet mode $u$ has variation
\[
             |Lu|(K)\le C_\chi\int_{\operatorname{supp}\chi}|u|
\]
for a smooth compactly supported nonnegative cutoff $\chi$ equal to one near $K$. Indeed $Lu_+,Lu_-\ge0$ by convex smoothing of the positive part, testing with its derivative times a nonnegative test. Test these positive measures by $\chi$ and take their difference. Their $H^{-1}_{\rm loc}$ regularity excludes mass on each smooth edge curve by zero capacity, as can also be checked by the logarithmic cutoffs used below. On the open faces $Lu$ is minus the outward conormal. Apply the estimate to both components of $w$; it implies a uniform variation bound for $\beta$ by replication on the other half. It applies locally also to any single real projection.

If the second bound in (67) failed, take a sequence of phases and matching pairs, with the phases converging modulo $2\pi$ to $\alpha_0$. Pass to weak limits of
$\Re(e^{i\alpha}\beta)$ and $\Im(e^{i\alpha}\beta)$ as bounded real measures $\mu,\nu$ on the fixed closed annulus. By the local estimate for the small projected mode and the two-face prescription, $\mu$ vanishes in the open cone $\mathcal C$. On the core $|X|<a$ equation (68) gives
\[
       \cos(z+\alpha_0)=
          \frac{\cos|\cdot|}{4\pi|\cdot|}*\mu
            -\frac{\sin|\cdot|}{4\pi|\cdot|}*\nu .                 \tag{69}
\]
The second kernel is smooth and solves Helmholtz even at zero. The first has no source in the open cone or core. Continue (69) on their connected union to the exterior end through the cone. Its right side decays, whereas the left side does not on a ray with nonzero vertical component. Such a ray exists in every nonempty open cone. This proves (67), for phases allowed to depend on the member of the sequence. The compact core and the fixed incident plane matter: a real projection of a decaying angular superposition need not contradict decay on that ray.

## 2. Cutting off the waist

Use real Hilbert spaces throughout the spectral argument. Write $D$ for $Q$ or a cut half and $T_D=(-\Delta_D+1)^{-1}$ for its Dirichlet resolvent. These operators are compact on $L^2(D)$ by zero extension to a fixed ball. For $\varphi=T_D f$,
\[
             \|\varphi\|_{H^1}+\|\varphi\|_\infty\le C\|f\|_2.
\]
The energy bound is immediate. For the other bound compare with the whole-space solution for $|f|$ extended by zero, by testing the difference with the positive part. This test belongs to $H^1_0(D)$ by approximation of $\varphi$ from within and the nonnegativity of the comparison solution. The kernel $e^{-|X|}/(4\pi|X|)$ is in $L^2(\mathbb R^3)$, giving the estimate. In particular $w=2T_Q w$ gives a uniform $L^\infty$ bound.

Use $0\le\chi\le1$ vanishing near the waist and tending to one with $\|1-\chi\|_{H^1(\mathbb R^3)}=o(1)$. For the circle take $1-\chi$ equal to one within distance $2\delta$, zero above $\sqrt{2\delta}$, interpolated linearly in log distance. The squared norm is $O(1/|\log\delta|)$ by tubular coordinates. Otherwise use capacity cutoffs on successively smaller neighborhoods, with a diagonal choice. Cutoffs can be chosen Lipschitz for each member. Put $\chi_\pm=\mathbf1_{\{\pm z>0\}}\chi$ on $Q$. Multiplication by each $\chi_\pm$ sends $H^1_0(Q)$ into the zero-trace spaces of $Q$ and the respective half after restriction or extension by zero. In fact the jump set misses $Q$ locally by the waist condition, so the weak gradient in $Q$ is the restricted ordinary gradient, bounded at each stage. Approximation by compactly supported functions then proves the assertion.

For either real quadrature $u$ write $v=\chi_\pm u$. In the full room and on the selected half one has
\[
 \|v-2T_D v\|_2\le C\|\nabla\chi\|_2,\qquad
 \int_D(|\nabla v|^2-|v|^2)=\int_Q|\nabla\chi_\pm|^2 u^2 .           \tag{70}
\]
For the first assertion test against a real unit $f$ with $\varphi=T_D f$, extended by zero if necessary. The weak equation with test $\chi_\pm\varphi$ leaves only
$\int_Q (u\nabla\varphi-\varphi\nabla u)\cdot\nabla\chi_\pm$, bounded as claimed by the resolvent and mode estimates. The second follows by testing with $\chi_\pm^2u$. These estimates also apply to any unit real combination of the two original phases.

By (67) in an angular cap strictly in each hemisphere, and since removing $1-\chi$ costs $o(1)$ in $L^2$ on the bounded modes, the two cutoff phases in a given half have a uniform positive smaller Gram eigenvalue. In the full space the four cutoffs have disjoint supports between halves and the same lower Gram bound. The spectral multipliers of $I-2T_D$ are $(\lambda-1)/(\lambda+1)$, bounded away from zero outside every fixed neighborhood of 1. Therefore (70) gives at least two levels near 1 on either side and four in $Q$ by dimension. In the circular case intervals of radius $C/\sqrt{|\log\delta|}$ suffice on choosing $C$ sufficiently large. Neither this count nor any assumption of a simple limit eigenvalue is used to force strict separation of the first level below.

## 3. If the first level approached one

Consider the upper half, writing it as $D_j$ along a subsequence. The lower half works identically. If the strict first-level assertion failed, the preceding variational bounds would give $\lambda_1(D_j)\to1$. The number of levels below two is bounded independently of $j$ by the spectrum on the enclosing ball. Order the eigenvalues with repetitions, extract a subsequence and let $p_*$ be the number of levels tending to one. These are the first $p_*$ and $\lambda_{p_*+1}$ is bounded away from one above. For the first $p_*$ take a real orthonormal basis of eigenfunctions. Their zero extensions are bounded in $H^1$, so pass to a subsequence converging strongly in $L^2$ and weakly in $H^1$ to an orthonormal family spanning a finite-dimensional real space $\mathcal V$. By (67),(70) the two cutoff phases have limits in this space after further extraction. Denote these limits by $U_1,U_2$. Every unit real combination has positive mass in each open pair of cones in the upper hemisphere, by (67). The same subsequence works for all cones, by strong convergence.

The subspace $\mathcal V$ is closed under absolute value. Given a fixed combination of the selected basis vectors, take the same coefficients before the limit. Absolute value preserves its energy and mass. Its form excess over $\lambda_1(D_j)$ tends to zero; the gap after $p_*$ places the absolute value within $o(1)$ in $L^2$ of the selected span. This proves the assertion, and hence closure under positive part, maximum and minimum. There is a basis of nonnegative functions $F_i$ with disjoint nonzero sets up to null sets. To see this, put $H$ equal to the sum of absolute values of any basis. On $\{H>0\}$ each ratio of a basis vector to $H$ has finite essential range: otherwise the functions $H(u/H-t)_+$, with successively increasing thresholds at arbitrarily many separated essential levels of that ratio, would be arbitrarily numerous independent members (evaluate on the successively separated ranges). All these ratios together have finitely many joint values up to null sets. For each such value take the positive part of $H$ minus a large constant times the sum of absolute deviations $|u-c_u H|$ from that value. This gives $H$ supported on exactly its level set, yielding the asserted basis.

Each nonnegative $F_i$ is a strong $L^2$ limit of nonnegative $f_{i,j}\in H^1_0(D_j)$ with bounded $H^1$ norms and
\[
            (-\Delta-1) f_{i,j}\to0\quad\text{in }H^{-1}(D_j).       \tag{71}
\]
For this take absolute values of converging linear combinations as above. The nonnegative form $\int(|\nabla v|^2-\lambda_1 |v|^2)$ tends to zero on these absolute values, and Cauchy–Schwarz for this form proves (71) against $H^1_0$ tests of norm at most one. No equation across an artificial internal boundary in the limit is assumed.

Each limit is a global weak subsolution
\[
                         -\Delta F_i\le F_i.                        \tag{72}
\]
For a nonnegative compact smooth test $\zeta$ use $\zeta\min(f_{i,j}/t,1)$ in (71) with fixed $t>0$. The gradient term differentiating the minimum has nonnegative sign. Pass to the limit by weak convergence of gradients and strong convergence of the bounded multiplier on compacta, then let $t\downarrow0$. The gradient of the limit vanishes almost everywhere on its zero set, giving (72).

## 4. Disjoint limits cannot occupy the same ray

For angular directions $\omega$ put
\[
                     a_i(\omega)^2=\int_a^b F_i(r\omega)^2\,dr .
\]
These functions $a_i$ belong to $H^1(S^2)$: the angular derivative of the Hilbert space norm is bounded by the norm of the derivative, with the radial weights equivalent on $[a,b]$. The same argument applies to subintervals and approximants. We claim
\[
                 a_i a_l=0\quad(i\ne l),\qquad
                 a_i(\omega)a_l(R\omega)=0\quad\text{for all }i,l    \tag{73}
\]
almost everywhere. The second follows by strong convergence because the angular supports of $Q$ and $RQ$ are disjoint for each geometry: on a ray precisely one radial ordering can hold strictly.

For the first, let $F,G$ be two disjoint limits with approximants $f_j,g_j$ as in (71). If their ray masses overlapped on a set of positive angular measure, after interchanging them there would be four compact nondegenerate ordered radial intervals
$I_1<I_2<J_1<J_2$ strictly in $(a,b)$, on a positive-measure set of whose directions $F$ has positive mass in both $I$ intervals and $G$ in both $J$ intervals. Indeed the two radial functions are continuous on almost every ray by one-dimensional $H^1$, with disjoint open nonzero sets, and one can select intervals by a countable rational choice.

Set
\[
        \zeta_j(\omega)=\min(1,\|f_j\|_{L^2(I_1;dr)},
                                     \|g_j\|_{L^2(J_2;dr)}).
\]
The weights are bounded in angular $H^1$, converging strongly in $L^2$ to the corresponding $\zeta_0$. Choose a smooth radial cutoff $\eta$ equal to one on $I_2,J_1$ supported strictly between $I_1$ and $J_2$. Then $h_j=\eta\zeta_j$ belongs to $H^1_0(D_j)$ with uniform bounds on $H^1$ and $L^\infty$. For this step the **single radial interval** is essential. Approximate the two functions by compactly supported smooth functions within $D_j$. For the resulting angular weights, directions in the closure of their nonzero sets have a point of each of the two outer compact supports on the ray in the chosen end intervals. The whole intermediate segment belongs to $D_j$, giving compact support for the product. Convergence in $L^2$ and boundedness in $H^1$ suffice to pass to $H^1_0(D_j)$ at this fixed $j$.

For fixed $\epsilon>0$, test the $f_j$ equation by $h_j^2/(f_j+\epsilon)$. This belongs to $H^1_0(D_j)$ with norm bounded independently of $j$ for fixed $\epsilon$, by the bounded Sobolev product and the Lipschitz reciprocal on nonnegative values. The weak equation gives
\[
 \int h_j^2|\nabla\log(f_j+\epsilon)|^2
       \le 4\int|\nabla h_j|^2+o_\epsilon(1).
\]
Indeed the source term $\int h_j^2 f_j/(f_j+\epsilon)$ enters with a minus sign in estimating the left side. The notation $o_\epsilon(1)$ is for $j\to\infty$ first. Pass to the limit by weak lower semicontinuity: coefficients $h_j/(f_j+\epsilon)$ are bounded and converge almost everywhere after extraction, so the weighted gradients converge weakly. The resulting bound for $\eta\zeta_0\nabla\log(F+\epsilon)$ is independent of $\epsilon$.

On every selected ray up to null sets, $\zeta_0>0$ and $F$ is positive somewhere on $I_2$ but zero somewhere on $J_1$ by disjointness and continuity. We take $\eta$ equal to one on the **whole** segment between and including those two intervals. On that segment the integral of the squared radial derivative of the logarithm tends to infinity by the fundamental theorem of calculus and Cauchy–Schwarz. Fatou contradicts the bound just proved. This proves (73), without treating the varying domains as nested.

## 5. An open angular disk with only one real direction

Choose an interior upper-hemisphere Lebesgue point $\omega_0$ of $a_1$ with value $A_0>0$, also a differentiation point for its square. In a smooth local angular chart centred there, there are arbitrarily small circles centred at zero on which the one-dimensional trace of $a_1$ is uniformly at least $A_0/2$. Indeed on the unit annulus after rescaling by $\rho$, the squared $L^2$ deviation from $A_0$ tends to zero by differentiation. The Dirichlet integral tends to zero by absolute continuity and **dimension two**. Integrating the circular $H^1$ norms over radii from one to two and using one-dimensional Sobolev embedding gives the claim. Choose a good radius for all the finitely many almost-everywhere restrictions in (73), and for the Sobolev traces of the $F_i$ on the corresponding cone sides. Such radii have full measure apart from the requirement on $a_1$, which holds on positive-measure sets. By (73) the other $a_l$ vanish on that circle, and **all** $a_l$ vanish on its rotation by $R$.

Consequently the other $F_l$ have zero trace on the lateral side of the indicated narrow cone. The radial norms on a.e. such slice are the integrals of the actual sliced functions by Fubini and Sobolev slicing in the angular chart. Truncate the cone also at $a/2,2b$, where the functions are already zero. Testing (72) by $F_l$ restricted to this region and extended by zero, legitimate by nonnegative $H^1_0$ approximation, gives
$\int|\nabla F_l|^2\le\int|F_l|^2$ there. Angular Dirichlet Poincaré on a disk of radius $O(\rho)$ in the chart instead gives
$\int|F_l|^2\le C b^2\rho^2\int|\nabla F_l|^2$.
Take $\rho$ sufficiently small. All the other basis functions vanish on the open cone, and all the basis functions vanish on its rotation by the same argument. On the pair of cones $U_1,U_2$ are therefore real multiples of at most the single $F_1$. Some unit real combination has zero mass there, contrary to (67). This proves the strict first-level assertion of (65). In particular, positive mass on each angular pair by itself was not used to claim disjoint supports impossible. The interval test and the angular disk argument are needed.

## 6. The odd half-annulus

On the upper half-annulus $a<|X|<b$, $z>0$, take the Dirichlet subspace odd under $R$. Each member of $H^1_0(Q^+)$ extends by zero and subtraction of its rotation into this subspace, doubling both squared norm and energy by disjointness. Thus its third variational level is at least the third level of the odd half-annulus. The same holds below. Odd reflection in $z=0$ reduces the comparison problem to full-shell spherical harmonics odd both under $R$ and this reflection. The azimuthal integer $m$ is odd and $l-|m|$ is odd, so $l$ is even, beginning with $l=2,m=\pm1$. Hence degree two supplies two copies of the first radial level, followed by the smaller of the second degree-two radial level and the first degree-four radial level. This follows by separating in the orthogonal spherical basis; after multiplication of the radial function by $r$, the radial Dirichlet operator is $-\partial_r^2+l(l+1)/r^2$ on $(a,b)$, strictly increasing in $l$ in the form sense.

In particular comparison with the full-to-zero radial intervals $(0,b)$ gives the test (66), with strict increase from removing $(0,a)$ at $a>0$. For explicitness, the strict increase follows by the variational principle: if an index were unchanged, the extended initial span of that dimension on the smaller interval would contain a nonzero vector orthogonal to all earlier levels on the larger, giving equality in the Rayleigh bound and hence an eigenfunction vanishing on an open interval. The spherical zeros come directly from the regular solution $r j_l^{\rm sph}(r)$ of the unit-energy equation.

Here is a check that the smaller ball threshold exceeds 8. Positive zeros of the regular radial solution have separation greater than $\pi$, including the distance to the first from zero, by integration on the intervening interval and the one-dimensional Poincaré inequality with the strictly positive centrifugal term. At $x=8$, the regular functions have
\[
 x^3 j_2^{\rm sph}(x)=(3-x^2)\sin x-3x\cos x<0,\qquad
 x^5 j_4^{\rm sph}(x)=(105-45x^2+x^4)\sin x+(10x^3-105x)\cos x>0 .
\]
These formulas solve the radial equation after multiplication of the functions by $x$ and have positive leading behavior at zero. The signs use $0<8-5\pi/2<0.15$, so $\sin8>0.98$ and $-0.15<\cos8<0$. The $l=2$ solution has exactly one zero by 8. For $l=4$, its first zero is beyond $\sqrt{20}$ by convexity while positive below that point. In fact it is beyond $\sqrt{20}+\pi/2$: starting there with positive value and derivative at $\sqrt{20}$, the equation written as $u''+u=20u/r^2$ gives a positive sine-kernel correction up to the first putative zero in that length. The second zero would thus be beyond 8. Positivity at 8 excludes the first as well.

One may use the exact annulus threshold. For $a>0$ let $b_4(a)$ be the first zero after $a$ of $u_4$ solving
\[
        u_l''+(1-l(l+1)/r^2)u_l=0,\qquad u_l(a)=0,\quad u_l'(a)=1 .
\]
Then (65) requires $b\ge b_4(a)$. Indeed the degree-four first radial level is strictly below the second degree-two level on every $(a,b)$. At unit energy take $u_2$ and form $v=(\partial_r-4/r)(\partial_r-3/r)u_2$, a degree-four solution by differentiation. At every zero of $u_2$, including $a$, $v=-7u_2'/r$. The signs alternate, so $v$ has a zero in each of the first two intervals. Between these two zeros $u_4$ has one by Sturm separation (use the constant nonzero Wronskian since $v(a)\ne0$). Thus $b_4(a)$ is strictly below the second zero after $a$ of $u_2$. Scaling proves the radial level comparison at any interval, and strict domain monotonicity yields the stated test. Zeros exist by comparison with a positive constant frequency squared at large radius.

**Scope.** For $k$ in the original units use $ka,kb$ for dimensionless radii. Equations (65)–(66) do not assume the minimum radius is the radius of an outgoing source representation. If an even outgoing field of the type (4) had two complete admissible radial zero graphs in its source-free region, its restrictions would be the two true exterior totals by uniqueness, and hence would obey every test above. The half-turn acts within each hemisphere, which is why each half receives both phases. Merely prescribing the equatorial reference $R_0=8$ does not impose (66) on the maximum radius. A larger body, or one without a small waist, has not been excluded by that comparison. No claim is made for all topologies by this radial argument.
