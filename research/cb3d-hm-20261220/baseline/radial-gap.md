# Does the complete complex far field of one prescribed unit plane determine every legal three-dimensional Dirichlet obstacle?

## A strict radial gap above half a wavelength from the actual outgoing pressure

### 1. Statement

Fix $k>0$, $|d|=1$ and the single plane $p(x)=\exp(ikd\cdot x)$ of coefficient one. Each material is a nonempty bounded path-connected open set with compact connected embedded one-sided smooth complete boundary and connected own exterior. Its physical total solves $(\Delta+k^2)U=0$ throughout that exterior with zero Dirichlet trace on the entire boundary. Its scattered part satisfies the three-dimensional outgoing Sommerfeld condition and has leading term $e^{ikr}F(\theta)/(4\pi r)$. The original question is whether equality of these full complex functions implies equality of the materials. The following result concerns half-turn counterexamples.

Let $R$ denote the half-turn about a line parallel to $d$, take the origin anywhere on the line, and suppose $A$ is a smooth positive radial graph about that origin, with radius $a(\omega)$ and $B=RA$ of radius $b(\omega)=a(R\omega)$. Assume that the equality set of the radii is transverse, i.e. $0$ is a regular value of $b-a$. There may be more than one seam. Put $L_{\rm phys}=\max a$.

**Theorem.** For every $v>0$ there is a number $\eta(v)>0$ such that
\[
 \boxed{\quad |A|\ge v L_{\rm phys}^3,\quad F_A=F_B
               \quad\Longrightarrow\quad
           k\max_\omega |a(\omega)-b(\omega)|>\pi+\eta(v).\quad}       \tag{149}
\]
There is no lower bound on the minimum radius, no upper bound on $kL_{\rm phys}$, no uniform angular regularity or slope condition, and no estimate on the area, number, geometry or separation of the seams. In particular this does not assume that either wall stays within bounded distance of any sphere. No assumption on the multiplicity of the chamber spectrum enters.

The gap is in **radial intervals**. The ordinary radial Dirichlet inequality yields the threshold $\pi$. The issue is a strict *uniform* gain at arbitrarily large sizes, even in a sequence with no controlled wall charts. The proof measures the angular energy of the exact chamber mode, selects just its exposed conormal, and uses the incoming plane to show that losing this angular energy would make the material disappear in volume. It does not estimate the measured far-field error of arbitrary nonmatching bodies.

Rotate coordinates and multiply lengths by $k$ to take $d=e_3$, $k=1$, $p=e^{iz}$. An axial translation introduces a constant phase, which is removed by division on both sides. The change preserves equality by the exterior equation and the radiation condition, since distances scale by $k$ and the same translation multiplies both columns by the same angular phase. In these units write $L=\max a$. We use standard area measure $d\omega$ and metric gradient $\nabla_\omega$ on the unit sphere.

### 2. The actual mode and its angular deficit

Suppose (149) fails, with a sequence of matches and maximum radial width $W\le\pi+o(1)$, in particular $W\le4$ eventually. Put
\[
   O=A\cup B,\quad Q=B\setminus\bar A,\quad
   \Sigma=\partial B\cap G_A,\qquad G_D=\mathbb R^3\setminus\bar D .
\]
The common exterior is connected by radial paths. The half-turn pulls the physical solution on $A$ to that on $B$, because it preserves the plane and the outgoing condition. Rellich uniqueness and interior continuation give equality on the common exterior. On $\Sigma$ the actual $U_A$ is an interior solution with zero trace, and its derivative into the common exterior equals $q_B=\partial_{\nu_B}U_B$, where $\nu_B$ points out of $B$. Thus $w=U_A|_Q$ is a Dirichlet mode of energy one, with no projection onto a preferred subspace. It cannot be zero by continuation to infinity. The regular value hypothesis gives compact smooth crossing curves and Lipschitz rooms. Zero extensions of zero-trace functions below are local $H^1$ extensions. For each geometry the mode and its first derivatives are bounded up to the edges from within $Q$ by smoothness of the own solution. Boundary terms on the seams disappear by excising tubes and sending their radii to zero at fixed geometry.

