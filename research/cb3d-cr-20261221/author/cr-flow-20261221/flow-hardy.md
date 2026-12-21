# Angular and meridional costs paid solely by the buried wall

## HC1. Fixed envelope and the readings

This result concerns the old physical discrepancies in the critical-density test YC. It is a necessary cost estimate. It supplies neither a paid interpolation procedure nor an assertion of physical matching. The two extra issues are simultaneous complex variation in the two face coordinates and the removal of all independent frame and spectral costs on the right. The angular rate obtained below reaches every fixed rate below one for the positive profiles of V. A narrow analytic positive profile gives the rate indicated in HC2.

Use the one-room reflected right-angle geometry with the sole incident wave of coefficient one. Fix the envelope $O$, including the connected open test face $\Sigma$. Scale lengths by the seam radius $b$, so the radius is one, the wave number is $b$, and the incident field in these coordinates is $e^{ibz_{\rm phys}}$. Put
$$
 \rho e^{i\theta}=z_{\rm phys}+iy_{\rm phys},\qquad
 u=(\rho-1-x)/\sqrt2,\qquad a=(\rho-1+x)/\sqrt2.
$$
In a seam collar $\Sigma$ has $a=H(u,\theta)$, $u>0$. The wall of $A$ there is $u=B(a,\theta)$ where $B(a,\theta)=H(a,\theta)$ for $a>0$. Assume $H=O(u^3)$, and use the physical parameter $s=u$ or a fixed positive reading chart
$$
          (u,a)=(U(s,\theta),A_+(s,\theta)),\quad
          U-s=O(s^3),\qquad A_+=H(U,\theta).
$$
The real functions are smooth up to the rim. All derivatives of the signed $B$ at zero are prescribed by the positive arm. No continuation of $B$ on the buried part is assumed.

Let $Z$ be the actual total for $O$ on the exterior $E$. For the connected bounded room $Q$ with faces $I,\Sigma$ use any real pair $v=(v_1,v_2)$ of Dirichlet solutions of $(\Delta+b^2)v=0$ there. Do not impose a norm, a basis, a spectral gap or even a bound on the multiplicity. Let $p_Q,p_E$ be the normal derivatives of $v,(\Re Z,\Im Z)$ on $\Sigma$ in the same direction into $E$. Use
$$
          F(s,\theta)=\frac{p_Q-p_E}{2s}.                        \tag{HC.1}
$$
One may multiply by the same nonvanishing analytic scalar on the face, in particular $\sqrt{\rho}$, and by a fixed nonsingular real matrix as in the Y reading. For this option the scalar and its inverse have the same bounded analytic charts and finite Taylor estimates used below. Each endpoint under consideration has ordinary smooth fields up to the corner on the two sides and $p_Q-p_E$ flat there. These conditions hold for the all-order solutions of U and Y by their actual field expansions. They also hold at a genuine match by smoothness up to the complete wall of $A$.

Work on any compact smooth family of buried walls in the fixed-envelope setting. We specify the compactness meant here. Use smooth fixed graph charts with the same complete rim, common collars and smooth controlled identifications of rooms, compact in all smooth norms with limits in the same legal setting. In a single graph neighborhood write $h$ for the buried graph data, including $B$ on the negative arm. Use the norm
$$
                    L_m(h,\tilde h)=\|h-\tilde h\|_{C^m}
$$
over these real buried charts. The identifications can be chosen with difference of order $j$ controlled by $C_j L_{j+1}$. Near the rim use the actual quadrant chart in HC4. Elsewhere one extends the normal displacements by a smooth transverse cutoff, interpolating to this chart in the collar. Equivalently use these controlled identifications in defining the compact family. The estimates apply locally in any such graph neighborhood, with uniform constants on a finite cover. No uniformity across a collapsing passage, a change of envelope or a failure of the indicated compactness is claimed.

## HC2. Bounds on new readings and a test from the starting readings

On the fixed collar assume the two positive chart functions $U-s,A_+$ are holomorphic on
$$
             \Re s>D_*|s|^2,\qquad |\Im\theta|<c_*\Re s
