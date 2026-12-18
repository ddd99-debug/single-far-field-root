Run_id: 20261218T062444Z_af87c01cb5ac. Statement: Take a hypothetical physical match with exactly one lower axial eigenvalue. Assume the precise frozen doublet, stream, pressure and strict comparison inputs in L1. Then the calibrated upper bounds (L1)–(L3) and the strict joint comparisons in L4 hold for all admissible spans, including one long wall and folds. They bound a common stream cost for any finite combination without requiring strictly positive quadratic controls on either wall. The normalization uses only J of (R2) and a real orthonormal doublet.

In particular, for $C>0$ at every $t\in I_A$ one has the strictly positive lower cost
\[
 0<\frac{k^2 v_t^2}{d_A d_B/H+(\alpha/C)|N_t|^2}
   <4I(t)\le k\Lambda\,\mathscr O(c_t^{\rm vol}).                     \tag{L5}
\]
No derivative of $b_0$ or $M_0$ and no unknown odd stream moment occur in the outer bounds in (L5). Upper bounds may also be taken from the wall moments whenever available. A violation of any required strict comparison excludes the match. A violation for all remaining geometries is not claimed.. Proof:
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


# Calibrated bounds without a positive quadratic wall function

# Lemma L1. Physical scale and integration on line segments

## statement

Assume the original physical pair as in R.1 with the fixed plane, and use the following conditional inputs at the one-lower-eigenvalue position. They are from the frozen G4 and single-vortex boundary results and the final theorem of research/cb3d-n2sw-20261218/review-extrav2/manuscript.md at 6692e9f454c7d044f1057e4bc3767cf7c1db05ef. The bodies are coaxial and meet the axis. The real and imaginary parts of the shell restriction u of the actual inner total span the complete axial real Dirichlet eigenspace of dimension two at $k^2$. In the positive-radius meridian disk M write $x=\rho$,
\[
 \nabla S=x(\Im(\bar u u_z),-\Im(\bar u u_x)),\quad s=\varepsilon S>0,\quad
 S|_{\partial M}=0,\quad \varepsilon=\pm1,\quad d\eta=x s\,dx\,dz .
\]
Use also the explicit angular and strict inequality inputs given below in L2. Let $\phi_1,\phi_2$ be any real basis orthonormal for $x\,dx\,dz$, with no azimuthal factor. Write $\Phi=\phi_1+i\phi_2$ and let $W_\Phi$ be computed on A by the material-normal formula of (R1) with $\Phi$ instead of U, using shell-side traces. Put
\[
 J_\Phi=-\int_{\Gamma_A}x ab W_\Phi\,dl,\qquad \Lambda=|J/J_\Phi|.
\]
Then $J_\Phi\ne0$. For any continuous real g on $\bar M$, put
\[
 \mathscr O_e(g)=\sup_{[P,Q]\subset M,\ Q-P\parallel e}
       \left|\int_{[P,Q]}x g\,dl\right|,
 \qquad \mathscr O(g)=\inf_{|e|=1}\mathscr O_e(g)
\]
over planar straight line segments. One has
\[
 \left|\int g\,d\eta\right|\le k\Lambda\mathscr O(g),\qquad
 Y=k^4\int d\eta\le k^5\Lambda(\sup_M x)^2/2 .                     \tag{L1}
\]
In particular for $t\in I_A$, $r^2=x^2+(z-t)^2$, $\zeta=(z-t)/r$, $l_t=\zeta/r^4$, the moment $L(t)=\int l_t\,d\eta$ lies in
\[
 [-k\Lambda\mathscr O(l_t),\,k\Lambda\mathscr O(l_t)].                \tag{L2}
\]
For any finite selection of t this interval also has a simultaneous form
\[
 \big|\sum_t a_t L(t)\big|\le k\Lambda\mathscr O(\sum_t a_t l_t)
 \quad\text{for every real coefficient vector }(a_t).                \tag{L3}
\]

## proof

