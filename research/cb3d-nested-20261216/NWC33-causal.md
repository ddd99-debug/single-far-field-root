# NWC33-02. The sharp causal cost is approached by a single fixed spatial load

Use NWC33-01. For any control $h(t,\cdot)\in C_c^\infty((0,T)\times\partial B)$ put
\[
 V[h]=\int_0^T S(t)\Gamma^*h(t)\,dt,\qquad
 K^w(T)=\sup_{V[h]\ne0}
       \frac{|\langle V[h],p\rangle|^2}
            {\|e^{-ikr} V[h]\|_{\dot H^{-1}(\mathbb R^3)}^2}.
\]
There is no bound on how fast the control varies in space or time. For the closed affine set $\mathcal H$ of N229 (the $L^2$ Herglotz amendments which produce an exact double wall in addition to the original atom),
\[
             \lim_{T\to\infty} K^w(T)/T
                       =16\pi^2\inf_{\eta\in\mathcal H}\|\eta\|_2^2.    \tag{1}
\]
The right hand side can be infinite. More precisely the supremum of the individual limiting ratios divided by $T$ of just the controls $e^{-ikt}\chi(t/T)h_0(y)$, with each $h_0,\chi$ fixed in the limit, equals the right side. The positive-sign controls $e^{ikt}\chi(t/T)h_0$ all have zero rate. If $K^w(T)$ has zero rate, then $K^w(T)$ increases to exactly the finite value of (2) in N231.

## Single pulses

For a fixed $h_0$ and a nonzero negative-sign amplitude $a_-$, (1) and (2) of NWC33-01 give the limiting ratio divided by $T$ as
\[
             16\pi^2\frac{|\int_0^1\chi|^2}{\int_0^1|\chi|^2}\,
                   \frac{|a_-(-d)|^2}{\|a_-\|_2^2}.                  \tag{2}
\]
The zero-amplitude case gives zero even after the improved denominator, as do all fixed positive-sign controls. The temporal factor has supremum one over smooth interior cutoffs. We verify the spatial factor on the complete wall, with all signs retained. Let $P(g)$ denote the trace on $\partial B$ of the physical total on $G_A$ for the incident direction density $g$ and outgoing scattering. For a point mass $\delta_\theta$ use the same notation. Reciprocity for the compact Green kernel gives
\[
          \langle h_0,P(\delta_\theta)\rangle
                        =4\pi\overline{a_-(-\theta)}.                  \tag{3}
\]
Indeed the kernel for the determination at $-k$ has far coefficient $1/(4\pi)$ times the incoming total for the plane $e^{ik\omega\cdot x}$ at its source point. Conjugating changes the plane to direction $-\omega$ and the correction to outgoing. This also follows by the symmetric bilinear Green formula at nonreal frequency followed by the real limit.

It follows that the norm squared of the functional
$a_-(-\cdot)\mapsto\overline{\langle h_0,P(\delta_d)\rangle}/(4\pi)$ on the amplitude span, with the $L^2(S^2)$ norm, is exactly $\inf_{\mathcal H}\|\eta\|^2$. It is well defined by continuity of each amplitude in angle. In fact any $\eta\in\mathcal H$ gives, by (3),
$\overline{a_-(-d)}+\int\overline{a_-(-\theta)}\eta(\theta)\,d\theta=0$.
Conversely the Riesz representation of a bounded evaluation supplies such an $\eta$ and the pair is then matched because the complete trace vanishes. Minimal norm is by projection on the closed span. Thus (2) proves the claimed lower bound even if no amendment works.

## All controls and finite propagation

Every tested $V[h]$ is supported at $r\le T+C$ by finite propagation, so cutoff of the plane on this ball proves $K^w(T)<\infty$. For $\eta\in\mathcal H$ let $U$ be the actual total of this mixed input on $G_A$. Then $\langle V[h],U\rangle=0$ for every control. Indeed the local wave solution on the domain with initial displacement zero and velocity $U$ is $\sin(kt)U/k$, whose full trace on the control surface vanishes. One may truncate the initial data outside the domain of dependence of the controls before applying ordinary wave duality. The argument applies to $\eta=0$ as well. For $s=U-p$ use any fixed locally $H^1$ extension inside $A$. If $\chi_T$ is a cutoff equal to one up to radius $T+C$ and zero past $T+C+1$, with bounded gradient,
\[
                 K^w(T)\le\|\nabla(e^{-ikr}\chi_T s)\|_2^2 .
\]
For smooth $\eta$, the outgoing parts lose their leading terms under this derivative and only the spherical incoming coefficient $2\pi i\eta(-\omega)/k$ contributes to the leading mass. This gives the upper bound $16\pi^2\|\eta\|_2^2$ after dividing by $T$. For rough $\eta$, keep its actual scattered field fixed and approximate only the incident correction in $L^2(S^2)$ by smooth densities. The Herglotz field of the difference and each first derivative have $L^2$ norm on the ball of radius $T+C+1$ at most $C\sqrt T$ times the angular norm. This follows by majorizing the ball by a smooth scaled cutoff and using the Schur estimate for the resulting Fourier kernel on the sphere, as in N229. The triangle inequality in the scaled gradient norm passes the bound to the original correction. This proves (1) and the single-pulse assertion.

A zero rate forces an actual pure match by closedness. Its demodulated scatter has finite energy and can be extended harmonically after demodulation in $A$, giving the upper bound (2) in N231 without any cutoff. Conversely all tests of N231 are in the Newton closure of wave tests with the plane pairings converging as well. For $R(m)\Gamma^*h_0$ use the Laplace transform $\int_0^\infty e^{-mt}S(t)\Gamma^*h_0dt$. Higher powers follow by differentiation in $m^2$. Smooth time truncations tend to the required values by the polynomial $L^2$ bounds of NWC33-01, the support bound $r\le t+C$, Hardy duality and the polynomial $L^2$ growth of the plane on support balls. The equality now follows from N231. No extra incidence has been assigned to the bounded branch. For the genuine mixed pair in R998 the limit is strictly positive, since a zero limit would force the prohibited pure solution.
