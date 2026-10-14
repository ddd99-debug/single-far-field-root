## Source appendix for the whole N09 submission

This appendix supplies precise standard-source statements and applicability
checks for the unchanged N08 argument in §§1–10. It changes none of the
statement's hypotheses or conclusions. Historical AUTHOR_UNVERIFIED and
no-submission prose describes preparation; only the native terminal receipt
and graph determine acceptance. MAIN22–28, N07, and review opinions are not
mathematical premises. References in the preserved body to author comparison
files identify provenance or failed-inference discussions, not omitted
proof obligations.

### Accepted interfaces and direct edges

The direct predecessors are exactly ddd197d425ff2446,
a47c11bc04d476f2, and ccec61f8b1a236b2.

- ddd197d425ff2446, assertion A and proof §§0–4, gives the canonical
  residual, E intersection T_a={0}, bounded phase representative, literal
  all-H¹ source and weighted embedding, compact H^-1 potential, the
  symmetric outgoing Green integral, special continuous representative,
  source-defined conormals, and the complete signed reduced inverse.
  Its assertions B–D and proof §11 supply the global cost and original
  inner-plane return. No new global-minimizer bound is inferred.
- a47c11bc04d476f2, assertions 1 and 5 and proof §§0.3,9.1–9.3, supplies
  both original layer identities, the complete amplitude/nodal/two-wall
  distribution, and energy completeness of the entire real Dirichlet
  basis. The function mu=rho a here is not its positive-part measure.
- ccec61f8b1a236b2, proof §§0.1–0.2,0.5 and the Green-symmetry argument
  in §2, supplies trace/lift, own-fluid interior and boundary regularity,
  continuation, the complete outgoing exterior map, Green symmetry,
  far-field mapping, and the FF4 convention. Its shape-variation results
  are not used.

In proof §9, explicitly,
Q(v,w)=integral_Omega(grad v dot grad conjugate(w)-k²v conjugate(w)).
Pi_E is the L²(Omega) orthogonal projection onto the entire E.
R_D is the compatible reduced inverse with all coefficients
F(e_n)/(lambda_n-k²), n notin I_E, as in (9.5). Any norm on the
finite-dimensional E can serve as ||.||_E.

### Direct standard input G2015: inverse coordinates

Janko Gravner, *Notes on inverse functions*, Math 125B, Winter 2015,
Theorem 1 and proof on pp.1–4:
https://www.math.ucdavis.edu/~gravner/MAT125B/materials/inv.pdf .

For an open A subset R^n, a C^r map F:A->R^n (r>=1), and
det DF(x_0)!=0, there are open neighborhoods on which F is bijective
with C^r inverse; D(F^-1)(F(x))=(DF(x))^-1.

Here F(s,y)=(s,Re U(X(s,y)),Im U(X(s,y))) is smooth on an open
fluid chart, and its derivative on the arc has determinant det D(s).
Compactness and the positive minimum singular value of D give uniform
smaller chart sizes and bounds. Applying the finite-r statement for
each r gives the smooth Xi used in (2.1). Its inverse identities are
differentiated directly. The printed implicit-derivative formula (6)
in Theorem 3 is unused; the missing minus sign recorded in the source
audit is not imported.

### Direct standard input HPDE2014: local calculus and approximation

John K. Hunter, *Notes on Partial Differential Equations*, revision
18 June 2014:
https://www.math.ucdavis.edu/~hunter/pdes/pde_notes.pdf .

The used statements, with their original locations, are:

- Theorem 1.27, pp.10–11: a C^m function on a ball equals its Taylor
  polynomial of degree m-1 plus a remainder bounded by
  C|h|^m sup_{|alpha|=m}|partial^alpha f| on the segment.
- Theorem 1.28, pp.11–12: standard mollification is smooth and converges
  in L^p_loc for 1<=p<infinity.
- Theorems 1.29 and 1.31, p.12: a compactly contained open set admits
  a smooth compact cutoff; a finite open cover of a compact set admits
  a subordinate smooth partition.
- Theorem 1.44, p.17: for a C¹ diffeomorphism F,
  integral_{F(O)} h=integral_O h(F(x))|det DF(x)| for nonnegative
  measurable or integrable h.
- Theorem 3.19, p.55: mollification commutes with existing weak
  derivatives. Together with 1.28 this approximates H¹ locally.
- Theorem 1.46, pp.17–18: for a bounded C¹ domain and C¹ field X,
  integral div X=integral_boundary X dot n.

Application checks: all Taylor operations in §§2–4 and 6 act on the
smooth U, g, coordinate maps, or separated kernels, never on phi_a.
Circle mollification uses periodic charts and only finite p.
Smooth cutoffs and compact exhaustions cover the phase submersion
set; at each exhaustion the finite partitions suffice, and monotone
exhaustion retains all components. Absolute determinants are used for
both orientations. In (6.3), compact support of chi permits local H¹
approximation of w; at fixed epsilon every multiplier is smooth.
The current test in §1 is supported away from zeros and both walls,
where all vector fields are smooth. No material continuation is made.

### Direct standard input HMT2011: integration and Hilbert completion

