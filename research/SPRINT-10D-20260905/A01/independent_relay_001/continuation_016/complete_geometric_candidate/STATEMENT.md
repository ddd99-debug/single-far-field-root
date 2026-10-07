# Complete C016 scoped geometric and physical normal-trace candidate

The original problem remains UNRESOLVED. All the following numbered local/scoped claims are asserted as candidates for fresh independent verification. None claims unrestricted uniqueness or a distinct exact same-far-field pair.

# Part 1: boundary_finite_order

# Boundary finite order for a one-sided smooth Helmholtz solution

Let k be real and let p belong to a relatively open C-infinity hypersurface
patch Gamma in R^3. In a neighborhood of p, let D lie on exactly one side
of Gamma, with Gamma as its boundary there. Let u be complex valued,
C-infinity up to Gamma from that side, and satisfy

    (Delta + k^2) u = 0 in D,       u = 0 on Gamma.

Assume the germ of u on the D side at p is nonzero: u is not identically
zero on D intersected with any sufficiently small neighborhood of p.
Then some finite-order one-sided Cartesian derivative of u at p is nonzero.
Equivalently, u cannot have all its boundary jets equal to zero at p.

The nonzero-germ assumption follows if u is nontrivial on the connected
component of D incident to this boundary patch. It does not follow from
nontriviality on an unrelated component of a disconnected set. No
connectedness of an obstacle is added or required; the condition concerns
the solution component adjoining the chosen boundary point.

A quantitative intermediate statement is proved. Choose a nonzero real
component a of u, lift it to the harmonic function exp(k t) a(x) in four
dimensions, use boundary normal coordinates, and reflect the transformed
function oddly across the coordinate boundary. Denote the real reflected
function by V and its reflected divergence-form coefficient matrix by A,
normalized so A(0)=I. With m=4, define

    mu(z) = z dot A(z) z / |z|^2,
    H(r) = integral over |z|=r of mu V^2,
    D(r) = integral over |z|<r of grad V dot A grad V,
    N(r) = r D(r) / H(r).

For a sufficiently small fixed R, these quantities are finite, H(r)>0,
and N(r)>0 for 0<r<=R. There is a finite coefficient-dependent constant C
such that, putting M=exp(C R)N(R),

    H(r) >= exp(-C R) H(R) (r/R)^(m-1+2M),   0<r<=R.

The constant C can be enlarged between its appearances. The finite M
depends on this particular solution and patch. No uniform vanishing-order
bound over a varying family of solutions or boundaries is asserted.

PROOF.md gives the coordinate map, coefficient regularity, weak reflection,
complete Euclidean Rellich/frequency argument, and the contradiction with
flat jets. It also identifies the exact standard source interface:
Kenig--Zhao, arXiv:2102.07281v1, Section 3, Proposition 3.10 and Corollary
3.28. The needed special-case frequency argument is proved here, rather
than imported through an unexamined interior-SUCP theorem.

This statement does not assert that the first normal derivative is
nonzero at every boundary point. It provides neither two-domain jet
matching, a crossing-angle restriction, obstacle uniqueness, nor a new
native verifier or Lean result. The original fixed-plane-wave inverse
problem is unchanged.


# Part 2: transverse_intersection

# Candidate: angle rigidity at exposed smooth transverse intersections

Status: CANDIDATE, not yet independently verified. Original goal UNRESOLVED.
Device A, C016, configured GPT-6 Astra / ultra; backend UNVERIFIED.

Fix the original real k>0, d in S² and the same coefficient-one incident
plane wave p(x)=exp(ik d·x). Let D1,D2 be any two original admissible obstacles:
bounded open sets in R³ with C∞ one-sided boundaries and connected individual
exteriors Gj=R³\closure(Dj). No connectivity of Dj or its boundary is added.
Let Uj=p+sj be their outgoing sound-soft total fields. Suppose their complete
complex far fields agree. Let E be the unbounded component of G1 intersection G2.

At any point a in boundary(E) intersection boundary(D1) intersection boundary(D2)
where the two outward unit normals are linearly independent, put
theta(a)=arccos(nu1(a)·nu2(a)) in (0,pi). Then:

1. The full one-sided Cartesian Taylor jets of U1 and U2 at a agree.
2. Their common first nonzero homogeneous Taylor term P_m is a nonzero complex
   harmonic polynomial of some finite degree m>=2, vanishing on both tangent
   planes through the origin.
3. theta(a)/pi is rational. If it is p/q in lowest terms, then 2<=q<=m.
4. theta is constant on every connected subset of the exposed transverse
   intersection set. This includes each connected exposed transverse arc.