$$
near $s=0$, of order $O(|s|^3)$ there. On slightly smaller regions assume the ordinary Taylor estimates to each finite order, allowing any finite number of differentiated estimates. More precisely, for real angles the remainders after degree $N$ in $s$ are $O_N(|s|^{N+1})$, also with any fixed number of real angular derivatives. On the complex region we use the resulting simultaneous Taylor estimates about $(0,\theta_{\rm real})$ in $s,\theta-\theta_{\rm real}$. They follow on smaller regions by Taylor expansion first in the imaginary angular increment when all the fixed angular derivatives are bounded there, as we require. More terms may be taken first for $s$ derivatives by Cauchy estimates on disks of radius $c|s|^2$. V gives these hypotheses for every fixed $c_*>0$ by its wider sector and angular width of order $\sqrt{|s|}$. Indeed, for any fixed angular derivative its growth on that wider sector at real angles is at most polynomial by Cauchy. Subtract a long Taylor polynomial and apply the two-constants estimate on fixed annular sectors using the real remainder, as in YC3. This gives arbitrary powers on a sector still wider than a half-plane. On the smaller angular regions the same follows by angular Taylor expansion. In this last step one can use the wider strip to bound the angular derivative of order $j$ by $C_j |s|^{2-j/2}$ before multiplying by the angular increment to power $j$. For the new terms of Y the fixed smaller positive rates with the Y19 finite weighted bounds give the indicated hypotheses. The theorem below uses only finitely many of the stated orders for each fixed estimate.

Fix
$$
              0<\lambda<\min(1,c_*).
$$
For all sufficiently large $D$ let $\mathcal D_D=\{\Re s>D|s|^2\}$. For the readings at distinct $0<R_j<1/(4D)$ set
$$
  x_j=1/R_j-D,\qquad
  B_{j-1}(w)=\prod_{i<j}\frac{w-x_i}{w+x_i},\qquad
  b_j(D)=|B_{j-1}(x_j)|,\qquad
  \|f\|_{\nu}^2=\sum_{n\in\mathbb Z} e^{2\nu|n|}|f_n|^2 .
$$
All angular norms use both components. The same $D$ works for every finite order below.

**New reading.** For any fixed integer $q\ge0$ there are a finite $m$ and $C$ independent of the list, of its length and of the choice of modes such that
$$
 \begin{split}
   \|F(R_j)\|_{\lambda R_j}
     &\le C R_j^q b_j(D)
       &&\text{if } F(R_i)=0\text{ for }i<j,\\
   \|\Delta F(R_j)\|_{\lambda R_j}
     &\le C R_j^q b_j(D)\, L_m(h,\tilde h)
       &&\text{if } \Delta F(R_i)=0\text{ for }i<j.              \tag{HC.2}
 \end{split}
$$
Here $\Delta$ denotes a difference of endpoints, with the same $Z$ in both tests. The earlier equalities are on entire angular curves. In particular the old residual canceled in an actual step is bounded by the second line using the entire *buried* step alone. No corresponding spectral correction term is charged. For a V member one may take any $\lambda<1$. For any $d<\lambda$ this controls the norm of Y at $\chi(R_j)=dR_j+\sigma(R_j)$ after taking the radii small enough, since $\sigma$ is flat. Thus the estimate controls the full angular data, including indices far above $1/R_j$.

**Cumulative test.** There are two Hilbert-space valued readings to form at each $R_i$ from the given data,
$$
        G^\pm_i= R_i^{-q-1}\,F(R_i,\theta\pm i\lambda R_i).
$$
The fixed Hilbert space is the pair of these outputs in angular $L^2$ with normalized arc measure. The angular shifts are computed by Fourier coefficients. Define
$$
 e_j(w)=\frac{\sqrt{2x_j}}{w+x_j}B_{j-1}(w),\qquad
 c_j(F)=\frac{G_j-\sum_{l<j} e_l(x_j)c_l(F)}{e_j(x_j)}.           \tag{HC.3}
$$
Both signs are kept together. For any $N$,
$$
 \left(\sum_{j=1}^N\|c_j(F)-c_j(\tilde F)\|^2\right)^{1/2}
                   \le C L_m(h,\tilde h).                         \tag{HC.4}
$$
In particular if the final wall solves the first $N$ readings, the left side uses only the *starting* readings, with all $c_j(\tilde F)=0$. This bounds below the displacement to any such wall in the family, with no assumption on intervening steps. A true completion must pay this bound for every list. For $\sum R_j=\infty$ the infinite square sum equals a full Hardy norm specified in HC7. The constants in the test need not be known sharply. One also has for any successive endpoints $F^i$ satisfying the first $i$ readings,
$$
 \left(\sum_{j=1}^{N}
       \frac{2x_j\,\|F^{j-1}(R_j)\|_{\lambda R_j}^2}
                 {R_j^{2q+2} b_j(D)^2}\right)^{1/2}
       \le C\left(1+\sum_{i=1}^{N-1}L_m(h^{i-1},h^i)\right).       \tag{HC.5}
$$
The estimates are conditional on the all-order physical endpoints. They do not model the pressure by independently assignable channels.

## HC3. No Dirichlet mode can be flat at the rim

Here is the local fact used to remove independent mode and frame costs. A nonzero real homogeneous Dirichlet Helmholtz field on $Q$, smooth through the corner in quadrant coordinates, cannot vanish to infinite order at a rim point. The same proof applies if the estimates of flatness are given directly on closed annuli.

