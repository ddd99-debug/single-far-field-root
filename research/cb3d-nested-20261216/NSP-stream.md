# N-SP. Transforming by the scattered field and its two real quadratures

Use the exact radius $x>0$, height $z$, orientation and operator of N145. All fluxes in this note omit the common factor $2\pi$. In the original pure experiment write $s=U-p$, $p=e^{ikz}$. It is important here that $s$ is genuinely outgoing. The two real seeds for the transform are $\Re s,\Im s$, in place of the two quadratures of $U$ used in N145–147. They do **not** vanish at the walls.

Define bilinear streams
\[
          \nabla\omega(f,g)=xJ(f\nabla g-g\nabla f),\quad J(a,b)=(b,-a).
\]
Normalize at the upper external axis unless otherwise stated. In an exterior of an axis-meeting body the meridian is simply connected. For an off-axis body the same formulas use the cover of the meridian, or a slit to the axis with both traces retained. Near infinity use the determination obtained by continuous transport along the exterior semicircle from its upper end. In particular the two axis ends are not assigned constants independently. Let
\[
  h=\omega(\bar s,s)/(2i),\quad P=\omega(s,w),\quad Q=\omega(\bar s,w),
  \quad D=(\bar s P-sQ)/(2i),\quad N=1+\lambda h.
\]
For a real parameter with $N$ positive on the region under study define
\[
              M w=w+\lambda D/N,\qquad V=2\Delta_{x,z}\log N .
\]
The computation of N145 is local, with no use of the wall conditions until taking boundary traces. It gives $(L+V)Mw=0$ for every solution $Lw=0$. The particular choices for $w=s$ give $P=0,Q=2ih, Ms=s/N$. On the full meridian of an axis-meeting obstacle or on a single bounded-angle slit determination, $h$ is bounded, as verified below. Small enough real parameters therefore suffice. No global transformed medium on a torus is asserted.

## NSP-1. The pure angular transformation

Write $\mu=z/r$, $s=e^{ikr}a(\mu)/r+O(r^{-2})$, with $a=F/(4\pi)$ in the normalization of N147. If $w$ is any axial outgoing solution with $w=e^{ikr}b(\mu)/r+O(r^{-2})$, then
\[
\begin{split}
 h(r,\mu)&=H(\mu)+O(r^{-1}),& H(\mu)&=k\int_\mu^1 |a(t)|^2dt,\\
 P(r,\mu)&=O(r^{-1}),&
 Q(r,\mu)&=2ik\int_\mu^1\overline{a(t)}b(t)dt+O(r^{-1}).
\end{split}                                                          \tag{1}
\]
Indeed $-\partial_\mu\omega(f,g)=r^2(fg_r-gf_r)$ on every large sphere. Compact radiation representations give smooth expansions to any fixed order including angular derivatives in $\mu$ for axial data. The two outgoing radial derivatives cancel at leading order and the crossed ones add. Integration from the fixed upper end gives (1), uniformly including both poles. The expansions also show $\Delta_{x,z}\log N=O(r^{-2})$. In particular $Mw$ is outgoing to leading order with amplitude
\[
           \mathcal V_\lambda b
            =b-\frac{\lambda k a(\mu)}{1+\lambda H(\mu)}
                      \int_\mu^1\bar a b.                            \tag{2}
\]
The exact angular norm formula, with $E=H(-1)$, is
\[
 \|\mathcal V_\lambda b\|_2^2
       =\|b\|_2^2-\frac{\lambda k}{1+\lambda E}
                                       |\langle a,b\rangle|^2 .       \tag{3}
\]
Here all integrals and norms are in $d\mu$ on $[-1,1]$. To check this put $I(\mu)=\int_\mu^1\bar a b$ and differentiate $|I|^2/(1+\lambda H)$. Its derivative times $\lambda k$ is $|\mathcal V_\lambda b|^2-|b|^2$. Thus the loss is rank one for $\lambda>0$. The full formula retains the order of the angular integral. In particular $\mathcal V_\lambda a=a/(1+\lambda H)$.

