# Moving full circles in the transverse moment return

We give sharp upper and lower bounds with no separation condition on the moving circles. The same proof includes the finite central order, the critical weight and a source-free gap. We work with the local true operator and real controls of (RG1)–(RG9). The physical feedback and the choice of a material are separate.

## 1. Statement

Use the symmetric zero Dirichlet tube $d<T$ of (ED1) in **edge-dual-odd**, with
$$
 z=a+iu,\quad d=|z|,\quad t=(a+u)/\sqrt2,\quad
 x=(u-a)/\sqrt2,\quad \rho=b+t,\quad M(a,u)=(u,a).
$$
Conjugation of the physical field by $\sqrt\rho$ gives the angular operators
$$
   {\cal L}_n=-\Delta_z+\mathcal V_n(t),\qquad
   \mathcal V_n(t)=(n^2-1/4)/(b+t)^2-1 .
$$
Fix $0<R\le T/8$, $R<R_1\le T$, $K>0$, and a sufficiently small $r\ll R$. We may decrease $r$ throughout the initial choices, independently of all orders, nodes, multiplicities and angular frequencies. For $0\le\varepsilon<r$ the observed source region in each meridian is
$$
                 \mathcal O_\varepsilon
            =\{\varepsilon<d<r,\ a<-K d^2\}.
$$
Let $w$ be a real radial multiplier with
$$
 e^{-A_2\phi(d)}\le w(d)\le e^{-A_1\phi(d)},\qquad
                   0<A_1\le A_2<\infty .                           \tag{LP1}
$$
We use either of the following profiles.
* For $0\le\lambda\le2$ take $\phi(d)=d^{-2}\log^{-\lambda}(1/d)$. This includes the equivalent bounds for the logarithm $\log(e+1/d)$. Put
$$
      \Lambda(H)=1+\int_1^{\log(e+H)} y^{-\lambda}\,dy .
$$
* For the uniform running budgets of (EB2)–(EB3) in **edge-dual-budget** take $\phi(d)=d^{-2} W(d^{-2})$ and $\Lambda(H)=1$. Here $W$ can be any profile satisfying the estimates of (EB3) with the same constants.

Use the following symmetric and odd rows with fixed $l_0\ge4$.
$$
 \begin{array}{ll}
   \partial_t^i\big|_{x=t=0}, &0\le i\le l_0,\\
   \partial_x\partial_t^i\big|_{x=t=0}, &0\le i\le J,\\
   \partial_x\partial_t^i\big|_{x=0,t=t_l}, &0\le i<m_l .
 \end{array}                                                        \tag{LP2}
$$
Here $J\ge l_0$, the list is initially finite, $0<t_l\le r$ are distinct, and $m_l\ge1$ are integers. Repeated specifications at an identical location are treated by taking the largest multiplicity. Set
$$
 H=J+1+\sum_l m_l,\qquad
 S=\sum_l m_l t_l^2,\qquad
 \mathcal C=\Lambda(H)+\frac{S+H\varepsilon^2}{r^2}
                             +\log\frac r{r-\varepsilon}.          \tag{LP3}
$$
The letters $S,H$ here denote numbers only. For a real linear combination $D$ of (LP2), let $Y_{n,D}(z)=D_y G_n(z,y)$, where the evaluations are part of $D$ and $G_n$ is the Dirichlet Green kernel. Set $N=|n|$. Then
$$
 \sup_{R/2\le d\le2R}
   \big((1+RN)|Y_{n,D}|+R|\nabla_z Y_{n,D}|\big)
 \le e^{C_r\mathcal C-c_b NR}
               \|wY_{n,D}\|_{L^2(\mathcal O_\varepsilon)} .
 \tag{LP4}
$$
In fact the coefficient of $(S+H\varepsilon^2)/r^2$ in the exponent can be chosen independently of small $r$. The $\Lambda(H)$ coefficient can use the fixed radii. Constants can depend on $b,K,A_1,A_2,l_0$ and the fixed tubes, but are uniform in $\lambda$ or the running profile, $n$, and all data of the list. Complex combinations are allowed by considering real and imaginary parts.

For a real homogeneous conjugated solution $B$ in $d<R_1$, let $\|B\|$ be its $L^2$ norm there for the product measure. Let $\mathcal P X$ be the conjugated Dirichlet solution in the full tube with source $w X$ extended by zero from $\mathcal O_\varepsilon\times S^1$, using the physical conversion in **ring-low**. There exists a real linear control with
$$
  D(B+\mathcal P X)(\theta)=0
     \quad\text{for every row and every angle},\qquad
  \left(\sum_n e^{2c|n|R}\|X_n\|_2^2\right)^{1/2}
             \le C_r e^{C_r\mathcal C}\|B\| .                      \tag{LP5}
$$
At the seam take derivatives from the source-free observation side. Away from zero each new measurement is on an ordinary interior circle. The odd rows are equivalent to the same vanishing rows of the physical field divided out of the conjugation, since $\partial_x\sqrt\rho=0$ and the successive $t$ rows form an invertible triangular transformation.

For **each fixed** $B$ with $B-B\circ M$ nonzero, every control solving just the odd rows satisfies, for all $H$ sufficiently large in terms of that input,
$$
                  1+\|X\|_2\ge c_{B,r}\exp(c\,\mathcal C).
 \tag{LP6}
$$
The positive constants are independent of $J$, the node data and $\varepsilon$. For every $H$ this holds with the final width term of (LP3) omitted, and for $B=\sqrt\rho\sin x$ the full bound holds at every $H$. The qualification for small row counts is necessary since a particular input could already vanish on a short prescribed list. This gives the two-sided scale in the logarithm of the cost. The two exponential rates need not have identical numerical coefficients. Section 8 gives the uniform estimate (LP23) for a varying odd input. The conclusion does not assume any positive odd input in a physical feedback problem.

In particular with zero gap and $\lambda>1$ fixed or a running budget, adding arbitrarily many circles costs at most a factor $\exp(C S/r^2)$ on top of a uniform upper bound for the whole central jet. Both the low rows and the angular gain in (LP4) are retained. With $\lambda=1$ and zero gap the logarithmic scale is $1+\log\log(e+H)+S/r^2$. The **total** number of odd rows enters the critical term.

