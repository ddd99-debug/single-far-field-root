
## Stronger physical bound for motions on the scale of a macroscopic velocity

### Statement

Use (J), and choose $c_j=\xi_i p_{ij}^0$ for each mouth of chamber $i$, where $p_{ij}^0=\int_{M_j}\gamma\phi_i/m_i$ is a real signed share. Assume that the shares are bounded below by a fixed positive number and that each $|\xi_i|$ is bounded above and away from zero. These conditions hold at the calibrated fixed arrays for sufficiently small positive widths. This change of $c$ preserves (P2) by (P1). Keep $X_w$ as in (P4), with **arbitrary** coefficients. Allow the rest to be a sum of the following fields:
* $X_\mathrm{int}$ vanishes near the housing boundary and acts in the rooms, with $\mathcal E(X_\mathrm{int})\le L_0 r^{-3/2}$.
* $X_j$ is supported within the ball of radius $3 r_j$ at $s_j$ and satisfies
\[
       \|DX_j\|_\infty\le L_0 r^{-1}(r_j/r)^{3/2}.
\]
Here $L_0$ is arbitrary but fixed before the final scale. There is no tangency constraint at the mouth. At a largest lip the velocity can now have order one rather than order $r$. The conclusion, for suitable complex $z$ and real $p$, is
\[
 \|\mathcal R(U)+\mathcal L_U V_X\|_2
   \ge (\beta-C_{L_0} r)(1+|z|^2+|\mathbf v|^2+\sum|p_j|^2)^{1/2},
                                                               \tag{P6}
\]
where $\beta$ is from (J). In particular the real linear correction cannot work in this larger budget at small positive widths. The extra factor $1/r$ in the allowed gradients makes (P4) alone insufficient.

### Proof

Repeat the material derivative equation from (P4). Split the lip loads linearly using the unperturbed total near lip $j$. Its singular part is $\xi_i u_i$, where $u_i$ is the joined **real** mode in the proof of (P3). The remainder has $H^1$ norm bounded by a constant there, as shown in that proof. Write the corresponding leading load as $\xi_i$ times a real load. The latter has $L^2$ coefficient norm $O(r^{-5/2})$ by (P3) and $L^1$ coefficient norm $O(1/r)$ by volume. The remainder load has $L^2$ coefficient norm $O(1/r)$ globally and $L^1$ norm $O(r^{1/2})$. Interior loads from $X_{\rm int}$ are bounded by $C r^{-3/2}$ in the dual energy norm. Constants below may depend on $L_0$.

On the tube the exterior part of each leading lip load therefore produces
\[
      \xi_i (d_j P_j+\partial_{s_j,b_j} P_j) + O_{C^2}(r),
        \qquad d_j\in\mathbb R,\quad |d_j|\le C/r,\quad
        b_j\in T_{s_j}\Gamma_K\ {\rm real},\quad |b_j|\le C .
\]
To see this, expand the value and gradient of the Dirichlet Green kernel in the source variable to first order, using the $L^1$ bound for the second-order Taylor remainder. The value is zero at the site and the gradient is its normal times $P_j$. The tangential-tangential Hessian is a real curvature tensor times $P_j$ by differentiating the zero boundary value twice. The mixed entries are tangential derivatives of $P_j$ because the derivative of the unit normal is tangential. The normal-normal entry follows from the Helmholtz equation and the zero trace. This proves the real first-moment structure. The exterior part of the remainder load may be written as a complex monopole coefficient of size $O(r^{1/2})$ at each site plus error $O_{C^2}(r^{3/2})$. The web contribution is still $-\mathcal P(v q_{U^c})$ up to $O_{C^2}(r|\mathbf v|)$.

