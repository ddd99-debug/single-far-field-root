# Observing the full room spectrum through a fixed patch, uniformly over freely moving positive graphs

Author result for the hidden chamber. The only changing part of the room is the positive subgraph. We impose no common slope, curvature, interior aperture clearance or spectral splitting bounds on this part. The conclusion also controls all components of a near-resonant spectral subspace simultaneously.

## 1. Setting and result

Keep the negative room $Q_-$ of the task fixed, with back $x=-g(u)$, $\min g>0$, and upper graph over its footprint. Let $I$ be its open planar aperture. Add $I$ and a positive chamber $0<x<f(u)$, $u\in I$, with $0<f(u)\le H_*$ and smooth continuation to the adjoining negative wall as in the task. $H_*$ is a fixed height bound, available from the fixed back in the graph experiment. Each resulting $Q$ is a Lipschitz domain. More generally the argument needs that the whole family lies in a fixed box and that for some fixed $\delta>0$ the portions $x>-3\delta$ of the fibers are either empty or intervals starting at $-3\delta$. In the stated case take $4\delta<\min g$. Constants below may depend on the fixed data.

Let $S\Subset\Sigma$ be any nonempty relatively open smooth patch. For $w\in H^1_0(Q)$ with $r=(-\Delta-1)w\in L^2(Q)$ let $q=\partial_n w|_{\Sigma}$ use the normal to $E$. On $S$ use the fixed weak normal-trace norm $Y_S=(H^{1/2}_{00}(S))^*$ with $H^{1/2}_{00}$ defined by completion in the ambient zero-extension trace norm. Then
\[
  \|w\|_{H^1(Q)}\le C_S\left(\|q\|_{Y_S}+\|r\|_{L^2(Q)}\right).       \tag{C1}
\]
The constant does not require a lower bound on $\lambda_1(Q_+)-1$. In fact neither chamber is required to be spectrally nonresonant.

Assume further that the prescribed physical $\beta=\partial_n Z|_\Sigma$ has **no** weak realization by an $H^1(Q_-)$ solution with zero wall values on $\Gamma_-\cup\Sigma$ and the same normal derivative on all open parts of $\Sigma$. This stronger obstruction is supplied by [rooms-arc.md](rooms-arc.md) for the finite members of [rooms-seed.md](rooms-seed.md), as detailed below. Then there are $c>0$, $\epsilon>0$ and finitely many smooth compactly supported tests $\psi_j$ on $\Sigma$, independent of the positive wall, for which
\[
 \max_j |\langle q-\beta,\psi_j\rangle|\ge c
            \quad\text{whenever}\quad \|r\|_{L^2(Q)}\le\epsilon\|w\|_{L^2(Q)} .
 \tag{C2}
\]
For a connected real analytic $\Sigma$, all these tests may be supported in the original arbitrarily small $S$. Thus no superposition, with coefficients of unrestricted sizes, of **any** Dirichlet modes of $Q$ with eigenvalues in $[1-\epsilon,1+\epsilon]$ can match the complete pressure, even approximately with vanishing residual. For this last assertion use the spectral theorem, since on the whole spectral subspace $\|r\|\le\epsilon\|w\|$. The finite tests in (C2) come from compactness and separation, not from assuming that agreement of a finite list of observations would characterize a physical solution.

## 2. Inward compression

Choose $0\le\chi\le1$ smooth, zero at $x\le-2\delta$ and one at $x\ge-\delta$. Let
\[
                      b(x)=(H_*-x)\chi(x)
\]
on the box, cut off smoothly outside it. For small positive $t$, the map $F_t(x,u)=(x-tb(x),u)$ is a diffeomorphism and sends $Q$ into $Q$. Indeed it is increasing on each fiber and fixes everything below $-2\delta$, and its motion on the relevant part of each fiber is downward. Extend $w$ by zero to all space and use $w_t=w\circ F_t^{-1}$ in $H^1_0(Q)$, by approximation from compactly supported functions. One has $(w_t-w)/t\to b w_x$ in $L^2$, first on smooth functions and then by the uniform difference quotient bound from $H^1$ to $L^2$ by integration along the maps.

Use the real energy $\mathcal E(w)=\int_Q(|\nabla w|^2-|w|^2)$. Its first variation from the right is
\[
 \lim_{t\downarrow0}\frac{\mathcal E(w_t)-\mathcal E(w)}t
   =\int_Q b'(2|w_x|^2-|\nabla w|^2+|w|^2)
   \ge 2\operatorname{Re}\int_Q r\, b\,\overline{w_x}.              \tag{C3}
\]
The equality is direct change of variables with determinant $1-t b'$. The inequality follows by the weak equation tested on $w_t-w$ and $\mathcal E(w_t-w)\ge-\|w_t-w\|^2\ge-Ct^2$ for fixed $w$. The argument is valid at corners and needs no bound for pressure near a moving wall.

