# Finite real algebraic branches in the wall continuation test

HM author extension of (G1)–(G22). Here the bodies have real analytic walls described by algebraic functions of Cartesian coordinates. No exponentially flat term occurs in the defining geometry, even at the nonreal comparison point. The choice of exponents and the estimates in mirror-algebraic-law.md work for arbitrary transverse vanishing orders of the actual field and the comparison field.

## 1. Actual body and physical continuation

Use (G1) in mirror-global-analytic-body.md with its parameters and replace just $E_T(z)$ by the following function, taking all positive roots at real points:
$$
 \sigma=6+1/16,\qquad \eta=1/4,\qquad
 E_T(z)=(T^2+z^2)^\sigma\big(1+(T^2+z^2)^\eta+(T^2+z^2)^{2\eta}\big).
                                                                    \tag{A1}
$$
The scale $b>0$ is fixed first, hence $K=kb$ is fixed. Use $\epsilon>0$ small enough to preserve the fiber diffeomorphism at all real points required in (G1), then take all sufficiently small $T>0$. The functions at every such $T$ are real analytic and algebraic, including in the local description of the folded boundary by signed parameters or by the implicit function theorem and elimination of the rational powers. This refers to a specified real branch, without a claim that the entire real zero set of one polynomial is the wall.

The proofs of legality, the two intersections with their prescribed angles, the hidden chamber, lack of any rotational patch, the fixed upper arc of exposure and its clear neighborhood in §§1–3, 5 of the body file are unchanged except as follows. The zero-parameter limit now needs only $C^2$ convergence in the real variables, which holds since each of the first three derivatives of $(T^2+z^2)^a$ for $a\ge\sigma$ is bounded near zero by $C_a(T^2+z^2)^{a-j/2}$ for order $j$. The same defining equation gives convergence of the normal graphs and of their ambient changes of variables in $C^1$ and a uniform smooth tube of class $C^2$. The limiting body is used only for these bounds and invertibility of its direct problem on $H^1$, valid by the same truncated Fredholm argument for this $C^2$ exterior. Every physical body in the theorem has $T>0$. The upper graph term $\epsilon X^2 z^2 E_T$ remains nonnegative and has zero first derivatives along $X=0$, as required. The implicit function $\mathcal F$, its derivatives in (G2), and the fixed central curve are exactly the same.

With $z=i r$ and $0\le r<T$ we now insert
$$
 e=-r^2 (T^2-r^2)^\sigma\big(1+(T^2-r^2)^\eta+(T^2-r^2)^{2\eta}\big)
$$
as the last scalar argument of $\mathcal F$, retaining the model $D_0$ with this argument zero. On the disks in the proof of (G3), $|T^2-r^2|\le C T(T-q)$ and the branch from positive values is well defined. Thus $|e|\le C q^2[T(T-q)]^2$ there and the same contraction and derivative proof gives (G3). In particular $m,m_0$ are analytic near each $0<q<T$, $m_0$ is analytic through $T$ and $(m_0)_q(T)=1$. Only continuity and these stated bounds are used for $m$ at $T$.

Thus (G5)–(G12) and all of mirror-global-analytic-transfer.md apply. To specify the only uniform regularity needed there, the angular translation uses one derivative of the shifted graph and a uniform strip in $\phi$, supplied by (G2) and the $C^2$ bounds just proved. Smoothness of all orders in the interpolation step there is required only for each fixed $T>0$. No uniform bounds of arbitrarily high order in the real $z$ direction enter. Consequently the continued actual pressure $\mathsf P$ and terminal model $\mathsf P_0$ have precisely the properties in that proof, including nontriviality of every nonzero constant complex combination of the model components.

## 2. Terminal expansion of the moving limit

Use $x=T-q$ near zero for the local scalar, and set
$$
              \rho=(2T x)^\eta,\qquad
              A=-2\epsilon T^2(2T)^\sigma\,\Gamma_x^2\nu_x .
