# Branched traces at complex null lines of the measured continuation sphere

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Use only the outgoing scattered germ determined at infinity by the one given FF4 and the known prescribed plane. Fix any real centre \(c\) and write \(R=\mathcal R(c)\) for the infimum of real exterior continuation radii in Proposition 388 below. Take \(R>0\) and a real failure of continuation \(y=c+Rn\) on the limiting sphere. At almost every centre there is exactly one such failure. For some unit \(v\perp n\) there is the following exclusion at **every** point and on both determinations of
\[
              y+\tfrac b2(n+i v),\qquad |R+b|>R.                     \tag{1}
\]
Use \(a=(Z-y)\cdot(n+i v),\ b=(Z-y)\cdot(n-i v)\), with \(z\) the remaining orthogonal coordinate, and shift the \(b\) coordinate of the selected point to zero.

* A smooth complex analytic hypersurface germ through that point **noncharacteristic for Helmholtz** and not containing the germ of the line cannot have a holomorphically extendible Dirichlet trace of the measured total on the adjoining side. Even agreement with a holomorphic germ on relatively open pieces of that surface arbitrarily close to the point suffices for this exclusion. In particular a zero sheet with such an approach is impossible. This covers arbitrary finite order of tangency to the null line.
* There is also an exclusion for singular and characteristic hypersurfaces finite over \((a,z)\). Let the reduced Weierstrass polynomial \(P(a,z,b)\), monic in \(b\), satisfy \(P(0,0,b)=b^l\), \(l\ge1\), and write its discriminant as \(\Delta=a^j D(a,z)\), removing the full power of \(a\), using discriminant 1 for degree one. If the lowest weight part of \(D\), with weights 2 on \(a\) and 1 on \(z\), is a single pure \(z\) power with nonzero coefficient (including a constant), no holomorphic germ can give the trace on **all** roots on the adjoining side.

Here the side refers to the local wedge \(\Re a>C((\Im a)^2+|z|^2)\) with a fixed full small \(b\)-disk, for a sufficiently large fixed \(C\), as supplied by the continuation sphere. Holomorphic trace means restriction of a holomorphic germ of the ambient variables. Conversely if at a given \(y\) and for each \(v\) any one of the indicated traces exists somewhere on (1) on one determination, the real solution continues through \(y\). This is an obstruction on continuations of actual data. It does not assert that competing walls always supply such traces or that the unbounded fluid sees a hidden component.

## Proof

We give the local argument first, then include the underlying sphere and propagation arguments for completeness.

### A parabolic scaling for all the nearby branches

Let \(U\) be holomorphic on the wedge at zero just described and solve \(4U_{ab}+U_{zz}+k^2U=0\). No bounds are imposed at its edge. Suppose \(U=f(a,z,b)\) for a holomorphic germ \(f\) on all the roots of \(P\) in that wedge, under the indicated discriminant condition. We prove ambient extension.

Fix a small \(\rho>0\) so that at \(a=\delta>0,\ |z|\le 3\rho\sqrt\delta\) the wedge is available for every small \(\delta>0\). Choose \(q=l!\) and set
\[
                       a=\delta T^q,\qquad z=\sqrt\delta\,Z .
\]
On \(0<|T|<4,\ \rho/2<|Z|<2\rho\) all roots are simple for small \(\delta\). Indeed after extracting \(a^j\), division of \(D\) by \((\sqrt\delta)^d\), \(d\) the lowest weight, leaves a nonzero constant times \(Z^d\) plus \(O(\sqrt\delta)\) uniformly. All roots tend uniformly to zero as \(\delta\to0\) even on the closed scaled set, by the defining polynomial at the origin. Fix any \(Z_0\) on \(|Z|=\rho\) and take a disk of fixed radius \(\rho/4\) there. The roots split as holomorphic functions \(b=\beta_i(T,Z)\) on the \(T\)-disk times this \(Z\)-disk. On the punctured product the only possible monodromy generator comes from going around \(T=0\); in the original \(a\)-variable this makes \(q\) turns and kills the permutation on \(l\) letters. Boundedness gives removable extension at \(T=0\), for example by the Laurent integral with \(Z\) as parameter. All fixed derivatives on slightly smaller polydisks tend uniformly to zero by Cauchy's estimates. We need not glue these root choices around the \(Z\)-circle.

