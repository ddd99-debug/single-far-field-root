# An analytic prescription on a moving common zero with an unrestricted third variable

## Statement

Let \(a,b,t\) be three complex coordinates. On small disks in \(a,t\) times the open side of a smooth plane arc in \(b\) let a pair \(Y=(u,v)^t\) be holomorphic, smooth up to the arc, solving
\[
                Y_{ab}=V(a,b)Y+W(a,b)Y_{tt}.                       \tag{1}
\]
The scalar coefficients are holomorphic through the edge and \(W\ne0\). Work locally on a graph \(a=A(b,t)\) holomorphic on the open side and smooth up to the arc, with \(Y=0,\ u_a\ne0\) there, also on the edge. Assume the following prescription with a **nonconstant** function \(P(a,t)\) holomorphic on a neighborhood of the indicated interior variables, including those at the limiting graph:
\[
                    v_a=P(a,t)u_a\quad\text{on the graph}.           \tag{2}
\]
The graph itself is unknown. Then either \(Y\) extends jointly through the edge at graph points over a relatively open nonempty part of the arc and a transverse disk, or
\[
                      v_a=P(a,t)u_a
                  \quad\text{as an ambient holomorphic identity}.    \tag{3}
\]
Statements are local, allowing all neighborhoods to be shrunk. In particular if (3) fails, every subarc with the stated hypotheses has a smaller subarc of extension.

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such original experiment at \(k>0,\ |d|=1\), any axis and local cylindrical variables \(r,z,t\) (radius, height, azimuth), allowing complex values, \(r\ne0\). Set
\[
   a=r+iz,\qquad b=r-iz,\qquad
   Y=\sqrt r\, (U_H,\overline{U_H})^t.
\]
Take joint analytic continuations from the real end, away from the complex axis \(a+b=0\), using a local square root and continuing the physical conjugate as a holomorphic function. Either coordinate order and any common constant invertible change of component basis are allowed. If the continuation and root have the stated side regularity, and (2) holds, the extension alternative is compulsory. The nonconstancy assumption on \(P\) can be dropped if the common graph has a noncharacteristic open part. In particular this last condition holds on a connected analytic continuation of a regular common graph issuing from a smooth real zero sheet with nonzero gradient, when continuing through regular graph charts.

Thus the conormal quotient on one such ordinary graph at a nowhere extendible product edge cannot be prescribed by another interior branch if that prescription is analytic in the interior coordinate and the azimuth. The hypotheses about the side, graph and prescription are not assumed to hold for arbitrary data.

## Proof

### 1. A quantitative analytic evolution observation

Write \(l=a-A(b,t)\), and center \(t\) at a fixed point, denoted by zero. Subscripts on functions of \(b,l,t\) use these variables fixed except for the one differentiated. Denote integration from 0 to \(l\) by \(I\), evaluation at \(l=0\) by \(E\), and \((f-Ef)/l\) by \(S f\), regarding an evaluated function as independent of \(l\). We give the estimates for the analytic evolutions used below.

For coefficients \(f_{jm}\) of \(l^jt^m\) take
\[
 \|f\|_R=\sum_{j,m\ge0}|f_{jm}|\frac{j!\,m!}{(j+m)!}R^{j+m}.
\]
This is a Banach algebra by the binomial inequality (choose \(j\) and \(j'\) elements in two separate groups before allowing arbitrary choices of \(j+j'\)). It is bounded by the absolute series norm and dominates that norm at \(R/2\). Use the same space for functions of \(t\) only by inclusion. Evaluation \(E\), constants and extraction of finitely many fixed Taylor coefficients at \((0,0)\) are bounded uniformly when \(R\) ranges in \([R_0,R_1]\) with \(0<R_0<R_1\) small, as are multiplication by \(l\), \(I\) and \(I f/l\). The following operators from radius \(R\) to radius \(s\), \(R_0\le s<R\le R_1\), have norm at most \(C/(R-s)\):
\[
          \partial_l,\quad\partial_t,\quad S,\quad
                  I\partial_{tt},\quad
                  l^{-1}I(l\,\partial_{tt}\,\cdot\,).                \tag{4}
\]
For total degree \(n=j+m\) each lowers degree by one and has coefficient cost at most \(n\) after including the factorial weights. For instance \(S\) has ratio \(n/j\) when \(j>0\); the last two operators have weighted ratios \(n\) and \(n(j+1)/(j+2)\) on monomials with \(m\ge2\). Use \(n s^{n-1}(R-s)\le R^n\). These estimates are for a full transverse disk. Treating \(I\partial_{tt}\) as a bounded operator in a fixed ordinary sup norm would not be justified.