Indeed near that point use a local lift $e^{b\tau}v$ to a harmonic function of four variables, the last variable $\tau$ being free. Use the physical parameters $X=u,Y=-a$ along the respective axes in the two-arm parametrization. Start with
$$
       u=X+B(-Y,\theta),\qquad a=-Y+H(X,\theta).
$$
Modify this chart only so that its transverse coordinate vectors on the faces are normal to the faces. At $Y=0$ the required derivative in $Y$ is
$$
         (H_X,-1,\rho^{-2}H_\theta)
$$
in coordinates $u,a,\theta$, instead of $(0,-1,0)$. At $X=0$ the required derivative in $X$ is
$$
         (1,-B'(-Y,\theta),-\rho^{-2}B_\theta(-Y,\theta))
$$
instead of $(1,0,0)$. In both formulas take $\rho$ on that face and the prime in the argument of $B$. Add $Y$ times the first difference supported by a smooth cutoff of $Y/X$, one near zero and zero past $1/3$. Similarly add $X$ times the second difference cut off in $X/Y$. Both additions have size $O((X+Y)^2)$, first derivatives $O(X+Y)$ and bounded second derivatives. Thus the resulting locally invertible chart is $C^{1,1}$, smooth away from the edge and unchanged on the faces. Include the coordinate $\tau$ without change.

Center the angular and last variables at the point. Write $y$ for the four local coordinates and $w$ for the lifted field. In the fixed quadrant cone $K$ this gives
$$
        \operatorname{div}(A\nabla w)=0,\qquad A(0)=1_{\rm mat}
$$
with $A$ symmetric, uniformly positive and Lipschitz. On the cone walls $A$ has no mixed terms with the coordinate normal by construction, and $w$ vanishes. Put $r=|y|$, $\nu=y/r$, $\mu=\nu\cdot A\nu$, $T=Ay/\mu$. Then $T\cdot\nu=r$, $T$ is tangent on the cone walls and
$$
             \mu=1+O(r),\quad |\nabla\mu|\le C,\qquad DT=1_{\rm mat}+O(r).
$$
With $S_r=K\cap\partial B_r$ set
$$
    D_0(r)=\int_{K\cap B_r}\nabla w\cdot A\nabla w,\qquad
    H_0(r)=\int_{S_r}\mu w^2,\qquad J=A\nabla w\cdot\nu .
$$
For a nontrivial field the first two quantities are positive for sufficiently small $r$. If either vanishes, the Dirichlet condition and the energy identity give a zero on an open set, hence everywhere by interior analyticity and connectedness. For almost every $r$,
$$
 \begin{split}
   D_0&=\int_{S_r} wJ,\\
   H_0'&=\frac{3}{r} H_0+2D_0+O(H_0),\\
   D_0'&=\frac{2}{r}D_0+2\int_{S_r}J^2/\mu+O(D_0).                \tag{HC.6}
 \end{split}
$$
For the second line differentiate the moving-sphere integral. Replace $\mu\partial_r w$ by $J-(A\nu-\mu\nu)\cdot\nabla w$. The last vector is tangential to the sphere, of size $O(r)$ with bounded tangential divergence, and integration by parts uses the zero face values. For the third line take the divergence of
$$
      (\nabla w\cdot A\nabla w) T-2(T\cdot\nabla w)A\nabla w .
$$
The Hessian terms cancel, leaving $2\nabla w\cdot A\nabla w+O(r)|\nabla w|^2$. The wall terms vanish by tangency and Dirichlet data. On the sphere $T\cdot\nabla w=r J/\mu$. These formulas are valid by the Lipschitz chart and smooth fields, or by deleting a shrinking collar of the edge with bounded gradients there.

It follows by Cauchy–Schwarz that $N=rD_0/H_0$ obeys $N'\ge-CN$. Thus $N$ is bounded toward zero. Integration of the second line of (HC.6) gives $H_0(r)\ge c r^{C'}$ for some finite $C'$, contradicting flatness. This proves the fact for each field, without a priori simplicity of any chamber eigenvalue.

## HC4. Uniform real estimates using only buried displacements

We record details of the compactness argument because an unspecified bounded choice of frame would miss a possible spectral amplification. For the chamber use the regular chart
$$
       u=U(X,\theta)+B(-Y,\theta),\qquad a=-Y+A_+(X,\theta).
