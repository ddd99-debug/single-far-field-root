Run_id: 20261218T061938Z_169dbccab082. Statement: For the unit plane, the physical quantities of Lemma A.1 obey (A1)–(A3), the exact mass and symmetric principal value of Lemma A.2, and the stated two-sided variance bounds. Assume in addition the explicitly frozen strict pressure conditions of Lemma A.3 for a hypothetical one-lower-value match. If $C>0$, fix $m=F/C$ and the radius r of that lemma. For any nondegenerate closed interval $I=[u,v]\subset I_A$ one necessarily has
\[
 \frac{Y_m(v)-Y_m(u)}{k}+\frac{r^2|I|}{2}
 >
 \int_I \frac{j^2}{2j+D_t^{(2)}}\,dt
 +\frac12\left(\|e^{-2ikt}+m\|_{L^2(I)}
       -\sqrt{4\pi\Im f(1)-2\pi J/k^2}\right)_+^2 .                \tag{A4}
\]
The difference in the numerator can be replaced by the pressure upper bound in Lemma A.3. There is also the simultaneous interval comparison there for all apertures with the actual pressure data. The lower bound on the right uses J from the physical rotation polynomial. These are conditional exclusion tests, not a proof that a failure must occur.. Proof:
# Rotation about transverse axes

Use the conventions of the theorem below. Rotational invariance of U follows by exterior uniqueness. The quotient wall is a compact connected one-manifold with boundary, since it has ordinary arc charts off the axis and a smooth invariant graph of height over a transverse disk at each axis point. Such points exist by boundedness and the axis hypothesis, so the quotient is one interval. Use three-dimensional smoothness up to the wall and divide integrated currents by the common azimuthal factor $2\pi$.

# Lemma R.1. Wall flux with the material normal

## statement

For $Y=U_\rho$, $L_t=y U_\rho-\rho U_z$, with $\mathcal H=\operatorname{div}_{\partial D}\nu$,
\[
 Y=aq,\quad \partial_\nu Y=-a\mathcal H q-b\partial_\tau q,\qquad
 L_t=c_t q,\quad \partial_\nu L_t=-c_t\mathcal H q-e_t\partial_\tau q .
\]
The material-normal flux of $e^{i\varphi}L_t$ is $\Pi_D(t)$ with the above normalization.

## proof

Writing $\varphi$ for azimuth, the fields $e^{i\varphi}Y$ and $e^{i\varphi}L_t$ are $(\partial_1+i\partial_2)U$ and $[y(\partial_1+i\partial_2)-(x_1+i x_2)\partial_z]U$. Both operators commute with Helmholtz by cancellation of mixed derivatives. These angular order-one fields vanish regularly at the axis. On the wall the gradient is $q\nu$. Its Hessian entries are $\nabla^2U(\nu,\nu)=-\mathcal H q$ by the boundary decomposition of the Laplacian and zero trace, and $\nabla^2U(\tau,\nu)=\partial_\tau q$ by differentiating q. Decompose $(1,0)=a\nu-b\tau$ and $(y,-\rho)=c_t\nu-e_t\tau$. The normal derivative of the rotating coefficient is $(b,-a)$, orthogonal to $q\nu$. This proves the formulas and gives the wall flux by taking the imaginary part of $\overline{L_t}\partial_\nu L_t$ and integrating against $\rho\,dl$.

On the inner boundary of the truncated exterior the fluid normal is $-\nu$. Conservation of $\Im(\bar v\nabla v)$ for $v=e^{i\varphi}L_t$ gives equality of the sphere flux with the material-normal flux. For an axisymmetric solution smooth through the free axis and up to two nested zero walls, apply conservation in the shell with signs minus on A and plus on B. This proves equality of their polynomials without computing either or ensuring a positive leading coefficient. For a physical match take the inner total in the shell. Rellich uniqueness and unique continuation give equality with the outer total in the connected exterior of B, hence the same pressure on B by smoothness.

# Lemma R.2. The full angular flux at infinity

## statement

On recentering at $t e_z$ and dividing by $e^{ikt}$ use $f_t=e^{ikt(\mu-1)}f$. The rotation flux is
\[
 k\int_{-1}^1(1-\mu^2)|f_t'|^2\,d\mu-4\Im f_t'(1).
\]
If the incidence is changed by adding $\int_{\mathbb S^2}H(\omega_z)e^{ik\omega\cdot x}d\omega$ with smooth H, use the new scattered amplitude in $f_t$ and add
\[
 -4\pi\Im\int_{-1}^1\overline{H_t}\,\mathcal A f_t\,d\mu,
 \quad H_t=e^{ikt(\mu-1)}H,\quad \mathcal A=-\partial_\mu((1-\mu^2)\partial_\mu).
\]

