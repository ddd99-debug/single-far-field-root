# A critical angle of any finite order, including a zero of the leading field

## Y1. The stationary condition

We strengthen Theorem N for actual mirror matches. Keep the circular geometry of E with (E7). Assume (B1) and its full power asymptotics. Let $c$ be the actual complex degree-two coefficient, with no imposed phase rotation. Put
$$
                     \omega=\Im(\bar c\,c') .
$$
In all complex angular calculations the two real components and their real determinant are extended holomorphically from the real circle. No complex conjugation is applied pointwise thereafter.

**Theorem Y.** In a physical mirror match, $\omega$ cannot vanish identically. If it vanishes at **any** real angle, the positive wall is jointly real analytic at the whole edge and the two physical phases extend analytically there from the common exterior. The same holds if $c$ has any real zero. In particular a genuinely nonanalytic positive germ satisfying the sector assumptions can have a match only if $c$ is nowhere zero and its phase has strictly one-signed nonvanishing derivative, hence nonzero winding number.

This result requires no bound on the order of the angular zero, no global first-phase sign and no a priori nonvanishing of $c$ there. In the nowhere-zero case with winding zero, stationary phase is automatic by integrating the logarithmic derivative on the circle. The proof does not rule out the nonzero winding case with no stationary point. It does not deduce (B1) from the original physical problem.

Here are the dependencies. A match identifies the field $Z$ on the unbounded common exterior as in B. In particular its expansion is free of logarithms, since the full physical field of either smooth obstacle is smooth up to its own boundary. Taylor expansion in that local fluid agrees in the wedge with (E2). The Taylor identification follows by uniqueness of each order with polynomial logarithms. By B3, the characteristic data are holomorphic in the products (N1), with a fixed angular strip and the actual power expansions. Wherever a local first-phase coefficient is nonzero, a match gives both common negative arms. To see it one can repeat B4 locally, since its implicit-root argument needs only a nonzero coefficient on that angular neighborhood. The field coming from the common exterior continues across the exposed open face as the true field of the obstacle with this face in its fluid. In the adjacent fluid it is that field by analytic uniqueness. At the true buried wall its trace therefore vanishes. The other negative arm follows by reflection. This uses no agreement of two fields in hidden fluid.

## Y2. Elimination of an identically stationary leading phase

We first show that a real component with identically zero degree-two coefficient is impossible in a match. By (T3) it would have zero degree-six coefficient, since compatibility at ten with all lower data zero has a nonzero scalar multiplier on that degree. Inductively any first nonzero coefficient at $m=6,10,\ldots$ is excluded by compatibility at $m+4$. Thus the component would be flat at the whole circle. This reasoning applies to every fixed nonzero real linear combination of the actual two phases, since all local equations are real linear for the given graph.

For completeness we justify that a flat real solution at this corner, with zero Dirichlet traces, must vanish. Return to the unweighted Helmholtz field, so that for a real component $v$ the lift $e^s v$ is harmonic in three space variables and the extra real coordinate $s$. In coordinates $(u,a,\theta,s)$ the metric is
$$
       du^2+da^2+\rho^2 d\theta^2+ds^2,\qquad
                 \rho=b+(u+a)/\sqrt2 .
$$
Use local straight quadrant coordinates $(U,A,\theta,s)$. Near the side $A=0$ take the first three components of the coordinate change to be
$$
 (U,h(U,\theta),\theta)
   +A\big(-h_u(U,\theta),1,-\rho(U,h(U,\theta))^{-2}h_\theta(U,\theta)\big)
$$
and preserve $s$. This makes the derivative in $A$ at the side orthogonal to both side tangents. Near $U=0$ use its reflected version with the two axes interchanged. Splice the two expressions in the open quadrant by a smooth degree-zero cutoff in $(U,A)$ equal to one near the first side and zero near the second. Each correction to the identity in the splice region is $O(r^3)$ with derivatives of order $j\le2$ bounded by $C r^{3-j}$, $r=(U^2+A^2)^{1/2}$, using (E7). The map is $C^{1,1}$ and invertible in a sufficiently small corner, with the actual two sides as images and fluid on the indicated side. For example extend the formulas a little past either axis using smooth extensions and choose a full circular cutoff interpolating the same formulas outside the quadrant as well. This gives a local perturbation of the identity with uniformly small first derivative of the correction.

In these coordinates the harmonic lift satisfies a symmetric uniformly elliptic divergence equation with Lipschitz matrix $B$ and no lower-order term. Its mixed entries with each normal vanish along that side by the orthogonality just proved. Reflect the function oddly in each side, and the matrix by conjugation with the diagonal orthogonal reflection of that side. The matrix is still Lipschitz by the mixed-entry condition. The extension is a weak solution in a full neighborhood. Indeed folding a test function back with the odd differences gives a test of zero trace on both sides, permissible by density in the Dirichlet energy space. The function is flat at the lifted center by the original corner expansion and the nonsingular coordinate change.

We give the short frequency argument to avoid any need for a boundary continuation assertion. After a linear change center the point at the origin and take $B(0)=I$ in dimension $n=4$. Denote the extended solution by $v_*$, put $r=|X|$, $\nu=X/r$, $\mu=\nu\cdot B\nu$ and $T=B X/\mu$. Then $T=X+O(r^2)$, $D T=I+O(r)$ almost everywhere, $T\cdot\nu=r$, $\mu=1+O(r)$ and $|\nabla\mu|=O(1)$. Define
$$
   H(r)=\int_{\partial B_r}\mu v_*^2,\qquad
   D(r)=\int_{B_r}\nabla v_*\cdot B\nabla v_*
          =\int_{\partial B_r} v_* B\nabla v_*\cdot\nu .
$$
If $H$ vanishes on any small sphere the solution is zero inside by the weak energy identity. Otherwise, for almost all small radii,
$$
 \begin{split}
 H'&=((n-1)/r+O(1))H+2D,\\
 rD'&=(n-2+O(r))D
        +2r\int_{\partial B_r}(B\nabla v_*\cdot\nu)^2/\mu .
 \end{split}                                                       \tag{Y1}
$$
For the first equality replace $\mu\partial_\nu v_*$ by the conormal derivative minus the tangential part of $B\nu$ applied to $v_*$. That tangential vector has size $O(r)$ and surface divergence $O(1)$, so integration by parts contributes $O(H)$. For the second integrate the divergence of
$$
 T(\nabla v_*\cdot B\nabla v_*)-
                    2(T\cdot\nabla v_*) B\nabla v_* .
$$
The second derivatives cancel, and the estimates for $B,T$ give the displayed volume term. These identities are valid in the Lipschitz setting by local $H^2$ estimates and integration on almost every ball. In this particular construction one can also work separately on the reflected quadrants where the lift is smooth up to the sides away from the corner. The odd reflection has continuous first derivatives across a side since its tangential derivatives vanish there, and the bounded second derivatives in each quadrant give local $H^2$.

By Cauchy–Schwarz the frequency $rD/H$ has derivative at least $-C rD/H$. It is therefore bounded above as $r\downarrow0$. The first equation of (Y1) then gives $H(r)\ge c r^C$ by integration, contradicting flatness. This proves the zero assertion.

Interior continuation would now make the given real component vanish throughout the connected common exterior. That contradicts the unit plane incidence and the decaying scattered part, for instance along an axial sequence on which the incident real combination attains its positive maximum. Thus $c$ is not identically zero. If $\omega$ vanished identically, the ratio of the two real components would be constant on an interval where one is nonzero, and angular analyticity would make a nontrivial real combination vanish identically as a degree-two coefficient. This is impossible by what was just proved.

## Y3. Continuing across sectors on an angular annulus

Let $\theta_*$ be any real zero of $\omega$. Put $s=\theta-\theta_*$. By a constant phase rotation choose the first component of $c$ to have the minimum vanishing order $k$ of the two components at this point. Write
$$
 c_1=s^k a_1,\quad c_2=s^k a_2,\quad
 m=c_2/c_1,\quad m'=s^j a_3,\quad
 \omega=s^\nu a_1^2 a_3,\qquad \nu=2k+j>0,                        \tag{Y2}
$$
where $a_1,a_3$ are analytic units at zero. This is possible by Y2, and includes $k=0$.

On each small punctured angular disk the initial common-root argument of N2 is valid on closed subannuli. More precisely fix a sufficiently small $\delta>0$ and consider $\delta/2\le |s|\le2\delta$. The first component is bounded away from zero there for this fixed $\delta$. On this complex annulus the two roots are simple for sufficiently small spatial radii, uniformly in the angle. The two-phase identities follow first on real angular intervals there, then by the identity theorem throughout the annulus. Under further continuation the same argument applies.

We explain why the continuation step of N2–N5 can be taken with a spatial increment independent of $\delta$. This matters since the available angular disk is reduced at each step. At every angular center $s_0$ on $|s|=\delta$ work in a disk of radius a fixed small multiple of $\delta$. Use $y=s-s_0$ as the local angular coordinate of X, with $d=c\delta$ for a sufficiently small fixed $c>0$. Scale both components $W_i$ by the common factor $\delta^{-k}$. Their rescaled leading components are uniformly bounded and the first is bounded away from zero. The equation and the structure of the two graph identities are unchanged. In (N13) the multiplier
$$
                   \omega'/c_1^2
$$
is unchanged by the common scaling and has size comparable to $\delta^{j-1}$ with an analytic inverse after dividing out that factor. Indeed
$\omega'/c_1^2=m''+2(c_1'/c_1)m'$ and the leading coefficient is $\nu a_3(0)$. On the same disks the multipliers $m'$ and $m''$ have norms at most $C\delta^j$ and $C\delta^{j-1}$ respectively, by analyticity on slightly larger disks and (X2). Thus after normalizing the difference equation in (N13) by $\delta^{1-j}$, (X3) again bounds the integrated term by $C l\|h\|$, uniformly at all centers and scales. The sum still determines $v$. The initial algebraic division in (N9) uses a uniformly bounded inverse as well, by the common phase scaling. All these estimates include $j=0$. Thus one can take the same $l$ at every step. The smallness required of the spatial radius can depend on $\delta$ and on the angular reduction, as in N.