## 2. Holomorphic reduction and the outer comparisons

We give the proof using (ED4)–(ED11), (RG5)–(RG7) and the elementary local kernel estimates of (EF14) in **edge-dual-finite**. The new issue is a discrete family of poles, possibly closer than any specified scale to each other, to zero or to the comparison circles.

First consider just real odd tests in a single mode. Write $v=Y_{n,D}$, normalize its weighted observation norm to be at most one, and put $B_0=\sup_{d=2r}|v|$. All poles lie in $d\le r$. Exterior comparison as in (ED5)–(ED7) gives
$$
 \sup_{R/2\le d\le2R}((1+RN)|v|+R|\nabla v|)
         \le C_b B_0 e^{-c_bNR},\qquad
 \sup_{3r\le d\le 10r}|\nabla v|\le C_b(r^{-1}+N) B_0 .          \tag{LP7}
$$
In fact for high modes the potential is at least $\nu_b N^2$ and $B_0 e^{-\sqrt{\nu_b}N(d-2r)}$ bounds both signs by comparison, using the zero outer trace. For low modes use the fixed positive supersolution $2-d^2/T^2$ of (ED1). The derivative estimates use interior balls of radius comparable to $d/(1+Nd)$ in the indicated rings.

Use $\psi=\psi_n(t)>0$ solving $\psi''=\mathcal V_n\psi$, $\psi(0)=1,\ \psi'(0)=0$ as in (ED8), with $|\nabla\log\psi|\le C_b(1+N)$. For $p=v/\psi$ one has $\operatorname{div}(\psi^2\nabla p)=0$ off the poles. There
$$
  g=\psi(\partial_a-i\partial_u)p,\qquad
  \bar\partial g=-(\partial\log\psi)\bar g,\qquad
  \mathscr H=e^{-S_0}g,\qquad |S_0|\le C_b(1+N)r .
 \tag{LP8}
$$
Here $\partial=(\partial_a-i\partial_u)/2$. Take $S_0$ to be the Cauchy transform of $-(\partial\log\psi)\bar g/g$ in $d<12r$, extended by zero where undefined and outside. The bounded density gives the stated size and continuity, and $\mathscr H$ is holomorphic off the poles by the mollification argument of (ED8). Its pole orders at zero and at $z_l=e^{i\pi/4}t_l$ are bounded respectively by
$$
                         p_0=J+5,\qquad p_l=m_l+4 .
$$
Indeed in a neighborhood of a pole of test order $h$, transposition bounds the test solution as a distribution of order at most $h$. The Dirichlet inverse has interior $H^{h+2}$ bound by the $H^h$ norm of its input, and planar Sobolev embedding controls its $h$-jet. Scaling balls about each isolated pole as in (ED4) gives gradient growth at most $C d_{\rm pole}^{-h-3}$. No such growth constant or isolation radius is used in the estimates below.

For the small-gap argument put $\kappa=8(1+K)$,
$$
 \Psi(\zeta)=\zeta+\kappa(1-i)\zeta^2,\qquad
      s=r/2,\quad s_1=r/10,\quad L=8r .
$$
Take $r$ so small that on $|\zeta|\le 9r$ this map is injective and $.95|\zeta|\le|\Psi(\zeta)|\le1.05|\zeta|$. The image contains $d\le 8r$ by the argument principle. It preserves the positive diagonal by the identity
$$
 \Psi(e^{i\pi/4}y)=e^{i\pi/4}(y+\sqrt2\kappa y^2).
$$
Write $z_l=\Psi(\zeta_l)$, $\zeta_l=e^{i\pi/4}y_l$ with $.95t_l\le y_l\le t_l$ by taking $r$ sufficiently small.

Call the poles with $y_l<s_1/4$ inner, and all others outer. Remove the outer ones by putting
$$
    \mathcal G(\zeta)=\mathscr H(\Psi(\zeta))
           \prod_{\rm outer}
       \left(\frac{L(\zeta-\zeta_l)}{L^2-\bar\zeta_l\zeta}\right)^{p_l},
       \qquad
    U_q=\sup_{|\zeta|=q}\log^+|\mathcal G(\zeta)| .
$$
We use $\log^+0=0$. The product has modulus at most one in $|\zeta|\le L$ and exactly one on the boundary. At the preimages of $d=2r$ its inverse costs at most $\exp(C S/r^2)$. Indeed each factor before raising to $p_l$ has modulus bounded below there, and $\sum_{\rm outer}p_l\le C S/r^2$. The reduced function has no singularities on $s_1\le|\zeta|\le L$ even if some removed poles were exactly on the comparison circles.

By (LP7)–(LP8) we have
$$
                U_L\le\log^+B_0+C_b(1+\log(1/r)+Nr).
$$
Conversely the diagonal value of $p$ is zero at $d=2r$, so integrating its angular derivative around that circle gives $B_0\le C_b r e^{C_b(1+N)r}\sup_{d=2r}|\mathscr H|$. At every preimage of this circle, three-circle interpolation in the annulus $s\le|\zeta|\le L$ bounds $\log^+|\mathcal G|$ by a convex combination of $U_s,U_L$, with coefficient of $U_s$ bounded below by an absolute positive constant. This follows by using the affine function of $\log|\zeta|$ with these two boundary values. Undoing the outer factors and absorbing the resulting strict fraction of $\log^+B_0$ gives
$$
      \log^+B_0,\ U_L
          \ \le\ U_s+C_b(1+\log(1/r)+Nr)+C S/r^2 .              \tag{LP9}
$$
For example if the two weights are $\eta,1-\eta$, one obtains $\eta\log^+B_0\le\eta U_s+C_b(1+\log(1/r)+Nr)+CS/r^2$ with $\eta$ uniformly positive. Thus we only need a strict improvement over $U_s$ at the smaller radius $s_1$.

## 3. A cut through arbitrary pole clusters

Assume $0\le\varepsilon\le c_*r$, for $c_*$ sufficiently small. Choose any
$$
                 4\varepsilon\le\delta\le c_1 r,\qquad\delta>0
