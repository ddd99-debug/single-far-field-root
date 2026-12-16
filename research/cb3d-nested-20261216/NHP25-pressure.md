# NHP25. Pressure labels extending to infinity and ordered crossings from the two sides

This note assumes the physical axial nesting hypothesis and uses N178 and N180. It gives an actual coordinate from an exposed wall to infinity, and a test of purity within those coordinates. It does not prove incompatibility of the two physical wall traces.

Use the true total wave $U$ and choose an ordinary height $t$ with the two faces transverse to all walls and away from the poles, $L=\pi/k$, $t<z<t+L$ and $\eta=\sin k(z-t)$. Write $(\rho,z)$ in that order. A signed meridian coordinate at the axis is used only through the physical even extension. Suppose $B$ meets the open strip. Denote by $E$ the unbounded connected part of its positive-radius exterior in that strip. Only the outer wall arcs bordering $E$ will receive the global labels below. The shell comparisons keep all its pieces. The comparison incidence in the last section is a smooth angular addition to the unit plane, not a change of the target.

## 1. A global outer coordinate

The height span of $B$ is strictly greater than $L$. In fact the shell field is a nonzero Dirichlet eigenfunction, since otherwise the original inner total would vanish on a fluid open set. Extend the shell mode by zero through both complementary regions. The one-dimensional Dirichlet bound on the full height interval gives
$k^2\|U\|^2\ge (\pi/\operatorname{span}_z B)^2\|U\|^2+\|\nabla_\perp U\|^2$,
with the norms here taken for that extension. The last term is strictly positive by bounded support.

Consequently the accessible exterior $E$ in the half-strip has no hole. To see this in a large rectangular truncation, the closed meridian material is connected and reaches outside the strip. This follows from projection of the connected body to $(\rho,z)$, using axial symmetry. Its union with the complement of the open rectangle is connected. Any other fluid component has its boundary on that union, so taking just the exterior component keeps the complement connected. The transverse sections are finite, by compactness and the regular face assumption. The physical meridian consists of a smooth embedded curve, with an orthogonal meeting at an axial endpoint. Its intersections with the rectangular sides give piecewise smooth boundaries with no pinches. Thus the exterior boundary away from the artificial distant face is one chain from the remote bottom to the remote top. This reasoning works also if the inner material does not meet the axis. It does not imply absence of holes in a compact shell component.

Let $H=H_B$ be the positive solution of N180 on $E$, with zero traces on the two faces and on the wall. Put $h=H/\eta$ and define a real primitive $R$ by
\[
 a=\rho\eta^2/k,\qquad
  dR=-a h_z\,d\rho+a h_\rho\,dz .                                    \tag{1}
\]
Here and below the last formula, equivalently $dR=a*dh$ with $*df=-f_z\,d\rho+f_\rho\,dz$, fixes the convention. The form is closed since $\operatorname{div}(\rho\eta^2\nabla h)=0$. Normalize $R=0$ on the remote lower face. Along a true wall use the material-outward normal $\nu$ and $\tau=(\nu_z,-\nu_\rho)$. On the outer chain directed from bottom to top the tangent on such a wall is $-\tau$. Thus
\[
       \partial_{-\tau}R=\rho\eta\,\partial_\nu H/k>0 .
\]
On each open planar face interval or free-axis segment $R$ is constant.

