# N165. A common residual lifetime pays for changing the terminal label at every point

Use a Green surface $X$ with one fixed pole $o$, $-\Delta g=2\pi\delta_o$, $g$ minimal. In the application this is the first inward profile surface of N129, with holomorphic unramified projection $\pi$ to the sphere, and a common zero normalization $S$ with nonconstant coordinate $a$ and finite positive charge $\nu$ on real ordinary arcs. Let $v$ be its minimal potential on $S$, $-\Delta v=\nu$ (finite, e.g. by N125). In this lemma the two surfaces need not have any fixed global map between them. Use the fixed round metric on the sphere for **both** projected clocks. Brownian generator is $\Delta/2$.

Suppose Brownian paths on $S$ run in $a$ clock almost surely have finite positive lifetime from $\nu$, as in N129. For each ordinary projected value $b$ use one spherical Brownian future starting at $b$. For every point $z$ over $b$ on $S$ and every point $x$ over $b$ on $X$, lift that same future separately to its maximal lifetime, denoted $\tau_z$ and $\tau_x$ in the common clock. This synchronous construction is valid by local inversion as in NRS-1. Critical values are countable and polar. The sphere includes the projected pole. Countable exhaustions make all lift tests measurable.

Choose a measurable test of a remaining path from $z$, called an accepted tail. It may depend on the entire common future; only tests determined by the path up to the death from $z$ are needed. For each accepted tail suppose there is a finite nonempty set of eligible $x$ over $b$. Impose
\[
                    \tau_x=\tau_z,\qquad v(z)\le g(x)
                           \quad\text{for every eligible }x.           \tag{1}
\]
Also assume for every finite nonempty collection $I$ of accepted starting points in the common future, with union $U(I)$ of their eligible sets, that
\[
                         |I|\le 2|U(I)|-1.                            \tag{2}
\]
The assumptions need only hold at almost every $b$ for almost every projected future. Let $\mathcal E$ be an event from the initial measure such that **all sufficiently late** tails are accepted on this event, almost surely. Almost every sufficiently late time suffices. Then
\[
                       \int_S\Pr_z(\mathcal E)\,d\nu(z)\le4\pi.         \tag{3}
\]
For the other projected coordinate the same statement holds. If $|I|\le |U(I)|$ in place of (2), the bound in (3) is $2\pi$.

## Proof with a deficit

For $h>0$ keep only the accepted $z$ with $\tau_z<h$. For this common future and each $u>0$, take those remaining with $v(z)>u$. Their eligible points have $g(x)>u$ and $\tau_x<h$. By (2), for a finite positive count on the $X$ side one must subtract at least one from twice that count, even when there are no $z$. Applying this to finite subcollections and integrating the level $u$ yields
\[
   \sum_{\text{accepted } z:\ \tau_z<h}v(z)
      \le 2\sum_{x:\ \tau_x<h}g(x)
                       -\sup_{x:\ \tau_x<h} g(x).                    \tag{4}
\]
Use zero for an empty supremum. The estimate without subtraction follows with coefficient one under the alternative bound. All sums on the right are finite almost everywhere as seen below.

Let $dA$ and $\mathbb E_b$ mean round area and expectation of the common projected Brownian future. The occupation identity for the process on $X$ started at $o$ gives
\[
 \frac2h\int\mathbb E_b\sum_{x:\ \tau_x<h}g(x)\,dA(b)
        =2\pi\,\mathbb E_o\frac{\min(h,\tau_o)}h \ \le 2\pi .        \tag{5}
\]
For this identity use finite *projected* lifetime on $X$ almost surely, which holds for the first inward Green surface by the finite-clock argument of NMX-6. More generally the right side has an extra indicator of finite lifetime, still giving the bound. Indeed the expected occupation from the mass $2\pi$ at $o$ equals $2g$ times the pulled back round area by exhaustion. At each time the conditional probability of remaining lifetime below $h$ is given by the future lift from the state at that time. Integrating the indicator over the entire sampled path gives exactly $\min(h,\tau_o)$ on finite lifetimes. The proof is unaffected by the pole since its logarithmic singularity is locally integrable and the cut time starts with ordinary spherical Brownian motion in the pole chart.

By the same argument on $S$,
\[
  \frac2h\int\mathbb E_b\!\!\sum_{\text{accepted }z:\ \tau_z<h}v(z)\,dA(b)
\]
is the expected fraction of a time interval of length $h$ accounted for by accepted states in the last $h$ units of projected time from $\nu$. At branch points one can compute in nonsingular metrics first and then multiply occupation by the density of the projected clock. The area formula gives the displayed sum. Fatou's lemma bounds its limit inferior below by the left side of (3). Applying (4),(5) proves in fact
\[
 \int_S\Pr_z(\mathcal E)\,d\nu(z)
   \le 4\pi-\limsup_{h\downarrow0}
        \frac2h \int\mathbb E_b
                     \sup_{x:\ \tau_x<h}g(x)\,dA(b).                 \tag{6}
\]
If the projection on $X$ has at most $D$ sheets, the subtracted term is at least $2\pi/D$ when $\tau_o<\infty$ almost surely. In the general case it is at least $2\pi$ times the probability from $o$ of dying while eventually in the single exterior sheet, using (5) restricted to that open set and Fatou. Neither of these lower bounds presumes that $\mathcal E$ has full mass.

One may also group accepted points over $b$. Use (2) for the groups and require that the **sum** of the $v$ weights of each group is at most $g(x)$ for every eligible $x$ of that group, with the same lifetimes. Apply (4) to these sums. For example (1) on repeated identical opposite germs with one fixed odd label is the reverse occupation estimate of N125. It has not been shown for arbitrary even labels.

## Consequence under explicitly stated physical tail conditions

Suppose on one side the accepted tails at a common $a$ have distinct opposite germs and admit the N163 regular-leg representation for every finite list, with inputs taken from a union of actual terminal lifts over $a$, one input pair per lift and the same convention of horizontal kernels. The lifts must survive to the very same stopping time, and each participating lift must satisfy (1). Require at least one genuine nonextension per root as in N163. Then (2) follows from (1) of N163 since the rank of the participating columns is at most the number of lifts. This is a way of summing the count even if the eligible labels change with the remaining path. It does not require an assignment consistent under deletion of an initial segment, any estimate comparing the logarithmic clocks of two labels, or a measurable choice of infinite matchings.

For the complete problem there is no proof yet that almost every escaping path has this description on one side. A stop at a projected rim with a continuable profile, an infinite sequence of losses of ever different lifts, two simultaneous singular sides, uncombined copies of an identical germ, and a rank exceeding one input pair per lift in other markings require care. The initial flux bound $>4\pi$ alone is insufficient against two allowances of $4\pi$. Even now no pure-only contradiction follows from this measure calculation.
