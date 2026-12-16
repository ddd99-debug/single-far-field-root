# NVC46-3. The infinite-opening transfer excludes regular convex arcs

Let the two bounded real analytic vector traces in NVC46-2 §1 be denoted by $F$ and $\mathcal SF$. Suppose that in some real affine coordinates they are both on a common strictly convex graph
\[
                 F=(f,\psi(f)),\qquad \mathcal SF=(g,\psi(g)).
\]
Assume $\psi$ is continuously differentiable on the closed interval in question and analytic at both endpoints of the range of $f$ with strict nonaffineness. In fact the proof needs analyticity only at the common initial value after choosing orientation. Then $F$ is constant. This excludes nonpolynomial analytic convex arcs, unlike the square test alone. No physical derivative bound on the moving opening is involved.

## 1. Positive forward expression and ordered positions

Use the actual kernel $K$ of NVC46-1 and set
\[
       L(u)=K(e^u)-1_{u<0},\qquad
       \mathcal Sf(s)=f(s)+\int L(u)f'(s+u)\,du.                    \tag{1}
\]
Integration by parts on both sides of the logarithmic pole proves (1), first subtracting $f(s)$ across the pole. The endpoint at $-\infty$ disappears after subtracting the step as displayed. The function $L$ is strictly positive, with an integrable logarithmic singularity at zero and tails $O(e^u)$ at $-\infty$ and $\asymp e^{-u/2}$ at $+\infty$. On $(0,\infty)$ it decreases strictly from infinity to zero, so $L(r_0)=1$ at a unique $r_0>0$.

Suppose $f$ nonconstant. Equation (5) of NVC46-2 with the tangent defect in place of the square gives
\[
                    [\psi'(g)-\psi'(f)]g'>0 .
\]
The reflected inverse gives $[\psi'(g)-\psi'(f)]f'>0$. Thus both scalar derivatives have one common strict sign, equal to that of $g-f$. After reversing the first coordinate if necessary we have $h=f'>0$, $g'>0$, $g>f$. Their limits at either end agree since $h\in L^1\cap L^\infty$ and $L*h$ (with the reflection in (1)) tends to zero, by approximation of $L$ by bounded compactly supported functions. Translate the initial value to zero, subtract the initial tangent in the second coordinate, and write the graph as $A(v)$, $0\le v\le b$. Thus $A(0)=A'(0)=0$, $p(v)=A'(v)$ is strictly increasing, and $A(v)=\gamma v^m+O(v^{m+1})$ with $\gamma>0$ and integer $m\ge2$. We have $\mathcal S A(f)=A(g)$.

For a smooth scalar $D$ on this interval define its defect
\[
     \mathcal D_D(s)=\mathcal S(D(f))(s)-D(g(s))
       =\int_0^b D'(v)M_s(v)\,dv,\qquad
     M_s(v)=L(f^{-1}(v)-s)-1_{f(s)<v<g(s)} .
\]
This follows from (1) by monotone substitution, extending to $C^1$ inputs. Both $\int M_s=0$ and $\int pM_s=0$ hold. The kernel $M_s$ is strictly positive below $v_1=f(s+r_0)$, strictly negative between $v_1$ and $v_2=g(s)$ and strictly positive above $v_2$. Indeed the mass equality first forces $v_2>v_1$.

## 2. A signed quadratic test at the initial end

Consider $W$ as a function of the strictly increasing coordinate $p$. We seek a fixed linear combination of quadratic products whose derivative is strictly concave in that coordinate near zero. At a quadratic endpoint it is important to include the product of the two distinct coordinates, since $A(v)p(v)$ is then cubic in $p$ and its second derivative vanishes at zero.

Use nonnegative constants $B,C$ in
\[
      W(p(v))=v-B[A(v)+v p(v)]-C A(v)p(v),\qquad B\ge0.            \tag{3}
\]
The bracket has leading power $p^{m/(m-1)}$ with positive coefficient. For $m=2$ choose $B$ large enough to dominate the bounded second derivative of $v$ in a neighborhood of zero. For $m>2$ one can take $B=0$. These expansions with their derivatives follow by the analytic root of the leading factor of $p(v)$. The concavity holds on one fixed interval $0<p<p_*$ for all $C\ge0$ after shrinking $p_*$. For $m=2$ choose $C$ large enough that $W$ lies strictly below its tangent at zero over $p_*\le p\le p(b)$, using strict positivity of $A p$ there. For $m>2$ the limiting slope at zero is infinite, so boundedness alone suffices off the small interval.

Since both $v_1,v_2$ tend to zero at the initial end, the chord line through $p(v_1),p(v_2)$ is strictly below $W$ between them and strictly above outside on the small interval. It stays above on the remaining compact set by the tangent comparison in the finite-slope case or by divergence of the secant slope in the other case. Therefore $\int W(p(v)) M_s(v)\,dv<0$, using the two zero moments. This proves the inequality
\[
      \mathcal D_{v^2}-2B\mathcal D_{v A(v)}
                                    -C\mathcal D_{A(v)^2}<0 .       \tag{4}
\]

## 3. A strictly positive primitive of the square defect

