# N-HO. Critical drift, static projection and true one-plane calibration

This note keeps the pressure fixed at the prescribed $k$ in every spectral variable. It supplies a dynamic extension of N66, with a finite-energy equality and the response to a smooth mixed correction. It does not assert that the two endpoint interpolations are inconsistent.

## The critical Herglotz variable

Write $z=d\cdot x$, $P=-i\partial_z$, $p=e^{ikz}$, and
\[
 L_s=-\Delta+2sP,\qquad G_s(X)=\frac{\exp(is(|X|-d\cdot X))}{4\pi |X|}.
\]
Here $s$ is a complex variable for the fixed-source kernel, not a second physical experiment. $L_s G_s=\delta_0$ by conjugation from the outgoing kernel. At $s=k$, $G_k$ selects the actual outgoing branch after remodulating by $p$. At $s=0$ it is the Newton kernel $N$. For compactly supported $H^{-1}$ loads define
\[
 H_{fg}(s)=s\langle f,G_s*g\rangle ,
\]
with the first argument conjugated. The loads used below are smooth compact wall measures and compact volume $L^2$ functions. They have finite Newton norm
\[
 \|f\|_N^2=\int_{\mathbb R^3}\frac{|\widehat f(\xi)|^2}{|\xi|^2}\frac{d\xi}{(2\pi)^3}.
\]
For measures this follows from the locally integrable Newton trace on a smooth two-dimensional surface, or by the trace and local Sobolev inequalities. All finite matrices of $H$ on the indicated loads are entire by the compact kernel formula. With $\mathcal U f=\widehat f(\xi)/|\xi|$, a Newton isometry to Fourier $L^2$ with measure $d\xi/(2\pi)^3$, and $T=-2d\cdot\xi/|\xi|^2$ acting by multiplication, one has for $\Im s>0$
\[
 H_{fg}(s)=\left\langle\mathcal U f,\frac{s}{1-sT}\mathcal U g\right\rangle .
 \tag{1}
\]
Indeed the Fourier kernel is $(|\xi|^2+2sd\cdot\xi)^{-1}$. To check the sole potential ambiguity at $\xi=0$, this function is bounded by $C_s|\xi|^{-2}$, hence locally integrable and tempered. Its inverse transform tends to zero at spatial infinity by cutting near zero and integrating by parts twice at large frequencies, where the twice differentiated symbol is integrable. The physical kernel tends to zero as well since $|X|-d\cdot X\ge0$. The difference solves the homogeneous equation, has Fourier support at zero and thus is a polynomial tending to zero. This proves the assertion first on smooth functions and then on the specified loads by regularization in the Newton norm (on the physical side the mollified kernel is bounded on bounded sets by $C/|X|$, integrable against the product of the relevant surface or bounded volume densities; general $L^2$ volumes follow by local Schur bounds). No implicit real-frequency Hilbert norm of the physical infinite end is used.

Consequently $H$ is a matrix Herglotz function, $H(0)=0$, and $H'(0)$ is the Newton Gram, including the N66 static energy. On the entire real axis its matrix imaginary part has entries
\[
 (\Im H(s))_{fg}
 = \frac{s^2}{16\pi^2}\int_{\mathbb S^2}
 \overline{\widehat f(s(\theta-d))}\,\widehat g(s(\theta-d))\,d\theta .
 \tag{2}
\]
Here the matrix imaginary part pairs the adjoint kernel with the reversed spatial variable. The identity follows directly from the angular integral of $e^{is\theta\cdot X}$. For physical $h_D=e^{-ikz}q_D\,dS$, the arguments in (2) correspond to the frozen original pressures at momentum $s\theta+(k-s)d$. In particular $s=k$ is the one actual response. The drift shift in (2) is essential.

## Matched data and derivatives