Use the zero-extended $w$ and put $u(r,\omega)=r w(r\omega)$. In the room
\[
 u_{rr}+r^{-2}\Delta_\omega u+u=0.
\]
Integrals in polar variables here use $dr\,d\omega$ unless indicated. Define
\[
 M=\int|u|^2,\qquad N=\int r|u|^2,\qquad D=\int r^{-1}|\nabla_\omega u|^2 .
\]
Each finite geometry misses a ball about zero in the room, possibly of vanishing radius along the sequence. Testing the equation by $\bar u$ and by $r\bar u$ gives
\[
 \int (|u_r|^2+r^{-2}|\nabla_\omega u|^2)=M,\qquad
             \int r |u_r|^2+D=N .                                  \tag{150}
\]
Take real parts. The extra term $\Re\int u_r\bar u$ vanishes at the two endpoints on each ray.

At each radius the angular support and its half-turn image are disjoint up to null sets, so the support has area at most $2\pi$. On the unit sphere Poincaré with the mean removed has first positive eigenvalue two. By Cauchy–Schwarz the squared norm of the constant part is at most half the mass. Thus $\int_{S^2}|u|^2\le\int_{S^2}|\nabla_\omega u|^2$ for almost every radius. The one-dimensional Dirichlet inequality for $\sqrt r\,u$ on each interval yields
\[
 \frac{\pi^2}{W^2}N\le\int r|u_r|^2+\tfrac14\int |u|^2/r
              \le N-\tfrac34 D .
\]
In particular
\[
        D=o(N),\qquad M\le \sqrt{N D}=o(N),\qquad L\longrightarrow\infty,
                                                                    \tag{151}
\]
the last by $N\le LM$. This use of the half-turn removes any need to assume a common core of comparable size.

### 3. A physical upper bound

We need the following pressure estimate for either star $D_0=A,B$,
\[
       \int_{\partial D_0} (x\cdot\nu)|q_{D_0}|^2\,dS
             +\|U_{D_0}\|_{H^1(G_{D_0}\cap B_{2L})}^2 \le C L^3.     \tag{152}
\]
Take a smooth radial cutoff $\chi(x/L)$ equal to one through $2L$ and zero past $3L$. With $T=4L$, let
\[
 V=U_{D_0}-p+\chi(x/L)p,\quad f=(\Delta+1)(\chi(x/L)p),\qquad
 {\cal M}V=x\cdot\nabla V+(1-i\max(r,T))V .
\]
By direct differentiation the divergence of
\[
          2\Re(\overline{{\cal M}V}\nabla V)+x(|V|^2-|\nabla V|^2)
\]
is $2\Re(\overline{{\cal M}V} f)$ plus $|\nabla V|^2+|V|^2$ for $r<T$ and $|\nabla V-i\hat x V|^2$ beyond $T$. The vector is continuous across $T$. Its flux at infinity tends to zero by the outgoing expansion, since its radial component there is $r(|V_r-iV|^2-|\nabla_{\tan}V|^2)+2\Re(\bar V V_r)$. At the inner boundary the outward flux of the exterior is $-(x\cdot\nu)|q_{D_0}|^2$. Consequently
\[
 \int_{\partial D_0} (x\cdot\nu)|q_{D_0}|^2\,dS
             +\int_{G_{D_0}\cap B_T}(|\nabla V|^2+|V|^2)
           \le -2\Re\int\overline{{\cal M}V} f .                    \tag{153}
\]
The first term is nonnegative by the radial graph. The source has norm $O(L^{1/2})$ in $L^2$ and the multiplier in the annulus costs $O(L)$ times the local $H^1$ norm. This proves (152). We shall also use (153) before taking absolute values.

### 4. Locating the radial stress without differentiating the walls

