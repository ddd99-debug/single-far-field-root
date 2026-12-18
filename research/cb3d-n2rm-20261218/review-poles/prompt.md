Run_id: 20261218T060940Z_7e51d33a3cc0. Statement: Fix any prescribed $k>0$ and unit d, and one incident plane $p=\exp(ikd\cdot x)$ with coefficient exactly one. Let A and B be nonempty bounded connected open sound-soft materials in three dimensions with connected own exteriors and compact connected smooth embedded one-sided full boundaries. Suppose $\overline A\subset B$, and A meets its axis of revolution parallel to d in open material. Use the physical Dirichlet totals with Sommerfeld outgoing scattered parts. Under equality of the complete complex far fields use the frozen implications that B is coaxial and that with exactly one strictly lower axial Dirichlet eigenvalue than $k^2$ in the shell, counted with multiplicity, $W_A,W_B$ have strict opposite signs on the open meridians.

Such a one-lower-value match is excluded under any of the geometric conditions in P2, allowing folds in those tests. In particular it is excluded for any two strictly nested coaxial profiles as in P3 satisfying (P), independently of centers and sizes. This includes $-4\le G_D''\le0$ for both squared radii, hence all nested coaxial spheroids with $R_D^2\le2h_D^2$ in terms of transverse and axial semiaxes, as well as the nonconcave examples in P3. No pressure phase-span bound is needed. The four-level exclusion uses only the common polynomial with the ordered pressure signs. The one-sided exclusions using the positive leading coefficient also use the physical flux.. Proof:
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
A common Helmholtz solution vanishing on both nested coaxial walls gives equality of their pressure polynomials by the shell identity alone. The absolute formula above uses the stipulated sole unit illumination. No assumption on the phase of q or on the shell spectrum is required for these identities.

## proof

