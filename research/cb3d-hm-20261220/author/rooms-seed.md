# A finite hidden chamber with an exact two-dimensional return and a full pressure obstruction

This is an author construction for the specified $k=1,d=e_3,p=e^{iz}$ experiment. The exterior pressure cannot be realized on these bodies. They are **not** equal-data examples. The double eigenvalue and the pressure failures below occur on the same finite members. Two different pressure arguments are given. The second, in [rooms-arc.md](rooms-arc.md), rules out $Ta=\beta$ even with no budget and with the hidden wall left entirely free.

## 1. Analytic outer geometry

Use $X=(x,u)$, $u=(y,z)$, and the reflections $M$ in $x$, $J$ in $y$. Fix
\[
 \rho=9/10,\quad L=\pi\sqrt{5+\rho^{-2}},\qquad
 Y=\rho L/2,\quad Z_*=L/2,\quad D=8L/19,\quad
 A_*=35L/38,\quad h=3L/38 .
\]
Here $Z_*$ denotes a half-length, distinct from the physical total $Z$ of the filled obstacle. Take a sufficiently large **finite even** integer $m$. Put
\[
 s=(y/Y)^m+(z/Z_*)^m,\qquad v^m+s=1,\qquad v_o=1/4,\quad v_i=3/4.
\]
For real $v,u$ on this surface define
\[
 \begin{split}
 K(v)&=\exp[-m^3(v^2-v_o^2)^2],\\
 N(u)&=\frac{D^2(v_i-v_o)^2}{m^2 v_o^{2m-2}}\big[(s_y)^2+(s_z)^2\big],\\
 H_0(v,u)&=(1-K(v)+K(v)N(u))^{-1/2},\\
 W(v,u)&=1+e^{-m}(v^2-v_o^2)^2 (z/Z_*)e^{-v^2},\\
 P(v,u)&=D(v+v_o)(v+v_i)H_0(v,u)W(v,u).
 \end{split}                                                    \tag{S1}
\]
The initial boundary of $A$ is $(P(v,u),u)$. For $s<1$ take $t=(1-s)^{1/m}>0$ and put $g=P(t,u)$, $f=P(-t,u)$. The material is $f<x<g$. Section 3 will move only compact subsets of the positive inner graph $f$.

Both multipliers are positive, even in $v$ and real analytic on a neighborhood of the real surface. In fact the denominator can vanish only at $v=\pm v_o$ and $\nabla s=0$, which is impossible. For $|v|\le1/2$ at least one of $|y|/Y, |z|/Z_*$ raised to $m$ is at least $(1-2^{-m})/2$, so $|\nabla s|\ge c m$ even on axial ends. Uniformly there $N\ge1$ for large $m$. For $|v|>1/2$, $K\le e^{-c m^3}$. Hence $H_0\le1+o(1)$ uniformly, and $\inf H_0>0$ for each fixed $m$ (one can use $N\le C v_o^{2-2m}$). On every compact subset of
\[
                       D_* =(-Y,Y)\times(-Z_*,Z_*)
\]
one has $t\to1$, $g\to A_*$ and $f\to h$ with all fixed derivatives. Indeed $s$ and each fixed derivative tend to zero exponentially there, while the $e^{-c m^3}$ bound dominates all fixed derivatives of $K N$ when $t$ stays near 1. These statements include the center $u=0$.

We have $g-f=2DtH_0W>0$, $g+f=2D(t^2+3/16)H_0W>0$ and $g>0$. At $v=0$, $\partial_v P=D H_0W>0$. Thus the signed parametrization is a compact injective immersion of a smooth sphere, including the fold. The material is connected by vertical intervals and their continuous middle section. It is bounded, nonempty, open, and has this entire embedded one-sided smooth boundary. Its exterior is connected, since the upper and lower fiber regions can be followed to large $|x|$ and joined off the projection. Equivalently the embedded sphere separates its bounded and unbounded sides. The same holds for $B=MA$. These are $J$-invariant, so $B=MJA$.