We claim that
\[
                           N\le C L^3 .                             \tag{154}
\]
The ambient estimate (152) alone gives only $O(L^4)$ for $N$. To recover the power, use the following radial and spherical flux in the $dr\,d\omega$ variables,
\[
 E=|u_r|^2+|u|^2-r^{-2}|\nabla_\omega u|^2,\qquad
 J=2r^{-2}\Re(\bar u_r\nabla_\omega u).
\]
The equation gives $\partial_r E+\operatorname{div}_\omega J=2r^{-3}|\nabla_\omega u|^2$. On the graph $r=b(\omega)$ the boundary term in the divergence theorem is
\[
 (E-J\cdot\nabla_\omega b)d\omega
 =|u_r|^2(1+b^{-2}|\nabla_\omega b|^2)d\omega
 =(\omega\cdot\nu_B)|q_B|^2\,dS .
\]
Indeed $\nabla_\omega u=-u_r\nabla_\omega b$ on the graph and $u_r=b(\omega\cdot\nu_B)q_B$ there. The sign at the lower endpoint is negative with the corresponding outward body normal and squared pressure. Thus for any smooth nonnegative multiplier $g$ with $g\le r$,
\[
            \int_Q (g_r E+\nabla_\omega g\cdot J)\,dr\,d\omega
                  \le\int_{\Sigma}(x\cdot\nu_B)|q_B|^2\,dS .        \tag{155}
\]
Here and below integration on $Q$ in these coordinates means over $a<r<b$. In particular the right side is $O(L^3)$. The exact solution on the other complete wall has entered this bound.

Choose a nonnegative smooth partition $\chi_j(r)$ on dyadic radii $s_j=2^j\ge32$, supported in $I_j=[s_j/2,2s_j]$, with bounded overlap, $\sum\chi_j\le1$ and equality for $r\ge64$, and $|\chi'_j|\le C/s_j$. Take $I_j^*=[s_j/4,4s_j]$. Write
\[
 V_j(t,\omega)=\mathbf1_{I_j^*}(t)|u(t,\omega)|^2,\qquad
      m_j=\int V_j(t,\cdot)\,dt .
\]
A bar on $V_j,m_j$ in this paragraph denotes angular averaging with the positive kernel
\[
 K_j(\omega,\theta)=c_j\exp\{-\sqrt{1+s_j^2|\omega-\theta|^2}\},
                   \qquad\int K_j(\omega,\theta)d\theta=1.
\]
Its logarithmic angular gradient is bounded by $s_j$. Its first spherical distance moment is at most $C/s_j$, by polar integration. Let $G$ be smooth, nondecreasing, $0\le G\le1$, and $0<c\le G'$ on $[-4,4]$, with bounded derivative everywhere. Put
\[
 f_j(r,\omega)=\frac{\int G(r-t)\overline V_j(t,\omega)\,dt}{\overline m_j(\omega)},
 \qquad g=r\sum_j\chi_j f_j .
\]
Omit a quotient by setting $f_j=0$ when the entire band has no mass. Otherwise its denominator is everywhere positive. Then $|\nabla_\omega f_j|\le 2s_j$, $0\le (f_j)_r\le C$, and
\[
 |\nabla_\omega g|\le C r^2,\qquad
             g_r=r\sum_j\chi_j(f_j)_r+O(1).
\]
It follows from (150)–(151) that the left side of (155) is at least
\[
    \sum_j\int r\chi_j(f_j)_r |u|^2
                   -C(M+D+\sqrt{ND}).                             \tag{156}
\]
In estimating the cross term use $\int|u_r||\nabla_\omega u|\le\sqrt{ND}$. No derivatives of the individual graphs are in these bounds.

For a ray with $m_j>0$, let $d_j(\omega)=\int|V_j-\overline V_j|\,dt$. The normalized densities $V_j/m_j$ and $\overline V_j/\overline m_j$ differ in $L^1(dt)$ by at most $2d_j/m_j$, by inserting $\overline V_j/m_j$. Whenever $u(r,\omega)\ne0$ on that ray and $r\in I_j$, all contributing $t$ in $V_j(t,\omega)$ satisfy $|t-r|\le4$, by the single radial interval. Consequently
\[
                    (f_j)_r\ge c-C d_j/m_j
\]
at such points. The loss in the first term of (156) is bounded by $C\sum s_j\int d_j\,d\omega$. By the kernel moment estimate this is at most
\[
 C\sum_j\int_{I_j^*\times S^2}|u||\nabla_\omega u|
       \le C\sqrt{ND}.
\]
For clarity, the $L^1$ distance from a function to this spherical average is bounded by $C/s_j$ times its $L^1$ angular gradient norm. For smooth functions, integrate the gradient on the short great-circle path between the two arguments, then integrate the paths at any fixed distance with uniform initial point and direction. The intermediate points are uniform by rotation invariance. Average the distances using the kernel. Approximation proves the assertion for $W^{1,1}$ functions. Here $|\nabla_\omega |u|^2|\le2|u||\nabla_\omega u|$.

