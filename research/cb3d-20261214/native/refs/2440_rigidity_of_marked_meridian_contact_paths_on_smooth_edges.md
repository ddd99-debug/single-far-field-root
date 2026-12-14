# Rigidity of marked meridian contact paths on smooth edges

## Statement

This is a local result for the characteristic equation of the pair of signed meridian fields. It concerns contacts on smooth boundaries of continuation, which need not be zero walls. No analyticity of the correspondence in the two physical coordinates is assumed. A vertex is marked by an additional ordinary zero, with its other coordinate strictly inside a region of holomorphy.

Fix \(k>0\) and write
\[
              V(s)=-\tfrac14(k^2+s^{-2}).
\]
Use plane domains with smooth boundary arcs on two copies. Along each arc use a regular parameter \(t\mapsto x_i(t)\) holomorphic on the upper side, smooth to the edge, locally conformal there with upper side in the domain. At a vertex use a holomorphic vector \(F_i(x)\in\mathbb C^2\) smooth up to this arc. It has no holomorphic continuation in the physical coordinate through any point of the arc. This last condition will be called naturality.

An edge joins opposite copies. On a parameter interval it has a correspondence \(t\mapsto h(t)\), real analytic with positive derivative, and a two-entry holomorphic field \(Z_e(x,y)\) on the adjacent product, smooth up to the corner, such that
\[
             Z_{e,xy}=V(x+y)Z_e,\qquad
             Z_e(x_i(t),x_j(h(t)))=0.                            \tag{1}
\]
The two partial derivative vectors at the zero are nonzero. Derivatives are with respect to the indicated physical variables. At each endpoint separately, with that endpoint written first, normalize by a constant sign as specified below, obtaining \(Z^{i}_e(x,y)\). Write \(P_{ie}=Z^{i}_{e,x}\) at the joint zero. Set \(\epsilon_{ie}=\pm1\) so that \(\epsilon_{ie}Z^{i}_e\) is the original edge field in that order.

At each marked vertex use another field \(W_i(x,b)\) satisfying the same equation on a one-sided neighborhood in \(x\) and a full neighborhood of an interior coordinate \(b=d_i(t)\), smooth up to the first boundary, with
\[
          W_i(x_i(t),d_i(t))=0,\qquad
                     p_i=W_{i,b}(x_i(t),d_i(t))\ne0 .              \tag{2}
\]
Use smooth \(d_i\) holomorphic from the upper side. Assume no constant nonzero linear combination of the two entries of \(W_i\) vanishes as a germ. All sums of the two arguments are nonzero on the charts. All fields and marks may be local. A marked path below has a fixed mark at each of its vertices, with the same mark at a repeated vertex when imposing a cycle.

Use the following precise compatibility of the determinations. At a joint zero the normalized field with vertex \(i\) first has a representation, based at any central pair \(x_*,y_*\),
\[
\begin{split}
 Z^{i}_e(x,y)={}& F_i(x)+\sigma F_j(y)+A(x,y)\\
 &+\int_{x_*}^x K(x,y,s)F_i(s)\,ds+
                \int_{y_*}^{y} L(x,y,s)F_j(s)\,ds .                 \tag{3}
\end{split}
\]
Here \(\sigma=\epsilon_{ie}\epsilon_{je}\). The corresponding representation for \(W_i(x,b)\) uses \(F_i\) and the first integral only, plus its own analytic term. The vector \(A\) and scalar kernels in each representation are holomorphic on full local polydisks. With \(K_o\) the first kernel at the mark, require
\[
        K(x,y,x)-K_o(x,b,x)=I(x,b,y)=\int_b^y V(x+s)\,ds .            \tag{4}
\]
This integral uses the single-valued rational primitive. These assumptions use ordinary characteristic trace transport, explained in the proof.

Then the following hold.

1. On **every** edge with both ends marked, both pairs
   \((P_{ie},p_i)\), \((P_{je},p_j)\) are linearly independent on a common dense open subset of the interval. In particular a persistent projective coincidence at just one endpoint is impossible. No independence hypothesis is needed here.
