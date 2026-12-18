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
2. Fix $a,e$ as in Lemma K3 and constants $0<d_0\le2$, $0<\gamma_0\le1$. For all sufficiently large $R_A,R_B$, with a threshold depending only on these four constants, a match as above is excluded if both walls satisfy (K2) with their respective R and the following restriction holds on the one wall D with $\ell_D>\pi$, if any. Its real signed density $dJ_D$ is nonnegative on $|x(P)-x(Q)|<d_0$ and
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
