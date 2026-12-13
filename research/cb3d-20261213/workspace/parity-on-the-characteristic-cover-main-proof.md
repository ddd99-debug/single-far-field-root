# At most one nodal projective rival at any prescribed plane

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use the hyperbolic reference \(A\) and comparison class of the coincident contact theorem (A) proved in the appendix. Explicitly \(A\) is a bounded nonvanishing component of a real homogeneous hyperbolic equation \(P(X,T)\) of degree \(r\ge3\) in the affine chart \(T=1\), with hyperbolicity direction a lifted interior point. The complex projective surface is smooth. Its top plane curve is smooth and transverse to the isotropic conic, and
\[
          C=\{P=R=0\},\qquad M=P_X,\quad R=M\cdot M
\]
is a smooth complete intersection. A competitor is likewise an original bounded hyperbolic component. Its irreducible real wall factor \(Q\), of degree \(s\), has at worst isolated ordinary double points on its complex projective surface. Require either smoothness and transversality to the isotropic conic of its top plane curve, or \(s(s-1)<r(r-1)^2\).

At any one prescribed \(k,d\) there is **at most one** such competitor different from \(A\) with the same complete complex far field. Thus the total number including \(A\) is at most two in this class, with no dependence on wavelength or size. Any such different competitor has every Euclidean symmetry of \(A\) whose linear part fixes \(d\). This does not exclude a lone competitor of the residual degree \(4r-4\) in (A) or settle unrestricted CB.

## Proof

### 1. Putting the three traces on one cover

Suppose there are two different competitors, each different from \(A\). By the appendix their normalized real equations have the form
\[
    Q_j=R^2-4P D+P R L_j+P^2 J_j,\quad
    D=M^tP_{XX}M,\quad
    \deg L_j=r-2,\quad \deg J_j=2r-4,\qquad j=1,2 .                  \tag{1}
\]
The data-determined intersection of the closed limiting balls is nonempty and strictly inside **all three** bodies by the proof in the appendix. Thus we may take centers in a common open set. Use one general center and the same forbidden direction of the reference for both comparisons, avoiding the union of the two exceptional sets in that proof. The reference trace is selected by the same planar path in each comparison. The contacts are at the same general affine point of \(C\) on the same null ruling. Opposite determinations of the field there are impossible by the entire-function argument in the appendix. This is needed since it is one holomorphic solution that will supply all three zero identities.

