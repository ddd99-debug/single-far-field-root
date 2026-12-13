# Proposition 329. At the hemisphere itself a genuine hard obstacle admits an exact real total

## statement

Fix \(k>0\) and any measurable set \(P\subset S^2\) selecting exactly one member of almost every antipodal pair. In particular \(P\) can be the prescribed forward hemisphere. There is an original smooth hard body and a nonzero \(L^2\) incidence supported on \(P\) for which the entire physical exterior total is real. Its scattered far field is nonzero. The body can be chosen to have, in its own fluid, arbitrarily many disjoint complete smooth real zero spheres in the topological sense. These particular spheres bound fluid balls in a room, disjoint from the material. They do not give an original connected competitor. The incidence is diffuse and cannot be the original atom.

## proof

We give a finite-width construction. The small-channel geometry and eigenvalue convergence are those of references 1029–1030 and native 72-LBR4. The new boundary problem replaces the outgoing exterior map in the tuning equation by a real map. No substitution of a limiting scattering column for a finite one is needed.

Write \(P\) also for angular multiplication by its indicator, \(R f(\omega)=\overline{f(-\omega)}\), and \(S=I+ik T/(8\pi^2)\) with \(T\) the FF4 operator. Outside a sphere an entire Herglotz wave plus an outgoing solution has incoming and outgoing angular labels \(g\) and \(Sg\) in the hard scattering problem. More generally for outgoing FF4 \(F\) the second label is \(g+ik F/(8\pi^2)\). Conjugation interchanges the labels and applies \(R\), by the fundamental solution difference as in Proposition 327. The labels are unique, since an entire outgoing field is zero.

Choose a housing ball \(K\) of arbitrarily large radius such that the compression \(P S_K P\) on \(P L^2\) is invertible. Indeed for a ball of radius \(r\) the degree \(l\) multiplier of \(S_K\) is \(1-2j_l(kr)/h_l^{(1)}(kr)\) by cancelling each regular radial trace. These multipliers are holomorphic in a neighborhood of the positive real axis, tending uniformly to one in high degree on complex compact neighborhoods of each real radius, and \(S_K\to I\) in norm at radius zero. This follows by the regular radial series and the singular leading power of the Hankel function, with uniform \(O(1/l)\) relative error at large \(l\) on bounded argument sets after extracting the power. At the finitely many remaining degrees the real Wronskian prevents zeros of the outgoing denominator. Thus the compression is identity plus a compact analytic family. The local finite Fredholm determinant argument of Proposition 323, starting at small radii, gives the claim.

For each trace \(h\in H^{1/2}(\partial K)\) let \(B h\) be the outgoing exterior Dirichlet FF4. There is exactly one solution with that trace among fields with incoming label supported in \(P\) and outgoing label in \(1-P\). Add to the outgoing Dirichlet solution the true hard total for \(K\) of incidence
\[
             g=-(P S_K P)^{-1}P\,ik B h/(8\pi^2).
\]
This is exactly the condition on the second label. Since \(R P R=1-P\), conjugation preserves both support conditions. Uniqueness implies that the map \(\Lambda_P\) taking trace to the derivative out of \(K\) is real. It differs from the harmonic decaying exterior map \(\Lambda_0\) by a compact operator \(H^{1/2}\to H^{-1/2}\). The outgoing difference has this property by the collar argument in Proposition 323, and the added total has smooth boundary conormal depending boundedly in every fixed derivative norm on \(\|g\|_2\). Symmetry of \(\Lambda_P\) is not needed.

Inside \(K\) make a round room \(Q_s\) centered at the origin of radius \(s\), joined to the exterior by a straight narrow channel of width \(\epsilon>0\). Use smooth roundings at both ends, retaining the room, with the outer lip tangent to all orders to the housing sphere. Equivalently in normal end collars rotate a smooth profile changing from the pipe to the wall and equal to the flat collar boundary beyond distance \(O(\epsilon)\), then map back by the collar coordinates. Allow \(s\) in a small closed interval about \(s_*=m\pi/k\), by a radial ambient isotopy fixed near the housing sphere and the center. The radius of \(K\) is chosen larger with positive clearance. At finite width the remaining open material \(D_{\epsilon,s}\) is connected by detours around the tube in the annulus. Its two punctured boundary spheres are joined by the annular tube wall, giving one smooth embedded complete one-sided boundary. Its entire fluid is connected through the open mouth.