Here is a precise consequence. For an unknown finite tuple \(X\) in these spaces let
\[
                      X_b=G(b,X).                                   \tag{5}
\]
It suffices that \(G\) be holomorphic on a fixed small ball about the initial data at every radius \(R\) above, taking values at the smaller \(s\) with bound \(C/(R-s)\), compatibly on restriction. All balls may have a common radius as measured at their respective \(R\). Then one has analytic solutions with a positive time radius at some smaller fixed spatial radius, uniformly if these constants, radii and the time disk for the right side are uniform. We include the series argument for this observation.

Let \(\zeta=b-b_*\), \(X=X_*+\sum_{j\ge1}X_j\zeta^j\). Expand \(G\) at \((b_*,X_*)\). Its \((p,h)\)-term (power of \(\zeta\), multilinear degree in \(X-X_*\)) has operator bound \(C D^{p+h}/(R-s)\) by Cauchy estimates and polarization. Indeed the multilinear norm is at most \(h^h/h!\) times the homogeneous polynomial norm by taking the coefficient of the product of \(h\) scalar variables of radii \(1/h\). The constants can thus be fixed uniformly. Compute \(X_{n+1}\) from the degree \(n\) coefficient divided by \(n+1\). With \(R_1\le1\), suppose
\(\|X_j\|_s\le M_j/(R_1-s)^j\) for the earlier positive indices, at every \(s<R_1\). Estimate the right side at input radius \(R=s+(R_1-s)/(n+1)\) for \(n\ge1\), and \(R=R_1\) for \(n=0\). For \(p+\sum j_i=n\) this costs, after division, at most
\[
           \frac{e C D^{p+h}}{(R_1-s)^{n+1}}\,\prod_i M_{j_i}
\]
because \((1+1/n)^n\le e\). Choose the \(M_j\) from the scalar power series
\[
              M(x)=\frac{x e C}{(1-Dx)(1-D M(x))},\qquad M(0)=0.
\]
It converges by the analytic implicit theorem and has nonnegative coefficients. This proves the bounds, convergence at all smaller radii for small \(\zeta\), and (5) by substitution, leaving a radius margin to apply the right side. Recursion gives uniqueness among analytic germs.

We shall always start at interior \(b_*\) close to a chosen smooth edge point. All initial functions in our applications are uniformly holomorphic on fixed spatial polydisks and converge there on smaller disks up to the edge. Thus taking \(R_1\) sufficiently small gives uniform norm bounds, also for inverses of the required functions with nonzero central values. Analytic functions of bounded unknowns near their central values are defined by convergent algebra series, since the nonconstant coefficient tails can be made uniformly small and we can use a small ball about the data. Time-dependent analytic coefficients are uniform for \(b\) near the edge point. The evolution agrees with the given solution near \(b_*\) by recursion, using smaller spatial radii if needed. Taking \(b_*\) along the inward normal sufficiently close to the edge gives extension across it. More explicitly the uniform time disk contains a fixed small edge chart and the segment from \(b_*\) to the edge, and the base and chart can be taken in a common small connected one-sided chart. Analytic identity there identifies the incoming branch. One may always shrink spatial disks so the inverse shift \(l=a-A(b,t)\) and the given functions are defined on common neighborhoods during this comparison.

### 2. The first divided equation

Put \(B=A_t,\ L=A_b,\ v_*=V(A+l,b),\ w=W(A+l,b)\), and
\[
       Q=Y_a(A+l,b,t),\qquad  Y(A+l,b,t)=I Q .
\]
By the chain rule at fixed original \(a\), the transverse derivative is \(\partial_t-B\partial_l\). Thus
\[
 Q_b=(L+w B^2)Q_l-2 w B Q_t-w B_t Q
                      +v_* I Q+w I Q_{tt}.                           \tag{6}
\]
Already, if \(A\) is analytic through a piece of the edge, (6) gives extension by Section 1 with known \(A,B,L\). This covers \(A_b\equiv0\), since then \(A\) is independent of \(b\). Suppose from now on \(A_b\not\equiv0\).

