Run_id: 20261218T040433Z_4decc540f5ff. Statement: Under the matched-pair physical hypotheses of the preceding dipole theorem with the same coefficient-one plane $p=e^{ikz}$, assume also that the positive-radius shell meridian M is a Jordan disk, and both material pressures are nonvanishing with strictly monotone phases from the southern to the northern pole. Let the signs be $\sigma_A=\varepsilon$ and $\sigma_B=-\varepsilon$, the absolute phase spans $\ell_A,\ell_B>0$ with $\ell_A+\ell_B<2\pi$, the midpoints $\beta_A,\beta_B$ and the oriented stream $s=\varepsilon S$ positive in M. Put
\[
 s_j=\sin\ell_j,\quad c_j=\cos\ell_j,\quad\alpha_j=e^{2i\beta_j},
 \quad C=\sin(\ell_A+\ell_B),\qquad F=s_B\bar\alpha_A+s_A\bar\alpha_B,
\]
and assume $D_*=2(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B))>0$ as supplied by the two strict free gaps. With the common physical $M_0,Z$ of the first single-wall theorem, define
\[
 b_0=e^{-2ikt}-e^{-ikt}\bar Z(t),\quad a_0=1+M_0(t),\quad
 d_j=2\Re(\alpha_j b_0)-2c_j\Re a_0+2s_j\sigma_j\Im M_0,\quad
 H=2\Re(F\bar b_0)-C(1+|b_0|^2).
\]
For $t\in I_A$ use $r=r_t$, $\zeta=(z-t)/r$ and
\[
 L(t)=\int_M x s\,\zeta/r^4,\qquad
 I(t)=\int_M x s\left\{r^{-6}+k^2(1+\zeta)(1-4\zeta)r^{-4}\right\},
 \qquad x=\rho .
\]
Then $H,d_A,d_B>0$ and
\[
 4I>
 \frac{36k^2 C}{D_*}L^2+
 \frac{D_*}{H}\left|b_0'+\frac{6ikL}{D_*}(F-Cb_0)\right|^2
 +\frac{d_A d_B}{4H}
       \left|\frac{d_A'}{d_A}-\frac{d_B'}{d_B}\right|^2 .
\]
The last summand is positive except possibly at isolated points of $I_A$. In particular it has strictly positive integral on every nondegenerate compact subinterval. This is a necessary condition including the long-wall and semicircle cases. It does not assert that a violation occurs for every candidate geometry.. Proof:
# Ordered area on a single physical wall

We work in the hypotheses of the last theorem of this part. Write $x=\rho$, $J(a,b)=(b,-a)$ and $L=\Delta_2+x^{-1}\partial_x+k^2$, with $\Delta_2$ the flat Laplacian in $(x,z)$. The material-outward pressure is $q=\partial_\nu U$. Use meridian arclength l from south to north and suppress the common azimuthal factor $2\pi$. Define
\[
 A_D(g)=\Re\int_{l_1<l_2}x_1x_2\Im(\bar q_1 q_2)g_1\bar g_2\,dl_1dl_2,\quad
 (P[g],V[g])=\tfrac12\int x(q,\bar q)g\,dl .
\]
The order is that of the generating arc even if z reverses. Indeed the orbit space of the connected smooth wall is a connected compact one-manifold, with endpoints precisely its poles (regular local graphs over the transverse plane by rotational invariance). Boundedness and an interior axial point give poles. Thus it is an interval with exactly two endpoints, bounding with the axial segment a Jordan disk in the half-plane. The truncated exterior meridian used below is also a Jordan disk. The calculations below extend the stream method in the frozen N147 and review-circle at 5edff6c380ea448135e60699fe53b33f6a944fce. We derive the exterior identities directly.

# Lemma 1. Normalization and a finite contour

## statement
On the axis off the poles, $P[G_t]=p(0,t)-U^0(0,t)$ and $V[G_t]=\overline{P[G_t]-Z(t)}$ with U extended by zero into D. Also $(P[p],V[p])=(-f(-1),-\overline{f(1)})$. On a truncated meridian, oriented clockwise with exterior normal n and tangent $Jn$, define the real stream S and the possibly complex primitives by
\[
 U=v+iw,\quad \nabla S=xJ(v\nabla w-w\nabla v),\quad
 \nabla\omega(h,g)=xJ(h\nabla g-g\nabla h),\quad
 (\beta,\gamma)=(\omega(v,g),\omega(w,g)),\quad
 \Omega_\pm=\beta\pm i\gamma.
\]
For a smooth axial Helmholtz test on this disk (also on a disk indented around a free-axis pole), the exact identity is
\[
 -2\int x\Delta_2 S |g|^2
 =\tfrac12\Im\oint(\bar\Omega_+d\Omega_+-\bar\Omega_-d\Omega_-)
       -\oint x|g|^2\partial_n S\,dl.                              \tag{3}
\]