We claim that the differentiated complement admits the decomposition
\[
 \dot v=\sum_i\xi_i b_i^{\rm room}+v_{\rm err},\quad
 \|b_i^{\rm room}\|_{H^1}\le C r^{-5/2},\qquad
 \|v_{\rm err}\|_{H^1}\le C(r^{-3/2}+|\mathbf v|+r^{3/2}|\dot\xi|).
 \tag{P7}
\]
Here $b_i^{\rm room}$ is real, supported in room $i$ and orthogonal to its mode. In the exterior elimination use as test lift the **incoming** solution $\mathcal P^- \gamma\psi$ of the trace of the interior test. It kills the exterior form with $D_X$ in the first slot by adjointness and zero trace of $D_X$ on $\Gamma_K$. For a real complementary test in a given room, the imaginary part of this lift on the entire lip region is $O_{C^1}(r^{3/2}\|\psi\|_{H^1})$ by the smooth imaginary Poisson kernel and the $L^4$ trace bound. The complete lift has this bound near lips of different rooms by separation. Thus each leading exterior load, after its coefficient $\xi_i$ is factored out, acts as a real load on its own room up to an error $O(r^{1/2})$ in dual norm, including its actions on other rooms. This uses the $L^1$ load bound, with complex tests obtained by antilinear extension. On its own room the real load is bounded by $C r^{-5/2}$ by the $H^1$ bound of the lift. Interior parts of the same leading loads are already real and diagonal in this sense. Apply the bounded inverse of the real diagonal complementary form to the real leading loads. The difference from the full complementary inverse costs $O(r^3)$ in operator norm by two $L^4$ trace bounds on the cross and radiation terms. Similarly the main-to-complement coupling is $O(r^{3/2})$. The remaining loads have the bounds given above, proving (P7).

It follows that the real signed measures
\[
 T_i=\gamma\phi_i/m_i,\qquad B_i=\gamma b_i^{\rm room}
\]
on the mouths of group $i$ (densities relative to area) have variations at most $1,C/r$, respectively, and the complex error trace has variation at most $C(1+r^{3/2}|\mathbf v|+r^3|\dot\xi|)$. The material trace derivative is
$\sum(\dot\xi_i T_i+\xi_i B_i)+\gamma v_{\rm err}$.
Let $z_j$ be the **total** monopole coefficient obtained by integrating $\tau$ plus this derivative on $M_j$ and adding the two exterior load coefficients (the leading one includes $\xi_i$). The web term is kept separately. Summing in a group, put
\[
   l_i=-(\int B_i+\sum_{j\in i} d_j)/\int T_i \in\mathbb R,\qquad
   \widehat\xi_i=\dot\xi_i-l_i\xi_i .
\]
The denominators approach one, $|l_i|\le C/r$, and the sum identity implies
\[
 |\widehat\xi|\le C(1+|z|+r^{3/2}|\mathbf v|+r^3|\dot\xi|).
\]
Substitute $\dot\xi_i=\widehat\xi_i+l_i\xi_i$ and absorb the last small term. Thus the residual trace after removing $\sum_i\xi_i(l_i T_i+B_i)$ from the material derivative has variation at most $C(1+|z|+|\mathbf v|)$.

Taylor expand the Poisson response of the removed real profiles to first order in tangential geodesic coordinates around each site. Their $O(1/r)$ variation costs $O(r)$ in the second-order remainder. The first moments are bounded real tangent vectors multiplied by $\xi_i$. Together with the exterior $b_j$ term they can be written $c_j p_j$ with $p_j$ real because $c_j=\xi_i p_{ij}^0$ and $p_{ij}^0$ is real and bounded below. For the remaining trace only the zeroth moments are needed. We have proved
\[
 \left\|U+V_X-\left(U_K[p]+\sum_j(z_j P_j+c_j\partial_{s_j,p_j}P_j)
                       -\mathcal P(v q_{U^c})\right)\right\|_{C^2(\mathcal T)}
           \le C r(1+|z|+|\mathbf v|).
\]
Finish by comparing graph evaluations as in (P4) and applying (J). The size of $\dot\xi$ itself was never assumed bounded. This calculation is about the derivative at the selected genuine center, not an assumed continuation of the tuning roots.
