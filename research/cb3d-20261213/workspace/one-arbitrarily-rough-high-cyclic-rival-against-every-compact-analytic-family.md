# Uniform separation of every compact analytic family from arbitrary high cyclic rivals, down to any nonzero tilt

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Take a compact positive frequency interval and a compact finite-dimensional real analytic family of original solids \(B\). Concretely one may use finitely many families of real analytic embeddings of fixed compact real analytic surfaces, jointly real analytic in surface coordinates and finitely many real parameters on neighborhoods of compact parameter sets. The images are the walls, with the bounded material side. No parameter identifiability, algebraicity, rank condition on parameter derivatives or convexity is required.

There exists \(N<\infty\) depending only on this family and interval such that any member \(B\) is distinguished by its **one prescribed** column from every different original solid \(C\) admitting a rotational symmetry of order \(n>N\) about an axis not parallel to the incident direction. There is no lower cutoff on the nonzero sine of the angle. Axes, frequencies, directions and members may all vary. The competing \(C\)'s have no common regularity, analyticity, energy, size or topology requirement beyond the symmetry and original individual hypotheses.

In particular **all** analytic parameter families of the above kind are allowed, including ones with genuinely infinite angular series. The proof uses finite generation only for germs in a fixed finite parameter space. A compact family in an infinite-dimensional smooth or analytic function space need not satisfy this hypothesis. The result does not cover general CB or the case of exact parallelism.

## Proof

### The common setup and estimates

The appended proof on polynomial walls gives in detail four tools used here: the finite and affine parameter exclusions for dominant common hypersurfaces, local dependence through regular analytic walls, the high-character estimate (E1), and rotational symmetry of the limiting wall. We do **not** use the polynomial scaling (E2) or the polynomial assertion as a black box. We explain the common steps and all changes, in particular the passage through a potentially collapsing fluid region.

Suppose there are distinct matches with \(n_j\to\infty\). As there, choose a common housing and convergent centered frames with the third axis as the symmetry line of \(C_j\), and write
\[
          B_j\to B,\qquad k_j\to k>0,\quad
          d_j=(\delta_j,0,c_j)\to(\delta,0,c),\qquad \delta_j>0 .
\]
The frames may be incorporated as additional analytic parameters near the limit, using local rotation coordinates. Let \(U_{j,\pm}\) be the \(B_j\) totals and their conjugates and \(U_\pm\) the limiting pair, using plus for the actual total. Write \(R_\theta\) for rotation about the third axis, and \(w=x_1+i x_2\).

The fields are jointly real analytic in parameters (including physical experiment coordinates) and space through a uniform collar of \(B\) and locally on its exterior. Indeed the regular normal graphs in the dependence proof in the appendix now come from the jointly analytic embeddings by analytic local inversion of the nearest-point projection, a diffeomorphism for nearby parameters. The rest of its proof with the local tangential shifts and the pulled-back exterior form uses just those graphs. In particular the traces on the moving walls are genuine zeros on these charts. We can use the sphere representation uniformly at infinity. By (E1) of that proof, on projecting the \(C_j\) total and its conjugate to the cyclic character \(m\bmod n_j\), for
\[
                          M\le |m|\le n_j/2
\]
the two projected fields \(T_{j,m,\pm}\), extended by zero in \(C_j\), satisfy on a fixed ball strictly larger than the housing
\[
                     \|T_{j,m,\pm}\|_{H^1}
                           \le K L^{|m|}\delta_j^{|m|}/|m|! .       \tag{F1}
\]
Here and below use the entire projection of the actual fields, not just one ordinary angular coefficient. The endpoint \(|m|=n_j/2\) if present has the identical proof: the lowest absolute index is still \(|m|\), which is all the estimate uses. The incident part is estimated by the same tilt Taylor expansion. On the end the divided scattered amplitudes in this projection have the same bound with changed constants as holomorphic functions through radial infinity in a fixed disk and local complex angular charts. Restricting there to ordinary index \(m\) has the same estimate on smaller rotation-invariant sets by averaging. On the end these are also the projections for \(B_j\).

The initial limit argument of the polynomial proof now applies verbatim up to the rotational symmetry of \(B\). If \(\delta>0\), the limit has the infinite estimate (R1) and the almost-every-circle argument applies. If \(\delta=0\), (F1) leaves only finitely many ordinary indices at the limit and the constant-plane resultant applies. No defining polynomial is needed. Fix a rotational open region \(\mathcal O\) consisting of the exterior of \(B\) and a thin full collar through its wall, for example the exterior of the closed inner parallel solid at depth \(b>0\). Choose \(b\) sufficiently small throughout. The continuations of \(U_{j,\pm}\) exist on a neighborhood of its closure for all large \(j\). Fix a centered housing radius \(R\) with strict clearance for all solids and these collars, and apply (F1) on a larger ball. Increase \(M\) if needed so that \(M/R>\sup_j k_j\).

Use ordinary projection \([f]_l\) with factor \(e^{-il\theta}\) in the normalized integral of \(f(R_\theta x)\); use \([f]_{m,n}\) for the analogous average on the \(n\) angles. Set
\[
                     V_{j,m,\pm}=[U_{j,\pm}]_{m,n_j}
                                  \quad\text{on }\mathcal O .
\]
For the unbounded component \(D_j\) of \(\mathcal O\cap G_{C_j}\), every \(T_{j,m,\pm}=V_{j,m,\pm}\) there by the equation and end agreement. Also the **unprojected** true totals of \(C_j\) equal \(U_{j,\pm}\) there. Thus at all relative boundary points of \(D_j\) in \(\mathcal O\) these functions vanish by continuity on the true wall. These assertions make no identification on other components.

### Control of whole ordinary angular tails by finite tests

First take \(\delta=0\). For any fixed integer \(h\ge1\), let \(A_h(\lambda,x)\) denote either signed total with all ordinary weights \(|l|<h\) removed. Here \(\lambda\) denotes the full real parameter in a local chart about the limit \(\lambda_*\). This is analytic jointly on the indicated spatial neighborhoods by compact rotation averaging. For each \(h\) there is a **finite** list of ordinary Fourier evaluations \(g_i(\lambda)\) of the two signs, of indices \(|l|\ge h\), taken in a fixed real open spherical annulus outside the housing, such that on each compact subset of \(\mathcal O\), with any fixed finite number of spatial derivatives,
\[
                          \|A_h(\lambda,\cdot)\|\le C\max_i|g_i(\lambda)|       \tag{F2}
\]
near \(\lambda_*\). We allow real and imaginary parts as generators, and zero right hand side for an empty list.

Indeed in the Noetherian ring of real analytic parameter germs at \(\lambda_*\), take finite generators from all these evaluations (both signs, all points of the annulus, all indicated indices) for their ideal. On any real analytic parameter arc through \(\lambda_*\), let \(s\) be the least order of the selected generators, possibly infinity. Every annular evaluation has order at least \(s\). Thus the Taylor coefficients of \(A_h\) along the arc through orders strictly below \(s\) vanish there by ordinary Fourier uniqueness. By spatial analytic identity they vanish everywhere on the connected \(\mathcal O\), also with all derivatives. This proves the same order inequality for evaluations along **varying** analytic spatial arcs, by joint analyticity. For (F2) locally, if no bound holds at a point, one real component \(f(\lambda,x)\) of a derivative admits points approaching the base point with \(f\ne0\) and \(\sum g_i^2/f^2\to0\). Real analytic curve selection on the semianalytic graph with that ratio as extra coordinate gives an arc contradicting the order inequality. Finite covering proves (F2). This uses just the classical Noetherian theorem for convergent power series and real analytic curve selection. In particular it does not assume a complex neighborhood on which infinitely many separate ideal identities hold at once.

Let \(\eta_j\) be the maximum of \(\delta_j\) and the numbers
\[
           |g_i(\lambda_j)|^{1/|l_i|}
\]
for the **finite** lists \(1\le h<M\) and their weights \(l_i\). Since \(B\) and the limiting plane are rotational, these evaluations tend to zero. Take a subsequence with \(\delta_j/\eta_j\to a\in[0,1]\). For each fixed \(h\ge M\), all the finitely many generators at that \(h\) satisfy the estimate (F1) at their individual weights eventually, by ordinary projection on the free annulus and local estimates there. Consequently for every fixed \(h\ge1\), in the compact-set norms just used,
\[
                A_h(\lambda_j,\cdot)=O_h(\eta_j^h),\qquad
                A_h(\lambda_j,\cdot)=O_h(\delta_j^h)\quad(h\ge M).  \tag{F3}
\]
There is no growth bound on the constants as \(h\to\infty\). The point of (F3) is that it controls even the aliases of a fixed character, despite the possible very rapid decrease of the tilt.

For every fixed integer \(m\), the projected functions \(V_{j,m,\pm}/\eta_j^{|m|}\) converge on compact sets of \(\mathcal O\) in all smooth norms after diagonal extraction. Denote the limits by \(V_{m,\pm}\). For \(m\ne0\) this follows from (F3) at \(|m|\) by boundedness of cyclic averaging with the compact sets enlarged by rotations. For all fixed \(m\) one can replace the cyclic projection by the ordinary one in taking this limit: their difference is the cyclic projection of the tail at \(|m|+1\) eventually. Hence the limits are of ordinary weight \(m\), analytic by the Helmholtz equation, with \(V_{0,\pm}=U_\pm\). On the end they have the limiting projected incident fields and corresponding outgoing or incoming parts. This follows by the exterior sphere representation, including for the divided amplitudes through radial infinity by smooth convergence of the scaled Cauchy data. For \(m\ge0\) the incident fields are
\[
                    e^{\pm ikc x_3}(\pm ik a w/2)^m/m!              \tag{F4}
\]
by Taylor expansion, with the zeroth power interpreted as one. If \(a=0\), the limits of all weights \(|m|\ge M\) are zero, but **at least one positive weight** of one of the signs has a nonzero limit. Indeed after subselection a fixed generator realizes the maximum defining \(\eta_j\) and gives a nonzero limit at its index. If negative, use conjugation and interchange signs. Real or imaginary component generators suffice for this argument.

### Reaching a regular open part of the wall

We establish access under \(\delta=0\). In particular a channel shrinking to zero width cannot be treated as an open limiting path without proof. Write \(\rho\) for signed distance, positive outside \(B\), so \(\mathcal O=\{\rho>-b\}\).

If \(D_j\) does not meet \(\{\rho<-3b/4\}\), then all of \(G_{C_j}\) stays in \(\{\rho\ge-3b/4\}\) by paths from infinity and the intermediate value theorem. Its whole wall lies there too and carries the continued zero of \(U_{j,+}\). Thus for every wall point \(x\), the angular function \(U_{j,+}(R_\theta x)\) has at least \(n_j\) zeros. On the compact region of possible \(x\)'s this is part of one restricted analytic family, using finitely many compact charts for space, parameters and angle. The number of isolated real angular zeros is uniformly bounded by subanalytic uniform finiteness, as used in the appended proofs. Alternatively (F2)'s finite-ideal argument applied to the angular function with \((\lambda,x)\) as parameters gives a uniform bound by normalizing by finitely many evaluations and applying one-variable zero counting on compact intervals. Thus for large \(j\) the angular function vanishes identically for every such point. The rotation vector is tangent to the wall where the true gradient is nonzero, hence everywhere by density (zero Cauchy uniqueness), so \(C_j\) is rotational. This is impossible for a distinct match: for each such individual nonparallel experiment take arbitrary finite orders of its symmetry, use (F1) at all sufficiently high indices and the (R1) argument of the appendix to see that \(B_j\) is rotational too. For two rotational bodies take arbitrarily high nonzero incident characters. Their totals agree in the unbounded joint fluid and any nonempty omitted comparison component would give a Dirichlet mode there, impossible by the angular energy bound in the housing. In detail rotations preserve each such component by connectedness of orbits, and the mode with zero trace extends by zero in \(H^1\) by truncation as in the appendix. A nonempty component exists on one side for distinct bodies.

Consequently take \(D_j\) reaching \(\rho<-3b/4\). Pass to a Hausdorff limit \(K\) of the compact complements \(\mathbb R^3\setminus D_j\) inside the housing, and let \(E\) be the unbounded component of \(G_B\setminus K\). Compact subsets of the complement of \(K\) eventually lie in \(D_j\). We claim some open patch of \(\partial B\) is disjoint from \(K\) with its local exterior side in \(E\). Otherwise \(\partial E\subset K\): any point of \(\partial E\) off \(K\) must be on the smooth wall, and its local exterior is connected and meets \(E\), giving such a patch.

Fix a positive \(m\ge M\). In this access argument use **\(\delta_j^m\)** as divisor regardless of \(a\). By (F3) extract a limit
\[
                        Z=\lim_j V_{j,m,+}/\delta_j^m
\]
smoothly on compact subsets of \(\mathcal O\). It is analytic, of weight \(m\), and nontrivial since its end incident field is (F4) with \(a\) replaced by 1. If \(\partial E\subset K\), then \(Z=0\) on all of \(\partial E\). Indeed these points are in \(\overline{G_B}\subset\mathcal O\) and are approached by relative boundary points of \(D_j\): use points of \(E\) nearby, eventually inside \(D_j\), and points of the compact complements tending to the specified point. Use a short segment and the zero trace of \(V_{j,m,+}\) at the first exit.

Write \(T_j=T_{j,m,+}/\delta_j^m\) in the ball of radius \(R\); this sequence is bounded in \(H^1\) by (F1). Pass to a weak limit \(T\) there. On \(E\) inside the ball it equals \(Z\). Let \(W\) equal \(Z\) on \(E\) and zero elsewhere in this ball. It belongs to \(H^1\), by the zero trace and truncation in modulus. Explicitly choose a smooth scalar cutoff of \(|Z|/\epsilon\) zero through 1 and one from 2 onwards. Multiplying \(W\) by it gives \(W_\epsilon\) supported away from \(\partial E\) in the closed ball, with convergence in \(H^1\) by dominated convergence using the bounded gradient of \(Z\) near this compact region. Here the zero set is null inside \(E\). These tests are zero on \(\bar C_j\) for large \(j\), because their supports in the closed ball are compactly inside \(E\). Integration by parts gives, for the Helmholtz energy form \(b_j(f,g)=\int_{|x|<R}(\nabla f\cdot\nabla\bar g-k_j^2 f\bar g)\),
\[
 b_j(T_j,W_\epsilon)=\int_{|x|=R}\partial_\nu T_j\,\bar W_\epsilon,\qquad
 b_j(T_j,T_j)=\int_{|x|=R}\partial_\nu T_j\,\bar T_j .
\]
The traces and derivatives on this sphere converge smoothly to those of \(Z\) by agreement on \(D_j\). Let \(b_*\) denote the form at \(k\). First let \(j\to\infty\), then \(\epsilon\downarrow0\). We obtain
\[
     b_*(W,W)=b_*(T,W)
       =\int_{|x|=R}\partial_\nu Z\,\bar Z
       =\lim_j b_j(T_j,T_j).
\]
The first equality follows from equality on \(E\) and the zero extension by the cutoff approximation. Thus \(b_j(T_j-W,T_j-W)\to0\). The set \(K\) is rotational: approximate every angle by cyclic angles, using Hausdorff convergence and the exact invariance of \(\mathcal O\) and \(D_j\) under the discrete group. Hence \(E\) is rotational, \(W\) has weight \(m\), and the difference has character \(m\bmod n_j\). The angular energy bound forces \(T_j\to W\) in \(L^2\). In particular the mass tends to zero inside \(B\).

This is inconsistent with reaching to depth \(3b/4\). The critical zeros of \(U_+\) in the closed strip \(-2b/3\le\rho\le-b/3\) have signed distances forming a null subset of that interval. Indeed they form an analytic set there of dimension at most one, since on an open two-dimensional stratum both Cauchy data would vanish. Use local real analytic stratification in the ambient collar. The function \(U_+\) is rotational since \(\delta=0\), as is the strip, so off the axis the set consists locally of isolated circles in the sense that its meridian set is discrete by dimension. On the axis there is no interval of zeros: the axial value determines the regular rotational Helmholtz germ by even powers of cylindrical radius and the equation, whose radial recursion has coefficients \(4l^2\) at positive order \(l\). Thus the asserted null set follows.

Choose one remaining depth. Take points \(x_j\) of \(D_j\) at that depth by connectedness, passing to a limit \(x\). If \(U_+(x)\ne0\), there is a fixed small ball in \(B\cap\mathcal O\) contained in \(D_j\) eventually, since relative boundaries are zeros of \(U_{j,+}\). If \(U_+(x)=0\), a real quadrature has a nonzero derivative in some direction. In a small fixed graph box its zero set for \(U_{j,+}\) is a single graph with uniformly separated top and bottom faces by smooth convergence and the implicit function theorem. All relative boundary points lie on that graph. At least one of the connected sides lies in \(D_j\) since \(D_j\) is open and contains \(x_j\). Pass to a subsequence fixing that side and take a fixed ball in it. In either case \(T_j\to Z\) on this ball inside \(B\). Analytic uniqueness on the connected \(\mathcal O\) contradicts vanishing limiting mass. This proves the access claim.

### From discrete zeros to a stationary wall

Take a patch supplied by the claim and a point \(y\) there with nonzero normal derivative of \(U_+\), using zero Cauchy uniqueness. Its complex conjugate has the same regularity. Use a small real box about \(y\) and a compact path from the end through \(E\) into this box, all off \(K\) and in \(\mathcal O\). On small fixed neighborhoods of this union we have equality of the true and continued projections for large \(j\). In particular (F1) applies there to \(V_{j,m,\pm}\). By the constant-coefficient interior estimates, the same bounds, with changed constants, hold for their holomorphic spatial extensions on fixed smaller complex neighborhoods. For example on a slightly larger real ball use the Green formula on an intermediate sphere, estimating traces by interior estimates; the complex kernel has a regular fixed determination close to the center uniformly in the band.

On this chain of charts form
\[
              W_\pm(t,x)=\sum_{m\ge0} t^m V_{m,\pm}(x).
\]
By (F1) and convergence at each fixed index this is entire in \(t\), jointly holomorphic. The low-index convergence on small complex charts follows likewise from real smooth convergence with the equation, including for each scaled low projection. On the end the incident vector is given by \(p(t)\cdot x=k(c x_3+a t w/2)\) by (F4), and the two signed divided scattered amplitudes are entire of exponential type on the fixed radial disk and angle charts by (F1). If \(a=0\) the families are polynomials in \(t\) with a constant plane. Thus in either case the two families have no common hypersurface projecting dominantly onto space, by the two exclusions in the appendix. This use of a complex null perturbation does not change any of the real data hypotheses.

To prove there is a common graph we must handle the discrete parameter sampling and the negative indices. Use the Laurent interpolants
\[
     L_{j,\pm}(t,x)=\sum_{-n_j/2<m\le n_j/2}
                              (t/\eta_j)^m V_{j,m,\pm}(x).
\]
At \(t=\eta_j\exp(2\pi i l/n_j)\) the values are exactly the unprojected fields \(U_{j,\pm}(R_{2\pi l/n_j} x)\), by finite Fourier inversion. The formula holds on complex charts by analytic identity, using the jointly continued fields around the compact orbit. For small fixed \(r>0\) the interpolants on
\[
                             \eta_j^2/r\le |t|\le r
\]
are uniformly close to \(U_\pm\) on a small complex box about \(y\), with error bounded by \(o(1)+O(r)\). Indeed the positive powers cost at most constants times \(|t|^m\) with a factorial bound above \(M\), by (F1), and the negative ones likewise with \(\eta_j^2/|t|\). For the finitely many low indices use (F3) and the interior complex estimates. The constant term converges to \(U_\pm\). On \(|t|=r\) we have uniform convergence to \(W_\pm\), by the same summable estimates.

Choose a real transverse coordinate \(s\) with the other two coordinates \(u\) so that the plus equation has a simple root in \(s\) at \(y\). With a small fixed \(s\)-disk and smaller complex \(u\)-box, then \(r\) sufficiently small, \(L_{j,+}=0\) has exactly one simple root \(s=\beta_j(t,u)\) there, holomorphic throughout this annulus by the argument principle and implicit inversion. At each sampled \(t\), the rotated walls of \(B_j\) give precisely this root for real \(u\), by convergence to the fixed rotational wall in the same graph box, uniformly over rotations. Consequently
\[
                f_j(t,u)=L_{j,-}(t,u,\beta_j(t,u))
\]
vanishes there also for all complex \(u\) by identity. It is uniformly bounded on the annulus. On \(|t|=r\) it converges uniformly on smaller boxes to \(W_-(t,u,\beta(t,u))\) with \(\beta\) the analogous plus root for \(W_+\), holomorphic on the disk through zero.

For each fixed \(l\ge0\), the Laurent coefficient \(f_{j,l}(u)\) tends to zero. In fact the discrete Fourier sum at frequency \(l\) implies
\[
                   0=\sum_{h\in\mathbb Z} f_{j,l+h n_j}(u)\,
                                                    \eta_j^{h n_j}.
\]
The strictly positive \(h\) contributions cost at most \(C r^{-l}\sum_{h\ge1}(\eta_j/r)^{h n_j}\) by Cauchy. For negative \(h\) the bound is \(C(r/\eta_j^2)^l\sum_{h\ge1}(\eta_j/r)^{h n_j}\) using the inner circle, for \(n_j>l\). Both vanish. Taking coefficients on the fixed outer circle proves the limiting residual vanishes identically.

The common graph \(s=\beta(t,u)\) must be independent of \(t\), since a nonzero \(t\)-derivative anywhere would give a dominant projection. At zero its real graph is the selected patch of \(\partial B\). Thus every \(V_{m,\pm}\), \(m\ge0\), vanishes there. Each of them separately was constructed analytically on the **entire** collar by (F2)–(F3), even if the infinite series was proved to converge only on the accessed charts. Connected real analyticity of \(\partial B\) propagates the zero trace to the full wall. If \(a=0\) all positive weights now vanish identically by homogeneous outgoing or incoming uniqueness and continuation, contradicting the nonzero positive weight. Thus \(a>0\). Each positive weight of the plus family is exactly the true \(B\) solution to (F4) by uniqueness.

### Final comparison

We now have the high-character limit used in the last two sections of the appended polynomial proof. In the case \(\delta=0\) fix \(m\ge M\) and divide on both sides by \(\eta_j^m\). The \(B_j\) cyclic projections converge with their derivatives on every compact subset of \(\mathcal O\) to the nontrivial weight \(m\) physical solution just obtained, with nonzero entire incident field (F4). In the case \(\delta>0\) take \(m\ge M\) and no division. Rotational invariance of \(B\) and ordinary Riemann sums on its whole continued collar and exterior give exactly the nonzero weight \(m\) solution of the limiting tilted plane, as in the appendix. Both limits vanish on \(\partial B\).

