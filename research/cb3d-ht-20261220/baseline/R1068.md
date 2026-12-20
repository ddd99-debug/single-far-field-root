# Angular incidence forced by one real phase on two moving walls

## Statement

Let \(k>0,d\in S^2\). In the FF4 convention write \(F_C(\theta;d)\) for the complete complex column, \(b=k/(16\pi^2)\), \(Jf(\theta)=\overline{f(-\theta)}\), and \(T_D\alpha\) for the far field of the sound-soft body \(D\) with entire illumination \(H_\alpha(x)=\int e^{ik\omega\cdot x}\,d\alpha(\omega)\). All bodies are original smooth bounded CB materials with connected material, complete wall and own exterior. Let \(A,B\) be two independently chosen fixed bodies, with arbitrary relation and individual genus.

For either wall \(D=A,B\), allow smooth moving bodies \(D_j\) lying between the inner and outer offsets of \(D\) of width \(\epsilon_j\to0\), including their enclosures as sets. Each of the two experiments may use a different true source body \(C_{D,j}\) contained in \(\overline{D_j}\) with \(\overline{C_{D,j}}\subset\overline{D_j}\), its own unit plane \(p_{d_{D,j}}\), and its own phase \(\zeta_{D,j}\in S^1\). Assume \(d_{D,j}\to d,\ \zeta_{D,j}\to\zeta\), the same limits for both experiments. Suppose the supremum of \(|\Re(\zeta_{D,j}U_{C_{D,j}})|\) on the respective whole walls tends to zero. If the two complete columns have a common weak \(L^2(S^2)\) limit \(F\), define
\[
 \alpha_F=\tfrac12(\zeta\delta_d+\bar\zeta\delta_{-d})
                      -ib\bar\zeta(JF)\,d\omega,\qquad
       V_F=\tfrac12(\zeta F+\bar\zeta JF).
\]
Then **both bodies have exactly the same response** \(T_A\alpha_F=T_B\alpha_F=V_F\). More precisely, for each fixed \(D\) the equality \(T_D\alpha_F=V_F\) is equivalent to the real Hilbert projection condition \(P_D(\zeta(F-f_D))=0\) with \(P_D=(I+S_DJ)/2,\ S_D=I+2ibT_D,\ f_D=T_D\delta_d\).

For any two distinct fixed ellipsoids \(A,B\), including ones that cross or have different centers, such a common weak limit is impossible. Whenever the sources for the two approximate tests are the same physical body, illuminated by the same plane at each index, its total scattered power must tend to infinity. On two fixed distinct ellipsoids no single genuine body enclosed in both can have exactly zero real trace of the same phase on both walls. In particular, for any finite \(M\) there are \(\epsilon,\eta>0\) with the following property. For fixed \(k\) and these ellipsoids, let any two sandwiched template widths be at most \(\epsilon\), take a common direction and phase (arbitrary), and assume both physical columns have \(L^2\) norm at most \(M\). The sum of their strong \(L^2\) discrepancy and the two tested whole-wall trace supremum norms is at least \(\eta\). The enclosure bodies may have oscillatory smooth walls with no derivative bounds, and the two source bodies may differ.

## Proof

We use the standard sound-soft unitarity and time-reversal relation on spherical area. For an outgoing field of smooth boundary value \(g\) outside \(D\) let \(B_Dg\) denote its far field. Subtracting the incoming Herglotz component from the conjugated outgoing solution gives
\[
       B_D\bar g=S_DJB_Dg,\qquad
       B_D\Re g=P_D B_Dg.
\]
For a direct check, if \(H=B_Dg\) then the wave \(\bar s+2ib\,H_{JH}\) is outgoing, its pattern is \(JH\), and its trace is \(\bar g+2ib\,H_{JH}|_{\partial D}\). Adding the sound-soft scattering correction for this last Herglotz incidence gives outgoing trace \(\bar g\) and far field \(JH+2ibT_DJH\). The stationary-phase constants use \(s\sim e^{ikr}H/(4\pi r)\). This is also the bounded conjugation in the independently verified *An exact orthogonal decomposition for independent phase tests on arbitrary CB walls*, Rethlas receipt 20261203T121410Z_b81c17b7f881. In particular \(S_DJ S_D=J\). The identity for incident planes
\[
                         S_DJ f_D(d)=f_D(-d)                 \tag{1}
\]
follows either by applying the same conjugation to the outgoing scattered solution of trace \(-p_d\), or by smooth angular approximation to a point mass. In the boundary-value derivation \(-\overline{p_d}=-p_{-d}\), so no action of a Hilbert space operator on a point mass is needed.

