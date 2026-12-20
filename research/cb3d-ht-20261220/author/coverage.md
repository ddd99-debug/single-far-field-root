# Does the full complex far field at one prescribed plane determine every legal three-dimensional obstacle?

## How many chamber states must reach the incoming side?

Use the original problem and the half-turn notation of [radial-gap.md](radial-gap.md), including the two smooth stars, transversality, $O,Q,\Sigma$, and the scaling $k=1$, $p=e^{iz}$. The rotation is $R$. The large radial **size** parameter in this note is $L$. Consider a sequence contained in the housing
\[
            L-H_L\le a(\omega), b(\omega)\le L+H_L,\qquad H_L=o(L).
\]
No restriction on the two derivatives of the radial graphs or on the number of crossing curves is made. Let $Z$ be the true Dirichlet total of the Lipschitz outer envelope $O$, extended by zero. Write $\beta=(\Delta+1)Z$. For **any** complexified Dirichlet eigenfunction $w$ at one of the entire union of rooms $Q$, allowing zero and any combination in the full eigenspace, set
\[
     \mu_w=(\Delta+1)\widetilde w,\qquad
     r(w)=-\mu_w|_\Sigma-R_*(\mu_w|_\Sigma),\qquad
                   e(w)=\|\beta-r(w)\|_{\rm TV}.
\]
The tilde denotes zero extension. This $e$ is the absolute error in (2) of the question, on both copies, in variation norm. The relative error of (74) is different.

Take a fixed nonempty open cap $P$ contained in the incident hemisphere $\omega_3<0$ and let $P^*=P\cup RP$. For every sufficiently large $L$:

1. Suppose that on $Q\cap\{\hat x\in P^*\}$ the first Dirichlet eigenvalue, taken as infinity for an empty set, is at least $1+\delta_L$, with $0<\delta_L\le1$ and $L\sqrt{\delta_L}/\log L\to\infty$. Then
\[
                         \inf_w e(w)\ge c_P L^2 .                  \tag{164}
\]
No bound on the coefficients of $w$ is imposed. This statement applies locally on the incident side even with arbitrarily many low levels, extended resonances or large thick lobes elsewhere.

2. Suppose $H_L\le H$ fixed. Under equality of the two full complex FF4 columns there are at least $c(L/s)^2$ Dirichlet eigenvalues of $Q$, counting multiplicity, in
\[
                           [1-C/s,\,1+C/s]                         \tag{165}
\]
for **every** $1\le s\le c_0 L$. In fact the conclusion follows from orthogonal trial states supported in the specified angular region $P^*$, and also holds for the region cut out of $Q$ by $P^*$. Constants depend on $P,H$, not on wall derivatives. The count includes no multiplicities due to a superposition of incident fields. This test still has content when the gap between the two walls everywhere exceeds the elementary radial threshold on the selected cap.

The two estimates apply to different errors. In (165) one can also allow $e(w)\le c_P L^2$ if there is a separate bound $\|w\|_2\le C_* L$. The constants then depend on $C_*$ as well. (164) is useful precisely when there is no such bound. We give applications to [the two-depth experiment](roots-loaded.md) and [the rough design](roots-rough.md) below.

### 1. Measures and polynomial cost

For the zero extension of a Dirichlet Helmholtz solution $u$ near the test region,
\[
           |\mu_u|(B(x,1))\le C\int_{B(x,2)}|u|,\qquad
                         \mu_u=(\Delta+1)\tilde u.                  \tag{166}
\]
Indeed for each real part and its negative, the positive part has nonnegative distributional image under $\Delta+1$. Round the positive part convexly, with value and derivative zero at zero and with $h(t)-t h'(t)\ge-\epsilon$, and test the equation by $h'(u)\psi$ for smooth nonnegative $\psi$. Send $\epsilon\to0$. Test the resulting positive measures by a cutoff equal to one on the smaller ball. Subtraction and summation over the phases give (166). The measures on the open faces are negative outward conormals of the corresponding solution domains by integration by parts. They have no mass on the smooth compact edge curves. Indeed each positive measure is locally in $H^{-1}$ and the curves have zero capacity, as follows by a logarithmic cutoff decaying from one to zero between tube radii $\epsilon^2,\epsilon$, of squared gradient integral $O(1/|\log\epsilon|)$. Smoothing with a retained inner plateau gives the same conclusion. In particular $\beta$ is invariant under $R$ and on $\Sigma$ uses the derivative out of $O$ into the common exterior. Rellich continuation and the gluing check in [core.md](core.md) supply $w=U_A|_Q$ and $e(w)=0$ for any actual match.

