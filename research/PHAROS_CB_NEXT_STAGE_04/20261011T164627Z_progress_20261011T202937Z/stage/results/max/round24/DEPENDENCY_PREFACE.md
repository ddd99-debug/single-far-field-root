# Proof and dependency packet

This is ONE whole proof of the preceding theorem. Sections 1–8 below reproduce
the complete author's N23 source body byte for byte, rather than selecting
fragments from it. Its historical author-status and no-submission lines describe
round23. The present round24 review concerns that ENTIRE body together with
the independently checked amplitude and phase-average derivation in Section 9.
The standard-dependency details in Section 0 are part of this proof. No
unverified main/operator note is a predecessor.

## 0. Established premises and standard analytic inputs

### 0.1 Exactly the accepted premises used

Fact ccec61f8b1a236b2 supplies the original common smooth closed-shell field,
its complete physical traces, and the stated outgoing exterior problem.
Fact e1a550f65eb9c368 is used ONLY for its expressly independent clause:
each connected component of {U!=0} in Omega contains a closed piecewise
smooth loop on which Im(dU/U) has integral 2pi m with integer m!=0.
Its extra local divisor hypotheses are not assumed.

Fact 184062570f94c998 is used ONLY in Section 9 for the interior zero geometry:
Z minus its regular real-hypersurface locus R is locally H^2-null, Z has
locally finite H^2 measure, and Z has zero volume. That fact gives no
physical-wall limit here. This proof obtains all amplitude wall limits
directly for the fixed smooth U.

Facts 4438cebb4584682f and 2abf707933a28273 are used solely for the exact
angular-hypothesis and source-preserving projection comparisons in Section 7.
They are not source-realization or physical-sign theorems. The occurrence
of d3f5f9ce49d040a2 in the preserved text is only a comparison of conventions;
the Green representation is derived directly there and no cap estimate or
conclusion of that fact is used. The same applies to historical N17 labels:
the short energy calculation is explicitly reproduced.

### 0.2 Positive distributions and continuous-test limits

The standard measure theorem used is: on a compact metric space K, each
positive real linear functional on C(K) is integration against a unique finite
positive Radon measure. Source: Terence Tao, *245B, Notes 12: Continuous
functions on locally compact Hausdorff spaces*, 2 March 2009, Theorem 24
(compact specialization), with Definition 8 and the full proof in Section 2:
https://terrytao.wordpress.com/2009/03/02/245b-notes-12-continuous-functions-on-locally-compact-hausdorff-spaces/
This theorem was located after native arXiv theorem search; the proof actually
read is this author's original source, not the unrelated model-theoretic
proofs returned by the index. No arXiv identifier is attributed to these notes.

Here is the precise application, avoiding any assumed subsequential
compactness. All approximating measures in Sections 2 and 9 lie in the
same compact closed ball K and have a common mass bound M. Their integrals
against smooth tests converge by the displayed distributional equations.
Therefore the limiting functional has |I(v)|<=M||v||_infinity and is
positive on nonnegative smooth v. A continuous function on K can be extended
continuously by radial retraction to K, multiplied by a cutoff, and uniformly
approximated near K by convolution. Nonnegative approximations can be used
for a nonnegative function. This gives a well-defined bounded positive
extension I to C(K). The cited theorem supplies the measure. Uniform
approximation with the same M then proves convergence against EVERY
continuous test along the full limit. Its support and mass follow by
tests vanishing on K and by a smooth test equal to one near K.
This argument also constructs the finite phase-average measure in Section 9.

### 0.3 Variational inverse and complete eigenbasis: exact hypotheses

The external spectral statement used is the following specialization:
on a bounded smooth open subset of R^3 the Dirichlet Laplacian has positive
eigenvalues tending to infinity, repeated with multiplicity, and a complete
real L^2 orthonormal eigenbasis in H_0^1. Source: John K. Hunter, *Notes on
Partial Differential Equations*, revision 18 June 2014, Section 4.10,
Theorem 4.25, printed pages 108–109, and its proof; the compactness and
self-adjointness argument is Theorem 4.23 on printed page 106.
The same source's Theorem 4.11 and Corollary 4.10, printed page 99, state
existence and uniqueness for -Delta u=ell in H_0^1 for ell in H^-1 on an
open set bounded in one direction, with the gradient Hilbert norm.
Original source: https://math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .
The full surrounding statements and proofs just identified were inspected
in the browser. Direct PDF download failed with TLS SSL_ERROR_SYSCALL;
a local full-PDF archive is not claimed. Native arXiv search returned a
related theorem in 0801.4893; it is not imported or cited as the proof read.

Here Omega is bounded with smooth complete boundary (two separated compact
walls), the coefficients are the identity matrix, and the zeroth-order
coefficient is zero. Thus symmetry, real coefficients and uniform ellipticity
hold. No spectral parameter k^2 is inverted, and no connectedness assumption
for simplicity of the first eigenvalue is needed. Positivity follows from
the zero Dirichlet energy; no first-eigenvalue simplicity is used.

