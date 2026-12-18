Run_id: 20261218T035824Z_669e1ffbc389. Statement: Use the conditional matched-pair hypotheses of Lemma 6, with $R=\sup_M\rho$, $X=k\Im f(1)$, $Y=k^4\int_M\rho s$, $u_*=[4(1+k^2R^2)]^{-1}$, $C_-=\max(-C,0)$ and $D_*>0$. For every short wall j put $n_j=\lfloor k|I_j|/\pi\rfloor$ and $L_j=\frac12 n_j [1+\cos(\ell_j+r_j)]$, with $r_j$ as in (15); let $L_*=\max_{\ell_j<\pi}L_j$. There is at least one short wall. Then
\[
 X>L_*,\qquad u_*X^2 < 8X+\frac{6 C_-}{D_*}\,Y u_*^2 .             \tag{19}
\]
In particular if $L_*u_*>8$ then $C_->0$ and $6C_-Yu_*^2>D_*L_*(u_* L_*-8)$.

If both walls are short, put
\[
 \Lambda=\left|\sum_j e^{-2i\beta_j}/\sin\ell_j\right|-\sum_j\cot\ell_j .
\]
Then necessarily
\[
 u_* L_* < 8 + 6 C_-\Lambda/D_* .                                  \tag{20}
\]
This applies also when the sum of the two short spans exceeds $\pi$. In the range $\ell_A+\ell_B\le\pi$, a consequence independent of the individual apertures is
\[
 \left\lfloor k|I_A|/\pi\right\rfloor <
 \frac{256}{\pi(\sqrt2-1)}(1+k^2R^2).                               \tag{21}
\]
These conditional size exclusions require no monotonicity of height and no lower bound on any spectral gap. They do not exclude every matched configuration.. Proof:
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


# Separate angles and the energy of one shared far field

# Lemma 4. One wall at a time

## statement
Write $w=e^{2i\beta}$, $f_\pm=f(\pm1)$, and $A_p$ for the plane formula of the first theorem. For the last theorem's short wall the following strict inequalities hold:
\[
 \begin{split}
 \Re(w\,\overline{f_- f_+})&>
  \tfrac12\{\cos\ell (|f_-|^2+|f_+|^2)+\sigma\sin\ell\, A_p\},\\
 \Re(w\,b_0(t))&>\Re(e^{i\delta}a_0(t)),\qquad t\in\overline{I_D}. \tag{13}
 \end{split}
\]
For all real t one has $|b_0|^2=1+2\Re M_0$ and $\Re(a_0-\xi b_0)=|1-\xi b_0|^2/2$. The half-plane conclusions of the final theorem hold.

## proof