## proof

The distributional source of $U^0$ for $\Delta_3+k^2$ is $q\,dS$. By the outgoing fundamental solution and entire outgoing uniqueness,
$U^0=p-S^+q$ with kernel $e^{ikr}/(4\pi r)$. Thus
$4\pi f=-\int e^{-ik\hat x\cdot y}q(y)dS_y$.
The kernel difference of the outgoing and incoming layers is $ik/(8\pi^2)$ times the spherical integral of $e^{ik\omega\cdot(X-y)}$, by elementary integration. Hence restricted to the axis that difference on q is Z, giving all stated moments. For later use,
\[
 4\pi\Im f(1)=\Im\int\bar q p\,dS=k\int_{\mathbb S^2}|f|^2d\omega .
\]
Indeed substitute the continuous single layer for p on the wall, use symmetry to remove the cosine kernel and the same spherical integral on the sine kernel.

The indicated gradients are exact by weighted divergence and simple connectedness. Normalize all primitives to zero at the lower end of the large semicircle. On regular axis portions they are constant. S is zero on the wall and both axes by continuity and the zero trace. Its first derivatives vanish there, and $S=O(x^2)$ by axial smoothness near a free point. Let $D_0=v\gamma-w\beta$. Directly
\[
 \nabla D_0=\gamma\nabla v-\beta\nabla w-g\nabla S,\qquad LD_0=-2g\Delta_2 S .
\]
For the latter use
$\Delta_2 S=S_x/x+2x(v_xw_z-v_zw_x)$ and
$\nabla v\cdot\nabla\gamma-\nabla w\cdot\nabla\beta
=\nabla g\cdot\nabla S-2xg(v_xw_z-v_zw_x)$.
Apply the weighted second Green identity with $\bar g$. The boundary expression $x(\bar g\,\partial_n D_0-D_0\partial_n\bar g)dl$ is
$\beta\,d\bar\gamma-\gamma\,d\bar\beta-x|g|^2\partial_n S\,dl$
because $\partial_{Jn}\omega=x(h\partial_n g-g\partial_n h)$. Taking the real part gives (3). The $D_0$ term at infinity has not been set to zero. Axis limits follow from smoothness with fixed indentations.

# Lemma 2. The axial source and its exterior correction

## statement
The two asserted identities for $G_t$ hold.

## proof

On the actual wall the integration normal is $-\nu$, so $d\Omega_\pm=x(q,\bar q)_\pm g\,dl$ in south-to-north order. From zero initial values the area contribution in (3) on this wall is precisely $A_D(g)$ by expanding the primitives. If t is in the exterior, indent by a small right semicircle of radius d about it. This arc goes from lower to upper with normal $-e_r$. Since $g=1/d+O(1)$ and $\partial_n g=1/d^2+O(1)$, the increment of $(\beta,\gamma)$ on any partial arc is
\[
 (v(0,t),w(0,t))\int_{\rm partial}x d^{-2}\,dl+O(d)
\]
with the errors of total variation $O(d)$. The increment for the whole arc tends to twice the displayed vector. Hence the limiting increments of $\Omega_\pm$ are $2U(0,t),2\bar U(0,t)$ along straight segments of zero self area. The wall increments are $2P,2V$. The ordered cross term when the wall is first equals $2\Im[(\bar P+V)U(0,t)]$, reversing sign if the source comes first. Substitution from Lemma 1 gives exactly the correction in the theorem. This computation retains the term with $\partial_n\bar g$ on the indentation.

Put $F=x|G_t|^2=x/r_t^2$. This is flat harmonic off its pole. Move the flat Laplacian in (3) onto F. The small semicircle gives no remaining S terms since $F=O(d^{-1}),\nabla F=O(d^{-2}), S=O(d^2),\nabla S=O(d)$; the volume is integrable. Thus, writing $\mathcal A_R$ for the primitive area of the **outer** arc and W for the wall expression including any correction,
\[
 W=-\mathcal A_R+\int_{\rm outer}(-F\partial_R S+2S\partial_R F)\,dl . \tag{11}
\]

On the sphere about $(0,t)$ put $\mu=(z-t)/R$, $c=e^{ikt}$. The scattered field is $R^{-1}e^{ikR}(a(\mu)+O(R^{-1}))$ with $a=e^{ik\mu t}f(\mu)$. This and all finite symbol derivatives follow by Taylor expansion of the compact single layer in $R^{-1}$ after factoring out $e^{ikR}/R$. Coefficients and bounded remainders are smooth in $\mu$ up to both endpoints by axial smoothness (smooth even functions in transverse radius are smooth in its square). One has
\[
 S=S^0+O(1),\quad S^0=kx^2/2,\qquad
 \partial_R(S-S^0)=k(1-\mu^2)\Re(\bar c e^{ikR(1-\mu)}a)+O(R^{-1}).
\]
Indeed $-\partial_\mu S=R^2\Im(\bar U U_R)$, where the cross term after removing the plane is $kR(1+\mu)\Re(\bar c e^{ikR(1-\mu)}a)+O(1)$, with bounded integral by one integration by parts. Also $\partial_R S=(1-\mu^2)\Im(\bar U\partial_\mu U)$, giving the second formula. Using $F\,dl=|d\mu|$ and $\partial_R F=-F/R$, the last integral in (11) is $-8kR/3+o(1)$ by oscillation.

