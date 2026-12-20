# Author cross-calculation of the parity-free gate test

This file checks the author derivation in ../hm-20261220/gate-turn-free.md, in the version with $+P_0 A/8$ in (GF7). Its SHA-256 at the check was 27ba2806c887c24a622484ca22cb20a3454850fc3ed27cc06beaf701122e41c8. I use (T2), (T3), (T7), (TF1)–(TF4) and (GT1)–(GT5) of the cited companion proofs. This is an author check only. No external verification or repository action was requested.

**Correction required.** The last contour segment does supply $+s^2P_0 A/8$, but an equal opposite term occurs in the Taylor expansion at free $z$. Replace (GF7) by
$$
 B_1=-i A'+H_1,\qquad
 B_2=-\tfrac12 A''-i\partial_zH_1+T_2 .
 \tag{CF1}
$$
With this correction the order-$y$ contradiction in (GF8) persists. I also obtain a definite scalar $\delta_*=-(1+i)/4$ for the reference path, including the case $j=0$. Boundedness of the scalar already suffices.

## 1. First displacement and one additional pressure jet

The contour pressure calculation uses the actual $G=w_z(z,0)$ of the two continued real components. The real sine and cosine modes have the same scalar coefficient $K^2+(a+t)^{-2}(1/4-n^2)$ at each order $n$. The Riemann function construction on the conjugate characteristic uses interchange of the two characteristics and conjugation, since the real slice is $b=\bar z$. Angular reflection is unnecessary. The control field enters through (GT1) and the real-angle Green argument on the local union. The radial quadratic error there is covered by $\Re t\gg_a\epsilon^2$ on the critical part of the contour. Its return is to the direct physical sheet. Hence (TF2) is available without imposing parity on the control, the wall or the physical pressure. If $Y_0$ vanishes identically the free-generator proof applies, since the entire free half-cylinder is included by hypothesis. Otherwise the complement of its zeros is dense by real analyticity.

