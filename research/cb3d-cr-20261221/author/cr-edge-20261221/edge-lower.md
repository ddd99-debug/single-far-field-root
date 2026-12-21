# A positive Robin mismatch forced by a real exterior logarithm

## Theorem L

Use model frequency one and the one unit plane wave $p=e^{iz}$. Let $A$ be a legal smooth material, $B=MA$, with exactly the one-seam geometry of the question. The unbounded exterior of the union is $E$, there is no hidden common fluid, the chamber $Q=B\setminus\overline A$ is connected, and $G_A$ is obtained by joining $E$ and $Q$ across the open face $\Sigma$. The remaining walls are $I$ and $M\Sigma$, which join smoothly along the circle to make $\partial A$. Assume the hypotheses and five-jet (E7) of Theorem E. In particular $\nu$ is directed from $Q$ into $E$ at $\Sigma$. Let $q=\partial_\nu Z$ for the true outgoing experiment on this exterior. Let $C=R+iH$ be as in the question, $H\ge c_*\,\mathrm{Id}$, $\|C\|\le C_*$. Use any $H^1$ weak solutions $v_j$ of (1) and set
$$
 \Phi=\sum_{j=1}^2\int_\Sigma\overline{\gamma v_j}\,H\gamma v_j\,dS,
 \qquad \delta=\|T_{10}\|_{L^2(S^1,d\theta)} .
$$
Here $\gamma$ is the face trace and $T_{10}$ is evaluated on $Z$ by (E4) or (T4). The first expression equals $-\Im\operatorname{tr} V$ by testing each equation with the solution, taking imaginary parts and using the real $g_j$. For each integer $N\ge10$ there are positive constants such that, for $0<\eta\le\eta_0$,
$$
 \sqrt\Phi\ \ge\ a_N\eta^{21/2}
            \big(\delta-b_N\eta^{N-19/2}\big).                \tag{L1}
$$
In particular another constant gives
$$
 \sqrt\Phi\ \ge\
 c_N\min\{\delta,\delta^{\,1+21/(2N-19)}\}.                   \tag{L2}
$$
More generally, if the first possible logarithm is at $m=2\bmod4$, $m\ge10$, with all lower obstructions zero, replace $10$ by $m$, $\delta$ by $\|T_m\|_2$, $21/2$ by $m+1/2$, $N-19/2$ by $N+1/2-m$, and $21/(2N-19)$ by $(2m+1)/(2N+1-2m)$ for $N\ge m$.

For a fixed exterior and fixed $C_*,c_*$ the constants are uniform under the following priors on the buried walls.

* The smooth materials $A$ lie inside a fixed ball with a fixed margin. They possess uniform embedded boundary charts of positive size with controlled derivatives and inverse coordinate bounds through $N+4$. Include a common normal collar radius, uniform constants for extending $H^1$ out of $G_A$ in the ball, and a bounded number of charts. The extension constants also follow by reflection in such charts.
* The truncated Dirichlet radiation inverse on $G_A$ has a common bound in the $H^{-1}$ to $H^1$ sense specified below, on a fixed enclosing sphere. This bound exists in particular for a compact smooth family of legal $A$ in such charts.

For the fixed exterior, (L1) uses only a finite collection of its local graph bounds, the local $H^1$ norm of $Z$, the fixed face trace constants and $b$ bounded above and away from zero. Thus uniform versions hold with those additional controls also when the exterior varies. No inverse of a chamber Dirichlet problem or estimate on its eigenvalue gaps occurs. A nonzero $\delta$ excludes equality for each legal completion even without uniform priors. A common strictly positive lower bound over a family uses the stated controls and a uniform positive lower bound for $\delta$.

## Proof

### The smooth-material source estimate

Here is a construction and proof of the radiation inverse used in this argument. Enclose the geometry strictly in $B_R$, writing $R$ for the radius only in this construction. Write $D=G_A\cap B_R$, $S_R=\partial B_R$, and
$$
 \mathcal H=\{w\in H^1(D)\mid w|_{\partial A}=0\}.
$$
Use the $H^1$ norm and the antidual $\mathcal H^*$ for sources. At $S_R$ the exact outgoing Dirichlet-to-Neumann operator $\mathcal T$ has multiplier
$$
 \lambda_\ell=h_\ell^{(1)\prime}(R)/h_\ell^{(1)}(R)