Compute the primitives from $-1$ toward 1, opposite the outer traversal. Their $\mu$ derivatives are $-R^2(hg_R-gh_R)$ with $h=U,\bar U$ respectively. The plane contributions are exactly
\[
 A_+=c[2-(1-\mu)e^{ikR(1+\mu)}],\qquad
 A_-=\bar c(1+\mu)e^{ikR(1-\mu)} .
\]
After removing these, the outgoing-outgoing Wronskian gives a derivative $O(R^{-2})$, and the incoming-outgoing pairing in the minus branch gives $-2ik\bar a+O(R^{-1})$. Hence
$\Omega_+=A_++E_+$, $\Omega_-=A_-+2B_t+E_-$ with both errors and first derivatives $O(R^{-1})$ uniformly. Terms pairing errors against a fast derivative are $O(R^{-1})$ after integration by parts since the undifferentiated primitives are bounded.

For a path A and addition C, the increment in $\Im\int\bar A\,dA$ on the increasing interval is
\[
 \Im\left( \int\bar C\,dC+2\int\bar A\,dC+[\bar C A]_{-1}^1\right).
\]
The two plane areas in increasing order are $8kR/3$ and $-8kR/3$: the constant in $A_+$ pairs to a real endpoint term. For $A_-$ and $C=2B_t$ the integral against $\bar A_-$ tends to zero by oscillation, but the endpoint gives $4\bar c\bar B_t(1)$. Including orientation and the factor $1/2$ yields $\mathcal A_R=-8kR/3+2\Im M_0+o(1)$. Equation (11) proves the result.

# Lemma 3. Recovering the plane, including both ends

## statement
The plane identity holds and is invariant under shifting the axial origin.

## proof

