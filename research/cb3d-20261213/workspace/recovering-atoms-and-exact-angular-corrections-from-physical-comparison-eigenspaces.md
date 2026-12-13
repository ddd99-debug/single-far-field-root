# Recovering angular atoms and the exact correction from comparison eigenspaces

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(k>0\). Take any two distinct test solids \(A,B\). Use the unbounded joint fluid \(E\) and the bounded open sets
\[
        X_H=G_H\setminus\bar E,\qquad H=A,B .
\]
Retain all components, including hidden common fluid. Empty sets contribute zero spaces. Put
\[
 Y=\bigoplus_{H=A,B} L^2(X_H),\qquad
 \mathcal V=\bigoplus_{H=A,B}\ker(-\Delta^D_{X_H}-k^2),\qquad
 m=\dim_\mathbb C\mathcal V,
\]
with Dirichlet form domains \(H^1_0(X_H)\). Let \(\mathcal L=L^2(S^2,d\sigma)\) for ordinary area. Define \(G:\mathcal L\to Y\) by restricting each true total to its own \(X_H\), for the incident field \(I_g(x)=\int e^{ik\theta\cdot x}g(\theta)\,d\sigma\). Put \(T=(1-P_{\mathcal V})G\) with orthogonal projection. These are mathematical operators of the two specified test solids. The original illumination is always the coefficient-one atom \(\delta_d\). Both operators also act on angular distributions by their smooth kernels in the incident direction.

**Comparison and local inversion.** For any angular distribution \(\alpha\),
\[
  T\alpha=0\quad\Longleftrightarrow\quad
       F_A[\alpha]=F_B[\alpha] .                                      \tag{1}
\]
No equality on hidden fluid is imposed. Write \(\Pi_s\) for orthogonal projection onto spherical harmonics of degrees at most \(s\), using the density convention for distributions. For integers \(L\ge2\) put
\[
   \epsilon_L=L^{-2L},\qquad
   J_L(v)=\min_{g\in\mathcal L}
              \{\|g\|^2+\epsilon_L^{-1}\|Gg-v\|_Y^2\},\qquad
   g_L(v)=G^*(\epsilon_L+GG^*)^{-1}v .
\]
The minimizer is \(g_L(v)\). For any \(v\in Y\),
\[
 \sup_L L^{-2}J_L(v)<\infty
 \quad\Longleftrightarrow\quad
  v=G\alpha\text{ for a unique distribution with }
                     \|\Pi_s\alpha\|=O(1+s).                          \tag{2}
\]
All finite incident measures are included. More precisely, for \(L_\pm=L\pm C L/\log L\) with sufficiently large fixed \(C\), in (2) one has for large \(L\)
\[
 \|\Pi_{L_-}(g_L(v)-\alpha)\|\le C_v e^{-cL},\qquad
 \|\Pi_{L_-}\alpha\|^2-C_v e^{-cL}
      \le J_L(v)\le \|\Pi_{L_+}\alpha\|^2+C_v e^{-cL}.                  \tag{3}
\]
Thus (2) on the finite-dimensional \(\mathcal V\) classifies exactly the returning angular inputs of this growth, including their incoming coefficients. For a finite complex measure \(\alpha\) there are limits
\[
 \frac{4\pi}{L^2}J_L(G\alpha)\ \longrightarrow\
                    \sum_{\theta\in S^2}|\alpha\{\theta\}|^2,\qquad
 \frac{4\pi}{L^2}g_L(G\alpha)(d)\ \longrightarrow\ \alpha\{d\}.           \tag{4}
\]
The second limit uses the smooth representative and holds at every fixed direction.

**A cost which detects the smooth part as well.** For \(S=G,T\) write
\[
 Q_{S,L}=S^*(\epsilon_L+SS^*)^{-1}S,\qquad c_L=L^2/(4\pi).
\]
Use the same notation for the smooth angular kernels, with the output variable first. With an empty infimum infinite,
\[
 \begin{split}
 Q_{T,L}(d,d)&=\min_{v\in\mathcal V}J_L(G\delta_d-v),\\
 Q_{T,L}(d,d)&\ \uparrow\
   \inf\{\|h\|^2:h\in\mathcal L,\ F_A[\delta_d-h]=F_B[\delta_d-h]\}.
                                                                    \tag{5}
 \end{split}
\]
Every finite infimum is attained, and \(Q_{T,L}(\cdot,d)\) converges in \(\mathcal L\) to the unique least-norm \(h\) then. The original pair matches exactly if this unscaled cost is zero, even at one \(L\). Its leading behavior divided by \(c_L\) need not distinguish a smooth correction from none.

