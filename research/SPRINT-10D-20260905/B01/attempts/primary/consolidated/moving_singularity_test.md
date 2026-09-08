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

The centered ball has the exact scattered expansion

\[
 w_0(r,\mu)=-\sum_{\ell\geq0}i^\ell(2\ell+1)
 \frac{j_\ell(a)}{h_\ell(a)}h_\ell(r)P_\ell(\mu).
\]

Its trace on r=a is the entire function $-e^{ia\mu}$. The outgoing-extension lemma in C9 consequently gives a Helmholtz continuation of w_0 to every r>0, with entire angular dependence and the same property for fixed radial derivatives.

This continuation has a nonremovable singularity at0. Its degree-zero coefficient is $-j_0(a)h_0(r)/h_0(a)$. Since $0<a<1$, $j_0(a)=\sin(a)/a$ is nonzero, and this coefficient has a nonzero $1/r$ pole. If w_0 extended smoothly across0 then its spherical average would remain bounded, contrary to that coefficient. No claim that its whole singularity has finite order is needed.

Translation covariance proves(50): the translated total field $e^{it}[p(x-td)+w_0(x-td)]$ has incident part exactly p(x), has zero trace on the translated ball, and is outgoing after subtraction of p. Exterior Dirichlet uniqueness identifies it with the physical solution. Its continuation is smooth on all of $\mathbb R^3\setminus\{td\}$ and has a nonremovable singularity at td.

Differentiating(50) at zero gives $(i-\partial_d)^n w_0$ for derivative order n. In centered axisymmetric coordinates,

\[
 \partial_d=\mu\partial_r+\frac{1-\mu^2}{r}\partial_\mu.
\]

This operation preserves entire angular dependence at every fixed positive radius and smoothness on every compact punctured annulus. The derivative fields are outgoing as well, either by differentiating the translated far-field expansion or the uniform outgoing estimates. Hence every formal Taylor coefficient has all the stated entire-angular properties.

Analytic parameter dependence on the real observation sphere can be checked directly from the same convergent expansion. For complex t with |t|<R, the translated squared radius is $R^2-2R\mu t+t^2$; for real mu in[-1,1] its zeros in t have modulus R. On a smaller disk it has a holomorphic square root bounded away from zero, and the translated angular coordinate $(R\mu-t)/(R^2-2R\mu t+t^2)^{1/2}$ stays in a complex compact set. The faster-than-exponential coefficients therefore give uniform holomorphic dependence on t, also after any fixed number of real angular derivatives. On a still smaller real interval the observation sphere is outside every translated ball. This proves the claimed analyticity into each C^m space and the ordinary real analyticity of each trace.

Suppose for a nonzero real t that f_t were entire. The outgoing-extension lemma, now on the centered sphere R, would produce an outgoing Helmholtz field E_R f_t smooth at every x!=0. It agrees with w_t outside that sphere by uniqueness of the outgoing spherical Dirichlet problem. Both fields solve Helmholtz on the connected set $\mathbb R^3\setminus\{0,td\}$, so analytic unique continuation makes them agree there. Since td!=0, E_R f_t is smooth in a neighborhood of td and would make the singularity of w_t at td removable. This contradicts its established nonremovability. Therefore f_t is not entire.

For general fixed k the exact translation formula is $w_t(x)=e^{ikt}w_0(x-td)$ when the physical translation is td; equivalently scale the normalized construction by y=kx. The incident amplitude remains exactly one. The actual far-field law is $A_t(\omega)=e^{ikt(1-\omega\cdot d)}A_0(\omega)$, so these translated balls are not offered as an equal-data pair.

# Effect on the active nonlinear proof

C9's entire spaces are valid for the formal recursion. C10's cutoff realization chooses an entire-valued approximate field; the separate physical Dirichlet corrections can introduce moving singularities invisible in its parameter jets. The physical example above shows why the full-composition Little Picard obstruction in the entire category cannot be promoted to a physical nonexistence conclusion. A convergent or smooth nonlinear construction may need outgoing fields defined outside a moving interior singularity set and angular analyticity only on controlled finite complex neighborhoods.