$$
Use the analogous $+Y$ chart for the fixed exterior. One can use the identifications in HC1 for the rest of the chamber. In these charts **the full formal Taylor series of each chamber field at the rim is fixed**. On $Y=0$ both the Dirichlet data and the Taylor series of its normal derivative are fixed. The latter comes from the fixed exterior pressure by the all-order equality. They give the Taylor series of the first $Y$ derivative by the nonzero transverse factor. Repeated differentiation of the equation solves for every next $Y$ derivative, since the coefficient of $\partial_Y^2$ is bounded below, and the chart coefficients have fixed jets. This proves the assertion, even if no convergence of the resulting series is known.

We use the following real estimate. For solutions $w$ smooth on these closed quadrants, zero on the two faces, and $Lw=f$ with $L$ the pulled-back Helmholtz operator, bounds on $\|w\|_{H^1}$, the corner Taylor coefficients of $w$ and smooth bounds on $f$ give bounds on all real derivatives in a smaller collar. Each order uses finitely many data and the bounds are linear in these data. Only bounded geometry orders enter. In particular if $w$ is flat at the corner, no coefficient term is needed.

For clarity, one proof uses $r^2=X^2+Y^2$, $z=-\log r$ and $\phi=\arctan(Y/X)$. First the $H^1$ bounds of every fixed number of angular derivatives follow by the weak tangential difference quotient estimate with nested radial cutoffs. The periodic shifts preserve the Dirichlet faces. Testing the differentiated equation with the cutoff squared times the differentiated solution absorbs its gradient by ellipticity, using the already bounded $L^2$ norm of that derivative from the previous gradient. The commutators in divergence form involve only lower angular derivatives in $H^1$. These bounds give the unweighted $L^2(dz\,d\phi\,d\theta)$ bounds for the angular derivatives of $w$ and their first $z,\phi$ derivatives by the polar Jacobian and the Dirichlet inequality in $\phi$. The corresponding second $z,\phi$ derivative bounds follow on annuli by the two-dimensional elliptic estimate in $X,Y$ at scale $r$, integrating in $\theta$. In detail, on each annulus $r\asymp r_0$ regard the mixed derivatives with $\theta$ as forcing using the preceding estimates. In rescaled transverse variables the pure two-dimensional principal part differs from $\Delta$ by $O(r_0)$. With a cutoff inside a twice enlarged annulus, the $L^2$ Hessian estimate for $\Delta$ follows by odd reflection on the straight Dirichlet rays or by integration by parts. Absorb $O(r_0)$ times the second derivatives of the cutoff solution. Differentiation in $\theta$ uses the same argument inductively for transverse commutators. Summing in the bounded-overlap annuli gives the asserted bound.

Subtract the transverse Taylor polynomial through a large degree $M$ using a smooth radial cutoff. Every term vanishes on the two faces. For the resulting remainder $w_*$ the forcing vanishes to degree $M-2$ inclusive because of the equation. In a smaller collar it and its fixed scaled derivatives have size $O(r^{M-1})$, with bounds from the stated data. For nonintegral $\alpha>0$ the sine series in $0<\phi<\pi/2$ and Fourier transform in $z$ give
$$
  \|e^{\alpha z}W\|_{H^2_{z,\phi}}
     \le C_\alpha\|e^{\alpha z}(\partial_z^2+\partial_\phi^2)W\|_{L^2_{z,\phi}} .
$$
Indeed $(i\xi-\alpha)^2-4l^2$ has modulus bounded below by $c_\alpha(1+\xi^2+l^2)$ for $l\ge1$. Use this on a further cutoff of $w_*$, including angular derivatives. Initially the weighted norms exist for $\alpha<M+1$ by smoothness and Taylor vanishing, with no uniform constant assumed. The operator $r^2L$ is $\partial_z^2+\partial_\phi^2$ plus terms of order at most two in all variables with $O(r)$ coefficients and all fixed $z,\phi,\theta$ derivatives of those coefficients $O(r)$. Thus one obtains the weighted bounds starting from $\alpha=1/2$ in steps of one, using the preceding weight with two extra angular derivatives. At the cutoff one uses the unweighted bounds. Higher scaled derivatives on smaller annuli follow by differentiating in $z,\theta$ with nested cutoffs and using the equation to supply the remaining $\phi$ derivatives. Equivalently use the same two-dimensional estimates with tangential derivatives on each unit strip, inducting on derivative order and using extra angular derivatives for the mixed terms. Scaled Sobolev embedding and $\partial_{X,Y}$ losses of at most one inverse power per derivative give the stated real estimate by starting with $M$ sufficiently large.

It follows first that $\|v\|_{H^1(Q)}$ is uniformly bounded. Otherwise divide an unbounded sequence of individual components by their $L^2$ norms, which also diverge by the Dirichlet energy identity. On a smoothly convergent family this gives a subsequence converging strongly in $L^2$ on the fixed chart domain to a normalized nonzero Dirichlet eigenfunction. Its equation follows by weak convergence in $H^1$ and convergence of the coefficients. The normalized corner jets tend to zero and the estimates just proved give convergence in every fixed real corner order on a smaller collar by subsequences. This contradicts HC3. Consequently every real derivative of the original fields is bounded, using ordinary smooth boundary estimates away from the rim.

