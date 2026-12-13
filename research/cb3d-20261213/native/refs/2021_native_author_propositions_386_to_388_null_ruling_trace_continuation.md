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
