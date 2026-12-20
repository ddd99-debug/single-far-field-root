# Does one prescribed unit plane and its full complex far field determine every legal three-dimensional Dirichlet material?

## Two exact chamber modes and arbitrary finite-order matching of the true core at a full crossing circle

Author construction at $k=1$, $d=e_3$. The physical incident field is exactly $e^{iz}$ and the scattered field satisfies the three-dimensional outgoing condition. The half-turn is $R(x,y,z)=(-x,-y,z)$. The result is intermediate. **It does not give equality of the two far fields.** The constructed true core field has a later noninteger term that is nonzero.

**Strongest version, §§11–12.** For every prescribed finite $N$ there is one pair of legal smooth bounded connected materials $A\ne B=RA$ with connected complete walls and connected own exteriors. Their two transverse crossing circles have right angle. The single connected chamber $Q=B\setminus\overline A$ has a Dirichlet eigenvalue at one with full real multiplicity exactly two, both eigenmodes even in $y$. On one whole circle the true field of $C=A\cap B$ divided by one positive number agrees through order $N$ with a fixed analytic local Helmholtz solution whose real and imaginary parts start at orders two and six. The wall jets also agree there with its two analytic crossing zero surfaces through that order. This gives a $C^N$ extension of the core field, but not an analytic one. The first obstruction retained in the imaginary difference is a nonzero fractional power of order greater than $N$. The near-spherical lobe used for the chamber spectrum also fails an independent macroscopic field test. The geometries and constants are allowed to depend on $N$.

### First version and geometry

There are distinct legal smooth materials $A,B=RA$ and a connected Lipschitz inner envelope $C=A\cap B$ with the following properties.

* The two walls meet transversely along two circles. One is $\Gamma=\{x=0,\ \rho=L\}$ with $\rho=\sqrt{y^2+z^2}$, $L>0$. Both circles are exposed to the exterior. The opening of $G_C$ at $\Gamma$ is $3\pi/2$. The two pieces of $\partial C$ lie respectively in $x>0$ and $x<0$ and are exchanged by reflection in $x=0$. The outer face of $A$ is connected and real analytic, continuing analytically through $\Gamma$. The two materials have connected entire boundaries and connected own exteriors.
* In physical coordinates
\[
       \rho=L-r\cos\theta,\qquad x=r\sin\theta,\qquad
                            (z,y)=\rho(\cos\varphi,\sin\varphi)
\]
the tangent opening is $|\theta|<3\pi/4$. For the actual $U_C$ and one **positive real** scale $\sigma$ there are positive continuous functions $a(\varphi),b(\varphi)$ such that
\[
 \begin{split}
  \sigma^{-1}\sqrt\rho\,\Re U_C
       &=r^2 a(\varphi)\cos(2\theta)+o(r^2),\\
  \sigma^{-1}\sqrt\rho\,\Im U_C
       &=r^{10/3}b(\varphi)\cos(10\theta/3)+o(r^{10/3}).
 \end{split}                                                       \tag{G1}
\]
The asymptotics are uniform around the whole circle, locally uniformly in the open tangent opening. There are also uniform upper bounds by the respective powers up to the walls. The scalar $\sigma$ only reports a field size. It is not a coefficient on the physical incident plane.
* In particular the $2/3$ coefficient vanishes exactly in both phases on the whole circle. The $4/3$ coefficient is absent by reflection symmetry, and the imaginary order-two coefficient is also zero. This includes all Fourier orders of the edge coordinate, not just any chosen finite set. The imaginary $10/3$ term obstructs analyticity at every point of $\Gamma$. The analytic continuation used in [inner-gap.md](inner-gap.md) would require more.

The proof uses a small nonresonant chamber and a single fixed, finite arrangement of real channels. The channels supply a starting field for a local implicit equation on an infinite sequence space. They are never used to pass from finite row interpolation to an assertion of equality of infinite rows. The infinitely many correction variables are **real wall displacements**, fixed simultaneously for one final geometry. Sections 1–6 prove the implicit equation. Sections 7–10 supply the actual physical input and the closed surfaces. The calculations with the first three powers depend on the chosen symmetry.

## 1. An axisymmetric reference chamber

Take a solid of revolution $V$ about the $x$ axis, invariant under $x\mapsto-x$, of diameter less than one, diffeomorphic as a Lipschitz body to a ball. Use $0<L<1/5$. In a fixed tube $r<r_0\ll L$ let its interior be
\[
                    \rho<L+|x|,\qquad |\theta|<3\pi/4 .
\]
Elsewhere the wall is smooth, with flat polar caps $x=\pm a$ near the axis and an open subdisk of each cap available for outlets. Such a meridian is obtained by joining the straight pieces to the two axial end disks by rounded smooth arcs in $0<\rho$, keeping the interior on the axial side and the entire chamber in $|x|\le a$. One may take $L=1/10$ and $a=1/5$. The Dirichlet problem at energy one is coercive by containment in a unit ball. Removing a sufficiently small closed tube about the edge leaves the chamber connected.

Use only fields and deformations even in $x$ and in $y$. These two reflections preserve the prescribed plane. The angular modes in the normal wedge are then
\[
       \cos(\nu_j\theta),\qquad \nu_j=2(2j+1)/3,\qquad j=0,1,2,\ldots .
\]
They form the even Dirichlet basis on the angle interval. The longitudinal modes are $\cos(n\varphi)$, $n=0,1,\ldots$. Conjugation of the physical equation by multiplication of the field by $\sqrt\rho$ gives the exact scalar operator for the $n$th mode in the meridian
\[
       \mathcal L_n=\partial_x^2+\partial_\rho^2+
                   V_n(\rho),\qquad
       V_n(\rho)=1+(1/4-n^2)/\rho^2.                              \tag{G2}
\]
All estimates using this expression are in a small collar with $\rho$ bounded away from zero. Away from it use the genuine regular three-dimensional problem. Orthogonality in the three-dimensional volume is converted to the ordinary two-dimensional meridional pairing for the two conjugated functions.

We will use a reference complex solution $u^0$ in $V$ with smooth Dirichlet values supported on two symmetric open annuli of the polar caps. It is axisymmetric and even in $x$. Its conjugated real and imaginary parts $u^0_\beta$ satisfy, respectively for $\beta=2,10/3$,
\[
 u^0_\beta=
   r^\beta\cos(\beta\theta)
   +d_\beta r^{\beta+4/3}\cos((\beta+4/3)\theta)
   -\frac{V_0(L)}{4(\beta+1)}r^{\beta+2}\cos(\beta\theta)
   +O(r^{\beta+2+\eta}) .                                         \tag{G3}
\]
Here $d_\beta$ are unspecified real numbers, $0<\eta<1/3$ can be fixed, and the estimate includes derivatives through second order and a Hölder seminorm measured on the scale $r$. The scalar complex notation for the reference uses the conjugated field on the collar, the unconjugated field elsewhere. We next justify this choice and the estimates for the correction problem.

## 2. Elementary sector estimates with a finite number of missing powers

Fix a Hölder exponent $0<\gamma<1/4$. On annuli of dyadic radius $s$, take $C^{j,\gamma}_s$ to mean the ordinary norm after rescaling distances by $s$. In a three-dimensional tube this also rescales the longitudinal distance. Use slightly enlarged overlapping annuli whenever interior or boundary estimates are applied. Constants in the sequel are independent of the annulus index. In the two-dimensional normal sector let $d>0$ be a weight. For $\Delta w=f$, impose zero data on its straight rays. In the unit sector one can suppress the leading homogeneous powers $\nu_j<d$ by imposing conditions at zero, while prescribing only the projections $\nu_j\ge d$ of the outer Dirichlet trace at radius one. In the class $w=O(r^d)$ there is a unique such solution if
\[
     \sum_{s=2^{-k},\,k\ge0}
             s^{2-d}\|f\|_{L^\infty(r\asymp s)}<\infty .
\]
For bounded outer data the bound on $\sup r^{-d}|w|$ is a constant times this sum plus the outer supremum norm. This also holds when $d$ is an angular exponent, which is why the sum is used.

Here is a derivation. In $t=-\log r$ the angular equations are $w_j''-\nu_j^2w_j=F_j$, with $F_j$ the projection of $r^2 f$. For the finitely many low modes use
\[
            w_j(t)=\int_t^\infty
                    \frac{\sinh(\nu_j(s-t))}{\nu_j}F_j(s)\,ds .
\]
For higher modes use the decaying homogeneous terms with the assigned initial values and the half-line Dirichlet Green kernels
\[
    -\frac{e^{-\nu_j|t-s|}-e^{-\nu_j(t+s)}}{2\nu_j}.
\]
The low kernels have the bound after inserting $e^{dt}$ and summing the future intervals. The high kernels have the same bound by the geometric gap, using for large $j$ the summable factors $1/[\nu_j(\nu_j-d)]$ after integration. The possible term $\nu_j=d$ uses the integrable sum of weighted source suprema. For $0\le t\le1$ bounded homogeneous data give a bounded harmonic extension by the maximum principle after subtracting finitely many low modes. For $t\ge1$ the angular exponential expansion gives the weighted estimate directly. Conversely any solution of this order has those low formulas by the scalar ODE. At equality $\nu_j=d$ the limit of $e^{dt}w_j(t)$ exists by the integrable source bound, and the higher weighted modes tend to zero uniformly as $t\to\infty$ by the same summation. This supplies the leading coefficient.

On a sector of radius $\epsilon/(1+n)$, rescale to unit radius. The potential in (G2) is then bounded by $C\epsilon^2$. It maps the weighted supremum norm into the summed source norm with bound $C_d\epsilon^2$, since $\sum s^2<\infty$. A small fixed $\epsilon$ therefore gives the same construction for (G2) by a Neumann series. For any actual regular solution with assigned source and full outer trace, compare its finitely many low trace components at radius one with those of the construction using its high trace components. Call the differences the **defects** at weight $d$. They vanish exactly when the actual solution is $O(r^d)$. Indeed equality of the full trace implies equality on the sector by the zero-Dirichlet coercivity on this small sector, and the reverse direction follows from the low formulas. The constructed solution is a weak solution there. For smooth compatible outer data this also follows by local regularity plus the radial energy estimate near zero, and the only change of outer data is a finite sum of smooth modes vanishing at the endpoints. In the applications the actual trace is smooth enough on the arc by local elliptic estimates.