The loss from $r<64$ is at most $64M$. The leading term of (156) therefore dominates $cN-o(N)$, proving (154). The important feature of the multiplier is that its radial transition occurs where the mode has mass, even if the two endpoints of each interval oscillate arbitrarily rapidly.

### 5. Selecting the outer conormal without differentiating its indicator

Write $Z$ for the common total on the exterior of $O$ extended by zero inside. Let $\beta=(\Delta+1)Z$. Distributional integration by parts gives
\[
       \beta=(q_B\,dS)|_\Sigma+ R_*\big((q_B\,dS)|_\Sigma\big),
       \qquad \widetilde U_A= Z+w .                                \tag{157}
\]
The tilde denotes zero extension. The orientation in (157) is from the material to the exterior. On the other hand $\mu=(\Delta+1)w$ has density $-q_B$ on $\Sigma$ and also has a lower-face term. Thus the small angular energy of $w$ by itself does not immediately give the desired estimate for $\beta$.

We prove for every fixed smooth compactly supported $\psi$ on $\mathbb R^3$ away from the $z$ axis
\[
              \int e^{-iz}\psi(x/L)\,d\beta(x)=o(L^2).              \tag{158}
\]
It suffices to handle one copy in (157). On the support of this test within the housing there are fixed lower bounds $r/L\ge c_0>0$ and $|\nabla_\omega\omega_3|\ge c_0$. Choose a smooth radial cutoff $\zeta(r/L)$ equal to one there and on a slightly larger radial window and zero for $r/L<c_0/2$ or $r/L>2$. Use $v(r,\omega)=\zeta(r/L)w(r,\omega)$ below, so that on any ray of relevance at the top face the entire room interval lies where $v=w$ for sufficiently large $L$. We may suppose $0\le\zeta\le1$. Use the angular measure $d\sigma=L^2 d\omega$ and write $D_s=L^{-1}\nabla_\omega$. By (150), (151), (154) and $w=u/r$ we have
\[
 \|v\|_{2}+\|v_r\|_{2}\le C L,\qquad \|D_s v\|_2=o(L)
                                  \quad\text{in }dr\,d\sigma .     \tag{159}
\]
For example the squared angular norm is bounded by $C D/L$ on this window. Each function in (159) is supported on at most length four per ray, so $L^1$ norms in the same variables are bounded by $C L$ times those norms.

For fixed $0<\delta<1$ let $h(t)=t/(1+t)$ for $t\ge0$ and use the real functions
\[
  H=h(|v|),\quad A(\omega)=\int H\,dr,\quad
  f(r,\omega)=\frac{\int_0^r H(t,\omega)\,dt}{\delta+A(\omega)},\qquad
  l(\omega)=\frac{\delta}{\delta+A(\omega)} .
\]
Thus $0\le f,l\le1$, with $f=0$ at the lower face, $f=1-l$ at the upper face. Since $h$ is bounded and Lipschitz,
\[
 \begin{split}
   |f_r|&\le\delta^{-1},\\
   |D_s f|+|D_s l|+|D_s f_r|
     &\le C_\delta\left(|D_s v|+\int|D_s v|\,dr\right),\\
   |\partial_r f_r|&\le \delta^{-1}|v_r| .                          \tag{160}
 \end{split}
\]
The angular derivative of $l$ needs only the integral term. In particular it has $L^2(d\sigma)$ norm $o_\delta(L)$. We use $o_\delta$ for a limit with $\delta$ fixed. The operators with derivatives falling on $|v|$ are interpreted weakly. At each geometry the functions are locally Lipschitz, and the same computations also follow by Sobolev approximation.

#### The part lost at the upper endpoint

