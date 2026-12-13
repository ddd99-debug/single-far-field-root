# Oblique common zeros and the signed real-source contact for original CB pairs

## Statement

Let \(D\) be any original CB obstacle in \(\mathbb R^3\), let \(p(z)=\exp(ikd\cdot z)\) be its one prescribed unit plane, and let \(q=\partial_\nu U_D\) be its actual material-outward conormal on the entire wall \(\Gamma\). Use the outgoing convention \(U_D=p-S^+_\Gamma q\), with kernel \(e^{ikr}/(4\pi r)\). Write \(z=x+iv\), \(R=(|x|^2+|v|^2)^{1/2}\), \(L=z\cdot z\), and \(Q_y=(z-y)\cdot(z-y)\), using the complex bilinear dot product. If \(Q_y\ne0\) on the source, a continuous square-root family \(r_y^2=Q_y\) on \(\Gamma\) is called a lift. For any lift define the two fields
\[
 U^+(z)=p(z)-\frac1{4\pi}\int_\Gamma q(y)\frac{e^{ikr_y}}{r_y}\,dS,\qquad
 U^-(z)=p(z)^{-1}-\frac1{4\pi}\int_\Gamma \overline{q(y)}\frac{e^{-ikr_y}}{r_y}\,dS.
\]
They agree near the real fluid with the physical and reflected analytic germs on the positive lift. At any simultaneous zero on any lift with sufficiently large \(R\), constants depending on the fixed obstacle, origin, \(k,d,q\) give
\[
 |L|^{1/2}+|d\cdot v|\ \le C\,R/\log(2+R).                                      \tag{1}
\]
In particular the simultaneous zero targets with \(v=t e\), \(|d\cdot e|\ge c>0\), \(e\) any real unit vector, lie in a bounded set. The bound is uniform in those \(e\) and in the transverse base. Characteristic contacts are excluded only when evaluating a lift before taking limits.

Suppose now \(A,B\) have equal complete original far fields. Let \(h_D(n)=\sup_{\bar D}n\cdot x\), assume \(h_B(n)>h_A(n)\) for a real unit \(n\), and let \(e\perp n\) be any unit vector with \(d\cdot e\ne0\). Write \(\pi_e\) for orthogonal projection to \(e^\perp\). Choose \(h_A(n)<h<h_B(n)\). For **every** regular value \(b_0\in\pi_e B\) of \(\pi_e|_{\partial B}\) with \(b_0\cdot n>h\) for which the top point in direction \(e\) has nonzero physical \(q_B\), there is a contact at
\[
 b_*=b_0+Tn,\quad T>0,\qquad z_*=b_*+(s+it)e,\quad s,t\in\mathbb R,\ t\ne0.
\]
Such starting bases fill a nonempty open subset of the cap. The real characteristic circle
\[
 C_*=\{y:y\cdot e=s,\ |\pi_e y-b_*|=|t|\}
\]
meets \(\Gamma_A\), and its tangent line belongs to \(T_y\Gamma_A\) at each intersection. There is one limiting square-root family \(r_*(y)\) continuous locally on \(\Gamma_A\setminus C_*\) with \(r_*^2=Q_y(z_*)\), for which **both** equalities hold:
\[
 4\pi e^{ikd\cdot z_*}=\int_{\Gamma_A}q_A(y)\frac{e^{ikr_*(y)}}{r_*(y)}\,dS,\qquad
 4\pi e^{-ikd\cdot z_*}=\int_{\Gamma_A}\bar q_A(y)\frac{e^{-ikr_*(y)}}{r_*(y)}\,dS .       \tag{2}
\]
The integrals use surface measure, converge absolutely, and ignore the measure-zero contact circle. The statement covers crossing pairs and bounded hidden common fluid. It does not assume fields agree there. Every strictly nested pair has the stated support gaps in the outward order. For pairs without a support gap in a particular direction the contact assertion makes no inference in that direction.

## Proof

### The far-target product estimate

For any fixed compact smooth wall there are constants with
\[
   \int_\Gamma |Q_y|^{-1/2}\,dS_y\le C R^{-1/2}                                   \tag{3}
\]
for all large \(R\). For a sequence tending to infinity take a limiting normalized \(z/R=u+iw\). If its bilinear square is nonzero, \(Q_y\) has magnitude comparable to \(R^2\) uniformly. Otherwise \(u,w\) are nonzero orthogonal real vectors of equal lengths. On every real two-dimensional tangent plane to the source, at least one of \(u,w\) defines a nonzero linear functional. In finitely many fixed surface rectangles covering the wall, choose a source coordinate in which either \(\Re(Q_y/R)\) or \(\Im(Q_y/R)\) has derivative of fixed sign bounded away from zero, uniformly sufficiently far along this subsequence. The derivatives converge to those of the linear functions \(-2u\cdot y,-2w\cdot y\). They are also bounded above. For the chosen real component \(a\), change variable in that coordinate and use \(|Q_y/R|^{-1/2}\le |a|^{-1/2}\) and bounded integrals of the latter over real intervals of bounded length at arbitrary positions. This proves (3) by subsequence contradiction, including near characteristic targets.

