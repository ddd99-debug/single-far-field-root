# Exactly two nested spherical zero walls under one plane with a common smooth exterior coating

**Status.** Author-side construction and countertest. The common coating is an additional real, uniformly positive, local acoustic medium. The homogeneous-fluid CB statement remains OPEN and NOT_LEAN_FORMALIZED.

For every preassigned \(k>0\) and \(d\in S^2\) there are radii \(0<a<b<R\) with the following property. In an arbitrarily thin annulus \(R<|x|<R+\epsilon\) one can choose a real smooth symmetric acoustic tensor \(A\) and smooth real mass coefficient \(n\), with \(A\ge I,\ n\ge1\), equal to \(I,1\) outside a compact subset of this annulus, such that
\[
                  \operatorname{div}(A\nabla U)+k^2nU=0
\]
has the same full complex outgoing far field for the two concentric sound-soft balls of radii \(a,b\) under the single coefficient-one plane \(e^{ikd\cdot x}\). The pattern is nonzero. The inner ball's true total has precisely the two spheres \(r=a,b\) as complete smooth two-dimensional zero walls on \(r\ge a\). The region between the balls and a neighborhood of each wall are homogeneous. The real and imaginary parts of the shell eigenfunction are independent. Removing the common coating makes the two far fields differ already in spherical order zero.

This realizes strict nesting, true shell eigenfunctions, reciprocity and the full lossless optical identity simultaneously. The coating is part of the exterior of both obstacles, where CB requires constant coefficients.

## Interior and exterior choices

