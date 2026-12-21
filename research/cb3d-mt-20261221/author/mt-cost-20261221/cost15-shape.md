# A shape-only exclusion for a flat oscillatory leading term along the Airy seam

This chapter strengthens the countertest of **cost15-mean**. There is no pressure or field-size hypothesis on the unknown correction. The amplitude may be an arbitrary smooth function of the whole angular circle. An estimate uniform over angular frequencies is essential because a smooth graph need not have any angular strip of analyticity.

## 1. Statement

Use the frequency-one comparison (AR3a), its two analytic sheets, and the conformal chart of **cost15-local**, **cost15-mean**. Thus $a=(\rho-b-x)/\sqrt2,\ u=(\rho-b+x)/\sqrt2$, $a+i u=z+i h_0(z)$ with the analytic reference graph $u=h_0(a)$, and $z=\sigma+i v$. We work on the upper side of this sheet. The notation is
$$
 Y=\sqrt\rho\,\mathcal U,\qquad Y_0=e^{i\theta}V,\qquad
  P_0(\sigma)=V_v(\sigma,0)=\sqrt b\,\sigma+O(\sigma^2).
$$
The equation of $Y$ in this chart is
$$
  \mathcal L Y=(\partial_\sigma^2+\partial_v^2+
                          \omega(\sigma,v)\partial_\theta^2+
                                      w(\sigma,v))Y=0,             \tag{AV1}
$$
with $\omega>0$ and $w$ real analytic, independent of $\theta$. They are the conformal metric factor times $1/\rho^2$ and $1+1/(4\rho^2)$, respectively.

Fix $\alpha=1/8,\ \phi=\pi/3$, and $t,L>0$ fixed. Let $A=L t^\alpha e^{-i\phi}$, $D=L t^{-\alpha} e^{i\phi}$, $A_0=\Re A$, $s=|\sigma|$, $E(s)=\exp(-A_0 s^{-\alpha})$ and
$$
        B(-s)=\exp(2L\cos\phi-A s^{-\alpha}-D s^\alpha).
$$
These choices use the first negative arm of the packet of **cost15-local**. Let $\mathcal A(\theta)$ be a smooth complex periodic function.

**Theorem.** A real smooth wall $v=k(\sigma,\theta)$ near the whole circle has the following asymptotic:
$$
 \begin{split}
  k(-s,\theta)&=-\frac{t^2}{P_0(-s)}
                   \Re(\mathcal A(\theta)B(-s))+e_-(s,\theta),\\
  k(s,\theta)&=e_+(s,\theta),\\
  |\partial_s^j\partial_\theta^l e_\pm|
       &\le C s^{2-(1+\alpha)(j+l)}E(s),\qquad j+l\le2 .          \tag{AV2}
 \end{split}
$$
Suppose there is a smooth solution $Y$ of (AV1) on its actual side $v>k$, smooth up to this wall, zero on it and having the same full seam jets as $Y_0$. Then $\mathcal A$ is constant.

In particular this excludes all the nonconstant smooth amplitudes in (AV2) in the single-incident problem whenever the prescribed full jets hold. The proof only needs one actual side and the homogeneous equation. It neither classifies general flat profiles nor assumes that an arbitrary smooth candidate admits (AV2).

## 2. An approximate field with uniform bounds, without analytic angular data

Write $r=|z|$ and $z=re^{i\varphi}$ on an upper sector slightly wider than $0\le\varphi\le\pi$. Use $B(z)$ of §2 of **cost15-local** there. The determinations agree with (AV2) and $\arg(-z/t)=\varphi-\pi$. For each integer $m$ use the analytic $D_m(z,\bar z)$ from (AT4), with diagonal value $B(z)$ and scalar equation for the angular mode $m$. In that proof replace $n$ in the bounds by $1+|m|$. Let $\chi$ be a smooth scalar cutoff equal to one on $[0,1]$ and zero on $[2,\infty)$. For Fourier coefficients $a_n$ of $\mathcal A$ put
$$
 Z=\frac{t^2}{2}\sum_{n\in\mathbb Z}\chi((1+|n|)r)
   \left(a_n e^{i(1+n)\theta}D_{1+n}(z,\bar z)
      +\overline{a_n}e^{i(1-n)\theta}\overline{D_{1-n}(z,\bar z)}\right).
                                                                    \tag{AV3}
$$
There is no need to symmetrize this test field. It works on a single side and it is used solely in decomposing a hypothetical true solution.

