# Full two-phase pressure steering on an exact resonant room

## DC1. The conclusion and the phases used for control

Work in the actual right-angle one-room mirror model at one, with fixed envelope $O$, actual incident wave $e^{iz}$ and its pressure pair $g$. All physical control takes place on a compact subset of the open buried side $I$ at positive distance from the edge. Suppose the **complete** Dirichlet eigenvalue one on $Q$ is double. Let $u=(u_1,u_2)$ be a real orthonormal basis, and let
$$
               P=\partial_\nu u|_I,\qquad B=\partial_\nu u|_\Sigma.
$$
These are actual Dirichlet mode pressures, not Robin pressures or exterior loads. Both normals are out of the room. On a patch in $I$ use a regular phase
$$
            P=p(\cos\theta,\sin\theta),\quad p>0,\quad
                        |\nabla_I\theta|>0 .
$$
The phase $\theta$ is local to this chapter. It is not a rim coordinate. Require one of the following, on a relatively compact smooth patch.

* A regular level has an embedded subarc on which some real $y$ of compact support satisfies
$$
           \int\big(|\partial_l y|^2-(1+\kappa_c^2/4)y^2\big)\,dl<0 .
                                                               \tag{DC.1}
$$
Here $l$ denotes arclength and $\kappa_c$ the ordinary space curvature. Length greater than $\pi$ suffices by the interval sine test and smoothing.
* There is a regular embedded **closed** level in the patch, with no length condition.

Use an open coordinate rectangle around the chosen arc, or a thin annulus foliated by the closed levels. Call this region $\mathcal P$. Shrink across levels to retain the strict condition. The regular phase of any other independent frame is a reparametrization on a small phase range, so the same level geometry works. Fix $0<\sigma<1/2$.

**Theorem DC.** Take any fixed target $Z_0\in L^2(\Sigma;\mathbb R^2)$ and any $\epsilon>0$. For every sufficiently small $\delta>0$ there is a physical room obtained by a real smooth graph motion supported in $\mathcal P$, with the **same** complete doublet at one and a real basis on it of pressure $B_\delta$ on $\Sigma$ such that
$$
     \|B_\delta-B-\delta Z_0\|_{L^2(\Sigma)}\le\epsilon\delta ,
     \qquad
     \|\mathrm{motion}\|_{C^m}\le C_m\delta^{1/2-\sigma}
                          \quad(m=0,1,\ldots).                    \tag{DC.2}
$$
Here the smallness threshold may depend on $Z_0,\epsilon,\sigma$ and the starting geometry. The same construction works with the indicated fixed loss of exponent for any prescribed finite list of norms, or with constants $C_m$ for all fixed orders as proved below. The basis need not remain orthonormal; its change relative to a smooth orthonormal frame is small. One can prescribe **exactly** the projected increment $\delta\Pi Z_0$ on any given finite-dimensional subspace, $\Pi$ its real orthogonal projection, still satisfying (DC.2). The statements hold from any initial real independent basis. No visibility or nondegeneracy of the first derivative of those observations is assumed.

In particular for the true full pressure experiment define
$$
             \Psi=\min_{D\in\mathbb R^{2\times2}}
                              \|BD-g\|_{L^2(\Sigma)}^2
$$
with pairs regarded as rows for the right matrix action. For $B$ with invertible $\int_\Sigma B^t g$ and positive $\Psi$, there are strict decrements of $\Psi$ by arbitrarily small motions preserving the **exact** full resonance. More precisely $\Psi_{\rm new}\le (1-\delta)\Psi$ for all sufficiently small $\delta>0$. This applies also after the update as long as $\Psi$ is positive and the update is small. No lower bound on a common allowed fraction over a trajectory is asserted. In particular the theorem is not obtained by imposing a small residual bound as an input.

The key additional steps relative to a negative second variation of one loss are cancellation of an entire unwanted distributed charge **before** observation, realization of a positive cone dense in the full trace space and a finite-dimensional restoration. A growing frequency parameter below makes the first-order response at the remote face negligible. Smoothness allows a slower-than-any-power choice by a diagonal argument. We will specify the parameters explicitly.

## DC2. A real linear transfer of boundary pairs