Let $v_D=U_D^0/p$ using zero material extension. Distributionally $L_k v_D=-h_D$, and for the pure plane
\[
                 G_k*h_D=1-v_D .                              \tag{3}
\]
In a genuine strict match the fields agree throughout $G_B$ by Rellich and the full nesting hypotheses. The rotation generator of $A$ annihilates this field there. It is tangent to the complete wall of $B$ wherever $q_B\ne0$, hence everywhere by boundary Cauchy uniqueness and continuity, so the competitor is coaxial. The rest of these calculations in fact require no rotational reduction.

Set $w=v_A-v_B$, $f=h_B-h_A=L_k w$, $g=h_B$, $M=\int |w|^2$, $Q=\int h_B=\int h_A$ (the equality follows by testing $L_kw$ against one). Then
\[
 H_{\{A,B\}}(k)=k\overline Q
                 \begin{pmatrix}1&1\\1&1\end{pmatrix},\qquad
 H_{fg}(k)=H'_{fg}(k)=0,\qquad H'_{ff}(k)=2k^2 M>0 .           \tag{4}
\]
The first is the compression on $(h_A,h_B)$. It uses $G_k*h_B=1$ in $\bar B$ and $G_k*f=w$ which vanishes at both walls. For the derivative use the compact-source identity
\[
 H_{L_k b,g}(s)=s\langle b,g\rangle
                 +2s(k-s)\langle P b,G_s*g\rangle ,            \tag{5}
\]
valid for compact $H^1$ functions $b$ with the indicated loads. In fact $L_k=L_s+2(k-s)P$, transferred inside the pairing by using $L_k$ self-adjoint. In (5) with $b=w$, $\langle w,h_B\rangle=\langle w,f\rangle=0$ by the zero traces. Also $\langle Pw,1\rangle=0$ by compact support. Finally $\langle Pw,w\rangle=-kM$: the integral of every momentum component of the unmodulated shell field $pw$ vanishes by integrating the divergence-free current against each coordinate with zero boundary trace. This proves (4). The source $f$ is nonzero since the shell cannot be identically dark by unique continuation and the incident end.

More precisely the slope has a positive spectral formula
\[
  2k^2M=\frac1{16\pi^3}\int_{\mathbb R\times\mathbb S^2}
         \frac{s^2|\widehat f(s(\theta-d))|^2}{(s-k)^2}\,ds\,d\theta .
                                                               \tag{6}
\]
Indeed $\widehat f(s(\theta-d))=2s(s-k)(1-d\cdot\theta)\widehat w(s(\theta-d))$, and $\xi=s(\theta-d)$ has absolute Jacobian $s^2(1-d\cdot\theta)$, covering almost all $\xi$ once since $s=-|\xi|^2/(2d\cdot\xi)$. This gives exactly $\|\nabla w\|^2=2k^2 M$. In (1) the kernel vectors at $0$ and at the singular point $k$ for the difference load are therefore $\mathcal U f$ and $\mathcal U f/(1-kT)=|\xi|\widehat w$, both square integrable, and mutually orthogonal since $\langle f,w\rangle=0$. The latter is orthogonal to both $\mathcal U h_D$ by the zero traces. Individual $\mathcal U h_D/(1-kT)$ have infinite norm by (2) and the nonzero actual far field. In particular one cannot subtract their individual diagonal energy norms at $k$.

## All mixed corrections detected by the first derivative, even with axial tests

For $\lambda\in\mathbb R$ take $b_\lambda=e^{i\lambda z}w$, $f_\lambda=L_k b_\lambda$. This test uses the same two pressures, their phase multiples and a known compact shell term,
\[
 f_\lambda=e^{i\lambda z}
       \left[f+(2\lambda P+\lambda^2+2k\lambda)w\right].
\]
In a matched mixed experiment with incident $p+Hh$, $Hh=\int e^{ik\omega\cdot x} h(\omega)\,d\omega$ and a smooth zonal $h$, the same $L_k w=f$ and $G_k*f=w$ hold because both experiments have identical incidence. In $\bar B$ one now has $G_k*h_B=1+p^{-1}Hh$. Thus
\[
 H_{f_\lambda,g}(k)=0,\qquad
 H'_{f_\lambda,g}(k)=-2k\int_\Omega e^{-i\lambda z}
                                  \overline w P(p^{-1}Hh)\,dx .       \tag{7}
\]
For the prescribed pure plane this derivative vanishes for **all** $\lambda$. Without rotational symmetry use instead $b_\eta=e^{i\eta\cdot x}w$ with $\eta\in\mathbb R^3$. Vanishing on any open set of $\eta$ forces $h=0$ by Fourier uniqueness, because $w$ is nonzero on some open set and $P(p^{-1}Hh)$ is real analytic everywhere. Indeed the remaining entire Herglotz term would have density $(d\cdot\omega-1)h(\omega)$ identically zero.


