# Limits of the two-foot Laplacian balance on a general section

## Statement

Let \(\Gamma\) be a smooth Jordan curve in an oriented Euclidean plane, \(n(x)\) its exterior unit normal, \(g\) the exterior Green function with logarithmic pole at infinity and zero boundary value, and \(\eta=\partial_n g>0\). Let \(k(x)\) be any smooth real function; it represents a transverse normal curvature here, **not** the acoustic frequency. For distinct \(x,y\) define
\[
              L(x,y)=k(x)+2 n(x)\cdot(y-x)/|y-x|^2 .
\]
The balance
\[
                     L(x,y)/\eta(x)=L(y,x)/\eta(y)                     \tag{1}
\]
for every distinct pair is equivalent to the following two conditions:

* \(\Gamma\) is an ellipse, with circles included.
* \(k/\eta\) is constant on the whole curve.

For a vertical circle with these two diameter endpoints on the horizontal plane meeting an orthogonal smooth core (horizontal exterior normal \(n\), vertical principal direction of curvature \(k\)), assume at both endpoints that exterior signed distance along the circle has strictly positive arclength second derivative. Then \(L(x,y)\) is the arclength second variation of exterior signed distance at \(x\). Equality (1) is exactly the equality of the two vertical Laplacians of the local signed minimum clearances multiplied at the respective endpoints by the fixed Green derivatives. This interpretation uses only those circles whose endpoints have the stated contact geometry.