The two seams in the plane $x=0$ are $s=1-v_o^m$ and $s=1-v_i^m$, respectively outer and inner. Each is a smooth simple oval, with disjoint positive-distance closures. Near the outer seam the outward-in-plane derivative of $f$ is
\[
 \frac{D(v_i-v_o)H_0W|\nabla s|}{m v_o^{m-1}}=1
\]
on the seam, exactly, and the inner seam is also transverse since the other root is simple and $\nabla s\ne0$. The materials overlap precisely over $v_o<t<v_i$, with $f<x<-f$ there. The bounded common fluid is $H=\{u\in I,\ -f<x<f\}$ with $I=\{s<1-v_i^m\}$ identified with its planar copy. All central gaps where $t<v_o$ instead run out to the unbounded fluid $E$. Indeed the center plane in that region goes to the outside of the footprint, and the two unbounded ends of each fiber also lead to infinity. This accounts for every common point in the two exteriors. A pair of positive radial graphs about one center could have no such $H$, since its common fluid is outside the larger radial function.

For $O=\mathbb R^3\setminus\bar E$, $Q=O\cap G_A$ the fibers of $Q$ are
\[
             -g<x<F,\qquad F=\begin{cases}
               f & t\ge v_o,\\ -f & 0<t<v_o .
             \end{cases}                                         \tag{S2}
\]
At $t=v_o$ this means the open interval up to $0$. The back graph $x=-g$ and the forward folded portion $x=-f,\ t<v_o$ form $\Sigma$, including their smooth joining fold. The negative chamber has upper graph $\min(F,0)$, the real wall $\Gamma_-$ at $x=f,\ v_o<t<v_i$, and aperture $I$ with outward normal $e_x$. The positive chamber lies between $I$, with outward normal $-e_x$, and the true wall $\Gamma_h$ at $x=f,\ t>v_i$. The normals from $Q_-$ across $\Sigma$ point into $E$, including $(-1,-\nabla g)/\sqrt{1+|\nabla g|^2}$ on the back. The corners of these auxiliary Lipschitz rooms are transverse. $I$ is a positive distance from $\Sigma$. $O$ has a reentrant edge at the outer seam and is only auxiliary. For every finite member the slope and separation statements are strict. No uniform clearance of the two seams as $m\to\infty$ is claimed.

On the whole overlap $0<-f\le (1+o(1))D/16$. This puts the part of the negative real wall and material in $|x|<D/8$. The same bound holds after the motions in §3, which are supported where $f>0$. The actual geometric quantities, with the modified $f$ as applicable, are
\[
 |I|\longrightarrow 4YZ_*,\qquad
 |H|=2\int_I f\longrightarrow8hYZ_*,\qquad
 |A\triangle B|=2\int_{s<1}(g-|f|)\longrightarrow8(A_*-h)YZ_*.
 \tag{S3}
\]
They follow directly by fibers and dominated convergence. In particular the height in the $x$ direction tends to $A_*>\pi$ and the radius about the $z$ axis is at least $A_*-o(1)$. The thin-slab assumptions of the aperture bounds in 60-MB2–3 do not hold. The orbit size is 2. Neither $N\ge2kR$ in R69 nor $kR\le j_{1,1}$ in the two-member small-radius test of R1421 holds here. For the latter, even the first angular Dirichlet mode in a unit disk gives $j_{1,1}< A_*$ by using the trial function $r(1-r)\cos\theta$ with Rayleigh quotient $15$. The bounded common fluid is retained irrespective of those tests.

## 2. The ambient box and the isolated cluster

In the limit the four domains $Q,Q_-,Q_+,H$ approach the boxes on $D_*$ with $x$ intervals
\[
                     (-A_*,h),\quad (-A_*,0),\quad (0,h),\quad (-h,h).
\]
Each compact interior set is eventually inside the corresponding domain, and each domain lies inside any fixed enlargement for large $m$. For the upper endpoint of $Q$ this follows from $f\le h+o(1)$ for $t\ge v_i$, negativity on the overlap, and $-f<0$ in the outer gap. For $O$ the limiting box is $(-A_*,A_*)\times D_*$ with the same properties. We use only fixed boxes as limits and take a finite member after all strict tests.

The first box has lengths $L,\rho L,L$. In the standard product sine basis its squared Dirichlet frequencies are
\[
             \frac{n_x^2+\rho^{-2} n_y^2+n_z^2}{5+\rho^{-2}},
             \qquad n_x,n_y,n_z\ge1 .
\]
The first is below $1$, the second and third equal $1$ at $211$ and $112$, and the next is $(2+4\rho^{-2})/(5+\rho^{-2})>1$. Both at $1$ are $J$-even. Write their real orthonormal functions as $\phi_1,\phi_2$. The negative box replaces $n_x^2$ by $(38/35)^2 n_x^2$ and has a simple first level below $1$ with the rest strictly above. The positive and hidden boxes have first levels strictly above $1$ already from their $x$ widths. The same separations persist on all sufficiently large tuned members, as proved next.