Interchanging triangular integrations and putting $w$ equal to the positive difference in the two angles gives
\[
 M_0(t)=\int_0^2 m(w)e^{-ikwt}\,dw,\quad
 m(w)=ikf(1-w)+k^2\int_{-1}^{1-w} f(v)\bar f(v+w)\,dv.               \tag{7}
\]
Use $f_\pm=f(\pm1)$ and similarly for derivatives, $J_f=\int_{-1}^1\bar f f'$. By the optical identity $m(0)=ik\bar f_+$, while $m(2)=ik f_-$. Write $E=e^{-2ikt}$, $j=\operatorname{sign}t$. Integration by parts twice, with a third integration for the error, gives
\[
 M_0=\frac{\bar f_+-f_-E}{t}
 +\frac{(i/k)(f'_+-f'_-E)+|f_+|^2-\bar J_f-E f_-\bar f_+}{t^2}
 +O(|t|^{-3}).
\]
Indeed the second numerator is $-(m'(0)-m'(2)E)/k^2$ from (7). Similarly
\[
 \bar c Z=-\frac{f_+-f_-E}t-\frac{i(f'_+-f'_-E)}{kt^2}+O(|t|^{-3}).
\]
In the original coordinates the $r^{-2}e^{ikr}$ coefficient of the scattered field is $\Delta_{\mathbb S^2} f/(2ik)$, by equating the $r^{-3}e^{ikr}$ term in Helmholtz in the differentiable expansion of Lemma 2. At a pole this is $ij f'_j/k$. Thus with $d_+=1,\ d_-=E$,
\[
 U(0,t)\bar c=1+d_j(j f_j/t+ij f'_j/(kt^2))+O(|t|^{-3}).
\]
For clarity, in $M_0+j(U\bar c)(2-\overline{\bar c Z})$ the first-order coefficients at the two ends are respectively
$2(f_++\bar f_+)-f_-E-\bar f_-\bar E$ and $f_-E+\bar f_-\bar E$.
The second-order coefficients, omitting the common $-\bar J_f$, are
\[
\begin{array}{ll}
 +:&(i/k)(3f'_+-\bar f'_+-f'_- E+\bar f'_-\bar E)
          +2|f_+|^2-2\Re(E f_-\bar f_+),\\
 -:&(i/k)(f'_++\bar f'_++f'_- E-\bar f'_-\bar E)
          +|f_+|^2-|f_-|^2 .
\end{array}
\]
Hence both ends give the same imaginary coefficient $2\Re f'_+/k+\Im J_f$. On the wall $|t|e^{-ik|t|}G_t$ converges uniformly to $e^{-ijkz}$ and the real quadratic form is invariant under conjugation. Apply the exterior version of Lemma 2 to obtain the plane formula. No interior limit to infinity is used.

Under $f\mapsto e^{ik(\mu-1)h}f$ the two terms on the right of that formula change by $4h\Im f_+$ and $-2kh\int|f|^2$, which cancel.

# Checks on incidence and scale

For a nonzero smooth axial Herglotz density H with convention $\int_{\mathbb S^2}H(\omega)e^{ik\omega\cdot X}d\omega$ added to p, write the two radial coefficients about the source as $a_+,a_-$ in $R^{-1}e^{\pm ikR}$. They are
\[
 a_+=e^{ik\mu t}(f_{\rm sc}(\mu)+2\pi H(\mu)/(ik)),\qquad
 a_-=-2\pi e^{-ik\mu t} H(-\mu)/(ik).
\]
These follow by integrating in the direction cosine around the observation direction, with smooth circle averages and endpoint values $2\pi H(\pm\mu)$ after including translation phases. Repeated integration by parts gives differentiable remainders (smooth dependence in the observation direction follows by local rotations and smoothness at the poles). Define $B_+(\mu)=-ik\int_{-1}^{\mu}a_-$ and $B_-(\mu)=-ik\int_{-1}^{\mu}\bar a_+$. In (3) the two primitive corrections are now $2B_+$ and $2B_-$. The stream estimates used in (11) still give the same limiting subtraction: interference with either radial phase has linear angular phase of slope of modulus $kR$, and products of two radial terms are bounded in $\partial_\mu S$ and $O(1/R)$ in $\partial_R S$. In the plus area the constant $2c$ now contributes, and the endpoint subtracts half that cross contribution. Explicitly the corrected interior right side becomes
\[
 2\Im\left\{\int\bar B_+dB_+ +\bar c B_+(1)
           -\int\bar B_-dB_- -\bar c\bar B_-(1)\right\}.
\]
This identifies the additional incoming term without treating a mixed field as the incident plane.

For a centered ball of radius b, $y=kb\to0$, write $v=z/b$ on the sphere. Then
\[
 b e^{iy} q(v)=1+3iyv+O(y^2)
\]
uniformly. For detail, project the plane onto Legendre polynomials. Its radial coefficients are $(2n+1)i^n j_n(kr)$ by integrating the Rodrigues formula by parts (the resulting integral is $j_n(y)=y^n\int_{-1}^1(1-v^2)^n e^{iyv}dv/(2^{n+1} n!)$). The outgoing radial solutions are
\[
 h_n(y)=(-i)^{n+1}e^{iy}y^{-1}\sum_{l=0}^n i^l (n+l)!/[l!(n-l)!(2y)^l].
\]
These solve the radial equation by substitution. The Wronskian $j_n h_n'-j_n'h_n=i/y^2$ follows from its radial equation and the leading coefficients $y^n/(2n+1)!!$ and $-i(2n-1)!!/y^{n+1}$ at zero. Matching each mode gives coefficients of $bq$ equal to $-i(2n+1)i^n/(y h_n(y))$. The ratio of successive magnitudes from l to $l-1$ in the finite sum is $2yl/((n+l)(n-l+1))\le y$, so for small y the reciprocal of $|yh_n|$ is at most $2y^n/(2n-1)!!$. Using $|P_n(v)|\le1$ on this interval, the tail from $n=2$ is uniformly $O(y^2)$ and the two initial terms give the expansion. Now $x\,dl=b^2dv$ and the ordered integral of $v_2-v_1$ over $-1<v_1<v_2<1$ is $4/3$. Hence $A_D(G_0)=4y+O(y^2)$ and $A_D(p)=b^2(4y+O(y^2))$ as claimed by the scale check.

# Theorem. Single-wall physical integrals

## statement
Let D be any bounded connected three-dimensional sound-soft open material, invariant under rotations about the z axis and meeting that axis, with connected exterior and smooth compact connected embedded one-sided boundary. For fixed $k>0$ use only the incident wave $p=e^{ikz}$ of coefficient one. Let U be its exterior Helmholtz total with zero full Dirichlet data and Sommerfeld outgoing scattered wave of amplitude f in $e^{ikr}/r$ units, $\mu=\hat x_z$. With the ordered form $A_D$ in the conventions above define
\[
 B_t(\mu)=-ik\int_{-1}^\mu\overline{f(v)}e^{-ikvt}\,dv,\quad
 M_0(t)=\int_{-1}^1\bar B_t B_t'\,d\mu+e^{-ikt}\bar B_t(1),\qquad
 Z(t)=-ik\int_{-1}^1 f(v)e^{ikvt}\,dv .
\]
For $G_t=e^{ikr_t}/r_t$, $r_t^2=\rho^2+(z-t)^2$, one has
\[
 A_D(G_t)=-2\Im M_0(t) \qquad(t\in I_D),
\]
where $I_D$ is the axial material interval. At an exterior axis point add $2\eta\Im[U(0,t)(2e^{-ikt}-\bar Z(t))]$ to the left side, with $\eta=1$ to the north, $-1$ to the south. Moreover
\[
 A_D(p)=-\frac4k\Re f'(1)-2\Im\int_{-1}^1\bar f f'\,d\mu .
\]
No phase, spectral or nesting hypotheses are imposed. These are single-obstacle identities.

## proof

Lemmas 1–3 prove the identities with the actual physical field, independent of whether any second wall exists.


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
 4k^2 F_{xx}-x^{-1}\Delta_2 H+x^{-2}H_x
  =(4k^2+x^{-2})F_{xx}-3x^{-3}F_x+3x^{-4}F .
\]
Indeed the second term of the divergence integrand is $-H\operatorname{div}(\nabla S/x)$. Its integral is the integral of $-S\operatorname{div}(\nabla H/x)$ plus the boundary integral of $(S\partial_n H-H\partial_n S)/x$. Here $\Delta_2 H=2F_x/x^2-2F/x^3$ by harmonicity of F, while $H_x=F_{xx}-F_x/x+F/x^2$. Thus the second-derivative term in the expanded coefficient has positive sign. Direct differentiation also gives $\operatorname{div}(\nabla H/x)=-8x/r^6$. Substituting F before passing to the axis gives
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