By the multiplier (152)–(153) the local $H^1$ norms of both $U_A$ and $Z$ through $3L$ are $O(L^{3/2})$. For $O$ smooth the maximum of the two radii from above by replacing $|a-b|$ by $\sqrt{(a-b)^2+\epsilon^2}$. Use (153) with a larger fixed multiple of $L$ as cutoff. The bounds pass to the Lipschitz envelope by weak compactness of the zero extensions, since the limit vanishes in $O$, has its zero trace, and solves the Helmholtz equation on exterior compact sets. The outgoing property of the scattered part passes by the spherical Green formula on a fixed surrounding sphere at each $L$, where interior estimates give smooth convergence. Exterior uniqueness identifies the limit. Therefore (166) and bounded overlap give $\|\beta\|_{\rm TV}\le C L^3$.

Here is a polynomial bound on the size of the full mode if $e(w)\le L^2$. Write $V=U_A-Z-\widetilde w$ in $G_A$. It is outgoing, has zero trace and $(\Delta+1)V=r(w)-\beta$ there, with measures restricted to that open exterior. Solve $(\Delta+1)h=f$ there with zero trace, outgoing, for a smooth compact load in $G_A\cap B_{2L}$. Formula (153), with this right side, gives $\|h\|_{H^1(G_A\cap B_{4L})}\le C L\|f\|_2$. Moreover
\[
              \sup_{G_A\cap B_{2L}}|h|\le C L\|f\|_2 .
\]
Indeed $-\Delta|\tilde h|\le|\tilde h|+|\tilde f|$ by convex smoothing with zero derivative at zero. Subtract the Newton potential of the right side restricted to a fixed radius ball about each point. The remaining function is subharmonic. The potential there is bounded by Cauchy–Schwarz since $1/r$ is locally square integrable in three dimensions. The mean value bound gives the assertion.

Bilinear Green testing gives
\[
       \int_{G_A} V f =\int_{G_A} h\,d(r(w)-\beta).
\]
The two outgoing Wronskian terms cancel in the limit at infinity. The test $h$ at the compact interface is justified by cutting it off near $\partial A$ first. At fixed smooth $A$, $h$ vanishes there and is smooth up to it, so these cutoffs converge in $H^1$ and uniformly on the compact region. Conversely the test $V$ for the load equation has zero trace, and standard Dirichlet approximation with an outer cutoff applies. Thus
\[
                \|w\|_2\le C(L^{3/2}+L e(w)).                     \tag{167}
\]
In particular one cannot pay the missing incident response by exponentially increasing the resonant coefficients at small total error.

### 2. Incident mass in the cap

There is a smaller cap $P_0\Subset P$ on which
\[
          |\beta|(\{x:\hat x\in P_0\})\ge c_P L^2 .                \tag{168}
\]
Fix an interior point just above a chosen point of $P_0$ along $e_3$ on the **unit** scale. By moving a small positive distance the point lies strictly inside the unit ball, and all downward rays from a sufficiently small ball there leave the unit ball in a compact subset of $P_0$. Choose $b$ smooth of integral one in this small ball. The dilated support is inside $O$. With $\Phi(x)=e^{i|x|}/(4\pi|x|)$,
\[
        Z=p-\Phi*\beta,\qquad
        1=\int T_L(y)\,d\beta(y),\quad
        T_L(y)=L^{-3}\int\Phi(x-y)e^{-iz} b(x/L)\,dx .
\]
The first identity follows from the outgoing condition and uniqueness of an entire outgoing solution. The test is supported where $Z=0$. For $y\in\partial O$ the kernel average is $O(L^{-2})$. Indeed write $x=y+s\theta$, $s\asymp L$, integrate in the spherical variable $t=\theta_3$ first. One integration by parts costs $1/s$, since the azimuthal integral of the smooth cutoff is bounded with derivative $O((1-t^2)^{-1/2})$. This includes endpoint terms. The remaining radial factor is $s\,ds/(4\pi)$ before normalization. Outside $P_0$ the scaled phase $|X-y/L|-X_3$ has gradient bounded away from zero by the choice of the ball and $H_L/L\to0$. Integration by parts arbitrarily often gives $O_N(L^{-N})$ there. This tail times the polynomial upper bound for $\beta$ is negligible, giving (168).

### 3. Proof of (164)

