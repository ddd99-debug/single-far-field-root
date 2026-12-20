# Local analytic estimates for the single pressure law

This companion proves Facts I and II of mirror-phase-rigidity.md. We use compactly supported changes of variables, Fourier estimates at a half-space and the analytic implicit function theorem in Hilbert spaces. Only a left inverse of the linearized equations is needed. In the tangential case the physical derivative along the flow is included as a separate field, and the extra boundary vanishing order of the difference is used in the norms.

## 1. Local systems and normalization

In Fact I let $A,Z$ be smooth up to the actual wall from one side and solve
$$
     L_1 A=0,\qquad L_2 Z+B\cdot\nabla A+b_0 A=0,
             \qquad A=Z=\nabla Z=0\ \text{on the wall}.            \tag{E1}
$$
Here and throughout, coefficients are analytic on a full neighborhood. The two second-order scalar operators have the same positive definite principal part. By an affine change put the point at the origin, principal part $\Delta$ there, and the fluid above a graph $x_3=f(x')$, $f(0)=0$, $Df(0)=0$, $x'\in\mathbb R^2$. The hypotheses are $q=A_3(0)\ne0$ and $B_3(0)\ne0$. We prove the graph is analytic at the origin. In particular $Z_{33}(0)=-B_3(0)q$, since all first derivatives vanish along the wall and every Hessian component with a tangent argument is zero there.

In Fact II fix the coordinates of that statement with $P(0)=I$, $x'=(s,y_1)$, $x_3=y_2$ and fluid above $x_3=f(y_1)$, $f(0)=f'(0)=0$. Let
$$
 L=\partial_s^2+\rho(y)^{-1}\operatorname{div}_y(\rho(y)P(s,y)\nabla_y),
 \qquad L_*=\rho(y)^{-1}\operatorname{div}_y(\rho(y)\partial_s P(s,y)\nabla_y).
$$
By differentiating $LA=0$ in the interior with $C=A_s$, we have the system
$$
      LA=0,\qquad LC+L_* A=0,\qquad LZ+2C=0.                    \tag{E2}
$$
On the product wall $A=C=0,\ Z=\nabla Z=0$, since $s$ is tangential. Also $D^2 Z=0$ there. Indeed all Hessian terms with a tangent argument vanish and the equation fixes the remaining term. Write
$$
 q=A_3(0)\ne0,\quad q_s=C_3(0),\qquad D=\partial_s P(0).
$$
Assume
$$
             \left(D_{12},\ q_s+\tfrac14(D_{22}-D_{11})q\right)
                        \ne(0,0).                               \tag{E3}
$$
We prove the graph is analytic at the origin. In this system the subscripts on $D$ refer to the two $y$ variables. We will solve estimates for the three independent fields in (E2) without imposing $C=A_s$ on comparison unknowns. The actual fields do satisfy that identity.

For both systems let $z=(x',t)$ denote coordinates on a half-ball $t\ge0$, initially mapped by
$$
            X_0(z)=(x', f(x')+t)
$$
where in (E2) $f(x')=f(y_1)$. Choose an integer $m\ge8$. The extra number of Sobolev derivatives used for $Z$ is $a=1$ in (E1), $a=2$ in (E2). The true $Z$ has zero derivatives of orders $0$ through $a$ on the wall in either case.

## 2. Constant half-space estimates

Use the Fourier transform in $x'$ with variable $\xi$, $r=|\xi|>0$, and write $P_r=\partial_t^2-r^2$. We omit hats when working at one frequency. For a half-line function put
$$
           |u|_j=\sum_{\ell=0}^j r^{j-\ell}
                         \|\partial_t^\ell u\|_{L^2(0,\infty)} .
$$
If $u(0)=0$, then for $j\ge2$
$$
                         |u|_j\le C_j |P_r u|_{j-2}.              \tag{E4}
$$
At $j=2$ this follows from
$\|P_r u\|_2^2=\|u''\|_2^2+2r^2\|u'\|_2^2+r^4\|u\|_2^2$, with $\|\ \|_2$ denoting the ordinary $L^2$ norm. Higher orders follow by differentiating $u''=P_r u+r^2u$ and induction. Also $|c e^{-rt}|_j\le C_j r^{j-1/2}|c|$. Thus (E4) can be applied with an added term $C_j r^{j-1/2}|u(0)|$ for a general trace. We shall use
$$
        \int_0^\infty e^{-rt} P_r u\,dt=-u'(0)-r u(0).
                                                                    \tag{E5}
$$

### Fact I

Write $p,z_1$ for the linearized fluid unknowns and $h$ for the graph change. Freeze all indicated coefficients at zero and put
$$
 \begin{split}
   F&=P_r p,\qquad G=P_r z_1+(i B'\cdot \xi+B_3\partial_t)p,\\
   e&=p(0)+qh,\qquad g=z_1'(0)-B_3 q h,\qquad z_1(0)=0 .
 \end{split}
$$
Here $B'$ denotes the tangential vector. We claim
$$
 |p|_m+|z_1|_{m+1}+r^{m-1/2}|h|
  \le C\big(|F|_{m-2}+|G|_{m-1}+r^{m-1/2}(|e|+|g|)\big).          \tag{E6}
$$
Let $p_0=-qh e^{-rt}$. The difference $p-p_0$ costs at most $C(|F|_{m-2}+r^{m-1/2}|e|)$ in the norm $|\ |_{m}$. In (E5) for $z_1$ use $G$, subtract the contribution of $p-p_0$ in the coupling, and use the leading $p_0$. This gives
$$
 \int_0^\infty e^{-rt}
  \left(G-(iB'\cdot\xi+B_3\partial_t)(p-p_0)\right)\,dt
           =-g-\tfrac q2(B_3+iB'\cdot\xi/r)h .
$$
The coefficient of $h$ has modulus at least $|qB_3|/2$. The cost of the integral multiplied by $r^{m-1/2}$ is bounded by $C(|G|_{m-1}+|p-p_0|_m)$ by Cauchy–Schwarz. This bounds $h$ and then $p$. Apply (E4) to $z_1$ to conclude (E6).

### Fact II

Write $\xi=(\xi_s,\xi_1)$ for the tangential Fourier variable. The normal variable remains $t=y_2$ in the frozen calculation. Use the constant equations
$$
 \begin{split}
 F&=P_r p,\qquad
 H=P_r c_1+\big(-D_{11}\xi_1^2+2iD_{12}\xi_1\partial_t
                                      +D_{22}\partial_t^2\big)p,\\
 G&=P_r z_1+2c_1,\qquad
 e=p(0)+q h,\qquad g=c_1(0)+q_s h,\qquad
 z_1(0)=z_1'(0)=0 .
 \end{split}
$$
The additional boundary row is $i\xi_s h$, since the original graph is independent of $s$. We claim
$$
 \begin{split}
 |p|_m+|c_1|_m+|z_1|_{m+2}+r^{m-1/2}|h|
   \le C\big(&|F|_{m-2}+|H|_{m-2}+|G|_m\\
      &+r^{m-1/2}(|e|+|g|)+r^{m-3/2}|\xi_s h|\big).               \tag{E7}
 \end{split}
$$
In fact with
$$
 \beta=D_{22}r^2-D_{11}\xi_1^2-2iD_{12}\xi_1 r,\qquad
 p_0=-qh e^{-rt},\qquad
 c_0=\left(-q_s-\frac{q\beta}{2r}t\right)h e^{-rt},
$$
the first two principal equations and first two trace rows have zero right-hand sides for the pair $p_0,c_0$. This follows from $P_r(t e^{-rt})=-2r e^{-rt}$. Use (E4) for $p-p_0$ and then $c_1-c_0$ to bound their $|\ |_{m}$ norms by $C(|F|_{m-2}+|H|_{m-2}+r^{m-1/2}(|e|+|g|))$. By (E5) for $z_1$,
$$
 \int_0^\infty e^{-rt}(G-2(c_1-c_0))\,dt
        =-\frac1r\left(q_s+\frac{q\beta}{4r^2}\right)h .
$$
For $\xi_s=0$ the indicated coefficient inside parentheses has real part $q_s+q(D_{22}-D_{11})/4$ and imaginary part $-qD_{12}\operatorname{sgn}(\xi_1)/2$. By (E3) it is nonzero. Compactness of the unit circle gives
$$
             \left|q_s+\frac{q\beta}{4r^2}\right|
                              +|\xi_s|/r\ \ge c_*>0 .
$$
Multiplying the integral by $r^{m+1/2}$ bounds its cost by $C(|G|_m+|c_1-c_0|_m)$ and controls $r^{m-1/2}|h|$ with the additional boundary row. Both $|p_0|_m$ and $|c_0|_m$ cost at most that last quantity times a constant. The remaining $|z_1|_{m+2}$ bound follows from (E4). This proves (E7), including all nonzero tangential frequencies.

By Plancherel the squared integrals of these estimates give homogeneous Sobolev estimates in the half-space. The $|\ |_{j}$ norm after integration is equivalent to the top order derivative norm for integer $j$, and $r^b$ on a boundary function gives $\dot H^b$ in the two tangential variables. The frequency zero set has measure zero.

## 3. Changes of variables with the required derivative counts

All estimates are on a fixed small half-ball of the initial chart, with perturbations supported in a much smaller closed ball of radius $R$ about zero. Use the corresponding flat half-space and full boundary norms by zero extension away from the curved boundary of the chart. Put $h\in H^{m-1/2}(\mathbb R^2)$ supported in the closed disk of radius $R/4$. Let $E h$ be its upper-half-space Poisson extension times a smooth cutoff equal to one on the ball of radius $R/3$ and supported in the ball of radius $R/2$. It has trace $h$. On the fixed chart it satisfies
$$
 \|E h\|_{H^m}+
        \|tD^{m+1} E h\|_{L^2}+\|t^2D^{m+2}E h\|_{L^2}
                          \le C_R\|h\|_{H^{m-1/2}}.                \tag{E8}
$$
For the high frequencies this follows by the multiplier $e^{-rt}$ and
$\int_0^\infty t^{2j}e^{-2rt}dt=(2j)!/(2r)^{2j+1}$, using at most $m+j$ derivatives with weight $t^j$. At low frequencies use the bounded range of $t$. Differentiating the cutoff only lowers the orders required. The dependence of this bound on $R$ will not enter our small-error absorption.

For a tangential parameter $\alpha$ and smooth cutoff $\chi$ equal to one near zero and supported in the ball of radius $R/8$, set
$$
 X=X_{\alpha,h}=(x'+\chi(x',t)\alpha,\ f(x')+t+E h).
 \tag{E9}
$$
In (E1) allow both tangential coordinates to vary. In (E2) take $\alpha=(0,\alpha_1)$, with $s$ fixed. These maps have pointwise invertible differential for sufficiently small parameters and $h$. The physical coefficients extend to a full neighborhood so their compositions make sense even off the true domain.

The unknown fields on the fixed half-ball are the original pullbacks by $X_0$ plus perturbations. Denote the perturbations of $A,C,Z$ by $\dot A,\dot C,\dot Z$, omitting $C$ in (E1). The dots here label unknown increments. Use the following closed Hilbert subspace:
* $\dot A,\dot C\in H^m$ with zero trace.
* $\dot Z\in H^{m+a}$ with normal derivatives of orders $0,\ldots,a$ zero at $t=0$.
* These field perturbations are supported in the closed ball of radius $R$. Include $h$ with the boundary support above as an independent unknown.

Tangential differentiations give all the corresponding zero jets of $\dot Z$ through order $a$. The functions with dots set to zero are the actual fixed pullbacks, with these same trace properties for the full fields. Write the equations (E1) or (E2) after pulling the differential expressions back by (E9), on the full unknown fields just described. Denote the resulting residuals by $\mathcal E$. For (E2) include the additional boundary residual
$$
        (f+h)_s(1+\alpha_1\chi_{y_1})-
                  (f+h)_{y_1}\alpha_1\chi_s
               \qquad(t=0).                                       \tag{E10}
$$
This is the transported condition for independence of the graph from $s$, and only uses the given product property. All residuals vanish at zero. Use as target $H^{m-2}$ for the $A$ and $C$ equations, $H^{m+a-2}$ for the $Z$ equation, and $H^{m-3/2}$ on the boundary for (E10).

We check that these residuals are analytic maps near zero in exactly the stated spaces. On the half-ball use the norms
$$
     \|u\|_{\mathcal A_j}=\|u\|_{H^j}
                +\|tD^{j+1}u\|_2+\|t^2D^{j+2}u\|_2
             \qquad(j=m-2,m-1,m).
$$
Here $D^l$ denotes all derivatives of total order $l$. They define Banach algebras. In the product rule, a derivative of order above $j$ on one factor has enough powers of $t$ and the other factor has order at most one. If neither order exceeds $j$, one is at most $j-2$ and bounded by Sobolev embedding, since $j\ge6$. These arguments apply first in the open half-ball by interior differentiation, then by the weighted bounds up to its edge. The spaces are nested in decreasing order, and differentiation maps the higher to the next lower one. In particular $X$ is analytic into $\mathcal A_m$ by (E8), and $M_i^\gamma$ defined by $(\partial_{x_i}V)\circ X=M_i^\gamma\partial_\gamma (V\circ X)$ in physical and reference coordinates, respectively, is analytic into $\mathcal A_{m-1}$ by matrix inversion about the fixed smooth invertible matrix. Ambient analytic coefficients composed with $X$ are analytic into $\mathcal A_m$ by their local Taylor expansions about the base map. The coefficients of those series, with derivatives through order $m+2$ on the fixed chart, have a geometric bound by analyticity on a neighborhood of the compact image and the chain rule for the fixed smooth map.

For clarity, a physical Hessian pulled back on a reference field $V_0$ has the expression
$$
  M_i^\alpha M_j^\beta
      \big(\partial_{\alpha\beta}V_0-
                (\partial_{\alpha\beta}X^p)M_p^\gamma
                                  \partial_\gamma V_0\big).
$$
Thus the coefficients on second derivatives belong analytically to $\mathcal A_{m-1}$ and those on first derivatives to $\mathcal A_{m-2}$. This suffices directly for the equations of order $H^{m-2}$. For a reference field $Z_0\in H^{m+a}$ with zero derivatives through $a$ at the wall, the two products
$$
     \mathcal A_{m-1}\cdot D^2Z_0,\qquad \mathcal A_{m-2}\cdot DZ_0
                     \quad\text{belong to }H^{m+a-2}
$$
with continuous bilinear estimates. Indeed $DZ_0=O(t^a)$, $D^2Z_0=O(t^{a-1})$ with sup bounds after division by those powers by Taylor and Sobolev embedding. For the first product the only extra case is $a=2$ with $m$ derivatives on the coefficient, costing one $t$ from $D^2 Z_0$. For the second product the cases with $m-1$ derivatives on the coefficient use one $t$ from $D Z_0$ or, when one derivative remains and $a=2$, from $D^2Z_0$. The case of $m$ derivatives requires $a=2$ and uses $t^2$ from $D Z_0$. All other terms use the ordinary product estimates. Zeroth-order coefficients are analytic into $\mathcal A_m$. The $B\cdot\nabla A$ term in (E1) uses only first derivatives of the map and of the $H^m$ field. In (E2) the undifferentiated $C$ belongs to $H^m$. Equation (E10) has the indicated trace regularity. This proves the analytic mapping assertion.

## 4. Linearization and closed range

Differentiate the residuals with respect to the unknown increments and $h$ at $\alpha=0$, all increments zero. Write the linearized variables as
$$
 p=\dot A-(A_3\circ X_0)E h,\qquad
 c_1=\dot C-(C_3\circ X_0)E h,\qquad
 z_1=\dot Z-(Z_3\circ X_0)E h .
 \tag{E11}
$$
The linearized bulk equations are exactly (E1) or (E2) acting on these variables in the fixed chart $X_0$. In fact these are the variations at fixed physical points, composed back with $X_0$. The additional movement of the evaluation point in a residual is its unperturbed gradient times the movement, and the entire unperturbed residual is zero. This calculation may be made pointwise at every $t>0$ by the chain rule and gives the same expressions in the stated spaces. It requires neither extending a physical solution through the wall nor assigning arbitrary perturbations the equations they are to solve.

The change of linearized variables is bounded in both directions in the product norms with $h$ retained. For $z_1$ this follows from (E8) and the smooth coefficient $Z_3\circ X_0$ vanishing to order at least $a$. When more than $m$ derivatives hit $E h$, at order $m+j$ the remaining derivatives on the coefficient leave a factor $O(t^j)$. The first two fields in (E11) use only the ordinary $H^m$ bound. All variables in (E11) retain the support bound.

In (E1) the boundary conditions on these variables are
$$
       p|=-q(x')h,\qquad z_1|=0,\qquad
       \partial_t z_1|=-Z_{33}(X_0(x',0))h ,
       \qquad q(x')=A_3(X_0(x',0)).
$$
At zero these are the trace coefficients in (E6). In (E2) the conditions used are
$$
 p|=-q(x')h,\quad c_1|=-C_3(X_0(x',0))h,\quad
 z_1|=\partial_t z_1|=0.
$$
The additional boundary residual (E10) linearizes to $\partial_s h$. We need no estimate from a second normal derivative row on $z_1$. The zero second derivative of the **reference field perturbation** $\dot Z$ in (E2) was essential in the nonlinear mapping estimate.

We now apply (E6) or (E7) to (E11) in the fixed half-space. The frozen principal parts are exactly those in §2 by normalization and $DX_0(0)=I$. In (E1) retain the first-order coupling in the $Z$ equation as part of the frozen estimate. In (E2) keep the second-order coupling from $L_*$ and the term $2c_1$. For fields supported in the ball of radius $R$ all coefficient differences and lower terms in these estimates cost at most $O(R)$ times the sum of top derivative norms of $p,c_1,z_1$ at orders $m,m,m+a$. Indeed an undifferentiated principal coefficient difference costs $O(R)$ by smoothness. When one or more derivatives hit a coefficient or when a lower-order term is used, the field loses at least one derivative from the corresponding top order, yielding $O(R)$ by Poincaré in a tangential direction. All coefficient bounds here concern only the fixed smooth reference chart and true fields. They are independent of the derivative costs of the cutoffs in (E8)–(E9).

For the trace coefficient differences multiplying $h$ use
$$
   \|(b(x')-b(0))h\|_{\dot H^{m-1/2}}\le C R
                            \|h\|_{\dot H^{m-1/2}}
$$
for each fixed smooth coefficient $b$. Rescale the disk of support to a fixed disk, where the multiplier difference has $C^m$ norm $O(R)$ after multiplication by a fixed cutoff, and use the ordinary fractional Sobolev product estimate, or the half-order difference quotient after $m-1$ differentiations. On functions supported in a fixed disk the inhomogeneous norm is controlled by the top homogeneous norm. For example the Fourier mass in a sufficiently small low-frequency disk is at most half the total by the uniform $L^1$ to $L^\infty$ Fourier bound and the support bound. On its complement the positive power in the homogeneous norm controls $L^2$.

Absorb the indicated errors after taking $R$ sufficiently small. Inhomogeneous norms of the compactly supported variables are then controlled as well. Returning by (E11), the derivative $T$ of the residual map in the unknown Hilbert space $\mathcal X$ of §3, with target $\mathcal Y$ there, satisfies
$$
                   \|u\|_{\mathcal X}\le C_R\|Tu\|_{\mathcal Y}.
                                                                    \tag{E12}
$$
Here it is harmless that the return from (E11) costs a factor depending on $R$. The estimate proves injectivity and closed range, and supplies a bounded left inverse $B$ by orthogonal projection onto the range followed by the inverse there. There is no use of surjectivity of the overdetermined boundary problem.

## 5. Inferring analyticity of the true wall

The analytic implicit function theorem on the Hilbert spaces applies to
$$
                         B\mathcal E(\alpha,u)=0
$$
at the origin because the derivative in $u$ is the identity by (E12). Its unique small solution depends real analytically on $\alpha$.

For small real $\alpha$ the true translated graph produces such a solution. Indeed take
$$
              h_\alpha(x')=f(x'+\chi(x',0)\alpha)-f(x'),
$$
with just the $y_1$ shift in (E2). The map (E9) with this $h_\alpha$ takes the bottom to the wall, and takes the interior to the true fluid. The signed vertical gap from the graph is zero at the bottom and has positive $t$ derivative close to one by smallness in $C^1$. Use the true physical fields composed with this map, subtracting their fixed pullbacks as increments. All trace, support and equation requirements hold, including (E10) by differentiation of the translated graph. The increments tend to zero in the required spaces by smoothness. For clarity $h_\alpha\to0$ in every fixed high smooth norm with compact support, so its cutoff Poisson extension tends to zero with every fixed number of derivatives by the same Fourier estimates as (E8) at higher orders. The composition then has the stated convergence up to the wall. Thus this is the unique small solution of the left-inverted problem. In particular $h_\alpha$ is analytic as a function of the translation parameter into $H^{m-1/2}$.

Point evaluation at the origin is continuous on that space. Since $\chi=1$ there, $h_\alpha(0)=f(\alpha)-f(0)$ in (E1), and $h_\alpha(0)=f(\alpha_1)-f(0)$ in (E2). This proves analyticity of the graph at the point in both cases and finishes Facts I and II.

## 6. Interior analytic regularity used for continuation

For completeness, the interior step for homogeneous analytic equations in the main proof also follows from the same translation principle. The zero extension there solves the equation weakly, since both the value and the conormal vanish. Ordinary local smooth elliptic regularity gives a smooth solution in a full small ball. One can use the usual interior difference-quotient proof, first bounding second derivatives from the divergence form and then applying the same estimate to successive differentiated equations. At a fixed interior point normalize the real positive definite principal matrix to the identity. For increments $v$ supported in a sufficiently small ball, Plancherel in the full space gives $\|D^m v\|_2\le C\|D^{m-2}\Delta v\|_2$. The same coefficient freezing and Poincaré absorption as in §4 bound $\|v\|_{H^m}$ by $C\|Lv\|_{H^{m-2}}$ for the actual operator. Use a smooth compactly supported translation $x\mapsto x+\chi(x)\alpha$ in all three directions. The pulled-back residual on the fixed solution plus $v$ is analytic in $(\alpha,v)$ by the ordinary Sobolev product rule, and its derivative in $v$ has a bounded left inverse. The argument of §5 now proves analytic dependence of the solution value on the displacement of the center. Thus a homogeneous weak solution of the indicated analytic equation that vanishes on the open side of the extension vanishes near the point. No analyticity of the wall is being used in the continuation step.

