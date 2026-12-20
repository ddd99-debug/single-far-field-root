# One displacement order suffices for the physical winding obstruction

HM author proof. This replaces the logarithmic second step of turn.md and the corresponding end of mirror-turn-union.md. It allows the critical case in gate-turn.md where the displacement squared competes with the logarithmic term. Only the pressure of the original field enters the angular computation. The control need not be analytic even in angle.

## 1. Assertion

Use (T1)–(T3) of turn.md. The signed mirror coordinate is $y=-x$, $t=r-a$, $z=y-it$, $b=y+it$. Work with the two real components separately before complex continuation. The density factor is $\sqrt{a+t}$. Write $G=w_z(z,0)$ as in turn-transfer.md, using its actual asymptotic Taylor coefficients, and set $P_0=P(0)$. Assume the real wall of the true field has equation $y=-t+O(t^2)$ at the circle and is smooth there, and the Taylor coefficients of the field along the circle are real analytic functions of angle. Assume also the free half-cylinder of turn.md and the $J$ symmetry of the original experiment. Suppose just the following identity obtained from (T1) for each sufficiently small fixed $y>0$, every real angle, along some nonzero $c_N\to0$:
$$
 0=[Y(y,t_N),A(y)+c_N(-iA'(y)+H_1(y,y))+o(|c_N|)],
 \qquad t_N=c_N+o(|c_N|).                                    \tag{TF1}
$$
Then $W=0$, $\lambda=0$. The functions in this formula are precisely those of (T3) on the limiting real square. In particular $H_1$ refers to the constant profile 1. These hypotheses hold under the transfer proved for (W6) and (W5), and separately in gate-turn.md.

If $Y_0=Y(y,0)$ vanishes on the whole small cylinder, the free generator argument of turn.md §2 gives the conclusion. Recall that the incident plane has modulus one along each generator, and after its coefficient is removed the first nonzero coefficient in the outgoing expansion along the cylinder would be harmonic on the transverse disk with zero boundary values. Otherwise the nonzero set is open dense. Extracting the constant and linear terms of (TF1) gives
$$
 [Y_0,A]=0,\qquad [Y_t,A]+[Y_0,-iA'+H_1(y,y)]=0 .             \tag{TF2}
$$
All real-angle $Y_0,Y_t$ are real pairs. This use of realness relies on the return of the comparison field to an actual interior line. In particular $[A,\bar A]=0$.

## 2. The angular derivative in the first displacement

For the least transverse degree $m=j+1$ of the two components of $w$, let
$$
 G(z)=\gamma z^j(q+z q_1+z^2 q_2+O(z^3)),\qquad
 \gamma=m e^{3m\pi i/4}/(2i).
$$
Here $q$ is real and not identically zero, $q_1,q_2$ may be complex vectors. This follows by taking the leading homogeneous harmonic term as in turn.md §3. All orders are taken along the whole circle, and every nonzero fixed real projection has finite order by smooth boundary finite order and the true traveling wave at infinity. The formal wall equation places a useful constraint on the two extra coefficients.

Directly from (T3),
$$
 \begin{split}
 A(y)/(\gamma y^j)&=q+y q_1+
     y^2\left(q_2-\frac{P_0q}{4(j+2)}\right)+O(y^3),\\
 H_1(y,y)/(\gamma y^j)&=-\frac{i y}{2(j+1)}P_0q+O(y^2).
 \end{split}                                                   \tag{TF3}
$$
Indeed the triangle integral of $s^j$ over $0\le v\le s\le y$ is $y^{j+2}/(j+2)$. The iterations with one more integral operator have two powers more. The expansions with derivatives also follow by differentiating (T3) on a smaller angular strip with the convergent bounds of turn-transfer.md.

We claim
$$
                      [q,q_1]=[q,q_2]=0 .                      \tag{TF4}
$$
First $[A,\bar A]=0$ and (TF3) give $[q,\Im q_1]=0$. Take the determinant with $q$ in the Taylor expansion of the true zero boundary condition. On the tangent ray $z=z_* t$ with $z_*=-1-i$. The degree $m$ term is parallel to $q$ on every ray, and the degree $m+1$ term is harmonic. Thus the degree $m+1$ test is
$$
        \Re\{\gamma z_*^{m+1}[q,q_1]\}=0 .
$$
The real part of $\gamma z_*^{m+1}$ is nonzero. This proves the first identity, even for a curved wall. In particular through degree $m+1$ all terms are parallel to $q$ at this fixed angle.

At degree $m+2$ one must include the mixed terms obtained from $4w_{zb}=-P w$. With $D=\gamma q/m$ the leading term is $D z^m+\bar D b^m$ and the mixed part two steps later is exactly
$$
              -\frac{zb}{4(m+1)}P_0(D z^m+\bar D b^m).
$$
It vanishes on the tangent ray since the factor in parentheses vanishes there identically in angle. All effects of evaluating lower degrees on a *curved* wall have zero determinant with $q$ at the point. Hence the next test gives $\Re\{\gamma z_*^{m+2}[q,q_2]\}=0$, where $\gamma z_*^{m+2}$ is real and nonzero. Also $[q,\Im q_2]=0$ by (TF3), $[A,\bar A]=0$, the first identity of (TF4) and the reality of $P_0q$. This proves (TF4), with no angular differentiation of an unknown phase multiplier in place of the indicated $P_0$.

On an interval with $q^{(1)}\ne0$ use superscripts for vector components and set $r_*=A^{(2)}/A^{(1)}$. It is real. By (TF3)–(TF4),
$$
 r_*'=-\frac{y [q,P_0q]}{2(j+2)(q^{(1)})^2}+O(y^2).
$$
On the other hand, divide the second identity of (TF2) by $A^{(1)}$ and take its imaginary part using $Y_0^{(2)}=r_*Y_0^{(1)}$. By density this gives
$$
 r_*'=\Im\frac{H_1^{(2)}-r_* H_1^{(1)}}{A^{(1)}}
      =-\frac{y [q,P_0q]}{2(j+1)(q^{(1)})^2}+O(y^2).
$$
The denominators differ by one. Therefore $[q,P_0q]=0$, also on the other component chart and at zeros. Thus $[q,\partial_\phi q]$ is constant in angle and is zero by $J$ evenness. Real analyticity makes $q$ parallel to one constant real vector on the entire circle.

Rotate the real pair so the second component has strictly higher derivative order $n>j$, still finite. Work on an open angle interval where the leading coefficients of both components in this basis are nonzero. Now $r_*$ vanishes to order exactly $n-j$, but the imaginary-part identity just proved gives $r_*'=O(y^{n-j+1})$ since (T3) raises each component's order in $H_1$ by at least one. This contradiction proves the assertion.

The first displacement identities for the unmodified (W5) and for (W6) are consistent with this shorter proof. The critical new comparison uses $1/(j+2)$ from a triangle and $1/(j+1)$ from an interval. They cannot be interchanged.