For a real projection $w_0$ of $w$ the nonnegative distribution $(\Delta+1)|w_0|$ dominates $|\partial_n w_0|\,dS$ on the open room faces. In the interior this follows by convex approximation to the absolute value, using the Helmholtz equation. For a direct boundary check use $h_\epsilon(t)=\sqrt{t^2+\epsilon^2}-\epsilon$ on the room. It has zero value and derivative at zero. Integrating by parts for its zero extension gives nonnegative limiting measure since $h_\epsilon-t h_\epsilon'\ge-\epsilon$. Near an open wall where the normal derivative is nonzero the sign of $w_0$ is fixed on the inner side and direct integration gives the claimed density. At its zeros the asserted lower bound is zero. The crease carries no conormal of $w$ by §2.

Test this inequality for the real and imaginary parts by $l(\omega)\zeta_1(r/L)$ where $\zeta_1$ is nonnegative, equal to one on the radial support of the original test within the housing, and compactly supported where $\zeta=1$. The test is legitimate by continuous and $H^1$ approximation. Bound the gradient pairing by Cauchy–Schwarz on the support of $w$ and its gradient. The radial cutoff derivative costs $O(L^{-1})$ there, and the angular derivative costs $O(|D_s l|)$ in physical units. Their contributions are $O(L)+o_\delta(L^2)$ by (159)–(160). For the mass term, on each ray
\[
       l\int |v|\,dr\le\delta(1+\sup_r|v|)
                \le\delta\left(1+2\left(\int |v_r|^2\,dr\right)^{1/2}\right)
\]
by interval length and the definition of $A$. In this radial window the volume element is comparable to $dr\,d\sigma$. Hence
\[
        \int_{\Sigma}|\psi(x/L)|\,l\,|q_B|\,dS
                     \le C_\psi\delta L^2+o_{\delta,\psi}(L^2).    \tag{161}
\]
Both the possible upper area and the concentration of the conormal have been retained in this estimate.

#### The part selected by $f$

Pair $\mu$ with $e^{-iz}\psi(x/L) f$ using the weak form
$\int w\,e^{-iz}\psi f-\nabla w\cdot\nabla(e^{-iz}\psi f)$ in physical volume. This pairs only the upper conormal with multiplier $1-l$. The angular-gradient terms are $o_{\delta,\psi}(L^2)$ by (159)–(160), because the gradients of the modulated test without $f$ are uniformly bounded, the room has volume $O(L^2)$, and $D_s f$ has $L^2$ norm $o_\delta(L)$ on the room within the test window. The other integrals, in $dr\,d\sigma$, are sums of
\[
           \int e^{-ir\omega_3} B(r,\omega)\,P\,dr\,d\sigma ,
                   \quad P=v f,\quad v_r f,\quad v_r f_r .           \tag{162}
\]
Here $B$ includes the factor $r^2/L^2$ and the test or its differentiated amplitude including radial phase derivative. It is supported away from the poles and $r/L=0$, with itself and any fixed angular derivatives bounded, and with the same true after one radial derivative. We use zero extensions and may replace $w$ by $v$ in this window.

To bound (162) integrate by parts on $S^2$. With $Y=\nabla_\omega\omega_3/|\nabla_\omega\omega_3|^2$ near the support,
\[
    e^{-ir\omega_3}=i(L/r)Y\cdot D_s e^{-ir\omega_3}.
\]
When the derivative falls on the smooth coefficient it costs $O_\psi(L^{-1})$ and $\int |P|=O_\delta(L^2)$. When it hits $f,f_r$ or $v$ the integral is $o_{\delta,\psi}(L^2)$ by (159)–(160). In the term hitting $v_r$ use $D_s v_r=\partial_r D_s v$ distributionally and integrate by parts in $r$. The differentiated phase costs at most one, the coefficient remains bounded, and the two possible differentiated multipliers are $f_r$ and $\partial_r f_r$ as in (160). The bound follows again from (159), with no estimate of any second derivative of the field. These integrations are valid with the Lipschitz multipliers by approximation in $H^1$ at fixed geometry, since the distributional first derivatives of $v_r$ and $D_s v$ act on $H^1$ tests. This proves the desired small bound in (162). Combining with (161), first let $L\to\infty$ and then $\delta\downarrow0$. This proves (158) for the chosen face. Rotating the test gives the other copy.

### 6. Why the incident plane prevents this loss

