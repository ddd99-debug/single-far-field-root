# Infinite zonal odd data at a true equatorial crossing

This author argument concerns the three-dimensional problem of a prescribed unit plane, complete complex far field, smooth connected material with the whole connected embedded one-sided boundary and connected own exterior. The conclusions concern the search for an obstacle \(A\ne RA\) whose actual far field is invariant under the axial half-turn \(R\). They are local restrictions at a crossing. No exclusion of every such \(A\) is claimed.

## 1. Statement

Take smooth positive radial graphs \(A,B=RA\), at \(k=1,\ d=e_z,\ p=e^{iz}\). As usual use coordinates scaled by \(k\) and rotated to the incident direction to apply the result at any prescribed frequency. Assume a true half-turn match. Let the part of the physical far field odd under **central inversion** be zonal about \(e_z\). Arbitrarily many odd degrees and completely unrestricted inversion-even degrees compatible with the half-turn are allowed.

At a point \(P\) of the crossing on \(z=0\), suppose that

* the two walls are transverse and their intersection crosses the equatorial plane transversely,
* the shared Taylor jet of the two true fields has a nonzero quadratic part.

One never assumes any condition on which real projection carries this quadratic. The second condition follows from nonzero twist on an arc **only if** at least one phase is known to lead at order two there. It is a hypothesis here.

Write the walls near \(P\) as \(\rho=a(\phi,z),\ \rho=b(\phi,z)\) in cylindrical coordinates. The following restrictions then hold.

1. The two walls are orthogonal at \(P\). The twist of their normal frame along the seam is zero at \(P\). The derivative of the projective phase of the leading quadratic coefficient along the seam is also zero there.
2. The sum \(a_z(\phi,0)+b_z(\phi,0)\) cannot vanish identically near the crossing. If the seam tangent is vertical then both slopes vanish at the crossing but have **the same finite even order at least two**, and the same sign on both punctured sides. Otherwise their sum is nonzero at the point. In the equivalent radial coordinates \(r=\widetilde a(\phi,t),\widetilde b(\phi,t)\), \(t=z/r\), the conclusion that the mean slope cannot vanish identically also holds. In particular a mean radius even in \(t\) is impossible under these hypotheses, with no restriction on the odd-degree tail.
3. In the nonvertical case take the independent real projection killing the quadratic part. Its first nonzero term must have **even degree \(q\ge6\)**. The leading projective phase is stationary also through order two along the seam. For each such \(q\) only **finitely many algebraic triples** of squared vertical cosines of the two wall normals and the tangent are possible. A test for the triples is given in §§5–6. The union over \(q\) is countable. This restriction is on tangencies in physical Euclidean space and requires no chosen angular coordinates on the wall.

Here and below a projection is a fixed nonzero real linear functional on a complex value. A real direction of the leading coefficient means the pair of coefficients in the two real components up to real projective scaling. No phase needs to be unwrapped around the crossing.

## 2. Physical identities and the two jets

Put \(Z(x_1,x_2,z)=(x_1,x_2,-z)\). It equals the product of \(R\) and central inversion. The far field is \(R\)-even, so the \(Z\)-odd scattered data are exactly the inversion-odd data. Write \(U_A,U_B\) for the two actual totals. Equality of the far fields gives equality of the totals on their common exterior by the outgoing uniqueness theorem and radial escape to infinity. All derivatives have identical one-sided limits at the seam by smoothness on the respective own walls. The common formal jet vanishes on both walls.

For \(D=A\) or \(B\), on \(G_A\cap ZG_D\) consider
\[
                  G_D^*(X)=\tfrac12\big(U_A(X)-U_D(ZX)\big).
\]
This is \(i\sin z\) plus a genuine outgoing field with the indicated zonal odd data. Its angular derivative \(T=\partial_\phi\) vanishes far away by covariance and outgoing uniqueness on the exterior of a ball, and throughout the intersection by radial escape and continuation. This does not assert that any solution has been continued through a material. At \(P\) the formal series of either difference is exactly the \(z\)-odd part of the common jet. There is a true exterior neighborhood on one side approaching \(P\) in each intersection, so all the \(\phi\)-derivatives of the odd part vanish in the formal series as well.

For the equatorial trace this gives a single real analytic complex-valued function
\[
      g(\rho)=(U_A)_z(\rho,\phi,0)=(U_B)_z(\rho,\phi,0),
                \qquad \rho>\min_\phi a(\phi,0),                    \tag{Z1}
\]
where each individual equality is asserted only on the corresponding physical ray outside its own wall. Indeed differentiate \(G_A^*\) on the plane, and repeat with \(B\) in place of \(A\). All such radial analytic functions agree at large \(\rho\), since the fields agree there and the derivative is independent of \(\phi\). Continue along the common radial intervals. The minimum radii agree by rotation, and \(g(\rho)=i+O(1/\rho)\) at infinity. Transversality of the seam to \(z=0\) gives \(a_\phi\ne b_\phi\) at \(P\). Thus at least one of the two equatorial radii has nonzero derivative there, and their common value \(\rho_*=\rho(P)\) is strictly above the common minimum. In particular \(g\) is analytic and not flat at \(\rho_*\), although \(g(\rho_*)=0\) by the shared vanishing gradient.

