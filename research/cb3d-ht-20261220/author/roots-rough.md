# Does one prescribed unit plane determine every legal three-dimensional Dirichlet material?

## A physical sequence with a transverse half-turn seam, two even chamber modes, and strictly positive far error tending to zero

This is an author construction for the three-dimensional CB problem. Fix the frequency and direction in advance. Normalize to frequency one and incident plane $p(X)=e^{iz}$ of coefficient **one**. The half-turn is $T_0(x,y,z)=(-x,-y,z)$. All fields denoted by $U_A$ are the genuine exterior sound-soft solutions for their own complete walls, with three-dimensional outgoing scattered wave. The convention at infinity is $e^{ir}F_A(\omega)/(4\pi r)$.

**The construction is not a counterexample.** The odd far component is strictly nonzero for every selected finite design. The shapes become increasingly fine and there is no fixed compact class. The point is to test a proposed physical obstruction using actual scattering, including on rough stars where a phase limit in the radial parametrization may be misleading. This file is self-contained up to standard elementary spectral, Sobolev and exterior Dirichlet facts. No verification was submitted by the author.

## 1. Statement

Fix $c=2$ and $\alpha=1$ for definiteness. There is a sequence $R\to\infty$ of real analytic, strictly star-shaped legal materials $A_R$ and their half-turns $B_R=T_0 A_R$. The radial functions can be chosen as restrictions of polynomials to $S^2$. Write $Q_R=B_R\setminus\overline A_R$, $E_R=\mathbb R^3\setminus\overline{A_R\cup B_R}$ and $\Sigma_R=\partial B_R\cap G_{A_R}$, and let $a_R,b_R$ be the radii of $A_R,B_R$.

1. Both walls lie in $R-C<|X|<R+C$ with $C$ fixed. They are even in $y$, meet at just one circle $x=0,\ r=r_R$ and have orthogonal transverse intersection there. The chambers $Q_R$ and $T_0 Q_R$ are connected with $Q_R$ on $x>0$. Both own exteriors and the common exterior are connected. The complete walls and materials are connected and smooth. In every finite $L^p(S^2)$,
\[
      a_R-R\longrightarrow -c-\alpha\operatorname{sign}(\omega_x),
    \qquad b_R-R\longrightarrow -c+\alpha\operatorname{sign}(\omega_x).
                                                                    \tag{R1}
\]
In particular
\[
                |A_R\triangle B_R|/R^2\longrightarrow8\pi\alpha .
\]
These profiles give **different** limiting reflected phases on the illuminated hemisphere, since $\exp(2i\omega_z(a_R-R))$ and its half-turn limit differ almost everywhere there. No uniform positive lower bound on the true radial normal component is imposed.

2. The full real Dirichlet multiplicity of eigenvalue $1$ on the actual chamber $Q_R$ is **exactly two**, and both modes are even in $y$. All other Dirichlet eigenvalues are a fixed positive distance from $1$. This is on the very geometry used for the two scattering problems.

3. With no scaling of either field or error, these actual solutions and their FF4 satisfy
\[
 \begin{split}
       &0<\|(I-T_0)F_{A_R}/2\|_{L^2(S^2)}\longrightarrow0,\\
       &0<\|U_{A_R}\|_{L^2(\Sigma_R)}\longrightarrow0,\qquad
                          \|U_{A_R}\|_{H^1(Q_R)}\longrightarrow0 .  \tag{R2}
 \end{split}
\]
The $L^2$ norm on the open face is in **physical surface area**, without division by its area. The analogous conclusions hold after half-turn. The far fields are each within $o(1)$ in absolute $L^2$ norm of that of the radius-$R$ sphere.

Thus weak convergence of radial phase alone, even strong convergence in every finite $L^p$, cannot by itself determine the actual far-field change for arbitrary strictly star-shaped sequences. The construction exploits narrow angular cells while keeping the nonsymmetric volume large. A single additional macroscopic lobe in the shadow supplies both even spectral modes. The near-zero true chamber field is a warning about the difference between spectral capacity and excitation. No nonzero normalized chamber pressure match is claimed.

## 2. A small physical cap in the shadow of a large sphere

Here and below $d=e_z$. Denote the true sphere total by $U^0_R$ and put $q^0_R(\omega)=\partial_r U^0_R(R\omega)$. We need the following consequence of the single incident wave.

**Cap assertion.** Given any fixed positive lengths $C_1,C_2$, one can choose $n_R$ in the $xz$ plane with $(n_R)_y=0$, $(n_R)_x,(n_R)_z\ge c_*>0$ and
\[
     \|U^0_R\|_{C^1(\{R\le |X|\le R+C_1,\ 
                       |\widehat X-n_R|\le C_2/R\})}=o(1).       \tag{R3}
\]
The same assertion holds at $T_0n_R$. The angle is allowed to vary in a fixed closed subinterval of the open quadrant. The norm uses physical derivatives.

### 2.1. The exact pressure mass and its illuminated part