For the prescribed pure plane itself the same upper-axis constants give
\[
 \begin{split}
 \omega(s,p)&=(1-\mu)e^{ikr(1+\mu)}a(\mu)+O(r^{-1}),\\
 \omega(\bar s,p)&=2\bar a(1)-(1+\mu)e^{ikr(\mu-1)}\bar a(\mu)+O(r^{-1}).
 \end{split}                                                         \tag{4}
\]
Use the leading terms $ikr(\mu-1)e^{ikr(1+\mu)}a(\mu)$ and $ikr(\mu+1)e^{ikr(\mu-1)}\bar a(\mu)$ in the respective radial Wronskians, integrate once, then integrate the remaining bounded oscillatory terms once more. The latter have smooth angular symbols by taking the compact radiation expansion to the next two orders. In particular the phases have nonzero constant angular derivative divided by $r$, even at the poles. Consequently
\[
 M U=p\left(1-\frac{i\lambda |a|^2}{r(1+\lambda H)}\right)
        +\frac{e^{ikr}}r\frac{(1+i\lambda\bar a(1))a}{1+\lambda H}
        +O(r^{-2}).                                                   \tag{5}
\]
The non-spherical plane correction in (5) is essential. A guide correction alone would miss this term.

## NSP-2. Exact wall operator and the source of the norm loss

For any solution $w$, with its conjugate streams conjugately normalized, write $h_w=\omega(\bar w,w)/(2i)$. Then
\[
                 h_{Mw}=h_w-\frac{\lambda}{4N}(|Q|^2-|P|^2)            \tag{6}
\]
up to a constant. This is an identity of stream primitives on the chosen determination. For verification write $s=u+iv$ with real $u,v$, and $\alpha_f=\omega(u,f)$, $\gamma_f=\omega(v,f)$. Bilinear expansion gives
\[
 \omega(Mf,Mg)=\omega(f,g)
      -\frac{\lambda}{N}(\alpha_f\gamma_g-\gamma_f\alpha_g)
\]
up to a constant. Indeed the $xJ$-gradient of each stream is specified by its Wronskian. In the Wronskian for $Mf,Mg$ use $\nabla (u\gamma_f-v\alpha_f)=\gamma_f\nabla u-\alpha_f\nabla v-f\nabla h$ and $\nabla N=\lambda\nabla h$. The part linear in $\lambda/N$ gives the negative derivative of the displayed alternating product. The part quadratic in $\lambda/N$ is that product times $\nabla h$. Specializing $f=\bar w,g=w$ gives (6) since $P=\alpha_w+i\gamma_w,\ Q=\alpha_w-i\gamma_w$. For upper zero constants (6) has zero integration constant.

On any complete physical wall let $w$ have zero trace with conormal $q_w$. Use arclength $\sigma$ in the direction $\tau=(\nu_z,-\nu_x)$ with $\nu$ material-outward. Then
\[
              P'=-x p q_w,\qquad Q'=-x\bar p q_w .
\]
Thus at every point of that wall with start $o$ and on the indicated traversal,
\[
 \begin{split}
 (N Mw)(\sigma)={}&
       \frac{\lambda}{2i}\{p(\sigma)Q(o)-\bar p(\sigma)P(o)\}\\
  &+\lambda\int_o^\sigma x(t)
            \sin(k(z(t)-z(\sigma)))q_w(t)\,dt.                       \tag{7}
 \end{split}
\]
Both constants vanish for a start on the common upper free axis. In particular (7) holds for the original complex pressure, without projecting away any shell modes. It uses $s=-p$ on the wall, hence does not replace an unspecified pressure by a freely chosen load. The transformed conormal work there is exactly
\[
 x\,\Im(\overline{Mw}\,\partial_\nu Mw)
       =-\frac{\lambda}{4}\partial_\tau
                             \frac{|Q|^2-|P|^2}{1+\lambda h}.           \tag{8}
\]
This follows directly from (6), since $\partial_\tau h_f=x\Im(\bar f\,\partial_\nu f)$ and $w=0$ there.

