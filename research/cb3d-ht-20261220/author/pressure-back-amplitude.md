# Growth of the actual field, with no restriction on housing size

Author argument by ht-pressure. We prove an obstruction on the **field amplitude**, independent of the radius, weighted volume, wall slopes and the total number of crossing curves. The proof uses angular localization from [polar.md](polar.md), the local pressure identities (S11)–(S22) and label argument of [pressure-back-support.md](pressure-back-support.md), and a local low-Rayleigh-quotient selection as in [aperture.md](aperture.md). We prove the needed selection, the new large-distance estimates and the signed pressure comparison below. Neither a size conclusion nor a size assumption in any of those arguments is used.

## 1. Statement

Keep the original positive frequency $k$, unit direction $d$, prescribed coefficient-one plane $e^{ikd\cdot x}$ and full complex far-field equality. The materials are legal smooth Dirichlet obstacles with connected material, complete smooth connected boundary and connected own exterior. The total in the entire own exterior is the physical one with three-dimensional outgoing correction. Let $A$ be a positive smooth radial graph about a point on an axis parallel to $d$, $B=\mathscr R A$ for the half-turn $\mathscr R$ about this axis. Assume zero is a regular value of the difference of their radii. In the normalized variables of polar.md write $a,b$ for the radii, $b_*=\max(a,b)$, $W=kW_{\rm phys}=\max|a-b|$, $z=x_3$, $p=e^{iz}$, $r=|x|$ and $\omega=x/r$. Set
\[
       \mathcal M=1+\sup_{G_A}|U_A|,\qquad
       \epsilon=1-\pi^2/W^2,\qquad R=1/\epsilon .
\]
The physical amplitude $\mathcal M$ is unchanged by normalization and is the same for $B$. It is finite for each fixed geometry. For a match $W>\pi$ by (P3)–(P4).

Fix any $0<\eta<1/20$ and put $\sigma=\eta/10$. The main result below is local at **each** of a family of supporting points $x_*=S\omega_0$ defined in §2. For any fixed $P_0\ge1$ consider the local growth test
\[
   |U_A(x)|\le (R+|x-x_*|)^{P_0}\quad(x\in G_A),\qquad
   |U_B(x)|\le (R+|x-x_*|)^{P_0}\quad(x\in G_B).                    \tag{Y1}
\]
For all sufficiently large $R$, uniformly for every $c\in[-.4,.4]$ and every maximizing point of §2, if (Y1) holds then
\[
 \begin{split}
            0<c-\omega_{0,3}&<R^{-1/2+\eta},\\
          H^{-1}\|w^\#\|_{L^2(B_{C H}(x_*))}
                      &> R^{1/2-\eta},\qquad H=R^{1/2-\sigma}.
 \end{split}                                                       \tag{Y2}
\]
Here $C$ is fixed independently of $R$, and $w^\#$ is defined immediately below. The first condition says that the radial derivative of the supporting height must almost vanish. The second requires growth of the actual room field close to this particular support. It is not a conclusion about an uncontrolled field maximum somewhere in the housing. If (Y1) fails, at least one actual field exceeds the indicated power of both $R$ and its distance from this same support. In particular there is an unconditional lower bound of order $R^{1/2-\eta}$ on the largest local unit-ball $L^2$ amplitude, as proved in §7. If the global field is bounded by any fixed power of $R$, a continuum of such supports must also have a large height ratio as quantified there.

In the proof assume (Y1) at the chosen support, with fixed $P_0$. All decimals in powers are exact rational numbers. We write rapid for $O_j(R^{-j})$ for every fixed $j$, with constants independent of the geometry and $c$. Polynomial costs at distances polynomial in $R$ from $x_*$ are allowed. No estimate by a power of the housing radius is affordable.