For axial data the last statement uses only axisymmetric tests. Average $e^{i\eta\cdot x}$ around the axis to obtain $e^{i\lambda z}J_0(\mu\rho)$, with $\lambda=d\cdot\eta$, $\mu=|\eta-\lambda d|$, choosing coordinates centered on the axis. The response is unchanged because $w$ and $P(p^{-1}Hh)$ are axial. Vanishing on any open parameter patch $\mu>0$ suffices by the preceding argument. No sufficiency is asserted for the subfamily $\mu=0$ alone. In particular R998, with its nonzero smooth zonal belt, has a nonzero cross derivative somewhere in every open patch. Quantitatively the squared $L^2(d\eta/(2\pi)^3)$ norm of the derivative is exactly
\[
              4k^2\int_\Omega |w|^2 |P(p^{-1}Hh)|^2\,dx .
\]
This is independent of any finite-mode truncation or nonresonance.

There is a specific algebraic limitation. On **every** compact shell test $b$ the zero cross derivative is just (5) paired with the constant in (3). The compression at $s=0$ is Newton orthogonality and the derivative at $k$ is the Gram of compact gradients. Neither forces a nonzero value at any phase shift when the interior field of the outer load is already calibrated to one. Thus this detects genuine incoming admixtures, but a proof of impossibility for a pure pair must still constrain the nonlocal response rather than just the two endpoint Grams.

## NHO-2. What the dynamic projection sees when the compact load is translated across the outer wall

Let $T_a b(x)=b(x-a)$ for a real translation vector $a$. For a compact shell function $b\in H^1$ as above define
\[
 \mathcal C_b(a)= H'_{L_kT_a b,h_B}(k)
                       - k^{-1}H_{L_kT_a b,h_B}(k).
\]
The static subtraction here removes the moving pairing with the wall itself. By (5), writing $\alpha_B=p^{-1}q_B$ on $\Gamma_B$ and using the actual zero-extended $v_B$,
\[
 \mathcal C_b(a)=2k\int_{G_B}\overline{T_a b}\,P v_B\,dx
                        -2k\int_{\mathbb R^3}\overline{T_a b}\,P(p^{-1}Hh)\,dx .
                                                                  \tag{8}
\]
For pure incidence the second integral is zero. For sufficiently small $|a|$ the first is supported in the true two-sided collar of $B$ of thickness at most $|a|$ since $b$ is supported in $\bar\Omega$. In particular for $b=w$ it gives
\[
 \mathcal C_w(a)=i k\int_{\Gamma_B}(d\cdot\nu)(\nu\cdot a)_+^2
                    |q_B|^2\,dS + O(|a|^3)
                       \qquad\text{(pure)}.                      \tag{9}
\]
Indeed write $x=y+r\nu(y)$ in the exterior collar, $y\in\Gamma_B$, $r>0$. Then $P v_B(x)=-i(d\cdot\nu)\alpha_B(y)+O(r)$. On the translated interior collar
\[
                 w(x-a)=-(\nu(y)\cdot a-r)_+ \alpha_B(y)+O(|a|^2)
\]
uniformly for $0\le r\le|a|$ by the signed distance expansion, the smooth interior field, the outer zero trace, and the equality of the two genuine normal derivatives on that wall. The material $A$ is separated from this collar. The Jacobian is $1+O(r)$ and integration gives (9). The computation also holds for mixed data for the first term of (8) alone.