For clarity the last comparison uses no polynomial after this point. Each nonzero point of the limiting weight field in \(G_B\) inside the housing joins the exterior of that ball through its nonzero set, since an enclosed nonzero component would carry the weight \(m\) and violate the angular bound \(m^2/R^2>k^2\). The compact path and all its rotations miss \(\bar B_j\) eventually. A first encounter with \(\bar C_j\) on traversing the path from the end is impossible by projected agreement up to that point and uniform nonvanishing. Thus the omitted region in the actual \(B_j\) fluid has volume tending to zero, by dominated convergence since the limiting zeros and the wall are null. A protrusion would give a component with a fixed positive volume lower bound by the original Dirichlet comparison applied **without projection**. Hence eventually \(\bar C_j\subset B_j\), using also the exposed-contact theorem.

On a regular patch of the limiting unprojected wall field, the joint real analytic continuations give the same fixed box of clearance as in the appended nested argument by strict monotonicity of a quadrature in the transverse coordinate. Hence the normalized \(C_j\) projections have mass bounded below on an interior ball in that box. Integration of their energies on each small outward parallel enlargement \(B^s\) gives the upper bound by the projected boundary flux on \(\partial B^s\) divided by \(m^2/R^2-k_j^2\). Sending \(j\to\infty\) and then \(s\downarrow0\) makes this upper bound zero by the limiting weight's zero trace. This contradiction proves the assertion.

### Appended proofs

The first proof includes the analytic dependence argument, both dominant-projection exclusions with their dependencies, and the detailed last comparison. Its polynomial blow-up and coefficient divisibility step are not needed for the analytic-family proof above. The further appendices give the angular estimates, the limit argument for a nonparallel plane, the comparison and contact lemmas, and the constant-frequency part of the wavevector argument.



# A high rotational order on an arbitrary rival of a regular algebraic wall, uniformly to arbitrarily small nonzero tilts

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix a compact positive frequency band. Let \(\mathcal B\) be a compact family of pairs \((B,P)\), where \(B\) is any original solid, \(P\) a real irreducible polynomial of a fixed degree \(D\), and
\[
                 P=0,\qquad \nabla P\ne0\quad\text{on }\partial B .
\]
Use coefficient convergence and smooth convergence of the marked boundaries as embedded walls. There is no condition on the rest of the algebraic set or on hyperbolicity. In particular one may use compact patches in coefficient space with a continued compact regular component and with the stated irreducibility and degree. There exists \(N\) such that for **any** \((B,P)\in\mathcal B\), at any one prescribed experiment in the band, the following holds.

If another original solid \(C\) is invariant by a rotation of order \(n>N\) about **any** affine line not parallel to \(d\), then equality of the full complex columns implies \(B=C\). In fact the proof precludes a matching sequence with \(n\to\infty\) and distinct members. There is **no positive lower bound on the tilt required**. There is no convexity, common chart, energy, analyticity, topology or housing assumption on \(C\). The axes need not be known in advance. The roles in the statement can of course be exchanged.

The conclusion is about exact equality. A high-order symmetry assumption on a member and a polynomial assumption on the other remain. The proof does not settle the unrestricted problem or include parallel incidence.

## Proof

### A sequence and two exclusions for a moving common zero

Suppose there is a sequence of unequal matches with \(n_j\to\infty\). There is a common housing ball. Indeed the fields of the \(B_j\)'s are uniformly nonzero beyond a fixed radius, by the smooth convergence after extraction, continuous Dirichlet scattering and the uniform outgoing estimate there. A farthest point of any \(C_j\) beyond that radius is accessible from infinity in the common exterior and gives a contradiction. Each axis meets the convex hull of the corresponding \(C_j\), by averaging an orbit. Thus one can make bounded translations and rotations, taking subsequences of the motions, to use the third axis throughout. Divide by the constant incident phase after translation and use that same coordinate change for the whole experiment. Take
\[
 d_j=(\delta_j,0,c_j),\qquad \delta_j>0,\quad
 d_j\to (\delta,0,c),\quad k_j\to k>0,\qquad (B_j,P_j)\to(B,P)
\]
in these frames. Write \(R_\theta\) for positive rotation by \(\theta\), \(w=x_1+i x_2\). A weight \(m\) is multiplied by \(e^{im\theta}\) under composition with \(R_\theta\). For the two signs use the physical total and its conjugate on real points, outgoing at signed frequencies \(k,-k\), respectively. On complexification the same parameter is used for both signs, including when it is no longer real.

We specify two facts about moving zeros that will be used. The spatial charts in question are complex neighborhoods along paths from the real end, carrying both signs holomorphically for the entire indicated parameter surface. We exclude a common hypersurface that projects with full rank onto spatial coordinates at some regular point.

* For \(t\in\mathbb C\), let \(p(t)=p_0+t v\), with \(v\ne0,\ p(t)^2=k^2\) using the bilinear square. Take the two incident fields \(\exp(\pm i p(t)\cdot x)\). Suppose the scattered amplitudes at \(x=\omega/z\), after division by \(z\exp(\pm ik/z)\), are holomorphic through \(z=0\) on a fixed disk times the parameter plane with local complex angle charts, bounded there on smaller charts by \(C\exp(C|t|)\). Then there is no such common hypersurface. This is precisely the constant-frequency dominant-hypersurface argument in the appended wavevector proof. For clarity, use \(M=\mathbb C\), multipliers 1, puncture infinity with orders \(m=1,q=0\), and real observation directions with \(v\cdot\omega\ne0\). The product (V2) is bounded away from zero at \(t=0\) for small \(z\). The counts use only the stated upper bound and this fixed-parameter lower bound. The forbidden ray uses the two opposite exponents in (V1) and the same bound. The fiber sums and spatial propagation then apply without change. No real arc of this particular affine line is needed: the fixed parameter replaces the physical point in the lower bound, there are no multiplier zeros, and we use the proof up to the exclusion, before parameter counting or comparison of physical bodies.
* For constant \(p_0\) real of length \(k\), allow a **finite Laurent polynomial** in \(t\in\mathbb C^*\) for each scattered part, with the same free-end amplitude regularity at \(z=0\) coefficient by coefficient. Again there is no such common hypersurface. Indeed the two totals are Laurent polynomials. A dominant common component gives a common root over the algebraic closure of the spatial meromorphic germ field by the resultant. Remove both lowest monomials with identically vanishing coefficients stripped away. The vanishing resultant continues through the chain of spatial charts, using the same extreme exponents throughout. The case of a nonzero degree-zero polynomial after stripping is immediately impossible. Thus on a generic real end direction the two polynomials have a common nonzero root at generic \(z\), since each nonzero extreme coefficient stays nonidentically zero there (choose direction by analytic identity). Choose also \(k-p_0\cdot\omega\ne0\). The roots satisfy
\[
                       1-z^2 a_+(z,t)a_-(z,t)=0
\]
in the notation for the amplitudes above. This nonzero Laurent polynomial has coefficients holomorphic at \(z=0\). After removal of a monomial its nonzero roots on a small punctured disk are a finite list of convergent meromorphic Puiseux germs, or there are no such roots. On a sector at least one must satisfy both original equations identically, since discrete sets cannot cover an open set. Dividing the plus equation by the outgoing exponential would equate \(\exp(i(p_0\cdot\omega-k)/z)\) to a meromorphic Puiseux germ. This is impossible.

In either argument it suffices to find simultaneous roots with spatial projection containing a real open subset in a chart. Indeed if there is no dominant common hypersurface, stratify the common analytic zero set locally by complex rank of the projection. There are no open product components. By the holomorphic rank theorem the projection is covered by countably many complex submanifold pieces of dimension at most two, whose intersections with real space are null by analytic identity in local defining charts. The argument also works on restricting the parameter to any open part where the roots are found.

### The limit wall is rotational

Use a fixed large ball in our frames and rescale the estimates of the appendix to that ball. The high-character estimate proved there, on inserting the tilt explicitly, gives for each sign and all \(M\le |m|<n_j/2\) a bound
\[
                 C_1\,\frac{L^{|m|}\delta_j^{|m|}}{|m|!}             \tag{E1}
\]
for the scattered cyclic projection of \(C_j\) in \(H^1\) on a larger ball, with zero extension of the total. Indeed expand only the factor \(\exp(\pm ik_j\delta_j x_1)\) in the plane, leaving the axial factor unchanged. Terms through degree \(|m|-1\) drop out, and the first spatial derivatives of the remainder obey the same bound with enlarged \(L\). Coercivity in the character costs a fixed factor. By taking the trace and projecting also to the individual ordinary weight \(m\), this estimate applies on the free end to that part of the matched scattered field of \(B_j\). In particular its amplitude after the above division obeys (E1) on a fixed small \(z\)-disk including zero and on fixed small complex angle charts, with enlarged constants. One can use Green representation on a still larger sphere: interior estimates there from the trace and the outgoing radial propagation, or the outgoing Dirichlet-to-Neumann bound and the two layer kernels, give this assertion directly. The divided kernels are holomorphic and uniformly bounded there with every fixed source derivative, since the source sphere is fixed and the frequencies stay in a compact positive band. There is no estimate for a low character of \(C_j\) in the interior being presumed.

If \(\delta>0\), the limiting column of \(B\) has the infinite angular estimate (R1) of the first appendix by the identical trace and Hankel calculation there. The proof there shows that almost every angular circle with a fluid section is completely fluid. This forces rotational symmetry of the smooth solid \(B\): a circle with an interior material point and a fluid point would give an open family of such circles, and regular closedness then gives invariance.

If \(\delta=0\), (E1) implies finite angular support of the limiting scattered wave at the end. The axial plane is invariant. To see that \(B\) is again rotational, let \(L_3\) generate rotations. The product of the operators \(L_3-im\) over the finitely many scattered weights annihilates the scattered field on the end, hence throughout the connected fluid. Polynomial interpolation in \(L_3\) gives the individual analytic components on that whole fluid. They rotate locally with their corresponding weights. Use the resulting Laurent polynomial in \(t\) for the two signs, including the plane as the constant contribution. If the rotation vector field is transverse to the wall at some point, over an open set of nearby real fluid points a short arc hits the wall while staying in the fluid before contact. By continuity the Laurent families then have simultaneous roots \(t=e^{i\theta}\) over a real open set. This contradicts the constant-plane exclusion. Tangency everywhere preserves the compact wall by the flow and therefore preserves the solid.

Consequently \(P\) is invariant under all such rotations. Indeed any polynomial vanishing on the marked wall is divisible by \(P\). In a chart with one nonzero partial derivative use the resultant in that coordinate: it vanishes on an open set of the two real remaining coordinates, hence identically. Irreducibility and Gauss's lemma give divisibility, taking real and imaginary parts for complex coefficients. Applying this to rotations of \(P\) gives real scalar multiples by degree. Their compact connected multiplicative group is trivial.

### Local dependence through the regular polynomial wall

We record the analytic dependence used below, since the spatial point in a continuation must not be differentiated as a fixed point on a moving boundary. For coefficients \(Q\) close to \(P\) the selected component is given by a normal graph on \(\partial B\) by the analytic implicit function theorem with parameters. It includes all the selected walls for large \(j\) by smooth convergence. At nearby real parameters (coefficients, direction and frequency), the exterior fields of the selected component have a **joint** real analytic continuation through the wall on a uniform collar, locally in space on the union with the exterior. Thus, on each compact subset of this region, they have holomorphic extensions for parameters sufficiently close to the base ones, including nonreal coefficients. For these extensions the totals vanish at nearby complex points of \(Q=0\) on the continued wall charts. The two signs are extended separately. Directions can be taken in the unit quadric.

Here are details giving the asserted uniformity. Use a compactly supported change of variables from the old wall to its normal graph, by extending the small normal displacements with a smooth cutoff. On a ball with outgoing sphere condition as in the appendix (conjugated for the negative sign), pull the Helmholtz form back to the fixed fluid with zero wall trace. Its coefficients are analytic in the parameters in each fixed finite smooth norm by the analytic graphs and fixed cutoff. The sphere map is analytic locally in frequency in operator norm by the uniform large-order Hankel estimates on complex neighborhoods in the appendix and the absence of real zeros. The incident forcing at the outer sphere is analytic. The base form is invertible: after a positive mass shift and a finite rank trace correction it is coercive in real part by the large-order sign, and its kernel is zero by exterior uniqueness. Compactness of the mass embedding gives Fredholm invertibility. Local inversion by a norm-convergent series now gives holomorphic dependence in \(H^1\). On smaller charts this applies also in every fixed finite spatial Sobolev norm by ordinary local elliptic estimates to the smooth pulled-back equation with zero boundary condition. More explicitly the small complex perturbations remain strongly elliptic and the estimates of each fixed order are locally uniform by absorption of the leading perturbation and lower order induction. Holomorphy in the stronger norm follows from local bounds and the Cauchy formula, or by pairing first with the dense smooth tests. In interior charts kept fixed this already gives joint analyticity by interior analytic estimates for the constant-coefficient Helmholtz equation.

In boundary coordinates use analytic normal charts \(X_Q(u,s)\), two tangential coordinates \(u\), exterior coordinate \(s>0\), analytic in \(Q,u,s\). These charts may be taken to be the original normal coordinates with \(s\) shifted by the graph height. In the pullback one may additionally replace \(u\) by \(u+h\) on a smaller patch, interpolating to the identity by a fixed smooth cutoff in the original chart. This family preserves the reference boundary before the graph map, and depends analytically on the translation \(h\) in each fixed finite smooth norm (the translated part of the chart is analytic). Thus the first \(s\)-derivative at \(s=0\), evaluated at a fixed chart center, depends analytically on \(h\) and the parameters by the same argument and Sobolev embedding. For real parameters this derivative is the actual derivative at the translated tangential point by uniqueness. We have joint analytic Cauchy data with value zero. The analytic Cauchy theorem with parameters for the noncharacteristic equation in \(s\) gives the asserted joint continuation. Agreement on the real fluid side follows by zero Cauchy uniqueness, for example extension by zero of the difference and elliptic uniqueness in physical coordinates. A finite cover gives the collar and the continued identities. This proof also gives convergence on compact fluid sets in the preceding uses of continuity, without any assertion of analytic dependence for \(C_j\).

### Blowing up the tilt and the positive angular weights together

Suppose first \(\delta=0\). Decompose the polynomials as \(P_j=\sum_{\ell=-D}^D P_{j,\ell}\) by weight (in \(w,\bar w,x_3\), with \(\bar w=x_1-i x_2\) in complex coordinates). For any fixed coefficient norm put
\[
       \eta_j=\max\big\{\delta_j,\ \max_{1\le\ell\le D}
                                  \|P_{j,\ell}\|^{1/\ell}\big\}.
\]
Then \(0<\eta_j\to0\). Pass to limits
\[
       \delta_j/\eta_j\to a,\qquad
       \eta_j^{-\ell}P_{j,\ell}\to H_\ell\quad(1\le\ell\le D).
\]
At least one limiting coefficient has norm one or \(a=1\).

Complexify rotations by setting \(e^{i\theta}=\xi\), then use \(t=\eta_j\xi\). On the physical rotation circle the rotated solution as a function of \(x\) solves the problem for the wall \(P_j(R_\theta x)=0\) and the correspondingly pulled-back plane. On inserting \(t\), the coefficient polynomial and the incident phase vector contracted with \(x\) are
\[
 \sum_{\ell=-D}^D (t/\eta_j)^\ell P_{j,\ell}(x),\qquad
 k_j\left[c_j x_3+\frac{\delta_j}{2}
                      \left((t/\eta_j)w+(\eta_j/t)\bar w\right)\right].
\]
For any fixed compact spatial sets in the above exterior and collar, on \(\eta_j\le |t|\le r\) with \(r>0\) sufficiently small these are in the joint parameter neighborhood for all large \(j\). For negative weights this uses the reality of \(P_j\). The dependence extends a little past both boundary circles. On \(|t|=r\) the data converge to
\[
        Q_t=P+\sum_{\ell=1}^D t^\ell H_\ell,\qquad
                  p(t)\cdot x=k(c x_3+a t w/2).                    \tag{E2}
\]
The limiting fields \(W_\pm(t,x)\) are holomorphic through \(t=0\) there. In particular, for each fixed \(m\ge0\), on these spatial sets
\[
      \eta_j^{-m} [U_{B_j,\pm}]_m\ \longrightarrow\
                       [t^m]W_\pm(t,x) .                            \tag{E3}
\]
Square brackets with a subscript mean the ordinary angular projection by real rotations of the spatial point. For this formula enlarge the compact sets by their rotations, using a rotational collar of \(B\). In the collar take the continued fields. The rotated continuation agrees with that for the rotated polynomial, by agreement on the exterior and then identity. Formula (E3) is Laurent coefficient extraction starting at \(|t|=\eta_j\) and moving to \(|t|=r\); it holds in every fixed finite spatial derivative norm on smaller compact sets. On the end it applies also to the divided scattered amplitudes through \(z=0\), by the sphere representation. There is no evaluation of an exterior field at a distant complex-rotated point in this argument.

In fact the germ of the limiting family on the end is entire in \(t\). Its scattered amplitudes for \(m\ge M\) have Taylor coefficients bounded by \(C_1 L^m a^m/m!\) by (E1). The finitely many lower coefficients are holomorphic on a common small disk in \(z\) and angle charts. The entire sum is of exponential type there. If \(a=0\) the amplitudes are polynomials of degree less than \(M\). The incident vector in (E2) has bilinear square \(k^2\), and the opposite signs carry opposite phases, even at complex parameters.

The joint families continue for **all** \(t\) along spatial paths from the end to the collar charts just used. Indeed for any one such path through the exterior and the collar, every sufficiently small \(t\) has continuation along that fixed path by the joint construction. The path lemma in the appendix with parameter plane \(\mathbb C\) supplies joint continuation for all \(t\), since a disk is nonpolar. It agrees for small \(t\) with the constructed family by uniqueness. If \(a=0\), polynomial dependence persists by identity on spatial overlaps or by vanishing of the higher parameter derivatives. Thus the moving common zero exclusions apply also on the collar charts.

If some \(H_\ell\ne0\), it cannot vanish on the entire real marked wall: divisibility by \(P\) and the degree bound would make it a constant multiple of \(P\), impossible for positive weight. Choose \(y\) there with one such nonzero value. The polynomial \(Q_t(y)\) has an isolated zero at \(t=0\). For every real \(x\) in an open neighborhood of \(y\) there is a root in a fixed small parameter disk, by the argument principle. Restrict to \(P(x)\ne0\) so the root is nonzero. All these roots lie on the local complex graph of the deformed wall by shrinking, so both \(W_\pm\) vanish there. This gives exactly the forbidden dominant projection, using the affine-line exclusion for \(a>0\) and the finite-polynomial exclusion for \(a=0\). We conclude
\[
                            H_\ell=0\quad(\ell>0),\qquad a=1.        \tag{E4}
\]

### A high character with a genuine limiting field up to and through the wall

Fix an integer \(m\ge M\) so large that \(m/R_0>\sup_j k_j\), with \(R_0\) a radius strictly housing all solids and the small collars in the centered coordinates. If \(\delta=0\), take on the \(B_j\) side the projection to the cyclic character \(m\bmod n_j\), divided by \(\eta_j^m\), of the plus total. If \(\delta>0\), use the same projection without division. Denote these functions by \(V_j\) on rotational compact subsets of the exterior of \(B\) and its open collar, for large \(j\). They are defined there using the actual fields or their marked continuations. They converge with their first derivatives on every such compact set to a total \(V\) of weight \(m\) on \(B\), with zero trace and a nonzero entire incident field.

In fact, when \(\delta=0\), (E3) and (E4) give for ordinary index \(m\) the true exterior solution with incident
\[
                     e^{ik c x_3}(ik w/2)^m/m! .
\]
The parameter polynomial in (E2) is now fixed, so this follows by linearity and uniqueness, and it holds on the collar by continuation. For the alias terms, the same Laurent estimate on \(|t|=r\) bounds ordinary positive index \(l\) by \(C(\eta_j/r)^l\) **for all** \(l\ge1\) in each of the compact-set norms. Reversing the azimuth parameter gives the identical estimate for negative indices using the conjugate coefficients of the polynomials and the other transverse coordinate of the incident vector. The sum over \(l=m+h n_j,\ h\ne0\), after division by \(\eta_j^m\), tends to zero. When \(\delta>0\), uniform smooth convergence and Riemann sums suffice, giving the ordinary weight \(m\) total at the limiting nonparallel plane. Its incident projection is nonzero by expansion at the axis in the transverse coordinates. In both cases rotation invariance of \(B\) preserves the weight. Nontriviality follows also for the total since a nonzero entire incident field cannot be outgoing everywhere.

On the \(C_j\) side use the identically normalized cyclic projection \(T_j\) of its true total, zero extended on \(C_j\). It vanishes there because of the exact symmetry. The two projected fields agree at the end. On any domain where \(V_j\) has the continued equation and \(T_j\) is in its actual fluid one may transport that agreement along paths from the end in the domain. The following arguments justify the accesses needed without assumptions on any hidden region.

### No protrusion

Consider the nonzero set of \(V\) in \(G_B\). Any component trapped entirely inside the closed housing ball of radius \(R_0\) would support \(V\) as a Dirichlet eigenfunction by truncation at small modulus as in the appendix. The component is rotationally invariant since the rotations give continuous paths in the nonzero set. Its zero extension retains weight \(m\), so in the ball of radius \(R_0\) its Dirichlet energy is at least \(m^2/R_0^2\) times its mass, impossible at \(k^2\). More precisely, what we use is just that **every nonzero point inside radius \(R_0\) can be joined in the nonzero set to a point beyond \(R_0\)**. A component not meeting that open exterior is bounded and the preceding argument applies, including if its closure touches the sphere. No connectivity property of the nonzero set farther out is necessary or assumed.

Let \(E_j\) be the unbounded joint fluid component of \(B_j,C_j\). If \(C_j\) protrudes outside \(\bar B_j\), then \(G_{B_j}\setminus\bar E_j\) has a nonempty open component \(Q_j\) and is in the housing. The true \(B_j\) total vanishes on the boundary of \(Q_j\), by its own wall and agreement on \(E_j\) up to the other wall. Restriction gives a nontrivial Dirichlet eigenfunction as in the appended proof, hence the volume of \(Q_j\) is bounded below by a fixed positive number by Faber–Krahn. Take such a subsequence.

For each fixed \(x\in G_B\) within the housing with \(V(x)\ne0\), choose a compact path as just proved from a point beyond \(R_0\) to \(x\) with \(V\) nonzero throughout. Its rotational saturation has positive distance from \(\bar B\), hence also misses all \(\bar B_j\) for large \(j\). Then \(V_j\) is nonzero all along the path by uniform convergence. Starting at the outer end, the path cannot first hit \(\bar C_j\): until then \(V_j=T_j\) by continuation from the joint free end, and \(T_j\) would be zero at contact. Thus \(x\in E_j\) eventually. Points inside \(B\) are in \(B_j\) eventually, the wall is null, and so is the analytic zero set of \(V\) in \(G_B\). Dominated convergence in the housing gives \(|Q_j|\to0\), impossible.

