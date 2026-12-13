# Proposition 509. The compact Airy potential is a physical modulus energy at every complex value

## statement

Take a bounded open region \(W\) and a Helmholtz field \(U\in H^1_0(W)\) with Lipschitz compact zero extension. Examples include the true restrictions to comparison regions of Proposition 416, separately on each side, and the fields of Proposition 491. Let
\[
 H=e^{i(\alpha+i\beta)\cdot x},\qquad
 \alpha\cdot\beta=0,\quad K^2=|\alpha|^2=k^2+|\beta|^2,\qquad
 f=U/H,\quad m=|H|^2,\quad N=\int_W |U|^2 .
\]
These are mathematical tests of \(U\). Write \(J_h=\Im(\bar h\nabla h)\), \(f=f_1+if_2\), and define compact measures on the complex plane
\[
 T_{ij}=f_*(m\nabla f_i\cdot\nabla f_j\,dx),\qquad
 L_i=f_*(m\alpha\cdot\nabla f_i\,dx)
\]
using integration on \(W\). Take planar coordinates \(w=x_1'+ix_2'\), with subscripts on planar derivatives referring to these two coordinates. There are unique real compact distributions \(A,\Psi\) with
\[
     L=(\partial_2 A,-\partial_1 A),\qquad
             T+2 A I=\operatorname{cof}D^2\Psi .
\]
In this convention \(\alpha\), including its length, is already in \(L\). The potential \(\Psi\) has the following continuous representative on the **whole** complex plane:
\[
\begin{split}
 D_H(z)=2\pi\Psi(z)
   &=K^2N-\int_W m|\nabla|f-z||^2\\
   &=K^2N-\int_W
       |\nabla (|U-zH|-|z|\,|H|)|^2
       -|\beta|^2\int_W (|U-zH|-|z|\,|H|)^2\\
   &=\int_W \frac{|J_{U-zH}|^2}{|U-zH|^2}
                            -\int_W \alpha\cdot J_{U-zH} .          \tag{509.1}
\end{split}
\]
Quotients at zero are taken as zero. In particular \(D_H(0)=\int_W |J_U|^2/|U|^2\) is independent of the test and strictly positive on any nonempty true room with nontrivial \(U\). On every hole in the compact range of \(f\) the function is affine, and on the unbounded complementary component it vanishes.

## proof

The divergence of \(J_U\) is zero after extension by zero, by testing the equation with \(U\) times real smooth functions. Hence \(\int_W J_U=0\), using cutoff affine functions. The energy identity and zero trace give
\[
 \int_W m|\nabla f|^2
  =\int_W |\nabla U+(\beta-i\alpha)U|^2=2K^2N .
\]
Also \({\rm div}(m\nabla f)=-2i m\alpha\cdot\nabla f\) in \(W\). Compactness and the chain rule give \(\operatorname{div}L=0\) by integrating the directional derivative of a test composed with \(f\), subtracting its constant at zero and using \(\alpha\cdot\beta=0\). Testing the weighted equation by such a difference yields
\[
            \operatorname{div} T=(2 L_2,-2 L_1).
\]
The constant subtracted in this computation contributes zero since \(\int L_i=0\).

For a compact divergence-free vector distribution \(B\) on the plane one has \(B=(\partial_2 a,-\partial_1 a)\) with compact \(a\). Integrate its first component in the second coordinate from below the support. The other identity follows by divergence, and the integral above the support is constant in the first variable and therefore zero. This proof works distributionally by convolution in the second coordinate with the step function. Apply it first to \(L\), then to the rows of the symmetric divergence-free matrix \(T+2 A I\). If the row potentials are \(b_1,b_2\), symmetry gives \(\partial_1 b_1+\partial_2 b_2=0\), so apply it once more to get the asserted \(\Psi\). Compact support fixes all constants.

