# Branching continuation at a smooth characteristic frontier

## Statement

Consider the following local test for two-component characteristic continuation. The coordinate at a vertex is a complex coordinate in a plane with a smooth one-sided boundary through the vertex. Normalize it to zero with inward normal the positive real axis by a translation and rotation. These are affine **physical** coordinates. The traces and relations below are holomorphic inside their sides and smooth up to the sides, with one-sided holomorphic jets. Use a rooted binary tree. Vertices at which functions are unknown are called active. Each active vertex has two children. A child can be active, or it can be a terminal in an open disk with no unknown function. Repeated occurrences of a point are permitted. The tree can be infinite.

At each active vertex \(v\) there is a trace \(f_v(z)\in\mathbb C^2\). On each edge \(e=(v,w)\) a two-component field has the representation
\[
\begin{split}
 Z_e(z,y)={}& f_v(z)+ c_e f_w(y)+A_e(z,y)\\
   &+\int_0^z K_e(z,y,s)f_v(s)\,ds
      +\int_0^y L_e(z,y,s) f_w(s)\,ds .                         \tag{1}
\end{split}
\]
For terminal children take \(f_w=0\). The constants \(c_e\) are bounded. The vector \(A_e\) and scalar or matrix kernels \(K_e,L_e\) are holomorphic through the centers and uniformly bounded on fixed full polydisks. Throughout, the sides and the traces have uniform smooth bounds in each fixed finite order on uniform charts (in particular the sides are graphs there). The integrals are primitives from the boundary, evaluated on the appropriate side.

Each edge has a joint root
\[
    Z_e(z,h_e(z))=0,\qquad h_e(0)=0 .
\]
It is enough to have these smooth holomorphic graphs on a fixed truncated cone \(|\arg z|<\eta\) about the inward normal, \(0<\eta<\pi/2\), of fixed small radius. Their values lie in the corresponding child's open side or disk, and their derivatives of each fixed order are uniformly bounded on the cone, with jets at zero. For active children \(b_e=h_e'(0)>0\), bounded above and away from zero. No boundary-arc correspondence, or holomorphic extension of a graph through zero, is assumed. At each active vertex take the two child derivative vectors
\[
                  P_e=\partial_y Z_e(0,0)
\]
in (1), computed with the given traces. Suppose the absolute value of their complex determinant is uniformly bounded below by a positive number.

If for some \(C<\infty,\ 0<\lambda<1\) every descending path of \(m\) steps through active vertices, starting at **any** active vertex, satisfies
\[
                    \prod_e b_e\le C\lambda^m ,                     \tag{2}
\]
then every trace extends holomorphically through its center. So do all the specified root graphs. There are uniform positive extension radii. In particular, at a natural characteristic frontier, where these traces do not extend, this configuration cannot occur.

Here is a meridian version of the hypotheses, to specify how the test applies to the single-column problem.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take fixed \(k>0\) and a fixed axial direction \(d\). In an axially invariant continuation of the physical column, take the pair of the total and its physical conjugate, continued jointly from the real end, in the signed radius \(r\) and height \(l\) along the direction. Put \(a=r+il,\ b=r-il\), independent on complexification. Use the weighted pair \(Z=\sqrt r\,(U,\bar U)^{\mathsf T}\) off \(a+b=0\). The overbar inside the pair denotes the second germ on the real slice before continuation.

Use alternating \(a,b\) boundary coordinates, with local determinations on one-sided products and smooth limits up to the corners in question. At each vertex use a reference trace by fixing the opposite variable at an interior point. To compare this trace with each incident edge, assume one can change the fixed point along a finite-length path of the opposite variable to that edge's opposite center, in the interior except possibly the endpoint, with nonzero coordinate sum throughout, with smooth limits of the pair along the path up to the moving side and at the corner. At one interior fixed point per comparison a change of determination may also multiply the trace by a nonzero constant and add a pair holomorphic through the moving side. Use compact families in such regular charts, meaning uniform neighborhood sizes, uniform bounds for the fixed paths' lengths and inverse coordinate sums, smooth bounds for the one-sided data, bounded constants and reciprocals, and uniform holomorphic bounds on fixed neighborhoods for the corrections. These conditions can also be imposed by using finitely many compact collections of local charts and fixed connecting tubes with regular limits. For a terminal child the opposite center is interior.

Then (1) holds after multiplying each edge field by a nonzero scalar, bounded above and away from zero. In particular the impossibility at a natural frontier uses the actual mixed equation and requires no previous extension of the physical boundary maps. One consequence for a finite collection is as follows. Follow a cycle of contacts of positive slopes between boundary vertices. At each visited vertex suppose there is also one ordinary joint root into the open opposite side with independent child derivative from the next cycle edge. The multiplier of a circuit cannot be less than one at a nonextendible starting trace. If the inverse contacts also have the stated graphs and independence with the ordinary roots, it must be one. This includes cycles of contacts that do not persist on whole boundary intervals. The continuation and contact hypotheses are additional, not consequences here of FF4 alone.

