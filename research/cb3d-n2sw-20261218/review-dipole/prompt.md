Run_id: 20261218T034818Z_deeaee2c13f8. Statement: Fix $k>0$ and the coefficient-one single incident plane $p=e^{ikz}$ in $\mathbb R^3$. Let D be a nonempty bounded connected open sound-soft material invariant under rotations around the z axis and meeting that axis in its open material. Assume a connected, compact, embedded, one-sided $C^\infty$ full wall and a connected exterior. Take the physical Helmholtz total $U_D$ with zero full Dirichlet trace and three-dimensional Sommerfeld scattered wave with leading term $e^{ikR}f(\mu)/R$, $\mu=\hat X\cdot e_z$, in coordinates about the origin. On the meridian $\Gamma_D$ write $x=\rho$, use the material normal $\nu=(a,b)$, tangent $\tau=(-b,a)$ and arclength l increasing from the southern to the northern pole. Write $q=\partial_\nu U_D$, $W=\Im(\bar q\partial_\tau q)$ and
\[
 A_D(v)=\Re\int_{l_1<l_2}x_1x_2\Im(\bar q_1q_2)v_1\bar v_2\,dl_1\,dl_2.
\]
For t in the open material axis interval $I_D$ put
\[
 r_t^2=x^2+(z-t)^2,\qquad G_t=e^{ikr_t}/r_t,\qquad
 g_t=\partial_t G_t=(1/r_t-ik)((z-t)/r_t)G_t,
\]
\[
 K_D(t)=\int_{\Gamma_D} x W
 \frac{x(a^2-b^2)-2(z-t)ab}{r_t^2}\,dl .
\]
With $h(\mu)=-ik\mu$, set
\[
 B_{t,h}(\mu)=-ik\int_{-1}^{\mu}\overline{f(v)}e^{-ikvt}h(v)\,dv,\quad
 M_h(t)=\int_{-1}^1\overline{B_{t,h}}\,\partial_\mu B_{t,h}\,d\mu
          +e^{-ikt}h(1)\overline{B_{t,h}(1)} .
\]
Then
\[
 A_D(g_t)+K_D(t)=-2\Im M_h(t).                                     \tag{9}
\]