Use column notation for vectors in the quarter turn $J(x_1,x_2)=(-x_2,x_1)$. For a smooth pair $f$ supported in $\mathcal P$ let $w=w(f)$ be the two real solutions, orthogonal in volume to the two modes, with boundary values $f$ on $I$ and zero on $\Sigma$, and
$$
          (-\Delta-1)w_j=\sum_i u_i A_{ij}(f),\qquad
                      A_{ij}(f)=\int_I P_i f_j .                  \tag{DC.3}
$$
Indeed a lifting supported near this patch exists; Green's identity gives precisely these coefficients and the remaining zero-Dirichlet equation is inverted on the orthogonal complement. Write
$$
  \mathcal T(f)=\big(\mathrm{sym}\,A(f),\partial_\nu w(f)|_\Sigma\big)
         \in\mathcal Y=\mathrm{Sym}_2(\mathbb R)
                               \oplus L^2(\Sigma;\mathbb R^2),
              \qquad \Lambda f=\partial_\nu w(f)|_I .
$$
Here $\mathrm{sym}\,A=(A+A^t)/2$. The scalar map acts separately on each coordinate. The comparison energy (HW.1) and symmetry hold with $\Lambda$ real and $L=\Lambda$, by Green's identity and orthogonality. The projected real inverse replaces the dissipative inverse in HW.

We give some regularity details for the transfers below. For the Dirichlet zero-boundary resolvent of $-\Delta-1$ on the orthogonal complement, $L^2$ volume inputs projected to this complement give $H^2$ outputs with a uniform bound at the fixed domain. Interior and smooth-face estimates apply. Near the edge take signed distance coordinates to the two sides and arclength of the nearest edge point. The symmetric weak gradient matrix $A_*$ is identity at the edge. Add to each coordinate $x_k$, $k\ne i$, near side $x_i=0$ the correction
$$
       -x_i\zeta(x_i/x_{3-i})\,
       (A_*)_{ik}(x|_{x_i=0})/(A_*)_{ii}(x|_{x_i=0}),\quad i=1,2,
$$
where $\zeta$ is one near zero and supported on $(-1/3,1/3)$. The collars do not overlap. The quotient is smooth and $O(x_{3-i})$, so first derivatives of the correction are $O(x_{3-i})$ on the collar and second derivatives bounded. The extension by zero is $C^{1,1}$ at the edge. This near-identity change preserves the sides, eliminating the mixed normal terms by conjugation with its derivative on that side. Reflect the solution and right side oddly across both planes, the density evenly and the matrix by reflecting both indices. It remains Lipschitz because of the zero mixed terms. Testing with the doubly odd part gives the equation across the planes. Interior difference quotients yield $H^2$, preserved back in the original coordinates. This also applies to the modes and locally to the exterior $Z$; all normal derivatives measured on $\Sigma$ are in $L^2$. We will use the same estimates after smooth variations supported far from the edge. On the patch smooth estimates hold to any fixed order for homogeneous solutions, and for (DC.3) with smooth lifted data. In particular $\mathcal T$ is continuous in the $C^2$ norm on that fixed compact support.

## DC3. Spectral chart and its true quadratic transfer

For real outward normal height $h$ supported in $\mathcal P$ use a smooth tubular extension with fixed transverse cutoff, moving by identity plus that extension. For small $C^1$ norm this is a diffeomorphism supported off $\Sigma$ and the edge, inside the original opposite material, with the reflected motion on the second obstacle. The envelope, incident field, wall joins and all topology are preserved. On pullback the Dirichlet forms and mass depend analytically on $h$ in a $C^1$ ball, using the Jacobian and inverse metric. Integrate the resolvent on a small circle enclosing just one double eigenvalue. The initial resolvent is bounded from $H^{-1}$ to $H^1_0$ there by spectral expansion, hence the projection after pullback is analytic by the inverse series. Project $u$ and mass-orthonormalize by the positive inverse square root, then rotate analytically so the Eulerian basis derivative is orthogonal in volume to both initial modes. Indeed its initial matrix of inner products is skew by normalization and zero boundary values, so the exponential of the negative of this linear matrix implements the choice. Use $S$ for the energy matrix in this frame minus identity. Thus $S=0$ preserves the whole doublet and excludes any added modes at one for small changes.

