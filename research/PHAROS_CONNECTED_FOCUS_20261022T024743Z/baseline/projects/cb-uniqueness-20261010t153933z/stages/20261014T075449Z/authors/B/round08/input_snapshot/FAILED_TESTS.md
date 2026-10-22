# B06 tests and exact scope of failure

Author stage11r2b, round06. All new conclusions are AUTHOR_UNVERIFIED.
No physical counterpair, radius, root, donor, or material search was run.

1. **Delete the n+2 state with two smooth finite adjoints.** The complete
   adjoint last equation is T_(n+2)^*beta=0. Two smooth beta components
   have zero Wronskian at the endpoint, including accumulating components.
   Their endpoint observation matrix therefore has rank at most one.
   Proof Sections 2--4 retain the cosine-defect correction and every lower
   derivative. This specified smooth elimination cannot retain the two
   original moments. Singular adjoints and other source mechanisms are
   not declared impossible.

2. **Use the old homogeneous raw successor with the actual lower source.**
   Its C_(n+2) representative differs from the first-wall convention by
   -nT_nA/[2(n+1)]. The entire induced residual is D_(n+2) of this term.
   Correcting the row adds D_(n+2)F_n/[2(n+2)] to the lower load. Deleting
   it would incorrectly remove lower-state derivatives, including F_n''.
   The corrected row is printed in proof (2.11).

3. **Differentiate the current and treat both differentiated phases as
   homogeneous Dirichlet solutions.** The complete curved PDE commutator
   is -div(A_metric,t grad)-V_metric,t. The differentiated wall traces
   are -f_(1,t)W_Y and f_(2,t)W_X, and the exact physical cutoff source
   contains the interface term in proof (6.2). Retaining all terms gives
   the derivative of the original conservation law or the forced equation
   (5.4), not another homogeneous row. This dependence is proved for the
   full actual source, rather than diagnosed by an unpaid symbol.

4. **Infer smallness of the whole paired source determinant from lower
   flatness.** The reconstructed original moments have nonzero coefficient
   n^2 I_n J_n w_0. The exact annular source carries them. No such upper
   estimate is obtained. This is an unproved implication, not a claim
   that every possible paired estimate is false. The stronger old B04
   full-norm estimate is not repeated as a premise.

5. **Expect radiation positivity to produce the opposite bound.** The
   alternate comparison was executed using smooth angular adjoints and
   the entire four-wall-pair sinc kernel. It gives a POSITIVE exact
   limiting determinant and the matching two radiation scales. Appendix A
   keeps all successor terms and isolates a forced quadratic spherical
   harmonic. Positivity gives a necessary radiation cost, not an upper
   bound from lower conormal data. The complete complementary original
   source and f_R cancel it exactly; their cancellation has not been
   proved impossible.

The regular two-row elimination and differentiated-current implementation
are finished tests with the limitations stated above. The full-source
endpoint mechanism remains unresolved. A materially different outgoing
source comparison was completed in Sections 7--9 and Appendix A, rather
than ending after the first unpaid term. It yields a necessary source
restriction but no scoped pair exclusion in this round.