Use local orthonormal axes \(x\) horizontal radial, \(y\) horizontal azimuthal, and \(z\) vertical, with origin at \(P\). For high-order jets we may also take \(x=\rho-\rho_*,\ y=\rho_*(\phi-\phi_*)\), since the linear parts agree. We use the latter for comparing the higher odd coefficients. The reflection \(Z\) has the same form in both. Each real projection is nontrivial on every open portion of its own exterior, by connectedness and the nondecay of its projected prescribed incident at infinity. It has finite order at the smooth own wall by the reflected harmonic-lift frequency argument of [edge.md §1](edge.md). The inputs there are exactly a one-sided smooth zero-trace solution, the lift \(e^{z'}U\), smooth normal coordinates and odd reflection to a divergence equation with positive Lipschitz metric coefficients. No finite-order result for an arbitrary nonsmooth wedge eigenfunction is being used.

The gradient of the shared jet vanishes on the seam, since the two distinct tangent planes are zero planes for its differential. The first nonzero homogeneous Taylor term of each projection is harmonic for the constant Euclidean principal operator and vanishes on both tangent planes. For a nonzero quadratic it is a scalar multiple of their product. Harmonicity makes their unit normals \(n_1,n_2\) orthogonal. The same reasoning holds on a shorter arc, because the quadratic remains nonzero there. Fix a smooth orthonormal wall-normal frame and a unit tangent \(\tau\) on that arc. Write \(u,v,s\) for the linear variables given by \(n_1,n_2,\tau\) at \(P\). Multiply \(U\) by one nonzero complex constant so that its real part \(F\) leads at \(uv\) and its imaginary part \(W\) has zero quadratic. Let \(H_q\) be the first homogeneous term of \(W\), with \(q>2\). Vanishing of \(H_q\) on \(u=0,v=0\) and harmonicity imply oddness separately in \(u,v\). For example the even part under the first reflection has zero Cauchy data on \(u=0\), and the polynomial equation forces all its coefficients to vanish. Consequently \(H_q\) has parity \((-1)^q\) in \(s\).

For either leading polynomial the odd part in \(z\) is independent of \(y\) by the physical identity above. It is a homogeneous harmonic polynomial in \(x,z\) odd in \(z\), thus a real multiple of
\[
                       J_j(x,z)=\Im(x+iz)^j                         \tag{Z2}
\]
in its degree \(j\). This follows directly from the two-dimensional harmonic equation, or by the sine and cosine separation on a circle. Write
\[
        \alpha=n_1\cdot e_z,\qquad \beta=n_2\cdot e_z,\qquad
        \gamma=\tau\cdot e_z,\qquad k_0=(\alpha,\beta,\gamma).
\]
Here \(k_0\) denotes the vertical unit vector in these coordinates, not a frequency. We have \(\gamma\ne0\) by transversality. Applied to \(uv\), (Z2) says that the horizontal projection of \((\beta,\alpha,0)\) has zero \(y\) component. If just one of \(\alpha,\beta\) is zero, the other wall normal would have zero radial component, impossible for the local radial graph. Explicitly, if \(\alpha=0,\ \beta\ne0\) then \(n_1\) is horizontal radial, forcing \(n_2\) perpendicular to the radial direction. Hence either \(\alpha=\beta=0\) or \(\alpha\beta\gamma\ne0\).

## 3. Vertical tangent

Here \(s=\pm z\), the two horizontal normals have nonzero radial components, and \(a_z=b_z=0\) at \(P\). The two equatorial tangents give \(a_\phi b_\phi=-\rho_*^2\) there by orthogonality. In particular both derivatives are nonzero.

We first show that the lowest nonzero term of the **odd part** of the full complex series has even degree \(p\ge4\). This term exists by (Z1) and is of degree at least three since the quadratic is independent of \(z\). The odd part solves the same equation formally in the local cylindrical coordinates, so its leading term has the form \(cJ_p\) with \(c\ne0\). Take a real projection of the complex field with nonzero real quadratic coefficient and nonzero projected \(c\), possible by avoiding at most two real lines. Write this projected series as \(E+G\), even and odd in \(z\). Parametrize the seam by \(z\) and put \(X_+(z)=(x(z),y(z)),\ X_-(z)=(x(-z),y(-z))\). Both are \(O(z^2)\). The formal values and horizontal gradients of \(E\pm G\) vanish at \((X_\pm(z),z)\). These statements are compositions of smooth one-sided jets along the curve, so every estimate below may be read in a fixed sufficiently high finite Taylor truncation.

The horizontal Hessian of \(E\) at zero is invertible. Subtract the two gradient equations to obtain \(X_+-X_-=O(z^{p-1})\), since the gradients of \(G\) have order at least \(p-1\). The gradient of \(E\) at \(X_-\) is also \(O(z^{p-1})\), hence
\[
          E(X_+,z)-E(X_-,z)=O(z^{2p-2}).
\]
The two value equations now give \(G(X_+,z)+G(X_-,z)=O(z^{2p-2})\). If \(p\) were odd, its degree \(p\) coefficient would be twice the nonzero projected \(c\) times \(\Im i^p\), impossible. This proves the assertion. In particular the odd cubic vanishes in both phases. The derivative along the seam of the common horizontal Hessian is zero at \(P\), since its derivative at a vertical tangent uses just these odd cubic terms. The same holds in Cartesian coordinates, as the change of the horizontal coordinates is independent of \(z\).

Along the seam the Hessian is of the form \(C(n_1\otimes n_2+n_2\otimes n_1)\) with smooth complex \(C\ne0\). The derivative of its horizontal restriction at this point has off-diagonal entry \(C'\) and diagonal entries \(\pm2 C(n_1'\cdot n_2)\) up to signs of the chosen frame. The derivative with respect to arclength is denoted by a prime. Thus the twist and also the phase derivative vanish there.

The exact order of \(g\) at \(\rho_*\) is \(p-1\), since \(\partial_zJ_p(x,0)=p x^{p-1}\). The true traces on the respective walls give
\[
  g(a)=- (U_A)_\rho(a,\phi,0)a_z(\phi,0),\qquad
  g(b)=- (U_B)_\rho(b,\phi,0)b_z(\phi,0).                            \tag{Z3}
\]
The two radial derivatives on the right have opposite nonzero first terms in \(\phi-\phi_*\), by the quadratic multiple of
\((x-a_\phi(\phi-\phi_*))(x-b_\phi(\phi-\phi_*))\) at \(z=0\). Therefore both real slopes have exact order \(p-2\), and
\[
         \lim_{\phi\to\phi_*}\frac{a_z(\phi,0)}{b_z(\phi,0)}
                          =-\left(\frac{a_\phi}{b_\phi}\right)^{p-1}>0.    \tag{Z4}
\]
This proves the sign and the nonvanishing assertion. On converting to the radial graphs the derivatives with respect to \(t=z/r\) at zero are \(a a_z,\ b b_z\). Their sum cannot vanish identically either.

## 4. A transverse nonvertical tangent

Now \(\alpha\beta\gamma\ne0\). Choose the signs of the two normals and of the tangent so that \(\alpha,\beta,\gamma>0\). Possibly reverse the horizontal radial sign in the following homogeneous polynomial calculations. Define
\[
   \delta^2=\alpha^2+\beta^2-4\alpha^2\beta^2>0,\qquad
   z=\alpha u+\beta v+\gamma s,\qquad
   x=(\beta u+\alpha v-2\alpha\beta z)/\delta .
                                                                    \tag{Z5}
\]
This is the radial direction by the quadratic condition in §2. The inequality follows since \((\beta,\alpha,0)\) cannot be parallel to \(k_0\). In particular the radial components of the two normals are, up to one common sign,
\(\beta(1-2\alpha^2)/\delta,\ \alpha(1-2\beta^2)/\delta\).
Neither is zero, so neither \(\alpha^2\) nor \(\beta^2\) is \(1/2\). The mixed radial and vertical derivative of \(uv\) is nonzero since its absolute value is \(\delta\). In the physical graph coordinates the same mixed derivative is a nonzero common scalar times \(-(a_z+b_z)\), by factoring the two tangent forms with unit radial coefficients. This proves the nonvanishing of the mean slope, also for the radial coordinates at the point of equal radii.

We will use
\[
                   H_q-H_q\circ Z=2\lambda J_q(x,z).                \tag{Z6}
\]
The claim that \(\lambda\ne0\) requires proof. Suppose instead \(H_q\) is even under \(Z\). It is odd under the reflections \(S_u,S_v\) changing the respective coordinate sign. Consequently the group generated by the three orthogonal reflections preserves \(H_q\) up to sign.

This group is finite. Here are details of the compactness argument. An infinite group would give rotations approaching the identity nontrivially, by taking pairwise quotients of a converging sequence. Those sufficiently close to the identity preserve \(H_q\) itself by continuity and nonvanishing. Select a limit of the rotation axes. Taking powers which approximate any fixed angle shows that \(H_q\) is invariant under the entire circle around this axis. Its conjugates then give the same invariance about the transformed axes. Two nonparallel circle axes force constancy on the sphere, since the two infinitesimal rotation fields span the tangent plane on an open set, followed by analytic continuation. A nonzero harmonic homogeneous polynomial of positive degree cannot be constant there. A common invariant line for the three reflections is impossible. Indeed its vector would have to be parallel or perpendicular to each of \(n_1,n_2,e_z\), hence lie on one of the three \(u,v,s\) axes, and none is an eigenline for \(Z\) when \(\alpha\beta\gamma\ne0\).

In its finite orientation-preserving subgroup, the rotations \(S_u Z,S_v Z\) have nonparallel axes, both change the sign of \(H_q\), and neither is a half-turn since \(\alpha\beta\ne0\). Thus both have even order at least four. To check the resulting restriction without a group classification theorem, let a finite rotation group have order \(N>1\). Count the fixed points of its nonidentity elements on the unit sphere by orbits. For the orbits of points with nontrivial stabilizers of orders \(d_j\),
\[
                   \sum_j(1-1/d_j)=2-2/N .
\]
A stabilizer is cyclic about the point's axis. There are at most three orbits, and two would give a common axis since each \(d_j\le N\). With three, ordering the \(d_j\)'s and using \(\sum1/d_j>1\) gives just
\((2,2,m),(2,3,3),(2,3,4),(2,3,5)\).
In the first case with \(m>2\) the sole higher-order orbit has two points, the poles of a single higher-order axis. The two nonparallel axes of even order at least four therefore force order four for each rotation in question. The trace of a product of two plane reflections with unit normals of scalar product \(c\) is \(4c^2-1\). Order four thus implies \(\alpha^2=\beta^2=1/2\), a contradiction. This proves \(\lambda\ne0\).

Take the vector given by \(z=1,\ u=2\alpha,\ v=0\), with \(s\) determined by (Z5). It has \(x=0\), lies in \(v=0\), and its image by \(Z\) lies in \(u=0\). Equation (Z6) forces \(\Im i^q=0\), hence \(q\) is even. Geometrically the vector is tangent to a real intersection of one wall and the equatorial reflection of the other. That intersection exists with \(z\) as parameter by \(a_\phi\ne b_\phi\). The two zero values used here already hold at the level of the two actual wall jets.

Put \(a_0=\alpha/\gamma,\ b_0=\beta/\gamma\) for the rest of the polynomial calculations. Differentiating (Z6) in the vertical direction at \(z=0\) yields
\[
    \left.(a_0\partial_u+b_0\partial_v+\partial_s)H_q
                 \right|_{s=-a_0u-b_0v}
                      = C(b_0u+a_0v)^{q-1},\qquad C\ne0.             \tag{Z7}
\]
At \(q=4\) the general harmonic with both oddness conditions is
\(uv[P u^2+Q v^2-3(P+Q)s^2]\).
Write \(D=P+Q\). Comparing the two pure cubes gives
\[
                  P=3D a_0^2+C b_0^2,\qquad Q=3D b_0^2+C a_0^2 .
\]
The two remaining coefficients give \(D(1+a_0^2-b_0^2)=D(1+b_0^2-a_0^2)=0\). Thus \(D=0\) and then \(C=0\), a contradiction. We have proved \(q\ge6\). The Hessian of \(W\) along the seam therefore vanishes to order at least \(q-2\) at this point. The quadratic phase direction, in the chosen chart of the real projective line, has all derivatives up to order \(q-3\) zero.

Suppose the twist were nonzero here. By [fold.md §1, (60)](fold.md) on a shortened open arc of right-angle intersections, each nontrivial fixed projection has a first transverse degree whose coefficient is nowhere zero. Indeed this coefficient satisfies the first-order scalar equation \(2\omega A'+(\omega'+2(m+1)(c_0+c_1))A=0\) with nonvanishing twist \(\omega\), in the notation there. Its hypotheses hold since the two true smooth wall jets agree and the quadratic phase remains nonzero. Apply this to \(W\). Its first full homogeneous term at the point must then equal its leading transverse term and have no dependence on \(s\), because the lower transverse coefficients vanish identically on the arc. The left side of (Z7) would be harmonic in \(u,v\), whereas the right side is a nonzero power of a real linear form of degree greater than one. This is impossible. The vertical case in §3 did not need this transport equation.

