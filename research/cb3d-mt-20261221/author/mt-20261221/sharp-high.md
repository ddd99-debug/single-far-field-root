# Paying all mirror-odd moments and preserving the axis equations

## 1. Actual singular tests with a gap in azimuth

In this chapter $(a,u,s)$ are still scaled, the wave number is $\delta>0$, and $r$ is another small number, chosen independently of sufficiently small $\delta$. Fix $\lambda>1$. Use the variables $\xi$, $R=|\xi|$, $\rho=(\xi_a^2+\xi_u^2)^{1/2}$, $\phi$ in the $(a,u)$ plane, and the weight $w_*$ given by $w$ in (H1) of sp7-helmholtz, with $\gamma=1$. It is unrelated to the axis shift $w(s)$ of (E27). Use that chapter's measured set $\mathcal A$, angular projection $J$ off modes $|m|\le2$ and Hilbert space
$$
     \mathcal D=J L^2(\mathcal A,w_*^2\,d\xi;\mathbb R).
$$
For $x\in\mathcal D$, use the **auxiliary** real potential
$$
 V_x(X)=\int_{\mathcal A}
   \frac{r\cos(\delta|X-Y|)}{R |X-Y|}\,x(\xi)w_*^2(\xi)\,d\xi ,
             \qquad Y=r\xi/R^2 .                                 \tag{H20}
$$
All sources satisfy $Y_a<0$, $|Y|\le r$. This is an ordinary signed volume density after the real inversion (and absorption of a constant $4\pi$ for the fundamental solution convention). We only evaluate on $a\ge0$. For every fixed nonnegative integer $p$,
$$
       \|V_x\|_{C^p(a\ge0,\ |X|\le C_0)}
                   \le C_p r^{-p}\|x\|_{\mathcal D}.                \tag{H21}
$$
Indeed $|X-Y|\ge |Y_a|=r \rho|\cos\phi|/R^2$, and all fixed powers of $R,\rho^{-1},|\cos\phi|^{-1}$ are absorbed in the squared integral by the weight. Apply Cauchy–Schwarz. Even the additional weight $\exp(c\Phi(r/|Y|))$ for some fixed $c>0$ on the absolute density times any fixed $|Y_a|^{-j}$ is admissible. Here $\Phi(R)=R^2/\log^\lambda(e+R)$; constants may depend on $r$ in the individual integral estimates. Away from a fixed neighborhood of the origin every fixed derivative is bounded by $C_p r\|x\|$ for small $r$, by separation. For each fixed $r$ the potential map sends weak convergence on bounded Hilbert balls to smooth convergence on fixed closed half-boxes by these uniform bounds and pointwise weak continuity.

At each axis point $(0,0,s)$ all derivatives with at most two transverse differentiations vanish exactly. The kernel there is independent of source azimuth, and differentiating it up to twice transversely introduces angular powers of order at most two. These integrals vanish by angular orthogonality in $\mathcal D$. At the origin the same argument says that the harmonic coefficients of the formal jet have no modes $|m|\le2$ (use the differentiation formula below).

For any homogeneous harmonic polynomial $P_n$ of degree $n$ use $P_n(\partial)$ for its constant coefficient differential operator. Then
$$
  \frac{r^n}{(2n-1)!!}\,P_n(\partial_X)V_x(0)
     =\left\langle x,J(P_n S_n(\delta r/R))\right\rangle_{\mathcal D},   \tag{H22}
$$
with the entire radial series of (H3) of sp7-helmholtz. The formula holds also for $n=0$ with the empty factorial one. To verify it, contraction with a trace-free symmetric tensor gives
$$
 P_n(\partial_X) h(|X-Y|)
     =P_n(X-Y)(d^{-1}\partial_d)^n h(d),\qquad d=|X-Y|.
$$
Terms with a pair of contracted indices drop out. Apply this to each term of $\cos(\delta d)/d$ at $X=0$. The leading radial coefficient with the sign from $P_n(-Y)$ is $(2n-1)!!d^{-2n-1}$. After removing this factor, successive coefficients of $(\delta d)^{2j}$ have ratio $1/[2(j+1)(2n-1-2j)]$ by the differentiated powers. Substitution of $Y=r\xi/R^2$ gives (H22). This computation has not discarded any regular or singular Helmholtz order.

## 2. Solving for the high modes of an analytic input

For a homogeneous Helmholtz jet the scalar derivatives $P_n(\partial)$ for all homogeneous harmonics determine the jet. Indeed after subtracting terms of lower degree, the next difference is harmonic and the pairing with itself is a sum of factorial-weighted coefficient squares on real polynomials. The pairing is invariant under orthogonal changes of variables by tensor contraction. In particular the mirror-odd part is tested by the antisymmetric harmonics alone. To see the separation by angular order without any spectral assumptions, apply the rotations of $(a,u)$ and Fourier project this finite polynomial identity.