$$
where $c_1$ is a sufficiently small absolute constant with $4c_*\le c_1$. For $\delta\le|\zeta|\le s$ outside the open first quadrant, including both boundary rays, we have
$$
 \log^+|\mathcal G(\zeta)|\le
       C_b(1+Nr+\log(1/|\zeta|))+C_b A_2\phi(|\zeta|).
 \tag{LP10}
$$
Indeed if $\zeta=X+iY$ and $X\le0$ then
$a=X(1+\kappa X+2\kappa Y)-\kappa Y^2\le-\kappa|\zeta|^2$ for small $r$, and likewise for $u$ if $Y\le0$. Thus a ball of radius $h=c d^2/(1+Nd^2)$ about $\Psi(\zeta)$ lies in the observed region or its reflection, with modulus between $|\zeta|/2$ and $2|\zeta|$. The reflected weighted norm is identical by oddness. The estimate for $g$ follows from the interior $L^2$ to $C^1$ bound $C_b h^{-2}$ after scaling, since $Nh\le1$ and all scaled coefficient derivatives are bounded. Use (LP8), the multiplier bound by one, and uniform comparability of $\phi$ at fixed multiples by (LP1), (EB3).

On the first quadrant remove the remaining moving poles with the upper half-plane factors
$$
 \mathcal F(\zeta)=\mathcal G(\zeta)
       \prod_{\rm inner}
           \left(\frac{\zeta^2-i y_l^2}{\zeta^2+i y_l^2}\right)^{p_l}.
 \tag{LP11}
$$
These factors have modulus at most one there and one on its sides. On the comparison arc $|\zeta|=s_1$ the cost of their inverses in the logarithm is at most $C\sum_{\rm inner}p_l y_l^2/s_1^2\le C S/r^2$. This follows by bounding each inverse modulus by $(1+y_l^2/s_1^2)/(1-y_l^2/s_1^2)$.

The inner-circle bound holds even when $\delta$ passes through moving poles.
$$
 \sup_{\substack{|\zeta|=\delta\\0\le\arg\zeta\le\pi/2}}
       \log^+|\mathcal F(\zeta)|
    \le U_s+C_b(1+Nr+\log(1/\delta)+A_2\phi(\delta))+C H .
 \tag{LP12}
$$
Define
$$
 P(\zeta)=\zeta^{p_0}\prod_{\rm inner}(\zeta-\zeta_l)^{p_l},
 \quad m=\deg P\le C H,\qquad
 D_\delta=\delta^{p_0}\prod_{\rm inner}\max(\delta,y_l)^{p_l}.
$$
Then $f=P\mathcal G$ is holomorphic on the disk through $|\zeta|=s$. Its maximum there is at most $(2s)^m e^{U_s}$. Cauchy's coefficient bound shows that on $|\zeta|=\delta$ the Taylor tail of $f$ after degree $m$ is bounded by
$$
    (2s)^m e^{U_s}(\delta/s)^{m+1}/(1-\delta/s)
            \le C^m D_\delta e^{U_s}.
$$
On the arc $\pi\le\arg\zeta\le3\pi/2$, $|P|\le 2^m D_\delta$ and (LP10) holds. Hence the degree-$m$ polynomial obtained by dropping that tail has on this arc a bound by $C^m D_\delta$ times the sum of $e^{U_s}$ and the exponential of (LP10) at radius $\delta$. Its supremum on the full circle costs at most another $C^m$. Indeed on the unit circle interpolate at $m+1$ equally spaced points of the arc. The denominator of the $j$th Lagrange polynomial is bounded below in modulus by $(c/m)^m j!(m-j)!$ from the chord distances. Its numerator is at most $2^m$, giving the asserted bound after summing. Adding back the Taylor tail gives the same type of estimate for $f$ on the whole circle.

On the first-quadrant arc the regular ratio in (LP11) after division by $P$ uses
$$
        \left|\frac{\zeta+\zeta_l}{\zeta^2+i y_l^2}\right|
               \le \frac{2}{\max(\delta,y_l)}
$$
since $\Im\zeta^2\ge0$. Together with $\delta^{-p_0}$ this contributes at most $2^m/D_\delta$. This proves (LP12). In particular no quantity involving the minimum distance of $\delta$ to a pole, or the minimum distance between poles, has been introduced.

## 4. The harmonic measure calculation

In the upper half-annulus $\delta^2<|\xi|<s^2$ use $\xi=\zeta^2$. The function $\log^+|\mathcal F(\sqrt\xi)|$ is subharmonic. Bound it by the sum of the following harmonic majorants as in (ED13).

* Take the upper half-plane Poisson extension of (LP10) at $|\zeta|=\sqrt{|\tau|}$ for $\delta^2\le|\tau|\le s^2$, extended by zero elsewhere on the diameter.
* Multiply $U_s$ by $\omega(\xi/s^2)$.
* Multiply the right side of (LP12) by $\omega(-\delta^2/\xi)$.

Here $\omega(v)=(2/\pi)\arg((1+v)/(1-v))$ for $v$ in the upper unit half-disk. It is the harmonic measure of its semicircle. Each term handles the indicated portion of the boundary, the others being nonnegative. The finite set of corner points is removable for the comparison by adding arbitrarily small positive logarithmic barriers there.

At $|\zeta|=s_1$ the two arc factors are at most an absolute $\eta<1$ and $C\delta^2/r^2$, respectively. Choose $c_1$ small enough that the sum is at most $\eta_1<1$. For $|\tau|\le s_1^2/2$ the Poisson kernel is at most $C/r^2$, and elsewhere use its mass bound one with the supremum of the majorant over those remaining $\tau$. The weight contribution is bounded by
$$
        C_b A_2\left(\phi(r)+\frac1{r^2}
                          \int_{\delta^2}^{s^2}\phi(\sqrt t)\,dt\right).
$$
All logarithmic terms other than the weight contribute at most $C_b(1+\log(1/r)+Nr)$ including $(\delta/r)^2\log(1/\delta)$. The weight part of the inner arc cost uses $\delta^2\phi(\delta)\le C$. Take
$$
              \delta=\max(4\varepsilon,c_1 r/\sqrt H).
$$
The term from $H$ in (LP12) thus costs $C(1+H\varepsilon^2/r^2)$. The integral for the logarithmic profiles is
$$
      2\int_{\log(1/s)}^{\log(1/\delta)} y^{-\lambda}\,dy
                   \le C_r\Lambda(H),