Set \(M=T_{11}-T_{22}+2i T_{12}=-4\partial_{\bar w}^2\Psi\), with \(\partial_{\bar w}=(\partial_1+i\partial_2)/2\). The energy in the first line of (509.1) is
\[
      K^2N-\int_W m|\nabla|f-z||^2
          =-\tfrac12\Re\int\frac{\bar w-\bar z}{w-z}\,dM(w).
\]
Indeed this is the real radial projection of the gradient tensor after subtracting half its trace. Every point mass of \(T\) vanishes, since the gradient of a Lipschitz function vanishes almost everywhere on each fixed level, by differentiation at density points. Thus the right side is continuous by dominated convergence. The bounded kernel \(\bar z/z\) has distributional \(\partial_{\bar z}^2\) equal to \(\pi\delta_0\), since the first derivative is \(1/z\) with no boundary contribution and the second follows by integration on circles. Convolution with \(M\) gives \(2\pi\Psi\) in the displayed formula. The assertions on complementary components follow from the two potential equations.

For the real-space formula put \(b=|U-zH|-|z|\,|H|\) in \(H^1_0(W)\). Then \(m|\nabla|f-z||^2=|\nabla b+\beta b|^2\). The cross term integrates to zero. This gives the second expression with the unchanged constant \(K^2N\).

Finally let \(h=U-zH\). Since \(m|\nabla(f-z)|^2=|\nabla h+(\beta-i\alpha)h|^2\), decomposing into real radial and angular parts gives
\[
   2K^2N=\int_W m|\nabla|f-z||^2
             +\int_W |J_h|^2/|h|^2-2\int_W\alpha\cdot J_h
             +K^2\int_W |h|^2 .
\]
Expansion and zero-trace integration by parts, using \(\alpha\cdot\nabla H=iK^2H\), show
\[
       \int_W\alpha\cdot J_h
             =K^2\left(\int_W |h|^2-N\right).
\]
This proves the last line. At zero, nontriviality of the current on a true room follows because a constant phase on an open nonzero patch would force a real quadrature of the actual total to vanish on its whole connected own exterior. That would contradict the prescribed plane with decaying correction. This uses no equality of the two fields on any hidden region.

The potential and omitted-value calculations in native 53-H2 and 53-H4–H5 give related distributions and energy identities. Formula (509.1) retains the full energy difference at attained and critical values too, with no single-valued phase assumption.

# Proposition 510. Positive circle averages of the paired potentials recover the spatial energy densities

## statement

For Proposition 509 put \(u=|U|,\ r=u e^{\beta\cdot x}\) and \(g=|J_U|^2/u^2\), zero when \(u=0\). Let \(D_\pm(R)\) be the means of \(D_H\) on the circle \(|z|=R\) for the tests \(H,\bar H\), respectively. Then for \(R>0\)
\[
\begin{split}
 S_\beta(R)&=\frac{D_+(R)+D_-(R)}2\\
 &=\int_{r>R}\left[(1-R^2/r^2)g
                 + (R^2/r^2)e^{-2\beta\cdot x}|\nabla r|^2\right],\\
 D_\pm(R)&= S_\beta(R)\mp\int_{r>R}(1-R^2/r^2)\alpha\cdot J_U .
                                                               \tag{510.1}
\end{split}
\]
Thus \(S_\beta\) is independent of the choice of real phase vector perpendicular to \(\beta\) of the requisite length. It is strictly positive for \(0<R<\max r\) and zero for \(R\ge\max r\). For **every** \(l>0\) one has
\[
\begin{split}
 l^2\int_0^\infty R^{l-1}D_\pm(R)\,dR
  =\int_W e^{l\beta\cdot x}u^l
       \left[|\nabla U|^2+\frac{l-2}{l+2}k^2u^2
                       \mp\frac{2l}{l+2}\alpha\cdot J_U\right]dx .
                                                               \tag{510.2}
\end{split}
\]
In particular for the mean \(S_\beta\) just the exponents \(l=2,4\), as functions of \(\beta\) in any real open set, determine \(u\) and \(|\nabla U|^2\) almost everywhere after zero extension, and \(u\) everywhere. They determine \(W\) as a positivity set when \(W\) is a nonzero component.

