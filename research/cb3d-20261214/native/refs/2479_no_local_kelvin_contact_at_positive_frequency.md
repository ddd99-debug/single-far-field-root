# No local Kelvin contact at positive frequency

## Statement

Let \(L=\Delta+k^2\) in three real dimensions with \(k>0\). On an open spherical annulus \(a<|y|<b\) centered at zero put \(I y=c^2 y/|y|^2\), \(c>0\). Suppose a smooth complex kernel \(K(x,y)\) is defined on a neighborhood of the graph \(x=Iy\) with the graph deleted, and satisfies \(L_x K=L_y K=0\) there. Then it extends smoothly across the graph, still solving both equations. No growth condition near the graph is imposed.

This rules out a proposed two-wall Green test based on a movable Kelvin pole, even allowing an analytic functional of unbounded differential order there. It does not exclude a kernel with additional ray singularities, a volume defect, or a kernel defined over only an angular patch. It gives no conclusion about existence of a second physical zero wall.

## Proof

Rescale to \(c=1\), with a corresponding positive wave number still written \(k\). Define a local map \(T\) from solution germs at \(Iy\) to solutions near \(y\) by
\[
 Tf(y)=\int_{|x-Iy|=\rho} (K(x,y)\partial_n f(x)-f(x)\partial_n K(x,y))\,dS_x.
\]
One can fix the sphere for nearby evaluations in \(y\), by Green's identity. In particular the map sends solutions to solutions and its value and first derivatives at a point are bounded by a constant times the \(C^1\) norm on an arbitrarily small fixed sphere at the input point. The same statements hold for any higher derivatives. Families of analytic germs with parameters may be differentiated under this integral. They also hold after input and output differentiation by constant coefficient operators, and after averaging the conjugates of any of these maps under simultaneous rotations. For the latter assertion use compactness of rotations over a smaller closed subannulus and choose the same sphere radius throughout an orbit.

First prove that any such rotation equivariant map vanishes. Write \(t=\log|y|\), \(\omega=y/|y|\), and use the same angular coordinate and \(t=-\log |x|\) at the input. Strip the factor \(r^{-1/2}\) from both fields, where \(r\) is their respective physical radius. The two equations are
\[
 (\partial_t^2+\Delta_{S^2}-1/4+k^2 e^{2\sigma t})w=0,\qquad
 \sigma=-1\ \text{at input},\quad \sigma=1\ \text{at output}.
\]
For complex \(z\) use a zonal angular germ at the north pole with value one there and eigenvalue \(1/4-z^2\). Explicitly at polar angle \(\theta\) it is
\[
 P_z(\theta)=\sum_{m\ge0}
 \frac{(1/2-z)_m(1/2+z)_m}{(m!)^2}\sin^{2m}(\theta/2),
\]
with rising factorials. Substitution in the Legendre equation verifies this formula. On sufficiently small real caps its value and first derivatives are \(O_\epsilon(e^{\epsilon |z|})\) for any chosen \(\epsilon>0\). Indeed the absolute majorant with \(s=\sin(\theta/2)\) is bounded by
\((\sum_{m\ge0}(1/2+|z|)_m s^m/m!)^2=(1-s)^{-1-2|z|}\);
slightly enlarge the cap to bound derivatives. Equivariance on germs allows differentiation with respect to small rotations, so the map commutes with the angular Laplacian, the sum of squares of the three infinitesimal rotations. Its output on a radial factor times \(P_z\) remains zonal with the same eigenvalue and hence has the same angular factor by the series recurrence.

