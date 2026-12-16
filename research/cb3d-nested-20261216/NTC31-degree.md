# NTC31. Complete meridian degree of the current pencil with pressure-zero corrections

Use the reflected signed meridian with plane coordinates $(\rho,z)$, using the even extension of $u$ in signed radius. Put
\[
 Z_t=(DL_t)/\rho,\qquad D=\partial_\rho+i\partial_z .
\]
The weighted formulas for $Z_t$ extend across the free axis, with even radial and odd vertical components for real $t$. We identify a complex scalar with a real two-dimensional vector. We may continue the polynomial $Z_t$ in **the parameter** $t$ to complex values, retaining each of its original complex coefficients. For nonreal $t$ no claim is made that this vector field is still a gradient of a real height, or that the real square inequality holds. This continuation is used to handle the possible continuum of exceptional real parameters at a smooth wall.

Take $t$ sufficiently close to a compact interval $I\subset(0,1)$. We specify a planar measure-zero exceptional parameter set below. For a genuine wall $D_0$, use all its signed meridian loops, with the normal $N=\nu_\rho+i\nu_z$ pointing out of the material and $h=[q,\partial_\tau q]/|q|^2$ in the orientation $\tau=(\nu_z,-\nu_\rho)$. This $h$ extends smoothly at each finite-order pressure zero, by dividing $q(s)$ by the signed power of arclength at that point. Set
\[
 W_{D_0}(t)=\sum_{\rm loops}
         \operatorname{wind}_{\rm counterclockwise}(hN+kt,0).
\]
Counterclockwise here orients each curve around its material disk. If the body avoids the axis there are two reflected loops. At a pressure zero let $c_j(t)$ be the local detour number computed in §§2–3, and put $C_{D_0}(t)=\sum_j c_j(t)$.

For the large truncated signed exterior of $D_0$ cut off small half disks on the fluid side at all wall pressure zeros. For the shell do the same on its own side at both walls. The winding of $Z_t$ on the positively oriented boundary of each resulting domain is
\[
 \begin{split}
             I_{\rm ext}(D_0;t)&=1-W_{D_0}(t)+C_{D_0}(t),\\
             I_{\rm shell}(t)&=W_B(t)-W_A(t)+C_A(t)+C_B(t).         \tag{1}
 \end{split}
\]
For a real parameter satisfying the nonvanishing conditions below these are index balances for the original normalized vector fields. The boundary degree does not require isolated interior zeros. If all zeros are isolated it counts the sum of their indices. No shell degree is set equal to zero by fiat.

## 1. Regular boundary and infinity

Off the pressure zeros the normalized wall vector is
\[
                  Z_t=-|q|^2(l\nu_\rho-i t\nu_z) N (hN+kt)
\]
by NTC31-projective. This holds also for reflected loops and the regular poles by parity and continuity. For real $t\in(0,1)$ the first two factors $l\nu_\rho-i t\nu_z$ and $N$ have opposite winding and are nonzero. This persists in a neighborhood of $I$. Omit any $t$ on the smooth compact curves $-hN/k$ in the parameter plane, so the remaining factor is nonzero including at the divided pressure values.

At infinity NTC31-remote gives winding $+1$ for real $t\in I$. It persists uniformly in a sufficiently small complex neighborhood. To see uniformity, the same expansions of that note give
\[
        |\nabla Y|+|\nabla v|\le C(|Y|+|v|)
\]
on all sufficiently large circles. Radial derivatives are already covered by that proof. For angular derivatives in (2) there one must apply $R^{-1}\partial_\theta$. Near the forward pole the resulting bound is $O(1/R)$ in the reduced vector, dominated by $\sin\theta+1/R$. At an interior zero with $w\sqrt R$ bounded the largest derivative comes from $a_\theta/R=O(R^{-(m+1)/2})$. In the complementary regime it is $o(|w|^m)$ by the same differentiated polynomial series. At the backward pole the extra differentiation costs at most $O(R^{-m-1/2})$ in the bounded $X=(1+\cos\theta)R$ regime and $o((1+\cos\theta)^m)$ in the large $X$ regime for a zero of order $m$ in $1+\cos\theta$. These estimates include derivatives of the terms involving $a_R-a/R$ and $a_\theta/R$ by retaining two additional terms in the expansion. Thus the change in the normalized vector under a small parameter perturbation is bounded by $C_I|\delta t|(|Y|^2+|v|^2)$, which preserves the direction bound in NTC31-remote. For degree on a single chosen large circle one may instead use compactness and continuity there.

## 2. A nonpolar pressure zero

Suppose $q$ has order $j\ge1$ in wall arclength at $\rho\ne0$, and let $N$ and $h$ denote their values at that point. Write $\zeta=\delta\rho+i\delta z=-i N w$, $w=s+i b$, with $s,b$ the **linear** tangent and normal coordinates there. Divide the field by the nonzero leading complex coefficient of $q(s)$ so that its leading pressure is $s^j$. This changes $Z_t$ by a positive constant. The first nonzero homogeneous parts of $\Re u$ and the possible next imaginary part are
\[
         U=\Im w^{j+1}/(j+1),\qquad
         U_1=h\,\Im w^{j+2}/(j+2).
\]
Indeed vanishing Dirichlet data and the pressure jets determine the solution jets recursively by the second-order equation in normal coordinates. All earlier jets are zero, so the leading equation is the planar Laplace equation with the flat tangent as boundary. After the leading phase is removed the same argument on the imaginary part gives the next homogeneous term. Pressure order finiteness at a smooth true wall is used here as in NCH-04 and NCH-12. The omitted real term of degree $j+2$ does not affect the leading currents, since a real field alone contributes no self-bracket.