## 5. Two intersections of reflected planes

Here we give a finite algebraic restriction on the directions for every fixed even \(q=2m\ge6\). Define
\[
       A_*=1-4\alpha^2,\qquad B_*=1-4\beta^2,\qquad
       R_*=\frac{2\alpha\beta}{\delta},\qquad
       X=R_*^2=\frac{(1-A_*)(1-B_*)}{1-A_* B_*}>0.                  \tag{Z8}
\]
There is no relation between this \(R_*\) and the spatial rotation. Use the homogeneous variables of (Z5). On the plane \(Z\{u=0\}\) the polynomial \(H_q\) equals \(2\lambda J_q\) by (Z6), and the same holds on \(Z\{v=0\}\). Take a vector \(P_0\) with
\[
         z=1,\qquad u=2\alpha,\qquad v=2\beta A_* .
\]
Then \(P_0\in Z\{u=0\}\) and \(S_uP_0\in Z\{v=0\}\). Their horizontal and vertical pairs are \((R_* A_*,1)\) and \((-R_*,A_*)\), respectively. Since \(H_q(S_uP_0)=-H_q(P_0)\), and \(J_q\) is odd in \(x\) for even \(q\), one obtains
\[
           \Im(R_* A_*+i)^q=\Im(R_*+i A_*)^q .
\]
Interchanging \(u,v\) gives the same equation with \(B_*\). In terms of
\[
      D_m(X,Y)=\sum_{j=0}^{m-1}(-1)^j {2m\choose 2j+1}
                         X^{m-1-j}\big(Y^{m-1-j}-Y^j\big),
\]
both numbers \(A_*,B_*\) are roots in \(w\) of the polynomial
\[
                  P_m(X,w)=w D_m(X,w^2)/(w-1).                       \tag{Z9}
\]
Indeed both are different from \(1\), and the factor \(w\) retains the possible zero root. The quotient is polynomial because \(D_m(X,1)=0\).