For a general outgoing $w$ with arbitrary boundary trace the difference of its two conormal works, transformed minus original, is still the right side of (8). Equivalently integrate the derivative of (6) along a remote semicircle. Formula (1) gives exactly $-\lambda k^2|\langle a,b\rangle|^2/(1+\lambda E)$ at the lower endpoint minus zero at the upper, as also given by (3) with the flux factor $k$. For a pure $w=U$, (4) gives the lower values
\[
 P=2a(-1),\qquad Q=2\bar a(1)+2iE=2a(1).
\]
The last equality follows either from the usual optical theorem in this normalization, or by integrating the total physical current over a large sphere. With the present convention $h_U=h+h_p+\Im\omega(\bar s,p)$, by direct expansion. Here $h_p=kx^2/2$ normalized at the upper axis. Since $h_U$ is zero at both remote axis points by the full wall zero trace, the lower evaluation gives $E=2\Im a(1)$, as asserted.

### Test at an actual match

For both walls meeting the axis, $s$ is one and the same function on the shell and the outer exterior. All the streams of a single through-solution have identical upper and lower free-axis values for the two wall traversals. For example $w=U$ in (7) gives zero upper constants and the same two lower moments on $A$ and $B$. This also follows by testing against $p,\bar p$ in the shell with the true pressure. Consequently the difference of the **whole** conormal works in (8) is zero between the two walls, including the positive loss (3) when the incident test field is outgoing. For an outgoing field this last statement refers to the work difference with the original untransformed field. If a torus occurs, integrate (6) around the boundary of the slit meridian shell. By exactness, the contributions of the two cuts supply precisely any difference of the endpoint primitive values. One cannot instead set all periods to zero. The contraction alone therefore supplies no strict inter-wall inequality.

If an additional smooth incident density is present, $s=U-p$ has incoming angular amplitude $a_-$ and outgoing $a_+$. The leading $H$ in (1) becomes $k\int_\mu^1(|a_+|^2-|a_-|^2)$. The crossed angular Wronskian in $P$ for an outgoing $w$ now includes $2ik\int_\mu^1 a_- b$, whereas $Q$ uses $2ik\int_\mu^1\bar a_+ b$. Thus the argument behind (2)–(3) did use exact outgoing purity. The primitive cancellation (6)–(8) still applies in the changed experiment, including a genuine matching mixed example. This prevents taking the angular loss as a missing shell power.


## NSP-3. Strict angular comparison for the entire axial differential family

There is a differential comparison which uses the order in (2), not just its norm. For a polynomial $m(t)$ real, nonnegative and strictly increasing on $[0,2]$, form
\[
            w=m\!\left(1-\frac{\partial_z}{ik}\right)s.
\]
For $m(0)=0$ this is also that same derivative of the *actual total* $U$ since the polynomial annihilates the original plane. At $t=1-\mu$ the leading outgoing coefficients of $Mw$ and $m(1-\partial_z/(ik))Ms$ are respectively
\[
 \begin{split}
 &\frac{a(\mu)}{1+\lambda H(\mu)}
     \left[m(t)+\lambda k\int_\mu^1
             \big(m(t)-m(1-\eta)\big)|a(\eta)|^2d\eta\right],\\
 &\frac{a(\mu)}{1+\lambda H(\mu)}\,m(t).                               \tag{9}
 \end{split}
\]
The first uses (2), and the second differentiates $s/N$ at fixed $x$, using the smooth radial expansions in (1). For $\lambda>0$, at each $\mu<1$ with $a(\mu)\ne0$, the first has strictly larger modulus. Indeed $a$ is analytic and not identically zero, since otherwise the entire prescribed plane would vanish on a true Dirichlet wall. In particular $m(t)=t$ gives, up to $-ik$, the physical outgoing derivative
\[
                           v=s_z-ik s=U_z-ikU.
\]
The excess in the square bracket in (9) is $\lambda\int_\mu^1 H(\eta)\,d\eta$ in this case.

An important qualification is that these two quantities are not the amplitudes of two solutions of the same homogeneous equation in the shell. For instance $(L+V)(\partial_z-ik)Ms=-V_z Ms$, while $(L+V)Mv=0$. Treating them as homogeneous would omit a real volume term. The comparison is a pure outgoing result. For the physical quantity $s=U-p$ with a nonzero smooth incoming correction, (1) acquires both crossed terms as above and direct application of (9) is lost.