If q is everywhere nonzero with strictly monotone continuous phase of sign $\sigma$, span $0<\ell_D<\pi$ and midpoint $\beta_D$, write
\[
 P_D[v]=\tfrac12\int xqv\,dl,\quad V_D[v]=\tfrac12\int x\bar q v\,dl,\qquad
 U_D^{\rm arc}(v)=\frac{2\Re(e^{-2i\beta_D}P_D[v]\overline{V_D[v]})
         -\cos\ell_D (|P_D[v]|^2+|V_D[v]|^2)}{\sin\ell_D}.
\]
Then $\delta(t)=U_D^{\rm arc}(G_t)-\sigma A_D(G_t)>0$ and
\[
 \sigma K_D(t)>
 R_D(t):=\frac{\delta'(t)^2}{4\delta(t)}-U_D^{\rm arc}(g_t)-2\sigma\Im M_h(t).
                                                                        \tag{10}
\]
The transverse flux and the simultaneous necessary estimates of Lemmas 5 and 6 hold.

For two such coaxial axis-meeting materials with $\bar A\subset B$ and equal complete complex far fields for the same incident plane, without the short-arc or phase assumptions, one has $A_A(g_t)+K_A(t)=A_B(g_t)+K_B(t)$ for every $t\in I_A$. In the positive-radius meridian M of the shell put $u=U_A$ and $\nabla S=x(\Im(\bar u u_z),-\Im(\bar u u_x))$ with zero boundary value. If $s=\varepsilon S$ with $\varepsilon=\pm1$, define $\mathcal B(g,g)=-2\int_M x\Delta_2 s\,|g|^2dx\,dz$. Then
\[
 K_A(t)-K_B(t)=4\int_M x S
       \left\{r_t^{-6}+k^2\left(1-4(z-t)^2/r_t^2\right)r_t^{-4}\right\}dx\,dz
       =-\varepsilon\mathcal B(g_t,g_t).                              \tag{8}
\]
No claim of impossibility of such matching or of a dipole formula at a fluid pole is made.. Proof:
# An axial dipole and a signed pressure integral for one physical wall

This proof uses the stress construction suggested by N71 and the exterior current calculation of N147. These are research notes at commit 5edff6c380ea448135e60699fe53b33f6a944fce, research/cb3d-nested-20261216/N-spin-stress.md and N-stream-exterior.md. We derive the identities here. In particular we average two tensors made from **the same** physical field. We retain the incident plane in the second tensor.

## Conventions

Use the single-body hypotheses of the last theorem. Coordinates are $x=\rho>0,z$ in that order. A meridian integral omits the common azimuthal factor $2\pi$. Write $U$ for the physical total, $q$ for its material-outward normal derivative, $\nu=(a,b)$ and $\tau=(-b,a)$ for the material meridian tangent from the south pole to the north pole. The material meridian wall is denoted $\Gamma$. Its pressure derivative invariant is $W=\Im(\bar q\,\partial_\tau q)$. Use $J(\alpha,\beta)=(\beta,-\alpha)$. The tangent on an integration contour with outward normal n is $Jn$, giving clockwise order. In the fluid outside the material the integration normal at the wall is $-\nu$, so the contour there runs along $\tau$.

The full axisymmetric equations reduce to
\[
 {\cal L}U=0,\qquad {\cal L}=\partial_{xx}+x^{-1}\partial_x+\partial_{zz}+k^2,\qquad
 \nabla S=xJ\Im(\bar U\nabla U).
\]
In an exterior meridian truncated by a sufficiently large semicircle centered at $(0,t)$ with $t\in I_D$, this stream exists globally. The current has vanishing weighted divergence, and the positive-radius domain is simply connected. Indeed for a smooth connected axis-meeting body of revolution with connected embedded full wall its quotient wall by rotations is one interval. To see this, at positive radius one has ordinary transverse meridian charts, while at the axis smoothness and rotation invariance give a graph of height over a disk, and hence an endpoint in the quotient. A compact connected one-manifold with boundary having such endpoints is an interval. There are poles because of boundedness and material intersection with the axis. The two poles bound the open axial material interval. The simple meridian arc is a crosscut of the half-disk, yielding a Jordan disk on the exterior side. The stream is constant along the wall and each exterior axial segment and is normalized to vanish on all three by continuity. Here $U$ is smooth up to the wall, and smooth even in signed radius near a free axis. In particular $S=\nabla S=0$ on these boundary pieces, and on regular axis pieces $S=O(x^2)$, $\nabla S=O(x)$. All angular amplitudes below are for incidence $p=e^{ikz}$ with coefficient exactly one.

# Lemma 1. A stress with the plane term retained

## statement

For $X=F+iG$ holomorphic in $x+iz$, regarded as a real planar vector, there is a real symmetric tensor T with
\[
 \operatorname{div}(TX)=-4k^2 S_x F_x-2D_1(F_x-F/x),\qquad
 2D_1=\operatorname{div}(\nabla S/x),\qquad D_1=\Im(\overline{U_x}U_z).
\]
It satisfies $T\nu=-2xW(a^2-b^2,2ab)$ on a zero wall and $T=O(x)$ at the regular axis. For $U=p$ it equals $\operatorname{diag}(0,-4k^3x)$.

## proof

For $\kappa=k,-k$ put
\[
 Y=U_x,\quad v_\kappa=U_z-i\kappa U,\quad
 A=\sqrt x(Y+i v_\kappa),\quad B=\sqrt x(Y-i v_\kappa),\quad
 \alpha=\kappa-1/(2x),\quad\beta=\kappa+1/(2x).
\]
The letters A and B are local scalar variables here. With $\partial=\partial_x-i\partial_z$ and $\bar\partial=\partial_x+i\partial_z$ one has
\[
 \partial A=\alpha B,\qquad \bar\partial B=-\beta A.
\]
Indeed $Y_x+(v_\kappa)_z=-Y/x-i\kappa v_\kappa$ and $(v_\kappa)_x-Y_z=-i\kappa Y$ by Helmholtz and $\kappa^2=k^2$. Define $T_\kappa$ by its trace and complex difference
\[
 {\cal T}=\alpha|B|^2+\beta |A|^2=2\kappa x(|Y|^2+|v_\kappa|^2)-2\Im(\bar Y v_\kappa),\quad
 {\cal Q}=\bar B\,\bar\partial A-A\,\bar\partial\bar B
          =(T_\kappa)_{11}-(T_\kappa)_{22}+2i(T_\kappa)_{12}.
\]
The complex coordinate of its divergence is
\[
 \tfrac12(\partial{\cal Q}+\bar\partial{\cal T})
 =\alpha'|B|^2+\beta'|A|^2=2\Im(\bar Y v_\kappa)/x .
\]
For example $\bar\partial\partial A=\alpha'B-\alpha\beta A$ and
$\bar\partial\partial\bar B=-\beta'\bar A-\alpha\beta\bar B$ give the cancellation of the other terms. The square-root derivatives cancel in $\mathcal Q$. Since $Y=O(x)$ at the axis, both tensor coordinates are $O(x)$ there.

Use $T=(T_k+T_{-k})/2$. Its trace is $-4k^2x\Im(\bar U U_z)-2D_1$ and its divergence is $(2D_1/x,0)$. The trace follows by expanding $|U_z-i\kappa U|^2$. The gradient of a holomorphic vector has symmetric part $F_x I$, giving the claimed divergence of $TX$. Differentiating the two current components gives the formula for $2D_1$.

The complex difference of the average is
\[
 {\cal Q}_{\rm av}
 = x\left[
 (\bar\partial\bar U)\bar\partial^2 U-(\bar\partial U)\bar\partial^2\bar U
 -k^2\bar U\,\bar\partial U+k^2 U\,\bar\partial\bar U
 \right].
\]
This uses $A/\sqrt x=\bar\partial U+\kappa U$ and $\bar B/\sqrt x=\bar\partial\bar U-\kappa\bar U$. On a zero wall, writing $N=a+ib$, one has $\bar\partial U=Nq$ and $\bar\partial^2U=N^2(c_0q+2i\partial_\tau q)$ with real $c_0$. In fact the mixed Hessian is $\partial_\tau q$, the tangential Hessian is a real curvature times q by differentiating the zero trace, and the normal Hessian follows from Helmholtz. Thus $\mathcal Q_{\rm av}=-4xN^3W$ and the trace is zero. The complex coordinate of the traction is $(\operatorname{tr}(T)N+{\cal Q}_{\rm av}\bar N)/2$, as asserted. Substitution of $p$ gives trace $-4k^3 x$ and complex difference $4k^3 x$. This establishes the free-plane value including the contribution of the negative parameter.

# Lemma 2. Cancellation in a finite region

## statement

Write $y=z-t$, $r=(x^2+y^2)^{1/2}$, $g=g_t=\partial_t(e^{ikr}/r)$, $L=x|g|^2$, $X=1/(x+iy)$, $F=x/r^2$, $H=F_x-F/x=-2x^2/r^4$. With $\Delta_2$ the plane Laplacian, put
\[
 R_b=-4k^2 SF_x n_x-H\partial_n S/x+S\partial_n H/x.
\]
Then on the truncated fluid meridian $M_R$, with outer semicircle $C_R$ of radius R about $(0,t)$,
\[
 2K_D(t)+\int_{C_R}n\cdot TX\,dl
  =4\int_{M_R} S\,\Delta_2 L\,dx\,dz+\int_{C_R}R_b\,dl,
 \qquad
 \Delta_2 L=2x\left\{r^{-6}+k^2(1-4y^2/r^2)r^{-4}\right\}.
\]
On a shell between two nested zero walls the corresponding formula is
$2(K_A-K_B)=4\int_M S\Delta_2 L$.

## proof

Using Lemma 1, integrate by parts once in the first stress divergence term and twice in the second. The boundary terms on the right are $R_b$, and the coefficient of S in the bulk is
\[
 4k^2 F_{xx}+x^{-1}\Delta_2 H-x^{-2}H_x
  =(4k^2+x^{-2})F_{xx}-3x^{-3}F_x+3x^{-4}F .
\]
The last equality uses harmonicity of F. Substituting F before passing to the axis gives
$8x\{r^{-6}+k^2(1-4y^2/r^2)r^{-4}\}$.
For the other calculation $L=x(y^2/r^6+k^2y^2/r^4)$. In the product rule
\[
 \Delta_2(xu)=x(\partial_{xx}+2x^{-1}\partial_x+\partial_{zz})u
\]
the operator in parentheses sends $r^\gamma v(y/r)$ to
$r^{\gamma-2}(\gamma(\gamma+2)v+(1-\mu^2)v''-3\mu v')$ with $\mu=y/r$. Taking $v(\mu)=\mu^2$ and $\gamma=-4,-2$ yields the stated $\Delta_2 L$. This calculation requires $t$ in the open material of D, or in A for the shell, so r stays bounded below. On an axis cutoff $x=\delta$ the flux of $TX$ is $O(\delta)$ on bounded sets. The terms in $R_b$ vanish in the limit since $H=O(x^2)$, $\nabla H=O(x)$, $S=O(x^2)$ and $\nabla S=O(x)$ there. The stream estimates persist near the wall poles by smoothness and axial symmetry, or by extending the current by zero across the wall and integrating horizontally from the axis. On every zero wall $R_b=0$ for this normalization of S. The material traction in Lemma 1 gives $2K_D$ at an inner obstacle and $-2K_D$ at an outer wall of a shell, as required.

# Lemma 3. The two primitives and the exterior dipole

## statement

Define $U=v+iw$ with real components and let
\[
 \nabla\omega(a,g)=x J(a\nabla g-g\nabla a),\quad
 \beta=\omega(v,g),\quad\gamma=\omega(w,g),\quad
 \Omega_\pm=\beta\pm i\gamma
\]
with zero values on the lower exterior axis. On $C_R$ use the oriented area expression
\[
 {\cal I}_R=\tfrac12\Im\int_{C_R}
       (\bar\Omega_+\,d\Omega_+-\bar\Omega_-\,d\Omega_-).
\]
Then
\[
 A_D(g)+K_D(t)=-{\cal I}_R+
 \int_{C_R}\left[-\tfrac12 n\cdot TX+\tfrac12 R_b
                  -L\partial_n S+2S\partial_n L\right]dl .
\]

## proof

The primitive forms are closed by Helmholtz and are single-valued by the disk description above. Along the clockwise tangent, $d\beta=x(v\partial_n g-g\partial_n v)dl$ and similarly for $\gamma$. The function $D_0=v\gamma-w\beta$ satisfies
\[
 \nabla D_0=\gamma\nabla v-\beta\nabla w-g\nabla S,\qquad
 {\cal L} D_0=-2g\Delta_2 S.
\]
Indeed $\Delta_2 S=S_x/x+2x(v_x w_z-v_z w_x)$, and
$\nabla v\cdot\nabla\gamma-\nabla w\cdot\nabla\beta
 =\nabla g\cdot\nabla S-2xg(v_x w_z-v_z w_x)$.
The weighted second Green identity, taking real parts, gives
\[
 -2\int_{M_R} L\Delta_2S
 =\Re\oint(\beta\,d\bar\gamma-\gamma\,d\bar\beta)
       -\oint L\partial_n S\,dl .
\]
In particular the term $-xD_0\partial_n\bar g$ is included on the outer arc. The differential term equals the half imaginary difference for $\Omega_\pm$ on the full contour. The axis has zero contribution. On the wall $d\beta=xg\Re q\,dl$, $d\gamma=xg\Im q\,dl$ and their starting values at the southern pole are zero. Hence the wall differential gives exactly $A_D(g)$ in the stated south-to-north order. On integrating twice with the flat Laplacian one obtains
\[
 A_D(g)+{\cal I}_R=-2\int_{M_R} S\Delta_2L
             +\int_{C_R}(-L\partial_n S+2S\partial_n L)\,dl .
\]
The regular axis and wall contribute zero using the boundary jet of S, justifying this formula also by cutoffs as in Lemma 2. Substitution of Lemma 2 proves the claim.

# Lemma 4. The finite part at the outer semicircle

## statement

With $h(\mu)=-ik\mu$ and $M_h$ as in the final theorem, the two outer expressions of Lemma 3 satisfy
\[
 {\cal I}_R=-\tfrac{16}{15}k^3R+2\Im M_h(t)+o(1),\qquad
 \int_{C_R}\left[-\tfrac12 n\cdot TX+\tfrac12R_b-L\partial_n S
              +2S\partial_n L\right]dl=-\tfrac{16}{15}k^3R+o(1).
\]

## proof

Set $\mu=y/R$, $d_\mu=(1-\mu^2)^{1/2}$, $c=e^{ikt}$, $n=(d_\mu,\mu)$. Unsigned arclength is $R\,|d\mu|/d_\mu$. The total field on this circle has the form
\[
 U=c e^{ikR\mu}+R^{-1}e^{ikR}a_R(\mu),\qquad
 a_R(\mu)=e^{ik\mu t} f(\mu)+O(R^{-1}),\qquad \partial_R a_R=O(R^{-2}).
\]
These estimates and the corresponding fixed-order derivatives of the outgoing symbol follow, for instance, by expanding the compact single layer in inverse radius. In detail, if $U^0$ is extended by zero in the material, $(\Delta+k^2)U^0=q\,dS$ with this normal convention. Therefore $U^0=p-S_D^+q$ by whole-space outgoing uniqueness, where $S_D^+$ uses $e^{ik|X-Y|}/(4\pi |X-Y|)$. For bounded Y the distance from $R\hat X+t e_z$ is $R+\hat X\cdot(t e_z-Y)+O(R^{-1})$ with smooth convergent expansion after removing R. Termwise angular and symbol differentiation is uniform on the compact sphere for large R. The axial symbols are smooth up to $\mu=\pm1$ by axial smoothness and evenness in the local polar radius. These facts also give Cartesian derivatives through order two of the scattered wave with leading terms obtained by multiplying by $ik n_j$ for each differentiation in the meridian and errors $O(R^{-2})$.

First compute the primitives from $\mu=-1$ to $\mu=1$ and reverse that orientation for $\mathcal I_R$. At fixed R,
\[
 \partial_\mu\Omega_\pm=-R^2(U_\pm\partial_R g-g\partial_R U_\pm),\qquad
 U_+=U,\quad U_-=\bar U,\qquad
 g=\mu(1/R-ik)e^{ikR}/R .
\]
For the plane part alone the primitives, normalized at $-1$, are exactly
\[
 \begin{split}
 \Omega_+^0&=c\left(2ik+Z_+(\mu)e^{ikR(1+\mu)}\right),&
 Z_+(\mu)&=(1-\mu)\big(ik\mu-(1+\mu)/R\big),\\
 \Omega_-^0&=\bar c\, Z_-(\mu)e^{ikR(1-\mu)},&
 Z_-(\mu)&=Z_+(-\mu).
 \end{split}
\]
This follows by direct differentiation, retaining the $1/R$ in the dipole factor. For the remaining parts the outgoing-outgoing radial Wronskian in the plus branch is $O(R^{-2})$ after multiplication by $R^2$, since the symbol derivatives of both factors are $O(R^{-2})$. In the minus branch the leading derivative is $-2ik h(\mu)e^{-ik\mu t}\bar f(\mu)$. Thus
\[
 \Omega_+=\Omega_+^0+O_{C^1}(R^{-2}),\qquad
 \Omega_-=\Omega_-^0+2B_{t,h}+O_{C^1}(R^{-1})
\]
as functions of $\mu$. Errors in the area integral are $o(1)$: when an error multiplies a large primitive derivative, integrate by parts and use the small endpoints, small error derivative and uniformly bounded primitives.

The constant inside $\Omega_+^0$ has zero imaginary contribution against the endpoint difference because $Z_+(-1)=-2ik$ and $Z_+(1)=0$. By reflection of the oscillatory coefficients, the pure contribution on the reversed arc equals
\[
 -\int_{-1}^{1}\left\{kR|Z_+|^2+\Im(\bar Z_+ Z_+')\right\}\,d\mu
 =-k^3R\int_{-1}^{1}\mu^2(1-\mu)^2d\mu+O(R^{-1}).
\]
Here the cross term of the two pieces of $Z_+$ in its squared norm is zero, and $\Im(\bar Z_+ Z_+')=O(R^{-1})$. The integral of the polynomial is $16/15$. The added minus-branch term contributes
\[
 2\Im\int_{-1}^1\overline{B_{t,h}}\,B_{t,h}'\,d\mu
   +\Im\left[\overline{B_{t,h}}\,\Omega_-^0\right]_{-1}^{1}+o(1).
\]
Indeed after integration by parts all other cross terms contain a bounded smooth coefficient against $e^{\pm ikR(1-\mu)}$ and vanish. The endpoint value $\Omega_-^0(1)=2\bar c\,h(1)$ gives the stated $2\Im M_h$. No radiation condition was assigned to the conjugate total.

Next write $S_0=kx^2/2$ for the plane stream. Uniformly on the arc
\[
 S-S_0=O(1),\qquad
 \partial_R(S-S_0)=k(1-\mu^2)\Re(e^{ikR(1-\mu)}\bar c e^{ik\mu t}f(\mu))+O(R^{-1}).
\]
Indeed the current minus $k e_z$ equals
\[
 k R^{-1}(n+e_z)\Re(e^{ikR(1-\mu)}\bar c e^{ik\mu t}f(\mu))+O(R^{-2}).
\]
Use $\partial_\mu S=-R^2\Im(\bar U\partial_R U)$ and integrate the order-R oscillation from the axis by parts in $\mu$ for the first estimate. The second follows from the radial component of the rotated current. The polynomial tensor formulas of Lemma 1 then give
\[
 T-T^0=\Re\left(e^{ikR(1-\mu)}C_1(\mu)\right)+O(R^{-1}),
 \qquad T^0=\operatorname{diag}(0,-4k^3 x)
\]
for a bounded complex matrix function $C_1$ independent of R. In fact after the square-root cancellation the only order-one differences are terms linear in the scattered wave or its first two derivatives paired with plane factors and multiplied by x. The unweighted $D_1$ term in the trace is $O(R^{-1})$. Quadratic scattered terms are $O(R^{-1})$ as well. This is an expansion of the **average** of the two tensors.

For clarity, on the circle
\[
 X=(d_\mu,-\mu)/R,\quad F_x=(2\mu^2-1)/R^2,\quad
 H=-2d_\mu^2/R^2,\quad
 L=d_\mu\mu^2(k^2/R+1/R^3).
\]
Upon integration the order-one oscillations in $T-T^0$ and $\partial_R(S-S_0)$ contribute $o(1)$ by the Riemann–Lebesgue lemma. The largest angular measure factor left over in these terms is $1/d_\mu$, which is integrable. The $S-S_0$ terms contribute $O(1/R)$ or less. Both terms of $R_b$ containing H or its radial derivative have integral $O(1/R)$, since $H/x=-2d_\mu/R^3$ and $\partial_R H/x=4d_\mu/R^4$. The remaining three plane contributions are
\[
\begin{array}{ll}
 -\tfrac12\int_{C_R} n\cdot T^0 X\,dl
     =-2k^3R\int_{-1}^1\mu^2\,d\mu,& -20 k^3R/15,\\[2mm]
 -2k^2\int_{C_R} S_0F_x n_x\,dl
     =-k^3R\int_{-1}^1(1-\mu^2)(2\mu^2-1)\,d\mu,& 12 k^3R/15,\\[2mm]
 \int_{C_R}(-L\partial_R S_0+2 S_0\partial_R L)\,dl
     =-2k^3R\int_{-1}^1\mu^2(1-\mu^2)\,d\mu+O(R^{-1}),&
 -8 k^3R/15+O(R^{-1}).
\end{array}
\]
Their sum gives the second assertion. Omitting the free-plane part of the negative-parameter tensor would change the linear term and spoil the cancellation.

# Lemma 5. Short arcs and the transverse flux

## statement

If the pressure q is nonzero and has strictly monotone phase of sign $\sigma=\pm1$, midpoint $\beta_D$, absolute span $0<\ell_D<\pi$, then on continuous wall traces
\[
 Q_D(v)=U_D^{\rm arc}(v)-\sigma A_D(v)
\]
is a strictly positive Hermitian quadratic form off zero, in the notation of the final theorem. For a single wall without a phase assumption one still has
\[
 -\int_\Gamma xab W\,dl=k^3\int_{-1}^1(1-\mu^2)|f(\mu)|^2\,d\mu .
\]

## proof

Put $u_0=\ell_D/2$ and push $x|q|v\,dl$ to the interval $[-u_0,u_0]$ by the increasing coordinate $\theta=\sigma(\arg q-\beta_D)$, using a continuous lift. Write the measure as $\lambda$. It has no atoms. Its symmetric interval energy
\[
 \tfrac12\iint\sin|\theta-\psi|\,d\lambda(\psi)\,d\bar\lambda(\theta)
\]
equals $\sigma A_D(v)$ by the order and the real part in the definition. Its moments against $\cos\theta,\sin\theta$ are respectively
\[
 X_0=e^{-i\beta_D}P_D[v]+e^{i\beta_D}V_D[v],\qquad
 Y_0=\sigma(e^{-i\beta_D}P_D[v]-e^{i\beta_D}V_D[v])/i .
\]
Match those moments by endpoint masses $a_-,a_+$ with sum $X_0/\cos u_0$ and difference $a_+-a_-=Y_0/\sin u_0$. Their energy is
$\tfrac12(\tan u_0 |X_0|^2-\cot u_0 |Y_0|^2)=U_D^{\rm arc}(v)$.
Their potential is a first harmonic on the interval and therefore orthogonal to the residual measure $\lambda'$.

The residual has both first moments zero. Set
$y_0(\theta)=\int_{\psi<\theta}\sin(\theta-\psi)d\lambda'(\psi)$
using zero extension of the measure to the line. The function is Lipschitz, supported in the closed interval by the first moments, and satisfies $y_0''+y_0=\lambda'$ in distributions. Its energy is the residual interval energy since the difference of the causal sine kernel and the symmetric one is $\sin(\theta-\psi)/2$, annihilated by the same moments. Pairing by integration by parts gives $\int(|y_0|^2-|y_0'|^2)$, also valid with endpoint atoms by approximating the continuous $H^1$ function in $H^1$ and uniformly. The Dirichlet interval inequality makes this strictly negative unless $\lambda'=0$, since the interval is shorter than $\pi$. Equality of the original energies requires the atomless measure to consist of endpoint masses, hence to vanish. Strict ordering, nonvanishing pressure and $x>0$ on the open wall then give zero trace. Complex polarization gives the Hermitian form.

For the flux, take the genuine derivative $(\partial_{x_1}+i\partial_{x_2})U=e^{i\varphi}U_x$ in three dimensions, with $\varphi$ the azimuthal angle. It kills the plane, is regular on the axis and is outgoing with far amplitude $ik e^{i\varphi}\sqrt{1-\mu^2} f(\mu)$. On the wall $U_x=a q$ and
$\partial_\nu U_x=-a{\cal H}q-b\partial_\tau q$, where $\mathcal H$ is the full surface divergence of the material normal. This follows from the normal and mixed Hessians of the Dirichlet solution. The imaginary part of the normal flux on the wall is consequently $-abW$. Integrate the conserved current of this derivative to a large sphere with the three-dimensional Sommerfeld condition. Both sides have a common factor $2\pi$ and cancellation gives the asserted identity.

# Lemma 6. A strict dipole bound and simultaneous weighting

## statement

Under the short-wall hypotheses of Lemma 5 one has (10) of the final theorem. In addition, denote its lower bound by $R_D(t)$ and the right side of the flux identity by $J_\perp$. Given a nonzero finite positive measure $\lambda$ compactly supported in $I_D$, set
\[
 A_\lambda=\int\frac{x^2}{r_t^2}\,d\lambda(t),\qquad
 B_\lambda=-\int\frac{x(z-t)}{r_t^2}\,d\lambda(t).
\]
These are functions on the wall. For any real $\xi$,
\[
 \int R_D\,d\lambda
 <2\sigma\xi J_\perp+
 \int_\Gamma |W|\sqrt{A_\lambda^2+(B_\lambda+\xi x)^2}\,dl
 \le 2\sigma\xi J_\perp+
 \ell_D\max_\Gamma |q|^2\,\max_\Gamma\sqrt{A_\lambda^2+(B_\lambda+\xi x)^2}.
\]

## proof

The single layer in Lemma 4 gives $P_D[G_t]=e^{ikt}$ inside the material. Also $P_D[G_t]-\overline{V_D[G_t]}=Z(t)$, where $Z(t)=-ik\int_{-1}^1 f(\mu)e^{ik\mu t}\,d\mu$. Indeed the difference uses twice i times the sine kernel, and the spherical exponential average is $\sin(k r)/(kr)$, with $4\pi f(\omega)=-\int_{\partial D}e^{-ik\omega\cdot X} q(X)dS_X$. Thus $V_D[G_t]=e^{-ikt}-\overline{Z(t)}$. The moments differentiate in t on the material interval because the pole stays a positive distance away locally.

The function $\delta(t)=Q_D(G_t)$ is positive. Since $Q_D$ is Hermitian with coefficients independent of t,
$\delta'=2\Re Q_D(g_t,G_t)$ for its polarized form. The traces of $g_t$ and $G_t$ are complex-linearly independent: their ratio has imaginary part $-k(z-t)/r_t$, which takes opposite signs at the two poles of the wall. Hence strict Cauchy–Schwarz gives
$Q_D(g_t)>\delta'^2/(4\delta)$.
By Lemmas 3 and 4, $A_D(g_t)=-2\Im M_h(t)-K_D(t)$. Substituting this into $Q_D(g_t)$ gives (10) with strict inequality.

Since $\sigma W=|W|$,
\[
 \sigma K_D(t)=\int_\Gamma |W|
       \left(\frac{(xa-(z-t)b)^2}{r_t^2}-b^2\right)dl .
\]
This lies between $-\int |W| b^2dl$ and $\int |W|a^2dl$. Integrating instead against $\lambda$ gives the integral of $|W|[A_\lambda(a^2-b^2)+2ab B_\lambda]$. Replacing $B_\lambda$ by $B_\lambda+\xi x$ changes the latter integral by $-2\sigma\xi J_\perp$ by Lemma 5. Use $|(a^2-b^2,2ab)|=1$ and $\int|W|\le\max|q|^2\int|\partial_\tau\arg q|=\ell_D\max|q|^2$. This proves the joint necessary bound. Its derivation is for a single short wall and gives no assertion that two oppositely ordered physical walls violate it.

# Theorem. Single-wall pressure derivative identities and a strict short-arc test

## statement
Fix $k>0$ and the coefficient-one single incident plane $p=e^{ikz}$ in $\mathbb R^3$. Let D be a nonempty bounded connected open sound-soft material invariant under rotations around the z axis and meeting that axis in its open material. Assume a connected, compact, embedded, one-sided $C^\infty$ full wall and a connected exterior. Take the physical Helmholtz total $U_D$ with zero full Dirichlet trace and three-dimensional Sommerfeld scattered wave with leading term $e^{ikR}f(\mu)/R$, $\mu=\hat X\cdot e_z$, in coordinates about the origin. On the meridian $\Gamma_D$ write $x=\rho$, use the material normal $\nu=(a,b)$, tangent $\tau=(-b,a)$ and arclength l increasing from the southern to the northern pole. Write $q=\partial_\nu U_D$, $W=\Im(\bar q\partial_\tau q)$ and
\[
 A_D(v)=\Re\int_{l_1<l_2}x_1x_2\Im(\bar q_1q_2)v_1\bar v_2\,dl_1\,dl_2.
\]
For t in the open material axis interval $I_D$ put
\[
 r_t^2=x^2+(z-t)^2,\qquad G_t=e^{ikr_t}/r_t,\qquad
 g_t=\partial_t G_t=(1/r_t-ik)((z-t)/r_t)G_t,
\]
\[
 K_D(t)=\int_{\Gamma_D} x W
 \frac{x(a^2-b^2)-2(z-t)ab}{r_t^2}\,dl .
\]
With $h(\mu)=-ik\mu$, set
\[
 B_{t,h}(\mu)=-ik\int_{-1}^{\mu}\overline{f(v)}e^{-ikvt}h(v)\,dv,\quad
 M_h(t)=\int_{-1}^1\overline{B_{t,h}}\,\partial_\mu B_{t,h}\,d\mu
          +e^{-ikt}h(1)\overline{B_{t,h}(1)} .
\]
Then
\[
 A_D(g_t)+K_D(t)=-2\Im M_h(t).                                     \tag{9}
\]

If q is everywhere nonzero with strictly monotone continuous phase of sign $\sigma$, span $0<\ell_D<\pi$ and midpoint $\beta_D$, write
\[
 P_D[v]=\tfrac12\int xqv\,dl,\quad V_D[v]=\tfrac12\int x\bar q v\,dl,\qquad
 U_D^{\rm arc}(v)=\frac{2\Re(e^{-2i\beta_D}P_D[v]\overline{V_D[v]})
         -\cos\ell_D (|P_D[v]|^2+|V_D[v]|^2)}{\sin\ell_D}.
\]
Then $\delta(t)=U_D^{\rm arc}(G_t)-\sigma A_D(G_t)>0$ and
\[
 \sigma K_D(t)>
 R_D(t):=\frac{\delta'(t)^2}{4\delta(t)}-U_D^{\rm arc}(g_t)-2\sigma\Im M_h(t).
                                                                        \tag{10}
\]
The transverse flux and the simultaneous necessary estimates of Lemmas 5 and 6 hold.

For two such coaxial axis-meeting materials with $\bar A\subset B$ and equal complete complex far fields for the same incident plane, without the short-arc or phase assumptions, one has $A_A(g_t)+K_A(t)=A_B(g_t)+K_B(t)$ for every $t\in I_A$. In the positive-radius meridian M of the shell put $u=U_A$ and $\nabla S=x(\Im(\bar u u_z),-\Im(\bar u u_x))$ with zero boundary value. If $s=\varepsilon S$ with $\varepsilon=\pm1$, define $\mathcal B(g,g)=-2\int_M x\Delta_2 s\,|g|^2dx\,dz$. Then
\[
 K_A(t)-K_B(t)=4\int_M x S
       \left\{r_t^{-6}+k^2\left(1-4(z-t)^2/r_t^2\right)r_t^{-4}\right\}dx\,dz
       =-\varepsilon\mathcal B(g_t,g_t).                              \tag{8}
\]
No claim of impossibility of such matching or of a dipole formula at a fluid pole is made.

## proof

Lemmas 3 and 4 give (9) without any short-wall assumption. Lemmas 5 and 6 give the remaining single-wall estimates, including (10). For the two materials the physical fields agree outside B by outgoing uniqueness from equal far fields. For example outside a sufficiently large sphere the difference has outgoing spherical harmonic coefficients proportional to the outgoing spherical Hankel functions, by separation in the spherical harmonic basis and Sommerfeld radiation. The zero leading coefficient in each mode forces its constant to vanish since each outgoing radial factor has nonzero leading amplitude. Continuation in the connected exterior gives equality there. Thus the inner total has zero trace on both walls and its B conormal is the physical outer pressure. Its exterior stream from the conventions vanishes on B since it is constant there and B meets the axis. Apply Lemma 2 in the shell and transfer the flat Laplacian between $L$ and S using the zero boundary jet of S. This gives (8), independently of the far-field evaluation in Lemma 4. Finally (9) has identical right sides for the two walls in common coordinates, proving the asserted equal sum.


Use AGENTS.md to verify the above proof for the statement.