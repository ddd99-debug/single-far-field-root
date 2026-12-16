# N-VP. The two polar primitives on complete columns and on the actual walls

We use the two opposite axial Wronskian forms of N78 and NIT-06, with one pole retained in each. These statements are auxiliary. Opposite normalizations remove divergent products, not the actual pressure work at the walls.

## NVP-1. A finite complex current with both pole constants

Use $p=e^{ikz}$ and denote a Helmholtz field by $v$ (often the true scattered field $S=U-p$, not the demodulated remainder in N78). For $\rho>0$ take
\[
 \begin{array}{ll}
 X_\rho=\rho(v_z+ikv),& X_z=ikX-\rho v_\rho,\\
 Y_\rho=\rho(v_z-ikv),& Y_z=-ikY-\rho v_\rho .
 \end{array}                                                     \tag{1}
\]
Thus $C=(X-Y)/(2ik)$ satisfies $C_\rho=\rho v$, $C_z=(X+Y)/2$ and $C_{zz}+k^2 C=-\rho v_\rho$. For the total field $U$, $p^{-1}X$ and $pY$ are the two Neumann primitives. In particular, for $\tau=(\nu_z,-\nu_\rho)$, on either true zero wall
\[
 \partial_\nu(p^{-1}X)=\partial_\nu(pY)=0,\qquad
 \partial_\tau(pY)=p^2\partial_\tau(p^{-1}X)=\rho p q .
\]
The total primitives are obtained from the scattered ones by adding $ik\rho^2 p$ to $X$ alone. The integrability of (1) requires the full three-dimensional radial term in $v_{\rho\rho}+\rho^{-1}v_\rho+v_{zz}+k^2v=0$.

For any two such fields $f,g$, define the complex current in $(\rho,z)$ by
\[
 J(f,g)=\left(\overline{X_f}Y_g-\rho^2\bar f g,\
                 -\rho(\bar fY_g+\overline{X_f}g)\right).
\]
Then
\[
                \operatorname{div}J(f,g)=-2\rho\,\bar f g.         \tag{2}
\]
This follows by differentiating the product with (1): its $\rho$ derivative is $\rho\partial_z(\bar fY_g+\overline{X_f}g)+\rho^2\partial_\rho(\bar f g)$. On the diagonal the imaginary part is $k(-\partial_z |C|^2,\partial_\rho |C|^2)$, which is in general not zero. The real part on the total field is the oscillator stress of NIT-06.