For a fixed moving wall let \(F_j\) denote the measured column of its enclosed source and \(f_{D_j}(d_j)\) the wall's physical column. Their difference is the outgoing field from trace \(U_{C_j}|_{\partial D_j}\), by exterior uniqueness. Thus
\[
 P_{D_j}\{\zeta_j(F_j-f_{D_j}(d_j))\}
                         =B_{D_j}\Re(\zeta_j U_{C_j}|_{\partial D_j}).
                                                               \tag{2}
\]
The moving-wall convergence facts needed in passing to a limit are contained in the same verified theorem. For clarity, the outgoing Dirichlet solution from wall data bounded in sup norm has a uniform sup-to-far-field estimate under the offset sandwich. Truncate on a fixed sphere with its exact outgoing Dirichlet-to-Neumann map. Zero-wall forced outgoing Dirichlet resolvents have a uniform \(L^2\)-to-\(H^1\) bound: otherwise zero extension across the moving obstacle, weak compactness, and testing away from the limiting wall give a homogeneous outgoing limit whose \(H^1\) trace vanishes on the smooth limit wall. Uniqueness makes the limit zero. Compactness in volume \(L^2\) and of the surrounding spherical trace in \(L^2\), followed by the real energy identity and the upper bound for the real outgoing boundary form by a multiple of the spherical \(L^2\) trace norm, contradict unit \(H^1\) norm. To treat sup-norm boundary data harmonically lift them, with zero data on the surrounding sphere, using the maximum principle. Cut the lift off in a common annulus before the sphere; its volume residual is uniformly \(L^2\)-bounded by the boundary sup norm, by interior gradient estimates on the cut. These estimates prove the stated bound. The same compactness with a smooth incident lift proves strong convergence of \(T_{D_j}\) on every fixed \(L^2\) illumination and of the columns for \(d_j\to d\) on a common exterior annulus and in the far field. The unitaries \(S_{D_j}\) therefore converge strongly to \(S_D\), and so do their adjoints since the limit is unitary. As a result \(P_{D_j}Z_j\rightharpoonup P_DZ\) for weakly convergent \(Z_j\rightharpoonup Z\). Applying these facts to (2) gives the asserted projection condition.

Finally expand the projection and use (1):
\[
 \tfrac12(\zeta f_D(d)+\bar\zeta f_D(-d))
    =P_D(\zeta f_D(d))=P_D(\zeta F)
    =V_F+ib\bar\zeta T_D(JF).
\]
This identity is reversible and is exactly \(T_D\alpha_F=V_F\). The two estimates apply independently to \(A,B\) even when the joint exterior is disconnected.

The two atoms in \(\alpha_F\) lie at distinct points of \(S^2\) and have nonzero masses; the remaining measure has \(L^2\) density. By the comparison proved in *A single far field distinguishes every pair of ellipsoids for illumination with a singular angular component*, distinct ellipsoids cannot agree at this incidence. For a common physical source and illumination, if the sequence of norms failed to tend to infinity it would have a bounded subsequence, and hence a common weak limit along a further subsequence. Exact zero traces on fixed walls give a constant instance. For the final uniform bound, if it failed we could take both widths, the discrepancy and each trace error tending to zero with the two column norms bounded by \(M\). Subsequence compactness of \(S^2,S^1\), weak compactness of the bounded Hilbert ball and norm-small discrepancy supply the same limit parameters and column on the two walls, giving the same contradiction.
