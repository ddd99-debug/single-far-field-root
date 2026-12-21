# Exact even probes and the finite second-phase symbol on a circular collar

This chapter proves the high angular mode statements needed for (BR1)–(BR3) of **bridge-seam**. All operators here are local to a fixed circular collar. The use of the coupled outer problem, the low angular modes and their finite completion are separate.

## 1. Coordinates and the local assertion

Use frequency one, $\rho=b+t>0$, $a=(t-x)/\sqrt2$, $u=(t+x)/\sqrt2$. The mirror interchanges $a,u$. For the Fourier coefficient $n$ after multiplication of the physical field by $\sqrt\rho$, put $Q=|n|/b$. The exact equation is
$$
  (\partial_a^2+\partial_u^2-\mathcal V_n)Y=0,\qquad
  \mathcal V_n(t)=\frac{n^2-1/4}{(b+t)^2}-1 .
 \tag{PS1}
$$
Only sufficiently large $|n|$ are used. Let the reference wall be $a=h_0(u)$ from (RG10), with fluid on the increasing $a$ side, and let $\nu$ point into that fluid. The physical fields $F_0=T/\sqrt\rho,W_0$ are axisymmetric and vanish on the wall with pressures
$$
   q_F=\partial_\nu F_0=u+O(u^2),\qquad
   q_W=\partial_\nu W_0=u^{k+1},\qquad k\ge1.
 \tag{PS2}
$$
The first formula follows from the quadratic term $\sqrt b\,au$ of $T$ and $h_0=O(u^3)$. The field $W_0$ is the local analytic Cauchy solution in **bridge-seam**. If the second physical component is $pF_0+W_0$ with constant real $p$, take its pressure difference with $p$ times the first. Both the interior equation and this subtraction are exact.

For any fixed integer $M\ge0$ there are $k+1$ real mode profiles $J_{n,i}$, $0\le i\le k$, solving (PS1), even in $x$, with $J_{-n,i}=J_{n,i}$. They have **all** transverse derivatives through degree $M$ zero at the origin and satisfy (BR2) on a sufficiently small fixed box. The profiles can be used as first-field increments $J_{n,i}e^{in\theta}/\sqrt\rho$. Move the wall by the induced first-field zero displacement near $u=0$, smoothly cut off on a slightly larger strip. Let $\dot q_{W,n,i}$ denote the coefficient of the linearized second pressure at fixed graph coordinates $u,\theta$ in the local Dirichlet problem specified in §4. With a choice of these profiles one has
$$
 -\sqrt b\, Q^{k-j}\partial_u^j\dot q_{W,n,i}(0)
           =\delta_{ji}+O(Q^{-1}),\qquad 0\le i,j\le k .
 \tag{PS3}
$$
One may impose equality to the identity matrix for this local Dirichlet map by a further bounded change of columns. We use ordinary derivatives in (PS3). Taylor coefficients instead amount to dividing row $j$ by $j!$. Every calculation for $e^{in\theta}$ is coefficientwise, with real cosine and sine obtained by conjugate pairing. We may raise $M$ at the start so that $M\ge k+1$.

## 2. Exact separated solutions

Choose $\beta$ in a nonempty open subinterval of $(.68,.69)$ and put
$$
  \alpha=\sqrt{1-\beta^2},\qquad
  \xi=(\alpha-\beta)/\sqrt2,\qquad \zeta=(\alpha+\beta)/\sqrt2 .
$$
Thus $.68<\beta<\alpha<.74$, $\xi^2+\zeta^2=1$, and $\zeta$ varies over an interval. All estimates can be made uniform on the closure of this parameter interval. Use the functions
$$
  J_{n,\beta}(x,t)=Q^{-1}\cosh(\xi Qx)\,Z_{n,\zeta}(t),\qquad
  Z''=Q^2g(t) Z,\quad Z(0)=1,\qquad
  g(t)=\frac{b^2}{(b+t)^2}-\xi^2-
          Q^{-2}\left(1+\frac1{4(b+t)^2}\right).
 \tag{PS4}
$$
These satisfy (PS1) exactly since the two transverse coordinate systems are orthonormal. They are even in $x$. We select the decreasing radial solution and give estimates for both signs of $t$.

