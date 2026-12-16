# NGC33-5. What bounded-cost inverse construction forces through every local wall derivative, including trapped limits

This strengthens the bounded branch of NGC33-1 for varying walls. It permits trapped pockets of the inner Hausdorff limit and arbitrary upper-wall oscillation before taking limits. Use its fixed housing, common positive clearance, smooth axial $A_j\Subset B_j$ and Hausdorff limits $K,J$. Let $G$ be the unbounded component of $\mathbb R^3\setminus K$, and $U_G$ its true variational Dirichlet total for $p=e^{ikz}$ with the genuine outgoing condition. Fix a compact collar region $Q\Subset G$ containing $J$ in its interior and use $L=-\Delta+m^2$, $\sigma=m^2+k^2$. The cost has the meaning in N231. Put
\[
    E_*=\min\{E(g): g=U_G-p\text{ in }G\},\qquad
    \mathfrak K=\lim_{n\to\infty}\liminf_{j\to\infty}K_n(A_j,B_j).
\]
The limit exists by monotonicity in $n$. The minimum in $E_*$ exists by Hilbert space projection. The feasible extension by zero of the total, minus $p$, is of finite energy by the variational Dirichlet condition and the outgoing expansion. The minimizing extension is harmonic after demodulation on the open omitted regions. This convention imposes no pointwise trace condition on a polar set.

We prove the following geometric rigidity and dichotomy.

* If $\mathfrak K$ is finite, a subsequence has $U_G=0$ on $J$ and the late **true outer walls** converge with multiplicity one, smoothly off finitely many critical meridian orbits. They obey uniform local upper bounds $Cr^2$ for their area in balls and $Cr$ for their meridian length. The limiting meridian graph has even valence away from the axis. No pocket condition is needed for these conclusions.
* More precisely $\mathfrak K$ is either $E_*$ or infinity. The finite value occurs exactly when there are a common subsequence $j_i$, increasing derivative orders $d_i\to\infty$ and functions $V_i$ near $Q$ with sufficiently many derivatives for the assertions below, such that
\[
 \begin{split}
     &V_i\longrightarrow U_G
              \quad\hbox{in every fixed } C^d(Q),\\
     &(L^h V_i)|_{\partial B_{j_i}}=0
                      \qquad (0\le h\le d_i).                        \tag{1}
 \end{split}
\]
Here one can just as well use the powers of $\Delta$, by the triangular change of basis. The functions need not solve a partial differential equation off the wall. This condition is local at the exterior wall of the limiting true field. It imposes no approximation rate relative to the two changing surfaces. In particular if $J$ is a regular zero surface with no common gradient zero of the two projections, the finite branch is equivalent to having the actual $U_G$ vanish there and a subsequence of the outer walls converging smoothly as single normal graphs. A smooth lower obstacle does **not** follow and a graph with critical vertices need not be a legal upper obstacle.

## 1. The exterior correction of every bounded sequence is unique

Finite $\mathfrak K$ permits choosing indices $j_i\to\infty$ and orders $n_i\to\infty$ with bounded costs approaching $\mathfrak K$, by using the lower limits at successive fixed orders. More generally take any such bounded-cost sequence, choose minimizers $g_i$ in (1) of NGC33-1, and pass to a weak energy limit $g$. That note gives $U_G=0$ on $J$ and all the resolvent identities there on $p+g$. We claim
\[
                        p+g=U_G\quad\hbox{in }G .                    \tag{2}
\]
Here is why the uniqueness argument for N231 still works on the possibly singular separating set $J$.

Put $v=p+g-U_G$ on $G$. This is the restriction of a finite-energy field after subtracting the zero extension of the total as above. For every $a$ with $\Re a>0$ we have $R_G(a)v=0$ on $J$, because the formula for $R_G(a)U_G=U_G/(a^2+k^2)$ holds by cutoff at positive mass and then by analytic continuation. There is a nonempty bounded component $O$ of $G\setminus J$. Indeed take a highest point of $K$ and a point directly above it at a small fraction of the clearance. The latter is in $G$, and an escape path avoiding $J$ would, by adjoining the short segment, contradict the separation in NGC33-1.

The restriction to $O$ of $R_G(a)v$ agrees with the Dirichlet resolvent of $v|_O$. To verify the boundary assertion, it has the local variational zero condition off $G$ by the compact-source formula, and is locally $H^3$ near $J$ since $v$ is locally $H^1$ there. It is thus $C^1$ on a neighborhood of $J$ and vanishes there on $J$. A cutoff vanishing in a $\delta$-neighborhood of $J$ has an $H^1$ error tending to zero: the cutoff derivative times the function is bounded by $C$ in the shrinking strip by the pointwise zero, and $J$ has volume zero by the analytic graph result. Cut off also beyond a fixed ball containing $\bar O$. Approximating away from $J$ in the Dirichlet space of $G$ and restricting to the component proves the required $H^1_0(O)$ membership. The equation then gives the resolvent identity by uniqueness.

For every positive eigenfrequency $\kappa$ of the bounded Dirichlet domain $O$, multiply the last identity by $a^2+\kappa^2$ and take $a\to-i\kappa$ along the horizontal ray. On compact tests in $O$ the unsplit side tends to zero. This is the one-sided radial estimate of NGC33-1 with no plane contribution and with the same modulation $e^{-ik|x|}$: the denominator $a-ik$ tends to $-i(\kappa+k)\ne0$, and the compact outgoing inverse on connected $G$ is bounded at $\kappa$. The compact-source pairing before multiplication is at most $C(1+(\Re a)^{-1/2})$. On the split side the limit is the complete eigenprojection of $v|_O$ at $\kappa^2$. A bounded open domain has compact Dirichlet form embedding by zero extension, so the eigenprojections exhaust $L^2(O)$. Thus $v|_O=0$ and $R_G(a)v$ vanishes in $O$ at every positive real mass.