In (TF3) the triangle integral is $\int_0^y\int_v^y u^j\,du\,dv=y^{j+2}/(j+2)$, whereas the interval gives $y^{j+1}/(j+1)$. The tangent trace at order $m+2$ with $m=j+1$ has a mixed term proportional to $zb P_0(\gamma q z^m+\bar\gamma q b^m)$, zero on the tangent. This verifies the use of (TF4) followed by $[q,P_0q]=0$ before parity. Thus $C_*=[q,q']$ is constant. If zero, the fixed real projection of higher order in turn-first.md gives the contradiction. With $C_*\ne0$, $q$ is nowhere zero, and $q''$ is parallel to $q$.

On a component chart use $\pi$ from the author draft, applied **after** differentiation in angle. For $c=m\,2^{m/2}/2$ and $z_*=-1-i$, the multipliers $\gamma z_*^{m+r}$ for $0\le r\le3$ are
$$
 c\,(-i,\ -1+i,\ 2,\ -2-2i)
$$
in that order. At order $m+1$ the wall curvature contributes an angle-independent scalar times $q$. This gives $\Re((-1+i)\alpha')=0$. Since $\pi P_0(\alpha q)=2a^{-2}\alpha'\pi q'$, write $D=d(1-i)$ with $d$ real.

The next projected triangle for $\alpha q$ has denominator $j+3=m+2$, and the next interval has $j+2=m+1$. Derivatives of the coefficient of $P$ applied to $q$ stay parallel to $q$. These facts give
$$
 R_3=\pi q_3-\frac D{4(m+2)},\qquad
 3R_3=-\frac{d}{2(m+1)}.
$$
At degree $m+3$, applying $-P_0/4$ to $\gamma \alpha q z^{m+1}/(m+1)$ and integrating in both characteristics gives the projected mixed term
$-\gamma D z^{m+2}b/[4(m+1)(m+2)]$. Terms from the curved evaluation of lower orders are parallel to $q$. As $b/z=-i$, the mixed term in the braces of the author wall test is proportional to $iD=d(1+i)$. Its contribution to the real equation vanishes by the multiplier $-2-2i$. Thus $\Re\pi q_3=\Im\pi q_3$. Reality of $R_3$ gives $R_3=-d/[2(m+2)]$, which forces $d=0$ because $3(m+1)\ne m+2$. This yields (GF3), using $\pi q'=C_*/(q^{(1)})^2\ne0$.

## 2. Angular strips, the initial segment and its scalar

In this section $s=i\epsilon$, $\eta=\epsilon^{3/4}$. Write $P_{vz}=P((v-z)/(2i))$, and denote the moving endpoint by $m_N(v,\phi)=v-2i\widehat t(v,\phi)$. All pressure estimates in this section and the next are at fixed free coordinates before substituting any angle-dependent endpoints.

For the ordered iteration of (T7), each $n$-fold term costs $(Cn^2)^n$ by Cauchy losses on nested angular strips. The outer variables are path ordered. For each fixed choice of increments in Cauchy's formula the new angular arguments have bounded total variation. The sup-norm variation of $m_N$ along the path and its Cauchy bound in angle therefore give total endpoint variation $O_a(l')$. Moving each inner variable from its current free value towards its next endpoint costs a length whose cumulative sum is bounded by the initial distance plus this total variation, by the triangle inequality. Two volumes $(C_a l')^n/n!$ result. The inverse on smaller strips is uniformly bounded on decreasing $l'$. The same argument covers zero or identity endpoints, paths starting at $\eta$, and the short final extension. A fixed finite number of Cauchy losses before a further inversion can be reserved in advance, decreasing $l'$ again. This controls all angular orders. Fixed free derivatives of $H_0,H_1$ used below follow by direct differentiation of (T3) and the bounded derivatives of $G$ on the smaller sector. No derivative estimate for the control in a complex angle is used.

Let $H^c$ use lower endpoint zero in the inner integral. Its value at $\eta$ is path independent because the resulting Volterra iterates are holomorphic in $b$ across zero, with $z$ fixed in the small sector. Let $\Gamma$ be the initial reference $b$-path, including the connector to $\eta$. On this path $\sup |m_N|$ and the length are $O_a(\eta)$. Subtraction from the actual equation adds $\tfrac14\int_\Gamma P_{vz}\int_0^{m_N}H^{(N)}(u,v)\,du\,dv$ and the zero-endpoint operator on the difference. On the short inner intervals $H^{(N)}=G(0)+O_a(\eta)$ by boundedness, (T7) and the Taylor bound on $G$. Replacing $P_{vz}$ by $P_{0z}$ costs another $O_a(\eta^3)$ after integration. The zero-endpoint operator applied again to the difference of order $O_a(\eta^2)$ costs $O_a(\eta^3)$ even for fixed free $z$ of order $l'$. The same subtraction from $H_0+sH_1$ on the real segment gives the endpoint integral with $m_N$ replaced by $v-2is$, to this accuracy. Thus
$$
 H^{(N)}(z,\eta)-H_0(z,\eta)-sH_1(z,\eta)
 =-\tfrac i2 P_{0z}\left(G(0)\int_\Gamma(\widehat t-s)\,db\right)
   +O_a(\eta^3).
 \tag{CF2}
$$
Here $v-2is$ has a single-valued primitive, and $P_{0z}$ acts on the entire parenthesis.

In fact the integral can be evaluated to the required order. The angular displacement from the reference inverse $t$ is $O_a(\epsilon^2)$ on the strip on all of $\Gamma$, by the disks in (GT4), the flat initial pieces and the relative disks at the connector. Its integral is $O_a(\epsilon^2\eta)=o(\epsilon^2)$. On the reference path write
$$
 b=(-1+i)t-\frac{t^2}{2a}+F(t),\qquad F(t)=h(t)D_*(t,h(t),\phi_0),\quad \cos\phi_0=0.
$$
The terminal $t_e$ is $s+O_a(\epsilon^2|\log\epsilon|)$, and $h(t_e)=O_a(\eta)$. The quadratic contribution to $\int_\Gamma(t-s)\,db$ is $O_a(\epsilon^3)$ by its primitive. For the $F$ contribution use
$$
 \int_\Gamma(t-s)\,dF=(t_e-s)F(t_e)-\int_\Gamma F\,dt=o(\epsilon^2).
$$
Indeed on the ray and arc $|h|=O_a(\epsilon^4)$ with $t$-length $O_a(\epsilon)$. On the lift through (GT4) and connector use $|h\,dt|\le C_a\epsilon^2 |dh|$ with $h$-length $O_a(\eta)$, by (GT3) and $db/dh$ close to one on the connector. The terminal product costs $O_a(\epsilon^2\eta|\log\epsilon|)$. It follows that
$$
 \int_\Gamma(\widehat t-s)\,db
  =(-1+i)(t_e^2/2-st_e)+o(\epsilon^2)
  =-(-1+i)s^2/2+o(\epsilon^2).
$$
Since $\eta^3=o(\epsilon^2)$, (CF2) contributes $s^2\delta_* P_{0z}G(0)$ with $\delta_*=i(-1+i)/4=-(1+i)/4$. Uniform holomorphic remainders on the strip permit the final two angular derivatives after a shrink. This also verifies the weaker bounded scalar assertion in the draft. It avoids discarding a genuine order-two contribution for $j=0$.

## 3. Second displacement and the endpoint correction

On $[\eta,y]$ the actual value of $h$ is $v e^{-\Lambda}+O_a(\epsilon)$ by (GT2). The factor at $t=0$ is independent of $h$, including for nonzero small $h$, since $S$ and $\sigma$ both vanish there. The logarithm is taken on the lift of (GT3). The reference branch is fixed and the ratio of actual to reference $h$ remains close to one by the inverse disks and small $a$. Thus the logarithm difference on the strip is $-\Lambda+O_a(\epsilon/\eta)$ without another turn. Formula (GT3) gives (GF4), with the same sign since $s^2=-\epsilon^2$. This also applies at the actual endpoint at fixed $y>0$.

Inserting $H_0+sH_1+s^2(T_2+\delta_* T_*+H_L)$ in the equation beyond $\eta$ adds the term $+\tfrac14 P_{vz}$ applied to the changed inner integral from $v$ to $m_N$. With $d_v=-2i(s+s^2L)+o(\epsilon^2)$ its expansion is
$$
 d_v A+\frac{d_v^2}{2}A'+s d_v H_1(v,v)+o(\epsilon^2)
 =-2is A+s^2(-2iL A-2A'-2iH_1(v,v))+o(\epsilon^2).
$$
In particular the sign and both factors in (GF5) agree. Here $\partial_z H_0(v,v)=A'(v)$, and derivatives are bounded on the short inner intervals. The omitted initial integrals of order two, other than the constant in (CF2), are $o(\epsilon^2)$ by integrability and boundedness. Retaining the actual moving endpoint in the inverse acting on the remainder gives the uniform expansion at $b=y$ for free $z$.

The diagonal second derivative requires separate evaluation. By (T3),
$$
 H_{0,b}(z,b)=-\tfrac14 P_{bz}\int_b^z H_0(u,b)\,du,\qquad
 H_{0,zb}(y,y)=-\tfrac14 P_0 A(y).
$$
The diagonal identity $H_{0,b}(y,y)=0$ cannot be differentiated as an identity at fixed $b$. Differentiating $A'=H_{0,z}(y,y)$ along it gives
$$
 H_{0,zz}(y,y)=A''(y)+\tfrac14 P_0 A(y).
$$
Consequently the change in $H_0$ from $z=y$ to $z=y-it_N$ at fixed $b=y$ equals
$$
 -it_N A'-\tfrac12 s^2 A''-\tfrac18 s^2 P_0 A+o(\epsilon^2).
$$
The terminal $b$-segment in the author draft correctly contributes $+s^2P_0 A/8$. Its leading inner length at fixed free $z$ is $z-v+2is$ and has no angular dependence before substitution. At $z=y-it_N$ its integrated value is $3t_N^2/2-2st_N=-s^2/2+o(\epsilon^2)$. After cancellation, the $sH_1$ term supplies $t_N H_1-s^2(L(y,\phi)H_1+iH_{1,z})$ up to $o(\epsilon^2)$. This proves (GF6) with (CF1).

One can check the sign independently by Taylor expansion in both characteristics. At the diagonal $H_{0,bb}=P_0 A/4$ and $H_{1,b}=-iP_0 A/2$. Along the full displacement $(-it_N,it_N)$, the order-two term of $H_0$ is $s^2(-A''/2-P_0 A/2)$, and the $b$ derivative of $sH_1$ adds $s^2 P_0 A/2$. This again gives (CF1).

## 4. Real quotient and the leading angular term

Work on a smaller chart with $|q^{(1)}|$ bounded below. Compare at fixed points of the open set of $(y,\phi)$ with $y>0$ small and $Y_0$ nonzero. The first component of $Y_0$ is then nonzero by (TF2). The ordinary expansion in $t$ of $Y^{(2)}/Y^{(1)}$ has real coefficients. On substituting $t_N$ the constant, first and second coefficients are successively determined, since $s^2=t_N^2+o(\epsilon^2)$. The imaginary-part identities extend by continuity using density in $(y,\phi)$, even if an individual slice is entirely zero. We take $y\downarrow0$ only afterwards.

Let $V^\perp=V^{(2)}-R V^{(1)}$ as in (GF8). By (GF3), $R_1=-iR'+H_1^\perp/A^{(1)}=O(y^3)$ while $B_1^{(1)}/A^{(1)}=O(y^{-1})$. Also
$$
 \frac{(A'')^\perp}{A^{(1)}}=
 R''+2R'\frac{(A^{(1)})'}{A^{(1)}}=O(y^2).
$$
On the square of size $y$ the first two coefficients of $A$ are $\gamma q$ and $\gamma\alpha q$ at degrees $j,j+1$, with constant $\alpha$. Each of these two coefficients is taken into the pointwise span of $q$ by $P_{vz}$ and by its free derivative, since $q''$ is parallel to $q$. The $H_1$ source therefore has projected order $O(y^{j+3})$ before free differentiation. The next pair of integrations starts with unprojected size $O(y^{j+1})$ and adds two powers. A free derivative loses at most one power. In the $T_2$ source, $A'$ starts with $\gamma j q v^{j-1}+\gamma(j+1)\alpha q v^j$, with the first term absent for $j=0$. The remaining terms and $H_1$ contribute $O(y^{j+2})$ after integration. Another pair of integrations starts from $O(y^j)$ and is harmless. Replacing the projection at $R_0$ by that at $R$ costs $O(y^4)$ times unprojected size. Finally $T_*=0$ for $j>0$. For $j=0$ its source is pointwise parallel to $q$ and its further terms are $O(y^2)$. Thus (CF1) and the scalar source together contribute $O(y^2)$ to the projected quotient in (GF8). The erroneous surplus term $(P_0 A)^\perp/A^{(1)}$ would also have this size, but the actual second-order identity requires its removal.

The scalar radial part of $L$ cannot contribute a projected term of order $y$ since $P_0q$ is parallel to $q$. Its remainder is $O(y^2(1+|\log y|))$ after division by $A^{(1)}$. The angular part $-\Lambda/a$ acts inside $P$ before projection. Thus the remaining quotient is
$$
 \frac{iy}{2a(j+1)}\,\pi\{P_0(\Lambda q)-\Lambda P_0q\}
 =\frac{iy}{a^3(j+1)}\Lambda'\pi q'
$$
up to the same remainder. The term $\Lambda'' q$ vanishes under $\pi$ and the cross term is $2\Lambda' q'$. The imaginary part of the quotient divided by $y$ is nonzero where $\Lambda'\ne0$, because $\pi q'=C_* /(q^{(1)})^2$. The actual multiplier in (G5) admits such a point. This proves the contradiction after the indicated correction, for the stated mirror geometry with the given exposed collar, angularly analytic buried collar, overlap and free cylinder. It does not give an estimate uniform in unbounded controls, or convert an experiment lacking $J$ into a half-turn experiment.
