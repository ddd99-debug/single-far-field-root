# NFA53-7. An exact radial energy gap for simultaneous incoming and outgoing terms

Use the genuine exterior of one body. Allow a smooth zonal Herglotz addition to the given plane for the countertest as in NFA53-3. Write $H=U-p$, $s=\bar p H=w-1$, $h=|H|$, and $A=|a_+|, B=|a_-|$ for the full outgoing and incoming coefficients of $H$. Use $x=1-\mu$, $a(v)=|A+B e^{iv}|$, $d=A^2-B^2$, and $\langle\cdot\rangle$ for the normalized $v$ average on the circle. Let $\mathscr P_m$ be the actual action pole of NFA53-3. Define
\[
 \begin{split}
 P_{\rm net}&=\frac{2k^2}{3}\int \{x(d_+)^{3/2}+(2-x)((-d)_+)^{3/2}\}\,d\omega,\\
 P_{\rm diag}&=\frac{2k^2}{3}\int \{x A^3+(2-x)B^3\}\,d\omega .
 \end{split}
\]
With $Z$ and $E_{nn}$ evaluated over the **whole** finite regular inverse list as in NFA53-6, bars denoting angular mean in $\theta$, one has
\[
 \begin{split}
 \mathcal Z&=4\pi^2\lim_{t\downarrow0}t^3\bar Z(t)
       =\frac{2k^2}{3}\int\langle a^3-\mu d a\rangle d\omega,\\
 \mathcal Z-\mathscr P_m
      &=4\pi^2\lim_{t\downarrow0}t^3\bar E_{nn}(t)
       =4k^2\int A^2 B^2\left\langle\frac{\sin^2 v}{a}\right\rangle\,d\omega ,
                                                                   \tag{1}\\
 &\hspace{12mm} P_{\rm net}\le\mathscr P_m\le P_{\rm diag}\le\mathcal Z .
 \end{split}
\]
The limits for inverse densities are through a full-measure set of radii. Zero prefactors at common zeros give zero. All three inequalities are strict when the two spherical coefficients overlap on an open set, as in R998. More quantitatively,
\[
 2k^2\int\frac{A^2B^2}{A+B}\,d\omega
 \ \le\ \mathcal Z-\mathscr P_m
 \ \le\ \frac{32k^2}{3\pi}\int\frac{A^2B^2}{A+B}\,d\omega .             \tag{2}
\]
The paired condition $\mathcal Z=\mathscr P_m$ and $\int d>0$ is equivalent to the pure experiment within this class by NFA53-3. This describes a difference between two actuated experiments using the same plane coefficient. In a matched pair of bodies the two quantities in (1) are shared.

## 1. Two exact coarea identities

For a.e. $0<t<1$ the compact level $h=t$ is regular, including the axis restrictions when applicable, and avoids the wall $h=1$. The angular crossing count with weight $k\rho^2$ and Stokes, now in the physical orientation $d\rho\wedge dz$, give
\[
       4\pi^2\bar Z=-2k\int_{\{h>t\}}
             \partial_z\arg s\,d^3X.                                \tag{3}
\]
Indeed the oriented superlevel boundary on a regular level counts the negatives of the signs of $\det Dw$ since its outward direction decreases $h$. Angular integration of the signed sum gives minus the integral of $k\rho^2d\arg s$ on that boundary. The wall term vanishes because $s=-1$ there, and the axis has zero weight. Stokes yields $-2k\int \rho\,\partial_z\arg s\,d\rho dz$ before multiplying by the azimuthal $2\pi$. This gives (3) including all meridian components. Neither absolute multiplicities at critical values nor a global choice of angle is needed.

The first limit in (1), proved next directly from (3), is positive whenever the residual far data are nonzero. Indeed $a^2=d+2B^2+2AB\cos v$ and $a^2=-d+2A^2+2AB\cos v$, and $\langle a\cos v\rangle\ge0$ by integration by parts. Thus $\langle a^3-\mu d a\rangle\ge xA^2\langle a\rangle+(2-x)B^2\langle a\rangle$, positive in the interior directions with nonzero data. Both coefficients cannot vanish identically here: the incoming one would give no smooth addition and the outgoing one would assert zero scattering for the pure plane. Consequently $\det Dw$ is not identically zero, since otherwise almost all signed counts in (3) would be zero. By interior analyticity and connectedness the set where this determinant vanishes has zero meridian area. Coarea and change of variables hence give equality
\[
 4\pi^2 t\bar E_{nn}(t)=\int_{\{h=t\}}|\nabla h|\,dS
  =\int_{\partial D}\partial_{n_{\rm ext}}h\,dS+
       \int_{\{h>t\}} h(k^2-|\nabla\arg H|^2)\,d^3X .                 \tag{4}
\]
The second equality is Gauss' formula on the genuine superlevel set, since $\Delta h=h(|\nabla\arg H|^2-k^2)$ away from zeros. The wall normal here points out of the exterior. Its integral is finite and independent of $t$.

