# Does one prescribed plane determine every legal three-dimensional Dirichlet obstacle?

## A transverse bound and the cost of a long forward tip

Use the original CB conditions and the normalization in [forward.md](forward.md), with arbitrary center, frequency one and $d=e_3$ after rotation and scaling. There is just the physical coefficient-one plane $p=e^{iz}$, a complete smooth legal wall, zero Dirichlet data there, and the three-dimensional outgoing correction with full FF4 column $F$. Write $x=(X,z)$, $r=|x|$, and
\[
       L=\max_{\bar A}r,\qquad H=\max_{\bar A}(r-z),\qquad
       S=\min\{j\ge1:\ \|F_\ell\|_2\le(j/(2\ell))^\ell\
                                             \text{ for all }\ell\ge j\}.
\]
The minimum is over integers. The full angular rows are taken at the selected center, not just the forward values or the odd azimuthal orders. We prove two additional bounds, with numerical constants:
\[
 \begin{split}
      \max_{\bar A}|X|&\le C S &&\text{for every legal realizer},\\
                       L&\le C S^{4/3} &&\text{if $A$ is a positive radial graph
                                                   about this center}.
 \end{split}                                                        \tag{F1}
\]
The first is an absolute transverse bound even at large positive heights. The second excludes forward escape beyond a superlinear scale in the measured tail. It is not a bound by $H$ alone. No minimum angular aperture or tip slope is used.

## 1. A vertical fiber kept outside the equivalent sources

By the optical identity and the full spherical tail, §3 of the forward calculation gives a representation on $r>R_0=10(S+1)$ by outgoing single and double layers on $|y|=R_0$ with summed density variation at most $C S^2$. The estimate uses $dS=R_0^2d\omega$ in passing from the stated angular mass bound on the artificial sphere. The total
\[
                    U_*(x)=e^{iz}+v_*(x)
\]
is defined on that entire exterior of the artificial sphere, even if the original material crosses it. It agrees with the true own field on the unbounded component outside both by continuation from infinity. All the real and complex evaluations below use this one analytic Helmholtz solution. In particular there is no source placed on the original wall in the continued region.

