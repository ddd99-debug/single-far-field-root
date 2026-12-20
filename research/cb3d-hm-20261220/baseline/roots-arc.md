# A single short exterior arc excludes an entire family of half-turn crossings

The complex escape argument below uses the idea of simultaneous continuations in R45 and R368. We give the proof, including how to start the path next to the meeting point. The coefficient on the incident plane is one. No common source sphere, analyticity of the rest of either wall, or agreement in a bounded common fluid is used.

## Lemma. A test with one exposed analytic arc

### Statement

Let $A,B$ be two legal three-dimensional obstacles in the question, $E$ the unbounded component of $G_A\cap G_B$, and $\gamma(t)$ a real analytic arc in $\partial A\cap G_B\cap\partial E$. Suppose it has holomorphic continuation along a complex parameter path starting in that arc, with $z=\gamma(t)$ on the continued path such that the characteristic set
\[
 C_z=\{y\in\mathbb R^3:(z-y)\cdot(z-y)=0\}
\]
misses $\partial B$ along the entire path. The dot is bilinear. If $|z|\to\infty$ along that path and $|z\cdot z|\ge c|z|^2$ at its end for some $c>0$ (Hermitian norm on $\mathbb C^3$), the full columns differ at every prescribed $k>0,d\in S^2$.

### Proof

Equal data imply $U_B=U_A$ on $E$ by radiation uniqueness and continuation. Thus $U_B$ vanishes on the arc by continuity. For its conormal $q_B$ and $p(z)=\exp(ikd\cdot z)$, the two functions
\[
 p(z)-\frac1{4\pi}\int_{\partial B}\frac{e^{ikR_y}}{R_y}q_B(y)\,dS,
 \qquad
 p(z)^{-1}-\frac1{4\pi}\int_{\partial B}\frac{e^{-ikR_y}}{R_y}\overline{q_B(y)}\,dS
\]
are zero initially by the Dirichlet Green formula and conjugation on the real arc. Here $R_y^2=(z-y)\cdot(z-y)$ and the initial roots are positive. A nonvanishing continuous family of radicands on the compact wall continues these square roots locally uniformly along each compact parameter segment using the previous lift. This gives analytic continuation of both identities with the same continuous choice of square roots. The wall is connected. For large $z$ the radicands all lie in the disc of center $z\cdot z$ and radius $O(|z|)$ avoiding zero. Hence the continued roots all agree with one and the same branch on that disc, up to a single common sign. Their moduli are $\gtrsim |z|$ and their imaginary parts vary by $O(1)$ across the wall, by the $O(1/|z|)$ derivative bound on the square root. Consequently the absolute value of the product of the two layer integrals is at most $C/|z|^2$. But the product of the incident terms is exactly one. This contradiction proves the test.

## Proposition. A geometric exclusion with an explicit common-axis example

### Statement

Use real Cartesian coordinates $(X,Y,Z)$ after one fixed translation, rotation and positive rescaling, and use $r$ for distance to the origin in these coordinates. Suppose $\bar B$ is inside the closed radial envelope
\[
     r\le K(s),\qquad K(s)=1+\frac{s}{1+s^2}+\frac{|s|^3}{100},
      \qquad s=X/r,                                             \tag{R1}
\]
with the origin included. Suppose for some $\epsilon\in[-1/200,1/200]$ and all sufficiently small negative real $t$ the following arc lies in $\partial A\cap G_B\cap\partial E$:
\[
 \gamma(t)=a(t)(t,0,\sqrt{1-t^2}),\qquad
 a(t)=1-\frac{t}{1+t^2}-\epsilon t^3\sqrt{1-t^2}.              \tag{R2}
\]
Then $A,B$ have different columns. The condition allows arbitrary changes of the rest of the two physical obstacles consistent with the arc, enclosure, exposure and legality.

In particular the specific spherical template in the task, at **any** $r_0>0$ with $|\varepsilon|,|\delta|\le1/200$, cannot solve (T), even with unrestricted physical fields outside the true bodies. This includes nonzero parameters and arbitrarily large frequency-radius products.

### Proof

The arc test is invariant under the stated similarities, using their real affine extension to complex coordinates. Scale to (R1)–(R2). We show that the characteristic circles avoid the whole envelope on a path from negative real $t$ to the imaginary segment $t=i\tau$, $0<\tau<1$, and then up to the pole as $\tau\uparrow1$.