Choose one of these roots \(\beta\). Fix a small number \(\sigma>0\) independent of \(\delta\), using a \(b\)-disk substantially larger than \(4\sigma\) in the original wedge. Set \(b=\beta(T,Z)+\sigma\xi\), write \(W(T,\xi,Z)=U(\delta T^q,\beta+\sigma\xi,\sqrt\delta Z)\), and denote \(V=W_\xi\), \(I V=\int_0^\xi V(T,\eta,Z)d\eta\). Initially at \(T\) near 1 one has
\[
                 W=g+I V,\qquad
           g(T,Z)=f(\delta T^q,\sqrt\delta Z,\beta(T,Z)).
\]
In \(g\) the ordering of the arguments of \(f\) is \(a,z,b\). The equation at fixed original \(b\), multiplied by \(\delta qT^{q-1}\), gives
\[
 V_T=\frac{\beta_T}{\sigma} V_\xi
 -\frac{qT^{q-1}\sigma}{4}
 \left\{(\partial_Z^2+\delta k^2)(g+I V)
     -2\frac{\beta_Z}{\sigma}V_Z-\frac{\beta_{ZZ}}{\sigma}V
                         +\frac{\beta_Z^2}{\sigma^2}V_\xi\right\}.      \tag{2}
\]
We check that the initial data at \(T=1\) give a holomorphic solution extending over the whole unit \(T\)-circle and zero, on uniform smaller spatial disks. The important feature is that all coefficients multiplying unknowns and their derivatives can be made arbitrarily small, first by shrinking \(\sigma\), then by taking \(\delta\) small relative to \(\sigma\).

Here are details of the majorant. Use \(t=T-1,\ \zeta=Z-Z_0,\ s=\xi+\zeta\) as formal positive-coefficient variables. Work on \(|t|\le 5/2,\ |\zeta|\le r_0\) for a fixed sufficiently small \(r_0>0\). Cauchy majorization gives each coefficient multiplying an unknown term in (2) a majorant
\[
                 \epsilon_1(1-t/(5/2))^{-1}(1-s/r_0)^{-1},
\]
where \(\epsilon_1\) can be made arbitrarily small as just explained. The inhomogeneous term has the same majorant with some finite constant instead. The initial data are majorized by \(M/(1-s/r_1)\) for a fixed \(0<r_1<\min(1,r_0/2)\) and finite \(M\) which may depend on \(\delta\). For fixed \(2<r_2<5/2\) take
\[
                            V_*=\frac{M}{1-t/r_2-s/r_1}.
\]
Each spatial derivative of first order is majorized by \((V_*)_s\); the integrated second derivative is also, since
\(\int_0^\xi (V_*)_{ss}(t,\eta+\zeta)d\eta=(V_*)_s(t,s)-(V_*)_s(t,\zeta)\)
coefficientwise. Both \(V_*\) and its \(\xi\)-integral are majorized by \((V_*)_s\). Multiplication of this last majorant by the two geometric factors costs at most
\((1-r_2/(5/2))^{-1}(1-r_1/r_0)^{-1}\)
by termwise shifting (the multinomial coefficients of the derivative increase in both indices). As \((V_*)_t=(r_1/r_2)(V_*)_s\), choose \(\epsilon_1\) sufficiently small, and enlarge \(M\) to absorb the inhomogeneous term. Induction on powers of \(t\) in (2) proves convergence for \(|t|/r_2+(|\xi|+|\zeta|)/r_1<1\). Analytic uniqueness by the same recurrence gives agreement near the starting data. The estimate is independent of the size of the original solution.

