# A resonantly illuminated exterior bay that no hidden graph can return

Author proof for the CB mirror experiment. This is an exclusion theorem. It gives finite legal examples and an open family where a constraint on the prescribed **physical** pressure has the wrong sign for every admissible hidden return. The proof uses no analytic continuation along a special complex curve and no upper bound on the multiplicity of a room eigenvalue.

Use coordinates $X=(x,y,z)$, $u=(y,z)$, $\xi=(x,y)$, $M(x,y,z)=(-x,y,z)$ and $J(x,y,z)=(x,-y,z)$. In auxiliary length units write the incident plane as $p=e^{ikz}$ and keep the coefficient exactly one. Positive finite $k$ selected during the construction are converted to the prescribed frequency in §7 by scaling the bodies. All scattered fields are outgoing in three dimensions.

## 1. A signed test which involves only the visible pressure

For graph bodies write $A=\{u\in P,\ f(u)<x<g(u)\}$, $B=MA$, where the sheets join smoothly at the outer fold. We take $g>0$, $g+f>0$, $f<0$ on an annulus and $f>0$ on both complementary regions in $P$. The inner positive region $I$ is a disk, its common-fluid gap is hidden, and the outer region connects to infinity. With $E$ the unbounded common fluid, $O=\mathbb R^3\setminus\bar E$, $Q=O\cap G_A$, the negative back $x=-g$ and negative front $x=-f$ over the outer positive region comprise the exposed artificial wall $\Sigma=\partial E\cap\partial B\cap G_A$. Here and below the fold interior is included. The rest of the boundary of $Q$, up to its seams, is a genuine graph wall $\Gamma$ of $A$, with outward normal of $Q$ having $n_x>0$. Indeed the lower endpoint of each $Q$ fiber is $-g$, and the upper endpoint is $f$ inside the outer zero contour of $f$, and $-f$ outside it. Thus $n_x<0$ only on the back of $\Sigma$. The normal on $\Sigma$ points into $E$. The geometry of the two zero contours is specified in §5.

Write $Z=U_O[p]$ and $\beta=\partial_n Z|_\Sigma$. For any true equality of the measured complete complex far fields,
\[
                         \int_\Sigma n_x|\beta|^2\,dS <0 .       \tag{B1}
\]
In fact Rellich and continuation identify $U_A,U_B$ on $E$. Their wall traces there are zero on all the exposed faces. Thus the common field equals the unique $Z$. On $Q$ the function $w=U_A|_Q$ is a Dirichlet eigenfunction with $\partial_n w=\beta$ on $\Sigma$. This uses the actual solution across the artificial wall, and makes no identification of the two totals in the hidden fluid. The vector
\[
 \mathcal T(w)_j=2\operatorname{Re}(\overline{w_x}\,\partial_jw)
                           -\delta_{xj}(|\nabla w|^2-k^2|w|^2)
\]
has zero divergence by the equation. Its flux on a zero face is $n_x|\partial_n w|^2$. The physical $U_A$ is smooth on the fluid side up to its smooth wall including at the seams. Applying the divergence theorem on the piecewise smooth $Q$ gives (B1), since the real wall contribution is positive by Cauchy uniqueness and the nonzero plane at infinity. This proof only requires $n_x\ge0$ on the real wall with strict inequality on some open patch.

For rigor away from any corner regularity issue we will violate (B1) by compactly supported tests in $x<0$. Pick a smooth $0\le\sigma\le1$ equal to one for $x\le-4$ and zero for $x\ge-3$. Let $\zeta$ be a smooth compact spatial cutoff equal to one on a fixed neighborhood of all the bodies. Take a second smooth nonnegative cutoff $\theta\le1$ supported in $-1<x<0$. In our examples $g>4$, so $n_x\ge0$ on the part of $\Sigma$ where $1-\sigma>0$. In particular (B1) is contradicted if
\[
 \begin{split}
 L(Z)&=-\int_E \nabla(\sigma\zeta+\theta)\cdot\mathcal T(Z)\,dX\\
     &=\int_\Sigma(\sigma+\theta)n_x|\beta|^2\,dS>0 .             \tag{B2}
 \end{split}
\]
The second equality uses the **opposite** normal of the exterior, and the cutoffs see no seam. We will prove (B2) directly for physical $Z$. In particular no a priori regularity of $\beta$ at the exterior edge is used to conclude the impossibility of a match.