On a fixed sufficiently small interval $[-d_0,d_0]$, for all sufficiently large $Q$, $g$ is positive and $|\sqrt g-\zeta|<.005$. Solve
$$
     \ell'=Q(\ell^2-g),\qquad \ell(d_0)=\sqrt{g(d_0)}
$$
backwards. The interval between the minimum and maximum of $\sqrt g$ on this strip is invariant in backward time by the signs of the vector field at its endpoints. Thus $\ell$ exists on the whole interval, is bounded above and separated from zero. The formula
$$
  \ell(t)-\sqrt{g(t)}
   =\int_t^{d_0}
       \exp\left(-Q\int_t^s (\ell(v)+\sqrt{g(v)})\,dv\right)
                        (\sqrt g)'(s)\,ds
$$
gives $\ell(t)=\sqrt{g(t)}+O(1/Q)$ and in particular $|\ell(t)-\zeta|\le C(|t|+Q^{-1})$. Take $Z(t)=\exp(-Q\int_0^t \ell)$. This proves (PS4), positivity and the estimate $Z(t)\le\exp(-Q\zeta t+.005 Q|t|)$. For every fixed $j$,
$$
             |Z^{(j)}(t)|\le C_j Q^j Z(t)
$$
by the first derivative formula and differentiation of (PS4) with uniformly bounded derivatives of $g$.

The exponential factors in these bounds, apart from the error $.005 Q |t|$, are precisely
$$
                e^{-Q(\beta u+\alpha a)},\qquad
                e^{-Q(\alpha u+\beta a)} .
$$
For any prescribed fixed derivative order $j$, including angular derivatives of the full mode, this proves
$$
 |\partial^j J_{n,\beta}|\le C_j Q^{j-1}
  \begin{cases}
      \exp(Q(.75|u|-.67a)) & a\ge0,\\
      \exp(.75 Q(|u|+|a|)) & a<0 .
  \end{cases}                                                     \tag{PS5}
