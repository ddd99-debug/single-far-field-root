# NHJ27. The nonintegral analytic model fails the joint first-contact requirement

This is a countertest of a mathematical mechanism only. The geometric correspondence in NMA26-model was not a physical pair. Here even the simultaneous **level** conclusions of NHJ27-synced and NHJ27-lines separate it from an actual candidate. One does not need to assign physical complex amplitudes or their squared signs in that model.

Use the notation of NMA26-model, $0<\beta<1/4$, $p=1$ or $1/2$,
\[
 h(t)=te^{1/t},\quad Y(t)=c^2/h(t),\quad A(t)=\sqrt t\,e^{1/(2t)},
 \quad E(t)=\sqrt t\,(e^{\beta/t}-1)^2 .
\]
For a low edge $(x,y)$ its equation on a compatible mark is
$A(x)A(y)+\lambda E(x)E(y)=c$. The common compactum is defined by $\log J(t)=\max(|\Im Y(t)|,|\Im h(t)^p|)$ for $|t|\le 1/4$. The absolute imaginary part is well defined on either determination. Suppose that, from a fixed ordinary joint starting chart with bounded nonzero coordinates and a fixed low neighbor, the two projections could realize the simultaneous conclusion with positive probability bounded below along a sequence. Such a lower bound is what (1) of NHJ27-mass and the graph conclusion would give here, since the model has $f_n/\log n\to1/(1+p)$ as in NMA26-model. Stop at the first time either projection meets the compactum. The conditions used are
\[
   x,y\to0,\quad \log J(x),\log J(y)=n+o(1),\quad
   c_1 n\le |a|\le c_2 n
\]
for an actual model label over $x$, with fixed positive constants. Both projections are planar Brownian motions up to time change as on an ordinary joint curve.

We may demand $|x|,|y|\ge n^{-\epsilon}$ for any sufficiently small fixed $\epsilon>0$ with negligible probability cost. Indeed each coordinate is stopped no later than its own first hit, and the continuum from 0 to modulus $\ell_n\asymp1/\log n$ gives the annular winding bound of N143. Also the chance of reaching $|t|\ge n^{1/4}$ before $K_n$ is $O((1+\log(1/\ell_n))/\log n)=o(1)$ by the Green stop. Up to this possible extra stop the holomorphic height $h(y)^p$ with its continued mark stays in $|\Im h(y)^p|\le n$ inside the small disk. Outside the disk and below the extra stop its modulus is $O(1+n^{p/4})$ by the explicit formula. Its planar clock therefore gives negligible probability of reaching $|\Re h(y)^p|> C n\log n$ before the stop, by the Brownian strip estimate. This can also be seen by stopping the positive harmonic function $\cosh(\pi\Re z/(4n))\cos(\pi\Im z/(4n))$ in that strip. Hence we can take
\[
                             |h(y)|\le(Cn\log n)^{1/p}.               \tag{1}
\]

By (2) of NMA26-model the high label satisfies $a=Y(x)-1+o(1)$, hence $|h(x)|\asymp n^{-1}$. In particular $|E(x)|\sim\sqrt{|x|}$ since $|e^{\beta/x}|=|h(x)/x|^\beta\to0$. If $|\Im Y(y)|\ge n-o(1)$ then $|h(y)|=O(1/n)$ too and both edge products tend to zero, impossible. Thus $|h(y)|\ge(n-o(1))^{1/p}$. Now
\[
       |E(y)|\sim |y|^{1/2-2\beta}|h(y)|^{2\beta}.
\]
For sufficiently small $\epsilon$ this forces $|E(x)E(y)|\to\infty$, so the two edge terms must have asymptotically equal modulus after including their fixed coefficient. Consequently, writing $\delta=1/2-2\beta>0$,
\[
                  |h(y)|^\delta\asymp
                      \sqrt n\, |x|^{1/2}|y|^\delta .                \tag{2}
\]
If $\delta/p>1/2$ this contradicts the lower bound on $|h(y)|$. If $\delta/p<1/2$, take $\epsilon$ so small that $1/2-\epsilon(1/2+\delta)>\delta/p$ and use (1). In the borderline case $\delta/p=1/2$, the right side divided by $\sqrt n$ tends to zero whereas the left side divided by $\sqrt n$ is bounded below. Thus none of the model parameters admits the event.

The contradiction uses the particular two-term model and the true order of its error at a model contact. An arbitrary analytic or physical low edge does not come with this factorization. In particular no general uniqueness theorem or exact physical example has been proved.
