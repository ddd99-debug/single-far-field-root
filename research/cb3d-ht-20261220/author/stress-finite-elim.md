# Stress test of B-allfinite: eliminating the radius and taking the top angular degree

Author-side countercheck of the finite angular **total-field** argument. No independent verification was submitted. The first radial descent has a genuine cancellation. The replacement by the complex angular limit and a resultant survives the following tests.

## 1. Precise conclusion

Let $X,Y$ be real Helmholtz solutions at unit frequency on $r>0$, each a finite spherical harmonic expansion about the origin. Equivalently one can start in an outer annulus and use the finite radial expressions at positive radii. Suppose both vanish on the whole smooth positive nonconstant graph $r=\rho(\omega)$, $\omega\in S^2$. If at least one field is nonzero, label a field of maximal angular degree $N$ by $X$. Then there are real spherical harmonics $P,Q$ of degree $N$, with $P$ nonzero and $Q$ possibly zero, satisfying
\[
                P(\omega)Y(r,\omega)=Q(\omega)X(r,\omega)
                \qquad\text{for all }r>0.
\]
This is an identity without exceptions at common zeros. It gives a quotient only where the chosen denominators are nonzero.

If both fields are invariant under $R(x,y,z)=(-x,-y,z)$ and
$h=(\rho\circ R-\rho)/2$ has a regular connected zero circle, then $X,Y$ are real linearly dependent. In this last argument it suffices that one regular compact connected component be carried to itself by $R$.

Use $t=1/r$ and, for $H=X,Y$, write
\[
 rH=e^{ir}A_H(t,\omega)+e^{-ir} A_H^\sharp(t,\omega),\qquad
 A_H=\sum_{\ell=0}^N a_{\ell,H}(\omega)P_\ell(t),\qquad
 P_\ell(t)=\sum_{j=0}^\ell\frac{(\ell+j)!}{j!(\ell-j)!}
                                    \left(\frac{it}{2}\right)^j.
\]
Here $a_{\ell,H}$ is a complex homogeneous harmonic polynomial of degree $\ell$ restricted to $S^2$. The symbol $\sharp$ conjugates coefficients, **leaving the variables fixed**. On real variables it takes the complex conjugate of the value. In particular $P_\ell^\sharp(t)=P_\ell(-t)$. The two radial functions $e^{\pm ir}P_\ell(\pm1/r)$ solve $u''+(1-\ell(\ell+1)/r^2)u=0$ by substitution, and their Wronskian is $-2i$ by taking $r\to+\infty$. Hence they are a basis and the reality convention is justified.

## 2. Failure of the proposed adjacent-coefficient descent

For $\ell\ge1$ the next coefficient of $P_\ell$ divided by its leading coefficient is
\[
 \frac{(2\ell-1)!\,i^{\ell-1}}{(\ell-1)!\,2^{\ell-1}}\,
 \frac{\ell!\,2^\ell}{(2\ell)!\,i^\ell}=-i.
\]
Thus $P_N(t)P_m(-t)$ and $P_m(t)P_N(-t)$ *both* have zero coefficient at $t^{N+m-1}$ when $N,m\ge1$. Angular parity cannot give two independent equations out of these coefficients. The calculation at $m=0$ would not repair the preceding steps. No such descent is used below.

## 3. Obtaining the polynomial determinant identity from a smooth graph

A nonconstant graph as in §1 cannot have a constant open patch. Suppose $\rho=c$ on such a patch. By analytic continuation $X(c,\cdot)=0$ on the whole sphere. Locally at the sphere write $X=(r-c)F$ with $F$ real analytic. Take a point of the boundary of $\operatorname{int}\{\rho=c\}$, which is nonempty since the interior is nonempty and proper. All derivatives of $\rho-c$ vanish there by approach through the constant interior. The same point is in the closure of $\{\rho\ne c\}$, since otherwise it would be interior to the level set. On this latter open set $F(\rho(\omega),\omega)=0$ near the point. Consequently all derivatives of this composition vanish at that point and agree there with those of $F(c,\cdot)$ by flatness of $\rho-c$. Analyticity gives $\partial_rX(c,\cdot)=F(c,\cdot)=0$ globally. The zero Cauchy data contradict the nonzero $X$. This step uses smoothness at the transition and does not require analytic continuation of the graph.

