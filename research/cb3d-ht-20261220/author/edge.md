# A second edge equation and the two real phases at the fixed poles

Author proof. The recurrence (24) is also a specialization of the frozen [R1401, Proposition 177](../baseline/R1401.md): there take $X=Y=1/\sqrt2$, giving $P=-H/4$, $G=-P'$, $Z=-K$, $L=-J$ and $V=-L+P''/2+\kappa^2 Z+P/4$. The verification below is independent. The application here is the five-jet calculation and the spectral split with the forced half-turn endpoint conditions, not the existence of that recurrence. Use the full original problem. This test needs a single exposed circular edge and five transverse derivatives of the actual walls. Analytic or rotational continuations of the walls are unnecessary.

**Consequence for the one-circle experiment.** In the radial template use the jet at $t=u_1=0$ of
\[
       r_\pm=r_0\,[1\pm(t/(1+t^2)+\epsilon t^3 u_3+\delta t^4 u_2)] .
\]
For all but a countable set of $\epsilon$ in $(-1/32,1/32)$ there is no matching at **any** scale $k r_0$, with arbitrary $\delta$, arbitrary changes beyond these jets and arbitrary other geometry preserving the legal half-turn pair and exposure of this circle. More strongly, on every bounded range $0<kr_0\le M$ all sufficiently small nonzero $|\epsilon|$ are excluded. The smallness is relative to $M$, with no condition on the continuation of the jets. We retain both full real phases and the restrictions at both poles. The argument includes surfaces not satisfying the source-ball hypothesis, nonanalytic perturbations and other common-fluid components. A second conclusion below computes the edge test for the two torus seams. Neither conclusion eliminates all solutions of (T).

## 1. Local coordinates and the admissible real space

Scale an exposed circle of physical radius $a$ to unit radius. Call its azimuth $s$ of period $2\pi$, the displacement in the circle plane along its radius $x$, and the displacement normal to that plane $y$. Set $\kappa=ka$ and use
\[
       x=r\cos(t-\pi/4),\qquad y=r\sin(t-\pi/4).
\]
Here $t$ denotes a transverse polar angle **only** in these local coordinates. The open common fluid towards increasing $x$ is the quadrant between the two rays of angles $0,\pi/2$ to first order. Assume the two sheets in this plane have angular expansions
\[
   t_j=j\pi/2+b_j r+c_j r^2+d_j r^3+e_j r^4+O(r^5),
                  \qquad j=0,1.                                  \tag{22}
\]
All coefficients are smooth periodic functions of $s$. They describe the actual surfaces through degree five in rectangular coordinates.

The two physical solutions have identical one-sided jets along the edge. They agree in the common exterior wedge by Rellich and continuation and all derivatives extend separately to each legal wall. The Taylor series thus vanish formally on both walls. With $V=\sqrt{1+x}\,U$ the equation for either real phase is
\[
      (\partial_x^2+\partial_y^2)V+
            [\kappa^2+(1+x)^{-2}(\partial_s^2+1/4)]V=0.             \tag{23}
\]
Here a real phase means a real linear combination of the real and imaginary parts. By the unit incident plane and decay no nonzero combination is identically zero in its connected own exterior. For the half-turn match every phase has jets carried by $R$ to the jets at the paired point, because $U_B(X)=U_A(RX)$ and the jets coincide. The use of the wedge does not equate any hidden fields.