Let $E$ be a real analytic Helmholtz solution in a fixed ball, with holomorphic bound $C_E$ on a fixed complex neighborhood of zero. Suppose its antisymmetric formal part under $a,u$ interchange has no modes $|m|\le2$. On the finite test space of sp7-helmholtz define
$$
       \mathscr L_E(P)=
             -\sum_{n\ge3}\frac{r^n P_n(\partial)E(0)}{(2n-1)!!}.          \tag{H23}
$$
On the unit ball of $\|J\mathcal H_{\delta r}P\|_w$ its contribution from $n\ge j$, $j\ge3$ fixed, is at most $C_j r^j C_E$ for small $r$. In fact (H5) gives a uniform bound of $P$ on a fixed ball. The homogeneous coefficients are bounded by $C^{n+1}$ from the harmonic ball Poisson formula at complex arguments in a small polydisk, followed by Cauchy. Likewise every order-$n$ derivative of $E$ has size at most $C^{n+1} n! C_E$, and $n!\le(2n-1)!!$. The number of monomials grows polynomially. Thus the series of bounds is geometric for small $r$. For a bound $D_3$ on the third homogeneous antisymmetric coefficients we obtain a norm bound
$$
        \|\mathscr L_E\|\le C(r^3D_3+r^4 C_E).                     \tag{H24}
$$
The $C_E$ here can always be computed after subtracting any analytic symmetric function.

The Riesz representative $x'$ of (H23) on the closure in $\mathcal D$ of the vectors $J\mathcal H_{\delta r}P$ exists and obeys (H24). The map is well-defined by the lower bound (H4) and the harmonic estimates (H5). It uses real scalars. By (H22) the jet of $E+V_{x'}$ is mirror symmetric. The weights, measured set and projection are fixed as $\delta r$ is chosen, and we will use continuity for fixed $\delta,r$ only. Convergence of each Taylor coefficient of $E$ with uniform analytic bounds implies norm convergence of $x'$ by the geometric series just proved.

## 3. The analytic input actually supplied by the axis solve

Use the axis construction (E22)–(E25) with $V=V_x$. Use $A=C_2\|x\|$ in that construction by (H21) and separation. Define
$$
                E=F-V_x=B+\mathscr P_\delta g-V_x .
$$
In a fixed central half-box, $E(0,u,s)=u^4 b(s)-\delta u^3$ and $E_a(0,0,s)=0$. Thus the analytic recovery of cost8-axis applies. Moreover $E$ vanishes on the axis and there its first transverse derivatives and both pure transverse second derivatives vanish by the trace, the equation and the axis condition. The antisymmetric part has zero transverse Taylor terms through degree two, because the mixed term $au$ is symmetric. This gives precisely the required angular gap: for transverse order $m$ the coefficients of the mode are determined by the coefficient of its lowest power $\rho^{|m|}$ as an analytic function of $s$. The successive powers $\rho^{|m|+2j}$ are obtained by applying $-(\partial_s^2+\delta^2)$ to the preceding coefficient and dividing by $4j(j+|m|)$ by the equation. This proves the gap for the whole jet.

We now check the estimate at order three separately. Let $B_*$ be the analytic solution with zero planar value and normal derivative $u+3\delta u^2$ on the plane. Its odd Cauchy series converges uniformly on each fixed box by the factorial denominators, since the tangential operator consists of $\partial_u^2+\delta^2$ on polynomials of degree at most two. It differs from $T_2+\delta T_3^o$ by $O(\delta^2)$ on fixed real and complex boxes. Put
$$
               E_*=B_*+\mathscr P_\delta(-\delta\chi(s)u^3\psi(u)).
$$
The Poisson term is odd in $u$ and even in $s$. Its normal derivative along the axis vanishes and its trace in the central box is $-\delta u^3$. It has no terms of degrees below two: oddness leaves only a possible linear $u$, excluded by the trace. Its degree-three term is exactly $\delta(-u^3+3a^2u)$ by the harmonic equation at that degree and the trace, with no other possible monomials by these parities. The degree-two term is a multiple of $au$. Thus the third jet of $E_*$ is symmetric. The analytic estimate of cost8-axis applied to the Poisson term gives a complex bound $C\delta$ there. In particular $E_*-T_2$ has size $O(\delta)$ in that fixed analytic neighborhood.

On a fixed real half-box,
$$
                   \|E-E_*\|_\infty\le C(\delta^2+\|x\|).           \tag{H25}
$$
Indeed $B-B_*$ is $O(\delta^2)$ by (E22). The change in the data for the Poisson term has that stated bound by (E23), (E24), (H21), and the real supremum estimate for (E20) suffices. The difference $E-E_*$ again has the trace and derivative required by cost8-axis, with $d=0$ there; hence (H25) holds on a fixed smaller **complex** ball. In (H24) one may take $D_3=C(\delta^2+\|x\|)$ and $C_E=C(\delta+\|x\|)$, by subtracting $T_2$. This is where the cubic term of the chosen sign and the second order pressure of $B$ enter. In particular
$$
               \|x'\|\le C r^3(\delta^2+\|x\|+r\delta) .          \tag{H26}