Push $x|q|g\,dl$ to the centered phase variable in $[-h,h]$, $h=\ell/2$, with the original phase, whether increasing or decreasing. In the symmetric energy with kernel $\tfrac12\sin|y-z|$ the value of this complex measure is $\sigma A_D(g)$, since the double integral symmetrizes the ordered one. Write its cosine and sine moments as
$X_1=e^{-i\beta}P+e^{i\beta}V,\ Y_1=(e^{-i\beta}P-e^{i\beta}V)/i$. Replace it by atoms at the two ends preserving these moments, with sum $X_1/\cos h$ and right-minus-left difference $Y_1/\sin h$. Their energy is $(\tan h\,|X_1|^2-\cot h\,|Y_1|^2)/2$. Their kernel potential is a linear combination of cosine and sine, so the residual has no cross term. For this residual measure $\lambda$ the causal sine convolution $y(s)=\int_{z<s}\sin(s-z)d\lambda(z)$ vanishes outside the interval by its zero moments, belongs to $H^1_0$ there and satisfies $y''+y=\lambda$ after zero extension. It equals the symmetric potential since the full signed sine pairs to zero. Thus the residual energy is $\int(|y|^2-|y'|^2)$ by weak pairing and is strictly negative unless the residual is zero by the interval Dirichlet inequality. The original pushforward is atomless and nonzero for nonzero smooth traces, by strict monotonicity and nonzero weight in the open arc. Hence
\[
 Q_D(g)=\frac{2\Re(\bar w P\bar V)-\cos\ell(|P|^2+|V|^2)}
                 {\sin\ell}-\sigma A_D(g)>0 .
\]
At a source approaching a pole from inside, convergence of the wall measures is in variation by $x/r_t\le1$ and dominated convergence. At the limit the measure is still atomless and nonzero. The same strict comparison holds, without a singular Green formula at a wall point.

Use the first theorem, where $(P,V)=(c,cb_0)$ for interior sources and $c=e^{ikt}$. Since $B_t(1)=-\bar Z$, twice the real part of $\int\bar B_t dB_t$ is $|Z|^2$ and $2\Re M_0=|Z|^2-2\Re(\bar c Z)$, proving both real-part identities. Thus
\[
 Q_D(G_t)=-2\Re[e^{i\delta}(a_0-\xi b_0)]/\sin\ell .
\]
This gives (13) including the plane by using its own moments. Both $M_0$ by (7) and $b_0$ by its expression with $\bar Z$ are Fourier integrals of finite measures on $[-2k,0]$ with convention $e^{i\omega t}$. In particular $b_0$ has its endpoint atom at $-2k$. They extend holomorphically and boundedly into the lower half-plane using those representations. At depth y positive, their real parts after any constant linear combination are the Poisson averages of the boundary real parts, by the multiplier $e^{-y|\omega|}$. The unrotated real part for $a_0-\xi b_0$ is nonnegative on the real line, vanishing exactly if $\xi b_0=1$. It is not identically zero by the atom and uniqueness of Fourier transforms. Thus its extension is strictly positive in the open lower half-plane. On the real line a zero of the real part need not be taken as a zero of the complex value. The rotated negative sign in (13) uses the actual wall inequality.

For joint tests, every inequality in (13) has the form $\Re(wz)>d$ with real d. The same is true of (14) once proved, with
$z=e^{-2ikt_0-i\sigma r}$ and $d=\cos(\ell+r)-2X\sin(\ell+r)/(nr)$.
Every finite positive combination, or integral with a nonzero finite positive measure with integrable coefficients, must satisfy
\[
 \left|\int z\right|\ge \Re\left(w\int z\right)>\int d .
\]
This includes the axis positive-measure test with the plane constraint retained as an additional atom. One can test a prescribed w directly or intersect the open arcs on the unit circle. For two short walls use $w_B=e^{i\varepsilon(g_+-g_-)}w_A$ under the frozen circle order: the clockwise oriented angle goes through the lower free gap, A, the upper gap and B, and the inner material normal reverses the A angle by $\pi$. Subtracting the arc midpoints and doubling gives this relation, conjugating back for negative stream sign. Thus all the constraints can be imposed on one unit complex number, multiplying the B coefficients z by the stated phase. On common interior points, adding the two original $Q_D$ inequalities would lose the term $2\sigma\Im M_0$, just as adding the plane inequalities would lose the common ordered area. No short estimate is claimed on the other wall if it is not short.

# Lemma 5. Exact optical completion on a half-wavelength grid

## statement
The grid estimate (14) holds, without discretizing the angular variable.

## proof

Fix the grid in the statement. Write $u=e^{i\delta}$, $c_j=e^{ikt_j}$,
$\theta=2\beta-2kt_0$ and
\[
 X_j(v)=\bar c_j B_{t_j}'(v),\qquad
 X_j(v)=(-1)^j e^{-i\sigma j\pi v}X_0(v),\qquad
 \|X_0\|_{L^2(-1,1)}^2=2X .
\]
For each j the second inequality in (13), moved to one side with negative sign required, is
\[
 d_0+\Re\left(L_0\int X_j\right)
 +\Re\left(u\int_{v<s}\overline{X_j(v)}X_j(s)\,dv\,ds\right)<0,
\]
where $d_0=\cos\ell-\cos\theta$ and $L_0=\bar u c_0^2-w$. Indeed $b_0=c_j^{-2}+\int X_j$, and the endpoint term of $M_0$ is $\bar c_j^2\overline{\int X_j}$. In particular $|L_0|^2=2-2\cos(\delta+\theta)$.

Use the Hermitian operator
\[
 KX(v)=\tfrac12\left(u\int_v^1 X(s)ds+\bar u\int_{-1}^v X(s)ds\right).
\]
Its quadratic form is exactly the triangle term. The orthonormal basis
$e_m(v)=e^{-i\sigma(\ell+m\pi)v}/\sqrt2$ for all integers m diagonalizes K, with eigenvalue $d/(m+\alpha)$ where $d=\sin\ell/\pi,\ \alpha=\ell/\pi$. This follows by integrating the exponentials, since the constant parts cancel. Moreover $\int e_m=\sqrt2(-1)^m d/(m+\alpha)$. Writing $X_0=\sum_m x_m e_m$, the modulation shifts the basis index by j and cancels the sign $(-1)^j$ in the integral.

Put $b=r/\pi$ so $0<b<1-\alpha$ and form
\[
 R(z)=\prod_{j=0}^{n-1}\frac{z+\alpha+j+b}{z+\alpha+j}
     =1+nb\sum_{j=0}^{n-1}\frac{w_j}{z+\alpha+j}.
\]
The weights $w_j$ are positive since the residue at $-\alpha-j$ is $b\prod_{i\ne j}(1+b/(i-j))>0$. They sum to one by expansion at infinity. Each $R(m)>0$ for integer m since each ratio is positive, and these values are bounded away from zero for fixed parameters. Average the n strict inequalities with these weights. With $y=d/(nb)$ and $S_m=\sum_j w_j/(m+\alpha+j)$ the averaged quadratic term is $\sum dS_m |x_m|^2$, and the averaged linear term is
$\Re\sum L_0\sqrt2(-1)^m dS_m x_m$.
Since $y+d S_m=yR(m)>0$, adding $y\sum |x_m|^2$ then completing squares gives
\[
 2Xy>d_0-\frac{|L_0|^2}4
       \sum_m \frac{2d^2 S_m^2}{yR(m)} .
\]
The sum converges absolutely, with summands $2y(R(m)+1/R(m)-2)$.

The residues of $1/R$ at $-\alpha-b-j$ sum to $-nb$, again by expansion at infinity. Thus the sum of $R(m)+1/R(m)-2$ over the integers is
$nb\pi(\cot\ell-\cot(\ell+r))$ using the symmetric partial fraction sum for $\pi\cot(\pi z)$ and periodicity. This classical identity also follows by logarithmic differentiation of the sine product with paired factors. Hence the sum in the completed square is $2\sin r/\sin(\ell+r)$. Finally
\[
 (\cos\ell-\cos\theta)\sin(\ell+r)
 -(1-\cos(\delta+\theta))\sin r
 =\sin\ell\{\cos(\ell+r)-\cos(\theta-\sigma r)\}.
\]
Since $y=\sin\ell/(nr)$, this proves (14). The calculation optimizes a quadratic bound on the *same* angular function, not a separate norm for every grid point.

# Theorem. Separate-wall tests and optical cost of a whole grid

## statement
Assume the single-body physical hypotheses of the first theorem and a nowhere-zero pressure with strictly monotone phase along the full meridian from south to north. Let its sign of increase be $\sigma=\pm1$, its absolute span $0<\ell<\pi$, midpoint $\beta$, $\delta=\sigma\ell$, $\xi=e^{2i\beta-i\delta}$, and put $X=k\Im f(1)$. Use $a_0=1+M_0,\ b_0=e^{-2ikt}-e^{-ikt}\bar Z$.

The two strict tests (13) below, including the physical plane column, hold separately on this wall. The point-source test holds on the entire closed material interval by angular limits. The function $a_0-\xi b_0$ extends with strictly positive real part in the lower half-plane, but its real part after rotation by $e^{i\delta}$ must be strictly negative on that interval.

Let $t_j=t_0+\sigma j\pi/k$, $0\le j<n$, lie in the closed material interval, for a positive integer n. For every $0<r<\pi-\ell$ one necessarily has
\[
 2X> \frac{n r}{\sin(\ell+r)}
 \big[\cos(\ell+r)-\cos(2\beta-2kt_0-\sigma r)\big].             \tag{14}
\]
In particular with $n_*=\lfloor k |I_D|/\pi\rfloor\ge1$ and the unique positive solution $r_*$ in $(0,\pi-\ell)$ of $\sin(\ell+r_*)=r_*$,
\[
 X > \tfrac12 n_*[1+\cos(\ell+r_*)].                            \tag{15}
\]
The joint positive-combination tests below apply to each short wall of a hypothetical axial match. They include the signed common wall value and a fixed phase per wall. In particular a violation on any required short wall excludes the proposed matching configuration. These results are necessary conditions only.

## proof

Lemmas 4 and 5 give the separate inequalities, including the closed-interval limits, and the simultaneous tests. For (15), at any fixed r choose the lattice residue for which $2\beta-2kt_0-\sigma r=\pi$ modulo $2\pi$. Every closed interval of the indicated length contains at least $n_*$ consecutive lattice points, arranged from the appropriate end for the sign of $\sigma$. Therefore $2X>n_* r\cot((\ell+r)/2)$. The derivative of the last r-dependent factor has the sign of $\sin(\ell+r)-r$, strictly decreasing from a positive to a negative value on the range. The unique maximizer gives (15).

In the shell application the hypotheses, including the opposite pressure orientations and at least one short span, are conditional consequences of the supplied frozen boundary theorem and circle order. The short-wall test applies to whichever wall is short on its own full material interval. For instance if only B is short it still applies in both free gaps with the B interior formula. With inner data, the nearest exterior axial zeros on the two sides of A would have to be the B poles because the intervening free-axis field never vanishes. The physical B pressure directions there are given by signed axial derivatives of the inner total by equality outside B, with sign minus in the south and plus in the north. The known orientation and span in $(0,2\pi)$ recover the arc from its endpoints. Thus the stated exclusions can be checked conditionally using a single body and its field. The proof does not require a small obstacle, an ordered height function or any assumed upper bound on X.


# A size comparison using a transverse angular interval

# Lemma 6. The cap estimates needed for the comparison

## statement
Take a physically matched pair of nested bodies with the single-wall hypotheses of the first theorem on each. Assume a shell meridian M which is a disk between the two wall arcs and the free intervals. Assume the actual inner field vanishes also on B with the outer pressure there. Suppose both pressures are nonzero with strictly monotone phase, signs $\sigma_A=\varepsilon=-\sigma_B$, absolute spans $0<\ell_j$ of sum below $2\pi$, centers $\beta_j$. In M assume the shell current stream S has boundary value zero and $s=\varepsilon S>0$. Put
\[
 C=\sin(\ell_A+\ell_B),\qquad
 D_*=2(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B))>0,
\]
the latter strict inequality from the two strict free gaps. For $0\le m<1$ put $\lambda=k\sqrt{1-m^2}$ and $g=J_0(\lambda x)e^{-ikmz}$. Define
\[
 \mathcal B(v,w)=-2\int_M x\Delta_2s\,v\bar w,\quad E=\mathcal B(g,g),\quad T=\mathcal B(g,\bar p).
\]
One has
\[
 2\Re\left(\frac{\overline{f(m)}}{\overline{f(1)}}T\right)>
 E+\frac{C|T|^2}{D_* |f(1)|^2}.
\]
For two short walls one also has $E\le\Lambda(|f(m)|^2+|f(-m)|^2)$ with $\Lambda$ in the last theorem.