Only finitely many algebraic \(X\) can occur. To see this, work over the rational function field in \(X\). Take the product of
\[
                     X(1-w_1 w_2)-(1-w_1)(1-w_2)
\]
over all ordered pairs of roots of \(P_m(X,\cdot)\), counting multiplicities. This is a rational function of \(X\) by symmetry. At any specialized value away from the zeros of its leading polynomial coefficient in \(w\), the product is given by the specialized roots, by symmetric polynomial identities. We show the product is not identically zero.

As \(X\to+\infty\), the polynomial \(X^{1-m}P_m(X,w)\) tends coefficientwise to
\[
                    2m\, w(w^{2m-2}-1)/(w-1),
\]
of the full degree, with simple roots. Thus the roots are bounded, each in its own small disk around one limiting root for large \(X\). If the product vanished for arbitrarily large \(X\), a subsequence of the associated pairs would satisfy \(w_1 w_2\to1\) by the vanishing factor. The limiting roots are reciprocal, nonzero and different from one. But \(Y^{m-1}D_m(X,1/Y)=-D_m(X,Y)\). Thus for large \(X\) the actual reciprocal \(1/w_1\) is a root in the disk of the second limiting root, and simplicity forces \(w_2=1/w_1\). The vanishing factor would now require one root to be one, impossible. This proves the assertion by clearing the nonzero product's denominators and including the finitely many leading-coefficient exceptions.

