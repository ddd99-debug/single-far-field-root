# Dependency boundary of C135 packet 001

Frozen author candidate. Only STATEMENT_PACKET_001.md and PROOF_PACKET_001.md define the object to review. Prior checkpoints are provenance, not premises. No native acceptance is inherited and no external mathematical verification was dispatched by the author.

## Hypotheses and sources

The geometry conventions, outgoing kernel, E, E_ent, H and the original target are taken from the fully read fixed input data/c135.md, sections 2--3. The present theorem deliberately constructs auxiliary order-one angular distributions; it does not substitute them for the original plane-wave target. C134 A1 motivates the question but no claim from its unaccepted author proof is a dependency. Pharos ddd197 and 84ae are not used as mathematical premises.

## Internal dependency order

1. Compact sphere distributions can be applied to the exponential and differentiated in x. This produces entire tempered Helmholtz fields. Proof: PROOF_PACKET_001 section 1, using the finite-order definition and the locally convergent exponential series.
2. Sphere area is preserved by rotations; distributional differentiation has the specified minus sign. The exact transform is H X_j=R_j H. Derived in section 1, not imported by convention.
3. H[1/(4pi)]=sin(kR)/(kR). Integrate in the polar coordinate omega dot x/R from -1 to 1; differentiate to obtain the l=1 field. Used in section 2.
4. Axis quotient extension: for smooth axisymmetric M, M_r/r has the smooth extension integral_0^1 M_(x_1x_1)(t x_1,x_2,z)dt, with a C^m bound by C^(m+2). Proved in section 2. No singular-axis PDE theorem is imported.
5. Compact C^m cap convergence, proved by the explicit monomial/exponential estimate in section 3.
6. The two simple roots and complete zero graphs, proved in section 4 by trigonometric monotonicity, a uniform radial derivative bound, difference quotients and induction. No unproved common-nodal-surface existence theorem is used.
7. Standard Green identity: for smooth functions on a bounded smooth domain, integral(u Delta v-v Delta u)=integral_boundary(u partial_n v-v partial_n u). This is the divergence theorem applied to u grad v-v grad u. With L Phi=-delta and zero f trace it gives (8); the pole is handled by a shrinking sphere. Entire traces and all derivatives are smooth here, so no weak-conormal extension is needed.
8. Zero Sobolev trace for a smooth function vanishing on a smooth wall implies H^1_0 membership. Here it follows directly by collar cutoffs and O(distance) vanishing, followed by interior smoothing.
9. Entire Helmholtz functions are analytic and continuation from an open set is unique. For the constructed functions this follows from their convergent exponential representation; uniqueness of arbitrary entire Helmholtz continuations uses constant-coefficient elliptic analyticity. Alternatively uniqueness of the angular profile among H transforms follows by Fourier inversion as detailed in section 5. No extension of a physical field through material is used.
10. Exterior homogeneous outgoing Dirichlet uniqueness on a connected smooth exterior at real k>0. Its needed argument is recorded in section 5: imaginary flux, outgoing spherical expansion, then continuation. This only identifies the explicit zero-scattered solution as the actual unique solution; construction of that solution is direct and independent of a boundary inverse.
11. Independence of point-derivative distributions, proved by arbitrary first jets at d in section 6. The conclusion is modulo all smooth profiles and also modulo additional zeroth-order atoms.
12. The exact nonzero current and the failure of lowering operations are direct differentiations in section 7.

The elementary analytic framework in items 7--10 is disclosed, not a hidden theorem containing the target. No paper theorem, arXiv claim, Pharos node-energy bound, shell simplicity assumption, positivity of a smoothing kernel, or finite-dimensional regularity upgrade is imported.

## What the external reviewer should check

- The sign H(X_j mu)=R_j Hmu and the factor i/(2k).
- The common factor is real and smooth through the full axis; convergence is for V itself.
- One sufficiently small positive epsilon is fixed before defining K; both fields use the same two complete zero walls.
- Both layer sources come from the same field and the material-normal signs match the shell signs.
- The singular distributions are of order one; they cannot be replaced by ordinary point masses in the conclusion.
- The nonzero current has both zero wall Cauchy traces but is not presumed to satisfy a homogeneous scalar/vector Helmholtz equation.

## Exact effect on the main chain

This removes two overstrong mechanisms: universal rank one of the entire singular quotient, and current-Cauchy uniqueness based only on the displayed conservation/trace facts. It supplies neither the order-zero rank bound nor the pure-delta coset obstruction. T_rank, T_N, general N, X, CB and SC retain their prior unresolved status. Global literature novelty is not certified; the scoped difference from the supplied inputs is an actual order-one compatible two-field construction, rather than a scalar cap example or an abstract smoothing operator.