# A positive additional term from the two separate physical walls

We now combine the two preceding single-wall calculations. In this part $h_t$ is a normalized field, distinct from the angular multiplier $h(\mu)$ of (9). The volume L and I below are scalar integrals, distinct from the local density L used in the dipole proof. A reference for the comparison without the extra term is review-jet/manuscript.md, (16), in research/cb3d-n2ax-20261217 at commit 5edff6c380ea448135e60699fe53b33f6a944fce. We rederive all the matrix calculations for the present test pair.

## Definitions for this part

Use the matched pair and angular assumptions in the last theorem. Every Hermitian form has first argument linear. On $t\in I_A$ let
\[
 h_t=e^{-ikt}G_t,\qquad u_t=\partial_t h_t=e^{-ikt}(g_t-ikG_t),\qquad
 b_0=e^{-2ikt}-e^{-ikt}\bar Z(t),\qquad a_0=1+M_0(t).
\]
Here $u_t$ is a test, not a derivative of the scattering solution. The two physical moments of a test in the span of these columns agree on the walls. By the layer calculation in the preceding dipole proof they are
\[
 (P[h_t],V[h_t])=(1,b_0),\qquad (P[u_t],V[u_t])=(0,b_0').
\]
The two columns are independent on each wall since the ratio $g_t/G_t$ has distinct imaginary parts at the poles.

For $j=A,B$, put $s_j=\sin\ell_j$, $c_j=\cos\ell_j$, $\alpha_j=e^{2i\beta_j}$. Write the Hermitian expressions
\[
 N_j(v)=2\Re(\bar\alpha_j P[v]\overline{V[v]})-c_j(|P[v]|^2+|V[v]|^2),
 \qquad E_j(v)=N_j(v)-s_j\sigma_j A_j(v).
\]
In particular if $s_j\ne0$, set $Q_j=E_j/s_j$. For a long arc this is an algebraic definition, without assuming positivity. Define
\[
 d_j=2\Re(\alpha_j b_0)-2c_j\Re a_0+2s_j\sigma_j\Im M_0.
\]
For the sum use
\[
 a=s_A s_B,\quad C=\sin(\ell_A+\ell_B),\quad
 F=s_B\bar\alpha_A+s_A\bar\alpha_B,\quad
 D_*=2\big(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B)\big),\quad
 H=2\Re(F\bar b_0)-C(1+|b_0|^2).
\]
The scalar H here is distinct from the geometric factor in the stress integration. The hypothesis $D_*>0$ is precisely the sign supplied by the two free-axis gaps: if those lengths are $g_-,g_+$ with $2(\beta_B-\beta_A)=\pm(g_+-g_-)$ modulo $2\pi$ and $g_-+g_+=2\pi-\ell_A-\ell_B$, then $D_*=4\sin g_-\sin g_+$. The center relation follows by listing, in clockwise order starting at the B south pole, the lower gap, the A sweep, the upper gap and the reversed B sweep. The signed angle of the inner derivative acquires a shift of $\pi$, invisible in the doubled angle. Reversing the common phase orientation only changes the sign of the center difference.

# Lemma S1. The physical quantities on each wall

## statement