For any smooth bounded $f$ with bounded derivative $h$ put $D_f=\mathcal S(f^2)-(\mathcal Sf)^2$. By expanding (1) we obtain
\[
 D_f(s)=2\int_{w>0}\int_{\mathbb R}
                   K_w(u)\,h(s+u)h(s+u+w)\,du\,dw .
\]
At $v=u+w>u$ the scalar kernel $K_w(u)$ is
\[
 \begin{cases}
    -L(u)(1+L(v)),&u<v<0,\\
    -L(u)L(v),&u<0<v,\\
    (1-L(u))L(v),&0<u<v .
 \end{cases}
\]
Here $L$ is from (1). For example the nonsquare contribution before sorting the two variables is $2\int L(v)h(s+v)\int_0^v h(s+u)\,du\,dv$. The displayed kernel is strictly negative before $u=r_0$ and positive after. It has finite absolute moments of all orders in $(u,w)$ by the bounds on $L$.

For almost every $w>0$, $\int K_w(u)\,du=0$. Indeed the integral of $D_f$ vanishes for real Schwartz $f$ by unitarity (NVC46-2). Integrating in $s$ gives the autocorrelation of $h$ at lag $w$. By testing derivatives with compact Fourier support away from zero, the Fourier transform of the even extension of $\int K_w(u)\,du$ vanishes there. Continuity and Fourier uniqueness give the claim, as in the proof of (4) in NVC46-2. Write
\[
 P_w(u)=\int_u^\infty K_w(t)\,dt>0,\qquad
 J_{f,k}(s)=\int_{w>0}\int P_w(u)\left[f'(s+u)k'(s+u+w)+
                 k'(s+u)f'(s+u+w)\right]du\,dw .
\]
The integral kernel $P$ is integrable by the first absolute moment and zero mass. Integration by parts, first in distributions if necessary, shows $J_{f,k}'=\mathcal S(fk)-(\mathcal Sf)(\mathcal Sk)$ by polarization. In particular $J_{f,f}$ is positive for strictly increasing $f$, regardless of integrability at the ends. For $k=A(f)$, all these primitive functions tend to zero at $s\to-\infty$ since $h$ is uniformly continuous and integrable and $A'$ is bounded. Thus (4) implies
\[
                  J_{f,f}-2B J_{f,A(f)}-C J_{A(f),A(f)}<0            \tag{5}
\]
on a whole initial tail.

## 4. Strict domination of the remote tail

There is a lower bound
\[
                   e^{-s/2} J_{f,f}(s)\longrightarrow+\infty
                                                \quad(s\to-\infty). \tag{6}
\]
First $A(g(s))\ge c_0 e^{s/2}$ on a final negative tail. Indeed apply (1) to $A(f)$ and keep the integral where $s+u$ is in any fixed compact interval, using $p(f)h>0$ and the positive exponential tail of $L$. Since $A(g)\le C_1 g^2$ near zero, $\int e^{-s/2}g(s)^2\,ds=\infty$.

This implies $\int e^{-s/2}f(s)^2\,ds=\infty$. Here is a check using only the real monotone functions. If $f$ had finite norm with that weight, then $\sum_j e^{-j/2} f(j+1)^2<\infty$ by monotonicity (integer $j$). The masses of $h$ on $[j,j+1]$ are bounded by $f(j+1)$. The norm on $[i,i+1]$ in unweighted $L^2$ of the integral term in (1) is at most
\[
       \sum_j f(j+1)\,\|L\|_{L^2[j-i-1,j-i+1]}
\]
by Minkowski. Multiplying by $e^{-i/4}$ and using the summability of $e^{k/4}\|L\|_{L^2[k-1,k+1]}$ gives the weighted norm bound for $g$ by convolution on the integers, a contradiction. By Tonelli applied to $f(y)^2=2\int_{-\infty}^y f(t)h(t)dt$, also $\int e^{-t/2}f(t)h(t)dt=\infty$.

For a sufficiently large constant $U$, $P_w(u)\ge c_1 e^{-(u+w)/2}$ for $u\ge U$, directly integrating the positive last piece where $L(u)<1/2$. Consequently
\[
 e^{-s/2}J_{f,f}(s)\ge c_2\int_{y>s+U}
               e^{-y/2}h(y)(f(y)-f(s+U))\,dy\to\infty
\]
by monotone convergence. Also $P_w(u)\le C_2 e^{-(u+w)/2}$ for every $u$ and $w>0$: retain only the positive portion starting at $\max(u,r_0)$ and integrate the exponential bound on $L(t+w)$ there. Hence the part of $J_{f,f}$ from $s+u+w>M$, with $M$ fixed, is $O_M(e^{s/2})$ by $\int h<\infty$. On the remaining part all factors $p(f)$ are bounded by $p(f(M))$. The same estimates for $J_{f,A(f)}$ and $J_{A(f),A(f)}$ give
\[
     J_{f,A(f)}=o(J_{f,f}),\qquad J_{A(f),A(f)}=o(J_{f,f})
\]
by first sending $s\to-\infty$ and then $M\to-\infty$. This contradicts (5).

This result requires a common strictly convex graph for the **whole two-end trace range**, not just at the initial limiting point. It does not claim that the actual analytic compact profile is globally convex. A real scalar cusp with exponent between one and two also need not obey the endpoint calculation. The use of both true signed components occurs through (1) of NVC46-2 and their common limiting curve.