For each such \(X\), (Z9) gives only finitely many algebraic possibilities for \(A_*,B_*\), unless \(D_m(X,\cdot)\) is identically zero. Its coefficient of \(Y^{m-1}\) is \(2m[X^{m-1}-(-1)^{m-1}]\). For positive \(X\) the only exception is \(X=1\) with \(m\) odd. We address that curve next.

## 6. Resolving the exceptional curve by the actual harmonic condition

On \(X=1\) set \(w=\beta/\alpha=b_0/a_0\). Relation (Z8) gives
\[
         8\alpha^2\beta^2=\alpha^2+\beta^2,\qquad
         \alpha^2=\frac{1+w^2}{8w^2},\quad
         \beta^2=\frac{1+w^2}{8},\quad
         a_0^2=\frac{1+w^2}{8w^2-(1+w^2)^2}.
\]
We prove there are only finitely many possible \(w\) by showing a necessary linear system over \(\mathbb Q(i,w)\) is inconsistent over that field. The specialization near a complex \(w\) below is only a test of this finite algebraic system.

An even-in-\(s\) homogeneous harmonic \(H_q\) is determined by its trace \(f(u,v)=H_q(u,v,0)\). Explicitly,
\[
           H_q=\sum_{j=0}^{q/2}
                     \frac{(-1)^j s^{2j}}{(2j)!}\Delta_{uv}^j f .
\]
The trace is odd in \(u\) and in \(v\). Apply the operator on the left of (Z7), divide by \(a_0\), and denote the resulting map of \(f\) by \(D_w\). Its entries depend only on \(w,a_0^2\), hence are rational and regular at \(w=i\). The evaluation \(s=-a_0(u+wv)\) is made **after** the indicated differentiation. Since the target of (Z7) is nonzero we may rescale over the complex numbers and require
\[
                 D_w f=2q\,\big((wu+v)/i\big)^{q-1}.                 \tag{Z10}
\]
At \(w=i\) one has \(a_0^2=0\), so
\[
       D_i=\partial_u+i\partial_v+(u+iv)\Delta_{uv}
                    =2(1+2\xi\partial_\xi)\partial_\eta,\qquad
             \xi=u+iv,\quad \eta=u-iv.
\]
In the full homogeneous polynomial space of degree \(q\) the kernel is just \(\mathbb C\xi^q\). Thus \(D_i\) is injective on the allowed trace space. The unique solution of (Z10) there at this value is \(f_0=\eta^q-\xi^q\), odd separately in \(u,v\).

