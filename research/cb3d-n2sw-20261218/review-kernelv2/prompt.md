Run_id: 20261218T035713Z_65db9ff3d57a. Statement: Take the three-dimensional sound-soft problem at any fixed $k>0$, $p=e^{ikz}$ of coefficient one, with compact connected smooth embedded one-sided complete walls, bounded connected open materials with connected own exteriors, $\overline A\subset B$, and A rotationally invariant about the z-axis and meeting it in open material. The scattered fields are three-dimensional Sommerfeld outgoing with first term $e^{ikr}f/r$. For the hypothetical complete complex far-field match with exactly one lower axial Dirichlet eigenvalue, counted with multiplicity, use the following conditional shell inputs. B is coaxial and meets the axis. Each wall meridian is a simple pole-to-pole arc. The original pressure $q_D$ in the material normal never vanishes, and its phase from south to north is strictly monotone with sign $\sigma_D$, where $\sigma_B=-\sigma_A$, $\sigma_A=\varepsilon$. The spans obey $\ell_A+\ell_B<2\pi$. Use the shell stream and boundary direction conclusions of the frozen baseline for the inner-data recovery: the inner current stream S normalized to vanish on A vanishes on the full shell meridian boundary, $\varepsilon S>0$ in the open meridian, and the inner total has no zeros on the two intervening open axial segments.

The following are exclusion tests for this match, with K, $L_f$, $dJ_D$ and (K2) defined above.

1. If $\ell_B\le\pi$ and K is nonnegative on B and strictly positive on an open patch, $\sigma_A L_{f_A}\ge0$ excludes matching. The source points here need only belong to $I_B$. The candidate B geometry and span for the test may be recovered from A as in Lemma K1. For a common combination with all $t_j\in I_A$, if K is nonnegative and strictly positive on an open patch on each wall, the match is excluded whenever both spans are at most $\pi$. This includes the neighborhoods of Lemma K2 even where no one-point or plane kernel separately works.
2. For this geometric subclass require that the common coordinate origin used in (K2) belongs to the open material A (hence also B), as in Lemma K3. Fix $a,e$ as in Lemma K3 and constants $0<d_0\le2$, $0<\gamma_0\le1$. For all sufficiently large $R_A,R_B$, with a threshold depending only on these four constants, a match as above is excluded if both walls satisfy (K2) with their respective R and the following restriction holds on the one wall D with $\ell_D>\pi$, if any. Its real signed density $dJ_D$ is nonnegative on $|x(P)-x(Q)|<d_0$ and
\[
 \int_{|x(P)-x(Q)|\le d_0/2}dJ_D
 \ \ge\ \gamma_0\int_{P<Q}|dJ_D|,
\]
where both integrals are over ordered pairs. With both spans at most $\pi$ this extra restriction is empty. With a long A the restriction uses its actual pressure, and no pressure mass estimate is needed on B. In this geometric class each individual point kernel with interior axial source changes sign on its own wall.

No coverage of arbitrary phase spans and arbitrary geometries together is asserted.. Proof:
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


Here (1) and (2) denote respectively the interior monopole and plane formulas in the preceding theorem.

# Signed source combinations on a full meridian

This part uses the one-body formulas (1) and (2) for the same physical amplitude, in one fixed coordinate system. We use the conditional shell conclusions stated in the last theorem. The open meridian of a wall is ordered by arclength from south to north, even if its height folds. A pair $P<Q$ refers only to this order. Write $r_t(P)=\sqrt{\rho(P)^2+(z(P)-t)^2}$. In formulas for spherical directions on a wall we take the coordinate origin on the common axis and use $x(P)=z(P)/r_0(P)$, distinct from the spectral variable $\mu$ of the far field. No assumption that $x$ is an injective coordinate is made.

# Lemma K1. A physical sign test, and the part independent of incidence