Use the scattered field of a single obstacle $D$ and $R_D=\max_{\bar D}\rho$. On $\rho>R_D$ fix the two actual constants by
\[
  X(\rho,z)=-\rho p(z)\int_{-\infty}^z \bar p(t) S_\rho(\rho,t)\,dt,\qquad
  Y(\rho,z)=\rho\bar p(z)\int_z^\infty p(t) S_\rho(\rho,t)\,dt.       \tag{3}
\]
The integrands are $O_\rho(|t|^{-2})$ on bounded radial ranges by the compact source formula; (1) also follows by integrating the weighted equation and using the vertical end decay. Continue on the full exterior from this region, retaining a slit if needed. Write $r^2=\rho^2+z^2$, $\mu=z/r$, $\sigma=(1-\mu^2)^{1/2}$ and use $S=e^{ikr}(a(\mu)+b(\mu)/r+O(r^{-2}))/r$, $a=F/(4\pi)$. The expansion and angular derivative bounds through the poles follow from the compact layer representation and rotational invariance. The equation gives $2ik b=\partial_\mu((1-\mu^2)a')$.

The free south axis has $X=0$ and the free north axis $Y=0$ on their respective remote branches. This follows from (3) by continuation down the remote caps: the vanishing limiting coefficients as $z\to\mp\infty$ persist radially by (1). Directly, continue at fixed large $|z|$ along the finite segment down to $\rho=0$ using (1), where $S,S_z=O(|z|^{-1})$. At the axis the functions $p^{-1}X,pY$ are constant on each free segment. At fixed large $r$,
\[
 \partial_\mu(p^{-1}X)=-r^2 p^{-1}(S_r+ik\mu S),\qquad
 \partial_\mu(pY)=-r^2 p(S_r-ik\mu S).
\]
Integrating from the respective poles gives the **uniform two-term formulas**
\[
 \begin{split}
 X&=e^{ikr}(1+\mu)\left[a+(b+a'/(ik))/r\right]+O(r^{-2}),\\
 Y&=-e^{ikr}(1-\mu)\left[a+(b-a'/(ik))/r\right]+O(r^{-2}).
 \end{split}                                                      \tag{4}
\]
Indeed substitution after removing the axial phases leaves an $O(1/r)$ amplitude with one bounded derivative of the same order times $e^{ikr(1\mp\mu)}$. One integration by parts gives $O(r^{-2})$, and the displayed expressions vanish at their required endpoints. Consequently the opposite constants are $p^{-1}X=2a(1)$ on the north and $pY=-2a(-1)$ on the south. In particular a single common primitive constant at both poles would be unjustified. At fixed $\rho>R_D$ the vanishing member of the pair is $O(|z|^{-2})$ at either end.

Define the complete-column quantities
\[
 D(\rho)=\int_{\mathbb R}\bar X Y\,dz,\qquad
 H(\rho)=\int_{\mathbb R}|S|^2\,dz,\qquad
 A_0=\int_{-1}^1 |a(\mu)|^2\,\frac{d\mu}{\sigma}.
\]
The first integral is absolutely convergent despite the nondecaying polar terms in $X,Y$ separately. Equations (1)–(4) give
\[
 \begin{aligned}
 \Im D(\rho)&=-\frac{|a(1)|^2-|a(-1)|^2}{k},\\
 D'(\rho)&=\rho^2 H'(\rho),\\
 H(\rho)&=A_0/\rho+O(\rho^{-3}),\\
 \Re D(\rho)&=-A_0\rho+O(\rho^{-1}) .
 \end{aligned}                                                     \tag{5}
\]
Indeed $\Im(\bar X Y)=-k\partial_z|C|^2$ with vertical limits of $|C|$ equal to $|a(\pm1)|/k$. The horizontal cap flux in (2) vanishes in the height limit on bounded radial intervals. In the infinity calculation use $dz=\rho\,d\mu/\sigma^3$, $r=\rho/\sigma$. The possible constant term in $\Re D$ and the possible $\rho^{-2}$ term in $H$ are proportional to $\Re\int\bar a b\,d\mu=0$ by angular integration by parts. The two opposite $a'$ terms cancel in the real part, and the product error in (4) bounded by $O(r^{-2})$ integrates to $O(\rho^{-1})$. In particular there is no undetermined finite constant in
\[
 \Re D(\rho)=\rho^2 H(\rho)-2A_0\rho
                  +2\int_\rho^\infty (t H(t)-A_0)\,dt .            \tag{6}
\]
This is the integrated version of (2) with the true outgoing end.

The same law applies to any nonzero finite linear combination of vertical translates of $S$ on the complete cylinders, with its own two pole amplitudes. For each such combination $\Re D$ is strictly decreasing. Indeed the scalar longitudinal transform at every regular frequency $\xi$ is a multiple of the outgoing cylindrical mode for $|\xi|<k$ and the decaying mode for $|\xi|>k$ by the compact-source radial continuation of NCY-01,02. The squared modulus of the first mode is strictly decreasing by the NCY-01 formula $|J_0(x)|^2=\int_0^\infty e^{-tx}V(t)\,dt$ there with positive $V$ (here $J_0$ denotes their outgoing solution). For the evanescent mode multiply the decaying radial equation by the conjugate solution times $\rho$ and integrate to infinity: the real boundary product is the negative of the strictly positive exterior energy. The phases of vertical translations just multiply each mode by a fixed trigonometric polynomial. Plancherel gives strict decrease of $H$ and in fact $H'<0$ by the same boundary products, since $S,S_\rho$ are in $L^2(dz)$ on each such cylinder. The true scattered wave is nonzero, so the scalar transform is nonzero on positive measure, and a nonzero trigonometric polynomial cannot annihilate it. This gives the stated strict derivative by (5).

## NVP-2. The finite part transmitted to every real wall

For the scattered field in (3) set $\mathcal J=J(S,S)$ and orient the unit normal $\nu$ from the material into the fluid. On a toroidal exterior make a bounded slit from the body to the free axis and retain both faces with normals $n_{\rm slit}$ pointing out of the slit fluid. The axis is now split into the branches normalized at the two ends. Use
\[
 \mathcal F_D=\int_{\Gamma_D^{\rm mer}}\mathcal J\cdot\nu\,d\ell
          -\int_{\text{both slit faces}}\mathcal J\cdot n_{\rm slit}\,d\ell.
\]
The slit term is absent for an axis-meeting obstacle. On the actual wall
\[
 \mathcal J\cdot\nu
 =\nu_\rho(\bar X Y-\rho^2)+
    \rho\nu_z(\bar pY+\bar X p),
\]
where $p^{-1}X+ik\rho^2$ and $pY$ are obtained by integrating $\rho\bar p q$ and $\rho p q$ with the full polar constants and continued branch. This uses $S=-p$ and the opposite primitive increments; it does not set either amplitude to its period along the whole wall.

Then exactly
\[
 \begin{aligned}
 \Im\mathcal F_D&=-\frac{|a(1)|^2-|a(-1)|^2}{k},\\
 \Re\mathcal F_D&=2\lim_{R\to\infty}
       \left\{\int_{G_D^{\rm mer}\cap\{\rho<R\}}\rho |S|^2\,d\rho dz-A_0R\right\}.
 \end{aligned}                                                    \tag{7}
\]
Indeed integrate (2) on the actual exterior first at bounded radius, sending the heights to both infinities. At the free axis the product $\bar X Y$ is zero on the chosen branch, since one factor vanishes there; no separate square of a singular normalized primitive has been integrated. The axial limit can first be taken on bounded height intervals with bounded smooth traces and then the vertical caps tend to zero by (1),(3). The remaining cylinder flux is $D(R)-R^2 H(R)$. Thus
\[
 \mathcal F_D=D(R)-R^2 H(R)
             +2\int_{G_D^{\rm mer}\cap\{\rho<R\}}\rho|S|^2\,d\rho dz.
\]
Taking (5) gives (7).

At a genuine nested match Rellich gives equality on all of $G_B$. As in N72 the competitor is coaxial by tangency of the rotation generator on the dense set of nonzero pressure, then by continuity. Choose the same primitive normalization at infinity. All end terms are identical, hence
\[
        \mathcal F_A-\mathcal F_B
                    =2\int_{\Omega^{\rm mer}}\rho|U_A-p|^2\,d\rho dz>0.    \tag{8}
\]
Strictness follows by continuation and the nonzero incident trace on the original wall. This comparison includes topologies requiring a cut on only one side; no deformation of one cut onto another has been made. Equation (8) is an exterior normalization of the two-bank law and is consistent with a nonzero shell. It supplies no opposite inequality by itself.

## NVP-3. Suppression of every nonzero vertical beat frequency

For all large $\rho$ and real $\lambda$ the uncut column product at the pure end satisfies
\[
 \left|\int_{\mathbb R}e^{-i\lambda z}\bar X(\rho,z)Y(\rho,z)\,dz\right|
           \le C_\epsilon\,\rho\,\exp(-(1-\epsilon)|\lambda|\rho)
                     \qquad(0<\epsilon<1).                      \tag{9}
\]
The two oppositely normalized primitives are essential here. A single squared modulus with a missing nonzero polar subtraction is not integrable.

Here is a proof with the analytic continuation restricted to the true distant compact-source end. In that region $S=e^{ikr}F(1/r,\mu)/r$, with $F$ holomorphic near $w=0$ for $\mu$ in any prescribed bounded disk after shrinking the $w$ disk. This follows by expanding the compact layer at $x=r(\sqrt{1-\mu^2},0,\mu)$. The square root of the normalized squared distance is near one uniformly for bounded direction and source, and the exponential of its difference from one divided by $w$ is analytic at $w=0$. Rotational averaging makes the integrated expression even in the transverse coordinate and removes the apparent branch at $\mu=\pm1$.

A radial primitive for $S$ is
\[
 C=e^{ikr}B(r,\mu),\qquad B(r,\mu)=
       -\int_0^\infty e^{ikt}F\left(\frac1{r+t},\frac{r\mu}{r+t}\right)dt , \tag{10}
\]
where the constant tail is integrated by the Abel convention. For real coordinates this is $-\int_\rho^\infty sS(s,z)\,ds$ after the change of variable to the spherical radius. More explicitly write the primitive as a radial integral starting at $r$ with fixed $z$; the amplitude tends to the constant $a(0)$ and the remainder is $O_z(1/r)$. Thus the fundamental theorem of calculus gives $C_\rho=\rho S$. The formulas below give $C_z,C_{zz}=O_z(1)$ and asymptotic differentiability. To see the exact second equation, differentiate $C_{zz}+k^2 C+\rho S_\rho$ in $\rho$ and use the weighted equation; it is independent of $\rho$. At fixed real $z$, $C=e^{ikr}(a(0)/(ik)+O(1/r))$, $C_{zz}=O_z(1/r)$ and $\rho S_\rho=e^{ikr}(ik a(0)+O(1/r))$. The constant is therefore zero.

Work in a fixed closed subsector of $\Re r>0$ with large $|r|$ and bounded $\mu$. Integrate (10) twice by parts. The $j$th $t$ derivative of the amplitude for $j=1,2$ is bounded by $C_j(1+|r|)/(|r|+t)^{j+1}$ by the holomorphic bounds. This gives holomorphy by absolutely convergent integrals and
\[
 B=\frac{a(\mu)}{ik}+O(1/|r|),\quad
 B_r=O(|r|^{-2}),\qquad B_\mu=O(1)
\]
on a slightly smaller sector and disk by Cauchy estimates, with the analogous differentiated bounds. In particular $X=C_z+ikC$ and $Y=C_z-ikC$ solve (1) and have the vanishing end specified by (3) since
\[
 e^{-ikr}(C_z\pm ikC)=ik(\mu\pm1)B+\mu B_r+(1-\mu^2)B_\mu/r .
\]
This justifies all assertions about the radial primitive.

Let $z=t+iu$ with $t,u$ real and $|u|\le(1-\epsilon)\rho$. Then $\Re(\rho^2+z^2)\ge c_\epsilon(\rho^2+t^2)$; choose $r$ in the right half-plane. It lies in the sector $|\arg r|\le\pi/4$, and $|\mu|$ is bounded depending only on $\epsilon$. The holomorphic product $X^\#Y$, where $X^\#(\rho,z)=\overline{X(\rho,\bar z)}$, cancels the two spherical exponentials. The preceding estimate bounds it by
\[
 C_\epsilon\big(|1-\mu^2|+|r|^{-2}\big)
                  \le C'_\epsilon\,\rho^2/(\rho^2+t^2)
\]
for large $\rho$. Move the integration line to $u=-\operatorname{sign}(\lambda)(1-\epsilon)\rho$; the end segments tend to zero by the same bound. This proves (9). No continuation through or beneath the physical obstacle is involved.

## NVP-4. A local test detecting smooth admixtures, including the true forward belt

Allow an auxiliary axisymmetric incident smooth angular density in addition to $p$ and let $S$ denote the resulting total minus **only** $p$. Write
\[
 S=\sum_{\pm}e^{\pm ikr}\{a_\pm(\mu)/r+O(r^{-2})\}
\]
as in N78, including the required derivatives of the smooth amplitudes. Use (3) again. Direct integration from the poles as for (4) gives at each interior angle, uniformly on closed angular patches,
\[
 \begin{aligned}
 X&=(1+\mu)e^{ikr}a_+ +(\mu-1)e^{-ikr}a_- +2a_-(-1)e^{ikz}+O(r^{-1}),\\
 Y&=(\mu-1)e^{ikr}a_+ +(1+\mu)e^{-ikr}a_- -2a_-(1)e^{-ikz}+O(r^{-1}).
 \end{aligned}                                                    \tag{12}
\]
For the negative radial phase the leading coefficients follow by replacing the spherical exponent by $-ikr$ in the fixed-radius derivative calculation. At the initial pole a nonzero term must be removed, producing precisely the displayed axial terms. In particular these terms are not generally measured by a nonzero-frequency integral on the full infinite column, whose absolute convergence is not presumed here.

Fix $\mu_0$ in $(-1,1)$ other than $0,-1/3$, put $\sigma_0=\sqrt{1-\mu_0^2}$, $t_0=\mu_0/\sigma_0$, and take a smooth cutoff $\chi$ supported in a sufficiently small neighborhood of $t_0$. Then
\[
 \begin{split}
 \lim_{\rho\to\infty}
 \frac{ e^{-i(2k\sigma_0\rho+\pi/4)}}{\sqrt\rho}
     \int_{\mathbb R}\chi(z/\rho)e^{-2ik\mu_0 z}\bar X Y\,dz
   =\sqrt{\frac{\pi}{k\sigma_0^3}}\,
       \chi(t_0)(1-\mu_0)^2\overline{a_-(\mu_0)}a_+(\mu_0).
 \end{split}                                                       \tag{13}
\]
Indeed the positive spherical beat in (12) has coefficient $(1-\mu)^2\overline{a_-}a_+$ and after $z=\rho t$ its phase per unit $\rho$ is $2k(\sqrt{1+t^2}-\mu_0 t)$. Its unique stationary point is $t_0$, with second derivative $2k\sigma_0^3$. The other phases before the testing shift are $0,-2kr,\pm kr-kz,-2kz$, each nonstationary on a small enough support by the exclusions. Their contributions tend to zero after one integration by parts and normalization. Remainders are $O(1)$ before normalization. For the stationary coefficient one may change variable locally to the signed square root of the phase difference from its minimum, normalized to give the quadratic phase $k\sigma_0^3 v^2$ with derivative of the coordinate transformation one at zero. Subtracting the constant value of the smooth amplitude times a cutoff leaves a multiple of $v$, integrable by parts; the remaining Fresnel integral gives the displayed factor.

For the true R998 belt the added density is supported strictly in the forward hemisphere. On the opposite belt there are angles where $a_-$ is nonzero and $a_+$ is exactly the nontrivial analytic scattered profile, which cannot vanish on an open set. Thus (13) is nonzero for a suitable test although both axial correction constants in (12) vanish. For a pure field the same localized left side tends to zero and in fact is rapidly decreasing, by repeated $t$ integrations by parts in the nonoscillatory product of the analytic profiles in (10).

The complete pair also distinguishes an incoming-only residual as follows. The radial Cesàro means of $e^{-ikz}X$, $e^{ikz}Y$ at each fixed interior angle give the two endpoint constants in (12) since the other exponents have nonzero frequencies. If either is nonzero purity already fails. When both are zero,
\[
 \lim_{L\to\infty}\frac1L\int_L^{2L}
       \Im(\bar X\partial_r X+\bar Y\partial_rY)\,dr
       =2k(1+\mu^2)(|a_+|^2-|a_-|^2) .
\]
Use (1) to differentiate along the ray, or the two spherical terms in (12) with the differentiated bounds of N78. Thus zero endpoint constants, all vanishing tests (13), and nonnegative last expression everywhere in the interior imply $a_-=0$ by continuity. By the spherical integral end formula in N78 this is equivalent to the absence of the smooth additional incident density. This is only an end test. It makes no inference that a cap-truncated primitive obeys a one-way radiation condition.

## NVP-5. A family of exponentially weighted true wall identities; the R998 cap at infinity does not disappear

The distinction of NVP-4 extends to the **full** cylindrical flux, with no localization and no free-space substitution at the true wall. Set
\[
       \psi=e^{\gamma\rho-i\lambda z},
       \qquad \lambda\in\mathbb R\setminus\{0\},\qquad 0<\gamma<|\lambda| .
\]
For pure incidence the following identity holds on each actual exterior:
\[
\begin{split}
 \mathcal F_D(\gamma,\lambda)
 &:=\int_{\Gamma_D^{\rm mer}}\psi\,\mathcal J\cdot\nu\,d\ell
       -\int_{\text{both slit faces}}\psi\,\mathcal J\cdot n_{\rm slit}\,d\ell\\
 &=\lim_{R\to\infty}\int_{G_D^{\rm mer}\cap\{\rho<R\}}
      \psi\left(2\rho|S|^2-\gamma\mathcal J_\rho+i\lambda\mathcal J_z\right)
                         \,d\rho\,dz .                             \tag{14}
\end{split}
\]
First send the height cutoffs to infinity at **fixed** $R$, then take the radius limit. The formula is not an assertion of absolute volume convergence. All quantities on the left are the actual pressure primitives, phases and cut terms of NVP-2.

Indeed (2) gives this formula on the truncated region with the additional outer cylinder contribution
\[
    e^{\gamma R}\widehat{\mathcal J_\rho}(R,\lambda),
 \qquad  \widehat{\mathcal J_\rho}(R,\lambda)
                  =\int_{\mathbb R}e^{-i\lambda z}\mathcal J_\rho(R,z)\,dz .
\]
As in (7), the free-axis contribution vanishes and at bounded radii $\mathcal J_z=O(1/|z|)$ uniformly on the end caps. Hence the height limit of the combined volume expression exists by the identity and absolute convergence of the cylinder flux. For the radius limit apply (9) and the same estimate for $\rho^2|S|^2$: in the same strip $S^\# S$ has cancelling phases and is bounded by $C_\epsilon/(\rho^2+(\Re z)^2)$. Taking $\epsilon$ so that $(1-\epsilon)|\lambda|>\gamma$ makes the cylinder contribution tend to zero. Subtracting (14) between $A$ and $B$ in a match is justified at any common radius above both bodies and all bounded cuts. Where the same branches occur the volume terms cancel outside the shell. If the cuts give different continuations, the finite terms on the remaining pieces of the common exterior must also be kept.

For the genuine R998 mixed realization take $\mu_0<0$ in the open part of the opposite belt where both $a_+(\mu_0),a_-(\mu_0)$ are nonzero. Put $\lambda=2k\mu_0$, $\sigma_0=\sqrt{1-\mu_0^2}$. Then
\[
 \lim_{\rho\to\infty}\rho^{-1/2}e^{-i(2k\sigma_0\rho+\pi/4)}
                 \widehat{\mathcal J_\rho}(\rho,\lambda)
  = -2\mu_0(1-\mu_0)\sqrt{\frac{\pi}{k\sigma_0^3}}\,
                     \overline{a_-(\mu_0)}a_+(\mu_0)\ne0 .         \tag{15}
\]
In particular the term suppressed in the true pure wall formula is unbounded in modulus after the exponential weight.

To verify (15), all incoming amplitudes in the far expansion are supported strictly inside the negative hemisphere away from both poles. For a smooth belt input this follows by integration by parts on the sphere away from the antipodal stationary direction; equivalently the incoming coefficients come from derivatives of the smooth density at that direction. The inverse-radius correction in (12) can therefore be retained globally without a polar tail. More explicitly, for $\eta=\pm1$, write the amplitude of $e^{i\eta kr}/r$ as $a_\eta+b_\eta/r+O(r^{-2})$. Its contributions to the two primitives through order $1/r$ are
\[
 \begin{split}
 X_\eta&=e^{i\eta kr}(\mu+\eta)
                  [a_\eta+(b_\eta+a_\eta'/(ik))/r],\\
 Y_\eta&=e^{i\eta kr}(\mu-\eta)
                  [a_\eta+(b_\eta-a_\eta'/(ik))/r].
 \end{split}
\]
Direct substitution in the two angular derivative equations preceding (4) gives the stated terms for either sign. At the initial pole the negative-phase coefficients vanish in the belt test and the positive-phase ones have their geometric zero. The remaining errors are $O(r^{-2})$ uniformly by the integration by parts used in (4). The far symbol estimates follow directly from the compact scattering source plus the smooth angular integral. Any remainder of arbitrarily high order in that integral can first be chosen so small that its differentiated primitive contributes only $O(r^{-2})$.

In the uncut integral set $z=\rho t$. Errors of size $O(r^{-2})$ are integrable with norm $O(1/\rho)$. The first corrections of order $1/r$ cost $O(1)$ after integration since the noncompact ones contain the factor $1-\mu^2$. The leading nonoscillatory product amplitude after removing $e^{-i\lambda z}$ has an integrable $t$ derivative and decays as $O(1/(1+t^2))$, so its shifted integral is $O(1)$. The coefficient of $e^{2ikr}$ in the full flux is
\[
     ((1-\mu)^2-(1-\mu^2))\overline{a_-}a_+
                     =-2\mu(1-\mu)\overline{a_-}a_+ .
\]
The opposite radial beat is supported in the negative hemisphere, whereas its stationary point would be at $-\mu_0>0$. Its contribution is therefore $O(1)$ or smaller. The only remaining stationary contribution is precisely (15) by the local calculation in (13). This comparison does not assume that the two poles reflect any part of the mixed correction.

The geometrically real wall condition in (14) has now been retained together with a term at infinity that cannot be discarded for the mixed double wall. The test weights, however, are oscillatory. For instance a real nonzero superposition of the above weights at a fixed positive $\gamma$ with smooth frequency coefficients compactly supported in $|\lambda|>\gamma$ must change sign on every complete vertical line: its integral there is zero by Fourier inversion. Moreover the current terms in (14) are not pointwise nonnegative even before the oscillatory factor. Extending the exponential weight through $\lambda=0$ is not available from this estimate. Equation (8) has its own nonvanishing linear far subtraction instead. No sign-changing test is presumed to rule out a shell merely because its pure far term vanishes.

## NVP-6. Opposite polar phases force a real loss when a complete column is restricted to the actual shell

Suppose the given pure match occurs. At each regular radius
$R_A<\rho<R_B$ let $I=I(\rho)$ be the open set of $z$ for which the point lies in $B$. This is a nonempty bounded finite union of intervals by connectedness, strict nesting and regularity of the radial value. The entire vertical line is in $G_A$. Use the two normalized **scattered** primitives there, with the branches in (3). Put
\[
    G=\bar X Y,\qquad L=\mathcal J_\rho=G-\rho^2|S|^2 .
\]
Both functions are real analytic on the whole vertical line by the analytic field and the axial ODE in (1). Both have the exponential Fourier bound of (9) on sufficiently distant uncut cylinders. In fact for **each** $\rho>R_A$ their Fourier transforms have exponential decay with a positive strip width depending on the cylinder. To see the latter assertion, the compact single-layer representation continues $S$ holomorphically in $z$ to $|\Im z|<\rho-R_A$, since the transverse distance to each source is at least $\rho-R_A$. The square-root branch is positive for real heights. On each narrower strip $S=O(1/|\Re z|)$ and $S_\rho=O(1/|\Re z|^2)$ at both vertical ends by direct kernel estimates. Equations (1) continue $X,Y$ to that strip. At either end the vanishing member is $O(1/|\Re z|^2)$ by moving from the real line a bounded imaginary distance using (1) and (4); the other is bounded. Thus contour displacement is legitimate for the two products. This argument uses the actual inner source and does not assume continuation across $A$.

In contrast, neither compact restriction $\mathbf 1_I G$ nor $\mathbf 1_I L$ can have exponential, or even rapid, Fourier decay. For $L$ the obstruction explicitly uses **both** poles. If $L$ vanished on an open vertical interval it would vanish on the entire line. Its imaginary part in (2) would make $|C|$ constant there. This constant is nonzero since $a(1)\ne0$ by the forward optical theorem and nonzero scattering. In detail, the physical outgoing far coefficient has $\Im F(d)=k\int|F|^2/(16\pi^2)>0$ by the usual Green flux for the unit plane; the zero scattered field would contradict its true boundary trace. The real part of $L=0$ now gives
\[
               |C_z|^2=k^2|C|^2+\rho^2|S|^2 .
\]
Since $\Re(\bar C C_z)=0$, the continuous scalar $\Im(\bar C C_z)$ could never vanish. But $X=C_z+ikC$, $Y=C_z-ikC$, and their opposite vanishing ends force this scalar to tend to $k|C|^2$ as $z\to+\infty$ and $-k|C|^2$ as $z\to-\infty$. This is impossible. No phase of the total field is extracted.

Likewise $G$ cannot vanish on a vertical interval. Otherwise one analytic factor vanishes identically, so $S_\rho$ vanishes on the complete line by (1). The pure outgoing and decaying scalar cylindrical modes have nonzero radial derivatives at each regular real frequency by the strict radial energy argument after (6). Thus the longitudinal transform of $S$ would vanish almost everywhere on that cylinder and in its exterior, violating continuation. Alternatively, if $X$ vanishes identically the upper polar limit already contradicts the optical theorem.

For $G$ one can moreover identify actual nonzero **value jumps** at the endpoints at all but locally finitely many regular radii in $(R_A,R_B)$. The outer positive-radius meridian is analytic under a match. Here this needs only the planar equation: at any point take a nonzero real projection of $U_A$ as an analytic solution near that wall point. Its first nonzero homogeneous Taylor polynomial is a nonzero harmonic polynomial of positive degree $m$ because the principal part is the flat Laplacian there. Choose local real Cartesian meridian coordinates with tangent the horizontal axis, so the smooth wall has $y=x g(x)$, $g(0)=0$. The analytic function $x^{-m}f(x,xv)$ has a simple zero in $v$ at $(0,0)$ since the real nodal directions of a nonzero planar harmonic homogeneous polynomial are simple. The implicit function theorem proves analyticity of $g$. Thus $q_B$ and $\nu$ are real analytic along this connected positive-radius meridian. This local argument does not require analytic regularity at a pole.

On a wall arc the two total increments give exactly
\[
   \partial_\tau(pY)=\rho p q_B,\qquad
   \partial_\tau(p^{-1}X)=\rho\bar p q_B-2ik\rho\nu_z .
\]
The scattered $Y$ cannot vanish on an open arc by Cauchy uniqueness. Vanishing of the scattered $X$ on an arc would give $q_B=2ik\nu_z p$ and then this equality along the entire connected meridian by analyticity. The exterior scattered field would satisfy $S=-p$, $\partial_\nu S=ik\nu_z p$ on the complete wall. Its outward radiated power would be
$\Im\int_{\Gamma_B}\bar S\partial_\nu S\,dS=-k\int_{\Gamma_B}\nu_z\,dS=0$,
again impossible. The scattered primitives are analytic along each local wall arc by (1), since $S$ is the actual inner field minus $p$ in a collar. On every compact slab of radii strictly between $R_A$ and $R_B$ there can therefore be only finitely many zeros of their product on the wall, by compactness and isolated zeros. This uses no common branch through a torus cut: (3) gives a single branch on the whole cylinder $\rho>R_A$.

For $K=G$ or $L$, let $m$ be the smallest vanishing order of $K$ over all endpoints of $I$. It is finite by the preceding nonidentity proofs. Repeated ordinary integration by parts along the intervals gives the exact positive limit
\[
 \lim_{T\to\infty}\frac1T\int_T^{2T}
       \lambda^{2m+2}|\widehat{\mathbf 1_I K}(\lambda)|^2\,d\lambda
            =\sum_{z_j\in\partial I}|\partial_z^m K(z_j)|^2>0.       \tag{16}
\]
Indeed the leading coefficient after multiplication by $(i\lambda)^{m+1}$ is the sum of endpoint exponentials with their signed derivatives, with an $O(1/\lambda)$ remainder. Distinct endpoint frequencies are orthogonal in the limit of these averages. For $G$ generically $m=0$ and all the displayed jumps are nonzero.

Thus the complement trace has the same strictly positive tail cost, with the opposite leading complex amplitude, since the whole column is exponentially small. This is the precise obstruction to inferring the outgoing column constraint for the shell by zero extension. The pressure phase ratio does not remove it. Formula (16) and the complete-column exponential law can hold simultaneously through cancellation with the true exterior contribution.