## proof

Write the normalized original field as $P+v$ on the centered sphere of radius R, with $P=e^{ikR\mu}$ and v outgoing. Translation of the outgoing radial phase gives the stated $f_t$. The expansion $v=e^{ikR}R^{-1}(f_t+O(R^{-1}))$ holds with any fixed number of angular derivatives, and $\partial_R v=e^{ikR}R^{-1}(ik f_t+O(R^{-1}))$ likewise. Indeed the exterior Green representation from a fixed enclosing sphere uses the outgoing kernel and its source normal derivative. Removing $e^{ikR}/R$ leaves functions smooth in observation direction and $1/R$ down to zero, integrated against fixed data. For axial smooth functions the same control for fixed $\mu$ derivatives at the endpoints follows by even Taylor expansion in transverse radius near the poles, starting with sufficiently many angular derivatives.

Rotation gives $\partial_\theta$ in centered coordinates, in particular $-ik\rho P$ for the plane. The flux is $R^2\Im\int_{-1}^1(1-\mu^2)\overline{(P+v)_\mu}\,\partial_R(P+v)_\mu\,d\mu$. The incident square vanishes by regularity and conservation in the ball. The outgoing square tends to $k\int(1-\mu^2)|f_t'|^2$. Integrate the cross terms by parts on the finite sphere. Both endpoints vanish by the weight and smoothness. Conjugating the second term inside the imaginary part gives
\[
 R^2\Im\int_{-1}^1(\bar P\,\partial_R\mathcal A v-\partial_R\bar P\,\mathcal A v)\,d\mu .
\]
Put $g=\mathcal A f_t$. Before taking imaginary parts this equals
\[
 \int_{-1}^1 e^{ikR(1-\mu)}\{ikR(1+\mu)g(\mu)+O(1)\}\,d\mu .
\]
The remainder in braces is bounded in $C^1$, hence its oscillatory integral tends to zero. Integrating the leading term once gives $-2g(1)$ and an integral tending to zero. The south endpoint vanishes by $1+\mu$, while $g(1)=2 f_t'(1)$.

With added H the whole incident square still vanishes. The added normalized radial terms are $R^{-1}(a_+ e^{ikR}+a_-e^{-ikR})$, $a_+=2\pi H_t(\mu)/(ik)$, $a_-=-2\pi H_t(-\mu)/(ik)$. Integrate the smooth circle average of the translated density in cosine relative to the observation direction twice by parts. Endpoint values are the indicated density values with circle factor $2\pi$. The $O(R^{-2})$ remainder is valid after a radial derivative as well by applying the argument to the cosine-weighted density. The conjugated $a_-$ contribution cancels against the outgoing wave in the Wronskian. The $a_+$ term gives $\Im\int 2ik\bar a_+ g$ as asserted.

# Theorem. Physical rotation polynomial