Testing the weak equation with $b'w$ gives
\[
 \int b'(|\nabla w|^2-|w|^2)
        =\tfrac12\int b'''|w|^2+\operatorname{Re}\int b' r\bar w.
\]
All integrals without a subscript are on $Q$. Since $b'=-1$ for $x\ge-\delta$ there and $b'''$ is supported in the transition strip, (C3) implies
\[
 2\int_{x\ge-\delta}|w_x|^2
   \le C\int_{-2\delta<x<-\delta}(|\nabla w|^2+|w|^2)
                     + C\|r\|_2\|w\|_{H^1(Q)} .                 \tag{C4}
\]
A smooth cutoff in $x$, supported on $-3\delta<x<-\delta/2$ and equal to one on the strip, controls the integral on the right by $C(\|w\|_{L^2(Q_-)}^2+\|r\|_2^2)$. This is the energy estimate obtained by testing against the square of the cutoff times $w$ and absorbing half the cutoff gradient integral of $w$. Also
\[
 \|w\|_{L^2(Q_+)}^2
       \le H_*^2\int_{Q_+}|w_x|^2
\]
by integration down from the zero extension at the top on almost every fiber. Finally $\|\nabla w\|_2^2=\|w\|_2^2+\operatorname{Re}\int r\bar w$. Combining with (C4) and absorbing the product by Young's inequality gives
\[
            \|w\|_{H^1(Q)}
         \le C\big(\|w\|_{L^2(Q_-)}+\|r\|_{L^2(Q)}\big).          \tag{C5}
\]
In particular no normalized sequence with relative residual tending to zero can disappear into a positive chamber by shrinking the aperture clearance or changing the transverse oscillations of the wall.

## 3. Transfer to open pressure tests

For (C1), otherwise choose a sequence normalized to unit $H^1(Q)$ norm whose two terms on the right tend to zero. In the fixed $Q_-$ a subsequence converges weakly in $H^1$ and strongly in $L^2$. Its limit solves the homogeneous equation with zero trace on the fixed walls, and has zero normal derivative on $S$ by Green pairing against fixed smooth liftings and $\|r\|_2\to0$. Extension by zero through $S$ and interior continuation give a zero limit throughout the connected $Q_-$. This contradicts (C5).

For (C2) choose a countable family of compactly supported smooth tests dense locally, for example on a smooth exhaustion of $\Sigma$ in the trace norms. If the conclusion failed, take a sequence with relative residual at most $1/j$ and the first $j$ mismatches at most $1/j$. The sequence is bounded in $H^1(Q)$ in the respective domains. Indeed if not, normalize by that norm along an unbounded subsequence. The normalized tested pressures tend to zero on every fixed test in the family. The Green pairing bounds their local trace norms, and the weak limit on $Q_-$ then has zero Cauchy data on $S$. The same argument as for (C1) is contradictory. Thus the original sequence has a weak limit on $Q_-$ solving the homogeneous equation with zero wall values and normal derivative $\beta$ on every open portion of $\Sigma$. This violates the no-realization hypothesis. No limit of the moving positive chambers was used.

If $\Sigma$ is connected and real analytic, perform this argument with a countable family on $S$ alone. The same limit then has prescribed Cauchy data on $S$. Both normal traces are real analytic on the interior of $\Sigma$ by homogeneous Dirichlet regularity at an analytic wall, so agreement propagates along $\Sigma$. A direct verification of the regularity needed here follows in §4.

For (S1)–(S2) the negative exposed surface $\Sigma$ is the connected analytic disk obtained by running from the complete back through its fold to the outer seam, with that seam omitted. The no-realization premise holds at the $H^1$ level. Indeed insert any such putative lower solution in place of the mixed solution in §1 of [rooms-arc.md](rooms-arc.md). It still gives a locally $H^1$ even extension, with $\mu_{\rm far}=0$ since its normal derivative equals the physical one away from the seam. The remaining compact slab source has finite $H^{-1}$ norm. The zero germ and contradiction at complex infinity in (A3)–(A6) require only that this norm be finite. Thus (C2) applies separately at every sufficiently large fixed $m$ to **all** admissible positive graphs with that negative room. The positive-room controls realizing the exact double seed are included. Neither the gap in (C2) nor the number of tests has been made uniform in $m$.

## 4. Local analyticity used in the patch version

After a rigid motion and an analytic graph shift the fluid is locally $t>0$, and a homogeneous solution $U$ satisfies
\[
       -\operatorname{div}(A(u)\nabla U)=U,\qquad U(0,u)=0 .
\]
The Jacobian determinant has absolute value one and $A$ is uniformly elliptic and analytic in the two tangential variables only. On a fixed smaller closed patch its derivatives of order $l$ are bounded by $C_0^{l+1}l!$. Work in half-balls based on the flat face and fix a small radius $R$. For integer $N\ge1$ set $r_j=R(1-j/(2N))$ and let $M_j$ be the largest $H^1$ norm on the half-ball of radius $r_j$ of a tangential derivative of order $j$, for $0\le j\le N$. Then
\[
 M_j\le C\left((1+N)M_{j-1}+
            \sum_{l=1}^j\binom jl C_0^{l+1}l! M_{j-l}\right).
 \tag{C6}
\]
Indeed differentiate the divergence equation tangentially. The terms in divergence form from differentiating the coefficients have vector $L^2$ norms bounded on the preceding half-ball by the displayed sum. Test by the differentiated function times the square of a cutoff supported there and equal to one on the new half-ball, with derivative $O(N)$, using the homogeneous flat trace. Absorption by ellipticity gives this estimate since the undifferentiated $L^2$ norm of the order-$j$ function there is at most $M_{j-1}$. To justify existence before differentiating, inductively take one tangential difference quotient of an order-$(j-1)$ derivative on any strictly smaller patch. The shifted divergence equation, with coefficient differences bounded by their first derivatives, gives the same local energy bound independently of the step, using the already available lower derivatives on a slightly larger patch. Weak compactness produces the tangential $H^1$ derivative. This preliminary argument is at each fixed order, and the estimate (C6) itself is then for the true derivatives.

Since $\binom jl l!\le N^l$, induction with a sufficiently large fixed $D_0$ gives $M_j\le M_0(D_0 N)^j$. The normal flux in these coordinates is, up to sign, $P=(A\nabla U)_t$ at the flat face. Its derivative in $t$ satisfies $\partial_t P=-U-\operatorname{div}_u(A\nabla U)_u$. Thus for tangential orders at most $j+2$ the flux and its $t$ derivative on a smaller cylinder are bounded in $L^2$ by $C_1^{j+4}(j+3)^{j+3}M_0$, by (C6) with $N=j+3$ and the product rule. One-dimensional trace in $t$ and the two-dimensional $H^2$ embedding in $u$ bound the sup norm of every order-$j$ tangential derivative of the boundary flux on a smaller patch by $C_2^{j+1}j! M_0$. Taylor's theorem gives real analyticity there. Dividing by the positive analytic surface Jacobian gives the normal derivative, as needed.

## 5. Uniform aperture budgets

For an exact homogeneous room mode, on the fixed negative side one obtains from the trace theorem and Green's formula
\[
 \|a\|_{(H^{1/2}_{00}(I))^*}
       \le C\|w\|_{H^1(Q_-)}
       \le C_S\|q\|_{Y_S},\qquad
       a=(\partial_x-i)w|_I .                                    \tag{C7}
\]
Here the planar test space uses the $H^{1/2}(\partial Q_-)$ norm of extension by zero. The same estimate with $\|r\|_2$ added holds for the inhomogeneous case. The mixed lower problem is also well posed with this weak input norm: its test traces lie in the aperture space, defined equivalently as the closed subspace of $H^{1/2}(\partial Q_-)$ supported on $\bar I$. For a smooth disk with Lipschitz corner atlas the equivalence follows by a partition of unity, flattening the rim in surface coordinates by a bi-Lipschitz map, translating the zero-supported trace inwards in each chart and then mollifying, all converging in $H^{1/2}$. The pulled-back chart norm is equivalent by the integral difference-quotient characterization of $H^{1/2}$. Coercivity up to compact perturbation and uniqueness proceed as for the $L^2$ input. The argument of (A1) consequently applies with this weak budget also.

For families where the moved portion of $\Gamma_h$ stays a fixed positive distance from $\bar I$, (C7) on homogeneous modes holds even in $L^2(I)$, without any slope bounds on that moving portion. In fact the PDE near $\bar I$ is then on fixed neighborhoods, interior or with the fixed smooth Dirichlet graph crossing the rim. Local $H^2$ estimates and the trace theorem applied to first derivatives yield the bound. The family of §3 of [rooms-seed.md](rooms-seed.md) for fixed $m$ is one such family. No uniform $L^2$ bound is inferred for unrestricted graphs from the weak one alone.