Write $(\Re u,\Im u)=(\phi_1,\phi_2)M_0^*$ with a real invertible matrix (the asterisk here is just a label). Both the pressure Wronskian and the meridian current alternate in the two real components. Hence (R2) gives $J=\det(M_0^*)J_\Phi>0$, so $\Lambda=|\det(M_0^*)|$. In particular
\[
 \int_M|\nabla s|
 \le\Lambda\int_M x(|\phi_1||\nabla\phi_2|+|\phi_2||\nabla\phi_1|)
 \le 2k\Lambda .
\]
The last step uses the three-dimensional Dirichlet eigenfunction energy and the stated weighted normalization.

Fix a direction e and integrate on lines parallel to it. On each component interval of the line inside M take a primitive of $xg$ and subtract the midpoint of its range. Its sup norm is at most $\mathscr O_e(g)/2$ by the segment definition. Since s vanishes at both endpoints of **each** interval, integration by parts bounds the absolute integral of $xgs$ on that component by $\mathscr O_e(g)/2$ times the integral of $|\partial_e s|$. Smoothness up to the walls and regular axis give continuous traces and bounded derivatives, so one may first take interior endpoints and pass to the limit. Sum over the at most countably many components and use Fubini. This gives the first estimate for every direction and then the infimum. Horizontal segments for $g=1$ have integral at most $(\sup_M x)^2/2$. All the other assertions follow by the same estimate for continuous kernels, the sources being off the closed shell.

# Lemma L2. Strict derivative input and an angular lower bound

## statement

