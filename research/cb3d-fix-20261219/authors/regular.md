# Retaining active real corrections on the chosen physical box

## Lemma. Regular calibration for a prescribed finite block

### Statement

In the preceding finite realization one can achieve a center at zero of the prescribed finite block where the derivative onto that block is surjective by real shape motions supported in a web disk. A small perturbation is made as part of the initial selection, before freezing the center for the infinite sequence of tests. It may be carried out by one additional finite spherical-polynomial displacement in the analytic housing chart, transported into a collar. Strict margins, including a positive lower bound for the residual and the linear separation bound on any preselected bounded family of the ambient velocities of (P6), persist with arbitrarily small loss.

### Proof

Use the compact set of physical geometries at the auxiliary degree zeros $D=0$. Every width here is positive with a uniform positive lower bound at the fixed scale. A common open disk of the housing web remains untouched by the finite set of mouth neighborhoods: take these sufficiently small at the layout step (the moving points follow finitely many short arcs). A smaller disk has a material collar disjoint from all other wall pieces uniformly. Families on the positive parameter interior are smooth in their physical parameters by construction. Perturb all members simultaneously by one ambient deformation of the housing supported in its collar. Use the original auxiliary equations $D$ as parameter equations even after this step. They are no longer claims of exact retuning of new modes. One needs only continuity of the true field in the deformation to keep the strict approximation on that compact set and the degree on the product.

Fix a true configuration in this set and a nonzero row $\lambda\in F$. The graph $\Gamma$ and material $A$ are smooth and separated. Write $J$ for the graph area factor, $q$ for the actual inner pressure, $\mu=(1-ib)\bar e$ as before. Since $\lambda$ has zero mean, its observation of a derivative is
\[
     \int_\Sigma\lambda\Im(\mu V_X)\,dS
          =\Re\int_{\Gamma} f V_X\,dS,\qquad
                   f=-i\lambda\mu/J
\]
with the understood transport. Use a bilinear outgoing Green single layer $W$ of $A$ on $\Gamma$ with this density. Its conormal $P$ on the inner wall is smooth. Hence stationarity on all real speeds on the disk gives $\Re(Pq)=0$ there. On a subdisk with $q\ne0$, $P=i a\bar q$ with smooth real $a$.

In this application the sources of the adjoint are on a whole closed surface, so an argument from isolated poles cannot exclude constant $a$. Instead suppose it is constant on some subdisk. Zero Cauchy continuation gives $W=i a\bar U$ throughout the connected shell, where $U=U_A[p]$. In fact the shell is connected by the collar argument in Lemma 1. The single layer is continuous through the graph, outgoing outside. Its interior-minus-exterior normal jump gives
\[
               f=i a(\partial_{\nu_\Gamma}\bar U
                              -\Lambda_\Gamma^+\bar U|_\Gamma).
\]
Multiplying by $i e$, taking real parts and integrating on the graph gives
\[
       0=\int_\Sigma\lambda
       =-a\int_{\Gamma}\Re\left[e(\partial_{\nu_\Gamma}\bar U
                                  -\Lambda_\Gamma^+\bar U|_\Gamma)\right].
\]
The last integral is strictly positive for the sufficiently small tube tolerance in the construction. Indeed the first term converges uniformly after pullback to $|q_0|$, and the graph trace of $U$ tends to zero in $H^1$ with the $C^2$ tube error. The exterior Dirichlet-to-Neumann maps are uniformly bounded $H^{1/2}\to H^{-1/2}$ for these graphs by truncated variational pullback, and the transported $e$ has bounded $H^{1/2}$ norm. This only needs an integrated estimate. Thus $a=0$, which would give $f=0$ and $\lambda=0$. No such subdisk exists.

As in (S2), the row Hessian for real shape motions on the open disk now has infinite rank. For clarity, differentiating the outer graph evaluation contributes the first trace projection of the second field plus products involving the first fields and their first spatial derivatives at the graph. The latter have smooth kernels on the inner disk product, even for an $L^2$ row, by positive separation. The second field from disjoint speeds has precisely the kernel (S2), now with $P=\partial_\nu W$, $q=q_A$ and $\Lambda_A^+$. Both the phase of $q$ and $a$ are nonconstant on every smaller disk where $q\ne0$. The same quadratic coefficient and inverse-distance singularity apply. Smooth changes of chart contribute only diagonal terms or smooth kernels. In particular for a fixed linear extension of a supported graph displacement in a collar, disjoint disk supports can be given disjoint ambient supports; composition with an affine base normal graph gives exactly the normal factors in (S2).

For the common perturbation use displacement at the base parallel, extended with a fixed transverse cutoff so the same web change is made for all members. Use a tubular coordinate chart of the base parallel including the current housing graph. On the selected disk the derivative in these coordinates realizes all normal speeds supported there, up to a strictly positive multiplier. The second derivative in these chart directions gives the Hessian just tested, up to local terms. Approximation by finite spherical polynomials in the smooth topology again preserves each finite rank witness, now at fixed positive widths. For the entire compact parameter set including unit rows of $F$, if a row derivative on the disk does not vanish, it stays nonzero on a neighborhood. At the remaining points, use the Hessian argument on **disk-supported test directions** and vary the housing in polynomial directions. More explicitly, allow the disk tests as auxiliary smooth graph increments in the same coordinates. At a stationary point differentiate the derivative on a finite number of such tests in the polynomial directions. The mixed matrix has as large a nonsingular minor as desired. The test directions remain supported on the web for nearby perturbations. Taking more tests than the dimension of all physical parameters plus the unit row sphere, the finite-slice argument in the jet lemma eliminates stationarity on the entire compact set by an arbitrarily small single polynomial perturbation. One may work on open neighborhoods of the compact set in the finite parameter charts. No differentiability of the auxiliary tuning equations or their zero sets is needed. If $F=0$ no rank assertion is needed.

Choose this perturbation small enough to retain all strict physical tolerances. The compact-set product degree argument therefore still gives a zero of the prescribed block. For the estimate (P6), compare responses using the original velocities transported by the ambient map. At fixed scale and for speeds in a bounded $C^2$ ball, the changes of the differentiated physical residuals tend to zero uniformly over the compact parameter set. This follows by differentiating the truncated variational form on each of finitely many fixed charts, using convergence of coefficients and first derivatives in operator norm, then the separated interior estimates on the tube. It applies to any fixed bounded-budget velocity system selected before perturbation. The full gap is also stable by forward continuity. This argument does not transfer an unbounded velocity family by continuity, nor does it assert that the surrogate atomic coefficients of a deformed body still solve the old finite system.