For clarity, each such phase has finite vanishing order at any point of the edge. We include the local frequency argument used for this purpose in the literature underlying R147 and R151. Lift a real Helmholtz solution $v$ to the harmonic function $e^{\kappa z'}v$ in one extra variable. In smooth normal coordinates at the one smooth wall reflect the zero-trace function oddly and the tangential and normal diagonal metric-density blocks evenly. The mixed normal-tangential block vanishes. The resulting weak equation is $\operatorname{div}(G\nabla f)=0$ with Lipschitz symmetric positive coefficients, $G(0)=I$ in orthonormal coordinates. The fluxes cancel at the reflecting plane. On the radius $r$ sphere put $\nu=X/r$, $\mu=\nu\cdot G\nu$, $Z=GX/\mu$ and
\[
       H_f=\int_{\partial B_r}\mu f^2,\quad
       D_f=\int_{B_r}\nabla f\cdot G\nabla f .
\]
For a nontrivial germ both are positive at all small radii, by the Dirichlet identity and interior continuation on the original side. With $n$ the lifted dimension, for almost every radius,
\[
   H_f'=((n-1)/r+O(1))H_f+2D_f,\qquad
   D_f'=((n-2)/r+O(1))D_f+
                    2\int_{\partial B_r}(\nu\cdot G\nabla f)^2/\mu .
\]
Indeed in the first identity replace $\mu\partial_r f$ by the conormal, integrating the difference by parts on the sphere. The difference vector $\mu\nu-G\nu$ is tangential, $O(r)$ with bounded tangential derivative. For the second integrate the divergence of
$Z(\nabla f\cdot G\nabla f)-2(Z\cdot\nabla f)G\nabla f$, using $Z\cdot\nu=r$ and $\nabla Z=I+O(r)$. The identities hold by piecewise smooth calculation, since the first derivatives match across the reflecting plane and the coefficients are continuous. Cauchy–Schwarz on $D_f=\int_{\partial B_r} f\,\nu\cdot G\nabla f$ gives $(\log(rD_f/H_f))'\ge-C$. Thus $rD_f/H_f$ stays bounded towards zero, so integrating the first identity gives a power lower bound on $H_f$. This rules out infinite order.

Take the least transverse degree $m$ with nonzero coefficient function on the whole circle. If none existed, all mixed derivatives would vanish there. By (23) and the two zero rays, $m\ge2$ is even, and the term is $r^m A(s)\sin(mt)$ for a real nonzero **function** $A$. No assumption of pointwise nonvanishing is made. Write $b=b_0,\ B=b_1,\ c=c_0,\ d=d_0,\ D=d_1,\ e=e_0,\ E=e_1$. The first resonance is $c_1=-c$ wherever $A\ne0$, consistent with the untwisted R147 condition. We take $c_1=-c$ on the whole circle as a geometric hypothesis below. 

## 2. A second, different compatibility condition

Use primes for $s$ derivatives. Define
\[
\begin{split}
 H&=8Bb+2\sqrt2(B-b)+4c-1,\qquad K=2Bb+c,\\
 J&=Bb(B^2+b^2)/3-2(Bd+Db)+E-e+B'b',\qquad q=(m+1)(m+3).
\end{split}
\]
A necessary equation for the first coefficient is
\[
 H(A''+A/4)-(m+1)(H'A'+H''A/2)+4(\kappa^2 K+q J)A=0.         \tag{24}
\]
In particular when $H$ never vanishes, set $A=|H|^{(m+1)/2}v$. This gives the scalar equation
\[
       v''+[1/4+\kappa^2\,4K/H+q W]v=0,\qquad
       W=4J/H-(H'/2H)^2 .                                    \tag{25}
\]

Here are derivation and exact arithmetic instructions for (24). Write the successive terms as $r^{m+j}P_j(s,t)$, $P_0=A\sin mt$. Put $X(t)=(\cos t+\sin t)/\sqrt2$, $T=\partial_s^2+1/4$, $V_0=T+\kappa^2$. For $j=1,\ldots,4$ form
\[
 S_j=V_0 P_{j-2}-2X T P_{j-3}+3 X^2 T P_{j-4}
\]
omitting negative indices. The first four recurrences from (23) are $(\partial_t^2+(m+j)^2)P_j=-S_j$. To get a particular $R_j$, multiply each sine and cosine coefficient at frequency $m+i$ by $-1/[(j-i)(2m+j+i)]$. The shifts in $S_j$ satisfy $|i|\le j-2$. Keeping a formal sine at frequency zero causes no problem. Define $h_{j,l}$ as the negative of the order-$j$ coefficient in
\[
 R_j(s,l\pi/2)r^j+
 \sum_{i<j}r^i P_i(s,l\pi/2+b_l r+c_l r^2+d_l r^3+e_l r^4)
\]
divided by $(-1)^{lm/2}$. Complete $R_j$ with a cosine and sine at $m+j$. Their coefficients for $j=1,3$ are $(h_{j,0},(-1)^{(j-1)/2}h_{j,1})$. For $j=2$ compatibility gives $h_{2,0}+h_{2,1}=-m(c_0+c_1)A$ and the pair is $(h_{2,0},C)$ with arbitrary $C(s)$. In particular
\[
 P_1=-m A[b\cos((m+1)t)+B\sin((m+1)t)],\qquad
 h_{2,0}=m A((m+1)bB-c).
\]
At $j=4$ the required difference $4q(h_{4,0}-h_{4,1})/m$ has coefficients
\[
\begin{array}{c|c}
 A''&H\\
 A'&-(m+1)H'\\
 A&H/4-(m+1)H''/2+4\kappa^2K+4qJ\\
 C,C',C''&0.
\end{array}
\]
For a direct check, a pair $(f,g)$ at shift $i$ means $f\cos((m+i)t)+g\sin((m+i)t)$. Differentiation rotates the pair to $(m+i)(g,-f)$, and multiplication by $X$ sends it to $(f-g,f+g)/\sqrt8$ at $i+1$ and $(f+g,g-f)/\sqrt8$ at $i-1$. At the second endpoint use the row $(\cos(i\pi/2),\sin(i\pi/2))$ after sign division. These instructions give the table by expansion up to degree four only. The first block of edge-identity.py verifies the identity as a rational-function identity with independent derivative variables. There is no truncation in $m$ and no arbitrary omission of the free coefficient $C$. Substitution gives (25).

## 3. Invariant meridian and its spectral split

Take $a=r_0$ and orient the edge by $(0,\sin s,\cos s)$ in scaled physical coordinates. The normal $y$ in (22) is the original first Cartesian direction. Reflection by the half-turn sends $(s,x,y)$ to $(-s,x,-y)$. Thus
\[
                A(-s)=(-1)^{m/2+1}A(s).                        \tag{26}
\]
In particular this uses *both* fixed poles, not a chosen sign of one square root. Put $j=\epsilon\cos s$, $l=\delta\sin s$. To avoid confusion denote the input $u_1$ by $t_0=y/\mathcal R$ where $\mathcal R=\sqrt{(1+x)^2+y^2}$. The plus wall is
\[
 \mathcal R=1+t_0/(1+t_0^2)
                      +(j t_0^3+l t_0^4)\sqrt{1-t_0^2}+O(y^6).
\]
The corresponding graph is
\[
 x=y-\tfrac32y^2+(j+\tfrac32)y^3+
     (-4j+l-\tfrac{17}8)y^4+(15j-5l+\tfrac{19}8)y^5+O(y^6).
\]
The other graph results from $y\mapsto-y,\ l\mapsto-l$. For explicit conversion of a plus graph $x=y+P y^2+Q y^3+S y^4+T_5 y^5$ let $t=\pi/2+\beta$ in (22). Use $-\sqrt2 r\sin\beta=P y^2+Qy^3+S y^4+T_5 y^5$ with $y=r(\cos\beta+\sin\beta)/\sqrt2$, through degree five. Then
\[
 \begin{aligned}
 B&=-P/\sqrt8,\quad c_1=-PB/\sqrt2-Q/4,\\
 D&=B^3/6-Pc_1/\sqrt2-3QB/4-S/\sqrt{32},\\
 E&=B^2 c_1/2-P(D-2B^3/3)/\sqrt2
                -Q(3c_1+3B^2/2)/4-SB/\sqrt2-T_5/8 .
 \end{aligned}
\]
Negate these four coefficients with $l$ replaced by $-l$ for the other ray. Thus $B=3\sqrt2/8$, $c_1=(3-4j)/16=-c$ and
\[
 H=j-1,\qquad 4K=j-3,\qquad 16J=6j^2-9j+1,\qquad
 W=\frac{-\epsilon^2+6j^3-14j^2+10j-1}{4(j-1)^2}.               \tag{27}
\]
In particular $l$ is allowed to break a further symmetry of the two walls. Its cancellation is through this order only.

By (26) the conditions for (25) on $[0,\pi]$ are Neumann at both ends for $m\equiv2\bmod4$, Dirichlet at both ends for $m\equiv0\bmod4$. For $|\epsilon|<1/32$ the weight $4K/H$ is positive bounded away from zero and $W$ strictly negative bounded away from zero, by (27). For each even $m$ this is a regular separated Sturm–Liouville problem in the parameter $x_*=\kappa^2$. The eigenvalues are simple and can be indexed as analytic functions $x_{m,n}(\epsilon)$ from zero, where $n=0,1,\ldots$ for Neumann and $n=1,2,\ldots$ for Dirichlet. Indeed the two-point shooting determinant is analytic by the ODE series, with nonzero derivative at every root by the Wronskian identity (the integral of the positive weight times the squared solution is nonzero). The ordered eigenvalues continue on the interval by the variational principle and boundedness of coefficients for fixed $m$. On a bounded range of $x_*$ only finitely many $m,n$ occur uniformly, by comparison to the form of $-\partial_s^2+c_0q-1/4$ with $c_0>0$, and a bounded weight.

We show no two different indices have identical analytic eigenvalues. At zero,
\[
     3x+\tfrac12=n^2+(m+2)^2/4,\qquad x=x_{m,n}(0).
\]
For a coincidence fix this same $x$ for the two indices. The first derivative vanishes by reflection $s\mapsto\pi-s$ or by orthogonality. Write $x_{m,n}=x+\epsilon^2 x_2+O(\epsilon^3)$ and set $B_*=2x+2q,\ C_*=2x+3q/4$. The bracket in (25) becomes
\[
     n^2+\epsilon B_*\cos s+
           \epsilon^2(3x_2+C_*\cos^2 s-q/4)+O(\epsilon^3).
\]
At order one solve $(\partial_s^2+n^2)v_1=-B_*\cos s\,v_0$ orthogonally to the original sine or cosine. At order two take the inner product with $v_0$. This gives
\[
   3x_2=-x-q/8+\frac{B_*^2}{2(4n^2-1)}
       +\begin{cases}
           (B_*^2-C_*)/4 & n=1,\ \text{Neumann},\\
          -(B_*^2-C_*)/4 & n=1,\ \text{Dirichlet},\\
           0 & \text{otherwise}.
         \end{cases}                                          \tag{28}
\]
For $n\ge2$ the two adjacent coefficients of $v_1$ in the same trigonometric family are $-B_*/[2(2n-1)]$ at $n-1$ and $B_*/[2(2n+1)]$ at $n+1$. At $n=0$ use $B_*\cos s$ alone. For $n=1$ the even solution uses the constant $-B_*/2$ and the term $(B_*/6)\cos(2s)$, the odd solution just $(B_*/6)\sin(2s)$. This also gives the exceptional terms in (28).

At fixed $x$ one has $4n^2-1=12x-q$. For $n\ge2$ the right side of (28) is strictly increasing in $q$: its derivative is
$-1/8+4(x+q)/(12x-q)+2(x+q)^2/(12x-q)^2>0$. The same expression without the exceptional term extends through $n=1$, where the Neumann correction is strictly positive. At $n=1$ Dirichlet the value is $-x-q/8-B_*^2/12+C_*/4<-x-q/8$ since $q\ge15$. Thus it lies below every competing $n\ge2$, which has smaller $q$. The $n=0$ value $-x-q/8-B_*^2/2$ is smaller still, as its $q$ is four larger than that at $n=1$. Equal $n,x$ already force equal $m$. This proves splitting for all pairs.

Finally, all real phases of a match make a real two-dimensional space. If their least degrees differ, two distinct indices must give the same $x_*$. If their least degrees agree, the corresponding allowed coefficient space at that degree is one-dimensional by the separated problem. A real combination cancels the entire leading function and must have a higher finite leading degree. Again two indices coincide. The countable union of the discrete coincidence sets is countable. Uniform finiteness of indices on bounded scale ranges and (28) give the stronger punctured neighborhood assertion. This proves the stated exclusion, without inferring anything about the existence of a match at exceptional parameters.

## 4. The two torus circles, corrected coordinate computation

For the specified torus write $\lambda=L/a>1$, $t=\cos s$, $Q_0=\lambda+t$ and $\kappa=ka$. Here $s$ runs around the meridian circle and $y$ is the scaled signed longitudinal Cartesian coordinate into the positive half-turn. At the first seam put $X=Q_0+xt$, $\rho=\sqrt{X^2+y^2}$ and
\[
      s'=\sqrt{(1+x)^2+2(1+x)t(\rho-X)+(\rho-X)^2}.
\]
The moving angle in the input profile satisfies $\cos\theta=(\rho-\lambda)/s'$. Thus one must keep the factor $(\lambda+\cos\theta)/\rho$, even when computing the quadratic coefficient of the graph. The plus graph satisfies
\[
 s'-1=y\left[1-\frac{(\rho-\lambda)(s'-1)}{\rho s'}\right]
                     \frac{1+\zeta y^3 X/\rho^4}{1+M y^2/\rho^2}.
\]
For direct substitution put $u=1-t^2$ and write $x=y+P y^2+Q y^3+S y^4+T_5 y^5+O(y^6)$. With $q_0=Q_0$ the coefficients are
\[
\begin{split}
 P&=-3t/(2q_0),\qquad Q=(5t^2/2-M)/q_0^2,\\
 8q_0^3 S&=32Mt-5q_0u-54t^3+5t+8\zeta,\\
 8q_0^4 T_5&=8M^2-132Mt^2+8M+5q_0^2 u+18q_0tu+158t^4-23t^2-40t\zeta.
\end{split}
\]
These follow using $\rho-X=y^2/(2X)-y^4/(8X^3)+O(y^6)$ and expanding $s'$ as $1+x+t(\rho-X)+u(\rho-X)^2/(2(1+x))+O(y^6)$. The other branch uses $y\mapsto-y,\zeta\mapsto-\zeta$. Thus the angular conversion above gives $B=3\sqrt2\,t/(8q_0)$, $b=-B$ and $c_1=(4M-t^2)/(16q_0^2)=-c$. This verifies the cubic compatibility despite the term with $\zeta$. The frame is untwisted. The second circle has the same computation under half-turn and exchange of the faces. The second test with $D_0=M+\lambda(\lambda-t)$ is
\[
 H=-\frac{D_0}{q_0^2},\qquad
 \frac{4K}H=\frac{M+2t^2}{D_0},\qquad
 16q_0^4 J=2M^2+M(3t^2-4)-7\lambda^2 u+\lambda t u,
\]
\[
 4q_0^2D_0^2 W=-2M^3+M^2 t^2+(M-2M^2)\lambda(\lambda-t)
                    -2M\lambda^2u-2\lambda^3q_0u .
\]
For $M>1$ the weight is positive and $W$ strictly negative. The allowed coefficients satisfy the *periodic* condition. The two circles are exchanged, so it would be incorrect to impose (26) separately on either of them. The sum of the periodic kernel dimensions over even $m$ must be at least two by the leading-function cancellation argument. For fixed $M,\lambda$ only finitely many degrees and spectral values occur in each bounded $\kappa$ interval. This is a constraint on the five-jets even if the rest of the room is varied to tune its spectrum. The formulas do not assert simultaneous matching at any listed value.

The symbolic checks in edge-identity.py use exact rational arithmetic. Solving a finite set of periodic equations numerically would not imply existence of two compatible wall traces or physical equality. The archived first attempt in superseded/ incorrectly dropped the square-bracket factor in this section and is withdrawn. The one-circle calculation is separate.