Rotate coordinates to \(d=e_z\). On the unit sphere put \(Y(\omega)=\omega_z+i\omega_x\). For any \(a>0\), let \(L\) be the real radial degree-one solution
\[
         (r^2L')'+(k^2r^2-2)L=0,\qquad L(a)=0,\quad L'(a)=1 .
\]
It is a real combination of \(j_1(kr),y_1(kr)\). Their sine and cosine asymptotics give infinitely many zeros, all simple by ODE uniqueness. Write \(b\) for the next zero and choose \(R\) strictly between \(b\) and the zero after \(b\).

Let \(U_R^0\) be the true free-space total for the sound-soft sphere \(r=R\) under the prescribed plane, let \(q_R(\omega)=\partial_rU_R^0(R,\omega)\), and write
\[
 W_1(r)=h_1^{(1)}(kr)/h_1^{(1)}(kR),\qquad \tau=W'_1(R).
\]
Define \(G=\int_{S^2}\bar Y q_R\,d\omega\), \(D=(\Im\tau)\int_{S^2}|Y|^2\,d\omega\). Then \(D>0\) by the Bessel Wronskian. Also \(G\ne0\). The coefficient multiplying \(P_1(\omega_z)\) in \(q_R\) is
\[
  3ik\left[j_1'(kR)-j_1(kR)\frac{h_1^{(1)\prime}(kR)}{h_1^{(1)}(kR)}\right]\ne0
\]
by the same Wronskian, the degree-one coefficient of the incident plane is nonzero, and the projection of \(q_R\) on \(\omega_x\) vanishes by rotation about \(d\).

Set \(t=iG/D\) and use the two actual free Helmholtz fields
\[
        U_{\rm in}=t L(r)Y/L(R),\qquad
        U_{\rm out}=U_R^0+tW_1(r)Y .
\]
They share the exact value \(tY\) at \(R\). The exterior field has the original plane and outgoing scattered part. Its integrated radial current vanishes at \(R\) since
\[
 \Im\int_{S^2}\bar U_{\rm out}\partial_r U_{\rm out}
    =\Im(\bar tG)+|t|^2D=0 .
\]
By Green's identity \(r^2\Im\int\bar U_{\rm out}\partial_r U_{\rm out}\) stays zero at every larger radius. The interior current has the same vanishing radial integral since \(L\) is real. The outgoing pattern of \(U_{\rm out}\) is nonzero. If it vanished, Rellich's lemma would make its trace at \(R\) that of the plane, which depends only on \(\omega_z\), whereas \(tY\) depends also on \(\omega_x\).

## A real local angular equation with one exact compatibility condition

We give the construction used in the coating. For \(w\in C^\infty(S^2;\mathbb C)\) sufficiently close to \(Y\) in \(C^1\), and \(h\in C^\infty(S^2;\mathbb C)\) with
\[
                   \int_{S^2}\Im(\bar w h)=0,                           \tag{1}
\]
there are a smooth real symmetric tangential tensor \(a\) and a smooth real function \(v\) such that
\[
           \operatorname{div}_S(a\nabla_S w)+vw=h.                       \tag{2}
\]
They can be chosen real-linearly in \(h\), smoothly in any smooth interval parameter of \(w,h\), continuously in their smooth norms near \(w=Y\), and to vanish when \(h=0\). The sphere uses its standard metric and area. Necessity of (1) follows by integration by parts with real symmetric coefficients.

Write \(w=u_1+iu_2,\ h=h_1+ih_2\). Near each of \(\omega=\pm e_y\), the pair \((\xi,\eta)=(u_1,u_2)\) is a smooth coordinate system on a fixed smaller cap for all \(w\) near \(Y\). This follows by working in the fixed \((\omega_z,\omega_x)\) coordinates and reducing the caps so that the maps, which are uniformly \(C^1\)-close to the identity, cover a fixed coordinate rectangle about zero. Each cap contains one simple zero. Off smaller caps the covector \(\alpha=u_1du_2-u_2du_1\) is nonzero, since for \(Y\) its metric dual is the rotation field about \(e_y\). There are no other zeros of \(w\).

In these two coordinate rectangles write the sphere area as \(m\,d\xi d\eta\), \(m>0\), using positive coordinate measure. Construct a local contravariant real symmetric tensor \(a_1\) with zero mixed part by integrating
\[
  \partial_\xi(m a_1^{\xi\xi})=m h_1,\qquad
  \partial_\eta(m a_1^{\eta\eta})=m h_2
\]
from the coordinate axes. Then \(\operatorname{div}_S(a_1\nabla_S u_j)=h_j\) on each rectangle, using the metric identification between covectors and gradients in (2). Multiply by smooth cutoffs equal to one in smaller fixed polar caps, supported in the chart interiors. The resulting global \(a_1\) is real, and the remaining target \(h'=h-\operatorname{div}_S(a_1\nabla_S w)\) vanishes on still smaller fixed polar caps. In the preceding integral formula the lower limits may be taken at \(\xi=0\) and \(\eta=0\), so smooth dependence on \(w,h\) follows by the ordinary parameter inverse function theorem.

Put \(s=\Im(\bar w h')\). Its integral is zero by (1) and integration by parts. There is a smooth real vector field \(J\), supported off even smaller fixed polar caps, with \(\operatorname{div}_S J=s\). Explicitly use \(y=\omega_y\in(-1,1)\) and longitude \(\phi\) about the \(y\)-axis, with area \(dy\,d\phi\). If \(\bar s(y)\) denotes the longitude average, take
\[
        J^y(y)=\int_{-1}^y\bar s(\eta)\,d\eta,\qquad
        J^\phi(y,\phi)=\int_0^\phi(s(y,\gamma)-\bar s(y))\,d\gamma .
\]
The mean-zero property at the two poles and periodicity in longitude give the asserted support and smoothness. With \(z=\alpha^\sharp\), define wherever \(J\) can be supported
\[
  a_2=\frac{J\otimes z+z\otimes J}{|z|^2}
             -\frac{\langle J,z\rangle}{|z|^4}z\otimes z .
\]
This tensor is real symmetric and \(a_2\alpha=J\). Extend it by zero in the central parts of the polar caps, where \(J=0\). The identity
\[
   \Im\{\bar w\,\operatorname{div}_S(a_2\nabla_S w)\}
                    =\operatorname{div}_S(a_2\alpha)
\]
uses symmetry to cancel the products of two differentiated \(u_j\). Hence \(g=h'-\operatorname{div}_S(a_2\nabla_S w)\) has \(\Im(\bar w g)=0\). It vanishes near the two zeros of \(w\). The function \(v=\Re(\bar w g)/|w|^2\), set to zero on those neighborhoods, is smooth and real. Now \(a=a_1+a_2,v\) solve (2). All residuals, integrals, divisions away from fixed caps and cutoffs in this construction use bounded smooth operations on smaller fixed charts. In particular \(a,v\to0\) in \(C^j\) when \(w\to Y\) and \(h\to0\) in all smooth norms, for each fixed \(j\).

There is also a positive homogeneous solution for the coefficients. Apply (2) to \(h_0=-\Delta_S w-2w\), which satisfies (1), obtaining \(a',v'\). Then
\[
 a_0=I_{\rm tan}+a',\qquad v_0=2+v',\qquad
             \operatorname{div}_S(a_0\nabla_S w)+v_0w=0 .              \tag{3}
\]
At \(Y\), which has spherical degree one, \(a'=0,v'=0\). For all \(w\) sufficiently near \(Y\) in the smooth topology, \(a_0\) is uniformly positive definite and \(v_0\) is bounded below by one. Thus arbitrary signed particular coefficients in (2) can be made positive by adding a positive multiple of (3).

## Smooth positive coating

On \(R\le r\le R+\epsilon\), let \(W=(1-\chi)U_{\rm in}+\chi U_{\rm out}\) for a real smooth radial cutoff, zero for \(r\le R+\epsilon/4\) and one for \(r\ge R+3\epsilon/4\), rescaled from one fixed profile. It is the interior or exterior field beyond those ends. For every fixed angular derivative order \(j\), \(W/t\) is \(O_j(\epsilon)\)-close to \(Y\) in \(C^j(S^2)\), uniformly on the collar, since both endpoint fields take the same spherical value at \(R\) and have bounded one-sided radial derivatives with all angular derivatives. The one-sided radial derivatives of \(W\) are themselves bounded uniformly for small \(\epsilon\), since \(\chi'=O(1/\epsilon)\) multiplies a difference of size \(O(\epsilon)\).

Use the real radial phase
\[
        \beta'(r)=-\frac{\Im\int_{S^2}\bar W\,\partial_r W}
                              {\int_{S^2}|W|^2},\qquad
        \beta(R+\epsilon)=0 .
\]
Its derivative vanishes in the parts of the collar occupied by just one endpoint field. The denominator is bounded below there and throughout this collar for small \(\epsilon\), since \(tY\) is nonzero in \(L^2\). Extend the phase constantly inside and by zero outside. It has size \(O(\epsilon)\). Set \(U=e^{i\beta}W\), and, in the coating only, \(w=U/t\). Then \(\Im\int\bar w\partial_rw=0\) throughout, and \(w\to Y\) uniformly in every angular smooth norm on collars of decreasing width. On \(r\le R\), \(U=e^{i\beta(R)}U_{\rm in}\); on \(r\ge R+\epsilon\), \(U=U_{\rm out}\).

The target \(h=-r^2(\Delta+k^2)w\) vanishes outside the transition. Its compatibility (1) at every radius follows from the radial current identity just obtained, since
\[
  \Im\int_{S^2}\bar w\,[\partial_r(r^2\partial_r w)+\Delta_S w+k^2r^2w]
         =\partial_r\!\left(r^2\Im\int_{S^2}\bar w\,\partial_r w\right).
\]
Use (2) at each \(r\). The particular \(a(r),v(r)\) are smooth and supported in the radial transition. For this fixed small \(\epsilon>0\), they are bounded on the compact sphere and transition interval. The positive homogeneous pair (3) is uniform across the collar. Add a sufficiently large nonnegative smooth scalar bump \(B(r)(a_0,v_0)\) to \((a,v)\), with \(B\) constant on a neighborhood of the radial transition and compactly supported in \(R<r<R+\epsilon\). Denote the sums by \(\tilde a,\tilde v\). They are positive semidefinite and nonnegative, respectively, by compactness and the lower bounds in (3). Equation (2) is unchanged.

In the radial and tangent unit frame put
\[
        A=e_r\otimes e_r+I_{\rm tan}+\tilde a,\qquad
        n=1+\tilde v/(k^2r^2).
\]
Take the identity coefficients outside the coating. Spherical divergence gives
\(\operatorname{div}(A\nabla U)+k^2nU=(\Delta+k^2)U+
r^{-2}[\operatorname{div}_S(\tilde a\nabla_SU)+\tilde vU]=0\).
The coefficients are smooth, compactly perturbed, real, symmetric and uniformly positive. No uniform upper bound as the prescribed collar width tends to zero is asserted. For each of the two spherical cores the same constructed field, restricted to its whole connected exterior, has the correct zero wall and plane plus outgoing condition. Direct uniqueness follows by the imaginary Green flux, Rellich outside the coating, and elliptic unique continuation for the smooth positive symmetric coefficients. Exterior Fredholm solvability follows on an enclosing sphere with its outgoing Dirichlet-to-Neumann map. Green's identities for any two incidences give reciprocity and the usual full scattering unitarity, since the medium is local and symmetric and its coefficients are real.

## All real zero walls and the free-air obstruction

On \(a\le r\le R\) the radial zeros are exactly \(a,b\), by construction. The other zeros there are on the two radial lines \(\omega=\pm e_y\). Across the transition \(w\) is uniformly close to \(Y\) in \(C^1\); its simple zeros on each sphere persist as two smooth angular curves parametrized by \(r\), with no zeros away from their two caps. This also covers neighborhoods of \(r=R,R+\epsilon\) after making \(\epsilon\) sufficiently small.

In the free outer region a real two-dimensional zero patch is impossible. Indeed \(U_R^0(r,\omega)\) depends only on \((r,\mu)\), \(\mu=\omega_z\), and \(W_1(r)\ne0\) on positive real radii. At a zero the real variable \(\omega_x\) is determined by
\[
     0=U_R^0(r,\mu)/(itW_1(r))-i\mu+\omega_x .
\]
The imaginary part of the first two terms is a real analytic function \(H(r,\mu)\) on \(r>R,\ |\mu|<1\) and is not identically zero. In fact \(U_R^0(r,0)=1+O(r^{-1})\) while \(1/(itW_1(r))=c r e^{-ikr}(1+O(r^{-1}))\) with \(c\ne0\), so its imaginary part is unbounded along suitable radii. For each fixed \((r,\mu)\) there are at most two directions with the prescribed \(\omega_x\). On a smooth two-dimensional zero patch away from the polar axis, the map to \((r,\mu)\) must have rank two somewhere. If it had smaller maximum rank, the constant-rank theorem at a point of maximum rank would give a positive-dimensional fiber. Rank two would put an open set in the zero set of \(H\), contradicting analyticity. The polar axis cannot carry a two-dimensional patch. Thus no third two-dimensional zero wall occurs in the inner obstacle's full exterior.

In homogeneous air, equality for the two balls under the unit plane would require equality of the outgoing-to-regular radial coefficients \(-j_\ell(ks)/h_\ell^{(1)}(ks)\) for both \(s=a,b\) in every spherical order. The degree-one equality follows from the prescribed two zeros of \(L\). Equality in degree zero would require \(k(b-a)\in\pi\mathbb Z\). For \(x=ka,\ y=kb=x+m\pi\) the explicit formulas for \(j_1,y_1\) give
\[
       |j_1(y)y_1(x)-j_1(x)y_1(y)|=(y-x)/(x^2y^2)>0 ,
\]
incompatible with the degree-one equality. Thus the original two free-air far fields differ in degree zero. A common orthogonal rotation of the bodies and the coating restores any prescribed \(d\), and the construction used the given \(k\) directly.

The abstract smoothing-unitary example in the archive constructed one nonconstant returning point mass. Here a local positive acoustic PDE realizes both complete zero walls for a plane, with homogeneous true eigenfunctions in the entire comparison chamber and a nonzero measured pattern. The remaining obstruction in this example is the removal of the exterior mode conversion. [Earlier abstract unitary example](pharos/facts/bac853bef83a2581.md)