**Angular concentration.** If \(\Pi_L(x,y)\) denotes the projection kernel, then
\[
 \sup_{x,y}|Q_{G,L}(x,y)-\Pi_L(x,y)|=O(L^2/\log L),\qquad
         0\le Q_{G,L}-Q_{T,L}\le I,\quad
         \operatorname{rank}(Q_{G,L}-Q_{T,L})\le m .                 \tag{6}
\]
For each fixed pair and all sufficiently large \(L\) the directions with
\[
                    Q_{T,L}(d,d)\le c_L/(4(m+1))
\]
can be covered by at most \(m\) spherical caps of radii \(C_m/L\), with \(C_m\) independent of the pair. In particular at most \(m\) fixed distinct directions can have \(Q_{T,L}(d,d)=o(L^2)\). This last set is antipodally invariant, even when one only assumes the subquadratic bound, with no bounded correction assumed.

If \(m=2\) and the original plane returns at \(d\), the entire scaled kernel of the difference has the uniform asymptotic
\[
 \frac{Q_{G,L}(x,y)-Q_{T,L}(x,y)}{c_L}
    =\sum_{\xi=d,-d}\frac{\Pi_L(x,\xi)\Pi_L(\xi,y)}{c_L^2}+o(1).      \tag{7}
\]
In fact (7) holds if the two directions merely have subquadratic cost. Thus a mere loss of two concentrated angular profiles cannot be substituted for the zero-cost condition in (5).

The construction compares specified test materials and does not infer the missing regions or operators from one unknown-body column. It gives no unconditional exclusion of zero cost or construction of a pair with it.

## Proof

### 1. Geometry and operators

The usual exterior Dirichlet solver is linear and continuous from smooth incident traces to the scattered fields locally in \(H^1\) on the closed exterior, and to their smooth far fields. This follows for instance from the bounded exterior solution operator for Dirichlet traces in \(H^{1/2}\) and the outgoing representation on an enclosing sphere. Consequently the plane totals are smooth as functions of incident direction with values in the indicated local spaces, and \(G,T\) act on distributions. For \(\alpha\) the incident field is the entire solution obtained by pairing the distribution with \(e^{ik\theta\cdot x}\), using the linear density convention. It is the same on the two sides. At least one \(X_H\) contains a ball, since by one-sided smoothness one solid has an open piece outside the closure of the other. Thus \(G\) is injective even on distributions. Indeed vanishing on that ball propagates to one whole connected own exterior. The entire incident field would then be outgoing and hence zero by whole-space outgoing uniqueness, giving \(\alpha=0\) by Fourier injectivity for compact distributions. Each Dirichlet eigenspace in the statement is finite dimensional by zero extension into a containing ball and compact embedding.

If the columns agree, Rellich uniqueness gives equality throughout \(E\). The total for \(H\) vanishes on the frontier of \(X_H\). On its own wall this follows from the Dirichlet condition and elsewhere from agreement from \(E\), since the relative frontier of \(E\) in \(G_H\) is on the other wall. Its restriction to \(X_H\) belongs to \(H^1_0(X_H)\). It is smooth with bounded derivatives on the relevant compact parts of the closed own exterior, vanishes continuously at the frontier, and real and imaginary parts truncated towards zero by a small constant are supported compactly inside. These truncations converge in \(H^1\) since weak derivatives vanish almost everywhere on a constant level. The equation now gives membership in the stated eigenspace.