For any converging sequence of the above domains embed the inverse Dirichlet Laplacian, denoted $K_D$, in $L^2$ of a larger box by restriction of the input and zero extension of the output. These compact selfadjoint operators converge **in norm**. Indeed for bounded right sides converging weakly, the energy identity and Poincaré in the larger box uniformly bound the extensions in $H^1_0$. Every subsequential $L^2$ limit vanishes outside the limiting closed box and belongs to $H^1_0$ of its interior by the Lipschitz trace theorem. Testing on compact subsets identifies the unique limiting weak solution. This gives convergence on weakly converging right sides and hence norm convergence by contradiction and compactness of the limit. The argument also works after applying ambient diffeomorphisms converging smoothly to a fixed one, since the two domain-inclusion properties and the Lipschitz limiting boundary persist.

## 3. Three actual hidden controls put the whole cluster at 1

On the top face $x=h$ of the limiting box the two outward derivatives $q_i=\partial_x\phi_i$ are nonzero multiples, respectively, of
\[
       \cos(\pi y/(\rho L))\cos(\pi z/L),\qquad
       \cos(\pi y/(\rho L))\sin(2\pi z/L).
\]
Thus $(q_1^2,q_1q_2,q_2^2)$ evaluated at $(0,-L/4),(0,0),(0,L/4)$ form three independent rows, by the three distinct ratios. Take real nonnegative $J$-even smooth bumps $b_j$ of mass one on sufficiently small disjoint disks about these points, analytic inside each disk and flat on the edge. Their three corresponding integrated rows are independent by continuity. Fix the disks once and for all. Choose a smooth cutoff $\chi(x)$ equal to one near $h$ and supported in $(h/2,3h/2)$. The ambient diffeomorphisms
\[
     \Phi_\theta(x,u)=(x+\chi(x)\sum_{j=1}^3\theta_j b_j(u),u)
\]
are well defined for a small fixed parameter ball, on which the $x$ derivative exceeds $1/2$. On all sufficiently large members they move only $\Gamma_h$ and keep its height above $h/2$ on the supports, preserving $g-f>0$, the complete interface geometry elsewhere and all the needed signs. $B$ follows by reflection. In particular $O$, $Q_-$, $I$, $\beta$ and $T$ are fixed under these controls.

Let $\Pi_m(\theta)$ denote the rank-two spectral projection of $K_{\Phi_\theta Q_m}$ for the cluster near 1, where $Q_m$ is the unmodified room. Use subscript $\infty$ for the corresponding box. Take a circle of radius smaller than one third the distance from 1 to all other inverse eigenvalues including 0 of the box. It continues to enclose precisely two eigenvalues for small parameters and all large $m$, by the norm convergence just proved, continuity in the parameter and the resolvent integral on the circle. Convergence of the operators and projections to their box analogues is uniform on a sufficiently small closed parameter ball by the sequential compactness argument of §2. The two $\Pi_m(\theta)\phi_i$ remain a basis, and both are $J$-even. Real symmetry allows three coordinates for
\[
 {\cal F}_{m,ij}(\theta)=
       \langle (K_{\Phi_\theta Q_m}-1)\Pi_m(\theta)\phi_i,\,
                           \Pi_m(\theta)\phi_j\rangle .
\]
The matrices converge uniformly to the box matrices, are continuous and vanish exactly when both eigenvalues equal 1.

At the box center the differential, for a face velocity $b$, is
\[
                 D{\cal F}_{\infty,ij}(0)[b]=\int b\,q_i q_j .    \tag{S4}
\]
Here is a verification avoiding any differentiation of individual eigenvalues. For the Dirichlet inverse pulled back by a smooth parameter family the stiffness and mass forms vary differentiably by change of variables. For a fixed smooth ambient right side the pulled-back solution therefore varies differentiably in $H^1_0$. Its Eulerian derivative is harmonic with boundary value minus the velocity times the old solution's normal derivative, by differentiation in the interior and on the moving patch. This formula needs regularity only near the smooth moving patch, and also holds for right sides $\phi_i$ extended by zero, which are $H^1$ in the larger box and thus have differentiable pullback in $L^2$. The extension of the solution by zero has the asserted derivative in $L^2$ because its trace vanishes. Moreover the ambient inverse varies by $O(|\theta|)$ in operator norm. To see this for an arbitrary unit $L^2$ right side, test against the pulled-back $H^1_0$ functions. Their zero extensions vary by $O(|\theta|)$ in $L^2$ times their $H^1$ norm under composition with the diffeomorphism or its inverse, by integration along its paths. The resulting form bound and uniform coercivity give the asserted estimate also after pushing forward. Hence the projection changes by $O(|\theta|)$ through the resolvent formula. Since $(K-1)\phi_j=0$ initially, all terms coming from the moved basis are $O(|\theta|^2)$ in the matrix expansion. The first variation is the pairing with $\phi_j$ of the harmonic derivative with value $-b q_i$. Integrating $-\Delta\phi_j=\phi_j$ by parts twice gives (S4). The corresponding variation of the Dirichlet eigenvalue form has the opposite sign.