At each fixed \(t\) the map therefore induces a matrix \(D(t,z)\) on radial Cauchy vectors \((v,v')\) for
\[
 v''=(z^2-k^2e^{2\sigma t})v.
\]
The matrix takes input trajectories to output trajectories throughout the interval in \(t\). It is even and entire in \(z\) with entries \(O_{t,\epsilon}(e^{\epsilon |z|})\) for every \(\epsilon>0\). To see this, prescribe the two unit Cauchy vectors at the chosen \(t\), and apply the small-sphere bounds above. On a real interval of length \(2h\) about \(t\) the input radial solutions and derivatives are bounded by \(C_t(1+|z|)e^{C_t(1+|z|)h}\) by the first order system for \((v,v'/(1+|z|))\). Both \(h\) and angular cap size can be made arbitrarily small.

Write \(V_\sigma(t,z)\) for the Cauchy vector of
\[
 e^{zt}\sum_{m\ge0}\frac{(-k^2e^{2\sigma t}/4)^m}{m!(1+\sigma z)_m}.
\]
Direct substitution proves the equation. Together with \(V_\sigma(t,-z)\) it gives determinant \(-2z\), as seen at the end \(\sigma t\to-\infty\) after canceling exponential factors. Away from disks of radius \(1/4\) about the integers the vectors are \(O_t((1+|z|)e^{t\Re z})\), since each rising factorial factor is bounded below by \(1/4\) in modulus. At \(z=n=1,2,\ldots\) the vector \(V_-(t,z)\) has a simple pole with residue
\[
 c_n V_-(t,-n),\qquad c_n=(k^2/4)^n/((n-1)!n!)\ne0.
\]
Exactly the same formula holds for \(V_+(t,-z)\) with residue \(c_n V_+(t,n)\). These follow by shifting the summation index by \(n\).

Write, suppressing \(t\),
\[
 D(z)V_-(z)=A(z)V_+(z)+B(z)V_+(-z).
\]
The coefficients are meromorphic and independent of \(t\), by uniqueness of the output radial equation. The determinant formula for \(B\) involves \(V_+(z)\) and \(D(z)V_-(z)\). Thus \(B\) has at most simple poles at the integers including zero, and off the disks
\[
 |B(z)|\le C_{t,\epsilon}\exp(2t\Re z+\epsilon |z|).
\]
Choose \(t_0\) strictly inside the interval. The entire function
\(\sin(\pi z)e^{-2t_0 z}B(z)\) is of finite exponential type and decays exponentially in both directions on the real axis. Indeed take two fixed \(t\)'s on opposite sides of \(t_0\) in the bound, extending bounds through the disks by maximum modulus. An entire function with these properties vanishes. By the \(L^2\) Paley–Wiener theorem its Fourier transform on the real line is compactly supported and by exponential decay that transform is analytic on a strip. Thus \(B=0\).

Now \(D(z)V_-(-z)=A(-z)V_+(-z)\). At \(n>0\) the left side is regular and the output vector has a nonzero pole, hence \(A(-n)=0\) with \(A\) regular there. Taking the residue in the original equation shows \(D(n)c_n V_-(-n)=0\), so \(A\) is regular at \(n\) as well. At zero there can at most be a simple pole by the determinant formula. The same formula gives \(zA(z)=O_\epsilon(e^{\epsilon |z|})\) off the disks and hence everywhere. Jensen's formula forces this entire function to be zero because of its zeros at the negative integers. Explicitly after dividing out any zero at the origin, the integrated zero count at radius \(R\) is at least \(\lfloor R/2\rfloor\log 2\), incompatible with arbitrarily small \(\epsilon\). Thus \(D=0\).

For \(z=l+1/2\), \(l\ge0\) integral, rotations of the zonal harmonics span the degree \(l\) space by the spherical harmonic addition formula. In particular an equivariant map kills the radial regular solution \(j_0(k|x|)\). This last fact suffices to dispense with equivariance. For any constant coefficient differential operators \(P,Q\) average \(QTP\) over rotations and test on that radial solution. It follows that every \(Q_y g\) for \(g=T P_x j_0(k|x|)\) has zero spherical mean on every concentric sphere in the annulus. Hence \(g=0\). In detail the means of \(g(y+h)\) on these spheres vanish for all small \(h\), by analyticity, locally uniformly in the radius. Induct on the degree \(m\) of a homogeneous harmonic polynomial \(H_m\) to show the same for the integrals weighted by \(H_m(\omega)\). If a weighted integral of degree \(m\) vanishes, differentiating in \(h_i\) and integrating tangentially by parts on the sphere gives
\[
 (\partial_r+(m+2)/r)\int_{S^2}\omega_i H_m(\omega)g(r\omega+h)\,d\omega
 =r^{-1}\int_{S^2}(\partial_i H_m)(\omega)g(r\omega+h)\,d\omega=0 .
\]
The integral on the left before applying the radial operator need not vanish from this equation alone. Its harmonic components of angular degree \(m-1\) have zero integral by induction. The degree \(m+1\) coefficient solves the spherical radial Helmholtz equation, which \(C r^{-m-2}\) satisfies only for \(C=0\), since \(k>0\). Products \(\omega_i H_m\) span the next degree after projection, by Euler's formula. This proves the assertion by completeness.

Finally \(j_0(k|x|)\) is the normalized average of \(e^{ikd\cdot x}\) over real unit \(d\). Polynomial density and the small-sphere bounds give \(T e^{ikd\cdot x}=0\) for every \(d\). These waves span a dense space in the solution germs needed here. Indeed the centered regular spherical modes at any input point are spherical harmonic averages of these waves with a translation phase, by the plane wave expansion. Every solution on a ball has the regular spherical expansion converging with first derivatives on smaller balls. Thus all contacts vanish.

Near each graph point fix a small ball in \(x\) enclosing \(Iy\) for nearby \(y\). The boundary Green representation of \(K\) with the free fundamental solution gives a smooth extension inside this ball. For \(x\ne Iy\) the usual punctured-ball representation agrees with it because the contact with the fundamental solution centered at \(x\), regular near \(Iy\), is zero. The extension solves both equations by continuity.