$$
uniformly for $0\le\lambda\le2$, since $\log(1/\delta)\le\log(1/(c_1r))+\frac12\log H$. For the running profiles it is $\int_{1/s^2}^{1/\delta^2} W(t)\,dt/t\le C$.

Recover $\mathcal G$ from (LP11) on the comparison arc and use (LP10) on the rest of that circle. We have proved
$$
   U_{s_1}\le\eta_1 U_s+C_r\Lambda(H)+C_b Nr+
                              C\frac{S+H\varepsilon^2}{r^2}.
 \tag{LP13}
$$
Three-circle interpolation from $s_1$ to $L$ now bounds $U_s$ by a convex combination of $U_{s_1},U_L$ with fixed strictly positive weights. Insert (LP9), (LP13) and absorb the strict fraction of $U_s$. By (LP9) again,
$$
         \log^+ B_0\le C_r\Lambda(H)+C_b Nr+
                              C\frac{S+H\varepsilon^2}{r^2}.
 \tag{LP14}
$$
All coefficients of $Nr$ here are independent of sufficiently small $r$. Exterior decay (LP7) therefore proves (LP4) for the odd rows by taking $r/R$ small.

### Low symmetric rows

Assume still $\varepsilon\le c_* r$. Split a real test as $Y_o+Y_e$ into odd and even parts. On the disk $B_-$ in (RG7) about the negative diagonal, contained together with its reflection in $\mathcal O_\varepsilon$ and in $r/4<d<r/2$, the even part is exactly the average of the measured function and its reflection. The new poles do not affect this identity. With total weighted norm at most one, (RG5)–(RG7) give even coefficient norm at most $C_r e^{C_bNr}$ and hence
$$
 \|wY_e\|_{L^2(\mathcal O_\varepsilon)}
          +\sup_{d=2r}|Y_e|
                    \le C_r e^{C_bNr}.
 \tag{LP15}
$$
For clarity, the argument there for five rows works for each fixed $l_0$. On real annuli $d\asymp q$, transposition and fixed-order interior estimates give bounds by $C q^{-p}(1+N)^p$ times the coefficient norm, for fixed $p$ depending on $l_0$. All dyadic powers near zero are absorbed uniformly by (LP1). Conversely use the Cauchy solutions with values $t^j/j!$ at $x=0$ and zero $\partial_x$, for $0\le j\le l_0$. Their local norms in $d\le r$ cost $C_r e^{C_bNr}$ by the analytic power-series estimate of (RG6) with the same finite choice of initial polynomials. Pairing the even test with a cutoff of each solution, transitioning on $r/4<d<r/2$, recovers its coefficient by Green's identity. The norm on that annulus is bounded by interpolation between the $B_-$ norm and the larger annular polynomial bound, with fixed positive interpolation power. This follows by the finite chain of harmonic-lift three-ball estimates of (RG7), applied only to the even part. Thus the fixed polynomial losses in $N$ can be absorbed in $C_r e^{Nr}$, proving (LP15).

Use the triangle inequality for the odd observation norm and apply (LP14) after normalization, then (LP7) to the total test. This only adds $C_bNr+C_r$ to the logarithmic costs and permits the same angular gain after a fixed further shrinking. For $D$ complex use the real and imaginary parts.

## 5. Remaining source widths

This section handles $c_*r\le\varepsilon<r$. We may charge $O(H)$ in the logarithm because $H\le c_*^{-2} H\varepsilon^2/r^2$. Directly take an arbitrary real combination including the symmetric rows, with observation norm at most one. Write $B_0=\sup_{d=2r}|v|$ again. Form $\mathscr H$ in (LP8) for this total test. Multiply by the disk Blaschke factors of radius $4r$ at **every** pole, now in the $z$ coordinate itself, including a factor $(z/(4r))^{p_0}$ at zero. Call the resulting holomorphic function $f$. Its log-positive maximum on the disk is bounded by $\log^+ B_0+C_b(1+\log(1/r)+Nr)$ from the outer circle by (LP7). On $d=2r$, undoing the factors costs at most $C H$ in the logarithm since $t_l\le r$.

On $d=s'=(r+\varepsilon)/2$ and $3\pi/4\le\arg z\le5\pi/4$, measurement balls of radius $c(r-\varepsilon)/(1+N(r-\varepsilon))$ stay in $\mathcal O_\varepsilon$ by the negative angular margin and smallness of $Kr$. Here $w$ has a fixed positive lower bound depending on $r$. As in (LP10), on this arc
$$
              \log^+ |f|\le C_r+C_b Nr+2\log\frac r{r-\varepsilon}.
$$
The harmonic measure of this arc seen from $d=s'/2$ in the disk of radius $s'$ has an absolute positive lower bound. Hence Poisson comparison on that disk, followed by three-circle interpolation from $s'/2$ to $4r$ evaluated at $2r$, gives
$$
   \sup_{d=2r}\log^+|\mathscr H|
          \le \eta_2\log^+ B_0+C_r+C_b Nr+
                        C\big(H+\log(r/(r-\varepsilon))\big)
$$
with an absolute $\eta_2<1$. The factors are removed after applying the two inequalities.

To recover $B_0$ without parity, use the outer zero trace. On $2r<d<T$ we have $\operatorname{div}(\psi^2\nabla p)=0$. The function $\psi$ is bounded below on the full disk by a common constant, by convexity at high modes and the fixed small tube at bounded modes. Radial Cauchy–Schwarz and integration by parts yield
$$
  \frac{c_b}{\log(T/(2r))}\int_0^{2\pi}|p(2r,\varphi)|^2\,d\varphi
   \le \int_{2r<d<T}\psi^2|\nabla p|^2
   =-2r\int_0^{2\pi}(\psi^2 p\,\partial_d p)(2r,\varphi)\,d\varphi ,