Also $A_X(1/\rho(\omega),\omega)$ cannot vanish identically on the graph. Otherwise $e^{ir}A_X/r$ would be an outgoing Helmholtz solution with zero Dirichlet data on a complete smooth star-shaped wall, hence zero in its exterior. Its far-field coefficient $\sum_\ell a_{\ell,X}$ would vanish, and orthogonality of different degrees would give $X=0$. Thus there is an open patch where $A_X$ is nonzero on the graph, and within it a point of nonzero differential of $\rho$ by the preceding paragraph.

On the graph,
\[
        D=A_X A_Y^\sharp-A_Y A_X^\sharp=0,\qquad
        e^{2ir}A_X+A_X^\sharp=0.
\]
Assume for contradiction that $D$ is not identically zero as a polynomial in $t$ with angular polynomial coefficients restricted to the sphere. Use real stereographic coordinates $(u,v)$ near the chosen point, interchanging them so $\partial_u\rho\ne0$ on an open rectangle where $A_X$ is nonzero on the graph. In these coordinates $D(1/r,\omega(u,v))$ is rational. After clearing denominators its numerator is a nonzero polynomial, as follows also by analyticity on the sphere. Choose $v=v_0$ in this rectangle so that specialization leaves a nonzero polynomial in $(r,u)$. The excluded values lie in the common zeros of its coefficients as a polynomial in $(r,u)$, a finite set. The graph on this slice can be written $u=u(r)$ over an open real interval.

Some irreducible factor $D_0(r,u)$ of the specialized numerator over $\mathbb C$ vanishes on a subinterval of this branch. Indeed the finitely many closed zero sets cover the interval. This factor depends on $u$, since $r$ varies, and is irreducible in $\mathbb C(r)[u]$ by primitivity. Write the second equation with denominators cleared as $e^{2ir}C(r,u)+B(r,u)=0$, with polynomial $C$ nonzero at every graph point under consideration. It follows that $D_0$ does not divide $C$ in $\mathbb C(r)[u]$. Consequently
\[
       \operatorname{Res}_u(D_0,E C+B)\in\mathbb C(r)[E]
\]
is nonzero. For example, the product over the roots of $D_0$ in an algebraic closure has a nonzero coefficient of the highest power of $E$ because no root of $D_0$ is a root of $C$. On the subinterval this resultant vanishes at $E=e^{2ir}$, apart from at most finitely many exceptional values of $r$. After clearing denominators this gives a nontrivial identity $\sum_{j=0}^M p_j(r)e^{2ijr}=0$ with polynomial coefficients, hence an entire identity. At $r=-is$, $s\to+\infty$, division by $e^{2Ms}$ would make the highest nonzero polynomial $p_M(-is)$ tend to zero, impossible. This proof required neither a smooth algebraic branch theorem nor nonvanishing of $A_X$ on every part of the wall. We conclude $D\equiv0$.

## 4. Coprimality from complex directions at infinity

Let $K$ be the complex rational function field of the angular sphere, equivalently $\mathbb C(u,v)$ in a stereographic chart. The preceding identity holds in $K[t]$. If $N=0$ both $A_X$ and $A_X^\sharp$ are nonzero constants. For $N>0$ we claim
\[
             \gcd_{K[t]}(A_X,A_X^\sharp)=1 .
\]

Set $q(x)=x_1^2+x_2^2+x_3^2$ on complex variables with its bilinear dot product. Neither $H=a_{N,X}$ nor $H^\sharp$ vanishes identically on the cone $q=0$. Here is an algebraic verification. A polynomial vanishing on that cone is divisible by $q$, as one sees by dividing in $x_3$ and evaluating the linear remainder at the two distinct roots for generic $(x_1,x_2)$. A nonzero homogeneous harmonic polynomial cannot be divisible by $q$. If $H=q^p G$ with $p\ge1$ maximal and $G$ homogeneous of degree $d$, then
\[
  \Delta H=q^{p-1}\left(2p(2d+2p+1)G+q\Delta G\right)
\]
would force $q\mid G$. Since $q$ is irreducible over $\mathbb C$ (a product of two linear forms has quadratic rank at most two), there exists a nonzero $n$ with $q(n)=0$ and $H(n)H^\sharp(n)\ne0$. Otherwise $q$ would divide that product.