$$
Here and below $\partial^j$ on a mode includes multiplication by the corresponding powers of $in$ when angular derivatives are used. In particular (BR2) holds, also for $a\ge-C_0u^2$ after shrinking the box for each fixed $C_0$. Along $a=O(u^2)$ one may bound the exponential by $\exp(.81Q|u|)$. For complex increments of size $r'$ sufficiently small about any real point of a smaller box the first-order system for $(Z,Z'/Q)$ has analytic matrix of norm at most $C Q$. Along a straight segment the system therefore costs at most a factor $\exp(C Q r')$ times the initial vector norm. The explicit exponentials in $x$ and the angular factor give the same additional cost. This proves the claimed analytic control on fixed smaller neighborhoods. Only finitely many of the real profiles will be combined and the coefficients will be bounded uniformly in $n$.

In the scaled variables $v=Q u$, $A=Q a$ we have on each compact set, in every fixed smooth order,
$$
 Q J_{n,\beta}(a=A/Q,u=v/Q)=
         \mathcal J_\beta(v,A)+O(Q^{-1}),\qquad
 \mathcal J_\beta(v,A)=
           \tfrac12(e^{-\beta v-\alpha A}+e^{-\alpha v-\beta A}).
 \tag{PS6}
$$
Indeed $Z(y/Q)$ solves the scaled second-order equation with coefficient $g(y/Q)=\zeta^2+O(Q^{-1})$ in all fixed smooth orders on compact $y$ intervals. Its initial derivative is $-\ell(0)=-\zeta+O(Q^{-1})$. Integration of the first-order difference equation and differentiation of the scalar equation give the stated convergence. In particular the normalized low rows are
$$
  L_{Q,j}(\beta)=Q^{1-j}\partial_t^j J_{n,\beta}(0,0)
      =(-\zeta)^j+O(Q^{-1}),\qquad 0\le j\le M .
 \tag{PS7}
$$

## 3. A symbol rank unaffected by finitely many even rows

For the flat equation $\partial_A^2+\partial_v^2-1$ the solution with value $e^{-s v}$ at $A=0$, decreasing in $A$, is $e^{-s v-\sqrt{1-s^2}A}$ for $|s|<1$. On polynomial multiples of these exponentials define $\sqrt{1-\partial_v^2}$ as the negative $A$ derivative of this extension at zero, differentiating in $s$ for the polynomial factors. This convention specifies the positive square root even though the data may grow exponentially along one real half-line. In §4 the actual fixed-strip solution converges to this very extension. Put
$$
 R_j(\beta)=
   \left.\partial_v^j\sqrt{1-\partial_v^2}
                  [v^k\mathcal J_\beta(v,0)]\right|_{v=0},
                 \qquad 0\le j\le k .
$$
The formula $v^k e^{-s v}=(-\partial_s)^k e^{-s v}$ yields
$$
 R_j(\beta)=\frac{(-1)^k}{2}\big[ F_j(\beta)+F_j(\alpha)\big],
 \qquad
 F_j(s)=\frac{d^k}{ds^k}\big[(-s)^j\sqrt{1-s^2}\big].
 \tag{PS8}
$$
The differentiations in each summand are taken **before** substituting the indicated slopes.

We claim that the $M+k+2$ real functions
$$
             1,(-\zeta),\ldots,(-\zeta)^M,\ R_0,\ldots,R_k
 \tag{PS9}
$$
are linearly independent on the chosen interval. A dependence gives polynomials $P,D$ of degrees at most $k,M$ respectively with
$$
   F_P(\beta)+F_P(\alpha)=D((\alpha+\beta)/\sqrt2),
 \qquad
   F_P(s)=\frac{d^k}{ds^k}\big[P(s)\sqrt{1-s^2}\big] .
 \tag{PS10}
$$
On the positive arc write $\sqrt{1-\beta^2}=\alpha$ and $\sqrt{1-\alpha^2}=\beta$. The first summand is a rational function of $(\alpha,\beta)$ whose denominator divides $\alpha^{2k-1}$, the second one with denominator dividing $\beta^{2k-1}$. This follows by differentiating the first factor using $d\alpha/d\beta=-\beta/\alpha$, and interchanging the letters for the other summand. Multiplying (PS10) by $(\alpha\beta)^{2k-1}$ gives a polynomial identity along an open arc of the circle $\alpha^2+\beta^2=1$. Its trigonometric parametrization is real analytic and gives that identity on the entire real circle. When undoing the multiplication away from the axes the square-root coordinates are now signed.

At each of $\beta_0=1,-1$, approaching along $\alpha>0$, the second summand in (PS10) is bounded since its only possible denominator is a power of $\beta$. The right-hand side is bounded too. If $P$ is nonzero and has multiplicity $m$ at $\beta_0$, its product with the positive square root is a nonzero constant times $|\beta-\beta_0|^{m+1/2}$ times an analytic function equal to one at that endpoint. Its $k$-th derivative has a nonzero leading coefficient of order $|\beta-\beta_0|^{m+1/2-k}$, because the $k$ falling factors from $m+1/2$ are all nonzero. Boundedness forces $m\ge k$. At both endpoints this requires degree at least $2k>k$. Hence $P=0$. Then $D=0$ since $\zeta$ ranges in an interval. This proves the claim.

Choose $m_*=M+k+2$ distinct parameters $\beta_l$ so that the matrix with rows (PS9) and columns at those points is invertible. Such a choice exists because the evaluation vectors span the whole real space by independence. Replace the low rows by $L_{Q,j}$ from (PS7) and keep the last $k+1$ rows $R_j$. The resulting matrix is invertible with bounded inverse for sufficiently large $|n|$. For column $i$ choose coefficients $c_{n,i,l}$ by applying that inverse to the vector $(0,e_i)$, where the first block has length $M+1$. Set
$$
       J_{n,i}=\sum_l c_{n,i,l}J_{n,\beta_l},\qquad
       c_{n,i,l}=c_{i,l}+O(Q^{-1}),
       \qquad \mathcal J_i=\sum_l c_{i,l}\mathcal J_{\beta_l}.
 \tag{PS11}
$$
The coefficient limits come from the inverse of the original evaluation matrix. The low rows of $J_{n,i}$ vanish **exactly**. By evenness all odd $x$ derivatives at $x=0$ vanish, and the even ones there are obtained from powers of $\mathcal V_n-\partial_t^2$ on the $x=0$ trace. Thus all transverse jets through $M$ vanish, also after multiplication by the angular factor or by $1/\sqrt\rho$. The limiting matrix is
$$
   \left.\partial_v^j\sqrt{1-\partial_v^2}
                      [v^k\mathcal J_i(v,0)]\right|_{v=0}
                   =\delta_{ji},\qquad 0\le j,i\le k .
 \tag{PS12}
$$
The cost of the finite coefficient selection may depend on $b,k,M$. No conditioning as these fixed orders vary is claimed.

## 4. Normalization of the actual local shape row

For a single profile $J=J_{n,i}$ suppress the angular factor. Use a smooth cutoff $\chi$ in $u$ equal to one near zero with compact support in $|u|<L_0$, for a fixed small $L_0>0$. Write
$$
    \gamma_0(u)=\sqrt{1+h_0'(u)^2},\qquad
    \nu=(e_a-h_0'e_u)/\gamma_0 .
$$
The two meridional directions $e_a,e_u$ are orthonormal physical directions and the angular direction is orthogonal to them. The actual normal speed $h_\nu$ and the displacement at fixed $u,\theta$ in the $a$ coordinate are respectively
$$
 h_\nu=-\chi\,\frac{J(h_0(u),u)}{\sqrt\rho\,q_F(u)},\qquad
 h_a=\gamma_0 h_\nu.
 \tag{PS13}
$$
Indeed $\partial_a F_0=q_F/\gamma_0$ on the wall, and the first-field increment is $J/\sqrt\rho$ where $\chi=1$. The division is smooth because $q_F/u$ is nonzero near zero and the trace of $J$ vanishes through degree $M$. In particular $h_a=O(u^M)$ at fixed $n$. It also has the uniform bounds
$$
           |\partial_u^j h_a|+|\partial_u^j h_\nu|
                       \le C_j Q^j e^{.81Q|u|}
 \tag{PS14}
$$
in a smaller fixed strip containing the cutoff. Use the formula $f(u)/u=\int_0^1 f'(\tau u)\,d\tau$ for the trace vanishing at zero, with (PS5) and $h_0=O(u^3)$. Shrink the original strip so the exponent in (PS5) along the graph is at most $.78Q|u|$. Angular differentiations add only powers of $|n|$. In (PS13) and below arguments $(a,u)$ of $J$ mean the orthonormal substitution of these coordinates into $(x,t)$.

To specify the local problem, take
$$
            \Omega_{L_0}=\{|u|<L_0,\ h_0(u)<a<L_0\}.
$$
The proof is unchanged with a fixed positive top height different from $L_0$, or with $a<h_0(u)+L_0$ at the top, after shrinking the box. Use one angular mode on $\Omega_{L_0}\times S^1$. The shape variation $W'$ is the Eulerian variation. Differentiating the zero trace on the moving graph gives $W'=-h_a\partial_a W_0=-h_\nu q_W$ there. Therefore the conjugated variation $Y=\sqrt\rho\, W'$ is the solution of (PS1) with
$$
  Y(h_0(u),u)=\chi(u) J(h_0(u),u)\frac{q_W(u)}{q_F(u)},\qquad
                  Y=0\quad\text{on the other sides}.
 \tag{PS15}
$$
One literal realization of this variation uses the unperturbed values $W_0$ on the artificial sides and zero on the displaced bottom, with real cosine or sine displacement. The local tube has a coercive Dirichlet problem for $-\Delta-1$ by the transverse Poincaré inequality on a sufficiently small strip. A smooth extension of the bottom displacement, cut off short of the other sides, pulls the problem back to a fixed coercive form with differentiable coefficients. Differentiating that inverse gives the material derivative, and subtracting the displacement applied to $\nabla W_0$ yields the Eulerian derivative, homogeneous on interior compact sets with the stated boundary values. Local boundary regularity justifies pressure derivatives near the center. Equivalently the linear response is defined by (PS15) without a separate nonlinear local family.

At fixed graph coordinates, variation of the physical pressure gives
$$
        \dot q_{W,n,i}
         =\partial_\nu W'+h_a\,\nu\cdot D^2W_0\,e_a
                         +\dot\nu\cdot\nabla W_0 .
 \tag{PS16}
$$
The last term vanishes since $\dot\nu\perp\nu$ and $\nabla W_0=q_W\nu$. This includes the angular derivative of the displacement in the normal. The middle term has zero $u$ derivatives through $k$ by (PS13) and $M\ge k+1$. The conversion $\partial_\nu W'=\rho^{-1/2}\partial_\nu Y+Y\partial_\nu(\rho^{-1/2})$ has its last term vanishing to those same orders by (PS15). In particular one must use the true normal derivative of $Y$ and the factor $\rho^{-1/2}$ in recovering (PS3).

## 5. The limit of the curved-strip Dirichlet problem

Let
$$
 \begin{split}
   A&=Qa,\qquad v=Qu,\qquad H_Q(v)=Qh_0(v/Q),\\
   U_Q(A,v)&=Q^{k+1}Y(A/Q,v/Q),\\
   m_Q(A,v)&=\frac{b^2}{\rho^2}
                  -Q^{-2}\left(1+\frac1{4\rho^2}\right),
              \qquad \rho=b+(A+v)/(\sqrt2 Q).
 \end{split}
$$
Then $(-\partial_A^2-\partial_v^2+m_Q)U_Q=0$ exactly in $|v|<Q L_0$, $H_Q(v)<A<Q L_0$. Choose the box sufficiently small and then $Q$ sufficiently large that
$$
        m_Q\ge .95,\qquad |m_Q-1|\le C(1+|A|+|v|)/Q,
    \qquad |H_Q(v)|\le .01|v|,\quad |H_Q(v)|\le C v^2/Q .
 \tag{PS17}
$$
For this $i$ define the explicit entire solution of the flat limiting equation
$$
  U_\infty(A,v)=
    \frac12\sum_l c_{i,l}
      \left(\left.(-\partial_s)^k e^{-s v-\sqrt{1-s^2}A}
                                      \right|_{s=\beta_l}
           +\left.(-\partial_s)^k e^{-s v-\sqrt{1-s^2}A}
                                      \right|_{s=\alpha_l}\right).
 \tag{PS18}
$$
This solution has bottom value $v^k\mathcal J_i(v,0)$ and negative bottom derivative given by (PS12) at the listed orders. It has a polynomial times exponential bound, for each fixed derivative,
$$
   |\partial^j U_\infty(A,v)|
       \le C_j(1+|A|+|v|)^k
             \exp\big(.75|v|-.67\max(A,0)+.75\max(-A,0)\big).
 \tag{PS19}
$$
For $A\ge H_Q(v)$ the negative-$A$ contribution can thus be absorbed by a small increase of the coefficient of $|v|$. Equations (PS17) and (PS19) give
$$
            |(m_Q-1)U_\infty|\le C Q^{-1} e^{.83|v|}.
 \tag{PS20}
$$

We verify a bottom error bound on the **entire growing interval**. On $A=H_Q(v)$ we have
$$
     |QJ_{n,i}(H_Q(v)/Q,v/Q)-\mathcal J_i(v,0)|
            \le C Q^{-1}(1+|v|)^2 e^{.79|v|}.
 \tag{PS21}
$$
Indeed in (PS4) the difference between $\log Z(t)$ and $-Q\zeta t$ is bounded by $C(Q t^2+|t|)$, using the estimate on $\ell(t)-\zeta$ in §2. At this point $|t|\le C|v|/Q$. For real exponents $p_1,p_2$ use $|e^{p_1}-e^{p_2}|\le |p_1-p_2|\max(e^{p_1},e^{p_2})$ on each of the two branches. Their exponentials are bounded by $e^{.78|v|}$ by (PS5), (PS17). Moving the limiting expression from $A=H_Q(v)$ to $A=0$ costs at most $C |H_Q(v)| e^{.78|v|}$. Finally use the coefficient error in (PS11). This proves (PS21). All these errors are $O(Q^{-1})$ in every fixed smooth order on compact $v$ intervals, by (PS6) and smoothness of the scaled graph.

Since $q_W/q_F=u^k(1+O(u))$, the scaled bottom value in (PS15) equals
$$
       \chi(v/Q)\,[QJ_{n,i}(H_Q(v)/Q,v/Q)]\,v^k(1+O(|v|/Q)).
$$
The error from $1-\chi(v/Q)$ on the limiting term is supported on $|v|\ge cQ$ and bounded by $C Q^{-1}e^{.83|v|}$ by (PS19). Applying (PS21) and using (PS19) to move $U_\infty$ from $A=0$ to $A=H_Q(v)$ now proves
$$
       |U_Q-U_\infty|\le C Q^{-1}e^{.83|v|}
                      \qquad\text{on the bottom}.
$$
The same bound holds on the two sides by $|v|=Q L_0$ and on the top by its positive height of order $Q$ and (PS19). The bottom error has all fixed smooth norms $O(Q^{-1})$ on compact $v$ intervals.

By (PS20), the operator $-\partial_A^2-\partial_v^2+m_Q$ applied to the difference has absolute value bounded by $C Q^{-1}e^{.83|v|}$. A sufficiently large multiple of $Q^{-1}\cosh(.87v)$ is a supersolution for both signs, since $.95-.87^2>0$. The weak maximum principle gives in the whole scaled domain
$$
             |U_Q-U_\infty|\le C Q^{-1}\cosh(.87v).
 \tag{PS22}
$$
On fixed compact portions, including the bottom after the substitution $A=H_Q(v)+A_*$, the difference is $O(Q^{-1})$ in all fixed smooth orders. Indeed all coefficients and flattening maps are uniformly smooth there, the right-hand side of the difference equation has the same local derivative bounds by (PS17) and the explicit formula for $m_Q$, and the bottom errors have the bounds above. Apply local interior and Dirichlet boundary regularity on nested fixed compact portions. Since $H_Q=O(Q^{-1})$ there in every fixed smooth norm, the flattened limit is exactly (PS18). This argument justifies the branch selection in (PS8) for the true local equation including the variable radial potential and the two signs of $u$.

At the boundary, the unit-normal derivative in scaled coordinates is
$$
 \partial_{\nu_Q}U_Q
      =\frac{\partial_A U_Q-H_Q'(v)\partial_v U_Q}
                          {\sqrt{1+H_Q'(v)^2}}\Big|_{A=H_Q(v)}.
$$
By (PS22) and its local smooth version this is $\partial_A U_\infty(0,v)+O(Q^{-1})$ near zero in $C^k$.
From (PS16), using physical units and the fixed graph parameters,
$$
 Q^{k-j}\partial_u^j\dot q_{W,n,i}(0)
   =\left.\partial_v^j\big[\rho(H_Q(v)/Q,v/Q)^{-1/2}
                                    \partial_{\nu_Q}U_Q\big]\right|_{v=0}
   =b^{-1/2}\partial_v^j\partial_A U_\infty(0,0)+O(Q^{-1}).
$$
Here $\rho$ in the middle expression is evaluated on the physical graph at $u=v/Q$ and differs from $b$ by $O(Q^{-1})$ in $C^k$ on a fixed interval. The power $Q^{k-j}$ comes from $Y=Q^{-k-1}U_Q$, one normal derivative and $j$ tangential differentiations. By (PS12), (PS18) the last leading coefficient is $-b^{-1/2}\delta_{ji}$. This proves (PS3). The matrix in (PS3) is invertible for all sufficiently high modes. Its inverse is the identity plus $O(Q^{-1})$, so multiplying the profiles by this inverse leaves all exact vanishing conditions, reality, evenness, and uniform estimates intact.

## 6. Fixed artificial boundaries and locality

Here is the scope of the local insensitivity to artificial sides. In the scaled strip used above, suppose a difference solves the homogeneous equation and has zero bottom data on $|v|<c_* Q$ for some fixed $c_*>0$. Allow other bottom data and data on the sides and top bounded by $C Q^p e^{.81|v|}$, $p$ fixed. On every fixed compact portion near the origin the resulting response, including fixed derivatives up to the bottom, is $O(e^{-cQ})$ for some $c>0$. Indeed one can use as a supersolution for both signs the positive function
$$
             C' Q^p e^{-\delta Q}
                     \left(\cosh(.88 v)+e^{.15 A}\cosh(.82v)\right)
$$
for sufficiently small fixed $\delta>0$. The two summands are supersolutions by (PS17), since $.88^2<.95$ and $.15^2+.82^2<.95$. The first dominates the stated data wherever $|v|\ge \min(c_*,L_0) Q$, the second at a top with $A$ bounded below by a positive multiple of $Q$. The local derivative bounds follow as for (PS22). This covers changes in fixed cutoffs on the true wall outside the inner strip. It also covers remote trace changes with the stated bound. No bound on the response of an arbitrary global radiating geometry is built into this local result. That bound and any coupling to other angular frequencies must be supplied in the full return.