Write $\mathcal F(h,D)$ for $(S,B(h)(1+D))$ where $B(h)$ is the $\Sigma$ conormal in this frame and $D$ is a real two by two matrix near zero. The output is analytic into $\mathcal Y$. For example one may work with $C^3$ norm on the heights: the pulled strong equation is bounded from the zero-Dirichlet $H^2$ space to $L^2$ and the circle inverse acts in these spaces by DC2, so the resolvent series also gives $H^2$ analyticity. The fixed charts at $\Sigma$ give the trace. All fixed-order Taylor remainders are controlled by the corresponding powers of the parameter norm. For differentiations at smooth supported heights, local smooth regularity on the moving patch also follows by the same form inversion and the usual nested local estimates.

For a straight normal variation with scalar velocity $h$, the Eulerian derivative has trace $-hP$ on $I$, zero on $\Sigma$, and equation with source $u S'$. Differentiating at fixed points gives this equation from $(-\Delta-1)u(h)=u(h)S(h)$. The wall value follows by differentiating the moving zero and the derivative is orthogonal as above. Thus $u'=w(-hP)$, $S'=A(-hP)$ and
$$
       \mathcal F'(0)[h,D]=\mathcal T(-hP)+(0,BD).              \tag{DC.4}
$$
Here $P$ denotes the **pair** and $h$ is scalar. The first matrix component is onto $\mathrm{Sym}_2$: if a quadratic form vanishes on $P$ everywhere in the patch, it vanishes on an interval of directions. Fix three restoring speeds with invertible matrix derivative. Their use by the implicit function theorem exactly restores $S=0$ at cost $O(\|S\|)$ in each fixed order for nearby parameters.

At second order the Dirichlet value of $u''$ on $I$ is
$$
       -2h\partial_\nu u'-h^2\partial_{\nu\nu}u
                =2h\Lambda(hP)+H h^2 P,\qquad H=\mathrm{div}_I\nu,
$$
by the equation on the zero face. Its source is $u S''+2u'S'$. Orthogonality of $u'$ gives $S''=A(2h\Lambda(hP)+Hh^2P)$ by (DC.3). Consequently for $D=0$
$$
 \tfrac12\mathcal F''[h,h]
  =\mathcal T(G(h))+(0,B D_2(h))+\mathcal R(h),
 \quad G(h)= h\Lambda(hP)+\tfrac H2 h^2P,
 \quad \|\mathcal R(h)\|\le C\|u'\|_2\|S'\|.                    \tag{DC.5}
$$
Here $D_2(h)_{ij}=\frac12\int_Q u_i u_j''$ and its size is bounded by $C\|h\|_{C^3}^2$. The error bound uses the zero-Dirichlet reduced inverse on the orthogonal source $u'S'$ and its conormal estimate from DC2. The formulas do not require a smooth continuation of the eigenfunctions to the interior of the moving material. The Eulerian equations hold by differentiation on interior subsets, with derivatives given by subtracting transport from the fixed-domain pullbacks, smooth on the support and $H^2$ near the fixed corner.

## DC4. Oscillatory transfer and its two types of charges

The calculations of HW1–HW4 up to (HW.8) apply to the real reduced operator of DC2. We include those calculations below. To justify the change of inverse, take a wave packet with boundary value $\chi e^{iN\phi}$ supported on a regular phase patch. The coefficients $A$ in (DC.3) are smaller than every fixed inverse power by integration by parts tangentially. The approximate solution (HW.4) with the normal cutoff has the same property for its mass pairings against the two fixed smooth modes. Indeed tangential differentiation of the amplitudes produces fixed polynomials in $Nr$ times exponential decay in $Nr$, uniformly integrable. The remainder has zero boundary and its forcing has the bounds of HW2 plus the superalgebraically small terms of (DC.3). Its component in the kernel is the negative projection of the approximate solution. The reduced global estimates of DC2 and higher local estimates give the asserted expansion and remainders to arbitrary fixed order, including the conormal on the patch. On $\Sigma$ the approximate wave is zero near the entire face. Hence $\mathcal T$ on such boundary data, as well as $\Lambda$ on a separated patch, is smaller than **every fixed inverse power** in its indicated norm. The conclusions allow an additional fixed smooth phase of modulus one in the amplitude and differentiation in a fixed smooth phase parameter, by using additional orders. A finite cover and partition give the same expansion on an annulus with single-valued complex exponential and local lifts of the phase. The local construction of the coefficients commutes with patching by uniqueness of the polynomial transport problems, or can be used directly with the globally defined phase differential.

For a real carrier
$$
              h_N=\chi\cos(N\phi+\psi)/p