Set $\psi=\arg w$, $r=1-2t$. The leading vector is
\[
   \frac{-2Z_t}{|w|^{2j}}=
              a(t)e^{-2ij\psi}+b(t)+d(t)e^{2i\psi}+O(|w|),          \tag{2}
\]
where
\[
 \begin{split}
 a(t)&=h rN^3+kt(2l-1/(j+1))N^2,\\
 b(t)&=(j+1)h N+kt,\\
 d(t)&=-j h N-jkt N^2/(j+1).
 \end{split}
\]
For verification let $a_0+i b_0=N\bar w^j$ be the two real leading components of the gradient. The leading imaginary corrections to $Y,v$ are $a_1,b_1$ given by
$a_1+i b_1=hN\bar w^{j+1}-ikU$.
For real $t$ use $D=-2iN\partial_{\bar w}$ and expand
\[
 -2N\{l(a_0\partial_{\bar w}a_1-a_1\partial_{\bar w}a_0)
       +t(b_0\partial_{\bar w}b_1-b_1\partial_{\bar w}b_0)\}
                         -k t l(N\bar w^j)^2.
\]
This is the leading part of $Z_t$. The $h$ terms inside braces sum to
$\tfrac h4\{r N^2\bar w^{2j}+(j+1)|w|^{2j}-j w^{j+1}\bar w^{j-1}\}$.
The $k$ term inside is
$-\tfrac {kt}4\{N\bar w^{2j}/(j+1)-\bar N |w|^{2j}
             +jN w^{j+1}\bar w^{j-1}/(j+1)\}$.
This gives (2), then polynomial continuation applies. At $\psi=0$ the sum is $(1+rN^2)(hN+kt)$ as required by the regular boundary formula.

Omit parameters for which
\[
                       p_t(\xi)=a(t)+b(t)\xi^j+d(t)\xi^{j+1}
\]
has a unit-circle zero. This excludes a planar null set: for each $|\xi|=1$ this is a quadratic in $t$ with leading coefficient $-2kN^2\ne0$, so the two parameter choices are smooth curves except at the finitely many zeros of their polynomial discriminant, or a single smooth curve if the discriminant vanishes identically. In fact the excluded **real** parameters of this test are finite. A unit root for real $t$ is a common root with its conjugate reciprocal polynomial of formal degree $j+1$. Their resultant is nonzero for large real $|t|$ since then $|a|>|b|+|d|$ and all roots of $p_t$ lie outside the closed disk while those of the reciprocal lie inside. The leading coefficient of $p_t$ is nonzero there, as $j\ge1$. The resultant is a polynomial in real $t$.

Traversing a deleted half circle with the domain to the left decreases $\psi$ by $\pi+o(1)$. The angular correction to the winding is therefore
\[
                     c_j(t)=j-\#\{\xi:\ p_t(\xi)=0,\ |\xi|<1\},    \tag{3}
\]
counting multiplicities by the argument principle. The leading expression is $\pi$-periodic and nonvanishing under the stated test, so the same detour correction applies on either side.

## 3. A polar pressure zero

Here the signed pressure has even order $j\ge2$ in signed arclength by evenness. Normalize the phase as above. Let $U$ be the real homogeneous axisymmetric harmonic polynomial of degree $j+1$ with value zero on the equatorial tangent plane and normal derivative $\rho^j$ there. The linear axis coordinate in this paragraph is $z-z_0$. This is the leading jet of $u$ in the three-dimensional equation, by the same Cauchy recursion in smooth Cartesian coordinates. The imaginary part has zero jets through degree $j+2$ since the next odd pressure power vanishes. The existence and the normalization of $U$ follow also from the zonal harmonic of degree $j+1$, which is odd across this equator. Write $w=U_\rho+iU_z$.

On the unit circle in these linear coordinates the leading vector after removal of the positive radial factor of degree $2j$ is
\[
                Z_t^{(0)}=kt\{i U_z w-i U w_z-l w^2\}.             \tag{4}
\]
Indeed the only leading bracket is that of $v$, whose components at the necessary orders are $U_z,-kU$. The stress contributes $-ktl w^2$. The polynomial $w$ does not vanish on the unit circle: in the open angular interval its vanishing would impose both zero Cauchy data on the angular zonal-harmonic ordinary differential equation, and at the poles the normalized zonal harmonic is nonzero. One can see the latter from the polynomial formula for the zonal harmonic or by recurrence about a pole in the rotational Laplace equation. Omit $t=0$ and the image of
$1-i(U_z w-U w_z)/w^2$
on that circle. This is again a planar null set. Then (4) is nonzero and has period $\pi$ in direction. The correction $c_j(t)$ is minus one half of its winding on the positively oriented full unit circle. This prescription uses only an explicit finite-degree polynomial and is independent of which available side is used. The end directions along the wall agree with the divided pressure formula by (4) with $U=0$ and $w=iU_z$.

## 4. Assembly

The excluded parameter images are a finite union of null sets. For parameters outside them the signed normalized field is nonzero on the modified boundaries when the disks are small enough. The regular factors have continuous divided traces across all deleted points. Along the shrinking half-circle arcs (2) and (4) determine the entire additional winding, with uniform relative errors tending to zero. On regular parts the clockwise exterior wall contributes $-W_{D_0}$ and the counterclockwise shell outer wall contributes $W_B$. This proves (1) including both axial topologies, with no need for isolated interior zeros or single-valued stream constants.

These balances are compatible upon gluing. A pressure zero of the outer wall, viewed as an interior point of the exterior of the inner body, has full local degree $-2c_j$ under the same nonvanishing hypotheses by (2) or (4). Reinstating the omitted whole disks therefore gives exactly $I_{\rm ext}(A;t)$ from the two other counts. There is no positive index defect from gluing alone.
