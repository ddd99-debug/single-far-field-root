# Marked joint paths and the primitive of the potential

This note uses the exact local hypotheses (1)–(4) of the frozen R2440, including the two-entry field, the ordinary marks, the compatibility of the reference profiles and naturality. In the last part only, use the physical smooth natural core of R2443. Write
\[
 V(s)=-\tfrac14(k^2+s^{-2}),\qquad H(s)=\tfrac14(s^{-1}-k^2s),\qquad H'=V .
\]
On a finite connected marked diagram, pull all parameters back by the designated analytic correspondences. Impose a repeated vertex only when the return is identical with the same mark on the interval. On a dense open set every vertex has an invertible velocity matrix \(T_i\) from the root, and the row system has the two free velocities of that root. Write \(a_i,b_i\) for its two rows, giving the trial differentials of \(x_i,d_i\), respectively. Then for every directed closed walk
\[
              \sum_{e:i\to j} H(x_i+x_j)(a_i-a_j)=0 .                 \tag{1}
\]
This is an identity of rows, including the transverse direction. Furthermore, in the physical setting of R2443 the rows \(a_i,a_j\) for neighboring vertices are independent on a dense open set. In particular there is no complete bipartite diagram of the above type with three distinct first coordinates and six distinct opposite coordinates on an interval.

## Two derivatives of the edge equations

Use (6)–(8) and the rank argument of R2440. Briefly, one eliminates the values of the moving profiles by the ordinary zero equations. The edge equations have rows
\[
 \epsilon_i M_i T_i+\epsilon_j M_j T_j=0,\qquad
 M_i=[C_i,-p_i],\quad C_i=P_{ie}-Q_i,\quad p_i=W_{i,b}.
\]
Here and below edge indices are suppressed within each equation. On a dense open set the two columns at each incidence are independent and \(\det(p_i,p_{i,2})\ne0\), with \(p_{i,2}=W_{i,bb}\). This uses the exclusion of singular rows in R2440. The matrices \(T_i\) are obtained along a spanning tree by inversion and multiplication, with root matrix the identity. Extra edges have the same rows by the identity-return argument. Every identity of the allowed analytic expressions along an open subinterval has zero differential in both resulting directions. Indeed otherwise the actual nonzero velocity would span the sole remaining kernel at some point, forcing analytic extension of the profiles by the local Volterra contraction in R2440. This applies repeatedly. The expressions allow finitely many differentiated analytic kernels and current values, and no unknown derivatives of the free profiles are needed. In particular it applies to \(T_i\) and their differentiated identities.

Use \(D_1,D_2\) for taking these two rows of differentiation **on expressions**, without assuming the existence of a two-parameter family. Put \(L_i=D_1 T_i[:,2]-D_2 T_i[:,1]\) (columns numbered 1 and 2). In the skew difference of the differentiated edge identities the derivative of \(M_i\) contributes
\[
 (D_1 M_i)T_i[:,2]-(D_2 M_i)T_i[:,1]=I_i p_i\det T_i ,
 \qquad I_i=H(x_i+x_j)-H(x_i+d_i).
\]
Indeed \(D C_i\) has first-slot term proportional to \(a_i\) and second-slot term \(-I_i p_i b_i\), while \(D p_i=p_{i,2} b_i\). The first-slot term and the \(p_{i,2}\) term drop out. The first-slot expression need only be identified at the solution. All differentiations themselves are of allowed rows. Thus
\[
 T_i^{-1}L_i-I_i J a_i=T_j^{-1}L_j-I_j J a_j,\qquad
 J(u,v)=(-v,u)^t,
\]
using \(M_i^{-1}p_i=-e_2\). Summing around a walk cancels the \(L\) terms and the mark contributions, proving (1).

## An aligned edge

