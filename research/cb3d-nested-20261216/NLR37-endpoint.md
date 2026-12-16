# NLR37-2. Real outgoing endpoint example with arbitrarily large short-record loss

This is a countertest to a **local transfer implication**, not a counterexample to N. It preserves the full short annulus, the exact incident plane of coefficient one at any prescribed $k>0$, both true conjugate signs, the three-dimensional radial equation, and a genuine simultaneous zero at a real point arbitrarily close to the characteristic diagonal. The approaching coordinate paths are conjugate radii. They are **not** paths of joint zeros, and no real zero wall is asserted.

At any desired finite $L>0$ there are arbitrarily large integers $N$ and genuine total waves $p+s$ outside the origin, $s$ a finite sum of outgoing axial spherical multipoles, with the following properties. Use
\[
 r=N^{-1},\quad \vartheta=\pi/(2N),\quad
 X_R=R e^{i\vartheta},\qquad Y_R=R e^{-i\vartheta},\quad r\le R\le1/8.
\]
Continue the physical wave and its real-space conjugate on the usual double cover. On this real meridian the two true waves vanish simultaneously at $(X_r,Y_r)$. The full-annulus test $a_+$ of N243 at $X_r$ has size $q=3N/2+O(1)$ and attains its running maximum there, approached from larger $R$. Nevertheless
\[
              \sup_{r\le R\le1/8} a_+(Y_R)\le q-L.                  \tag{1}
\]
The distance $|X_r-Y_r|\sim\pi/N^2$. Thus the two true zero values and the upper bounds from the earlier radial records alone cannot enforce even a bounded log deficit. A physical replacement proof must use additional structure, for instance the continuation of **joint** zeros throughout the motion, or the incidence of a wall. The waves here may depend on $N$. No single-puncture conclusion for an actual fixed pair follows from this test.

## A limiting real-zero functional