Undo the \(\xi\)-change and use \(W=g+I V\). Since all the roots are uniformly small compared with \(\sigma\), the result is holomorphic for \(|T|<1+\eta\) on fixed smaller \(b,Z\)-disks around \(0,Z_0\), respectively, for some \(\eta>0\). Indeed choose \(2+\eta<r_2\) and reserve positive spatial radii. We use the same radii and sufficiently small \(\delta\) for a finite cover of the \(Z\)-circle. For each such chart the original trace identities for all the \(\beta_i\) persist on this product by identity from \(T\) near 1. At fixed \(b\) denote the extended solution there by \(H(T,b,Z)\).

It descends through \(a=\delta T^q\). For a \(q\)-th root of unity \(\omega\), the difference \(J=H(T,b,Z)-H(\omega T,b,Z)\) has zero value at \(T=0\), vanishes on every \(\beta_i\) by permutation of the roots, and solves
\[
             4J_{Tb}=-q T^{q-1}(\partial_Z^2+\delta k^2)J .
\]
If its first nonzero term were \(T^p J_p\) with \(p>0\), then \(\partial_b J_p=0\). Evaluation on even one root at \(T=0\) would force \(J_p=0\). Thus the descended extensions are holomorphic for \(|a|<\delta(1+\eta)^q\) on the stated \(b,Z\)-disks, and agree with the old values near \(a=\delta\). Chart extensions agree on overlaps by identity. Integrating around \(|Z|=\rho\) with the Cauchy kernel in \(Z\) now gives the full disk for \(Z\), on the same \(a\) and \(b\) neighborhoods. For \(a\) near \(\delta\) it gives the actual \(U\), since the old slice contains the closed disk. The overlap with the original wedge in these smaller product coordinates is connected by convexity. This proves ambient extension.

### Smooth noncharacteristic sheets