For $e(w)\le L^2$, (167) bounds the mass norm by $C L^3$. With $P_0$ as above, take any intermediate angular neighborhood $P_1$ compactly containing $P_0\cup RP_0$ in $P^*$. The Euclidean distance of its rays in the shell from the complement of the larger cone is at least $c L$. Let $t$ be the distance to the complement of the open larger cone. Use
\[
               f=\chi(t/T)e^{\gamma t/T},\qquad T=\delta_L^{-1/2},
\]
where $\chi$ is smooth, zero through one and one past two. The function $fw$ is an admissible Dirichlet test on the angularly cut room. Testing first by $f^2\bar w$ on the full room gives
\[
 \delta_L\|fw\|_2^2
     \le\int(|\nabla(fw)|^2-|fw|^2)=\int|\nabla f|^2|w|^2
     \le 2\gamma^2\delta_L\|fw\|_2^2+C\delta_L\|w\|_2^2 .
\]
Choose $\gamma$ small and fixed. Thus the $L^2$ norm of $w$ in the smaller cone $P_1$ is $O(L^3 e^{-c L\sqrt{\delta_L}})$. By (166) and a bounded-overlap cover, the conormal variation on $P_0\cup RP_0$ is superpolynomially small. Comparison with (168) proves (164), including the trivial alternative $e(w)>L^2$.

For example, the gap hypothesis here is guaranteed if every interval in the window has length at most $\pi/\sqrt{1+\delta_L}$ by the radial Dirichlet inequality after multiplication by $r$. This requires no information on any interval outside the window.

### 4. Mass for a fixed physical shell thickness

For (165) it suffices to give the $O(L)$ mass bound for the true mode, as also derived by the shell estimate in [roots-local.md, §3.1](roots-local.md). For $u=r U_A$ put
\[
  E(t)=\int_{\{a(\omega)<t\}}
        (|u_r|^2+|u|^2-r^{-2}|\nabla_\omega u|^2)(t,\omega)\,d\omega .
\]
The radial stress of §4 of [radial-gap.md](radial-gap.md) gives $E$ nondecreasing, by its nonnegative divergence and negative inner flux on the own wall. The identity follows also by testing with radial cutoffs so exceptional radii do not matter. Average over $2L<t<3L$ using the $H^1$ bound in §1 above to get $E(t)\le C L^2$ through $S=L+H+1$.