$$
with smooth compactly supported real $\chi$ and nonstationary $\phi$, $\mathcal T(-h_N P)$ is therefore superalgebraically small. The boundary expression $G(h_N)$ has an expansion on the patch in integer powers from $N^1$ down, with a smooth nonoscillatory part $m_N$ and oscillatory terms at twice the frequency. At any prescribed finite order this means a finite sum of smooth amplitudes times powers of $N$, with or without the exponential and its conjugate, and remainder $O(N^{-k})$ in $C^2$ for any prescribed $k$ by going far enough. This follows directly by taking the normal derivative in (HW.4) and multiplying by $h_N$. Thus in $\mathcal T(G(h_N))$ the oscillatory part is negligible to arbitrary order.

Decompose $m_N$ along $P$ and $JP$. Its component parallel to $P$ is removed by a **real first-order increment** via (DC.4). The remaining component is $(JP/p^2)\,m_N\cdot JP$. Its scalar charge is determined in each order by testing against any smooth $a$:
$$
  \int_I a\, JP\cdot m_N
             \ \sim\int_I h_N\,a JP\cdot\Lambda(h_N P).          \tag{DC.6}
$$
Here $\sim$ denotes agreement of the expansions; the curvature term is parallel and the twice-frequency terms integrate to negligible errors. The cancellation is made before pressure observation, so does not require any estimate on the cost of approximating a prescribed first-order output.

Take $\Phi_N=\phi+\psi/N$ in the calculation (HW.7), denoting a carrier phase here, not the Robin loss. It gives the following two types.

1. With $\psi=0$ all transverse coefficients in (DC.6) above order $N^{-1}$ vanish and the $N^{-1}$ charge $q_1$ has
$$
     4\int_I a q_1
       =\int_I\frac{\chi^2}{|\nabla\phi|}\,(e_2\theta)(e_2 a),
                       \qquad e_2\perp\nabla\phi,\ |e_2|=1 .      \tag{DC.7}
$$
2. Let $\phi=\theta$, write $e_1=\nabla\theta/g_0$, $g_0=|\nabla\theta|$, let $T$ be the unit tangent to the levels and $w$ the mixed curvature of HW in this frame. On an open rectangle take a smooth $\psi$ solving
$$
                              T\psi=w .                         \tag{DC.8}
$$
This is just integration along the arcs. On a closed-level annulus write $L(\theta)$ for level length, choose an integer $m$ and put
$$
     b(\theta)=\left(2\pi m-\int_{\{\theta\}}w\,dl\right)/L(\theta),
                      \qquad T\psi=w+b(\theta).
$$
Then $e^{i\psi}$ is smooth single-valued by integration starting at a smooth transverse section. For the following cancellation on the annulus take $\chi=g_0\,\xi(\theta)$, where $\xi$ is a smooth interval cutoff. On the open rectangle $\chi$ is arbitrary.

We compute (DC.6) through order $N^{-3}$ in case 2. In particular we must eliminate the whole order $N^{-2}$ charge for **arbitrary** $a$. The principal second variation from (HW.8) starts at zero. At $\Phi_N$ the perpendicular unit vector is
$$
       T_N=T-N^{-1} (T\psi)e_1/g_0+O(N^{-2}).
$$
Thus the first variation of (HW.8) in that small phase change contributes $-\chi^2(T\psi)(T a)/g_0$ to the integrand at order $N^{-2}$ in four times (DC.6). For $E_0=\frac12\int v\chi^2$ the first variation in direction $a$ is $-\int\chi^2 w(T a)/g_0$ by the variation of the unit tangent. The derivative of this in direction $\theta$ gives $+\int\chi^2 w(T a)/g_0$ since the gradient scales and the frame is unchanged. Their sum vanishes by (DC.8), or in the annular case by integration of
$$
                    -b(\theta)\xi(\theta)^2 (T a)\,d\theta\,dl
$$
over the closed curves. Thus the scalar charge begins at order $N^{-3}$. This cancellation for every $a$ is stronger than testing only functions of $\theta$. Denote the coefficient at that order by $q_3$.