Let \(V_{\epsilon,s}\) consist of \(H^1(K)\) functions zero a.e. in the material. Use real functions first. For the desired homogeneous matching equation the form on this space is
\[
 A(v,w)=\int_K(\nabla v\cdot\nabla w-k^2vw)
                   -\langle\gamma v,\Lambda_P\gamma w\rangle .
\]
Here \(\gamma\) is the outer trace. The corresponding form \(A_0\) with \(\Lambda_0\) is symmetric and has \(A_0+(1+k^2)(\cdot,\cdot)_{L^2}\) uniformly equivalent to the \(H^1\) norm squared, by harmonic energy and trace continuity. The perturbation tends to zero in form norm, uniformly in \(s\). Indeed traces of bounded vectors are bounded in \(H^{1/2}\) and supported on a cap of area tending to zero, hence weakly tend to zero in that space by compactness into \(L^2\). Compactness of \(\Lambda_P-\Lambda_0\) proves the assertion.

Along \(\epsilon\downarrow0,\ s\to s_0\), every fixed ordered eigenvalue of \(A_0\) with the volume mass tends to the corresponding Dirichlet level of \(Q_{s_0}\) shifted by \(-k^2\). For the upper bound use compactly supported room test spaces. For the lower bound extract bounded-energy normalized eigenvectors weakly in \(H^1(K)\) and strongly in \(L^2(K)\). The limits vanish outside \(\bar Q_{s_0}\) since the remaining tube shrinks to an arc. They are zero-trace room functions. Lower semicontinuity and nonnegative harmonic boundary energy on every linear combination give the lower bound by min–max. For fixed width the forms and mass are continuous on pulling back by the indicated isotopy.

At \(s_*\) the level in question is simple. The radial eigenfunction is proportional to \(j_0(k|x|)\). At \(m\pi\) each \(j_l,\ l>0\), equals \(\cos(m\pi)\) times a nonzero rational-coefficient polynomial in \(1/(m\pi)\). The recurrence starts at \(j_1=-\cos(m\pi)/(m\pi)\) and gives nonzero highest coefficient at every step. Thus the standard fact that \(\pi\) is transcendental excludes any other degree.

For completeness the arithmetic fact follows by the elementary exponential-integral argument. Were \(i\pi\) algebraic with conjugates \(\alpha_i\), expansion of \(\prod_i(1+e^{\alpha_i})=0\) gives \(h+\sum_{j=1}^s e^{\beta_j}=0\), with \(h\) a positive integer and the nonzero subset sums \(\beta_j\) listed with multiplicities and stable under algebraic conjugation. Take a positive integer \(a\) making every \(a\beta_j\) an algebraic integer. For arbitrarily large primes \(p\) put
\[
 f(x)=\frac{a^{(s+1)p}}{(p-1)!}x^{p-1}\prod_j(x-\beta_j)^p,\qquad
 F=\sum_{r\ge0} f^{(r)} .
\]
All derivatives of order at least \(p\) at zero or any \(\beta_j\) are multiples of \(p\) in the algebraic integers, by Taylor expansion, since the power of \(a\) clears all denominators and \(r!/(p-1)!\) is divisible by \(p\). Lower derivatives vanish except \(f^{(p-1)}(0)=(a^{s+1}\prod_j(-\beta_j))^p\), a nonzero rational integer raised to \(p\). Consequently \(hF(0)+\sum_j F(\beta_j)\) is a rational integer nonzero modulo all sufficiently large \(p\). Yet \(e^{\beta_j}F(0)-F(\beta_j)=\int_0^{\beta_j}e^{\beta_j-x}f(x)\,dx\) on the straight segment, bounded by \(C^p/(p-1)!\). Summation contradicts the integer bound.