If (Z10) were soluble for infinitely many distinct positive physical \(w\), choose a square maximal column minor of \(D_w\) nonzero at \(i\). Inverting those rows gives a rational candidate regular at \(i\), and the remaining rows must hold identically, since they hold at infinitely many \(w\). Put \(w=i(1+\epsilon)\) and write the resulting expansion \(f=f_0+\epsilon f_1+O(\epsilon^2)\). Because \(f_0\) is already two-dimensional harmonic, exactly
\[
           D_w f_0=q\big((2+\epsilon)\eta^{q-1}
                                          +\epsilon\xi^{q-1}\big).
\]
The target in (Z10) is \(2q(\eta+\epsilon(\xi+\eta)/2)^{q-1}\). Oddness in \(v\) forces the coefficients of \(\xi\eta^{q-1}\) and \(\xi^{q-1}\eta\) in \(f_1\) to be opposite, say \(c,-c\). Compare the \(\xi\eta^{q-2}\) and \(\xi^{q-1}\) terms in the first-order equation. As \(q>2\) these are distinct and give
\[
                    6(q-1)c=q(q-1),\qquad
                    2(2q-1)c=q .
\]
They are incompatible. Thus at least one remaining rational row has a nonzero numerator. Together with the exceptional minors and denominators this leaves only finitely many algebraic \(w\), completing the finiteness proof.

## 7. The first surviving order and a countertest

At \(q=6\) the directional test is particularly sharp. Here \(D_3(X,Y)=6(X^2-1)(Y^2-1)\). If \(X\ne1\), each of \(A_*,B_*\) must be one of \(0,1,-1\). The latter two would give a vanishing vertical component or a vanishing radial component, respectively. But \(A_*=B_*=0\) gives \(X=1\). Thus \(X=1\).

Write \(A_0=a_0^2,\ B_0=b_0^2\). The general allowable harmonic has the form
\[
 H_6=uv\{P u^4+Q u^2v^2+R v^4+D u^2s^2+E v^2s^2+F_0 s^4\},
\quad
 D=-10P-3Q,\quad E=-3Q-10R,\quad 2F_0=-D-E.
\]
The extreme and adjacent coefficients of (Z7) yield
\[
        (1+A_0-B_0)(D+2A_0 F_0)=0,\qquad
        (1+B_0-A_0)(E+2B_0 F_0)=0.
\]
For example write \(H_6=uv\,h(u^2,v^2,s^2)\). The coefficient of \(u^5\) gives \(h(1,0,A_0)=C b_0^4\). Subtract the required coefficient of \(u^4v\), using homogeneity \(h_1+A_0 h_3=2h\) at \((1,0,A_0)\). This leaves \(2a_0(B_0-1-A_0)h_3\) there. The other endpoint follows by swapping the two variables. Neither first factor can vanish since that would give \(\beta^2=1/2\) or \(\alpha^2=1/2\). If \(F_0=0\) then \(D=E=0\), which makes the left of (Z7) two-dimensional harmonic, impossible. Therefore \(A_0+B_0=1\). Substitution in \(8\alpha^2\beta^2=\alpha^2+\beta^2\) gives
\[
                     \alpha^2=\beta^2=1/4,\qquad \gamma^2=1/2.       \tag{Z11}
\]

The explicit polynomial
\[
       H_6=uv\left[s^4-(u^2+v^2)s^2-\frac3{20}(u^4+v^4)
                                              +\frac56 u^2v^2\right]
\]
is harmonic and satisfies (Z7) at \(a_0=b_0=1/\sqrt2\) with \(C=-8/5\), by substitution. As a check that the derivative condition suffices for the odd part of the polynomial, an odd-in-\(z\) harmonic is determined by its normal derivative on \(z=0\), by the coefficient recurrence in the harmonic equation. Thus this leading-jet test really can pass. It does not construct a true exterior, full walls, or an incident wave.

Since \(F_0\ne0\), the Hessian entry of the weak projection along the true seam, evaluated on the two normal vectors, has leading coefficient \(F_0\) at the fourth power of arclength from \(P\). This follows by differentiating \(H_6\) twice, inserting the first-order tangent of the seam and the constant leading frame. The ratio of weak to strong quadratic coefficients has a nonzero fourth derivative, with its first three derivatives zero. Its first derivative is thus nonzero throughout both punctured sides of a sufficiently small arc. Equation (60) of fold.md applied to the two quadratic coefficients wherever the twist is nonzero would force this ratio to be constant there. Hence the twist vanishes on a full arc in this particular case.