## Proof

### 1. Reduction of the physical mixed equation

The mixed equation, by the cylindrical Helmholtz equation, is
\[
           Z_{ab}=V(a,b)Z,\qquad
           V(a,b)=-\tfrac14(k^2+(a+b)^{-2}).
\]
An axial continuation here means invariance of the total near the end and continuation of that germ. The rotation derivative vanishes by unique continuation wherever the real total is continued on its connected exterior. At each regular corner, affine changes give the same type of equation \(Z_{zy}=W(z,y)Z\) with holomorphic scalar coefficient.

First compare two fixed opposite points along one of the paths. With \(x\) the moving coordinate centered at zero, \(s\) the opposite variable starting at \(s_0\), use
\[
 Z(x,s)=Z(x,s_0)+Z(0,s)-Z(0,s_0)
              +\int_0^x\int_{s_0}^s W(t,q)Z(t,q)\,dq\,dt .          \tag{3}
\]
The fixed path is retained with its determination, and \(W\) denotes the appropriately transformed coefficient. At its end this expresses the new trace as the old trace plus a holomorphic vector in \(x\) and an integral from \(0\) to \(x\) of the old trace against a holomorphic kernel. Indeed iterate (3). The path-only input is independent of \(x\), giving a holomorphic contribution on a full small disk. For a term with \(j\ge1\) integrations in each variable applied to \(Z(t,s_0)\), keep the innermost moving variable \(t\) fixed, integrate the other \(j-1\) between \(t\) and \(x\), and integrate the \(j\) opposite variables on the ordered path. This gives a holomorphic kernel in \(x,t\) bounded by
\[
       C_0^j |x-t|^{j-1} L^j /((j-1)!\,j!)
\]
on a full disk, where \(L\) bounds the path length. The repeated moving integrations in the kernel can use straight segments in that disk by holomorphicity of the coefficients. On the original open side the expansion represents the actual pair by the same factorial remainder estimate using side paths and bounded one-sided data. Holomorphic corrections and constant multipliers at intermediate points are allowed, since two operators of this kind compose to one of the same kind by interchanging the two ordered integrations. One may make each comparison with a bounded number of changes in the stated regular charts, or absorb the total change at a common interior point as in the hypotheses.

At an edge use (3) again with initial opposite point the corner and both variables short. The inputs are the two traces on the axes, with the double-counted constant subtracted. The identical expansion, this time with the other length bounded by \(|y|\) or \(|z|\) on full disks, gives each trace evaluated at the current coordinate plus an integral of it with a holomorphic kernel in all variables. The corner constant gives a holomorphic term. Substitute the preceding comparisons with the chosen vertex traces, and divide by the parent's nonzero constant. A terminal child's trace in the disk is absorbed in the holomorphic part. This proves (1) under the stated regularity assumptions. The same proof works in either order of \(a,b\).

### 2. A change of scales and the local equations