Take the following **additional premises** from the final comparison of the indicated frozen manuscript. Physical wall phases are strictly monotone with signs $\sigma_A=\varepsilon$, $\sigma_B=-\varepsilon$, positive spans $\ell_D$ of sum less than $2\pi$ and midpoints $\beta_D$. Put
\[
 s_D=\sin\ell_D,\quad c_D=\cos\ell_D,\quad \alpha_D=e^{2i\beta_D},
 \quad \alpha=s_A s_B,\quad F=s_B\bar\alpha_A+s_A\bar\alpha_B,
 \quad C=\sin(\ell_A+\ell_B),\quad
 D_*=2(\cos(2\beta_A-2\beta_B)-\cos(\ell_A+\ell_B))>0 .
\]
Write
\[
 \begin{split}
 b=b_0(t)&=e^{-2ikt}-ik\int_{-1}^1\bar f(v)e^{-ik(1+v)t}dv,\\
 y_t(\mu)&=e^{-ik(1-\mu)t}
   \left[1-ik\int_\mu^1\bar f(v)e^{ik(1-v)t}dv\right],\\
 M_0(t)&=ik\int_{-1}^1 f y_t,\qquad
 H=2\Re(F\bar b)-C(1+|b|^2)>0,\\
 d_D&=2\Re(\alpha_D b)-c_D(1+|b|^2)+2\sigma_D s_D\Im M_0>0.
 \end{split}
\]
Here b is the moment, not the wall normal component. For $t\in I_A$ let
\[
 c_t^{\rm vol}=4[r^{-6}+k^2(1+\zeta)(1-4\zeta)r^{-4}],\quad
 4I=\int c_t^{\rm vol}\,d\eta,\qquad
 B=6ik(F-Cb)/D_*,\qquad p_0=b_0'(t).
\]
The strict comparison assumed is
\[
 4I>\frac{36k^2 C}{D_*}L^2+\frac{D_*}{H}|p_0+BL|^2
       +\frac{d_A d_B}{4H}\left|(\log(d_A/d_B))'\right|^2 .
\]
Define
\[
 N_t=-i\bar b+\frac{\varepsilon}{H}
 [d_B(\alpha_A-c_A\bar b)-d_A(\alpha_B-c_B\bar b)],\quad
 j=J/k,\qquad v_t=\frac{j^2}{2j+k^2\int_{-1}^1 (1-\mu^2)^2|f'+ikt f|^2d\mu}.
\]
The last term in the strict comparison equals
\[
 \frac{H}{d_A d_B}\left(kV_t+\frac{|p_0|^2}{2k}+\Re(N_t p_0)\right)^2
\]
for a real $V_t\ge v_t>0$.

## proof

Expanding $M_0$ gives $ik\int f(\mu)e^{-ik(1-\mu)t}d\mu$ plus the integral of $k^2 f(\mu)\bar f(v)e^{ik(\mu-v)t}$ on $\mu<v$. These are the endpoint and ordered terms of the frozen primitive definition. In detail, its primitive is $-ik\int_{-1}^\mu\bar f(v)e^{-ikvt}dv$. Also $y_t(1)=1$, $y_t(-1)=b$, $\partial_\mu y_t=ikt y_t+ik\bar f$. Differentiate $y_t\bar y_u$ in $\mu$ and integrate to obtain
\[
 1+M_0(t)+\overline{M_0(u)}-b_0(t)\overline{b_0(u)}
   =ik(t-u)\int_{-1}^1 y_t\bar y_u.
\]
On the diagonal $2\Re(1+M_0)=1+|b|^2$, explaining the above form of $d_D$. Taking a t derivative before setting $u=t$ gives
$\Im M_0'=\Im(\bar b p_0)+k\int|y_t|^2$.
Put $X=e^{-ik(1+\mu)t}y_t(\mu)$. Integration of its defining formula gives $p_0=-ik\int X$, so for $V_t=\int|X-\frac12\int X|^2$ we have
$\Im M_0'=\Im(\bar b p_0)+k V_t+|p_0|^2/(2k)$.
The weighted energy of X is j by $X_\mu=ik\bar f(\mu)e^{-ik(1+\mu)t}$ and (R2). Expanding the square of $\mathcal A X$ and integrating its cross term $w w'(|X_\mu|^2)'$ by parts for $w=1-\mu^2$ gives $\|\mathcal A X\|^2=2j+\int w^2|X_{\mu\mu}|^2$. Pairing with the mean-subtracted X gives j by parts, hence Cauchy–Schwarz gives $V_t\ge v_t$ exactly. Finally differentiate $d_D/2$, giving $\Re((\alpha_D-c_D\bar b)p_0)+\sigma_D s_D\Im M_0'$. Use $s_A d_B+s_B d_A=H$ by addition. Substitution proves the claimed square with the indicated orientation.

# Lemma L3. Elimination of both differentiated moments

## statement

Set $a=D_*/H$, $q=H/(d_A d_B)$ in this lemma. For every $\xi\ge0$ the strict lower bound on $4I$ in L2 may be weakened to the following quadratic in the real variable L,
\[
 G_{t,\xi}(L)=\frac{36k^2 C}{D_*}L^2+a|BL|^2+2\xi k v_t-\xi^2/q
      -\frac{|a\bar B L+\xi N_t|^2}{a+\xi/k}.
\]
When $C>0$ there is also the L-independent lower bound on the left of (L5).

## proof

For any real X, $qX^2\ge2\xi X-\xi^2/q$. Use this in L2 with the nonnegative multiplier to replace V by its lower bound. Collecting the remaining $p_0$ terms gives
\[
 (a+\xi/k)|p_0|^2+2\Re[(a\bar B L+\xi N_t)p_0] .
\]
Taking the minimum over the entire complex plane gives the formula. For $C>0$ both spans are short. In the first two terms of the original strict comparison one can instead first minimize over L. Since
$|F-Cb|^2=\alpha D_*-CH$
by expansion, the coefficient of $L^2$ is $36k^2\alpha/H$. The residual after completing the square is bounded below by
\[
 \left(a-\frac{a^2|B|^2}{36k^2\alpha/H}\right)|p_0|^2
 = (C/\alpha)|p_0|^2 .
\]
Repeat the nonnegative multiplier estimate and minimize over $p_0$, giving
$4I>2\xi k v_t-\xi^2/q-\xi^2|N_t|^2/(C/\alpha+\xi/k)$.
Enlarging the subtracted term by dropping $\xi/k$ in its denominator, then maximizing the resulting quadratic over $\xi\ge0$, proves the lower bound in (L5).

# Lemma L4. A common upper comparison

## statement

On each of a finite nonempty list of common sources let $u_t+m_t L$ be any affine minorant of $G_{t,\xi_t}$ on (L2), with $\xi_t\ge0$. For a convex quadratic one may use any tangent. For a concave quadratic one may use its secant between the endpoints of (L2), using the value if they coincide. For arbitrary nonnegative weights $\gamma_t$ not all zero, put
\[
 g=\sum_t\gamma_t(c_t^{\rm vol}-m_t l_t).
\]
Necessarily
\[
 \sum_t\gamma_t u_t<\int g\,d\eta
 \le k\Lambda\mathscr O(g).                                          \tag{L4}
\]
One may also use the original $T_t$ of the strict comparison, namely its first two terms evaluated at the actual $p_0$ with variable L, plus its last term independent of L, instead of $G_{t,\xi_t}$. One may take the L-independent lower bound in (L5) when applicable. If a wall certificate (M1)–(M2) is available with $h_D[P_D+P]\ge0$ on both walls and $-V[P]\ge g$ throughout the closed shell, the upper bound may be reduced to the smaller of itself and $\sum_D\sigma_D[P_D]\cdot(-2J,\Pi'(0),-2\Pi(0))$, where $P_D$ have degree at most two. This last assertion takes (M1)–(M2) as additional premises with the conventions below.

## proof

The scalar comparisons hold for the same $\eta$ at every t. Integrate the linear kernels defining each L and sum. L1 applies to the **sum**, so cancellation can take place before taking the oscillation. There is no sign restriction on g. The quadratic choice follows directly from convexity or concavity on a proven interval. In particular for a long wall the coefficient in the original T is negative, and L2 is available without assuming a coercive quadratic on that wall.

For the optional certificate let $w=z+ix$, $h_D[P]=\Im((a_D+ib_D)^2P(w))/x$ in terms of the material normal components, and
$V[P]=((4k^2+x^{-2})(\Im P)_{xx}-3x^{-3}(\Im P)_x+3x^{-4}\Im P)/(2x)$ with continuous axis values. The additional premises here are exactly
$\int V[P]d\eta=\sum_D\int h_D[P]d\lambda_D$ for the chosen common holomorphic test on a neighborhood of the closed shell and mirror with real symmetry, and
$\int h_D[P_D]d\lambda_D=\sigma_D[P_D]\cdot(-2J,\Pi'(0),-2\Pi(0))$
for $d\lambda_D=x^2|W_D|dl$ and coefficients in ascending powers. Thus $\int g\,d\eta\le-\sum_D\int h_D[P]d\lambda_D\le\sum_D\int h_D[P_D]d\lambda_D$, proving the stated additional option.

# Theorem. A calibrated joint physical cost on arbitrary shell meridians

## statement
Take a hypothetical physical match with exactly one lower axial eigenvalue. Assume the precise frozen doublet, stream, pressure and strict comparison inputs in L1. Then the calibrated upper bounds (L1)–(L3) and the strict joint comparisons in L4 hold for all admissible spans, including one long wall and folds. They bound a common stream cost for any finite combination without requiring strictly positive quadratic controls on either wall. The normalization uses only J of (R2) and a real orthonormal doublet.

In particular, for $C>0$ at every $t\in I_A$ one has the strictly positive lower cost
\[
 0<\frac{k^2 v_t^2}{d_A d_B/H+(\alpha/C)|N_t|^2}
   <4I(t)\le k\Lambda\,\mathscr O(c_t^{\rm vol}).                     \tag{L5}
\]
No derivative of $b_0$ or $M_0$ and no unknown odd stream moment occur in the outer bounds in (L5). Upper bounds may also be taken from the wall moments whenever available. A violation of any required strict comparison excludes the match. A violation for all remaining geometries is not claimed.

## proof

Apply L1–L4. The last upper inequality of (L5) uses L1 with $g=c_t^{\rm vol}$. On arbitrary folds the segment definition uses the separate connected intervals, not the convex hull of a slice. Positivity of J and availability of the angular cost require the actual physical normalization. In particular the use of the determinant in L1 does not assign a far field to an arbitrary spectral doublet.


Use AGENTS.md to verify the above proof for the statement.