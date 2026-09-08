# Scope and elementary spherical prerequisites

This complete scoped argument establishes a physical failure of an entire-angular regularity inference and an exact quadratic phase cancellation. It proves no nonlinear two-obstacle family or terminal alternative. It is independent of the interval-certified parameter crossing: its spherical prerequisites are supplied here directly.

# definition def:outgoing-spherical-functions

## statement

At wavenumber1 define

\[
 h_\ell(r)=(-i)^{\ell+1}\frac{e^{ir}}r
 \sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!2^m}\frac{i^m}{r^m}.
\tag{P1}
\]

Direct differentiation verifies $h_\ell''+2h_\ell'/r+(1-\ell(\ell+1)/r^2)h_\ell=0$ and $h_\ell(r)\sim(-i)^{\ell+1}e^{ir}/r$ at positive infinity. These are the outgoing spherical radial functions. Write $P_\ell$ for the Legendre polynomials, orthogonal for $d\mu/2$ with squared norm $1/(2\ell+1)$ and satisfying $|P_\ell|\leq1$ on[-1,1]. Their three-term recurrence is $(\ell+1)P_{\ell+1}=(2\ell+1)\mu P_\ell-\ell P_{\ell-1}$.

# lemma lem:normalized-hankel-estimates

## statement

For every positive r, $h_\ell(r)\ne0$. Put $d_\ell=(2\ell-1)!!$, with $d_0=1$. There are entire functions z_l such that

\[
 h_\ell(r)=-i d_\ell r^{-\ell-1}z_\ell(r),\qquad
 z_\ell(r)\longrightarrow1
\tag{P2}
\]

uniformly on every complex compact set, with convergence also of each fixed derivative. Consequently for fixed r>0