For the normalized spherical average in the translation direction, (9) gives
\[
 \fint_{|e|=1}\mathcal C_w(te)\,de
       =-\frac{ik}{3}J_B t^2+O(t^3),\qquad
 J_B=\frac{k^2}{16\pi^2}\int_{\mathbb S^2}(1-d\cdot\theta)|F_B(\theta)|^2\,d\theta>0.
                                                                  \tag{10}
\]
To verify the sign set $Z=1-v_B$ in the exterior. The vector
\[
 V=|\nabla Z|^2d-2\Re(\overline{Z_z}\nabla Z)
\]
has zero divergence by $\Delta Z+2ik Z_z=0$, and $V\cdot\nu=-(d\cdot\nu)|q_B|^2$ on the material wall. At large radius in the pure case $Z=-e^{ik(r-z)}F_B(\theta)/(4\pi r)+O(r^{-2})$ with gradient $ik(\theta-d)Z+O(r^{-2})$. Hence the limiting outward flux is $2J_B$, giving $\int_{\Gamma_B}(d\cdot\nu)|q_B|^2\,dS=-2J_B$. Positivity follows from Rellich and nonzero incident trace when the scattered field vanishes. Finally $\fint(\nu\cdot e)_+^2=1/6$. This proof uses the full three-dimensional area and has no omitted axis flux.

There is a way to use translations alone to determine whether the second term in (8) vanishes, avoiding a possible vanishing transform of the signed shell state on the frequency sphere. Take $b=|w|^2$; then $L_k b$ is a compact volume load since the first derivative vanishes at both walls. After subtracting the first integral in (8), the residual equals
\[
 -2k^2\int_{\mathbb S^2} (d\cdot\omega-1)
        h(\omega)\,e^{ik(\omega-d)\cdot a}
        \overline{\widehat b(k(\omega-d))}\,d\omega .
\]
The multiplier $\widehat b(k(\omega-d))$ is real analytic as a complex-valued function on the sphere and equals $M>0$ at $\omega=d$. Thus the residual vanishes on an arbitrary open translation patch if and only if $h=0$. Indeed analytic continuation in $a$ and Fourier uniqueness annihilate the weighted density; continuity and density of the nonzero multiplier set suffice. This works with the R998 smooth belt even though it misses a neighborhood of $d$. For axial data both $b$ and $h$ are axial, so an open meridian patch of translations with positive transverse radius suffices by rotation.

The nonzero term (10) is a consequence of the outer collar, including genuine pressure, not an obstruction by itself. In particular the same negative mean is obtained if $w$ in (8) is replaced near the wall by any smooth interior test with value zero and prescribed derivative $\alpha_B$, then cut off inside the collar. Such tests need not solve the shell equation. This local mechanism cannot supply a sign test involving the inner wall without additional interior information.

## NHO-3. Exact continuation of the signed angular mean to the full clearance

In the pure match set
\[
 W(a)= e^{ik d\cdot a}\mathcal C_w(a),\qquad
 V(a)=\frac{W(a)-\overline{W(-a)}}{2i},\qquad
 \delta=\operatorname{dist}(\Gamma_A,\Gamma_B)>0 .
\]
Then $(-\Delta-k^2)^2 V=0$ for $|a|<\delta$ and
\[
 \boxed{\quad
 \Im\fint_{|e|=1}e^{ikt d\cdot e}\mathcal C_w(te)\,de
   =-\frac{J_B}{k}\left(\frac{\sin(kt)}{kt}-\cos(kt)\right),
       \qquad 0<t<\delta .\quad}                              \tag{11}
\]
The leading signed pressure contribution therefore propagates through the entire clearance by an exact constant-coefficient law, without any propagation of a physical boundary.