For later use, the same formulas give usual leading expansions without assuming an improved weight initially. A bounded homogeneous solution of (G2) at fixed $n$ first has order $r^{2/3}$. Apply the half-line Dirichlet formulas to the bounded solution with source $-V_n w$. When the source is $O(r^{d'-2})$, each exponent below $d'$ contributes a homogeneous power plus a remainder of order $d'$ by splitting the Green integrals, and higher exponents have that same remainder bound. At an equal exponent one can use $d'-\eta'$ for any small $\eta'>0$. Subtracting the homogeneous terms and their particular corrections raises the expansion to any of the finite orders needed here. In particular, once the initial terms below $\beta$ vanish, the only additional term strictly between $\beta$ and $\beta+2$ has exponent $\beta+4/3$. The constant potential on the leading term contributes $-V_n(L)r^{\beta+2}\cos(\beta\theta)/(4(\beta+1))$ by direct differentiation. The variation of $V_n$ gains an additional power of $r$. Taking the remainder weight $\beta+2+\eta$ with $0<\eta<1/3$ gives (G3) when the leading coefficient is one. The same argument after local scaling, using the interior and flat-Dirichlet boundary Schauder estimate on a smaller annulus for the subtracted equation, proves the derivative estimates. These finite expansions have coefficients continuous in the local mass norm on a larger sector for homogeneous solutions. To check the starting bound, near the vertex a homogeneous zero-side solution is bounded on smaller sectors by its mass via the subsolution inequality for its zero-extended absolute value and a local mean-value estimate, as in §2 of [spectrum-inner.md](spectrum-inner.md) with a constant lift chosen for a bounded potential. On annuli the successive formulas above are bounded linear operations.

For the promised choice of reference data, any one of the leading orders $2/3,2,10/3$ can be realized locally by the weighted sector construction at $n=0$ with its corresponding outer mode. After rescaling the sector to radius one the leading coefficient differs from one by $O(\epsilon^2)$, and lower coefficients vanish. The resulting triangular three-dimensional span has all three leading degrees available, where the coefficient at $10/3$ is understood after subtraction of the order-$2/3$ term and its order-$8/3$ particular correction. The homogeneous sector solutions can be approximated in mass on a smaller edge tube by solutions on $V$ with boundary data supported on the selected polar annuli. Here is the duality proof. For a mass functional on the tube annihilating all such solutions, extend its density by zero to $V$ and solve the zero-Dirichlet adjoint equation. Its conormal vanishes on the chosen open cap patches by Green's identity. Hence it vanishes throughout the connected region outside the tube by boundary Cauchy uniqueness and continuation. It therefore pairs to zero with any homogeneous local solution defined in a slightly larger edge tube with zero side trace. Indeed use the adjoint solution as a zero-trace test on that larger tube, multiplying the local solution by a cutoff equal to one on the adjoint support in the other order of the weak pairing. This proves density by orthogonality. Average over rotations about $x$ and reflection of $x$ to obtain the required symmetries. The coefficient map to three real numbers is continuous as above. Its image on the linear space of smooth supported data is a finite-dimensional subspace, hence closed. The triangular local span proves it is the whole space. Prescribe the real component to start at degree two with unit coefficient and the imaginary component to start at degree $10/3$ with unit coefficient. This proves (G3) without assuming a physical extra illumination.

## 3. Uniform estimates over all longitudinal frequencies

Take fixed nested edge tubes of radii
\[
        0<s_1<s_2<s_3<s_4<s_5<r_0 .
\]
The wall controls will be supported in $r<s_1$. The unknown fields are measured on $r<s_2$. Auxiliary sources used in localization will lie in $s_3<r<s_4$. Take the small sector radius of §2 below $s_1/10$. For $\beta=2$ or $10/3$ use the norms
\[
  \|w_n\|_{X_{\beta,n}}=\sup_s s^{-\beta}
           \|w_ne^{in\varphi}\|_{C^{2,\gamma}_s(r\asymp s,\ r<s_2)},\qquad
  \|f_n\|_{Y_{\beta,n}}=\sum_s s^{2-\beta}
           \|f_ne^{in\varphi}\|_{C^{0,\gamma}_s(r\asymp s)}.
\]
The radii cover the appropriate fixed tube dyadically. Sources are extended by zero to the rest of $V$, supported in $r\le s_1$ or in $s_3\le r\le s_4$, and the norms across the support ends are included. Use the symmetric cosine coefficients, equivalently equal coefficients of the two complex exponentials. For a small fixed $\tau>0$ sum the individual norms with weights $e^{\tau n}$. Denote the resulting real two-component spaces by $X,Y$, with the first weight $2$ on the real component and $10/3$ on the imaginary one. Norms of displacements or of defects use the same weighted sum of the finite-dimensional norms. The boundary trace in $X$ is zero on the two straight sides. No condition on the outer arc of the calculation tube is imposed.

Write $P$ for the inverse of $\Delta+1$ on $V$ with zero wall data, conjugated by $\sqrt\rho$ for sources and observations in the tube. For $w_n=P f_n$ define $B_{\beta,n} f_n$ to be the defects of §2, after multiplying the field by $[(1+n)/\epsilon]^\beta$ on rescaling to unit radius. There is one defect in the first component and two in the second. Then
\[
       |B_{\beta,n}f_n|\le C\|f_n\|_{Y_{\beta,n}},\qquad
       B_{\beta,n}f_n=0\ \Longrightarrow\
                 \|P f_n\|_{X_{\beta,n}}\le C\|f_n\|_{Y_{\beta,n}}.       \tag{G4}
\]
The constants are independent of $n$.

For the main bound normalize the source norm to one. It is bounded by $C r^{\beta-2}$ in the collar. For large $n$ use the positive majorant
\[
        W_n=n^{-2}(r^2+A^2/n^2)^{(\beta-2)/2}
\]
for the **unconjugated** meridional equation. Here $r^2=x^2+(\rho-L)^2$ on the whole meridian and $A$ is a sufficiently large fixed constant. The ordinary two-dimensional second derivatives are bounded by $C n^2 W_n/A^2$, and the first derivative term by $C n W_n/(A\rho)$. The term $n^2/\rho^2$ absorbs both and the unit potential because $\rho$ is bounded above. Thus
\[
    (-\partial_x^2-\partial_\rho^2-\rho^{-1}\partial_\rho
                   +n^2/\rho^2-1)\,W_n
                   \ \ge c(r^2+A^2/n^2)^{(\beta-2)/2}.
\]
The actual regular mode is zero at the axis for $n>0$. Comparison by the scalar maximum principle gives the bound by $C W_n$ in absolute value. One can apply it to real projections, using an axis cutoff tending to zero since the fixed-mode solution is smooth at the interior axis and continuous at the smooth polar wall. The coefficient of the zeroth term is positive for these $n$. For bounded $n$, the zero-Dirichlet problem on $V$ controls the local supremum by the bounded source. For instance a positive barrier with $(-\Delta-1)$ bounded below by a positive constant on a containing unit ball follows from $2-|X|^2$, and comparison follows by coercivity. These bounds control the entire rescaled trace at $\epsilon/(1+n)$ and $\sup r^{-\beta}|w_n|$ outside that radius, with constants allowed to depend on $\epsilon$. The inner calculation of §2 gives the defect bound and, after cancellation, the corresponding supremum estimate inside. On each dyadic annulus now apply the local Schauder estimate at scale $s$ to the **three-dimensional mode**, using the full elliptic operator with smooth coefficients there, including zero-side boundary estimates. After rescaling, curvature and first-order coefficients are bounded uniformly. The constants have no dependence on the Fourier order. This proves (G4), including the derivative part of the norm.

We record a localization fact. If $w$ solves the homogeneous equation with zero side conditions on $r<s_5$, then for a fixed smooth radial cutoff $\chi$ equal to one on $r\le s_3$ and zero on $r\ge s_4$, the source
\[
                    E(w)=[\Delta+1,\chi]w
\]
with conjugation in the collar has $Y$ norm bounded by $C\|w\|_{L^2(r<s_5)}$ for all sufficiently small fixed $\tau>0$. The statement uses the two real components and the same reflection symmetries. Indeed on a slightly larger annulus about $[s_3,s_4]$ the potential in (G2) is at most $-c n^2$ for large $n$. Testing with nested cutoffs times the mode gives
\[
      \|w_n\|_{L^2(D_{\rm in})}\le\frac{C}{n\,d}
                         \|w_n\|_{L^2(D_{\rm out})}
\]
for subannuli separated by $d$ in radius. There is no integration term on the sides because the trace is zero. Taking $d=M/n$ with $M$ fixed large gives a factor at most $1/2$ at each of at least $c' n$ successive steps. The three-dimensional interior and smooth zero-side elliptic estimates on a slightly smaller fixed annulus control all derivatives needed for $E$ by the exponentially small mass there. This proves the assertion by taking $\tau$ below the resulting exponent. On $r<s_2$ we have $w=P E(w)$, since $\chi w$ is a zero-wall solution on $V$. The same fact holds for differences of solutions with identical local source. The two components of a localized difference need not have the same phase as the source.

## 4. Three independent real controls for each edge frequency

First consider smooth real normal displacements on the two meridian rays, equal by reflection with azimuthal factor $\cos(n\varphi)$. They act only on the inner chamber wall here. The target for a fixed $n$ is the real three-vector of defects in (G4). For a smooth collar diffeomorphism $I+H$ let $\mathcal L_H$ be the pulled-back physical operator, conjugated on the reference side by $\sqrt\rho$. At $H=0$ its derivative determines the source
\[
                      L(H)=-\mathcal L'_0[H]\,u^0 .                 \tag{G5}
\]
When the velocity is supported away from the vertex, the material response $P L(H)$ equals the sum of the transported derivative and the ordinary homogeneous Eulerian solution with trace $-H\cdot\nu\,\partial_\nu u^0$ on the rays, with both terms interpreted using the conjugation. The transported term in this formula is $\sqrt\rho\,H\cdot\nabla(u^0/\sqrt\rho)$. This follows by differentiating the pullback on the compact support or by direct subtraction of the transport term. In particular the two responses coincide where the deformation vanishes. For the conjugated boundary traces the two factors $\sqrt\rho$ cancel because $u^0$ has zero trace. In meridional Green pairings there is no remaining angular Jacobian $\rho$.

### 4.1. Fixed frequencies

For each fixed $n$ use two real homogeneous singular dual solutions $Z_{\nu,n}$ in the gauge (G2), with zero Dirichlet wall outside the edge and $\nu=2/3,2$. Near the edge they have the expansions
\[
\begin{split}
 Z_{2/3,n}
   &=r^{-2/3}\cos(2\theta/3)
       \left(1-\frac{V_n(L)}{4(1-2/3)}r^2\right)
       +c_n r^{2/3}\cos(2\theta/3)+o(r^{4/3}),\\
 Z_{2,n}
   &=r^{-2}\cos(2\theta)
       \left(1-\frac{V_n(L)}{4(1-2)}r^2\right)+o(1).
\end{split}                                                        \tag{G6}
\]
The same remainder bounds hold for $r$ times a first derivative. For construction cut off the displayed negative powers together with their constant-potential corrections. The residual is $O(r^{1-\nu})$ near the vertex. This has a zero-Dirichlet energy solution of the opposite source. For $\nu=2$ the worst residual $O(1/r)$ defines a bounded energy functional by the transverse angular Poincaré inequality for $w/r$ and the finite area of the sector. For both values the correction is bounded locally and of order $O(r^{2/3})$. One detailed justification is to work in the small collar of §2, using the full outer trace of the energy correction, the small potential there, and the sector inversion with weight $2/3$ (no suppressed powers). The scaled source sum is finite. Its weighted solution is in the energy class by dyadic gradient estimates and agrees with the correction by coercivity. For $\nu=2/3$ the correction source is $O(r^{1/3})$ before the bounded potential is moved to the right. The expansion from §2 gives the next error $o(r^{4/3})$ after its leading term. This proves (G6).

If the three defects vanish, the boundary pairing of the real response with $Z_{2/3,n}$ and the two pairings of the imaginary response with $Z_{2/3,n}, Z_{2,n}$ all vanish. To see this use the Eulerian solutions, apply Green's formula outside a tube of radius $\epsilon'$ and let $\epsilon'\to0$. The omitted flux is $O((\epsilon')^{\beta-\nu})$ by (G4), positive in exponent in all three cases. There are no contributions off the support of the velocity. For compact velocities on the rays away from the vertex these three functionals of the common real profile are therefore in the row span of the three defects. It suffices to show the three rows are independent.

On one ray, up to nonzero constants their kernels in radial measure $dr$ are the products of the corresponding normal derivatives of (G3) and (G6). The other ray supplies an equal term. In fact the angular derivative of any even Dirichlet mode has opposite signs at the two ends, and the two outward conormal directions there also have opposite angular signs. The normal derivatives consequently agree at the paired points. The first and third kernels have common leading power $r^{-2/3}$, whereas the second has power $r^{2/3}$. After normalizing the leading constants to one, the first and third have unspecified relative terms of order $r^{4/3}$. The second kernel has no relative term of order $r^{2/3}$, since all its corrections start at relative order $4/3$ or later. At relative order two the difference of the first and third normalized coefficients is
\[
  -\frac{V_0(L)}{12}-\frac{3 V_n(L)}4
       +\frac{3 V_0(L)}{52}-\frac{V_n(L)}4
           =-\frac{V_0(L)}{39}-V_n(L)\ne0 .                        \tag{G7}
\]
Indeed equality would give $n^2=(40/39)(L^2+1/4)$, strictly between zero and one with the chosen $L$. Thus even allowing a multiple of the second row to remove the order-$4/3$ difference cannot remove (G7). The three functionals are independent on every sufficiently small open ray interval of the form $0<r<s$ tested with smooth profiles of compact support there. This proves rank three for each fixed $n$, including zero. Velocities in the radial $\rho$ direction give the same conclusion since their common normal component is a fixed nonzero multiple on both straight rays.

### 4.2. Large frequencies with a uniform inverse

For large $n$ first take a radial $\rho$-velocity $r\,b(nr)\cos(n\varphi)$ on each ray, with real $b$ supported in $1<nr<2$. The defects are computed at $\epsilon/(1+n)$, below this support. Rescale the normal plane by $t=nr$ and the response by $n^\beta$. The two Eulerian boundary data after this scaling converge smoothly on the fixed annulus to nonzero constant multiples of
\[
                            t^\beta b(t)
\]
by (G3). In the scaled meridian the equation tends to
\[
                     (\Delta_{\perp}-L^{-2})v=0
\]
on the infinite wedge. This is a limit of the actual two-dimensional operator (G2), not the omission of a transverse term at fixed frequency.

The rescaled solutions converge on compact annuli, up to the open sides, to the unique bounded solution of this modified Helmholtz boundary problem. In the original meridional variable, prior to gauge, the maximum principle for $n^2/\rho^2-1>0$ bounds the scaled solutions by the boundary supremum. The gauge is uniformly bounded on the entire chamber and is bounded below near the edge. Local elliptic estimates yield subsequential convergence. A bounded solution of the homogeneous limit problem with zero side data must vanish. Project on the angular modes. Each radial equation has the two modified Bessel solutions $I_\nu(t/L)$ regular at zero and growing at infinity, and $K_\nu(t/L)$ singular at zero and decreasing at infinity. Neither can occur. This proves uniqueness and convergence. For clarity the regular solution is the positive-power series with positive recursion coefficients, which grows without bound. The second can be taken as $\int_0^\infty e^{-x\cosh v}\cosh(\nu v)\,dv$ at $x=t/L$. Direct differentiation and integration by parts give the radial equation. This integral is positive, diverges at zero for $\nu>0$ and decays at infinity. These facts suffice for the separation argument.