There is also a restriction if one replaces \(\eta\) in (1) by any positive smooth weight \(w\). For a noncircular \(\Gamma\), such balance on all chords implies there is a real self-adjoint operator \(T\) for the form
\[
          \langle (a,x,b),(a',x',b')\rangle=x\cdot x'-ab'-ba'
\]
on \(\mathbb R^4\) with
\[
       T Y(x)=(0,n(x)/w(x),x\cdot n(x)/w(x))-(k(x)/w(x))Y(x),
                      \qquad Y(x)=(1,x,|x|^2/2).
\]
In particular the curve lies on the nonsingular real part of the nontrivial polynomial \(\langle T Y(x),Y(x)\rangle=0\) of degree at most four. Conversely the displayed operator condition suffices. These are obstructions to a universal geometric balance. They do not require such balance for actual unknown terminal sets or settle the original three-dimensional single-plane uniqueness question.

## Proof

For the geometric interpretation, let \(e\) be the unit vertical normal to the plane. The normal to the core at \(x\) is the horizontal \(n=n(x)\), and \(e\) is a principal direction. The diameter circle has acceleration \(2(y-x)/|y-x|^2\) at \(x\); adding normal curvature gives \(L(x,y)\). In complex target notation the circle is the real locus \((Z-X)^2=0\) with \(Z=x+\lambda(n+i v)\), where \(v\) is the appropriate horizontal tangent of unit length and \(|\lambda|=|y-x|/2\). Indeed the real part of \(Z\) is the midpoint and its imaginary part horizontal orthogonal to the chord, of length the radius. Hence \(\Re(1/\lambda)=2 n\cdot(y-x)/|y-x|^2\). For a vertical complex target variation \(\zeta e\) and a real point of the new circle at height \(t\) nearby, its horizontal displacement \(P\) from \(x\) solves
\[
                     2\lambda(n+i v)\cdot P=P^2+(\zeta-t)^2 .
\]
The left side is invertible as a real-linear expression on the horizontal plane, so \(P\) starts at order two. Thus the quadratic term of signed distance is
\(\Re((\zeta-t)^2/\lambda)/2+k(x)t^2/2\). Minimization with \(L(x,y)>0\) gives, after multiplying by \(\eta(x)\), the quadratic
\[
        \frac{\eta(x)}{2}\left(\Re(\zeta^2/\lambda)
                    -\frac{(\Re(\zeta/\lambda))^2}{L(x,y)}\right).
\]
Its real Laplacian is \(-\eta(x)/(L(x,y)|\lambda|^2)\). Since the two radii agree this gives the stated interpretation.

Positive second variation here matters. For example the smooth core
\(\{(p,z):|p|^2+z^2+z^4\le1\}\), with \(p\) horizontal, meets a vertical unit circle through two opposite endpoints of its equator at strict but quartic minima. The defining function with the constant subtracted restricts to \(z^4\). Under real vertical translation by \(s\) it becomes \(z^4+2sz-s^2\) at the new height \(z\) on the translated circle. At \(z=-\sqrt[3]{s}\) it equals \(-|s|^{4/3}-s^2\) near either end. The ratio of the defining function to signed distance extends positively at the ends, so the centered second difference quotient of the minimum tends to minus infinity. In this example \(L=0\) at both endpoints and the chord identity holds on the section.

Identify the plane with \(\mathbb C\). Use the normalized exterior map
\[
       f(z)=a z+b+\sum_{j\ge1}c_j z^{-j},\qquad a>0,\quad |z|>1
\]
from the disk exterior to the unbounded component of the complement of \(\Gamma\). The map extends smoothly with nonvanishing derivative on the circle by smooth conformal boundary regularity (also from smooth elliptic boundary regularity of the Green function, the Hopf lemma and local harmonic conjugates, using the Jordan boundary correspondence). For \(x=f(e^{i\theta})\) and \(y=f(e^{i\psi})\), the tangent is oriented counterclockwise, \(\eta(x)=1/|x_\theta|\), and \(n(x)/\eta(x)=-i x_\theta\). Write \(H(\theta)=k(x)/\eta(x)\). The chord identity is
\[
 H(\theta)-H(\psi)
   =-2\,\Im\frac{x_\theta+y_\psi}{y-x}
   =2(\partial_\theta-\partial_\psi)\arg(y-x) .                       \tag{2}
\]
Indeed the real inner product divided by the squared norm of a denominator is the real part after complex division. The derivative of the argument in (2) is local and independent of branch.

In coordinates \(u=z^{-1},v=w^{-1}\) define
\[
             D(u,v)=\frac{f(w)-f(z)}{a(w-z)}.
\]
It is holomorphic in the bidisk and smooth nonzero on its closure. To verify this, divide differences of the holomorphic smooth tail \(\sum c_j u^j\) by \(u-v\) by integrating its derivative along the segment in the disk. The correction to 1 in \(D\) has a factor \(uv\), so \(D=1\) on the axes. Elsewhere nonvanishing follows by injectivity and the nonzero derivative, including on the boundary. There is a holomorphic logarithm \(P=\log D\) vanishing on the axes, smooth on the closure, for instance by integrating the logarithmic derivative along radial segments. Its Taylor expansion involves only terms \(u^m v^n,\ m,n\ge1\). The smooth boundary Fourier expansion has these same coefficients, by passage from smaller tori.

The argument of \(e^{i\psi}-e^{i\theta}\) has derivative zero under \(\partial_\theta-\partial_\psi\) off the diagonal by the sine factorization. Thus (2) has right side
\[
      2(\partial_\theta-\partial_\psi)\Im P(e^{-i\theta},e^{-i\psi}).
\]
This identity extends to all angles by continuity. Integration in \(\psi\) makes the right side zero since there are no axis frequencies, so \(H\) is constant. The negative-negative frequency \((-m,-n)\) in the imaginary part comes only from \(P/(2i)\); conjugation gives positive-positive frequencies. Its coefficient after differentiation must vanish whenever \(m\ne n\). Hence \(P\), and therefore \(D\), depend only on \(uv\). But
\[
       D(u,v)=1-\frac{uv}{a}
                      \sum_{j\ge1}c_j\sum_{r=0}^{j-1}u^r v^{j-1-r}.
\]
Comparison of \(u v^j\) for \(j\ge2\) yields \(c_j=0\). The nonzero exterior derivative forces \(|c_1|<a\) by the zeros of \(a-c_1/z^2\). The curve \(a e^{i\theta}+b+c_1 e^{-i\theta}\) is a translated rotated ellipse, including the circle. Conversely every nondegenerate ellipse admits precisely such a parametrization for suitable \(a,b,c_1\) by writing its two semiaxes in exponential form and adjusting the phase of the unit circle. The resulting map is injective on the closed exterior by difference factorization and is the normalized exterior map. Its \(D\) depends only on \(uv\), and (2) holds if \(H\) is constant. This proves the equivalence.

For an arbitrary positive \(w\), call the right side of the operator equation \(N(x)\). The identity
\[
    \langle Y(x),Y(y)\rangle=-|x-y|^2/2
\]
and the expression for \(N(x)\) give the pairing \(\langle N(x),Y(y)\rangle=L(x,y)|x-y|^2/(2w(x))\), so the chord balance is exactly symmetry. For a noncircular Jordan curve the \(Y(x)\) span \(\mathbb R^4\). Otherwise the curve lies on a circle or a line or a degenerate level of a scalar quadratic with scalar quadratic part, impossible by the Jordan property. Any linear relation among the \(Y(x)\) gives the same relation among the \(N(x)\), by pairing with every \(Y(y)\) and using symmetry and nondegeneracy. This defines a linear map \(T\), self-adjoint by the same symmetry. Conversely such a map implies the balance. On the curve \(\langle N(x),Y(x)\rangle=0\), and the polynomial gradient there is \(2n(x)/w(x)\) by differentiating the quadratic pairing and using \(\langle Y,dY\rangle=0\). The polynomial therefore has the claimed regularity and is not identically zero.