5. For the fixed hypothetical pair, there is a finite integer M such that
   every such angle is p*pi/q with 2<=q<=M. In particular all these angles
   are uniformly separated from0 and pi. The entire exposed transverse
   intersection set is a compact smooth one-dimensional manifold without
   boundary, and hence a finite disjoint union of embedded circles (possibly
   empty). Each circle has constant rational angle. These circles cannot
   accumulate at a tangent contact or end by entering a bounded common-exterior
   cavity. M is solution-dependent; no estimate uniform over a full data fiber
   or recoverable from finite data is claimed.

Consequently, an exposed transverse intersection containing an irrational
angle or a connected arc with a nonconstant angle rules out equal far fields.
The hypotheses in this consequence describe a necessary condition for a
hypothetical pair; they do not restrict or replace the original target class.

No claim is made about nonexposed intersection points bordering only bounded
common-exterior cavities, tangent contacts, disjoint or nested boundaries,
or rational constant-angle configurations. No analytic continuation through
the missing common-interior sector is asserted. This candidate alone proves
neither the unrestricted uniqueness conjecture nor a physical counterexample.


# Part 3: genuine physical sound-soft ball normal trace

For every fixed k>0,d in S², the coefficient-one exp(ik x·d) scattering by the ball of radius a>0 satisfies |partial_nu U|>1/(1000a) at every boundary point when 0<ka<=9/14. The exact all-mode normal trace and infinite-tail estimates in the accompanying proof hold as stated. Numerical searches are diagnostic only, no absence statement at arbitrary ka is asserted.

# Unchanged original problem for quantifier context

# A fixed-incidence inverse obstacle problem

Fix the already specified real number k > 0 and direction d in S^2. Work in R^3.

An admissible obstacle is a bounded open set D with C-infinity boundary and connected exterior G_D = R^3 \ closure(D). Do not assume that D itself or its boundary is connected. There is no convexity, analyticity, star-shapedness, symmetry, nesting, diameter, spectral-multiplicity or finite-parameter restriction.

The incident field is exactly p_d(x) = exp(i k x dot d), with coefficient one. For each admissible D, let U_D = p_d + u_D^s be the physical sound-soft solution: (Delta + k^2)u_D^s = 0 in G_D, U_D = 0 on boundary(D), and u_D^s satisfies the outgoing Sommerfeld radiation condition. Use the same far-field normalization for every obstacle. The measured data are the full complex function U_D^infinity(hat_x; d, k) for every observation direction hat_x in S^2.

Resolve either of these exact alternatives:

A. For every admissible D1,D2 at these fixed k,d, equality of their full complex far-field functions implies D1 = D2.

B. Construct two distinct admissible D1,D2 for these same fixed k,d and this same coefficient-one plane wave with exactly identical full complex far fields.

A real-analytic counterexample is acceptable because it belongs to the stated smooth class. A theorem restricted to a special class is only a scoped result, not alternative A. Coordinate rotations or scaling may be auxiliary normalizations only if their exact transformation back to the fixed target, including incident amplitude and far-field equality, is proved.

No replacement by a different incident field, several incidences, several frequencies, arbitrary boundary data, near-field measurements, intensity-only data, approximate equality, finite-mode matching or floating-point residual is a terminal solution. Auxiliary models may be used to test a mechanism but must be labeled as auxiliary and not substituted for the physical problem.

## Independent research protocol

Use only this mathematical problem, the separately provided lane objective, public primary literature, and fresh work generated in this lane. Do not seek private project history or another lane's output. You may cite standard mathematical theorems with exact statements, hypotheses and justified instantiation; you need not reconstruct elementary foundations. Retrieval failure is missing evidence, not proof that the referenced theorem is false.

Identify up to three genuinely different mechanisms, not merely new names for equivalent formulations. Select one and make a substantive proof or counterexample attempt. For its critical implication H => C, independently try to satisfy H while violating C. Maintain a clear distinction between a proved intermediate lemma, a conjectural bridge, a heuristic and a numerical observation.

A success must provide an end-to-end dependency chain and all original admissibility checks. Otherwise record the strongest exact result actually justified and one explicit first unresolved implication. Specify which terminal assumptions that result still does not address. Do not replace an unresolved bridge by an extra assumption and label the terminal problem solved.

Run a fresh proof verifier on the normalized statement and actual proof. Its output is author-side evidence, not final certification. Freeze the pre-reveal candidate, public-source list, real verifier output, and execution provenance. Never fabricate a verifier run, theorem source, interval certificate, model identity, or completed formalization.