For sufficiently small $r$, on the reference upper half-disc, on the actual upper side, and between the two graphs, each meridian derivative of order $j$ of a contributing $D_m$ is bounded by
$$
                         C_j r^{-j(1+\alpha)} E(r).
$$
Indeed $(1+|m|)r$ is bounded on the supports. In (AT6) the radial supremum is attained at the outer radius for small $r$. The leading real exponential coefficient on the reference half-disc is at least $A_0$ by (AT3). The angular extension to the actual graph costs a bounded factor since its size in angle is $O(r^{-2}E(r))$. On complex polydiscs of radii $c r^{1+\alpha}$ around the real slice the exponent changes by a bounded amount and the bound of (AT6) still applies. Cauchy estimates give the assertion. Near the positive arm the same proof gives $E(r)$ replaced by $\exp[-(A_0+\delta)r^{-\alpha}]$ for some $\delta>0$, by the strict cosine gap there.

Every fixed angular derivative of $Z$ obeys the same bounds with constants depending on $\mathcal A$, since $\sum(1+|n|)^d|a_n|<\infty$ for every $d$. Derivatives of the cutoff cost at most $C_j r^{-j}$ on its transition. In particular $Z$ is flat at the seam. Each cutoff commutator in $S=\mathcal L Z$ uses modes with $1+|n|\asymp 1/r$. The tail bounds of the coefficients give
$$
             |S|\le C_M r^M E(r)\qquad\text{for every fixed }M .  \tag{AV4}
$$
Moreover every **fixed** angular Fourier coefficient of $S$ is identically zero for all sufficiently small $r$ on the reference half-disc, because its two possible indices then have constant cutoff. These facts allow (AV3) without imposing exponential Fourier bounds.

Set $R=Y-Y_0-Z$, defined only on the actual side whenever the unknown solution is needed. It is smooth and flat along the seam. Set $g(\sigma,\theta)=R(\sigma,k,\theta)$. From the wall condition and (AV2),
$$
 |\partial_\sigma^j\partial_\theta^l g|
   \le C s^{3-(1+\alpha)(j+l)} E(s),\qquad j+l\le2 .              \tag{AV5}
$$
Indeed $e^{-i\theta}Z$ at $v=0$ equals $t^2\Re(\mathcal A B)$ up to an error $O(s^M E)$ for every $M$, with any fixed number of derivatives. It is exactly real there. On the positive arm its faster decay suffices. In the real part the leading term cancels $P_0 k$ by (AV2), including the claimed derivatives. Evaluating $Z$ at $k$ instead of zero and the quadratic remainder in $V(\sigma,k)$ cost only fixed inverse powers times $E^2$, by (AV2) and the preceding estimates. No normal derivative of the unknown has been used.

## 3. Uniform boundary estimate for the unknown correction

We prove for all sufficiently large positive half-integers $p\in\mathbb Z+1/2$ that, for some fixed small $r_0>0$,
$$
  \int_{0<|\sigma|<r_0}\int_{\mathbb S^1}
     s^{-2p+1}|R_v(\sigma,k,\theta)|^2\,d\theta\,d\sigma
       \le C^{2p}+C J_{2p}(2d-1),\qquad d=3-2\alpha ,             \tag{AV6}
$$
where $J_q(b')=\int_0^{r_0}s^{b'-q}E(s)^2\,ds$. Constants may increase when $r_0$ is decreased, allowing integrals over separated regions to be included in $C^{2p}$.

First write $\widetilde R(\sigma,v,\theta)=R(\sigma,v+k(\sigma,\theta),\theta)$ on the flat half-disc. In $\mathcal L\widetilde R$ the source is $-S$ at the shifted point plus terms bounded by a fixed inverse power of $r$ times $E(r)$ times derivatives of the actual residual through order two. This follows by the chain rule, since (AV2) bounds $k$ and its first two derivatives by such expressions and the shifted radius differs from $r$ by at most $C r^{-1}E(r)$. We use the elementary bound $s^{-C'}E(s)\le r^{-C'}E(r)$ for $s\le r$ sufficiently small for each fixed $C'$. The derivatives of $R$ are independently flat by hypothesis and construction. Thus $|\mathcal L\widetilde R|\le C_M r^M E(r)$ for every $M$, without any unknown weighted bound in this step.

