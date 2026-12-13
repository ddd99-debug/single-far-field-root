# A toroidal shell with two axial states, complete quadrature walls and exact latitude controls

## Statement

Fix \(k>0\), a unit incident direction \(d\), and any finite real \(\lambda\), including zero. Use \(p=e^{ikd\cdot x}\), \(c=k/(8\pi^2)\), \(Hh(x)=\int e^{ik\omega\cdot x}h(\omega)\,d\omega\), and FF4 normalization. There exist two strictly nested smooth solid tori of revolution about \(d\), bounded by complete real-analytic walls, and a real axisymmetric \(q\in C^\infty_c(K^\circ)\) supported in a smaller solid torus \(K\) in their common interior, with the following properties. Write \(h=\widehat q(k\,\cdot)\), \(s_q=\Phi^+*q\), \(F=iM h\), where \(M>0\) is fixed, and
\[
                      U=p+iM(s_q+\lambda Hh).
\]

* The real part of \(U\) is zero on both complete walls, with nonvanishing meridian gradient there. It has a third regular toroidal zero wall strictly between them and changes sign in the shell.
* The Dirichlet eigenspace of the actual three-dimensional shell at \(k^2\) contains at least **two linearly independent real axisymmetric eigenfunctions**. One is \(\Re U\) restricted to the shell. The other also belongs to the physical azimuth-zero sector.
* Neither wall has a reflection symmetry in a plane perpendicular to \(d\). The actual compact-source outgoing pattern \(F\) satisfies the scalar optical identity \(\Im F(d)=c\|F\|_2^2/2\).
* Given any finite sets of meridian polar angles on the two selected walls, the source and walls can be chosen so that all of \(U\) vanishes on their full circles of rotation at those angles. For this statement the meridian polar center is the point \((R,0)\) below. The same spatial housing, source torus, positive lower separation, upper geometry bounds, \(k\), \(d\), and \(M\) work for all finite test sets. The positions of the walls and the source can depend on the set.

The walls, source, feedback and eigenspace in this statement occur simultaneously at one parameter value. The construction supplies a compact-source scattering ansatz and two full quadrature walls. Identifying the second real shell eigenfunction with the remaining quadrature of this same outgoing field on the whole shell is an additional condition.

## Proof

Rescale lengths and place \(d=e_3\). It suffices to use \(k=1\) with an arbitrary real gain: in coordinates \(x'=kx\), FF4 becomes \(F'=kF\) and the gain becomes \(\lambda/k\). Write \(z\) for the vertical coordinate.