Let $j_\ell,y_\ell,h_\ell=j_\ell+i y_\ell$ denote the spherical functions at frequency one. We record an elementary identity
\[
  H_\ell(r)=r^2|h_\ell(r)|^2=
       \sum_{k=0}^{\ell}\frac{\binom{2k}k}{4^k}
          \prod_{j=1}^k\frac{\ell(\ell+1)-j(j-1)}{r^2}.           \tag{R4}
\]
Indeed $w=r h_\ell$ satisfies $w''+Qw=0$ with $Q=1-\ell(\ell+1)/r^2$, so $H'''+4QH'+2Q'H=0$. The elementary outgoing solution is
\[
     w=(-i)^{\ell+1} e^{ir}
         \sum_{j=0}^{\ell}\frac{(\ell+j)!}{j!(\ell-j)!}
                                             (i/(2r))^j ,
\]
by direct substitution. Hence $H$ is an even polynomial in $1/r$ with constant coefficient one. The third-order equation gives the successive ratios in (R4).

Expanding the unit plane into its Legendre series and imposing the sphere Dirichlet condition gives
\[
 q^0_R(\omega)= -\frac{i}{R^2}
     \sum_{\ell\ge0}\frac{(2\ell+1)i^\ell}{h_\ell(R)}
                                           P_\ell(d\cdot\omega).
\]
This follows from $j_\ell y_\ell'-j_\ell' y_\ell=1/R^2$ at $R$. Consequently
\[
   \|q^0_R\|_{L^2(S^2)}^2
           =\frac{4\pi}{R^2}\sum_{\ell\ge0}
                        \frac{2\ell+1}{H_\ell(R)}
                   \longrightarrow \frac{8\pi}{3}.              \tag{R5}
\]
To verify the limit, when $\ell/R\to s<1$ the series (R4) tends to $(1-s^2)^{-1/2}$ by the binomial series and geometric domination. For $s>1$ it tends to infinity by the first arbitrarily many terms. On a bounded interval of degrees divided by $R$, $1/H_\ell\le1$ gives the Riemann-sum limit by bounded convergence of the corresponding step functions. For $\ell>4R$, the last term gives
$H_\ell(R)^{1/2}\ge(2\ell-1)!!/R^\ell\ge(\ell/(eR))^\ell$.
The tail is exponentially small. Thus the integral is $4\pi\int_0^1 2s\sqrt{1-s^2}\,ds$.

The corresponding weak limit of the demodulated pressure on $d\cdot\omega<0$ is $2i d\cdot\omega$. We give the interior test proving it. The zero extension of the total to the ball has Helmholtz source $q^0_R\,dS$, by integration by parts. Since the outgoing Green kernel $G(X)=e^{i|X|}/(4\pi|X|)$ solves $(\Delta+1)G=-\delta_0$, one has
\[
         e^{id\cdot X}
             =\int_{|Y|=R}G(X-Y)q^0_R(\widehat Y)\,dS_Y
                                         \quad(|X|<R).
\]
Test by $R^{-3} b(X/R)e^{-id\cdot X}$ with $b\in C_c^\infty(B_1)$. The resulting identity is
\[
  \int b=\int_{S^2}q^0_R(\omega)e^{-iR d\cdot\omega}
                   \left[\frac i2\int_0^\infty b(\omega+t d)\,dt
                                            +O(R^{-1})\right]d\omega .
\]
For the bracket put $X=R\omega+Rt\theta$ in the kernel. It becomes
\[
 \frac R{4\pi}\int t\,dt\int_{S^2}
          b(\omega+t\theta)e^{iRt(1-d\cdot\theta)}d\theta .
\]
Here $t$ ranges over a compact positive interval. The latitude average of the smooth amplitude is smooth up to the poles by Taylor expansion and transverse angular averaging. Two integrations by parts in $d\cdot\theta$ give the stated first endpoint and $O(1/R)$ remainder. The first term at the opposite endpoint has phase $2Rt$ and tends rapidly to zero by integration in $t$.

The forward integral of $b$ vanishes on $d\cdot\omega>0$. On $d\cdot\omega<0$ it can be any compactly supported smooth function $\varphi$ there. Prescribe it by projection onto $d^\perp$ and a smooth longitudinal bump of integral one inside each chord. Then $\int b=\int_{d\cdot\omega<0}(-d\cdot\omega)\varphi(\omega)\,d\omega$. This gives the weak limit on that open hemisphere. Its squared norm already equals $8\pi/3$. By (R5), every weakly convergent subsequence therefore has zero limit on the other hemisphere and strong convergence on the whole sphere. Thus
\[
           q^0_R-
                2i(d\cdot\omega)\mathbf1_{d\cdot\omega<0}
                                  e^{iR d\cdot\omega}
                              \longrightarrow0\quad\text{in }L^2. \tag{R6}
\]

### 2.2. Propagation through a fixed exterior depth

For $0\le t\le C_1+2$ the sphere field has degree-$\ell$ projection equal to the corresponding projection of $q^0_R$ times $R S_{\ell,R}(t)/(R+t)$, where
\[
 S''+\left(1-\frac{\ell(\ell+1)}{(R+t)^2}\right)S=0,
                       \qquad S(0)=0,\quad S'(0)=1 .
\]
For $0\le\ell\le4R$ these multipliers and each fixed number of $t$ derivatives converge uniformly to the corresponding derivatives of
\[
            \sum_{j\ge0}\frac{(-1)^j(1-\xi)^j t^{2j+1}}{(2j+1)!},
               \qquad \xi=\ell(\ell+1)/R^2.
\]
Indeed the coefficients differ by $O(1/R)$ in each fixed derivative from their frozen values, and the elementary ODE integral equations give the estimates on the bounded time interval. The limiting functions are uniformly approximable by polynomials in $\xi$ with smooth $t$-dependent coefficients. For $\ell>4R$ the multipliers and fixed derivatives are bounded by $C(1+\ell/R)^C e^{C(1+\ell/R)}$, by writing the equation for $((1+\ell/R)S,S')$ and applying the elementary growth estimate. The tail of $q^0_R$ proved in (R5) dominates this, even after multiplication by any fixed power of $\ell/R$.

It follows that $U^0_R((R+t)\omega)$ and its fixed $t$ derivatives have angular $L^2$ norm $o(1)$ on any compact part of the open shadow $d\cdot\omega>0$, uniformly for these $t$. Here is the localization argument. Let $\mathcal P=-\Delta_{S^2}/R^2$. Approximate a given multiplier by a polynomial in $\mathcal P$ on $\ell\le4R$ to fixed tolerance, with its high degree input tail negligible as above. By (R6) replace $q^0_R$ on those degrees by $f(\omega)e^{iR d\cdot\omega}$, where $f$ is smooth, supported in the open illuminated hemisphere, and approximates $2i(d\cdot\omega)\mathbf1_{d\cdot\omega<0}$ in mass. The error is bounded by the low-range multiplier norm times the approximation error and $o(1)$. For this fixed $f$ the degrees above $4R$ after any fixed polynomial in $\mathcal P$ also tend to zero. Indeed for every fixed integer $k$,
\[
       \|\mathcal P^k(f e^{iR d\cdot\omega})\|_2
          \longrightarrow
           \||\nabla_{S^2}(d\cdot\omega)|^{2k} f\|_2\le\|f\|_2 .
\]
Use a higher power $k$ to estimate each fixed lower power on $\xi>16$, then let $k$ increase after taking the upper limit in $R$. The unrestricted polynomial is a differential operator and vanishes on the shadow for this input. The tolerance and the approximation error for $f$ can be made arbitrarily small. This proves the localization.

Each fixed product of angular rotation generators divided individually by $R$ is bounded in global angular mass on the sphere fields and their fixed $t$ derivatives, by the degree estimates. Such products are also $o(1)$ on compact shadow patches. Insert a smooth shadow cutoff in their squared norms and integrate the generators by parts onto the other factor. Cauchy–Schwarz uses the localized undifferentiated estimate just proved and the bounded higher derivative estimates. In physical coordinates ordinary derivatives are combinations of these scaled rotations and $\partial_t$ with uniformly bounded coefficients. Thus on a fixed compact angular shadow band and $0\le t\le C_1+2$, the integrals of squares of all physical derivatives through order four are $o(R^2)$.

Average over possible cap centers in a slightly smaller positive-area subband with $d\cdot n$ bounded away from both zero and one. The set of centers whose cap of angular radius $(C_2+2)/R$ contains any given direction has area $O(R^{-2})$. Hence there is a cap with the indicated integrals $o(1)$. A uniform smooth coordinate chart of fixed physical size on that cap and the interval in $t$, followed by the ordinary Sobolev embedding, gives (R3), including the sphere boundary. Rotation about $d$ places the center in the positive $xz$ quadrant. The sphere solution is invariant under every such rotation. This proves the cap assertion.

## 3. A uniform shell response for the smooth comparison bodies

We first use a smooth comparison body whose whole wall has radius $a(\omega)$ in $[R,R+C]$ with $\widehat X\cdot\nu\ge c_0>0$ uniformly. These two bounds apply to the comparison only. If an outgoing solution $w$ has smooth Dirichlet value $g$ there, we claim
\[
      \|\partial_\nu w\|_{L^2(\partial A)}+\|F_w\|_{L^2(S^2)}
       +\|w\|_{H^1(\{a(\omega)<r<R+C+1\})}
                              \le C'\|g\|_{H^1(\partial A)} .     \tag{R7}
\]
All constants here are independent of the large radius. No growth of the bound with $R$ is available to spend in (R3).

For the first term use
\[
 Mw=X\cdot\nabla w+(1-ir)w,\qquad
 J=2\Re(\overline{Mw}\nabla w)+X(|w|^2-|\nabla w|^2).
\]
Differentiation gives $\operatorname{div} J=|\partial_r w-iw|^2+|\nabla_{\tan S_r}w|^2$. Its outer flux tends to zero by outgoing expansion. Thus the integral of $J\cdot\nu$ over the inner body with outward normal is nonpositive. The integrand there is
\[
  (X\cdot\nu)\big(|\partial_\nu w|^2+|g|^2-|\nabla_{\tan}g|^2\big)
      +2\Re\left(\overline{X_{\tan}\cdot\nabla_{\tan}g+(1-ir)g}
                                              \,\partial_\nu w\right).
\]
Since $X\cdot\nu\ge c_0 R$, Cauchy–Schwarz yields the asserted derivative estimate. The imaginary flux identity gives
$\|F_w\|_2^2/(16\pi^2)=\Im\int_{\partial A}\bar g\,\partial_\nu w$,
which gives the second term.

To avoid losing a factor of $R$ on the fixed shell, put $u=r w$. It satisfies $u_{rr}+r^{-2}\Delta_\omega u+u=0$. On a sphere cut by the wall define
\[
 E(t)=\int_{\{a(\omega)<t\}}
          \big(|u_r|^2+|u|^2-t^{-2}|\nabla_\omega u|^2\big)\,d\omega
                                                        \quad(r=t).
\]
In the variables $dr\,d\omega$ the vector with this radial integrand as its radial component and with angular component $2r^{-2}\Re(\overline{u_r}\nabla_\omega u)$ has divergence $2r^{-3}|\nabla_\omega u|^2\ge0$. Integrate above $t$ out to infinity. The outer energy tends to $2\|F_w\|_2^2/(16\pi^2)$. On the part of the graph with $a>t$ the absolute wall flux is bounded by
\[
 C\int_{S^2}
       (|u_r|^2+|u|^2+r^{-2}|\nabla_\omega u|^2)(a(\omega),\omega)
                                                        \,d\omega
                 \le C'\|g\|_{H^1(\partial A)}^2 ,
\]
because $|\nabla_\omega a|\le C R$ and the physical normal derivative has the bound just proved. It follows that $E(t)\le C\|g\|_{H^1}^2$ for almost every $t$ in the shell. This argument can use regular values of $a$ or radial cutoff approximation.

Let $S=R+C+1$, $p_1(r)=r-R+1$. Test the equation of $u$ on the shell by $p_1\bar u$ and take real parts. Adding $\int_R^S p_1(t)E(t)\,dt$ to the resulting energy identity gives
\[
   2\int_{a<r<S}p_1 |u_r|^2\,dr\,d\omega
      \le C\|g\|_{H^1}^2+
              p_1(S)\Re\int_{S^2}\overline{u(S)}u_r(S)\,d\omega
                  -\tfrac12\|u(S)\|_2^2 .
\]
Indeed the cross term from $p_1'=1$ is the radial difference of the squared endpoint values divided by two. The lower-end contribution and the lower conormal term are bounded by the same graph estimate. The outer mixed term is nonpositive because on the free full sphere every outgoing mode has radial multiplier $r h_\ell(r)$ of nonincreasing modulus by (R4). This bounds the radial energy. Radial integration from $u(a)=a g$ bounds $\int|u|^2$. The tested equation alone now bounds $\int r^{-2}|\nabla_\omega u|^2$ as well. Converting to physical measure proves (R7).

## 4. A lobe with a robust two-dimensional even eigenspace

### 4.1. The half-ball and the four independent controls

Use coordinates $(v_1,v_2,w)$ with the desired reflection $v_2\mapsto-v_2$. Let $b$ be the first positive zero of the spherical Bessel function $j_3$. The half-ball
\[
                 D_*=\{|v|^2+w^2<b^2,\quad w>0\}
\]
has an isolated Dirichlet level $1$ of real multiplicity three. In fact odd reflection in the flat plane identifies the modes with the odd-in-$w$ modes on the ball. The degree-three first radial level has angular factors, in unit directions $(\xi,\upsilon,\eta)$,
\[
        Y_0=\eta(5\eta^2-3),\qquad
        Y_c=\eta(\xi^2-\upsilon^2),\qquad
        Y_s=2\eta\xi\upsilon .
\]
The first two are even in $v_2$, the last odd. There are no other modes at this level. The first radial levels increase strictly with degree by the one-dimensional centrifugal term. For the second radial levels it suffices to check degree one, since degree zero has no mode odd in $w$. The second zero $b_2$ of $j_1$ is in $(2\pi,5\pi/2)$ by $\tan r=r$. At it the recurrences give $j_3(b_2)=-5j_0(b_2)/b_2<0$, so $b<b_2$. The higher levels in degree at least one are then strictly above one, by the radial variational principle. The normal radial derivatives on the spherical part are nonzero scalar multiples of these three harmonics, by simplicity of the radial ODE zeros.

Change the upper height $\sqrt{b^2-|v|^2}$ by $\sum_{i=1}^4 t_i V_i(v)$ with real smooth even-in-$v_2$ profiles supported on a fixed open annulus $b/3<|v|<2b/3$. Denote the perturbed half-ball by $D_t$. The bottom and rim are fixed. Choose the profiles as follows. The four products
\[
                     Y_0^2,\quad Y_0Y_c,\quad Y_c^2,\quad Y_s^2
\]
are independent on that annulus. After division by $\eta^2$, put $q=\xi^2+\upsilon^2$ and let $\psi$ be the planar angle. The products become $(2-5q)^2$, $(2-5q)q\cos(2\psi)$, $q^2\cos^2(2\psi)$ and $q^2\sin^2(2\psi)$. The angular orders four and two force the last two coefficients equal and the mixed coefficient zero in any zero combination. The remaining radial polynomials are independent. Take $V_i$ to be these products pulled back to the height graph and multiplied by a single smooth radial nonnegative cutoff positive on a smaller open annulus. A vertical displacement $V_i$ has normal component $\eta V_i$ and the surface element is $dv/\eta$. Hence the four Hadamard rows against these profiles form an invertible Gram matrix up to nonzero row factors.

Here are details for the spectral use of the rows. Choose an interval about one separated from the rest of the half-ball spectrum. In each parity take the spectral projections of the fixed normalized half-ball modes extended by zero to a common box, and orthonormalize by the inverse positive square root of their Gram matrix. For small $t$ these are frames of the full clusters. Compress the energy form in these frames and subtract the identity, getting a real symmetric two-by-two even matrix and a scalar odd entry. Use the two diagonal and one off-diagonal even entries and the scalar odd entry as a four-vector $\mathcal M(t)$.

The map is continuously differentiable near zero. Indeed transport the height deformations by a smooth diffeomorphism supported near the spherical annulus, leaving a neighborhood of the rim fixed. The mass and energy forms on the fixed domain vary smoothly as bounded forms in the energy space. The shifted mass resolvent is compact and its contour projection varies differentiably by the inverse identity. In the ambient frame the transported fixed test vectors are differentiable in $L^2$ by the chain rule for zero-extended $H^1$ functions, first by approximation by smooth functions. The Gram matrix is invertible near zero. At the common scalar eigenvalue the derivatives of the frame cancel with the mass variation. The derivative of the compressed matrix is the derivative of the pulled-back energy minus the mass on the original orthonormal modes. For a deformation vector $Z$ and modes $u,v$ this derivative is
\[
  \int_{D_*}\Big[
          (\operatorname{div}Z)(\nabla u\cdot\nabla v-uv)
        - \nabla u\cdot (DZ+DZ^{\mathsf t})\nabla v
       \Big]
              =-\int_{\partial D_*} (Z\cdot\nu)\partial_\nu u\,\partial_\nu v .
\]
The equality follows by integrating the divergence of
$Z(\nabla u\cdot\nabla v-uv)-(Z\cdot\nabla u)\nabla v-(Z\cdot\nabla v)\nabla u$.
The supported deformation avoids all corners. Thus the preceding Gram calculation proves $D\mathcal M(0)$ invertible.

Choose a sufficiently small **fixed** $\gamma>0$. The target $m_*=(0,0,0,\gamma)$ has a simple preimage near zero by the inverse function theorem. Choose a closed small parameter ball $\mathcal P$ about this preimage on which the cluster remains isolated and the frames valid, with nonzero degree at $m_*$ and a positive boundary distance from it. The interval separating the cluster from all other levels can be kept fixed. All uses of degree below only require a uniform error smaller than that positive boundary distance. Thus we can arrange the two even levels to be exactly at one while moving the odd mode to $1+\gamma$.

### 4.2. Smooth height, genuine plane patch, and placement

For sufficiently small fixed $\eta_0>0$ replace the upper height of $D_t$ by a smooth height $h_t(v)$ of compact support in $|v|<b$. It equals $b$ on $|v|\le\eta_0$, and away from $|v|<2\eta_0$ and $|v|>b-2\eta_0$ equals the old height. Near the rim multiply the old height by a smooth radial cutoff positive up to $|v|=b-\eta_0$ and zero thereafter. At the top use a smooth convex interpolation. All heights are nonnegative and even in $v_2$. The smooth changes avoid the parameter controls.

The spectral effect of smoothing tends uniformly to zero as $\eta_0\to0$. To verify this, pass to any convergent sequence $t_j\to t$ in $\mathcal P$. Compact subsets of $D_t$ eventually belong to the changed lobes and compact subsets outside $\overline D_t$ are excluded. Dirichlet eigenfunctions of bounded level extended by zero to a common box are bounded in $H^1$ and compact in $L^2$. Every limit belongs to $H^1_0(D_t)$ by the Lipschitz property of $D_t$. The variational upper bound follows by compactly supported approximations, in either parity by symmetrizing. For the lower bound an orthonormal family has orthonormal limits in mass and the limiting equations follow by compact interior tests. This proves convergence of ordered levels and isolated full subspaces, including multiplicities. Projecting the original test vectors and using the converging eigenvalues gives convergence of the compressed matrices. Applying this argument to arbitrary converging parameter subsequences gives uniformity. In what follows choose $\eta_0$ so small that this uses only a small fraction of the allowed perturbation in §4.1.

For large $R$ use (R3) with lengths exceeding the sizes of all the lobes by a fixed margin. Let $n_R$ be the chosen center, $e_2=e_y$ and $e_1$ a unit tangent in the $xz$ plane there. Use physical coordinates
\[
                  X=(R+w)n_R+v_1e_1+v_2 e_2 .
\]
The sphere top is $w_0(v)=\sqrt{R^2-|v|^2}-R$. Place a lobe above that sphere by taking upper height
\[
           w_1(v)=w_0(v)+h_t(v)-\chi_0(v) w_0(v),                 \tag{R8}
\]
where $\chi_0$ is radial, equals one for $|v|\le\eta_0/2$, is zero for $|v|\ge\eta_0$ and lies in $[0,1]$. This keeps an exact plane patch $w=b$ on the top. Denote by $D_{R,t}$ the open lobe $w_0<w<w_1$. The change from the smoothed height is $O(1/R)$ in every fixed derivative.

The sphere with this lobe added is a smooth star body. Indeed in the fixed cap the graph normal is proportional to $n_R-\sum_i(\partial_i w_1)e_i$, so its scalar product with $X$ is $R+O(1)$. The slopes are bounded for the fixed smoothing, hence the radial normal is uniformly positive. The projection onto directions is a local diffeomorphism, and it is globally one-to-one by the unchanged surrounding sphere and the degree-one radial projection. The lobe adds a smooth nonnegative radial displacement $L_{R,t}(\omega)$ supported in an angular cap of radius $C/R$ at $n_R$. It is even in $y$, and its reflected copy at $T_0 n_R$ has disjoint support. For large $R$ the first cap lies in $\omega_x>c_*/2$.

Write $B'_{R,t}$ for this smooth sphere with the lobe and $A'_{R,t}=T_0B'_{R,t}$. Their positive-$x$ difference is $D_{R,t}$. The compression for $D_{R,t}$ remains uniformly close to that of the smoothed lobe for large $R$, using the fixed frames in local coordinates. We detail the density issue at its zero-height rim. A function in $H^1$ of the ambient box vanishing almost everywhere outside the closure of a domain $w_0(v)<w<w_1(v)$ with Lipschitz heights, equal outside a disk, belongs to its zero-trace space. On almost every vertical line it has zero endpoint values. Multiply by two smooth cutoffs vanishing within distance $\delta$ in the vertical coordinate from either graph and equal to one past $2\delta$. The loss from their gradients in squared energy is bounded by a constant times the integral of $|\partial_w u|^2$ within vertical distance $2\delta$ of the two graphs, by integration from the zero endpoint and Cauchy–Schwarz. The integral tends to zero. Mollifying the compactly supported products proves the assertion. The compactness proof for the ordered levels and compressions therefore works also at this smooth but cuspidal limit. The change of local frame is a rigid motion and has no spectral effect.

### 4.3. The actual field and its cost on this lobe

The exterior of either comparison body is contained in that of the radius-$R$ sphere. Their total minus the sphere total is outgoing with data $-U^0_R$ on the comparison boundary. These data vanish on the unchanged sphere and have $H^1$ boundary norm $o(1)$ on the changed cap by (R3), since the cap has uniformly bounded physical area and slopes. By (R7), uniformly in $t\in\mathcal P$,
\[
 \begin{split}
     \|F_{A'_{R,t}}-F_{\rm sphere,R}\|_2+
     \|F_{B'_{R,t}}-F_{\rm sphere,R}\|_2&=o(1),\\
     \|U_{A'_{R,t}}\|_{H^1(D_{R,t})}&=o(1).
 \end{split}                                                       \tag{R9}
\]
For the last line the true difference field is bounded on the shell by (R7), and the sphere field on this positive-$x$ cap is small by (R3). Only one incident wave has entered. These comparison bodies themselves have a common spherical part, which will be removed in the next construction.

## 5. Replacing the common wall by two genuine transverse stars

### 5.1. A fine set of angular cells

Fix $R$ large first and let $\delta\downarrow0$ at this fixed radius. To distinguish the two limits, all constants with subscript $R$ in this section may depend on $R$. Let $\tau=\omega_x$ and put $\epsilon_R=1/R$. Construct a smooth function $g_\delta$ on the sphere, even under both $x$ and $y$ reflections, with
\[
  \delta^2\le g_\delta\le1,\qquad
  |\nabla_{S^2}g_\delta|\le C_R/\delta .
\]
It equals $\delta^2$ on the boundary of every cell of an angular mesh of diameter at most $C\delta$, including $\tau=0$, and on a neighborhood of that equator. It equals one outside a set of area $O(\epsilon_R)$.

For example, take $\delta=1/j$ through positive integers and the mesh given by the three families of planes $\omega_i=k\delta$, $-j\le k\le j$. Use even scalar factors which vanish for distance to the lattice at most $\epsilon_R\delta/10$ and equal one past $\epsilon_R\delta/5$, with derivative $O(1/(\epsilon_R\delta))$. Put $g_\delta=\delta^2+(1-\delta^2)$ times the product of the three factors. Each coordinate has uniform marginal spherical area density $2\pi$ on $[-1,1]$, giving the asserted area bound. Every open cell lies in a cube of side $\delta$ and thus in an angular disk of radius $C\delta$.

Modify $g_\delta$ to $f_\delta$ by a smooth factor between zero and one, invariant under the two reflections, with the following specifications.

* On the two caps supporting the two lobes and on a slightly larger neighborhood the factor is at most $\delta^3$. It is zero on smaller central disks covering the plane patches to be retained in (R8). These closed zero disks are strictly inside regions where $L_{R,t}$ or its reflected copy is uniformly positive for all parameters.
* Off these zero disks the factor is positive, and it equals one outside the two enlarged caps of radii $C'/R$. Its angular gradient is bounded by $C_R$, with no dependence on $\delta$.

One can multiply a fixed cutoff vanishing on the small disks by a second function interpolating from $\delta^3$ near the lobe supports to one outside the enlarged caps. For (R8) it suffices to retain the planar patch for $|v|<\eta_0/4$, with the cutoff zero in a disk strictly inside the original flat part. The chosen directions of this patch are independent of the spectral parameters. The resulting $f_\delta$ is at most $\delta^2$ on the entire mesh, differs from one only on area $O(1/R)$, and satisfies the same overall gradient bound as $g_\delta$. On the lobe supports its value and first angular derivative are $O_R(\delta^2)$.

### 5.2. The actual geometry

Put
\[
 \begin{split}
   r_\delta&=R-c\delta^2,\qquad
       s_\delta(\tau)=\tanh\!\big(r_\delta\tau/(\alpha\delta^2)\big),\\
   a_{\delta,t}(\omega)
       &=R-f_\delta(\omega)(c+\alpha s_\delta(\tau))
                                          +L_{R,t}(T_0\omega),\\
   b_{\delta,t}(\omega)
       &=R-f_\delta(\omega)(c-\alpha s_\delta(\tau))
                                          +L_{R,t}(\omega).
 \end{split}                                                       \tag{R10}
\]
These are smooth positive half-turn partners, even in $y$. For $\tau>0$ the second radius is strictly larger than the first. Where $f_\delta=0$ this follows from the strictly positive lobe height there. The signs reverse for $\tau<0$. At $\tau=0$ the midpoint is $r_\delta$, its angular gradient is zero and the derivative in $\tau$ of the signed half-width is exactly $r_\delta$. These facts give the sole intersection circle and the right angle in the physical metric. The formula applies at the poles of the incident axis as well. Both graphs bound legal smooth stars, with connected own and common exteriors. The chamber in $\tau>0$ is connected since every such ray contains its full open interval of positive length.

We will use
\[
    |\nabla_{S^2} a_{\delta,t}|+|\nabla_{S^2} b_{\delta,t}|
                                                \le C_R/\delta .  \tag{R11}
\]
For the possibly large derivative of $s_\delta$, $f_\delta=\delta^2$ in the strip $|\tau|\le\epsilon_R\delta/10$ about the equator. Off it the hyperbolic derivative decreases exponentially in $1/\delta$ at fixed $R$. The other terms have the asserted bound. In the caps supporting the lobes both slopes are bounded by $C_R$ independently of $\delta$. In fact in the positive-$x$ lobe cap the upper wall slope divided by $R$ can be kept uniformly bounded also as $R$ grows by choosing $\delta$ sufficiently small after $R$, using the fixed physical slopes in (R8).

### 5.3. Why the fine cells are effective for the true wave

We show convergence to the smooth comparison at each fixed $R$, uniformly in $t$. We extend total fields by zero across the material in every local Sobolev space used here. For this purpose take any sequence $\delta\to0$ and $t\to t_*\in\mathcal P$. Write $A_\delta,B_\delta$ for the stars in (R10).

First, if $u_\delta$ vanishes in $A_\delta$ and has locally bounded $H^1$ norm, its mass tends to zero inside compact subsets of $A'_{R,t_*}$. Here is the angular estimate. For a radius $r$ and a mesh cell on whose entire boundary the radius $a_{\delta,t}$ is strictly larger than $r$, the sphere restriction of $u_\delta$ has zero boundary values on that cell. For almost every $r$ it lies in the zero-trace space of the cell, because it vanishes in a neighborhood of its boundary. The bound
\[
      \int_{\rm cell}|u_\delta(r,\cdot)|^2\,d\omega
           \le C\delta^2
                    \int_{\rm cell}|\nabla_\omega u_\delta(r,\cdot)|^2d\omega
\]
follows by zero extension to a slightly larger coordinate disk of radius $C\delta$ and the ordinary disk Poincaré inequality. No regularity bound on the cell shapes is required. On compact subsets of the limiting interior the smooth comparison radius exceeds the tested radius by a positive margin. Its variation on each cell is $O_R(\delta)$, and the loss in (R10) on the mesh boundary is at most $(c+\alpha)\delta^2$. Thus the inequality applies on every cell meeting the compact subset for large indices. Integrating and using the physical angular energy gives the claimed vanishing.

Write $\mathbb B_R$ for the open Euclidean ball of radius $R$ centered at zero. In particular, for every such zero extension, even with a varying parameter,
\[
 \|u_\delta\|_{L^2(\mathbb B_R)}
              \le C_R\delta\|\nabla u_\delta\|_{L^2(\mathbb B_R)}.          \tag{R12}
\]
Indeed the cell argument covers all spheres below $R-2(c+\alpha)\delta^2$. To cover the remaining radial strip, average the one-dimensional fundamental theorem along each ray over a preceding interval of length $\delta$ just below that radius. The strip integral is bounded by a constant times the integral in this preceding interval plus $C_R\delta^2$ times the radial energy on both intervals. Radial weights are comparable there. This proves (R12). The same arguments work for $B_\delta$.

For the true fields,
\[
 \begin{split}
     U_{A_\delta}&\longrightarrow U_{A'_{R,t_*}}
                                   \quad\text{strongly in }H^1_{\rm loc},\\
     F_{A_\delta}&\longrightarrow F_{A'_{R,t_*}}
                                   \quad\text{in }L^2(S^2),        \tag{R13}
 \end{split}
\]
and similarly for $B_\delta$. We include the compactness proof so that no regularity constant of the narrowing grooves enters. Fix a ball large enough to contain all bodies with a free annular neighborhood before its boundary. If the true local $H^1$ norm there were unbounded, normalize the totals by that norm. The incident coefficients tend to zero. The normalized fields are also bounded in a slightly larger ball, by uniform interior estimates in a fixed free annulus and the exterior Green representation of their outgoing parts from a sphere inside that annulus. Extract a weak energy and strong local mass limit in the larger ball. By the cell estimate it vanishes in the limiting solid. Every compact subset of the smooth limiting exterior is eventually fluid since the corrugation only moves inward relative to the corresponding comparison, and the comparison graphs converge uniformly. Therefore the limit solves the homogeneous Helmholtz equation throughout this exterior, with zero trace by the zero extension and the smooth limiting boundary. Its outgoing representation passes to the limit from the same free annulus. Exterior Dirichlet uniqueness gives zero. Testing by a squared cutoff times the normalized field in the larger ball now implies the energy norm in the original ball tends to zero, a contradiction. The tests are admissible in the separate zero-trace spaces.

For bounded unscaled totals the same argument identifies the limit with the correct unit plane. To see strong energy convergence, for a real compactly supported cutoff $\chi$ use
\[
      \|\nabla(\chi U_{A_\delta})\|_2^2
           =\|\chi U_{A_\delta}\|_2^2+
                                 \|U_{A_\delta}\nabla\chi\|_2^2.
\]
The right hand side converges to the identical expression for the limit. Together with weak convergence this gives the first assertion of (R13). Interior estimates in the free annulus and the representation at infinity give the second. The sequential proof also gives uniform comparison with the corresponding $t$-dependent smooth fields by compactness of $\mathcal P$ and continuity of those solutions.

### 5.4. The actual trace and actual chamber field

Here $Q_\delta=B_\delta\setminus\overline A_\delta$ and $\Sigma_\delta=\partial B_\delta\cap G_{A_\delta}$. In $x>0$ every point of $Q_\delta$ lies either inside $\mathbb B_R$ or in $D_{R,t}$, where $\mathbb B_R$ in this sentence is the radius-$R$ ball centered at zero. This follows from (R10) since $B_\delta$ lies within the smooth comparison. Inside the ball the extended limiting total of $A'_{R,t_*}$ is zero. In the lobe, (R13) and the smooth parameter dependence of the height give
\[
   \limsup_{\delta\to0,\ t\to t_*}
     \|U_{A_\delta}\|_{H^1(Q_\delta)}
               \le \|U_{A'_{R,t_*}}\|_{H^1(D_{R,t_*})}.          \tag{R14}
\]
This uses convergence of the lobe indicators almost everywhere and strong energy convergence on a fixed enclosing ball.

Surface area in (R11) can diverge, so mass convergence alone does not settle the wall trace. For $\tau>0$ outside the supporting cap of the upper lobe, $b_{\delta,t}\le R$. Along each such ray the zero extension vanishes near the origin. By the radial fundamental theorem and Cauchy–Schwarz, with all nonzero terms at radii at least $R-c-\alpha$,
\[
   \int_{\rm these\ directions}
                   |U_{A_\delta}(b_{\delta,t}(\omega)\omega)|^2\,d\omega
        \le C_R\|U_{A_\delta}\|_{L^2(\mathbb B_R)}
                          \|\nabla U_{A_\delta}\|_{L^2(\mathbb B_R)}
        \le C_R\delta \|\nabla U_{A_\delta}\|_{L^2(\mathbb B_R)}^2.
\]
By (R11) the surface measure here costs at most $C_R/\delta$ relative to $d\omega$. The last energy tends to zero by (R13), including on the full ball. Thus this part of the unnormalized surface norm tends to zero.

In the upper cap the slope divided by radius is uniformly bounded after the indicated choices. The surface element is at most $C R^2\,d\omega$ with $C$ independent of large $R$. The length of each interval from $a_{\delta,t}$ to $b_{\delta,t}$ is bounded by a fixed constant, and the lower endpoint has actual zero trace. Direct integration along this interval gives
\[
       \|U_{A_\delta}\|_{L^2(\Sigma_\delta\ {\rm in\ the\ cap})}
                                  \le C\|\nabla U_{A_\delta}\|_{L^2(Q_\delta)} .
\]
The constant is uniform since all radii are comparable to $R$. Equations (R9) and (R13)–(R14) therefore imply both upper estimates in (R2) by choosing $\delta$ sufficiently small **after** $R$. They hold uniformly for $t\in\mathcal P$. The far-field comparison uses the actual covariance $F_{B_\delta}(\omega)=F_{A_\delta}(T_0\omega)$, obtained by rotating the true total and using exterior uniqueness. The sphere has this symmetry exactly.

## 6. Exact spectral placement and strict positivity

### 6.1. No extra low modes in the corrugated part

For fixed $R$ let $t\to t_*$ and $\delta\to0$ as before. We claim that in each parity the ordered Dirichlet levels and the isolated compressed matrices of $Q_\delta$ converge to those of $D_{R,t_*}$. For the upper comparison every compact subset of $D_{R,t_*}$ is eventually in $Q_\delta$. It lies strictly above the reference sphere and below the raised graph, where the modification of the upper graph in (R10) is uniformly small on the entire lobe support. The lower graph here is never above the sphere. The variational upper bound follows by smooth compactly supported trial spaces, projected to the appropriate parity.

Conversely, a normalized family of chamber eigenfunctions of bounded level, extended by zero to a common enclosing box, is bounded in energy and precompact in mass. Since $Q_\delta$ is outside $A_\delta$, the cell estimate of §5.3 gives vanishing of every limit in $A'_{R,t_*}$. Also $Q_\delta$ is contained in the smooth comparison $B'_{R,t}$, so the limit vanishes almost everywhere off the closure of $D_{R,t_*}$. The vertical cutoff argument of §4.2 puts it in $H^1_0(D_{R,t_*})$ despite the rim. The limiting equations follow on compactly supported tests and then by density. Orthogonality in mass survives, proving the variational lower comparison with multiplicities. The same argument gives convergence of the spectral projections onto the whole isolated clusters in the fixed test-vector frames of §4. The frames are real and respect $y$ parity under the chosen rigid motions. Sequential compactness in $t$ gives uniform proximity of the compression to that for the corresponding $D_{R,t}$. This argument is essential here because most of the actual chamber volume is **outside** the lobe.

For each fixed $R,\delta$ the compression is continuous in $t$. For example transport a reference radial interval with midpoint $m_0$ and half-width $h_0$ to $m_t+(r-m_0)h_t/h_0$. Both half-widths vanish simply at $\tau=0$ and are identical near it for fixed $R,\delta$. The ratio is smooth, and the map and its first derivatives vary continuously. Thus the energy forms and mass forms are continuous on a common space, as are the isolated projections and the compressed matrices. Equivalently one can use the preceding variational comparisons with the fixed Lipschitz limiting chamber for this continuity. Therefore the degree from §4.1 persists, giving exact multiplicity two in the even sector and odd displaced level $1+\gamma$. The interval separating all remaining levels is fixed by the initial spectral gap and the choices of tolerances.

### 6.2. Why the physical odd part never vanishes

For the smooth family (R10) there is a direct test at every parameter in the small ball $\mathcal P$. A plane disk of the outer lobe remains in $\Sigma_\delta$ in the plane
\[
                    n_R\cdot X=R+b .
\]
The **entire plane** is outside $A_\delta$. Indeed its points would have to be outside the radius-$R$ sphere. The only part of $A_\delta$ beyond that sphere is in a cap about $T_0 n_R$, whose directions have dot product with $n_R$ at most $1-c'$ uniformly at large $R$, since $(n_R)_x\ge c_*>0$. The fixed upper bound on the physical lobe height therefore keeps the entire other lobe strictly below this plane.

If the two far fields agreed, Rellich uniqueness would give equality of the physical totals on the connected common exterior, hence $U_{A_\delta}=0$ on this exposed disk by the own boundary data of $B_\delta$. The restriction of $U_{A_\delta}$ is real analytic in the whole plane. Vanishing on a disk forces vanishing on the whole plane, contradicting the incident unit modulus with a decaying outgoing correction at infinity. Likewise its trace cannot vanish in $L^2(\Sigma_\delta)$ because continuity on the disk would give the same contradiction. The chamber mass is strictly positive by unique continuation in $G_{A_\delta}$. This proves all strict inequalities before any analytic approximation.

For fixed $R,\delta$ these three positive quantities have positive minima on $\mathcal P$. To justify continuity, use the ordinary continuity of the true fields under smooth changes of the individual radial graphs, or repeat the compactness and cutoff argument of (R13) with these smooth limiting walls. Strong local energy convergence and almost everywhere convergence of chamber indicators give convergence of the chamber norms. For the traces, zero extensions converge in $H^1$ on a fixed annulus. Evaluation on radial graphs of a family with uniformly bounded slopes there is a uniformly bounded map from this space to boundary mass, by one-dimensional integration along the radii. Approximate the limit by a smooth function to compare the two moving evaluations, using convergence of the area factors and of the hemispherical parameter domain. For this continuity argument only, the constants may depend arbitrarily on the fixed $R$ and $\delta$.

### 6.3. Passing to real analytic radial graphs

This last step removes the planar patch while retaining a verified positive error. Fix $R,\delta$ and first consider the whole parameter family before choosing the exact spectral root. Its midpoint $m$ and signed half-width $h$ can be written
\[
              m=r_\delta+\tau^2 M,\qquad
              h=r_\delta\tau+\tau^3 H .
\]
Here $M,H$ are smooth, even in $x$ and $y$, and vary continuously with the parameter in every fixed derivative norm. This follows by division in the equatorial strip from the exact midpoint and first derivative in (R10), using the two reflection parities. The function $h/\tau$ is strictly positive on the whole sphere by extension, with a positive uniform lower bound for the fixed compact parameter family.

Approximate $M,H$ by restrictions of polynomials uniformly in $C^3$ on this compact family, preserving these parities and continuous dependence on the parameter. For instance spherical harmonic truncations work. Repeated integration by parts with the sphere Laplacian gives uniform decay of coefficients to arbitrary fixed powers by uniform smoothness, and angular derivative bounds from the addition formula and rotations give uniform convergence through the stated derivatives. Projection preserves the symmetries. Reconstruct $m,h$ by the displayed formulas. For all sufficiently accurate approximations the radii remain positive, the signed width positive for $\tau>0$, the single seam and its exact first derivatives unchanged, and the graphs are real analytic stars. The actual angular degree is finite for each choice, but the scattered fields are **not** truncated in angular degree.

At fixed $R,\delta$ the three positive minima in §6.2 allow the true fields, trace and chamber norms after approximation to retain at least half those individual lower bounds, by the same continuity argument. The approximation can also keep the absolute upper bounds within any prescribed positive tolerance. The radial interval transport in §6.1 remains valid by smooth division of the half-widths and $C^3$ proximity. Hence the spectral clusters stay isolated and the compression retains its nonzero degree at $m_*$. Apply the degree argument on the final polynomial family. This chooses one and the same physical pair with the exact even multiplicity, the displaced odd level, and the strict inequalities and limiting bounds (R2). No spectral parameter selected before the last perturbation was held artificially fixed.

### 6.4. Parameter order and the size of the departure from symmetry

For clarity a permitted selection order is as follows.

1. Fix $\gamma$, the parameter ball and its boundary distance and cluster tolerances using the half-ball. Choose the smoothing $\eta_0$ so the compressed-matrix error is less than one eighth of the boundary distance and all other levels stay in the agreed separated regions.
2. Increase $R$ to infinity. At each large $R$ choose the cap center by §2 with fixed lengths large enough for (R8). Keep the height adjustment and frame changes within a further eighth of the tolerances by taking $R$ large. Use the actual bounds in (R9), which tend to zero uniformly in $t$.
3. At this fixed $R$ choose the mesh with $\delta=1/j<1/R$ sufficiently small that the spectral comparison of §6.1 uses less than another eighth of the boundary distance and respects the separated intervals. Use (R13)–(R14) and the trace estimates to make the extra errors in norm at most $1/R$ above the stated bounds, uniformly in $t$. The area fraction of transition strips is already $O(1/R)$ independent of $j$.
4. Fix these values and take the polynomial approximation fine enough for the positive-minimum comparisons, the degree and cluster tolerances and additional upper-bound errors less than $1/R$. Also make the change of the radii smaller than $1/R$ in supremum norm. Then choose a zero of the final compressed matrix minus $m_*$. All comparisons were uniform on $\mathcal P$.

This is an existence construction by convergent choices, not a numerical residual used as a zero certificate. The altered cap area is $O(R^{-2})$ on the direction sphere, the mesh transition area is $O(1/R)$, and for fixed $\tau\ne0$ the signed factor $s_\delta(\tau)$ tends to $\operatorname{sign}(\tau)$. All radial displacements are uniformly bounded. This proves (R1). Finally,
\[
      |A_R\triangle B_R|
          =\tfrac13\int_{S^2}|a_R^3-b_R^3|\,d\omega
          =R^2\int_{S^2}|a_R-b_R|\,d\omega+O(R)
          =(8\pi\alpha+o(1)) R^2 .
\]
The geometric conditions and the field assertions of §1 follow.

## 7. Limits of the physical conclusion

If $k>0$ and $d$ are specified differently, choose a rotation $P$ with $P e_z=d$ and apply $X\mapsto k^{-1}PX$ to both materials. Pulling back the totals gives the exact prescribed unit plane, frequency $k$, the same parity under the transported half-turn and the outgoing field with FF4 $k^{-1}F(P^{\mathsf t}\omega)$. The chamber level becomes $k^2$ by the change of variables. The norm limits and strict nonzero statements persist for fixed $k$, and volume rescales by $k^{-3}$.

The field in the actual resonant chamber tends to zero in energy even though the two exact chamber modes are present. Thus the construction supplies no lower bound on the excited coefficients in that eigenspace. For each finite member the wall trace is nonzero and the full far fields differ. The radii grow, cell sizes shrink, and the polynomial degrees used to smooth the final geometry have no uniform bound. One cannot pass to a legal compact limit and no exact equality is obtained. This also explains the failure of an argument using only a positive-volume difference, chamber multiplicity and a mismatch of the limiting radial phases. The physical pressure can concentrate at walls whose area and slopes are uncontrolled in the radial parametrization.