Cover $|s|=\delta$ by finitely many of the output disks of this argument. Their continued characteristic data glue by identification with the known data on smaller spatial sectors. They extend to the full angular disk $|s|<\delta$ by Cauchy's formula on the circle. Indeed the negative Laurent coefficients vanish on the old spatial sector, hence everywhere on the enlarged one by analyticity in the spatial variable. Uniform bounds and all power asymptotics are preserved on smaller angular disks by that formula. Reconstruct by (M1). For the next step take a smaller $\delta$ inside this filled disk. The uniform spatial increment just proved gives the finite number of steps of N5 and thus half-width $>5\pi/4$, with some positive remaining angular disk centered at the critical angle. At subsequent stages the common roots on a new annulus follow by the same identity argument starting on the original real arms. They need not pass through a root at the central angle itself.

## Y4. The angular transport with a possible pole in the primitive

Use the angular coordinate
$$
                   y=s(a_1^2 a_3)^{1/\nu}
$$
near zero, choosing a local holomorphic determination of the root. It has nonzero derivative and gives $\omega=y^\nu$. The coordinate is allowed to be complex on the original real line. Now $c_1=y^k b_1(y)$ with $b_1$ an analytic unit.

Run M2–M4 on a fixed closed annulus $0<d_-< |y|<d_+$ with slightly larger margins inside the available punctured disk. The common root identities are still valid by angular continuation from a real interval. The quotient and all kernel estimates use only holomorphy on slightly larger angular neighborhoods. They therefore hold uniformly on this annulus by a finite covering. In particular (M12) is available. Write $d_1$ for the first characteristic difference as in M2. The function
$$
         J_0(z,y)=y^k I(z,\theta(y))
           =\int_0^z \frac{d_1(t,\theta(y))}{b_1(y)}\,dt