Take $c=\overline n/(2n\cdot\overline n)$ and $\omega(s)=s^{-1}n+sc$. We have $q(c)=0$, $2n\cdot c=1$, and $q(\omega(s))=1$ identically for $s\ne0$. Coefficientwise as $s\to0$,
\[
 \begin{split}
   s^N A_X(t,\omega(s))&\longrightarrow H(n)P_N(t),\\
   s^N A_X^\sharp(t,\omega(s))&\longrightarrow H^\sharp(n)P_N(-t).
 \end{split}
\]
Both limits have full degree $N$. In the second evaluation the argument is the same $\omega(s)$, not its conjugate.

The two radial polynomials have no common complex root. They equal one at zero, and a common nonzero root $t_0$ would make the Wronskian of the two radial solutions zero at $r=1/t_0$. Its value is identically $-2i$ on $\mathbb C\setminus\{0\}$ by the ODE and §1. Hence the limiting degree-$(N,N)$ resultant is nonzero. The resultant is a polynomial in the coefficients, so it is nonzero on the scaled pair for sufficiently small $s\ne0$ and thus also on the original pair there. Its restriction to the complex sphere cannot be the zero element of $K$. Indeed the complex stereographic chart covers a dense open subset of that sphere, so a polynomial identity on this chart extends to the whole sphere. This proves the claim.

By $D=0$ and the claim, $A_X$ divides $A_Y$ in $K[t]$. Since $\deg_t A_X=N\ge\deg_t A_Y$, we have $A_Y=C A_X$ for $C\in K$. The determinant implies $C=C^\sharp$. Comparison of the leading coefficients gives $a_{N,Y}=C a_{N,X}$, including the possibility $C=0$. Choose a constant complex unit $\gamma$ for which $P=\Re(\gamma a_{N,X})$ is nonzero on the real sphere and put $Q=\Re(\gamma a_{N,Y})$. Then $Q=C P$ in $K$ and both are real harmonics of degree $N$. The identities $P A_Y=Q A_X$ and $P A_Y^\sharp=Q A_X^\sharp$ hold globally as polynomial identities restricted to the sphere, including the zero loci of the coefficients. Adding their radial waves proves §1. In fact comparing descending powers of $t$ *after* this step gives $P a_{\ell,Y}=Q a_{\ell,X}$ for every $\ell$, since the $P_\ell(t)$ have distinct degrees.

## 5. From a rational angular ratio to the invariant crossing

Suppose $X,Y$ are $R$-even. The uniqueness of the finite angular and radial decompositions makes all their coefficients, in particular $P,Q$, $R$-even. On the unit sphere write
\[
              J=P\nabla Q-Q\nabla P .
\]
The gradients in this section are spherical. Since both harmonics have the same eigenvalue, $\operatorname{div}J=0$.

We first justify $J\cdot\nabla\rho=0$ even at degenerate radial roots. Where $P\ne0$ set $F=Q/P$. Apply $\Delta_{\mathbb R^3}+1$ to $Y=FX$ to obtain
\[
             2\nabla F\cdot\nabla_\omega X+X\Delta_{S^2}F=0
\]
after multiplying by $r^2$. On the wall, $\nabla_\omega X=-(\partial_r X)\nabla\rho$ and $X=0$, so $(\partial_r X)J\cdot\nabla\rho=0$. The radial derivative cannot vanish on an open patch of that wall, for this would also give zero gradient by the graph equation and hence zero Cauchy data on the smooth patch. Extension by zero across the patch solves the same equation weakly, which by interior analyticity would give $X=0$. Also the zero set of $P$ has empty interior. Thus the asserted identity holds by density and continuity. Rotating it gives $J\cdot\nabla(\rho\circ R)=0$ and hence $J\cdot\nabla h=0$.

Take a collar of the regular invariant zero circle of $h$, with connected nearby levels there. Such an invariant collar is obtained by flowing the circle for small positive and negative times with $\nabla h/|\nabla h|^2$, whose pushforward by $R$ changes sign. Let $\mathcal J$ denote rotation by $\pi/2$ in each oriented tangent plane. Since $\nabla h\ne0$ there,
\[
                    J=f\,\mathcal J\nabla h.
\]
The coefficient $f$ is smooth. Both $J$ and $\mathcal J\nabla h$ are divergence free, so $f$ is constant on each connected level. In the collar this means $f=\lambda(h)$ for a smooth one-variable function. The map $R$ preserves orientation and carries $J$ to itself, while $h\circ R=-h$. Thus $\lambda(-s)=-\lambda(s)$. In particular $J=0$ on the circle.