2. Suppose a finite marked path returns to the same vertex with the same mark and the parameter correspondence is the identity on an interval. On the open subset where the pairs are independent, the ordered product along the path of the matrices
\[
 M_{ie}=\left[\,P_{ie}-Q_i,\ -p_i\,\right],\qquad
 Q_i=W_{i,x}(x_i,d_i),\qquad
 T_{i\to j}=-\epsilon_{je}\epsilon_{ie}\,M_{je}^{-1} M_{ie}           \tag{5}
\]
is the **identity matrix**. Here it is the \(T\)'s that are multiplied, with the first transition acting first. The subset is dense, and the identity extends to the adjoining open side after clearing denominators.
3. Suppose instead that a path as in 2 returns to a fixed point of the parameter correspondence and need not return identically. If the pressure pairs are independent at each endpoint of every traversed edge at this orbit, the derivative of the return there is one.

For example the equation above follows from the axisymmetric Helmholtz equation in \(a=r+iz,b=r-iz\) for \(\sqrt{r}\,(U,\bar U)\) continued from the physical diagonal, off \(a+b=0\). The result is stated with its local trace hypotheses. It does not give the existence of a natural smooth core or of a marked path, or uniqueness for the three-dimensional scattering problem.

## Proof

### The trace formula and the current variables

We recall why (3)–(4) are the appropriate assumptions. For data \(l(x),r(y)\) on two characteristic edges based at \(x_*,y_*\), iterate the double integral equation with free term \(l(x)+r(y)-l(x_*)\) and integral of \(VZ\) from the central corner. In the \(n\)-th iterate acting on \(l\), keep the innermost first argument \(s\) fixed. The scalar kernel has \(n-1\) remaining first integrations from \(s\) to \(x\) and \(n\) second integrations from \(y_*\) to \(y\). On sufficiently small full disks it is bounded by
\[
       \|V\|_\infty^n |x-s|^{n-1}|y-y_*|^n/((n-1)!n!).
\]
The kernels extend through the corner by integrating just their analytic factors along segments. To verify the representation for the given solutions one uses paths on the admitted sides, with the same factorial bounds in terms of lengths, and reorders the ordered integrals. On the diagonal \(s=x\) only \(n=1\) contributes, giving \(\int_{y_*}^y V(x+s)\,ds\). The second argument has the interchanged formula.

In particular, if \(F_i\) is the trace with a fixed interior neighbor \(b_i\), transporting along a fixed finite path from \(b_i\) to the next neighbor center gives the same formula with that path for the opposite integrations. One uses a thin tube avoiding the exceptional sum for the first variable in a small disk. The fixed trace along the path contributes a function analytic in the first coordinate. A sign and a holomorphic addition on changing determination are allowed. On composition of transports, the kernel of a product of two primitive integrals has zero diagonal by the extra integral from \(s\) to \(x\). Thus each first kernel has diagonal given by integration from \(b_i\) to the current neighbor, proving (4) in this setting. The proof below uses just (3)–(4).