## 2. Taking the physical limits

In (3) and (4) use $R=|X|$, $u=tR$. On a fixed compact region both normalized contributions vanish: on $h>t$ one has $|\nabla\arg H|\le C/h$, so after multiplication by $t^3$ in (3) or $t^2$ in (4) the bounds tend to zero. In the distant portion $h+|\nabla H|\le C/R$ implies $u\le C$ and $|\nabla\arg H|\le C/u$ on the superlevel. The resulting scaled integrands including the radial Jacobian are bounded by $C(u+u^2)$ in (3) and by $C(1+u)$ in (4), using $h|\nabla\arg H|^2\le C/(R^2 t)$. The portion $u<\delta$ therefore has uniformly small normalized contribution.

For $u\ge\delta$, the leading expansion of $R H$ is $e^{ikR}a_++e^{-ikR}a_-$, of modulus $a(v)$ with a shifted relative angle $v$. At leading order in the superlevel one has $a>u$,
\[
             \nabla\arg H=k\omega\,d/a^2+o(1),\qquad
             \partial_z\arg s=k\mu d/a^2-k+o(1).
\]
The cross terms in the radial current have zero imaginary part. Angular derivatives in physical units have one extra negative power of $R$. The assertions apply uniformly away from the transition $a=u$. Averaging in $v$ is justified by the radial periods as $t\to0$: for each fixed direction approximate the continuous integrands with a smoothed threshold by finite trigonometric polynomials in $v$, whose nonconstant modes integrate to zero in the limit on a fixed $u$ interval. The transition strip $|u-a(v)|<\epsilon$ has averaged $u$ length at most $2\epsilon$ and a continuous majorant supported on a twice larger strip. Bounded convergence in directions and then $\delta\downarrow0$ suffice. This argument also covers zeros of one coefficient and zero sets of both.

The factor $u^2$ in (3) integrated over $0<u<a$ gives the first expression (1). In (4), after multiplication by $t^2$, the limit is
\[
                   \frac{k^2}2\int\langle a^3-d^2/a\rangle\,d\omega .
\]
For positive $A,B$,
\[
  a^4-d^2=4ABa^2\cos v+4A^2 B^2\sin^2v,\qquad
      \langle a\cos v\rangle=AB\left\langle\frac{\sin^2 v}{a}\right\rangle .
\]
The latter follows by integration by parts also at $A=B$ since $a$ is Lipschitz and the apparent singularity is integrable. These equations give the last integral in (1) for the energy limit. The same identity follows by continuity if one coefficient vanishes.

## 3. Comparison to the action pole

In the common-phase average of NFA53-3 write $P=A$, $Q=B e^{iv}$, $Z_0=P+Q$. After removal of the common prefactor $2k^2/3$, the signed-radius integrand is
\[
                a\Re[(xP+(2-x)Q)\bar Z_0],
\]
and the action integrand is $\Re[(xP^2+(2-x)Q^2)\bar Z_0^2/a]$. Their difference is $2AB a\cos v+4A^2B^2\sin^2 v/a$ by elementary expansion. Averaging gives the energy in (1). The quantity
\[
        (A+B)\left\langle\frac{\sin^2 v}{a}\right\rangle
       =\left\langle
          \frac{\sin^2 v}{\sqrt{1-4AB\sin^2(v/2)/(A+B)^2}}
          \right\rangle
\]
lies between the endpoint values $1/2$ and $8/(3\pi)$ by monotonicity in $4AB/(A+B)^2$. This proves (2).

For the order from $P_{\rm net}$ to $\mathscr P_m$ use $L(u)\ge1-3u^2/4>(1-u^2)^{3/2}$ for $0<u\le1$ from NFA53-3, with positive $L$ beyond 1. The next inequality follows from $L(u)<1$ for $u>0$. Finally $\langle a\rangle\ge\max(A,B)$ by the triangle inequality and the phase rotation exchanging $A,B$. Therefore
\[
    \langle a^3-\mu d a\rangle
       =\{xA^2+(2-x)B^2\}\langle a\rangle+2AB\langle a\cos v\rangle
       \ \ge\ x A^3+(2-x)B^3+
               \frac{A^2 B^2}{A+B}.
\]
All inequalities are strict on overlap in interior directions. R998 has such overlap as described in NFA53-3. For the original pure plane, $B=0$ and the entire comparison is equality. The proof neither discards the signed radii nor assigns a nonzero limiting shell contribution by hand.