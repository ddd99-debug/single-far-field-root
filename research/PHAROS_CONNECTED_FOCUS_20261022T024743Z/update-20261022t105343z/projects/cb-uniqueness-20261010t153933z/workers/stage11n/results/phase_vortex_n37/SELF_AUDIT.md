# N37 author self-audit

Status: AUTHOR_UNVERIFIED. A self-audit is not independent or native
verification. No fact_submit is authorized by the present TASK.

## Exact physical entry and domain

- The q in the proof is the fixed actual conormal of a finite positive
  width legal body from accepted 710f3a7e2925744b. Both real derivatives
  are independent at an actual zero. Using q as coordinates is justified
  by its real inverse function theorem; it does not assign a new source
  or use only the limiting transverse jet.
- The actual surface metric is retained via μ and J^flat. Reversing the
  original Jacobian orientation changes no positive-density formula.
  w0 is explicitly divergence-free; J itself is never asserted to have
  closed trajectories.
- Every division by q or J occurs on one fixed compact annulus where
  each has a positive lower bound. The graph is zero on the disk around
  the base zero and on the entire rest of the wall. The actual zero is
  stable nearby, but its precise position is not artificially pinned.
- The observer B and its whole collar are fixed. The source norm X
  contains both complete FF4 and a complex neighborhood of that whole
  collar. No weak or finitely sampled replacement is used.

## Compact support, compatibility and positivity tests

The divergence solution was checked directly in coordinates:
the radial derivative supplies f-η0A_r and the angular derivative
supplies η0A_r. The angular primitive is periodic exactly when
∫r dS=0. At the two radial edges the primitive has value zero because
its total integrand has integral A_r-A_r. Smooth extension follows
from global smoothness and fixed support of r. The constructed vector
has no extra cut, boundary flux or unmentioned moment condition.

The symmetric lift was checked by multiplying (2.5) by J: its second
and third J-parallel terms cancel, leaving V_r. The positive baseline
has quadratic form (v·b)²/(b·J)+|P_Jv|², which vanishes only at v=0.
Perturbations are confined to χ=1. A sufficiently small C0 norm
therefore controls both signs; no claim of positivity from an
unbounded derivative norm is needed. Larger r use a finite increase
of the baseline, not subtraction of two fields.

An intentional countertest explains why the vortex matters. If arg q
were a single-valued real ψ near the entire compact support, the test
against ψ would give ∫J·KJ/|q|²=0 for any balanced K≥0. Positive
definiteness would fail. This does not apply on the full winding
annulus; trying to cut the annulus to one phase chart would reintroduce
that obstruction. The packet retains the whole annular circulation.

## Finite phases, degeneracy and cross terms

An arbitrary smooth PSD tensor need not have a smooth scalar square
root decomposition with the desired phases at its zero set. The proof
does not use that assertion. It writes K=χ²S with S uniformly positive
definite near suppχ, represents S using three strictly positive smooth
coefficients on each of finitely many patches, and puts the fixed χ
and squared partition factors into the amplitudes. This pays smooth
vanishing at the support edge.

The three rank-one tensors span the real symmetric 2×2 tensors by an
invertible congruence of the three 120-degree directions. Their
strictly positive coefficients persist for the stated C0 ball. The
phase list can be fixed throughout that ball, and scaling the baseline
covers any fixed larger r. The number of carriers is finite, but
their envelopes are functions; this is not another finite-matrix
surjectivity claim.

Collision countertest: if φ1=φ2, the true effective tensor of
a1 cos(Nφ1)+a2 cos(Nφ2) is (a1+a2)²Q(φ1), not
(a1²+a2²)Q(φ1). Diagonal additivity would be false. The construction
explicitly prevents every ± collision by the separated gradient
magnitudes (3.2). All mixed phases on overlaps are nonstationary.
The order-minus-one expansion gives O(N^(-2)) remainder; its leading
cross integrals gain another 1/N by nonstationary integration. A
finite sum remains O(N^(-2)), hence O(N^(-1)) after normalization.