For all \(y\), \(|Q_y-L|\le C_0 R\) for \(R\ge1\), increasing \(C_0>0\) if needed. Suppose first \(|L|>2C_0R\). In the disc \(|w-L|\le C_0R\), a chosen analytic square root has size comparable to \(\sqrt{|L|}\) and derivative bounded by \(C/\sqrt{|L|}\). Connectedness of the full wall makes any lift equal to this choice everywhere or to its negative everywhere. Thus the oscillation of \(\Im r_y\) over \(\Gamma\) is at most \(C R/\sqrt{|L|}\). At a common zero multiply the two bounds of the integrals in the definition. The product of the moduli of the two prescribed incident terms is exactly one. It follows that
\[
                  1\le C |L|^{-1}\exp(CR/\sqrt{|L|}).                              \tag{4}
\]
Since \(|L|>2C_0R\), \(\log(|L|/C)\ge c_0\log(2+R)\) for all sufficiently large \(R\). Taking logs proves the bound for \(\sqrt{|L|}\) in (1). In the other case it is at most \(\sqrt{2C_0R}\), which obeys the same conclusion. Equation (3), applied to the incident term of larger modulus in the two equalities, then gives
\[
  e^{k|d\cdot v|}\le C R^{-1/2}\exp\!\left(k\sqrt{|L|+C_0 R}\right).
\]
This proves (1). If \(R\) tends to infinity along such zeros, \(L/R^2\to0\), so \(|x|/R\) and \(|v|/R\) both tend to \(1/\sqrt2\). This contradicts the remaining bound in (1) when \(|d\cdot v|\ge c|v|\). It also excludes large real targets. No frequency variation is used.

### A cap in the unbounded common exterior

Fix \(e,n,h\) as stated. On every line \(b+\mathbb R e\) with \(b\cdot n>h\), material \(A\) is absent. For \(b\in\pi_e B\) a regular value of the compact wall projection, its top boundary point is transverse to \(e\), and its upward ray goes to infinity outside both materials. The top sheet is a smooth local graph: regular fibres are finite, the projection is locally invertible at their points, and compactness excludes additional sheets near that fibre. The upper side is in the unbounded common exterior. This cap in \(\pi_e B\) has nonempty interior by \(h_B(n)>h\) and openness of \(B\). Sard's theorem and compactness of the set of critical values give a nonempty open set of regular values there. On an open top graph the conormal cannot vanish identically; zero Cauchy data would force the physical exterior total field to vanish, contradicting its incident wave and radiation condition. Hence the eligible starting set is open and nonempty.

Rellich and unique continuation give equality on the upper side of the top graph. The true \(U_A\) is analytic through it, and its trace on the graph vanishes. At an eligible base \(b_0\), \(\partial_e U_A=(e\cdot\nu_B)q_B\ne0\). The graph is real analytic there by the real implicit function theorem for a suitable real component of \(U_A\). On the complex plane \(z=b_0+\zeta n+\lambda e\) its real restriction to \(b=b_0+\zeta n\) thus supplies a common holomorphic curve germ for the actual outgoing and reflected fields. Its \(\zeta\)-projection is nonconstant.

### A contact on every indicated ray

Take the open component where every \(Q_y\) on \(\Gamma_A\) is nonzero, through the starting target, in this complex two-plane. The continuation of the positive roots is on a one- or two-sheeted cover. Local lifts follow by the square-root series uniformly on the compact source, and at one target two lifts differ only by a common sign on the connected wall. The two integrals are holomorphic on this cover. The irreducible component \(Z\) of their simultaneous zero set through the indicated germ is a closed analytic curve there, since one field has nonzero \(\lambda\)-derivative at the starting point. Projection to \(\zeta\) is open on \(Z\) by normalization and the open mapping theorem. No branch can be locally constant for this projection on an irreducible nonvertical curve. By (1) the interval issuing from zero along the positive real ray in that projection has a finite right endpoint \(T>0\), and all \(\lambda\)'s over its real points are bounded. Take a sequence \(\zeta_j\uparrow T\), with corresponding lifts in \(Z\), and extract a convergent subsequence of \(\lambda_j\). In the absence of a real-source zero at the limiting target an evenly covered neighborhood and closedness give a point of \(Z\) over \(T\); openness would extend the interval. Thus at least one \(Q_y(z_*)=0\).

The real and imaginary parts yield \(C_*\) as in the statement; \(t\ne0\) since \(b_*\cdot n>h_A(n)\). A transverse intersection between \(C_*\) and the source would give rank two for \(d_y(\Re Q_y,\Im Q_y)\) restricted to the wall and hence a real-source zero for every nearby complex target by the real implicit function theorem. The preceding targets are source-free. Thus every intersection is tangent.

It remains to retain the signs and phases at this limit. On each sufficiently small connected precompact rectangle in \(\Gamma_A\setminus C_*\), a fixed nonvanishing local root at \(z_*\) extends to nearby targets. Relative to that choice each preceding lift has a constant sign there. A countable cover of such rectangles and diagonal extraction give simultaneous locally uniform convergence to a continuous root on their union, with consistent values on intersections. At every source zero at \(z_*\), the ambient real differentials of \(\Re Q_y,\Im Q_y\) are independent: the two vectors \(x_*-y,v_*\) are perpendicular and have the same nonzero length. As in (3) one real source-coordinate derivative of one component is bounded away from zero on each of finitely many small rectangles near the contact set. Away from it use ordinary uniform bounds. Fix \(1<p_0<2\). Changing a coordinate and integrating \(|a|^{-p_0/2}\) yields a uniform \(L^{p_0}(\Gamma_A)\) bound for \(|Q_y|^{-1/2}\) at nearby targets. The exponential factors are uniformly bounded there. A circle has zero two-dimensional surface measure on a smooth wall. Uniform integrability and the pointwise limit off that circle now give convergence of **both** complex source integrals on the very same subsequence, proving (2). No regularity of \(q_A\) across a complexified source was assumed.