One has $d_j=E_j(h_t)$, and $H=s_Bd_A+s_Ad_B$. Neither $d_A$ nor $d_B$ may be assigned a different scale at individual t. In fact if they are positive on the material interval their ratio is nonconstant on every open subinterval.

## proof

From $B_t(1)=-\bar Z$ we get $2\Re M_0=|Z|^2-2\Re(e^{-ikt}Z)$, hence
\[
 |b_0|^2=1+2\Re M_0 .
\]
This holds on the entire real line. The first single-wall formula gives $A_j(h_t)=-2\Im M_0$ on the simultaneous material interval and yields $d_j=E_j(h_t)$. Equivalently, writing $\Delta_j=\sigma_j\ell_j$ and $\xi_j=e^{2i\beta_j-i\Delta_j}$,
\[
 d_j=-2\Re\left(e^{i\Delta_j}(a_0-\xi_j b_0)\right).
\]
This calculation divides by no sine. The identity for H follows from $\sigma_A=-\sigma_B$.

For clarity, the integral defining $M_0$ gives
\[
 M_0(t)=\int_0^2 m(w)e^{-ikwt}\,dw,\qquad
 m(w)=ik f(1-w)+ k^2\int_{-1}^{1-w} f(v)\overline{f(v+w)}\,dv.
\]
The double integral arises by writing the two ordered directional variables as v and $v+w$. The endpoint term supplies the first summand. We have $m(0)=ik\overline{f(1)}\ne0$. Indeed on either wall $p=S_j^+q_j$, and
\[
 \Im\int_{\partial j}\bar q_j p\,dS
    =4\pi\Im f(1)=k\int_{\mathbb S^2}|f|^2\,d\omega
\]
by symmetry of the cosine kernel and the spherical exponential average for the sine kernel in the single layer. The scattered amplitude cannot vanish identically since the total has zero trace and p does not, by outgoing uniqueness. Thus $2\Im f(1)=k\int_{-1}^1 |f|^2$ is positive.

Suppose now that $d_A=r_0d_B$ on an open interval with $r_0>0$. Use the real-analytic expressions defining $d_j$ to extend the identity to all real t. The Fourier measures in the convention $e^{-ikwt}$ have an atom at $w=2$ of coefficient $\alpha_j$ from $b_0$, and one at $w=0$ of coefficient $-2c_j$. All terms involving Z or $M_0$ here have integrable densities. By uniqueness of Fourier transforms of compactly supported measures, $\alpha_A=r_0\alpha_B$, $c_A=r_0c_B$, so $r_0=1$ and $\alpha_A=\alpha_B$. Equal cosines together with the strict bound on the sum of spans then give $\ell_A=\ell_B<\pi$. The opposite signs force $\Im M_0(t)=0$ on the whole real line. A real Fourier transform of a measure with integrable density supported on $[0,2]$ has conjugate-symmetric density, so this would force $m=0$ almost everywhere and hence $m(0)=0$ by continuity. This contradiction uses the nonzero optical amplitude and the fixed incident atom.

# Lemma S2. Shell and interval algebra

## statement

On the span of $h_t,u_t$,
\[
 {\cal B}(v,w)=-2\int_M x\Delta_2s\, v\bar w
    =\sigma_A A_A(v,w)+\sigma_B A_B(v,w).
\]
Moreover
\[
 {\cal B}(h_t,h_t)=0,\quad {\cal B}(u_t,h_t)=-6ikL,\quad
 {\cal B}(u_t,u_t)=-4I,
\]
using I and L in the final theorem. Each short wall gives a positive definite $Q_j$ on these columns. On a long wall $Q_j$ is strictly positive on some nonzero combination of the two columns. At a semicircle $\sigma_j A_j(v)<0$ for a nonzero combination with $V[v]+e^{-2i\beta_j}P[v]=0$.

## proof

For the shell identity use the two primitives of the dipole proof for the physical shell restriction and any test v in this span. The shell meridian is a disk, the source lies in A and the angle order is along the actual walls. With normalization at the southern B pole the pair of primitive differentials on A is $xv(\Re q_A,\Im q_A)\,dl$ from south to north. On B it is $-xv(\Re q_B,\Im q_B)\,dl$ in the reverse traversal, with positive arclength measure. The common first moments imply opposite integrated vectors. In the area expression the contribution from the constant vector carried from A to B has zero real value, since the determinant of a complex vector with its conjugate is imaginary. The axes have constant primitives and zero boundary stream gradient. Thus the real Green identity of the dipole proof gives $-2\int_M x\Delta_2 S |v|^2=A_A(v)-A_B(v)$. Multiply by $\varepsilon$ and polarize.