The two lemmas give (R1). Differentiating $-c_t e_t$ gives $a e_t+b c_t=j_t$, then $-2ab$. The linear coefficient at infinity is $2k^2\int(1-\mu^2)\Im(\bar f f')-4k\Re f(1)$. Comparison of coefficients gives (R2). The scattered amplitude cannot vanish identically by Rellich uniqueness and connectedness, since the incident plane alone cannot have zero trace. Thus J is positive. Independently $e^{i\varphi}Y$ annihilates the plane and has outgoing amplitude $ik e^{i\varphi}\sqrt{1-\mu^2} f$, so its current gives exactly the same J with the material-normal sign of Lemma R.1.

# Lemma P1. Signs of the rotational polynomial at axial levels

## statement
Use the single incidence, meridian, $W_D$ and polynomial of (R1) and (R2). On a wall D and at any real level t write
\[
 C_t=-c_t e_t,\qquad
 c_t=(z-t)a-\rho b,\qquad e_t=\rho a+(z-t)b.
\]
Use $S_D$ for the set of real t with $C_t\le0$ along the whole meridian and $C_t<0$ on an open subarc, and $N_D$ for the analogous set with $C_t\ge0$ and a strict positive subarc. Write $T_D$ for the same nonnegative test with $j_t$ replacing $C_t$. Here $S_D$ denotes a set of real numbers, unrelated to a stream function.

If $W_D$ has a strict sign $\sigma_D$ on the open meridian, then
\[
 \sigma_D\Pi_D(s)<0\ (s\in S_D),\qquad
 \sigma_D\Pi_D(n)>0\ (n\in N_D),\qquad
 \sigma_D\Pi_D'(t)>0\ (t\in T_D).
\]
For $s\in S_D$, $n\in N_D$ with $s<n$ one has $(s+n)/2\in T_D$. In particular a physical wall admitting these two levels and pressure order must have a rotation polynomial with two distinct real roots.

## proof
The signs follow by integration against $\rho |W_D|\,dl$, positive on every open subarc. For the geometric meaning let $r_t^2=\rho^2+(z-t)^2$. Differentiation along the southern-to-northern tangent and the material normal gives
\[
 c_t=\tfrac12\partial_\tau r_t^2,\qquad e_t=\tfrac12\partial_\nu r_t^2.
\]
No parametrization by height has been used. Pointwise $C_t$ is quadratic in t with derivative $j_t$, giving $C_n-C_s=(n-s)j_{(n+s)/2}$ and the asserted midpoint membership. Finally $\Pi_D$ has positive leading coefficient by (R2) and takes both strict signs, proving the root assertion.

# Lemma P2. Alternating values and one-sided tests

## statement
Suppose two walls have a common polynomial and their $W_A,W_B$ have strict opposite signs. Each of the following is impossible.

1. There exist $s_D\in S_D$, $n_D\in N_D$ with
   $s_B<s_A<n_A<n_B$.
2. There exist $t_A\in T_A$, $t_B\in T_B$ with $t_B<t_A$ and levels $n_A\in N_A$, $n_B\in N_B$ with $t_A\le n_A<n_B$.
3. There exist $t_A\in T_A$, $t_B\in T_B$ with $t_A<t_B$ and levels $s_A\in S_A$, $s_B\in S_B$ with $s_B<s_A\le t_A$.

The first exclusion only needs a common polynomial of degree at most two. The other two here use (R2). When $T_A$ and $T_B$ intersect, their strict derivative signs already contradict one another.

## proof
For item 1 the successive values
$\Pi(s_B),\Pi(s_A),\Pi(n_A),\Pi(n_B)$ have signs
$\sigma_A,-\sigma_A,\sigma_A,-\sigma_A$. Thus the nonzero polynomial has three distinct roots. Only the shell equality and pressure ordering entered this argument.

For item 2 the strictly increasing derivative $\Pi'$ and its opposite signs at the two t values force $\sigma_A=+1$ and $\sigma_B=-1$. The polynomial is strictly increasing from $t_A$ onwards. But $\Pi(n_A)>0>\Pi(n_B)$ by P1. In item 3 the signs instead give $\sigma_A=-1$ and $\sigma_B=+1$, with strictly negative derivative up to $t_A$. This contradicts $\Pi(s_B)<0<\Pi(s_A)$. These one-sided applications use the physical positivity of J. All levels in the lemma may be chosen without assuming they are in the open material or on the axis portion of the boundary.

# Lemma P3. First-order profile conditions and examples of varying curvature

## statement
Suppose one smooth wall bounds the open material
\[
 s<z<n,\qquad 0\le \rho^2<G(z),
\]
where $G$ is smooth on $[s,n]$, positive inside, zero at the ends and $G'(s)>0>G'(n)$. The notation means that all points with $z$ in the interval and transverse squared distance less than $G(z)$ belong to the open body. If
\[
 \max\{-2(z-s),-2G(z)/(n-z)\}\ \le\ G'(z)\ \le\
 \min\{2(n-z),2G(z)/(z-s)\},\qquad s<z<n,                         \tag{P}
\]
then $s\in S_D$ and $n\in N_D$. A sufficient second-order condition is $-4\le G''\le0$ throughout. Condition (P) also admits smooth nonconcave profiles with arbitrarily many changes of curvature and no common bound on the second derivative.

## proof
On the open arc put $Q=\sqrt{4\rho^2+G'^2}$. The normal is $(2\rho,-G')/Q$, so
\[
 c_t=\rho[2(z-t)+G']/Q,\qquad e_t=[2G-(z-t)G']/Q.
\]
The four bounds in (P) state exactly $c_s\ge0$, $e_n\ge0$, $c_n\le0$, $e_s\ge0$. At an interior maximum of G all four signs are strict, and continuity gives strictness on an open arc. The products extend to the poles by the smooth wall formulas. If $-4\le G''\le0$, Taylor bounds at either endpoint $q=s,n$ give
\[
 0\le G(z)+(q-z)G'(z)\le 2(q-z)^2 .
\]
With $G(z)>0$, these bounds imply (P).

For a concrete family take
\[
 G(z)=\tfrac32 (1-z^2)+\frac{\epsilon}{m}\chi(z)\cos(mz),
 \qquad -1\le z\le1 ,
\]
with a smooth cutoff $\chi$ supported in $(-1/2,1/2)$ equal to one on $[-1/4,1/4]$, and m a positive integer. For the unperturbed profile the four bounds of (P) are strict on the open interval. Indeed its derivative is $-3z$, the two candidate lower bounds are $-2(z+1),-3(1+z)$ and the two upper bounds $2(1-z),3(1-z)$. They have uniform positive slack on the support of $\chi$. The perturbation has uniformly $O(\epsilon)$ value and first derivative there, so for all sufficiently small fixed $\epsilon>0$ positivity and (P) hold for every m. On the central interval the second derivative is $-3-\epsilon m\cos(mz)$, giving the claimed variations. The same holds for the sign changes of the meridian curvature for large m, since
$(\sqrt{G})''=(2GG''-G'^2)/(4G^{3/2})$ and $G,G'$ are bounded with G bounded away from zero there. The functions are unchanged at the pole charts. Each wall is a smooth embedded sphere of revolution, obtained from the unperturbed one by multiplying the transverse coordinates by the smooth positive factor $\sqrt{G/(\tfrac32(1-z^2))}$ extended as one near and beyond the endpoints. No nonzero quadratic polynomial can vanish on such a wall. Comparing the Fourier modes of orders one and two along the horizontal circles would reduce it to $c\rho^2+Q_2(z)$ for a polynomial of degree at most two in z, which would force either the zero polynomial or a quadratic G. The perturbation is nonzero and vanishes outside the central region.

Strictly nested examples with two such profiles result by scaling one body about zero by a factor of three, using small enough $\epsilon$ for strict inclusion by the original ellipsoid separation. The transformed function is $9G(z/3)$ and satisfies the scaled inequalities. In general strict inclusion of such bodies ensures strict nesting of their two open material axis intervals.

# Theorem. An all-span exclusion using four levels or two derivative tests and two levels

## statement
Fix any prescribed $k>0$ and unit d, and one incident plane $p=\exp(ikd\cdot x)$ with coefficient exactly one. Let A and B be nonempty bounded connected open sound-soft materials in three dimensions with connected own exteriors and compact connected smooth embedded one-sided full boundaries. Suppose $\overline A\subset B$, and A meets its axis of revolution parallel to d in open material. Use the physical Dirichlet totals with Sommerfeld outgoing scattered parts. Under equality of the complete complex far fields use the frozen implications that B is coaxial and that with exactly one strictly lower axial Dirichlet eigenvalue than $k^2$ in the shell, counted with multiplicity, $W_A,W_B$ have strict opposite signs on the open meridians.

Such a one-lower-value match is excluded under any of the geometric conditions in P2, allowing folds in those tests. In particular it is excluded for any two strictly nested coaxial profiles as in P3 satisfying (P), independently of centers and sizes. This includes $-4\le G_D''\le0$ for both squared radii, hence all nested coaxial spheroids with $R_D^2\le2h_D^2$ in terms of transverse and axial semiaxes, as well as the nonconcave examples in P3. No pressure phase-span bound is needed. The four-level exclusion uses only the common polynomial with the ordered pressure signs. The one-sided exclusions using the positive leading coefficient also use the physical flux.

## proof
The frozen implication used here is the pressure sign conclusion in research/cb3d-n2sv-20261217/review-boundary/manuscript.md at 6692e9f454c7d044f1057e4bc3767cf7c1db05ef, with the same material normals and south-to-north orientation as in (R1). The two pressure integrals yield the common degree-two polynomial by (R1) and its shell comparison, with $J>0$ by (R2). P2 now applies. For the profiles, use the actual poles for P2 item 1 by P3. For a spheroid the squared radius is $R_D^2(1-(z-m_D)^2/h_D^2)$ with second derivative $-2R_D^2/h_D^2$. This proves all the stated exclusions without asserting that arbitrary smooth nested pairs pass a geometric test.


Use AGENTS.md to verify the above proof for the statement.