Conversely, at every point of \(\partial E\) in \(G_H\), there is a small ball entirely in \(G_H\) divided by the other smooth wall, with its fluid half in \(E\) by connectivity in the chart. Its material half lies in \(X_H\). The eigenfunction condition gives zero trace there from \(X_H\), hence the total for \(H\) vanishes at the point by continuity. At points on its own wall that trace is already zero. The difference of the totals is therefore outgoing on \(E\) with zero frontier values and, locally after cutoffs, in \(H^1_0(E)\) by the same truncation argument. Test the equation with its conjugate times a real radial cutoff equal to one on the bounded frontier. Taking imaginary parts and passing to a sharp cutoff at any sufficiently large sphere gives zero net imaginary flux there. The outgoing expansion, Rellich uniqueness and continuation give zero difference throughout \(E\), proving (1).

### 2. A sharp low-degree estimate from one open ball

Choose a ball with closure in \(X_H\) for one of the two bodies, denoting its total by \(U[g]\). For \(g\in\mathcal L\) and fixed concentric balls centered at the origin use \(a_R=\|I_g\|_{L^2(B_R)}\). Choose \(R\) large enough to contain the two solids and all comparison regions strictly. Take a fixed \(R'>R\) sufficiently large below. There are constants \(C>0\), \(0<\nu<1\) independent of \(g\) such that
\[
          \|Gg\|\le C a_{R'},\qquad
          a_R\le C \|Gg\|^\nu a_{R'}^{1-\nu}.                       \tag{8}
\]
Indeed all required interior norms of the incident field are bounded on smaller balls by \(C a_{R'}\), and the exterior Dirichlet estimates give the first bound and the same bound on a compact system of paths and neighborhoods from the chosen ball to an annulus outside \(B_R\) in \(G_H\). Choose that system first, then \(R'\). On this annulus the total is bounded with one derivative by \(C\|Gg\|^\nu a_{R'}^{1-\nu}\). For details lift harmonically by multiplication by \(e^{kt}\) in an extra variable. The normalized squared volume means on concentric balls are log convex in log radius by the orthogonal homogeneous harmonic expansion. On a finite chain of balls with radii \(r,2r,4r\) and center step at most \(r\), this interpolates the small norm at the starting ball and the uniform bound on larger balls with a fixed positive exponent. Interior estimates, finite path coverings using the connected own exterior, and taking a smaller exponent if necessary give the claim. The incident field inside \(B_R\) is recovered by the interior Green formula on an enclosing sphere in the annulus using the Cauchy data of the **total**: the scattered term contributes zero by the exterior Green identity and outgoing condition in the source variable. This gives (8).

In orthonormal spherical harmonics with ordinary area, plane expansion gives
\[
          a_r^2=\sum_{j\ge0} b_j(r)^2\|\Pi_{=j}g\|^2,\qquad
 b_j(r)^2=(4\pi)^2\int_0^r |j_j(k t)|^2 t^2\,dt ,
\]
where \(j_j\) is the spherical Bessel function of degree \(j\) and \(\Pi_{=j}\) the projection onto that degree. At each fixed \(r>0\),
\[
              e^{-j\log(1+j)-C_r(1+j)}\le b_j(r)
                      \le e^{-j\log(1+j)+C_r(1+j)} .                \tag{9}
\]
For large \(j\) use \(j_j(kt)=(kt)^j(1+O_r(1/j))/(2j+1)!!\) uniformly for \(0\le t\le r\) by the power series. Integrate on the outer half interval for the lower bound. The finitely many remaining integrals are positive. In particular, by splitting at \(2L\),
\[
         a_{R'}\le e^{C L} a_R+e^{-2L\log L+C L}\|g\|.
\]

Suppose now \(\|g\|\le M\) and \(\|Gg\|\le M e^{-L\log L}\). If \(a_R\le M e^{-2L\log L+C L}\), we already have \(a_R\le M e^{-L\log L+O(L)}\). Otherwise the last display bounds \(a_{R'}\) by \(2e^{C L}a_R\), and (8) gives the same result by division and taking the power \(1/\nu\). Consequently for sufficiently large fixed \(C_*\), putting \(L_\pm=L\pm C_*L/\log L\), (9) yields for large \(L\)
\[
            \|\Pi_{L_-}g\|\le M e^{-c L}.                            \tag{10}
\]
We can prescribe a larger fixed \(c>0\) by increasing \(C_*\). Conversely, on the part above \(L_+\), (8)–(9) show
\[
        \|G(1-\Pi_{L_+})\|\le e^{-L\log L-cL}.                       \tag{11}
\]
The same tail bound holds with a constant for any fixed distribution with \(\|\Pi_s\alpha\|\le C_\alpha(1+s)\), and uniformly for point masses. Indeed apply (8) degree by degree, sum using (9) with the polynomial bound, and enlarge \(C_*\) first to absorb such factors. This argument preserves the coefficient one of \(L\log L\) despite continuation through the actual, possibly nonconvex, exterior.

### 3. The critical input space and the cost of a correction

The normal equation gives the stated minimizer, uniquely by strict convexity. If the cost is \(O(L^2)\), write \(g_L=g_L(v)\). We have \(\|g_L\|\le C_v L\) and \(\|Gg_L-v\|\le C_v L e^{-L\log L}\). For \(g_{L+1}-g_L\) use (10) with \(M=C'_v L\). Summing over all subsequent indices (the lower cutoffs are eventually increasing) proves that all fixed harmonic coefficients converge, with the joint error in degrees through \(L_-\) bounded by \(C''_v e^{-c' L}\). This defines a distribution \(\alpha\) with \(\|\Pi_s\alpha\|=O(1+s)\), by taking \(L\) about \(2s\) for large \(s\); polynomially growing coefficients define a distribution by rapid decrease of smooth test coefficients. We have \(G\alpha=v\): the low-degree errors tend to zero after application of \(G\), while the tails of \(g_L\) and \(\alpha\) beyond \(L_-\) tend to zero there by (8)–(9) and their bounds. This proves one direction of (2) and the first estimate of (3). Conversely use the trial density \(\Pi_{L_+}\alpha\) and (11), giving the asserted upper bound and the converse. Injectivity ensures we recover that same distribution. The lower estimate follows from the low-degree part of the minimizer, absorbing polynomial factors in the exponential.

For a bounded operator \(S=G,T\), the value of the analogous minimum with data \(S\delta_d\) is
\(\langle S\delta_d,(\epsilon_L+SS^*)^{-1}S\delta_d\rangle=Q_{S,L}(d,d)\),
by substitution. More generally \(J_L(G\alpha)=\langle\alpha,Q_{G,L}\alpha\rangle\), using pairings conjugate linear on the left. The formulas with point masses or distributions mean smooth-kernel evaluation, justified also by smooth approximation. Minimizing \(J_L(G\delta_d-v)\) over \(v\in\mathcal V\) first in \(v\) for fixed \(g\) subtracts the orthogonal projection of \(G(\delta_d-g)\). This gives exactly the minimum with \(S=T\), with the pair of minima attained. Its value increases as \(\epsilon_L\) decreases and is bounded by the squared norm of every exact correction. If bounded, the minimizing densities are bounded in \(\mathcal L\), have \(T\)-images converging to \(T\delta_d\), and any weak cluster point is an exact correction. Weak lower semicontinuity and the upper bound prove (5) and convergence of the norms to that of the unique least-norm correction. Thus the densities converge strongly to it. They are \(Q_{T,L}(\cdot,d)\) by the normal equation. Zero cost at a single index is equivalent to \(T\delta_d=0\).

### 4. Universal leading angular kernel

Abbreviate \(Q=Q_{G,L}\). It is a positive contraction and
\[
       I-Q=\epsilon_L(\epsilon_L+G^*G)^{-1}.
\]
For \(g=(I-Q)^{1/2}h,\ \|h\|\le1\), we have \(\|g\|\le1\) and \(\|Gg\|\le\sqrt{\epsilon_L}\) by spectral calculus. By (10) and taking adjoints,
\(\|(I-Q)^{1/2}\Pi_{L_-}\|\le e^{-c L}\).
For the high modes (11) gives
\[
       \|Q^{1/2}(1-\Pi_{L_+})\delta_x\|
         \le\epsilon_L^{-1/2}\|G(1-\Pi_{L_+})\delta_x\|
         \le C e^{-cL}
\]
uniformly in \(x\), with \(Q^{1/2}\) on distributions understood by completing smooth truncations in this norm. By the addition theorem the squared norm of \(\Pi_s\delta_x\) is \((\lfloor s\rfloor+1)^2/(4\pi)\). For the kernel pairing between two atoms the high pieces are therefore negligible. On the low pieces one can replace \(Q\) by \(I\) with exponentially small error even when the other piece includes the middle band, by the bound for \((I-Q)^{1/2}\). The remaining middle-middle pairing and the corresponding part for \(\Pi_L\) are \(O(L^2/\log L)\) by their band dimension and contractivity. This proves the first estimate of (6).

We record the needed projection estimates. With \(t\) spherical distance,
\[
        4\pi\Pi_L(x,y)=\sum_{j=0}^L(2j+1)P_j(\cos t)
\]
for the Legendre polynomials. The kernels divided by \(c_L\) are bounded by \((1+1/L)^2\) by Cauchy–Schwarz and tend uniformly to zero when \(Lt\to\infty\). For \(t\ge\pi/2\) use
\[
  \sum_{j=0}^L (2j+1)P_j(u)=(L+1)\frac{P_{L+1}(u)-P_L(u)}{u-1},
\]
from the Legendre recurrence, and \(|P_j|\le1\). For \(0<t\le\pi/2\) one may use \(|P_j(\cos t)|\le C/\sqrt{j\sin t}\) for \(j\ge1\). Here is a direct verification. Set \(y=(\sin t)^{1/2}P_j(\cos t)\). Its equation is \(y''+a(t)y=0\), \(a=(j+1/2)^2+1/(4\sin^2 t)\). Then \(y^2+(y')^2/a\) is nondecreasing to \(\pi/2\). At \(\pi/2\), the explicit values \(P_{2l}(0)=(-1)^l {2l\choose l}4^{-l}\), \(P_{2l+1}(0)=0\), and \(P_j'(0)=j P_{j-1}(0)\) give the bound \(C/j\) on this energy by the central binomial estimate. Summing proves the stated decay. Thus the normalized projection kernels tend pointwise to the indicator of the diagonal. Applying (6)'s first estimate and dominated convergence to the measure and to its product with its conjugate proves both limits (4).

Let \(D_L=Q_{G,L}-Q_{T,L}\). Since \(T^*T=G^*G-G^*P_{\mathcal V}G\), the order of the inverses of the two operators after addition of \(\epsilon_L I\) reverses. The resolvent identity shows \(D_L\) is positive of rank at most \(m\), and bounded by \(I\). Evaluation matrices of its smooth kernel remain positive of rank at most \(m\), by smooth approximation or finite-rank decomposition. This proves the remainder of (6).

Choose \(C_m\) so large that for \(m+1\) directions with mutual distances at least \(C_m/L\), the off-diagonal normalized projection entries are below \(1/(8(m+1))\) in modulus for large \(L\), by the estimates just proved. For any fixed pair the normalized \(Q\) matrix then has least eigenvalue at least \(1/2\) for large \(L\), by (6). If all the directions had the small diagonal cost of the statement, the normalized \(Q_{T,L}\) matrix would have trace at most \(1/4\), impossible on a nonzero vector in the kernel of the \(D_L\) matrix. A maximal separated subset proves the cap cover, with the empty cover if \(m=0\). In particular there cannot be \(m+1\) fixed distinct subquadratic directions.

### 5. Time reversal at subquadratic cost, including arbitrary hidden fluid

We first give a quantitative estimate needed because approximate equality of projected chamber fields must be carried back to the end. Take \(\alpha=\delta_d-g\) with \(g\in\mathcal L\), put \(M=1+\|g\|\), and use \(\eta=\|T\alpha\|\). The two true totals \(U_H[\alpha]\) have uniform \(C^1\) bounds by \(C M\) in their closed exteriors on fixed compact sets, by smooth dependence on the incident direction and the fixed smooth walls. Write \(v=P_{\mathcal V}G\alpha\). Then \(\|v\|_{H^1_0(X_A)\oplus H^1_0(X_B)}\le C M\) by the eigenfunction equation, with zero components on empty sets. For small positive \(\eta/M\) we claim
\[
        \|F_A[\alpha]-F_B[\alpha]\|_{\mathcal L}
                         \le C M(\eta/M)^{1/8}.                      \tag{12}
\]
For \(\eta=0\) this is (1).

Let \(\tau=(\eta/M)^{1/4}\). On \(\partial E\) each total is \(O(M\tau)\) within \(2\tau\) of its own wall by the gradient bound and the zero trace. At any remaining point the ball of radius \(\tau\) is in the corresponding own exterior and has the other wall through its center. Uniform smooth graph charts give an interior half-patch of the other material lying in \(X_H\), of lateral radius and thickness comparable to \(\tau\), with trace disk on that wall. The zero extension of \(v_H\) has zero trace on that disk: the opposite open half locally belongs to \(E\), and the extension is \(H^1\). Apply the elementary one-dimensional trace bound on the graph normals (or verticals in the graph chart) to the difference \(U_H[\alpha]-v_H\). Integrating the derivative of the squared modulus along the short segments and averaging the starting value gives squared trace integral at most
\[
                     C(\tau^{-1}\eta^2+M\eta).
\]
The area is at least \(c\tau^2\) and the smooth total varies by \(O(M\tau)\) there, so its center value is \(O(M\tau)\) as claimed. This also bounds the difference \(w=U_A[\alpha]-U_B[\alpha]\) on the frontier and throughout the interior strip of points in \(E\) within \(\tau\) of it, using segments to a nearest boundary point. That strip has volume \(O(\tau)\) since the frontier is contained in two compact smooth walls.

Use the imaginary Green identity on \(E\) with a cutoff rising from zero to one between distances \(\tau/2,\tau\) from the frontier and with outer truncation at a large sphere. The outgoing flux through the sphere in the limit is \(k\|F_A[\alpha]-F_B[\alpha]\|^2/(16\pi^2)\). Its modulus is bounded by \(C\tau^{-1}\int_{\text{strip}}|w||\nabla w|\le C M^2\tau\), proving (12). No trace regularity of the joint exterior was required.

For each \(H\), conjugation of its actual total gives the total for the angular input
\[
         \beta_H=\delta_{-d}-\overline{g(-\,\cdot\,)}
                      -\frac{ik}{8\pi^2}\overline{F_H[\alpha](-\,\cdot\,)} .
\]
Indeed the incoming coefficient of a smooth-density Herglotz field of density \(h\) is \(-2\pi h(-\omega)/(ik)\) in the normalization \(e^{-ikr}/r\), by stationary phase at the two poles of the sphere (or one integration by parts in the polar cosine after azimuthal averaging). The smooth last term matches the incoming coefficient from the conjugated scattered wave. Subtracting that Herglotz field leaves an outgoing field, by the same expansion with radial derivative, and the total still has zero trace. Uniqueness proves the formula.

If \(Q_{T,L}(d,d)=o(L^2)\), take the minimizing \(g\) in (5) at \(L\), so \(M=o(L)\) and \(\eta\le o(L)e^{-L\log L}\). The correction to \(\delta_{-d}\) in \(\beta_A\) has norm \(O(M)\) by boundedness of the far-field operator. The different corrections on the two sides have difference \(O(M(\eta/M)^{1/8})\) by (12). The Dirichlet eigenspaces commute with conjugation in the sense that their orthogonal projections do. Hence using this one input \(\beta_A\) on both bodies gives
\[
                   \|T\beta_A\|\le \eta+C M(\eta/M)^{1/8}.
\]
For any large integer \(l\) use \(L=16l\) here. The correction has norm \(o(l)\), and the residual multiplied by \(e^{l\log l}\) tends to zero. The variational formula (5) at \(l\) gives \(Q_{T,l}(-d,-d)=o(l^2)\), proving the antipodal assertion.

### 6. Two directions exhaust a two-dimensional loss

In the setting of (7), normalize the kernels by \(c_L\). At the two anchors \(d,-d\), the \(Q_{T,L}\) entries divided by \(c_L\) tend to zero uniformly even with arbitrary other argument, by positivity, the small diagonal values and the uniform diagonal bound for \(Q\). Thus the two corresponding columns of \(D_L/c_L\) agree uniformly up to \(o(1)\) with the normalized projection columns. Their two-by-two anchor matrix tends to the identity by the separation estimate. For large \(L\) this matrix is invertible. A positive kernel of rank at most two with those two independent columns equals their row times the inverse anchor matrix times the conjugate column, by the zero Schur complement on any finite enlargement. The uniform bounds and (6) now give exactly (7).