To identify its pairing when $a=A(\theta)$, the first term in (HW.7) gives at order $N^{-3}$ the integral of $\chi^2 A'(T\psi)^2/g_0$. The second gives the integral of $-2\chi^2 A'w(T\psi)/g_0$: the Hessian on two directions parallel to $\nabla\theta$ stays zero at $\phi=\theta$, and at $\Phi_N$ each direction has perpendicular component $-(T\psi)/N$ times its scalar derivative in $\theta$. Explicitly for a gradient phase with length $g$, Hessian directions $v_1,v_2$ denoting variations of that phase, the cross entries multiplying $(e_1v_1)(e_2v_2)+(e_2v_1)(e_1v_2)$ in $D^2 E_0$ are $\chi^2 w/g^2$, and the parallel-parallel entry is zero by homogeneity. The fourth-variation term of $E_{-1}$ vanishes since it is affine under these parallel variations. From (HW.2), with $y=\chi/g_0$, the remaining term $D^2 E_1[\theta,a]$ is
$$
       \int A'(\theta)d\theta\int_{\{\theta\}}
         \big(|\partial_l y|^2+(w^2-\kappa_c^2/4-1)y^2\big)\,dl .
$$
Indeed replacing the central phase by $B_0(\theta)$ with $B_0'>0$ leaves its levels and frame unchanged and multiplies the integrand in the $\theta$ integral for $E_1$ by $1/B_0'$; take the two derivatives at identity. Combining and using $dS=d\theta\,dl/g_0$ gives
$$
  4\int_I a q_3
     =\int A'(\theta)d\theta\int_{\{\theta\}}\!
       \left(|\partial_l y|^2+
               ((T\psi-w)^2-\kappa_c^2/4-1)y^2\right)\,dl .       \tag{DC.9}
$$
The mixed curvature has been canceled on the arc, with a controlled winding error on a loop. On a closed level of length $L$ choose $m$ nearest to $\int w\,dl/(2\pi)$ on that level. Then $|b|\le\pi/L$. The unit tangent of a closed space curve has mean zero in arclength, so by periodic Fourier expansion $\int\kappa_c^2\,dl\ge 4\pi^2/L$. For $y$ constant along the level this leaves a strictly negative bracket for nonzero $y$, due to the last unit term. The same $m$ works with a strict negative integral on nearby levels by continuity. On arcs (DC.1) supplies the analogous sign for $y$ supported in the arc. Consequently if $A'>0$ on a subinterval, support the cutoff there to achieve strict negativity in (DC.9).

## DC5. Density of the cone of distributed second-order responses

Consider in $\mathcal Y$ the sum of the entire linear range (DC.4) with the finite nonnegative combinations of vectors
$$
           \mathcal T\big((JP/p^2)\,q_k\big),\qquad k=1,3          \tag{DC.10}
$$
for the respective types. Its closure is the entire Hilbert space. We give the separation proof, including the issue of merely $L^2$ pressure tests on the **whole** open face.

Suppose $(M,\ell)$ pairs nonnegatively with this cone, using the Frobenius pairing with a real symmetric $M$ and the real Hilbert pairing on pairs. It annihilates the linear range. The matrix directions imply $\int_\Sigma B_i\ell_j=0$ for every $i,j$. Let $Y_j$ denote the transposed Dirichlet solution with trace $\ell_j$ on $\Sigma$, zero on $I$, orthogonal to the modes. More precisely, with $R$ the zero-boundary reduced inverse on volume sources, defined to be zero on the eigenspace, define by Riesz
$$
                 (Y_j,f)=-\int_\Sigma \ell_j\,\partial_\nu R f .
$$
It belongs to $L^2(Q)$ by DC2. Consequently for every $\psi\in H^2\cap H^1_0(Q)$
$$
                  (Y_j,(-\Delta-1)\psi)
                         =-\int_\Sigma \ell_j\,\partial_\nu\psi  \tag{DC.11}
$$
since removal of the modal projection does not change the pairing. These solutions are homogeneous in the interior and smooth up to the control patch, with zero trace there. Indeed approximate $\ell_j$ in $L^2$ by smooth compactly supported data orthogonal to $B_i$, maintaining the constraints with two fixed tests. The two $B_i$ are independent on every open piece by Cauchy uniqueness. Solve with smooth lifted data and the reduced inverse, giving exactly (DC.11). The solutions converge in volume by the transposed estimate and in any fixed smooth order on smaller buried patches by local homogeneous estimates. In particular Green's identity, first for these smooth data and then by this convergence, gives
$$
             \int_\Sigma\ell\cdot\partial_\nu w(f)
                            =\int_I f\cdot\partial_\nu Y .