$$
on the spherical harmonics of degree $\ell$. This follows by separation of variables and selection of the outgoing radial solution.

For completeness let $v(r)=r h_\ell^{(1)}(r)$, $L=\ell(\ell+1)$. It solves $v''+(1-L/r^2)v=0$ and is $e^{ir}$ times a polynomial in $1/r$ of degree $\ell$ with leading constant of modulus one. Indeed, substituting $e^{ir}\sum a_j r^{-j}$ gives $2i(j+1)a_{j+1}=(j(j+1)-L)a_j$, which terminates. Thus $P=|v|^2$ has only even powers of $1/r$ and satisfies
$$
 P'''+4(1-L/r^2)P'+4L r^{-3}P=0 .
$$
Its coefficients $P=\sum_{j=0}^\ell p_j r^{-2j}$ have $p_0=1$ and
$$
 p_j=\frac{(2j-1)(L-j(j-1))}{2j}\,p_{j-1}>0
 \quad (1\le j\le\ell).
$$
The constant $\Im(\bar v v')$ is one by evaluation at infinity. Hence
$$
 -(\ell+1)/R\le\Re\lambda_\ell\le-1/R,\qquad
 0<\Im\lambda_\ell=1/P(R)\le1.
$$
In particular $\mathcal T$ maps $H^{1/2}$ boundedly to $H^{-1/2}$, by the spherical harmonic norm characterization. It is symmetric for the bilinear pairing by use of a real orthonormal harmonic basis.

The form
$$
 a(w,\chi)=\int_D(\nabla w\cdot\nabla\bar\chi-w\bar\chi)
                -\int_{S_R}(\mathcal T w)\bar\chi
$$
is bounded on $\mathcal H$. Adding twice the volume mass makes it coercive. The mass term is compact as a map into $\mathcal H^*$ by Rellich compactness. In the kernel the imaginary part forces every spherical boundary coefficient to vanish. The weak normal derivative then vanishes there too. Extending by zero across the sphere gives a Helmholtz solution through the sphere, identically zero by interior uniqueness and connectedness. Here $D$ is connected because $G_A$ is connected and the annulus around the sphere contains no obstacle, so paths may be rerouted there. Lax–Milgram and the compact Fredholm alternative now give the inverse and its finite norm $M_A$. In a compact family described above, close walls are related by $C^1$-small global changes of variables equal to the identity near $S_R$. For instance one can extend normal graphs by a cutoff in normal coordinates. Pulling back the form changes its coefficients continuously in operator norm. A finite cover and the local Neumann series give a common $M_A$.

For $f\in L^2(D)$ supported well inside $B_R$, take $\psi$ with
$$
 a(\psi,\chi)=-\int_D f\bar\chi .
$$
Thus $(\Delta+1)\psi=f$, $\psi=0$ on $\partial A$ and $\partial_r\psi=\mathcal T\psi$ on the enclosing sphere. We only use this boundary relation. The estimates are
$$
 \|\psi\|_{H^1(D)}\le M_A\|f\|_{\mathcal H^*},\qquad
 \|\psi\|_{H^2(D')}\le C(\|f\|_2+\|\psi\|_{H^1(D)}),           \tag{L3}
$$
where $D'=G_A\cap B_{R'}$ for a fixed $R'<R$ still enclosing the geometry with a margin. The second estimate is local up to the smooth Dirichlet wall. In a flattened half-ball use a tangential difference quotient of $\psi$ with a smaller cutoff, testing the equation by the negative backward quotient of that cutoff-squared times the quotient. The source pairs against a function of $L^2$ norm controlled by the localized quotient gradient plus the old $H^1$ norm. The differentiated matrix is bounded by the chart $C^2$ bound. Cauchy's inequality and ellipticity absorb the gradient term, yielding all second derivatives with a tangential index. Solve the equation for the pure normal derivative using the strictly positive normal coefficient. Interior charts use the same proof in all directions. Summing the local estimates gives (L3).

We also need a local smooth Taylor bound on $U_A$. Its truncated form has right side $\int_{S_R}(\partial_r p-\mathcal T p)\bar\chi$, fixed by the incident plane wave. Thus its $H^1$ norm is bounded by a constant times $M_A$. For the homogeneous equation the same local regularity proof iterates. At each step apply tangential derivatives of the next order with a cutoff, still with zero boundary trace, and commute coefficients. In nondivergence form each commutator after $j$ tangential derivatives uses derivatives of the solution of order at most $j+1$ and chart derivatives of order at most $j+2$. The $H^2$ estimate bounds the derivatives of total order $j+2$ having at most two normal factors. Differentiating the equation and solving for the remaining derivatives in increasing number of normal factors supplies the rest. This gives local $H^{N+3}$ and hence $C^{N+1}$ bounds up to the wall in three dimensions with the indicated priors. Multiplication by $\sqrt{\rho/b}$ in the fixed edge collar preserves those bounds. One-sided Taylor estimates follow either in the charts or by local extension. In a flattened chart extension through order $N+1$ can be performed by a finite linear combination of reflections at distinct positive scales with coefficients matching the derivatives of orders $0,\ldots,N+1$ by a Vandermonde system.

### Transposition from the jump

For small $\eta>0$ let $\mathcal A_\eta$ be the full tube of transverse annular sectors
$$
      \eta<r<2\eta,\qquad |\varphi|<\pi/8,\qquad \theta\in S^1 .
$$
This lies in $E$ for $\eta\le\eta_0$ by the opening and the uniform collar. Its distance to $\partial A$ is at most $2\eta$ by comparison with the circle. For $f$ supported in this tube, normal integration from the zero Dirichlet trace gives
$$
 \|\chi\|_{L^2(\mathcal A_\eta)}\le C\eta\|\chi\|_{H^1(D)}
 \quad(\chi\in\mathcal H),
 \qquad \|f\|_{\mathcal H^*}\le C\eta\|f\|_2 .
$$
Indeed integrate the squared normal derivative along normal segments in the full $2\eta$ collar and use the bounded normal Jacobians. Therefore (L3) gives $\|\psi\|_{H^1}\le C\eta\|f\|_2$ and $\|\psi\|_{H^2(D')}\le C\|f\|_2$. We have
$$
 \|\psi\|_{L^2(\Sigma)}+\|\partial_\nu\psi\|_{L^2(\Sigma)}
                        \le C\sqrt\eta\|f\|_2 .               \tag{L4}
$$
For this, extend $\psi$ and each first derivative as separate $H^1$ functions from $D'$ to a neighborhood of $\Sigma$, by cutoff and ordinary reflection in the smooth boundary charts, with bounded $L^2$ and $H^1$ extension norms. Use
$\|w\|_{L^2(\Sigma)}^2\le C\|w\|_2\|w\|_{H^1}$
there. This follows by integrating the derivative of the squared modulus with a cutoff along normals to local smooth extensions of $\Sigma$, with Cauchy's inequality. Restriction back to the face including arbitrarily near the edge costs no extra constant. Applying it to the gradient gives the square-root gain.

Set $v=v_1+i v_2$ and consider the piecewise difference
$$
 D_E=U_A-Z\ \text{in } E,\qquad D_Q=U_A-v\ \text{in } Q .
$$
Its value jump from the $E$ side to the $Q$ side is $-\gamma v$ and its same-direction normal derivative jump is $q-\partial_\nu v=C\gamma v$. For smooth compactly supported $f$ in $\mathcal A_\eta$, bilinear Green identities yield
$$
 \int_{\mathcal A_\eta} D_E f
   =-\int_\Sigma \big(\gamma v\,\partial_\nu\psi
                           +\psi\, C\gamma v\big)\,dS .        \tag{L5}
$$
In detail, for a homogeneous piece $D_i$ the integrand on its boundary is $D_i\partial_{\nu_i}\psi-\psi\partial_{\nu_i}D_i$ with $\nu_i$ its exterior normal. At $S_R$ the outgoing relation holds for $D_E$ because both totals have exactly the same incidence. The two sphere terms therefore cancel by bilinear symmetry of $\mathcal T$. The ordinary wall terms vanish on $I$ and $M\Sigma$. For $v$ in $Q$ use its weak equation with the conjugate of $\psi$ as test, permitted since $\psi$ vanishes on $I$. Integration by parts on $\psi$ uses its $H^2$ regularity. This avoids any normal trace requirement for $v$ on $I$ or at the seam. In $E$ one can excise $r<\epsilon$ and let $\epsilon\downarrow0$. The new face has area $O(\epsilon)$ and $Z,\nabla Z$ are bounded there by (E2), while $\psi$ and $U_A$ are smooth up to the seam for these tests. There is no line contribution. At $\Sigma$ the exterior normals are $\nu$ for $Q$ and $-\nu$ for $E$, which gives exactly (L5).

Because $\|\gamma v\|_2\le (2\Phi/c_*)^{1/2}$, (L4)–(L5) and density of the tests show
$$
  \|U_A-Z\|_{L^2(\mathcal A_\eta)}\le C_{\rm tr}\sqrt{\eta\Phi}.
                                                               \tag{L6}
$$
Here $C_{\rm tr}$ uses (L3), the chart and trace bounds and the factor $(1+C_*)\sqrt{2/c_*}$. In particular no differentiability of $C\gamma v$ was used.

### A radial projection on the same annulus

Put $\xi=t+ix=\eta s_0 e^{i\varphi}$, $1<s_0<2$. First take $m=10$. At each fixed $\theta,\varphi$ project in $L^2((1,2),s_0\,ds_0)$ onto the orthogonal complement of the span of
$$
 s_0^j\ (0\le j\le N),\qquad
 s_0^j(\log s_0)^l\ (10<j\le N,\ 1\le l\le N).
$$
The powers of logs in (E2) never exceed $N$ through order $N$. At each recursion step boundary substitution and the PDE preserve or reduce the maximal preceding log degree, and solving the projected resonant equation adds at most one. Denote the norm of the projection of $s_0^{10}\log s_0$ by $\Lambda_N$. This is strictly positive. Under $w=\log s_0$, the functions are $e^{jw}$ times polynomials in $w$, linearly independent in the indicated powers. To isolate an exponent, apply powers of $\partial_w-j'$ killing all the others. On the selected polynomial each factor becomes differentiation plus a nonzero constant and is invertible. The number $\Lambda_N$ can also be obtained from the finite Gram matrix.

Use this norm-one projection on
$$
 \sqrt{\rho/b}\,(U_A-Z)=\sqrt{\rho/b}\,U_A-W .
$$
It kills the entire transverse Taylor polynomial through order $N$ of the first term and all the displayed expansion of $W$ through $N$ except the $s_0^{10}\log s_0$ part. In particular the factor $\log\eta$ and the term $-\varphi\sin(10\varphi)$ disappear. The surviving norm in $s_0\,ds_0\,d\varphi\,d\theta$ is
$$
 \eta^{10}P_N\delta,\qquad
 P_N=\frac4\pi\Lambda_N
      \|\cos(10\varphi)\|_{L^2(-\pi/8,\pi/8)}>0.
$$
All remainder terms in this norm are bounded by $B_N\eta^{N+1/2}$ from the smooth Taylor estimate and (E2). The physical volume form is $\rho\,\eta^2 s_0\,ds_0\,d\varphi\,d\theta$. Thus
$$
 \|U_A-Z\|_{L^2(\mathcal A_\eta)}
 \ \ge\ \sqrt b\,\eta
       (P_N\eta^{10}\delta-B_N\eta^{N+1/2}).                  \tag{L7}
$$
Equations (L6) and (L7) give (L1) with $a_N=\sqrt b\,P_N/C_{\rm tr}$ and $b_N=B_N/P_N$, increasing $b_N$ if necessary to make it positive. For $\delta>0$ choose
$$
 \eta=\min\{\eta_0,(\delta/(2b_N))^{1/(N-19/2)}\}.
$$
This yields (L2) and the case $\delta=0$ is immediate. With all lower resonances compatible, exactly the same projection with $m$ in place of ten proves the stated generalization since $|\sin(m\pi/4)|=1$.

The constants are not asserted to remain bounded as $N$ increases. In particular, taking $N\to\infty$ in the finite-prior result would not prove a linear bound in $\delta$. For fixed $N$ the estimates give a quantitative obstruction to any sequence with $\Phi\to0$ on a bad exterior that keeps all the listed bounds. This includes sequences crossing chamber resonances of arbitrary multiplicity.