For two endpoints subtract after the prescribed identifications. The difference $w$ has zero Dirichlet values and zero full corner Taylor series. Its equation has forcing $(\tilde L-L)\tilde v$ up to an immaterial sign. This has every fixed smooth norm bounded by $C L_m$ for a sufficiently large finite $m$ by the preceding bounds. If $\|w\|_{L^2}\le C L_m$ were false for every $m,C$, take pairs for which $L_j/\|w\|_{L^2}\to0$ with $j\to\infty$ and $w\ne0$. Their normalized differences have bounded energy by testing the equation, and normalized forcing tending to zero at every fixed order. The argument for single fields now gives a nonzero flat Dirichlet eigenfunction on a limit room, again impossible. This also rules out distinct choices of fields for the same wall under the full seam constraints. Applying the real estimate once more yields, in the moving charts, for each fixed $l$ and some finite $m$,
$$
         \|\Delta v\|_{C^l}\le C_l L_m(h,\tilde h).                \tag{HC.7}
$$
Only smooth compactness and the seam constraints have been used, even if other chamber eigenvalues approach the prescribed frequency.

## HC5. A simultaneous complex tilt

The key analytic point is to keep a linear angular width while continuing the meridian to a tangent disk. A separate small strip at each real radius does not by itself give this conclusion.

Work in a small fixed box $0<X,Y<r_0$ with periodic $\theta$. Let $\epsilon=1$ in the exterior, $-1$ in the chamber. Choose $\lambda<\lambda_1<\min(1,c_*)$, and choose a smooth $\gamma$ supported on a compact subinterval of $(0,\infty)$, with $0\le\gamma(r)\le r$, $\gamma(r)=r$ near one and $\lambda_1\|\gamma'\|_\infty<1$. Multiplying $r$ by a cutoff varying sufficiently slowly in $\log r$ gives this choice. Let $\eta$ be a compactly supported smooth cutoff in $(0,\infty)$ equal to one near one, and let $\psi$ equal one near zero with support in $[0,1)$ on the nonnegative axis. Take these cutoffs between zero and one. Put
$$
 \delta=\kappa\sqrt t,\qquad
 f=\delta\,\eta(X/t)\psi(Y/(L\delta)),\qquad
 g=t\,\gamma(X/t)\psi(Y/(L\delta)),\qquad 0<t\ll1.
$$
First take $L$ large, then $\kappa$ small and finally $t$ small. Use two complex parameters,
$$
  z=X+\alpha f,\qquad \vartheta=\theta+\beta g,\qquad
  |\Im\alpha|<1,\quad |\Re\alpha|<c t/\delta,\quad
  |\Im\beta|<\lambda_1,\quad |\Re\beta|<c .
$$
The deformed physical chart is
$$
        u=U(z,\vartheta)+B(\epsilon Y,\theta),\qquad
        a=\epsilon Y+A_+(z,\vartheta),\qquad
        \theta_{\rm phys}=\vartheta.                             \tag{HC.8}
$$
In particular the $B$ term always uses real arguments. For real parameters this is a genuine change of coordinates on the same physical box, unchanged on the three edges $X=0,r_0$ and $Y=r_0$, and reparametrizing $Y=0$. For example the derivative on those real parameters differs by $O(c)$ from the base chart in fixed box norms of the first derivatives, and the face maps have the same images by monotonicity and periodicity. The small $c$ used here and below can be decreased. On the union of the two supports $X\asymp t$, $Y\le L\delta$, $\Re z\ge(1-Cc)X$, $|z|\le C(t+\delta)$ and $|\Im\vartheta|\le\lambda_1 X$. The positive arguments are thus in the stated analytic region with room by the choices of $c,\kappa$. Every required fixed derivative of the chart coefficients has at most polynomial growth in $1/t$.

Here is the energy calculation, including the limiting angular constant. Let
$$
   J_0=\begin{pmatrix}d&h&0\\0&1&0\\k&l&1\end{pmatrix},
 \qquad d=1+\alpha f_X,\quad h=\alpha f_Y,\quad
       k=\beta g_X,\quad l=\beta g_Y.
$$
The Jacobian of (HC.8) factors as $C J_0$ with
$$
                  C=\operatorname{diag}(1,\epsilon,1)+O_L(\delta)