## statement
Let D be a bounded connected open sound-soft body in three dimensions with smooth compact connected embedded one-sided boundary and connected exterior. Suppose D is rotationally invariant about the z axis and meets that axis in open material. Let $U=e^{ikz}+U^s$ be the physical Dirichlet total for any fixed $k>0$, with $U^s$ Sommerfeld outgoing and leading term $e^{ikr}f(\mu)/r$ in the original coordinates, $\mu=\cos\theta$ from the positive z axis. On the wall meridian let the material normal be $\nu=(a,b)$ in $(\rho,z)$ coordinates and use $\tau=(-b,a)$ from south to north, arclength l, $q=\partial_\nu U$, $W=\Im(\bar q\partial_\tau q)$. For every real t put $y=z-t$, $c_t=ya-\rho b$, $e_t=\rho a+yb$ and
\[
 \Pi_D(t)=-\int_{\Gamma_D}\rho W c_t e_t\,dl .
\]
Then
\[
 \Pi_D(t)=k\int_{-1}^{1}(1-\mu^2)|f'(\mu)+ikt f(\mu)|^2d\mu
 -4\Im\{f'(1)+ikt f(1)\}.                                      \tag{R1}
\]
Its leading coefficient J and vertex $t_*$ satisfy
\[
 \begin{split}
 J&=-\int\rho ab W\,dl=k^3\int_{-1}^1(1-\mu^2)|f|^2\,d\mu>0,\\
 \Pi_D'(t)&=\int\rho W j_t\,dl=2J(t-t_*),\qquad
 j_t=\rho(a^2-b^2)+2(z-t)ab,\\
 Jt_*&=2k\Re f(1)-k^2\int_{-1}^1(1-\mu^2)\Im(\bar f f')\,d\mu .
 \end{split}                                                     \tag{R2}
\]
A common axisymmetric Helmholtz solution smooth up to both nested coaxial walls and through the free axis, vanishing on both walls gives equality of their pressure polynomials by the shell identity alone. The absolute formula above uses the stipulated sole unit illumination. No assumption on the phase of q or on the shell spectrum is required for these identities.

## proof

The two lemmas give (R1). Differentiating $-c_t e_t$ gives $a e_t+b c_t=j_t$, then $-2ab$. The linear coefficient at infinity is $2k^2\int(1-\mu^2)\Im(\bar f f')-4k\Re f(1)$. Comparison of coefficients gives (R2). The scattered amplitude cannot vanish identically by Rellich uniqueness and connectedness, since the incident plane alone cannot have zero trace. Thus J is positive. Independently $e^{i\varphi}Y$ annihilates the plane and has outgoing amplitude $ik e^{i\varphi}\sqrt{1-\mu^2} f$, so its current gives exactly the same J with the material-normal sign of Lemma R.1.


# Angular variance of the physical amplitude

# Lemma A.1. A complex identity and a positive angular cost

## statement

With f as in (R1), write $w(\mu)=1-\mu^2$, $e(t)=e^{-2ikt}$. Define
\[
 \begin{split}
 Z(t)&=-ik\int_{-1}^1 f(v)e^{ikvt}dv,\quad b_0(t)=e(t)-e^{-ikt}\overline{Z(t)},\\
 B_t(\mu)&=-ik\int_{-1}^\mu\bar f(v)e^{-ikvt}dv,\quad
 M_0(t)=\int_{-1}^1\bar B_t\,\partial_\mu B_t\,d\mu+e^{-ikt}\bar B_t(1),\\
 y_t(\mu)&=e^{-ik(1-\mu)t}
 \left(1-ik\int_\mu^1\bar f(v)e^{ik(1-v)t}\,dv\right),\\
 x_t(\mu)&=e^{-ik(1+\mu)t}y_t(\mu),\quad
 m_t=\tfrac12\int_{-1}^1 x_t,\quad V_t=\int_{-1}^1|x_t-m_t|^2.
 \end{split}
\]
For real t and u we have
\[
 1+M_0(t)+\overline{M_0(u)}-b_0(t)\overline{b_0(u)}
       =ik(t-u)\int_{-1}^1 y_t\bar y_u\,d\mu.                         \tag{A1}
\]
Write $j=J/k$, $D_t^{(a)}=k^2\int_{-1}^1 w^a|f'+ikt f|^2\,d\mu$ for $a=1,2$. Then $D_t^{(1)}=k\Pi(t)+4k\Im[f'(1)+ikt f(1)]$ and
\[
 V_t=\Im(M_0'-\bar b_0 b_0')/k-|b_0'|^2/(2k^2),\quad
 0<\frac{j^2}{2j+D_t^{(1)}}\le\frac{j^2}{2j+D_t^{(2)}}\le V_t\le j/2.    \tag{A2}
\]
The upper equality requires $x_t-m_t$ linear in $\mu$. Equality in the lower bound using $D_t^{(2)}$ requires a single nonconstant Legendre degree after centering. These respective conditions suffice. Equality of the two fractions occurs precisely when $f'+ikt f=0$ everywhere.

## proof

Direct differentiation gives $\partial_\mu y_t=ikt y_t+ik\bar f$ and its values at $1,-1$ are $1,b_0(t)$, respectively. Expanding the triangle in the definition of $M_0$ gives $M_0(t)=ik\int f y_t$, since its double term is $k^2\int_{\mu<v} f(\mu)\bar f(v)e^{ik(\mu-v)t}d\mu\,dv$. Integration of the derivative of $y_t\bar y_u$ now gives (A1). Differentiating in t before setting $u=t$ gives $M_0'-\bar b_0 b_0'=ik\int |y_t|^2$. Also
\[
 x_t=e(t)-ik\int_\mu^1\bar f(v)e^{-ik(1+v)t}dv.
\]
Integrating this last formula in $\mu$ and comparing with the t derivative of $b_0$ gives $b_0'=-ik\int x_t$, proving the variance identity.

The derivative $\partial_\mu x_t=ik\bar f(\mu)e^{-ik(1+\mu)t}$ has weighted squared norm j by (R2), so j is positive. The stated formula for $D^{(1)}$ is (R1). The exact norm of the angular operator is
\[
 \|\mathcal A x_t\|_2^2=2j+\int w^2|\partial_{\mu\mu} x_t|^2=2j+D_t^{(2)} .
\]
Indeed expand $|(w x_t')'|^2$ using angular derivatives here. The mixed term is $w w'(|x_t'|^2)'$, whose boundary term vanishes, leaving $-ww''=2w$ for the first-derivative coefficient. Integration by parts gives $\langle x_t-m_t,\mathcal A x_t\rangle=j$, hence the lower bound by Cauchy–Schwarz. For the upper one, in the orthonormalized Legendre basis the constant component is removed and the remaining eigenvalues of $\mathcal A$ are $n(n+1)$, $n\ge1$. This follows directly by orthogonalizing polynomials, since the operator is symmetric on smooth functions and has that leading coefficient on $\mu^n$. Polynomials are dense on the interval. Applying Parseval to the smooth function and its angular operator gives the upper bound and both equality descriptions. Finally $w-w^2>0$ except at three points, so continuity proves the last assertion.

# Lemma A.2. Two total budgets and a first moment

## statement

One has with symmetric truncations at infinity
\[
 \int_{\mathbb R} V_t\,dt=\pi J/k^2,\qquad
 {\rm pv}\int_{\mathbb R}t V_t\,dt=-\pi\int_{-1}^1 w\Im(\bar f f')\,d\mu .
\]
In particular the ratio of first moment to mass is $t_*-2k\Re f(1)/J$. Writing $\mathscr L=(i/k)d/dt-1$, the complementary budget is
\[
 \|\mathscr L(b_0-e)\|_{L^2(\mathbb R)}^2=4\pi\Im f(1)-2\pi J/k^2 .
\]

## proof

In $x_t-m_t$ the e term cancels and the integral weight at v becomes
$g_v(\mu)=\mathbf1_{\mu\le v}-(1+v)/2$. Its inner product with $g_u$ is $K(v,u)=(1+\min(v,u))(1-\max(v,u))/2$, in particular $K(v,v)=w(v)/2$. Plancherel in t with exponential $e^{-ik(1+v)t}$ supplies $2\pi/k$, proving the mass formula. The complementary norm uses the same transform with multiplier v after applying $\mathscr L$. Thus it equals $2\pi k\int v^2|f(v)|^2\,dv$, which is the displayed expression by (R2) and the physical optical identity. The latter follows also by integrating the ordinary total current with R.2's plane-outgoing endpoint computation with no angular operator.

For the principal value write
\[
 V_t=k^2\int_{-2}^2 B(h)e^{ikht}dh,\qquad
 B(h)=\int_{-1}^{1-h}\bar f(v) f(v+h) K(v,v+h)\,dv\quad(0\le h\le2),
\]
and $B(-h)=\overline{B(h)}$. This follows by expanding the squared norm. Put $g=\Im B$ extended by zero outside the support. It is odd, smooth up to the ends of each half interval, with $g(0)=0$. On the right half $K=(1+v)(1-v-h)/2$, so $B=O((2-h)^3)$ at 2. Thus g is globally $C^1$ and piecewise smooth, with $g'(0)=\tfrac12\int w\Im(\bar f f')$. Only the odd part of V contributes on symmetric intervals after multiplication by t. That part is $ik^2\int g(h)e^{ikht}dh$, whose multiple by t equals $-k\int g'(h)e^{ikht}dh$ by parts. It is integrable, since two integrations by parts on the pieces for the transform of the continuous $g'$ give decay $O(|t|^{-2})$ (possible jumps of $g''$ are finite). Fourier inversion gives $-2\pi g'(0)$ for the symmetric integral. This avoids differentiating a discontinuous angular cutoff in a Plancherel domain. The ratio follows from (R2).

# Lemma A.3. Joint use of the two pressure arcs

## statement

Adopt the following explicit conditional inputs of the final theorem of review-extrav2/manuscript.md in research/cb3d-n2sw-20261218 at 6692e9f454c7d044f1057e4bc3767cf7c1db05ef. Use the common physical f, both nonzero strictly ordered pressure arcs with positive spans $\ell_D$ of sum less than $2\pi$, opposite orientations $\sigma_D$, midpoints $\beta_D$, the two strict free gaps and the positive oriented shell stream of a hypothetical match. Use the frozen conclusions on $I_A$
\[
 \begin{split}
 d_D&=2\Re(e^{2i\beta_D}b_0)-2\cos\ell_D\Re(1+M_0)
                +2\sigma_D s_D\Im M_0>0,\quad s_D=\sin\ell_D,\\
 H&=2\Re(F\bar b_0)-C(1+|b_0|^2)>0,\qquad
 C=\sin(\ell_A+\ell_B),\quad F=s_B e^{-2i\beta_A}+s_A e^{-2i\beta_B}.
 \end{split}
\]
For any fixed complex m set $Y_m=\Im(M_0-\bar m b_0)$. Then
\[
 Y_m'/k=V_t+\tfrac12|\mathscr L b_0+m|^2-\tfrac12|b_0-m|^2 .         \tag{A3}
\]
For $s_D\ne0$ set
\[
 p_D(b)=\frac{\cos\ell_D(1+|b|^2)-2\Re(e^{2i\beta_D} b)}{2\sigma_D s_D}
        -\Im(\bar m b).
\]
Set $p^+(t)=\min_{\sigma_D s_D<0}p_D(b_0(t))$ when that set of walls is nonempty, and $p^+(t)=Y_m(t)$ otherwise. Use $p^-(t)=\max_{\sigma_D s_D>0}p_D(b_0(t))$ or $Y_m(t)$ if empty. On any finite union I of nondegenerate disjoint closed intervals $[u_i,v_i]\subset I_A$ one necessarily has
\[
 \sum_i\frac{p^+(v_i)-p^-(u_i)}{k}+
 \frac12\|b_0-m\|_{L^2(I)}^2
 >
 \int_I \frac{j^2}{2j+D_t^{(2)}}dt+
 \frac12\left(\|e+m\|_{L^2(I)}-\sqrt{4\pi\Im f(1)-2\pi J/k^2}\right)_+^2 .      \tag{A5}
\]
Here the subscript + on a real quantity means positive part. For $C>0$ both spans are short and one may take $m=F/C$, $r=\sqrt{|F|^2-C^2}/C$. The squared norm of $b_0-m$ may then be replaced by $r^2|I|$, and $p^+,p^-$ may even be replaced by the maximum of the upper quadratic and the minimum of the lower quadratic over the closed disk of center m and radius r. Consequently in this case the endpoint estimate is independent of the local values of $M_0,b_0$.

## proof

Equation (A3) is the variance identity with the square completed. Equation (A1) gives $2\Re(1+M_0)=1+|b_0|^2$. Substitution gives $p^- \le Y_m\le p^+$, with strictness at every endpoint on at least one side because at least one wall is short. If a sine vanishes its undivided strict inequality is retained as a premise. For a long arc the sign of $\sigma_Ds_D$, not just $\sigma_D$, decides the side.

Integrating (A3), inserting the variance lower bound and using $\mathscr L e=e$ gives (A5) by the reverse triangle inequality on the entire union and Lemma A.2. The single complementary budget is charged **once**, not afresh on each interval. When $C>0$, H gives precisely $|b_0-F/C|^2<(|F|^2-C^2)/C^2$. Both endpoint bounds are then present, giving the last assertions. With $C\le0$ there is no such interior disk conclusion in this argument.

# Theorem. Physical variance and a common interval budget

## statement
For the unit plane, the physical quantities of Lemma A.1 obey (A1)–(A3), the exact mass and symmetric principal value of Lemma A.2, and the stated two-sided variance bounds. Assume in addition the explicitly frozen strict pressure conditions of Lemma A.3 for a hypothetical one-lower-value match. If $C>0$, fix $m=F/C$ and the radius r of that lemma. For any nondegenerate closed interval $I=[u,v]\subset I_A$ one necessarily has
\[
 \frac{Y_m(v)-Y_m(u)}{k}+\frac{r^2|I|}{2}
 >
 \int_I \frac{j^2}{2j+D_t^{(2)}}\,dt
 +\frac12\left(\|e^{-2ikt}+m\|_{L^2(I)}
       -\sqrt{4\pi\Im f(1)-2\pi J/k^2}\right)_+^2 .                \tag{A4}
\]
The difference in the numerator can be replaced by the pressure upper bound in Lemma A.3. There is also the simultaneous interval comparison there for all apertures with the actual pressure data. The lower bound on the right uses J from the physical rotation polynomial. These are conditional exclusion tests, not a proof that a failure must occur.

## proof

Apply A.1–A.3. For (A4) retain the actual endpoint values in the integration and use the strict disk bound on the interval of positive length. Replacing the difference by $p^+(v)-p^-(u)$ or by its disk upper bound enlarges the left side. These last replacements compare the two physical wall directions with the same f. The identities for an arbitrary angular function alone cannot exclude an obstacle pair.


Use AGENTS.md to verify the above proof for the statement.