Use the coordinates of Proposition 390 of the appendix, with a convenient change of transverse vector described below. The chosen determination on a square-root cover \(a=t^2\) is holomorphic in \((t,b,s')\) near the contact, including the curve parameter \(s'\). It has a zero graph from each wall. These are identities of holomorphic germs by continuation of the open traces. We work with germs at general \(s'\), occasionally shrinking or moving along this small open part of the curve to avoid zeros of nonidentically vanishing coefficients. The conormal \(M\) is null and nonzero, \(D\ne0\), and the tangent to \(C\) is orthogonal to \(M\) and independent of \(M\).

### 2. Coordinates defined over the reals

It is important to distinguish real rational functions on \(C\) (defined over \(\mathbb R\)) from their generally nonreal values at a point. We make both the wall coefficients and a coefficient of the wave equation real rational. Work affinely. Choose a constant **real** vector \(p\) with \(M\cdot p\ne0\) locally and set \(m=M/(2M\cdot p)\). Parametrize \(C\) by a real linear coordinate \(s'\) that is locally unramified, writing \(Z_0(s')\) for the position. Derivatives of real rational functions in this coordinate are again real rational by implicit differentiation. Use
\[
                    Z=Z_0(s')+b m(s')+a p .
\]
These are regular holomorphic coordinates since \(Z_0'\) and \(m\) span \(m^\perp\). The locus \(a=0\) is the very same ruled surface as in Proposition 390. Its two local defining coordinates differ by a nonzero holomorphic unit. Thus the two square-root charts are related by a local holomorphic coordinate change with a choice of square root of that unit. Take the same choice for all three traces. Their tangent slope ratios in \(b/t\) are unchanged: \(b\) changes by a nonzero scaling on the ruling (and an \(O(a)\) error), while \(t\) changes by a common unit. The trace germs are graphs in the new coordinates by the inverse function theorem.

Write \(Z_0'+b m'=\kappa m+E\), with \(E\) perpendicular to \(p,m\), and \(\lambda=E\cdot E\ne0\) near the contact. The complex bilinear metric in coordinates \(a,b,s'\) has matrix
\[
 \begin{pmatrix}p^2&1/2&\kappa/2\\ 1/2&0&0\\ \kappa/2&0&\lambda\end{pmatrix}.
\]
Indeed \(m\cdot m'=0\) and \(p\cdot m'=0\). Its volume factor is proportional to \(\sqrt{\lambda}\), and its inverse has first row \((0,2,0)\). All coefficients are independent of \(a\). Thus conjugating the total by multiplication by \(\lambda^{1/4}\) cancels the first-order \(\partial_a\) term as in Proposition 390. The resulting germ \(Y\) on the cover has equation
\[
             4Y_{tb}=2t\,{\cal D}(b,s',\partial_b,\partial_{s'})Y,    \tag{2}
\]
of order at most two on the right apart from the factor \(2t\), with the coefficient \(g(s')\) of \(\partial_b^2\) at \(b=0\) real rational on \(C\). In fact it is minus the \(bb\) entry of the inverse metric there. The fourth root does not affect the principal part.

### 3. The first odd term is forced to vanish

Write \(l\) for the first total degree in \((t,b)\) of \(Y\), with coefficients holomorphic in \(s'\). It is positive and finite by the vanishing traces and nonzero incident end. As in the appendix, the leading homogeneous polynomial is
\[
                 Y_l=A(b^l-\alpha^l t^l),\qquad A\ne0 ,
\]
where \(b=\alpha t+O(t^2)\) is the reference root and \(\alpha\ne0\). Its squared slope \(\alpha^2=-2P_a/P_{bb}\) is real rational. The two rival slopes must each be \(i\alpha\) or \(-i\alpha\), and \(4\mid l\) by (A) and its proof. The slopes cannot agree with each other: after putting \(b=t w\) and dividing by \(t^l\), each root in \(w\) is simple at zero. A shared branch would identify the two irreducible surfaces, hence the two bodies by their common interior point and the component property. Label the rivals by the signs \(+,-\), and use \(u=1,i,-i\) for the three slopes relative to \(\alpha\). Write the respective roots as
\[
                      b=u\alpha t+\delta_u t^2+O(t^3).
\]
All three \(\delta_u\) are real rational functions on \(C\): for the appropriate equation \(S=P,Q_+,Q_-\) the cubic coefficient after substitution gives
\[
        \delta_u=-\frac{S_{ab}+(S_{bbb}/6)u^2\alpha^2}{S_{bb}} .
\]
All derivatives here are at \(a=b=0\) and \(u^2\) is real.

Equation (2) at degree \(l-1\) gives
\[
                Y_{l+1}=B b^{l+1}+C_1 t^{l+1}
                                  +\frac{l g A}{4}t^2 b^{l-1}.
\]
Indeed the only contributing term on the right is \(2t g\,\partial_b^2Y_l\). The three vanishing traces give, after division by \(lA(u\alpha)^{l-1}\),
\[
            \delta_u+g/4 + b_1 u^2+c_1 u=0,\quad
            b_1=\frac{B\alpha^2}{lA},\quad
            c_1=\frac{C_1}{lA\alpha^{l-1}} .
\]
Averaging the two rival equations then using the reference equation shows \(b_1,c_1\) are real rational functions on \(C\), even though the separate wave coefficients need not be. Subtracting the two rival equations gives \(\delta_i-\delta_{-i}=-2i c_1\). The smooth complete intersection is irreducible and conjugation invariant by the appendix. An identity of rational functions on an open complex germ holds on that curve. Applying the real structure, which fixes each of the rational functions just identified and sends \(i\) to \(-i\), yields
\[
                   c_1=0,\qquad \delta_i=\delta_{-i}.               \tag{3}
\]
This argument would not follow from comparison at a single complex point.

### 4. Parity forbids two different branches

Write \(f_+(t),f_-(t)\) for the two rival roots, with the curve variable suppressed. On the graph \(b=f_+(t)\), the orders of \(P,R\) are exactly two and one: the squared slope is \(-\alpha^2\) and \(R_b\) is a nonzero multiple of \(D\). Also \(Q_{-,b}\) has order one there, since \(Q_{-,bb}\ne0\). Equation (3) implies
\[
                  f_+(t)-f_-(-t)=O(t^3).
\]
Hence \(Q_-(t^2,f_+(t),s')\) has order at least four by Taylor expansion from \(f_-(-t)\). In (1) this forces \((L_--L_+)|_C=0\), since otherwise the \(P R\) term has exact order three. The degree \(r-2\) is below both generator degrees of the homogeneous ideal \((P,R)\) of the smooth complete intersection. Thus \(L_-=L_+\) as polynomials.

If \(J_--J_+\) is nonzero, its degree \(2r-4\) is below \(\deg R\). If it vanishes identically on \(C\), it equals \(P H_0\) for a nonzero form of degree \(r-4\) which cannot vanish identically on \(C\). So the order of \(Q_-(t^2,f_+(t),s')\) is exactly four or six. Regard orders over the meromorphic germs of \(s'\). Taylor expansion again, with first derivative at \(f_-(-t)\) of order one and graph difference of order at least three, gives
\[
                    \operatorname{ord}_t(f_+(t)-f_-(-t))
                                  \in\{3,5\}.                        \tag{4}
\]

But \(Y(t,f_+(t),s')=Y(-t,f_-(-t),s')=0\). At \(b=f_-(-t)\) the derivative \(Y_b(t,b,s')\) has order \(l-1\) by its leading homogeneous term. Thus \(Y(t,f_-(-t),s')\) has order \(l-1\) plus the order in (4), an **even** integer. Higher Taylor terms in the difference have strictly higher order by homogeneity of the initial polynomial and (4). On the other hand this same value is obtained by substituting \(b=f_-(-t)\) into \(Y(t,b,s')-Y(-t,b,s')\). If nonzero, the first odd power of \(t\) in \(Y(t,b,s')\) has coefficient independent of \(b\) by (2), since differentiation in \(b\) of that coefficient uses only the coefficient two indices earlier. The order after substitution is therefore **odd**. Identical vanishing of the odd part is likewise impossible by the finite even order just found. This contradiction proves \(J_-=J_+\). The two equations then coincide, impossible for distinct bodies in view of the common open intersection.

Finally an affine Euclidean symmetry of \(A\) whose linear part fixes \(d\) takes a matching body to another matching body by covariance of the plane experiment, with the incident constant phase corrected. It preserves all the polynomial hypotheses for rivals, including the null conic at infinity. The just proved bound forces invariance of the sole different rival when one exists.

## Appendix. Coincident characteristic contacts and their full supporting proofs