On that sphere the spherical coefficients satisfy
\[
           u_r(S)={\cal T}u(S)+g,\qquad
 {\cal T}_l=\frac{(r h_l^{(1)}(r))'|_{S}}{S h_l^{(1)}(S)},\qquad
           \Re{\cal T}_l\le0,\qquad \|g\|_{L^2(d\omega)}\le C L .
\]
The only load is the regular plane, giving by its spherical expansion and the unit radial Wronskian
\[
  \|g\|_2^2=4\pi\sum_{l\ge0}\frac{2l+1}{|S h_l^{(1)}(S)|^2}.
\]
The denominator is a polynomial in $S^{-2}$ with coefficients $c_0=1$ and
\[
       c_{j+1}=\frac{(2j+1)(l-j)(l+j+1)}{2(j+1)}c_j
                       \quad (0\le j<l).
\]
This follows by using the finite Hankel polynomial in the product with its conjugate and substituting in $P'''+4(1-l(l+1)/S^2)P'+4l(l+1)P/S^3=0$, the differentiated product equation. Thus the denominator is nonincreasing in $S$, bounded below by one and by $((2l-1)!!/S^l)^2$. Since $(2l-1)!!\ge l!$, the tail past $4e S$ is geometric. This proves the stated sign and norm.

Write $p_1(r)=r-L+H+1$. Test the equation of $u$ by $p_1\bar u$ in the shell up to $S$, take real parts and add the energy identity $\int_{L-H}^S p_1 E$. The inner trace is zero and $p_1'=1$, so
\[
  2\int_{a<r<S}p_1 |u_r|^2\,dr\,d\omega
        \le C_H L^2+p_1(S)\Re\langle u_r(S),u(S)\rangle
                                  -\tfrac12\|u(S)\|^2
        \le C'_H L^2
\]
by the sign, the load bound and completing the square. Integration from the zero value at each $a$ bounds the squared mass of $u$ by $C''_H L^2$. Thus $\|U_A\|_{L^2(Q)}\le C_H L$. No control of the angular derivatives of the graphs was used.

### 5. Counting the required levels

Take $e(w)\le c_P L^2$ with $c_P$ sufficiently small in (168), and $\|w\|_2\le C_* L$. Equality satisfies these hypotheses by §§1 and 4. Estimate (166) on a unit cover, with $P_1$ as in §3, gives
\[
        \int_{Q\cap\{\hat x\in P_1\}} |w|\,dx\ge c L^2 .           \tag{169}
\]
Here the rotation of the other copy of the wall charge is essential. Cover the shell in $P_1$ by grid cubes of side $s$, keeping only those meeting the shell in that cone. There are at most $C_H L^2/s^2$ such cubes for $1\le s\le c_0 L$, since their union lies within $H+2s$ of the sphere. The doubled cubes have bounded overlap and are in $P^*$ as regards their angular directions, upon taking $c_0$ sufficiently small. Each intersects at most $C_H s^2$ of the shell in volume, by slicing at one coordinate bounded below in absolute direction cosine.

Discard cubes with mass norm in the undoubled cube less than $\epsilon s$, with $\epsilon$ small and fixed. Their total $L^1$ contribution is at most $C_H\epsilon L^2$. Also discard cubes with $H^1$ norm on the doubled cube greater than $D s$. Since the squared global $H^1$ norm of $\tilde w$ is $2\|w\|_2^2$, there are at most $C L^2/(D^2s^2)$ such cubes. Their $L^1$ contribution is at most $C L^2/D$ by Cauchy–Schwarz. Thus for large fixed $D$ the retained cubes carry at least half of (169). Each contributes at most $C_H D s^2$. There are at least $c L^2/s^2$ retained cubes even after selecting a largest color class of the grid so the doubled cubes are disjoint with positive mutual distances.

Take a smooth cutoff on each doubled cube equal to one on the original cube with derivatives of orders one and two bounded by $C/s$ and $C/s^2$. Its product with $w$ is in the operator domain of either Dirichlet Laplacian in the assertion. It is in the form domain and its distributional Laplacian in the open set is square integrable by the product rule. The product has norm at least $\epsilon s$ and residual for $-\Delta-1$ of norm at most $C D$. The products and also their residuals have disjoint supports, so the whole span has residual norm at most $C D/(\epsilon s)$ times its mass norm. The spectral subspace for twice this window must have dimension at least that of the span, since otherwise a nonzero vector in the span could be orthogonal to it. This proves (165).

### 6. What happens in two actual nonlinear experiments

The two fixed openings in (G33) of [roots-loaded.md](roots-loaded.md) have fixed physical dimensions and centers related by the half-turn. In the notation of that construction take **its radius $R_j$ as the present $L$**. Its depths and end changes are $o(R_j)$ and all slopes are allowed. Choose a fixed incident cap with closure and half-turn image clear of the limiting opening directions and of the seam. On that window the radial separation is at most $2\epsilon$ before polynomial approximation. We can and do require the final approximation small enough to keep it below one there and with changes in $C^1$ norm below one. Thus (164) gives an error of at least $c R_j^2$ for **every** complex pair of coefficients in the tuned eigenspace. It applies also to every other coefficient in the full kernel if the spectral construction is changed. It uses neither its exact multiplicity nor its calculated far error.

In this particular example there is even the absolute lower bound
\[
                \inf_w\|q_{O_j}-\partial_n w\|_{L^2(\Sigma_j)}
                                      \ge c R_j .                  \tag{170}
\]
Use the extended-norm convention if a pressure is not square integrable. The area of a radial graph of size at most $2R_j$ is bounded by $C R_j^2+C R_j\int|\nabla_\omega a_j|\,d\omega$. The background term in (G33) has angular gradient at most $C R_j$. Each fixed physical opening chart contributes at most $C(1+L_j)/R_j$ to the gradient integral because its area factor is $O(R_j^{-2})$, its inverse derivative costs $O(R_j)$, and the product cutoffs have bounded total variation in physical coordinates by monotonicity at the two ends. The bounded smooth end changes and final $C^1$ perturbation preserve the area bound $O(R_j^2)$. Use Cauchy–Schwarz and the two equal copies in (164). This explains how an exponentially small defect against zero-own-trace $H^1$ test functions in (G5) can coexist with a pressure discrepancy growing even in the physical $L^2$ norm. The weak test must vanish on a neighboring sheet that comes arbitrarily close. The pressure comparison (2) cannot be replaced by that norm.

For the rough designs (R10) of [roots-rough.md](roots-rough.md), take $L=R$. The lobes are away from a fixed incoming patch and its mate. There the radial difference is at most $2\alpha=2$ before the last polynomial approximation. It stays below $5/2$ with an adequately small approximation. Again (164) applies with the full chamber spectrum. No uniform area estimate was needed. Both obstructions persist for all retunings that keep the indicated housing and subcritical incoming window, even if changes elsewhere are not small.

In particular it is insufficient to settle only the evanescent tail at a finite set of resonant sites. The plane forces a distributed response on the illuminated side. The proofs leave open designs that actually supply it. Neither (164) nor (165) asserts a lower bound on the full odd far pattern of general asymmetric stars.