Subtract the lifting $g(\sigma,\theta)\psi(v/|\sigma|)$, with a smooth compactly supported real $\psi$ equal to one near zero, extended by zero when $\sigma=0$. By (AV5) it is smooth and flat, and its image under $r^2\mathcal L$ is bounded by $C r^d E(r)$ since $r\asymp s$ on its support and $E(s)\le E(r)$. Cut the resulting function off radially near a fixed small outer circle to obtain $X$ of zero trace. The cutoff is one near $r\le r_0$. Thus $X_v(\sigma,0,\theta)=R_v(\sigma,k,\theta)$ there.

For clarity, take $x_*=\log r$ and $f=r^{-p}X$, and use the unweighted norm in $(x_*,\varphi,\theta)$, $0<\varphi<\pi$. Below a subscript $x$ means the $x_*$ derivative only. We have
$$
 F_p=r^{-p}r^2\mathcal L X=\mathcal H_p f+2p f_x,\qquad
 \mathcal H_p=\partial_x^2+\partial_\varphi^2+p^2+
               r^2\omega\partial_\theta^2+r^2w .
$$
Integrations by parts are justified by flatness for fixed $p$ and the radial cutoff. The cross term in the squared norm of $F_p$ is
$$
    2p\int \partial_x(r^2\omega)|f_\theta|^2
                      -2p\int \partial_x(r^2w)|f|^2 .
$$
Here $\partial_x(r^2\omega)\ge c r^2$ on a sufficiently small collar. Thus
$$
 \|\mathcal H_p f\|^2+4p^2\|f_x\|^2+c p\|r f_\theta\|^2
     \le \|F_p\|^2+C p\|f\|^2=:D_p .
$$
Let $\mathcal S_p$ act in the Dirichlet sine basis in $\varphi$ by the signs of $p^2-j^2$, $j\ge1$. Their absolute values are at least $p/2$ since $p$ is a half-integer. Pair $\mathcal H_p f$ with $\mathcal S_p f$ and use that this isometry commutes with $r,\partial_x,\partial_\theta$. No commutation with $\omega$ is necessary, by integration by parts in $\theta$. This gives
$$
 (p/2)\|f\|^2\le
       D_p^{1/2}\|f\|+C D_p/p+C\|f\|^2 .
$$
Consequently $p^2\|f\|^2\le C D_p$ for large $p$, and then $D_p\le C\|F_p\|^2$ by absorption. Pairing $\mathcal H_p f$ with $f$ also bounds $\|f_\varphi\|^2$ by $C\|F_p\|^2$.

Finally pair $\mathcal H_p f$ with $(\varphi-\pi/2)f_\varphi$ and take real parts. The $\partial_\varphi^2$ term is
$$
 \frac{\pi}{4}\int
      (|f_\varphi(0)|^2+|f_\varphi(\pi)|^2)\,dx_*\,d\theta
                                           -\tfrac12\|f_\varphi\|^2 .
$$
The other terms are bounded by a constant times $\|f_x\|^2+\|r f_\theta\|^2+(1+p^2)\|f\|^2$ by integration first in $x_*$ or $\theta$ and then in $\varphi$. The tangential derivatives of the Dirichlet trace are zero. Thus the displayed boundary integral is bounded by $C\|F_p\|^2$. At each endpoint $|f_\varphi|=r^{1-p}|X_v|$. The squared norm of $F_p$ is at most $C^{2p}+C J_{2p}(2d-1)$ by the source estimates and $dx_*=dr/r$. This proves (AV6) with no restriction on the product of angular frequency and meridian radius.

## 4. What the actual boundary moments must satisfy

For each fixed integer $m$, use the test $e^{-im\theta}X_q$ from (AU6)–(AU7) with $q$ a positive even integer and scalar coefficient $c_m$. The construction and estimates there change only the fixed constants. We recall why no crossing of the true boundary is required. In the upper sector the kernel solves $D_{z\eta}=c_mD$ with value one on $z=\xi$ and $\eta=\xi$. Taking the real part of $(2i)^{-1}\int_{\bar z}^z \xi^{-q}D(z,\bar z;\xi)\,d\xi$ on a path through angle zero gives the scalar test, including on the small extended sector covering the actual graph. At $v=k$, the short vertical segment gives $|X_q|\le C |k|s^{-q}+C^q$ and
$$
       |(X_q)_v-s^{-q}|+|(X_q)_\sigma|
          \le C(q+1)|k|s^{-q-1}+C^q .
