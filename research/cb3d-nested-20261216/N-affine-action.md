# N438. Rigidity even after an affine change in the pressure primitive

Use N436a with its corrected $c=b+xb'/2$, and all notation there. On two inverse charts of the measured demodulated field, let the action gradients satisfy
\[
                    F_2(\alpha)-F_1(\alpha)=B\alpha+m
\]
on an open set, with $B$ a constant real matrix and $m$ a constant vector. Then $B=0$. Thus by N436a the charts have equal radii and differ at most by axial translation. This includes coincidences of the *trace-free parts* of the action Hessians up to fixed matrices, since a scalar multiple of $I$ that is a Hessian in two variables must have constant multiplier by commuting derivatives.

## 1. Two local algebraic alternatives

The matrix $B$ must be symmetric. Use the first chart with $Y=K I-A=r C$ and let $K+t$ be the other squared radius. Necessarily
\[
 (\operatorname{tr}Y-1)t-\operatorname{tr}((\operatorname{cof}Y)B)+\det(tI-B)=0,\qquad
 \operatorname{div}\left[
 \big(rI+J X^{-1}(tI-\operatorname{cof}B)X^{-t}\big)
                  \nabla\log(K+t)\right]=0 .                                  \tag{1}
\]
This uses the affine linearity of cofactor for two-by-two matrices and the pullback in N436a. Denote the quadratic in $t$ by $Q$. Its discriminant does not vanish identically since in the real distant cone of §2 below $\operatorname{tr}Y$ has order $R^2$ and $\|Y\|=O(R^2)$. Clear denominators using $J$ to see this in the connected positive-radius exterior. Thus on a nonempty subpatch the original root is simple. Implicit differentiation twice in (1), with denominators $Q_t$, $K+t$ and powers of $J$ cleared, gives a polynomial in $t$ with analytic coefficients. The product of its two values at the two roots, after further clearing powers of $J$, is analytic everywhere and vanishes on the patch. It vanishes identically. On a connected distant cone with $J\ne0$, $K+t\ne0$ at either root and analytic distinct roots, at least one fixed choice of the two satisfies the divergence identity throughout. This uses real analytic uniqueness on the cone. It suffices to use the gradient divided by the argument, also when the latter is negative.

## 2. Distant cone and the larger correction

Retain the open angular interval of N436a §2 where $bc d\ne0$ and use smaller closed subintervals. Denote the rapid phase by $\phi=Rx$. Write $e_1=v/|v|$ and $e_2=u/|v|$ in the meridian; this pair is positively oriented. For the value plane let $V=i e^{i\phi} a/|a|$, $W=iV$. By the differentiated outgoing expansion $X$ has largest singular value $\sqrt{2xb}/R+O(R^{-2})$ and smaller singular value comparable to $R^{-2}$. In oriented singular frames it is diagonal with first entry positive and second signed. The spatial frame is $(e_1,e_2)+O(R^{-1})$ and the value frame is $(V,W)+O(R^{-1})$. Indeed the leading rank-one matrix is $|a|Vv^t/R$, and the two eigenvalues of $R^2 X^t X$ have a fixed gap. After removal of the common target rotation by $\phi$, these matrices and frames have ordinary symbol expansions in $1/R$ with smooth angular coefficients. Equivalently all products below have expansions with smooth periodic coefficients in $\phi$, and differentiating in space costs at most one order-zero factor on the oscillating coefficients. These claims follow by the convergent compact-source expansion on a smaller angular interval. The unrotated symmetric spatial products in N436a are independent of the rapid phase.

Put $D=K+1-\operatorname{tr}Y$ as in N436a. In particular $\operatorname{tr}Y=R^2(2H/c)+O(R)$ is separated from zero at that scale. The roots of $Q$ are
\[
 t_s=B_{VV}+O(R^{-1}),\qquad t_l=1-\operatorname{tr}Y+O(1).
\]
Indeed in the singular value frame $Y$ has its first entry of order one and second of order $R^2$, so dividing by $\operatorname{tr}Y$ gives the first expression, and the sum of roots gives the second. These expansions have the same derivative convention by the simple limiting equations. Both squared-radius expressions have order $R^2$ in absolute value since $d\ne0$ and $\tau>0$.

For $t_l$ the leading divergence is exactly that for $D$ in N436a §2. In detail the conductivity changes by $O(R)$ with first derivatives $O(R)$, and the gradient of $\log|D|$ is $O(R^{-1})$. The additional log gradient from $K+t_l=D+O(1)$ has the form $R^{-2}g(\theta,\phi)v+O(R^{-3})$ with bounded smooth periodic $g$. The original order-$R^3$ conductivity is a multiple of $uu^t$ at leading order and kills $v$. Thus the entire flux difference and its first derivatives are $O(1)$. The order-$R$ divergence still forces (4) in N436a. That contradiction rules out this root on the cone.

## 3. The small correction

Write $B_{VW}=V^t B W$, with real target columns. The extra matrix in (1) for $t_s$ is
\[
 J X^{-1}(t_s I-\operatorname{cof}B)X^{-t}
          =B_{VW}(e_1e_2^t+e_2e_1^t)+O(R^{-1}).
\]
For the second diagonal entry one needs more precision than just the leading value of $t_s$. In the **actual** singular frames the first equation (1) gives $t_s-B_{11}=O(R^{-2})$ since $Y_{22}$ has order $R^2$ and all other terms after this grouping are bounded. The second diagonal in the displayed pullback multiplies that difference by the signed singular value ratio $O(R)$, the first multiplies a bounded term by $O(R^{-1})$, and the off-diagonal multiplier is exactly one.

With $e_r$ the cylindrical radial unit vector, the leading flux is $2e_r$. The $R^{-1}$ term comes from
\[
 \frac{2B_{VW}}r v+
 \frac{2B_{VW}}r(e_1 e_2^t+e_2 e_1^t)e_r .
\]
In the first term use $\partial_\phi B_{VV}=2B_{VW}$. All other flux errors and their first derivatives are $O(R^{-2})$. The scalar product of this correction with $v$ is $6x B_{VW}/r$, since $u\cdot e_r=x$ and $v\cdot v=2x$. Thus vanishing divergence gives
\[
             (6x/r)\,\partial_\phi B_{VW}=O(R^{-2}).
\]
Take any fixed interior angle and sequences approaching infinity with arbitrary fixed $\phi$ modulo $2\pi$. Consequently $\partial_\phi B_{VW}=0$ for all rotations. This requires $B=\beta I$ for a real constant $\beta$.

Now write $t_s=\beta+\delta$. The true quadratic reduces to
\[
       \delta^2+(\operatorname{tr}Y-1)\delta=\beta,\qquad
       \delta=\frac{\beta c}{2H R^2}+O(R^{-3}).
\]
No rapid phases remain, including in the derivatives of the remainder. The flux is
\[
 (rI+\delta L)\nabla\log(K+\beta+\delta)
      =2e_r+\frac{\beta}{R^2\tau^2}(u-2e_r)+O(R^{-3}).
\]
Here $\delta L(2e_r/r)$ contributes the $u$ term using $H=xb$. In polar components $u-2e_r=-\tau e_R-(1+\cos\theta)e_\theta$. The second term therefore has divergence
\[
              \frac{\beta}{R^3}\left(\frac1\tau+\frac{\tau}{x^2}\right).
\]
The error now has divergence $O(R^{-4})$. It follows that $\beta=0$, finishing the proof.

This test concerns a prescribed affine difference on an open family of inverse values. It does not promote two zero traces, a single scalar projection, or an isolated two-component intersection to such a family.