Set $\zeta=(z-t)/r_t$ and $r=r_t$. In the product formula for $\Delta_2(xv\bar w)$ of the dipole proof, use
\[
 |h_t|^2=r^{-2},\quad u_t\bar h_t=\zeta/r^3-ik(1+\zeta)/r^2,\quad
 |u_t|^2=\zeta^2/r^4+k^2(1+\zeta)^2/r^2 .
\]
The radial-angular differentiation rule there gives, after division by x, respectively
$0,\ 3ik\zeta/r^4,\ 2r^{-6}+2k^2(1+\zeta)(1-4\zeta)r^{-4}$.
Moving the flat Laplacian twice by parts using the zero boundary jet of s proves the three entries.

The short-wall assertion is Lemma 5 of the dipole proof. For $\pi<\ell_j<2\pi$, the two endpoint masses still interpolate both moments independently, with energy $N_j/s_j$. Their cross term with the residual still vanishes. The residual energy is $\int(|y_0|^2-|y_0'|^2)$ for the causal primitive on the interval as in that lemma. Thus $Q_j$ equals its negative. The mapping from tests in the two-column span to these primitives is injective: a vanishing primitive would leave only endpoint masses for an atomless wall measure, forcing zero wall trace, impossible for a nonzero combination. Impose one linear orthogonality to the first Dirichlet sine on the interval. A nonzero combination survives, and on it the second Dirichlet frequency $2\pi/\ell_j>1$ gives strict positivity of $Q_j$. This argument does not make the invalid long-arc upper-bound inference.

For $\ell_j=\pi$ the condition in the lemma means that the centered cosine moment is zero. Match the sine moment by endpoint masses. They have zero energy and their potential is proportional to the centered cosine, so the cross term vanishes. For the remaining primitive the Dirichlet estimate is now non-strict. Equality forces a first sine mode, whose extension by zero has $(\partial_\theta^2+1)$ supported on the endpoints. Hence the original measure would consist only of endpoint masses, again excluded. This proves strict negativity on the stated kernel.

# Lemma S3. Accounting for the two separate Schur complements

## statement

For every $t\in I_A$, all of $H,d_A,d_B$ are positive. Write $h=h_t,\ v=u_t,\ \tau_0={\cal B}(v,h)=-6ikL$. Define
\[
 {\cal R}=-{\cal B}(v,v)
 -\frac C{D_*}|\tau_0|^2
 -\frac{D_*}{H}\left|b_0'-\frac{F-Cb_0}{D_*}\tau_0\right|^2.
\]
Then
\[
 {\cal R}>\frac{d_A d_B}{4H}
       \left|\frac{d_A'}{d_A}-\frac{d_B'}{d_B}\right|^2 .
\]

## proof

Write $N=s_B N_A+s_A N_B$. Direct expansion gives
\[
 N(w)=2\Re(FP[w]\overline{V[w]})-C(|P[w]|^2+|V[w]|^2),\quad
 |F|^2-C^2=aD_*,\quad |F-Cb_0|^2=aD_*-CH.
\]
First suppose $a\ne0$. The algebraic sum $Q=Q_A+Q_B=N/a-\mathcal B$ satisfies $Q(h)=H/a$. If both walls are short then $H>0$ by strict positivity. If one wall is long then $a<0$, $C<0$ by the sum of the spans and $|F|<-C$ because $D_*>0$. Hence $H>0$ since $P[h]=1$. Now $Q(h)<0$ and the short-wall value is positive, giving a strictly negative long-wall value. Consequently $d_j=s_j Q_j(h)>0$ in either case. Put
\[
 \delta_j=Q_j(h),\qquad z_j=Q_j(v,h).
\]
Each wall has
$Q_j(v)-|z_j|^2/\delta_j>0$.
For the short one this is strict Cauchy–Schwarz. For the long one the matrix has a negative direction h and a positive direction by Lemma S2, so its determinant is negative and division by $\delta_j<0$ gives the strict inequality.

Using $P[v]=0,V[v]=b_0'$ and the displayed identities above gives
\[
 Q(v)-\frac{|Q(v,h)|^2}{Q(h)}
 =-{\cal B}(v,v)-\frac{C}{a}|b_0'|^2
   -\frac{|\overline{(F-Cb_0)}\,b_0'-a\tau_0|^2}{aH}
 ={\cal R}.
\]
The scalar identity
\[
 \frac{|z_A|^2}{\delta_A}+\frac{|z_B|^2}{\delta_B}
 -\frac{|z_A+z_B|^2}{\delta_A+\delta_B}
 =\frac{d_A d_B}{H}\left|\frac{z_A}{\delta_A}-\frac{z_B}{\delta_B}\right|^2
\]
uses $\delta_A\delta_B/(\delta_A+\delta_B)=d_A d_B/H$, positive also for one long wall. The sum of the two separate strict inequalities therefore bounds $\mathcal R$ strictly from below by the displayed right side. Taking the real part inside the modulus as a lower estimate and using $2\Re z_j=\delta_j'$ proves the claim for these spans.

Finally suppose one wall L has span exactly $\pi$ and denote the short one by J. In this paragraph L labels a wall only. Put $\eta=e^{-2i\beta_L}$. Then
\[
 C=-s_J,\qquad F=s_J\eta,\qquad
 d_L=|b_0+\eta|^2,\qquad H=s_Jd_L .
\]
On the kernel $V[w]+\eta P[w]=0$ the short bound equals
$N_J(w)/s_J=-D_*|P[w]|^2/s_J$ by substitution. For a nonzero combination in this kernel, Lemma S2 gives
\[
 {\cal B}(w,w)<-D_*|P[w]|^2/s_J .
\]
Thus h cannot be in the kernel by its null value. It follows that $d_L,H>0$, and $d_J>0$ by the short-wall inequality.

Take $\lambda=b_0'/(b_0+\eta)$ and $w=v-\lambda h$, a nonzero combination in the kernel. Direct expansion using $P[w]=-\lambda$ gives
\[
 \begin{split}
 {\cal R}
 &=-{\cal B}(v,v)+2\Re(\bar\lambda\tau_0)-D_*|\lambda|^2/s_J\\
 &=N_J(w)/s_J-{\cal B}(w,w)
   =Q_J(w)-\sigma_L A_L(w).
 \end{split}
\]
The first identity uses $|F-Cb_0|^2=-CH$ at $a=0$. The second summand $-\sigma_L A_L(w)$ is positive. Also
\[
 Q_J(w)>\delta_J|\lambda-z_J/\delta_J|^2,
\]
where the short symbols have the same definitions as before. This follows by expanding the square and retaining the strict short Schur complement. Since $\Re\lambda=d_L'/(2d_L)$, $\Re(z_J/\delta_J)=d_J'/(2d_J)$ and $\delta_J=d_J d_L/H$, the desired bound follows directly without any deformation of walls.

# Theorem. An additional physical term in the two-wall derivative estimate

## statement
Under the matched-pair physical hypotheses of the preceding dipole theorem with the same coefficient-one plane $p=e^{ikz}$, assume also that the positive-radius shell meridian M is a Jordan disk, and both material pressures are nonvanishing with strictly monotone phases from the southern to the northern pole. Let the signs be $\sigma_A=\varepsilon$ and $\sigma_B=-\varepsilon$, the absolute phase spans $\ell_A,\ell_B>0$ with $\ell_A+\ell_B<2\pi$, the midpoints $\beta_A,\beta_B$ and the oriented stream $s=\varepsilon S$ positive in M. Put
\[
 s_j=\sin\ell_j,\quad c_j=\cos\ell_j,\quad\alpha_j=e^{2i\beta_j},
 \quad C=\sin(\ell_A+\ell_B),\qquad F=s_B\bar\alpha_A+s_A\bar\alpha_B,
\]
and assume $D_*=2(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B))>0$ as supplied by the two strict free gaps. With the common physical $M_0,Z$ of the first single-wall theorem, define
\[
 b_0=e^{-2ikt}-e^{-ikt}\bar Z(t),\quad a_0=1+M_0(t),\quad
 d_j=2\Re(\alpha_j b_0)-2c_j\Re a_0+2s_j\sigma_j\Im M_0,\quad
 H=2\Re(F\bar b_0)-C(1+|b_0|^2).
\]
For $t\in I_A$ use $r=r_t$, $\zeta=(z-t)/r$ and
\[
 L(t)=\int_M x s\,\zeta/r^4,\qquad
 I(t)=\int_M x s\left\{r^{-6}+k^2(1+\zeta)(1-4\zeta)r^{-4}\right\},
 \qquad x=\rho .
\]
Then $H,d_A,d_B>0$ and
\[
 4I>
 \frac{36k^2 C}{D_*}L^2+
 \frac{D_*}{H}\left|b_0'+\frac{6ikL}{D_*}(F-Cb_0)\right|^2
 +\frac{d_A d_B}{4H}
       \left|\frac{d_A'}{d_A}-\frac{d_B'}{d_B}\right|^2 .
\]
The last summand is positive except possibly at isolated points of $I_A$. In particular it has strictly positive integral on every nondegenerate compact subinterval. This is a necessary condition including the long-wall and semicircle cases. It does not assert that a violation occurs for every candidate geometry.

## proof

Lemmas S2 and S3 give the inequality and the positivity of the denominators. By Lemma S1 the logarithm of the ratio $d_A/d_B$ is real analytic and nonconstant on every open subinterval. Its derivative can only vanish at isolated points. This proves the strict integrated improvement. The term containing the ratio uses the two separate physical wall values, which the sum alone cancels. Neither the nonconstant-ratio argument nor the normalized first moment may be carried over by keeping these same expressions in the presence of an added illumination.


Use AGENTS.md to verify the above proof for the statement.