Let $O=A\cup B$, $Q=B\setminus\bar A$, $w=U_A|_Q$ extended by zero and $w^\#=w+w\circ\mathscr R$. The two labels are disjoint on every ray, and the occupied room interval there has length at most $W\le4$. Use $Z$ for the common exterior total extended by zero in $O$ and $F^s=Z-p$. Let $\beta=(\Delta+1)Z$ be the upper conormal measure. Matching gives $(\Delta+1)w^\#$ with upper term $-\beta$ and a lower term, with no seam measure. Indeed on each exposed upper face the true field from the smaller side continues across and has the true outer pressure, by Rellich uniqueness on the connected common exterior. We use the identities of (S4)–(S5) or (U5):
\[
 \begin{split}
       |w^\#|+|F^s|&\le C(R+|x-x_*|)^{P_0},\qquad
       F^s=-G*\beta,\quad G(x)=e^{i|x|}/(4\pi|x|),\\
       \int\psi\,d|\beta|
          &\le C\int |w^\#|[(\Delta+1)\psi]_+\,dx,\\
       \int\psi\,d|\beta|
          &\le C\int (|w^\#|\psi+|\nabla w^\#||\nabla\psi|)\,dx,
              \qquad \psi\ge0 .
 \end{split}                                                       \tag{Y3}
\]
The first conormal estimate follows by applying the positive-part Kato argument to the two real projections of each of the two zero-trace room fields. Discard the lower absolute conormal contribution. The last bound follows by integration by parts before estimating. The single layer follows by the outgoing condition and uniqueness of a global homogeneous outgoing field. In particular, for any $x$, a unit cutoff and the regularized Newton kernel localized through distance two give
\[
  |\beta|(B_1(x))+\int_{|x-y|\le1}|x-y|^{-1}\,d|\beta|(y)
                \le C\|w^\#\|_{L^2(B_3(x))}\le C(R+|x-x_*|)^{P_0} .       \tag{Y4}
\]
For the singular test use $(|x-y|^2+\iota^2)^{-1/2}$ and let $\iota\downarrow0$. Its Laplacian is nonpositive, and the Newton kernel belongs to $L^2$ on the ball. For every fixed geometry the uses of (Y3) with compactly supported $H^1$ tests in the last line are justified by approximation and the trace on Lipschitz rooms.

## 2. A supporting height with a fixed empty cone for the incoming direction

Put
\[
       u(\omega)=|\omega+e_3|,\qquad
       \mathcal H(x)=(c r-z)_+ e^{-u(\omega)},\qquad \mathcal H(0)=0 .
\]
For each $c\in[-.4,.4]$ this homogeneous function is globally Lipschitz with a uniform constant. There exist fixed $\delta_0,c_1'>0$ such that for $\mathcal H(x)>0$ and any unit $v$ with $|v+e_3|\le 4\delta_0$,
\[
               \mathcal H(x+t v)\ge\mathcal H(x)+c_1't,\qquad t\ge0 .
                                                                    \tag{Y5}
\]
In fact along $-e_3$ the factor $u$ is nonincreasing. Its derivative in the perturbation direction $v+e_3$ is at most $4\delta_0/r$ in modulus, $c r-z\le1.4 r$, and the derivative of $cr-z$ along $v$ is at least $.6-4\delta_0$. Use the product rule and $e^{-u}\ge e^{-2}$. This holds almost everywhere along the line, also by continuity at the pole; on the axis itself the formula is direct. This choice of height permits arbitrarily oblique winning rays.

Let
\[
                H_0=H=R^{1/2-\sigma},\qquad D_0=R^{1/2-3\sigma}.
\]
We use the metric on the unit sphere multiplied by $s^2$ at radius $s$. Call $(s,\nu)$ eligible if $s\ge c_0 R$ and there is a nonzero $H^1$ function supported almost everywhere on
\[
          \{\omega:b_*(\omega)\ge s,\ s|\omega-\nu|\le H_0\}
\]
with Rayleigh quotient at most $R^{-1+4\sigma}$ in this metric. Here $c_0>0$ is a sufficiently small numerical constant. Choose an eligible pair $(S,\omega_0)$ maximizing $\mathcal H(s\nu)$. Write $u_0=u(\omega_0)$ and $H_*=\mathcal H(S\omega_0)$. Then
\[
                     1.4 S\ge H_*\ge 5c_0R,\qquad \omega_{0,3}<c .     \tag{Y6}
\]
For the existence assertion, (P2) gives a fixed fraction of $N=\int_Q r|w|^2\,dx$ on $r\ge 10c_0 R$, $u(\omega)\le C/\sqrt R$, while (P4) gives $\int r|\nabla_\omega w|^2\,dr\,d\omega\le C N/R$. Select a radius in that range as follows. On each such sphere cover the indicated angular cap by disks of physical radius $H_0$ with centers there and cutoffs supported on the disks, with bounded overlap, sum of squares at least one on the cap and physical gradient bounded by $C/H_0$. This follows from a maximal separated net of mesh $H_0/4$, with uniform scaled constants. If there were no eligible center at any such radius, apply the lower Rayleigh bound to every cutoff times $w(r,\cdot)$ and sum. This yields for almost every such $r$
\[
 R^{-1+4\sigma}\int_{u\le C/\sqrt R}|w|^2\,d\omega
        \le C\int_{S^2}(r^{-2}|\nabla_\omega w|^2+H_0^{-2}|w|^2)\,d\omega .
\]
Multiplication by $r^3$ and integration contradict the fixed fraction. No measurable choice of net as a function of radius is required for this inequality. The selected height is at least $(.6-o(1))10c_0R$. At fixed geometry the set of eligible pairs is compact, by normalizing the functions on the unit sphere and using compactness in $L^2$ and weak lower semicontinuity, since the support conditions are closed. This proves (Y6).

### 2.1. Negligible pressure above the height

For each fixed $c'>0$ and $D\ge H_0$, points $y_*$ with
\[
                      \mathcal H(y_*)\ge H_*+c'D                   \tag{Y7}
\]
satisfy
\[
   \|w^\#\|_{L^2(B_3(y_*))}+|\beta|(B_1(y_*))
                         \le C_n(R+|y_*-x_*|+D)^{P_0} D^2 (R^{1/2-2\sigma}/D)^n
                           \quad\hbox{for every fixed }n\ge1.       \tag{Y8}
\]
Here $c'$ may be small but fixed. To prove this, throughout a ball of radius $c''D$ about $y_*$, with $c''$ small depending on $c'$ and the Lipschitz constant, the height exceeds $H_*$. In that ball $r>c_0R$ and no point $r\omega$ is an eligible center at its own radius. For any smooth cutoff $\zeta$ supported in a smaller concentric ball put $V=r w^\#$. On a fixed radius cover the angular support of $\zeta V$ by disks of physical radius $H_0$ centered at points of that support, with the cutoffs just used for (Y6). For a.e. $r$, ineligibility and the sum of the cut-off gradient bounds give
\[
  R^{-1+4\sigma}\int|\zeta V|^2\,d\omega
    \le C\int r^{-2}|\nabla_\omega(\zeta V)|^2\,d\omega
                          + C H_0^{-2}\int|\zeta V|^2\,d\omega .
\]
Only the centers need be in the ball. The last term is absorbed. The full room test gives
\[
  \int \left(|(\zeta V)_r|^2-(1-1/R)|\zeta V|^2+
                     r^{-2}|\nabla_\omega(\zeta V)|^2\right)\,dr\,d\omega
       =\int (R^{-1}\zeta^2+|\nabla_x\zeta|^2)|V|^2\,dr\,d\omega .
\]
The radial difference integrates to a nonnegative number by the interval bound. After absorbing the $R^{-1}$ term, nested cutoffs on balls of radii comparable to $c''D$ give a factor $C_n R^{1/2-2\sigma}/D$ per step for the $L^2(dx)$ norm. Take any fixed number $n$ of such steps; the initial norm is at most $C(R+|y_*-x_*|+D)^{P_0} D^{3/2}$. Now (Y4) proves (Y8).

Thus one can discard sources satisfying (Y7) on dyadic shells of distance comparable to $D$ from a specified sampling center at polynomial distance from $x_*$, even with no bound on the diameter. A shell uses $O(D^3)$ unit balls centered at points of the discarded set, and $R^{1/2-2\sigma}/D\le R^{-\sigma}$ at its smallest scale. Choose $n$ sufficiently large and sum the decreasing powers. We use this observation for kernels bounded there by an absolute constant, or for the local singularity via (Y4). All such estimates are rapid.

### 2.2. A nearly full disk in the winning aperture

There is a direction $\omega_c$ with $S|\omega_c-\omega_0|\le C H_0$ and a disk of physical radius $c' D_0$ at $S$ about $\omega_c$ on which the relative area missing from $\{b_*\ge S\}$ is rapid. Indeed cover the support of a winning function by squares of side $D_0$ in uniformly comparable conformal coordinates at scale $S$, with bounded overlap. By summation a square of positive $L^2$ mass has quotient at most $C R^{-1+4\sigma}$ without cutting down the function on it. After scaling the square to unit size and normalizing its $L^2$ norm to one, the gradient norm is at most $C R^{-\sigma}$. The mean therefore has modulus at least $1/2$ by Poincaré for large $R$. For every fixed finite $p_1\ge2$, the two-dimensional Sobolev and Poincaré inequalities give an $L^{p_1}$ norm of the deviation from the mean at most $C_{p_1} R^{-\sigma}$. Consequently the zero set has arbitrarily small inverse-power area by taking $p_1$ large. The inscribed disk has the claimed property. We use a single square throughout: its choice used only the quotient. This argument also gives at least one ray with $b_*\ge S$ within $C H_0$ of the center.

## 3. Restriction of the sampled kernel to a local region

Let $P:\mathbb R^m\to\mathbb R^3$ be an isometry onto a linear subspace, $m=1$ or $3$, $\chi$ a fixed smooth compact bump, $R^{.46}\le T\le R$, $B=\max(T,H_0)$, and $\mathcal H(x_c)\ge H_*-C_0 B$, $\mathcal H(x_c)>0$ and $|x_c-x_*|\le C R^2$. Suppose $|\lambda|\le1$ and for a fixed $c_1>0$
\[
         |P^t v-\lambda|\ge c_1
             \quad (|v|=1,\ |v+e_3|\ge 3\delta_0).                 \tag{Y9}
\]
Put $f(t)=T^{-m}\chi(t/T)$. Then for a sufficiently large fixed $C_3$,
\[
 \begin{split}
  \int f(t)e^{i\lambda\cdot t}F^s(x_c+Pt)\,dt
       &=-\int_{|x'-x_c|\le C_3 B} K(x')\,d\beta(x')
                                                   +O(R^{-\infty}),\\
  K(x')&=\int f(t)e^{i\lambda\cdot t}G(x'-x_c-Pt)\,dt .
 \end{split}                                                       \tag{Y10}
\]
A smooth source cutoff equal to one on the indicated ball and zero outside twice the ball is equally allowed. The error is uniform under the stated bounds on centers, isometries and frequencies, with the fixed constants and bump as parameters.

Here is the proof without a total pressure bound. In the test against $F^s$ replace $f$ by $\widetilde f$ whose Fourier transform is $\widehat\chi(T\xi)$ times a smooth cutoff equal to one near zero and supported in $|\xi|< c_1/2$, with transform convention $e^{-it\cdot\xi}$. The difference is $O_M(T^{-M})$ for every $M$ in each fixed Schwartz seminorm by differentiating on the support of the difference. Also $\int |t|^n|\widetilde f(t)|dt\le C_n T^n$. The replacement costs a rapid error by the amplitude bound. Exchange integrals using (Y3); this is legitimate for each fixed geometry by (Y4) and compactness of the source. For sources with $D=|x'-x_c|\le R^{10}$ restore $f$, since by (Y4) and a cover
\[
            \sup_x\int_{D\le R^{10}}|G(x'-x)|\,d|\beta|(x')
                                      \le C R^{30+10P_0} .
\]
Thus this part has the original compact test, at a rapid cost.

Write $v=(x'-x_c)/D$. For $C_3 B<D\le R^{10}$ and $|v+e_3|<3\delta_0$, (Y5) gives (Y7) with fixed $c'>0$ for sufficiently large $C_3$. The pressure is negligible by (Y8), since the distance to the sample support is comparable to $D$. For the other sources in this range the derivative of $\lambda\cdot t+|x'-x_c-Pt|$ in the unit direction of $\lambda-P^t v$ is at least $c_1/2$ by (Y9) and the $O(T/D)$ change of the unit vector. Integrating by parts in the scaled variable gains $C_j/T$ per step. This proves rapid decay after the polynomial variation bound in the specified region. Any bounded source cutoff here leaves the same estimate.

For $D>R^{10}$ retain $\widetilde f$. On a dyadic shell $D\sim D'$ the part with $|t|\ge c\sqrt{D'}$ costs at most $C_n (D')^{3+P_0}(T/\sqrt{D'})^n$ by the moment bound and (Y4). On the remaining part the kernel is bounded by $C/D$, so the directions $|v+e_3|<3\delta_0$ are again covered by (Y8). On the complementary angular set use the expansion of
\[
      a(t)=\frac D{|x'-x_c-Pt|}
              \exp i\big(|x'-x_c-Pt|-D+v\cdot Pt\big).
\]
This function is holomorphic and uniformly bounded in a complex polydisk about zero of radius $c'\sqrt D$. Indeed the distance is the square root of the bilinear square with positive branch at zero, with remainder $O(|t|^2/D)$ after its linear term. For sufficiently small $c$ the Taylor polynomial through degree $n-1$ has error $C_n(|t|/\sqrt D)^n$ on $|t|\le c\sqrt{D'}$. Every monomial integrates to zero against $\widetilde f(t)e^{i(\lambda-P^t v)\cdot t}$ on the full space, since the Fourier transform vanishes near $P^t v-\lambda$. Restoring the omitted tail for each monomial of degree $l<n$ costs at most $C_n(T/\sqrt{D'})^n$ using the coefficient bound $C_lD^{-l/2}$ and the $n$-th moment. Including the kernel prefactor, the resulting bound on the small-$t$ integral is $C_n D^{-1}(T/\sqrt{D'})^n$. The polynomial shell bound from (Y4) and $T/\sqrt{D'}\le C(D')^{-.4}$ give summable decay to arbitrary inverse powers. This proves (Y10). The exact frequency cutoff was used only to justify the local representation; its kernel in (Y10) has the original compact sample.

## 4. Oblique support and the true transverse frequency

Assume $u_0\ge R^{-.30}$. In this section we prove the amplitude lower bound of (Y2) in that case. Choose $a_0=c_2 D_0$ with small fixed $c_2>0$ and $x_c=(S-3a_0)\omega_c$, using §2.2. On $B_{a_0}(x_c)$ all radii are below $S$ and the directions lie in the disk of §2.2. The ball fraction outside $O$ is rapid by the radial length bound $2a_0$ for each exceptional direction and the area estimate of §2.2. For a smooth nonnegative bump of integral one supported on the unit ball,
\[
            \int a_0^{-3}\chi((x-x_c)/a_0)e^{-iz} F^s(x)\,dx
                               =-1+O(R^{-\infty}).                \tag{Y11}
\]
This follows from $F^s=-p$ exactly on $O$ and the amplitude bound on the exception. Apply (Y10) with $P=I_3$, $T=a_0$, $B=H_0$, $\lambda=-e_3$, allowing the constant phase factor. The height requirement follows from Lipschitz continuity and the distance to $S\omega_0$. Retain a smooth source cutoff with derivatives in order $j$ bounded by $C_j H_0^{-j}$, supported within $C H_0$ of $x_c$.

### 4.1. The compact averaged kernel

The integral retained on the right of (Y10) has test, including the phase factor and smooth cutoff,
\[
           K_0(x')=e^{-ix'_3} A(x'),\qquad
             |A|\le C a_0^{-2},\qquad |\nabla A|\le C a_0^{-3}.     \tag{Y12}
\]
Before multiplying by the cutoff, the amplitude equals
\[
 \frac{1}{4\pi a_0^3}\int_0^\infty s\,ds\int_{S^2}
         e^{is(1-\sigma_3)}\chi((x'-x_c+s\sigma)/a_0)\,d\sigma .
\]
In polar angle along a meridian the support has length at most $C\min(1,a_0/s)$ since its chordal diameter is at most $2a_0/s$. The angle derivative costs $C s/a_0$ and hence total variation is bounded by a constant. This variation bound is preserved in the monotone variable $\sigma_3$. Integrating by parts in it, including endpoints, gives $C/s$ for the inner integral. The radial interval has length at most $2a_0$. The same proof for a differentiated bump adds a factor $a_0^{-1}$. This proves (Y12).

### 4.2. Local signed comparison for a variable test

For the rest of this section write $V=w^\#$, $\mathcal A=H^{-1}\|V\|_{L^2(B_{C_* H}(x_*))}$, $dA=S^2d\omega$ and $\nabla_S=S^{-1}\nabla_\omega$. On a box of angular radius $C H/S$ and $|r-S|\le C H$ about the sample, with any required fixed enlargement taken inside the ball defining $\mathcal A$ by choosing $C_*$ sufficiently large, the following estimates hold in $dr\,dA$:
\[
    \|V\|_2+\|V_r\|_2\le C\mathcal A H,\qquad
    \|\nabla_S V\|_2+\|e\|_{L^2(dA)}\le C\mathcal A,                 \tag{Y13}
\]
where $e^2=\int_{\rm ray}(|V_r|^2-(1-1/R)|V|^2)dr$ on the entire interval of each ray meeting the box, and $e=0$ if it does not meet it. For this estimate choose a cutoff one on the box and the complete contributing intervals, zero outside an enlarged box with physical gradient $O(1/H)$. Test as in §2.1 with $rV$; the right side is at most $C S^2 \mathcal A^2$ in $dr\,dA$ by the definition of $\mathcal A$ and $H^2\le R$. The angular term gives the asserted bound on $\nabla_S V$, and the radial estimate for $V_r$ follows as well. On each contributing interval $r=b_*+O(1)$, so the difference between the radial deficit of $rV$ and $b_*^2e^2$ is at most $C S\int(|V_r|^2+|V|^2)dr$. Since $H^2\le R\le C S$, this proves (Y13).

Set $\mu=\omega_3$ and
\[
                C(\mu)=\int_0^\pi e^{i\mu t}\sin t\,dt .
\]
Its modulus has a strictly positive minimum on $[-1,1]$: after rotating by $e^{-i\mu\pi/2}$ the real part is positive by the integrand in the open interval. We claim the signed formula
\[
 \int K_0\,d\beta
      =-\int e^{-iz}\frac{A(x)}{C(\mu)} V(x)\,dx
         +O\left(\frac{\mathcal A H^2}{a_0^2}
                       (H^{-1}+a_0^{-1})\right).                 \tag{Y14}
\]
Only the upper conormal occurs on the left. We detail the separation of the lower one since the coincidence of the two true pressure traces across an open face fixes its use.

Take a radial cutoff $\chi_0$ equal to one on all intervals meeting the radial support of $K_0$, supported in a fixed enlarged radial box, with derivative $O(1/H)$. Write $Y=\chi_0 V/\mathcal A$ (the case $\mathcal A=0$ gives zero pressure immediately by (Y3) on the test), $m=\|Y\|_{L^2(dr)}$, $\tau=H^{-1}$ and $\gamma=\pi/(2\sqrt{2W})$. As in (S21) use
\[
     f(r,\omega)=\frac{\gamma\int_0^r |Y(t,\omega)|\,dt}{\tau+m},
       \qquad \ell=1-\frac{\gamma\int_0^\infty |Y(t,\omega)|\,dt}{\tau+m}.
\]
The lower value of $f$ is zero, the upper value $1-\ell$. The quantities $|f|,|\ell|,\|f_r\|_{L^2(dr)}$ are bounded by a constant. On the projected angular disk,
\[
 \big\|\sup_r |\nabla_S f|\big\|_{L^2(dA)}
           +\|\nabla_S\ell\|_{L^2(dA)}
                  \le C\tau^{-1}.
\]
Indeed differentiation of numerator and denominator costs the ray norm of $\nabla_S Y$ times a fixed factor, since the field and its derivative are supported almost everywhere on one interval of bounded length. Use (Y13) on the enlarged box. Where a contributing interval meets the test, put $m_V=\|V\|_{L^2(dr)}$ on the interval. We have
\[
                    |\ell|m_V\le C(\tau\mathcal A+e).
\]
As in (S13), for length $h\ge\pi/2$ project onto $V_1=B_1\sin(\pi(r-a_*)/h)$ with $a_*=\min(a,b)$. The remaining $H^1(dr)$ norm is at most $C e$, and $(W-h)m_V^2\le C e^2$. The normalized $L^1$ to $L^2$ ratio in the definition of $f$ is exact for this sine at $h=W$ and Lipschitz in the indicated range. On shorter rays the whole $H^1(dr)$ norm is at most $Ce$. This proves the bound.

For the upper pressure error use (Y3) with a smooth majorizing cutoff of the test box, equal to one on its support, times $|\ell|$. Choose the cutoff with physical gradient $O(1/H)$ and take $\chi_0$ one also on intervals meeting this enlarged support. By (Y13), Cauchy–Schwarz and the bounded interval lengths the mass and gradient terms are bounded together by
\[
  C\mathcal A H^2\left(\tau+H^{-1}+\frac1{H^2\tau}\right).
\]
For the derivative of $\ell$, which is angular only, use the sharper bound $\|\nabla_S V\|_2\le C\mathcal A$ in (Y13), so its unscaled cost is $C\mathcal A\tau^{-1}$. For the cutoff derivative use the full gradient norm $C\mathcal A H$. In particular the same bound times $C/a_0^2$ controls $\left|\int K_0\ell\,d\beta\right|$. These tests are in $H^1$ by the bounds just given, with endpoint traces equal to the ray values by absolute continuity in $r$ and the fixed smooth graphs. No differentiation of a wall height occurs.

Pair $-(\Delta+1)V$ with $K_0 f$. Up to the last error we have the left side of (Y14). The angular gradient part is bounded by
\[
             C a_0^{-2}\mathcal A(H+\tau^{-1})
\]
by (Y12), (Y13) and the gradient bound for $f$. The radial part is
\[
         \int\int (r/S)^2 [V_r(K_0 f)_r - V K_0 f]\,dr\,dA .
\]
On each contributing interval replace $(r/S)^2$ by $(b_*/S)^2$ with an error controlled by $C/S$ times the absolute-integrand bounds. Replace $V$ there by the first sine on long intervals, keeping $f$ fixed; the ray error before angular integration is at most $C a_0^{-2}e$. The same bound applies to the whole term on short intervals. Integration by parts on the long intervals gives
\[
  -(b_*/S)^2(\pi/h) B_1 e^{-ib_*\mu} A(b_*\omega)(1-\ell)
\]
up to $C a_0^{-2}(e+R^{-1}m_V)$, using
$|\pi^2/h^2-1|m_V\le C(e+R^{-1}m_V)$. Removing $\ell$ costs at most $C a_0^{-2}(\tau\mathcal A+e)$ on that ray. For a sine of length $\pi$,
\[
        \int_{\rm ray} e^{-ir\mu}V_1\,dr=B_1 e^{-ib_*\mu} C(\mu).
\]
By Lipschitz dependence on $h$ at fixed upper endpoint the same comparison to $(\pi/h)B_1 e^{-ib_*\mu}$ after division by $C(\mu)$ has error $C(e+R^{-1}m_V)$ for all the long intervals. Unfreeze the amplitude $A$ with error $C a_0^{-3}m_V$ by (Y12), and restore the factor $(r/S)^2$ at cost $C S^{-1}a_0^{-2}m_V$. Using $\int e\,dA\le C\mathcal A H$ and $\int m_V\,dA\le C\mathcal A H^2$ on an angular area $O(H^2)$ proves (Y14).

### 4.3. Oscillation on the whole radial interval

The advantage of (Y14) is that its volume integral can be integrated by parts in the actual transverse directions without differentiating the graph. On the support of the amplitude $u\asymp u_0$ and the physical tangential gradient of $z$ has norm $\sqrt{1-\omega_3^2}\ge c' u_0$. Indeed $u_0\ge R^{-.30}$, $\omega_{0,3}<.4$ and the angular margin $O(H/S)=O(R^{-1/2-\sigma})$ is much smaller. Define the tangential vector field on this neighborhood by
\[
          X=\frac{e_3-\omega_3\omega}{1-\omega_3^2}.
\]
Then $X\cdot\nabla z=1$, $|X|\le C/u_0$ and $|\operatorname{div}X|\le C/(S u_0^2)$. The derivative of $1/C(\mu)$ is $O(1/S)$ in physical coordinates. Integrate by parts in the volume term using $X$ and the zero extension of $V$. By (Y12)–(Y13), and the physical volume $O(H^2)$ of the occupied intervals in the support, its modulus is at most
\[
          \frac{C\mathcal A H^2}{a_0^2}
         \left(\frac1{u_0 H}+\frac1{u_0 a_0}+\frac1{S u_0^2}\right).
\]
There is no boundary term because $V$ has zero trace. This proves from (Y10)–(Y14) that
\[
   1-o(1)\le C\mathcal A R^{4\sigma}
         \left(H^{-1}+a_0^{-1}+(u_0 H)^{-1}
                         +(u_0 a_0)^{-1}+(S u_0^2)^{-1}\right).     \tag{Y14a}
\]
In particular $\mathcal A$ cannot be rapidly small at any oblique support. Once $0<c-\omega_{0,3}<R^{-1/2+\eta}$ is proved, $u_0$ will be bounded below by an absolute constant. In that case the right side is at most $C\mathcal A R^{-1/2+7\sigma}$, giving the second part of (Y2).

## 5. Axial support

Assume $u_0<R^{-.30}$ and put $T=R^{.56}$. Use centers in
\[
            S|\omega-\omega_0|\le C_2 T,\qquad
                             u(\omega)\le C_2 R^{-.30},             \tag{Y15}
\]
where $C_2$ can be any fixed positive constant. Fixed enlargements by physical angular distances of order $\sqrt R$ at radius $S$ are included by increasing $C_2$. For a fixed positive integer $j$ put
\[
   \eta_j(r)=T^{-1}\eta((S-r)/T-j-3),\qquad
   A_j^\lambda(\omega)=\int \eta_j(r)e^{i\lambda r}F^s(r\omega)\,dr,
\]
with a nonnegative smooth bump $\eta$ of integral one supported inside $(0,1)$ (in $\eta_j$ only, the bump notation is independent of the exponent parameter $\eta$). We use either $\lambda=1$ or $\lambda=-\omega_3$. In (Y10) take $x_c=S\omega$, $Pt=t\omega$ and the translated reflected bump with the constant phase $e^{i\lambda S}$. The height requirement holds by (Y15). Condition (Y9) follows since $\omega\to-e_3$ and $\lambda\to1$ uniformly, and $1-v\cdot\omega=|v-\omega|^2/2$. Thus only local sources within $C_j T$ of $S\omega$ are needed, at a rapid error.

### 5.1. The pressure transfer with local constants

Use the scaled metric and two-sided cutoffs as in §3.2 of pressure-back-super.md, repeated here for clarity. Set $dQ=S^2d\omega/R$, $|\nabla_Q|=\sqrt R|\nabla_\omega|/S$. For fixed-radius disks $D_m$ in this metric centered in (Y15), put
\[
 \begin{split}
 M_{m,j}^2 &= \int_{D_m}\int_{|r-S|\le jT}|w^\#|^2\,dr\,dQ,\\
 m_j&=\|\theta_j w^\#\|_{L^2(dr)},\qquad
 P_j=\pi^{-1}\int e^{ir}\theta_j w^\#\,dr.
 \end{split}
\]
Here $\theta_j$ is smooth between zero and one, one on $|r-S|\le jT$, zero off $|r-S|<(j+1)T$, with derivative $O(1/T)$. Use $m_j^{(\ell)}$ for the corresponding norm of each label. Write $M_+$ for a larger fixed local norm (larger $m,j$). These norms have the polynomial bound $C_m R^{2P_0}$ by (Y1), the ray length and the scaled area, with no factor of $S$. Let $g$ be an $H^1_Q$ angular function supported in the disk and zero where $m_j=0$. We have
\[
 \begin{split}
 &\|P_j\|_{H^1_Q}+\|m_j\|_{H^1_Q}
      +\sum_{\ell=1,2}\|m_j^{(\ell)}\|_{H^1_Q}+\|m_j\|_\infty
                                                    \le C M_+,\\
 &\big\|\ |P_j|-m_j/\sqrt{2\pi}\big\|_2+
             \|P_j-\theta_j(b_*)P_{j+2}\|_2
                                                    \le C R^{-1/2}M_+,\\
 &\left|\int g(A_j^1+P_{j+2})\,dQ\right|
      \le C\|g\|_{H^1_Q}\big(R^{-.21}M_++O(R^{-\infty})\big).
 \end{split}                                                       \tag{Y16}
\]
We give the details of the removal of every size restriction from this application of (U15).

The local argument (S11)–(S14) applies with the two-sided cutoffs exactly as in (U15), since the contributing radial intervals lie wholly in a fixed enlargement, $S\ge c_0 R$ and $T\gg\sqrt R$. In particular it gives the first two lines and bounds $\|\nabla_Q w^\#\|_2$ by $C M_+$ on the local window in $dr\,dQ$. The radial deficit costs $C R^{-1/2} M_+$ there. The supremum estimate uses only the conformal planar chart on a fixed disk, with bounded factors since $\sqrt R/S=o(1)$. The selector identity (S20)–(S22) gives
\[
        \frac1R\int e^{ir}g\,d\beta
           =-2i\int g P_{j+2}\,dQ+
              O(R^{-1/4}+T/S)\|g\|_{H^1_Q} M_+ .                    \tag{Y17}
\]
Indeed $S-(j+1)T\le b_*\le S+(j+1)T+4$ on the support where $g\ne0$. Use the radial cutoff one on those intervals as in (U14). All of (S20)–(S22) uses just these intervals and the local energy, dividing out $(r/S)^2$ with error $O(T/S)$. Formula (Y17) retains both the normalization and the sign of the signed upper conormal. The factor $-2i$ comes from the sine of length $\pi$ paired against $e^{ir}/\pi$ and the derivative at the upper endpoint.

Here is the kernel step, where integrating small pointwise errors over an entire unbounded physical sphere would be invalid. Put
\[
      K(\omega,r'\omega')=\int\eta_j(r)e^{ir}G(r'\omega'-r\omega)\,dr ,
          \qquad u'=S|\omega-\omega'|.
\]
In (Y10) retain the box $|r'-S|\le C_3 T,\ u'\le C_4 T$, with constants large in that order. This contains a sufficiently large ball and its extra portion is harmless by the same proof of (Y10). In the radial range of this box use
\[
       \mathcal K g=r'^2\int_{u'\le C_4 T}K(\omega,r'\omega')g(\omega)\,d\omega .
\]
For $g=1$ polar integration in $d=|r'\omega'-r\omega|$ gives
\[
 \begin{split}
   \mathcal K1
   &=\int\eta_j(r)e^{ir}\frac{r'}{2ir}
                  (e^{id_*}-e^{i|r-r'|})\,dr,\\
   d_*^2&=(r-r')^2+(rr'/S^2)C_4^2 T^2,\\
   \mathcal K1
   &=\frac i2 e^{ir'}\int_{r<r'}\eta_j(r)\,dr+O(T/S+1/T).
 \end{split}                                                       \tag{Y18}
\]
The upper endpoint phase $r+d_*$ has derivative bounded below by a fixed positive constant for $C_4$ large relative to $C_3,j$ and second derivative $O(1/T)$. The lower endpoint has constant phase for $r<r'$ and derivative two for $r>r'$, so one integration by parts gives (Y18). The angular chord area in all absolute estimates is proportional to $u'\,du'/S^2$.

On the box use (S17)–(S18) with $\xi=.01$, so the positive angular majorant $k_T$ has support $u'\le2\sqrt T R^{.01}=o(\sqrt R)$. Explicitly, the small-distance bound is $C T^{-1}(1+\log_+(T/u'))$ for $u'\le\sqrt T$. For $\sqrt T\le u'\le C_4 T$ the phase derivative is at least $c' (u')^2/d^2$ since the actual perpendicular distance is comparable to $u'$. Dyadic differentiation of $d$ in $r$ as in (S17) gives $C_n T^{-1}(1+\log T)(T/(u')^2)^n$. Use $n=3$ through the majorant radius and arbitrary $n$ beyond. Hence
\[
 |K|\le k_T(u')+O(R^{-\infty}),\qquad
       \int_0^\infty (1+u'/\sqrt T)k_T(u')u'\,du'\le C(\log R)^2 .
\]
The rapid kernel error here is used only on the local box. The positive angular error of replacing $\mathcal K g$ by $g(\omega')\mathcal K1$ is bounded, up to such an error, by
\[
      B_g(\omega')=C S^2\int k_T(S|\omega-\omega'|)
                                |g(\omega)-g(\omega')|\,d\omega.
\]
The bounds (S18) give
\[
 \|B_g\|_2\le C(\log R)^2\sqrt{T/R}\|\nabla_Q g\|_2,\qquad
 \|\nabla_Q B_g\|_2\le C(\log R)^2\|\nabla_Qg\|_2 .
\]
They follow by integration along the short spherical arc and by simultaneous rotation of both variables in a difference quotient, using the displayed moment and mass bounds. This error is supported in a fixed enlarged scaled disk. The pointwise rapid remainder of $\mathcal K g$ can be bounded by a rapid multiple of $\|g\|_2+|g(\omega')|$ on the $C_4T$-enlargement of the physical disk, by the chord area formula and $r'/S\asymp1$. Pressure variation there through the box is at most polynomial by (Y4), and a factor $|g(\omega')|$ is handled by (Y3) with a radial cutoff, as in the next estimate.

Use (Y3) with nonnegative angular factors $B_g$ or $|g|$ times a smooth radial cutoff one on the box and supported in a fixed radial enlargement. The cost after division by $R$ is
\[
          C M_+\left(\|B_g\|_2+R^{-1/2}\|\nabla_Q B_g\|_2\right)
\]
for the first, and the same formula with $|g|$ for the second. This uses $dx/R=(r'/S)^2 dr'\,dQ$, the bounded room length, the local energy, and radial cutoff derivative $O(1/T)$. Thus the factor $-S^2/(R r'^2)$ for $\mathcal K g$ in the tested representation, together with (Y18), yields
\[
      \int g A_j^1\,dQ
          =-\frac i{2R}\int e^{ir'}g\,d\beta
             +O\left((T/S+1/T+(\log R)^2\sqrt{T/R})M_+
                              +R^{-\infty}\right)\|g\|_{H^1_Q}.
\]
On $g\ne0$ the cumulative integral through $r'=b_*$ is one and this endpoint lies inside the chosen radial range. Angular tests can be approximated at fixed geometry in all the estimates, since each pressure face is a smooth graph with absolutely continuous angular projection. Combining with (Y17) proves (Y16), since $\sqrt{T/R}=R^{-.22}$.

### 5.2. Label propagation toward the axis

Whenever $m_j>0$, the whole sampling interval lies in $O$, hence
\[
       A_j^1=-\int\eta_j(r)e^{ir(1+\omega_3)}\,dr
             =-e^{i\Phi}+O(R^{-.04}),\qquad
       \Phi=S(1+\omega_3),\quad |\nabla_Q\Phi|\le C R^{.20}.        \tag{Y19}
\]
Indeed $Tu^2=O(R^{-.04})$ and $\sqrt R\,u=O(R^{.20})$. Use a nonnegative smooth scaled cutoff $\zeta$ one on the chosen disk with support in a slightly larger fixed disk, and take $g=\zeta^2\overline{P_j}$ in (Y16). By the second line there and $0\le\theta_j\le1$,
\[
 \operatorname{Re}\int\zeta^2\overline{P_j}P_{j+2}\,dQ
        \ge \|\zeta P_j\|_2^2-C R^{-1/2}M_+^2 .
\]
The incident term is bounded by $C_m\|\zeta P_j\|_2$. Absorbing half the square and using the second line of (Y16) again gives
\[
                   M_{m,j}^2\le C_{m,j}+C R^{-.21} M_+^2 .         \tag{Y20}
\]
Iterating finitely many times, increasing the fixed indices, proves uniform boundedness of each local norm in (Y15) because the last one is at most polynomial. Each fixed enlargement is allowed by increasing $C_2$. Thus the suprema of $m_j,|P_j|$ are uniformly bounded as well.

For every fixed scaled square $E$ in a conformal chart normalized at the pole, and each fixed $0<\tau_0<1$, it follows that
\[
   |E\cap\{m_j>\tau_0,\quad m_{j+2}\le c_*/2\}|=o(1),
                         \qquad c_*=\sqrt{2\pi},                  \tag{Y21}
\]
uniformly under (Y15). In fact use $g=\zeta\min(1,m_j/\tau_0)\overline{(P_{j+2}-e^{i\Phi})}$ in (Y16). Its $H^1_Q$ norm is $O(R^{.20}/\tau_0)$ by the bounded local norms and (Y19), and the error term from (Y19) itself is $O(R^{-.04})$. Thus the integral of $|P_{j+2}-e^{i\Phi}|^2$ on the part with $m_j>\tau_0$ tends to zero. Apply (Y16) with index $j+2$. The planar chart is uniformly comparable to the scaled metric on the whole patch since its ordinary angular radius tends to zero.

Suppose a fixed local norm with center at $S|\omega-\omega_0|\le C\sqrt R$ fails to tend to zero. As in the proof of (S28)–(S29), a square of side four within bounded scaled distance of $\omega_0$ carries one label with $n=m_j^{(\ell)}$ bounded below on a set of fixed positive area, by the supremum bound and a finite cover. Set $m'=m_{j+2}^{(\ell)}$ and $s'=n^2/(m')^2$ on $m'>0$. By (Y21) and disjointness there are fixed $s_0,b_1>0$, $b_1\le1$, such that
\[
                     |\{m'\ge c_*/2,\ s'\ge s_0\}\cap E|\ge b_1 . \tag{Y22}
\]
On $\{m'>c_*/4\}$ one has
\[
     |\nabla_Q s'|\le \frac C{T m'}
                 \|\nabla_Q w^{(\ell)}\|_{L^2(|r-S|\le (j+3)T)} .
\]
Indeed where $n>0$ the whole occupied interval has $\theta_{j+2}=1$. The derivative of the ratio uses the factor $\theta_j^2-s'$, bounded there by the oscillation $C/T$ of $\theta_j^2$ across an interval of length at most four, as in (S28). Where $n=0$ its derivative vanishes almost everywhere. Truncate the denominator from below by $(c_*/8)^2$ for taking weak derivatives.

For clarity, the precise square rule following (S29) applies with this bound and (Y21). A threshold $v\in[s_0/2,s_0]$ replacing $s_0$ in (Y22) propagates to all except area one in the same square at threshold $v-C/T$. To see this take $\tau_0$ sufficiently small that $m'\ge c_*/4,\ s'\ge s_0/4$ imply $n>\tau_0$. The exceptional set $\{n>\tau_0,m'\le c_*/2\}$ has area $o(1)$ by (Y21). Discard a fixed small length of horizontal and vertical line parameters such that on every retained line the integral of $|\partial_l m'|^2$ is bounded, the integral of $|\partial_l s'|$ on $m'>c_*/4$ is at most $C/T$, and the length of the exceptional set is $o(1)$. This is possible by the uniform local energy bounds, the ratio derivative estimate, Fubini and Markov. Start on a retained horizontal line with a point in (Y22) at threshold $v$. A descent from $m'=c_*/2$ to $c_*/4$ would require a fixed positive line length in the exceptional set by Cauchy–Schwarz, since $s'\ge s_0/4$ through that descent. Thus $m'\ge c_*/2$ except on length $o(1)$ there, with the threshold loss $C/T$. Start from the good portion of this line in the retained vertical lines, repeating the same argument. This proves the rule, increasing $C$. Line restrictions may be taken absolutely continuous on all retained lines, and the radial norms have continuous representatives at fixed geometry by the zero trace. Since neighboring squares whose center coordinates change by at most one overlap in area at least nine, the same lower area bound $b_1$ renews at each step.

Choose a large fixed $K_j$. If $S u_0\le K_j T$, use a chain from the initial square to the square centered at the pole. Otherwise move along the meridian toward the pole to a terminal center $\omega_1$ with $u(\omega_1)=u_0-K_j T/S$. Both chains take $O(1+T/\sqrt R)=o(T)$ steps and satisfy (Y15) with fixed enlargements, including the path from the initial square to the meridian. Thus the total threshold loss is $o(1)$. The pole square is impossible since the label is disjoint from its half-turn translate on this square of area sixteen, yet is nonzero except on area at most one there. In the other case write
\[
              \mathcal H(r\omega)=r(1+c-u^2/2)e^{-u}
\]
in the axial patch. The factor has negative derivative bounded away from zero uniformly in $c$. Throughout the terminal square the height at radius $S$ has increased from $H_*$ by at least $c' K_j T-O(\sqrt R)$, with a numerical $c'>0$. Taking $K_j$ sufficiently large yields $\mathcal H\ge H_*+T$ on the whole window $|r-S|\le(j+3)T$. By (Y8) and a polynomial cover the chamber norm there is rapid, again impossible. This proves $M_{m,j}=o(1)$ on $S|\omega-\omega_0|\le C\sqrt R$, uniformly for every fixed $m,j,C$.

By (Y16) the corresponding suprema of $m_j,|P_j|$ tend to zero. Now use $g=\zeta m_j e^{-i\Phi}$ in (Y16). Its $H^1_Q$ norm is bounded by $C R^{.20}M_+$. The negative real part of the pairing is at least $\tfrac12\int\zeta m_j\,dQ$ by (Y19) and $|P_{j+2}|=o(1)$. Since $m_j^2\le C m_j$, we obtain
\[
                 M_{m,j}^2\le C R^{-.01}M_+^2+O(R^{-\infty}).
\]
Iteration for any fixed target power proves rapid decay on the stated disks.

### 5.3. The axial return test

Select a direction $\omega$ within $C H/S$ of $\omega_0$ with $b_*(\omega)\ge S$ as in §2.2. Then $A_1^{-\omega_3}(\omega)=-1$. In its local representation (Y10) the sources at perpendicular distance $l\ge C\sqrt R$ to the ray have rapid integral. Indeed $T u=O(R^{.26})=o(\sqrt R)$. Writing $d'=|x'-r\omega|$ and $v=(x'-r\omega)/d'$, the radial phase derivative is
\[
          1-v\cdot\omega-u^2/2\ge c' l^2/(d')^2
\]
on the sample support since $d'\le CT$. On dyadic pieces $d'\sim D'$ the derivatives of $d'$ of order $k\ge2$ are $O_k(l^2(D')^{-k-1})$, by differentiating the distance to a line. Smooth dyadic localization in $d'/D'$ costs $O_k((D')^{-k})$ in derivative order $k$. Thus each integration by parts costs $C D'/l^2\le C T/R$. A polynomial bound on local variation by (Y4) suffices. The rest of the sources have $|r'-S|\le CT$ and $S|\omega'-\omega_0|\le C\sqrt R$, where the fixed-window chamber norms were proved rapid. By (Y4) and a polynomial cover with fixed margins their kernel integral is rapid as well, contradicting the measured value. This excludes axial supports under (Y1).

## 6. Oblique supports must be almost radial tangencies to the height level

It remains to consider $u_0\ge R^{-.30}$. Put
\[
            \rho=R^{-1/2+\eta},\qquad T=R^{1-\eta}.
\]
Suppose $c-\omega_{0,3}\ge\rho$. We will recover (Y16) for $\lambda=1$ on all directions $S|\omega-\omega_0|\le C_2\sqrt R$, replacing the gain $R^{-.21}$ by $R^{-\eta/3}$. The narrow cone needed for the radial tests is different from the fixed cone for the full three-dimensional test.

Take $x_c=S\omega$, so $\mathcal H(x_c)\ge H_*-C\sqrt R$ and $\mathcal H(\omega)\ge c'\rho$ with a fixed $c'>0$. If $x'=S\omega+Dv$, $|v|=1$, $|v-\omega|\le c_4\rho$ for sufficiently small fixed $c_4$, then
\[
       \mathcal H(x')\ge \mathcal H(x_c)+D\mathcal H(\omega)
                        -C D|v-\omega|
                      \ge H_*-C\sqrt R+c'' D\rho .
\]
This follows just from homogeneity and the uniform Lipschitz bound. For $D>C_3 T$ with $C_3$ sufficiently large, $D\rho>C_3\sqrt R$. We can therefore apply (Y8) with height margin comparable to $D\rho$ in place of $D$. On a shell of physical radius $D$ the bound gains $(C R^{1/2-2\sigma}/(D\rho))^n$ against polynomial factors in $D,R$. Its largest ratio is $O(R^{-2\sigma})$. Summing dyadic shells, the pressure contribution in this cone is rapid as before.

For $\lambda=1$ use the radial representation of §5.1 with $T$ as just chosen. We verify the changes in the proof of (Y10). The gap in (Y9) off this new cone is at least $c_5\rho^2$ by $1-v\cdot\omega=|v-\omega|^2/2$. Use a smooth Fourier cutoff on a ball of radius $c_5\rho^2/2$ in the one-dimensional frequency variable. The difference from the compact bump is still rapid in every fixed Schwartz seminorm since $T\rho^2=R^\eta$; differentiation of the cutoff only costs fixed powers of $R$ in each such estimate. In particular all moment bounds and the argument on $D>R^{10}$ apply unchanged. On the intermediate shells $C_3 T<D\le R^{10}$ a closer check of the radial phase derivative is necessary. With $r=S+t$ in the sample, put
\[
            d'=|Dv-t\omega|,\qquad v_t=(Dv-t\omega)/d'.
\]
Then
\[
                1-v_t\cdot\omega\ge c_6 (1-v\cdot\omega)
                                      \ge c'\rho^2 .
\]
Indeed $|t|\le (j+4)T$ is a sufficiently small fixed fraction of $D$ by increasing $C_3$. If $v\cdot\omega\le1/2$ the first quantity is bounded below by a fixed positive constant. Otherwise use the perpendicular component $D\sqrt{1-(v\cdot\omega)^2}/d'$. The derivatives in $t$ of the phase derivative $1-v_t\cdot\omega$ of order $k\ge1$ are bounded by $C_k(1-v_t\cdot\omega)D^{-k}$, by the same distance formula as in §5.3. Thus in the scaled interval each integration by parts gains $C/(T\rho^2)=C R^{-\eta}$. These estimates replace the fixed-gap integration by parts in (Y10). The source restriction to $D\le C_3T$ follows with the same allowance for enlargements and cutoffs.

With this representation all the arguments of §5.1 for $A_j^1$ hold, using $\xi=\eta/8$ instead of $.01$ in the majorant, so that $\sqrt T R^\xi=o(\sqrt R)$. The local energy needs only $T\gg\sqrt R$, $T/S=o(1)$, and the actual field bound at polynomial distance. The kernel integration uses (Y18) and its estimates of the error by angular differences; the factor $(\log R)^2\sqrt{T/R}$ is now at most $C R^{-\eta/3}$. This proves (Y16) with the claimed gain for this $T$. On the support where $m_j>0$ we have
\[
             A_j^1=-\int\eta_j(r)e^{ir(1+\omega_3)}\,dr
                                      =O(R^{-\infty})
\]
since $u\asymp u_0$ and $T u^2\ge c' R^{.40-\eta}$. The test $g=\zeta^2\overline{P_j}$ as for (Y20) now gives
\[
            M_{m,j}^2\le C R^{-\eta/3} M_+^2+O(R^{-\infty}).
\]
Each fixed number of enlargements is allowed, since their angular margins still have $S|\omega-\omega_0|\le C_2'\sqrt R$, much smaller in angle than $\rho$. By iteration every such norm is rapid. The physical room norm in (Y2) is then rapid as well, since $H\le\sqrt R$, the radial range lies in the local window and $dx=R(r/S)^2dr\,dQ$. This contradicts (Y14a). Thus every support satisfying (Y1) has
\[
                        0<c-\omega_{0,3}<\rho .
\]
In particular its direction stays away from the axis, and the second conclusion of (Y2) now follows from (Y14a). This proof separates the condition on the full plane phase from the nearly radial pressure test.

## 7. Consequences for the physical fields and shape

**No size condition.** For all sufficiently large $R$ one has
\[
   \sup_{y\in\mathbb R^3}
      \left(\int_{B_1(y)\cap G_A}|U_A|^2\,dx\right)^{1/2}
                                      \ge c_\eta R^{1/2-\eta}.       \tag{Y23}
\]
In fact if $\mathcal M>R$ the assertion follows by the local mean bound for the squared modulus of a Dirichlet total extended by zero. One way to see the bound is to note that $v=|U_A|^2$ extended by zero satisfies $\Delta v\ge-2v$ as a distribution, since both $v$ and its first derivatives have zero boundary trace. Hence $e^{\sqrt2 t}v(x)$ is subharmonic in $(x,t)\in\mathbb R^4$. The mean inequality on a ball of radius one gives $\sup v\le C\sup_y\int_{B_1(y)}v$. If $\mathcal M\le R$, (Y1) holds at every support with $P_0=1$. The room portion of a ball of radius $C H$ about $x_*$ has physical volume at most $C'H^2$ by the single radial interval and $S\ge c_0R$. From (Y2) its field has supremum at least $c' R^{1/2-\eta}$. This proves (Y23) by the same mean inequality and symmetry. More locally if (Y1) holds, this argument places such a unit ball within $C H+2$ of the supporting point for one of the two fields. If (Y1) fails, the same mean bound applies at a point of failure with the larger lower bound dictated by (Y1). In physical units replace the radius one by $1/k$ and multiply the integral by $k^3$.

**A continuum of required supports under a polynomial amplitude bound.** Suppose now $\mathcal M\le R^{P_0}$ for any fixed $P_0\ge1$. The family of eligible pairs in §2 is independent of $c$. Write
\[
           H_*(c)=\max_{\mathrm{eligible}\ (s,\nu)}
                         s(c-\nu_3)_+e^{-u(\nu)}.
\]
It is increasing, convex and Lipschitz at each fixed geometry, with the positive lower bound (Y6). At almost every $c$ the derivative of $H_*$ is the slope of each maximizing line at $c$, by the two one-sided supporting inequalities. By (Y2),
\[
        \frac{d}{dc}\log H_*(c)
             =\frac1{c-\omega_{0,3}}>R^{1/2-\eta}.
\]
The bounds in the proof of (Y2) were uniform for this whole family. Consequently, for every $-.4\le c_1<c_2\le.4$,
\[
        \log\frac{H_*(c_2)}{H_*(c_1)}
                       \ge(c_2-c_1)R^{1/2-\eta}.                  \tag{Y24}
\]
Each maximizing pair also has the physical room lower bound in (Y2). In particular, a mere long forward spike of tiny angular occupancy does not provide this set of witnesses. Since $H_*(.4)\le1.4 L$ and $H_*(-.4)\ge 5c_0 R$, (Y24) entails $\log L\ge .8 R^{1/2-\eta}$ for large $R$ in the stated amplitude regime.

All these conclusions are necessary for a half-turn match only in their stated ranges. They do not give an a priori upper bound on the field, exclude every possible growth or decide the general half-turn question.

## 8. Status after the disjoint-section check

The later [roots-stack.md](roots-stack.md) uses (Y10), the nearly full disk and just the radial tangency implication of (Y2) to contradict (Y1) itself for every fixed $P_0$. Thus (Y24) and the local lower bound conditional on (Y1) are intermediate from this point of view. For the shortest dependency to that argument, §6's contradiction to rapid oblique chamber decay also follows immediately from (Y10)–(Y11) and (Y4) on $B_{C H}(x_*)$: the averaged three-dimensional kernel is bounded by $C/a_0$ by direct scaling. Thus (Y12)–(Y14a) are needed only for the quantitative signed oblique comparison, and the antecedent rejection does not require them. The separate [pressure-back-allradial.md](pressure-back-allradial.md) gives the adaptation to strict nesting and to general common-center radial pairs using the displacement from review-proposal.md. These are author calculations, not an independent audit.