## statement
For real coefficients $\lambda_j,\lambda_p$ and finitely many $t_j\in I_D$ put
\[
 \begin{split}
 K(P,Q)&=\lambda_p\cos(k(z(P)-z(Q)))+
  \sum_j\lambda_j\frac{\cos(k(r_{t_j}(P)-r_{t_j}(Q)))}{r_{t_j}(P)r_{t_j}(Q)},\\
 L_f&=\lambda_p\left(-\frac4k\Re f'(1)
                 -2\Im\int_{-1}^1\bar f f'\right)
                 -2\sum_j\lambda_j\Im M_0(t_j).
 \end{split}
\]
Here $M_0$ is formed from f as in (1). If the physical full pressure is nonzero throughout and has strictly monotone phase of sign $\sigma_D$ and span in $(0,\pi]$, and K is nonnegative on every ordered pair and positive on an open patch, then $\sigma_D L_f>0$. For two walls of opposite phase orientations with these spans, a common such combination with $t_j\in I_A$ rules out matching.

## proof

Write
\[
 dJ_D(P,Q)=\sigma_D\rho(P)\rho(Q)\Im(\overline{q_D(P)}q_D(Q))\,dl_P\,dl_Q
 \quad(P<Q).
\]
The real part of the product of two traces of any one of the indicated tests is the corresponding real kernel. Thus the single-wall formulas give
\[
 \sigma_D L_f=\int_{P<Q}K(P,Q)\,dJ_D(P,Q).                       \tag{K1}
\]
In the stated range the oriented phase difference on any pair in the open meridian is strictly between 0 and $\pi$. Hence the density is strictly positive there. This proves the sign test, including the semicircle. It holds for **signed** coefficients if the resulting kernel has the stated property. The test using the value of $L_f$ on just one short or semicircular wall does not require the companion wall to have that phase span. In particular, with $\sigma_B=-\sigma_A$, $\ell_B\le\pi$, and a certified K on B, $\sigma_A L_{f_A}\ge0$ excludes matching. This use of the actual single-body far data requires the physical identities and the common amplitude.

In contrast, for a common kernel with both spans at most $\pi$, the contradiction between the two signs does not require any formula at infinity. Indeed the whole meridian identity of review-circle at the frozen baseline gives zero for each individual plane and axial monopole with no free-axis atom here. In the ordered sine formula the real cross term vanishes because the two first-moment vectors are opposite. On A the clockwise shell order runs south to north and on B it is reversed. The normal sign on A cancels in each within-wall determinant, and the common orientation adjustment multiplies both determinants by $\varepsilon$. Thus the real diagonal is $\varepsilon(A_A-A_B)$ for each probe. The equality of the two ordered expressions also follows this way for any real linear combination of their diagonals. This reasoning still applies if a long wall is separately shown to have positive integral in (K1), without using any far-field interpretation. It uses exactly the oriented shell/order and null-form hypotheses.

The one-body test can be implemented from the inner data under the stated shell hypotheses. For precision, in the exterior meridian of A use the component of $\{\varepsilon S_A>0\}$ adjacent to an interior point of its open wall, with the stream normalized to vanish on A. The stream is single-valued there: the rotationally regular current form is closed and the positive-radius exterior of a single pole-to-pole crosscut is simply connected. The latter follows by truncating with sufficiently large axis-centered half-disks, in which the outer region of the crosscut is a Jordan disk. If the hypothesized match exists, M is exactly that component, since M is connected, has that strict sign and its relative boundary in the exterior meridian lies on B, where $S_A=0$. Its relative boundary gives the open B meridian. The poles are the nearest exterior axial zeros on either side of $I_A$, by the absence of zeros on the two free open intervals and the nonvanishing pressures at both ends. At those poles the B pressures are the signed axial derivatives of the inner total with signs $-,+$ respectively. The sign of the B phase sweep and its span in $(0,2\pi)$ then recover that span from its endpoint directions. This is the conditional recovery in review-sweep, Lemma 9. It does not assert that any such stream component boundary has zero total field. In particular a sign failure in (K1) on the recovered B with $\ell_B\le\pi$ excludes the hypothesized match using inner data, without a pressure trace on the open B arc as input.

# Lemma K2. A three-source combination beyond every single source

## statement
For any $k>0$ take two concentric oblate spheroids with common axis, polar semiaxes $b_B>b_A>\pi/(4k)$ and equatorial semiaxes $R_D=b_D+\pi/(2k)$ for $D=A,B$. There exist $h\in(0,b_A)$ and $\gamma>0$ such that
\[
 K=K_0-\gamma(K_h+K_{-h}),\qquad
 K_t(P,Q)=\frac{\cos(k(r_t(P)-r_t(Q)))}{r_t(P)r_t(Q)}
\]
is strictly positive on the entire square of each closed meridian. The conclusion holds in a sufficiently small Hausdorff neighborhood of each meridian with the same coefficients, provided the three sources remain in both materials. These neighborhoods contain strictly nested smooth examples on which no individual interior axial point kernel is nonnegative everywhere on its own wall, and the plane kernel fails as well.

## proof

On each reference meridian the minimum and maximum distances to the origin occur only at the poles and at the equator respectively. Thus $K_0$ is nonnegative, vanishing only on pole-equator pairs and their reverses. Take
$0<h<\min(b_A/2,\pi/(4k))$ and let $e_D=\sqrt{R_D^2+h^2}-R_D\in(0,h)$. At the north pole paired with the equator one has
\[
 K_h+K_{-h}=
 \frac{1}{\sqrt{R_D^2+h^2}}
 \left(-\frac{\sin(k(h+e_D))}{b_D-h}
       +\frac{\sin(k(h-e_D))}{b_D+h}\right)<0.
\]
This uses $0<k(h-e_D)<k(h+e_D)<\pi/2$. Reflection gives the same inequality at the other pole. On relative neighborhoods of all zeros, $K_h+K_{-h}<0$. On the compact complement in the two meridian squares $K_0$ is bounded below by a positive number, and $K_h+K_{-h}$ is bounded. Taking a common sufficiently small positive $\gamma$ proves strict positivity everywhere. The compact positive margin persists under small Hausdorff perturbations by uniform continuity away from the three sources.

Now increase both equatorial semiaxes by the same sufficiently small positive amount, keeping the polar semiaxes fixed. These legal spheroids are strictly nested. On either wall, for any $|t|<b_D$, the equatorial distance is at least the new equatorial semiaxis and the nearer polar distance is $b_D-|t|$. Thus the distance oscillation exceeds $\pi/(2k)$. By continuity of distance on a connected arc, some pair has phase difference strictly between $\pi/2$ and $\pi$. The plane fails by $2kb_D>\pi/2$ and the same continuity argument in height. The diagonal is positive in all cases, so a negative scalar multiple alone cannot repair the sign. This example demonstrates strict improvement of the geometric kernel test. No spectral crossing or pressure aperture is attributed to the reference spheroids.

# Lemma K3. Uniform angular concentration by finitely many axial probes

## statement
Choose dimensionless numbers
\[
 \pi<a<9\pi/8,\qquad
 0<e<\min\{(a-\pi)/4,\,(\pi/2-4a/9)/2\},
 \qquad m_*=\cos(4a/9+2e)>0.
\]
Consider closed pole-to-pole wall meridians with the origin in the material and the following radial bound for a wall-dependent dimensionless $R$:
\[
 |k r_0(P)-R-a\,x(P)^3|\le e\qquad\text{on the entire wall}.          \tag{K2}
\]
Given $L\ge0$ and $\eta>0$, there are finitely many fixed real shifts $s_j$ and real coefficients $\lambda_j$, and a finite $R_{\min}$, common to every such wall with $R\ge R_{\min}$, so that $t_j=s_j/k$ lie in the material and
\[
 m_* e^{-L u^2}-\eta
 \ \le\ \frac{R^2}{k^2}\sum_j\lambda_j K_{t_j}(P,Q)
 \ \le\ e^{-L u^2}+\eta,\qquad u=x(P)-x(Q).                       \tag{K3}
\]
No sorting of wall points by x is required. For sufficiently large R in (K2) every one-point interior kernel separately changes sign, as does the plane kernel.

## proof

For $x,y\in[-1,1]$, $u=x-y$ and $v=(x+y)/2$,
\[
 a(x^3-y^3)=a(u^3/4+3uv^2),\qquad |v|\le1-|u|/2 .
\]
For fixed u the midpoint of this range is
\[
 \Psi(u)=a\left(u^3/4+\tfrac32 u(1-|u|/2)^2\right).
\]
The half-width is at most $4a/9$ by maximizing $\frac32 a|u|(1-|u|/2)^2$ on $[-2,2]$. Thus for the two actual wall distances at P and Q,
\[
 |k(r_0(P)-r_0(Q))-\Psi(u)|\le 4a/9+2e<\pi/2.
\]
The real part of $e^{ik(r_0(P)-r_0(Q))}e^{-Lu^2-i\Psi(u)}$ lies between $m_* e^{-Lu^2}$ and $e^{-Lu^2}$.

For completeness, the continuous function $E(u)=e^{-Lu^2-i\Psi(u)}$ on $[-2,2]$ can be approximated uniformly to within $\eta/2$ by $\sum_j\lambda_j e^{-is_j u}$ with real coefficients. Extend it linearly to zero at $u=\pm3$, then periodically with period 6. The extension has $E(-u)=\overline{E(u)}$. The nonnegative trigonometric polynomials
\[
 F_n(u)=n^{-1}\left|\sum_{j=0}^{n-1}e^{ij\pi u/3}\right|^2
\]
have mean one over the period by orthogonality. They tend uniformly to zero off any fixed neighborhood of zero within $[-3,3]$ by the finite geometric sum. Consequently $\frac16\int_{-3}^3 F_n(v)E(u-v)\,dv$ converges uniformly to E by uniform continuity and splitting the integral at such a neighborhood. These convolutions are finite trigonometric sums with real coefficients by the conjugate symmetry. Thus the approximating shifts can be chosen from $(\pi/3)\mathbb Z$ in dimensionless units.

Set $T=\max_j|s_j|$, $Y=k r_0(P)$, $d_j(P)=k r_{t_j}(P)$ and $U=R-a-e-T>0$. The material poles have distance at least $(R-a-e)/k$ from the origin, so the sources lie inside its axial interval. Direct rationalization gives
\[
 0\le d_j(P)-(Y-s_jx(P))
  =\frac{s_j^2(1-x(P)^2)}{d_j(P)+Y-s_jx(P)}
  \le\frac{T^2}{2U}.
\]
Since $U\le d_j\le R+a+e+T$, one has
$|R^2/(d_j(P)d_j(Q))-1|\le(R/U)^2-1$ (use $(1-v)^{-2}+(1+v)^{-2}\ge2$ for $0\le v<1$). Using that cosine is 1-Lipschitz, the scaled sum differs from
\[
 \Re\left(e^{ik(r_0(P)-r_0(Q))}\sum_j\lambda_j e^{-is_j u}\right)
\]
by at most
\[
 \sum_j|\lambda_j|\left((R/U)^2-1+T^2/(2U)\right).
\]
This tends to zero uniformly as R increases with the finite sum fixed. Choose $R_{\min}$ large enough that it is below $\eta/2$. This proves (K3) on the entire continuum.

Finally, if some individual interior axial point with $s=kt$ had nonnegative kernel everywhere, the continuous distance would have scaled oscillation at most $\pi/2$. The two polar distances require $|s-a|\le\pi/4+e$. Hence $|s|\le T_0=a+\pi/4+e$. There are open-wall points with $x=1/2$ and $x=-1/2$ by continuity between the poles. By the same rationalization, the scaled difference of distances at the second point minus the first is at least
\[
 s-a/4-2e-\frac{T_0^2}{2(R-a-e-T_0)}
 \ \ge\ 3a/4-\pi/4-3e-\frac{T_0^2}{2(R-a-e-T_0)}.
\]
Its limiting lower bound exceeds $\pi/2$ because $e<(a-\pi)/4$. Increasing $R_{\min}$ gives the contradiction for every interior t. The two pole heights differ by at least $(2R-2e)/k$, so the plane kernel fails as well. None of these estimates requires a radial graph. Nonempty families of smooth strictly nested wall geometries satisfying (K2) are obtained, for example, from two radial graphs $kr_0=R_D+a x^3$ with $R_B>R_A$ sufficiently large. Such graphs are smooth at the poles since x is the axial coordinate on the unit sphere. This exhibits the geometric conditions but does not assert physical pressure or shell spectral properties of these examples.

# Theorem. Single-wall exclusions and signed combinations beyond the one-point range

## statement
Take the three-dimensional sound-soft problem at any fixed $k>0$, $p=e^{ikz}$ of coefficient one, with compact connected smooth embedded one-sided complete walls, bounded connected open materials with connected own exteriors, $\overline A\subset B$, and A rotationally invariant about the z-axis and meeting it in open material. The scattered fields are three-dimensional Sommerfeld outgoing with first term $e^{ikr}f/r$. For the hypothetical complete complex far-field match with exactly one lower axial Dirichlet eigenvalue, counted with multiplicity, use the following conditional shell inputs. B is coaxial and meets the axis. Each wall meridian is a simple pole-to-pole arc. The original pressure $q_D$ in the material normal never vanishes, and its phase from south to north is strictly monotone with sign $\sigma_D$, where $\sigma_B=-\sigma_A$, $\sigma_A=\varepsilon$. The spans obey $\ell_A+\ell_B<2\pi$. Use the shell stream and boundary direction conclusions of the frozen baseline for the inner-data recovery: the inner current stream S normalized to vanish on A vanishes on the full shell meridian boundary, $\varepsilon S>0$ in the open meridian, and the inner total has no zeros on the two intervening open axial segments.

The following are exclusion tests for this match, with K, $L_f$, $dJ_D$ and (K2) defined above.

1. If $\ell_B\le\pi$ and K is nonnegative on B and strictly positive on an open patch, $\sigma_A L_{f_A}\ge0$ excludes matching. The source points here need only belong to $I_B$. The candidate B geometry and span for the test may be recovered from A as in Lemma K1. For a common combination with all $t_j\in I_A$, if K is nonnegative and strictly positive on an open patch on each wall, the match is excluded whenever both spans are at most $\pi$. This includes the neighborhoods of Lemma K2 even where no one-point or plane kernel separately works.
2. For this geometric subclass require that the common coordinate origin used in (K2) belongs to the open material A (hence also B), as in Lemma K3. Fix $a,e$ as in Lemma K3 and constants $0<d_0\le2$, $0<\gamma_0\le1$. For all sufficiently large $R_A,R_B$, with a threshold depending only on these four constants, a match as above is excluded if both walls satisfy (K2) with their respective R and the following restriction holds on the one wall D with $\ell_D>\pi$, if any. Its real signed density $dJ_D$ is nonnegative on $|x(P)-x(Q)|<d_0$ and
\[
 \int_{|x(P)-x(Q)|\le d_0/2}dJ_D
 \ \ge\ \gamma_0\int_{P<Q}|dJ_D|,
\]
where both integrals are over ordered pairs. With both spans at most $\pi$ this extra restriction is empty. With a long A the restriction uses its actual pressure, and no pressure mass estimate is needed on B. In this geometric class each individual point kernel with interior axial source changes sign on its own wall.

No coverage of arbitrary phase spans and arbitrary geometries together is asserted.

## proof

The first item is Lemmas K1 and K2, with (1) and (2) for the true far field. In particular the first one-body test uses a common amplitude but does not extend (1) to any point outside the material on which it is applied. The choice $t_j\in I_B$ does not require $t_j\in I_A$ when only the B formula is used.

For the second item choose $L\ge0$ so large that
\[
 \gamma_0 m_* e^{-Ld_0^2/4}>e^{-Ld_0^2}.
\]
Choose $\eta>0$ below $m_*e^{-4L}$ and small enough that
\[
 \gamma_0(m_*e^{-Ld_0^2/4}-\eta)> e^{-Ld_0^2}+\eta .
\]
Apply Lemma K3 with the same shifts and coefficients to both walls. Then the kernel with these coefficients and $\lambda_p=0$ is positive everywhere on both meridian squares. On any wall of span at most $\pi$, the integral in (K1) is strictly positive. If a long wall occurs, put $N_D=\int_{P<Q}|dJ_D|>0$, positive by the nonconstant strictly monotone phase on the open wall. Its negative density occurs only on $|u|\ge d_0$. The scaled integral of K against this density over all ordered pairs has lower bound
\[
 \frac{R_D^2}{k^2}\int K\,dJ_D
 \ge \{\gamma_0(m_* e^{-Ld_0^2/4}-\eta)-(e^{-Ld_0^2}+\eta)\}N_D>0 .
\]
Both wall integrals are thus positive despite opposite signs of $\sigma_D$. This contradicts the common value in (K1). As explained in Lemma K1, this last comparison for the same source set is already a shell obstruction. It does not by itself distinguish the pure plane from a changed illumination with all the same shell properties. The formulas involving $L_{f_A}$ on only the other wall do distinguish the stipulated physical far-field data.


Use AGENTS.md to verify the above proof for the statement.