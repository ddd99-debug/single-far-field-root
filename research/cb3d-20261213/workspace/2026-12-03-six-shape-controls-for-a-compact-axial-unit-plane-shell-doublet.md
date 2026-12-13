# Six independent shape controls for a compact axial pure-plane shell doublet

## Statement

Fix the original \(k>0\), \(d\in S^2\) and exactly \(p(x)=e^{ikd\cdot x}\). Within smooth solids of revolution about \(d\), restrict the real shell Dirichlet Laplacian to the azimuth-independent sector. The operator \(R_\eta\) below uses an ordinary constant Robin condition on the actual outer wall as in [the smooth-wall Gram test](2026-12-03-constant-robin-positive-gram-on-the-actual-smooth-outer-wall.md). Denote the two actual conormals of the exterior total of the outer sound-soft obstacle by \(G\), and set \(K_\eta=G^*R_\eta G\).

There exist a finite \(\eta>0\), a strictly positive real \(2\times2\) matrix \(K_*\), an open neighborhood \(\mathcal O\) of it in \(\mathrm{Sym}_2(\mathbb R)\), and a **fixed non-spherical real-analytic outer body of revolution** with the following property. Every \(K\in\mathcal O\) is realized *exactly* as \(K_\eta\) by a non-spherical real-analytic inner sound-soft body. At every realized pair the exact shell eigenvalue \(k^2\) has real multiplicity two in the invariant sector. Both walls are compact smooth spheres topologically, and throughout a smaller relatively compact target neighborhood the wall separation, regularity and volume are uniformly controlled. The fixed outer body has different mean curvatures at its northern and southern poles and admits no rigid symmetry reversing the oriented incident axis. The unit-plane pressure on every fixed compact exterior subregion at positive distance from the walls remains bounded uniformly on the smaller family.

The construction starts at a concentric annulus where the first radial mode in degree \(7\) crosses the second in degree \(0\). At that annulus the joint differential from axisymmetric inner-wall velocities to the three entries of the shell cluster matrix and the three entries of the true plane Gram matrix is onto. The crucial high-degree contribution comes from the nonzero outgoing spherical phase shift. A two-mode truncation of the physical field discards it. The constructed local target set can be chosen to have a uniform positive lower eigenvalue. The attained matrices certify different far fields for this family; they also give an open set of exact controls at fixed double multiplicity in genuine asymmetric axial geometry.

## Proof

Use coordinates \(d=e_z\), radii \(a<B=a+L\), and fix \(L=2\pi/k\). For the full Dirichlet spherical shell, after multiplying the radial function by \(r\), the invariant degree-\(\ell\) equation on \(0<x<L\) is the one-dimensional Dirichlet problem
\[
              -u''+\frac{\ell(\ell+1)}{(a+x)^2}u=\lambda u .
\]
The second degree-zero eigenvalue equals \(4\pi^2/L^2=k^2\) for every \(a>0\). The first degree-seven eigenvalue is continuous and strictly decreasing in \(a\) by the strict decrease of its positive potential and min–max. It exceeds \(4\pi^2/L^2\) for \(a<L/10\), since it is at least \(\pi^2/L^2+56/(a+L)^2\). It tends to \(\pi^2/L^2\) as \(a\to\infty\). Freeze the unique crossing. The first radial eigenvalues strictly increase with \(\ell\); the second radial eigenvalue for each \(\ell>0\) strictly exceeds \(k^2\), and higher radial eigenvalues do also. There are precisely two modes in the invariant sector at this energy. On the inner sphere their material-out conormals are nonzero real multiples of \(1\) and \(P_7(t)\), \(t=\cos\theta\), by radial ODE uniqueness. Fix any sufficiently large finite \(\eta>0\) for this sector from the smooth-wall Gram theorem.