John K. Hunter, *Notes on Measure Theory* (2011):
https://www.math.ucdavis.edu/~hunter/measure_theory/measure_notes.pdf .

The precise used forms are:

- Theorem 4.24, p.49, with §4.6, p.50: measurable f_j->f a.e. and
  |f_j|<=g in L¹ imply convergence of integrals; complex functions
  are treated by real and imaginary parts.
- Theorems 5.18 and 5.21, pp.61–62: on sigma-finite product measure
  spaces (also completed Euclidean Lebesgue spaces), an integrable
  complex function has equal iterated integrals; finiteness of an
  iterated absolute integral is sufficient.
- Theorem 6.27, p.75: for finite positive measures nu<<mu there exists
  a unique nonnegative density f in L¹(mu) with nu(A)=integral_A f dmu.
- Theorem 7.7, p.80: conjugate exponents 1<=p,p'<=infinity give
  ||fg||_1<=||f||_p||g||_{p'}.
- Theorems 7.8 and 7.10, pp.81–82: simple functions are dense in L^p,
  and L^p is complete, for 1<=p<=infinity.

Application checks: a dx, mu dx, the circle phase measures, nu_C,
and complete-wall area are finite. Euclidean chart measures are
sigma-finite. The absolute integrability and domination required in
each new use are proved in §§1–9: |grad U|² on shrinking sets in §1;
C/(|z|sqrt(t²+|z|²)) for moving curve derivatives in §4; the bounded
local matrix majorants in §§6–7; both positive kernel estimates (8.2);
the bounded integrated absolute wall kernel in (8.4); and the square
majorant C(1+|log R|)² against a dx in §9. The new weighted operators
are therefore not justified by unspecified principal values.

Differentiation under the integral in §4 follows directly from the
first item applied to difference quotients: their absolute values
are bounded by the supremum of the first s derivative on a compact
parameter interval. Iterate using the stated higher-derivative
majorants. No derivative falls on the bounded angular phase.

For completeness the elementary closed-subspace projection used in
§1 follows from the parallelogram identity: a distance-minimizing
sequence in a closed subspace is Cauchy, completeness gives its limit,
and variations along the subspace give orthogonality and uniqueness.
A finite-dimensional image is closed, giving the required T_a+E
decomposition. No disintegration theorem is required.

The circle-measure identification in §1 also has a direct test proof.
Every smooth periodic zero-mean function h is H' for a smooth periodic
H, so its integral against the pushforward is zero. A continuous
periodic test is uniformly approximated by periodic unit-mass
mollifiers: uniform continuity bounds the convolution error by its
modulus of continuity at the mollifier radius. Thus the same identity
holds on continuous tests and identifies the finite measure as kappa
dtheta. This verifies the Fourier-density step without importing an
additional approximation theorem.

### Exterior and spectral provenance inherited through the facts

S. N. Chandler-Wilde, I. G. Graham, S. Langdon and E. A. Spence,
*Numerical-asymptotic boundary integral methods in high-frequency
acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037, original repository PDF:
https://researchportal.bath.ac.uk/files/9253575/acta_numerica_final.pdf .

The source locations of the ccec61f8b1a236b2 interfaces are Appendix
A.2, pp.273–274; A.4, pp.279–281, (A.24),(A.27)–(A.29);
Theorem 2.10, p.106; Theorem 2.15 at s=0, pp.110–111;
Theorems 2.19–2.21, pp.116–117; Theorem 2.27 and Corollary 2.28,
pp.126–127; Theorem 2.31, p.129; and Lemmas 2.5–2.8, pp.105–106.
These are inherited source provenance, not extra unchecked premises.

In their used specialization, a compact smooth wall with connected
exterior has a unique outgoing solution for k>0 and H^{1/2} Dirichlet
data, with local H¹ and H^{-1/2} normal bounds; complete single and
double layers have the stated Sobolev mappings. Trace has a bounded
lift. Smooth outgoing fields have far fields and Rellich uniqueness.
The normal is material-to-fluid. Our FF4 field equals 4pi times the
paper's far field, yielding the mixed flux 2ik/(16pi²) in §9.

The actual two complete walls and connected own exteriors satisfy
these hypotheses. The line fields are only inserted after smooth
volume regularization. The rough source-defined shell normal uses
ddd197's all-H¹ functional, not a theorem assuming an L² Laplacian.
The original single-layer operator is never inverted at real frequency.

The inherited Hunter PDE locations are Theorem 2.10 and Corollary
2.11, pp.24–25 (analyticity/continuation); Theorem 3.49(1), pp.75–76
(compactness); Theorem 4.11, p.99 (Poisson energy-dual inverse);
Theorem 4.25, pp.108–109 (complete Dirichlet spectrum);
Theorems 4.30–4.31, pp.115–116 (smooth-wall regularity);
and Theorem 5.71 and Definition 5.74, pp.171–173 (Fourier/Sobolev
framework). Their exact needed statements and hypothesis checks
already occur in the three cited fact proofs. The new argument uses
those accepted interfaces, retaining the signed Helmholtz denominators.
No general H¹ curve trace, analytic physical wall, source-free shell
inverse at resonance, or real-frequency Fourier division is imported.