## 2. A housing, a bay and the actual plane

An intermediate problem uses a flat screen. It will be approximated by finite smooth bodies. Let
\[
 D_0=(-6,6)\times(-5,5)\times(-14,0),\qquad
 C=(-a,a)\times(-a,a)\times(-a,0),\qquad
 E_0=\mathbb R^3\setminus\overline{D_0}.
\]
Here $a>0$ will be small, less than $1/4$. At $z=0$ the housing and the bay share the square $|\xi_1|,|\xi_2|<a$. Open the disk
\[
        D_\varepsilon=\{z=0,\ |\xi|<\varepsilon\},\qquad
        E_\varepsilon=E_0\cup D_\varepsilon\cup C,\qquad
        0<\varepsilon<a/4 .
\]
$E_\varepsilon$ is open and connected. The remainder of the square is a zero-thickness sound-soft screen. All Dirichlet traces are zero on the solid and the screen, with the two traces across the open disk identified. This is a model for the *visible* resonating bay in $E$ and is separate from the hidden chamber over $I$.

Let $\lambda_0=3\pi^2/(2a^2)$, the simple first Dirichlet eigenvalue of $C$, and $\phi$ its real positive $L^2(C)$-normalized product of the first three sine factors. Then $q=\partial_z\phi$ on the top patch is nonzero at $\xi=0$. For the closed housing let $Z_0(k)$ denote the physical total in $E_0$ and $b(k)=-\partial_z Z_0(k)$ its normal derivative *out of* $E_0$ at the same patch. We choose $a$ so that
\[
                            b(\sqrt{\lambda_0})(0)\ne0 .           \tag{B3}
\]
This choice uses the stipulated plane itself. Scaling the little box alone lets $\sqrt{\lambda_0}$ vary over an interval with the housing fixed.

Here are the analytic and variational details for that selection and for later limits. Truncate at a fixed large sphere $\partial B_R$ outside all bodies and cutoffs. Use the outgoing sphere operator $\Lambda_k$ and the right-hand data $(\partial_r-\Lambda_k)p$, so the form on the appropriate zero-trace subspace is
\[
  \int_{B_R}(\nabla U\cdot\nabla\bar v-k^2U\bar v)
        -\langle\Lambda_k U,v\rangle_{\partial B_R}.             \tag{B4}
\]
All functions in the interior integral are extended by zero through the solid. The subspace for the screen additionally has zero trace on the closed part of the square. Equivalently glue the $H^1$ functions on $C$ and $E_0$ across the opening with equal traces and use zero traces on all remaining interior faces. This equivalence follows from the Sobolev trace rule on the two boxes and the intervening solid, or by integration by parts face by face. The sphere condition gives the usual unique outgoing extension of the scattered part, with the decaying harmonic condition at $k=0$.