## proof

These are the comparison in review-capv2 (18) and the short-arc bound at the frozen baseline. We include the argument, in particular the long case. The moments are common on both walls by the shell second Green identity with the two real components of the shell field. For g they are $-f(m),-\overline{f(-m)}$ by averaging the far-field integral in azimuth, using the exponential average $J_0(y)=\sum_{n\ge0}(-y^2/4)^n/(n!)^2$ obtained by termwise integration. This also gives Helmholtz for g. The forward amplitude is nonzero by the optical identity and exterior uniqueness, since p alone cannot vanish on the wall.

On these two tests and their span, (3) on the shell gives $\mathcal B=\sigma_A A_A+\sigma_B A_B$ as Hermitian forms. Indeed the disk primitives integrate from south to north on A and in reverse on B, and the block increments are opposite by common moments so their cross area is zero. There is no boundary contribution from the stream gradient. The column $h=-\bar p/f(1)$ has moments $(1,b)$ for some b and $\mathcal B(h,h)=0$ by twice integrating by parts with flat harmonic x. The two columns are independent on each wall since $|g|$ varies at radii near zero.

Put $a=\sin\ell_A\sin\ell_B$, $F=\sum_{i\ne j}e^{-2i\beta_i}\sin\ell_j$ (two ordered terms),
$N=2\Re(FP\bar V)-C(|P|^2+|V|^2)$ on common moments. Thus $|F|^2-C^2=aD_*$. For $a\ne0$, $N/a$ is the sum of the endpoint expressions of Lemma 4. For $a>0$ both walls are short, so $Q=N/a-\mathcal B$ is positive definite on the two columns. The upper estimate on E follows since $\Lambda$ is the larger moment eigenvalue of $N/a$.

