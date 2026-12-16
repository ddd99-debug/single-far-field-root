# NWB51-4. Rigidity of exterior comparisons preserving the complete radiation power and the incident Green identity

This note is a further test of attempts to complete the critical-pressure comparison of NWB51-3. Use physical, ungauged variables on the fixed true outer wall $\Gamma=\partial B$. The operator $H$ maps angular densities to traces on $\Gamma$ of the entire Herglotz waves, $J$ gives their material-outward conormal there, $N$ is the true exterior outgoing Dirichlet-to-Neumann map and $D_0$ its far map with the FF4 convention. Write $Q=J-NH$ and $F=-D_0 H$. Use area measure on $S^2$. For the bilinear transpose let $P$ denote the **linear** antipodal reversal $(Pf)(\theta)=f(-\theta)$. Then
\[
 D_0=P Q^\top,\qquad H^*Q=D_0H=-F,\qquad
 \Im \langle v,Nv\rangle=c_0\|D_0v\|^2,\quad c_0=k/(16\pi^2).           \tag{1}
\]
These are the Green identity for all boundary values, its transpose using interior Green symmetry $H^\top J=J^\top H$, and outgoing flux.

Suppose an auxiliary exterior comparison $\widetilde N,\widetilde D_0$ satisfies all of the following:
* $\widetilde N$ is bilinearly symmetric and $\widetilde N-N$ compact $H^{1/2}\to H^{-1/2}$.
* With $\widetilde Q=J-\widetilde N H$, the full incidence Green identity $\widetilde D_0=P\widetilde Q^\top$ holds.
* Its radiation identity holds with the **unchanged** angular power on every trace:
\[
 \Im\langle v,\widetilde N v\rangle
     =c_0\|\widetilde D_0 v\|^2=c_0\|D_0v\|^2.
\]

Then there is a unitary $V$ on angular $L^2$ with
\[
  \widetilde D_0=V D_0,\qquad
  \widetilde Q=Q P V^\top P ,
 \quad V-I\text{ finite rank with real-analytic angular kernel}.          \tag{2}
\]
Consequently $\widetilde Q\delta_d=Q(\delta_d+\eta)$ for a real-analytic density $\eta$, with
\[
                 2\Re\eta(d)+\|\eta\|^2=0.                            \tag{3}
\]
In fact $\eta$ is a far transform of a compactly supported finite complex measure. The statement applies even at interior resonances of $B$ and with coincidences of angular eigenvalues.

## Proof

First $D_0$ has dense angular range. By (1) its adjoint nullspace would give a Herglotz wave whose total has zero conormal as well as zero trace. Exterior Cauchy uniqueness and entire outgoing uniqueness then force the density to vanish. Hence equality of the angular power norms gives an isometry $V$ on the whole space with $\widetilde D_0=V D_0$. Surjectivity will follow below.

For $\widetilde F=-\widetilde D_0H$ we have $H^*\widetilde Q=-\widetilde F$ by the same transpose calculation, using $\widetilde N^\top=\widetilde N$. Taking the imaginary part and using interior Green's identity on the entire incidence gives
\[
 \Im\widetilde F=c_0\widetilde F^*\widetilde F,\qquad
               \widetilde F^*\widetilde F=F^*F=:A .
\]
All equalities here are angular operator identities by polarization. The far operators are compact since $H$ has smooth kernel and the far maps are bounded on traces. Therefore $I+2ic_0\widetilde F$ is an isometry and is onto by Fredholm index zero. In particular $\widetilde F$ is normal, and likewise $F$ is normal.