$$
The term $C^q$ allows the extra circuit on the negative arm, taken at a fixed positive radius.

Apply Green's identity to $R$ and this test only in the actual fluid as in §4 of **cost15-mean**. The inner flux vanishes by flatness and the outer one is $O(C^q)$. The source integral now uses $-\mathcal L Z=-S$. At sufficiently small $r$ its integral over the reference half-disc vanishes by (AV4) and fixed-mode orthogonality. In the difference strip the width is at most $C s^{-1}E(s)$, and the test is bounded by $C |k|s^{-q}+C^q$ there by the same vertical segment estimate. Thus this produces at most $C_M J_q(M)+C^q$ for any prescribed fixed $M$, by (AV4). Fixed outer radii can be absorbed into $C^q$. This extension into the reference half-disc concerns only the known source and test.

The actual boundary integral, after keeping its leading trace term, has errors bounded by
$$
 C^q+C(q+1)J_q(1)+C J_q(1-\alpha)
       +C\int_{0<|\sigma|<r_0}\int_{\mathbb S^1}
             s^{-q-1}E(s)|R_v(\sigma,k,\theta)|\,d\theta\,d\sigma .
                                                                    \tag{AV7}
$$
Indeed the graph conormal times area is $k_\sigma\partial_\sigma-\partial_v+\omega k_\theta\partial_\theta$ times $d\sigma\,d\theta$. Use (AV5) on the trace and its tangential derivatives. The other first derivatives on the graph are $g_\sigma-k_\sigma R_v$ and $g_\theta-k_\theta R_v$, so only $R_v$ needs the additional estimate. The bounds on $k$ and its first derivatives and the test estimates yield exactly (AV7).

Take $p=(q-1)/2$ in (AV6). By Cauchy–Schwarz, the last integral in (AV7) is bounded by
$$
              C\big(C^q+J_q(2d)\big)^{1/2} J_q(-4)^{1/2}.
$$
For fixed $b',b''$, the substitution in (AU8) and Stirling's formula give
$$
  J_q(b')/J_q(b'')\asymp q^{-(b'-b'')/\alpha}
