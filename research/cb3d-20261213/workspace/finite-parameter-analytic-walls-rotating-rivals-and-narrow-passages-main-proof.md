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