$$
on the support, including all fixed choice constants in $O_L$. Indeed $J_0^{-1}$ is bounded, the first derivatives of the positive corrections there are $O(|z|^2)$ by the Taylor bounds, and the derivative of the real $B$ term, before multiplication by $J_0^{-1}$, is $O(Y^2)$. The cylindrical weak gradient matrix is $\operatorname{diag}(\rho,\rho,\rho^{-1})$, which there differs from identity by $O_L(\delta)$. The analytic determinant is taken with the orientation sign $\epsilon$. The principal matrix therefore differs from $d J_0^{-1}J_0^{-t}$ by $d J_0^{-1}O_L(\delta)J_0^{-t}$. In the weights $\operatorname{diag}(|d|,1,1)$ on the two sides this error is at most $C_L |d|\delta\le C_L'(\delta+\kappa^2)$. The real part of the mass is bounded by the same argument and bounded $\Re d$.

For purely imaginary parameters write $d=1+iA$, $h=iB_1$, $k=iK$, $l=iM$ with $A,B_1,K,M$ real. The Hermitian part of the complex symmetric principal model is its entrywise real part. With the preceding weights it has upper left block $\operatorname{diag}(1-B_1^2,1)$. Its last column is
$$
 \begin{pmatrix}
 -(1-B_1^2)KA/|d|-|d|B_1 M\\
 -B_1 K+AM\\
 1-M^2-(1-B_1^2)K^2/|d|^2
 \end{pmatrix}.
$$
Thus the last Schur complement is exactly
$$
                     1-K^2-\frac{|d|^2M^2}{1-B_1^2}.              \tag{HC.9}
$$
Here $|K|\le\lambda_1\|\gamma'\|_\infty<1$, $|B_1|\le C/L$ and $|d||M|\le C(1+t/\delta)/L$. This proves a uniform positive lower bound for $L$ large. To see its stability under the allowed real parts, the entries before taking the real part, in the original unweighted variables, are
$$
 \begin{pmatrix}
 (1+h^2)/d&-h&-(1+h^2)k/d+hl\\
 -h&d&hk-dl\\
 -(1+h^2)k/d+hl&hk-dl&(1+h^2)k^2/d-2hkl+d(1+l^2)
 \end{pmatrix}.
$$
The added parts of $d,k$ are $O(c)$, those of $h,l$ are $O(ct/\delta)$. Inserting them changes the matrix in the fixed weights for the imaginary parameters by $O(c)$ since $|d|t/\delta$ is bounded. The two sets of weights are comparable. Taking $c$ and then $\kappa$ sufficiently small gives coercivity with lower bound a constant times $\operatorname{diag}(|d|^{-2},1,1)$. Away from the support use the real chart. The bounded mass term is absorbed on zero-boundary tests by the one-dimensional $Y$ inequality after choosing the fixed box small.

Use the actual real field on the box as the $H^1$ lift of its boundary values. Solve the deformed equation with this lift on the zero-boundary space. The coefficient formulas are holomorphic in both parameters, with no conjugation of their arguments. Coercivity and the local inverse series give holomorphic solutions, bounded in $H^1$ by a polynomial in $1/t$. These are the actual coordinate changes for real parameters by uniqueness. Differences of the forms for two endpoints have bounds of the same kind times $L_m$ by the explicit charts. The lift difference has the bound (HC.7). The inverse identity therefore gives the same polynomial control for the solution difference with that factor.

Fixed local derivatives up to $Y=0$ near $(t,0,\theta)$ have polynomial bounds as well. One can work on nested half boxes of width comparable to $t$, away from $X=0$. Tangential difference quotients with cutoffs use the inverse coercivity constant and coefficient derivative bounds, all polynomial. Solve for the second $Y$ derivative using the nonzero $YY$ entry and then induct on the number of $Y$ derivatives. Scaled Sobolev embedding gives the pointwise bounds. The same estimates hold for the difference equation with the additional terms consisting of coefficient differences applied to the first solution. Evaluation and differentiation there are holomorphic by approximation by interior tests and these uniform estimates.

At $(t,0,\theta)$ the derivatives $f_Y,g_Y$ are zero. The physical conormal is $\epsilon$ times the $Y$ derivative of the lifted solution times the fixed analytic factor
$$
  \left(1+(A_{+,z}/U_z)^2+
     \rho^{-2}(A_{+,\vartheta}-A_{+,z} U_\vartheta/U_z)^2\right)^{1/2}
$$
at $(t+\alpha\delta,\theta+\beta t)$, using the branch near one. This follows first for real parameters from the zero trace. Consequently both pressure readings continue jointly on these parameter rectangles. They agree on overlaps by the identity theorem, since intersections contain real subrectangles, using local angular lifts and periodicity. Taking $t=\Re s$ and increasing $D$ now gives holomorphy for
$$
              s\in\mathcal D_D,\qquad |\Im\vartheta|\le\lambda\Re s.  \tag{HC.10}
