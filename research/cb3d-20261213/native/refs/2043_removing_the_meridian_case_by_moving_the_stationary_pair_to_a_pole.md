# Removing the meridian alternative

Assume (1) of the meridian or polar proof in its meridian case with all its hypotheses, and retain the paired simple critical branches and polar agreement established in its proof and Appendix. Then this alternative is impossible.

Choose coordinates \(d=e_3\) and one of the meridians \(\omega_1=0\). On an open arc \(\omega=(0,b,c)\), \(b^2+c^2=1\), \(bc\ne0\), the two stationary directions are related by reflection across the meridian, as proved by the reciprocal relation \(st=C_0\). Use the open arc with the same two holomorphically labeled saddles at which polar agreement holds, or the infinite set with an interior accumulation of angular points for a fixed pair. In the latter case all meromorphic identities below follow by that accumulation. To select the small-radius germ at each such point use
\[
 \omega(w,b)=(w,b,c(w,b)),\qquad c(w,b)^2=1-b^2-w^2,\qquad c(0,b)=c,
 \quad f(t,\omega)=t^{-m}F(t\omega,t).
\]
The latitude coordinate here is \(c\). Weierstrass preparation gives a Puiseux root \(w(t)\to0\) of \(f(t,\omega(w,b))=0\), keeping \(b\) fixed: the first coefficient has a finite positive order along this transverse disk, even for a repeated meridian. The paired saddles and their phase match can be taken using these very arcs in the contour proof.

On the null cone \(H\) equals a nonzero constant times the product of the horizontal meridian factors, by retaining the highest spherical degree in (1) (a top difference vanishing on the unit quadric is divisible by \(Q\) at highest degree). Use projective vectors \(v_\pm=(\pm X,Y,1)\), \(X^2=-1-Y^2\), at the two directions. They have nonzero last coordinate since \(P\ne0\), and \(X\ne0\) since they are distinct. By reflection symmetry
\[
                g(Y)=P(v_+)=P(v_-)
\]
is a polynomial of degree \(2m\) with nonzero leading coefficient. Indeed the horizontal product squared is unchanged by reflection (the multiset is invariant by (1) and the null-zero reflection law), and no real horizontal factor vanishes at \((\pm i,1)\). The normalized leading phase is
\[
           \frac{g(Y)}{[2(\pm Xw+Y b+c(w,b))]^\gamma}.
\]
At \(w=0\) stationarity implies
\[
                   \frac cb=T(Y)=\gamma\, g(Y)/g'(Y)-Y .
\]
This is nonconstant with \(T(Y)\sim Y/(2m)\) at infinity. The chosen parameters therefore lie on a nonconstant algebraic curve finite over a generic \(Y\), using \(b^2=(1+T^2)^{-1},\ c=b T\) and the equation for \(X\). Pass to an irreducible component containing an accumulating set and use its smooth projective model. It has a point over \(Y=\infty\). At such a point \(b\to0,\ c\to\pm1,\ bY\to 2m c,\ b X\to\pm i\,2m c\).

Continue the full stationary values of the two phases
\[
         t^\gamma\Psi\left(\frac{v_\pm}{2(\pm Xw+Y b+c(w,b))},1/t\right)
\]
by solving the critical equations in the variable \(Y\) at fixed \(w,b,t\), one branch at each of the starting directions. At generic parameters the two Hessians are nonzero. Denote the difference of their stationary values by \(J(w,b,t)\). This is a local analytic function at \(w=t=0\) with algebraic Taylor coefficients meromorphic on the curve (use the implicit recurrence with nonzero Hessian and the rational recursion for the simple large root). In particular no choice of a varying contour is required for the algebraic continuation of each coefficient. The derivative \(J_w(0,b,0)\ne0\) because the two denominator derivatives are \(2X,-2X\), the stationary values are nonzero and the stationarity removes derivatives of \(Y\). The unique analytic root \(w_*(b,t)\) with zero constant term has meromorphic coefficients as well. Equality of polar parts on the chosen Puiseux arc gives \(J(w(t),b,t)=O(t^\gamma)\). Thus \(w(t)-w_*(b,t)=O(t^\gamma)\) by simple division. Consequently the coefficients of degrees less than \(\gamma\) in \(f(t,\omega(w_*(b,t),b))\) vanish identically on this curve, first by the accumulating set and then meromorphic identity. All these steps can start in an open arc of simple labels, with an accumulation point away from the poles of the fixed finite recurrences.

We evaluate this last identity at a point over \(Y=\infty\). Change the local stationary variables to \(y=bY,\ x'=bX\) with \(x'^2=-b^2-y^2\), and \(w=b u\). The normalized null vector is
\[
                  v=\frac{(\pm x',y,b)}{2b(\pm x'u+y+c(bu,b))}.
\]
Write \(\hat v=bv\), holomorphic near the limiting parameters and with \(H(\hat v)\ne0\) there. Its last coordinate vanishes to first order in \(b\), and \(d\cdot v\) stays finite nonzero. The phase multiplied by \(b^{2m}\) is holomorphic at \(b=0\). In detail, to compute \(t^\gamma\Psi\), put \(r=t^{-m}L\) on the outer branch and omit the complement in \(F\) as it affects no polynomial part. The determining equation, after multiplication by \(t^{m\gamma}\), is
\[
             L^\gamma+\sum t^{a_{ph}} L^{p+2h} B_{ph}(v)=0,
             \qquad a_{ph}=m(\gamma-p-2h)-h\ge0 .
\]
Writing \(L=b^{-m}\hat L\) and multiplying by \(b^{m\gamma}\) replaces \(v\) by \(\hat v\) and \(t\) by \(tb\) exactly. The nonzero root at \(tb=0\) is \(-H(\hat v)\) and is simple. The scaled phase is the Taylor truncation through degree \(\gamma\) in \(t\) of \(d\cdot v\,\hat L^2\); this proves holomorphy. At \(b=u=t=0\) the dependence on \(y\) is a nonzero constant times \(y^{2m}/(y+c)^\gamma\). It has a simple stationary point at \(y=2m c\). Both limiting values coincide there and the derivative of their difference in \(u\) is nonzero by the opposite nonzero \(x'\)'s. The two implicit recurrences are therefore regular in these coordinates through \(b=0\). By local uniqueness on the punctured overlap \(w_*(b,t)=b u_*(b,t)\) with \(u_*\) holomorphic near the limiting parameters. All its coefficients in \(w_*\) tend to zero.

It follows that \(f(t,(0,0,\pm1))\) has its coefficients of orders below \(\gamma\) all zero for the limiting sign. But \(f\) has coefficient one at \(t^{m+1}\), since \(p+h\le 2m\) for every lower term. As \(m+1<2m+1\), this is impossible. This concludes the meridian exclusion.