## 8. What remains

The conclusions require genuine projected nondecay at infinity for the two independent real phases, a shared two-wall jet and angular independence of the true odd correction. A standing incident \(i\sin z\) on a symmetric obstacle can have equatorial nodal arcs and a zero meridional trace along a physical wall. Neither isolated zeros of \(g\) nor such an arc alone contradicts physical scattering. The second wall supplies the two independent zero planes and the common critical seam used above. Finite odd harmonics were never invoked.

The argument leaves open vertical crossings satisfying (Z4), exceptional tilted directions at each allowed order, points where the crossing is tangent to the equator or does not lead quadratically, and nonzonal odd data. In particular (Z11) is not an impossibility, and the conclusion about a mean radius even in \(t\) uses an actual transverse equatorial crossing with nonzero quadratic part. No implication from half-turn symmetry alone to the zonal hypothesis is asserted.

## 9. Removing the quadratic assumption at a vertical tangent

There is a stronger conclusion at vertical crossings. We use only two transverse walls and a seam tangent to \(e_z\), keeping the actual half-turn match and arbitrary zonal inversion-odd data. **The seam cannot be even under \(Z\) to infinite order. The walls necessarily meet orthogonally along an arc, and the twist vanishes on that arc.** The horizontal quadratic coefficient can vanish at the crossing itself in this argument, but every real projection of that coefficient has finite even order along the seam.