For $a<0$ one wall is long, $C<0$ and N is positive definite on the moment plane. Thus $Q(h,h)<0$. On that long wall the endpoint interpolant still exists, giving the same algebraic expression and orthogonality as in Lemma 4. Choose a nonzero combination on the two-column span so the residual sine convolution on the long arc is orthogonal to the first Dirichlet sine mode. Then its energy is nonpositive since the arc is shorter than $2\pi$ and the second interval eigenvalue exceeds one. The short wall gives strict positivity of Q on this combination. Thus Q has negative determinant on these two columns. In both cases $H=N(h)>0$ and $a\det Q[h,g]>0$.

Write $w_0=g-P[g]h,\ j=V[g]-bP[g],\ \tau=\mathcal B(g,h)$. Replacing g by $w_0$ preserves the determinant. Using $|F-Cb|^2=aD_*-CH$, expansion and completion of the square give
\[
 0<\frac aH\det Q[h,g]
 =-\mathcal B(w_0,w_0)-\frac C{D_*}|\tau|^2
     -\frac{D_*}H |j-(F-Cb)\tau/D_*|^2 .
\]
If one wall has span $\pi$, put $\eta=e^{-2i\beta_{\rm long}}$ for this wall, and $s_1=\sin\ell_{\rm short}$. On the kernel $V+\eta P=0$ the centered cosine moment vanishes on the semicircle, so the actual measure minus an endpoint pair matching its sine moment has both moments zero. The interval argument of Lemma 4 gives nonpositive energy, since the endpoint energy is zero and the interval length is $\pi$. The companion short bound is $-D_*|P|^2/s_1$ by substitution, strictly above its energy on any nonzero combination. Thus $b+\eta\ne0$ by the null h. Apply this comparison to $w_0-jh/(b+\eta)$ to get
\[
 -\mathcal B(w_0,w_0)>D_*|j/(b+\eta)|^2/s_1
                         -2\Re(\overline{j/(b+\eta)}\,\tau)
 \ \ge -s_1|\tau|^2/D_*.
\]
Here $C=-s_1$. Substitution of $\tau=-T/\overline{f(1)}$ and the moment of g gives the first assertion in all cases.