The defect comparison of §2 passes to the limit on the rescaled small sector. There the potential becomes constant, the sector radius in $t$ tends to $\epsilon$ and the velocity is zero. Uniform convergence on the arc and continuity of the convergent potential iteration justify the passage. The limit high-mode Dirichlet data have zero effect on the low modes because the potential is constant. For each low mode the determinant row thus measures its regular value at $t=\epsilon$. The radial equation projected against $\cos(\nu\theta)$ has side source a nonzero multiple of $t^{\beta-2} b(t)$. Its Green kernel below the support is a nonzero multiple of $I_\nu(\epsilon/L)K_\nu(t/L)$ with integration measure $t\,dt$. This follows by the ordinary Wronskian of the two independent radial solutions, proportional to $1/t$. Accounting also for the fixed scaling of the defect at $\epsilon$, the three limiting row kernels against $b(t)\,dt$ are, up to nonzero row constants,
\[
          t K_{2/3}(t/L),\qquad
          t^{7/3}K_{2/3}(t/L),\qquad
          t^{7/3}K_2(t/L).                                        \tag{G8}
\]
They are independent even on $(1,2)$. Otherwise analyticity would give a dependence for every positive $t$. The ratio $K_2(x)/K_{2/3}(x)$ would have to be a constant plus a multiple of $x^{-4/3}$ or the first two powers would already be dependent. But
\[
       K_\nu(x)=e^{-x}\sqrt{\pi/(2x)}
                 \left(1+\frac{4\nu^2-1}{8x}+O_\nu(x^{-2})\right)
\]
by the integral above. Substitute $v=y/\sqrt x$, expand on $y<x^{1/10}$ through order $1/x$, and use $\cosh v\ge1+v^2/2$ for the Gaussian tail. The coefficient is the Gaussian average of $\nu^2y^2/2-y^4/24$. Thus the ratio has a nonzero $1/x$ correction. This proves the asserted independence.

Select three real smooth compact profiles in $(1,2)$ giving an invertible limit matrix, for example by testing a weighted Gram matrix of (G8). For all sufficiently large $n$ these profiles give inverse matrices bounded independently of $n$. For the finitely many remaining $n$ use §4.1 to choose three individual profiles supported in $0<r<s_1/2$. This yields a uniformly invertible block matrix $BL$ for the three defect rows at every $n$, before analytic preparation of the velocities.

## 5. Real wall velocities that extend to the whole outer face

This step is needed because a sum of compact profiles shrinking to the edge would usually have no analytic continuation through it. We describe the analytic velocity on the wall of $A$ and its symmetric pullback into the chamber. In $x<0$ on the undeformed inner seam ray one has $\rho=L-x,\ r=-\sqrt2 x$. Set
\[
 \xi=-\sqrt2 x,\qquad
 P_n(y,z)=\Re\left[((z+iy)/L)^n\right]
                    \exp[-n(\rho^2-L^2)/(2L^2)],\qquad P_0=1 ,
\]
where the real part is taken on the polynomial only. On real points $|P_n|\le1$ since $\log t\le(t^2-1)/2$. Its angular factor is $\cos(n\varphi)$. On $\rho=L+O(1/n)$ the radial multiplier tends to one with all derivatives in the scaled variable. Use the vector $(0,y/L,z/L)$ in place of the scalar radial direction. It too tends to the radial unit vector in the same scaling.

For large $n$, replace each compact profile in §4.2 by an odd entire function $b_j$ restricted to positive arguments. Require $b_j(t)=O(t^3)$ at zero, rapid decay with all derivatives on the real axis and at most exponential type on the complex plane. Such approximants exist in every finite set of Schwartz seminorms. Extend the compact profile oddly to the real line and take its Fourier transform. Multiply by a smooth even frequency cutoff of increasing compact support and invert. The Schwartz convergence follows by integrating derivatives of the rapidly decreasing frequency tail. Correct the first derivative at zero with a small multiple of one fixed odd function of the same class having nonzero derivative there. The compact Fourier supports give bounds by a constant times $\exp(B|\Im t|)$ for these entire functions. In particular real values and derivatives are used in the displacement.

Temporarily take the ambient analytic factor $D(x,\rho^2)=1$. The analytic field for the $j$th column of a large mode on $A$ is
\[
           D(x,\rho^2)\,\xi b_j(n\xi)P_n(y,z)\,(0,y/L,z/L).         \tag{G9}
\]
For the finitely many low modes take separate odd profiles with argument $\xi$ in place of $n\xi$, approximating the compact profiles of §4.1 after division by $\xi$, the vector projection and the nonvanishing real radial factor of $P_n$ on the support. The profiles for any fixed $n$ are chosen separately if necessary. In a neighborhood of the seam the expression is the same on both sides after reflection in $x$, since $\xi b_j(n\xi)$ is even.

In the local physical core use (G9) only with a fixed smooth cutoff in $r<s_1$, equal to one for $r<s_1/2$, and a fixed angular cutoff even in $x$, equal to one near each ray, supported where $|x|\asymp r$. This is a change of coordinates into the perturbed domain, so the artificial cutoff away from the actual wall is immaterial to the geometric boundary. The angular cutoff at the vertex is harmless because the displacement vanishes there through order three. It gives a $C^2$ diffeomorphism for small parameters. On the wall itself the analytic expression applies in a true collar of the seam.

Here are uniform estimates used to make the analytic approximation legitimate. For a vector field $H$ use the sum over $n$ weighted by $e^{\tau n}$ of the norms
\[
                  \sum_s s^{-1}
                    \|H_ne^{in\varphi}\|_{C^{2,\gamma}_s(r\asymp s)}.  \tag{G10}
\]
Components are taken in the orthonormal cylindrical frame on the collar, which has uniformly bounded coefficients and derivatives. With the scalar Fourier coefficient of each column factored out, its individual unweighted norm in (G10) is uniformly bounded. At $ns\le1$ the summand is bounded by $C(ns)^3$ due to the vanishing jets of $b_j$. At $ns\ge1$ it is bounded by $C_M(ns)^{-M}$ for any fixed $M$, since on the angular support $|n\xi|\asymp ns$. Derivatives of the radial factor in $P_n$ and angular differentiations cost only powers of $1+ns$ there. These estimates hold for the differences of the entire and compact profiles with arbitrarily small constants by convergence in finitely many seminorms. Multiplication by bounded smooth cutoffs preserves them. Finite modes use their own versions of the same estimates. The extra radial and vector factors in (G9) leave the high-frequency limit unchanged by convergence on $nr\in[1,2]$. Thus before entire approximation the same limiting matrices work for all sufficiently large modes with these factors included. Choose the entire approximations sufficiently accurately to preserve the uniform invertibility proved below.

We will also allow a real analytic, rotation-invariant even factor $D$ in (G9), as close to one as desired in a fixed $C^4$ norm on the inner calculation collar. It will localize the continuation on the other side of the wall. All estimates there change continuously in that norm. For the infinite real coefficient array $\mathbf a=(a_{nj})$ in the weighted sum norm, the analytic fields on any fixed compact real region sum to a real analytic field wherever $D$ is real analytic. Indeed in a sufficiently small complex neighborhood of that region the $n$th term has size bounded by a fixed constant times $\exp(\tau n/2)$ before insertion of the coefficient. For $P_n$ this follows by continuity of the modulus of the one-power complex factors, bounded by one on the real set, using the two polynomial powers for the real part. For the entire profile this follows from the exponential-type bound. The size of the complex neighborhood may depend on the fixed approximants. The resulting field is $y$-reflection equivariant. Its real $C^j$ norms on compact sets for any fixed $j$ are bounded by the coefficient norm times a fixed constant, since only polynomial powers of $n$ are needed on real points. These facts allow an analytic continuation on a whole open external face, including across the polar axis.

## 6. The nonlinear equation for the entire sequence

Let $H^0$ be an optional fixed small preliminary displacement on the collar, in the norm (G10). Let $H=H^0+\mathcal H\mathbf a$ with $\mathcal H$ given by the prepared profiles. Use compact support inside $r<s_1$ for the coordinate change into the new chamber. The profiles may also undergo a sufficiently small perturbation in operator norm from the weighted sequence space into (G10), preserving the reflections. The preliminary term will allow an analytic external continuation with a prescribed global geometry. Write
\[
       S(H,u)=(\mathcal L-\mathcal L_H)u
\]
on the tube, with physical pullback followed by conjugation as in (G5). It is a source for the original operator. For small $\|H\|$ it obeys
\[
 \|S(H,u)\|_Y\le C\|H\|\|u\|_X,\qquad
 \|S(H,u)-S'_0[H]u\|_Y\le C\|H\|^2\|u\|_X ,                         \tag{G11}
\]
with the corresponding Lipschitz bounds on small balls. To verify them rescale each coordinate patch to radius one. The change in its coefficients is analytic in the scaled first derivatives of the displacement and linear in its scaled second derivatives apart from products with functions of the first derivatives. Concretely if $J=I+D H$, the pulled gradient is $J^{-t}\nabla$ and the pulled Laplacian is $(\det J)^{-1}\operatorname{div}(\det J\, J^{-1}J^{-t}\nabla)$. The formula has the stated bounds by the geometric series for $J^{-1}$ and by the product rule. Conjugation and the fixed tubular coordinates have uniformly bounded scaled coefficients. For Fourier series the same product estimate follows by multiplication of the complete modes on each patch and $e^{\tau|m+n|}\le e^{\tau|m|}e^{\tau|n|}$. Cylindrical components introduce only smooth rotation coefficients or the usual bounded connection terms since $\rho$ stays away from zero. The factor $s^{-1}$ in (G10) is the scaled displacement. At least one such factor occurs in each term, so the source sum over dyadic annuli is controlled by the displacement sum times the field supremum. This proves (G11) and the derivative estimates by the same expansions. The differential operator is real, hence does not send the smaller real weight into the stronger imaginary weight.

Let $L\mathbf a=S'_0[\mathcal H\mathbf a]u^0$ first for the diagonal profile family of §§4–5. By (G4) and (G11) the uniformly invertible defect matrices in §4 remain uniformly invertible under the stated approximations in (G10). In particular the operator $BL$ is an isomorphism of the real sequence spaces. Small changes of the actual profiles can either be included here by a Neumann series or treated as a small linear error below. Given any $f\in Y$ the system
\[
               w=P(f+L\mathbf a)\ \text{on }r<s_2,\qquad w\in X
\]
has the bounded linear solution operator
\[
            \mathbf a=-(BL)^{-1}Bf,\qquad
            w=P(f+L\mathbf a),\qquad
            \|w\|_X+\|\mathbf a\|\le C\|f\|_Y.                      \tag{G12}
\]
Call it $\mathcal R f$. Here $P$ on arbitrary sources does not have to land in $X$. It is used with the defects removed, precisely as in (G4).

We now state the actual input conditions for the implicit equation. Take a fixed physical cavity communicating with the exterior, identical to $V$ in $r<s_5$, invariant under both reflections. Denote its physical exterior outgoing inverse by $P^e$ and its true field divided by a **positive** number $\sigma$ by $u^e$, with the same gauge on the collar. We need, for sources supported in $r<s_1$,
\[
      u^e-u^0=P f_0,\qquad (P^e-P)f=P K f\quad(r<s_2),\qquad
             \|f_0\|_Y+\|K\|_{Y\to Y}\ \text{small}.                \tag{G13}
\]
The operator $K$ can be real linear on the two-component space and can mix the two phases. By localization in §3 it suffices to have small mass errors on $r<s_5$, uniformly for a unit source. The errors solve the homogeneous equation there, even though the true field may have an unrestricted outgoing spectrum.

The actual normalized field after pulling the changed core back to the reference coordinates satisfies
\[
         u^0+w=u^e+P^e S(H,u^0+w)\qquad(r<s_2).
\]
Conversely if this equality is solved on the collar, use its right side to define the field outside as well. The source is supported in the collar, so the equality yields the pulled equation there and the unaltered equation elsewhere, with the correct prescribed trace and radiation. There is no second boundary problem to be fitted on the artificial tube. With (G13) the equation becomes
\[
       (w,\mathbf a)=\mathcal R\big[
          f_0+K L\mathbf a+
          (I+K)(S(H^0+\mathcal H\mathbf a,u^0+w)-L\mathbf a)
                                   \big].                          \tag{G14}
\]
If the actual family differs slightly from the one defining $L$, use the actual family in the $S$ term. On a ball of radius $\eta$ the last difference has Lipschitz constant bounded by $C(\eta+\|H^0\|+\text{profile error})$, and its value at zero has size $O(\|H^0\|)$. These statements follow from (G11) because $u^0$ belongs to $X$ by (G3). First choose $\eta$ small, then choose the tolerances in (G13) and on the preliminary geometry small. Equations (G11)–(G12) give a strict contraction of the closed ball into itself. This solves all the rows on a single geometry, with the exact inverse for the true exterior in the equation.

The solution has the leading terms (G1). Indeed for each longitudinal mode of $w$ with zero defects the weighted sector calculation gives the leading coefficient limit at weight $\beta$. Its magnitude is bounded by the $X_{\beta,n}$ norm times a constant. The sum of the scaled remainders tends to zero uniformly by the summable majorant. The perturbations of the two constant leading coefficients of (G3) are smaller than $1/2$ if $\eta$ is sufficiently small. The pulled coordinates differ from the original ones by $o(r)$ uniformly, including the near-ray extensions, so this calculation in the original physical coordinates has the same leading terms on every closed inner angular subinterval. The uniform upper bounds transfer up to the actual wall. The resulting data do not have arbitrary homogeneous lower modes hidden in a norm closure.

## 7. A physical supply of the input in (G13)

We give the details because complex Dirichlet inputs on an isolated chamber are not experiments with the specified plane. Use an enclosing solid sphere of radius six. Initially remove the closed chamber's interior and open finitely many thin channels to the exterior of the sphere. The walls at the two ends of each channel can first be left with sharp lips. Later they are smoothed. The unperturbed spherical exterior pressure is denoted by $q_{\rm sph}$.

### 7.1. Three exterior phases