$$
is analytic on the **whole** angular disk and flat in $z$. In (M12) divide by the exact coefficient $\omega'+O(z)$ on the annulus, as in M4. This is legitimate there, irrespective of the multiplicity at the center. Multiply the resulting equation by $y^k$. Its principal part is
$$
        z\partial_z J_0-\frac{3j}{\nu}J_0
                                -\frac{6}{\nu}y\partial_y J_0 .
$$
Indeed $\omega\partial_\theta/\omega'=y\partial_y/\nu$ and $3-6k/\nu=3j/\nu$.

Let $F(\tau,y)=J_0(-e^{-\tau},y)$. We thus have (M13) with constants replaced by
$$
                   \alpha=3j/\nu,\qquad \beta=6/\nu
$$
in place of $3,6$. The bounds (M15) persist with constants depending on the fixed annulus. In the integrand the differentiated input $c_1 I=b_1 J_0$ is analytic in the full disk. Local terms involving $I$ and $I_\theta$, after multiplying by $y^k$, are analytic annular coefficients of size $O(e^{-\tau})$ times $F,F_y$. Project all right-hand sides to nonnegative angular Taylor powers on the annulus. This leaves the left side unchanged because it is analytic through zero. In the proof of (M16) use for each annular coefficient the sum of absolute Laurent coefficients times $d^n$ over **all integers** $n$, and its first moment with weight $1+|n|$. Both are bounded on a smaller closed annulus by the holomorphic estimates on the two larger boundary circles. Multiplication has the same norm bounds and the projection is a contraction in both norms. In the angular Cauchy shift replace $\omega(\theta(y)+\zeta)$ by the new coordinate $y(\theta(y)+\zeta)$, analytic on the full disk for small $\zeta$. It has the same norm bound $d+C|\zeta|$. Thus the entire proof of (M16) applies, with the log radii taken strictly between $\log d_-$ and $\log d_+$.

For $\alpha>0$ all the remaining estimates of M5 hold by taking $0<\kappa<\beta$, with the new positive constants. We give the adjustment for $\alpha=0$. Along the path $\lambda(s)$ of M5 one now has (M18) with the damping term $c(T_2-|F_0|)$ instead of $cT_2$. But the constant coefficient satisfies $F_0'=\mathcal E_0$ where $\mathcal E_0$ is the corresponding coefficient of the error. By flatness,
$$
 \int_\tau^\infty |F_0(s)|\,ds
              \le \int_\tau^\infty (v-\tau)E_0(v,\lambda(v))\,dv .