Define
\[
   q=Q_1,\qquad p=P(A,t),\quad p_1=P_t(A,t)+P_a(A,t)B,\quad
   h=(Q_2-pq)/l .
\]
The quotient is holomorphic and smooth to the edge by (2) and the integral formula for a divided difference. Here \(p_1=p_t\) on the actual solution. Put
\[
      p_2=P_{tt}(A,t)+2B P_{at}(A,t)+B^2 P_{aa}(A,t)+P_a(A,t)B_t .
\]
Subtract \(p\) times the first equation (6) from the second and move \(p_b q=P_a(A,t)Lq\) to the right. With \(P_a\) in the next formulas evaluated at \((A,t)\) this gives
\[
\begin{split}
 l h_b={}&(L+wB^2)(h+l h_l)-2wB l h_t-wB_t l h
             + v_* I(l h)+ w I(l h_{tt})\\
          &+w\big(p_2 I q+2p_1 I q_t-2B p_1 q\big)-P_a L q .           \tag{7}
\end{split}
\]
In particular
\[
            (Eh-P_a E q)L=(Ew)\big(2B p_1 E q-B^2 E h\big).           \tag{8}
\]

Suppose first that \(Eh-P_a E q\) is not identically zero. Find a boundary point where it does not vanish. Indeed, if a holomorphic function on the one-sided product, continuous to the edge, vanishes there on an open subarc times a transverse disk, it vanishes inside. Fix \(t\), extend by zero, use the distributional Cauchy-Riemann equation with zero jump and then identity. This argument also shows that finitely many nonidentically zero factors can be made simultaneously nonzero at an edge point, by taking their product.

Take (8) for \(L\) by division. Evolve \(A,B,q,h\) by \(A_b=L,\ B_b=\partial_t L\), (6) for \(q\), and (7) with \(S\) applied to its right side for \(h_b\). This is (5). To check the derivative losses, \(L\) uses only evaluations, products, analytic substitution and division with nonzero denominator, all bounded on a fixed ball. Its \(t\)-derivative costs one loss as in (4). In (7) the terms with explicit factor \(l\) lose it by cancellation. For the rest, \(S[(L+wB^2)h-2wB p_1 q-P_a L q]\) has one loss by (4). The remaining primitives divided by \(l\) have at most one loss, since \(p_2\) contains just the single derivative \(B_t\), \(I q/l\) is bounded, \(I q_t/l\) costs one derivative and \(I(l h_{tt})/l\) is in (4). No two such losses are multiplied in one term. The bounds hold on the whole ball with \(A,B,q,h\) independent, since the right sides use the displayed algebraic formulas and \(S\). They coincide with the equations on the incoming solution. This proves extension in this case, reconstructing the pair by integrating \((q,pq+l h)^t\).

### 3. Reduction of every higher degeneracy to one scalar

It remains to treat \(Eh=P_a E q\) identically. From (8), \(Ew\ne0,\ E q\ne0\), we obtain
\[
                   B\big(2P_t(A,t)+P_a(A,t)B\big)=0 .               \tag{9}
\]
Either \(B=0\) identically or the second factor is identically zero. In the latter case \(P_a(A,t)\) cannot vanish identically. Otherwise \(P_t(A,t)\) vanishes too, and \((b,t)\mapsto(A(b,t),t)\) has open image somewhere since \(A_b\not\equiv0\), contrary to nonconstancy. Consequently about suitable boundary points we have
\[
        A_t=F(A,t),\qquad F=0\quad\text{or}\quad F=-2P_t/P_a
\]
with \(F\) analytic. Center \(t=0\) at the chosen transverse point. The solution of this scalar analytic ordinary differential equation with value \(\xi\) at zero has the form \(D(\xi,t)\), holomorphic jointly near the chosen data, by ordinary analytic existence with parameter (or integral contraction on a disk). In particular
\[
                    A(b,t)=D(\xi(b),t),\qquad \xi(b)=A(b,0).
\]
This reduction is available before the higher-order test below.