With $B_0=D{\cal F}_\infty(0)$ invertible, choose a sufficiently small radius $r$ that
\[
 \|\theta-B_0^{-1}{\cal F}_\infty(\theta)\|\le\|\theta\|/3
                    \quad(\|\theta\|\le r).
\]
Uniform convergence makes $\theta-B_0^{-1}{\cal F}_m(\theta)$ map that closed ball into itself. Brouwer's fixed point theorem gives a zero $\theta_m$, necessarily tending to zero by the same inequality. Use these $\theta_m$ henceforth. The complete Dirichlet spectrum of $Q$ now has **exactly** levels 2 and 3 equal to 1. For example for large $m$ the gaps to all other levels exceed half the smaller of the two limiting gaps in §2. The first-order matrix on the finite tuned member still has full rank on the three graph controls. Indeed choose the orthonormalized projected basis. These modes converge in $L^2$ by norm convergence, and in $C^1$ on closed interior portions of the moving graph after local flattening by smooth graph convergence and local elliptic estimates. Thus the velocity and pressure products in (S4) converge to those already used.

The unmodified analytic wall has no nonempty open patch tangent to a nontrivial rotation field about any affine line. Otherwise analyticity would propagate tangency to the entire wall, and the rotation flow would preserve the material. Its centered second-moment matrix would have a repeated eigenvalue. But these normalized matrices converge to that of the box with side lengths $A_*-h=(16/19)L,\rho L,L$, all distinct, by dominated convergence of the material indicators. The conclusion persists on the tuned wall. On the interior of a nonzero bump any patch of tangency would propagate throughout that disk by analytic continuation. At its edge the jets agree to all orders with the analytic unmodified wall, forcing the same tangency on an open patch there. The other open pieces are unmodified. This excludes continuous rotational patches, without asserting compatibility of every other possible local jet test.

By the gluing argument in [rooms-return.md](rooms-return.md), the complex fixed space of $C_+C_-$ is exactly the two-dimensional complexification of the room eigenspace via aperture inputs. For a real mode $\phi$ its input is $(\partial_x-i)\phi|_I$. The normal derivatives there are square integrable by smoothness across the inner rim. All these modes are $J$-even. The exact positive return is therefore realized for a whole plane of complex inputs, without prescribing which pressure it supplies.

The two **physical** total fields $U_A,U_B$ have four independent real quadratures on $H$ for all these members. Indeed a nonzero real combination of the phases of either cannot vanish on any own exterior open set, by interior continuation and the values $e^{iz}+O(|X|^{-1})$ at infinity. Any common real solution from the two spans on $H$ would vanish on the whole boundary of $H$, using the actual wall of each material on its half. It would be a Dirichlet mode there, but the first eigenvalue exceeds 1. This is the direct argument behind the relevant part of R1426 and does not require equality on $E$. The same argument gives independence on every nonempty open subregion of $H$. In particular the two actual hidden branches really differ. The two room modes and their reflected copies likewise have four independent restrictions on $H$ by the same nonresonance argument, but these are distinct from physical scattering solutions.

## 4. Separation of the entire resonant pressure under general near-box perturbations

Let $D_0\Subset D_*$ be any nonempty open disk, and $\Sigma_0$ the back patch $x=-g(u),u\in D_0$. For all the large tuned members there is a common $c>0$ with
\[
 \inf_{w\in\ker(-\Delta_Q^D-1)_{\mathbb C}}
        \|\partial_n Z-\partial_n w\|_{L^2(\Sigma_0)}\ \ge c .      \tag{S5}
\]
Here $n$ points from the room into $E$. In fact one may replace the kernel by the full complexification of the two-mode cluster, even if its two eigenvalues are detuned. This estimate holds for any sequence of the stated Lipschitz room and envelope type with the same interior inclusion and exterior containment limits for $Q,O$, connected exterior for $O$, and the same smooth convergence of their common back patch on a neighborhood of $\overline{D_0}$. No condition on complex continuation of that patch is needed.