$$
All constants are uniform in the indicated small parameters for fixed bounds in (E22). Choose $M_1>4C$ and the ball
$$
                  \|x\|\le M_1 r^3(\delta^2+r\delta).
                                                                  \tag{H27}
$$
Choose $r$ sufficiently small first, then $\delta$ sufficiently small. The map to $x'$ stays inside (H27). For fixed $\delta,r$, weak convergence of $x$ on this ball and smooth convergence of $B$ give norm convergence of $x'$, by (H21), the continuity of the axis construction, (H25), and (H23). For the analytic convergence one may also take subsequences on the fixed complex ball and use identity on the real half-box. This proves compactness and continuity of this part of the map. No uniform convergence issue over a varying number of harmonic tests remains.

## 4. The full displaced graph on the reference piece

We need a genuine graph on the whole measured support of (E24), not just its germ. In the following estimates $r$ is already fixed small, with $\delta$ subsequently small. For $v=u-w(s)$, $|s|\le2L$, $|v|\le 3$, write
$$
                     g(u,s)=v^3 C_*(u,s).
$$
By (E23)–(E24), (H21), (H27),
$$
 \begin{gathered}
             C_*\le0,\qquad \|C_*\|_{C^j}\le C_{r,j}\delta
                       \quad (0\le j\le 9),\\
             C_*\le-\delta/2\quad (|u|,|s|\le1/4).
 \end{gathered}                                                     \tag{H28}
$$
In fact $w=0$ on the support of $\theta$, where $\psi=\chi=1$. The quotient of the last term by $u^3$ is bounded by $C r^{-3}\|x\|\le C M_1(\delta^2+r\delta)$ by the exact zero through order two and Taylor's integral formula. Take $r$ and then $\delta$ small enough to make this at most $\delta/4$. The $b$ correction is supported where $\chi=1$ and has $|v b|\le\delta/4$ by (E23). The remaining regions have just the nonpositive cubic factor times cutoffs. Derivatives follow by using the same integral formula and (H21), with $r$ fixed. The function $C_*$ is smooth to all orders by the axis result. The field $F$ is $O_r(\delta)$ close to $au$ in $C^5$ on a fixed smaller half-box still containing the support (allowing small positive $a$), by (E20),(E22) and the corresponding bounds through sufficiently many orders on $g$. In particular the needed $C^5$ bound uses at most nine derivatives of the datum by the local lift and Sobolev estimate.

To find the graph, put $a=v^2 h$. The exact equation after removing $v^3$ is
$$
 0=C_*+h\int_0^1 F_{au}(0,w(s)+\sigma v,s)\,d\sigma
           +v h^2\int_0^1(1-\sigma) F_{aa}(\sigma v^2 h,u,s)\,d\sigma .
                                                                  \tag{H29}
$$
This uses (E25), and holds through $v=0$ as a smooth equation. Its derivative in $h$ is at least $1/2$ for sufficiently small $h\ge0$, and its value at zero is nonpositive. There is a unique small nonnegative root, with $C^2$ norm $O_r(\delta)$ by implicit differentiation. Smoothness, including at the zero root, follows by the ordinary implicit theorem using smooth extension from the closed half-box for this purpose only. No actual value in the physical field is needed below the reference plane. Put
$$
                            H(u,s)=v^2 h(u,s)\ge0 .
$$
The root is zero where $C_*=0$. In particular the smooth compactly supported extension by zero to the whole plane is valid. Across $|s|=2L$ the derivatives tend to zero to every order because $C_*$ has this property, the coefficient functions in (H29) have bounded derivatives up to that edge, and the implicit derivative is separated from zero. Equivalently extend the right-hand side smoothly, continuing the displayed integral formula for its coefficients, and solve where the constant term has become identically zero. At $|v|=3$ there is already an open zero collar. The dependence on converging data for fixed $r,\delta$ is continuous in $C^2$ and, for smooth convergence, to every fixed order. This proves a true zero graph $F(H,u,s)=0$ above the entire reference piece.

Near zero $H=u^2 h$ and $h(0,0)>0$, with upper and lower bounds by fixed positive multiples of $\delta$. The representation $F=E+V_x$ satisfies all hypotheses of cost8-root, by (H20), the weight estimate after (H21), and (H25). Its $F_{au}(0)$ is $1+O_r(\delta)$ and $F_{uuu}(0)/6<0$ by (H28). Therefore on a fixed small real disk for the chosen parameters
$$
        |H(Y)-T_{N-1}H(Y)|
         \le C^{N+1}[N!\log^{\lambda N}(e+N)]^{1/2}|Y|^N,\qquad N\ge1 .
                                                                  \tag{H30}
$$
The constants are permitted to depend on the chosen $r,\delta$ but not on $N$.

