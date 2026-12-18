Run_id: 20261218T040358Z_6b855ee16ce6. Statement: Take any single body in the first theorem with nonvanishing pressure and strictly monotone continuous phase of sign $\sigma$, span $0<\ell<2\pi$ and southern value $\phi_S$. For any real finite combination of point kernels with sources in its material axis interval and possibly the plane kernel as in Lemma L1, let $K,L_f,W(P)$ be the real kernel, physical scalar and computable complex vector defined there. Assume K is nonnegative on its entire meridian square, positive on the diagonal on the open arc. If $\ell>\pi$, require also $W(P)$ in the closed cone of angles $[\ell-\pi,\pi]$ including zero for every meridian point P. Then $\sigma L_f>0$. For a single interior source with radial phase oscillation at most $\pi/2$, the long-arc cone check reduces to its two distance extrema.

Consequently for a physically matched pair with opposite pressure order under the frozen conditional doublet hypotheses, a violation of this strict sign on B excludes matching, even for a long B, with inputs obtainable from the inner field as specified below. Separately, if a single common combination using sources in $I_A$ has K nonnegative on the entire square of the **union** of the two meridians and positive on a relatively open rectangle of positive-radius points, matching with the specified boundary order is impossible with no further aperture restrictions or cone check. For this last assertion assume explicitly that the clockwise angle of the oriented shell-normal pressures runs in order on disjoint wall arcs of one circle as in Lemma L2. No claim that such a kernel always exists is made.. Proof:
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


# The long arc and a circle average

# Lemma L1. A real kernel and a vector computable without open-wall pressure

## statement
Let $g_j$ be a finite list from $G_t$ with $t\in I_D$ and p, and $\lambda_j$ real, of either sign. For meridian points P and Q put
\[
 K(P,Q)=\sum_j\lambda_j\Re(g_j(P)\bar g_j(Q)),\quad
 L_f=\sum_j\lambda_j A_D(g_j)
\]
with the latter evaluated by the two far-field expressions of the first theorem. Put $T_+(v)=v$, $T_-(v)=\bar v$ and
\[
 W(P)=T_\sigma\left(
 e^{-i\phi_S}\sum_j\lambda_j
   (P_D[g_j]\overline{g_j(P)}+\overline{V_D[g_j]}g_j(P))\right),
\]
where $P_D,V_D$ are the two moments of Lemma 1. The first assertion of the last theorem holds.

## proof

Write $\theta(Q)=\sigma(\phi(Q)-\phi_S)$ with the physical pressure phase lift $\phi$, so $\theta$ increases from zero to $\ell$. Write $d\lambda_0=x|q|\,dl$, a positive measure of full support without atoms. Expanding the two moments gives
\[
 W(P)=\int K(P,Q)e^{i\theta(Q)}d\lambda_0(Q).
\]
Thus this vector is known from the far field, the trial wall geometry and the southern phase. In particular before rotation and possible conjugation the single point term of unit weight is
\[
 (2e^{ikt}\cos(kr_t(P))-Z(t)e^{ikr_t(P)})/r_t(P).
\]
The plane term is $-f(-1)\bar p(P)-f(1)p(P)$. No approximation by a reversed incident wave is used.

Now $\sigma L_f$ is the integral against $d\lambda_0(P)$ of
\[
 J(P)=\int_{Q>P}\sin(\theta(Q)-\theta(P))K(P,Q)d\lambda_0(Q)
\]
in meridian order. At $0<\theta(P)<\ell$ with $\theta(P)\ge\ell-\pi$, this is strictly positive by the diagonal and continuity. The only case left is $0<\theta(P)<\ell-\pi$, which is possible only on a long wall. Then $\theta(P)<\pi$. Including all Q in the inner integral gives $\Im(e^{-i\theta(P)}W(P))\ge0$ by the cone condition. The added part at $Q<P$ is strictly negative, by the sign of the sine there and positive diagonal. Thus $J(P)>0$ in this case too. This proves the strict sign.

For one source and the stated distance oscillation, the kernel is nonnegative and has positive diagonal. Multiplying W by $r_t(P)$ leaves a fixed real linear map of $(\cos(kr_t(P)),\sin(kr_t(P)))$. Each such pair is a nonnegative linear combination of the extremal pairs, by the sine interpolation formula on an interval of length at most $\pi/2$ (a constant pair needs only itself). The closed cone is convex, proving the two-point test.

# Lemma L2. Circular distance kernel

