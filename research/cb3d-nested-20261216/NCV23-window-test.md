# NCV23-F1. The strengthened geometric window still admits two nested real ovals

This is an abstract analytic test only. It does not give a physical field, a prescribed incident wave or a counterexample to uniqueness.

Choose $F(X)=X^2+X,\ g_\pm(X)=X\exp(\pm F(X))$. For each sign take the complex curve and its indicated radial mark
\[
 g_\pm(X)g_\pm(Y)=c_\pm^2,\qquad
       t=\exp(\pm(F(X)+F(Y))/2)/c_\pm ,
\]
where $0<c_+<c_-$ are small with $c_-/c_+$ fixed, for example 2. Then $t^2=1/(XY)$. Each real slice $Y=\bar X$ has a small smooth oval about zero, $|g_\pm(X)|=c_\pm$, with $t>0$. They are strictly nested by $g_\pm(X)=X+O(X^2)$ and the positive radial derivative of $|g_\pm|$ near zero. The two curves are symmetric under swap and conjugation. Inverting to $b=1/X,\ a=1/Y$ gives two smooth signed axial meridians, small relative perturbations of circles of radii $1/c_\pm$, with connected full rotational walls. The projections have the required ordinary compact bounds on $|a|$ for bounded $X$, and $|a|\to0$ uniformly as $X\to0$ since then $|g_\pm(Y)|\to\infty$.

For large $|g_\pm(X)|$ the inverse near zero gives exactly one such $Y$ with
\[
       1/Y=c_\pm^{-2} g_\pm(X)+O(1).
\]
All other $|1/Y|$ are bounded by a fixed constant, and even the local branch is bounded when $|g_\pm(X)|$ is bounded. The positive branch at $X=r$ lies on continuation of the positive oval by following the positive real half-line, since $g_+$ is strictly increasing there. For $|X|=r$,
\[
 \max\Re F(X)=r^2+r,\qquad -\Re F(X)\le r^2+1/8
\]
by writing $\Re F=2(\Re X)^2+\Re X-r^2$. Thus the full maximum is $s=c_+^{-2}r e^{r^2+r}+O(1)$, and the logarithmic slope is $\beta\sim 2r^2$ by convexity and difference quotients. Near-maximum points have $r^2(1-\cos(2\arg X))+r(1-\cos(\arg X))=o(1)$ and hence $X=r+o(1)$. On every fixed scaled disk $X=X_0\exp(u/\beta)$ about such a point,
\[
    \Re F(X)=r^2+r+O(1),\qquad
    g_+(X)/g_+(X_0)=\exp(u+o(1)).
\]
Every $|Y|\le r+1/4$ satisfies $-\Re F(Y)\le (r+1/4)^2+1/8$. Consequently no negative-curve root lies there, since its required $|g_-(Y)|$ is $\gtrsim e^{r^2+r}/r$. On the positive curve the required $|g_+(Y)|$ is $O(e^{-r^2-r}/r)$, so that inequality forces $|Y|\le C e^{-r/2}/r$ and the unique inverse near zero applies.

There is therefore exactly one high graph throughout every fixed scaled disk, and all other roots satisfy $|Y|>r+1/4$. This is stronger than the near-axis exclusion and annular cutoff in NCV23-1. Both small real ovals and their marked continuations are retained. A contradiction must use further physical relations. In particular the required simultaneous transfer of both true scattered profiles at low endpoints has not been imposed in this example.