Shrink the radius interval so this simple eigenvalue is isolated with all other eigenvalues uniformly away from zero, and its endpoint signs are opposite. The convergence just proved gives the same for the corresponding eigenvalue of \(A_0\) uniformly at small widths. On the mass complement of its real normalized eigenvector \(\phi\), \(A_0\) has a bounded inverse in the form norm uniformly, by diagonalizing relative to its positive shifted form. The same holds for \(A\) by the norm-small perturbation. Solve there for \(w=\phi+v\) with \(A(\cdot,w)=0\) on that complement. Then \(\|v\|_{H^1}=o(1)\) uniformly. The remaining scalar \(A(\phi,w)\) is **real**, continuous in \(s\) independently of the choice of sign of \(\phi\), and differs from the simple eigenvalue by \(o(1)\). Hence it vanishes for some \(s=s_\epsilon\) at each sufficiently small positive width, with \(s_\epsilon\to s_*\).

The resulting \(w\) glues to the exterior solution of trace \(\gamma w\) by the exact form equation. On the open mouth this is ordinary equality of normal derivatives in weak form; zero trace on the complete material wall follows from the \(H^1\) zero extension and the exterior trace. Thus we have a real total on the whole connected own fluid. Its incoming \(g\) cannot vanish by exterior radiation uniqueness for the actual finite body. Its outgoing label is \(Rg\), supported on the complementary half, so the scattered increment \(Rg-g\) is nonzero. In fact \(g\) is the restriction to \(P\) of minus this analytic increment and is nonzero almost everywhere there.

After signs and normalization, the interior fields converge on compact subsets of \(Q_{s_*}\) in every smooth norm to the radial mode by the volume compactness, simplicity and interior estimates. Its \(m-1\) internal zero spheres are regular, so each persists as a smooth closed graph by the implicit function theorem. Their enclosed balls are compactly inside the room. Filling any one of those balls while retaining the original body would make the material disconnected. Taking one of those balls alone would require solving outside it through the surrounding material, which the glued field has not done. The exact half-aperture construction therefore does not give a second legal wall at the same illumination.

# Proposition 330. A complete matching doublet with incoming and outgoing labels on disjoint antipodal selections

## statement

At every prescribed \(k>0\) there are strictly nested original smooth bodies such that their entire common incident space on angular distributions has complex dimension two. Every nonzero member has a nonzero same scattered far field on the two bodies. All incoming densities vanish off a common measurable antipodal selection \(P\), and all outgoing labels vanish on \(P\). There is a genuinely complex common total with independent real quadratures. Nevertheless there is no common pure atom in any direction. The selection consists of alternating latitudes and need not be a hemisphere.

## proof

Use coordinates \(x=(x_1,x_2,z)\), \(r=|x|\), with any chosen polar axis. Take \(P_N=\{\sin(N\pi\omega_3)>0\}\) on the angular sphere. Its indicator tends weakly against \(L^1\) functions to \(1/2\) by periodic averaging in \(\omega_3\). With \(c=k/(8\pi^2)\) put
\[
       V_N(x)=\frac{e^{ikr}}{4\pi r}
                   -ic\int_{P_N}e^{ik\omega\cdot x}\,d\sigma(\omega).
\]
This is real. Indeed the real part of the integral is half the full integral \(4\pi\sin(kr)/(kr)\) by the antipodal partition. Its imaginary part as an integral tends to zero by averaging, so \(V_N\to V_0=\cos(kr)/(4\pi r)\) smoothly on compacta away from the origin, including all fixed derivatives. Uniform convergence follows by compactness of each continuous parameter family of test functions. Each \(V_N\) is axially invariant. For fixed small real \(\tau\) form the two solutions
\[
                  U_i=\partial_{x_i}(1+\tau\partial_z^2)V_N,\qquad i=1,2.
\]
They equal \(x_i\) times a single real smooth axially invariant coefficient away from the origin. Indeed for analytic invariant fields use the convergent expansion in \(x_1^2+x_2^2,z\) near the axis. Smooth convergence of the common coefficient there also follows by dividing the odd derivative by \(x_i\) by integration of its next derivative along short segments.