For a polynomial $P(t)=\sum_{m\ge1} d_m t^m$ put
\[
 \mathcal L(P)=\sum_m d_m e^{i\pi/4}\pi\sqrt m\,
                   e^{i\pi m/2}J_0(\pi m/2).
\]
Here $J_0$ is the Bessel function given by the circular mean of the plane exponential, distinct from the short test notation. Define
\[
 K(s)=\frac1\pi\int_0^1
        \frac{du}{\sqrt{u(1-u)}\sqrt{1-i s u/\pi}},\qquad s\ge0.
\]
The square root starts at 1. This is the regular hypergeometric kernel of NAP36 on the imaginary ray. The following identity is exact:
\[
 \mathcal L(P)=
     i\left(P(1)+\int_0^\infty K'(s)P(e^{-s})\,ds\right)
       +P(-1)+\int_0^\infty\overline{K'(s)}P(-e^{-s})\,ds .          \tag{2}
\]
Indeed $K(0)=1$, $K(+\infty)=0$ by dominated convergence. Its derivative is integrable in absolute value by integrating
$C u(1+(s u/\pi)^2)^{-3/4}$ in $s$ against the beta density. For a monomial the parenthesis is
\[
 T_m=m\int_0^\infty K(s)e^{-ms}\,ds
     =\sqrt m\int_0^\infty \frac{e^{-mv}}{\sqrt{v(\pi-i v)}}\,dv.
\]
For the second equality use $v=su,w=s(1-u)$, whose Jacobian is $s$, and the elementary Gaussian integral in $w$. On the other hand
\[
 \pi e^{i\pi m/2}J_0(\pi m/2)
       =\int_0^\pi \frac{e^{imx}}{\sqrt{x(\pi-x)}}\,dx
\]
by substituting $x=(\pi/2)(1+\cos\phi)$. Move this segment into the upper strip $0<\Re x<\pi$, using the positive roots on the segment. The top edge vanishes at infinity and the endpoint arcs vanish by the inverse square-root bound. The left vertical upward integral multiplied by $\sqrt m$ is $e^{i\pi/4}T_m$ and the right upward one is $e^{3i\pi/4}(-1)^m\overline{T_m}$. Subtract the right from the left and multiply by $e^{i\pi/4}$ to obtain (2). In particular this functional is continuous in the uniform norm. Since $T_m\to1$, fix a large even $m_0$ with $\mathcal L(t^{m_0})\ne0$.

We need the strict inequality
\[
                         \int_0^\infty |K'|>1 .                     \tag{3}
\]
The integral of $K'$ is $-1$ and its value at zero is nonzero purely imaginary. Continuity excludes equality in the triangle inequality. Choose a smooth cutoff $0\le\chi\le1$ supported away from zero in a finite interval and $b>0$ so that
\[
          I=\int_0^\infty \chi(s)\frac{|K'|^2}{\sqrt{|K'|^2+b^2}}\,ds>1 .
\]
Choose smooth $p_0$ on the positive half-line supported near zero, disjoint from $\chi$, with $p_0(0)=1$, $p_0'(0)<0$, $0\le p_0(s)<1$ for $s>0$ and $\int |K'|p_0<I-1$. Set
\[
 p_1=p_0+\lambda\chi\frac{\overline{K'}}{\sqrt{|K'|^2+b^2}},
 \qquad \lambda=\frac{-1-\int K'p_0}{I}.
\]
Then $|\lambda|<1$ and $\int K' p_1=-1$. Define $P_*$ by $P_*(e^{-s})=p_1(s)$ and $P_*=0$ on $[-1,0]$. This is smooth on $[-1,1]$, zero near zero, with $\mathcal L(P_*)=0$ by the extension (2), and with strict modulus maximum 1 at the right endpoint and positive modulus derivative there. Approximate in $C^1$ by complex polynomials with zero constant term, by approximating the derivative uniformly and integrating from zero. Correct by a vanishing multiple of $t^{m_0}$ to make $\mathcal L(P)=0$ exactly. The resulting fixed polynomial can be chosen as close as desired to $P_*$ in $C^1$. In particular take the error much smaller than $e^{-L}$ and small enough to preserve a positive derivative of the modulus near 1 and a strict gap on the rest of the interval.

## Realization by the three-dimensional equation

Use $z=(x+y)/2$, $\rho=(x-y)/(2i)$ and $R_c^2=xy$. The physical determination at our real point is $R_c=r$. For $\ell=mN$ let
\[
 c_\ell=4^{-\ell}\binom{2\ell}{\ell},\qquad
 S_\ell(t)=e^{it}\sum_{h=0}^\ell
      \frac{(-2it)^h}{h!}\frac{\ell^{\underline h}}{(2\ell)^{\underline h}},
 \qquad
 V_\ell=(r/R_c)^{\ell+1} S_\ell(k R_c) P_\ell(z/R_c),
\]
where $P_\ell$ is the Legendre polynomial and the underlines denote falling factorials. These $V_\ell$ are exact outgoing Helmholtz waves. In fact after removing $e^{it}t^{-\ell-1}$ in the radial equation
$t^2 f''+2t f'+(t^2-\ell(\ell+1))f=0$,
the polynomial must satisfy
$t Q''+(2it-2\ell)Q'-2i\ell Q=0$.
The consecutive coefficient ratio is $-2i(\ell-h)/((h+1)(2\ell-h))$ as above. The physical radial factor is outgoing $e^{ikR_c}$ times a polynomial in $1/R_c$ with no constant term. Equivalently the Legendre equation gives the full axial angular part, with regularity on the real axis away from zero. On compact complex $t$ sets $S_\ell(t)\to1$ uniformly with all fixed derivatives, since $\ell^{\underline h}/(2\ell)^{\underline h}\le2^{-h}$ and this tends to $2^{-h}$ for fixed $h$.

Set
\[
 U_+=e^{ikz}+e^{3N/2}\sum_m d_{m,N}
         \frac{e^{i(\ell+1/2)\vartheta}}{\sqrt r\,c_\ell} V_\ell,    \tag{4}
\]
initially with $d_{m,N}=d_m$. At the real point $(X_r,Y_r)$ the normalized evaluation $e^{i\pi/4}\sqrt{\pi}\,e^{-3N/2}U_+/N$ tends to $\mathcal L(P)$. Indeed
$c_{mN}\sim(\pi mN)^{-1/2}$, $S_\ell(kr)\to1$ and
\[
 P_{mN}(\cos\vartheta)
   =\frac1\pi\int_0^\pi(\cos\vartheta+i\sin\vartheta\cos\phi)^{mN}d\phi
        \longrightarrow J_0(\pi m/2).
\]
The integral formula follows by summing its generating series, and the limit is uniform under the integral for each fixed $m$. The normalized incoming term tends to zero. Therefore change $d_{m_0,N}$ by $o(1)$, using its nonvanishing limiting normalized evaluation, so that (4) is **exactly** zero at the real point. Its conjugate physical solution $U_-$ vanishes there too. Both signs have their true radial continuations, and the coefficient of the plane remains one. On every fixed real compact set away from zero the outgoing sums tend to zero, by the powers $(r/R_c)^{mN+1}$.

## The entire short annulus and earlier records

Set $s=N\log(R/r)$. For $x=X_R$ or $Y_R$ and $1\le |T|\le2$ the generating function of the Legendre polynomials gives the exact formula
\[
 R_c^{-\ell-1}P_\ell((x+T)/(2R_c))
        = R_c^{-1}x^{-\ell}
               \sum_{h=0}^\ell c_h c_{\ell-h}(x/T)^h,
                     \qquad R_c^2=xT .
\]
Indeed the two linear factors of the generating denominator are those with slopes $x/R_c$ and $T/R_c$. The sum divided by $c_\ell$ is $1+O(|x|)$ uniformly on $|x|\le1/8$ by the elementary bound $c_{\ell-h}/c_\ell\le C\sqrt{(\ell+1)/(\ell-h+1)}$ and the geometric tail.

In $e^{-3N/2}\sqrt{x-T}\,U_+(x,T)$ the $m$ term is thus $d_{m,N}$ times
\[
 (r/x)^{\ell+1/2}e^{i(\ell+1/2)\vartheta}
      \frac{\sqrt{x-T}\sqrt{x}}{R_c}\,
      S_\ell(k R_c)\left(1+O(|x|)\right).
\]
The common root factor squares to $x/T-1$ and has modulus tending to 1 on bounded $s$ intervals. Use $\arg x=\pm\vartheta$ respectively. The first two factors involving powers are $e^{-(m+1/(2N))s}$ for $X_R$ and this times $(-1)^m e^{i\vartheta}$ for $Y_R$. The normalized plane at all the short tests is negligible. Hence, uniformly on bounded $s$ intervals and over the entire test annulus and both determinations, the **moduli** tend to
\[
                  |P(e^{-s})|,\qquad |P(-e^{-s})|,
\]
respectively. The convergence at the positive tip is also in the first derivative of every modulus: the displayed expansions extend locally to complex $s$ on a fixed larger disk with uniform bounds after constant root phases, so Cauchy's estimate applies before taking the nonzero moduli. For all larger $s$ up to $R=1/8$ the multipole sum in the normalized test is bounded by $C_P e^{-s}$, using the uniform power and compact $S_\ell$ bounds. Take a fixed large $s$ cutoff after choosing $P$.

It follows that every positive-tip modulus is strictly decreasing on a common initial interval of $s$ for large $N$, and the rest of the range has a fixed gap from the tip maximum. Thus the maximum over the full annulus and both marks also has the asserted record at the tip. On the other leg the earlier normalized maximum is as small as required by the polynomial approximation and the tail cutoff. This proves (1). A diagonal sequence of approximations and sufficiently large $N$ gives losses tending to infinity. The calculation did not replace the prescribed incidence by a mixed one. It also did not produce zeros along the earlier paths. Treating this last missing premise as automatic would turn an endpoint countertest into an invalid physical counterexample.