$$
as $q\to\infty$, and every $J_q(b')$ grows faster than fixed exponentials. Since $d-2=1-2\alpha>2\alpha$ and $1>3\alpha$, all these bounds are $o(J_q(2\alpha))$. The retained leading trace term therefore satisfies
$$
 \int_{0<|\sigma|<r_0}\int_{\mathbb S^1}
       s^{-q}e^{-im\theta}g(\sigma,\theta)\,d\theta\,d\sigma
                                    =o(J_q(2\alpha)) .             \tag{AV8}
$$
The constants need not be uniform in the tested $m$. By using both $m=1+j$ and $m=1-j$ and complex conjugation, (AV8) holds also with $e^{-im\theta}g$ replaced by $e^{-ij\theta}\Im(e^{-i\theta}g)$ for any fixed integer $j$.

## 5. Two successive coefficients detect the angular amplitude

Put $W=\Im(e^{-i\theta}Z)$ and $\mathfrak D=-i\partial_\theta$. We have $W(\sigma,0,\theta)=0$. On the negative arm,
$$
 \begin{split}
 W_v(-s,0,\theta)=\frac{t^2}{b^2\alpha}\,s^{1+\alpha}
  \Re\left[
       B(-s)\left(\frac1A-\frac{1+\alpha}{\alpha A^2}s^\alpha\right)
                    \mathfrak D\mathcal A(\theta)\right]
                         +O(s^{1+3\alpha}E(s)).                 \tag{AV9}
 \end{split}
$$
Here is the calculation including the error for the full angular series. The cutoff in (AV3) has zero $v$ derivative on the negative arm. For a signed index $n$ the difference of the two $\eta$ derivatives at $z=\eta=-s$ is
$$
 I_n(-s)=\int_0^{-s}
    \left(c_{1+n}(\xi,-s)D_{1+n}(\xi,-s)
        - c_{1-n}(\xi,-s)D_{1-n}(\xi,-s)\right)\,d\xi .
$$
Consequently the term of $W_v$ is $-t^2\chi((1+|n|)s)\Re(a_n e^{in\theta} I_n(-s))$ by cancellation of the two copies of $iB'$. On the integration interval (AT4),(AT6) give
$$
 D_{1\pm n}(-r',-s)
   =B(-r')+O((1+|n|)^2 s^2 |B(-r')|),\quad 0<r'\le s,
$$
uniformly for contributing modes. The coefficients vary from their tip values by $O((1+|n|)^2s)$, and their tip contrast is $n/b^2$. Since $\int_0^s |B(-r')|dr'\le C s^{1+\alpha}E(s)$,
$$
 I_n(-s)=-\frac n{b^2}\int_0^s B(-r')\,dr'
                 +O((1+|n|)^4 s^{2+\alpha}E(s)).
$$
The primitive has expansion
$$
 \int_0^s B(-r')\,dr'
   =\frac{s^{1+\alpha}}{\alpha A}B(-s)
       \left(1-\frac{1+\alpha}{\alpha A}s^\alpha
                                     +O(s^{2\alpha})\right).
$$
Differentiate the displayed approximation without its error. The derivative is $B(-s)(1+O(s^{2\alpha}))$ by the explicit exponent, and integration controls the error by the absolute integral bound. Polynomial factors in $n$ are summable against $|a_n|$. Restoring all the missing tails of the leading term costs $O(s^M E)$ for each $M$. This proves (AV9).

By the exact Dirichlet condition,
$$
                \Im(e^{-i\theta}g)=-W(\sigma,k,\theta).
$$
The value on the positive arm is $O(s^M E(s)^2)$ for every $M$, using $W(\sigma,0)=0$, (AV2) and the strict exponential improvement. On the negative arm use $W(-s,k)=k W_v(-s,0)$ up to a fixed inverse power times $E(s)^3$. Inserting (AV2),(AV9), the negative-arm value of $\Im(e^{-i\theta}g)$ is
$$
 -\frac{t^4}{b^{5/2}\alpha}s^\alpha
     \Re(B\mathcal A)\,
     \Re\!\left(B\left(\frac1A-\frac{1+\alpha}{\alpha A^2}
                                      s^\alpha\right)
                       \mathfrak D\mathcal A\right)
                           +O(s^{3\alpha}E(s)^2),                \tag{AV10}
$$
where $B=B(-s)$. This quadratic expression used the real motion of the wall, not independent motion for two real phases.

Expand the product in (AV10). The terms with $B^2$ or its conjugate make $o(J_q(2\alpha))$ in (AV8). Indeed expand $\exp(-2D s^\alpha)$ to first order with error $O(s^{2\alpha})$. The latter costs $O(J_q(3\alpha))$. For each remaining power $b'$ of $s$, the model integral with $\exp(-2A s^{-\alpha})$ equals
$$
 \frac{1}{\alpha}(2A)^{-(q-b'-1)/\alpha}
                      \Gamma((q-b'-1)/\alpha)+O(C^q)
$$
by extending the upper endpoint to infinity and the usual Laplace integral for $\Re A>0$ (equivalently by analytic continuation from positive real $A$). Compared with $J_q(b')$, the ratio of magnitudes decays exponentially since $A_0/|A|<1$. Only a fixed finite number of powers occurs.

The terms with $|B|^2$ use
$$
 |B(-s)|^2=e^{4L\cos\phi} E(s)^2
                        (1-2\Re D\,s^\alpha+O(s^{2\alpha})).
$$
Divide the resulting (AV8) first by $J_q(\alpha)$ for each $j$. Every Fourier coefficient of $\Re(\overline{\mathcal A}\,\mathfrak D\mathcal A/A)$ is zero. This function therefore vanishes identically. In particular its correction from $-2\Re D$ drops out. Divide next by $J_q(2\alpha)$. Since $(1+\alpha)/\alpha\ne0$, we obtain
$$
      \Re(\overline{\mathcal A}\,\mathfrak D\mathcal A/A)=
      \Re(\overline{\mathcal A}\,\mathfrak D\mathcal A/A^2)=0
                                       \quad\text{on the circle}.
$$
The two real linear forms are independent because $A$ is nonreal. It follows that $\overline{\mathcal A}\,\partial_\theta\mathcal A=0$. Thus $|\mathcal A|^2$ is constant and, if positive, $\partial_\theta\mathcal A=0$. This proves the theorem.

The uniform estimate in §3 does not yield a uniform linearized inverse for unrestricted profiles. The contradiction uses the particular oscillatory envelope, the first two coefficients of its nonlinear trace, and the scale of the remainder in (AV2). No proof is given that all possible flat defects have these asymptotics, or that a constant amplitude can be realized globally.