To prove this, put $Q_D=q_DdS$, $u=pw$, $\Phi_k(X)=e^{ik|X|}/(4\pi|X|)$ and use the correlation $[b,c](a)=\int \overline{b(x)}c(x+a)\,dx$, interpreted as convolution with a reflected conjugate when needed. By (5),
\[
 W=-2k[u,(P-k)(\Phi_k*Q_B)],\qquad
 (-\Delta-k^2)u=Q_B-Q_A .
\]
Indeed the drift factors from the two arguments contribute $e^{-ik d\cdot a}$ in $\mathcal C_w$. Apply one copy of $-\Delta-k^2$ on each factor in the distributional correlation. This gives
\[
 (-\Delta-k^2)^2W
    =-2k(P_a-k)\big([Q_B,Q_B]-[Q_A,Q_B]\big).
\]
The cross correlation is supported outside the open clearance ball. The remaining autocorrelation has the symmetry $R(a)=\overline{R(-a)}$, preserved by $P_a-k=-i\partial_{d,a}-k$. Taking the stated imaginary part annihilates it. This proves the homogeneous equation for $V$. In particular $V$ is smooth inside the ball by interior elliptic regularity. Its spherical average is real and equals the ordinary imaginary part of the average of $W$. For a smooth radial solution $v(t)$ of the squared Helmholtz equation in three dimensions, $t v(t)$ is an odd solution of $(\partial_t^2+k^2)^2(t v)=0$. Hence $v$ is a linear combination of $\sin(kt)/(kt)$ and $\cos(kt)$. At zero it vanishes and the quadratic coefficient is $-kJ_B/3$ by (9)–(10), since the phase multiplier does not affect this term. This proves (11).

In fact the full tensor of second derivatives satisfies
\[
 \partial_{a_i}\partial_{a_j}V(0)
       =k\int_{\Gamma_B}(d\cdot\nu)\nu_i\nu_j |q_B|^2\,dS ,
\]
by combining opposite directions in (9). No individual sign of those entries is assumed.

For a mixed match the same squared-operator calculation still holds on the clearance ball. The second term in (8) after remodulation is an ordinary entire Helmholtz wave in $a$. Thus the right side of (11) changes to
\[
 \Im\mathcal C_w(0)\frac{\sin(kt)}{kt}
     -\frac{J_{\rm wall}}{k}
             \left(\frac{\sin(kt)}{kt}-\cos(kt)\right),
 \quad
 J_{\rm wall}=-\tfrac12\int_{\Gamma_B}(d\cdot\nu)|q_B|^2\,dS .
\]
This follows from the same collar calculation for the first term of (8) and the spherical mean of the remodulated second term. The pure momentum interpretation of $J_{\rm wall}$ need not persist. The single average may miss some corrections. The full shifted derivative tests of NHO-1 or the positive translated test of NHO-2 detect them.

The new continuation uses an equation on real **translations**. No claim about extension of the original field across either wall follows. At $|a|=\delta$ the inner–outer pressure correlation can enter. The sign on a short interval of (11) is compatible with the positive Herglotz slope (6), since it is a cross derivative and not a norm. Neither effect controls the sign of the cross correlation once it enters.

## NHO-4. The signed translation channel is exactly blind to a change of wall load

Keep fixed the compact shell $w$ but use $h_A$ in place of $h_B$ as the second load of (8), defining $W_A$ with the same remodulation and writing $W_B=W$ for the previous quantity. Then
\[
             W_A-W_B=2k[u,(P-k)u] .
\]
This follows at once from $G_k*(h_B-h_A)=w$. The right side is Hermitian in the translation variable because its Fourier transform is $2k(d\cdot\xi-k)|\widehat u(\xi)|^2$, real and integrable. It therefore disappears from $V$ at **all** translations, not just the clearance ball. This uses both real loads and remains true for the mixed experiment. On the other hand its unprojected value at zero is $-2k^2M$ by the zero shell momentum used in (4). Thus the entire strictly positive slope in (6) lies in the complementary translation channel. Comparing the two signed responses, even with all directions rather than the mean, cannot reverse the sign in (11). This identifies the obstruction to subtracting the two energy tests as if their positive slopes survived the same projection.