$$
There is room in the angular bound. The argument supplies polynomial estimates with $1/t\le C|s|^{-2}$.

## HC6. Arbitrary powers on the joint region

The estimates needed in (HC.10) are, for every fixed $a\ge0$,
$$
      |F(s,\vartheta)|\le C_a |s|^a,\qquad
      |\Delta F(s,\vartheta)|\le C_a |s|^a L_m(h,\tilde h).        \tag{HC.11}
$$
We verify them because the imaginary angle shift depends on the radius and the buried coordinate in (HC.8) was deliberately left real. Let $W$ denote the actual field in the real chart. Use the total-degree $N$ Taylor polynomial $P_N(z,Y,l,\theta)$ in the first three arguments at zero of the formal composition
$$
 W_{\rm phys}\big(
      U(z,\theta+l)+B(\epsilon Y,\theta),\
      \epsilon Y+A_+(z,\theta+l),\ \theta+l\big).
$$
Here $W_{\rm phys}$ is the same field in physical cylindrical coordinates. Only its one-sided derivatives are used, which are determined by the smooth chart jets. Equivalently use any smooth extension for computing the finite jets. No Helmholtz extension or angular continuation of a smooth buried function is used. $P_N$ vanishes for $Y=0$ by the Dirichlet condition. In the box take the lift
$$
       W^{\rm app}= W+P_N(z,Y,\beta g,\theta)-P_N(X,Y,0,\theta).
$$
The boundary values are exact because outside the support the two polynomials cancel and at $Y=0$ both vanish. The deformed divergence-form residual of this lift is supported where $X\asymp t,\ Y\le L\delta$. It and the fixed local derivatives needed for the conormal estimate there are bounded by
$$
                        C_N t^{N/2-C_0},                          \tag{HC.12}
$$
with $C_0$ independent of $N$. The same holds for the difference of residuals with an extra factor $L_m$.

Here are details of the residual estimate. The real Taylor remainder $W-P_N(X,Y,0,\theta)$ has the prescribed finite derivative bounds by HC4. Each fixed differentiation or coefficient costs at most a fixed power of $1/t$. On the other polynomial use the ordinary chain rule treating $z,Y,\beta g$ as small variables of size at most $C\sqrt t$. The formal substitution of the full jets satisfies the transformed equation identically. Indeed the physical Helmholtz equation and its differentiated identities hold at the rim, and the divergence change of variables multiplies its residual by the oriented Jacobian. This is an algebraic identity also with the derivatives of $z$ and $\beta g$ treated as independent chain-rule entries. The dependence on the unshifted $\theta$ of $B(\epsilon Y,\theta)$ is retained in these identities. To check truncation one can multiply out the finite inverse Jacobian denominators first. A discarded term then costs at least $N+1$ small powers before differentiation, with only two derivatives in the strong equation plus the fixed local derivatives to be estimated. All retained coefficient Taylor remainders satisfy the same finite estimates by HC2 and the real smooth bounds. The derivatives of the cutoff entries, the finite determinant factors and their inverses cost polynomial powers independent of $N$ by HC5. This proves (HC.12). Taking differences uses the product rule, the real wall difference bounds and (HC.7). In fact the formal jets themselves on each side are fixed throughout the buried variations.

The exact solution minus the lift has zero boundary values. HC5 gives its conormal estimate $C_N t^{N/2-C_1}$ with a fixed $C_1$, using the residual and the local estimates there. For differences include the difference of operators acting on the first such error, which has the required global energy and fixed local derivative bounds with only polynomial losses. The real remainder in the lift obeys the same type of estimate. In taking $\epsilon\partial_Y$ at $Y=0$, the evaluated polynomials agree on the two sides. In fact $B'(0)=0$ and $f_Y=g_Y=0$ there. The resulting coefficients are precisely the joint Taylor coefficients of $\partial_a W_{\rm phys}$ on the positive face in its fixed chart. Agreement of these follows from the all-order equalities and the common nonzero normal factor. This cancellation applies separately at each endpoint. Since $t=\Re s\le |s|$ and the normalization adds at most one inverse power, taking $N$ sufficiently large proves (HC.11).

## HC7. Division and orthogonal costs

For both signs use the functions $s\mapsto F(s,\theta\pm i\lambda s)$ with real $\theta$. They are holomorphic throughout $\mathcal D_D$ by (HC.10). If a reading vanishes on a whole angular circle, it vanishes after the angular shift too by analytic identity. Apply the finite Blaschke division of YC4 to $s^{-q}$ times both functions with $w=1/s-D$. The bound (HC.11) persists under division by $B_{j-1}$ whenever the earlier zeros are present. This follows by mapping to the unit disk and taking circles approaching its boundary, with a finite number of factors. At $s=R_j$ the two shifted angular $L^2$ norms squared sum to
$$
         \sum_n (e^{2\lambda R_j n}+e^{-2\lambda R_j n})
                        |F_n(R_j)|^2 ,