Choose \(\lambda<\sigma<1\). Put
\[
 s_v=\sup_{\text{paths from }v} \sigma^{-m}\prod_e b_e ,
\]
including the empty path and using active edges only. Then \(1\le s_v\le\max(1,C)\) and \(b_e s_w/s_v\le\sigma\) for all active steps. Replace each local variable by \(s_v\) times its old value, with terminal scales one. Formula (1) retains its form with uniformly bounded holomorphic coefficients on smaller fixed polydisks and the determinant condition persists. The new active slopes, again denoted by \(b_e\), lie in \([\epsilon,\sigma]\) for some \(\epsilon>0\). Fix \(\sigma<\sigma'<1\).

At \(v\) the current four scalar unknowns are \(X_v=(f_v,h_{e_1},h_{e_2})\), with \(e_1,e_2\) the two outgoing edges. For systems of candidate functions define \(\mathcal R_v(X)\) by the two left sides \(Z_e(z,h_e(z))\) in (1) using these candidates. The current derivative matrix at the center is
\[
     M_v:(u,q_1,q_2)\longmapsto
                   (u+P_{e_1}q_1,\ u+P_{e_2}q_2).
\]
It includes the change in evaluation point for the given child trace and its integral. Changes in the child functions themselves are kept separate. The inverses \(M_v^{-1}\) have a uniform bound \(B\) by the determinant hypothesis and boundedness of the data. Use the maximum of the Euclidean norms of the components or blocks in finite products, fixing those norms throughout.

Choose an integer \(N\ge2\) so large that
\[
               B(1+\sup_e |c_e|)(\sigma')^N < 1/8 .                \tag{4}
\]
Let \(T_v\) be the given Taylor polynomial of \(X_v\) through degree \(N-1\), using the one-sided jets. The coefficients are bounded uniformly over the tree for this fixed \(N\). In particular for a small uniform radius \(\rho\) all active polynomial child maps take the disk into itself with \(|T_{h_e}(z)|\le\sigma'|z|\), with room to spare. The residuals \(\mathcal R_v(T)\) are holomorphic on such a full disk and have zeros of order at least \(N\) at the centers. This follows by substituting the actual root identities on inward rays, using the given jets and (1) on short segments in the sides. For active children the images of an inward normal ray are in a smaller inward cone near the origin. Thus for some uniform constant \(D\)
\[
                 \sup_{v,\ 0<|z|<\rho}
             |M_v^{-1}\mathcal R_v(T)(z)|/|z|^N\le D
\]
after shrinking the disk, by the analytic bounds for these polynomial substitutions and Cauchy's estimate.

### 3. A holomorphic solution on the whole tree

Use bounded holomorphic remainders on full open disks \(0\le |z|<\rho\) with norm
\[
         \|X-T\|_N=\sup_{v,\ 0<|z|<\rho}|X_v(z)-T_v(z)|/|z|^N .
\]
The closed ball of radius \(2D+1\) in this translated space is complete by division by \(z^N\) and the sup norm. Reduce \(\rho\) so throughout this ball
\[
 |h_e(z)|\le\sigma'|z| \quad(w\text{ active}),\qquad
 |h_e(z)|\le C_1|z| \quad(w\text{ terminal}).
\]
The latter evaluations stay inside the available full disks. Define the correction
\[
                    \mathcal T_v(X)=X_v-M_v^{-1}\mathcal R_v(X).
\]
All terms are holomorphic and \(\mathcal T_v(X)-T_v\) vanishes through order \(N-1\).

Here are the contraction estimates, including the loss that would occur if a child map took values at the rim of its evaluation disk. For \(X,\widetilde X\) in the ball compare the residuals at fixed \(z\), first changing child functions at the evaluation points of \(X\), then moving those points with the child functions held at \(\widetilde X\). The direct child difference in each row of (1) is at most
\[
           |c_e|(\sigma')^N |z|^N\|X-\widetilde X\|_N .
\]
The child integral difference gains also a factor \(O(\rho)\) upon integration on the segment. Changing the parent trace in its integral at fixed \(y\) likewise contributes \(O(\rho)|z|^N\|X-\widetilde X\|_N\). The direct parent change has coefficient the identity. For the remaining change of \(y\), the derivative of (1) with candidates \(\widetilde X\) differs uniformly from \(P_e\) by \(o(1)\) as \(\rho\downarrow0\), throughout the straight segment between the two evaluation points. Indeed the active evaluation stays in \(|y|\le\sigma'\rho\), so the derivative of a bounded remainder of size at most \((2D+1)\rho^N\) is \(O_N(\rho^{N-1}/(1-\sigma'))\) by Cauchy. Polynomial derivatives converge uniformly there to their center values. For the kernels, differentiate the integral with variable upper limit including the endpoint value, using the fixed holomorphic bounds. At terminals there is no child remainder. Thus subtracting \(M_v(X_v-\widetilde X_v)\) leaves only the direct child term above and \(o(1)|z|^N\|X-\widetilde X\|_N\), uniformly. By (4) the map \(\mathcal T\) is a contraction of constant below \(1/2\) for sufficiently small \(\rho\). Its displacement at \(T\) is at most \(D\), so it maps the ball into itself. Write \(X^*\) for the fixed point. It solves all equations on the full disks.

### 4. Identification on inward cones

The given one-sided functions must agree with this analytic solution. Since a graph need not take a whole boundary interval to the other boundary, use the narrower domains
\[
        \mathcal D=\{0<|z|<\rho:\ |\arg z|<\eta_0-L|z|\},
                       \quad 0<\eta_0<\eta .
\]
For the actual active graphs the lower slope bound and uniform second-order bounds give
\[
               |\arg h_e(z)-\arg z|\le C_2 |z|,\qquad
               |h_e(z)|\le\sigma'|z|.
\]
Choose \(L>C_2/(1-\sigma')\), shrinking the radius to give positive angles and containment in all sides. The given maps take \(\mathcal D\) into itself. The radial segments used in (1) stay in these domains except at zero. A uniform finite upper bound for
\[
             H=\sup_{v,\ z\in\mathcal D}|X_v(z)-X_v^*(z)|/|z|^N
\]
follows from the Taylor remainders of the given one-sided data and the analytic ball bound. Compare the vanishing residuals exactly as in Section 3, changing all function values at the **actual** arguments first. This costs only differences measured by \(H\) along the permitted segments. The subsequent move of the arguments uses exclusively the analytic functions \(X^*\), so the straight connecting segment need not lie in a one-sided domain. The direct parent difference and the linear part of the movement yield \(M_v(X_v-X_v^*)\), and the same small remainder and child estimates give \(H\le H/2\). Hence \(H=0\). The identity theorem identifies the analytic solution with each incoming trace and graph germ. This proves extension with uniform radii after undoing the bounded changes of scale.

A cycle with one terminal at every vertex and circuit multiplier less than one gives exactly such a tree by indefinite repetition of the circuit and the terminal edges. Uniformity follows from finiteness and (2) follows by taking complete circuits and a bounded residual number of steps. For reverse graphs that invert the contacts, the multiplier is reciprocal, giving the last assertion.