Fix $\rho_0=C_0(S+1)$ with $C_0$ large. Use real parameters $\rho>\rho_0$, $|u|<1$, and vertical fibers $x=(\rho,u,\zeta)$ with $\zeta=s-it$. For a source point write
\[
           p_1=s-y_3,\quad b=|(\rho,u)-y_\perp|,\quad
           D_y=\sqrt{(p_1-it)^2+b^2}=A_1-i B_1 .
\]
Use the branch with positive real part. Take $0\le t\le \eta\sqrt{s^2+\rho_0^2}$ for a fixed small positive $\eta$. Since $R_0\ll\rho_0$ and $b\ge\rho-R_0$, the real part of the square dominates $c(s^2+\rho^2)$ and
\[
         |D_y|\asymp\sqrt{s^2+\rho^2},\quad
         |x-y|\le C|D_y|,\quad A_1 B_1=p_1t .
\]
The fraction of the imaginary displacement retained after division by the incident plane satisfies
\[
         t-B_1\ge c t\,\frac{b^2}{s^2+\rho^2}\ge0 .                \tag{F2}
\]
Indeed $(t^2-B_1^2)(t^2+A_1^2)=t^2 b^2$ and $|B_1|\le t$. On the full lower contour with equality in the height restriction this gives
\[
                t-B_1\ge c\,\frac{\rho_0^2}{\sqrt{s^2+\rho_0^2}}.
\]
Hence with $D=\sqrt{s^2+\rho_0^2}$, the corrected outgoing part satisfies
\[
         |e^{-i\zeta}v_*(\rho,u,\zeta)|
                   \le \frac{C S^2}{D} e^{-c\rho_0^2/D}
                   \le \frac{C' S^2}{\rho_0^2} <\tfrac12 .          \tag{F3}
\]
This optimization uses all positive values of $D$, in particular downstream distances much larger than $\rho_0$. The double-layer normal factors remain bounded by the first line above. Thus $U_*$ is nonzero on the lower contour and its holomorphic conjugate reflection $U_*^-$ is nonzero on the upper one. Close by vertical segments at $s=\pm M$ with $M\gg L+S^2+1$. Use the bound without the exponential on their respective halves by (F2). The two functions have no common zero on the boundary.

For completeness the projection argument is local in the two parameters. Around the finitely many common zeros in this compact contour at a given parameter, take disjoint small disks avoiding zeros of $U_*$ on each circumference. Their roots counted with multiplicity have a monic polynomial with holomorphic coefficients in the complexified parameters, by the argument principle and Newton identities. The product of $U_*^-$ over the roots of $U_*$ in each disk is holomorphic by symmetric holomorphic dependence, or by evaluating its convergent Taylor series on the companion matrix and taking a determinant. No additional common zeros occur outside the disks locally by compactness. Thus the set of real parameters with a common zero inside is closed and locally real analytic. If it contains an open set, it contains the connected parameter region by the identity principle. But for fixed $u$ and $\rho\to\infty$ on this fixed closed contour and its interior, the outgoing layers tend to zero uniformly while the plane stays bounded below. This rules out such an open set.

If an open material point had horizontal norm greater than $\rho_0$, rotate horizontally so that $u=0$ there. An open set of the real fibers would enter the material. Their first contacts from $s=-M$ are outside the equivalent sphere and on the own exterior side of the true material with continuation from infinity. Hence $U_*=0$ there by the actual Dirichlet condition, giving real common zeros. This contradiction proves the first assertion of (F1), also for the closure by approximation. We will use (218) from the forward calculation only to exclude large backward radii. In that use the source bound $C S^2$ is sufficient.

## 2. A genuinely closed current in a radial tip

Assume now $A=\{r<a(\omega)\}$ with $a>0$ smooth. If $L\le C_* S$ for any sufficiently large fixed numerical $C_*$ the second assertion follows. Otherwise take $L>C_* S$ with $C_*$ large enough for all the estimates below. For $r\ge L/5$ every point on the true wall is outside the equivalent sphere. A radial exterior segment from it to infinity lies outside the actual material and the sphere. Hence $U_*$ vanishes on all these wall portions, and solves Helmholtz also on the **inside** of that part of the wall. This is an analytic continuation justified by the full measured tail, not a continuation assumption on arbitrary own fields. The elementary size bound for the layers at a point of radius $L$ already gives
\[
                              L\le C S^2 .                          \tag{F4}
\]

For $L/4\le r\le L$ let
\[
   \Omega_r=\{\omega:a(\omega)>r\},\qquad
   g(r,\omega)=e^{-ir}U_*(r\omega),\qquad
   M(r)=\|g(r,\cdot)\|_{L^2(\Omega_r)} .
\]
These angular sets decrease as $r$ increases. By (218) and the first assertion of (F1), for every $\omega\in\Omega_{L/4}$,
\[
                \omega_3>0,\qquad
          1-\omega_3\le C S^2/L^2 .                               \tag{F5}
\]
Indeed $r(1-\omega_3)\le C S$ gives positivity, then $r^2(1-\omega_3^2)\le C S^2$ gives the stronger estimate. It holds also on their closure.

The physical current of the continued solution is divergence free in $A\cap\{r>L/5\}$. Its normal component on the true wall there is zero. Integration over the part of $A$ beyond a radius therefore yields
\[
          \int_{\Omega_r} \Im(\overline{U_*}\partial_r U_*)\,d\omega=0,
          \qquad
          M(r)^2=-\Im\int_{\Omega_r}\bar g\,g_r\,d\omega .           \tag{F6}
\]
For regular slice values use the divergence theorem, the factor $r^2$ being common. At every exceptional radius use continuity: directions on which $a=r$ contribute zero to the integrands by the wall condition, and the fields and derivatives are bounded at each fixed geometry. Thus $M$ is continuous as well. Whenever $M(r)>0$,
\[
                     \|g_r(r,\cdot)\|_{L^2(\Omega_r)}\ge M(r).
                                                                    \tag{F7}
\]
The minus sign in (F6) is essential. This is a flux through the actual solid tip of the justified continuation; there is no claim that the original field was prescribed inside the solid.

## 3. Small analytic type in the radial variable

Put
\[
                       N=1+S^2/L+\log(2+L+S).
\]
On a fixed complex neighborhood of the scaled real interval $1/4\le x\le1$ we have
\[
                   |g(Lx,\omega)|\le e^{C N}
                                    \quad(\omega\in\Omega_{L/4}).   \tag{F8}
\]
Indeed for $\zeta=Lx$ and $|\zeta|\ge c L$ the equivalent-layer distance has the analytic expansion
\[
 D_y=\sqrt{\zeta^2-2\zeta\omega\cdot y+|y|^2}
        =\zeta-\omega\cdot y+O(S^2/|\zeta|)
\]
on the branch from positive $\zeta$. The real term $\omega\cdot y$ costs no modulus, and the denominators and double-layer factors are bounded as before. The normalized plane has growth at most $\exp(C L(1-\omega_3))$ by (F5). We may use a disk centered at $5/8$ of radius $1/2$, for example, by taking $C_*$ sufficiently large.

We need a lower bound that does not assume a thick tip. Choose $\omega_*$ with $a(\omega_*)=L$. The same layer expansion shows that on $|t|<4$ the function
\[
        h(t)=e^{-iL/t}v_*((L/t)\omega_*)
\]
extends holomorphically across zero with $h(0)=0$ and $|h|\le e^{C N}$. In fact the constant distance term is real, the remainder is $O(S^2|t|/L)$, and every normalized kernel has the factor $t/L$. On the fixed annulus $1/3<|t|<3$,
\[
           G(t)=g(L/t,\omega_*)=e^{-i\nu/t}+h(t),\qquad
                 \nu=L(1-(\omega_*)_3)\le C S^2/L .
\]
Its constant Laurent coefficient is exactly one. Consequently
\[
              \max_{4/3\le t\le 3/2}|G(t)|\ge e^{-C' N}.            \tag{F9}
\]
Here is a justification of the quantitative propagation used in this estimate. The maximum on the unit circle is at least one by the Laurent coefficient. On a fixed annulus compactly inside the displayed one containing both that circle and the indicated segment, $|G|\le e^{C N}$. If the maximum on the segment is $\eta\le1$, the maximum principle for $\log|G|$ on a small upper half-disk with diameter inside the segment gives a bound $\eta^\theta e^{C N}$ on a fixed smaller interior disk for some numerical $\theta>0$. For example the harmonic measure of the diameter is positive and bounded below there by the disk Poisson formula after a conformal map of the half-disk. Equivalently use the harmonic barrier from the argument of the ratio of the distances in the complex plane to the two ends of the diameter. A fixed finite chain of overlapping disks inside the annulus carries the estimate to a cover of the unit circle, with another fixed positive exponent by the three-circles inequality on concentric disks. This proves (F9).

At the real radius $r_0=L/t$ supplied by (F9) the chosen radial point is interior to the actual tip. Extend $U_*$ by zero **outside** the local solid in this region. Its squared modulus satisfies the local mean estimate
\[
         |U_*(r_0\omega_*)|^2
              \le C\int_{A\cap B(r_0\omega_*,1)} |U_*|^2 .
\]
For instance $e^s U_*$ is harmonic with the extra real variable $s$ in the product of the tip and an interval. Its squared modulus extended by zero across its zero wall is subharmonic there by the zero-trace test, and the ordinary ball mean bound applies. This argument is insensitive to very small cross sections. Since $2L/3\le r_0\le3L/4$, polar integration and (F9) give
\[
                 \max_{3L/5\le r\le 4L/5} M(r)\ge e^{-C''N}.       \tag{F10}
\]
The polynomial volume factor is absorbed in $N$.

## 4. One-sided propagation at a weighted maximum

Take a sufficiently large **fixed** $A_0>0$, and maximize
\[
                       e^{A_0Nr/L} M(r)
\]
on $[L/4,L]$. By (F8) on the first half and (F10) on the later interval, the maximum is attained at $L/2<r_*<L$. Indeed the later interval begins at $3L/5$, and $M(L)=0$. Freeze $\Omega_*=\Omega_{r_*}$ and put $x_*=r_*/L$. Now use the holomorphic function with values in $L^2(\Omega_*)$
\[
                       f(x)=e^{A_0Nx}g(Lx,\cdot)|_{\Omega_*}.
\]
On $[1/4,x_*]$ we have $\|f(x)\|\le\|f(x_*)\|$ by the nesting of $\Omega_r$. This is the step that uses the star property in the estimate, in addition to the earlier verification of true wall continuation. Also $\|f(x_*)\|\ge e^{-C N}$ by (F10), and on the complex disk in (F8) the norm of $f$ is at most $e^{C_{A_0}N}$.

Take the Taylor polynomial $P_n$ of $f$ at $5/8$ of degree $n=\lceil C_1 N\rceil$ with $C_1$ a sufficiently large numerical constant after $A_0$ has been fixed. Cauchy's integral on the circle of radius $1/2$, and the ratio $3/4$ on the real interval, give
\[
     \sup_{1/4\le x\le1}(\|f-P_n\|+\|f'-P_n'\|)\le\|f(x_*)\|.
\]
In particular the endpoint derivative estimate on $[1/4,x_*]$ of length at least $1/4$ yields
\[
      \|f'(x_*)\|\le C n^2\|f(x_*)\|.                               \tag{F11}
\]
For clarity, on $[-1,1]$ the derivative weights at $1$ in Lagrange interpolation at $x_j=\cos(j\pi/n)$ have signs $(-1)^j$. For $j>0$ this follows by removing the simple zero at $1$ in the numerator of the basis polynomial and counting the signs in its denominator. For $j=0$ it follows by logarithmic differentiation at $1$. Their absolute sum is thus the derivative at $1$ of the interpolating polynomial with data $(-1)^j$, namely $T_n'(1)=n^2$ for $T_n(\cos t)=\cos(nt)$. The triangle inequality gives the same bound for Hilbert values. Affine rescaling and the Taylor errors give (F11).

The imaginary part of the pairing at $x_*$ has a different exact size, by (F6):
\[
             \Im\int_{\Omega_*}\overline{f(x_*)}f'(x_*)\,d\omega
                           = -L\|f(x_*)\|^2 .
\]
The real exponential weight contributes no imaginary part. Thus
\[
             L\le C N^2\le C'\big[1+S^4/L^2+\log^2(2+S)\big],       \tag{F12}
\]
using (F4). If the middle term on the right controls $L$, the result follows by cubing. Otherwise the logarithmic bound suffices. This proves (F1).

The two one-dimensional arguments are different. In the horizontal exclusion the incoming and outgoing phases separate on a vertical complex contour. In the forward estimate a real radial current is closed by the actual wall and the measured tail permits continuation to its inside. A pure incident plane gives the Laurent coefficient in (F9) and the small radial type in (F8). There is no replacement of the total field by a single traveling phase or an assumption that the actual scattered part has a finite harmonic expansion. The proof gives neither $L=O(S)$ nor an exclusion based only on $H$.
