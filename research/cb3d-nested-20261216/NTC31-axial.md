# NTC31. Sign of the degenerate boundary terms and all common speed zeros

Use the signed real parameter pencil of NTC31-degree. For $0<t<1$ outside a finite set depending on the pressure zeros and common interior zeros of $(Y,v)$, each pressure detour correction $c_j$ of that note is **nonnegative**. At an isolated interior common zero the index of $Z_t$ is nonpositive if the first harmonic jet is real up to a phase. At an interior common zero with genuinely two-dimensional leading harmonic image the index is $+1$. The latter case occurs off the axis. Simple axis critical points with nonzero $v$ are saddles as well. All statements concern the index of the normalized vector $Z_t$ on the signed plane.

This assertion concerns the local exceptional values at those specified zeros only. Other wall crossings where $q\ne0$ are handled separately in the degree formula. In particular, no generic discreteness of radial turns of a merely smooth inner boundary is being assumed.

## 1. Off-axis homogeneous jets

At a common zero of $(Y,v)$ divide out the constant incident contribution locally: replace $u$ by
$u-u(\rho_0,z_0)e^{ik(z-z_0)}$.
This preserves both derivative fields, satisfies the same equation, and vanishes to order at least two. It cannot vanish identically by the actual far condition and hard wall. Write $\zeta=\delta\rho+i\delta z$. The first nonzero homogeneous term is planar harmonic, of degree $j+1$, $j\ge1$,
\[
              U=(a\zeta^{j+1}+b\bar\zeta^{j+1})/(j+1).
\]
If $|a|\ne|b|$ the normalized gradient field has leading term
\[
               j(|a|^2-|b|^2)\,|\zeta|^{2j-2}\zeta .
\]
Indeed at leading order $Y=a\zeta^j+b\bar\zeta^j$ and $v=i(a\zeta^j-b\bar\zeta^j)$. The mixed terms in the angular currents cancel, the two currents agree to leading order, and the $H$ term is one order smaller. This proves the positive index case. These common zeros have $K=0$ at their center, so the K-sign square inequality in N223 cannot rule them out by the nonzero-K extremum test.

If $|a|=|b|$, take a constant phase and scale so $U=\Re(\bar A\zeta^{j+1})/(j+1)$ with $|A|=1$. Then $U_\rho+iU_z=A\bar\zeta^j$, and the next imaginary homogeneous term of $u$ is harmonic with complex gradient $B\bar\zeta^{j+1}$ for some complex $B$, possibly zero. This follows by the real coefficients and the previously vanishing imaginary jets. Thus $Y,v$ have real leading components given by $U_\rho,U_z$ and the imaginary corrections are the two real components of
$B\bar\zeta^{j+1}-ikU$. Expanding the two current brackets with $D=2\partial_{\bar\zeta}$ gives, for $\psi=\arg\zeta$,
\[
    Z_t/|\zeta|^{2j}=a_0 e^{-2ij\psi}+b_0+d_0 e^{2i\psi}+O(|\zeta|),
\]
\[
 \begin{split}
 a_0&=-i(1-2t)AB/2+kt A^2/(2(j+1))-kt(1-t)A^2,\\
 b_0&=-i(j+1)\bar A B/2-kt/2,\qquad
 d_0=i j A\bar B/2-jkt/(2(j+1)).
 \end{split}                                                        \tag{1}
\]
For example the contribution from $-kU$ in the imaginary correction to $v$, before adding the $H$ term, is
$\frac{kt}2\{A^2\bar\zeta^{2j}/(j+1)-|\zeta|^{2j}
  - j\zeta^{j+1}\bar\zeta^{j-1}/(j+1)\}$.
The other leading terms use exactly the self-brackets of the real jets with their next imaginary parts.