## statement
For a matched pair as in the last theorem, let $\Theta$ traverse the two wall arcs of the oriented shell direction clockwise. Explicitly use the directions of $-T_\varepsilon(q_A)$ from south to north and $T_\varepsilon(q_B)$ from north to south. Assume they are strictly increasing in this traversal with disjoint images on a single circle and $\sigma_A=\varepsilon=-\sigma_B$. Extend $d\lambda_0$ to the disjoint union by the same rule on each wall. For every common combination of Lemma L1 with point sources in $I_A$,
\[
 0=\iint \frac{(\pi-r)\sin r}{2\pi}\,
      K(P,Q)\,d\lambda_0(P)d\lambda_0(Q),                          \tag{22}
\]
where r is the shorter circular distance of $\Theta(P),\Theta(Q)$.

## proof

For each individual test g the two first harmonics of $g\,d\lambda_0$ in the oriented angle vanish by the common moments of Lemma 1. The complex-valued two-vectors of integrals of $(\cos\Theta,\sin\Theta)$ on the two walls sum to zero, including the inner minus sign. Consider the real ordered integral of $\sin(\Theta(Q)-\Theta(P))\Re(g(P)\bar g(Q))$ with both weights. A cut shift transfers an initial block to the end and can change only the real determinant pairing of that block with its complement. Their vectors are opposite so the real part of the determinant with the conjugate second vector is zero. This proves cut independence. For a cut between the two walls the same reasoning removes the real cross term, leaving
$\varepsilon(A_A(g)-A_B(g))=0$
from the single-wall identities, since the far fields agree and both source positions relative to the walls are interior for each point test. Alternatively, equality of these two areas follows without any exterior evaluation by applying (3) in the shell: no wall or axis term from S or its gradient remains, and $x|g|^2$ is flat harmonic for each of these individual tests. This identifies the part independent of incidence.

Average the cut uniformly on the circle. For a fixed pair at distance r, after symmetrizing over the two point orders the shorter increment r has probability $1-r/(2\pi)$ and the longer increment $2\pi-r$ probability $r/(2\pi)$, with the usual factor $1/2$ for the symmetrized double integral. Their sines are opposite. All terms are bounded, so Fubini and summation prove (22). Its scalar factor is strictly positive away from coincident and antipodal angles. Given P, each exceptional angle has at most one point by the disjoint ordered arcs, and the weights have no atoms. Thus the specified nonnegative kernel and strict patch give a contradiction. The averaging needs cross-wall control if it is to be used by this sign argument.

# Theorem. Two sufficient sign tests allowing a long wall

## statement
Take any single body in the first theorem with nonvanishing pressure and strictly monotone continuous phase of sign $\sigma$, span $0<\ell<2\pi$ and southern value $\phi_S$. For any real finite combination of point kernels with sources in its material axis interval and possibly the plane kernel as in Lemma L1, let $K,L_f,W(P)$ be the real kernel, physical scalar and computable complex vector defined there. Assume K is nonnegative on its entire meridian square, positive on the diagonal on the open arc. If $\ell>\pi$, require also $W(P)$ in the closed cone of angles $[\ell-\pi,\pi]$ including zero for every meridian point P. Then $\sigma L_f>0$. For a single interior source with radial phase oscillation at most $\pi/2$, the long-arc cone check reduces to its two distance extrema.

Consequently for a physically matched pair with opposite pressure order under the frozen conditional doublet hypotheses, a violation of this strict sign on B excludes matching, even for a long B, with inputs obtainable from the inner field as specified below. Separately, if a single common combination using sources in $I_A$ has K nonnegative on the entire square of the **union** of the two meridians and positive on a relatively open rectangle of positive-radius points, matching with the specified boundary order is impossible with no further aperture restrictions or cone check. For this last assertion assume explicitly that the clockwise angle of the oriented shell-normal pressures runs in order on disjoint wall arcs of one circle as in Lemma L2. No claim that such a kernel always exists is made.

## proof

The lemmas prove both tests. To make the single-body implementation precise, assume in this application the frozen facts that the shell is a meridian disk, the inner current stream has strict sign $\varepsilon$ in the disk and vanishes on its boundary, and the inner total has no axial zeros on the intervening open segments and vanishes on B with its true pressure. The inner exterior stream exists by the crosscut argument of the first part, normalized at A. Then the connected component of its strict sign set adjacent to an open inner wall point would be precisely this disk: the disk is connected and relatively closed in that sign set as well as open. Its relative boundary in the positive-radius exterior of A yields the open B meridian. The nearest inner-total zeros on the two exterior rays give its poles. The B pressure there is minus the axial derivative at the southern pole and plus that derivative at the northern one. The known orientation and span in $(0,2\pi)$ determine the span from these two nonzero directions. Hence all inputs for the B test can be checked without open B pressure values. This is a conditional recovery for testing, not a proof of the Dirichlet condition from stream values. Lemma L1 on a long B can also use sources in the free segments inside B with the B interior formula. A common kernel in Lemma L2 instead uses $I_A$ throughout.


Use AGENTS.md to verify the above proof for the statement.