Compensator countertest: replacing g(h1+h2) by g(h1)+g(h2) deletes
2Hh1h2 and the two complete h1Λ(qh2), h2Λ(qh1) terms. The new proof
uses the total h in the exact g formula. The radiative imaginary
operator is retained in that formula and only its smoothing tested
contribution is estimated afterward.

The three factors in the final coefficient were checked: exact
skew-transposition contributes 1/2, real cosine averaging contributes
1/2, the boundary second derivative contributes 2i, and the physical
Taylor coefficient contributes 1/2. The result is i/4 with sign
div(K_r^sJ)=s r, as in (8.4).

## Strong norm, source scale and full nonlinear physics

Both observation families have uniformly smooth boundary-source
kernels on the fixed complex compact sets. Applying the weak
commutator estimate to this family gives the full X result, not an
inference from weak far-field convergence. No source analyticity or
analyticity of the observer wall is assumed.

Multiphase W_N positivity is separately paid. The L² profile average
has a positive limit because the covariance is positive on a nonempty
annulus; all cross averages vanish. Since q is nonzero on the support,
the boundary datum is nonzero. Full outgoing injectivity then makes
each X norm positive. Taking the MAX of the two norms gives a common
positive ε_N and bounds each normalized first derivative by t_N.

The fixed weak operator keeps the complete mass and metric, full
outer DtN and original coefficient-one load. Its analytic C¹ Taylor
bound supplies all actual higher-order response. The separate mixed
Hessian terms are t³N⁵ and t⁴N⁸, not a fixed-N little-o term. At the
chosen amplitude they and the C¹-cubic term are bounded after
normalization by C t_NN⁶. Each sign is an actual single graph relative
to D; no signed difference of two graphs is labeled a physical
negative motion.

All fixed C^m seminorms tend to zero. Ambient diffeomorphism preserves
the complete material, boundary and own exterior, including all
connectedness conditions. The observer and its positive gap are
preserved at every sufficiently large finite N. Its connected shell
is also an ambient image because the extension is identity near B.

## Rate and endpoint stress-tests

The positive m_N is superalgebraically small with constants dependent
on each fixed configuration and derivative order. No lower rate,
monotonicity or effective inverse law N(ε) appears. The input C0 ball
only controls positivity and a fixed finite phase choice; it does not
bound all higher amplitude derivatives or yield a uniform X rate for
all smooth r in that ball.

The normalized geometry LOWER bound was derived from the actual
L² profile average and t_NN³→0. It is not inferred from a large upper
bound. Thus ||ρ_N||_L²/ε_N≥cN/t_N→∞ for these sequences. This rules
out relabeling this construction as an O(ε) physical right inverse.
It does not prove that every alternative construction or summable
iteration is impossible.

The target class is exactly the image of supported real zero-area-mean
r under (i/4)E_D[r/conj(q)]. There is no assertion that an actual
complete observer mismatch, or its phase component, lies in that
class or its closure. Nor is a lower controllability estimate supplied.
The exact first-derivative image distinction is separate from closure.
If B moves, its full h_B(q_B+Λ_Bf) first derivative survives.

Sphere countertest: choose a fixed enclosing sphere (or a sufficiently
small strong analytic graph) as B. The response construction still
works, but accepted c9b870abbc056ca4 rules out any distinct exact
same-p partner at that B. Thus no automatic exact-root conclusion
follows from the two signs. No new general N/X, cavity transmission,
topological closure or original CB counterpair result is claimed.

## Evidence decision

The self-audit found no remaining carrying gap in the bounded candidate
as stated. That judgment is author advice, not acceptance. The new
circulation, zero-mean range, finite phases and nonlinear realization
should be reviewed as one complete object; no easy algebraic pieces
are split into new facts. Main retains the gate and all downstream
task decisions. The old C127 result and its original reviews remain
credited only at their exact scope.