# Theorem. Axial size and transverse extent on a hypothetical matched shell

## statement
Use the conditional matched-pair hypotheses of Lemma 6, with $R=\sup_M\rho$, $X=k\Im f(1)$, $Y=k^4\int_M\rho s$, $u_*=[4(1+k^2R^2)]^{-1}$, $C_-=\max(-C,0)$ and $D_*>0$. For every short wall j put $n_j=\lfloor k|I_j|/\pi\rfloor$ and $L_j=\frac12 n_j [1+\cos(\ell_j+r_j)]$, with $r_j$ as in (15); let $L_*=\max_{\ell_j<\pi}L_j$. There is at least one short wall. Then
\[
 X>L_*,\qquad u_*X^2 < 8X+\frac{6 C_-}{D_*}\,Y u_*^2 .             \tag{19}
\]
In particular if $L_*u_*>8$ then $C_->0$ and $6C_-Yu_*^2>D_*L_*(u_* L_*-8)$.

If both walls are short, put
\[
 \Lambda=\left|\sum_j e^{-2i\beta_j}/\sin\ell_j\right|-\sum_j\cot\ell_j .
\]
Then necessarily
\[
 u_* L_* < 8 + 6 C_-\Lambda/D_* .                                  \tag{20}
\]
This applies also when the sum of the two short spans exceeds $\pi$. In the range $\ell_A+\ell_B\le\pi$, a consequence independent of the individual apertures is
\[
 \left\lfloor k|I_A|/\pi\right\rfloor <
 \frac{256}{\pi(\sqrt2-1)}(1+k^2R^2).                               \tag{21}
\]
These conditional size exclusions require no monotonicity of height and no lower bound on any spectral gap. They do not exclude every matched configuration.