First work with the limiting \(V_0=f(r)\). At \(\tau=0\) the coefficient is \(Y=f'/r\), solving \(Y''+4Y'/r+k^2Y=0\). Take any two consecutive positive roots \(r_1<r_2\) of \(f'\). With \(\alpha=kr\) they solve \(\tan\alpha=-1/\alpha\), one in each interval \(((j-1/2)\pi,j\pi)\), \(j\ge1\), by strict increase of the difference there. They are simple and their consecutive spacing in \(kr\) lies strictly between \(\pi\) and \(3\pi/2\), by \(\alpha=j\pi-\arctan(1/\alpha)\). The shell's complete Dirichlet eigenspace at \(k^2\) has degree one and dimension three. In fact after multiplication by \(r\) the radial operator is \(-\partial_r^2+l(l+1)/r^2\) on the interval. In degree one the displayed radial state has no intermediate zero and is the first simple radial state. Equivalently the positive first minimizer cannot be orthogonal to it. Larger degrees have strictly larger first level. Degree zero has the interval levels and none equals \(k^2\).

For nonzero \(\tau\) the perturbed coefficient is
\[
        Y+\tau\big[s^2Y''+(1-s^2)Y'/r\big],\qquad s=z/r .
\]
Both complete simple zero spheres persist as radial graphs, of velocities \(h_i=(5s^2-1)/r_i\) by the equation for \(Y\). The two transverse real states persist exactly and independently. To check that there is no third state, restrict first to the axially invariant subspace, where \(f'(r)s\) is a simple isolated eigenfunction at zero parameter. The eigenvalue derivative is a nonzero constant times
\[
 \big[r_2 |f(r_2)|^2-r_1 |f(r_1)|^2\big]
                       \int_{-1}^1(5s^2-1)s^2\,ds .
\]
Indeed the first variation of the Dirichlet eigenvalue is minus the integral of squared normal derivative times outward velocity, divided by the volume norm squared, by the pulled-back form calculation of Proposition 204. The two wall signs are opposite and \(f''(r_i)=-k^2 f(r_i)\). The radial factor \(r|f(r)|^2\) at a root is proportional to \(\alpha/(1+\alpha^2)\), strictly decreasing for \(\alpha>1\). The integral is nonzero. Simplicity in the invariant space justifies differentiating by solving on the invertible orthogonal complement and then the scalar mass equation. Stability of the total three-level cluster follows by min–max after smooth pullback. Consequently any sufficiently small fixed nonzero \(\tau\) leaves exactly a doublet. This uses the spectral splitting idea of native 71-HMA5 with the singular cosine radial function and both wall signs retained.

Now hold \(\tau\) fixed with \(|\tau|k^2<1\) and take a sufficiently large **finite** \(N\). Smooth coefficient convergence and the implicit function theorem give two complete nested radial zero graphs. The two exact real states remain independent by local convergence. Continuity of the ordered eigenvalues by smooth pullback keeps all other levels away from \(k^2\). The two interiors form bounded connected smooth one-sided solids with connected walls and connected own exteriors, and the only field singularity is at the origin strictly inside both. No additional wall or boundary condition is used.

The actual outgoing parts are obtained by differentiating the outgoing fundamental solution. Their FF4 and the incident densities are respectively
\[
       F_i(\theta)=ik\theta_i(1-\tau k^2\theta_3^2),\qquad
       g_i(\omega)=-ic\,1_{P_N}(\omega) F_i(\omega).
\]
Thus \(g_i+ic F_i\) vanishes on \(P_N\), and every nonzero combination radiates. Exterior uniqueness identifies these as the true solves for \(g_i\) on each body. The complex state \(U_1+iU_2\) has the claimed independent quadratures.

If an arbitrary angular distribution produces equal columns, the inner total vanishes on the outer wall by Rellich and restricts to the two-dimensional Dirichlet space just proved. Subtract the same combination of \(U_i\) and continue from the whole shell to the connected inner exterior. The remaining entire incident is then outgoing and hence zero. Spherical harmonic expansion proves injectivity on distributions. This proves that the only common profiles are the span of these \(g_i\). In particular none has an atomic part.

There is also a general obstruction to concentrating this design at the original atom. Whenever one incoming density \(g\) is supported in a set \(P\) and its outgoing label vanishes there, one has exactly \(g=-ic\,1_P F\). Even if \(P\) and the bodies vary, convergence of \(g\) in distributions to \(\delta_d\) therefore requires \(\|F\|_2\to\infty\), by weak compactness of any bounded subsequence in \(L^2\). This excludes a bounded full-column limit by such a scheme.