## NSP-4. Strict angular covariance reverses sign on a genuine pure wall

An obstruction to propagating the positive order data into the obstacle region is already visible using $v=s_z-ik s$. Define
\[
       P=\omega(s,v),\qquad Q=\omega(\bar s,v),\qquad
       \mathcal D=h_s h_v-\frac{|Q|^2-|P|^2}{4}.
\]
The subtraction of $|P|^2$ inside the fraction retains the complete real alternating-stream combination, including the same-sign Wronskian not seen at infinity. The purely Hermitian determinant $h_s h_v-|Q|^2/4$ is even smaller. On the physical determination in the pure experiment,
\[
 \lim_{r\to\infty}\mathcal D(r,\mu)=
     k^4\left[\int_\mu^1|a|^2\int_\mu^1(1-\eta)^2|a|^2
                            -\left(\int_\mu^1(1-\eta)|a|^2\right)^2\right]>0
                         \qquad(\mu<1).                              \tag{10}
\]
This follows from (1) and the strict variance inequality for a nonzero continuous amplitude on an interval. All integrals in (10) use the indicated interval in the angular variable.

Fix any $k>0$. For the actual sound-soft sphere of radius $R$ with the prescribed coefficient-one axial plane and its genuine outgoing scattered field, put $\epsilon=kR$. Uniformly along the sphere as $\epsilon\downarrow0$,
\[
 \begin{split}
 h_s&=R\epsilon(1-\mu)^2/2+O(R\epsilon^2),\\
 h_v&=k(1-\mu^2)(1-3\mu^2)/4+O(k\epsilon),\\
 \mathcal D&=-\frac{\epsilon^2}{4}(1-\mu^2)(1-\mu)^3
                                          +O(\epsilon^3).             \tag{11}
 \end{split}
\]
Thus on every fixed compact subinterval of $(-1,1)$ the determinant is negative at the physical wall for small enough $R$. It must cross zero between that wall and the far region. The single current $h_v$ itself also has negative values near either pole at fixed angles with $1/3<\mu^2<1$. No sign assumption on the current at the axis was made.

### Physical pressure expansion

