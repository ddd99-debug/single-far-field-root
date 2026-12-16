# NFA53-9. Direct finite boundary order for the scalar derivative boxes

This supplies the one-body boundary facts used in §1 of NFA53-8 directly, so that step need not assume a pressure order theorem from an audit. Only a fixed smooth body and its nonzero Helmholtz solution with full zero Dirichlet trace are involved. There is no uniform order bound here.

Take a real nonzero component of $U$ near any wall point. Such a component exists and is not identically zero on any open fluid-side patch by connectedness and the nonzero plane at infinity. Use smooth boundary coordinates and signed normal distance, with the metric Euclidean at the point. The divergence form has real symmetric leading matrix $A$ and scalar zeroth term $b$ with $A(0)=I$, $A$ uniformly positive. The mixed normal-tangential entries vanish in these coordinates. Extend the field oddly in the normal coordinate, and $A,b$ evenly. The extended real function $v$ solves
\[
                      \operatorname{div}(A\nabla v)+b v=0 .
\]
The extended coefficients are Lipschitz, the extension is $C^1$ with bounded piecewise second derivatives, and the conormal fluxes agree across the plane. These statements follow from the zero trace, continuous normal derivative of the odd extension and the even block-diagonal coefficients. In particular the divergence identities below can be integrated separately in the two half balls, where the interface terms cancel.

Write $n=3$, $\nu=X/|X|$, $\mu=\nu^t A\nu$, $Y=A X/\mu$. Then $\mu=1+O(|X|)$ has bounded derivatives off the origin on either side, $Y=X+O(|X|^2)$, $DY=I+O(|X|)$ and $Y\cdot\nu=r$ on $\partial B_r$. Put
\[
 H(r)=\int_{\partial B_r}\mu v^2,\quad
 I(r)=\int_{B_r}\nabla v\cdot A\nabla v,\quad
 D(r)=I(r)-\int_{B_r}b v^2
     =\int_{\partial B_r}v\,\nu^t A\nabla v .
\]
The elementary bound $\int_{B_r}v^2\le C(rH+r^2 I)$ follows by integrating $\operatorname{div}(X v^2)$ and absorbing the mixed term. Hence $D\ge I/2-CrH$ at small radii. If $H=0$ at any such radius then $D=0$ too, forcing $I=0$ and vanishing on a ball, impossible. Thus all quotients below are well defined.

Differentiation on the spheres gives
\[
 H'=(n-1)H/r+2D+O(H).
\]
Indeed after substituting the conormal for $\mu\partial_\nu v$, the remaining tangential vector $A\nu-\mu\nu=O(r)$ has bounded tangential divergence, so the error is bounded by $C H$ after integration by parts. For the second identity apply divergence to
\[
         (\nabla v\cdot A\nabla v)Y-2(Y\cdot\nabla v)A\nabla v .
\]
The second derivative terms cancel, leaving $(n-2)\nabla v\cdot A\nabla v+O(r)|\nabla v|^2+2b v Y\cdot\nabla v$. The boundary flux is $r I'-2r\int_{\partial B_r}(\nu^t A\nabla v)^2/\mu$. The last interior term is bounded after integration by $C(r I+\int v^2)$ for small $r$ by Cauchy–Schwarz. Subtract the zeroth term in $D$ and its boundary derivative to get
\[
       rD'=(n-2)D+2r\int_{\partial B_r}(\nu^t A\nabla v)^2/\mu
                       +O(r I+r H).
\]
The identities hold at least almost everywhere with all functions locally absolutely continuous at positive radius. With $N=rD/H$ one has $N\ge-Cr^2$. Cauchy–Schwarz in the formula for $D$ cancels the potentially negative quadratic term in $N'$, giving
\[
                   N'\ge -C(1+N)
\]
at sufficiently small radii, using $I\le2D+Cr H$ with adjusted constants. Thus $N$ is bounded above toward zero by its value at one fixed small radius and a fixed constant. Integrating the identity for $H'$ gives $H(r)\ge c r^M$ for some finite $M$. A flat full jet on the original side would give decay faster than every power by Taylor's formula and reflection, a contradiction.

If every surface derivative of the complex pressure vanished, the Dirichlet trace and the equation in normal coordinates would successively force all normal and tangential derivatives to vanish. Therefore the complex pressure has finite order at every zero on the surface. On an axial body this is finite order along the generating curve as well, including signed meridians at poles by smooth rotational invariance. Each pressure zero is then isolated, and compactness gives finitely many. This proves the items needed in NFA53-8 without using any historical uniform result.