**The full physical conormal.** Let \(b(t)=\partial_{\nu_C}(v_{G e_1}+i v_{G e_2})\) on the inner sphere, with \(v_g\) solving (1) of the smooth-wall Gram theorem. All radial transfer factors from the outer Robin load to this conormal are real. Write \(j_\ell,y_\ell,H_\ell=j_\ell+i y_\ell\) for the spherical Bessel, Neumann and outgoing Hankel functions. The true unit-plane total for the outer ball has radial coefficient
\[
       (2\ell+1)i^\ell
       \left[j_\ell(kr)-\frac{j_\ell(kB)}{H_\ell(kB)}H_\ell(kr)\right]
\]
at \(P_\ell(\cos\theta)\). This includes every degree. Its radial derivative on the outer wall equals \((2\ell+1)i^\ell k c_\ell/(kB)^2\), where the real-axis Wronskian gives
\[
             c_\ell=-i/H_\ell(kB)
                  =\frac{-y_\ell(kB)-i j_\ell(kB)}
                          {j_\ell(kB)^2+y_\ell(kB)^2}.
\]
For the inner response let \(w_\ell\) solve the real radial Helmholtz equation in the annulus with \(w_\ell(a)=0,w'_\ell(a)=1\). Then
\[
 b(t)=\sum_{\ell\ge0}i^\ell D_\ell c_\ell P_\ell(t),\qquad
 D_\ell=\frac{(2\ell+1) k}
 {(kB)^2[\,w_\ell'(B)+\eta w_\ell(B)\,]} .                              \tag{1}
\]
Every denominator is nonzero by the Robin inverse in this sector. For large \(\ell\), \(\ell(\ell+1)>k^2B^2\), and
\[
               (r^2w_\ell')'=(\ell(\ell+1)-k^2r^2)w_\ell
\]
gives \(w_\ell(r)>0\), \(w_\ell'(r)\ge a^2/r^2\) on \(a<r\le B\), by continuation from the initial data. Hence \(|D_\ell|\le C(1+\ell)\) for all orders after covering the finite initial segment. Standard fixed-positive-argument estimates give \(j_\ell(z)\sim z^\ell/(2\ell+1)!!\) and \(y_\ell(z)\sim-(2\ell-1)!!/z^{\ell+1}\). Thus, for all sufficiently large orders,
\[
       \Re c_\ell>0,\quad \Im c_\ell\ne0,\quad
       \frac{\Im c_\ell}{\Re c_\ell}\longrightarrow0,\qquad
       |\Re c_\ell|\le C^{\ell+1}/\ell!,\quad
       |\Im c_\ell|\le C^{\ell+1}/(\ell!)^3 .
\]
These asymptotics follow by the spherical-to-ordinary Bessel relation and the fixed-argument large-order expansions. [NIST DLMF, §10.19](https://dlmf.nist.gov/10.19)

For all complex \(t\) the Legendre recurrence gives \(|P_\ell(t)|\le[3(1+|t|)]^\ell\). Consequently \(b\), \(b^\#(t)=\overline{b(\bar t)}\), and its two real-on-real components \(b_1=(b+b^\#)/2,\ b_2=(b-b^\#)/(2i)\) are entire functions bounded by \(C\exp(C(1+|t|))\). By Legendre parity the coefficients of
\[
                            H(t)=b(t)-b^\#(-t)
\]
are \(2i\,i^\ell D_\ell\Im c_\ell\). They are nonzero in every sufficiently high degree. Orthogonality on \([-1,1]\) shows that \(H\) is not a polynomial. The cubic-factorial bound yields
\[
                         |H(t)|\le C\exp\!\big(C(1+|t|)^{1/3}\big),        \tag{2}
\]
using \(\sum_{\ell\ge0} x^\ell/(\ell!)^3\le\exp(3x^{1/3})\), with polynomial factors in \(\ell\) absorbed by a fixed exponential factor. No nonzero real linear combination \(e_1 b_1+e_2 b_2\) is a polynomial either. It is the real part on the real interval of \((e_1-i e_2)b\): its Legendre coefficients in either the even or odd degrees are nonzero at every sufficiently large index of that parity since \(\Im c_\ell/\Re c_\ell\to0\) and \(D_\ell\) is real nonzero. In particular \(b_1,b_2\) are independent even over \(\mathbb C\), by evaluating on the real interval.

**Six independent moments.** Put \(q=(q_1,q_2)\), the two real inner conormals of an orthonormal radial degree-zero/seven eigenbasis. Any real linear dependence of the two triples of quadratic moment functions would give
\[
                    (b_1,b_2)J(b_1,b_2)^T=qL_0q^T=P(t),                 \tag{3}
\]
with \(J,L_0\) real symmetric and \(P\) a polynomial in \(t\). The identity extends to the entire plane. If \(J=0\), independence of \(1,P_7,P_7^2\) gives \(L_0=0\). If \(J\) has rank one, the square of a nonzero real linear combination of \(b_1,b_2\) is polynomial. Such an entire square root is polynomial by its growth at infinity, contrary to the preceding paragraph.

If \(J\) has rank two its quadratic form factors over \(\mathbb C\) into two independent complex linear forms in \(b_1,b_2\). Their product \(P\) is a nonzero polynomial since neither factor vanishes identically. Each factor is an entire function of exponential type with only finitely many zeros. Each therefore has form \(p(t)e^{\alpha t+\beta}\) with \(p\) polynomial. To see this directly, divide by its finite zero polynomial and take an entire logarithm \(g\) of the resulting zero-free entire function. Then \(\Re g(t)\le C(1+|t|)\). On a circle of radius \(R\), the positive-index Fourier coefficients of \(\Re g\) are half the corresponding Taylor coefficients of \(g\) times \(R^n\). Subtracting the upper bound \(C(1+R)\) and using the mean-value property bounds each coefficient after multiplication by \(R^n\) by \(2[C(1+R)-\Re g(0)]\). Sending \(R\to\infty\) kills every Taylor coefficient of degree at least two, proving the factorization.

The invertible pair of linear forms expresses \(b_1,b_2\), hence \(b\) and \(H=b-b^\#(-\cdot)\), as finite exponential polynomials. Any finite sum of polynomial multiples of \(e^{\alpha t}\) with a surviving nonzero exponent has exponential growth on a ray. Combine equal exponents and choose a nonzero exponent of maximal modulus; on the ray making it positive real it has uniquely largest real part, so its polynomial factor dominates all other terms for large radius. Estimate (2) excludes this. The only remaining possibility is that \(H\) is polynomial, already excluded by its infinitely many nonzero orthogonal coefficients. This contradiction proves the claimed sixfold independence.

**Realization by compact analytic inner graphs.** Use the smooth \(2\times2\) effective spectral matrix \(T\) on the transported axial double cluster, in an orthonormal transported basis. In material-out inner normal velocity \(h\), at the seed
\[
          T'_{ij}=\int_{\partial C}h q_i q_j,\qquad
          K'_{\eta,ij}=-\int_{\partial C}h b_i b_j.                       \tag{4}
\]
The first formula follows by differentiating the Dirichlet energy minus \(k^2\) times the mass on the eigenspace and integrating by parts; the second follows from Green's identity for the derivative of the fixed outer Robin problem. The spectral cluster is isolated in the invariant sector. A smooth orthonormal frame for it is obtained by projecting the starting basis by a contour-resolvent projection and orthonormalizing in mass. These constructions and their precise normal signs are also proved in [the shape calculation](2026-12-03-conormal-vortices-and-exact-inner-shape-descent-at-a-shell-doublet.md) and [the local Robin boundary test](2026-12-03-constant-robin-positive-gram-on-the-actual-smooth-outer-wall.md).

Equation (3) and axial integration \(dS=2\pi a^2 dt\) show that the joint derivative to \(\mathrm{Sym}_2\oplus\mathrm{Sym}_2\) is onto even for real polynomial velocities in \(t\): a linear functional annihilating all polynomial tests would annihilate all continuous tests by polynomial density, giving the excluded relation (3). Fix six polynomial velocities \(h_j\) with invertible moment matrix. At the seed \(K_*=K_\eta\) is strictly positive definite. Indeed the outer shell eigenspace conormals at \(\Gamma\) again span precisely \(1,P_7\). The actual \(G\) has the same coefficients as (1) except for omitting the real inverse radial Robin denominator; no nonzero real quadrature of it is a polynomial, by the even/odd argument already used. The smooth-wall Gram criterion gives strict positivity.

Choose a fixed integer \(M>\max(2,\max_j\deg h_j)\). Consider the analytic axial radial graphs
\[
       r_{\rm in}(t)=a+\epsilon' P_M(t)+\sum_{j=1}^6 u_j h_j(t),\qquad
       r_{\rm out}(t)=B+\epsilon P_3(t).
\]
The pair is strictly convex and strictly separated for sufficiently small coefficients. At \((u,\epsilon,\epsilon')=0\), the \(u\)-derivative of \((T,K_\eta)\) is invertible by (4). These maps are smooth in all parameters. For \(T\) and the Robin inverse this follows from pullback of the forms and mass to fixed domains, bounded inverse perturbation and the isolated contour. For \(G\) use the true exterior problem of the varied outer wall, truncated on a fixed large sphere with its outgoing Dirichlet-to-Neumann map, then pull back by a diffeomorphism fixed near that sphere. The real-parameter operators are invertible there, their inverses vary smoothly, and boundary regularity gives smoothly varying conormals. All trace integrals are pulled back with the actual surface measure. No interior continuation of those exterior conormals is used.

By the parameter-dependent inverse function theorem, for any fixed sufficiently small nonzero \(\epsilon,\epsilon'\), and all target matrices \(K\) in a common neighborhood of \(K_*\), choose \(u\) with \(T=k^2 I,\ K_\eta=K\). The shell double is exact, spectrally isolated in the invariant sector, and its count of strictly lower levels is unchanged. The finite Robin test parameter remains invertible with the required negative index, by openness and continuity on these exact-double geometries. Shrink the parameter and target neighborhoods so that \(K\ge c I\) for a fixed \(c>0\).

All the finite-stage inner walls are nonspherical. The radial polynomial has degree \(M\ge3\) with nonzero leading coefficient. A sphere invariant under the rotations would have center \(z_0e_z\) and would satisfy \(r(t)^2-2z_0tr(t)+z_0^2-R_0^2=0\), impossible by the highest polynomial degree. The chosen outer wall is also nonspherical by the same argument. Its mean curvatures at its two poles differ for small \(\epsilon\ne0\): the variation of the sum of principal curvatures of a sphere under outward displacement \(P_3\) is \(-(\Delta_{S^2}+2)P_3/B^2=10P_3/B^2\), which takes opposite signs at the poles. Strict convexity gives unique maximal and minimal height points there. An isometry reversing \(d\) and preserving the body would interchange those supports and preserve their mean curvatures, which is impossible.

On a smaller closed parameter neighborhood the graphs, curvature derivatives, positive gap and shell volume are uniformly controlled. The actual outgoing exterior solutions of the two fixed/smoothly varying walls vary continuously by the same exterior inverse argument, giving uniform local field bounds. The exponent \(7\), the sources at the real outer wall, and the shape controls concern this exact pure-plane response. The zero target lies outside the local inverse-function neighborhood constructed here.
