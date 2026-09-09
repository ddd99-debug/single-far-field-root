# Regularity audit: exact weak equation and exterior specialization

Run: `20260909T072120Z_1d2715097039`; supporting `AUDIT_RH` report. The complete source-reading and eigenfunction applicability record is in `APPLICABILITY_AUDIT.md`, with machine-readable detail in `reference_check.json`.

**Conclusion:** the imported regularity input is applicable. The submitted proof has no error from this input. A bounded caveat about an intermediate display in the source is resolved explicitly below.

## Source-display caveat and complete second-order correction

The proof of [Leon Simon, *Lectures on PDE*, Lecture 9, Theorem 1](https://math.stanford.edu/~lms/lecs-on-pde.pdf), printed pp. 88–90, was read in full along with its relevant dependencies; its main pages were also rendered and visually checked. Printed p. 90 has typographical omissions in the displayed difference-quotient equation, and the following estimate suppresses coefficient-commutator terms. The following is the exact equation needed in the present second-order specialization.

Work in a flattened half-ball, with `u in H^1`, zero trace on the flat boundary, and

`-partial_i(a_ij partial_j u)+c u=f`.

Here the real smooth principal matrix is uniformly positive, coefficients and their required derivatives are bounded on smaller charts, and `f` is smooth (zero for the eigenfunction specialization). Let `e_t` be tangential, `delta_h u(x)=(u(x+h e_t)-u(x))/h`, and `a^h(x)=a(x+h e_t)`, with the same convention for `c`. For any admissible test `eta` supported away from the curved chart boundary, the exact weak equation is

`integral a_ij^h partial_j(delta_h u) partial_i(conjugate(eta)) + c^h delta_h u conjugate(eta)`

`= integral delta_h f conjugate(eta) - (delta_h a_ij) partial_j u partial_i(conjugate(eta)) - (delta_h c) u conjugate(eta)`.

Summation over `i,j` and integration over the appropriate smaller half-ball are understood. This follows by subtracting the weak equations at the two tangential translates; the product identity is `delta_h(a partial_j u)=a^h partial_j(delta_h u)+(delta_h a)partial_j u`. Tangential translation preserves zero flat-boundary trace, so cutoff multiples of `delta_h u` are valid energy tests.

Uniform ellipticity and the cutoff energy estimate give

`||delta_h u||_(H^1,smaller) <= C (||delta_h u||_(L^2,larger) + ||u||_(H^1,larger) + ||delta_h f||_(L^2,larger))`.

The coefficient terms have exactly the displayed `H^1` control because their difference quotients are bounded independently of `h`. The first term is bounded by the existing tangential derivative of `u`; for smooth `f`, the last term is bounded by its first derivative. Weak compactness therefore supplies the tangential derivative in `H^1`. Iteration controls higher tangential derivatives, retaining the lower-order commutators at every stage. The original cutoff estimate controls the initial local `H^1` norm by the local `L^2` norm and forcing norm.

The coefficient of the pure second normal derivative is bounded away from zero. The equation therefore recovers the missing normal derivatives in distributions. At each fixed total order, differentiate and induct on the number of normal differentiations: the other highest-order derivatives have fewer normal differentiations, and differentiated-coefficient terms contain lower derivatives of `u`. This gives every integer Sobolev order. Thus the source's omitted display terms do not represent an omitted mathematical hypothesis or an invalid regularity inference in the submitted proof.

## Eigenfunctions and the exact source convention

Take the source's operator-order parameter `m=1`, `a_(e_i,e_j)=delta_ij`, `a_(0,0)=k^2`, all other coefficients zero, and `f_beta=0`. Its overall factor `(-1)^m` yields precisely `-Delta u-k^2u=0`. Principal coercivity holds with constant one. The smooth boundary and coefficients satisfy the theorem for every regularity index. A finite boundary/interior cover and Sobolev embedding give `C^infinity` up to the boundary. Complex eigenfunctions follow by applying the real argument to real and imaginary parts.

This supplies both the boundary quotient in section 5 and the `H^2` operator-domain membership needed after multiplication by `x_v` in section 7. It requires no non-eigenvalue condition.

## Local exterior solution after smooth trace lifting

Use the standard weak exterior Dirichlet solution, with local `H^1` regularity up to the smooth obstacle boundary; the parent audits the exterior existence theorem supplying this initial energy-space membership. Let its boundary datum be smooth. In a boundary chart choose a smooth lifting `r` of that datum and put `z=u-r`. Then `z` has zero trace, is locally `H^1`, and satisfies `(-Delta-k^2)z=-(-Delta-k^2)r`, whose right-hand side is smooth.

Remark (2) preceding the source's theorem proof explicitly permits the local zero-trace version: cutoff multiples must lie in `H_0^1` on the chart. It therefore applies to `z` without any global integrability assumption on the exterior solution. The theorem gives local smoothness to the boundary; adding `r` gives the same regularity for `u`. In particular it supplies the `C^1` boundary regularity needed for boundary traces and Green identities. For a sound-soft total field the trace is already zero, so no lifting is needed. For its scattered part, the negative smooth incident trace is lifted.

This reasoning relies on the exterior theorem's initial local `H^1` solution class. It does not infer that premise solely from `C^2` in the interior and continuity on the closure. It removes the regularity concern for smooth-data energy-space exterior solutions, without changing the assertion for arbitrary continuous boundary data or claiming an entire Helmholtz extension.

No issue from this input remains open. Supporting handoff status: `CHECKPOINT`; the parent retains the full-run verdict.