These assertions include continuity up to transverse rims. For example in a large fixed cylindrical truncation $H\le C\eta$ by comparison with $C\eta$ on the outer cylinder and the zero wall data, using the nonnegative slab form of N180. Away from the horizontal faces $H$ is smooth up to the wall. Near a transverse rim take balls of radius a small fixed multiple of the distance to the nearer face, with a Dirichlet boundary estimate in smooth wall charts where necessary. The preceding bound gives bounded first derivatives on that scale. This also holds in ordinary three-dimensional charts at regular axis points. The formula
$\nabla R=(\rho/k)(\eta'H-\eta H_z,\eta H_\rho)$
now gives the claimed continuity and constants. The normalization of N180 shows that
\[
 \begin{split}
  h&=\log\rho+c_B+O(e^{-b\rho}),\\
  R&=R_\infty(z)+O(e^{-b\rho}),\qquad
  R_\infty(z)=k^{-1}\int_t^z\eta(\zeta)^2d\zeta,\qquad
  C=R_\infty(t+L)=L/(2k).                                          \tag{2}
 \end{split}
\]
The positive $b$ may be decreased to absorb polynomial factors. Uniform bounds here, including $h_\rho=1/\rho+O(e^{-b\rho})$ near the ends of the distant cylinder, follow from the higher sine modes in N180: division of $\sin(nk(z-t))$ by $\eta$ costs at most $n$, absorbed by the exponential decay. In particular $R_z>0$ there at every open-strip point. The chain has values from 0 to $C$ in nondecreasing order. Let $\mathcal P$ be the finite set of its constant face and axis values, including 0 and $C$.

**Claim.** The map $(R,h)$ is injective in $E$, with nonzero Jacobian there. It takes values in $0<R<C,\ h>0$. For each $x\in(0,C)\setminus\mathcal P$ the full vertical line $(x,v)$, $0<v<\infty$, belongs to the image and runs from a unique true wall point to the unique limiting height $z_\infty(x)=R_\infty^{-1}(x)$ at the remote end. Only on the lines with $x\in\mathcal P$ is a missing portion possible. No graph structure of the physical walls is assumed.

Indeed $R$ solves $\operatorname{div}(a^{-1}\nabla R)=0$ locally inside. The compact truncations and the strong maximum principle give the strict bounds. For a regular value $x\notin\mathcal P$ its level in a sufficiently large truncation has one endpoint on a genuine wall and one on the distant face. The regular level set is compact in that truncation, avoiding all other boundaries. There are no cycles, since $h$ is strictly monotone along a connected regular level of $R$ with its gradient orientation for $h$. This gives a single full level with $h$ running from 0 to infinity. Such regular labels are dense by Sard's theorem, applied on compact exhaustions.

An interior critical point would have local multiplicity at least two. For details $h$ is real analytic away from the faces and axis by the constant-coefficient three-dimensional equation for $H$. Its first nonconstant homogeneous Taylor term of degree $n$ at the point satisfies the planar harmonic equation by the conductivity equation. At a critical point $n\ge2$. The corresponding term of $R$ is its harmonic conjugate times $a$ evaluated at the point. On a small circle the leading pair is nonzero with absolute winding $n$, so nearby regular pairs have at least $n$ preimages there by ordinary local degree. One can take their first coordinate to be a regular label outside $\mathcal P$, contradicting uniqueness. With no critical points the local inverse theorem also excludes two different preimages of an exceptional pair, by perturbation to a regular label. At each interior nonconstant wall portion the map is regular up to $h=0$ by the boundary point lemma. Finally (2) gives
\[
               z=z_\infty(x)+O_x(e^{-b\rho})                        \tag{3}
\]
on the remote part of each ordinary labeled curve, parameterized there by $\rho$.

## 2. The actual pressure is the initial slope, and the two face levels can be varied independently

Put $v=U/\eta$ complex and $P=P_t$ from N178, on the same outer determination. Use the normalization of that note on the remote part. Then
\[
              dP=e^{-ikt}a*dv .
\]
Writing $v_0=e^{-ikt}v$, we have on the full coordinate image
\[
              P_R=(v_0)_h,\qquad P_h=-a^2(v_0)_R.                   \tag{4}
\]
At $h=0$ on a regular wall interval,
\[
       v_0=0,\quad P_h=0,\quad
       \frac{dP}{dR}=\frac{e^{-ikt}q_B}{\partial_\nu H_B}.           \tag{5}
\]
The $h$ in (4) is a coordinate. The factor $a$ is evaluated at that same physical point. Formulas (4) follow by resolving the two gradients along $\nabla R,\nabla h$. Neither formula is a uniformly elliptic assertion at either horizontal face.

Choose a real projection direction $\theta$ with $\cos\theta\ne0$. Use
\[
 u=\Re(e^{-i(kt+\theta)}U),\quad Q=\Re(e^{-i\theta}P),\quad
 q_u=\Re(e^{-i(kt+\theta)}q_B).
\]
For any real $c$ let $Q_c=Q-cR$ and $v_c=(u-cH)/\eta$. Then $dQ_c=a*dv_c$ and on the wall $\partial_{-\tau}Q_c=\rho\eta(q_u-c\partial_\nu H)/k$. This shift only tests the actual solution and the slab harmonic function. The full prescribed illumination is unchanged.

For almost every $r_0\in\mathbb R$ consider the intersection of the pressure graph $(R,Q)$ with
$Q=r_0+cR$. Let $W_+$ and $W_-$ count intersections on the true accessible wall arcs, according as $q_u-c\partial_\nu H$ is positive or negative. For each open face interval $I$ with its own constant $R_I$, count all solutions on it of
\[
                     Q(\rho,z)=r_0+cR_I .                          \tag{6}
\]
Collect them in $F_+$ and $F_-$ according to the sign of $u$. Then
\[
 \boxed{\quad F_+-W_+=F_--W_-
        =\#\{(\rho,z)\in E: Q_c=r_0,\ u=cH\}\ \ge0 .\quad}          \tag{7}
\]
In particular the remote bottom and top target levels in (6) are $r_0$ and $r_0+cC$, independently variable. The intermediate levels on all other faces are the corresponding fixed convex combinations. Equation (7) holds for every fixed $c$ and almost every $r_0$, hence almost every pair of remote levels. It also holds at every regular choice satisfying the exclusions in the proof.

To prove this, the remote behavior $Q_c=(\cos\theta)\rho^2/2+O(1+|c|)$ holds uniformly by N178 and (2), including for smooth mixed comparisons. Hence a finite level cannot escape. Exclude the critical values in the interior and on each open side by Sard, and the values at corners and on all free-axis intervals. On a planar face the radial derivative of $Q_c$ is $\rho u$ on the bottom and $-\rho u$ on the top. Thus every remaining endpoint there has $v_c\to+\infty$ or $-\infty$ according to the sign of $u$. Every wall endpoint has $v_c=0$ and inward derivative of the sign counted above. Each level segment, oriented by $\nabla v_c$, is strictly increasing in $v_c$. There is no loop, no segment joining two wall points, and no other endpoint. A wall point of sign $+$ therefore uses exactly one positive face endpoint, and a negative point one negative endpoint. Each remaining segment has one endpoint of each sign and exactly one interior zero of $v_c$. This proves (7). All counts are finite by compactness and regularity.

There is also a pointwise refinement of the hull. The triple $(R,\Re P,\Im P)$ belongs to the closed convex hull of the triples on the faces, and at every positive-radius point of $E$ or genuine open wall it is in the ordinary interior. For a supporting linear functional use $\Re(e^{-i\theta}P)-cR$ or $R$ alone. The compact maximum argument is that of N178 with the harmonic field replaced by $u-cH$ in the Neumann primitive. A constant projection would imply $u=cH+d\eta$ on $E$ for real $c,d$, impossible by the logarithmic term if $c\ne0$, and by the physical wall and nonzero incident projection if $c=0$. On a free-axis interval not reaching a horizontal face the expansion in N178 applies to $u-cH$, which vanishes at both wall endpoints. This rules out an extra extremum there. At infinity the only additional issue is $\cos\theta=0$. The upper limiting envelope of the oscillatory part is a constant times $|\cos k(z-t)|$, plus an affine constant from the chosen primitive. As a function of $R_\infty$, this absolute cosine is convex: the second derivative off its central zero is $k^4|\cos k(z-t)|/\eta^4$, with an upward derivative jump at that zero. Its sum with $-cR_\infty$ attains its maximum at an end. The same assertion holds for the mixed comparison since its two bounded opposite radial oscillations have the same cosine factor. Both end bounds are available as limits on the faces. This proves the hull statement by separation and the strict version by the boundary point lemma. In particular when there are just two contributing face labels, conditioning on $R=x$ fixes the relative convex weights $1-x/C,x/C$ instead of allowing arbitrary proportions.


For an additional curvature restriction take $\cos\theta>0$ and any open interval $J\subset(0,C)\setminus\mathcal P$. On that interval
\[
                j(x)=\min_{v\ge0}Q(R=x,h=v)
\]
is finite and strictly concave. The minimum is attained because $Q=(\cos\theta)\rho^2/2+O(1)$ grows uniformly at infinity, and $h$ is bounded on each fixed bounded-radius part by the comparison used in §1. On a closed subinterval compare $Q$ with the affine interpolant in $R$ of the two endpoint minima. The difference is nonnegative on the two labeled edges and on a sufficiently distant $h$-cut, and has zero normal derivative on the physical wall. The maximum principle and boundary point lemma give strict positivity at every intermediate label, including the wall. This proves strict concavity, since each minimum is attained. Moreover if $\Phi(x)=Q(x,0)$ equals $j(x)$ then $\Phi''(x)\le0$. Indeed (4) gives $Q_{hh}(x,0)=-a^2 Q_{RR}(x,0)$ because $(v_0)_R=0$ at the smooth wall. A boundary minimum with $Q_h=0$ has $Q_{hh}\ge0$. No global identification of the pressure curve with the lower envelope is justified.

## 3. The same wall seen from both banks

Take the exterior and shell primitives to agree on a chosen common open arc of the accessible outer wall. In a shell component with no period use the whole component. If a period is present use a real projection annihilating it when possible, or cut and include both bank traces. For the unshifted level $Q=r_0$ and each ordinary crossing of that arc with $q_u\ne0$, there is a single oriented curve continuing into both banks. When it meets no cut, its endpoints must be
\[
\begin{array}{c|cc}
 &\text{shell face}&\text{exterior face}\\ \hline
q_u>0&u<0&u>0\\
q_u<0&u>0&u<0.
\end{array}                                                        \tag{8}
\]
No other point of either true wall can be met by that curve. Distinct ordinary crossings at the same level use distinct endpoints on each side. The scalar $u/\eta$ runs through the whole real line exactly once, with zero at the common pressure label.

Indeed the full field of $A$ is defined across $B$ and has the true matching derivative there. The gradient of $Q$ is nonzero there, and $u/\eta$ has nonzero normal derivative. Thus the two pieces are the same level curve by the implicit function theorem. In the compact shell every level component at a regular value has the same monotonicity as in §2, with inward derivatives $-q_u/\eta$ at $B$ and $\partial_{\nu_A}u/\eta$ at $A$. The exclusion of free-axis values and corner values again removes those endpoints. This proves (8), with the same orientation test for every available inner wall point. In particular the outer crossing count in (7) at $c=0$ has to be supported also by the opposite face signs in the shell, after allocating the necessary endpoints to the inner wall.

If a cut is needed in the shell, endpoints on it have the actual value $u/\eta$ and are counted as terminal possibilities on both traces of $Q$. One may still conclude that a departing increasing piece at $u/\eta=0$ requires a strictly positive endpoint, and likewise for a decreasing piece. No claim of two infinite endpoints is made when a cut is encountered. A projection annihilating the period that also has $\cos\theta=0$ needs separate attention on the unbounded side: one may keep a remote truncation and its endpoints, or use levels outside the bounded remote envelope. The unshifted argument requires no $H_B$ on the shell. Its extension through a whole shell is not assumed.

At ordinary exposed crossings there is also a sign with the actual logarithmic weights of N180 on the accessible side. Put $v_u=u/\eta$ and use the real potential
\[
     d\Xi=h\,dQ-v_u\,dR=\frac{\rho}{k}*(H\nabla u-u\nabla H)
\]
with the vector in the last expression viewed as a one-form. The current is closed by the two physical equations and is exact on $E$. It has constant trace on each wall arc. On an open bottom or top face interval its radial derivative is respectively $\rho g_B^-u/k$ or $-\rho g_B^+u/k$, since the tangential derivative of $R$ vanishes to higher order there. Take a $Q_c$ segment from a wall point $p_0$ to a face point $e$. On it $d\Xi=-v_c\,dR$, so
\[
         \Xi(e)-\Xi(p_0)=\int_{p_0}^{e}(R-R_I)\,dv_c.               \tag{9}
\]
In the integration by parts $v_c=0$ at $p_0$ and $(R-R_I)v_c\to0$ at the face, since $h$ is smooth there, $R-R_I=O(\operatorname{dist}^3)$ by (1) and $v_c=O(\operatorname{dist}^{-1})$. If $R_I=0$ the sign is strictly the sign of $q_u-c\partial_\nu H$ at $p_0$. If $R_I=C$ it is the opposite sign. Formula (9) uses the actual endpoints from (7), not an arbitrary choice of truncating radius on a face. For a bounded face interval with an intermediate label the integral need not have one sign.

## 4. The level of precision needed at the far end of the pressure labels

There is an exact single-plane distinction along the ordinary wall labels, but no sign contradiction from (7)–(9) is known. For a label $x$ define $z(x,\rho)$ by $R=x$ at sufficiently large radius. Consider the following condition on the physical wave at that label. There exist $b_x>0$ and a holomorphic function $A_x$ near $t'=0$ such that
\[
 \rho e^{-ik\rho}(U-p)(\rho,z(x,\rho))
            = A_x(1/\rho)+O(e^{-b_x\rho}) .                        \tag{10}
\]
Within the class of the unit plane with an arbitrary smooth axial incident addition, (10) at **two distinct ordinary wall labels** is equivalent to the absence of that addition. The plane is prescribed and is subtracted at the actual observation point.

First, (3) allows one to replace $z(x,\rho)$ by the constant $z_\infty(x)$ in (10), reducing $b_x$ if necessary. All physical first derivatives of the residual are bounded remotely by the compact outgoing layer formula and the smooth angular integral. At fixed height, the outgoing scattered part times $\rho e^{-ik\rho}$ is holomorphic at inverse transverse radius zero. For any fixed source point in the compact layer, the square root of the squared distance divided by $\rho$ is holomorphic there with value one, and the distance minus $\rho$ is holomorphic as well. This holds uniformly in the source, also for the needed source derivatives. The true outgoing part therefore always contributes a holomorphic function in (10). This proves the assertion in the pure case.

For the converse remove that outgoing part and write the additional entire wave as
\[
         V(x)=\int_{\mathbb S^2}e^{ik\omega\cdot x}\,g(\omega)\,dS_\omega,
\]
where $g$ is smooth and axial. At the fixed height $z_0=z_\infty(x)$ the function $f(y)=V(y,0,z_0)$ on the whole real line is even, and its Fourier transform is supported in $[-k,k]$ by the displayed integral. For $y>0$ condition (10) would give
\[
       f(y)=e^{iky}A(1/y)/y+O(e^{-b y}/y).
\]
If $A$ has first nonzero coefficient $a_n$ at order $n$, then $y^n f(y)=a_n e^{iky}/y+O(y^{-2})$ on the positive tail. The Fourier transform of $y^n f$ vanishes on $\xi>k$, since multiplication by a polynomial preserves spectral support. However the positive tail contributes
\[
        a_n\int_{y_0}^\infty e^{-i(\xi-k)y}\frac{dy}{y}
                   =-a_n\log(\xi-k)+O(1)
                   \quad(\xi\downarrow k).
\]
This estimate follows by integrating to $1/(\xi-k)$, bounding the difference from 1 in the exponential there by $(\xi-k)y$, and using integration by parts afterwards. The negative tail by evenness has phase with frequency $\xi+k$, bounded here, while the remainders and finite core are integrable. The conditional oscillatory integrals give the distributional transform on $\xi>k$ since they converge uniformly on its compact subsets. This contradicts its vanishing. Hence the holomorphic function $A$ vanishes identically. The remaining exponential decay gives a Fourier transform holomorphic on a strip about the real axis, so compact frequency support forces $f=0$ identically. Axial invariance gives zero throughout the plane of height $z_0$.

For $0<\mu<1$ the two-dimensional transverse Fourier densities of this last restriction are proportional on the circle of radius $k\sqrt{1-\mu^2}$ to
\[
               e^{ik\mu z_0}g(\mu)+e^{-ik\mu z_0}g(-\mu).
\]
Here the proportionality factor is nonzero, by projection of the two smooth hemispheres to the transverse disk. At two distinct ordinary labels the heights $z_0$ are distinct. The two equations have nonzero determinant except at isolated $\mu$ by the sine of the height difference times $k\mu$. Continuity therefore gives $g=0$ everywhere, as claimed.

## 5. The exact mixed test and the open step

R998 gives a genuine matched pair for a unit atom and a nonzero smooth axial density supported in a belt $0<\alpha\le\omega\cdot d\le\beta<1$. The geometry, pressure labels, crossings and signs of §§1–3 hold for that physical pair. The hypotheses of the construction are used only for this countertest. Scaling from unit wavenumber dilates the lengths by $1/k$. The corrected incident integral on such a belt is smaller than every negative power of $\rho$ for bounded $z$, with any prescribed finite number of derivatives. Indeed the phase $\omega\cdot x$ has no stationary points on that support for directions approaching the equator. Integration by parts on the sphere with its tangential phase gradient divided by its squared length gives arbitrary inverse powers of $|x|$. Thus at every ordinary pressure label the comparison wave satisfies the full expansion in powers of $1/\rho$ of its own outgoing scattered component in (10). All finite orders and even the common formal analytic series are available. In contrast it cannot satisfy the exponentially accurate (10) at even one ordinary label: in the last transverse Fourier formula the strictly positive belt has just one hemisphere, so vanishing on one such plane would force $g=0$.

The countertest does not assert that its two pressure functions or its exact face traces coincide with those of a pure experiment. It shows why the double-sided oriented comparison, the ordered pressure slopes with their actual positive logarithmic weights and a radiation rule based only on all polynomial orders in these strips still allow a real mixed pair. An argument using the exact data would have to control the remainder at the calibrated end, or supply a different constraint that forces an incompatibility. The comparison here does not yet show why the two walls could not coexist with (10).