Write the seam in the cylindrical chart of §2 as \(X=h(z)\), with \(X=(x,y)\) and \(h(0)=h'(0)=0\). The symbol \(h\) here is a horizontal two-vector. The shared one-sided complex jet and its full gradient vanish on this seam. Let \(\nu\) be the first nonzero order of \(h(z)-h(-z)\), provisionally allowing infinity. The full complex odd jet has finite first degree \(p\ge2\) by (Z1), with first homogeneous term \(c J_p(x,z)\), \(c\ne0\). On the seam its gradient has exact order \(p-1\), since the two-dimensional gradient of \(J_p\) is nonzero at \((0,1)\). On the other hand that gradient is \(O(z^\nu)\), by comparing the full zero gradients at the two actual seam points and using the displacement between their horizontal coordinates. This comparison uses Taylor jets only, so it asserts flatness if the displacement is flat. We conclude
\[
               3\le\nu\le p-1,\qquad \nu\text{ odd},\qquad
               h(z)-h(-z)=z^\nu d_0+O(z^{\nu+1}),\quad d_0\ne0.       \tag{Z12}
\]
In particular the original fixed great-circle seam of the graph with constant mean radius and difference proportional to \(u_1/(1+u_1^2)+\epsilon u_1^3u_3+\delta u_1^4u_2\) is excluded for all such odd zonal data if it has the stated regular seam. Its horizontal coordinates at either equatorial crossing are even in \(z\). This example does not use the quadratic assumption of §1.

Now let \(V\) be **any** nonzero real projection of the true field, and use its formal smooth jet. Form the two series
\[
        V_\pm(\xi,z)=V(h(\pm z)+z^\nu\xi,\ \pm z),
                     \qquad \xi\in\mathbb R^2 .
\]
Each has a first nonzero term \(z^L P_\pm(\xi)\) with the same \(L\), since substitution \(z\mapsto -z,\ \xi\mapsto-\xi\) interchanges them. Finiteness follows from finite boundary order and the injective change of formal variables, first translating by the seam and then scaling each horizontal variable by \(z^\nu\). Every coefficient at a fixed order is polynomial in \(\xi\). The polynomials \(P_\pm\) have neither a constant nor a linear term, by the vanishing of the value and gradient along the seam.

Both are harmonic for the horizontal Euclidean Laplacian. Indeed the horizontal second derivatives at fixed \(z\) lower the \(z\)-order by \(2\nu\), with limiting principal matrix the identity. A vertical derivative at fixed original horizontal point lowers order by at most \(\nu-1\). For the plus sign its transformed expression is
\[
     \partial_z-\left(z^{-\nu}h'(z)+\nu z^{-1}\xi\right)\cdot\nabla_\xi .
\]
Use \(h'(z)=O(z)\) and the analogous formula for the minus sign. The lower-order terms have strictly higher order than the leading horizontal Laplacian. Each \(P_\pm\) also vanishes on the **same two distinct lines** through zero, the horizontal tangents of the two sheets at the crossing. To see this, at each height parametrize a sheet by horizontal signed distance along its tangent at the seam, with origin at that seam point. Put the parameter equal to \(z^\nu l\). The resulting scaled point tends to \(l\) times the limiting tangent, and the zero formal trace gives the assertion for every \(l\). In particular every homogeneous piece of \(P_\pm\) vanishes on both lines.

In a common horizontal coordinate the difference is
\[
 V_+(\xi,z)-V_-\big(\xi+z^{-\nu}(h(z)-h(-z)),z\big)
              =2G_V(h(z)+z^\nu\xi,z),                                \tag{Z13}
\]
where \(G_V\) denotes the projected odd part. Its right side either vanishes formally or has an initial term **of degree at most one in \(\xi\)**. Indeed if its first ordinary degree is \(j\), the leading ordinary polynomial is a nonzero multiple of \(J_j\). For odd \(j\) its evaluation at \((0,1)\) is nonzero and gives a constant at order \(j\). For even \(j\) its horizontal derivative at \((0,1)\) is nonzero and supplies a linear term at order \(j-1+\nu\), possibly preceded by a constant. Terms of degree \(l\ge2\) in \(\xi\) occur no earlier than \(j+l(\nu-1)>j-1+\nu\), by Taylor differentiation and \(h(z)=O(z^2)\). Thus \(P_+(\xi)-P_-(\xi+d_0)\) is at most affine, possibly zero.

Let \(M\) be the largest degree of the two polynomials. If \(M>2\), their top homogeneous components must coincide, say with \(H\). In degree \(M-1\) the difference of their unshifted homogeneous components must then equal \(d_0\cdot\nabla H\). This derivative is a nonzero harmonic homogeneous polynomial since \(d_0\ne0\) and \(M>1\). It would have to vanish on the same two lines as \(H\). Two distinct lines cannot both be zeros of nonzero planar harmonic polynomials of consecutive positive degrees. In fact for the angle \(\theta_0\in(0,\pi)\) between them one would need both \(M\theta_0\) and \((M-1)\theta_0\) to be integer multiples of \(\pi\). Therefore \(M=2\). The polynomials are equal nonzero harmonic quadratics with nondegenerate Hessian, and the difference after translation has a nonzero linear part. In particular \(G_V\) cannot vanish formally or start at odd degree, and for some finite even \(j\) it satisfies
\[
                     L=j-1+\nu,\qquad L-2\nu=j-1-\nu\ge0.          \tag{Z14}
\]

The two lines are orthogonal by the quadratic just proved. More precisely the horizontal Hessian of \(V\) evaluated along the seam has first Taylor term of order \(L-2\nu\) with nonzero coefficient proportional to the Hessian of \(P_+\). This order is even by (Z14). Thus for a punctured arc the actual full Hessian is nonzero. There the common tangent planes are orthogonal by harmonicity and both zero traces, and the same holds at the crossing by continuity. The scalar quadratic coefficient in a smooth wall-normal frame has the same order as the horizontal Hessian since the two normals are horizontal at zero.

Apply this to the complex pair by choosing one real projection with the smallest order of its scalar coefficient, and then the independent projection cancelling that initial real coefficient. The latter has a strictly greater finite even order by the argument for every projection. The quotient therefore varies with a nonzero first derivative on both punctured sides of some smaller arc, by the smooth Taylor expansions and the nonzero first term of positive order. Equation (60) of fold.md forces the twist to vanish there, and then at the crossing by continuity. The argument neither evaluates physical fields inside the material nor assumes analyticity of a smooth seam.

## 10. Transverse right-angle crossings without prescribing the order

At a nonvertical equatorial crossing transverse to the plane, suppose the intersection has right angle along an open arc, and the twist is nonzero at the crossing point. Use (60) on the resulting open twisted subarc. Every real projection has a first transverse term of even degree \(m\ge2\) whose coefficient is nonzero at the point. Its first full Taylor polynomial is then a harmonic homogeneous polynomial depending only on the normal-plane coordinates \(u,v\), by identical vanishing of the lower transverse coefficients on the arc. Since \(\tau_z\ne0\), setting \(z=0\) identifies \(u,v\) linearly with the horizontal variables. The derivative \(D_z\) of the leading term restricted to this plane is a nonzero two-dimensional harmonic polynomial **in \(u,v\)** since the tangent is not vertical. But (Z2) requires it to be a scalar times the \((m-1)\)-st power of a real linear form. This is impossible for \(m>2\). Thus each projection would have to be quadratic, impossible since the space of harmonic quadratics vanishing on the two tangent planes is one-dimensional while the two physical real projections are independent. Together with §9 this excludes nonzero twist at a transverse equatorial meeting of a right-angle arc without a quadratic assumption.

For precision, the remaining cases listed in §8 are narrowed by §§9–10. The vertical case requires a genuinely changing horizontal position under reflection and a whole untwisted arc. A higher-order nonvertical crossing is still not generally excluded. No bound on the unrestricted even angular data is obtained here.