$$
where $\varphi=\arg z$. The first inequality uses the radial integral of $\partial_d p$ from $2r$ to the zero trace, with weights $d$ and $1/d$. At $d=2r$ both $\psi$ and $1/\psi$ are bounded by $C_b e^{C_bNr}$. By Cauchy–Schwarz the last identity controls the circle $L^2(d\varphi)$ norm of $p$ by $C_r e^{C_bNr}\sup_{d=2r}|\nabla p|$. Integrating the angular oscillation on that circle and applying (LP8) gives $B_0\le C_r e^{C_bNr}\sup_{d=2r}|\mathscr H|$. This absorbs the strict fraction of $\log^+ B_0$. Use (LP7) once more, taking the same fixed final choice of $r/R$, to prove (LP4) for the remaining widths.

## 6. The actual right inverse

All the poles lie in $d<R$. On the weighted test span of each mode apply Green's identity at $d=R$ between $Y_{n,D}$ and $B_n$. It bounds the functional
$$
                        wY_{n,D}\longmapsto-D B_n
$$
by $C_r e^{C_r\mathcal C-c_b NR}\|B_n\|_{C^1(d=R)}$ by (LP4), including linear combinations of evaluations at all requested locations. The pole identity follows by transposition against a cutoff equal to one on the entire pole set. Riesz representation gives the ordinary least-norm control in the unweighted $L^2$ source space for that mode, with the two real coordinates considered separately. Opposite representatives are conjugate since $G_n=G_{-n}$ is real. The single-mode Cauchy norm of the input is bounded by $C\|B\|$ by physical interior estimates before taking Fourier coefficients. Summing with a slightly smaller positive exponential weight proves (LP5).

Differentiation under the kernel at the seam is justified by the estimates of (RG12), (EB6), or (EF14). The source point of radius $v$ has distance at least $v$ to the seam and at least $c v^2$ to the closed real observation side $a\ge-(K/2)u^2$ near it. The weight absorbs every fixed inverse power uniformly by the floor in (EB3) or the bound for $\lambda=2$. These arguments also give smoothness on compact observed regions up to the seam. At the positive nodes the distance to the source region is positive. Thus every Fourier identity is a full pointwise identity around the circle, including the angular derivatives of the imposed rows.

The argument extends directly to arbitrary finite subsets of an infinite list with bounded $S$ at zero gap and bounded $\Lambda(H)$ over those subsets, as well as arbitrary central orders with the same bounds. Indeed take the algebraic union of the test spaces and extend the uniformly bounded functional to its Hilbert closure. This statement concerns the moment return on the local input. It does not require choosing a sequence of converging finite physical geometries.

## 7. Lower bound from an odd input

Assume $B-B\circ M$ is nonzero on the input tube. Fix an angular mode and a real coordinate of that mode for which the resulting scalar meridian solution $B_*$ has nonzero odd part. This choice is fixed independently of the data. Equivalently use a real sine or cosine coefficient. In this section all constants may use that mode. Write
$$
  V=B_*+(\mathcal P X)_*,\qquad Z=V-V\circ M,\qquad
                D_*=\|B\|+\|X\|_2 .
$$
Only the odd rows of (LP2) are imposed. The function $Z$ solves $\mathcal L_n Z=0$ in the first quadrant $a,u>0$, out to $d<8r$, in $d<\varepsilon$ if the gap is positive, and throughout the annulus $r<d<R_1$. On the union of those regions use the construction (LP8) for $Z$, with density zero on its complement, truncating to $d<9r$. Denote the holomorphic gradient by $G$. Its multiplicative factors are bounded above and away from zero on this domain for the fixed mode. We have
$$
 |G|\le C_r D_* \quad
  \text{on the quadrant through }d=8r,\quad
  2r\le d\le6r,\quad\text{and on } d\le\varepsilon/2
                             \text{ if }\varepsilon>0 .
 \tag{LP16}
$$
For the quadrant use the kernel estimates of §6 on both reflected sides. For the annulus the source is separated. On the inner disk each source point of radius $v>\varepsilon$ has distance at least $v/2$ and the same fixed-order bounds apply.

At each $t_l$ the holomorphic gradient $G$ has a zero of order at least $m_l$. In fact $Z$ is odd in $x$, its first $x$ derivative has zero $t$ derivatives through $m_l-1$, and all its transverse jets through degree $m_l$ vanish by $\partial_x^2 Z=(\mathcal V_n-\partial_t^2)Z$. Since $G$ is a bounded factor times the weighted gradient in (LP8), it is $O(|z-z_l|^{m_l})$. The same argument gives order at least $J+1$ at zero if $\varepsilon>0$. These bounds on multiplicities need no uniform Taylor constants. At zero with $\varepsilon=0$ we use one-sided jets only.

### 7.1. Moving mass and the free disk

Fix a small disk $\mathcal B$ about $4r e^{i\pi/4}$ of radius a small absolute multiple of $r$. The map
$$
           z\ \longmapsto\ \xi=z^2/(8r)^2
                    \ \longmapsto\ \left(\frac{1+\xi}{1-\xi}\right)^2
$$
takes the open quadrant of radius $8r$ conformally onto the upper half-plane. The image of $\mathcal B$ lies in a fixed compact subset of that half-plane. The nodes map to $\omega_l$ near $1$ with $\Im\omega_l\asymp t_l^2/r^2$. This follows by substituting $\xi=i t_l^2/(8r)^2$ explicitly. Divide the bounded holomorphic function $G$ there by the finite Blaschke product with factors $(w-\omega_l)/(w-\bar\omega_l)$ to powers $m_l$, with $w$ denoting the half-plane variable here only. Its quotient is bounded by the same bound $C_rD_*$ by the disk maximum principle after conformal transfer. For example apply the principle on concentric disks tending to the unit disk, where the minimum modulus of the fixed finite product on their circles tends to one. Since
$$
  1-\left|\frac{w-\omega_l}{w-\bar\omega_l}\right|^2
           =\frac{4\Im w\,\Im\omega_l}{|w-\bar\omega_l|^2},
$$
we obtain
$$
                 \sup_{\mathcal B}|G|\le C_r D_*e^{-c S/r^2}.
 \tag{LP17}
$$
No loss depends on node separation.