### No nested sequence

We are left with \(C_j\subset B_j\). The exposed-contact theorem in the appendix gives \(\bar C_j\subset B_j\) since the bodies differ: a contact would be co-oriented and accessible from the exterior of \(B_j\). We need only a single fixed patch of uniform clearance. Choose a point of \(\partial B\) with nonzero normal derivative of the limiting ordinary physical total of \(B\), now for the actual limiting plane, by zero Cauchy uniqueness. On a smaller graph patch a real quadrature has nonzero, fixed-sign derivative in one fixed transverse direction. By the joint continuations proved above the same is true in a fixed open box for the \(B_j\) totals, with their continued zero on the graph. The box may be chosen over a common smaller base with the graph strictly between its upper and lower faces. The entire box, after shrinking, is free of \(\bar C_j\) for large \(j\). Indeed from the exterior move along each segment down through that graph. The first point of \(\bar C_j\), if any, would be strictly below the graph and would give a second zero of that quadrature by continuation from the exterior, contradicting the derivative sign. It is the **unprojected** field that gives this clearance. In a smaller box the projected \(T_j\) therefore agrees with \(V_j\), by continuation from above through this box in the \(C_j\) fluid. The rotated spatial charts for \(V_j\) are available on the whole thin collar by its construction. Choose an open ball \(D_*\) with closure in the box inside \(B\). We have
\[
                         \lim_j\|T_j\|_{L^2(D_*)}=\|V\|_{L^2(D_*)}>0
\]
by analytic uniqueness across the collar.

For any fixed sufficiently small \(s>0\) take the outward parallel enlargement \(B^{s}\) of \(B\), inside radius \(R_0\). It is rotational, smooth and contains \(\bar B_j\) for large \(j\). Its exterior is connected by tubular deformation. Thus near its entire boundary the true projected \(T_j\) equals \(V_j\). On \(B^{s}\) the zero extension of \(T_j\) is in \(H^1\) with character \(m\bmod n_j\). Integration by parts in \(B^{s}\setminus\bar C_j\) and the azimuthal inequality (all indices have modulus at least \(m\) eventually) give
\[
 \left(m^2/R_0^2-k_j^2\right)\int_{B^{s}} |T_j|^2
 \ \le\ \int_{B^{s}} (|\nabla T_j|^2-k_j^2|T_j|^2)
 \ =\ \Re\int_{\partial B^{s}}\bar V_j\,\partial_\nu V_j .
\]
For fixed \(s\) the last expression tends to the corresponding flux of \(V\). It tends to zero as \(s\downarrow0\) since \(V\) is smooth up to \(\partial B\) and zero there. The positive mass on \(D_*\) contradicts this. This completes the proof for arbitrary \(C_j\) under the stated symmetry assumption.

### Appended proofs

The finite angular window proof below supplies the high-character estimate, the angular rigidity at the nonparallel limit, and the indicated exposed comparison result. Its wavevector and path appendices supply the dominant-projection argument and the continuation lemma used above.



# One-sided high cyclic symmetry and a finite angular test against arbitrary protrusions

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix \(T>0\) and \(0<\sigma\le1\). Let the two bodies be in a ball \(B_R(o)\), \(kR\le T\), and let \(\ell=o+\mathbb R e\) be any axis with \(|d\times e|\ge\sigma\). There is a number \(N(T,\sigma)<\infty\) with the following properties.

1. If **one** of two convex original solids has a rotational symmetry of order \(n>N(T,\sigma)\) about this axis, the one column distinguishes the two unless equal. The second solid has **no** symmetry requirement. Neither solid has a curvature or thickness requirement.
2. More generally, if \(C\) has that symmetry but need not be convex, and \(H\) is any convex original solid, equality and \(C\ne H\) force \(\bar C\subset H\), strictly. In particular \(H\) must then be everywhere analytic. There is no assumption on the topology, energy or limiting regularity of \(C\).

Here is the finite angular test underlying the new direction of this result. Translate and rescale the ball to the unit ball, dividing the wave by the incident translation phase. Write \(f_{jm}\) for the orthonormal spherical harmonic coefficients of the resulting FF4 with pole \(e\) (the far field transforms by the factor \(e^{ik(\theta-d)\cdot o}/R\)). Given any fixed \(C_0,A_0,L_0>0\) and any integer \(M\ge1\), there is a finite \(J\ge M\) depending on those choices, \(T,\sigma\) only, such that if a **convex** reference \(H\) satisfies
\[
 |f_{jm}|\ \le\ C_0\frac{A_0^j L_0^{|m|}}{(2j+1)!!\,|m|!}
                      \qquad(M\le |m|\le j\le J),                 \tag{R1}
\]
its true nonzero fluid set is connected. Thus no different original rival can protrude outside \(\bar H\), with no housing restriction on such rivals. If \(H\) has even one nonanalytic wall germ this gives uniqueness against all original rivals. The test uses finitely many coefficients of the reference to certify this property. Comparisons still require equality of the **complete complex** data. The index bound is existential.

The finite test also holds uniformly on any sequence of smooth original references with the compact hard convergence in the appendix in the unit ball, including a nonconvex limit with connected complement. In this case the bound may depend on the sequence. The angle separation in this result is substantive. We do not obtain an order uniform down to parallel incidence, and do not settle unrestricted uniqueness.

## Proof

### The hard limit of a column satisfying the infinite bound

We first prove the following claim. Let \(K\) be an arbitrary compact hard Dirichlet carrier with connected open complement \(G\) in three dimensions. Suppose the actual column at a nonparallel plane satisfies (R1) for every \(j\ge |m|\ge M\). Then the nonzero set of its actual variational total in \(G\) is connected. The carrier need not be regular closed. In particular one must not infer from a symmetry of the fields that all capacity-positive screens are freely removable.

We use the variational hard problem and its uniqueness and compactness in the appendix. Cutoffs of a zero-extended true total are locally Dirichlet, meaning they belong to \(H^1_0(G)\) as zero extensions. Equivalently they have \(H^1\) representatives vanishing quasi-everywhere on \(K\), for Newtonian capacity. We use this standard Dirichlet space characterization; see also Caetano, Chandler-Wilde, Claeys, Gibbs, Hewett and Moiola, *Integral equation methods for acoustic scattering by fractals*, https://arxiv.org/abs/2309.02184 . Denote the true total by \(U\).

For each of the missing finitely many azimuths the usual spherical factorial estimate in \(j\) follows just by taking a trace of the scattered solution on a fixed large sphere in the fluid. Indeed its outgoing radial coefficients are those of the far field times \(k h_j^{(1)}(k r)/(4\pi)\) times a unit phase. At fixed positive argument the outgoing spherical Hankel magnitude is asymptotic to \((2j-1)!!/(kr)^{j+1}\). A polynomial factor in \(j\) is absorbed by increasing \(A_0\). This gives the infinite array bound for all orders with possibly increased constants.

Form the family on the end obtained by rotating \(U\) in the spatial variable about \(e\), using real azimuth increments \(\tau\) and then \(t=\exp(i\tau)\in\mathbb C^*\). Use the same rotation for its conjugate. In (V1) of the appended wavevector proof the plane is then rotated inversely, so \(p(t)\) is nonconstant with simple poles at 0 and infinity and constant \(\lambda=k>0\). This is a family of **rotated germs**, not a supposition that the unknown carrier stays fixed. The amplitudes \(a_\pm(z,t)\) at complex radial infinity \(x=\omega/z\) are holomorphic on a fixed disk in \(z\) times \(\mathbb C^*\), locally also in complex angles, and satisfy there on smaller charts
\[
                 |a_\pm(z,t)|\le C\exp(C(|t|+1/|t|)).              \tag{R2}
\]
For details, rotation of each harmonic multiplies it by \(t^m\). On a bounded patch of the complex unit quadric its absolute value before rotation is at most \(C_1^{j+1}\) by the polynomial addition theorem at \(\omega,\bar\omega\) and exponential bounds for Legendre polynomials on bounded real intervals. For \(|r|\ge S>0\), the finite Hankel formula bounds \(|kr e^{-ikr}h_j^{(1)}(kr)|\) by
\[
 \sum_{a=0}^j\frac{(j+a)!}{a!(j-a)!(2kS)^a}
     \le e^{2kS}\frac{(2j-1)!!}{(kS)^j}.
\]
Indeed the term ratio going backwards is at most \(2kS/(j-a+1)\). See the explicit formulas at https://dlmf.nist.gov/10.49 . Choose \(S\) such that the geometric ratio in \(j\) after using the coefficient bound is less than one half. Summing in \(j\) and then \(m\) gives (R2) with normal convergence, including \(z=0\). Conjugating and reflecting gives the same estimate for the opposite plane and incoming kernel.

We use two consequences of the appended joint curve proof and its path lemma.

* The two families are available jointly with \(t\in\mathbb C^*\) on local complexifications of the entire actual fluid \(G\), with consistent germs. To see this, use the path lemma for the parabolic surface \(\mathbb C^*\) on both initial germs. A physical \(t_0\) outside both polar exceptions exists, since the unit circle is not polar. At this \(t_0\) the physical rotated functions continue on the correspondingly rotated connected fluid, single-valuedly. Hence the whole family does there, by the path and branch assertions. Change spatial frame back by this fixed rotation, replacing the rotation parameter by its product with the inverse fixed parameter as appropriate. On \(G\) the resulting family has original value at \(t=1\) and the initial rotation germs on the end. In particular for sufficiently small real increments around any interior point its values are the ordinary local rotations. Indeed this is true along a fixed compact path through the fluid from the end to a neighborhood of the point, since the path with small rotations stays in the fluid.
* These two holomorphic families on such charts have no common hypersurface projecting dominantly onto space. To check the use of the appendix, in (V1)–(V2) both multipliers can be taken equal to one. At the punctures \(m=1,q=0\) in the pole notation of that proof. The required polynomial bounds on logarithmic growth on each truncated parameter annulus for \(1-z^2a_+a_-\) follow directly from (R2), as does the individual exponential bound in the aligned strip argument. The product is bounded away from zero at \(t=1\) on the sufficiently small \(z\)-disk. Thus one uses the constant-frequency case of the counts, slit and power-sum argument there, followed by propagation along spatial charts. Those steps use only the end formulas, their stated estimates and joint continuation, with no Dirichlet boundary in the argument. We use the dominant-hypersurface exclusion itself, before any countable exclusion for stationarity.