$$
which dominates $\|F(R_j)\|_{\lambda R_j}^2$. Applying the argument also to differences proves (HC.2).

For the square sums set $s=(D+w)^{-1}$ and
$$
       G(w)=\left(s^{-q-1}F(s,\theta\pm i\lambda s)\right)_\pm .
$$
Choose $D$ slightly larger than needed in HC5 so that the imaginary boundary is inside the continuation except at infinity. With $a=q+2$, (HC.11) gives $\|G(w)\|\le C/|D+w|$ on $\Re w\ge0$ and the same bound for the difference times $L_m$. Use the boundary norm
$$
          \|G\|_{\mathcal H}^2=\frac1{2\pi}\int_\mathbb R
                                        \|G(iy)\|^2\,dy .
$$
Then $\|G\|_{\mathcal H}\le C$ and $\|\Delta G\|_{\mathcal H}\le C L_m$. On functions with this decay the scalar kernel $1/(w+x)$ reproduces evaluation at real $x>0$ by Cauchy's formula on right semicircles, and has squared norm $1/(2x)$. Multiplication by $B_i$ preserves the boundary norm. Hence the $e_j$ in (HC.3) are orthonormal. For $l<j$ cancel $B_{l-1}$ in their inner product and use the zero at $x_l$ of the remaining quotient for $e_j$. This reasoning applies to the Hilbert-valued functions by testing against fixed vectors.

Subtract successively the orthogonal projections onto $e_l$ times the output Hilbert space. After $j-1$ projections the residual has the first $j-1$ zeros, by induction. Dividing it by $B_{j-1}$ preserves its norm and the decay at infinity for the finite list. The kernel calculation for the next projection gives exactly $c_j$ of (HC.3), since $e_j(x_j)=B_{j-1}(x_j)/\sqrt{2x_j}$. The new residual also vanishes at $x_j$. Bessel's inequality gives (HC.4).

For completeness suppose $\sum R_j=\infty$. At a fixed $x>0$ the residual after $N$ projections is bounded by
$$
          |B_N(x)|\,\|G\|_{\mathcal H}/\sqrt{2x}
$$
by the same division and evaluation. This tends to zero since $x_j>3D$ and the sum of $1/x_j$ diverges. The boundary residuals converge in $L^2$ by orthogonality. Their holomorphic values agree with their Poisson integrals, as follows from Cauchy's formula and subtraction of the reflected kernel with pole in the opposite half-plane. Passage to the limit gives a holomorphic Poisson integral, by locally uniform convergence using Cauchy–Schwarz. It vanishes on the positive real axis, hence throughout the half-plane. The boundary limit is zero since the Poisson kernels are an approximate identity in $L^2$. Thus $\sum_j\|c_j(F)\|^2=\|G\|_{\mathcal H}^2$, also for differences.

Finally $c_j(F^{j-1})=G_j^{j-1}/e_j(x_j)$ by the previous zeros. Write this coefficient as $c_j(F^0)$ plus the sum of the difference coefficients for $i<j$. For each $i$ use (HC.4) on the tail $j>i$ and apply the triangle inequality in the square sum. This proves (HC.5).

## HC8. Scale and limitations

For $R_j=r_0/j$ the product in (HC.2) has size $\asymp_D\sqrt j\,4^{-j}$ as in YC4. For example a correction of an actual old Fourier coefficient $F_n(R_j)$ to zero, while preserving the older circles and all seam orders, requires
$$
       L_m(h,\tilde h)
         \ \ge\ c\,R_j^{-q}\,\frac{4^j}{\sqrt j}\,
                          e^{\lambda |n|R_j}|F_n(R_j)| .            \tag{HC.13}
$$
This includes the full angular exponential for each allowed $\lambda$. Conversely a single endpoint satisfying the old circles already has the smallness on the first line of (HC.2), with every fixed power. No contradiction follows by inserting an arbitrary unit change. The square-sum lower bound can be used before any new wall is chosen and retains earlier nonzero data by the triangular subtraction. Even its infinite form controls a necessary displacement and does not prove the existence of a smooth buried displacement attaining that cost.

The argument uses the exact exterior data for the specified plane throughout. The analytic cost inequalities themselves would also hold with a fixed smooth mixed illumination admitting the same seam equations. They do not separate the pure incident wave from such illuminations. Changing the positive graph between steps introduces additional terms and costs. The results here apply to fixed positive geometry and do not remove those terms from a Y construction which actually moves it. Uniformity of the real estimates across the degenerating sequence of U is also not asserted.
