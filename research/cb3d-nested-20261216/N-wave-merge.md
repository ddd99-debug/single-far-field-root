# N87. No collision of positive-slope zero arcs on a fixed determination

Use the two signed coordinates of N86. First take two distinct boundary coordinate patches $X_1(s),X_2(t)$ with different physical center points. Suppose two increasing graphs through the same corner carry actual zeros of the same scalar entry on the same determination. Take $C^2$ graphs with positive derivatives through the endpoint, including one-sided graphs on just one side, with their derivatives bounded away from zero. Then the graphs agree locally on their common side. This assertion concerns a zero identity along each graph. It does not infer such an identity from isolated contacts. In N86 the opening from the axis is also impossible for $C^2$ graphs of positive derivative, without monotonicity of the opening width. Both statements use the disk-core regularity in N86 and R1860.

## One wave estimate covering both cases

Off the axis use the weighted field $\sqrt{\rho}\,U$ with a local nonzero square root and reparameterize the second argument by the first graph, so the two lines become $t=s$ and $t=g(s)$. The resulting field has mixed derivative a bounded scalar coefficient times itself, by the equation of R2362 and the chain rule. This change uses only smooth boundary variables. In the axis case keep the unweighted field of N86 and use its regular axis as $t=s$. Interchange labels or reflect the radial parameter as needed on a component of strict separation. The variables $T=(s+t)/2$ and $h=|s-t|/2$ now describe a strip $0<h<L(T)$ where
\[
 P_{TT}-P_{hh}-\frac{m}{h}P_h=F,\qquad
   |F|\le C(|P|+|P_T|+|P_h|).
\]
Here $m=0$ off the axis with $P(T,0)=0$, and $m=1$ in the regular axis case. The moving edge has $P=0$, $|L'|\le q<1$ and bounded $L''$. Take time increasing from a tip at which $L$ tends to zero. This choice is possible on a separating interval, even if there are infinitely many of them tending to the proposed meeting. All solution jets used below are bounded up to such a tip by smoothness, as supplied in N86 for the regular axis.

Put $e=(|P_T|^2+|P_h|^2+|P|^2)/2$, $j=\Re(\bar P_T P_h)$, $b=hL'/L$ and $B=mL'/(2L)$. Define
\[
 {\cal E}=\int_0^L h^m(e+b j+B\Re(\bar P P_T))\,dh .
\]
For $m=0$ this is comparable to $\int h^m e$ since $q<1$. For $m=1$, first handle a tip where $L'$ has positive limit by N86's direct moving-boundary estimate, since the width is then increasing nearby. At a tip with limiting derivative zero, the additional term is small. Indeed $P(T,L)=0$ gives
\[
 \int_0^L h |P|^2\,dh\le (L^2/4)\int_0^L h |P_h|^2\,dh
\]
by Cauchy–Schwarz with the factor $\log(L/h)$ and integration. Thus comparability holds for all sufficiently small times at this tip too.

Here is the differential estimate, including the terms due to changing width. Directly
\[
 \partial_T(h^m e)=\partial_h(h^m j)+O(h^m e),\qquad
 \partial_T(h^m j)=\partial_h(h^m e)+m h^{m-1}(|P_h|^2-e)+O(h^m e).
\]
In the second equation the derivative of $|P|^2/2$ is included in the error. The moving endpoint in the first two terms of the energy contributes $L^m[(1+(L')^2)j+2L'e]_{h=L}=0$, because there $P_T=-L'P_h$. The fixed endpoint contributes zero by the weight or the fixed zero condition. The $B$ term has zero endpoint flux by $P=0$ at the moving edge and the weight at $h=0$. Its bulk derivative contributes $B(|P_T|^2-|P_h|^2)+B'\Re(\bar P P_T)+B\Re(\bar P F)$ under the weight, by integration by parts. Thus $b m h^{-1}(|P_h|^2-e)$ combines with the first of these terms to leave $-B|P|^2$. Write $l=L'/L$. Using
\[
 b_h=l,\quad b_T=(h/L)L''-lb,\quad B'=mL''/(2L)-l B
\]
gives
\[
 |{\cal E}'+l{\cal E}|\le C'(1+|L''|){\cal E}.
\]
In particular the terms with $B|P|$ and $L''|P|/L$ are controlled by the preceding weighted inequality, without assuming $L'/L$ bounded. It follows by Gronwall that $L{\cal E}$ remains zero, since it tends to zero at the tip. Thus $P=0$ in the open strip. Off the axis a rectangle of boundary zeros implies identically zero by consecutive one-variable boundary uniqueness. On the axis apply N86. Either contradicts the nonzero plane field. This proves both assertions, even for widths flat to every order at the tip.

## A sheet restriction

For opposite determinations use the pair of common equations. Their sum at a coincidence gives zero of the two invariant entire plane-plus-sine terms. Those terms have no common complex curve by NAG-04 for the actual compact axial source, hence their common zero set is discrete by local analytic factorization. It is finite on every compact set. Thus distinct smooth joint graphs can meet in the above manner at only finitely many coordinate pairs on the compact boundary product, all on opposite markings. This last finiteness depends on the actual pure-end result. For an arbitrary smooth mixed incident wave the sine-potential hypothesis cannot be adopted.

The proof supplies local noncrossing on a fixed sheet. It does not bound the number of disjoint ordered arcs. Endpoints where positive derivative bounds or two-sided regularity of the parameter graphs fail are not covered by the collision estimate.