Here is the passage from those facts to a hard carrier. We give the details so the absence of a regular wall causes no implicit boundary step. In a cylindrical section off the axis use real meridian coordinates \(y=(r,z')\) and angle \(\phi\). On an open product in \(G\) the two continued families are of the form
\[
               W(y,t e^{i\phi}),\qquad W^\sharp(y,t e^{i\phi}),
        \qquad W^\sharp(y,\xi)=\overline{W(\bar y,1/\bar\xi)} .
\]
They are holomorphic on a small complex meridian disk pair times \(\mathbb C^*\). The formula follows by taking a fixed angular section and using local rotations, then identity in the parameters. The set of real bases in that meridian patch with \(W(y,\cdot)\) zero somewhere on the unit circle has planar measure zero. In fact bases where \(W\) is identically zero are null, since some nearby angular evaluation gives a nontrivial real analytic function. Otherwise a positive-measure set gives common roots with \(W^\sharp\). Cover the root pairs by countably many Weierstrass charts in \(\xi\). On one chart there would be a positive-measure set in the real base with a common root. The resultant with the Weierstrass polynomial, using the remainder of the other function, vanishes identically by real analytic identity. This gives a common hypersurface projecting dominantly onto the meridian base (equivalently take the common factor over the fraction field and shrink at a generic base). Pulling back by \(\xi=t e^{i\phi}\) contradicts the dominant-hypersurface exclusion on the full spatial chart. The real base projections here are measurable by compact exhaustion.

Almost every circle over this patch therefore lies wholly in \(G\). In detail multiply the variational zero extension by a cutoff equal to one on a cylinder containing the circles over a relatively compact subpatch. Approximate by compactly supported smooth functions in \(G\) in \(H^1\). By Fubini and passage to a subsequence, for almost every base there is convergence in \(H^1\) on the angular circle, hence uniform convergence. The slice is continuous, vanishes at every point of \(K\) on the circle and agrees with the true function on its fluid arcs. If it met \(K\), start at the open section and take a first contact after traveling in angle. Until contact the analytic continuation equals the true field. At contact \(W\) has a zero on the unit circle, excluded for almost every base.

Thus on \(G_*=\bigcup_{\tau}R_\tau G\), where \(R_\tau\) rotates about the chosen axis, we have a single analytic Helmholtz solution \(U_*\). On overlapping meridian neighborhoods the entire angular extensions agree on almost all real bases there by the complete fluid circles, then identically. Axis points of \(G_*\) already have their original fluid neighborhoods. The equation holds by analytic identity, and \(G_*\) is connected since the rotated fluids share a common far end. For the compact rotational set \(K_*=\bigcap_\tau R_\tau K\) the difference \(K\setminus K_*\) has volume zero by the almost-every-circle conclusion and a countable cover. The zero extension of \(U_*\) consequently agrees almost everywhere with the original one. This is also the same local \(H^1\) element, Dirichlet on \(K_*\subset K\). So \(U_*\) is the true variational field of \(K_*\). The step used both analytic gluing and the Dirichlet condition, without discarding capacity-positive sets by their volume.

The nonzero set of \(U_*\) in \(G_*\) is connected. For if it has a bounded component \(V\), every rotated field vanishes quasi-everywhere on \(\partial V\cap G_*\). Indeed off the axis at any base with a nonidentically zero angular function, a small meridian disk has a null set of bases admitting any angular zero. Equivalently no smooth two-dimensional zero patch can be transverse to the angular vector field, by projection to the base. On a regular two-dimensional zero stratum the angular vector field is tangent, so each orbit there has a zero interval and hence is entirely zero by angular analyticity. The same holds on the closure of these strata. A component can have zero punctures on its boundary, so we keep the capacity qualification. The remaining locally at most one-dimensional strata have zero Newtonian capacity by countable smooth stratification and the logarithmic cutoff on compact arcs, as in the appendix. Thus the asserted vanishing on the relative frontier is understood **quasi-everywhere**, sufficient for the following step.

Each rotated field is locally Dirichlet on \(K_*\) by rotational invariance. Restricting it to \(V\) therefore gives a member of \(H^1_0(V)\): take a cutoff equal to one near \(\bar V\), use the zero quasi-everywhere on \(\partial V\) to approximate off \(\partial V\), and restrict the approximants to \(V\). These are Dirichlet eigenfunctions at \(k^2\), independent for arbitrarily many distinct incident directions by continuation in the connected \(G_*\) and independence of their planes modulo decay, for instance by mean squares on a generic ray. This contradicts the compact Dirichlet resolvent on a bounded open set. The real free end is nonzero and connected outside a ball. This proves the connectivity assertion there, on writing \(\mathcal N_*=\{U_*\ne0\}\subset G_*\).

To return to \(G\), on \(\mathcal N_*\) the common zero extension was zero quasi-everywhere on \(K\), and \(U_*\) is nonvanishing there. Thus \(\mathcal N_*\cap K\) is polar. Deleting it leaves a connected set. For example on any relatively compact ball in \(\mathcal N_*\), a compact subset of zero Newtonian capacity has projections of zero planar area by the \(H^1\) trace along lines and small-norm test functions, or zero Hausdorff measure in dimension two by the capacity dimension estimate. In particular its radial projection onto directions about any point outside it also has area zero (use a smooth polar coordinate chart separated from the vertex and the same one-dimensional trace estimate). Two points can be joined by two segments through a common intermediate point avoiding it. A chain of such balls gives connectedness. This is exactly the nonzero set in \(G\), proving the claim.

### Compactness gives a finite window

Suppose no \(J\) works. In unit coordinates rotate frames to a common axis and take examples with \(J\to\infty\) and bounded nonzero components. For the convex sequence extract a Hausdorff limit \(K\). As proved in the appendix this gives hard convergence with connected complement even in dimensions zero, one or two. For the sequence variant one can pass to indices tending to infinity, or to a fixed member if the indices stay bounded. Frequencies tending to zero are impossible by the end estimates and positive first Dirichlet eigenvalue in a common ball as in the appendix. Thus after extraction \(k\to k_*>0\) and \(d\to d_*\) with \(|d_*\times e|\ge\sigma\). In the sequence variant if frames vary, first take a convergent rotation subsequence. Hard convergence is preserved by these motions: containment in shrinking neighborhoods persists, and composing compactly cut off weakly convergent functions with the inverse motions preserves weak convergence in the correspondingly transformed coordinates by strong convergence of smooth tests.

The compactness proof in the appendix gives convergence to the actual variational total of \(K\), locally uniformly in \(G\), and convergence of each far-field coefficient by the end representation. Thus this limit satisfies the infinite bound in the claim. Its nonzero set is connected. However the bounded nonzero components of the approximants, after restricting the corresponding totals to those components and normalizing separately in \(L^2\), give a nonzero \(L^2\) limit with mass in \(G\) by the Dirichlet space argument in the appendix. A relatively compact small ball about a point of the limiting nonzero set must meet these components along a subsequence, since the analytic zero set of the limit is null. On that ball and a compact path in the nonzero set from its center to a point beyond the common end bound, the true approximants are everywhere nonzero eventually. This joins the component to infinity, a contradiction. This proves (R1) as a finite criterion, with its consequences for protrusions by the appended original exposed-wall reduction.

### Uniform high characters of a single symmetric obstacle

We provide details of the uniform input for (R1). In the unit coordinates consider any smooth original \(C\) in the unit ball, invariant under rotation of order \(n\), with frequencies in \([\kappa,T]\), \(\kappa>0\). For every \(M\le |m|<n/2\) with \(M\) large just in terms of this band, project the total to the cyclic character of azimuth \(m\bmod n\). Denote incident and scattered parts by \(P_m,S_m\), allowing all the aliases. The incident plane projection and its first derivatives on the ball of radius 2 have a bound \(C L^{|m|}/|m|!\). Indeed the Taylor polynomial through degree \(|m|-1\) contains no such character, and its differentiated remainder and the undifferentiated one have this bound after enlargement of \(L\). Projection averages rotations and does not increase the real supremum norms in question.

Use the outgoing Dirichlet-to-Neumann operator \(\Lambda\) on the sphere of radius 2 and the form on that ball
\[
 a(u,v)=\int(\nabla u\cdot\nabla\bar v-k^2u\bar v)
                  -\langle\Lambda u,v\rangle_{\partial B_2}.
\]
On these characters \(\Re a(u,u)\ge c\|u\|_{H^1}^2\) uniformly: the angular energy is at least \(m^2/4\) times the mass, and for all large \(j\) the real part of \(k(h_j^{(1)})'(2k)/h_j^{(1)}(2k)\) is negative. The form is uniformly bounded on all \(H^1\) by the trace theorem. For the radial estimates one can factor the last term of the finite Hankel polynomial as above. At argument \(x\) its term \(l\) steps back divided by the last term tends to \((-ix)^l/l!\), uniformly on compact disks for each fixed \(l\), by the same ratio calculation including the phase. The ratios are bounded in modulus by \((2|x|)^l/l!\). The remaining sum thus tends to \(e^{-ix}\) locally uniformly with its derivative. Including the outgoing exponential gives \(h_j^{(1)}(x)=-i(2j-1)!!x^{-j-1}(1+o(1))\) with locally uniform differentiated normalized error. Thus the logarithmic derivative is \(-(j+1)/x+o(1)\) on the fixed positive compact interval. The finitely many smaller orders have no positive real zero by the Bessel Wronskian, proving the trace operator bound too.

Extend \(S_m\) into \(C\) by \(-P_m\). Its weak equation is \(a(S_m,v)=0\) for all trials vanishing in the material, since it solves the scattered Helmholtz problem in the actual fluid. In particular take \(v=S_m+P_m\). Coercivity and the form bound give
\[
                       \|S_m\|_{H^1(B_2)}\le C L^{|m|}/|m|! .
\]
No bound on any other character is used. Taking the trace coefficient of azimuth \(m\) at radius 2 and dividing by the Hankel multiplier as in the first part proves the bound in (R1) with fixed constants throughout this character range, all \(j\ge |m|\). This reasoning is uniform in shape, even if the lower characters have very large energies.

### Finishing the comparison

If \(C\) protrudes outside \(\bar H\), the actual convex reference \(H\) has a bounded nonzero component, by the smooth-wall argument appended below. There is a positive lower bound \(\kappa(T)\) for any such normalized frequency by the low-frequency compactness argument for the convex class, with the assertion vacuous if there are no such cases. Use the constants and \(M\) from the high-character proof on this band to obtain the finite \(J\) for \(H\). If \(n>2J\), the matched column satisfies the test because it is also the column of \(C\). This contradicts the bounded nonzero component. The original exposed-wall result gives strict interior inclusion and analyticity of \(H\) if there is a distinct match. When \(C\) is also convex, the uniform convex incidence theorem appended below, applied to \(C\) with degree two and the circular orbit of the incident direction, rules out \(H\) protruding outside \(\bar C\) once \(n\) exceeds its order bound. These bounds together prove both assertions.

### Appended proofs

The hard compactness, convex incidence, true wall reduction and complex wavevector facts follow. The angular continuation and extension to the union of rotated fluids above adapt the earlier rotational factorial and compact hard-realizer arguments to a column that need not have a known smooth rotational realizer. The required dominating-hypersurface exclusion uses the fixed-frequency part of the joint curve argument appended here.



# A dimensionless incidence bound for all convex references, including dimension loss

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

For each \(T>0\) and integer \(D\ge1\) there exists \(N(T,D)<\infty\) such that the following holds:

* Take **any** smooth convex original reference \(H\) in a ball of radius \(R>0\). The center is immaterial. Consider the real wavevectors \(p=kd,\ 0<kR\le T\) at which some different smooth original competitor with material outside \(\bar H\) has the same one complete complex column. There is **no condition on the competitors** beyond the original ones and the specified protrusion. In any set cut out by three nonzero polynomial equations of degrees at most \(D\), one in each pair of the three wavevector coordinates as in (Y2) below, there are at most \(N(T,D)\) such wavevectors. This also bounds the number with a bounded component of the nonzero set of the true reference field. The bound is on experiments, not the number of rivals at an experiment.
* Thus in this entire size range, if \(H\) has rotational symmetry of order \(n>N(T,2)\) and \(d\) is not parallel to that axis then every different original competitor must lie with its closure strictly inside \(H\), and \(H\) must be everywhere real analytic. In particular **any nonanalytic wall germ of \(H\)** gives uniqueness against all original competitors for each such prescribed incidence. Without this regularity alternative, two convex bodies each having an order above the indicated bound and nonparallel incidence to its own axis, with \(kR\le T\) for each, are distinguished unless equal, even if the axes and orders differ.

The thresholds are existence results. There is no lower bound on thickness or on the nonzero angle of incidence. This is not the unrestricted conjecture.

We prove a more general hard convergence assertion. Let \(\bar H_j\) stay in a fixed ball and eventually in every open neighborhood of a compact \(K\) with **connected complement** \(G\). Impose the following weak limit property: whenever zero extensions \(v_j\) of local Dirichlet functions for \(H_j\) converge weakly in \(H^1_{\rm loc}(\mathbb R^3)\) along a subsequence, the limit is locally Dirichlet for \(K\). Here locally Dirichlet means every smooth compact cutoff of the function lies, as a zero extension, in \(H^1_0\) of the complement. Together with the neighborhood hypothesis this is hard Dirichlet space convergence, since compactly supported smooth tests away from \(K\) are eventually admissible. Then for every \(k_+<\infty\), \(D\ge1\), the above number of exceptional \(p\) with \(0<k\le k_+\) is bounded uniformly along the sequence for arbitrary choices of equations (Y2). No convergence in volume or smooth charts is required. This applies to the original smooth competitors and to bounded nonzero regions, with only the **reference sequence** subjected to the convergence condition.

## Proof

We use the included proof for rough changes near a smooth reference. Three details need verification at a hard limit: meromorphic parameter dependence and growth, the real path argument, and finding a common point of the disappearing or moving rooms. We give them explicitly.

### Free-end analysis with a compact Dirichlet set

Use the variational Dirichlet Laplacian in the open connected \(G=\mathbb R^3\setminus K\), \(K\) compact. The space of sources below is \(L^2(G\cap B)\) for a sufficiently large fixed ball enclosing all cutoffs, extended by zero when appropriate. The static Poisson operator \(R_K(0)\) exists in the completion of \(C_c^\infty(G)\) in the whole-space gradient norm, by Sobolev and the Riesz theorem. The resulting solution is locally Dirichlet and has bounded local \(H^1\) operator norm by the same inequality. It decays on the end by its harmonic expansion and \(L^6\) bound, or by the mean-value estimate there followed by inversion. Homogeneous uniqueness holds for decaying static solutions by the cutoff energy identity, using the ordinary \(O(1/r)\) harmonic decay at infinity. For real nonzero frequencies outgoing or incoming homogeneous uniqueness follows by compact cutoff Green identities in the form space, vanishing flux at infinity, Rellich and connectedness. Explicitly test with a real compact radial cutoff times the solution. The imaginary part gives zero integrated radial current on spheres beyond the housing by varying the cutoff, which kills the radiating far field. No integration over the compact wall is involved.

For the meromorphic family repeat (6) in the frequency appendix with \(R_K(0)\) in place of the smooth static operator. In detail
\[
 Ff=-\Delta((1-\chi_1)R_K(0)f),\qquad
 {\cal P}(\lambda)=\chi R_K(0)+(1-\chi)R_0(\lambda)F
\]
for the same nested fixed cutoffs. The commutator for \(F\) lies on a free annulus, so \(F\) takes values in compactly supported \(L^2\) on the ball. As before \(R_0(0)F=(1-\chi_1)R_K(0)\), by harmonic uniqueness on all space. The formulas give
\[
 (-\Delta-\lambda^2){\cal P}=I+K_1(\lambda),\qquad
 K_1=-\lambda^2\chi R_K(0)+[-\Delta,1-\chi](R_0(\lambda)-R_0(0))F
\]
in \(G\), with locally Dirichlet output of \({\cal P}\). In computing the error one uses \((1-\chi)Ff=(1-\chi)f\) and \([\Delta,\chi]\) supported where \(\chi_1=0\). The operator \(K_1\) is compact and entire, zero at zero. In particular the static term extended by zero is bounded in full local \(H^1\) with compact support. Compactness follows by Rellich on a box. No boundary \(H^2\) regularity of this term is necessary. The free term uses only free local \(H^2\) before taking its commutator.

The Fredholm inverse produces the meromorphic outgoing resolvent. Negative Laurent coefficients at nonzero real frequencies or in the upper half-plane are removable: any leading negative coefficient solves the homogeneous problem, with the end condition by the free representation. In the upper half-plane use also decay and nonnegativity of the Dirichlet operator. At zero the parametrix is invertible. A scattered solution for a plane is obtained by the incident cutoff formula in the frequency proof, imposing the local Dirichlet space condition on the total. Its compact free source at infinity and joint holomorphic dependence in interior spatial charts follow from that representation. The spectral upper half-plane estimate is unchanged.

The finite-dimensional determinant bounds (5) there also hold. Indeed only the cutoff static term used a boundary estimate, and the projection there requires only the local \(H^1\) bound just established, now with the extension to a fixed box already given by zero extension. The free term, polynomial approximation of the kernel difference, rank estimate, and determinant lower bound at a fixed invertible parameter are unchanged. These checks give precisely the inputs (V1)–(V7) for the absence of moving simultaneous hypersurfaces on every complex algebraic parameter curve germ through a real physical parameter, using the determinant anchor described in the rough perturbation proof. For constant real frequency only the fixed operator bound is used. All the spatial charts in this use are inside \(G\). There is no continuation requirement at points of \(K\).

### No universal barrier for a continuum

For a compact connected nontrivial family of nearby complex parameters containing a physical \(p_*\), the complement in \(G\) of the common zero set is connected as in (W2). We justify the variational step at a rough boundary. On a hypothetical bounded component \(V\) each field vanishes at every relative boundary point in \(G\). Let \(u\) be the zero extension of that field after a smooth cutoff equal to one on a neighborhood of \(\bar V\). Thus \(u\in H^1_0(G)\) in the zero-extension convention. Truncate it in magnitude to be bounded from above and cut it off to zero at magnitude \(\le\rho\). Denote the result by \(w\); standard radial Lipschitz truncations in the complex plane can be used. It is locally continuous in \(G\), and \(w{\bf1}_V\) is locally \(H^1\) there, with gradient \({\bf1}_V\nabla w\), since \(w\) vanishes in a neighborhood of each relative boundary point.

Choose \(u_l\in C_c^\infty(G)\) tending to \(u\) in \(H^1\) and almost everywhere after taking a subsequence. Put \(a_l=\chi_\rho(|u_l|)\) with a smooth cutoff zero near zero and one on \([\rho,\infty)\). Then \(a_l\to a=\chi_\rho(|u|)\) in \(H^1\), by bounded smooth derivative of the composition, gradient convergence and dominated convergence. The products \(a_l w{\bf1}_V\) are \(H^1\) with compact support inside \(V\), since the cutoff support is compact in \(G\) and \(w\) vanishes locally at the relative frontier. They converge in \(H^1(V)\) to \(w|_V\), by boundedness of \(w\), almost everywhere convergence of the bounded \(a_l\), and \(a w=w\). Removing both truncations proves membership in \(H^1_0(V)\). Consequently all the fields there are nonzero Dirichlet modes. The discrete spectrum and plane independence argument of (W2) gives the contradiction, proving the desired connectivity.

### Compactness of actual fields and normalized room functions

For parameters approaching a fixed real \(p_*\ne0\), the normalization and commutator proof of joint holomorphic convergence in the included rough-neighborhood argument applies. Every compact subset of \(G\) stays fluid eventually. In the compactness argument the weak limit property gives the Dirichlet condition on \(K\) directly, and the end representation gives the radiation condition. The just-proved real uniqueness and local meromorphic regularity give convergence to the true hard reference family on smaller complex parameter neighborhoods and on complexifications of compact real fluid sets. In particular the common \(O(1/r)\) real scattered bound holds on a real neighborhood on the tail.

The real end bound holds also when \(k_j\to0\), uniformly for that sequence of directions. If the local norms on a ball covering the commutator support with clearance were unbounded, the incident plane divided by these norms would tend to zero locally, the normalized zero extensions would be locally \(H^1\) bounded by the cutoff tests, and the limiting homogeneous solution would satisfy the decaying static free kernel formula at infinity. The same uniqueness gives a contradiction to unit local norm by compactness. Bounded local norms imply the claimed end bound by that formula, since the compact source is uniformly bounded and the real kernel has modulus \(1/(4\pi|x-y|)\). In particular there cannot be bounded nonzero components at any sequence of frequencies tending to zero: all such components would lie in a fixed ball, impossible by its positive first Dirichlet eigenvalue. Each individual smooth body has this same low-frequency exclusion by the argument for a constant sequence.

Suppose now that the counts for (Y2) are unbounded. We can take a subsequence of varying indices tending to infinity because each fixed smooth body has a finite uniform count by the included rough theorem and the low-frequency argument. As in that theorem take growing finite sets of distinct exceptional real parameters for each index, all tending uniformly to some \(p_*\ne0\) by extraction and the preceding exclusion. We count bounded nonzero components in the sense of counting each parameter possessing one only once. All such components at these selected experiments are in a common ball.

Here using volume convergence of the materials would be unwarranted. Instead take any sequence of one of these selected parameters and a bounded nonzero component \(V_j\) there, and form
\[
          Z_j=\frac{{\bf1}_{V_j}U_{H_j}(p_j)}
                              {\|U_{H_j}(p_j)\|_{L^2(V_j)}} .
\]
These are global \(H^1\) fields with norm one in \(L^2\), gradient norm \(k_j\), and bounded common support. They belong to the changing Dirichlet spaces by the cutoff proof for each actual smooth body. A subsequential strong \(L^2\) limit has norm one and belongs locally to the Dirichlet space of \(K\) by the weak limit property. It therefore has nonzero \(L^2\) mass in the open \(G\).

Use a countable collection of balls with closures in \(G\cap\{U_K(p_*)\ne0\}\) covering this last open set. There is a finite initial segment such that every selected bounded component on all sufficiently large indices meets one of those balls. Otherwise choose a sequence missing successively longer initial segments; the preceding strong limit must vanish on all those balls and hence almost everywhere in \(G\), since the analytic nontrivial limiting field has a null zero set there. On each of the finitely many balls all changing true fields are everywhere nonzero for large \(j\) by joint convergence. Thus they give a fixed finite list of centers, one of which must lie in a bounded nonzero component for unboundedly many parameters per index on a subsequence. This is exactly the common point \(x_1\) needed below (Y2).

The remainder of that proof now applies without change. In particular each limiting complex algebraic curve germ gets its **own** path from this point to a common remote point by the continuum argument above. Spatial resultant tests are made on compact subsets of the open \(G\). The isolated-zero bound then contradicts unbounded counts. The transfer to protruding rivals uses only the actual smooth obstacles, as do the contact and nonanalytic assertions.

### The uniform convex class

By translations, scaling and the bijection \(p\mapsto Rp\) it suffices to prove the uniform count in the closed unit ball up to frequency \(T\). The transformed problem has the same incident convention after division by a unit translation phase, and the nonzero-component property is unchanged. Equations in pairs of coordinates preserve their degree bounds under the scalar change.

If uniformity failed, a sequence of convex compact closures with unbounded counts has a Hausdorff convergent subsequence with nonempty compact convex limit \(K\). Its complement is connected. We verify the weak limit property in all dimensions. In dimension three, interior compact subsets are eventually covered by convexity and convergence of supports. Hence the weak limit is zero in the interior, and the usual Lipschitz zero-trace characterization on a convex body gives the property. In dimensions zero and one the limit is a point or segment, of zero Newtonian capacity. For example one may cut off around the segment using logarithmic transition between tubular distances \(\delta^2\) and \(\delta\); the \(L^2\) mass vanishes and the squared-gradient integral is \(O(1/|\log\delta|)\). By approximation first on smooth functions this does not change the local Dirichlet space.

In dimension two take the supporting plane as height zero. On each compact disk inside the relative interior, vertical lines meet the changing convex materials within heights \([-\epsilon_j,\epsilon_j]\), \(\epsilon_j\to0\), for large \(j\), since the projected convex sets cover the disk in their interiors. There are points of the open material on each such line by projection of its interior. One-dimensional Sobolev continuity and Cauchy–Schwarz therefore bound the squared \(L^2\) trace of a zero extension on that disk by \(2\epsilon_j\) times the squared local \(L^2\) norm of the vertical derivative. The limiting trace vanishes by trace continuity. This gives the local Dirichlet condition off the rim by the planar zero-trace characterization on each side. The rim is a compact rectifiable closed convex plane curve, hence again removable for the space. In detail its \(r\)-neighborhood has volume \(O(r^2)\) by covering with \(O(1/r)\) balls along arclength. On dyadic shells the same logarithmic cutoff has total squared-gradient integral \(O(1/|\log\delta|)\). First truncate a compactly supported \(H^1\) function in magnitude to be bounded, then use this cutoff, which converges to one off the rim, to approximate by functions vanishing near the rim while keeping zero trace on the planar interior. Such functions are in the Dirichlet space by a partition of unity and the two half-space zero traces. Removing the truncation proves the property.

This contradicts unbounded counts by the general convergence result. The cyclic symmetry implication uses the argument after (Y2) on the actual \(H\). For two bodies each satisfying its own order and angle test, neither can protrude outside the other. Regular openness then gives equality. No common axis or common symmetry group is needed.

### Included dependencies

The first appended proof gives the local intersection method, and includes the complex wavevector proof and the original wall reduction. The hard limit above is used only as a variational comparison family. All counting assertions concern the actual smooth references.



# Uniform finite intersection under rough changes of the reference and degeneration of algebraic curves

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any smooth original reference \(A\), any band \(0<k_-\le k_+<\infty\) and integer \(D\ge1\). Use the real wavevector \(p=kd\), so the incident plane is \(e^{ip\cdot x}\). There exist \(\epsilon>0,\ N<\infty\), depending only on these fixed choices, with the following property. Take **any** smooth original reference \(H\) satisfying
\[
        \sup_{x\in\bar H}\operatorname{dist}(x,\bar A)<\epsilon,\qquad
                              |A\setminus H|<\epsilon.               \tag{Y1}
\]
Take three nonzero, possibly complex, polynomials \(P_{12},P_{13},P_{23}\) of degree at most \(D\), one for each pair of coordinates of \(p\). Then there are at most \(N\) distinct real \(p\) in the band satisfying
\[
    P_{12}(p_1,p_2)=P_{13}(p_1,p_3)=P_{23}(p_2,p_3)=0                 \tag{Y2}
\]
for which \(\{U_H(p)\ne0\}\) in \(G_H\) has a bounded component. In particular the same bound applies to parameters with **any** competitor protruding outside \(\bar H\), and if \(H\) has even one nonanalytic wall germ it applies to the parameters admitting **any different original competitor at all**. The coefficients, degrees within the bound, locations and degeneracies of the curves are free. For example a rationally parametrized spatial curve of bounded rational degrees has polynomial relations of bounded degrees for the pairs by elimination. There are no derivative, topology or thickness bounds on the perturbations in (Y1). There is no uniformity assertion over arbitrary original \(A\).

In particular, fixing just \(A\) and the band, take the neighborhood and bound with \(D=2\). If \(H\) has rotational symmetry of finite order \(n>N\) about any affine axis, every nonparallel plane in this band distinguishes \(H\) from all original competitors except possibly those strictly interior to it, and from **all** if its wall is not everywhere analytic. This is uniform all the way to arbitrarily small nonzero angles with the axis. The competitors have no symmetry condition. The order threshold and neighborhood can also be taken uniform for \(A\) in a compact family in the metric of Hausdorff distance of closed materials plus volume of their symmetric difference. A different statement for a single fixed reference, with a compact exceptional set containing no semialgebraic arc of any degree, is included in the appendix. O-minimal uniformity for a fixed shape alone does not furnish the rough-neighborhood assertion.

This does not eliminate isolated exceptions at prescribed parameters, the axial direction, or arbitrary smaller rivals of analytic reference bodies.

## Proof

### Local holomorphic convergence for arbitrarily rough perturbations

Suppose (Y1) holds along a sequence \(H_j\) with \(\epsilon\to0\) and take any fixed physical \(p_*\) in the band. In a sufficiently small complex ball around \(p_*\) use \(\lambda=(p\cdot p)^{1/2}\) near the positive real value. Denote by \(U_j^\pm\) the total field families for \((\pm p,\pm\lambda)\) and by \(U_*^\pm\) those of \(A\). The signs are conjugate at real experiments. For all sufficiently large \(j\) the families are holomorphic in one such ball independent of \(j\), with zero extensions uniformly locally \(H^1\) in real space. On compact subsets of \(G_A\) there is joint holomorphic convergence in smaller neighborhoods of \((x,p_*)\) to the corresponding families of \(A\).

We prove these assertions without estimates on the varying boundary charts. There is one housing ball for the materials. For each individual smooth body both signs are meromorphic near \(p_*\) by the fixed-obstacle construction below. In the free end any scattered wave satisfies the compact-commutator formula
\[
  \chi s =G_{\pm\lambda}*[-\Delta,\chi]s,\qquad
        G_\mu(x)=e^{i\mu |x|}/(4\pi |x|),
\]
where \(\chi\) is zero on a neighborhood of the housing ball and one farther out. This follows by real-frequency outgoing uniqueness and then meromorphic identity. Negative frequency is understood with its indicated kernel. At an actual pole the leading nonzero polar coefficient satisfies the same relation for the homogeneous total with no incident term. Indeed the frequency pole appears only as a scalar frequency denominator locally, and one may restrict to a complex line approaching it and take the leading coefficient. A nonremovable pole supplies such a nonzero homogeneous solution by the meromorphic solution operator at that frequency, or by taking such a restriction at a generic point of the polar set. Since \(p_*\ne0\), frequency itself can be used as one of the local coordinates.

Take a larger ball \(B_R\) so the commutator annulus is strictly inside, with a further free annulus before the outer sphere. If uniform regularity or local bounds fail in every common neighborhood on the tails, we can take \(p_j\to p_*\) and one sign with either such homogeneous pole solutions or actual total fields unbounded in \(L^2(B_R)\) after zero extension. For the local boundedness assertion it suffices to prove this bound, since interior estimates below and the exterior commutator give the rest. Divide each chosen solution by its \(L^2(B_R)\) norm, nonzero by continuation. The incident term in these normalized solutions tends to zero, including the case when already absent.

The normalized zero extensions have bounded \(H^1\) on strictly smaller balls by testing the equation with a compact cutoff squared times the solution and using the zero Dirichlet condition. This costs only the frequency bound, the cutoff gradient and the local \(L^2\) bound. The commutator formula then gives bounds in every fixed smooth norm near and beyond the outer sphere on compact sets, because its support is separated and its input is bounded in \(L^2\). Subsequence limits are weakly \(H^1_{\rm loc}\), strongly \(L^2_{\rm loc}\), and solve the limiting equation on \(G_A\) since all compact fluid sets eventually avoid the changing material. They are zero almost everywhere in \(A\) by \(|A\setminus H_j|\to0\) and strong convergence (or Hölder with the local \(L^6\) bound). The limiting trace on \(\partial A\) is therefore zero by smoothness of this fixed boundary. The end formula passes to the limit and gives the outgoing or incoming radiation condition at the real frequency. Uniqueness gives zero, contradicting unit norm on \(B_R\).

This proves uniform bounds and removes poles in one neighborhood for the tail. At any parameter in a sufficiently small closed subball, subsequential compactness by the same estimates gives convergence to the reference field by uniqueness there with the indicated end condition. For clarity, homogeneous uniqueness for \(A\) holds in a small complex disk about either real frequency by the invertible boundary formulation or by the identical normalization argument with constant material and approaching real frequency. Thus each sign converges on the physical real parameter ball in the fluid, which alone suffices by normal families. On compact subsets of \(G_A\), joint local holomorphic extensions in space have uniform bounds on smaller complex balls by interior analyticity: lift each solution by multiplication by \(e^{\pm\lambda s}\) to a harmonic function in four real variables, then use the local harmonic power series bounds from the Poisson formula. Coefficients are holomorphic in the parameter by the same local formula. Montel and identity on the real variables prove the asserted joint convergence. The commutator representation gives in addition a common \(O(1/r)\) real-frequency end bound on the scattered fields on a real parameter neighborhood.

### Concentration of many distinct wavevectors

If the asserted uniform bound fails, we can take such perturbations with the number of exceptions for some triple (Y2) tending to infinity. Use finite subsets with cardinality tending to infinity. Passing to subsets still of unbounded cardinality and a subsequence we may assume **all** the selected \(p\) converge uniformly to one \(p_*\) in the band. This follows by successively covering the compact band by finitely many closed pieces of decreasing diameter and retaining a nested piece with unbounded counts. Now use the preceding uniform estimates at this \(p_*\). Every selected parameter has a bounded nonzero component in one fixed ball, with volume at least \(v>0\) by the Sobolev argument in the appendix. There is a fixed real point \(x_1\in G_A\) with \(U_*^+(p_*,x_1)\ne0\) such that, after further selections of unbounded cardinality, a bounded component contains \(x_1\) at every selected parameter.

Indeed choose a compact subset of the limiting fluid in the ball on which \(|U_*^+(p_*)|\) is bounded below and which leaves limiting fluid volume less than \(v/4\) uncovered there. This is possible by the measure-zero zero set. The volume in the old material available for a changing fluid component tends to zero by (Y1). Thus every such component meets this fixed compact set, which is covered by finitely many small balls in \(G_A\) where the limiting field is nonzero on their closures. Each is entirely nonzero in the actual fluid for large \(j\), uniformly in the selected real parameters. Pigeonhole on their centers proves the assertion. Fix \(x_0\) sufficiently far outside that same housing with all the end fields nonzero in the exterior there. At every selected parameter no nonzero path joins \(x_1\) to \(x_0\) in the true \(G_{H_j}\).

Normalize each of the three polynomials by a coefficient norm and pass to convergent subsequences. Their limits \(P^*_{ab}\) are nonzero, and their common complex zero set \(V\) in the three parameter coordinates contains \(p_*\) and has dimension at most one. Indeed a smooth patch of dimension two or higher would have some two coordinate projections of joint rank two at an ordinary point, impossible by the corresponding polynomial. There are finitely many irreducible analytic curve germs \(C\) of \(V\) at \(p_*\), possibly none.

### Separate tests for different complex limit branches

For each germ \(C\) there is a possibly different path in \(G_A\) from \(x_1\) to \(x_0\) on which no point is a universal zero of \(U_*^+\) as the parameter ranges over the germ. Indeed take a short nontrivial compact connected piece of its normalization image containing \(p_*\) and apply (W2) of the appendix. We may cover the path by a connected chain of small overlapping spatial balls, with closures in this fluid and avoiding the corresponding universal zeros.

We explain why the no-moving-common-hypersurface result of the appended algebraic-parameter proof applies on \(C\) even if \(C\) has no real arc. It is a branch of an affine algebraic curve. Take the compact normalization of the component carrying it, adjoining \(\lambda\) on the component carrying the indicated square-root germ, with the finite poles deleted. Both holomorphic families use the two signs, regardless of reality of nearby points of \(C\). The argument (V1)–(V7) and the projection argument require only that there is **one physical point** with regular multipliers to anchor (V2), and a regular determinant comparison point \(t_0\). For a nonconstant frequency one can choose \(t_0\) anywhere sufficiently close to the point over \(p_*\) avoiding the indicated discrete failures of invertibility of \(I+K(\pm\lambda)\); it need not be physical. The lower bound for \(1-z^2 a_+a_-\) there for small \(z\) uses only fixed finite amplitudes, and the frequency determinant estimate uses the fixed invertible operators. Constant frequency is the real nonzero frequency at \(p_*\). The real observation patch avoiding all leading cancellations still exists for the complex leading vectors. Thus the same slit proof excludes moving common hypersurfaces. The real-arc comparison of other bodies in that appendix is not needed for this application. In particular a local common factor in space and the normalization parameter must give a stationary hypersurface of universal zeros, since both spatial functions are nontrivial at \(p_*\).

Take any point of the chosen path. If one limiting field at \(p_*\) is nonzero there, a neighborhood stays nonzero for real selected parameters. Otherwise the two spatial fields \(U_*^\pm\) restricted to this parameter branch have no common hypersurface germ there, by the choice of the path. Choose a real spatial axis of finite order for both at \(p_*\), and prepare in that variable in a small spatial cylinder, now with the **full three** complex parameter coordinates near \(p_*\). The two Weierstrass polynomials of the varying fields exist on smaller common cylinders with the same degrees for large \(j\), and their coefficients converge locally uniformly. Indeed isolate the central zeros on a disk with nonvanishing boundary and use contour integrals of the logarithmic derivatives for power sums, then Newton identities, using the joint convergence. Shrink all spatial path balls so their closures fit the corresponding cylinders, retaining a finite cover with connected union.

For the limiting pair take the resultant of these two polynomials. On the normalization parameter of \(C\) this resultant is not identically zero as a germ in the two transverse spatial variables and the parameter. Otherwise there would be a common hypersurface by Weierstrass division and factorization. More explicitly the two monic polynomials would have a common monic factor over the fraction field of the local analytic base ring, which by factoriality and Gauss's lemma yields a factor in that ring; at the central base point the polynomials are powers of the distinguished variable, so the factor is a nonunit in the full germ. Choose a spatial Taylor coefficient of the resultant nonidentically zero along \(C\). This gives a holomorphic germ \(g_{C,l}(p)\) on the **full** parameter neighborhood, with converging counterparts \(g_{C,l,j}\) from the varying fields. The index \(l\) labels the finitely many path balls that require this test.

A real smooth simultaneous-zero surface in such a ball at a selected parameter forces \(g_{C,l,j}(p)=0\). Its projection to the transverse variables has finite fibers by preparation and rank two somewhere, hence the resultant vanishes on a real open set and identically in the transverse variables. At each selected parameter at least one path ball must contain such a surface. Otherwise the real zero set in the union of those balls has dimension at most one by analytic stratification, and the two-segment path argument of (W1)–(W2) gives a nonzero path in \(G_{H_j}\). That is impossible. It follows that
\[
                   g_{C,j}=\prod_l g_{C,l,j}
\]
vanishes at **every selected parameter**, whereas its limit \(g_C\) is not identically zero along \(C\). Empty product means one. This argument works separately for every germ, with no need to find one path avoiding the union of the stationary sets.

### Uniformity near an isolated analytic zero

The three limiting polynomial equations together with all the \(g_C\)'s have isolated common zero \(p_*\), since none of the finitely many positive-dimensional germs survives. Every equation is the local uniform limit of one satisfied by all selected parameters. If there is a nonzero limiting value there, convergence already gives a contradiction. We recall why in the isolated case the number of distinct such nearby points is bounded, even if the varying analytic equations do not depend analytically on the index.

Translate the center to zero and denote the finite limiting list by \(f_1,\ldots,f_b\). Their ideal of holomorphic germs has finite colength, by the local analytic zero theorem. Here is one direct proof. In one variable it follows by order. In higher dimension prepare a nontrivial generator in a final linear coordinate of order \(s\). Modulo its Weierstrass polynomial the ring is free of rank \(s\) over the analytic base ring by division. Reduce the other generators times powers \(0,\ldots,s-1\) of the distinguished coordinate in this basis. Their column matrix generates the remaining ideal as a base module. Its maximal minors vanish simultaneously only at the base origin locally: at other base points all roots of the prepared polynomial stay in the small chart and none is a simultaneous zero, so the specialized generators span the whole quotient by univariate coprimality. The minors annihilate the quotient by the adjugate formula. Apply induction in the base and finite generation to get finite colength. In particular for some \(m\) all monomials of total degree \(m\) belong to the ideal, since in the finite-dimensional local quotient every coordinate acts nilpotently (subtracting a nonzero constant gives a unit).

Write these finitely many monomials as combinations of the \(f_i\) with convergent coefficients. On a common small closed polydisk use the Banach algebra norm \(\sum_\alpha |c_\alpha|r^{|\alpha|}\) for Taylor coefficients at the center. All coefficients just used have finite norm after shrinking. The bounded linear map
\[
               (P,h_1,\ldots,h_b)\longmapsto P+\sum f_i h_i
\]
from the low-degree polynomials of degree less than \(m\) and copies of the algebra onto the algebra has a bounded linear right inverse. Keep the low-degree part of each series, and group all higher monomials by one chosen degree-\(m\) monomial divisor, substituting the fixed representations. Dividing the grouped terms costs at most \(r^{-m}\) in norm. The varying functions converge in this algebra by Cauchy estimates on a larger common chart. Thus surjectivity persists by the Neumann series applied after composition with the right inverse.

At any finite set of distinct common zeros in the interior disk, polynomials interpolate arbitrary values, by multiplying linear separating factors. But the surjectivity just proved says these values must all be obtained by polynomials of degree less than \(m\). The number of points is bounded by the dimension of that fixed polynomial space. This contradicts the selected counts and proves the uniform result.

### Scattering and rotations

The passage from a protrusion to a bounded nonzero component and from an interior match to a fully analytic outer wall is proved in the included reference argument. For fixed \(H\) with rotational symmetry, a bounded nonzero component at one direction gives such a component at every rotated direction at the same frequency, by rigid covariance of the physical problem. An affine shift of the center contributes only a constant phase. Any nonparallel direction has \(n\) distinct orbit points lying on a circle of wavevectors. Their projections onto every coordinate plane lie on a nondegenerate ellipse or on a line, giving (Y2) with \(D=2\). This proves the symmetry assertion, even for arbitrarily small circles. Finally, for compact families one may take finitely many reference neighborhoods with half their allowed errors and use the triangle inequalities for directed excess and for volume of set difference, reducing to those finitely many bounds.

### Included proofs

The compact subanalytic test below supplies (W2), the physical comparison and the real path argument. We use the no-moving-component proof along complex algebraic parameter curves with the indicated choice of regular determinant base point.



# One compact subanalytic exceptional set without semialgebraic arcs, for all exterior rooms of a fixed reference

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Let \(A\) be **any fixed original smooth reference**, \(0<k_-\le k_+<\infty\), and write \(p=kd\) for the physical wavevector. In this closed band there is a compact globally subanalytic subset \(S\) of wavevector space with **no nonconstant semialgebraic arc** such that for every \(p\notin S\) in the band:

1. The nonzero set of the physical total \(U_A(p)\) in the entire own fluid \(G_A\) is connected.
2. Every different original competitor with the same one-plane column must have its closure strictly inside \(A\). The full wall of \(A\) must then be real analytic. In particular if \(A\) has even one nonanalytic wall germ this is identification against **all** original competitors.

The **same** \(S\) works for all curves and all possible competitors. In particular there is one finite upper bound depending only on \(A\) and the band for the number of exceptional wavevectors on **any** affine line. Similar bounds hold for circles and for any fixed semialgebraic family of semialgebraic sets of dimension at most one, with the additional dependence on the family. There is no degree restriction in the assertion that \(S\) contains no semialgebraic arc. Another consequence is \(O_{A,k_\pm,\epsilon}(H^\epsilon)\) rational wavevectors of naive height at most \(H\) in \(S\), for each \(\epsilon>0\), with height the largest absolute numerator or positive denominator of the reduced coordinates.

The set can be defined by connectivity tests on a finite union of open boxes compactly contained after closure in \(G_A\), using finitely many fixed starting points and one exterior endpoint. There is no a priori regularity or position condition on any competitor. The conclusion does not exclude a prescribed exception or resolve the case of arbitrary interior rivals of an analytic reference.

## Proof

### A finite list of starting points

Write \(P=\{p:k_-\le |p|\le k_+\}\). All fields for \(p\in P\) are nonzero outside one ball by the uniform \(O(1/r)\) outgoing bound on this compact parameter set. This follows directly from the physical layers below. Fix a point \(x_0\) strictly beyond this ball. Every other component \(V\) of \(\{U_A(p)\ne0\}\) in \(G_A\) is bounded within this ball and has volume at least a common constant \(v>0\). Indeed its field has zero trace at all frontier points, using the physical trace on the own wall, so the small-modulus cutoff and zero-extension Sobolev argument of the appendix applies at \(k\le k_+\).

Choose a compact subset of the fluid in this ball leaving fluid volume less than \(v/4\) uncovered, allowing a slight increase of ball size. On this compact set there is \(\eta>0\) such that the volume of \(\{|U_A(p)|<2\eta\}\) is less than \(v/4\) for all \(p\in P\). Otherwise a convergent parameter sequence would give a limiting analytic field with a positive-volume zero set by uniform convergence, impossible by connectedness, analytic identity and the plane at infinity. Thus each bounded component contains a point of this compact fluid core with field modulus at least \(2\eta\). Uniform continuity on a slightly larger compact core allows us to choose finitely many fixed fluid points \(x_1,\ldots,x_l\) such that each such component contains some \(x_i\) with modulus at least \(\eta\): take a fine net and keep the short segment to the point above inside the core enlargement with modulus at least \(\eta\).

Exhaust \(G_A\) by increasing bounded open sets \(D_j\), each a finite union of open boxes with closure in \(G_A\), containing all the fixed points. For instance enumerate rational boxes compactly inside and start with sufficiently many. Let \(S_j\) be the subset of \(P\) for which for some \(i\ge1\)
\[
 |U_A(p,x_i)|\ge\eta,\qquad
  x_i,\ x_0\ \text{are in distinct components of }\
                  D_j\cap\{U_A(p)\ne0\}.                             \tag{W1}
\]
These sets contain all parameters with a bounded nonzero component. Each \(S_j\) is compact by persistence of a compact nonzero path in \(D_j\) under small parameter perturbations. Each is globally subanalytic. Indeed the field on the indicated compact boxes is jointly real analytic in \(p,x\) in a neighborhood, by the physical layer formula with the positive square root. Use finite charts and restriction to boxes inside the analytic domains. Fiber connectivity is definable in the o-minimal structure of restricted analytic functions. For example, take a cylindrical cell decomposition with parameters first compatible with the family. Each fiber cell is connected, and incidence of any cell with the relative closure of another in the fiber is definable by quantifiers over real coordinates. Connectivity in the finite undirected graph of those incidences is equivalent to component membership, since each incidence joins connected sets and subunions with no incidences between them are relatively closed and open. See Coste, *An Introduction to O-minimal Geometry*, Theorems 3.9 and 3.12, https://arxiv.org/pdf/2611.32426 . On the open fibers here connectedness and path connectedness agree.

### A common zero set cannot block a path for a continuum of complex experiments

Fix any \(p_*\in P\). Take a small closed complex ball around \(p_*\) with a larger open ball on which \(\lambda(p)=(p\cdot p)^{1/2}\) is holomorphic on the physical branch and the true exterior problem admits its holomorphic family without poles. This follows from the regularity of the solution operators at positive frequency. In particular for compact real fluid sets we have joint continuous dependence and analytic fields. Each incident exponential is \(e^{ip\cdot x}\), and the real Dirichlet wall remains the fixed physical one.

For **every** nontrivial compact connected subset \(K\) of this ball containing \(p_*\),
\[
                G_A\setminus Z_K\text{ is connected},\qquad
         Z_K=\{x\in G_A: U_A(p,x)=0\ \text{for all }p\in K\}.        \tag{W2}
\]
The complement already contains the whole end by \(p_*\). Any additional component would be a bounded open set \(V\). Every one of the fields for \(p\in K\) would be a nonzero Dirichlet mode there, by the same small-modulus cutoff using analytic interior and smooth wall regularity. None vanishes identically: this would force the incident plane to be the negative of a radiating layer throughout the physical exterior by unique continuation. The end expression (V1) below, at complex frequency as well, makes this impossible. In particular \(\lambda(p)^2\) would have to be real and in the discrete Dirichlet spectrum of \(V\) for all \(p\), hence constant and equal to \(|p_*|^2\) by connectedness. The frequency then stays real and positive.

There are infinitely many distinct \(p\) in \(K\). Their restrictions as total fields to \(V\) are linearly independent for every finite selection. Indeed a dependence extends throughout the exterior. With the frequency now real it gives a finite sum of distinct complex plane waves decaying as \(O(1/r)\). On a real ray with generic unit direction \(e\), all the numbers \(p\cdot e\) are distinct. If any nonzero term has nonzero imaginary wavevector, choose the ray also making at least one such term grow exponentially. Otherwise take a generic ray. Divide by the greatest exponential growth factor on that ray, including the case of zero growth for real waves. The remaining leading finite trigonometric sum would tend to zero, contradicting its positive mean square. Thus one fixed Dirichlet eigenspace would be infinite dimensional, impossible by compact embedding on a bounded open set. This proves (W2).

### No semialgebraic arc survives a sufficiently large finite test

Suppose each \(S_j\) contains a nonconstant semialgebraic arc. Since (W1) is a finite union of closed conditions labeled by the starting points, we can restrict to subarcs with fixed \(i\) and pass to a subsequence with that same \(i\). Restrict further to a regular real algebraic curve parametrization of a subarc. Here one uses only the elementary semialgebraic arc property. On a smaller interval one coordinate is a parameter and the other coordinates are analytic semialgebraic functions of it. Each satisfies a polynomial relation, as is also seen by writing its graph by sign conditions and using its empty interior in the plane. Removing finitely many discriminant points makes the branches regular. Adjoin \(\lambda=\sqrt{p\cdot p}\) on the physical branch and take the connected complex projective normalization of that curve. The resulting family is one treated by the appended algebraic-parameter theorem.

Choose interior parameters \(p_j\) on these subarcs with \(p_j\to p_*\in P\) after passage to a subsequence. Use the fixed complex ball of (W2). In the normalization of each curve follow a continuous path from the chosen real point until its wavevector first reaches the boundary sphere of this ball. Such a path exists since the nonconstant meromorphic wavevector has a pole somewhere on the compactification. One can approach that point avoiding the finite deleted set. Along the initial path the lifted frequency must coincide with the fixed holomorphic branch of the ball by continuity. The compact images \(K_j\) of the initial paths have a Hausdorff convergent subsequence in the closed ball. Their limit \(K\) contains \(p_*\), is connected and meets the sphere. Thus it is nontrivial, even if all the original real subarcs were rapidly shrinking and their algebraic degrees unbounded.

Both \(x_i,x_0\) lie off \(Z_K\) by the lower bounds at \(p_*\). By (W2) join them by a path in \(G_A\setminus Z_K\). A connected open neighborhood \(O\) of this compact path can be chosen as a finite union of balls with closure in that complement. For large \(j\), \(\bar O\subset D_j\), and no point of \(\bar O\) is a universal zero for the complex parameter family of the \(j\)-th curve. Indeed \(\max_{p\in K}|U_A(p,x)|\) has positive minimum on \(\bar O\), and these maxima for \(K_j\) converge uniformly there by continuity and Hausdorff convergence. The pole-clearing multipliers used below do not affect this argument: one may take the complex ball so small they are nonzero there.

The stationary-patch conclusion of the appended theorem in the **actual fluid** says that outside a countable set of parameters of this individual curve every real open smooth zero surface is universal on its complex family. Hence for a physical parameter on our \(j\)-th subarc outside that countable set the zero locus in \(O\) has real dimension at most one. Indeed it is a real analytic set, has empty interior, and a two-dimensional stratum would give such a surface. It cannot disconnect \(O\). For an elementary verification use finitely many overlapping open balls along the path. From each fixed point off the zeros in one ball the union of rays through the zero set in that ball has three-dimensional measure zero by countable smooth stratification of dimension at most one and the extra ray parameter. Join any two nonzero points by two segments through a point off both exceptional families. Nonzero points are available in all needed overlaps. We obtain a nonzero path in \(D_j\) for this physical parameter, contrary to (W1) on the whole subarc. This proves the assertion with \(S=S_j\) for some finite \(j\).

### Returning to the original walls

If a rival \(B\) has an open material point outside \(\bar A\), take the unbounded common exterior \(E\). Then \(G_A\setminus\bar E\) contains an open set and the physical \(U_A(p)\) is zero on \(G_A\cap\partial E\) by the true trace on \(B\), Rellich and unique continuation from infinity. A nonzero point in that open set cannot be joined through the nonzero set to infinity. Hence \(p\in S\). Otherwise \(B\subset A\) by regular openness. Contact of the walls would force equality by the appended exposed-contact proof, since the exterior of \(A\) is connected, on the exterior side of both walls at contact, and their outward normals agree there.

In case \(\bar B\subset A\) the physical field of \(B\) is analytic through every point of \(\partial A\), with zero values there. We recall a direct argument for full analyticity of that smooth wall, including critical zeros. At any such point choose a nontrivial real quadrature of this analytic field. Choose a real vertical direction transverse to the wall and nonzero for the leading homogeneous polynomial. By Weierstrass preparation a monic polynomial in the last coordinate with real analytic coefficients in the two horizontal coordinates vanishes at the smooth graph \(\phi\) of the wall. The graph is analytic. In detail, on every straight line through the horizontal origin the Taylor series of the smooth root converges and represents it on a small interval by the one-variable Puiseux expansions of this monic equation. On each half-interval the finitely many distinct roots separate near zero after removal of repetitions, so a continuous choice uses a single branch, and smoothness removes nonintegral powers and matches the two Taylor series.

For completeness, let \(P_n\) be the homogeneous real Taylor polynomials of degree \(n\) of \(\phi\) at the origin, meaning the individual terms. The closed sets of real slopes \(t\in[-1,1]\) where \(|P_n(1,t)|\le M^{n+1}\) for every \(n\), for positive integral \(M\), cover the interval. Baire gives this bound on one interval of positive length. Interpolating the polynomials at \(n+1\) equally spaced points in that interval of length \(a\) gives exponential bounds on all coefficients: denominators have magnitude \((a/n)^n j!(n-j)!\), numerator coefficient sums are at most \(2^n\), and \(n^n/n!\le e^n\). Hence the two-variable series converges near zero to an analytic function. At every nearby base point obtained along such a line in **any** direction this series agrees with the graph, since the smooth root is locally analytic along the entire line segment by the same one-variable argument at each point, and agrees first near zero. The one-variable identity theorem now applies on the segment. This proves real analyticity without a regular-pressure assumption.

Finally the intersection of \(S\) with a fixed semialgebraic curve is definable, and an infinite such intersection would contain an open subarc of a regular semialgebraic branch by one-dimensional cell decomposition. In definable families the finite cardinalities are uniformly bounded by the uniform component theorem cited above. For the rational count apply the Pila–Wilkie counting theorem, *The rational points of a definable set*, https://ora.ox.ac.uk/ark%3A/29072/ora_e1acaa576cc0442eb7d5d27eda0bcf09 . The algebraic part is empty since every connected positive-dimensional semialgebraic set contains a nonconstant semialgebraic arc.

### Included proofs

We include the exposed-contact proof followed by the joint algebraic-parameter proof with its analytic dependencies. Of the latter, only stationarity for the true reference fluid and the fixed-operator analytic and end formulas are needed, with no hypothesis about a hidden common chamber.



# Complete carrying exposed-contact dependency

The following exact selected statement and full proof text are carried here, not an old verdict. Only assertions 1--3 are used. Historical new-content prose in the exact proof excerpt refers to its original phase.

# Exposed component rigidity for the original physical pair

Fix k>0 and d in S^2. For j=1,2 let D_j be any bounded open one-sided C-infinity obstacle in R^3 with connected exterior G_j=R^3\closure(D_j). No connectedness of the obstacle or its boundary is required. Let U_j=exp(ik x dot d)+u_j^s be its sound-soft total field: (Delta+k^2)U_j=0 in G_j, U_j=0 on ALL of Gamma_j=boundary(D_j), and u_j^s is outgoing. Suppose their FULL COMPLEX far fields agree for this same coefficient-one incident plane. Write E for the unbounded connected component of G_1 intersect G_2, and n_j for the outward normal of D_j.

Define C to be the set of q in Gamma_1 intersect Gamma_2 with a neighborhood in which the two boundaries coincide, their obstacle sides coincide, and their common exterior half-neighborhood belongs to E. Define T to be the set of q in Gamma_1 intersect Gamma_2 intersect boundary(E) where n_1(q) and n_2(q) are not parallel. Then:

1. Gamma_1 intersect Gamma_2 intersect boundary(E) is the disjoint union C union T. At an exposed contact with n_1=n_2 the boundaries coincide locally as in C. An exposed contact with n_1=-n_2 is impossible.
2. C is a finite union of entire connected components of EACH Gamma_j, with the same outward orientations. In particular any common relatively open boundary patch incident to E propagates to complete shared boundary components.
3. T is a compact smooth one-dimensional embedded manifold without boundary, thus a finite disjoint union of embedded circles (possibly empty). On each connected circle the angle arccos(n_1 dot n_2) is a constant in pi times Q intersect (0,pi).

# Complete proof closure for exposed component rigidity

## Hypotheses, definitions, and dependency boundary

The physical hypotheses and definitions are exactly those in the final statement below. A one-sided smooth obstacle has locally one interior half-chart and one exterior half-chart. Such an open set is regular open. Its compact boundary is a smooth embedded surface with finitely many connected components. Indeed the components of a manifold are open, and compactness gives a finite subcover of the cover by its components. Empty obstacles cause no difficulty in the assertions about intersections.

The only historical carrying argument imported is the FULL qualitative finite-boundary-order lemma immediately below, extracted verbatim from phase009 N.md Lemma1. Its self-contained proof, including the signed boundary frequency term, is part of this submitted proof; its historical verifier is not a premise. The no-cone argument from author-only phase014 TAN is proved again in the exact scope needed. The new content is its two-member application, global exposed-set decomposition, and physical replacement exclusion. Phase009's three-member geometry/fiber result and phase015's spectral or zero-free reference criterion are NOT dependencies.

We use the following elementary PDE facts in their exact usual constant-coefficient scopes. A physical exterior Dirichlet solution with smooth wall and smooth trace is smooth up to that wall locally. This follows by flattening a smooth boundary chart, tangential difference quotients for the uniformly elliptic equation with smooth coefficients and zero trace, solving for the second normal derivative, and iterating; Sobolev embedding after iteration gives all derivatives. All arguments below concern such local smooth functions and never demand analytic boundary. In the interior a Helmholtz solution is real analytic and has unique continuation on a connected domain: its harmonic lift exp(kt)u(x) is harmonic in one more variable, harmonic functions have convergent interior power expansions, and overlapping balls propagate a zero open set.

Equality of the outgoing full far fields implies U_1=U_2 on E, and only on E at this stage. One direct justification: outside a sphere containing both obstacles the difference of scattered fields has the outgoing spherical harmonic expansion sum_(l,m) a_lm h_l^(1)(kr)Y_lm(theta). Separation of variables and the radiation condition eliminate incoming Hankel terms. The far-field coefficient is (-i)^(l+1)a_lm/k in every mode; zero far field forces all a_lm=0 by spherical harmonic completeness. Analytic continuation through the connected E then proves equality. The same expansion (or the outgoing Green formula over a larger fixed sphere) gives u_j^s=O(1/r) uniformly as r tends to infinity. Consequently Re U_j is nonzero on every nonempty open subset of G_j: an open zero set would propagate through connected G_j, while on x=(2 pi N/k)d the asymptotic Re U_j=1+O(1/N) is nonzero for large N. This uses the actual fixed coefficient-one plane, not a replaced incidence or a normalized field.

For local Taylor arguments a function smooth up to a smooth one-sided chart has a smooth extension through the wall on a smaller chart. This elementary smooth extension fact can be obtained by flattening the wall, extending prescribed normal derivative jets across the halfspace with successively shrinking smooth cutoffs, and adding the remaining flat function by zero; the resulting extension has the original boundary jets. The extension is not asserted to solve Helmholtz on the other side. All PDE identities use true-side derivatives and their boundary limits only.

## Carrying finite-order lemma, reproduced in full

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.


## Lemma A: no tangent secondary sheet on any accumulating open set

Let u be a real nonzero Helmholtz solution smooth up to a graph z=f(s), s in R^2, with zero trace there and true solution side z>f(s). Suppose f(0)=g(0)=0 and Df(0)=Dg(0)=0 for another smooth graph g. There cannot be an open set A accumulating at 0 on which g(s)>f(s) and u(s,g(s))=0. No interior cone condition on A or positive gap lower bound is assumed.

Choose a smooth extension u_tilde through f and define on a full small s-disk

 F(s)=integral_0^1 partial_z u_tilde(s,f(s)+tau(g(s)-f(s))) d tau.

This is a smooth function. For s in A the entire open vertical segment is on the actual solution side, so the fundamental theorem of calculus gives F(s)=0. Every derivative of F is therefore zero at every point of the OPEN set A, and continuity of each derivative implies that every jet of F at 0 vanishes. This statement requires only 0 in closure(A), even for extremely thin or infinitely flat sets.

By the preceding finite-order lemma let m>=1 be the first nonzero boundary derivative order of u and P_m its nonzero homogeneous Taylor polynomial at 0. Since u is zero on the graph, P_m(s,0)=0. Differentiating the Helmholtz equation on the true side and taking limits to the boundary gives Delta P_m=0 (also automatic for m=1). In F the homogeneous term of degree m-1 is partial_z P_m(s,0): the inputs f,g are O(|s|^2), so substituting their values for z affects this term only in degree at least m. For m=1 the leading term is simply the constant normal derivative. Flatness of F implies partial_z P_m(s,0)=0. A harmonic polynomial with zero value and zero normal polynomial on a plane is zero: write P=sum_a z^a p_a(s); p_0=p_1=0 and (a+2)(a+1)p_(a+2)=-Delta_s p_a recursively force all p_a=0. This contradicts P_m!=0. All divisions in the fundamental theorem identity are by the strictly positive geometric gap at points of A, never by a normal derivative. This proves Lemma A.

## Lemma B: both possible parallel orientations at an exposed pair contact

Let q belong to Gamma_1 intersect Gamma_2 intersect boundary(E). If n_1(q)=n_2(q), translate/rotate so q=0 and both normals are e_3. In a small common cylinder, D_j is z<f_j(s), with f_j(0)=0 and Df_j(0)=0. Shrink the horizontal disk so both graphs stay strictly below an interior common top height and above the bottom height. The local common exterior z>max(f_1,f_2), up to the cylinder top, is connected: raise each point vertically to a fixed height above both graphs, join horizontally, and descend. It meets E because 0 is in boundary(E), hence this entire local common exterior belongs to E.

For every s with f_2(s)>f_1(s), the point (s,f_2(s)) is in G_1 and is approached from that local common exterior. U_1=U_2 on E and the whole zero trace of U_2 give U_1(s,f_2(s))=0. If the open set {f_2>f_1} accumulates at 0, apply Lemma A to u=Re U_1, f=f_1 and g=f_2 to obtain a contradiction. Nontriviality on the true-side chart follows from the physical PDE facts already proved. Interchanging indices excludes accumulation of {f_1>f_2}. If f_1 and f_2 differ arbitrarily near 0, a sequence of differences has an infinite subsequence of one of these two signs. Thus both sign sets must be absent in some neighborhood: f_1=f_2 there. The exterior half-chart remains in E, proving the claimed local coincidence and same sides.

If instead n_1(q)=-n_2(q), put q=0, n_1=e_3. Locally D_1 is z<f(s), D_2 is z>g(s), with both graphs tangent to z=0. The local common exterior consists of the vertical strips f(s)<z<g(s) where g>f. We do NOT assume that all such strips or all their connected components belong to E. Let A be the projection on the s-disk of the portion of E inside the small cylinder. Projection of this open set is open. Shrink the cylinder and disk as above so both graphs lie between its horizontal faces. Because 0 is in boundary(E), A has points arbitrarily close to 0. For s in A one point of the fiber (f(s),g(s)) belongs to E; that entire fiber is a connected subset of G_1 intersect G_2 containing that point, so the fiber belongs to E. Thus g(s)>f(s), and the limit to its upper endpoint yields U_1(s,g(s))=0, by equality on E and the Dirichlet trace of U_2. Lemma A with u=Re U_1 again contradicts this accumulating open A. This proves impossibility of opposite-normal exposed tangency while retaining the actual accessible strips only.

## Lemma C: propagation of a common exposed patch to components

Let C be the set defined in the final statement. It is relatively open in each Gamma_j by definition. To show it is closed in Gamma_1, take q_n in C tending to q in Gamma_1. Compact smooth Gamma_2 is closed, as is boundary(E), hence q is in Gamma_2 intersect boundary(E). The outward normals are continuous and n_1(q_n)=n_2(q_n), so n_1(q)=n_2(q). Lemma B supplies local equality, same sides and the exterior half-chart in E, hence q in C. The symmetric argument proves C closed in Gamma_2. Therefore C is a union of entire connected components of each compact boundary, and this union is finite.

If a relatively open patch of Gamma_1 agrees with a patch of Gamma_2 and contains an exposed point, their local sides must be the same: opposite sides at an interior point of such a common patch fill both halves with obstacles and leave no local common exterior to approach that point. A common exterior half-chart on the same side is connected and meets E, hence lies in E. Thus the patch has a point of C and propagates as claimed. Conversely every C component is wholly exposed by its definition and the clopen argument. No continuation of either field through a buried cavity was used.

## Lemma D: the remaining exposed set consists of closed transverse curves

Every exposed intersection not in C is transverse by Lemma B. At a transverse point q choose local smooth defining functions a,b for the two exterior sides, with independent gradients. Add a third coordinate t along their intersection. The inverse function theorem makes (a,b,t) a smooth coordinate system on a neighborhood of q, with common exterior corresponding to a>0,b>0. Choose a sufficiently small rectangular box in these coordinates. Its positive quadrant is connected and meets E, hence it belongs to E. Its intersection axis a=b=0 is consequently wholly in boundary(E). The two boundaries meet there in a smooth open interval and no other part of their intersection is present in this chart. Thus T is locally a smooth embedded one-dimensional manifold without boundary, open in the local intersection.

It is also closed in R^3. Indeed let q_n in T converge to q. Compactness of Gamma_1 intersect Gamma_2 and closedness of boundary(E) place q in their exposed intersection. If the limiting normals are nonparallel, q in T. If they are opposite, Lemma B is a contradiction. If they agree, Lemma B makes the two boundaries identical on a neighborhood of q, where there are no transverse intersection points; this contradicts q_n tending to q. Thus the limit lies in T. T is bounded, so it is compact. A compact smooth one-dimensional manifold without boundary is a finite disjoint union of circles: every component is an open submanifold, a finite coordinate cover gives finitely many components, and following the local interval parameter on each compact component closes into a circle. The inclusion is an embedding because T is already a subset with the induced local submanifold structure.

This proof also excludes accumulation of such transverse curves onto shared components or degenerate tangencies. It makes no assertion about intersection curves hidden from E, which are outside T.

## Lemma E: rational and constant angle on each transverse component

At q in T, choose smooth extensions of Re U_1 and Re U_2 through their own walls. All their derivatives agree on E within their common neighborhood, since the actual fields agree there. Taking a sequence in E to q proves equality of all boundary jets at q. Let m be the finite least nonzero order of this common jet, supplied by the boundary lemma for Re U_1, and let P_m be its nonzero leading homogeneous harmonic polynomial. The two actual zero traces make P_m zero on both distinct tangent planes. This last statement follows by substituting a smooth parametrization of each wall into its zero trace: the degree-m term is the restriction of P_m to that tangent plane.

Use orthonormal coordinates (x,y,z), with the z-axis the line of intersection of these tangent planes, and write P_m=sum_(a=0)^m z^a p_a(x,y). Choose the largest a for which p_a is nonzero. Harmonicity implies Delta_(x,y)p_a=0, because the possible term (a+2)(a+1)p_(a+2) is absent. Each of the two tangent planes is the product of a line in the (x,y)-plane and the z-axis. Since P_m vanishes on it, each coefficient p_a vanishes on that line. The nonzero p_a is homogeneous of degree n=m-a. It cannot have degree zero; in polar coordinates a real homogeneous harmonic polynomial of positive degree n has the form rho^n(A cos(n phi)+B sin(n phi)), obtained by writing Delta in polar coordinates. Rotating the first zero line to phi=0 makes A=0 and B!=0. If the second line has angle alpha in (0,pi), its vanishing gives sin(n alpha)=0, so alpha/pi is rational. The angle theta=arccos(n_1 dot n_2) is alpha or pi-alpha; thus theta/pi is rational as well, with 0<theta<pi. Distinct lines in fact imply n>=2; no uniform bound on n is needed.

The function theta on each connected component of T is continuous, and takes values in the countable set pi Q intersect (0,pi). Its image is a connected subset of the real line, hence an interval; an interval with two different endpoints is uncountable. Therefore theta is constant. This proves the assertion for arbitrary smooth, possibly nonanalytic transverse curves using finite jets only. It does not claim convergence of their boundary Taylor series, constancy of the vanishing order, or nonzero normal derivative on the curve.



# One-plane identification on every algebraic curve of physical wavevectors, including simultaneous changes of frequency and angle

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any original smooth reference \(A\). For a real wavevector \(p\ne0\) let \(k=|p|,\ d=p/k\), so the illumination is \(e^{ip\cdot x}\). On **each real algebraic curve of wavevectors** the set of points permitting even one different original competitor with the identical full complex column is locally polar in the complexified curve parameter on the regular real arcs. In particular its length is zero on every such curve. The competitors may depend arbitrarily on the point. This includes every displaced straight line, and permits both the frequency and incident direction to vary along a curve chosen after the reference has been fixed.

More precisely use a compact connected Riemann surface with meromorphic \(\lambda,p_1,p_2,p_3\), nonconstant \(p\), satisfying \(p\cdot p=\lambda^2\), and remove the finite set of their poles. On real arcs where \(p\) is real and \(\lambda>0\), the exceptional set is contained in a polar set of parameters (locally, including all the arcs at once). The algebraic formulation follows by taking projective normalization and adjoining the square root if necessary. Singular points of the original curves and isolated real points cost only a finite set. At a nonconstant parametrization ramification can likewise be discarded.

Only the one plane at the point in question is measured. This is an exceptional-set theorem. It leaves the original question at a single arbitrary prescribed point open.

## Proof

### The family and the free end

Denote the punctured parameter surface by \(M\), its points by \(t\). Bounded-above subharmonic functions on \(M\) are constant by removability at the punctures. We use the path lemma in the appendix for this \(M\). Write \(U_+\) for the true family with incident \(e^{ip\cdot x}\), continued with frequency \(\lambda\), and \(U_-\) for the family at \((-p,-\lambda)\). They are conjugate on real space at the physical parameters. Their meromorphic dependence, after clearing frequency poles by the factors \(h(\lambda),h(-\lambda)\) of the appended frequency proof, gives holomorphic spatial families on initial charts. In that proof the incident cutoff source is simply replaced by
\[
       f=(-\Delta-\lambda^2)(\psi e^{ip\cdot x})
\]
for the plus family, and with opposite signs for the minus family. The same meromorphic solution operators work on these sources. In detail, the zeros of \(h\) are chosen only in the lower half-plane to remove all possible poles of the localized solution operator of the fixed boundary problem, of sufficient orders, using the meromorphic Fredholm construction there. Upper half-plane and real regularity hold for arbitrary compact volume sources by the decaying resolvent in the upper half-plane, outgoing uniqueness and the layer construction on the real axis (including the static decaying solution). At negative real frequency use conjugation. Thus \(h(\lambda),h(-\lambda)\) never vanish simultaneously.

Use a real open patch of observation directions \(\omega\) chosen as follows. At each deleted point let \(m\ge1\) be the largest pole order of the entries of \(p\). The order \(q\) of a pole of \(\lambda\), taken as zero for finite \(\lambda\), satisfies \(q\le m\). Choose the patch with compact closure avoiding cancellation of the coefficient of order \(m\) in
\[
                              L(t)=\lambda(t)-p(t)\cdot\omega .
\]
This just avoids finitely many proper real analytic sets by the nonzero leading vector of \(p\). The end formulas for \(x=\omega/z\) are
\[
          U_\pm=e^{\pm i p\cdot\omega/z}
                     +z e^{\pm i\lambda/z} a_\pm(z,t).              \tag{V1}
\]
The \(a_\pm\) multiplied by the respective \(h\)'s are holomorphic through \(z=0\) locally in \(t\), on one fixed disk \(|z|<\epsilon\), also locally in complex angular coordinates. This follows by the compact-source formula in the appendix.

At fixed \(\omega\) let \(\mathcal C\) be the reduced union of common curve components of \(h(\lambda)U_+=h(-\lambda)U_-=0\) in \(0<|z|<\epsilon,\ t\in M\). They lie in
\[
             h(\lambda)h(-\lambda)
                 -z^2(h(\lambda)a_+)(h(-\lambda)a_-)=0 .            \tag{V2}
\]
There is no component with \(t\) constant. One of the factors \(h\) is nonzero, and dividing out its outgoing exponential would equate \(e^{\mp i L/z}\) to a function vanishing at zero, impossible even if \(L=0\). There is no component with \(z\) constant by (V2) at a fixed physical parameter for small \(\epsilon\). We assume a physical arc exists throughout the proof. As \(z\to0\), all points on \(\mathcal C\) escape compact subsets of \(M\). Indeed any finite limit must be a zero of one multiplier. In the nonconstant \(\lambda\) case these are isolated parameters. The constant case has none. Locally (V2) gives finitely many Puiseux branches in \(z\) about such a limit. Along each, after uniformizing \(z=w^a\), the equation for the sign with nonzero multiplier at the limit would equate an exponential of a meromorphic germ to a holomorphic function vanishing at zero. Neither a pole nor a removable exponent allows this. To apply the identity, decompose the reduced product equation into branches and use that every one-dimensional common component locally contains an open piece of such a branch. Thus, for small \(|z|\), the analysis can be done separately in each disjoint puncture disk with no points of the common curves near its outer circle.

### Counts and traces at a puncture

Use a local uniformizer \(u=0\) at a puncture. When \(q>0\) choose it so that \(\lambda=u^{-q}\) exactly. We record two polynomial bounds, with an exponent \(B<\infty\) which may be increased finitely many times.

1. For each \(z\) small and nonzero, on \(1/(2T)\le |u|\le 1/T\) the number of common curve points in that fiber with projection multiplicities is \(O(T^B)\), uniformly in \(z\), for \(T\) large.
2. On compact base disks in \(0<|z|<\epsilon\), in the same annulus, the area of that reduced curve for the metric \(|dz|^2+T^2 |du|^2\) is \(O(T^B)\).

Here are details for these assertions when no global bound on the multipliers has been assumed. Use the disk determinants of (5)–(6) of the frequency proof below, with frequency radius \(R_T=C T^m\) enlarged to cover the compact part of \(M\) and all puncture charts cut off at \(1/(8T)\) in their local coordinates, taking the maximum \(m\) over punctures for this purpose. On that region \(|p|+|\lambda|\le C' R_T\). Set
\[
  P_T=D_{R_T}(\lambda)D_{R_T}(-\lambda)
         -z^2 (D_{R_T}(\lambda)a_+)(D_{R_T}(-\lambda)a_-).
\]
It is holomorphic with \(\log |P_T|\le C T^b\) for some finite \(b\), on the indicated region times \(|z|<\epsilon\), by the same estimates as in (5) with the new incident norm at most \(\exp(C R_T)\). It vanishes on the common curve, by analytic continuation from parameters off the discrete poles. For constant \(\lambda\) one can take the determinants to be one and use directly the fixed physical solution operator. There is a fixed physical point \(t_0\) with
\[
                      \log |P_T(z,t_0)|\ge -C T^b
\]
uniformly in this \(z\)-disk after shrinking. In the nonconstant case choose \(t_0\) so \(I+K(\pm\lambda(t_0))\) of (6) are invertible, avoiding a discrete set by the invertibility at frequency zero. The finite determinant factor \(I+\Pi K V^{-1}=(I+K)V^{-1}\) at these two fixed frequencies has inverse of uniformly bounded norm, since \(V=I+(1-\Pi)K\) has bounded norm there. Its restriction to the finite projection space therefore has all singular values bounded below by a fixed positive number, and its rank parameter is at most polynomial in \(T\). At this point \(1-z^2 a_+a_-\) is bounded away from zero by (V1) on a smaller disk. This proves the lower bound.

For each \(z\) apply the submean inequality in the parameter coordinate to the nonnegative superharmonic deficit \(C T^b-\log |P_T(z,\cdot)|\), with the constant enlarged. From the bound at \(t_0\) we get integral bounds polynomial in \(T\) on a fixed compact core and then on the scaled annuli in each puncture. To spell out uniformity, cover paths from \(t_0\) to fixed puncture annuli by finitely many coordinate disks with smaller overlapping disks. An integral bound on a disk supplies a point of bounded deficit (up to a fixed factor) in any predetermined subdisk of a fixed relative radius. Use the mean inequality centered there on a larger disk still in the chart to get the next integral average bound. One can subdivide each path in equal small steps within coordinate charts with larger compact margins and change charts on a fixed overlap, with bounded area distortions. In the puncture chart repeat this on dyadic rings scaled to unit size. A fixed finite chain covers a ring and reaches a disk in the next one, using disks contained in a fixed enlargement away from zero. More explicitly, in each ring use radii at most one sixteenth of the inner radius, advance by at most one fourth of this disk radius and choose the averaging center within one fourth of the radius about the preceding center, using the mean inequality at up to twice that radius. The cost in integral averages is bounded by a fixed factor per ring. There are \(O(\log T)\) rings down to the desired annulus, including a fixed enlargement of it. Thus in the scaled coordinate \(Tu\) the integral of \(|\log|P_T||\) on an enlarged annulus is \(O(T^B)\) for a fixed finite \(B\), uniformly in \(z\).

The one-dimensional zero counting formula with a smooth cutoff on this enlarged annulus now gives assertion 1, since the common curve divides \(P_T\) locally and no fiber equation is identically zero. Integrating the log bound in \(z\) and applying Poincaré–Lelong with smooth cutoffs on a slightly enlarged compact base disk times the enlarged scaled annulus gives assertion 2 as in the appendix. Exponents can be uniform for the compact base disks, with constants depending on the disks.

We will use the following consequence. On an open region of the base consider the portion of the reduced curve at this puncture, possibly selected by angular inequalities with **no finite points on their cutting boundaries**, locally over the region. For any holomorphic weight bounded by \(C|u|^j\) there, \(j>B+2\), locally uniformly over the base, its sum over the fiber with multiplicities is holomorphic. This follows by summing the dyadic bounds and cutting off at \(|u|\simeq T^{-1}\): on the finite part use the Weierstrass trace, and the distributional \(\bar\partial\) of the sum with cutoff costs \(O(T^{B-j})\) because the cutoff has bounded differential in the stated scaled metric. Equivalently integrate by parts on the normalization against a compactly supported base test form as in the appendix. Uniform convergence on compact sets and the same argument apply for holomorphically varying exponents on compact subsets of the allowed range.
### A forbidden ray for a joint monomial

At the chosen puncture write \(L=c u^{-m}(1+O(u))\) with \(c\ne0\). We claim that for sufficiently small \(0<|z|<\epsilon\) the following monomial (multiplied by \(-i\) when \(q=0\))
\[
                             W=z u^{m-q}/c                            \tag{V3}
\]
on the common curve avoids the **positive** real ray. The case \(m=q\) is included. It is enough to argue for each fixed \(\omega\).

If \(q=0\), then the two signs of the fixed-obstacle resolvent at the finite limiting frequencies have at most meromorphic losses in \(u\). In case of constant frequency they are regular. Away from the puncture there are no other poles nearby, after shrinking. Both amplitudes are bounded by \(C |u|^{-b} \exp(C |u|^{-m})\) by the compact incident cutoff formula. Equation (V1) for both signs gives
\[
                   |\sin\arg(L/z)|\le C|z|
\]
on the common curve, since \(|L|\ge c'|u|^{-m}\). Thus the unrotated expression stays close in angle to the real axis. The unrotated expression avoids the positive imaginary ray, so the specified rotation gives the claim.

Let \(q>0\). Put \(z=e^{-x-iy}\), \(\theta=\arg u,\ \gamma=\arg c\). In particular \(\arg\lambda=-q\theta\). If \(|\Im\lambda|\ge e^{-x}\), use the sign with frequency in the upper half-plane. That multiplier is nonzero. The resolvent estimate proved in the appendix bounds that amplitude by \(\exp(C|u|^{-m}+2x+C)\), since \(|p|+|\lambda|\le C|u|^{-m}\). Thus on the common curve
\[
 \operatorname{sign}(\sin(-q\theta))\,
       \sin(\gamma+y-m\theta+\varepsilon(u))\le C(1+x)e^{-x},
                  \qquad |\varepsilon(u)|\le C|u|.                   \tag{V4}
\]
Indeed (V1) equates the modulus \(\exp(\pm\Im(L/z))\) to \(|z a_\pm|\). If \(|\Im\lambda|< e^{-x}\), we have instead
\[
                           |\sin(-q\theta)|\le e^{-x}.                \tag{V5}
\]
These estimates need no bound in the resonant half-plane.

Suppose \(W\) is positive real at points with \(x\to\infty\). By escape, \(u\to0\). Pass to limiting angles \(\theta_0,y_0\) modulo \(2\pi\). Then \(\gamma+y_0-m\theta_0\equiv-q\theta_0\), and (V4)–(V5) force \(\sin(-q\theta_0)=0\). There are just finitely many such pairs of angles. Fix one. We show the entire small angular box about that pair is empty for large \(x\).

Take a fixed integer \(j>B+2\), then \(\delta>0\) sufficiently small that \(j\delta<\pi/8,\ m\delta<\pi/8\). Put \(0<\sigma<\min(m\delta/4,\pi/8)\). Use the strip coordinate \(\xi=x+iY\) with \(y=y_0+Y,\ |Y|\le\sigma\) and the sector \(|\Theta|=|\theta-\theta_0|<\delta\). On its two cutting rays \(\Theta=\pm\delta\), the two sines in (V4) have the same sign and absolute values bounded below for large \(x\). This follows since after their common sign at the multiple of \(\pi\) is removed they are \(\sin(-q\Theta)\) and \(\sin(Y-m\Theta+\varepsilon(u))\). Thus the rays are free of the common curve, even with slight enlargement of the strip. On the upper horizontal edge \(Y=\sigma\) any \(\Theta<0\) gives these same equal signs with the second sine bounded away from zero. Only (V5) is then possible and \(\Theta\ge-C e^{-x}\) there. On the lower edge \(\Theta\le C e^{-x}\) by the opposite calculation.

Sum over the portion in the sector at this puncture:
\[
        T(\xi)=\sum \left(e^{-i\theta_0}u\right)^j
                                     \exp(-j e^{-\xi/2}) .           \tag{V6}
\]
By the trace assertion the sum is holomorphic through the horizontal edges. It tends uniformly to zero as \(x\to\infty\) by escape and the uniform dyadic bound. Every term has strictly positive real part. The additional angle \(j e^{-x/2}\sin(Y/2)\) makes every term have positive imaginary part on the upper edge and negative imaginary part on the lower edge, for all sufficiently large \(x\). Consequently
\[
       I(x)=\int_{-\sigma}^{\sigma}\Re T(x+iY)\,dY\ge0,\qquad
       I'(x)=\Im T(x+i\sigma)-\Im T(x-i\sigma)\ge0 .
\]
As \(I\to0\), there are no points in that sector over the open strip. This contradicts the sequence with limiting angles \(\theta_0,y_0\) and proves the slit claim.

### Complex powers remove all remaining sectors

In all cases sum over the puncture
\[
                          \sum u^j W^s,\qquad j>B+2
\]
with \(j\) an integer. Use \(0<\arg W<2\pi\) in the power, with the constant rotation specified above when \(q=0\). Every \(s\) with \(\Re s>0\) is allowed. The slit makes the summands single-valued and holomorphic on the curve even if its projection has infinitely many sheets. By the trace result these sums \(T_j(z,s)\) are holomorphic on the punctured base disk, jointly with \(s\). They satisfy
\[
                           |T_j(z,s)|\le C_{j,K}|z|^{\Re s}
                                \quad(s\in K\Subset\{\Re s>0\}),      \tag{V7}
\]
by \(m\ge q\) and the uniform count. Here the disk can be shrunk for this puncture but is independent of the exponent. Thus they extend at \(z=0\). The Taylor coefficient of each degree \(n\) is holomorphic in \(s\) by integration on a small fixed circle. By (V7) it vanishes on \(\Re s>n\), so vanishes identically. All traces are zero.

At \(s=1\) and fixed nonzero \(z\) it follows that \(\sum u^{j+m-q}=0\) for every integer \(j>B+2\). A discrete nonempty fiber with the given summability cannot have these vanishing moments. Indeed for a sufficiently large integer \(l\) the function \(\sum u^l/(1-wu)\) of \(w\) is meromorphic on the plane by normal convergence away from the locally finite reciprocals. At each reciprocal its residue is nonzero, since repeated points contribute identically. Its Taylor coefficients at zero would all vanish. Hence the fiber must be empty. This proves that no common curves occur for small \(|z|\), since there were only finitely many punctures.

### Propagation and the physical comparison

Choose a meromorphic linear combination \(\ell\) of \(p,\lambda\) plus a constant, having a pole at every deleted point, with finite zero set avoiding zeros of either multiplier. This is possible by avoiding finitely many linear constraints and countably many constant values. Then \(\ell:M\to\mathbb C\) is proper with finite fibers. The absence of common curves extends throughout one fixed punctured \(z\)-disk for the original observation patch, independent of \(\omega\). Indeed take the fixed small disk where (V2) is nonzero at the finitely many zeros of \(\ell\), using compactness of the closed angular patch. On that punctured disk the supremum of \(-\log|\ell|\) on common curve fibers, with empty value \(-\infty\), is subharmonic or identically \(-\infty\). Properness gives local upper bounds and upper semicontinuity, and the submean inequality at a maximizing root follows by taking the arithmetic average of the log moduli over its local Weierstrass cluster, harmonic by the nonvanishing product. The supremum is \(-\infty\) on an open punctured subdisk by the previous argument, hence everywhere.

On any spatial chart with both holomorphic multiplied families obtained from the end, form the union of the common hypersurface components of their zeros in the product with \(M\). Remove in the spatial base the zero sets of the plus family at the finitely many zeros of \(\ell\). Each is proper because the family there cannot vanish identically back at the end. In (V1), dividing out the outgoing exponential would give an exponential equal to a function zero at zero, which is impossible. The remaining spatial domain is connected. On it the very same fiber supremum is plurisubharmonic or identically minus infinity by the cluster argument. Thus a common hypersurface projecting dominantly to space gives roots over open subsets of every open spatial subchart. The conclusion propagates back along overlaps all the way to the free end. At a real spatial end point of the chosen open patch, any hypersurface root would give a common curve upon fixing \(\omega\) and restricting to \((z,t)\), since a single nonunit equation cuts out a curve there or vanishes identically. The latter case would imply both functions vanish throughout that product, already impossible. Thus over the real open patch there are no such roots. The plurisubharmonic supremum would be minus infinity on a real open set, impossible for a nontrivial such function by successive one-variable restrictions to coordinate disks. This excludes every dominant common hypersurface.

We finish exactly by the spatial resultant and competitor comparison arguments appended below, specifying the parameter changes. On a common chart every remaining common hypersurface projects to a stationary spatial zero hypersurface for all parameters: its projection has rank at most two, so at ordinary rank points it contains open parameter fibers, and analytic identity gives the assertion, extending by continuity. At any physical zero not universal in the parameter, use the spatial Weierstrass resultant in the appendix. One nonidentically zero spatial Taylor coefficient of that resultant as a function of the local curve parameter costs only a discrete exclusion. Countable charts and subcovers therefore give only a countable exclusion for open real zero surfaces to be stationary, including the charts of the physical reference fluid.

The path lemma applies simultaneously to the multiplied families on real continuation paths, since \(M\) has the bounded-above subharmonic Liouville property. At a physical parameter the conjugate continues along such paths together with the plus family, and both multipliers are nonzero there. Off a polar set all needed paths and branch equalities transfer as in the appended comparison. Thus for any two competitors at good parameters the true field on either side vanishes on every part of the boundary of the unbounded joint fluid lying inside that side's own fluid. Each nonempty omitted component gives a Dirichlet eigenfunction. With frequencies bounded above by an integer \(N\) its volume is at least \(c N^{-3}\), so again only countably many different competitors occur. For each different competitor a fixed nonempty omitted component for its pair with \(A\) has discrete spectrum. If \(\lambda\) is nonconstant this permits only countably many parameters. If \(\lambda\) is constant then the plane directions giving the same column for this fixed pair are finite: the true modes on the fixed component are independent for distinct directions by continuation to infinity and averaging squared sums of plane waves over large spheres, while the Dirichlet eigenspace is finite dimensional. Nonconstant meromorphic \(p\) has finite fibers on the compactification. This completes the countable enlargement of the polar exclusion.

### Included frequency and path proofs

The fixed-direction frequency proof provides the compact-source, determinant, spatial resultant and countability arguments used above. Its final appendix proves the path lemma.



# Every fixed reference and fixed incident direction have at most a polar set of exceptional positive frequencies

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any one such \(A\) and any prescribed real unit direction \(d\). The set of positive \(k\) allowing even one different original \(B\) with the identical full complex column at \(k,d\) is contained in a polar subset of the frequency plane. In particular it has length zero. Every competing solid may depend on the frequency. There is no symmetry, convexity, topology, analytic-boundary or a priori compactness requirement on the bodies. Only the single experiment at that \(k\) is given for identification. This leaves possible exceptional individual frequencies and does not resolve the unrestricted CB conjecture.

We prove a stationary-zero-patch assertion outside a countable set of frequencies in the actual fluid. The polar enlargement permits comparison of real continuation paths through different competitors. The argument below is for the frequency variable, which need not satisfy an exponential type bound for general complex frequencies.

## Proof

### Meromorphic dependence and two estimates on an end

Use complex frequency \(\lambda\). Write \(U(x,\lambda)\) for the continuation in frequency of the unit-plane total for \(A\), starting in the physical exterior. For real frequency the reflected family is \(U(x,-\lambda)\) for real \(x\), by uniqueness with the opposite radiation sign. We use the appended path lemma and its meromorphic layer argument. The physical family has no poles on the closed upper half-plane. Indeed at \(\Im\lambda>0\) the scattered wave can be calculated from the Dirichlet resolvent of the nonnegative exterior Laplacian at \(\lambda^2\), which is off its spectrum. More explicitly choose a smooth compactly supported real cutoff \(\psi=1\) near the closed solid. With \(p_\lambda=e^{i\lambda d\cdot x}\), the scattered wave is
\[
         s=-\psi p_\lambda+R_D(\lambda) f_\lambda,\qquad
         f_\lambda=(-\Delta-\lambda^2)(\psi p_\lambda).
\]
Here \(R_D\) inverts \(-\Delta-\lambda^2\) with zero boundary trace. This agrees with the meromorphic layer solution away from its integral-equation poles by decay and uniqueness, and removes any spurious poles there. Use a scalar entire multiplier \(h\) with zeros only at possible **lower** half-plane poles of that layer representation of sufficient orders. Any removals on the upper half-plane hold jointly in a fixed spatial end chart: the negative Laurent coefficients vanish on the real open end, hence identically by analyticity. Equivalently use the cutoff resolvent representation below. Then \(h\) has no zeros on the closed upper half-plane. The appended family lemma applies with this choice, since it requires only joint holomorphy on an initial end chart.

Fix a real open patch of unit directions \(\omega\) with \(\beta=1-d\cdot\omega>\beta_0>0\). Put \(z=1/r\) at \(x=r\omega\), with \(r\) initially real positive and large. For some fixed \(\epsilon>0\) the end expression is
\[
       U(\omega/z,\lambda)=e^{i\lambda d\cdot\omega/z}
                      + z e^{i\lambda/z} a(z,\omega,\lambda),         \tag{1}
\]
where \(a\) is holomorphic through \(z=0\) and meromorphic in frequency. The product \(h(\lambda)a\) is jointly holomorphic on \(|z|<\epsilon,\lambda\in\mathbb C\). These assertions follow by the layer expansion in the appendix or by the following free volume representation. Cut the scattered wave off to zero in a large ball and retain it near infinity. Its free source is supported in a fixed annulus in the true exterior, by applying \(-\Delta-\lambda^2\) to this cutoff wave. The free outgoing potential of that source agrees near infinity by uniqueness, first at positive frequencies and then meromorphically. The amplitude in (1) uses the kernel with
\[
           \text{distance}=z^{-1}(1-2z\omega\cdot y+z^2 y^2)^{1/2}
\]
on the branch near one, removing \(z e^{i\lambda/z}\) from the kernel. The difference of the distance and \(1/z\) stays bounded in this disk for the fixed source annulus. These formulas also hold in local complex \(\omega\)-charts of the quadric.

We need two estimates. The frequency in the second estimate is unrestricted.

* For \(\Im\lambda\ge1\),
\[
                  |a(z,\omega,\lambda)|\le C e^{C|\lambda|}.          \tag{2}
\]
The spectral theorem gives \(\|R_D(\lambda)\|\le(\Im\lambda)^{-2}\) since the distance of \(\lambda^2\) to \([0,\infty)\) is at least \((\Im\lambda)^2\). Use the compact source formula above, the bound \(C(1+|\lambda|)^2 e^{C|\lambda|}\) on the incident cutoff source, and local elliptic estimates on a slightly larger annulus to bound the cutoff commutator. This proves (2).
* For each fixed small nonzero \(z\), the number of points, counted with reduced component multiplicities of intersection with that \(z\)-fiber, on the common **curve part** of
\[
              h(\lambda)U(\omega/z,\lambda)=
              h(-\lambda)U(\omega/z,-\lambda)=0                     \tag{3}
\]
in \(|\lambda|\le L\) is bounded by \(C(1+L)^b\) for absolute finite exponent \(b\) independent of \(z\). Constants may depend on the body. Here the curve part is formed in the two variables \(z,\lambda\).

We prove the second estimate in detail to avoid a global growth hypothesis on a chosen pole-clearing factor. Any curve in (3) is contained in
\[
         h(\lambda)h(-\lambda)
          -z^2(h(\lambda)a(z,\omega,\lambda))
                       (h(-\lambda)a(z,\omega,-\lambda))=0.           \tag{4}
\]
It has no component \(\lambda\) constant. For a fixed nonzero \(\lambda\), at least one of the two multipliers is nonzero, and (1) for that sign would equate a nonconstant exponential in \(1/z\) to a function holomorphic at zero after division by its outgoing factor. At zero frequency the incident term is one and the scattered term \(O(z)\). No component has \(z\) constant either, by evaluation at zero frequency for \(\epsilon\) small. In particular every such curve is also contained in the product equation using **any** local holomorphic denominators clearing \(a\) and its reflected frequency, by restriction to frequencies off their zeros and then analytic identity.

Here is a polynomial count using finite-dimensional determinants on disks. Fix a large radius \(L\ge2\). We produce on \(|\lambda|<2L\) a scalar denominator \(D_L(0)=1\), holomorphic with
\[
          |D_L(\lambda)|+|D_L(\lambda)a(z,\omega,\lambda)|
                                  \le \exp(C L^b)                     \tag{5}
\]
for a possibly enlarged finite \(b\), uniformly for \(|z|<\epsilon\). Use the Hilbert space of \(L^2\) exterior sources in a fixed sufficiently large ball, supported by zero extension. Let \(R_D(0)\) solve the decaying exterior Poisson problem with zero Dirichlet data. It maps these sources boundedly into \(H^2\) on bounded pieces up to the smooth boundary. For instance use the free Newton potential and harmonic boundary correction, or the homogeneous Dirichlet energy space by Sobolev and Lax–Milgram followed by local boundary regularity. The latter solution has a decaying harmonic expansion on the end, since it belongs to \(L^6\) there. Take smooth compact cutoffs \(\chi_1,\chi\) equal to one near the obstacle, with \(\chi=1\) near \(\operatorname{supp}\chi_1\), supported well inside the source ball. Put
\[
 \begin{split}
       Ff&=-\Delta((1-\chi_1)R_D(0)f),\\
       {\cal P}(\lambda) f
          &= \chi R_D(0)f+(1-\chi)R_0(\lambda)Ff ,
 \end{split}
\]
where the first expression is on all space by zero extension and \(R_0\) is the free outgoing kernel. \(F\) maps boundedly to free compact sources inside the same ball. At zero, \(R_0(0)Ff=(1-\chi_1)R_D(0)f\) by harmonic uniqueness. Thus \({\cal P}(0)=R_D(0)\). Direct differentiation gives
\[
      (-\Delta-\lambda^2){\cal P}(\lambda)=I+K(\lambda),\qquad
      K(\lambda)=-\lambda^2\chi R_D(0)
              +[-\Delta,1-\chi](R_0(\lambda)-R_0(0))F .             \tag{6}
\]
In particular \(K(0)=0\); this is a holomorphic compact operator on the indicated source space. On the frequency disk the norm of \(K\) and the local \(H^1\) operator norm of \({\cal P}\) on fixed bounded sets are at most \(\exp(C L)\), directly by the kernel and its integrable first derivative, or local elliptic regularity.

There is one orthogonal projection \(\Pi_L\) of rank at most \(C L^b\) with
\[
                     \|(1-\Pi_L)K(\lambda)\|\le1/2
                         \qquad(|\lambda|<2L).
\]
In the closed upper half-plane the cutoff free resolvent maps into local \(H^2\) with polynomial norm: its kernel is bounded in modulus by the Newton kernel, then use the equation and interior estimates. Consequently the corresponding terms of (6) have \(H^1\) norm on the bounded source region at most \(C(1+L)^b\). The same holds with \(-\lambda\) in that half-plane. A fixed polynomial-size range approximating this bounded \(H^1\) family within \(1/4\) in \(L^2\) is obtained by bounded Sobolev extension to a box and cell averages on a grid of sufficiently small inverse polynomial mesh, by Poincaré on the cells. For the remaining free resolvent difference in the lower half-plane, the kernel of \(R_0(\lambda)-R_0(-\lambda)\) is a constant times \(\sin(\lambda |x-y|)/|x-y|\). On our bounded sets its Taylor sum through \(C_1 L\) terms, with \(C_1\) sufficiently large, approximates this kernel and its first spatial derivatives with arbitrarily small fixed error uniformly on the disk. This follows from the factorial tail using bounded distances and the polynomial derivatives of \(|x-y|^{2j}\), including at zero. It is a polynomial in \(x\) of degree \(O(L)\). Include the range of these polynomials acted on by the fixed commutator in the projection space, allowing for the bounded \(F\). This proves the assertion with a common space for both half-planes. Exponents denoted \(b\) can be enlarged finitely throughout these estimates.

Factor
\[
       I+K=(I+\Pi_L K V^{-1}) V,\qquad V=I+(1-\Pi_L)K .
\]
Here \(V^{-1}\) is holomorphic of norm at most two. Use \(D_L\) equal to the determinant of the first factor on the range of \(\Pi_L\), so \(D_L(0)=1\). By the adjugate formula and the triangular blocks with identity on the quotient, \(D_L(I+K)^{-1}\) is holomorphic with norm \(\le\exp(C L^b)\) for some fixed \(b\). The determinant has the same bound. Apply \({\cal P}\) to this cleared inverse on \(f_\lambda\) in the cutoff formula, with the original source ball chosen to include all fixed cutoffs. This agrees with the physical formula after multiplying by \(D_L\) by uniqueness for real frequencies near zero and analytic identity. It bounds the cleared field in local \(H^1\) on the source annulus. The free volume representation now proves (5).

Replace \(h(\pm\lambda)\) by \(D_L(\pm\lambda)\) in (4). This holomorphic function is bounded by \(\exp(C L^b)\), and at \(\lambda=0\) has modulus at least \(1/2\) by the static bound, on shrinking the fixed \(\epsilon\). Thus Jensen's formula on a circle of radius between \(3L/2\) and \(2L\) gives the second estimate. A reduced common curve contributes at most the fiber multiplicities of this equation by local divisibility. This explains why the bound has no positive power of \(1/|z|\).

### Escape of the common curves and a logarithmic strip

Fix \(\omega\) as above. On the union \(\mathcal C\) of common curve components of (3), one has
\[
                            |\lambda|\to\infty\quad(z\to0).           \tag{7}
\]
Indeed a bounded sequence on such curves has a limit over a zero \(\lambda_*\) of \(h(\lambda)h(-\lambda)\) by (4), necessarily nonzero. Near this point (4) has finitely many local Puiseux branches \(\lambda=\lambda(w)\), \(z=w^q\), holomorphic at zero since the limiting fiber is isolated there. After shrinking, off \(z=0\) the reduced branches are smooth and separate locally, with possible holomorphic repetition removed. A common curve there must give the identity of (3) on an open part of one branch and hence throughout its punctured parameter disk. Use the sign with multiplier nonzero at \(\lambda_*\). Removing the outgoing factor gives \(e^{\mp i\beta\lambda(w)/w^q}\) equal to a holomorphic function through zero. Its essential singularity is impossible. This proves (7).

Write \(r=e^\xi=1/z,\ \xi=x+i y\) and work for \(x\) sufficiently large in a strip \(|y|\le\theta\), where \(\theta>0\) will be small. By (7) we use only \(|\lambda|>1\). On the curve, for \(\Im\lambda\ge1\), (1)–(3) and (2) give
\[
                    \beta\,\Im(\lambda e^\xi)\le C|\lambda|.
\]
For \(\Im\lambda\le-1\) use the same bound with \(-\lambda\). Replace \(\lambda\) by \(\kappa=\lambda\) or \(-\lambda\) chosen with nonnegative real part, and write \(\alpha=\arg\kappa\in[-\pi/2,\pi/2]\). The two bounds together say that for \(|\Im\kappa|\ge1\),
\[
                     \operatorname{sign}(\alpha)\sin(\alpha+y)
                                                        \le C e^{-x}.
\]
For \(|y|\le\theta<\pi/8\) this means \(\alpha\) is between \(0\) and \(-y\), up to errors \(O(e^{-x})\) at the endpoints. To handle \(|\Im\kappa|<1\) **with the same exponential accuracy in \(x\)** we give the additional estimate. For \(0<|\Im\kappa|<1\) the upper sign resolvent bound in (2) gains a factor at most \(C|\Im\kappa|^{-2}\), by the identical spectral proof. If \(|\Im\kappa|<e^{-x}\), then \(|\alpha|\le C e^{-x}\). Otherwise the additional logarithmic cost is at most \(2x+C\), giving an error \(O((1+x)e^{-x})\). Real \(\kappa\) causes no error. We conclude uniformly that
\[
          \min(0,y)-C(1+x)e^{-x}\le \arg(1/\kappa)
                          \le\max(0,y)+C(1+x)e^{-x}.                 \tag{8}
\]
In particular no imaginary-axis ambiguity remains.

Choose an even integer \(j>b+2\) and \(0<\theta<\pi/(8j)\). Form the sum over \(\mathcal C\) at \(z=e^{-\xi}\), with fiber multiplicities,
\[
                T(\xi)=\sum_{\lambda} e^{-j e^{-\xi/2}}\lambda^{-j}.  \tag{9}
\]
The polynomial counting estimate and (7) bound the absolute sum uniformly and give convergence to zero uniformly as \(x\to\infty\) in this strip. The sum is holomorphic also locally across the horizontal edges, using (7) in the punctured disk. Indeed at any base point separate all roots up to a large circle missing the fiber. On a sufficiently small base disk the finite sum inside is holomorphic by the Weierstrass trace formula, with the remainder uniformly small by the polynomial count. For clarity, this local approximation with possibly shrinking disks can be justified by the following distribution argument. On a fixed compact base disk away from \(z=0\), use a smooth cutoff in \(\lambda/L\), one up to \(L\), zero beyond \(2L\), with derivative \(O(1/L)\). The trace is a continuous sum, by finite local Weierstrass charts and continuity of symmetric sums. Its distributional \(\bar\partial\) arises only from the cutoff. We verify that this tends to zero.

On each such base disk the area of the reduced common curve in the product of the disk and \(|\lambda|\le 2L\), using the metric \(|dz|^2+|d\lambda|^2/L^2\), is \(O(L^b)\), increasing the fixed counting exponent \(b\) if necessary **before** choosing \(j\). Indeed (4) with a disk denominator \(D_{4L}\) yields a holomorphic defining multiple in the coordinates \(z,\lambda/L\) on the product \(|z|<\epsilon,\ |\lambda/L|<8\), with log modulus bounded above by \(C L^b\) and bounded below at the origin by a constant. The logarithm has \(L^1\) norm \(O(L^b)\) on compact subsets by the submean estimate for plurisubharmonic functions, or by integration over centered product circles whose mean is at least the origin value. By the Poincaré–Lelong formula and a fixed smooth nonnegative test cutoff equal to one on the desired compact set, this bounds the area of its zero divisor with multiplicities, hence of the reduced subcurve. In the scaled metric the cutoff derivative is bounded. Testing the \(\bar\partial\) of the pushed-down trace against a compactly supported base form, or integrating by parts on the curve normalization, now gives \(O(L^{b-j})\) from the transition annulus, since \(|\lambda^{-j}|\le L^{-j}\). There is no inner boundary term because the curve avoids zero there, and the holomorphic prefactor in (9) is bounded on the test chart. Thus the uniformly convergent traces give a holomorphic sum. The argument is local in the base coordinate, hence applies in \(\xi\).

Every nonempty summand in (9) has strictly positive real part by (8) and the chosen angle, since \(j\) is even and the additional argument in units of \(j\) is \(e^{-x/2}\sin(y/2)\). On the upper horizontal edge every term has strictly positive imaginary part and on the lower edge strictly negative imaginary part, by dominance over the error in (8). Thus
\[
           I(x)=\int_{-\theta}^{\theta}\Re T(x+i y)\,dy\ge0,\qquad
           I'(x)=\Im T(x+i\theta)-\Im T(x-i\theta)\ge0 .
\]
Uniform decay gives \(I(x)\to0\), hence there are no roots on those curves in this open strip. In fact there are no common curves anywhere in \(0<|z|<\epsilon\) after shrinking \(\epsilon\) if needed. As in the projection argument below, the supremum of \(-\log|\lambda|\) on the common curve fibers is subharmonic, with value \(-\infty\) on empty fibers, since at zero frequency (4) is nonzero on the disk. It is already \(-\infty\) on an open subset, so is identically so. The initial disk for this last conclusion can be chosen uniformly for the original angular patch by the zero-frequency estimate. The onset of the empty strip itself did not need to be uniform.

### No moving zero surface in space and frequency

Use spatial charts and real continuation chains of the appendix with the multiplier \(h\). The second family is the first with \(\lambda\) replaced by \(-\lambda\), using its own multiplier \(h(-\lambda)\). For real \(\lambda\) their real spatial zeros coincide, and the multiplied germs extend jointly on the charts being considered. The same holds on charts of the actual fluid independently of the path lemma.

We claim there is no common local hypersurface germ projecting dominantly onto the spatial coordinates on any of these charts. On a connected chart \(X\) take the closed analytic union of the codimension-one components of the simultaneous zero set in \(X\times\mathbb C\). Omit the zero set in \(X\) of the first function at frequency zero, a proper analytic subset by continuation back to the end. On the resulting connected domain the fiber supremum of \(-\log|\lambda|\) on this union is plurisubharmonic or identically minus infinity. Indeed fibers do not contain zero, are discrete, and the supremum is upper semicontinuous and locally bounded above by compactness in bounded parameter disks. At a maximizing root take the Weierstrass cluster there. The average of \(-\log|\lambda|\) over the cluster is pluriharmonic by the product of the roots, giving the submean inequality for the maximum. This also proves the one-variable version used above.

If there were a dominant common hypersurface on any chart, the supremum would not be identically minus infinity. Every nonempty open subchart would then contain a point with a root, projecting locally with an open image by Weierstrass. Propagate this observation backwards on each chain of overlaps to the physical end, and then to charts around any sufficiently distant real free-end patch. This contradicts the preceding conclusion on radial curves. Indeed a common hypersurface passing over a real point in the indicated end patch restricts, with \(\omega\) fixed there, to a nonunit equation in \(z,\lambda\), giving a common curve of (3). An identically vanishing restriction would force the whole radial product to be common zeros, impossible at zero frequency. Thus over a real open end patch the supremum would be minus infinity throughout, impossible by the totally real slice argument in the appendix.

It follows that on each chart the only common hypersurfaces are spatial ones independent of frequency. At a regular point of a reduced equation a nonzero frequency derivative would give a forbidden graph. Otherwise the frequency tangent preserves the regular locus locally, giving product patches, and identity in frequency and then on each irreducible germ gives vanishing for all frequencies there. At a simultaneous real zero which is not such a universal zero there is no common hypersurface germ. For positive real frequency neither spatial function is identically zero by continuation to infinity. Prepare both by Weierstrass in a real spatial axis of finite order for both. Their resultant is nonzero as a holomorphic germ in the remaining two spatial coordinates and frequency, since a common factor would give a common hypersurface. Exclude the discrete set where one chosen nonzero spatial Taylor coefficient of that resultant vanishes in frequency, locally. For every other frequency a smooth real open surface patch of simultaneous zeros in that neighborhood is impossible: its projection in the two base coordinates has finite fibers by preparation, hence rank two somewhere by the constant rank theorem, forcing vanishing of the resultant on an open real set and thus identically in the spatial base. Take a countable subcover of the nonuniversal points and countably many charts. Thus outside a countable set every real open zero patch in any of the charts vanishes at all real frequencies. On the physical fluid alone this conclusion requires no path exclusion.

### From patches to all competitors

Also exclude the polar set of the appended path lemma. Use the countable charts there for real paths, with rational real centers, and the end germs of \(A\). For a good frequency \(k_i\), take any body \(B_i\) realizing the same complete column and put \(G_i=G_{B_i}\). The whole family of \(A\) continues single-valuedly on \(G_i\), since this is true at \(k_i\) and the path lemma transfers all paths and all branch identities. One may first move together along the reference end to a point beyond any chosen bodies. On that exterior the member at \(k_i\) is the actual \(B_i\) field. Given two such bodies at possibly different good frequencies, the families agree on the unbounded common component \(E\). At each point of \(G_i\cap\partial E\), the smooth wall of \(B_j\) has a patch in \(G_i\) with its local fluid side in \(E\). There the continued member at \(k_j\) vanishes by its true trace. By stationarity on the continuation chart the member at \(k_i\) also vanishes. Use this in both directions, without identifying hidden chambers.

Every nonempty component \(W\) of \(G_i\setminus\bar E\) thus has a nonzero Dirichlet mode at \(k_i^2\) given by that true field. Its restriction belongs to \(H^1_0(W)\) by cutting off at small modulus: use a cutoff zero up to \(\epsilon\), one above \(2\epsilon\), with derivative bounded by \(2/\epsilon\), and use the bounded field and gradient up to the smooth own wall, continuity with zero traces at every frontier point, and dominated convergence. Nontriviality follows by continuation to infinity. Sobolev on zero extension and the energy identity give volume at least \(c k_i^{-3}\) with a universal constant.

For each positive integer \(N\), only countably many distinct bodies can occur at good frequencies at most \(N\). The set of pairs of their compact closed materials and compact walls is discrete in the product Hausdorff metric. Otherwise take a sequence of different such bodies converging in this metric to a member of the set. Outside any sufficiently small outward tubular enlargement of that smooth limiting solid the exterior is connected by collar isotopy and belongs to each pair's unbounded common exterior eventually. Compact subsets of the limiting open material lie inside the approximating materials eventually by positive clearance from the walls and convergence of the closed materials. Thus both omitted regions are in an arbitrarily thin fixed collar for late terms. This is impossible since distinct smooth one-sided solids have at least one open protrusion beyond the other's closure and thus a nonempty omitted component of volume at least \(c N^{-3}\). The compact-pair space is second countable by approximation with rational finite sets, proving countability.

For a fixed \(B\ne A\), take one nonempty omitted component of this pair. At any matching frequency the same trace and cutoff reasoning supplies a nonzero Dirichlet mode on this fixed bounded open set. Its spectrum is discrete by compact embedding of \(H^1_0\) by zero extension into a ball. Only countably many frequencies can therefore occur for this \(B\). Taking the countable union over the bodies and bounds \(N\) and adding the polar exclusion proves the assertion.

### Appended continuation argument



# One plane tests all spatial continuation paths and branch coincidences of a fixed smooth scatterer outside a pluripolar set

## Statement

For every solid \(H\) considered here, including every competitor, the original sound-soft problem means that \(H\) is a bounded nonempty connected open material with compact connected smooth embedded one-sided complete boundary and connected own exterior \(G_H=\mathbb R^3\setminus\bar H\). Its unique total satisfies
\[
 (\Delta+k^2)U_H=0\quad\text{in }G_H,\qquad
 U_H|_{\partial H}=0\quad\text{from the fluid},\qquad U_H=e^{ikd\cdot x}+s_H ,
\]
where \(s_H\) satisfies the outgoing Sommerfeld condition and \(s_H(R\omega)=e^{ikR}F_H(\omega;d)/(4\pi R)+O(R^{-2})\). Variations of the mathematical experiment use the same boundary and radiation conditions. No joint-fluid connectivity is required.

Fix any such reference \(A\) without an analyticity or genericity condition on its shape. Only the measurement for a single plane is given. We make a statement about which paths and branches this datum detects, not about the numerical values for other illuminations.

Use one of the following sets of parameters:
* all positive frequencies and real unit directions;
* all directions at **any one prescribed** \(k>0\);
* all positive frequencies for **any one prescribed** \(d\).

For each choice there is an exceptional set \(P_A\), locally pluripolar in its own complexified parameters. It has real parameter measure zero. For the last choice it is polar in frequency. The set may depend on the choice. Fix any experiment outside that exceptional set.

1. Consider the analytic total-field germ at a fixed real point on the free end, determined by the single full complex column and the given plane. Along **every** spatial path from there in \(\mathbb C^3\) on which this germ continues, the germs for **all** the parameters in the chosen set continue. For any two such paths with the same endpoint, equality of the two resulting germs for the one experiment implies equality for every parameter. Both assertions are equivalences if stated as a test against the entire family, since the experiment belongs to it. They include arbitrary real paths, paths through zeros and all sheets reachable from the specified germ. On each lifted chart there is joint holomorphic dependence, with continuation to all complexified parameters after multiplication by one scalar entire pole-clearing factor in frequency. This factor can be chosen nonzero on the entire real frequency axis. No finite complexity or prescribed list of paths is required.
2. For either choice allowing variation of direction, the conclusions include incident angular distributions of every finite order at each available positive frequency. For the full parameter choice they include **all exterior harmonic Dirichlet responses to harmonic polynomial incidence** at frequency zero, using decaying scattered solutions. The fixed-direction varying-frequency choice also includes the capacitary experiment with incident constant one at zero. Coincidence of branches always refers to the corresponding family member on the two paths.
3. In particular if any original \(B\) matches this one column, the entire indicated family for \(A\) admits single-valued continuation from the free end throughout \(G_B\). In any hidden common-fluid chamber, agreement of the physical fields of this experiment is equivalent to agreement throughout that chamber of the two continuations of every family member of \(A\), one via \(G_A\), one via \(G_B\). There is **no** assertion of a zero trace of the other family members on \(B\).
4. Simultaneously at all real centers, the smallest exterior-ball continuation radii read from this one column equal the suprema of those radii for the family, allowing the auxiliary incidences of item 2 in the suprema. In particular the profile of radii for a fixed solid is the same outside a locally pluripolar exception in the chosen parameters. Likewise, for every connected real open set containing the end, single-valued continuation from infinity for this one experiment is equivalent to single-valued continuation for the whole family there.

This is conditional on the stated parameter exclusion, which is not imposed in the original CB problem. The result does not prove that one of the two obstacles in a hypothetical collision can be treated as generic at the prescribed experiment.

## Proof

### A continuation lemma for holomorphic families

Let \(M\) be a connected second countable complex manifold on which every bounded-above plurisubharmonic function is constant (allow also the identically minus infinity function). Consider a scalar function jointly holomorphic on \(M\times V\), with \(V\) a connected spatial neighborhood in complex Euclidean space, with a fixed spatial base point. We show that outside one locally pluripolar set of parameters, the corresponding spatial germ tests all continuable paths and all germ coincidences for the entire family.

First work at a point \(z_0\) of any already constructed common spatial chart, with a polydisk of fixed radius \(r_0>0\) there for **all** parameters and joint holomorphy. Take the homogeneous Taylor polynomials \(P_j(\lambda,h)\) of degree \(j\) in \(h=z-z_0\), with parameter \(\lambda\in M\). Put
\[
         u_j(\lambda)=j^{-1}\log\max_{\|h\|_\infty\le1}
                              |P_j(\lambda,h)|,\qquad j\ge1 ,
\]
with \(\log 0=-\infty\). These are plurisubharmonic by the submean inequality for a maximizing vector and upper semicontinuity. Cauchy estimates on compact parameter neighborhoods give local uniform upper bounds and
\[
             \limsup_j u_j \ \le\ -\log r_0
\]
locally in the sense of upper regularization of the limiting tails. Indeed for every smaller radius \(r\) one has \(u_j\le-\log r+(\log C)/j\) on each compact neighborhood by one-variable Cauchy along \(h\).

Let \(w_N=(\sup_{j\ge N}u_j)^*\) be the upper semicontinuous regularization. By the plurisubharmonic envelope theorem and the Bedford–Taylor theorem that negligible sets are pluripolar (e.g. Błocki, Theorem 3.1.2, https://academicweb.nd.edu/~jdiller/teaching/archive/spring11_80380/blocki1.pdf ), \(w_N\) is plurisubharmonic and equals the unregularized supremum off a locally pluripolar set. An identically minus infinity tail is harmless. These are local statements on coordinate balls, and we use the usual countable-union property of locally pluripolar sets there. The decreasing limit is plurisubharmonic or identically minus infinity and bounded above by \(-\log r_0\), so is a constant \(w\) on \(M\). Thus everywhere
\[
                       \limsup_j u_j\le w ,
\]
with equality off one locally pluripolar set. For every \(b>w\) and compact parameter set, all tails are eventually bounded by \(b\) there, by compactness and the decreasing upper semicontinuous \(w_N\). This also works for every finite \(b\) when \(w=-\infty\). Consequently the series converges normally jointly on \(M\) times the open polydisk of radius \(R=\exp(-w)\), possibly infinite, on all compact subsets. Off the exception this is the exact polydisk Taylor radius. Indeed any holomorphic extension to a larger concentric polydisk would contradict the Taylor growth formula by Cauchy's estimate. In particular the disk for all parameters extends as far as the disk for one parameter off the exception.

Now choose the initial common polydisk about the base point small enough to lie in \(V\). At every point with rational real and imaginary coordinates in that disk apply the preceding step. Make a new chart for each rational radius less than its common Taylor radius, keeping the history of the chart even when two polydisks intersect. Repeat over all finite generations. This is a countable collection with a countable union of exceptions. For every pair of charts with nonempty intersection, either the jointly holomorphic functions agree on the intersection for all parameters, or the set of parameters at which their spatial functions agree on it is contained in a proper analytic zero set. Indeed choose a fixed point of the intersection at which the difference is not identically zero in the parameter. Exclude those zero sets too. Polydisk intersections are connected, so agreement of spatial germs anywhere in one suffices.

This construction sees every path of the one tested member outside the resulting exception. For details, a continuation along a compact path interval is represented by successive spatial functions on finitely many open neighborhoods of successive subarcs, agreeing near their successive transition points. Subdivide further so that each subarc has diameter much smaller than its distance to the complement of its representing neighborhood, which is possible by compactness and uniform continuity. Starting with the initial chart, take a rational center in it arbitrarily near the initial path point in the overlap of agreement. The tested member has its Taylor disk there at least up to the distance to the complement of the next representing neighborhood. Hence a rational radius large enough to contain the subarc with margin, and small enough to stay in that neighborhood, occurs in the next generation. The chart agrees with the tested function along that subarc by Taylor identity. At its endpoint repeat using a nearby rational center in the overlap of agreement. This yields a simultaneous continuation through the final point. The same procedure for a second path uses the comparison of endpoint charts already made, and detects germ equality. This proves the lemma. All arguments concern spatial analytic elements, without global single-valued assumptions.

### An entire parameter space for the physical germ

Use \(M=\mathbb C\times\mathcal Q\), \(\mathcal Q=\{d\in\mathbb C^3:d\cdot d=1\}\), or \(\mathcal Q\) or \(\mathbb C\) for the two restricted choices. These have the Liouville property of the lemma. On each complex frequency line this follows by the subharmonic Liouville theorem. On the smooth connected affine quadric use the complex rotation flows \(d\mapsto\exp(tS)d\) for arbitrary complex skew-symmetric matrices \(S\), entire in \(t\in\mathbb C\). A bounded-above plurisubharmonic function is constant along each flow. The tangent vectors span since for \(b\cdot d=0\) one can use \(S=b d^t-d b^t\). The flow orbits are therefore open and the quadric is connected, so constancy follows.

We give details of the fixed spatial neighborhood for these unbounded parameter spaces. On the true wall use the outgoing kernel \(\Phi_k(x,y)=e^{ik|x-y|}/(4\pi|x-y|)\), with the Laplace kernel at zero, and take the combined double layer minus \(i\) times the single layer, using the normal into the fluid. The exterior trace is \(\tfrac12 I+K_k-i S_k\) in the usual double and single layer notation. On a smooth compact surface the last two terms are compact on continuous densities and depend holomorphically in operator norm on all complex \(k\). For instance off the diagonal this is immediate, and both kernels are bounded on compact frequency sets by \(C/|x-y|\) on the surface, using the quadratic vanishing of the normal chord for the double layer. Uniform smallness of the deleted diagonal part gives the assertions by approximation. We use the classical smooth-surface layer jump formulas and elliptic regularity for the Dirichlet problem. For the homogeneous integral equation the density is smooth by the order-minus-one smoothing of the two surface operators on a smooth surface, or by the standard weakly singular layer bootstrap. At real nonzero \(k\) the zero exterior trace gives a zero exterior field by uniqueness, with incoming uniqueness at negative \(k\), and at zero use decay and harmonic uniqueness. The interior trace is then minus the density and the interior normal derivative is \(i\) times that trace by the jump formulas. The imaginary part of Green's identity gives zero interior trace, so the density vanishes. The Fredholm alternative gives invertibility at every real \(k\), including zero.

By analytic Fredholm theory the inverse is meromorphic in the whole frequency plane with poles in a discrete set, of finite order at each pole. Choose an entire multiplier \(h(k)\) by the Weierstrass product theorem with zeros precisely there, of sufficient orders. It is nonzero on the real axis. The boundary data \(-e^{ikd\cdot y}\) are jointly holomorphic with values in continuous functions on the wall. Thus the densities multiplied by \(h(k)\) are jointly holomorphic on all \(M\). Near any fixed real free-end point, the complex distance roots to the whole wall have single-valued determinations positive on the real part of a sufficiently small common polydisk. The integral, plus the multiplied incident term, gives the required joint holomorphic function there. This works without any bound on the growth of the inverse as \(k\) tends to complex infinity. The physical parameter spaces are maximally totally real analytic submanifolds of these complex parameter spaces. Locally pluripolar sets meet them in measure zero. One can see this by straightening such a submanifold by holomorphic coordinates, then using one-variable polarity on real intervals and induction by slices: if a plurisubharmonic function is \(-\infty\) on a set of positive real measure, a positive measure of real base slices have positive length, hence are identically \(-\infty\) in the last complex variable; then for each fixed last complex coordinate apply induction. Use a countable local cover.

Apply the lemma and divide by \(h(k)\) at the real parameters. This proves item 1. In fact the multiplied family on the continued charts still satisfies the corresponding Helmholtz equation by analytic identity. Adding or subtracting an entire incident field does not affect paths or agreement of branches of any particular member.

### Auxiliary solutions and competitors

A distribution on the compact real sphere may act on the holomorphic family in direction on every common chart at any available real frequency, by derivative estimates on compact sets. The resulting continuations agree on all required overlaps and start as the true linear scattering response by the integral equation. For the full parameter choice let \(Y_m\) be any spherical harmonic of degree \(m\). Integrate the incidence with density \(Y_m(d)\) and take the coefficient of \(k^m\) at zero. This gives a nonzero constant multiple of the solid harmonic \(|x|^mY_m(\hat x)\) for \(Y_m\ne0\), by the spherical plane expansion or the harmonic addition formula. All lower coefficients vanish by orthogonality. The density of this integrated scattering solution likewise vanishes through degree \(m-1\) since the inverse is holomorphic at zero. Thus its coefficient of degree \(m\) is precisely the decaying Laplace scattered solution for that harmonic polynomial incidence, with the same constant multiple, directly by the zero-frequency layer formula. These coefficients exist on every continued chart by joint holomorphy and \(h(0)\ne0\). Harmonic polynomials are sums of such solid harmonics. For a fixed direction evaluation at zero directly gives the constant incidence. This proves item 2.

If \(B\) gives the tested column, the germ continues single-valuedly through \(G_B\) by Rellich and the true solution there. Every path in that connected open set from the free end has a spatial analytic continuation by interior analyticity. If needed, move the base point to a larger real radius along the fixed free end of \(A\), beyond both bodies, using that same initial path in all comparisons. The lemma gives the continuation of the entire family on \(G_B\) and path independence, since the tested germ has both properties. In any component of \(G_A\cap G_B\) compare paths through the two exteriors to an interior point. Apply the coincidence statement and unique continuation on that component. There is no use of connectivity of the common fluid. The same reasoning applies to every connected open set containing the end, including each strict exterior of a closed ball, even if chosen after the experiment. The infimum of the radii of these exteriors agrees with the supremum of the family infima: first the tested member belongs to the family, and every radius strictly larger than its infimum works simultaneously by restriction and the lemma. This proves items 3 and 4.