Use $q=\partial_r U|_{r=R}$ and $d(\mu)=R q(\mu)$. The exact small-radius expansion required is
\[
                    d=1+i\epsilon(-1+3\mu)+O(\epsilon^2)
                       \quad\text{in }C^1[-1,1].                    \tag{12}
\]
Here is a direct way to control the remainder without a finite angular truncation. In the separated spherical expansion of the plane and the corresponding outgoing wave, the coefficient of $P_\ell(\mu)$ in $d$ is
\[
 (2\ell+1)i^\ell\epsilon\big(j_\ell'(\epsilon)
          -j_\ell(\epsilon)(h_\ell^{(1)})'(\epsilon)/h_\ell^{(1)}(\epsilon)\big)
 =-\frac{(2\ell+1)i^{\ell+1}}{\epsilon h_\ell^{(1)}(\epsilon)}.
\]
Indeed the plane coefficients follow by Legendre orthogonality and Rodrigues' formula, the radial outgoing solution of order $\ell$ is $h_\ell^{(1)}$, and the Wronskian is $i/\epsilon^2$ with $j_\ell$ first. The latter follows from the radial equation and the large-positive-argument sine and outgoing normalizations. Equivalently one can project the actual smooth exterior solution on each $P_\ell$ before differentiating, so no interchange of derivatives with the boundary limit is needed. The elementary finite formula
\[
 h_\ell^{(1)}(t)=(-i)^{\ell+1}\frac{e^{it}}t
     \sum_{j=0}^{\ell}\frac{i^j(\ell+j)!}{j!(\ell-j)!(2t)^j}
\]
is obtained by substitution in the spherical radial equation with outgoing leading term. In absolute value the term $j=\ell-m$ divided by the last one is at most $(2t)^m/m!$. Thus for small enough $t>0$ the last term dominates the sum of all other terms by at least a factor of two. In particular the coefficients are bounded by $2(2\ell+1)t^\ell/(2\ell-1)!!$. Even the exponential bound for the $C^1$ norms of $P_\ell$ from the three-term recurrence suffices to sum the tail $\ell\ge2$ as $O(t^2)$. For $\ell=0$ the coefficient is $e^{-it}$, for $\ell=1$ it is $3it+O(t^2)$. This proves (12).

### Evaluation at the true wall

Here $p=e^{i\epsilon\mu}$ at the sphere. Differentiating in physical radius at fixed direction gives
\[
 s=-p,\quad s_r=q-ik\mu p,\quad
 v=\mu q,\quad v_r=(-2\mu/R-ik)q+(1-\mu^2)q_\mu/R .
\]
For the last formula use $U_{rr}=-2q/R$ on the sphere since its full Dirichlet trace vanishes. Applying the spherical Wronskian formula and integrating from the upper pole gives, in the following display with all integrals from $\mu$ to $1$ in $\eta$,
\[
 \begin{split}
 h_s &=R\int(\epsilon\eta-\Im(\bar p d)),\\
 h_v &=R^{-1}\int(-\epsilon\eta|d|^2+
                     \eta(1-\eta^2)\Im(\bar d d')),\\
 P &=(1-\mu^2)p(\mu)d(\mu)+\int(2i\epsilon p d-\eta d^2),\\
 Q &=(1-\mu^2)\bar p(\mu)d(\mu)-\int\eta |d|^2 .                      \tag{13}
 \end{split}
\]
For the last two expressions integrate $-p(1-\eta^2)d'$ or $-\bar p(1-\eta^2)d'$ by parts. The contributions from the two derivatives of the plane add for $P$ and cancel for $Q$. Substitution of (12) yields the first two lines of (11).

To record the cancellation of the unknown second-order pressure term, put $A=1-\mu^2$ and $b(\eta)=-1+3\eta$. Write
\[
 \begin{split}
  P &= A/2+i\epsilon(2\mu A)+\epsilon^2 P_2,\\
  Q &= A/2+i\epsilon(2\mu-1)A+\epsilon^2 Q_2 .
 \end{split}
\]
Both remainders are bounded. The real part of their difference is
\[
 \Re(Q_2-P_2)=
 2\mu A\,b(\mu)+2\int_\mu^1
        \left[-1+4\eta-\eta b(\eta)^2\right]d\eta+O(\epsilon)
 =\tfrac12+3\mu^2-2\mu^3-\tfrac32\mu^4+O(\epsilon).
\]
Indeed the real second-order contribution of $d$ cancels in the two endpoint terms and in the difference of $d^2$ and $|d|^2$. The second-order coefficient of $|Q|^2-|P|^2$ is consequently
\[
              A(\tfrac32-4\mu+2\mu^2+2\mu^3-\tfrac32\mu^4).
\]
Subtraction from the first two lines of (11) proves its last line. All the estimates here are for the original physical sphere solution at fixed $k$, retaining its full angular expansion. This is a countertest to an intermediate positivity assertion, not a matched pair and not an inference from small size in the stage question.


## NSP-5. Transfer of the first angular moment to either complete wall

There is a two-stream quantity which uses the original purity even if a smooth incoming correction has zero amplitude near both poles. It also demonstrates explicitly where the strict positivity in (9) fails to continue. With $s=U-p$, $v=s_z-ik s$, $Q=\omega(\bar s,v)$ put
\[
             G(r,\mu)=(1-\mu)h_s(r,\mu)-\frac{1}{2k}\Re Q(r,\mu).
\]
Use the upper-axis normalization in the exterior angular determination. For the pure experiment the two angular limits satisfy
\[
             G_\infty(\mu)=\int_\mu^1 H(\eta)\,d\eta>0\quad(\mu<1),
                    \qquad G_\infty'=-H .                             \tag{14}
\]
The integral is precisely the multiplier in the surplus of (9) for $m(t)=t$. In the smooth-correction experiment let $a_+$, $a_-$ be the outgoing and incoming amplitudes of $s$. Then the corresponding functions give
\[
 \begin{split}
 H(\mu)&=k\int_\mu^1 (|a_+|^2-|a_-|^2)d\eta,\\
 \Re Q_\infty(\mu)&=
        2k^2\int_\mu^1\big[(1-\eta)|a_+|^2-(1+\eta)|a_-|^2\big]d\eta,\\
 G_\infty'(\mu)+H(\mu)&=-2k\mu |a_-(\mu)|^2 .                        \tag{15}
 \end{split}
\]
The derivatives here are of the limiting smooth functions. Indeed the leading outgoing and incoming amplitudes of $v$ are $ik(\mu-1)a_+$ and $-ik(\mu+1)a_-$. Substituting both into the radial Wronskians proves the first two equalities, then differentiation proves the last. Thus within this class the second equality of (14) forces the correction to vanish everywhere by continuity and the incoming relation of N147. No analyticity of the smooth incident density is needed. This is a use of the normalized coefficient-one plane in forming $s,v$. The statement does not apply to further singular incident atoms.

The exact wall data of these quantities, including the same-sign stream $P$, are as follows. Let $x'=\nu_z,\ z'=-\nu_x$ along a generator, with primes denoting $\partial_\tau$ and $q=\partial_\nu U$. Then
\[
 \begin{split}
 h_s'&=x(k\nu_z-\Im(\bar p q)),\\
 h_v'&=-x\big[k\nu_z|q|^2+\nu_x\nu_z\Im(\bar q q')\big],\\
 (P-xp\nu_x q)'&=x(2ik p q-\nu_z q^2),\\
 (Q-x\bar p\nu_x q)'&=-x\nu_z|q|^2 .                                 \tag{16}
 \end{split}
\]
They hold on both walls, with the actual branch constants, and with no assumption about pressure zeros. On a toroidal meridian (16) is integrated on a traversal with both limiting values. The last primitive contains the axial force and must not be made single-valued by deleting its endpoint change.

To verify, the traces on either wall are
\[
 s=-p,\quad s_\nu=q-ik\nu_zp,\quad
 v=\nu_z q,\quad v_\nu=-(\nu_x q)'-\nu_x\nu_z q/x-ik q.
\]
For the fourth relation, the normal second derivative of $U$ is $-(\kappa+\nu_x/x)q$ with $\partial_\tau\nu=\kappa\tau$, and the mixed normal-tangent second derivative is $q'$. Resolving the $z$-derivative proves the displayed formula. Inserting these traces into the four radial conormal Wronskians gives (16). At a pole take the one-sided regular value. In particular from an upper pole of an axis-meeting wall,
\[
 G|_{\rm wall}=(1-\mu)\int_o^\sigma x(k\nu_z-\Im(\bar p q))\,dt
    -\frac{1}{2k}\left(x\nu_x\Re(\bar p q)-
                           \int_o^\sigma x\nu_z |q|^2\,dt\right).        \tag{17}
\]
The angular coordinate in (17) uses the same origin as in (14), away from that origin.

For the exact physical ball of NSP-4, the leading contribution from the second bracket in (17) gives
\[
               G(R,\mu)=-\frac{1-\mu^2}{4k}+O(\epsilon/k).
\]
In fact (13) gives $\Re Q=(1-\mu^2)/2+O(\epsilon^2)$, while $h_s=O(\epsilon^2/k)$. Consequently strict positivity in (14) is already lost at a single true wall. Neither unweighted average monotonicity of the order multiplier nor positivity of the complete angular covariance carries unchanged across the physical exterior.

At a match the global streams in (16) can of course be represented in the shell using its true solution $U$ and the same $p$. But the shell radial order from $\eta$ at infinity has no given identification with wall arclength $\sigma$. Equations (14)–(17) do not establish any positive comparison of the two pressure traversals. The endpoint loss in NSP-2 is exact and supplies no further comparison. In particular (15) excludes a genuinely mixed correction from (14) and leaves its shell equations intact, as required for the mixed countertest. No auxiliary potential is being used as an admissible medium.