In particular an ordinary root cannot be analytic as a function of its physical first coordinate on an open subarc. Otherwise the root relation holds also on the adjoining side by boundary uniqueness (a continuous zero trace extends by zero and Morera's theorem). Substitution into the ordinary representation gives an analytic Volterra equation of the second kind for \(F_i\). On a small full disk the integral operator has norm less than one in the sup norm by integration on segments. The holomorphic solution agrees with the given one on a short inward normal segment by the same estimate, hence throughout a smaller one-sided neighborhood. This contradicts naturality.

On an open dense subset at the mark,
\[
                    \det(p_i,p_{i,2})\ne0,\qquad
                 p_{i,2}=W_{i,bb}(x_i,d_i).                         \tag{6}
\]
Indeed \(\dot p_i=p_{i,2}\dot d_i\) by (2) and the mixed equation. If the determinant vanishes on an interval then the projective direction is constant there. The corresponding linear combination of \(W_i\) and its second-variable derivative vanish along the ordinary graph, also on the adjoining open side by boundary uniqueness. The graph is nonconstant by the preceding paragraph. On a smaller interior arc its slope is nonzero, and the first-variable derivative of the combination vanishes there as well. Analytic Cauchy uniqueness on that noncharacteristic complex graph contradicts independence. This uniqueness also follows by differentiating the equation in coordinates \(x,b-d_i(x_i^{-1}(x))\), solving for the second normal derivative and then all higher ones where the slope is nonzero.

Along a finite path reparametrize by its starting parameter, composing the indicated correspondences in order. Write the moving variables at a vertex as
\[
                         (x_i,f_i,d_i),\qquad f_i=F_i(x_i).
\]
Vertices at distinct visits can be treated as separate variables. For an identity return identify the final variables with the initial ones. These are complex current variables with four scalar coordinates per vertex. In (3) each integral can be written along the respective parameter from the central time to the current time, using \(f_i(s)\dot x_i(s)\,ds\) and the analytic kernel with its last argument \(x_i(s)\), and similarly at \(j\). The boundary path formula follows by one-sided limits. In this paragraph and below, a *row* of an identity is the linear form in the current velocities obtained by one differentiation, including all upper limit terms. We consider identities with analytic expressions in the current variables and finitely many such integrals, allowing differentiated kernels. Their rows have coefficients of the same form. In particular no unintegrated \(F_i'\) is needed to evaluate the rows.

We will use the following rank observation. If the rows determine the velocities up to just one scalar on a finite path, all its reference traces extend at that point. Indeed the true velocities give a nonzero kernel vector with every \(\dot x_i\ne0\). Choose one \(x_i\) as time and set its velocity to one. An invertible minor now determines the remaining velocities analytically in the current variables and integrals near the center data. This description uses no prescribed dependence on the old parameter. It has a holomorphic solution on a full small time disk. To see this, take bounded holomorphic velocities in a closed sup ball about the central velocities, integrate to recover the variables, and evaluate the solved right hand side. Variables differ from center values by \(O(r)\) on the disk of radius \(r\), and the integrals are \(O(r)\). Differences of variables and integrals are bounded by \(Cr\) times the velocity difference, using the analytic kernel bounds. Thus the map preserves the ball and contracts for small \(r\). The same estimate holds on a short part of the true smooth time arc, using its length in place of \(r\) and derivatives divided by the time velocity. The actual solution agrees there, since the holomorphic solution may integrate along the arc. Inverting the resulting regular holomorphic coordinates gives analytic functions agreeing with \(F_i\) on open boundary arcs. Boundary uniqueness contradicts naturality. The observation also applies when new identities used for the rank test hold just on a smaller open interval.

The row of (2) at a vertex allows elimination of \(\delta f_i\) by
\[
       \delta f_i=(F_i'(x_i)-Q_i)\delta x_i-p_i\delta d_i .
\]
Here \(\delta\) denotes a trial velocity in the current columns, and \(F_i'\) only explains the value of the coefficient: \(Q_i-F_i'\) is evaluated by differentiating the analytic and integral terms, without differentiating the free term \(F_i\). The contribution from this vertex to the normalized row of (1) after elimination is
\[
                C_i\,\delta x_i-p_i\,\delta d_i,\qquad
                         C_i=P_{ie}-Q_i.                              \tag{7}
\]
The other contribution has the analogous form with factor \(\sigma\). Importantly \(C_i\) is itself an allowed expression by cancellation of the free derivative and (4). For the true velocity (7) equals \(P_{ie}\dot x_i\ne0\), because \(Q_i\dot x_i+p_i\dot d_i=0\).

### The singular rows

Suppose that some endpoint pair is dependent throughout an open interval on an edge. Shrink so that at each end the pair is either independent or dependent throughout, and (6) holds. Write \(x=x_i,\ b=d_i,\ y=x_j,\ p=p_i,\ p_2=p_{i,2},\ C=C_i,\ I=I(x,b,y)\) at a dependent end. Then \(C=c p\) with a smooth scalar \(c\). Shrink again in each alternative to work with identically zero or everywhere nonzero quantities when needed.

For clarity, the rows of \(C\) and \(p\) can be evaluated explicitly. Before elimination, if all variables vary along the true physical traces, the physical derivatives of \(C\) in \(y,b\) vanish by the mixed equation at the two zeros. The coefficient of \(\delta f_i\) in its row is \(I\), by (4). The coefficient of \(\delta f_j\) is zero, since differentiating (3) with respect to the first argument leaves the second free term absent, with only integral dependence on \(F_j\). Thus after elimination its row is
\[
             \delta C=(C_x-I Q_i)\delta x-I p\,\delta b,               \tag{8}
\]
where \(C_x\) denotes the actual partial with \(y,b\) fixed and true traces used. In fact the discrepancy of \(\delta f_i\) from the physical variation \(F_i'\delta x\) is exactly \(-Q_i\delta x-p\delta b\). The row of \(p\) is \(p_2\,\delta b\), since it has no current free trace term and its actual first partial vanishes. These evaluations use only smooth one-sided jets. Formula (8) is an identification of the row at the observed solution, not a prescription of the unknown physical derivative \(C_x\) as a coefficient for the analytic iteration.

If \(c\ne0\), impose the identity \(\det(p,C)=0\). Its row involves only \(\delta x,\delta b\), and the coefficient of \(\delta b\) is \(c\det(p_2,p)\ne0\) by (8). Hence the two velocities are proportional as a pair to their true values. If \(c=0\) identically and \(I\ne0\), the equation \(C=0\) gives the same conclusion by (8). Call either conclusion a restriction to the true line.

The only remaining dependent case has \(C=0,\ I=0\) identically. Since the opposite coordinate of the ordinary root is interior and \(y\) is on its boundary, \(b\ne y\). The rational primitive in (4) gives
\[
 y=-x-\frac{1}{k^2(x+b)},\qquad
       \delta y=(h_i-1)\delta x+h_i\,\delta b,\qquad
       h_i=\frac1{k^2(x+b)^2}=k^2(x+y)^2 .                             \tag{9}
\]
The row comes from the displayed algebraic identity itself. We may take \(h_i\ne1\); equality on a whole interval would make \(b\) analytic in \(x\), already excluded. Also \(\dot b\ne0\) by the nonzero true contribution in (7).

We combine both ends of this edge. At an independent end (7) is invertible in its two velocities. At an end restricted to the true line the actual contribution is nonzero. At an end governed by (9) the contribution is \(-p_i\delta d_i\). In particular when one end is independent and the other restricted to the true line the kernel has dimension one. The same holds for two ends restricted to their true lines, since the nonzero contributions cancel for the actual motion.

If one end obeys (9) and the other is independent or restricted to its true line, the contribution from (9) is a scalar multiple of the true one with scalar \(\delta b/\dot b\). The opposite velocities are therefore that same multiple of their true values by the joint equation, with both signs as in (7). Now (9) determines \(\delta x\) with nonzero coefficient. If both obey (9), the joint equation says \(\delta d_i/\dot d_i=\delta d_j/\dot d_j\). Subtract this multiple of the true vector. The remaining velocities satisfy
\[
         \delta d_i=\delta d_j=0,\qquad
         \delta x_j=(h_i-1)\delta x_i,\qquad
         \delta x_i=(h_j-1)\delta x_j .
\]
Since \(h_i=h_j=k^2(x_i+x_j)^2\ne0\), a nontrivial residue requires \(h_i=2\). This cannot hold identically on an interval, again because (9) would make \(x_i+d_i\) constant there. After further shrinking the residue is zero.

Thus in every case with a persistently dependent endpoint the rows, including the indicated identities, leave just one scalar for the two vertices combined. The rank observation gives a contradiction. By continuity, taking the intersection of the two open dense independence sets proves part 1.

### Identity words

On a finite marked path the open dense sets in part 1 pull back to open dense sets of the initial parameter under the regular analytic correspondences. On their intersection the two trial velocities left at any vertex determine those of the next by (5), directly from (7). For an identity return the last two velocities equal the first two. The ordered product has the true nonzero velocity as a fixed vector. If it is not the identity matrix the fixed space is one-dimensional. All velocities are determined by this space including the eliminated ones, contradicting the rank observation. The determinant-cleared identity has holomorphic upper-side entries continuous to the boundary, so extends by boundary uniqueness. This proves part 2.

### Returns at a point

At a fixed point with return derivative different from one reverse the path if necessary. Use separate local parameters centered at the successive points, with the last one identified with the first. Write the resulting analytic step maps as \(h_i\) with \(h_i(0)=0,\ h_i'(0)>0\), taking indices cyclically. The product of the derivatives is strictly less than one. At each node (2) and its forward (1) give a square invertible system in the four source velocities by (7). With \(Y_i=(x_i,f_i,d_i)\), its solution on small real intervals has the form
\[
  Y_i'(t)= B_i(t)\,Y_{i+1}'(h_i(t))h_i'(t).                          \tag{10}
\]
Here \(B_i\) is evaluated by analytic functions of the current entries at \(t,h_i(t)\) and the earlier integrals with the respective endpoints. This is a homogeneous relation in the unintegrated velocities because the equations themselves depend on the parameters only through the moving states. All analytic coefficient functions have bounded first derivatives on sufficiently small fixed neighborhoods of center data.

Choose radii \(R_i>0\) so \(h_i'(0)R_i/R_{i+1}\) is constant, equal to the geometric mean of the derivatives. With this constant less than \(\lambda<1\), for all small \(r>0\)
\[
   |h_i(t)|/R_{i+1}\le\lambda |t|/R_i\qquad (|t|\le rR_i).
\]
We give details since smoothness of each return alone does not justify analytic iteration. Use the polynomial \(L_i\) of degree \(N\) of the actual velocity at its center. On the closed unit ball about this tuple in the difference norm
\[
       \|H-\widetilde H\|_*=
        \max_i\sup_{0<|t|\le rR_i}
            \frac{|H_i(t)-\widetilde H_i(t)|}{(|t|/R_i)^N},
\]
use continuous velocities holomorphic inside the disks. This is complete by division by \(t^N\). Integrate them to get \(Y_i\) with the observed center values. Evaluate the right side of (10) to define the new velocities. For fixed \(N\) one may shrink \(r\) so all ordinary sup bounds on the velocities and coefficient matrices depend only on the center bounds, independent of \(N\). Along integration segments, with \(\rho=|t|/R_i\), differences of variables and of all integrals are bounded by \(Cr\rho^N\|H-\widetilde H\|_*\). For the child segment use \(|h_i(t)|/R_{i+1}\le\lambda\rho\); the same estimate works with the current endpoint arguments held fixed during each integration and varied between the two evaluations. The remaining velocity difference on the right of (10) costs \(C\lambda^N\rho^N\|H-\widetilde H\|_*\). There are finitely many nodes and kernels. Thus choose \(N\) large and then \(r\) small for a contraction constant below \(1/2\). The image of the center polynomial agrees with it through order \(N\) by the actual real equations and differentiation along the intervals. Its difference norm tends to zero with \(r\) for this fixed \(N\). This proves preservation of the ball and existence of a holomorphic fixed point.

On the corresponding real intervals the same estimates give uniqueness within the ball, which contains the true smooth velocities by Taylor's theorem after shrinking. Therefore each coordinate and reference trace in its regular parameter extends holomorphically, contradicting naturality by local inversion and boundary uniqueness. This proves part 3.

The identity in part 2 is stronger than the transport of the observed tangent vector. The actual tangent gives one fixed vector even before the continuation argument. The proof gives the second independently. Part 3 leaves open exceptional periodic orbits meeting a rank loss at an isolated or more general closed set, and the results do not turn every sequence of joint incidences into a marked path.