For clarity, the spherical eigenvalues of $\Lambda_k$ on degree $l$ are
\[
  -\frac{l+1}{R}+ik+k\,\frac{P_l'(kR)}{P_l(kR)},\qquad
  P_l(z)=\sum_{j=0}^l\frac{(-iz)^j}{j!}
                 \prod_{r=0}^{j-1}\frac{2(l-r)}{2l-r}.
\]
Indeed the outgoing radial solution is a nonzero constant times $z^{-l-1}e^{iz}P_l(z)$, by substitution into the radial equation. $P_l(0)=1$ and there is no positive real zero by constancy and nonvanishing of the outgoing radial flux for positive real $k$. The product factors are bounded by one and converge to one at each fixed order, hence $P_l\to e^{-iz}$ locally uniformly together with derivatives. The last two terms of the eigenvalue are bounded and analytic in a common complex neighborhood of each real $k\ge0$, locally uniformly in $l$. Thus (B4) is an analytic compact perturbation of the coercive form with gradient plus mass and the positive sphere term $(l+1)/R$. Here compactness uses the bounded ball interior and boundary trace embeddings into $L^2$. At zero frequency uniqueness follows from the positive energy and the sphere term. At $k>0$ the imaginary part of each outgoing sphere eigenvalue is strictly positive by the same flux identity. A homogeneous solution has zero trace and normal derivative at the sphere and hence vanishes in the entire connected fluid. This applies both to the closed housing and to the open disk model. Consequently the inverse is locally analytic near every such real $k$, by a Neumann expansion at that parameter. For the closed housing it gives a uniform local $H^1$ bound on the outgoing inverse applied to compactly supported $L^2$ sources for $k$ in a fixed compact positive interval.

It follows that $b(k)(0)$ is real analytic in $k$ down to zero. Indeed on a fixed small patch at the center of the flat face, odd reflection of $Z_0$ gives the homogeneous equation across the face. Local interior estimates give analyticity of the family also in higher local Sobolev norms, by the locally uniform estimates for complex $k$ and the Cauchy integral formula applied to the $H^1$ family on a small complex circle about each real $k$. At $k=0$ the harmonic total is zero at the face and tends to one at infinity. It is strictly positive in the fluid by the maximum principle and has nonzero boundary derivative by the interior ball barrier at the center. Therefore (B3) holds for a choice of $a$ in every sufficiently small open interval of sizes. We impose below that $a$ is also small enough for the simple geometric asymmetry test in §5.

## 3. Full small-disk calculation

Write $\lambda=k^2$ in a fixed compact neighborhood of $\lambda_0$ containing no other Dirichlet level of $C$. Let $V_\varepsilon$ be the closure of smooth compactly supported disk traces extended by zero on the plane in the norm
\[
       \|f\|_V^2=\int_{\mathbb R^2}|\eta|\,|\widehat f(\eta)|^2\,d\eta ,
\]
using the unitary Fourier transform. Here and only in this disk calculation $f$ denotes an aperture function. The norm is equivalent to the supported $H^{1/2}$ norm. In particular $\|f\|_2\le C\varepsilon^{1/2}\|f\|_V$. To see it, split at $|\eta|=c/\varepsilon$, bounding the low part by the support estimate $\|\widehat f\|_\infty\le C\varepsilon\|f\|_2$ and absorbing it for sufficiently small $c$. The identification with all $H^{1/2}$ traces supported on the closed disk follows by contracting to a smaller disk and mollifying. Thus every common disk trace from the variational space in (B4) belongs to this space, using a plane cutoff near the disk.

Let $N_E$ be the outgoing Dirichlet-to-normal map for the *homogeneous incident-free* exterior of the housing with trace $f$ on the disk and zero on the remaining wall. Let $N_C$ be the interior map with the corresponding data in $C$. Both normals point out of their respective fluids. Put $|D_\xi|$ for the form operator of the above norm restricted to disk tests. As operators $V_\varepsilon\to V_\varepsilon^*$, uniformly in $\lambda$,
\[
 \begin{split}
 N_E &= |D_\xi|+R_E,\qquad \|R_E\|\le C\varepsilon,\\
 N_C &= |D_\xi|+R_C+\frac{q\otimes q}{\lambda-\lambda_0},
                         \qquad \|R_C\|\le C\varepsilon .          \tag{B5}
 \end{split}
\]
The second line excludes the pole, with continuous regular part through it. Here $q\otimes q$ sends $f$ to $q\int_{D_\varepsilon}q f$, and $q$ is real. Duality against a test uses its complex conjugate.

To prove (B5), lift the aperture trace on either side by the flat harmonic extension with Fourier multiplier $e^{-|z||\eta|}$ times a fixed smooth cutoff equal to one near the disk, supported strictly within the flat patch tangentially. Call the lifting $L f$. Its normal trace on the disk is $|D_\xi| f$. The uncut gradient norm is $\|f\|_V$ and the squared bulk norm is $\frac12\int|\eta|^{-1}|\widehat f|^2\le C\varepsilon^2\|f\|_V^2$. Indeed below $1/\varepsilon$ use $\|\widehat f\|_\infty\le C\varepsilon^{3/2}\|f\|_V$, and above it use $|\eta|^{-1}\le\varepsilon^2|\eta|$. On the support of cutoff derivatives both the harmonic extension and its gradient are bounded by $C\|f\|_1\le C\varepsilon^{3/2}\|f\|_V$ from the explicit kernel $|z|/(2\pi(|z|^2+|\xi|^2)^{3/2})$ and separation. Hence $r_f=(-\Delta-\lambda)Lf$ has $L^2$ norm at most $C\varepsilon\|f\|_V$.

For the exterior, subtract the homogeneous-boundary outgoing resolvent applied to $r_f$. This correction has local $H^1$ norm and Laplacian $L^2$ norm at most $C\varepsilon\|f\|_V$. Its normal derivative tested against $Lh$ is bounded by $C\varepsilon\|f\|_V\|h\|_V$ by Green's formula. On the cavity side use the same construction with the Dirichlet inverse, splitting off its ground-state projection. Green's formula gives
\[
 \int_C r_f\phi=(\lambda_0-\lambda)\int_C (Lf)\phi
                                +\int_{D_\varepsilon} q f.
\]
Thus the resulting cavity field is
\[
 Lf-\phi\int_C (Lf)\phi
      -(-\Delta_C^D-\lambda)_{\perp}^{-1}r_f
      +\phi\,\frac{\int q f}{\lambda-\lambda_0},                 \tag{B6}
\]
where the perpendicular inverse includes projection off $\phi$. All regular corrections to the lifting again obey the preceding $H^1$ and Laplacian bounds by the spectral gap. This proves (B5), with continuity in $\lambda$ by the resolvent formulas.

Set $G=N_E+N_C-q\otimes q/(\lambda-\lambda_0)$ using the regular values also at $\lambda_0$. Then $M_\varepsilon=G^{-1}$ exists for small $\varepsilon$, and
\[
 M_\varepsilon=(2|D_\xi|)^{-1}+O(\varepsilon)
             \quad\text{from }V_\varepsilon^*\text{ to }V_\varepsilon
\]
by the Riesz isometry for the defining norm and a Neumann series. Let
\[
 K_\varepsilon=\int q M_\varepsilon q,\qquad
 J_\varepsilon=\int q M_\varepsilon b(k)
\]
on the disk. With the positive real constant
$d_*=\int_{D_1}(2|D_\xi|_{D_1})^{-1}1$ on the unit disk,
\[
 \begin{split}
 K_\varepsilon&=d_*\varepsilon^3 q(0)^2+O(\varepsilon^4),\\
 J_\varepsilon&=d_*\varepsilon^3 q(0)b(k)(0)+O(\varepsilon^4).
 \end{split}                                                     \tag{B7}
\]
Indeed bounded functions define dual functionals of norm at most $C\varepsilon^{3/2}$ times their sup norms. Replacing each by its center value costs one more factor of $\varepsilon$ by local smoothness, uniform near the chosen frequency. The inverse of the restricted $2|D_\xi|$ acting on a constant rescales by a factor $\varepsilon$ in amplitude and the disk integration by $\varepsilon^2$. Positivity and strict nonzero of $d_*$ follow from the positive form and the nonzero constant functional.

## 4. Choosing a real frequency and measuring the two physical fluxes

The opening equation for the actual plane is $N_E f+b(k)+N_C f=0$. The cavity ground coefficient $A_\varepsilon$ and the disk trace thus satisfy
\[
 f=-M_\varepsilon b(k)-A_\varepsilon M_\varepsilon q,\qquad
 (\lambda-\lambda_0+K_\varepsilon)A_\varepsilon=-J_\varepsilon,
 \qquad
 A_\varepsilon=\frac{\int qf}{\lambda-\lambda_0}.
 \tag{B8}
\]
These signs use the opposite outward normals on the two sides, with zero sum of normal derivatives. Conversely these equations yield the unique physical field. Indeed solve on each side, match the common trace on the disk, and sum the two weak equations. All test traces there belong to $V_\varepsilon$, so no residual aperture-rim source occurs.

For every small $\varepsilon$ choose a real $\lambda_\varepsilon$ such that
\[
                   \lambda_\varepsilon-\lambda_0+
                         \operatorname{Re} K_\varepsilon(\lambda_\varepsilon)=0 .
\]
Continuity and (B7) give a root between $\lambda_0-2d_*\varepsilon^3 q(0)^2$ and $\lambda_0-d_*\varepsilon^3 q(0)^2/2$. This avoids the cavity pole. The imaginary part of $K_\varepsilon$ there is nonzero. Otherwise (B8) with the incident datum set to zero and $A_\varepsilon=1$ would give a nonzero homogeneous outgoing solution in the connected fluid, contradicting uniqueness of (B4). At $k_\varepsilon=\sqrt{\lambda_\varepsilon}$ the actual numerator is bounded below in modulus by $c\varepsilon^3$ by (B3) and (B7), while the remaining denominator is at most $C\varepsilon^4$ in modulus. Therefore
\[
        |A_\varepsilon|\ge c/\varepsilon,\qquad
           \|f/A_\varepsilon\|_V\le C\varepsilon^{3/2}.
\]
No estimate of the next term of the width of this resonance is needed.

Call the total field of the open-screen problem $Z_\varepsilon$. It follows from (B6), the exterior lifting estimate and the bounded housing solution that after zero extension through the solid
\[
          Z_\varepsilon/A_\varepsilon \longrightarrow
              \phi\,{\bf1}_C\quad\text{strongly in } H^1(B_R).     \tag{B9}
\]
Indeed the regular cavity part divided by $A_\varepsilon$ tends to zero in $H^1(C)$ and the normalized exterior tends to zero in $H^1(E_0\cap B_R)$. The traces glue at the aperture and the limiting ground state vanishes on every face.

Choose $\theta$ in (B2) fixed, supported in a small ball about $(-a,0,-a/2)$ meeting only the left face of $C$, nonnegative and positive at the center. For the **volume** functional in (B2), evaluated with zero-extended fields and $k=k_\varepsilon$, (B9) gives
\[
 |A_\varepsilon|^{-2} L(Z_\varepsilon)
   \longrightarrow
 -\int_C \nabla\theta\cdot\mathcal T_{\sqrt{\lambda_0}}(\phi)
   =\int_{\partial C\cap\{x=-a\}}\theta\,|\partial_n\phi|^2>0.      \tag{B10}
\]
Here $\sigma\zeta$ vanishes near $\bar C$ and the minus sign in the volume expression cancels the outward normal component $-1$ of $C$ on its left face. We require no pressure regularity at the screen aperture. Now **fix a positive finite** $\varepsilon$ so small that (B10) has strict positive sign. The next approximation is at this fixed aperture and its fixed frequency.

## 5. Replacing the screen by legal smooth graph pairs

We detail this geometric step since a screen itself would violate the assumptions on the material. Let $0<t\ll\varepsilon$ tend to zero. Take a smooth rounded rectangle $P_t$ approximating
\[
                (-5-3t,5+3t)\times(-14-3t,3t)
\]
in the $(y,z)$ plane. Inside it take a smoothly rounded simple domain $U_t$ obtained from $(-5,5)\times(-14,t)$ by cutting out
\[
           [-a,a]\times[-a,-t]\quad\text{and}\quad
           [-\varepsilon,\varepsilon]\times[-2t,t].
\]
Thus a single indentation from the top leads through a narrow passage to the bay. Before rounding the boundary is a simple polygon, with the narrowed top part cutting through the small upper strip. Round all corners in disjoint disks of radius at most $t^2$, preserving $y$ reflection and making no change elsewhere. This can be done by replacing each right-angle turn by a smooth monotone turn through that angle with curvature flat at the joins, shrinking the turn to the prescribed disk. Both rounded domains are smooth disks and $\overline{U_t}\subset P_t$ with distance at least $t$ to the outer boundary. Let $I$ be the disk of radius $a/4$ about $(0,-7)$, compactly inside $U_t$. It is separate from the bay. It stays fixed at this smooth step.

Choose smooth initial sheets on the interior of $P_t$ as follows, with all choices $J$-even. They are understood as smooth joined sheets at the fold.

* Set $g=6$ away from the fold collar. On $U_t\setminus\bar I$ set $f=-1/2$ away from the zero collars and inside $I$ set $f=a/10$ away from its zero collar.
* On $P_t\setminus\overline{U_t}$ away from these collars and the fold collar, take a positive smooth function which equals $a$ for $z\le-3t$ and for $z\ge2t$, and equals $R_t(y)$ for $|z|\le t$. Use smooth convex interpolations in between. Here $R_t>0$ is a smooth even approximation converging uniformly to $(\varepsilon^2-y^2)_+^{1/2}$ and bounded by $2\varepsilon$ for small $t$, obtainable by mollification and adding a small constant.
* In very thin tubular neighborhoods of $\partial U_t,\partial I$, take $f$ equal to signed distance, positive on the desired positive side, then interpolate to the above prescriptions by smooth convex cutoffs on the respective sides. The widths can be taken below $t^3$, inside the smooth distance neighborhoods, mutually disjoint and small compared to $a/10$. Thus $f$ has exactly these two zero contours with $|\nabla f|=1$ there.
* At the outer fold use the interior distance $s$ to $\partial P_t$ and the pair $g=5+\sqrt{s/\eta_t}$, $f=5-\sqrt{s/\eta_t}$ for $s<\eta_t/4$. Interpolate smoothly back to the preceding values by $s=\eta_t$ with a common convex cutoff. Here $0<\eta_t<t^3$ is chosen within the smooth distance strip. The signed square root is a smooth wall parameter through the join. Throughout, $g\ge5$, $f<g$ in the interior and $g+f>0$.

We can and do remove flat or rotational patches from the physical examples. Here is an analytic approximation preserving the two slopes. For fixed $t$ the center $c_0=(g+f)/2$ and squared half-width $d_0=((g-f)/2)^2$ are smooth through the fold, where $c_0=5$, $d_0=s/\eta_t$ from the inside. Extend them smoothly across the boundary on a box with $c_0>0$ and $d_0<0$ outside the closed footprint. Approximate them in $C^2$ there by real analytic $J$-even functions $c,d$ (extend to a larger box, use a smooth cutoff, convolve with narrowing Gaussians and symmetrize). For sufficiently close approximation the zero set of $d$ is a smooth small graph over the fold, enclosing the new footprint. This follows from the nonzero normal derivative, monotonicity in a sufficiently small tubular neighborhood and the strict signs on the remaining compact parts. The same holds for $F=c^2-d$ and the two old zero contours, since there $c_0^2-d_0=gf$ has nonzero normal derivative. On the new footprint replace both sheets $c\pm\sqrt d$ by
\[
    W(c\pm\sqrt d),\qquad
    W=1+e^{-N F^2}
               \left(\frac{2c}{\sqrt{|\nabla F|^2+F^2}}-1\right).  \tag{B11}
\]
Here the notation means multiplication by $W$. This is positive real analytic and the denominator never vanishes there. The lower sheet is $W F/(c+\sqrt d)$, hence its gradient has length one at both zero contours. For each fixed $t$, $W$ can be taken uniformly as close to one as desired by sufficiently accurate approximation and large $N$. For the unperturbed functions the ratio in parentheses before subtraction equals one along both contours. Use a small neighborhood of these contours for uniform continuity and a positive lower bound on $|F|$ elsewhere. These choices preserve $g>4$, $g+f>0$, a simple joined fold, and all signs relative to the new contours. In taking $t\to0$, choose the perturbations to tend to zero, with the contour and footprint displacements below $t^4$. This is a diagonal choice at fixed $t$ first. Interior graph values can be taken uniformly within $t^4$ of the old ones on the common closed footprint, by continuity of the square root. In the very thin displaced fold strip both approach 5, by making the approximation sufficiently accurate for each fixed $t$.

For every resulting pair, $A$ is a nonempty bounded connected open material, since its fibers are open intervals over a disk and their middle section is continuous. Its entire boundary is the two sheets joined along the fold. There it is the regular analytic surface $(x/W-c)^2=d$, with $\nabla d\ne0$, and is everywhere embedded, compact, connected and one-sided. The exterior is connected, since the upper and lower parts can reach large $|x|$ and join outside the footprint. Reflection gives the same for $B=MA=MJA$. The two zero contours are disjoint and at the outer one the two actual walls meet orthogonally. On the inner disk the central common fluid is hidden and on the outer positive region it goes to infinity by the passage. The unbounded tails of the fibers also communicate outside the body. This proves the interface description in §1, with no additional hidden components. In particular the resonant bay in $E$ is open to infinity for every finite member.

The absence of a rotational patch follows without relying on the approximation parameter being nonzero. A nontrivial affine-axis rotation field tangent on an open patch would be tangent everywhere by real analyticity of the connected wall, hence would preserve the material, giving a repeated eigenvalue of its centered second-moment matrix. For small $a$ and then small $t$ this is impossible. Indeed the materials differ from the box $(-1/2,6)\times(-5,5)\times(-14,0)$ by volume at most $C(a^2+t)+o(1)$ as $t\downarrow0$, since only the bay and hidden disk footprints have nonvanishing modified areas, of order $a^2$. All coordinates are bounded. The normalized second moments of the box are the squares of $6.5,10,14$ divided by 12, giving strict gaps. This justifies the smallness requirement in §2. Reflections give the same result for $B$.

For the finite pair the inner disk and graph may be denoted $I_t,f_t$ after approximation. At fixed $\varepsilon,a$, their effective area tends to $\pi a^2/16$ and the hidden volume $2\int_{I_t} f_t$ tends to $(a/5)\pi a^2/16$. The symmetric difference volume $2\int_{P_t}(g_t-|f_t|)$ (using the perturbed footprint here) tends to
\[
   2\big[(6-1/2)(140-2a^2-\pi a^2/16)
              +(6-a)\,2a^2+(6-a/10)\pi a^2/16\big]>0.
\]
These follow by fiber integration and bounded convergence. The actual hidden gap lies in a slab of width at most $a/4$ for small $t$, hence its first Dirichlet eigenvalue exceeds $k_\varepsilon^2$ by the one-dimensional inequality and $k_\varepsilon<\sqrt{3/2}\,\pi/a$. The two true incident-plane fields have four independent real quadratures in the hidden region. Any common real combination would be a Dirichlet mode there by the two real walls, and each field has two independent phases by continuation to its plane plus decaying tail at infinity. The same conclusion need not be assumed when varying the hidden wall arbitrarily.

## 6. Strong convergence at a fixed open disk

Let $O_t$ fill the hidden chamber and let $E_t$ be its exterior. The following properties follow from the explicit graph construction.

1. Every compact subset of $E_\varepsilon$ eventually lies in $E_t$. Away from the opening this follows directly from convergence of the housing bounds and the constant bay gap in the interior of its footprint. At a point within $D_\varepsilon$ one has $|y|<\varepsilon$ and $|x|<(\varepsilon^2-y^2)^{1/2}$ with a strict margin locally. The narrowing corridor and all its interpolations retain gap above $|x|$ in that neighborhood up to the exterior, since $a>\varepsilon$, the fold has greater gap, and the zero contours stay away from such a compact subopening. This gives the assertion by compact covering.
2. Every compact subset of $D_0\setminus\bar C$ eventually lies in $O_t$. For $x$ outside the closed bay interval with a fixed margin this uses the upper bound $a+o(1)$ on the central gap away from the fold. For $u$ outside the closed bay footprint with a fixed margin the entire central gap is filled, including the separate hidden disk.
3. On each compact subpatch of the square at $z=0$ outside the closed disk, $O_t$ eventually contains that subpatch. For $|y|>\varepsilon$ the strip is material, while for $|y|<\varepsilon$ the limiting gap is $(\varepsilon^2-y^2)^{1/2}$. Near $|y|=\varepsilon$ the gap is uniformly small, also across the signed-distance transition. A compact patch of the screen there is separated from $x=0$. These statements are unchanged by the small perturbations in (B11).

Let $V_t\subset H^1(B_R)$ impose zero values in $O_t$ and $V_{\rm scr}$ the analogous solid and screen conditions in §2. By items 2 and 3 any weak limit of a bounded sequence from $V_t$ belongs to $V_{\rm scr}$, using the continuous planar trace for item 3. Conversely smooth tests supported a positive distance away from the solid and closed screen, allowed to reach the sphere, are eventually admissible by item 1. They are dense in $V_{\rm scr}$. Here are details at the screen. Initially truncate real and imaginary parts of a function to bounded values, converging in $H^1$. Cut out the finitely many edges and the disk rim by functions of arbitrarily small $H^1$ cost. For one finite smooth arc use a cutoff zero up to distance $\delta^2$ and one beyond $\delta$, linear in the logarithm of distance between, with squared gradient integral $O(1/|\log\delta|)$ from the tubular-volume bound $O(r^2)$, for instance by dyadic shells. Take products for finitely many arcs. For the bounded function the cost tends to zero by the product rule and absolute continuity of its gradient integral. Away from edges, a partition of unity leaves only flat faces with zero traces. Translate the zero extensions of the two separated sides slightly away from each face and mollify on a smaller scale, converging in $H^1$. The unchanged sphere needs no zero trace and the usual smooth approximation up to it suffices. This proves the stated density.

For fixed $k=k_\varepsilon$ solve (B4) on $V_t$ with the fixed incoming data. The solutions $Z_t$ are bounded in $H^1(B_R)$ uniformly as $t\to0$. Otherwise division by their norms and weak compactness give a homogeneous limiting solution in $V_{\rm scr}$, by the tests and density above. It is zero by outgoing uniqueness. Compactness in interior and sphere $L^2$, and the coercive-plus-compact decomposition of (B4), then force convergence to zero in norm, a contradiction. The same limit procedure without normalization identifies $Z_\varepsilon$ as the only possible weak limit. Strong convergence follows by testing with $Z_t$ itself. The compact terms and the fixed right side converge to the corresponding values at $Z_\varepsilon$, so the positive squared norm from the coercive part converges to its value there. Weak convergence in that equivalent Hilbert norm thus gives
\[
                   Z_t\longrightarrow Z_\varepsilon
                       \quad\text{strongly in }H^1(B_R).          \tag{B12}
\]
Equations (B10) and (B12) now give (B2) for all sufficiently small **finite** $t$, with the incident plane unchanged. This is a strict contradiction to (B1). No singular limit object is used as a legal body. In particular the narrow visible passage may degenerate along the auxiliary sequence, but each member selected for the exclusion has its own positive passage width and a finite strict pressure margin.

## 7. Scope, stability and transfer to the prescribed scale

The obstruction is a statement about a class of actual pressures and orientations. Once (B2) holds, *any* change of the hidden graph preserving the outer problem, the exposure and the sign $n_x\ge0$ on the real room wall (strict somewhere) remains impossible. There is no need to bound an internal modal multiplicity or to assume a simple room mode. If a lower input did realize $\beta$ and had the smooth traces necessary for a real return, the negative-room translation identity would require
\[
 \int_I\big(|h|^2+k^2|g_I|^2-|\nabla_u g_I|^2\big)
   =-\int_\Sigma n_x|\beta|^2-\int_{\Gamma_-}n_x|\partial_n w_-|^2<0 ,
\]
where $h=\partial_x w_-$. But the actual positive chamber requires this quantity to be strictly positive by [rooms-slices.md](rooms-slices.md) §1 with the mass coefficient $k^2$. Thus the incompatible row is a physical one before arbitrary hidden-wall motion. We have not inferred that $Ta=\beta$ alone has no solution in every such bay.

The conclusion persists on an open family of exposed shapes. For a fixed finite member, small smooth ambient diffeomorphisms equal to the identity near the truncation sphere, commuting with the mirror and preserving the stated support and orientation conditions, pull (B4) back to the original space. The gradient and mass coefficients converge uniformly to the original coefficients as the maps converge to the identity in $C^1$. Bounded invertibility gives $H^1$ convergence after pullback. Changing variables in the compact volume formula (B2) gives convergence of $L$ and preserves its strict sign. The same holds under a small change of frequency. This includes small changes of the visible wall away from the folds and the seams without analytic restrictions. One need not impose $J$ symmetry for this sign argument. More generally the same contradiction applies to any pair, mirror-related or otherwise, having a bounded comparison room for one physical field with zero true-wall traces, matched visible conormal of the filled envelope, and the same orientation and localized stress inequalities. It does not assert those hypotheses for arbitrary crossing pairs.

The order of choice is the small $a$ satisfying (B3) and the moment gaps, then the small disk $\varepsilon$ and real tuning by (B7)–(B8), then a sufficiently small positive $t$ and the analytic fitting at that $t$. To realize any preassigned $k_{\rm phys}>0$ and $d$, take $P e_3=d$ orthogonal and transform the selected bodies by $X\mapsto (k_\varepsilon/k_{\rm phys})P X$. Pulling back the total gives the exact coefficient-one plane in physical variables. The FF4 amplitude transforms by the scale factor $k_\varepsilon/k_{\rm phys}$ and the angular argument $P^\top\omega$, preserving inequality of the two full far fields. The sign from (B2) is invariant under this scaling of area and squared normal derivative. At the symmetric center $JA=A$ gives $MA=MJA$, so the test includes genuine half-turn pairs. General CB and the general hidden mirror problem remain open.