$$
Here $\Gamma_x,\nu_x$ are the original Cartesian components. The function $A$ is nonzero on the tested arc and has at least one double zero on the full central curve as in (G4). We claim
$$
 \begin{aligned}
 M_*&=m-m_0=x^\sigma D_1+x^{2\sigma-1}D_2+O(x^{3\sigma-2}),\\
 D_1&=A(1+\rho+\rho^2)+O(x),
 \qquad D_1,D_2\text{ analytic in } x^\eta,\phi\text{ through }x^\eta=0 .
 \end{aligned}                                                       \tag{A2}
$$
All estimates hold on a fixed smaller complex angular strip, with constants allowed to depend on fixed $T$.


Let $r_0$ solve $r_0=q+D_0(r_0,\phi)$ near $T$, and write $r=r_0+x u$. Then
$$
                         T^2-r^2=x\,V(x,u,\phi),\qquad V(0,u,\phi)=2T(1-u)
$$
with $V$ analytic by the model inverse at $T$. The parameter $e$ can be written as
$$
   -r^2 x\,\lambda V^\sigma
              (1+v V^\eta+v^2 V^{2\eta}),\qquad
                 v=x^\eta,\quad \lambda=x^{\sigma-1}.
$$
Treat $x,v,\lambda$ first as independent. In the equation for $r$, subtract the one for $r_0$ and divide by $x$. The quotient from the model difference $D_0(r_0+x u)-D_0(r_0)$ is analytic and divisible by $u$. The quotient from the last parameter in $\mathcal F$ is analytic and divisible by $\lambda$. At the origin the implicit derivative with respect to $u$ in the subtracted equation is one since $(D_0)_r(T,\phi)=0$. Thus $u$ is an analytic function of $x,v,\lambda,\phi$ near zero and is zero at $\lambda=0$. Its small branch gives the actual fixed point by (G3). Now $M_*=2x u$. Expansion through second order in $\lambda$ gives (A2), using $x=v^4$ for the coefficient analyticity. At $x=0$ with $v$ independent, the first coefficient is precisely $A(1+(2T)^\eta v+(2T)^{2\eta}v^2)$ by (G2). This proves the claimed leading behavior.

## 3. First-equation tests on these bodies

The same explicit testing procedure (G19)–(G22) applies to (A1), with one replacement in the proof of (G21). No nonzero complex analytic continuation in the indicated polydisk can vanish on the reflected cap. Indeed the comparison field in the tube is now analytic through $q=T$ and satisfies
$$
                       \mathcal A(m(q,\phi),q,\phi)=0 .
$$
If it were a general analytic function, that identity would be consistent with an algebraic branched zero set. The **Helmholtz equation** is important. Multiply by $\sqrt h$ before expanding and write $Y_i(q,\phi)$ for the coefficient of $(s-m_0)^i$ in the resulting scalar solution. The model graph is noncharacteristic as in §5 of the transfer file. Thus at least one of $Y_0,Y_1$ is not identically zero, and the recursion obtained by solving for the second transverse derivative gives
$$
            \operatorname{ord}_x Y_i\ge
                 \min(\operatorname{ord}_xY_0,\operatorname{ord}_xY_1)-(i-1),
                    \qquad i\ge1.                                    \tag{A3}
$$
Here an identically zero function has order infinity and the order is the least coefficient not identically zero on the arc. In shifted coordinates $v_*=s-m_0(q,\phi)$, the only derivative in $q$ in the equation is the mixed $\partial_{v_*}\partial_q$. The remaining angular and transverse derivatives either form the nonzero analytic coefficient of $\partial_{v_*}^2$ or use at most one transverse derivative. Each recursion therefore loses at most one order in $x$ by differentiation in $q$, while analytic angular differentiation does not lower that order. This proves (A3).

Now in $\sum M_*^i Y_i$ the orders of $Y_0$ and $M_*Y_1$ are an integer and an integer plus $\sigma$ when finite. They are different, and the lower is finite. All higher terms have strictly higher order than this minimum by (A3), since $\sigma>1$. This comparison is rigorous by truncating the convergent analytic series at a sufficiently large fixed order, using that the chosen finite minimum is fixed. On an arc where the leading coefficient is nonzero and $A\ne0$ the sum cannot vanish, as required. This gives (G21) and (G22) on (A1). It already excludes a nonlinear uncorrected match, while the full real derivative requires the separate determinant argument in mirror-algebraic-law.md.