Assume for contradiction that adjacent \(a_i,a_j\) are proportional on an interval. Use vertex \(i\) as root and write \(x=x_i,d=d_i,y=x_j,c=d_j\). Thus \(D_1x=D_2d=1,\ D_2x=D_1d=0,\ D_2y=0,\ D_1y=\lambda\ne0\). The second edge column gives \(p_i\parallel p_j\). Differentiating their determinant in direction 1 gives \(D_1 c=0\) by independence of \(p_j,p_{j,2}\). Write \(\mu=D_2c\ne0\). Then
\[
 \epsilon_i C_i+\epsilon_j\lambda C_j=0,\qquad
 \epsilon_i p_i+\epsilon_j\mu p_j=0.
\]
Differentiate the second relation in direction 1, the first in direction 2. Independence of \(p_j,C_j\) gives
\[
 D_1\mu=D_2\lambda=0,\qquad I_i=\lambda I_j .
\]
All quantities here have the allowed row property. Neither \(I_j\) nor \(V(x+d),V(y+c)\) vanishes on an interval. For \(I_j=0\), differentiation in direction 2 would give \(V(y+c)=0\), which is impossible since \(D_2(y+c)=\mu\ne0\). The zero set of \(V\) is discrete. Restrict to nonzero values.

Taking \(D_2\) in the last identity gives \(V(x+d)=\lambda\mu V(y+c)\). On functions of \(x,d,y,c\) the two differentiations commute by the first two identities. They therefore commute on \(\lambda=I_i/I_j\). For \(P=V'/V\) we have
\[
 D_1\log\lambda=P(x+d)-\lambda P(y+c),\qquad
 0=P'(x+d)-\lambda\mu P'(y+c).
\]
Consequently \(K(x+d)=K(y+c)\), with \(K=P'/V\) nonconstant rational for \(k>0\) (limits \(-8\) at zero and 0 at infinity). Differentiate in both directions where \(K'(y+c)\ne0\) to get \(\lambda=\mu\). This is dense since \(D_2(y+c)\ne0\). Hence both partials of \(\lambda=\mu\) vanish, and the ordinary marks obey \(c=\mu d+\mathrm{constant}\) with constant nonzero slope along an open interval. This is forbidden by R2443 for the physical continuation. This last input uses the actual specified plane and the allowed determinations. The skew identity itself uses only local field information.

## Complete bipartite obstruction

Fix one of the two trial directions at a regular point and denote first coordinates and velocities by \(x_i,u_i\), the opposite ones by \(y_j,w_j\). The four-cycle relations give
\[
 (u_i-w_j) H(x_i+y_j)=A_i+B_j .
\]
Take the three first coordinates. Put \(H_i(y)=H(x_i+y)\), \(L_{ih}=H_i-H_h,\ M_{ih}=u_iH_i-u_hH_h-A_i+A_h\). Then \(M_{ih}(y_j)=w_jL_{ih}(y_j)\). Each pair of rational functions has denominator \((y+x_i)(y+x_h)\), with numerator degrees at most 2 and 3 respectively. Cross comparison between pairs \(12,13\) gives a polynomial of degree at most 5 vanishing at six distinct nonsingular points. Thus \(M_{ih}=w L_{ih}\) for a common rational \(w(y)\) on all pairs (subtract to obtain the third). Away from the poles of the \(H_i\) there is always a nonzero \(L_{ih}\), since \(H\) has at most two preimages of any finite value. At \(-x_i\) the pole of \(L_{ih}\) is simple, so \(w\) is regular also there and equals \(u_i\). At infinity \(L_{ih}\) tends to a nonzero constant. Hence \(w(y)=\alpha y+\beta\). The difference
\[
 (u_i-w)H_i-(u_h-w)H_h
   =\tfrac14\alpha k^2((x_i+y)^2-(x_h+y)^2)
\]
must be constant. Thus \(\alpha=0\), all \(u_i=w_j=\beta\), and this holds for both trial directions. Adjacent rows would coincide, a contradiction.

## Scope

The calculation requires a persistent diagram, with an ordinary mark at every vertex. Spectral multiplicity on a real shell provides no such diagram by itself. The estimate counting exits in R1860 also does not imply this density or marking, and a natural smooth core cannot be presumed.