$$
In fact $\int Y_j(-\Delta-1)w_j=0$ by volume orthogonality and the only boundary terms are the two displayed pairings with opposite signs.

The dual pair therefore acts on $\mathcal T(f)$ by pairing $f$ with
$$
                        Q_*=P M+\partial_\nu Y
$$
on the patch. It vanishes on $-hP$, so $Q_*=a JP$ there for a real smooth $a$. By (DC.7) we must have $(v\theta)(v a)\ge0$ for every unit tangent $v$ on this patch: choose a phase whose gradient is perpendicular to $v$ at the point and use a localized $\chi$. Thus $da$ is a nonnegative multiple of $d\theta$, by allowing the component tangent to the level to vary with transverse component fixed. The connected levels imply $a=A(\theta)$ with $A'\ge0$. Equation (DC.9) excludes strict positivity anywhere by the choice of the patch. It follows $a$ is constant. This means that $Y+u M$ agrees in Cauchy data with $a Ju$ on an open patch, where $Ju$ means the quarter turn of the two entries. By zero extension and continuation these two solutions agree throughout $Q$. Orthogonality to the modes gives $Y=0$, then (DC.11) gives $\ell=0$ by arbitrary normal tests supported in the open face. Also $M$ is symmetric whereas a quarter turn is skew, so $M=0$ by independence. This proves the cone assertion by real separation.

## DC6. Physical realization of the cone

Here we keep the entire response in the strong $L^2$ norm. Fix a finite sum from the cone. It can also range over the convex hull of finitely many such sums. Write its linear part as $\mathcal T(-h_0 P)+(0,B D_0)$ and its other terms with nonnegative coefficients $\lambda_i$, types $k_i=1$ or $3$, and carriers from DC4. The choice can be made continuously in the convex weights by just taking the union of lists and combining the linear parts. Take
$$
           H_N=\sum_i \sqrt{\lambda_i}\,N_i^{k_i/2} h_{N_i}^{(i)},
                 \qquad N_i=c_i N .
$$
Choose distinct positive integers $c_i$ successively so large that the phases $c_i\phi_i\pm c_j\phi_j$ have gradient bounded away from zero on overlapping supports, by the individual lower and upper bounds. Thus the off-diagonal products in (DC.5) are all negligible after $\mathcal T$: expand the normal derivatives to sufficiently high order and use the transfer estimate of DC4 for the resulting nonstationary amplitudes, including remainders controlled in $C^2$. The same argument applies to twice-frequency terms. It follows that
$$
  \mathcal T(G(H_N))=
    \mathcal T(k_N P)+
       \sum_i\lambda_i\,\mathcal T((JP/p^2)q_{k_i}^{(i)})+O(1/N). \tag{DC.12}
$$
Here $k_N$ is the scalar projection coefficient of the retained nonoscillatory part on $P$. Retain through order zero after the powers $N_i^{k_i}$ are included. By DC4 no higher transverse terms survive. This is a finite polynomial expression in powers of $N$ with smooth compactly supported coefficients. The errors in (DC.12) and the arbitrary inverse-power smallness of $\mathcal T(-H_N P)$ are uniform on the convex hull. The first frame derivatives have volume norms bounded by a fixed polynomial in $N$, by the lifting estimate. Consequently $\mathcal R(H_N)$ in (DC.5) is negligible to arbitrary order.

Use the actual parameters
$$
   h=\sqrt\delta H_N+\delta(h_0+k_N),
                \qquad D=\delta\big(D_0-D_2(H_N)\big).
$$
Thus (DC.4) removes exactly the parallel part in (DC.12), and the frame part of (DC.5) is canceled. In the expansion of $\mathcal F(h,D)-\mathcal F(0,0)$ all higher remainders and mixed terms not yet counted are bounded by $C\delta^{3/2} (1+N)^C$ for parameters inside the fixed chart, by the analytic Taylor estimates of DC3. All parameter norms of each fixed order are bounded by $C_r\sqrt\delta (1+N)^{C_r}$, since the list is fixed.