\[
 \operatorname{Re}\frac{h_\ell'(r)}{h_\ell(r)}
 =-\frac{\ell+1}{r}+o(1),\qquad
 \operatorname{Im}\frac{h_\ell'(r)}{h_\ell(r)}
 =\frac1{r^2|h_\ell(r)|^2}>0.
\tag{P3}
\]

For any fixed a>0, all sufficiently large l and all real r>=a satisfy

\[
 r\left|\frac{h_\ell(r)}{h_\ell(a)}\right|\leq2ae^a,
 \quad
 r\left|(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
 \leq\frac{2ae^a(\ell+1)}r.
\tag{P4}
\]

## proof

Reverse the finite sum in(P1), putting j=l-m. Elementary cancellation gives

\[
 z_\ell(r)=e^{ir}\sum_{j=0}^{\ell}\alpha_{\ell j}\frac{(-ir)^j}{j!},
 \qquad
 \alpha_{\ell j}=\prod_{s=0}^{j-1}\frac{2(\ell-s)}{2\ell-s}.
\]

Every alpha lies in[0,1], and for each fixed j it tends to1 as l tends to infinity. On a complex disk, the absolute exponential series dominates uniformly. Splitting off a finite initial segment and then its uniformly small tail proves convergence to $e^{ir}e^{-ir}=1$. Cauchy estimates on a slightly larger disk give convergence of derivatives. Logarithmic differentiation proves the real-part asymptotic in(P3).

The radial ODE with real coefficients shows that $r^2\operatorname{Im}(\overline h_\ell h_\ell')$ is constant for real r>0. Its outgoing asymptotic makes the constant1. A zero of h_l would contradict this flux identity. Division gives the imaginary-part formula(P3). That formula and(P2) also show that the imaginary multipliers decay faster than every inverse polynomial in l.

For large l, (P2) gives $|h_\ell(a)|\geq(d_\ell/2)a^{-\ell-1}$. The positive absolute coefficients in(P1) imply, for r>=a,

\[
 r|h_\ell(r)|\leq\sum_{m=0}^\ell
 \frac{(\ell+m)!}{m!(\ell-m)!2^m}a^{-m}
 =d_\ell a^{-\ell}\sum_{j=0}^\ell\alpha_{\ell j}\frac{a^j}{j!}
 \leq d_\ell a^{-\ell}e^a.
\]

Applying $\partial_r-i$ to a summand removes the exponential derivative and contributes the factor -(m+1)/r. Bounding it by (l+1)/r gives the second estimate after division by the same denominator. Finitely many smaller l have their usual outgoing asymptotics and need no uniform-in-l bound.

# lemma lem:entire-angular-outgoing-extension

## statement

An entire function of mu has Legendre coefficients decreasing faster than every exponential in l; conversely such coefficients define an entire function. If $f(\mu)=\sum f_\ell P_\ell(\mu)$ is entire, then

\[
 E_a f(r,\mu)=\sum_{\ell\geq0}f_\ell\frac{h_\ell(r)}{h_\ell(a)}P_\ell(\mu)
\tag{P5}
\]

is a smooth Helmholtz field for every r>0, is outgoing at infinity, and has entire angular dependence at every positive radius, with the same property for fixed radial derivatives. It is the unique outgoing field with trace f on r=a. It is holomorphic in independent variables (r,mu) on $(\mathbb C\setminus\{0\})\times\mathbb C$.

## proof

For an entire f, truncate its Taylor series to degree l-1. Cauchy's coefficient estimate on any disk of radius A>1 bounds the error on[-1,1] by a constant times A^(-l). Orthogonality removes the polynomial from its degree-l Legendre coefficient, leaving at most the factor2l+1 times that bound. Since A is arbitrary, the decay is faster than every exponential. Conversely the three-term recurrence bounds P_l by C_K^l on any complex compact set K, so such a coefficient series converges locally uniformly and is entire.

On every complex compact radial set bounded away from zero, (P1)--(P2) show that the quotient in(P5) grows at most exponentially in l, uniformly on that set. The denominator estimate is at the fixed positive radius a; the numerator bound follows from the uniform boundedness of z_l on the compact set and its positive minimum radial modulus. The same property holds for fixed radial derivatives by Cauchy's estimate on a slightly larger compact neighborhood. Faster-than-exponential decay of f_l, together with the Legendre bound, therefore gives locally uniform holomorphic convergence in both variables and smooth convergence after restriction to real punctured space. Each summand solves Helmholtz.

The estimates(P4), absolute summability of polynomially weighted coefficients and the corresponding polynomial angular derivative bounds justify the Sommerfeld limit uniformly on the real sphere. Small finitely many degrees cause no issue. The trace is f. Uniqueness follows by projecting an outgoing solution onto spherical harmonics: each radial coefficient is a multiple of h_l, and the nonzero value h_l(a) determines that multiple. The same argument applies to nonaxisymmetric outgoing differences, since all harmonics of degree l have the same radial equation.


# A physical test of the entire-angular nonlinear restriction

This example uses actual sound-soft scattering by translated balls for the original coefficient-one plane. It is a counterexample to an intermediate regularity inference, not a pair with identical far fields.

# proposition prop:entire-coefficient-jets-can-leave-entire-space

## statement

At wavenumber1 choose the seed radius $0<a<1$ and let $w_0$ be the physical scattered field of the ball centered at0 for $p(x)=e^{ix\cdot d}$. For real t let $D_t$ be the same ball translated to center td. Its physical scattered field is

\[
 w_t(x)=e^{it}w_0(x-td).
\tag{50}
\]

Fix a centered observation sphere of radius $R>2a$. For sufficiently small real t, the trace $f_t(\mu)=w_t(R\omega)$ is real analytic in $\mu=\omega\cdot d$ and depends analytically on t with values in each $C^m(S^2)$. Every Taylor coefficient at t0 is entire in the complex variable mu, and its outgoing field coefficient is smooth at every positive centered radius. Nevertheless, for every nonzero such t, the exact trace f_t is not entire in mu.

Thus a genuine analytic-parameter physical obstacle family may have entire angular coefficients at every formal order while its exact field instantly leaves that entire-angular space. An exact deformation sought after C9 must not be required to remain in that space without an independent justification.

## proof

Set f(mu)=-exp(i a mu) and define w_0=E_a f by the preceding outgoing-extension lemma. Its total field exp(i x dot d)+w_0 vanishes on the sphere r=a, so exterior Dirichlet uniqueness makes it the physical scattered field for the ball. The lemma gives its continuation to every positive radius with entire angular dependence and fixed radial derivatives.

This continuation has a nonremovable singularity at0. Its degree-zero inner trace coefficient is $-\sin(a)/a$, the average of $-e^{ia\mu}$. Since $0<a<1$, this is nonzero; multiplying it by $h_0(r)/h_0(a)$ produces a nonzero $1/r$ pole. If w_0 extended smoothly across0 then its spherical average would remain bounded, contrary to that coefficient. No claim that its whole singularity has finite order is needed.

Translation covariance proves(50): the translated total field $e^{it}[p(x-td)+w_0(x-td)]$ has incident part exactly p(x), has zero trace on the translated ball, and is outgoing after subtraction of p. Exterior Dirichlet uniqueness identifies it with the physical solution. Its continuation is smooth on all of $\mathbb R^3\setminus\{td\}$ and has a nonremovable singularity at td.

Differentiating(50) at zero gives $(i-\partial_d)^n w_0$ for derivative order n. In centered axisymmetric coordinates,

\[
 \partial_d=\mu\partial_r+\frac{1-\mu^2}{r}\partial_\mu.
\]

This operation preserves entire angular dependence at every fixed positive radius and smoothness on every compact punctured annulus. The derivative fields are outgoing as well, either by differentiating the translated far-field expansion or the uniform outgoing estimates. Hence every formal Taylor coefficient has all the stated entire-angular properties.

Analytic parameter dependence on the real observation sphere can be checked directly from the same convergent expansion. For complex t with |t|<R, the translated squared radius is $R^2-2R\mu t+t^2$; for real mu in[-1,1] its zeros in t have modulus R. On a smaller disk it has a holomorphic square root bounded away from zero, and the translated angular coordinate $(R\mu-t)/(R^2-2R\mu t+t^2)^{1/2}$ stays in a complex compact set. The faster-than-exponential coefficients therefore give uniform holomorphic dependence on t, also after any fixed number of real angular derivatives. On a still smaller real interval the observation sphere is outside every translated ball. This proves the claimed analyticity into each C^m space and the ordinary real analyticity of each trace.

Suppose for a nonzero real t that f_t were entire. The outgoing-extension lemma, now on the centered sphere R, would produce an outgoing Helmholtz field E_R f_t smooth at every x!=0. It agrees with w_t outside that sphere by uniqueness of the outgoing spherical Dirichlet problem. Both fields solve Helmholtz on the connected set $\mathbb R^3\setminus\{0,td\}$, so analytic unique continuation makes them agree there. Since td!=0, E_R f_t is smooth in a neighborhood of td and would make the singularity of w_t at td removable. This contradicts its established nonremovability. Therefore f_t is not entire.

For general fixed k the exact translation formula is $w_t(x)=e^{ikt}w_0(x-td)$ when the physical translation is td; equivalently scale the normalized construction by y=kx. The incident amplitude remains exactly one. The actual far-field law is $A_t(\omega)=e^{ikt(1-\omega\cdot d)}A_0(\omega)$, so these translated balls are not offered as an equal-data pair.



# Exact removal of the leading radial derivative from the quadratic phase source

This is a fresh author-derived calculation for the physical spherical linearization. It uses the full outgoing Dirichlet-to-Neumann operator, not a truncated symbolic model. The calculation improves the second-order source after a real change of the second displacement variable. It is not an all-order estimate or an existence theorem.

# lemma lem:spherical-phase-commutator

## statement

Fix r>0 and let T_r be the exact outgoing Dirichlet-to-Neumann operator on that sphere, diagonal with entries $\tau_\ell=h_\ell'(r)/h_\ell(r)$. Let g be a fixed complex polynomial in $\mu=\omega\cdot d$, nonzero on the real sphere. For real axisymmetric h, the real operator

\[
 C_g h=\operatorname{Im}\left(\frac{T_r(gh)}g\right)
\tag{51}
\]

extends boundedly from real $L^2(S^2)$ to itself. In particular its leading order-one radial derivative cancels exactly. It obeys corresponding fixed Sobolev bounds, with no positive derivative loss.

## proof

Write $T_r=T_r^{\rm R}+iT_r^{\rm I}$, with real diagonal entries. The normalized-Hankel lemma above gives

\[
 \operatorname{Re}\tau_\ell=-(\ell+1)/r+o(1),
 \qquad \operatorname{Im}\tau_\ell=1/(r^2|h_\ell(r)|^2).
\]

The latter coefficients decrease faster than any inverse polynomial, so $T_r^{\rm I}$ is smoothing. Since h is real, $T_r^{\rm R}h$ is real. Commuting multiplication by g gives the exact identity

\[
 |g|^2 C_g h
 =\operatorname{Im}\{\overline g[T_r^{\rm R},M_g]h\}
  +\operatorname{Re}\{\overline g T_r^{\rm I}(gh)\}.
\tag{52}
\]

If g has degree m, multiplication by g has bandwidth m in the Legendre basis. The commutator entry with row l and column j is $(\operatorname{Re}\tau_l-\operatorname{Re}\tau_j)(M_g)_{lj}$ and vanishes for |l-j|>m. Within those bands the eigenvalue difference is uniformly bounded, by the displayed asymptotic and finitely many low values. Matrix entries of $M_g$ are uniformly bounded by its L2 operator norm. Finite bandwidth therefore makes the commutator bounded on L2, by the row and column sum bound. The same argument with weights $(1+l)^s$, whose ratios are bounded on the fixed bands, gives every fixed Sobolev bound. The smoothing term has these bounds as well. Finally multiplication by the smooth real-sphere functions $\overline g$ and $|g|^{-2}$ is bounded on all fixed Sobolev spaces. This proves(51)--(52).

# proposition prop:quadratic-good-displacement

## statement

Let U_0 be a smooth complex Helmholtz field vanishing on a sphere of radius $r_j$, and assume that its radial derivative $g_j=\partial_r U_0|_{r_j}$ is a polynomial in mu nonzero on the real sphere. Let a first total perturbation $V_1=p+w_1$ satisfy the real displacement condition $V_1|_{r_j}=-g_j h_j$, with w_1 outgoing. Write

\[
 Q_j p=\partial_r p|_{r_j}-T_{r_j}(p|_{r_j}),\qquad
 B_j h=\operatorname{Re}\left(\frac{T_{r_j}(g_jh)}{g_j}\right),
\]
\[
 \widetilde H_j=H_j-2h_j B_jh_j-2h_j^2/r_j.
\tag{53}
\]

Then the exact second-order trace equation

\[
 V_2|_{r_j}+g_jH_j+2h_j\partial_rV_1|_{r_j}
              -2g_jh_j^2/r_j=0
\]

is equivalent to

\[
 V_2|_{r_j}+g_j\widetilde H_j
       +2h_j Q_jp-2i g_jh_j C_{g_j}h_j=0.
\tag{54}
\]

The last two source terms contain no positive derivative loss in h_j in the standard product estimate with one L-infinity factor and one L2 factor; on a fixed Sobolev algebra they are bounded quadratic expressions and a bounded linear expression. The transformed second displacement is real. Both transformed boundary equations still have the same linearized two-sphere operator after elimination of the outgoing second field.

## proof

The outgoing part obeys $\partial_r w_1=T_{r_j}w_1$ at either sphere. Since $w_1=-g_jh_j-p$ there,

\[
 \partial_rV_1=Q_jp-T_{r_j}(g_jh_j).
\]

On a zero sphere, the tangential Laplacian of U_0 vanishes and the Helmholtz equation gives partial_r^2 U_0=-2g_j/r_j; this justifies the original second-order trace formula by twice differentiating a radial graph. Substitute the displayed normal derivative into that second-order equation and decompose $T_{r_j}(g_jh_j)/g_j=B_jh_j+iC_{g_j}h_j$. The real multiple of g_j is absorbed exactly by(53), leaving(54). All changes are real changes of H_j, hence reversible for a fixed first displacement. By hypothesis g_j is a complex polynomial nonzero on the real sphere, so the preceding lemma applies. For example

\[
 \|h_j C_{g_j}h_j\|_2\leq\|h_j\|_\infty\|C_{g_j}h_j\|_2
 \leq C\|h_j\|_\infty\|h_j\|_2.
\]

The fixed function Q_jp is smooth. On a Sobolev space $H^s(S^2)$ with s>1, multiplication is bounded, and the order-zero estimate gives the stated algebra bound. The same linear trace eliminations apply to the transformed real displacements, since only the inhomogeneous source has changed.

For the homotopy used in C9, $V_1$ also includes a multiple of the seed and possible seed-parameter derivatives. Those finite-mode Helmholtz terms simply contribute their corresponding known $Q_j$ mismatch when one splits $V_1$ into its regular incident part and outgoing part. Formula(54) applies verbatim with p replaced by that exact first incident perturbation. No incident term is silently discarded.


# theorem thm:physical-angular-class-and-quadratic-phase-structure

## statement

Fix the original k>0 and d in S^2. The following two scoped results hold, with normalized wavenumber1 formulas and their exact dilation to the original k supplied in the proof.

(1) A physical coefficient-one plane-scattering family of balls translated along d has scattered traces on a fixed enclosing centered sphere that depend analytically on the translation parameter in every C^m norm. Every Taylor coefficient at zero is entire in centered angular mu and extends as an outgoing coefficient field to every positive centered radius. For every nonzero sufficiently small translation, the exact angular trace is not entire. The balls remain admissible. They are not asserted to have equal far fields.

(2) For the exact outgoing spherical Dirichlet-to-Neumann map T_r and any complex polynomial g(mu) nonzero on the real sphere, C_g h=Im(T_r(g h)/g), initially for real smooth axisymmetric h, extends boundedly on real L2 and each fixed Sobolev space with no positive derivative loss. If a Helmholtz seed vanishes on that sphere with radial derivative g and a first total perturbation q+w (q regular, w outgoing) has trace -g h, then the real second-displacement change Htilde=H-2h Re(T_r(g h)/g)-2h²/r transforms its second-order boundary equation exactly into V2+g Htilde+2h Q_r q-2i g h C_g h=0, where Q_r q=partial_r q-T_r q. Its displayed phase source has the stated order-zero product bounds. The same formula applies at each of two seed spheres and leaves their linearized elimination unchanged.

The real change of H contains an order-one operator; no integrated coordinate transformation, nonlinear inverse, exact nonzero-parameter pair, pure-plane continuation, or terminal A/B is claimed.

## proof

The translated-ball proposition proves(1), including incident amplitude one, radiation, analyticity of each ball, and connected exterior. The commutator lemma and the exact second-displacement calculation prove(2) at wavenumber1. In that calculation replace p by the stated regular incident q; its derivation uses only the identity partial_r(q+w)=Q_r q+T_r(q+w), so no plane-specific restriction is needed. For two zero spheres apply the same real change independently to their second displacements; the linear trace and propagation terms are unchanged.

For the original k, use y=kx. Spherical outgoing functions become h_l(k r), with the same order-one real leading term -(l+1)/r and a smoothing imaginary multiplier, so the commutator argument remains valid. The zero-sphere Helmholtz identity still gives partial_r² U_0=-2g/r because both U_0 and its tangential derivatives vanish there; hence the second trace formula and its real change retain exactly the stated physical form. The translated scattered field is exp(i k t) w_0(x-t d), whose incident part is exactly exp(i k x dot d). Positive dilation maps the normalized translated balls to admissible physical balls and preserves every claimed regularity property. None of these local facts proves a full nonlinear pair or the original terminal problem.