For the exterior limit, $Z$ on compact pieces converges to the physical solution $Z_\infty$ for the box $(-A_*,A_*)\times D_*$. Here are details allowing the changing edge shapes. Put the materials strictly inside a fixed large ball $B_R$ with a fixed free annulus at its edge. Extend $Z$ by zero through $O$. Use the truncated variational problem in $B_R$ with zero interior material values, outgoing sphere Dirichlet-to-Neumann operator $\Lambda$ on $\partial B_R$ and fixed inhomogeneity $(\partial_r-\Lambda)p$. The form is the gradient term minus the mass term minus the pairing of $\Lambda$ with the trace. For spherical harmonic degree $\ell$, $\Lambda$ has eigenvalue $(h_\ell^{(1)})'(R)/h_\ell^{(1)}(R)$, imaginary part strictly positive by the Wronskian of the two real spherical Bessel solutions and real part nonpositive. For the latter, $|h_\ell^{(1)}(r)|^2$ is $r^{-2}$ times a polynomial in $r^{-2}$ with positive coefficients. To see this, $r h_\ell^{(1)}$ is a constant phase times $e^{ir}$ times a polynomial in $i/r$ with real coefficients, by the spherical recurrence. Its squared modulus $A$ solves $A'''+4V A'+2V'A=0$ for $V=1-\ell(\ell+1)/r^2$, by differentiation. Thus $A=\sum c_j r^{-2j}$ starts with $c_0=1$ and
\[
 c_{j+1}=\frac{2j+1}{2j+2}\big(\ell(\ell+1)-j(j+1)\big)c_j
                     \qquad(0\le j<\ell).
\]
This gives $|\operatorname{Re}\Lambda_\ell|\le(\ell+1)/R$ by logarithmic differentiation, and $\operatorname{Im}\Lambda_\ell=1/A(R)\le1$. In particular $\Lambda:H^{1/2}\to H^{-1/2}$ is bounded. Adding twice the mass makes the form coercive, and uniqueness follows from the imaginary part, then zero Cauchy data on the sphere.

If the extended $H^1$ norms were unbounded, normalize to unit norm. A weakly converging subsequence converges strongly in $L^2$, with zero values in the limiting box. The homogeneous limiting form holds by testing away from the closed box, allowing traces on the unchanged outer sphere. Such tests are dense among functions with zero interior values by the Lipschitz trace theorem, so the limit is zero. The real part of the form then forces the gradient norms to tend to zero too, a contradiction. The same compactness argument with the fixed data gives convergence to $Z_\infty$ in $L^2$ and weakly in $H^1$. Smooth graph convergence on the chosen patch gives convergence of the normal derivatives in $L^2(\Sigma_0)$ after parametrization by $u$, by local smooth Dirichlet estimates on slightly larger patches. For the room modes use the corresponding compactness in §3, passing to a convergent choice of basis if necessary.

Both limiting room pressures are independent on this back patch, by the same product formulas as in §3 or by Cauchy uniqueness. If the limiting exterior pressure were in their complex span, the corresponding box sine polynomial would have the same zero trace and normal derivative as $Z_\infty$ there. Extend the sine polynomial to an entire Helmholtz solution. Cauchy uniqueness and continuation in the connected exterior force equality there. Along the unbounded line $x=-A_*,y=0,z>Z_*$ the polynomial is zero, contrary to $Z_\infty=e^{iz}+O(|z|^{-1})$. Thus the limiting pressure has strictly positive distance from that finite span. The limiting pressure Gram matrix is positive definite, so convergence of the matrix and the data proves (S5). This is a full spectral projection test on the **actual physical pressure**, independent of quantitative estimates of the size of an internal source. It remains valid if the special complex arc in the next test is removed while keeping the box convergence assumptions.

For prescribed $k,d$ the same finite members are scaled and rotated by $k^{-1}P$, $P e_3=d$. The actual fields transform by $X\mapsto kP^\top X$, so the outgoing amplitude is multiplied by $k^{-1}$ and evaluated at $P^\top\omega$. Thus the exclusions apply to the original normalized family, without adding an incident component.