For further precision the variational step can be checked directly.
Embed Omega in a slab of width L. Extend a compactly supported smooth u by
zero and integrate its derivative along the slab coordinate. Cauchy--Schwarz
and then Fubini give ||u||_2<=L||grad u||_2. Passing to the H_0^1 completion
proves norm equivalence and completeness of the gradient inner product.
The Hilbert representation principle says that every continuous real
functional ell has a unique vector z with (z,v)=ell(v). Its elementary
proof is as follows. For ell!=0 minimize the norm on the closed affine
set ell(v)=1. A minimizing sequence is Cauchy by the parallelogram identity;
its limit z_0 minimizes the norm. Differentiation of ||z_0+t w||^2 for
w in ker ell gives z_0 perpendicular to ker ell. Decomposing any v as
ell(v)z_0 plus a kernel vector gives z=z_0/||z_0||^2. The zero functional
has z=0. This proves both existence and uniqueness of G_D as used below,
and the same testing argument gives its boundedness.

The imported L^2 eigenbasis is also complete for the energy norm after
normalization e_j/sqrt(lambda_j): if u is energy-orthogonal to all e_j,
the weak eigen-equation gives lambda_j integral u e_j=0 for every j,
so L^2 completeness gives u=0. Thus this normalized family is an
orthonormal basis in H_0^1. The energy expansion of G_D Dv has coefficient
- integral v D e_j/sqrt(lambda_j). This proves exactly the full series
(5.6), its convergence and the retention of all eigenspaces.
The bottom Rayleigh inequality used in (5.5) follows from this same
basis: integral|grad u|^2>=lambda_1 integral|u|^2. Apply it separately
to Re U and Im U and use their Helmholtz energy equalities.

### 0.4 The local Green correction is constructed, not assumed

Here are details supporting (5.9) without importing a separate Green-kernel
theorem. Choose a closed ball B_0 strictly inside Omega and a larger ball
still strictly inside. Choose a smooth function chi on closure(Omega)
equal to one near both physical walls and zero on a neighborhood of the
larger ball. For y in a neighborhood of B_0 put
  F_y(x)=chi(x)Gamma_0(x-y),
  H_y=F_y-G_D(-Delta F_y).
F_y is smooth jointly in (x,y) there, since its singular center is cut off.
The second term has zero Dirichlet trace. Hence H_y has trace
Gamma_0(.-y) on the physical boundary and is distributionally harmonic
in Omega. Its dependence on y is smooth into H^1: differentiate F_y
and its smooth forcing in the bounded linear inverse.

Distributionally harmonic H^1 functions are smooth in an interior ball
by this direct argument. Mollify the function on a slightly larger ball;
the mollifications are smooth and harmonic. Their spherical averages
are constant in radius, by differentiation and the divergence theorem.
They therefore equal their convolution with every fixed smooth radial
unit-mass kernel of sufficiently small support. Passing to the distributional
limit yields the same equality for the original function. Convolution
makes it smooth, and differentiation of that fixed kernel bounds every
interior derivative by a constant times the local L^2 norm. Apply this
also to all y-derivatives of H_y. It proves joint smoothness and uniform
bounds on every mixed derivative on a smaller ball times itself.

Define G(x,y)=Gamma_0(x-y)-H_y(x). For a smooth source supported in B_0,
integration of G against the source gives a zero-trace H^1 solution of
the variational Poisson equation: the Newtonian term solves the source
equation, the H term is harmonic, and their traces cancel. Uniqueness
identifies this with G_D. Integration by parts against a test source
v supported in B_0 gives the off-diagonal kernel of -D G_D D as
D_xD_y G(x,y). Differentiating 1/(4pi|x-y|) gives exactly (5.9).
The Newtonian identity -Delta Gamma_0=delta follows by ordinary
integration by parts outside a radius-epsilon ball, whose normal flux
tends to one. Thus no global boundary regularity of a point-pole Green
function is assumed. The kernel is needed only between two disjoint
interior test supports.

The same mollification argument shows that the entire distributionally
harmonic difference used in (4.6) is a smooth harmonic function. The
mean-value identity and its decay make that difference zero.
All growth and continuity estimates for the actual measure potential
are explicitly in Section 4.

### 0.5 Literature boundary and reading limits

Caffarelli, Patrizi and Quitalo, *On a long range segregation model*,
arXiv:1505.05433v3, Lemma 8.5, printed pages 35–36, assumes that the
positivity set of its Lipschitz function has finite perimeter. Its
surrounding definitions and complete proof were reread in the exact
saved source. No such hypothesis is proved for E here, so that lemma
is NOT applied. The positive-part and amplitude classifications are
proved in this manuscript, using the measure representation in 0.2.

The source audit for the inherited abstract angular fact4438 is
stages/20261011T164627Z/delivery/dependencies/inherited_standard_sources/
4438cebb4584682f_EXTERNAL_SOURCE_AUDIT.md, with its index and review.
It is provenance for an already accepted predecessor, not new acceptance,
a fresh reconstruction, or a realization result. This manuscript does
not claim to be free of standard analytic inputs. Elementary
dominated convergence, Fubini, integration by parts, smooth implicit
coordinates and finite smooth boundary charts are used with their
bounds stated at the points of application.

--- BEGIN COMPLETE N23 SOURCE BODY ---