## proof

For \(w\ne0\), the circular average of \((\bar w-\bar z)/(w-z)\) is
\[
                     \frac{\bar w}{w}(1-R^2/|w|^2)_+ ,
\]
by the geometric series on either side and integration at equality. Apply this in the radial projection formula of Proposition 509. With \(m=e^{-2\beta\cdot x}\) and \(V=J_U/u^2\) on the nonzero set, the resulting expression for \(D_\pm(R)\) is
\[
 \tfrac12\int_{r>R}m(1-R^2/r^2)
               [r^2|V\mp\alpha|^2-|\nabla r|^2].
\]
On \(r>0\) we have
\[
     {\rm div}(m\nabla r)=mr(|V|^2-K^2)
\]
by the real modulus equation \(\Delta u=u(|V|^2-k^2)\). Test by \((r-R^2/r)_+\), defined to be zero at zero. Its support is compact in \(W\) for \(R>0\). This yields
\[
 \int_{r>R} m(r^2-R^2)(K^2-|V|^2)
       =\int_{r>R}m(1+R^2/r^2)|\nabla r|^2 .
\]
Substituting proves (510.1). If \(\{r>R\}\) is nonempty, the gradient of \(r\) cannot vanish almost everywhere on it, since the compact Lipschitz function \((r-R)_+\) would then be constant. This proves strict positivity.

Write \(M_l=\int m r^{l+2}\), \(T_l=\int r^l g\) and \(G_l=\int m r^l|\nabla r|^2\). Integrating the displayed test identity in \(R\) with weight \(R^{l-1}\) gives
\[
                 (l+1)G_l=K^2 M_l-T_l .
\]
All integrals are finite by Lipschitz regularity and \(0\le g\le|\nabla U|^2\). Integrating (510.1) for the mean gives
\[
 \int_0^\infty R^{l-1} S_\beta(R)\,dR
       =\frac{2T_l}{l(l+2)}+\frac{G_l}{l+2}
       =\frac{1}{l(l+1)}
                 \left[T_l+\frac{l}{l+2}K^2 M_l\right].              \tag{510.3}
\]
To express this as a spatial transform independent of \(\beta\) except in its exponential, use the distribution identity on the full space
\[
 \Delta u^{l+2}
   =(l+2)u^l\big[(l+1)|\nabla u|^2+g-k^2u^2\big].
\]
Indeed in the weak equation test the complex field with \(u^l U\) times a real smooth test and take real parts. This belongs to \(H^1_0(W)\) by the locally Lipschitz power map, and the chain rule gives the identity with no boundary measure. Hence integrating the Laplacian against \(e^{l\beta\cdot x}\) gives \(l^2|\beta|^2 M_l\). Substitute for the \(|\beta|^2 M_l\) contribution in (510.3), and use \(g+|\nabla u|^2=|\nabla U|^2\). This gives the two symmetric terms of (510.2). The other term follows from \(\int_0^r R^{l-1}(1-R^2/r^2)dR=2r^l/(l(l+2))\).

At \(l=2,4\) the symmetric expressions multiplied by \(l^2\) recover the Laplace transforms of
\[
       B_2=u^2|\nabla U|^2,\qquad
       B_4=u^4|\nabla U|^2+\tfrac13 k^2u^6 .
\]
These compact densities are unique by analytic identity successively in three coordinates and Fourier inversion. Pointwise \(b=u^2\) is the unique nonnegative solution of \(B_4=b B_2+k^2b^3/3\). Divide \(B_2\) by \(b\) where positive and use the zero gradient almost everywhere on the zero set. Continuity gives \(u\) everywhere.

The two tests are exponentials in a spatial integration formula for the original field. They do not use scattering by the body at a second incidence. The potential averages themselves have not been recovered from the measured column.
