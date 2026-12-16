# NFA28. Even the horizontal high-line law can be added to the angular countertest

This strengthens NFA28-model only as a test for an inference from one-level data. The curves still vary with $n$ and have no claimed physical pressure or joint harmonic synchronization. In particular this is **not** a counterexample to the nested scattering problem.

Retain $d=e^{-\sqrt{\log n}}$, $L=\log n$, $C=\sqrt{n/d}$, $m=\lceil2\sqrt L\rceil$, $r^2=zw$, the polynomial $P$ and disk variables of NFA28-model. Set $j=2m+1$ and $a_0=2/k$. The function
\[
 A(v)=\frac{2a_0}{\pi}\log\frac{1+v}{1-v}
          =v h(v)^2 h(0)^2,\qquad h(0)=(4a_0/\pi)^{1/4},
\]
maps the open unit disk conformally onto the strip $|\Im t|<a_0$, with $A(0)=0$. The displayed square root $h$ is holomorphic with real Taylor coefficients and bounded below in modulus by a fixed positive constant, since
\[
 \frac{A(v)}v=\frac{4a_0}\pi\int_0^1\frac{dt}{1-t^2 v^2},
                      \qquad \Re\frac1{1-t^2 v^2}\ge \tfrac12 .
\]
Let $\tau=1-1/L$ and let $h_n$ be the Taylor polynomial of $h(\tau v)$ of degree $\lceil L^3\rceil$. On the closed unit disk it differs from $h(\tau v)$ by $O(e^{-c L^2})$, by the Cauchy estimate on the radius $1+1/(2L)$, where the supremum is $O(\sqrt{\log L})$. Thus $c_1\le |h_n(v)|\le C_1\sqrt{\log L}$ on the closed disk for all late $n$.

Use the reduced marked equation
\[
       P(r^2/d^2)=C r(z^m+w^m)\, h_n(z^j)h_n(w^j).                  \tag{1}
\]
The constant term at the axes and symmetry of the real coefficients are unchanged. Each projection has finite fibers over nonzero points, by the polynomial in $r$ after putting $w=r^2/z$ or conversely. No component has constant projection. The same small-perturbation proof at $z=d u e^{i\theta}$, $w=\bar z$, $r=du$, $1/2\le u\le3$, gives the two complete smooth radial walls. Indeed the two additional factors are real after multiplication on the real slice, and have uniformly bounded derivatives of every fixed order there by the analytic bounds near zero and the exponential smallness of $(3d)^j$.

Fix $|z|=1$. For every root with $|w|\le1$ one has $|r|^2=|w|$. Put $\eta=d^{-6}/C=n^{-1/2+o(1)}$. Equation (1) implies
\[
                  |r|\,(1-|w|^m)\le C_2\eta.
\]
When $|r|\le1/2$ this first gives $|r|=O(\eta)$, so $P=1+O((\eta/d)^4)$ and in turn $|r|=O(1/C)$. On $|r|=A_*/C$ for a sufficiently large constant $A_*$ the right side of (1) has modulus greater than 2 and just one zero within the circle, at $r=0$. Rouché's theorem gives a single root there including multiplicity. Its physical height satisfies uniformly
\[
 \frac yn=z^j h_n(z^j)^2 h_n(0)^2+o(1)
                         =\frac{A(\tau z^j)}{\tau}+o(1).              \tag{2}
\]
The errors from $w^m$, $h_n(w^j)-h_n(0)$ and $P-1$ are bounded by negative powers of $n$ even after multiplication by $\log L$. This high label has $|y|\ge c n$, $|\Im y|\le(a_0+o(1))n$ and $|y|\le C' n\log L$.

Every remaining root with $|w|\le1$ has $1-|w|^m\le 2C_2\eta$. Hence $g(y)=-\log|w|\le C_3\eta/m$ and $|y|=d(1+O(\eta/m))$. The total degree in $r$ over fixed $z$ is at most $2m+1+2j\lceil L^3\rceil$, so their **total** Green weight is $n^{-1/2+o(1)}$ or smaller uniformly in the angle. Roots with $|w|>1$ have $|y|<d$ and zero Green weight. This also controls the $\limsup_{\delta\downarrow0}$ in N209, since at fixed $n$ these roots move continuously with multiplicity near $|z|=1$, there are uniform finite bounds for every contributing label, and the cut $|y|=1/4$ is in the gap. Thus the price, the full count above each fixed positive threshold, and the uniform gap among the low labels hold just as in NFA28-model.

The angular law of $z^j$ is uniform, so the law of the sole high height $y/n$ tends by (2) to the boundary law of $A$. The limiting lines have densities
\[
            \frac{dx}{4a_0\cosh(\pi x/(2a_0))}
                    \qquad(\Im t=a_0,\ -a_0)
\]
as in NHJ27-lines. Indeed on $0<\theta<\pi$ the boundary value is $(2a_0/\pi)\log\cot(\theta/2)+i a_0$, giving the stated density by change of variables; use reflection for the other line. The logarithmic moment gives $f_n(1)\sim \log n$ already by the preceding modulus bounds.

Finally N207 (4), which uses only compactness, the analytic incidence, symmetry and the contact price, gives $\lim_{\delta\downarrow0}N(0,\delta)\gtrsim \log n/(1+\sqrt{\log n})$. Yet the fixed positive face difference quotient tends to 1 as in NFA28-model, since the whole low weight remains power-small. This conclusion needs no claim about individual ties in (1). Thus requiring the horizontal harmonic law at the terminal high variable in addition to the angular and low-price identities still does not resolve the slope issue. Actual multi-level pressure transport and the fixed physical incidence remain separate conditions.