**A family of planar Helmholtz waves.** In a separate Euclidean plane \((u,z)\) let \(f\ge0\) be a focal half-distance. Choose the positive, normalized ground state \(A_f(\theta)\) on the \(2\pi\)-periodic circle for
\[
          -\partial_\theta^2+(f^2/2)\cos2\theta
\]
with eigenvalue \(\alpha_f\). The simple ground state, chosen with positive integral, is even and \(\pi\)-periodic. It varies continuously with \(f\) in every fixed smooth norm by the resolvent projection of a simple eigenvalue and the differential equation. Set
\[
        V_f(u,z)=\int_0^{2\pi} A_f(\theta)
                      \cos(u\cos\theta+z\sin\theta)\,d\theta .
\]
This is a nonzero entire real solution of \((\Delta+1)V_f=0\). In elliptic coordinates
\[
       u=f\cosh\xi\cos\eta,\qquad z=f\sinh\xi\sin\eta
\]
it has the separated form \(V_f=Y_f(\xi)A_f(\eta)\) for \(f>0\). Indeed the integral kernel commutes with the two circle operators in \(\eta,\theta\): for the phase \(P=u\cos\theta+z\sin\theta\) one has \(P_{\eta\eta}=P_{\theta\theta}=-P\) and \(P_\eta^2-P_\theta^2=(f^2/2)(\cos2\theta-\cos2\eta)\). Integration by parts and simplicity yield the separation. The planar Laplacian in these coordinates gives
\[
 Y_f''+\big((f^2/2)\cosh 2\xi-\alpha_f\big)Y_f=0,\quad
 Y_f(0)>0,\qquad Y_f'(0)=0.                                      \tag{1}
\]
The positivity follows by evaluating at \(\xi=0,\eta=\pi/2\), where the physical point is the origin, and the zero derivative follows by evenness in \(z\). The coefficient in (1) tends to positive infinity. Sturm comparison gives infinitely many positive simple zeros. The first three give three strictly nested regular confocal ellipses, because the angular factor is everywhere positive. Their parameters and their real radial graphs depend continuously on \(f>0\). At \(f=0\) the ground state is constant and \(V_0\) is a nonzero multiple of \(J_0(\sqrt{u^2+z^2})\). The integral gives convergence on every compact disk in \(C^m\) as \(f\downarrow0\). Thus the first three ellipses tend in smooth radial charts to the first three Bessel zero circles: on compact radii up to just beyond the third root the signs away from the circles and the simple transverse roots persist. The identities used here are the elliptic-coordinate Helmholtz separation underlying the Mathieu functions. [NIST DLMF §28.32](https://dlmf.nist.gov/28.32)

At large \(f\),
\[
              -f^2/2\le\alpha_f\le-f^2/2+O(f).
\]
The lower bound is the minimum of the potential. A fixed smooth normalized bump rescaled to width \(f^{-1/2}\) about \(\theta=\pi/2\) has kinetic energy \(O(f)\), and its potential excess above the minimum is \(O(f)\). In (1) set \(t=f\xi\) and divide the solution by \(Y_f(0)\). Its coefficient in the \(t\) equation tends uniformly to \(1\) on compact intervals, with initial data \(1,0\). By the integral equation the solution and its derivative tend uniformly there to \(\cos t,-\sin t\). For the first three roots \(\xi_j\),
\[
          f\xi_j\to(j-\tfrac12)\pi,\qquad
          f\sinh\xi_j\to(j-\tfrac12)\pi,\quad f\cosh\xi_j\sim f.
                                                                    \tag{2}
\]
In particular at a sufficiently large **finite** \(F_*\), the open shell between the first and third ellipses contains twelve disjoint closed \(5\)-by-\(5\) rectangles with positive clearance. For instance, at \(|u|<f/4\) the top of the inner ellipse tends uniformly from above or below to a value no larger than \(\pi/2+o(1)\); the top of the outer ellipse is at least \((5\pi/2-o(1))\sqrt{15/16}\). The band \(2\le z\le7\) lies strictly between them there for large \(f\). Its horizontal length grows without bound. A square of side five has first energy \(2\pi^2/25<1\).

Freeze \(0\le f\le F_*\). On this compact interval all three ellipses are smooth polar graphs around the origin with a positive lower separation; each radial derivative of \(V_f\) at a boundary is nonzero. By compactness there is a fixed positive \(C^1\) tolerance within which a perturbed real field has one simple radial zero close to each of the three curves, with smooth dependence on the meridian angles, continuous in \(f\) for a continuous perturbation family. Positivity of the intervening separations, the indicated twelve rectangles at the final endpoint, and the strict index gaps below at the initial endpoint also persist after a sufficiently small choice of this tolerance.

**Lifting the whole path to real compact-source fields.** Fix concentric meridian disks with compactly nested closures covering all of the ellipses and rectangles. Choose the outermost disk so that \(1\) is not a Dirichlet eigenvalue of its ordinary planar Laplacian; only a discrete set of radii is excluded. Place its center at \((\rho,z)=(R,0)\) in the meridian of three-dimensional cylindrical coordinates, with \(u=\rho-R\). For large \(R\) the operator
\[
                  \partial_u^2+\partial_z^2+1+(R+u)^{-1}\partial_u
\]
is a small perturbation of \(\Delta+1\) in the fixed disk. Solve its Dirichlet equation with boundary value \(V_f\). The inverse on the Dirichlet domain exists by the bounded-inverse perturbation argument, and the difference from \(V_f\) tends to zero in \(C^m\) on the smaller disks, uniformly in \(f\) for each fixed \(m\), by the equation and interior estimates. The real solutions \(V_{f,R}\) vary continuously with \(f\). Revolved about the physical axis, each is an exact local three-dimensional free Helmholtz solution on an open solid torus. Choose \(R\) sufficiently large once. In addition require the simple spectral-gap conclusion at the first endpoint stated below.

On a smaller closed solid torus the local real solutions can be approximated in \(C^2\) by real axisymmetric Herglotz waves with smooth reversible zonal densities \(g(-\omega)=\overline{g(\omega)}\). Here is the Runge argument. On an intermediate slightly larger solid torus a volume \(L^2\) functional annihilating every Herglotz wave produces an outgoing volume potential whose entire far field is zero. It vanishes in its connected exterior by Rellich, so its interior and exterior Cauchy traces at that wall vanish. Green's identity shows it annihilates every local solution defined near the torus closure. This proves \(L^2\) density, which interior elliptic estimates improve on a smaller torus. Taking real parts and averaging rotations give the indicated real and zonal versions. Smooth angular densities suffice by angular approximation. Apply this to the local solutions \(2(\cos z-V_{f,R})/(cM)\), with any fixed \(M>0\). A finite cover of the compact \(f\)-interval and a continuous partition of unity give a continuous family of smooth zonal reversible densities \(g_f\) whose \(W_f^b=\cos z-(cM/2)Hg_f\) are uniformly within the chosen tolerance of \(V_f\) on the compact real tube. Denote their three real quadrature radial graphs by \(\Gamma_j^b(f)\). A sufficiently small fixed solid torus \(K\) about the original center ring is strictly inside every first graph, with positive clearance for this whole path.

**Scalar optical normalization, mirror exclusion and finite zero circles.** Choose the test meridian polar angles desired on \(\Gamma_1^b,\Gamma_3^b\). For every \(f\) the corresponding meridian points \(x_l(f)\) are distinct after deleting duplicate tests on the same wall. Their rotated circles are disjoint and stay away from \(K\). The following controls may all be satisfied by \(q_f\) in the fixed real space of smooth axisymmetric sources compactly supported in \(K^\circ\), continuous in \(f\). Write \(h_f=\widehat q_f|_{S^2}\). Require \(h_f\) uniformly as close as needed to \(g_f\) in angular \(L^2\), and
\[
\begin{split}
 Hh_f(x_l)&=Hg_f(x_l),\\
 \Re s_{q_f}(x_l)&=-\sin z_l/M-\lambda Hg_f(x_l),\\
 h_f(u_0)&=\zeta_0,\qquad
 \Re h_f(e_3)=(cM/2)\|h_f\|_2^2 .                                 \tag{3}
\end{split}
\]
Here \(0<u_0<1\) is any fixed polar cosine and \(\zeta_0\) is specified shortly. The polar value means the zonal value on the corresponding observation latitude.

For precision, the real-source joint map to
\[
 (h_q\hbox{ in zonal reversible }L^2,\ 
       (\Re s_q(x_l))_l,\ \Re h_q(e_3),\ \Re h_q(u_0),\ \Im h_q(u_0))
\]
has dense linear range. A real annihilator gives on \(K^\circ\) an entire real Herglotz wave with \(L^2\) density, a sum of real ring kernels with poles on the receiver circles, and entire fields associated with the extra singular angular functionals. Continuing off the finitely many receiver circles and checking their distinct real logarithmic coefficients forces all receiver weights to vanish. Fourier injectivity then separates the \(L^2\) density, the pole pair at \(e_3,-e_3\), and the two independent real phases on the nonpolar latitudes with cosines \(\pm u_0\). In the zonal reversible real form the last two correspond to prescribing one unrestricted complex value at \(u_0\). The bounded real functionals \(h\mapsto Hh(x_l)\) are independent: a linear dependence would give zero far field for a signed sum of the distinct rotating receiver rings, impossible by Rellich and their separate logarithms. This is the finite-control argument of [the signed-source latitude construction](./audit-20261203-axial-real-sources-two-quadrature-walls-and-finite-latitudes.md), with two further singular angular coordinates.

First solve the linear requirements in (3) with the last forward output prescribed alternatively as \(0\) and a fixed large \(L\). They can be imposed exactly while \(h_f\) is arbitrarily close to \(g_f\) in \(L^2\). Density gives approximate finite outputs, after which preimages of a basis of the finite coordinate space give an exact small correction. The construction can be continuous in \(f\): at any fixed parameter choose the source and finitely many basis preimages. For nearby parameters the coordinate matrix on those same sources is invertible by continuity of the receivers, so it corrects the changed targets continuously with small coefficients. A finite cover and a real partition of unity yield two global source families \(q_{-,f},q_{+,f}\) with the required outputs and closeness. Take the approximation error small enough that all \(\|h_{\pm,f}\|_2\) have a fixed upper bound and are positive; \(Hg_f\) cannot be uniformly zero for a field with the three prescribed regular quadrature walls. Alternatively the nonzero fixed value at \(u_0\) ensures each actual smooth density is nonzero. Choose \(L\) above \((cM/2)\sup\|h_{\pm,f}\|_2^2\) using the prior bound on \(g_f\) and the prescribed error. At the lower and upper source the scalar \(\Re h_f(e_3)-(cM/2)\|h_f\|_2^2\) has strictly opposite signs. For their convex interpolation it is concave quadratic in the interpolation parameter, so there is exactly one root between zero and one. The root depends continuously on \(f\) by compactness and uniqueness. This gives (3).

For \(F=iM h_f\) the last condition in (3) is precisely the physical scalar optical identity. Since \(\Im s_{q_f}=(c/2)Hh_f\), the real part of the announced total is exactly \(W_f=\cos z-(cM/2)Hh_f\). The first relation in (3) keeps every designated latitude on its corresponding regular radial graph; the second sets the imaginary total to zero there. The uniform \(L^2\) approximation controls all derivatives of \(Hh_f\) on compact spatial sets, so the three actual real zero graphs retain the stated geometry. Their meridian sizes, positive clearances and derivative bounds can be chosen uniform over all finite test sets. If uniform complex strip bounds are wanted, the real graphs have uniformly nonvanishing radial derivative on the compact base family, and \(Hh_f\) has uniform bounds on larger complex compact sets from its angular \(L^2\) bound. The analytic implicit function theorem on a fixed finite cover then gives a common smaller strip.

If a selected wall were invariant under \(z\mapsto2z_0-z\), that reflection would carry the real entire \(W_f\) to another standing two-atom wave with real-analytic angular correction, zero on the very same complete wall. The [uniqueness of the standing-input line](./standing-wave-line-and-diffuse-nullspace.md) implies proportionality. Comparing the cosine's two atoms gives \(2z_0=n\pi\) and proportionality constant \((-1)^n\). All walls lie in a fixed vertical interval, so only finitely many integers are possible. Comparing the smooth densities at \(u_0\) then forces
\[
              e^{-2iz_0u_0}\overline{\zeta_0}=(-1)^n\zeta_0 .
\]
Choose \(\zeta_0\ne0\) outside these finitely many real lines in \(\mathbb C\). This rules out every such mirror for both selected walls.

**The spectral crossing at finite positive distance.** On the meridian of the true three-dimensional shell between the first and third graphs, conjugating by \(\sqrt{R+u}\) gives the real Dirichlet operator
\[
                         -\Delta_{u,z}-1/[4(R+u)^2].
\]
Its eigenvalues are exactly those of the azimuth-zero sector of the three-dimensional shell. The actual \(W_f\) is a nonzero real Dirichlet eigenfunction there at eigenvalue \(1\) throughout the path. At \(f=0\) its perturbed shell has exactly nine eigenvalues below \(1\) and the tenth is simple, by the explicit gap for the first/third circular annulus, stability of the energy forms under the chosen \(C^1\) approximation, sufficiently large \(R\), and the pinned eigenvalue itself. The full rational count is in [the simple toroidal annulus proof](./audit-20261203-first-third-toroidal-shell-simple-zonal-eigenvalue.md). At \(f=F_*\) the true shell still contains the twelve separated squares. Zero-extend their Dirichlet ground states; their disjoint supports give a twelve-dimensional space of Rayleigh quotients at most \(2\pi^2/25<1\), since the added potential is nonpositive.

The actual meridian domains vary continuously in \(C^1\); normal or radial graph changes give continuous diffeomorphisms, so the eigenvalues are continuous by min–max. If the persistent eigenvalue \(1\) had multiplicity one at every parameter, the count strictly below it would be locally constant and hence constant throughout the interval. The two endpoint counts contradict this. At some \(f\) the actual eigenspace at \(1\) therefore contains an independent second axial state. All the source and geometry conditions above already hold at this same \(f\). The argument gives multiplicity at least two; no claim of simplicity of the remaining cluster is used.

The interpolation may require large source norms as the number of tested latitudes grows. It does not bound them at the rate needed in [the complete-wall sampling criterion](./audit-20261203-subexponential-source-cost-closes-complete-physical-walls.md). Thus neither the second axial eigenfunction nor the finite tests identify the outgoing complementary quadrature on the full shell.