Here $|d_0|=j|b_0|/(j+1)$ for real $t$. The same relation holds for the coefficients $b(t),d(t)$ at a nonpolar pressure zero in (2) of NTC31-degree, directly by complex conjugation inside their moduli. Consider the polynomial
$p(\xi)=a_0+\xi^j(b_0+d_0\xi)$.
If the two latter coefficients vanish its nonzero constant gives no roots. Otherwise its derivative is
$\xi^{j-1}(j b_0+(j+1)d_0\xi)$, which has a root on the unit circle. It is impossible for all $j+1$ roots of $p$ to be strictly inside the disk. Indeed if they were, at the boundary critical point $\xi_0$ the sum $\sum_{\alpha:p(\alpha)=0}1/(1-\alpha/\xi_0)$ would vanish despite each term having positive real part. Thus at most $j$ roots lie inside. Exclude the finitely many real $t$ with a unit root by the reciprocal-polynomial argument of NTC31-degree: as $|t|\to\infty$ the constant term dominates quadratically and the other terms are affine, for (1) as for the boundary jet. This proves the nonpositive interior index $2(\#\text{inside}-j)$, and the nonnegative half-disk correction in (3) of NTC31-degree.

## 2. The universal axial polynomial

On a free signed axis let $v(0,z)$ vanish to order $j\ge1$ at $z_0$. Subtract the same plane as above, with the value taken on the axis. The field now vanishes to order $n=j+1$ on the axis by $u_z-iku=v$, and has a full three-dimensional leading zonal harmonic of the same order. This follows either by the Taylor recursion of the axisymmetric equation, or since a nonzero homogeneous rotational harmonic is determined by its value on the positive axis. Work in linear coordinates centered at the point. Normalize by a nonzero constant so that the leading term is
$U=R^n P_n(z/R)$, $P_n$ the zonal polynomial with $P_n(1)=1$. The imaginary correction at order $n+1$ is $c W$, $c$ real, with $W=R^{n+1}P_{n+1}(z/R)$. It is harmonic since the lower-order imaginary jets vanish. The same expression at a pressure zero on the axis uses $c=0$ by NTC31-degree §3. Put
\[
        a=U_\rho,\quad b=U_z,\quad w=a+ib,\quad
        Q_0=\rho(b b_\rho-a b_z),\quad P_0=\rho(a b_\rho+b b_z).
\]
The quantities $Q_0,P_0$ in this paragraph are local polynomials. We have
$W_z=(n+1)U$, $W_\rho=z a-\rho b$, by axial harmonicity, homogeneity and normalization. In detail, differentiate $W$ vertically and use uniqueness of the zonal harmonic. The second identity follows by applying Euler's relation to $W_\rho$ and substituting $W_{\rho\rho}=-W_\rho/\rho-(n+1)b$.

The leading imaginary corrections to the real fields $a,b$ are $cW_\rho$ and $((n+1)c-k)U$. Hence the leading normalized currents are
\[
 \begin{split}
       DT/\rho&\sim c(a^2+Q_0+i(2ab+P_0)),\\
       DV/\rho&\sim ((n+1)c-k)(b^2+Q_0+iP_0)/n
 \end{split}
\]
where the notation denotes the degree $2n-2$ terms even if zero. To verify, use
$z b_\rho=n a+\rho b_z$ and $\rho b_\rho+z b_z=(n-1)b$, from harmonicity and homogeneity. The real radial entries before simplification are $c((n+1)a^2-W_\rho b_\rho)$ and $((n+1)c-k)(b^2-U b_z)$. The vertical entries are the negative corresponding radial brackets, giving the formulas. Including the stress, on the unit circle the degree $2n-2$ part of $Z_t$ is
\[
             A w^2+D_0 B,\qquad B=b^2+Q_0+iP_0,\qquad
       A=(1-t)(c-kt),\quad D_0=(1-t)c+t((n+1)c-k)/n .               \tag{2}
\]

## 3. Rotation of the two axial directions

Use clockwise polar angle $\theta$, $(\rho,z)=(\sin\theta,\cos\theta)$ on the unit circle. The vector $w$ never vanishes by uniqueness in the angular equation and the nonzero axial normalization. On $0<\theta<\pi$ write $\phi=\arg w$. Substituting Euler's relations or differentiating the zonal polynomial gives
\[
 b'=n a,\qquad a'=-(n-1)b-a\cot\theta,\qquad
 p=\phi'=n-1+\cos^2\phi+\cot\theta\sin\phi\cos\phi.
\]
The unit-radius identities used here include $b=nP_{n-1}(\cos\theta)$ and $a=b'/n$. Indeed $\partial_z U$ is the normalized harmonic of degree $n-1$ times $n$, and $b'=\cos\theta\,b_\rho-\sin\theta\,b_z=n a$. Apply the angular Laplace equation of degree $n-1$ for the second identity. With
\[
            W_0=\sin\phi\cos\phi+\cot\theta\sin^2\phi,
\]
one obtains by direct differentiation
\[
              p'=n\cot\theta-(2p+1)W_0,\qquad
              W_0'=p(p+1)-n^2-W_0^2.                              \tag{3}
\]
For the latter use
$1-2(n-p)=\cos(2\phi)+\cot\theta\sin(2\phi)$ and
$(n-p)^2+W_0^2=\sin^2\phi/\sin^2\theta$.
The pole limit of $p$ is $(n-1)/2$, since $a(0)=0$, $b(0)=n$ and $2a'(0)=-(n-1)n$ by the preceding angular equation. In fact
\[
                            p\ge(n-1)/2 .
\]
For $0<\theta<\pi/2$ at any point with $0\le p\le(n-1)/2$ the expression for $p$ forces $\sin\phi\cos\phi<0$, so $W_0<\cot\theta$. Formula (3) gives $p'>0$ throughout this range. Starting at the stated positive limit the function cannot go below that range's upper endpoint, by continuity and integration on a putative interval of decrease. The other half follows by reflection of the zonal harmonic, and the middle angle by continuity.

Now
\[
      Q_0=\sin^2\theta\,p\,|w|^2,\qquad
      e^{i\theta} B=n(bU+i\sin\theta\,|w|^2)
                   =\sin\theta\,|w|^2(W_0+i n).
\]
Both follow by substituting $b_\rho=(n-1)\sin\theta\, b+n\cos\theta\,a$ and $b_z=(n-1)\cos\theta\, b-n\sin\theta\,a$. In particular $\Re B=b^2+Q_0$ is positive on the whole circle, including the poles. By (3),
\[
 \frac{d}{d\theta}\arg(w^2/B)
     =1+2p+\frac{n W_0'}{n^2+W_0^2}
     =1+2p-n+\frac{n p(p+1)}{n^2+W_0^2}>0 .                         \tag{4}
\]
All angular polynomials in (2) are $\pi$-periodic, so the result continues with the same increasing orientation around the rest of the circle.

If $A\ne0$, the clockwise winding of (2) equals the winding of $w^2/B$ about $-D_0/A$, since $B$ has winding zero. This is nonnegative about every point outside the trace: for a nonzero target count crossings of the ray from that point away from zero along the radial direction. By (4) all regular crossings have positive sign, and one can perturb the target slightly to avoid the pole directions. The origin itself has positive winding. If $A=0$ and $D_0\ne0$ the winding is zero. Only finitely many real parameters require exclusion for the nonvanishing of (2). Indeed the real targets attained by $w^2/B$ form a finite set by (4), the polynomial $A$ is quadratic and $D_0$ is a nonzero polynomial of degree at most one. This proves the nonpositive index for the positively oriented full circle, and the nonnegative correction for a deleted half circle at a polar pressure zero.

## 4. Other axis crossings and finiteness

When $v(0,z)\ne0$, write $g(z)=[v,v_z]/|v|^2$ on the axis. By radial parity the normalized vector has first component
\[
           f(z)+O(\rho^2),\qquad
                  f=t |v|^2 (g+k(1-t)),
\]
and second component $\rho f'(z)/2+O(\rho^3)$. The latter follows by integrating $\partial_\rho L_t=\rho(f+O(\rho^2))$ from the axis, on which the stream is constant locally. A simple zero of $f$ is a saddle of index $-1$ for the normalized field, since its linear determinant is $-f'(z)^2/2$.

The common zeros treated in §§1–3 are finite on the physical signed exterior including wall zeros. A common interior zero is isolated by the gradient of its leading harmonic jet, which has a nonzero two-component norm in every direction in the planar harmonic case and by the zonal argument on the axis. The same isolation on the fluid side holds at the pressure zeros by their leading jets. Pressure zeros are finite by the wall result used in NTC31-degree. There is no accumulation at regular wall points or at infinity by NTC31-remote. Thus the local parameter exclusions for these jets are finite in total.

This does not classify the nonzero-speed interior critical points away from $K=0$. In particular a positive index there cannot be contradicted using (4), which concerns only the stated local jets.