$$
Apply (M16) at $(v,\lambda(v))$. The shifted radius at a future time $u\ge v$ is no larger than $\lambda(u)$ by the same path estimate as in M5. Both the local term and the integral term are therefore bounded after integration by
$$
                 C e^{-\tau}\int_\tau^\infty T_2(u,\lambda(u))\,du ,
$$
using $(v-\tau)e^{-v}\le C e^{-\tau}$ for the local term and $\int_\tau^\infty(v-\tau)e^{-v}dv=e^{-\tau}$ for the other. Absorb this term together with the integrated $E_1$ error of M5. This proves (M17) also in this case. The logarithmic convexity proof in (M20) requires $\beta>0$ and any fixed $\alpha$, so it again forces $F=0$.

Consequently $d_1=0$ and then $d_2=0$ by (M6) on the annulus. They vanish through the angular disk by analyticity. We obtain the full spatial disks as in M6 and continue around the whole circle as in N6. This proves real analyticity of the true field through the edge.

## Y5. Recovering analyticity of the wall at a missing leading coefficient

The analytic continuation vanishes on the smooth graph of the actual wall on both sides of the edge in a full collar. Indeed on its fluid side the continuation agrees with the actual physical field by interior uniqueness from the common exterior, and the physical trace is zero. To include points where the quadratic coefficient vanishes we give the local graph argument.

Let a smooth graph $t=h(X)$ through zero be contained in the zero set of a nontrivial real analytic function $G(X,t)$. After a linear change choose the vertical direction transverse to the graph and with $G(0,t)$ not identically zero. This is possible by avoiding the zero set of the first nonzero homogeneous term as well as the tangent plane. The smooth graph remains a graph in the new coordinates. Its formal Taylor series $H(X)$ satisfies $G(X,H)=0$. We prove convergence and agreement.

For each real vector $v$, the one-variable formal series $H(sv)$ is a root of $G(sv,t)$, which is nontrivial since $G(0,t)$ is nontrivial. Differentiate in $t$ as many times as necessary to obtain an analytic equation $Q(s,t)=0$ still having this formal root and with $Q_t(s,H(sv))$ not the zero series. Such a derivative exists since the first nonzero derivative of $G(0,t)$ at zero gives a unit. Let $p$ be the order of $Q_t$ on the root and $T$ the truncation of $H(sv)$ through degree $p$. Then $Q_t(s,T)$ has order $p$ and $Q(s,T)$ has order at least $2p+1$ by formal Taylor expansion. Substituting $t=T+s^{p+1}L$ and dividing by $s^{2p+1}$ gives an analytic equation for $L$ with nonzero derivative in $L$ at $s=0$. The implicit function theorem and formal uniqueness give convergence of $H(sv)$.

Write $H=\sum H_n$ in homogeneous polynomials. Each $v$ in a closed real ball has $|H_n(v)|\le M^{n+1}$ for some integer $M$ and every $n$. These countably many closed sets cover the ball. By Baire's theorem there is a real box with one uniform $M$. A polynomial of degree at most $n$ on such a box has supremum on any fixed complex polydisk bounded by $C^{n+1}$ times its supremum on the box. For instance interpolate at $n+1$ equally spaced nodes in each variable. In one variable the denominator of the $j$-th interpolation factor has modulus $(L/n)^n j!(n-j)!$ with $L$ the interval length, and the numerator is bounded by a constant to the $n$-th power. Summing and using the factorial bound proves the estimate, then iterate over the fixed number of variables. By homogeneity this gives convergence on a neighborhood of zero. Denote the analytic sum by $h_0$.

Finally $G(X,h_0(X))=0$. Factor
$$
 G(X,t)=(t-h_0(X))^a G_1(X,t)
$$
with the largest such integer $a$, so $G_1(X,h_0(X))$ is analytic and not identically zero. If the open set $h\ne h_0$ approached zero, then $G_1(X,h(X))$ and all its derivatives would vanish there and hence at zero. Since the Taylor series of $h,h_0$ agree, this would force every derivative of $G_1(X,h_0(X))$ at zero to vanish, a contradiction. This proves the analytic graph claim, also after changing back coordinates.

Apply this argument to a nontrivial real component of the continued field at each edge point. It gives the required wall regularity without dividing by a vanishing coefficient. Finally if $\omega$ has no zero then $c$ has no zero and the phase differential is $\omega/|c|^2$ on the real circle. Its integral is a nonzero integer multiple of $2\pi$. This proves Theorem Y and specifies the remaining angular case.