For a positive gap let $H_0=J+1+\sum_{t_l\le\varepsilon/8}m_l$. On $d<\varepsilon/2$ use the disk Blaschke factors of just these zeros, including zero. On $d=\varepsilon/8$ each factor has modulus bounded by a fixed number strictly below one, because both normalized arguments have modulus at most $1/4$. Thus $|G|\le C_r D_* e^{-c H_0}$ there. Propagate this bound by comparing the normalized logarithm in the quarter annulus $\varepsilon/8<d<8r$. In the squared variable $\xi=z^2/(8r)^2$ put $\nu=(\varepsilon/(64r))^2$ and use the harmonic function
$$
       \sin(\arg\xi)\frac{|\xi|^{-1}-|\xi|}{\nu^{-1}-\nu}
$$
on $\nu<|\xi|<1$, $\Im\xi>0$. It is at most one on the inner arc, zero on the sides and outer arc, and at least $c\varepsilon^2/r^2$ on the image of $\mathcal B$. Comparing $\log(|G|/(C_rD_*))$ with $-c H_0$ times this function proves smallness by $\exp(-c H_0\varepsilon^2/r^2)$ there. The remaining count satisfies $(H-H_0)\varepsilon^2\le64 S$. Taking a geometric mean with (LP17), also using (LP17) alone for zero gap, gives
$$
      \sup_{\mathcal B}|G|\le C_r D_*
                         \exp\big(-c(S+H\varepsilon^2)/r^2\big).
 \tag{LP18}
$$

### 7.2. Why all the moving rows count at the critical weight

For the running profiles $\Lambda(H)=1$, so skip this subsection. We prove for $0\le\lambda\le2$
$$
                   \sup_{\mathcal B}|G|
                         \le C_r D_* e^{-c\Lambda(H)} .
 \tag{LP19}
$$
It suffices to take $H$ larger than a fixed constant depending on the chosen radii. If $S/r^2\ge\sqrt H$, this follows already from (LP17), since $\Lambda(H)\le C\log(e+H)$. Otherwise at most $H/4$ of the counted moving rows can have $t_l>2r H^{-1/4}$, by the definition of $S$. Include the central multiplicity $J+1$ in the remaining count.

Put $g(t)=\partial_x Z(0,t)$ in real coordinates for $t\ge0$. For sufficiently small fixed $d_1<r/10$, uniformly in $0\le\lambda\le2$, we have
$$
 \begin{split}
   \sup_{0\le t\le d_1}\frac{|g^{(m)}(t)|}{m!}
       &\le C^{m+1} D_* M_m,\\
   |f(z)-T_{m-1}f(z)|&\le C^{m+1}D_* M_m d^m
           \quad (a,u\ge0,\ d\le d_1),\\
   f&=Z,\partial_x Z,\partial_t Z,\qquad
   M_m=(m!)^{1/2}\log^{\lambda m/2}(e+m),
                       \qquad m\ge1 .
 \end{split}                                                       \tag{LP20}
