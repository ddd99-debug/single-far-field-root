# Research and source audit

## 1. A real repair to the initial fixed-plane proposal

The initial proposal was to constrain the compressed symmetric matrix B
to annihilate the fixed e_x,e_y plane, then use c(epsilon)=c_0+epsilon c_1
to match the desired W_1. That last step is not justified for a general
c_1 with a third component: once the third cluster eigenvalue leaves one,
that component does not stay in the kernel.

PROOF.md Section 6 retains this limitation explicitly and repairs it:
compute c_1 BEFORE solving the nonlinear equations from the difference
between W_1 and the Eulerian derivative of a fixed Riesz frame. Then
constrain B to annihilate the prescribed analytic plane spanned by
Re(c_0+epsilon c_1), Im(c_0+epsilon c_1). The plane rotation changes no
first matrix derivative because B(0)=0. There remain exactly five real
conditions and the same invertible inner-quadratic derivative.

This is a correction of an exploratory argument, not a native failure.
No failed numerical calculation or verifier rejection occurred.

## 2. Primary source actually read

Ahmad El Soufi and Said Ilias, "Domain deformations and eigenvalues of the
Dirichlet Laplacian in a Riemannian manifold", arXiv:0705.1263v1
(9 May 2007), https://arxiv.org/pdf/0705.1263 .

The relevant complete proofs actually read via the primary PDF were
Corollary 2.1 (printed pp.5--6), Lemma 3.1 (pp.7--8), and Lemma 3.2
(pp.9--10), with Proposition 2.1's preceding calculation. They justify
the domain-pullback context and the multiple-eigenvalue Hadamard form.
They concern analytic one-parameter deformations; this packet does not
infer simultaneous multi-parameter eigenvector diagonalization from them.
The new proof constructs its cluster projection and frame directly.

The source's fixed-volume critical-domain results are not used.
No article text, complete PDF, extracted paper, or page image is exported
in this directory. The mathematical statement and its proof here are
the author's independent derivation, with precise source locators.

## 3. Analytic boundary continuation was not silently imported

The publisher PDF URL for Morrey--Nirenberg (1957),
https://onlinelibrary.wiley.com/doi/pdf/10.1002/cpa.3160100204 ,
redirected to an abstract/metadata HTML page in the actual web call.
That was not a successful full-proof read. A Toth/Zelditch primary PDF
was opened while checking a possible alternative locator, but it was
not fully examined and is not used as a premise.

Accordingly the theorem makes the proved annular statement: smooth up
to both boundaries, spatially analytic in the open annulus, analytic
parameter dependence after pullback. It does not claim an additional
uniform external analytic collar on the basis of those incomplete
retrievals. The exact annular result needs no such continuation.

## 4. Retained seed proofs, with precise incident convention

The complete canonical first-order source was read, including its
infinite matrix equation, whole tail argument and polar trace formulas.
Its field W_p=p+V_p is not the interpolation derivative. The M47 proof
identifies the latter as W_1=W_p-U_0. The new theorem consistently matches
W_1, hence the plane-minus-base tangent.

The entire finite-order M48 proof was read in the preceding bounded
comparison and supplies, in particular, the actual factorial estimates
that give an inward collar for the canonical outgoing first coefficient.
The spectral isolation needed here is also reconstructed in Section 2,
not taken from a verdict.

The complete M48 verification input contains the full first-order
proof, finite code/certificate, M47 construction and finite-order
regularity proof. The source manifest identifies these carrying bytes.
No source certificate or native verifier was rerun in this task.

## 5. One harmless failed path lookup

A targeted read attempted
continuation_008/third_order_attack/SOURCE_MANIFEST.json,
which does not exist. The shell returned a path-not-found error.
The mathematical source was available and had already been read;
the present manifest is generated directly from the actual source paths.
No missing file is used as evidence, and no old file was created or changed.

## 6. Scope of the new result

This is an exact local realization at a bounded annular eigenproblem,
not another finite Taylor truncation. Its successful analytic IFT has
finite-dimensional unknowns and an explicitly invertible derivative;
it is not a Frechet IFT inference.

It does not decide globally entire illumination, outgoing continuation,
the Borel/flat-to-exact exploration, or the original fixed-plane problem.
The local field, despite its exact two zero boundaries, has not been
identified with a globally physical scattering solution.

No new numerical test, native process, Git operation, installation,
Goal/B action, publication, or recursive worker was used.