There are arbitrarily many points in the patch $x>0,\ y>0$ of the outer sphere such that the **positive real cone** of their pressures fills the complex plane. More precisely take three small patches at latitudes $z/6=-4/5,-1/2,-1/5$, away from $x=0,y=0$ and with $x>a+1$. Any one pressure from each suitably small patch has this property. To check it set $R_b=6$ and let $P_l$ be the Legendre polynomials here only. Separation and the spherical Bessel Wronskian give
\[
 e^{iR_b}q_{\rm sph}(t)
       = -\frac{i}{R_b^2}\sum_{l\ge0}(2l+1)i^l
                    \frac{P_l(t)}{e^{-iR_b}h_l^{(1)}(R_b)} .
\]
At the three indicated values the real and imaginary parts multiplied by $100$ lie within one unit in each coordinate of $(169,-29),(-22,122),(-69,-48)$, respectively. The three cyclic determinants are strictly positive even with these errors, and the same holds after a small perturbation of the points. A common rotation of the three complex numbers does not affect this test.

For an exact arithmetic check use [spectrum-global-phases.py](spectrum-global-phases.py). For the tail, $|P_l(t)|\le1$ on the real unit interval and
\[
       |r h_l^{(1)}(r)|^2
            =\sum_{k=0}^l \frac{(l+k)!}{(l-k)!}
                          \frac{(2k)!}{4^k(k!)^2}r^{-2k}.
\]
Indeed $u=r h_l^{(1)}$ solves $u''+q u=0$, $q=1-l(l+1)/r^2$. Its squared modulus $Y$ satisfies $Y'''+4qY'+2q'Y=0$. Substitution of the finite inverse-power polynomial (or the outgoing recurrence starting with $h_0,h_1$) gives precisely the displayed coefficients with constant one. The last term bounds the modulus below by $(2l-1)!!/r^l$. Thus after degree $N=40$ the absolute tail of the pressure sum is at most $2(2N+3)R_b^N/(2N+1)!!$ by a geometric estimate. These are values of the true pressure at the prescribed incident amplitude.

### 7.2. The target can be supplied by finitely many point inputs to any required fixed tolerance

Let $P_V(X,Y)$ now denote the real Poisson kernel of the Dirichlet equation in $V$, $Y$ on the smooth cap patches. The reference solution from §2 is its integral against smooth complex data supported on the cap annuli. On a slightly enlarged fixed edge tube it can be approximated in mass as accurately as needed by a finite sum
\[
                          \sum_i a_i P_V(X,Y_i).
\]
The continuity in $Y$ used here follows for example by duality. Solve on $V$ with an arbitrary unit mass source supported in the edge tube and zero trace. The solution has bounded energy by coercivity and uniformly bounded first and second derivatives near the smooth cap annuli by boundary estimates away from the support. Its conormal represents the adjoint pairing. Thus the Poisson kernel restricted to the tube is continuous in the mass norm. Use a symmetric quadrature under both reflections, avoiding the plane $y=0$. For each complex weight use the positive cone in §7.1 to replace it by a sum of positive real weights times three actual spherical pressures. Use slightly separated $Y_i$ close to the original point to account for the three channels. This changes the error by arbitrarily little. The outer spherical points $X_i$ and inner points $Y_i$ can be chosen so that all connecting straight segments meet both walls transversely, are disjoint and lie in the material between their ends. In the representative quadrant $x>0,y>0$ the segments start at the flat cap $x=a$ and proceed with strictly increasing $x$ to the sphere, so remain outside $V$. The sphere is convex. The generic finite choice of endpoints in the open patches avoids intersections of the straight segments. For instance at each choice avoid the finitely many planes containing the new initial point and a previously selected segment. The reflected copies are disjoint by quadrant separation. Reflection leaves the pressure unchanged. We have reduced the desired field to an approximation by $\sum_i w_i q_{\rm sph}(X_i)P_V(\cdot,Y_i)$, $w_i>0$, with these symmetries.

## 8. Positive channel transmission and control of the true inverse

### 8.1. Limit with the channels closed

For a fixed configuration from §7 take the open distance tubes about the segments, of small radii $t_i>0$. The connected fluid is the union of $V$, the exterior of the sphere, and the tubes. End caps of the distance tubes may equivalently be prolonged a short way into each fluid to have smooth cylindrical junctions up to a transverse lip. Choose a fixed prolongation smaller than the available chamber depth, preserving disjointness, so the intersection with each wall is a transverse small disk bounded by a smooth curve. For each sufficiently small radius the local corners are Lipschitz. The chamber-side opening is $D_i\subset\partial V$, of area $O(t_i^2)$. Both the local homogeneous field and the inverse used in (G13) refer to this one communicating geometry.

We need the following compactness assertions as $\max t_i\to0$ with the finite layout fixed.

1. The true incident solution tends on smooth compact patches of the spherical exterior away from the endpoints to the solution for the sphere, also in $C^1$ up to unchanged wall patches. On $V$ it tends in mass to zero, without rescaling.
2. For arbitrary unit mass sources supported in the fixed calculation tube $r<s_1$ the outgoing inverses tend on $V$ in local mass, uniformly in the source, to the zero-Dirichlet inverse on $V$. In particular this holds on the whole edge tube $r<s_5$. Hence the norm of $K$ in (G13) is small by §3.

Here are the compactness details. Add a fixed cutoff times the incident plane to the scattered wave as in [spectrum-inner.md](spectrum-inner.md), so in a fixed ball the total is the zero-trace solution of a compact-source outgoing problem. Take this ball large enough to enclose the chamber, the sphere and the support of all sources strictly inside. A uniform local energy bound follows by contradiction. If a sequence with bounded source were unbounded, normalize by its energy norm on a sufficiently large fixed ball, taking zero extensions through the material. The normalized sources tend to zero. On a free spherical annulus strictly inside that ball outside the sources and bodies there are uniform smooth estimates by interior ellipticity. The exterior outgoing representation from an interior sphere of that annulus bounds the solution also on a fixed enlargement of the ball. Thus the extensions are weakly compact in local energy and strongly compact in mass. Any limit is zero almost everywhere in the material of the closed configuration, since the removed connecting segments have zero volume and every compact patch away from them eventually lies in the material. Restrictions to $V$ and the exterior of the sphere have zero trace by their Lipschitz boundaries and solve the homogeneous equation by testing in compact subsets. They vanish by coercivity and outgoing uniqueness, respectively. There is no other fluid of positive volume in the limit. Strong mass convergence to zero on the enlarged ball and testing by a squared cutoff times the normalized field give energy convergence to zero on the original ball, a contradiction. The cutoff tests are admissible on each individual zero-trace domain, with no uniform boundary regularity needed for this step.

For any sequence of bounded sources extract a weak mass limit of the sources. The same compactness argument identifies the strong mass limit of solutions on both fixed regions with their separate Dirichlet solutions for that source. For a varying unit source supported in the tube the fixed $V$ inverse is itself compact from mass to mass by the energy bound and Rellich compactness. The asserted uniform comparison follows by the sequential contradiction test for operator norm. The incident solution uses a source in the exterior annulus only. Convergence at the spherical wall off the openings improves to the claimed $C^1$ convergence by local boundary regularity. Multiplication by the gauge on the collar preserves the estimates. Importantly, uniform inverse convergence is used before the physical incident field is divided by $\sigma$; the equation for a response to an arbitrary test source is linear and is never divided by a small transmission coefficient.

### 8.2. A relative estimate independent of how small the transmission is

Fix small disjoint endpoint balls of radius $\eta_0$ at $X_i,Y_i$. In each tube plus the portions of the exterior and chamber in its two end balls, consider the local bounded problem with zero data on the material and artificial ends
\[
 \mathcal E_i=\partial B_{\eta_0}(X_i)\cap\{|X|>6\},\qquad
 \mathcal I_i=\partial B_{\eta_0}(Y_i)\cap V .
\]
The tube outside the balls connects the two local fluids. Since its axis points strictly out of $V$ and strictly into the large ball at the respective ends, the artificial ends on the fluid sides are disjoint from the thin tube for small radii. The local domain is the union of these two fluid pieces and the tube, with the prolongations taken shorter than $\eta_0/2$ if necessary. All changes can be made with transverse Lipschitz joins.

The local domains have uniformly small volume if $\eta_0$ and the radii are sufficiently small. This implies coercivity and the maximum principle for $-\Delta-1$, by the whole-space Sobolev inequality for zero-extended tests. The solution with either bounded end datum and zero elsewhere has supremum bounded by a uniform constant times the data supremum. A direct upper barrier for unit data is the positive solution of $B=1+\mathcal N B$, where $\mathcal N$ integrates the Newton kernel $1/(4\pi |X-Y|)$ over the local domain. Its supremum norm as an operator is at most $C|\mathcal D|^{2/3}<1/2$ by integration over a ball of the same volume. Thus $1\le B\le2$ and $(-\Delta-1)B=0$ there. Apply comparison to all real projections. This argument applies in particular to bounded, compatible traces obtained by restricting the true solution.

Let $H_i$ be the real local solution with data $|X|-6$ on $\mathcal E_i$ and zero on $\mathcal I_i$ and the material. It is strictly positive inside by the maximum principle and nontrivial outer data. Define
\[
                         M_i(t_i)=\int_{D_i}H_i\,dS>0 .
\]
This number tends to zero with $t_i$ by the uniform bound and the opening area. It is continuous for small positive $t_i$ by smooth transport of the transverse lips and the coercive variational problem. More explicitly, on each cylindrical wall the radius is a smooth regular coordinate. At an intersection with the fixed smooth end wall, radius and a defining function of that end wall are independent coordinates. Local vector fields moving the radius at unit speed and tangent to the fixed wall patch together by a partition of unity, away from the artificial ends. Their flows identify nearby domains and their opening disks. The pulled variational coefficients and traces converge, proving continuity of the integral. No monotonicity or uniform lower bound on the rate is needed.

For any sufficiently small common $\sigma>0$ choose the radii so that
\[
                             M_i(t_i)=\sigma w_i                   \tag{G15}
\]
using the intermediate value theorem. On reflected channels take the same radii. All these radii can be taken tending to zero with $\sigma$, because on any compact subinterval of positive radii the continuous $M_i$ has strictly positive minimum.

Let $g_i$ be the trace of the unscaled true total on $D_i$ and put $G=\sum_i\|g_i\|_{L^1(D_i)}$. In the chamber the total is given exactly by the Poisson integral of these traces, since the remaining boundary value is zero and the chamber inverse is coercive. Equivalently one may use the adjoint Green formula against compact volume tests. In particular the field on the artificial end $\mathcal I_i$ has supremum at most $C_{\eta_0}G$, by the smooth kernel on the separated sets. To see the latter directly, pair against unit mass tests in a smaller neighborhood of the artificial end staying away from every opening. The adjoint solution is uniformly smooth at the opening disks by local estimates there, giving a mass bound by $C_{\eta_0}G$. Interior and zero-Dirichlet boundary estimates on the fixed smooth cap give the supremum bound on $\mathcal I_i$.

On $\mathcal E_i$ the true field differs from $q_{\rm sph}(X_i)(|X|-6)$ in modulus by at most
\[
                  [C\eta_0+o_{\max t_i\to0}(1)](|X|-6).            \tag{G16}
\]
The $C\eta_0$ comes from Taylor expansion of the spherical total in its normal distance and smoothness of its pressure. For the convergence error near the lip of the artificial end, where $|X|-6$ is small compared to $\eta_0$, the short radial segment to the sphere stays away from all openings by a fixed fraction of $\eta_0$. Use the zero trace and $C^1$ convergence there. Elsewhere on this artificial end divide the uniform convergence error by a fixed positive multiple of $\eta_0$. This is a limit at fixed $\eta_0$.

Apply the local comparison separately to the outer-end error and the inner-end data. Positivity of the solution for the outer datum bounds the first error by the bracket in (G16) times $H_i$, and the uniform barrier bounds the second by $C_{\eta_0}G$. Thus
\[
  \int_{D_i}|g_i-q_{\rm sph}(X_i) H_i|\,dS
      \le [C\eta_0+o(1)]M_i(t_i)+C_{\eta_0}|D_i|G .                 \tag{G17}
\]
This comparison controls the feedback between every channel and the common true field, including the other end of that same channel. Summing, (G15) and $\sum_i |D_i|\to0$ give $G=O(\sigma)$ with a constant bounded as $\eta_0$ decreases if the radii are chosen after it. Divide (G17) by $\sigma$ and use the continuity of the chamber Poisson kernels on the observation tube. The mass distance to the finite sum in §7.2 for the scaled true total has limsup bounded by $C'\eta_0$ as $\sigma\to0$ at this fixed layout and fixed $\eta_0$. The $C_{\eta_0}$ terms vanish in this limit. Thus choose the finite sum first, the cap size second, and a single sufficiently small $\sigma$ and its radii last. This gives both input tolerances (G13) by the localization estimate. No auxiliary chamber datum remains imposed on the physical aperture.

### 8.3. Smoothing and an outer crossing

At this point the finite geometry and $\sigma>0$ are fixed with strict slack in both tolerances. Round the tube lips in arbitrarily small neighborhoods, keeping the two reflections, and replace the outer spherical boundary near $x=0$ by a narrow symmetric strip with
\[
                   \rho=6-|x|\quad\text{for small }|x|.
\]
Use a smooth cutoff in $|x|$ to rejoin $\rho=\sqrt{36-x^2}$ away from zero. The channels and chamber edge are untouched. Each lip rounding is a rounding of the planar angle in transverse product charts along a smooth compact intersection curve. One may equivalently smooth the minimum or maximum of the two local defining functions by replacing the absolute value of their difference by a smooth approximation equal to the absolute value away from a shrinking interval and having derivative in $[-1,1]$. The independent gradients prevent loss of regularity. These choices produce smooth wall interiors on the two open half-spaces. They preserve the tracks of the openings and connectedness.

The changes converge to the previous Lipschitz geometry as the rounding and strip widths decrease. For compact subsets of the former open material or fluid the membership is eventually unchanged. The compactness proof of §8.1 applies again, now with the **fixed communicating** limit and its outgoing uniqueness. Hence both incident mass convergence and uniform localized inverse convergence hold. The preliminary error in the incident field can be made small even after division by the already fixed $\sigma$. The collar remains identical to the initial wedge. This proves (G13) for one body, denoted by $C^e$, with smooth faces off its two creases. Optional arbitrarily small smooth symmetric perturbations away from the calculation tube obey the same argument.

## 9. Assembly of the two complete smooth walls

We specify how to perform the analytic continuation on an entire external face while using the chamber controls on the inner wall. The body $C^e$ is the material between the chamber and outer sphere with a finite disjoint collection of through channels joining the two fluid regions. It is connected. For a direct topological check one can start with the shell and detour paths around the tubes by their lateral surfaces, pushing the detours slightly into the material. The segments are disjoint with positive separation at this fixed choice and have distinct separated entrances. The two wall pieces $x>0$ and $x<0$ are each connected. In each half the outer half-sphere and the chamber half-wall with the disks removed remain connected and are joined by the lateral surfaces of at least one channel. Rounding their lips does not change this. The two boundary circles in $x=0$ have radii $L,6$.

### 9.1. A preliminary external surface

Start by retaining the wall of $C^e$ in $x<0$. In $x>0$ push the whole open face slightly into the fluid, strictly away from $C^e$, with the following prescribed behavior. Close to the inner seam let the pushed radius be $L-x$, replacing $L+x$, and close to the outer seam let it be $6+x$, replacing $6-x$. These are displacements of size $2x$ in the directions $-e_\rho$ and $e_\rho$. They join the left face smoothly. Here radial displacement is in the cylindrical coordinate $\rho$, not distance from the origin.

For implementation, on the right closed face choose a smooth outward transversal field equal to these unit vectors near its boundary and equal to the outward unit normal away from those collars, by positive interpolation of transverse fields. Its small-time flow is an embedded collar, preserving $x>0$ when started there, since in a neighborhood of $x=0$ the field keeps $x$ fixed. Travel for a smooth positive time on the open face equal to $2x$ near the boundary and a sufficiently small positive constant on the remaining compact piece, with the transition inside the collar. At the inner seam one can reserve a fixed small interval of $x$ with this linear prescription, independent of channel widths, because the chamber there has a fixed straight meridian and is separated from all endpoints and tubes. At the outer seam the interval may depend on the final outer strip. Make all these choices $y$-reflection symmetric. The resulting wall is smooth and closed. It bounds the material $C^e$ together with the part of the right collar swept out by the motion. The retained left half and the pushed right half are joined precisely at the two circles. Its mirror in $x=0$ supplies the other material.

It remains to make the **entire** pushed face analytic. Work in a compact thin tubular neighborhood of this preliminary smooth wall and choose a smooth defining function with nonzero gradient, agreeing near $x=0$ with
\[
       F_*(x,\rho^2)=(\rho^2-(6+x)^2)((L-x)^2-\rho^2).
\]
The indicated polynomial has the correct zero set and the same sign on the material there. The defining function can be obtained by multiplying signed distance by a smooth positive factor in that neighborhood. It is chosen even in $y$. After subtracting $F_*$ divide by $x^p$ for an integer $p\ge6$. This is smooth because the difference is identically zero near the two seam circles. Take the tubular neighborhood thin enough that its only points near $x=0$ are near those circles. Approximate the quotient in $C^4$ there by a real polynomial $P_*$ even in $y$. For example first extend smoothly to a containing box, convolve with a narrow Gaussian for $C^4$ approximation and use a Taylor polynomial of that entire convolution, then symmetrize. Use the nearby component of
\[
                             F_*+x^p P_*=0                         \tag{G18}
\]
in $x\ge0$. Approximation as accurate as needed gives a single nearby embedded sheet with nonvanishing gradient. At $x=0$ it has the specified circles and jets through order $p-1$. On compact subsets away from the seams the former strict clearance survives by choosing the approximation sufficiently close. Near each seam the first-order clearance is $2x$ in the prescribed radial direction. The exact seam jets and a uniform second derivative bound preserve a positive linear clearance there. Equivalently, the surface remains a positive graph in the chosen transverse collar, as follows by the implicit function theorem and small $C^1$ error, with projection onto the old wall a diffeomorphism fixing the two boundary circles.

Continue (G18) into $x<0$ in very short collars of the two seams, interpolating to the old left wall by multiplying its radial deviation from the old wall by a smooth cutoff equal to one closer to the seam and zero outside the short collar. Only the analytic continuation of the **inner seam** needs to be retained into $x<0$ for the later control. The new corrections are $O(|x|^p)$ with all scaled derivatives through order four bounded by that order. The polynomial is now fixed, so the collars can be taken arbitrarily short. For small $x$ they are analytic in $\varphi$ before insertion of the $x$ cutoff, on any prescribed fixed finite strip: apply the analytic implicit equation with $\rho$ close to the reference value, using the uniform smallness of $x^p P_*$ there. Use a strip of width greater than $2\tau$ for the $X,Y$ norms. Consequently the resulting preliminary displacement of the left face near the inner seam, extended by symmetry to the right face of the smaller envelope, has arbitrarily small norm (G10). Indeed in each dyadic annulus touching its support $|x|\asymp r$ on the rays, so the summand is bounded by $C s^{p-1}$ times a summable Fourier majorant, including scaled derivatives of the cutoff. For the coordinate extension off the rays multiply the radial displacement by the fixed angular cutoff of §5, evaluating the wall deviation at the same $x,\varphi$ on the corresponding unperturbed ray. This gives the $H^0$ of §6 with no support off $r<s_1$.

Treat the short continuation into $x<0$ at the **outer seam** separately. Put this outer alteration and its reflection into $C^e$ before applying §6. It lies away from the calculation tube. By the same compactness argument as in §8.3, choosing its collar short enough preserves (G13) with slack. The body then still coincides exactly with the reference wedge for $r<s_5$. Its two open halves need only be smooth. The pushed exterior face remains (G18) throughout $x>0$.

### 9.2. Continuation of the infinite profile series

Choose the factor $D$ in (G9) smooth on the real compact region, analytic away from the outer seam and flat on the outer seam. It is to be arbitrarily close to one in $C^4$ on the calculation collar of the inner seam, uniformly bounded on a somewhat larger protected neighborhood and arbitrarily small in $C^2$ outside that neighborhood. For example use
\[
            \exp[-\epsilon_0/(x^2+(\rho^2-36)^2)]
                         \,P_D(x^2,\rho^2)
\]
extended by zero at the outer circle. Take $\epsilon_0$ small and approximate a smooth rotation-invariant cutoff equal to one near the calculation collar by a polynomial in the two displayed variables on a containing rectangle, with the transition confined to the protected neighborhood. The cutoff may be chosen directly as a smooth function of $x^2+(\rho^2-L^2)^2$. All protected neighborhoods and the control radii $s_i$ can be chosen small at the start inside the fixed separated inner chamber collar. Their purpose is to keep a uniform lower bound on geometric clearance there except for the prescribed linear contact. Outside them, including near thin channels, the required smallness of $D$ may depend on the final geometry. Near the outer circle the profile fields vanish to every order for the continuation onto the left. Flatness there does not affect analyticity of the open surface $x>0$.

For every coefficient array in the fixed small contraction ball use the sum of (G9) as an ambient displacement of the new wall (G18) in $x>0$. In $x<0$ use it on the continued left wall near the inner seam with the cutoff of §5, and zero elsewhere. The cutoff there can be written as a function of $\sqrt2|x|$ on the reference ray. For the extension into the calculation collar use the same function of $r$, not of $\sqrt2|x|$ off the ray. The arguments agree on the reference ray and the interior cutoff is then supported in $r<s_1$. It is identically one near $\Gamma$. Since on the adjacent wall the analytic expressions coincide, the resulting face is analytic through $\Gamma$. At the outer seam the displacement on the right is flat, giving a smooth join to the unchanged left collar. The $x$ coordinate is preserved by all control fields.

We check that evaluating (G9) on the preliminary left wall, instead of the straight reference ray, has the small profile error allowed in §6. In the very short modified collar write its actual radius as $L+|x|+e(x,\varphi)$ with $e=O(|x|^p)$, with scaled derivatives and the wider angular strip just proved. On this collar the nontrivial radial power in $P_n$ is
\[
       \exp(n f(\rho)),\qquad f(\rho)=\log(\rho/L)-(\rho^2-L^2)/(2L^2).
\]
On the reference ray $f(L+|x|)\le-c x^2$ for small $x$. The analytic perturbation of $f$ and its scaled derivatives through order three are $O(|x|^{p+1})$. The segment between the two exponents thus retains real part at most $-c n x^2/2$. Differentiation and the integral formula for the difference of the exponentials bound the difference on the wider strip by
\[
       C n |x|^{p+1}(1+n x^2)^3 e^{-c n x^2/2}
                          \le C' |x|^{p-1}
\]
with the scaled derivatives, reducing $c$ in the bound if needed. The fixed analytic prefactors change by a term tending to zero as the modified collar shortens. This estimate concerns the multiplier **before** multiplication by $\cos(n\varphi)$. Its wider strip gives absolutely summable weighted Fourier norms, and multiplication by the oscillatory factor costs $e^{\tau n}$ and scaled derivatives at most polynomial in $1+n|x|$. Those powers are allowed by the rapid real decay of the profiles. The difference therefore tends to zero as an operator into (G10) by §5. One can extend this error off the wall using the same fixed angular cutoff and the values at the same $x,\varphi$ on the ray. The profile is linear in the array on the preliminary wall. The coordinate map is the sum of its radial displacement and $H^0$, as required in (G14).

All collars here can be taken using the same fixed tube radii for the reference comparison and the profile preparation, with the control cutoff supported strictly inside the first radius. Smallness of the artificial coordinate change in $C^1$ suffices for one-to-one mapping. The higher smoothness of the actual walls comes from the explicit profiles and the defining polynomial, independently of the abstract displacement norm.

The order of choices matters. First choose the uniform inverse profiles on the chamber, their entire approximants, the small tolerances and the small coefficient ball. Its size can be restricted further to preserve transversality on the fixed protected neighborhood. Then implement the true channels and smooth their geometry. Construct and approximate the external sheet. Choose $D$ with the needed smallness off the protected neighborhood. With these fixed constants shorten the continuations on the two left collars as necessary. Choose the outer one first for (G13), and the inner one for $H^0$ and the profile error. A fixed slight reduction of the original tolerances covers these successive changes. In particular small aperture transmission is not used as a lower bound on admissible control sizes. On the external sheet away from the protected neighborhood the analytic continuation can be made as small as required **after** selecting the actual apertures.

## 10. Verification of the final geometry and remaining failure

The displacement estimates are used on a fixed compact region. For actual geometric regularity we use the explicit fields, not just (G10). On the two seam rays of the chamber the controls vanish at least to order four in $x$, since the odd profiles vanish through second order. With the positive exponential sequence weight, all derivatives of the series on real compact sets away from cutoff discontinuities converge uniformly, including the seam. The interior angular cutoff is homogeneous of degree zero in normal coordinates near the edge and smooth on the unit circle. Since its multiplying displacement vanishes to order at least four with corresponding derivative bounds, the bulk map is at least $C^2$ through the vertex and has derivative equal to the identity there. The preliminary displacement vanishes to order $p\ge6$. On the actual wall the angular cutoff is identically one and the prescribed profiles are analytic near the inner seam. The analyticity assertion concerns the **wall**, not the auxiliary pullback into the interior. The profile at $x=0,\rho=6$ vanishes to all orders. The fixed smooth interior cutoffs therefore give an entire smooth joined wall. The admissibility of a general displacement satisfying (G10) alone is neither claimed nor needed.

By taking the small ball in (G14) sufficiently small, the collar change of coordinates is a diffeomorphism. It is the identity outside its support, with Lipschitz difference from the identity of norm less than one, and can be defined on the full tube by the same cutoffs. It moves only the two inner faces of $C^e$ in the calculation tube. The transformed weak equation has no measure on the edge. In fact the constructed field is the outgoing reference inverse with an ordinary bounded volume source, followed by a $C^2$ diffeomorphism. Its vanishing trace and local energy give the physical weak equation with the same trace under the change of variables. Alternatively the bounds $O(r^\beta)$, $O(r^{\beta-1})$ show the vanishing of edge fluxes on shrinking tubes directly. No interface terms are left where the compact deformation ends.

For the smooth external sheet in $x>0$ the continuation of (G9) is a small $C^1$ perturbation on the protected region and is arbitrarily small in $C^1$ off that region by $D$. In the fixed protected meridian collar the displacement and its radial derivatives change the order-one clearance $2x$ by at most $o(x)$ at the seam and by at most a small constant times $x$ throughout the collar. For example $|\xi b_j(n\xi)|\le C |x|$ with uniform real bounds on the profiles, and the summed coefficient norm is arbitrarily small. The first derivative is bounded similarly without the $|x|$ factor since $\sup |t b'_j(t)|$ is finite. Derivatives on the remaining factors are controlled by the exponential coefficient sum. On the other seam use the zero displacement there and the small $C^1$ norm of the continued field. On the compact remainder of the new face take it smaller than the allowed tubular neighborhood and the minimum of the positive separation, fixed after the channel placement. Embeddedness, transversality to the collar projection and strictly positive clearance on the open face follow. Thus on $x<0$ the completed wall of $A$ is exactly the negative half of the deformed core; on $x>0$ it is strictly farther into the fluid than the positive half of that core. The mirror material has the reversed property. At $x=0$ the enclosed cross-sections agree. Hence their actual intersection is precisely the deformed core to which (G14) applies. All surfaces were chosen even in $y$, so the mirror material is $RA$ as required.

For completeness, one can use the same tubular flow as in §9.1 also on the perturbed right half: both perturbed half-walls project to the original one by small smooth perturbations of its identity parametrization, fixing the boundary circles and of degree one. They are ordered graphs with strict separation on the open half. The intervening chamber is a positive interval bundle on that connected face. It has positive volume, bounded below for the selected construction by the volume of a compact subpatch times a fixed positive height times the minimum normal-coordinate Jacobian. Its reflection is the other chamber, so the two walls define different materials. Both materials are bounded and path-connected by the collar construction. Their compact, connected, one-sided embedded smooth boundaries have connected own exteriors, either by separation of a connected closed embedded surface or directly by the fluid-side collars. The union envelope is also a collar change of the original connected shell, with connected boundary and exterior. The two circles remain transverse, exposed and have the original slopes. In particular the calculation does not use two independently excited hidden fluid components.

Now use the fixed point of (G14) at this one final choice. In the exterior of the true intersection the solution is precisely the physical solution by outgoing uniqueness. The source terms used in the proof were for pullback to the reference configuration only. Undoing the pullback and restoring the positive scale $\sigma$ leaves the incident plane with coefficient one. Formula (G1) is proved. At fixed arbitrary frequency and direction the same assertion follows by dilation and orthogonal rotation of the whole construction. There is no rescaling of the plane's amplitude.

If this particular pair had equal far fields the two true exterior solutions would agree in the common exterior and glue on its connected union of own fluids to the true $U_C$. Near the inner seam the boundary of $A$ is real analytic and so the homogeneous Dirichlet solution continues analytically there. Already a smooth extension to fourth order from the $A$ side would be impossible by the imaginary asymptotic on the bisecting ray $\theta=0$ in the common exterior. The earlier Taylor coefficients along that ray must vanish, whereas the quotient by $r^{10/3}$ tends to a nonzero number. Thus the example has **unequal** far fields. It realizes an exact first fractional cancellation with a further obstruction, rather than a counterexample to uniqueness. The first unresolved step for an existence proof is suppression of the later fractional powers and any resonant logarithms in the same actual field while retaining a connected outgoing solution, analytic continuation and the paired geometry. In this construction the nonzero later term is protected by the selected reference and the small contraction ball.

## 11. Strengthening to arbitrary finite order with a fixed nondegenerate analytic comparison field

The same construction can do more than move the first surviving mode by one place. We describe a variant in which the leading real quadratic stays fixed and the weak phase has an actual nonzero **integer** term of degree six. For every prescribed finite $N$ one can make the normalized core field have all one-sided jets through $N$ on the whole inner seam identical to one and the same explicit analytic Helmholtz germ, on two smooth walls with those same finite geometric jets. The core field admits a $C^N$ extension locally through the seam. It still has a later nonzero fractional power. The normalizing positive constant and the actual geometry depend on $N$. There is no assertion of a fixed compact family as $N$ tends to infinity.

### 11.1. A local analytic comparison with both phases

In place of the straight meridian collar use parabolic coordinates
\[
        \rho=S T,\qquad x=(S^2-T^2)/2,\qquad S,T>0,\qquad
        S_0=T_0=\sqrt L .
\]
For §§11–12 only, let $r,\theta$ be polar coordinates in the $(S-\sqrt L,T-\sqrt L)$ plane with $\theta=0$ the negative diagonal and $\theta>0$ toward $S>T$. More explicitly $S-\sqrt L=r(\sin\theta-\cos\theta)/\sqrt2$, $T-\sqrt L=r(-\sin\theta-\cos\theta)/\sqrt2$. The chamber near the seam is $|\theta|<3\pi/4$, or $\min(S,T)<\sqrt L$. The left ray in physical coordinates now has $\rho^2=L(L-2x)$ for $x<0$, and its reflected partner is the right ray. They still have the original slopes. This is a fixed smooth modification of the reference profile before the other choices. The conformal meridian metric factor is $S^2+T^2$. Multiply the gauged equation by that factor. Its potential becomes
\[
    V_n^*(S,T)=f_n(S)+f_n(T),\quad
    f_n(S)=S^2+(1/4-n^2)/S^2,\quad
    V_n^*(\sqrt L,\sqrt L)=W_n=2L V_n(L).
\]
The multiplier is smooth and uniformly invertible on the collar. When solving by the physical inverse, divide its input by this same factor. No cylindrical Jacobian remains in the meridional Green formula since the area change cancels the same factor in the differential operator.

For real $\lambda$ let $p_\lambda$ solve
\[
       p_\lambda''+(f_0-\lambda)p_\lambda=0,\qquad
          p_\lambda(\sqrt L)=0,\quad p_\lambda'(\sqrt L)=1.
\]
The even functions
\[
       J_\lambda(S,T)=\tfrac12\big(
         p_\lambda(S)p_{-\lambda}(T)+p_{-\lambda}(S)p_\lambda(T)
                                        \big)
\]
solve the gauged axisymmetric equation and vanish on both coordinate lines. The analytic germs $J_0$ and $J_1-J_0$ start at orders two and six respectively. In offsets $u=S-\sqrt L,v=T-\sqrt L$, the leading terms are
\[
               uv,\qquad (u^5v+uv^5)/120-u^3v^3/36.
\]
Indeed the linear-in-$\lambda$ parts cancel in the symmetrized product, and the first quadratic dependence is the product of the order-three corrections and the individual order-five corrections. Both displayed terms are harmonic and even under interchange. Normalize by real nonzero constants to give analytic solutions $J^{[2]},J^{[6]}$ with leading terms $r^p\cos(p\theta)$ for $p=2,6$. The physical comparison is
\[
                     U_*=(J^{[2]}+iJ^{[6]})/\sqrt\rho .             \tag{G19}
\]
It is a local homogeneous solution, not another incident wave. In either phase $p$ the next relative coefficient at order two is $-W_0/(4(p+1))$ times the same angular function. There is no relative order-one term. Indeed any extra homogeneous terms at degrees $p+1,p+2$ would have to be even harmonic polynomials vanishing on the coordinate rays, and there are no such degrees in the indicated even spectrum.

Choose $M\ge8$ with $M\equiv2\pmod3$ and $d=\nu_M>N+2$. The choice keeps $d$ noninteger and $d>8$. In the reference cavity take data on the polar patches so its gauged real part agrees with $J^{[2]}$ modulo $O(r^{d+\eta})$ and its gauged imaginary part agrees with $J^{[6]}$ plus a solution starting at $r^d\cos(d\theta)$ modulo $O(r^{d+\eta})$, for some $0<\eta<1/3$. This prescription is exact. The local solution at $d$ is obtained by §2 with high boundary mode $d$ and normalization of its leading coefficient. For each phase take the finite defect map at weight $d+\eta$ for homogeneous solutions, applied on a small sector. Its kernel is precisely the $O(r^{d+\eta})$ solutions by §2. The map is continuous in local mass on a larger sector, using the trace on a fixed interior arc and usual boundary estimates near its two endpoints. Runge approximation from the polar patches and finite-dimensional closedness as in §2 realize exactly the defects of the prescribed local solutions. There is no need to separate logarithms of lower-order expansions in this calibration. The chamber field is still axisymmetric, with pure inputs to be provided by §§7–8 only after the inverse for its collar has been established.

### 11.2. Suppressing the difference to weight $d$ in all frequencies

Apply the defect construction with weight $d$ to **both differences** from the reference. The number of real rows per longitudinal frequency is $2M$, with indices $j=0,\ldots,M-1$ for each phase. Use the $X_{d,n},Y_{d,n}$ norms of §3, now multiplied in phase $p=2,6$ by $(1+n)^{p-d}$, and the same factor on its $M$ defects. The exponential weight $e^{\tau n}$ is retained. This renormalization means that at $r\sim 1/(1+n)$ a source of the size coming from the order-$p$ reference has cost of order one. All bounds of (G4) remain uniform because the same factor multiplies both sides at each mode. The high-frequency comparison barrier in §3 can still use the original Euclidean distance in the meridian since it is comparable to the new $r$ near the circle. The exponent $d$ is fixed throughout each construction. The homogeneous localization estimate remains true since an exponential dominates all the additional powers of $1+n$.

Replace the individual norms of (G10) by
\[
        \sum_s \max\{1,((1+n)s)^{2-d}\}\,
                    s^{-1}\|H_ne^{in\varphi}\|_{C^{2,\gamma}_s}.
                                                                    \tag{G20}
\]
Choose the analytic profiles odd and vanishing at zero to an order $k_0>d+5$, and choose the preliminary gluing order in (G18) larger than $d+6$. The approximation by entire profiles with the prescribed jets is still possible. After Fourier cutoff correct the finite list of derivatives at zero by fixed odd band-limited Schwartz functions. The odd derivative functionals on this class are independent: their relation would give an odd polynomial vanishing against every smooth odd compactly supported frequency test. This gives a finite right inverse and corrections tending to zero. At $ns<1$ the small-scale summand now has size $O((ns)^{k_0+2-d})$ for positive $n$, summable since the exponent is positive. The low cases including zero use $s$ in place of $ns$. The preliminary displacement of order $p_0>d+6$ has small-scale sum bounded by a constant times the sum of $s^{p_0+1-d}$ in its short collar.

For clarity, the product estimates needed in (G11) now have two types. The axisymmetric reference in phase $p$ has norm on an annulus bounded by $C s^p$. A source term involving a displacement mode $n$ acting on it costs at most a constant times the ordinary displacement summand times $((1+n)s)^{p-d}$, bounded by (G20). On a source or an unknown difference already carrying the weight $(1+n)^{p-d}$, multiplication by another ordinary analytic coefficient is bounded. For signed Fourier indices $n,m$, the possible extra factor is
\[
      \left(\frac{1+|n|}{1+|n+m|}\right)^{d-p}
            e^{-\tau(|n|+|m|-|n+m|)}.
\]
It is at most one for equal signs. For opposite signs it is bounded by
$(1+2\min(|n|,|m|))^{d-p}e^{-2\tau\min(|n|,|m|)}$, uniformly finite. This controls all products by iteration and the analytic series of the inverse matrix on a sufficiently small ball. Thus (G11)–(G14) apply with the reference term estimated separately as just shown, even though the reference is not itself in the stronger difference space. The same estimates control the profile errors in §9.2. For example in (G20) on the range $s(1+n)\le1$ the prescribed vanishing order absorbs the extra power. In frequency mixing the ratio of the extra factor in (G20) at $n+m$ to the one at $n$ is at most
\[
                 \max\left(1,\left(\frac{1+|n|}{1+|n+m|}\right)^{d-2}\right),
\]
which after insertion of the exponential weights is controlled by precisely the same product estimate. All constants may depend on $M$.

The new weighted norm controls the difference by $O(r^d)$ without any loss of physical power. In fact the sum of $(1+n)^{d-p}$ times the individually reweighted norms is finite and bounded by the new norm times $\sup_n(1+n)^{d-p}e^{-\tau n}$. The leading coefficient bound in §6 has the same property. The two arrays both vanish to order $d$ in the difference, and the coefficient ball can still be chosen small enough that the prescribed imaginary $r^d$ coefficient cannot be canceled.

### 11.3. The larger block has no lost real direction

For a fixed $n$ and each $j<M$ construct the dual with principal term $r^{-\nu_j}\cos(\nu_j\theta)$ as in §4.1. Here are details for arbitrarily large $j$. Seek a finite singular correction
\[
               r^{-\nu_j}\sum_{k=0}^{K} r^k Q_k(\log r,\theta).
\]
Take the zeroth polynomial to be the specified angular eigenfunction, $Q_1=0$, and expand the analytic potential as $\sum_{l\ge0}r^l V_l(\theta)$. With $z_0=\log r$ the recursion for $k\ge2$ is
\[
       [(\partial_{z_0}+k-\nu_j)^2+\partial_\theta^2]Q_k
                    =-\sum_{l=0}^{k-2} V_l Q_{k-2-l}.
\]
Use even zero-side functions of $\theta$. The solution on polynomials in $z_0$ is obtained by descending their degrees on the orthogonal complement of the possible one-dimensional null mode of $\partial_\theta^2+(k-\nu_j)^2$. In that mode solve $\partial_{z_0}^2+2(k-\nu_j)\partial_{z_0}$ on polynomials, setting the constant of integration to zero. Here $k-\nu_j\ne0$ if a null mode occurs. All coefficients are smooth up to the sides by the scalar angular equations. At order two the coefficient is precisely $-W_n/[4(1-\nu_j)]$ times the principal angular mode. No different homogeneous solution is added. Take $K>\nu_j+4$. After cutoff the remaining source is bounded, so the global regular correction has order $O(r^{2/3})$ by §2. For $j=0$ its leading term is a multiple of the positive $2/3$ mode and the remainder is $o(r^{4/3})$. For any $j\ge1$ the correction contributes at relative order at least $\nu_j+2/3>2$. These statements include first derivatives on scale $r$. Higher logarithmic terms do not enter the comparison through relative order two.

The row kernels tested against a common scalar displacement in the conformal normal plane consequently have leading powers $r^{p-2-\nu_j}$ for $p=2,6$. A common nonzero smooth velocity projection factor on the ray can be removed from all rows. More explicitly, the boundary value of the Eulerian derivative in the gauge is minus the physical normal speed times the gauged normal derivative. In the conformal coordinates the physical normal derivative is $(S^2+T^2)^{-1/2}$ times the planar derivative. The projected speed and this last factor are identical smooth multipliers in all the rows, and the planar Green test uses the normal derivative of the dual and the coordinate ray length $dr$. After normalizing each leading term, the only possible correction below relative order two is the relative order $4/3$ term from the regular part of the $j=0$ dual. At relative order two the coefficient is
\[
                    -\frac{W_0}{4(p+1)}
                    -\frac{W_n}{4(1-\nu_j)} .
\]
There is a collision of leading powers only between $(2,j)$ and $(6,j+3)$. The difference of their order-two coefficients is
\[
                   -\frac{W_0}{21}
                      +\frac{W_n}{(\nu_j-1)(\nu_j+3)} .             \tag{G21}
\]
For $n=0$ equality would require $\nu_j=4$ or $-6$, neither present. For $n\ge1$, $W_n<0$, so (G21) is negative for $j\ge1$, while for $j=0$ the second term is positive and larger in modulus than the first for $L<1/5$. Thus no collision survives. Indeed in a proposed row dependence select the smallest leading exponent with a nonzero coefficient. It must be a colliding pair, whose leading constants cancel. Every other leading exponent differs from it by a positive integer multiple of $4/3$. There is no relative $2/3$ correction in the other rows. Thus no other term can contribute to relative order two of the first pair. This contradicts (G21). The argument proves full rank for compact real controls on any sufficiently short ray collar.

In the large-$n$ limit the modified Bessel calculation now gives, up to nonzero row factors,
\[
                t^{p-1}K_{\nu_j}(c_* t),\qquad
                p=2,6,\quad j<M,\qquad c_*=\sqrt{2/L}.
\]
Here $c_*^2$ is the limit of $-V_n^*(\sqrt L,\sqrt L)/n^2$. The additional weights in §11.2 exactly cancel the factors $n^{d-p}$ from the rescaled defects. These functions are independent. For small argument the singular modified Bessel expansion has the same leading-power pattern, with first relative correction $c_*^2t^2/[4(1-\nu_j)]$ and the possible earlier relative $4/3$ term only at $j=0$. This follows by inserting the negative radial exponent into the modified Bessel ODE. For noninteger order the independent regular term has relative order $2\nu_j$. For the integer orders, all at least two, a logarithm from resonance can first enter at relative order $2\nu_j\ge4$. One can see both assertions directly by reduction of order from the nonvanishing regular series near zero, integrating $1/(t I_{\nu_j}(c_*t)^2)$. The leading singular coefficient is nonzero by the integral formula for $K_\nu$. In a colliding pair the difference of the relative order-two coefficients is now
\[
        \frac{c_*^2}{4}\left(\frac1{1-\nu_j}
                         -\frac1{1-\nu_j-4}\right)\ne0 .
\]
The same smallest-exponent proof applies. Their independence on $(1,2)$ follows by analytic continuation. Thus $2M$ fixed real profiles suffice for all sufficiently large $n$, with a uniformly bounded inverse. Together with the fixed-mode argument this supplies (G12) in the reweighted spaces.

### 11.4. Geometry, jets and the surviving fractional term

The analytic preparation of §5 uses the same vector fields. On the $x<0$ ray the arclength $r$ in the $(S,T)$ chart satisfies $-x=\sqrt L\,r+r^2/2$. In (G9) use $\xi=-x/\sqrt L$ instead of $-\sqrt2 x$. Thus $n\xi=nr+O(nr^2)$ on the support of the compact trial profiles at large $n$. The limiting normal projection after the conformal coordinate change is a fixed nonzero number, and the limit of the row matrices is unchanged up to column or row constants. At bounded $n$ use the analytic monotone parameter $\xi$ instead of $r$ for approximation of the individual supported profiles on the positive ray. The angular cutoff extension can be made in the conformal normal sector as before. Use the same true radial cutoff on the unperturbed ray and in its reference extension. The three-dimensional smooth change of coordinates in a small tube preserves the scaled estimates. The calculation of the Gaussian radial multiplier in §9.2 still holds since $\rho-L=|x|+O(x^2)$ along either ray. In (G18) replace the factor $(L-x)^2-\rho^2$ by $L(L-2x)-\rho^2$ and prescribe the exact parabolic continuation $L(L-2x)$ for the squared radius of the preliminary inner cap near $x=0$. The order-one clearance persists. The gluing and profile orders can be chosen arbitrarily high at this fixed $M$. The choices of physical controls in §§7–10 then apply with the new fixed tolerances. The reference at both polar caps is once again an auxiliary prescription reached in (G13) by the one real experiment.

The leading comparison is now, in the local physical coordinates and with the original $U_*$ of (G19),
\[
 \begin{split}
       \sigma^{-1} U_C - U_* &=O(r^d),\\
       \sqrt\rho\,\Im(\sigma^{-1} U_C - U_*)
             &= r^d b_d(\varphi)\cos(d\theta)+o(r^d),
                                     \qquad b_d(\varphi)>1/2 .      \tag{G22}
 \end{split}
\]
The first upper bound holds up to the true wall and the second expansion on closed angular subintervals. In transferring the comparison to physical coordinates, the displacement is $O(r^{k})$ with all scaled derivatives of any fixed required order for some $k>d+4$, by the explicit vanishing orders and the exponential summation. Therefore evaluation of $U_*$ at the transported rather than original point has error $o(r^d)$. This also gives the matching wall jets through order $N$ against the parabolic coordinate sheets.

To verify $C^N$ extension, the physical difference in (G22) solves the homogeneous equation. Its trace on the perturbed sides is minus the analytic comparison there. On dyadic annuli all fixed scaled derivatives of this trace through $N+2$ are $O(r^k)$ because the analytic comparison vanishes on the reference sheets. Uniform high-order boundary estimates on the rescaled smooth side charts and interior estimates then give, for $0\le j\le N+1$,
\[
                    |D^j(\sigma^{-1}U_C-U_*)|\le C_j r^{d-j}.
\]
An extension can be made explicitly. In a fixed small angular collar of each actual ray graph $\theta=\theta_\pm(r,\varphi)$ reflect the difference to the material side by a linear combination of its values at the angular points $\theta_\pm-l(\theta-\theta_\pm)$ for $l=1,\ldots,N+1$. Use the constants solving $\sum_l c_l(-l)^j=1$ for $0\le j\le N$, a nonsingular Vandermonde system. The angular collars are chosen narrow enough that all reflected points are in the fluid. Cut off further into the material and put zero for the extended difference in the remaining material sector. The scaled derivative bounds persist, including those in the curved collar coordinates, so setting the difference to zero on the circle gives a $C^N$ extension with all those derivatives zero. Add back $U_*$. The construction does not claim the extension is a Helmholtz solution in the material. In fact on the bisector the noninteger term in (G22) rules out any analytic extension. It also rules out equality of the two physical far fields as before. Thus a test using any fixed finite jet order on this circle alone cannot replace analytic continuation, even when compared to an explicit analytic two-phase solution with nonzero quadratic and sixth-order parts.

## 12. Releasing the external face and setting the complete chamber multiplicity

The small push of §9 by itself could leave a chamber too small to have any Dirichlet mode at one. Here is a simultaneous large-chamber version of §11. In addition to (G22) one may arrange
\[
        \dim_{\mathbb R}\ker(-\Delta^{\rm Dir}_{Q}-1)=2,\qquad
        Q=B\setminus\overline A,                                  \tag{G23}
\]
with both modes even in $y$. This is the actual parity of both physical quadratures, since the two smooth walls are invariant under $y$ reflection. We give the construction and then an independent macroscopic failure test for this version. This version appends a ball on a neck to the preliminary external sheet before its analytic approximation. The positive intervening chamber in this version need not be an interval bundle over the entire earlier face. Neither the two eigenmodes nor the edge jets imply equality of their full wall pressures.

### 12.1. A three-parameter spectral target

It suffices to construct the positive-$x$ chamber $Q_+=A\setminus\bar B$ because $R Q_+=Q$. Take a ball centered at $X_*=(13,0,0)$ of radius $b_*$ equal to the first positive zero of the spherical Bessel $j_1$. It lies wholly beyond $x=7$. In fact $\pi<b_*<3\pi/2$ by $\sin b_*-b_*\cos b_*=0$. Its degree-one first radial level is one, with real multiplicity three. The only lower level is the radial ground state. For degree at least two the first radial eigenvalue is strictly larger by the radial variational principle with centrifugal potential $l(l+1)/r^2$. The second radial degree-zero level is above one since $b_*<2\pi$. The eigenspace at one splits under $y$ reflection into even modes oriented along $x,z$ and an odd mode oriented along $y$.

Consider lobes $D_{\epsilon,t}$ with radius about $X_*$
\[
     b_*+\epsilon(\omega_y^2-1/5)
             +t_1\omega_x^2+t_2\omega_z^2+t_3\omega_x\omega_z,
                       \qquad \omega\in S^2 .
\]
Here $t$ is a real three-vector, independent of the polar coordinate notation earlier. At small parameters the isolated cluster has a two-by-two real symmetric even compression and a one-by-one odd compression. For definiteness one can orthogonalize the spectral projections of the two original even ball modes, extended by zero on a common ambient box, by multiplying their column by the inverse positive square root of the two-by-two Gram matrix. Compress the Dirichlet energy form in that frame, and subtract the identity to obtain the even matrix $M(\epsilon,t)$.

We detail the first-order splitting. Pull back the radial deformation by a smooth diffeomorphism that is fixed near the center. The two forms vary smoothly in the fixed energy space. The compact mass resolvent therefore has smooth cluster projections, by inversion on a fixed surrounding complex contour and differentiation of the inverse. At a scalar cluster the first differential of the compressed matrix is the differential of stiffness minus the common eigenvalue times that of mass on the original orthonormal modes. Changes of orthonormal frame cancel there. In particular one may compute this using a smoothly transported frame and then change to the ambient projection frame above; the latter also depends continuously differentiably near the ball. For the latter assertion the transported test function on a fixed reference region is the composition of a zero-extended $H^1$ function with a smooth parameter-dependent diffeomorphism, differentiable in mass by smooth approximation and the chain rule. If the velocity is $Z$, differentiating the two pulled forms on modes $u,v$ at one gives
\[
 \int \big[(\operatorname{div}Z)(\nabla u\cdot\nabla v-uv)
           -\nabla u\cdot(D Z+D Z^t)\nabla v\big]
       =-\int_{\partial D_{0,0}} (Z\cdot\nu)\partial_\nu u\,\partial_\nu v .
\]
The equality follows by taking the divergence of $Z(\nabla u\cdot\nabla v-uv)-(Z\cdot\nabla u)\nabla v-(Z\cdot\nabla v)\nabla u$ and using the equations and zero traces.

The normalized normal derivatives are a common nonzero constant times $\omega_i$. Thus the three $t$ derivatives of $M$ are an invertible map onto the space of real symmetric matrices of size two, since the Gram matrix of $\omega_x^2,\omega_z^2,\omega_x\omega_z$ is positive definite. The $\epsilon$ derivative of the even compression is zero by the sphere integrals $\langle\omega_i^2\rangle=1/3,\ \langle\omega_i^2\omega_j^2\rangle=1/15$ for $i\ne j$. The odd derivative is strictly negative because $\langle\omega_y^4\rangle=1/5$. The implicit function theorem gives $t_*(\epsilon)=O(\epsilon^2)$ with $M(\epsilon,t_*)=0$ for small positive $\epsilon$ and the odd mode separated strictly below one. Fix a sufficiently small such $\epsilon$ and a small closed ball of parameters around $t_*(\epsilon)$. The ball can have radius less than $\epsilon^2$. The odd mode remains separated there, the even matrix has a single zero in the ball with invertible differential and no boundary zero, and the whole cluster is separated from the other eigenvalues.

### 12.2. Appending this lobe without changing the input experiment

Keep the chamber, the physical ports, the preliminary smoothing and the inverse tolerances fixed. All the outer port endpoints can be chosen away from the point $(6,0,0)$, as in §7. In place of the small pushed surface of §9.1, make one additional attachment there before the polynomial approximation. Take the outward collar times away from the protected inner chamber neighborhood arbitrarily small, of order $\delta$ at this point and at most $O(\delta)$ on the outer sphere, with the required $2x$ rule in a sufficiently short collar at the outer seam. In the inner protected neighborhood retain the fixed prescription independent of $\delta$. The transition from the fixed small push to size $O(\delta)$ can be confined to a fixed small ball about the origin, say $B_1(0)$, disjoint from the remote lobe. All unmodified collar pieces with small displacement have volume tending to zero for fixed reference surfaces.

Open a disk of radius $O(\delta^2)$ in the outward pushed surface near $(6,0,0)$ and attach $D_{\epsilon,t}$ through a straight small tube along the positive $x$ axis of radius $O(\delta^2)$. The tube and lobe are added to the material of $A$ on the positive side only, leaving the smaller core untouched. The tube starts on the pushed surface, at a positive distance of order $\delta$ from the underlying core, and ends at the facing pole patch of the lobe. At both ends the boundary intersects the tube transversely for small parameters. The seams of this attachment can be rounded in neighborhoods tending to zero. For instance intersect the extended tube with the two surfaces using their transverse defining functions, retain the exterior of the union and smooth the two-variable minimum in a small interval as for the channel lips. Use a straight axis length with ends just inside the two pieces, in the first case at depth much less than $\delta$. The lobe is separated from the original material by a fixed positive gap. The attachment is symmetric in $y$, depends smoothly on the three parameters and produces a connected embedded open external face with the same two boundary circles. The chamber between the larger and smaller positive faces is still connected, now with the appended tube and lobe. The two material exteriors and the union exterior stay connected, since the surgery is the attachment of a ball along a single disk of the unbounded-side boundary and all the surfaces are still embedded and connected. Equivalently one can detour around the attachment on its outer collar.

The whole construction of §§9–11 can be made continuous in $t$ on the fixed parameter ball for each small $\delta$. Here are details to specify the uniformity being used.

* The smooth preliminary surfaces, now including the tube and lobe, have a common tubular width for this compact parameter ball at fixed $\delta$. They agree on the protected collar before approximation. The signed defining functions there and on the family can be taken continuous in the parameter with all fixed spatial derivatives. Use a smooth tubular cutoff to extend the divided remainder to a common box, with the polynomial seam factors of §11.4. Apply the same polynomial approximation procedure with one accuracy uniformly in $t$, taking coefficients continuous in $t$. Approximate in $C^4$ to an error much smaller than the tubular widths, clearances away from the seams and tube radii at this fixed $\delta$. The newly analytic surface is still diffeomorphic to the preliminary external sheet by tubular projection. In the overlap collar of each seam the prescribed graph and strict opening persist. Away from those collars the surgery stays a positive distance from the smaller face. The ordered-graph argument of §10 applies on the old near-seam portions, while the added part is controlled by this separate tubular projection.
* Choose the factor $D$ uniformly on the box containing the whole lobe family, reducing its size away from the protected neighborhood as much as needed to preserve the geometry, with real $C^1$ displacement there $o(\delta^2)$ or smaller. It is still arbitrarily close to one on the inner control collar. All the analytic polynomial factors are fixed at this stage at the given $\delta$. The left continuations into the earlier core can be chosen uniformly short by compactness and the explicit $x^{p_0}$ factor. In particular the outer continuation can be made $o(\delta^2)$ in $C^1$. The comparisons (G13) hold uniformly, by the same compactness argument using a converging subsequence of parameters. The only effects on the smaller core are the two short preliminary continuations and the actual controlled deformation in the inner collar. In particular the long appended lobe is not part of the smaller scattering body, and its presence has not been inserted into the physical input.
* The actual outgoing inverse and field restrictions used in (G13) are continuous in $t$. For example the compactness and uniqueness argument of §8.1 applies to every sequence tending to a fixed parameter, since the changing outer collar is away from the calculation tube and the limit is a Lipschitz communicating geometry. The difference of two such solutions has a homogeneous collar equation, so the mass convergence gives convergence in the required operator and incident norms by §3. The fixed-point map depends continuously on $t$ in the spaces of §11 by the profile bounds. Uniform contraction therefore gives a continuous family of exact corrected geometries. The final changes still leave the attached sphere and tube within arbitrarily small tubular distances of their intended surfaces.

Consequently (G22) holds throughout this family. The connected $Q_+$ contains every compact subset of $D_{\epsilon,t}$ at sufficiently small $\delta$ in the sense of sequential convergence $t_\delta\to t$. Off the fixed small ball $B_1(0)$ the volume of the rest of $Q_+$ outside the lobe tends to zero, up to a neighborhood of the lobe of thickness tending to zero. Indeed the narrow joining tube has bounded length and vanishing cross-section, and the original faces away from $B_1(0)$ have displacement tending uniformly to zero on fixed finite-area collars. Inside $B_1(0)$ the original chamber collar may have positive fixed volume. Its effect on the low spectrum is dealt with next.

### 12.3. Dirichlet spectral convergence and the exact tune

For any sequence $\delta\to0,\ t_\delta\to t$ in the selected parameter ball, consider normalized chamber Dirichlet eigenfunctions with eigenvalues below two. Extend them by zero to a fixed larger ball. Their energy bound gives weak $H^1$ and strong mass compactness; the limit is supported in $\overline B_1(0)\cup\overline D_{\epsilon,t}$ by the geometric statement above. For example a fixed compact set outside these two bodies intersects sets of vanishing volume, where the mass tends to zero by the $L^6$ energy bound. Each restriction of the limit belongs to the corresponding zero-trace space by separation and smooth boundaries. To exclude the part in $B_1(0)$ take a smooth cutoff $\chi$ equal to one near that ball and zero near the possible lobes. With eigenfunction $v_\delta$ and level $\lambda_\delta$ the exact identity is
\[
       \|\nabla(\chi v_\delta)\|_2^2
           =\lambda_\delta\|\chi v_\delta\|_2^2+
                              \|v_\delta\nabla\chi\|_2^2 .
\]
The last term tends to zero. The limit restricted to the unit ball would have energy quotient at most two by lower semicontinuity, less than its first Dirichlet level $\pi^2$, so this part vanishes. On $D_{\epsilon,t}$ the weak limit solves the eigenvalue equation by compact interior tests, since these tests eventually lie in the chamber.

Thus every orthonormal family of low eigenfunctions has a subsequential orthonormal limit with the same limiting levels in the lobe, preserving the prescribed $y$ parity. Conversely the upper variational comparison holds using approximations by smooth compactly supported functions in the limiting lobe, symmetrized in $y$. This proves convergence of the ordered levels and spectral subspaces near one in each parity, with no extra states in the cluster. The comparison only uses levels in a small fixed interval about one and those below it. One can choose its endpoints in gaps common to the compact lobe family by taking that family small. Sequential convergence at variable parameters gives uniform convergence over the selected parameter ball. In particular the even compressed matrices defined exactly as in §12.1 by projection of the two fixed base functions converge uniformly to $M(\epsilon,t)$. Indeed the projections of these two vectors converge in mass by the orthonormal basis convergence, the limiting projected Gram matrices are uniformly invertible near the original ball, and the matrix entries are sums of eigenvalues times the corresponding mass projections.

For fixed $\delta$ the compressed matrices are continuous in $t$. The same compactness proof works as $t'\to t$, now with limit the fixed Lipschitz chamber. Compact interior tests are eventually admissible, and the weak zero extensions vanish outside the closure of the limiting chamber, giving zero trace. This last argument uses the fixed transverse edges and the continuous surface family, without differentiating the chosen controls.

The map to the three independent entries of $M(\epsilon,t)$ has nonzero local degree at its simple zero. On the boundary of the parameter ball its minimum modulus is positive. Uniform convergence makes the corresponding even compression of $Q_+$ minus the identity homotopic there through nonzero matrices (in the sense of nonzero entry vectors) to the limiting map. Brouwer degree gives a point where this three-vector is exactly zero for every sufficiently small $\delta$. The odd level remains separated and all other levels lie outside the chosen cluster interval. This proves (G23) on one and the same geometry as the full-circle jet statement (G22). The chamber has actual volume bounded below by, for example, half that of the ball of radius $b_*$ after making the parameters and $\delta$ sufficiently small. In using the volume argument the physical channels of §§7–8 are already fixed. Their positive but possibly extremely narrow widths need not be uniform in $N$. At that fixed layout the areas of the unchanged smooth wall pieces away from $B_1(0)$ are bounded independently of $\delta$. Normal pushes there of size tending to zero have vanishing volume cost by tubular coordinates. The only further connecting neck, that of the lobe, is outside the original housing and has length bounded independently of $\delta$ and cross-sectional area $O(\delta^4)$. The dependence of tolerances on $N$ is retained.

### 12.4. An independent exterior obstruction for the appended lobe

It is important to check the physical price of this particular spectral construction. Even putting aside the deliberately noninteger term of (G22), the nearly spherical lobe cannot close the full wall equation in the indicated limit. At fixed $N$, with the preliminary physical apparatus fixed, there exist positive lower bounds for the supremum of $|U_C|$ on the exterior lobe portion when $\epsilon$ and then $\delta$ are sufficiently small. This is a statement about this family, not about all large chambers.

Indeed suppose there were a sequence with $\epsilon\to0$, $\delta\to0$, $t\to0$ and supremum tending to zero. The inner bodies lie in a fixed ball of radius less than seven. We can require all changes of the preliminary outer seam to tend to zero in $C^1$, and they preserve a uniform local inverse bound by §8. The remaining actual deformations are small with uniformly bounded sources for (G14), since their $Y$ norms control the ordinary mass norm by the exponential weight. On restoring the fixed $\sigma$ this gives a uniform local energy bound on the true fields, in particular on any fixed free annulus and on the remote ball neighborhood. Interior regularity and the outgoing representation from such an annulus give a limiting Helmholtz field in the exterior of the radius-seven ball with the prescribed single plane plus an outgoing correction. The outer lobe surfaces converge to the sphere of radius $b_*$ around $X_*$ away from the shrinking attachment. On every compact subpatch off its attachment point, the limiting field therefore vanishes. By continuity it vanishes on the whole sphere. Its restriction to the enclosed ball is a regular Dirichlet eigenfunction there, necessarily a combination of the three degree-one regular spherical waves, including the possibility of zero. Those same waves are entire, so they agree with the limiting total throughout the connected exterior of the radius-seven ball by unique continuation. They decay at infinity, contradicting the unit incident amplitude. This proves the asserted lower bound by sequential contradiction, with $\delta$ in the range where the geometric approximation errors tend to zero. One can choose those errors uniformly for all lobes in a small fixed neighborhood of the original sphere. No limit in $N$ occurs here.

A full pressure match in (G23) would force the true field to vanish on that whole outer face by the original physical continuation test. The new lobe pays for the spectrum but fails that global requirement. A successful use of the local mechanism would have to change the remote design together with the two-phase correction, and keep the true field aligned on every macroscopic face.

## 13. Scope of the construction

The conclusions are existence statements at every prescribed finite regularity order, with exact cancellation as functions of the full longitudinal angle. The analytic comparison and the leading two orders can be fixed while the measured core field is divided by its positive reporting factor $\sigma$, which can depend strongly on $N$. The experiment itself keeps coefficient one. At each fixed order the example can simultaneously have a real chamber eigenspace of dimension exactly two, all in the physically allowed $y$ parity, and have two complete analytic comparison sheets at the selected circle through the specified order. It need not have the corresponding physical conormals on either whole face. No common compactness, aperture scale, lower transmission bound or shape-inverse estimate independent of the order was proved. Neither an assertion of analytic continuation from these different geometries nor an exact counterexample to the original question follows.

## 14. Author counterchecks

* **Role of the volume input.** The domain between the two smooth physical graphs is not presumed to be one of the isolated calibration chambers. The bounded reference $V$ and its tiny communication paths belong to the **fluid of the intersection**. The large lobe in §12 is added to one smooth material in a portion of that same fluid. It therefore changes $Q$ without adding a source or a second incident field to the smaller envelope. The analytic continuation of the larger wall does feed back into the smaller side through the short collars; this is why (G13) and the displacement perturbation are required after continuation.
* **Choice of parameters when the neck is very narrow.** At fixed order of the prescribed jets, make the ports actual positive widths before starting the lobe sequence. The inverse on the selected communicating exterior may be expensive but is bounded. In that sequence only the new neck in the large chamber is sent to zero. Its width is not a small denominator in (G14). For each neck one is free to shrink the outer analytic continuation error and the left gluing collars before the fixed-point argument. No fixed lower bound for those smaller widths as the neck shrinks enters the compactness proof for (G23).
* **Potential loss of pressure information.** Matching an incident approximation on an isolated chamber would not imply cancellation on the true field. In (G17) all the unknown traces enter the feedback bound, which is absorbed in the single quantity $G$. Difference of the inverses is small in the input norm by homogeneous localization, not by assuming a small transmitted field for the control sources. In particular it would be erroneous to divide that operator error by the transmission scale $\sigma$.
* **Possible failure of the rank test.** The first normal exponents of rows in (G21) do coincide. Neither a finite rank assertion for each angular truncation nor the separate invertibility of the two phase equations gives (G14). The relative order two is compared after accounting for the $4/3$ term. For large longitudinal order the entire radial profiles are selected after establishing a uniform bound for the rescaled block inverse. At fixed order this permits one simultaneous infinite array. The use of (G20) prevents the analytic tails of those profiles near the edge from reintroducing lower powers.
* **Boundary and spectrum limits.** The two-dimensional spectral test in §12 uses the complete low spectrum. In particular the odd mode of a sphere cannot be ignored just because the prescribed experiment is even. Its actual separation follows from the fourth parameter and the convergence in its own parity space. Conversely a two-mode aperture-fed field is never substituted for $U_C$. The matching of the *physical* pressure to that two-dimensional eigenspace has not been obtained. It would contradict the retained fractional term and, in the near-spherical small-neck limit, the separate outer-face estimate.
* **Tests available for comparison.** The separate [author-side stress calculation](stress-global.md) treats the weighted inverse and high-order control. It is not used as a replacement for a hypothesis here. The rational pressure-box calculation is in [the accompanying script](spectrum-global-phases.py). No independent full-chain adjudication or formalization is claimed.