$$
Here $T_{m-1}$ truncates at the origin. The distinction between the first and second estimates is important. For the first, a source of meridional radius $v$ on either of the two reflected negative sides is at spatial distance at least $c(v+t)$ from a point on the positive diagonal. Indeed if $v\ge2t$ use the reverse triangle inequality in the meridian. Otherwise use the difference in $a$ or $u$ coordinates, at least $t/\sqrt2$, and the fact that spatial distance is no smaller than meridian distance. The physical free kernel with the fixed multiplier factors and the analytic Dirichlet correction therefore has a uniform complex observation ball of radius $c v$ there and fixed derivative bounds by $C v^{-p}$ on that ball. Cauchy on the real diagonal gives an integrand bound $C^{m+1} v^{-p-m}$ after dividing by $m!$. Angular projection costs at most a fixed factor. For the second estimate the same complex ball works about the origin, while the real evaluation point has distance at least $c v^2$ by the quadratic separation. Inside half the complex ball use the Cauchy remainder. Outside it bound the real value plus the retained Taylor terms, obtaining $C^{m+1} v^{-p'-m} d^m$ for some fixed $p'$. See also (EF14). The homogeneous input obeys both estimates by interior analyticity.

Absorb the fixed powers by half the weight and use
$$
 \sup_{y\ge2} y^m e^{-A_1 y^2/(2\log^\lambda y)}
                \le C^{m+1} M_m .
$$
For $y\le(e+m)^2$ this follows by Gaussian optimization using $\log y\le2\log(e+m)$ and $m!\ge(m/e)^m$. For larger $y$, $y^2/(\log y)^3$ dominates $m$ for all sufficiently large $m$, and the remaining finite cases are uniformly bounded. Cauchy–Schwarz gives (LP20).

Fix $2r H^{-1/4}\le d\le d_1$ and put $m=\lfloor\eta\phi(d)\rfloor$, with small fixed $\eta>0$. We may decrease $d_1$ after choosing $\eta$. Then $2\le m\le H/2$ for all sufficiently large $H$, since $\phi(2r H^{-1/4})\le C_r\sqrt H$ and $\phi$ increases as $d$ decreases here. At least $m$ zeros of $g$, counted with multiplicity, lie in $[0,d]$. Repeated Rolle gives at least $m-i$ zeros counted with multiplicity for $g^{(i)}$, $0\le i<m$. Thus
$$
    |g^{(i)}(0)|
      \le \frac{d^{m-i}}{(m-i)!}\sup_{[0,d]}|g^{(m)}|
                     \qquad (0\le i<m).
 \tag{LP21}
$$
For example use the interpolation remainder for zero data at the $m-i$ points of $g^{(i)}$, repeating nodes for multiplicities. If zero itself is among them the estimate is immediate. Otherwise subtract a multiple of the monic product of those linear factors to create one further zero at zero, and apply Rolle $m-i$ times. This proves the bound also for arbitrarily close zeros.

Here is an explicit transfer from the short segment to the two sides of the quadrant. It avoids assuming that small values on the diagonal automatically give small normal data throughout a neighborhood. Let $P_m(t)$ be the polynomial of $g$ at zero of degrees $<m$. On the complex disk $|t|\le L d$, with a sufficiently large **fixed** $L$,
$$
         |P_m(t)|\le C_L^{m+1} D_* M_m d^m
$$
by (LP20)–(LP21) and the binomial theorem. Construct the analytic solution $Z_m$ of the mode equation with value zero and first $x$ derivative $P_m(t)$ on $x=0$.
We verify uniform control in scaled coordinates. Write $Z_m(x,t)=d\,U(x/d,t/d)$. Then
$$
       U(X,Y)=\sum_{j\ge0}\frac{X^{2j+1}}{(2j+1)!}
                 \big(d^2\mathcal V_n(dY)-\partial_Y^2\big)^j
                            P_m(dY) .
$$
First choose $L$ large, then shrink $d_1$ for the fixed mode so that $\sup_{|Y|\le L}|d^2\mathcal V_n(dY)|\le L^{-2}$. Cauchy estimates on $j$ equal steps in analytic radius from $L$ to $8$ bound the $j$-fold operator by $(Cj^2/L^2)^j$ for $j\ge1$. The factorial in the denominator gives convergence with norm at most $C\sup_{|t|\le Ld}|P_m(t)|$ on $|X|,|Y|\le8$ by the choice of $L$. Thus $Z_m$ and its first derivatives are bounded by $C_L^{m+1}D_* M_m d^m$ on $|x|,|t|\le 4d$ with adjusted $C_L$. Their Taylor polynomials of degrees $<m$ have that same bound on the real disk of radius $d$ by geometric summation of Cauchy coefficient bounds.

The jets of $Z$ through degree $m$ agree with those of $Z_m$ by oddness and the differential recursion, since the first $x$ derivatives agree through degree $m-1$ on $x=0$. At the origin the recursion is valid by the smooth limits of the source-free equation in the quadrant. Therefore (LP20) implies
$$
        |Z|+|\nabla Z|\le C_L^{m+1} D_* M_m d^m
                            \le C D_* e^{-c\phi(d)}
$$
on the closed quadrant arc of radius $d$. For the last step use $\log(e+m)\le C\log(1/d)$, $M_m\le[m\log^\lambda(e+m)]^{m/2}$ and choose $\eta$ so small that $C_L d\sqrt{m\log^\lambda(e+m)}\le1/2$. This choice is independent of $H,\lambda,d$. The corresponding bound on $G$ follows by (LP8).

Apply subharmonic comparison to $\log(|G|/(C_rD_*))$ with $C_r$ sufficiently large in the quadrant of radius $8r$, using the negative upper bound $-c\phi(d)$ on the two sides over this range of $d$, and zero elsewhere. The map in §7.1 shows that from every point of $\mathcal B$ the harmonic measure on either side has density at least $c/r^2$ with respect to $d(d^2)$ here. Indeed the last map has derivative bounded away from zero on the normalized diameter interval, and the evaluating points stay in a compact subset of the upper half-plane. The assertion follows by the Poisson kernel, using continuous minorants of the nonnegative cost on the side intervals if needed. Thus the gain in the logarithm is at least
$$
   \frac{c}{r^2}
    \int_{(2r H^{-1/4})^2}^{d_1^2}\phi(\sqrt t)\,dt
    =\frac{2c}{r^2}\int_{\log(1/d_1)}^{\log(H^{1/4}/(2r))}
                              y^{-\lambda}\,dy
     \ge c'\Lambda(H)-C_r .
$$
For the last estimate, the upper endpoint is at least a fixed fraction of $\log(e+H)$ for large $H$, and $y^{-\lambda}$ is nonincreasing for $y\ge1$. Dropping a fixed initial interval costs at most a fixed constant. This proves (LP19). In the case of running profiles use (LP16) directly for (LP19).

### 7.3. Transferring the gain to a fixed nonzero pairing

Combine (LP18) and (LP19) by a geometric mean. The function $G$ is holomorphic on $2r<d<6r$ and obeys (LP16) there. A fixed chain of disks from $\mathcal B$ gives
$$
   \sup_{d=4r}(|Z|+|\nabla Z|)
        \le C_r D_* \exp\left[-c\left(\Lambda(H)
                         +(S+H\varepsilon^2)/r^2\right)\right].
 \tag{LP22}
$$
In detail, start with disks of radius $h$ a small fixed multiple of $r$, centered on $d=4r$, with the first disk inside $\mathcal B$. The disks of radius $4h$ lie inside the annulus. The three-circle inequality bounds the $2h$ maximum of $G$ by the geometric mean of the $h$ and $4h$ maxima. Moving the center by at most $h$ a fixed number of times covers the full circle. To recover $Z$, integrate $Z/\psi$ along the circle from the diagonal, where it is zero. The gradient follows from (LP8).

Since $B_*-B_*\circ M$ is analytic and nonzero there exists a finite $j_*$ with
$$
     \partial_x\partial_t^{j_*}(B_*-B_*\circ M)(0,0)\ne0.
$$
Otherwise the first $x$ derivative would vanish identically near zero on the mirror, contradicting oddness, the differential recursion and continuation. Use the test $Y$ given by this derivative of the Dirichlet Green kernel of the fixed mode. On $d=4r$ the absolute Wronskian pairing of $Z$ with $Y$ equals the absolute value of this nonzero number. In fact the pairing of the analytic input difference with $Y$ gives that derivative by Green's identity in $d<4r$. The pairing of the two Dirichlet potential terms with $Y$ is zero by applying the identity in $4r<d<T$ and using the zero outer traces of **both** potentials and $Y$. The input itself need not extend to $d=T$. This argument uses $Y$ as a fixed diagnostic even if its order is not among the imposed rows. By (LP22) the nonzero pairing is bounded by its right side times a fixed constant. This proves (LP6) without the last width term for every $H$.

To include the last term suppose $\varepsilon\ge r/2$, since otherwise it is bounded. On the real segment $0\le t\le r$ the nonzero analytic function $g_B(t)=\partial_x(B_*-B_*\circ M)(0,t)$ has a finite total number $h_B$ of real zeros counted with multiplicity. For all sufficiently small $C^{h_B}$ perturbations on the segment the number of zeros counted with multiplicity remains at most $h_B$. Indeed around each zero of multiplicity $h$ choose a disjoint interval where its $h$-th derivative is separated from zero and has one sign. Small perturbations retain that condition, and Rolle's theorem, including repeated zeros, gives at most $h$ zeros in the interval. On the remaining compact set the function itself stays away from zero. This works also at endpoints, and for $h_B=0$ only a supremum norm is needed. By the fixed positive distance of the segment to the two reflected source regions with $d\ge r/2$, Cauchy–Schwarz on the thin source region gives
$$
            \|g-g_B\|_{C^{h_B}([0,r])}
                  \le C_{B,r}(r-\varepsilon)^{1/2}\|X\|_2 .
$$
For $H>h_B$ the required zeros preclude such a small perturbation. Hence $\|X\|_2\ge c_{B,r}(r-\varepsilon)^{-1/2}$ and a geometric mean supplies the width term in (LP6). For $B=\sqrt\rho\sin x$ the test input has $h_B=0$.

## 8. A uniform lower estimate when the homogeneous input varies

There is a stronger version of the lower estimate that does not select a nonzero derivative in advance. Write $B^-=(B-B\circ M)/2$ and
$$
              \mathcal C_0=\Lambda(H)+(S+H\varepsilon^2)/r^2 .
$$
For each fixed $0<R_0<R_1$, under the odd rows we have
$$
       \boxed{\displaystyle
       \|B^-\|_{L^2(d<R_0)}
          \le C_{r,R_0}(\|B\|+\|X\|_2)\,
                           e^{-c_{r,R_0}\mathcal C_0}.}
 \tag{LP23}
$$
The constants here are independent of the input and the list. The occurrence of the actual odd input on the left is essential. This estimate is for the local representation with zero artificial outer condition. We do not include the thin-width term for a variable input.

To prove it, repeat the mode argument for each real sine or cosine component, retaining the frequency costs. All fixed-order field and Taylor estimates before (LP8) is applied, including (LP20), are uniform in that component. Indeed one may take the angular coefficient of the differentiated **physical** tube kernel after inserting the fixed conjugation factors. Its absolute value is bounded by the supremum in the real angle. The same holds for the complex meridian estimates after fixing the real angle, since the distance estimates for the kernel are uniform in both real longitudes. The input part is uniformly bounded by the full input norm on the larger tube by interior estimates. It is therefore legitimate to use $D_*=\|B\|+\|X\|_2$ for every such component. In the gradient (LP8), the Cauchy transform and the logarithmic derivative of $\psi$ cost at most $C_r e^{C_b N r}$ in the pointwise bound for $G$. This includes $|\nabla Z|+C_b(1+N)|Z|$, using $1+N\le C_r e^{Nr}$. Thus (LP16)–(LP18) hold with that extra prefactor, with the same exponents in the costs. The zero multiplicities use only the exact equation.

For the short-interval proof of (LP19) one must keep $d_1>0$ independent of the mode. In the analytic calculation after (LP21), choose $L$ large and $d_1$ small only to keep the complex potential away from the pole at $\rho=0$. The bound for the $j$-fold operator on nested radii can then be replaced by
$$
       \big(C_b d^2(1+N)^2+Cj^2/L^2\big)^j
          \le (2C_b d^2(1+N)^2)^j+(2Cj^2/L^2)^j
          \qquad(j\ge1).
$$
After division by $(2j+1)!$ and multiplication by $X^{2j+1}$ for $|X|\le8$, the second sequence is summable and the first sums to at most $C e^{C_b N d}$. This is a single prefactor, independent of the Taylor order $m$. All following Cauchy and polynomial bounds can retain it as $C e^{C_b Nr}$. The choice of $\eta$ in §7.2 is consequently still independent of $N$. The logarithmic comparison giving (LP19) uses this enlarged uniform prefactor. The three-circle propagation on the outer annulus involves only the holomorphic function and fixed ratios. Recovering $Z$ costs at most another $C_r e^{C_bNr}$ by the ratio of $\psi$ on $d=4r$ and the gradient formula. This gives the mode-wise estimate
$$
       \sup_{d=4r}(|Z|+|\nabla Z|)
                    \le C_r D_* \exp(C_bNr-c\,\mathcal C_0).
 \tag{LP24}
$$

Now use the Wronskian of §7.3 with a value kernel $G_n(\cdot,z')$ for each $|z'|\le r$, instead of a derivative kernel at zero. Its $C^1$ norm on the circle $d=4r$ is bounded uniformly in $n$ for fixed $r$, by taking a Fourier coefficient of the conjugated tube kernel at separated points. The odd part of the Dirichlet potential again has zero pairing since both test and potential have zero outer trace and are homogeneous on the intervening annulus. This proves the bound of (LP24) for the absolute value of each real angular component of $B^-$ throughout $d\le r$.

For the high angular numbers there is also the direct bound $C_r\|B\|e^{-c_rN}$ there from interior analyticity. For example the harmonic lift $e^v B/\sqrt\rho$ in one additional variable has fixed interior complex balls with a uniform bound by the input norm, by the ordinary harmonic Poisson formula on smaller balls. The analytic angular parametrization gives a fixed complex angle strip. Shifting the Fourier integral gives the bound. Sum (LP24) on $N\le c_1\mathcal C_0$ with $c_1>0$ sufficiently small, and the direct geometric tail beyond this cutoff. The polynomial counting factor is absorbed by decreasing the positive exponent. This proves even the supremum bound of (LP23) for $d\le r$.

Finally apply interior propagation to the real harmonic lift of $B^-/\sqrt\rho$ on a bounded slab of the extra variable. A finite set of overlapping chains of balls, with fourfold dilations inside that lifted tube, connects a starting ball over $d<r$ to a cover of $d\le R_0$ at extra coordinate zero. Radii and numbers depend only on the fixed charts. On balls of radii $h,2h,4h$ the root mean square norms are logarithmically convex in the radius logarithm by the harmonic homogeneous expansion. The outer bounds are $C\|B\|$, so each step preserves a fixed positive fraction of the exponent. Interior mean-value estimates on smaller balls finish (LP23).

## 9. Interpretation of the cost

In the near-critical or running-budget regime the mass $S=\sum_l m_l t_l^2$ is sufficient at zero gap with no separation penalty. For a fixed nonzero odd input it is also necessary for a bounded return on all finite sublists. At the critical logarithm, increasing the row count has a further cost even if almost every additional node is far below the last nominal resolution scale. The Rolle argument measures this cost without assuming that the central and moving rows are well conditioned relative to one another. A positive source gap additionally charges $H\varepsilon^2$, including nodes much closer to the seam than the gap. The estimates do not supply a physical incident adjustment. They concern the exact right inverse used within the real-field equation, before that equation is closed on an actual material.