**Turning into the imaginary segment.** Put $t=-\lambda+i\tau$, $\lambda,\tau\ge0$ small, not both zero, and choose the square root positive at zero. The characteristic circle has center $\Re\gamma$, radius $|\Im\gamma|$, and normal $\Im\gamma$ if nonreal. The real case degenerates to the point itself. Write a circle point as $\Re\gamma+\tau(x,y,z')$. The coordinates $(x,y,z')$ are bounded and satisfy
\[
 z'=x+O(\lambda+\tau^2),\qquad
 2x^2+y^2=2+O(\lambda+\tau^2),
\]
by $\Im\gamma/\tau=(1,0,-1)+O(\lambda+\tau^2)$. At $\tau=0$ take any bounded limiting vector. From $\gamma_1=t-t^2+O(t^3)$, $\gamma_3=1-t-t^2/2+O(t^3)$ we get
\[
 \begin{split}
 X&=-\lambda+\tau^2+\tau x+o(\lambda+\tau^2),\qquad Y=\tau y,\\
 Z&=1+\lambda+\tau^2/2+\tau z'+o(\lambda+\tau^2).
 \end{split}
\]
Near the north pole the envelope is below the graph $Z=1+X-3X^2/2-Y^2/2+O((|X|+|Y|)^3)$, by Taylor expansion of $r=K(X/r)$ or its local graph form. The signed height over this graph is
\[
       2\lambda+\frac{\tau^2}{2}(1+x^2)+o(\lambda+\tau^2)>0
\]
uniformly. Thus a small quarter-circle in the parameter from $-\lambda_0$ to $i\lambda_0$ works. The entire opening margin is verified here, even when $\lambda$ is much smaller than $\tau^2$.

**Full imaginary segment.** Put $S=\sqrt{1+\tau^2}$, $g=1/(1-\tau^2)-\epsilon\tau^2 S$, $a=1-i\tau g$. Then $g\ge1$. Writing out the imaginary and real parts of $(\gamma-y)\cdot(\gamma-y)=0$ in that order gives
\[
      S Z=1+X/g,\qquad
      r^2=1+\tau^2g^2+2b X,\qquad b=1/g+\tau^2g.              \tag{R3}
\]
The least distance of the characteristic circle from the origin is $|a|(S-\tau)$. Indeed the plane has normal proportional to $(1,0,-g S)$ and center $(\tau^2g,0,S)$. Of the two ends in the $X,Z$ plane, the nearer one is $( -\tau g(S-\tau),0,S-\tau)$; equivalently minimize $X$ in (R3). Therefore
\[
       r\ge\frac{\sqrt{1+\tau^2g^2}}{S+\tau}>\frac{62}{100}.
\]
For $\tau\le7/10$ use $S/(S+\tau)$, and for larger $\tau$ use $g\ge 100/51-\sqrt2/200$ and $S+\tau<2.415$.

Set $r_s=\sqrt{1+s^2}+s$. The positive root $r$ of (R3) strictly exceeds $r_s$. To see this, use $r_s^2-2sr_s=1$ and compare
\[
        \tau^2g^2+2(b-1)s r_s>0.
\]
For $s\ge0$ use $b-1=\tau^2(g-1)+\epsilon\tau^2 S(1-\tau^2)/g\ge-\tau^2/100$ and $r_s<2.415$. For $s<0$ use $b-1\le \tau^2g$ and $2|s|r_s=1-r_s^2<1$. For $s\ge0$ we have $r_s\ge K(s)$ directly. For $-1/2\le s<0$ divide $r_s-K(s)$ by $s^2$ to obtain
\[
     (1+\sqrt{1+s^2})^{-1} - \frac{|s|}{1+s^2}-\frac{|s|}{100}>0 .
\]
For $-1\le s\le-1/2$ we have $K(s)\le .61$. This covers every circle point. Finally $\gamma\cdot\gamma=a^2$ and $|\gamma|^2=|a|^2(1+2\tau^2)$, with $|a|\to\infty$. The previous lemma applies.

**Template check.** Write $u=(u_1,u_2,u_3)\in S^2$, $t=u_1$, and
\[
 h/r_0=t/(1+t^2)+\varepsilon t^3u_3+\delta t^4u_2,\qquad m=r_0.
\]
It is odd under the prescribed half-turn, with $.49|t|\le |h|/r_0\le .51$ and the sign of $t$. The radial graphs are smooth embedded spheres, radii at least $.49r_0$. The materials contain the origin, are star-shaped with connected exteriors, and have volume asymmetry
\[
  |A\triangle B|=\int_{S^2}\left(2r_0^2|h|+\tfrac23 |h|^3\right)dS
                    \ \ge\ 1.96\pi r_0^3.
\]
Their common exterior is connected by the outward radial rays. The two transverse sheets have normal dot product zero on $t=0$, including the poles, since $|\nabla_{S^2}h|=r_0$ there. The difference room over $t>0$ is a product of the open hemisphere with an interval in the fiber coordinate $(r-m)/h$. The linear vanishing of $h$ makes the local wedge at the edge Lipschitz. The envelope is the Lipschitz graph $m+|h|$. After scaling $r_0$ to one, $B$ satisfies (R1) and the arc (R2) for $\epsilon=\varepsilon$ is part of the exposed $A$ wall for $t<0$. The proof therefore acts on an actual admissible nonsymmetric pair and does not require any effective smallness of $k$.