For a local reduced defining function \(G\) the symbol is \(4G_aG_b+G_z^2\). If \(G_b\ne0\), a single graph applies and the discriminant is 1. If \(G_b=0\) and the symbol is nonzero, \(G_z\ne0\), so write the graph \(z=\psi(a,b)\). Not containing the line means that \(\psi(0,b)\) has a finite order \(l\ge2\). Prepare \(\psi(a,b)-z\) in \(b\). At bounded \(A,Z\) with \(|Z|\) bounded away from zero, take \(a=\delta A,\ z=\sqrt\delta Z,\ b=\delta^{1/(2l)}B'\). Division of the graph equation by \(\sqrt\delta\) gives \(C' (B')^l-Z+o(1)\), \(C'\ne0\), on bounded \(B'\) disks uniformly. The limiting \(l\) roots are separated and simple. The prepared discriminant divided by \(\delta^{(l-1)/2}\) therefore tends to a nonzero constant times \(Z^{l-1}\), by the squared product of root differences. This is precisely the lowest-weight condition: each lower-weight coefficient polynomial would have to vanish on the open scaled sets. In particular no factor of \(a\) is present.

Agreement on relatively open pieces approaching the point suffices here. On the graph \(z=\psi(a,b)\) the wedge inequality becomes
\[
        \Re a>C((\Im a)^2+|\psi(a,b)|^2).
\]
Near zero the difference of its sides has strictly positive derivative in \(\Re a\), since \(\psi(0,0)=0\). Choose a fixed small positive top value for \(\Re a\), then small \(|b|,|\Im a|\) so the entire top slice satisfies the inequality and the graph stays in the chart. In the resulting small box the part on the wedge side is connected by vertical segments to the top slice. Identity on that part gives agreement on all sufficiently near roots. The case \(G_b\ne0\) is the ordinary graph over the connected wedge after shrinking. Thus the extension already proved applies.

### Passage to the measured sphere

We include Propositions 386–388 with their proofs. They prove the single-graph version and the determination of all the ambient neighborhoods and signs needed here. Apply the local extension just proved in place of the single-graph implication at any of the indicated points. Proposition 387 propagates the resulting ambient extension and reconstructs at the real sphere, and Proposition 388 then gives exactly the exclusions and converse in the statement.


# Proposition 386. One holomorphic trace across a complex null ruling suffices for ambient continuation

## statement

In complex Cartesian coordinates \(a=x_1+i x_2,\ b=x_1-i x_2,\ z=x_3\) allow arbitrary translations. Suppose \(U\) satisfies
\[
                      4U_{ab}+U_{zz}+k^2U=0
\]
holomorphically near \(a=z=0,\ b=b_0\) on the side
\[
                  \Re a>C\big((\Im a)^2+|z|^2\big),                  \tag{386.1}
\]
with a fixed open \(b\)-disk and fixed small coordinate bounds. There are **no bounds** assumed towards the edge. If \(\beta(a,z)\) and \(f(a,z)\) are holomorphic germs at zero with \(\beta(0,0)=b_0\) and
\[
                    U(a,\beta(a,z),z)=f(a,z)
\]
on the indicated side, then \(U\) extends holomorphically across \((0,b_0,0)\). In particular the trace can be identically zero. Neither a transverse conormal derivative of \(U\) nor a second independent zero is required. The transversality here is of the prescribed analytic graph to the null line.

## proof

Write \(\xi=b-\beta(a,z)\), \(W(a,\xi,z)=U(a,\xi+\beta(a,z),z)\), \(v=W_\xi\). Write \(I v=\int_0^\xi v(a,\eta,z)\,d\eta\), so \(W=f+I v\). The equation becomes
\[
 v_a=(\beta_a-\beta_z^2/4)v_\xi
       +\tfrac12\beta_z v_z+\tfrac14\beta_{zz}v
       -\tfrac14(\partial_z^2+k^2)I v
       -\tfrac14(f_{zz}+k^2 f).                                    \tag{386.2}
\]
This is an evolution in \(a\) with all coefficients analytic on a fixed polydisk, including the prescribed term.

Center at \(a=\delta>0\), sufficiently small, and put \(t=a-\delta\). There is a fixed \(c>0\) such that the initial data \(v(\delta,\xi,z)\) are holomorphic on \(|\xi|,|z|\le2r,\ r=c\sqrt\delta\), by (386.1). Their bounds may depend arbitrarily on \(\delta\). We show the time radius of the Taylor solution is at least \(r/K\) at \(\xi=z=0\) with a fixed \(K\).

Use coefficientwise majorants, replacing each coefficient by its modulus. With \(s=\xi+z\), the initial data are majorized by \(M/(1-s/r)\) for some \(M=M(\delta)\ge1\) by Cauchy estimates. For a positive-coefficient series \(V(t,s)\) majorizing \(v\), the two first derivatives in \(\xi,z\) are majorized by \(V_s\). Crucially, \(I\partial_z^2 v\) is majorized by \(V_s\) as well, since
\[
          \int_0^\xi V_{ss}(t,\eta+z)\,d\eta
                           =V_s(t,\xi+z)-V_s(t,z).
\]
The series \(I V\) is bounded coefficientwise by \(sV\). Thus a majorant for the right side of (386.2) is
\[
                \frac{C_1}{1-(t+s)/r_0}(1+V+V_s)
\]
for fixed \(C_1,r_0>0\), by shrinking the fixed coefficient polydisk and enlarging \(C_1\) for the factor \(s\).

Take \(V=M/(1-(K t+s)/r)\) with \(K\ge1\) and \(r<\min(1,r_0/2)\). Then \(1,V\) are each bounded coefficientwise by \(V_s\). Multiplying \(V_s\) by the displayed geometric factor without \(C_1\) costs a factor at most two: replace \(t+s\) by \(K t+s\) and use \(\sum_{j\ge0}(r/r_0)^j\le2\) in the single variable. Choosing \(K\ge6 C_1\) gives \(V_t=K V_s\) dominating the full right side. Induction on the powers of \(t\) in (386.2) proves convergence for \(K|t|+|\xi|+|z|<r\). This radius does not depend on \(M\).

The convergent Taylor solution is the old one near the initial point by the differential recurrence. For small \(\delta\), \(K\delta<r/2\). The new region contains the endpoint and a neighborhood, and agrees with the old solution along the intervening positive real \(a\)-segment. In the shifted coordinates the overlap with (386.1) in sufficiently small coordinate bounds is connected, by convexity after using a uniform small \(\xi\)-disk. Recover \(W=f+Iv\) and undo the change. This proves the assertion.

# Proposition 387. Exact recovery of real continuation from traces on the complex rulings of a sphere

## statement

Let \(s\) be an outgoing Helmholtz germ at infinity, continued as a single-valued solution on \(|x-c|>R\), \(R>0\). One can add any entire Helmholtz field, in particular the prescribed plane, and denote the result by \(U\). Fix \(y=c+Rn\), \(n\) real unit. For \(v\) any real unit vector perpendicular to \(n\), consider the full portion of a complex line
\[
                  Z=y+\tfrac b2(n+i v),\qquad |R+b|>R.                \tag{387.1}
\]
Write \(a=(Z-y)\cdot(n+i v),\ b=(Z-y)\cdot(n-i v)\), and \(z\) for the third orthogonal coordinate relative to \(y\). The two determinations on the adjoining outside are marked by \(\rho^2=(Z-c)^2\), as specified in the proof.

The following are equivalent.

1. \(U\) continues analytically as a real-space Helmholtz solution through \(y\).
2. For each \(v\), at some point of (387.1) on at least one determination, there is a graph \(b=\beta(a,z)\) holomorphic across \((a,z)=(0,0)\) on which the trace of \(U\) from the adjoining outside is holomorphic through zero.
3. \(U\) on **both** determinations continues as an ambient holomorphic field through **every** point of (387.1), for every \(v\).

Thus at a real obstruction there is a direction \(v\) where even one analytic Dirichlet trace transverse to this line, anywhere on its entire indicated part, is impossible.

## proof

Translate to \(c=0\). Let \(m(Z)\) be the minimum distance to the origin on the real characteristic circle
\(\{x\in\mathbb R^3:(Z-x)^2=0\}\), using the singleton for real \(Z\). Direct minimization in the plane perpendicular to \(\Im Z\) gives
\[
           m(Z)^2=|Z|^2-\sqrt{|Z|^4-|Z^2|^2}.
\]
For \(m(Z)>R\) use any concentric sphere of radius \(R'\) strictly between these numbers to represent the outgoing part by the real exterior Green formula. Each kernel distance root is specified by its value \(\rho\) at the origin and continuation in the whole real ball of radius \(R'\), which is simply connected and free of zeros. This gives a holomorphic germ in \(Z\) because the ball is compact, and the integral is independent of the chosen intermediate sphere by Green's identity in the intervening annulus. At a real exterior point the positive choice gives the original \(U\). No growth or boundary values at the radius \(R\) are needed.

On \(z=0\), \(m=\min(|R+a|,|R+b|)\). Along any compact path of (387.1), the smaller value at \(a=0\) is strictly separated. The formula for \(m^2\) then gives \(m\ge |R+a|-C_0|z|^2\) nearby, since the two squared quantities in it have no linear term in the third coordinate. This gives a common neighborhood of the form (386.1) for the exterior determinations. Proposition 386 gives local ambient continuation at the point supplied in condition 2.

We give the propagation along (387.1) explicitly, following the characteristic integration argument in the earlier native record 39-postcut. On a compact lifted path of \(b\)'s there is a fixed disk size in \(b\) and \(h>0\) such that the old fields at \(a=\delta>0\) are holomorphic in those disks for \(|z|\le2h\sqrt\delta\) for all sufficiently small \(\delta\). If continuation is known at \(b_0\), choose \(\delta\) so small that the data there extend to \(|a-\delta|\le2\delta,\ |z|\le 2h\sqrt\delta\). Write
\[
 G=U(\delta,b,z)+U(a,b_0,z)-U(\delta,b_0,z),\qquad
 {\cal T}=-(\partial_z^2+k^2)/4 .
\]
With \(I_a,I_b\) integrations from \(\delta,b_0\), respectively, the series
\[
               \sum_{j\ge0}{\cal T}^j I_a^j I_b^j G
\]
solves the equation with these data. In fact, for \(r=h\sqrt\delta\) and \(|z|\le r\), Cauchy estimates for \({\cal T}^j\) on the \(2r\)-disk cost at most
\(4^{-j}(2j)!\, r^{-2j}(1+k^2r^2)^j\).
Integration contributes \((|a-\delta||b-b_0|)^j/(j!)^2\). Hence the series converges on \(|a-\delta|<2\delta\) for a fixed sufficiently small step in \(b\) independent of \(\delta\). Uniqueness by the integrated Taylor recurrence gives agreement near the initial data and then on the old side. A finite chain of these steps, allowing smaller \(\delta\) at each one, transports continuation along the path. The lifted \(b\)-region is connected: \(\rho^2=R(R+b)\) and \(|\rho|>R\) parametrize it. Thus continuation at one point on one determination suffices for this \(v\) on both determinations.

If condition 1 holds, all directions have ambient continuation near \(b=0\) at small positive \(b\) on the original determination by complexification at \(y\), with agreement from the outside by identity. This gives condition 2, and the preceding argument proves 2 implies 3.

To prove the converse use coordinates \((x_1,x')\) along and perpendicular to \(n\), with \(y=(R,0)\). Fix \(\lambda>0\). For \(|\omega'|\le1\), the complex points
\[
                      (R+\lambda,i\lambda\omega')
\]
have \(m=R+\lambda-\lambda|\omega'|\). The interior of the disk is on the known exterior determination and the rim is covered by condition 3 with \(b=2\lambda\). The extension germs agree with the disk from that side. They give uniform neighborhoods of evaluation for values and first derivatives over the closed disk by compactness. Equivalently one may take finitely many small charts and a partition on the parameter disk, choosing the branches reached from the interior. At every chart the determination agrees for a sufficiently small positive outward displacement of the disk.

For real \(x=(x_1,x')\) close to \(y\) with \(x_1>R\), consider in three real auxiliary variables \(p=(p',p_3)\) the wave
\[
               W(t,p)=e^{ikp_3}U(x_1+\lambda-t,x'+i p').
\]
It satisfies \(W_{tt}=\Delta_p W\) on the backward cone of \((\lambda,0)\) from \(t=0\), since \(|p'|\le\lambda-t\) there and every corresponding characteristic circle has first coordinate at least \(x_1\). The determination is obtained by increasing the imaginary part continuously from zero. If \({\rm Av}\) denotes normalized sphere average, the spherical mean formula gives
\[
 \begin{split}
 U(x)={\rm Av}_{|\omega|=1}\, e^{ik\lambda\omega_3}
 \big[&(1+ik\lambda\omega_3)U
            +i\lambda\omega'\cdot\nabla' U-\lambda\partial_1 U\big]
                      (x_1+\lambda,x'+i\lambda\omega').             \tag{387.2}
 \end{split}
\]
Indeed the radius times the spherical average solves the one-dimensional wave equation by the divergence theorem and has odd extension in radius. The one-dimensional formula differentiated at radius zero gives the average of \(W(0,\lambda\omega)+\lambda\omega\cdot\nabla_pW(0,\lambda\omega)+\lambda W_t(0,\lambda\omega)\), as displayed. The right side is holomorphic in \(x\) near \(y\) by the uniform neighborhoods just established, and equals the real field on an exterior open set. This proves 1.

# Proposition 388. A data-determined family of forbidden traces for all original realizers, with a converse test

## statement

For the one prescribed FF4 let \(\mathcal R(c)\) be the infimum over \(r>0\) such that the measured outgoing germ has a single-valued Helmholtz continuation on the entire real exterior of \(\bar B(c,r)\). The following assertions hold without compact-source assumptions beyond the original experiment.

* The infimum gives a solution on the strict exterior of the limiting ball. The function is 1-Lipschitz, positive except possibly at one center, and
\[
           \mathcal R(c)\le\max_{x\in\partial D}|x-c|
\]
for every realizer \(D\). If \(\mathcal R(c)>0\), the sphere has at least one real failure of continuation.
* At **each** such real failure \(y=c+\mathcal R(c)n\), the entire lifted portion (387.1) for some \(v\) admits no single holomorphic transverse trace of the measured total. For the reflected conjugate the conclusion holds with \(-v\). This excludes a transverse analytic extension of any zero sheet along which the measured total on the specified side vanishes. It also excludes traces of nonzero holomorphic functions. Conversely if at each point on the sphere and for every \(v\) any one such trace is available, the measured field continues to an exterior with strictly smaller radius.
* For almost every center there is exactly one real failure \(y\), and its location is given by
\[
                    y=c-\mathcal R(c)\nabla\mathcal R(c).
\]
In fact this formula holds at every point of differentiability with \(\mathcal R(c)>0\).

Only equations on the actual exterior determination or its specified continuation are being tested. At a real point outside the ball, a realizer gives this determination whenever the point is accessible from infinity through its own fluid outside that ball. No access is inferred in a hidden joint component.

## proof

The outgoing germ is fixed by the FF4 by Rellich. Solutions on concentric strict exteriors agree by continuation on their overlap. This glues them on the strict exterior of the limiting ball. Enclosing a realizing body gives the upper bound. Ball inclusion gives \(\mathcal R(c')\le\mathcal R(c)+|c'-c|\), and then the Lipschitz assertion by symmetry.

In fact the intersection of the exteriors of any two closed balls in three dimensions is connected. From any of its points take a ray perpendicular to both center displacements, increasing both squared distances, to join a large exterior. Thus the two measured solutions for these balls agree everywhere in the intersection. The same argument holds for radius zero. If two distinct centers have radius zero, the solutions on the respective punctured spaces glue to a global outgoing solution. The latter vanishes by whole-space uniqueness, impossible since the original incident wave is nowhere zero on the nonempty hard wall.

If the sphere of positive limiting radius admitted real continuation at all points, compactness would give a full collar of continuation. To see the gluing explicitly, take small real balls at the spherical points, retaining on each the exterior germ. By a finite subcover and shrinking, there is a uniform radius \(r_0>0\) for which every point on the sphere has a continuation in a ball of radius \(4r_0\) centered there, agreeing with the germ on nearby points immediately outside. Such agreement holds on the entire exterior part of this small ball by connectivity. When balls of radius \(r_0\) overlap the larger balls have a connected convex intersection containing an exterior open set near one center, so their solutions agree. The resulting collar contradicts minimality. Apply Proposition 387 to each failure, adding the prescribed plane, which is entire, and conjugate the coordinates for the other sign. The collar argument gives the converse as well.

Finally, fix a real failure \(y\). Every closed limiting ball at another center \(c'\) contains \(y\), since otherwise agreement on the joint ball exterior supplies continuation through \(y\). Hence \(\mathcal R(c')\ge |c'-y|\), with equality at \(c\). At a differentiability point the two gradients there are identical, giving the formula. The almost-everywhere assertion follows from the almost-everywhere differentiability of Lipschitz functions on Euclidean space.