If $P$ or $Q$ is nonzero somewhere on the circle, on a short arc a quotient has zero gradient and is constant along that arc. The corresponding linear combination of $P,Q$ has zero value and normal derivative there. The common spherical eigenvalue equation and zero extension across the arc imply global dependence, by the same Cauchy uniqueness argument. Otherwise both vanish everywhere on the circle. Write $P=hp_1,\ Q=hq_1$ with smooth coefficients in the collar. Then
\[
                 J=h^2(p_1\nabla q_1-q_1\nabla p_1).
\]
So $\lambda(s)=O(s^2)$, and smooth oddness gives $\lambda(s)=O(s^3)$. Division by $h^2$ off the circle and continuity give $p_1\nabla q_1-q_1\nabla p_1=0$ on it. There is a short arc where $p_1\ne0$, since otherwise $P$ would have zero Cauchy data. On that arc $q_1/p_1$ is a constant $c$. Therefore $Q-cP$ vanishes with its normal derivative on the arc, proving global dependence again.

Because $P\not\equiv0$, the final relation is $Q=cP$ for a real $c$ and $Y=cX$ globally. This proof needs the connected invariant component to force the **same** $\lambda$ at opposite signed levels. It does not impose a uniform vanishing order or assume the zero graph analytic.

## 6. Scope checks

* Without nonconstant radius the first conclusion can fail. The independent radial combinations at different angular degrees that vanish at one fixed sphere need not have an $r$-independent ratio. For example take $X=\sin(r-c)/r$ and $Y$ a degree-one harmonic times a nonzero degree-one radial mode with a zero at $c$. Their radial functions cannot be proportional because the radial equations differ.
* The nonconstant graph by itself gives the angular ratio. Real linear dependence uses the invariant seam and the equal angular eigenvalue in §5.
* A finite angular **total** is not the same as the prescribed incident plane plus a finite outgoing correction. The latter is addressed separately by the historical R132 obstruction. A physical plane total necessarily has infinitely many angular degrees, as its incoming part cannot be cancelled by an outgoing field. For instance a finite total minus a finite linear combination of its radial outgoing parts has only finitely many incoming degrees, whereas every plane-wave Legendre degree is nonzero as a radial function. An outgoing correction cannot remove the incoming part of any such nonzero regular degree. This stress test does not pass the resultant identity to an infinite expansion or claim the full physical half-turn problem solved.

## 7. Check against the stronger local formulation in finite.md

The final order of the arguments in finite.md makes §3 above shorter. Section 4's coprimality proof up to and including the nonzero resultant uses no graph whatsoever. Thus on a smooth patch with nonzero radius differential one may restrict to the nonempty open subset where the angular resultant is nonzero. There $A_X$ cannot vanish at the **real** graph radius, since $A_X^\sharp$ would vanish there as well. Sections 3–4 now go through on that open subset alone. The full-graph flatness and exterior uniqueness arguments are independent checks for the original closed-graph formulation. The alternative use of the square-free polynomial in finite.md is valid off the finitely many exceptional parameter values indicated there.

For the reversing symmetry at an $R$-fixed regular seam point one may also localize §5. Take a product chart of the submersion $h$ at the fixed point. Its short local levels are connected, so the multiplier is $\lambda(h)$ there. Shrink around the fixed point so that its image under $R$ stays in the initial chart. Comparison at a point and its rotation gives $\lambda(-s)=-\lambda(s)$ on a smaller interval about zero. The same arc arguments apply. Equation (82) of finite.md is consistent with the direct boundary Cauchy test in §5, since
\[
  2\nabla (Q/P)\cdot\nabla_\omega X
        +X\Delta_{S^2}(Q/P)
      =\frac{2}{P}\,J\cdot\nabla_\omega(X/P).
\]
The direct test in §5 gives the requisite tangency without following the zeros along a flow. The Cauchy uniqueness used there is local on any smooth wall patch. No dependence on a closed invariant level is necessary in the fixed-point case.