The real parts of $F$ and $\widetilde F$ each have finite positive index. Indeed for an entire wave $u$ of density $g$,
\[
 -\Re\langle g,\widetilde F g\rangle
     =\int_B(|\nabla u|^2-k^2|u|^2)
                 -\Re\langle Hg,\widetilde N Hg\rangle .
\]
The volume integral is nonnegative on a subspace of finite codimension, by imposing orthogonality to the finitely many Neumann eigenfunctions in $B$ below $k^2$. The negative exterior term is likewise nonnegative after finitely many trace constraints: $-\widetilde N$ equals the harmonic interior lift conormal plus a compact operator by the common principal symbol argument of NSF50-1. The harmonic lift energy controls the $H^{1/2}$ norm modulo constants, and compact Hermitian perturbations admit nonnegativity outside a finite-dimensional subspace. Pull the trace constraints back by $H$. This proves the index claim for both operators.

Both operators preserve each eigenspace of $A$ by normality. Their imaginary parts are $c_0 A$. On an eigenspace of eigenvalue $s>0$ their real parts are self-adjoint with square $(s-c_0^2s^2)I$. Thus on all but finitely many positive eigenspaces both real parts are the same scalar $-\sqrt{s-c_0^2s^2}I$. Each positive eigenspace is finite dimensional. Moreover $\ker A$ is finite dimensional: if $Fg=0$ then $D_0$ injectivity gives $Hg=0$, and the Herglotz wave lies in the finite-dimensional interior Dirichlet eigenspace at $k^2$, with injective dependence on $g$ by continuation and Fourier uniqueness.

Now $V$ sends each positive eigenspace onto itself by $\widetilde F=VF$ since both far operators are invertible on that eigenspace. It is the identity there outside the finite exceptions. Its isometric restriction on the remaining $\ker A$ is onto that finite-dimensional space as well. Hence $V$ is unitary and $V-I$ has finite rank. Equation (2) follows by transposition.

For angular regularity, the range of $V-I$ equals the range of $(\widetilde D_0-D_0)$ by the density of $D_0$ and finite dimensionality. By the second comparison hypothesis, every vector in this range is of the form
\[
      -P H^\top(\widetilde N-N)v
\]
for a trace $v$. This is an angular far transform of a compactly supported distribution of order at most one, hence real analytic. It is also the transform of a finite compactly supported measure, as can be seen directly. take the outgoing free potential of the compact distribution, cut it off to zero near its support and retain it unchanged near infinity. Applying $-\Delta-k^2$ to the cut-off field gives a smooth compactly supported volume density producing the same far field. This last construction gives a volume measure inside a larger ball. Since $V-I$ is normal with finite rank, the ranges of $V-I$ and $(V-I)^*$ agree. The kernel of $V-I$ is a finite sum of products of such analytic functions and their conjugates. The same class is closed under conjugation and linear antipodal reversal. This proves the assertion about $\eta=(P V^\top P-I)\delta_d$. For (3), apply unitarity of $P V^\top P$ to smooth approximations to the atom, subtract the squared input norms and pass to the limit in the smooth differences.

## Consequences for the actual physics and the limits of the comparison

If the altered pressure $\widetilde Q\delta_d$ is the full outer conormal of any Dirichlet shell mode, then the **original unchanged** pair matches the illumination $\delta_d+\eta$. Indeed $Q(\delta_d+\eta)$ is that same conormal. Glue the corresponding exterior total of $B$ to the chamber mode by both traces. This is the unique exterior total for $A$ at that incidence. Thus these alterations cannot remove the belt correction from the actual R998 pair. That pair has no matching globally analytic correction in any direction. Even (3) alone rules out the attempt when the necessary correction is a nonzero smooth belt function vanishing at $d$.

In contrast, NWB51-3 retains power but drops the incident Green identity. Its comparison pressure on the seed balls cannot be repaired under all three hypotheses above: on concentric balls a matching illumination has only finitely many angular orders, by the high centrifugal barrier and the same radial independence as in NWB51-3. A point mass plus a smooth density cannot have finite spherical harmonic support.

The conserved object here is power for **all boundary traces of a fixed exterior**. No equality of that power between two different obstacles is inferred from one measured column. The theorem leaves open the actual case $V=I,\eta=0$ and consequently does not decide the conjecture.