Put \(J=v_a-P(a,t)u_a\) in the original variables. It vanishes at the root and so does \(J_a\), since \(Eh=P_a E q\). Unless (3) holds, there exists a least \(m\ge2\) such that \(\partial_a^m J\) restricted to the root is not identically zero, by Taylor expansion at the roots. Choose the center above so this derivative is nonzero at the limiting root there, together with \(P_a(A,t)\ne0\) when required, by the product boundary argument. Differentiate the identity \(\partial_a^{m-1}J(A(b,0),b,0)=0\). It gives
\[
      \xi_b=-\frac{\partial_a^{m-1} J_b}{\partial_a^m J}
                         \Big|_{a=A(b,0),\ t=0}.                     \tag{10}
\]
The partial derivative in the numerator keeps \(a,t\) fixed, so by (1)
\[
 J_b= V(v-Pu)+W(v_{tt}-P u_{tt}) .
\]
With \(Y=I Q\) in moving variables the last two transverse second derivatives are given by the entries of
\[
           I Q_{tt}-2 B Q_t+B^2 Q_l-B_t Q .
\]
Thus (10) is a holomorphic scalar function of \(b,\xi\) and a **fixed finite list of Taylor coefficients of \(Q\) at \((l,t)=(0,0)\)**. In particular the derivative order in (10) costs no radius loss in Section 1, since extraction is at the center in both spatial variables. The known analytic functions \(D,D_t,D_{tt}\) supply \(A,B,B_t\) and \(L=D_\xi(\xi,t)\xi_b\). Evolve \((\xi,Q)\) by (10) and (6), substituting (10) in \(L\). All terms satisfy (5) by (4) and boundedness of the fixed evaluations, after restricting to a ball with nonzero denominator. This proves extension. The only remaining alternative is (3).

### 4. Exclusion of the ambient identity for the physical plane

In the cylindrical application the equation before weighting is
\[
        U_{rr}+r^{-1}U_r+U_{zz}+r^{-2}U_{tt}+k^2 U=0 .
\]
Multiplication by \(\sqrt r\) gives (1) with
\(V=-(k^2+(a+b)^{-2})/4,\ W=-(a+b)^{-2}\).
At a common zero the quotient is unchanged by this weight. If (3) holds, then
\[
                      \det(Y_a,Y_{ab})=0                             \tag{11}
\]
on an open set, since \(P\) is independent of \(b\). This determinant identity persists under common constant changes of basis, so we may undo any such change. Continue it back to the physical end on the incoming path in cylindrical coordinates. Changes of local square root by sign do not change it. On the connected real end off the axis, real analytic identity gives (11) everywhere in the corresponding cylindrical convention. If a choice of signs for the radial coordinate is changed on returning, the positive-radius chart interchanges the two coordinates up to signs and shifts azimuth by \(\pi\), so it suffices to check both orders.

Absorb any constant unit incident phase from a translation by a constant diagonal change. For a fixed real azimuth let \(d_r\) be the component of \(d\) along that radial direction and \(d_z\) its axial component. Choose the azimuth so \(d_r^2+d_z^2>0\). Write \(p=e^{ik(d_r r+d_z z)}\),
\[
               c_a=ik(d_r-i d_z)/2,\qquad c_b=ik(d_r+i d_z)/2.
\]
At \(z=0,\ r\to+\infty\), in the indicated order,
\[
 \begin{split}
      Y_a&=\sqrt r\,(c_a p,-c_a p^{-1})^t+O(r^{-1/2}),\\
      Y_{ab}&=\sqrt r\,(c_a c_b p,c_a c_b p^{-1})^t+O(r^{-1/2}).
 \end{split}
\]
Indeed the scattered field and its fixed Cartesian derivatives through order two are \(O(1/r)\) there, by the exterior Green representation on a fixed enclosing sphere and differentiation of the outgoing kernel. The same holds for its conjugate with incoming kernel. Hence the determinant is \(2r c_a^2 c_b+O(1)\), impossible. Interchanging indices yields the other contradiction.

Finally, for constant prescription the scalar \(v-Pu\) has both zero trace and zero first differential on the graph by (2) and tangential differentiation. At a noncharacteristic graph point all Taylor coefficients vanish by the equation in graph coordinates, solving successively for the second and higher normal derivatives. Analytic continuation to the end contradicts independence of the opposite planes modulo \(O(1/|x|)\) errors (take sequences of points going to infinity with two different values of the squared incident phase). Noncharacteristicity somewhere follows for a regular graph continued from a regular real zero sheet: the conormal at a real regular point is a nonzero complex multiple of a real normal, so its bilinear square is nonzero. The vanishing of that square on a whole open part would propagate along the regular complex hypersurface, since local defining differentials differ by nonzero factors. This completes the proof.