We show
\[
                  e^{-i L X_3}Z(LX)\rightharpoonup 1
                                    \quad\text{in }L^2(B_4).       \tag{163}
\]
By (152)–(153) the scaled functions are bounded even on $B_8$ (use $T=9L$ in the estimate and add the plane back). The same bounds apply to their unmodulated physical first derivatives at the scaled points. Write $Z_L=e^{-i L X_3}Z(LX)$. Distributionally,
\[
      (L^{-1}\Delta_X+2i\partial_{X_3})Z_L
                             = L e^{-i L X_3}\beta(L\,\cdot).
\]
Thus (158) gives $\partial_{X_3}Z_\infty=0$ off the $X_3$ axis for every weak limit in $B_8$. The scaling of the pairing on the right is exactly $L^{-2}$. The axis itself has zero volume, so for almost all horizontal coordinates the limit is constant along each vertical interval in $B_8$.

The value of this constant is the **incoming** one. In the region $X_3<-2$ test the scaled outgoing part against $e^{-i L X_3}$ times an arbitrary compactly supported smooth function. Use the outgoing Green representation from a sphere of radius between $5L/4$ and $3L/2$ on which the scattered field and its first derivatives have summed squared norms $O(L^2)$. Such a sphere exists by integration of (152). In scaled variables the phase is $|X-Y|-X_3$ with $Y$ on that sphere in scaled coordinates. Its $X_3$ derivative is at most $-1$. The kernel amplitudes after removing the exponential, for both the kernel and its physical normal derivative, and any fixed number of test-coordinate derivatives of these amplitudes are $O(1/L)$ on the separated compact sets. Arbitrarily many integrations by parts make the pairing tend to zero, since the $L^1$ norms of the two physical densities grow at most polynomially. The vertical intervals over $|X_\perp|<4$ all reach this region in $B_8$. This proves (163).

In (157) the contribution of $w$ to the scaled $L^2$ norm squared is $M/L^3=o(1)$ by (151), (154). Hence (163) holds also for $\widetilde U_A$. We now upgrade the weak limit to a volume contradiction by the **same real physical multiplier** used in (153). Use $D_0=A$ and $T=4L$ there and extend $V$ by zero into $A$. Then
\[
   V_L(X)=e^{-i L X_3}V(LX)\rightharpoonup\chi(X),\qquad
   e^{-i L X_3}(\nabla_x V)(LX)\rightharpoonup i e_3\chi(X)
                                      \quad\text{on }B_4.
\]
Indeed the gradient sequence is bounded and the difference from $i e_3 V_L$ is $L^{-1}\nabla_X V_L$, tending to zero distributionally. On the source annulus
\[
     L e^{-i L X_3}f(LX)=2i\partial_{X_3}\chi+L^{-1}\Delta_X\chi ,
\]
and $L^{-1}e^{-i L X_3}({\cal M}V)(LX)$ has the same weak limit as for the free comparison $V^0(x)=\chi(x/L)p(x)$. Thus dividing (153) by $L^3$ gives the same limit on its right as for $V^0$. For $V^0$ there is equality by the divergence identity on all of space, without obstacle or outer radiation term. The limiting right side is therefore $2\int_{B_4}|\chi|^2$.

Discard only the nonnegative wall term on the left of (153). The resulting upper bound for the squared norm of the scaled pair $(V_L,e^{-i L X_3}(\nabla_x V)(LX))$ agrees with the squared norm of its weak limit. Hence the convergence is strong in $L^2(B_4)$. But $V_L=0$ in $L^{-1}A$, where $\chi=1$, and $|L^{-1}A|\ge v$. This contradiction proves (149).

### 7. What is excluded

The argument uses both physical solutions to supply the full outer pressure, with the correct side at every angle. The same multiplicity, width and chamber equations with unrelated outgoing data do not give (152) or (163). For instance a decaying mixed incident field would not give the unit incoming limit in (163). There is no implication that calibrating low odd modes or even making the whole odd far-field norm small enforces the chamber and conormal identities. In particular a fine corrugation with an additional thick resonant lobe need not be covered.

The theorem leaves open unrestricted transverse pairs, including stars of width beyond the uniform gap and sequences in which the volume fraction tends to zero. Its proof makes no comparison between real fields in a hidden bounded common fluid. It does not decide the half-turn question or general CB.