Choose integers $N=N(\delta)$ tending to infinity with $\log N=o(|\log\delta|)$ and $\|\mathcal T(-H_N P)\|=o(\sqrt\delta)$ uniformly in the weights. For example for each integer $m\ge2$ the latter norm is $\le C_m N^{-2m}$, so using $N=\lceil\delta^{-1/m}\rceil$ makes it at most $\delta$ for sufficiently small $\delta$ depending on $m$. Pass successively through $m=2,3,\ldots$ at strictly decreasing positive thresholds tending to zero. Thus the output increment divided by $\delta$ converges in norm, with error tending to zero uniformly, to the prescribed sum in the sense of approximation by that sum for each choice of weights. Every fixed motion norm is $O_r(\delta^{1/2-\sigma})$ for the same choice, with a single sufficiently small chart threshold and order-dependent constants. For each fixed $\delta$ all the parameter choices are continuous in the weights, including at zero weights.

For the exact projection addendum, let $L$ be the given finite-dimensional observation space and take a small nondegenerate simplex about $\Pi Z_0$ in $L$. Use targets $(0,Z_i)$ in $\mathcal Y$ with $Z_i=Z_0-\Pi Z_0+$ the respective vertex. Take the size sufficiently small compared with $\epsilon$. Approximate the targets by cone sums within $\eta$ by DC5, where $\eta>0$ can be arbitrarily small for this fixed simplex. Apply the preceding construction to their convex hull. Its matrix component is $O(\eta\delta)+o(\delta)$, so DC3 restores it **exactly** with a change in the pressure of at most $C\eta\delta+o(\delta)$ by the fixed restoring map. The constant here is local to the base derivative and restoring speeds, independent of how the cone sums were chosen. The restoration depends continuously on the weights. At sufficiently small $\delta$ the projected increment divided by $\delta$ therefore differs from the point of the simplex with those weights by at most $(1+C)\eta+o(1)$. Taking this less than the inradius about $\Pi Z_0$, the image contains $\Pi Z_0$. Indeed on a closed ball about that point in the simplex the map sending $x$ to $\Pi Z_0+x-$ the projected output is a self-map and has a fixed point by Brouwer. The resulting full error is below $\epsilon$ after division by $\delta$. When $L=0$ use the single center and just restore the matrix. This proves (DC.2) with all levels of the Dirichlet operator accounted for. For a different initial basis postmultiply by its fixed invertible matrix; the proof works with the transformed observations, or one applies the simplex argument after postmultiplication in the full pressure space.

## DC7. The full physical objective and the missing uniformity

The least-squares matrix for $\Psi$ is unique since the two conormals are independent. It is invertible under the stated projection test. Use the corresponding initial basis, so its pressure is $B_*$ and $\|B_*-g\|=\sqrt\Psi$. Apply (DC.2) with $Z_0=g-B_*$ and error allowance $\sqrt\Psi/4$. The residual norm using this updated basis is at most $(1-3\delta/4)\sqrt\Psi$; reoptimizing cannot increase it. Squaring gives the claimed decrease for small $\delta$. The chosen regularity, level test and invertibility persist under sufficiently small motions in fixed finite orders by strictness and smooth dependence on the patch. For a closed regular level use a small tubular annulus and the implicit function theorem for the nearby loop. Thus the argument applies again when the new residual is nonzero. Neither full pressure fit nor the spectrum uses a second incident wave.

Zero of $\Psi$ gives two real Dirichlet modes with the exact same-direction real conormals of the actual exterior total $Z$. Glue their complex combination on $Q$ to $Z$ on $E$. Both value traces are zero; Green's formula on the open interface has no residual by the same-direction conormals. The result is locally finite energy up to the complete wall by trace gluing on the Lipschitz pieces, with zero physical trace there. Interior tests avoid the boundary seam. The scattered part remains outgoing and the incident coefficient remains one, giving $U_A$ by uniqueness. Reflection preserves the prescribed incidence and $Z$ is even by the symmetric exterior, so the two full complex far fields agree. Conversely at equal far fields Rellich and continuation in $E$ identify both actual totals there with $Z$ by the two zero faces and uniqueness. Restriction on the room then supplies the two modes and $\Psi=0$. For any fixed impedance of the model the imaginary part estimate after subtracting the chosen modes also gives $\sqrt\Phi\le C\sqrt\Psi$, without any monotonicity assertion about $\Phi$ along these pressure steps.

The estimate is infinitesimal in the target size on the **same** resonant member. It controls the full complement of the prescribed finite observations to arbitrary relative precision for that target. It does not promise a uniform threshold on the unit sphere of this infinite-dimensional space. In particular the cone approximation constants can grow without bound with changing targets. It has not been shown that consecutive choices pay enough total decrease to reach zero with a smooth limiting wall.