## proof

The lower bound on X follows wall by wall from (15), with $X>0$ if a floor is zero. For the upper comparison take $u=1-m\in(0,u_*]$. Then $m\ge3/4$ and $y^2=(\lambda x)^2\le1/2$. With $J_1=-J_0'$ we have
\[
 \begin{split}
 E&=4\lambda^2\int_M x s\,\{J_0^2-J_1^2+J_0J_1/y\},\\
 T&=2\lambda^2\int_M xs\,e^{ikuz}
        \{2J_0/(1+m)+J_1/y\}.
 \end{split}
\]
Indeed move the Laplacian twice using the zero boundary jet of s and
$\Delta_2(xv)=x(\partial_{xx}+2x^{-1}\partial_x+\partial_{zz})v$,
then use $J_1'=J_0-J_1/y$ from the series. Bessel arguments are y with continuous values in the quotients. The alternating series gives
$1-y^2/4\le J_0\le1$ and $1/2-y^2/16\le J_1/y\le1/2$. Thus the first bracket is at least $3/2-15 y^2/16>1$, the second at most $2/(1+m)+1/2$. In particular
\[
 E\ge 7uY/k^2,\qquad |T|\le 6uY/k^2 .
\]
The first bound follows from $\lambda^2=k^2u(1+m)$. Lemma 6 forces $T\ne0$ there and gives
\[
 \frac{|f(m)|}{|f(1)|}>
 \frac E{2|T|}-\frac{C_-|T|}{2D_*|f(1)|^2}
 \ge \frac12-\frac{3C_-uY}{D_*X^2},
\]
using $k|f(1)|\ge X$. For $b\ge0$, $(1/2-b)_+^2\ge1/4-b$. Integration and the optical identity give
\[
 \frac2X\ \ge\int_{1-u_*}^1\frac{|f(m)|^2}{|f(1)|^2}dm
 >\frac{u_*}4-\frac{3C_-Yu_*^2}{2D_*X^2}.
\]
Strictness follows at least near $u=0$. This proves (19) and the indicated lower alternative by monotonicity of $X(u_*X-8)$ above the threshold.

With both walls short, integration of the upper bound on E in Lemma 6 gives
\[
 2Y u_*^2/k^2\le\int_{1-u_*}^1 E\,dm\le 2\Lambda X/k^2,
\]
where we weakened the coefficient $7/2$ and used the disjoint cap interiors. Substitution in (19) proves (20). Finally if the sum of spans is at most $\pi$, then $C_-=0$ and the shorter span is at most $\pi/2$. In the argument of (15) take $r=\pi/4$ for that wall, whose interval contains $I_A$ or equals it. This gives
$X>\lfloor k|I_A|/\pi\rfloor\,\pi(\sqrt2-1)/8$
also for zero floor by optical positivity. Comparing with $X<8/u_*$ yields (21). The numerical constants are only sufficient for the stated exclusions. In particular the last bound has a span hypothesis and is not asserted for both walls of arbitrary spans.


Use AGENTS.md to verify the above proof for the statement.