For completeness, the heat argument of N231 applies without boundary regularity. Dirichlet heat solutions on compact tests are dominated in modulus by free heat convolution of the absolute test by the maximum principle on smooth inner exhaustions and convergence of the Dirichlet forms. Convergence on such an exhaustion follows by the energy minimization of positive resolvents and density of compact smooth tests, then the heat convergence by uniform polynomial approximation of $e^{-t\lambda}$ as a continuous function of $(1+\lambda)^{-1}$ on $[0,1]$. Hardy's bound for $v/|x|$ gives continuous heat pairings of at most polynomial growth against compact tests, by truncation and the Gaussian bound. The resolvent Laplace formula first on compact inputs, then by this bound, and uniqueness of the Laplace transform show that $e^{-tH_G}v=0$ on $O$ for every $t>0$. At a positive time the heat solution is real analytic inside $G$: cut off about a test ball and use the free heat formula from half the time, with cutoff derivatives separated from a smaller ball so that Gaussian decay also controls small complex spatial displacements. Local smoothness follows from the interior heat equation. Hence it is zero everywhere by connectedness, and passing to time zero on compact tests gives $v=0$. To see the last passage directly, on a compact neighborhood of the test use ordinary strong continuity and on its complement use the separated Gaussian tail with the Hardy bound. This proves (2), in particular $\mathfrak K\ge E_*$ on the finite branch.

## 2. From bounded cost to simultaneous local wall jets

For every fixed integer $s$ and $n_i\ge s$, the actual potentials
\[
                  V_{i,s}=\sigma^s R_{A_{j_i}}^s(p+g_i)
\]
obey $(L^h V_{i,s})|_{\partial B_{j_i}}=0$ for $0\le h<s$. This follows from the genuine local equation for each power. By the positive-mass convergence of NGC33-1 and (2) the limit on $Q$ is $U_G$ for each $s$. More precisely the convergence holds in local $H^{2s}$ since the input converges strongly in local $L^2$ and the equations successively give the two-derivative interior estimates on slightly smaller free neighborhoods. Taking $s$ large gives any desired fixed number of continuous derivatives. Select $s$ growing slowly by a diagonal subsequence, for example at stage $d$ take $s=2d+4$ and choose the index large enough for the error in $C^{2d+2}(Q)$ to be below $1/d$. This gives (1). Applied just to the zeroth equations and regularity, NGC33-2 §4 now proves the geometric assertions, including the area bound near the critical orbits, without needing its no-pocket hypothesis. The latter was needed for its quantitative rate, not this qualitative conclusion.

## 3. Exact recovery on both moving surfaces

Suppose (1) holds and let $g_*$ attain $E_*$. Fix an arbitrary finite $n$. On $Q$ put $u_i=R_{A_{j_i}}^n(p+g_*)$. Since the load is fixed and equals $U_G$ in $G$, the smooth interior convergence of NGC33-1 gives $u_i\to \sigma^{-n}U_G$ in every fixed derivative order there. Take a smooth cutoff $\xi$ equal to one near $J$ and supported in the interior of $Q$. For large $i$ correct the input by
\[
                \tilde g_i=g_*-L^n\big[\xi(u_i-\sigma^{-n}V_i)\big] .
\]
This is a genuine correction of energy norm tending to zero relative to $g_*$, by convergence through order $2n+1$. The bracket is compactly supported in the true common fluid with enough derivatives for all required operator powers. For $1\le\ell\le n$, the traces of $R_{A_{j_i}}^\ell(p+\tilde g_i)$ on $\partial B_{j_i}$ now equal exactly $\sigma^{-n}$ times the traces of $L^{n-\ell}V_i$, hence vanish. Therefore $\liminf_j K_n(A_j,B_j)\le E_*$ for every fixed $n$. This proves the dichotomy and the simultaneous finite-order recovery. The auxiliary corrections here do not purport to be physical outgoing fields at finite order.

If $J$ is a smooth surface with $U_G=0$ there and the selected walls converge smoothly as normal graphs, condition (1) can be obtained without an assumed family of Helmholtz deformations. For fixed $d$ use signed normal coordinates on the late walls, available on a common collar. Keep the odd normal Taylor coefficients of $U_G$ through order $2d-1$. Set the value at the moving wall to zero and recursively prescribe the even coefficients through order $2d$ by $L^h V=0$ there for $1\le h\le d$. In these coordinates the leading normal derivative in $L^h$ has coefficient $(-1)^h$; the other terms only use tangential derivatives of lower normal coefficients. The differences from the actual coefficients of $U_G$ tend to zero in every fixed smooth norm by convergence of the coordinates and $L^h U_G=\sigma^h U_G$ on the limiting collar. Add the finite Taylor polynomial of these differences with a fixed normal cutoff. Its error in any fixed derivative norm tends to zero, and all prescribed wall conditions are exact. A diagonal choice gives (1). Conversely at regular zeros the single-graph convergence already proved gives this smoothness for any bounded-cost subsequence.

## The remaining issue

The closure allows positive-capacity cracks of the inner limit and possibly nonregular analytic graphs on the outside. The scalar cost and all local jet constraints above supply no example of such a pure wall and no theorem excluding all of them. Even with smooth limit surfaces, they do not exclude a single isolated exact placement. They should not be used to infer existence merely from successful bounded-order searches at any fixed finite list of orders.
