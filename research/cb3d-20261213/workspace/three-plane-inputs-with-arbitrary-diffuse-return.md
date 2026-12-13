# Three incident planes with an arbitrary diffuse correction cannot disappear on a complete wall

## Statement

For any three distinct real directions \(d_1,d_2,d_3\in S^2\), any three nonzero complex coefficients \(a_j\), any \(k>0\), and any \(h\in L^1(S^2)\), the entire field
\[
 W(x)=P(x)+H_h(x),\qquad P(x)=\sum_{j=1}^3a_j e^{ikd_j\cdot x},
 \quad H_h(x)=\int_{S^2}e^{ik\omega\cdot x}h(\omega)\,d\sigma(\omega)
\]
cannot vanish on the full boundary of a bounded nonempty open material in three dimensions. Thus on any smooth original CB obstacle, a linear combination of exactly three distinct single-plane far-field columns with all coefficients nonzero cannot be the scattered far field of an \(L^1\) Herglotz incidence. This includes an adjustable mixture of any two other planes and an arbitrary diffuse correction when compared with one specified plane. The geometric conclusion only needs an open interval of parallel lines in each of an open set of transverse locations meeting a wall at real zeros, as used in the proof.

More generally suppose a finite atomic spectrum on \(kS^2\), off an \(L^1\) correction, lies in one affine plane, contains at least three directions of nonzero weight, and vanishes on such a full wall after correction. Choose a unit vector \(v\) normal to its direction plane, let \(c=v\cdot d_j\), \(E=v^\perp\), and put \(T(z)=\sum a_j e^{ik(d_j-cv)\cdot z}\) on \(E_\mathbb C\cong\mathbb C^2\). Then \(T,T^\#\), with \(T^\#(z)=\overline{T(\bar z)}\), have a common complex analytic curve. This condition concerns the bare atomic part and holds without an algebraicity assumption on the material or regularity beyond integrability on the diffuse density.

## Proof

Choose any supporting atom direction \(e=d_1\), and \(l\in E\) a real unit vector perpendicular to \(e\). The three directions \(l,v,e\) form a basis; \(e\) is not parallel to \(v\), since a tangent affine plane to the unit sphere cannot contain three distinct sphere points. Use fibers
\[
                   z=b l+t v+\lambda e,\qquad b,t\in\mathbb R,\quad\lambda\in\mathbb C.
\]
For fixed real \(b\), the atomic sum and its reflected entire function on this fiber are \(e^{ikct}P_b(\lambda)\) and \(e^{-ikct}P_b^\#(\lambda)\), where \(P_b(\lambda)=P(bl+\lambda e)\). The factor \(e^{ikct}\) has modulus one. At simultaneous zeros of \(W,W^\#\) there is a fixed bound \(|\operatorname{Im}\lambda|<M\) uniform over \(b,t,\operatorname{Re}\lambda\). For imaginary part tending to minus infinity, divide \(W\) by the modulus of the extremal plane \(e^{ik e\cdot z}\). Every other atom has \(d_j\cdot e<1\), and the absolute value bound for the diffuse part divided by the same exponential tends to zero by dominated convergence. For plus infinity use \(W^\#\). The same dominance makes \(P_b\) nonidentically zero on every such fiber.

Take an open ball contained in the material. In the above basis every \(b\) in an open subinterval of its \(l\)-coordinate projection has an interval of \(t\) for which the corresponding real \(e\)-lines enter this ball. Fix such a \(b\). Choose a real \(s_*\) whose vertical segment \(s_*+i[-M,M]\) has no zeros of \(P_b\). This is possible since its complex zeros are discrete and countable. It has a positive lower bound on that segment. By simultaneous almost periodicity of the finite phases \(e^{ik(d_j\cdot e)s}\), there are arbitrarily large positive and negative real cuts \(s_\pm\) with the same positive lower bound up to a factor of two on their vertical segments. Indeed unbounded positive integer shifts return all phases arbitrarily close to one on the compact torus; their negatives return as well. On these segments and for every real \(t\), the diffuse field is uniformly small if the absolute values of the cuts are sufficiently large. The real part \(bl+tv+s_\pm e\) has length at least \(|s_\pm||\Pi_E e|\), since \(l\perp\Pi_E e\). For bounded imaginary displacement, an \(L^1\) sphere density gives decay uniformly as the real spatial norm tends to infinity, by approximation by smooth densities and real stationary phase; apply this uniformly to the compact family obtained by the bounded exponential weight. Choose the cuts outside the \(e\)-coordinate extent of the whole enclosed material. The boundary of the fixed longitudinal rectangle with horizontal coordinates \(s_-,s_+\) and imaginary heights \(\pm M\) has no common zeros of \(W,W^\#\) for any real \(t\).

For this \(b\) the set of real \(t\) with a common longitudinal root in the rectangle is closed and locally real analytic. To check the local assertion isolate each common root of the fiber in a small disk. There are only finitely many, and compactness excludes new common roots elsewhere near this base parameter. Prepare the nonidentically zero \(W\) near each such root into a monic polynomial and divide the other function \(W^\#\) by it. Their resultant vanishes exactly for the parameters with a common root near that disk. A finite union of the resulting analytic zero sets is locally analytic; a neighborhood of an empty fiber stays empty. Real and imaginary parts of the resultant may equivalently be combined by the sum of squared moduli on the real parameter. The projection contains the open interval of \(t\)'s where the real lines meet the material, since they must leave it through its complete boundary. The real identity principle therefore gives the whole real \(t\)-axis.

Let \(t\to+\infty\). Extract a convergent subsequence of the common longitudinal roots in the compact closed rectangle. Both diffuse fields tend uniformly to zero there (the real spatial norm tends uniformly to infinity), and the two atomic sums differ from their fixed fiber polynomials by unit factors only. Hence \(P_b\) and \(P_b^\#\) have a common root \(\lambda_b\). Removing the nonvanishing longitudinal exponential \(e^{ik c(v\cdot e)\lambda_b}\) and its reciprocal, this yields a point \(bl+\lambda_b\Pi_E e\) in the common complex zero set of \(T,T^\#\) in \(E_\mathbb C\). Its real \(l\)-coordinate is the arbitrarily chosen \(b\) in an open interval, so these points are uncountable. A zero-dimensional complex analytic set in the second-countable space \(\mathbb C^2\) is discrete and countable. There must be a positive-dimensional common germ, hence a complex analytic curve.

For exactly three atoms, their directions cannot be collinear by strict convexity of the unit sphere. Their two differences span \(E\), and the holomorphic map
\[
 z\ \longmapsto\ (X,Y)=
 \big(e^{ik(d_2-d_1)\cdot z},e^{ik(d_3-d_1)\cdot z}\big)
\]
is locally biholomorphic on \(E_\mathbb C\). The simultaneous zero equations reduce to
\[
        a_1+a_2X+a_3Y=0,\qquad
        \bar a_1 X Y+\bar a_2 Y+\bar a_3 X=0 .
\]
The second polynomial restricted to \(Y=-(a_1+a_2X)/a_3\) has nonzero quadratic coefficient \(-\bar a_1a_2/a_3\). The two polynomials therefore have only finitely many simultaneous roots, and their preimage has no analytic curve. This contradicts the previous result. Lastly, an incident entire field with vanishing scattered full far field has zero scattered wave by Rellich, and its own complete Dirichlet boundary condition forces precisely the prohibited wall vanishing.
