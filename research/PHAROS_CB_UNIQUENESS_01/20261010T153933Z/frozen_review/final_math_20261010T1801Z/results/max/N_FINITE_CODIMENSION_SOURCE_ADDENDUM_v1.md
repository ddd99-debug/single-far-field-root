# Analytic and functional-analytic source addendum

This addendum forms part of the submitted proof. Its notation agrees with
the statement, except that the auxiliary volume domains and layer potentials
introduced here are explicitly local to this addendum. No internal project
fact is used. References to other audit reports are source-discovery records,
not mathematical dependencies.

## A. Exact additional primary source and exterior continuity

Source CWGLS2012: Simon N. Chandler-Wilde, Ivan G. Graham, Stephen Langdon,
and Euan A. Spence, *Numerical-asymptotic boundary integral methods in
high-frequency acoustic scattering*, Acta Numerica 21 (2012), 89–305,
DOI 10.1017/S0962492912000037. The inspected original is the full published
author/repository PDF archived as
literature/papers/ChandlerWilde_Graham_Langdon_Spence_2012.pdf, with its
existing text extraction. The author-hosted original is
https://people.bath.ac.uk/eas25/acta_numerica_final.pdf.
The archived copy includes a repository cover: printed page p is its
one-based PDF page p−87.

Here are the precise imported specializations, with their definitions and
locations. In this paragraph only, let O be a bounded Lipschitz open set
with connected exterior, Γ=∂O, and let n point out of O. Let
S_k q(x)=∫Γ Φ_k(x−y)q(y)dS_y and
D_k f(x)=∫Γ ∂_{n(y)}Φ_k(x−y)f(y)dS_y be the volume single- and
double-layer potentials. They are distinct from the scattering operators
S_j in the proposition. Their kernel is Φ_k=e^{ik|x−y|}/(4π|x−y|).

1. Theorem 2.10, printed p.106, together with the exterior problem (2.12)
   on p.105: for every k>0 and f∈H^{1/2}(Γ), there is a unique radiating
   Helmholtz solution w_f∈H¹ locally up to the full exterior boundary,
   smooth in the open exterior, with trace f. Its normal trace is defined
   by the weak Green formula described below. The existence proof refers
   forward to Corollary 2.28; that corollary and the proof of Theorem 2.27
   were inspected on pp.126–127. They use a combined-potential argument,
   with no exclusion of interior Dirichlet eigenvalues.
2. Theorem 2.31, printed p.129, gives a bounded exterior Dirichlet-to-Neumann
   map N_ext:H^{1/2}(Γ)→H^{-1/2}(Γ), N_ext f=∂_n w_f. Its definition and
   derivation are on pp.128–129, equations (2.84)–(2.85). The proof uses
   combined-potential invertibility from Theorem 2.27, not invertibility
   of the real single-layer boundary operator. The boundedness assertion
   holds for every real k>0.
3. Theorem 2.21 and equation (2.48), printed p.117, give
   w_f=D_k f−S_k N_ext f in the exterior. The surrounding proof derives
   it from Green representation on a truncated exterior and the radiation
   condition. Theorem 2.15, printed p.110, at s=0 states the bounded maps
   χS_k:H^{-1/2}(Γ)→H¹(R³) and
   χD_k:H^{1/2}(Γ)→H¹(O) and H¹(R³\closure(O)), for a smooth compact
   cutoff χ equal to one near closure(O). Consequently for every bounded
   truncation K of the exterior, with its boundary collar included,

       ||w_f||_{H¹(K)} ≤ C_K ||f||_{H^{1/2}(Γ)}.

   This last inequality is a consequence of the displayed representation
   and the two bounded potential maps, not a quotation of an unstated
   clause of AG2020 Lemma 2.1. It supplies all exterior continuous dependence
   used in proof §§1,2,5,9 and avoids needing to assert closure of a
   radiation-condition graph without specifying its topology.
4. On sets a positive distance from Γ the differentiated potential kernels
   are smooth, with uniformly bounded Sobolev norms as functions of y.
   Differentiation of the duality integrals therefore gives bounded maps
   f↦w_f into every fixed C^m norm on such sets. In particular P is
   bounded into H^s(Γ₊) for every fixed s. Compactness into H^{1/2}(Γ₊)
   follows from the Sobolev compact embedding explicitly recalled in CWGLS Theorem 2.27's proof, p.126,
   for H^t(Γ)→H^r(Γ), −1≤r<t≤1; taking t=1,r=1/2 is sufficient.
5. Lemmas 2.5–2.8, printed pp.105–106, state the radiating far-field
   expansion and Rellich's zero-flux/zero-far-field uniqueness on the
   connected exterior. An entire radiating homogeneous Helmholtz solution
   is zero: its interior Green identity on a ball makes the imaginary
   outgoing flux zero, Lemma 2.8 makes it zero outside the ball, and
   interior continuation makes it zero everywhere. Interior analyticity
   and continuation are explicitly used in the proof of Theorem 2.4,
   p.104. Only the connected-domain conclusion is used here. The far-field
   normalization in CWGLS is e^{ikr}/r; thus its far field equals our
   FF4 far field divided by 4π. Vanishing is invariant under that factor.

Every geometry used here is a full original smooth bounded obstacle with
connected exterior. The exterior estimates do not require a nontrapping,
star-shaped, simply connected, or nonresonant interior. They are estimates
at the fixed k, with constants allowed to depend on that k and the domain.
The source refers to McLean, Costabel, and Colton–Kress for some foundational
potential and trace theorems. Their uninspected book/paper proofs are not
claimed as directly read; the exact published statements actually used
above were read in CWGLS itself.

## B. Trace, duality, weak normal traces, and local regularity

CWGLS Appendix A.4, printed p.279, equation (A.24) and the paragraphs
following it: on a Lipschitz boundary Γ, H^{-s}(Γ) realizes the continuous
sesquilinear dual of H^s(Γ), |s|≤1, via the extension of
∫Γ q conjugate(f). The map γ:H¹(O)→H^{1/2}(Γ) is bounded and has a
bounded linear right inverse L:H^{1/2}(Γ)→H¹(O). These are exactly the
spaces and the linear-first pairing used in the statement. Norms from
different local charts are equivalent; equality of such auxiliary norms
is never used. The H¹(B_R) norm for the numerical lower bound (6) is
the specified usual norm, so ||h||_{L²}≤||h||_{H¹} has constant one.

CWGLS Appendix A.4, printed pp.280–281, (A.27)–(A.29): if u∈H¹(O)
and Δu∈L²(O), the weak normal trace is in H^{-1/2}(Γ) and is defined by

    ⟨∂_n u,φ⟩ = ∫_O [∇u·∇conjugate(Lφ)+(Δu)conjugate(Lφ)] dx.

The value is independent of L because two lifts differ by an H¹_0
function, which may be approximated by compactly supported smooth tests.
Cauchy–Schwarz gives

    ||∂_n u||_{H^{-1/2}} ≤ C (||u||_{H¹}+||Δu||_{L²}).

For Δu=−k²u this proves the normal-trace continuity in §9. The same
trace and lift statements apply to bounded collars of either side of
each smooth original wall. No cross-wall H² extension is inferred.

For interior regularity the needed constant-coefficient conclusion can
be derived directly. If z∈H¹(O) and (Δ+k²)z=0, choose χ∈C_c^∞(O).
As an identity on R³ after extension by zero,

    (1−Δ)(χz)=(1+k²)χz−2∇χ·∇z−(Δχ)z.

The right side is in L² and has norm at most C||z||_{H¹(O)}. The Fourier
multiplier (1+|ξ|²)^{-1} shows χz∈H². Repeating on successively smaller
cutoff supports proves ||z||_{H^m(K)}≤C_{m,K,O}||z||_{H¹(O)} for every
integer m and compactly contained smooth subdomain K. The elementary
Fourier Cauchy–Schwarz estimate

    ||∂^β h||_∞ ≤ C ||h||_{H^s(R³)},    s>|β|+3/2,

follows since ∫ |ξ|^{2|β|}(1+|ξ|²)^{-s}dξ<∞. Thus each fixed derivative
and, in particular, the value z(0) are continuously controlled on inner
subdomains. This proves the mass normalization step of §6 and incident
field convergence of §9 without assuming H¹ embeds into pointwise
continuous functions for arbitrary fields.

For the ancillary assertion about higher boundary norms in §9, the
consulted author source is John K. Hunter, *Notes on Partial Differential
Equations*, Chapter 4, §4.12, Theorems 4.30–4.31, printed pp.114–116,
https://www.math.ucdavis.edu/~hunter/pdes/ch4.pdf. The required
specialization is: on a bounded C^{m+2} domain, a zero-Dirichlet weak
solution of −Δz=f∈H^m is in H^{m+2}, with norm bounded by
C(||f||_{H^m}+||z||_{L²}). All m are nonnegative integers. Localize an
exterior difference on a bounded smooth truncation, subtract its smooth
incident lift near the obstacle and a smooth lift near the artificial
sphere, and apply this estimate successively to f=k²z plus the smooth
lift/cutoff terms. Interior estimates control the artificial-sphere data.
No inverse of −Δ−k² is invoked. The source's lower-order estimate and
proof and its higher-order statement were inspected online; its deeper
textbook proof reference was not independently read. No local full-PDF
archive of this Hunter chapter is claimed. The quantitative conclusion
needed for (1)–(8) already follows from the preceding explicit interior
and weak-trace arguments.

## C. Hilbert-space foundations actually used

Here the basic Hilbert tools can be derived within the proof instead of
being unexamined spectral or duality imports. A closed subspace M of a
Hilbert space has an orthogonal projection: for a point x, a sequence
whose distances to x tend to the infimum is Cauchy by the parallelogram
identity. Its limit m∈M minimizes the distance. Varying by real and
imaginary multiples of each vector of M gives x−m⊥M. This proves the
projection and the equality (M^⊥)^⊥=M used in §6.

The same argument proves Riesz representation. For a nonzero bounded
linear functional ℓ, its kernel M is closed. If a∉M, the nonzero vector
u=a−projection_M a spans M^⊥, because
x−ℓ(x)u/ℓ(u) belongs to M. Hence
ℓ(x)=(x,conjugate(ℓ(u))u/||u||²), with inner products linear first.
The zero functional has representing vector zero. This proves existence
and uniqueness of all Hilbert adjoints used here; in combination with
the preceding Sobolev dual identification it supplies the map J₀ used
in proof §1. It also gives ||L*||=||L|| for bounded Hilbert operators.

A compact operator between Hilbert spaces is a norm limit of finite-rank
operators: cover the image of its unit ball by finitely many ε-balls,
project onto the span of their centers, and obtain approximation error
at most ε. Taking adjoints preserves that estimate, so adjoints of
compact operators are compact. This justifies, in particular, compactness
of Λ₊^†−J after the Sobolev Riesz identifications, and of every compact
adjoint occurring in the middle operators. Products with bounded maps
are compact by direct images of convergent subsequences.

The weakly convergent subsequence used in §4 requires only the following
elementary Hilbert argument. The closed span of a given bounded sequence
is separable and has a countable orthonormal basis, obtained from a
countable dense set by Gram–Schmidt. Diagonal extraction makes every
coordinate converge. Bessel's inequality bounds the squared sum of
the limits, defining a Hilbert vector, and approximation by finite basis
sums proves weak convergence. A compact operator sends that subsequence
to a strongly convergent subsequence with limit equal to its value at
the weak limit. This gives the minimizing-sequence step written in §4.
Stationarity of the minimum under real and imaginary variations gives
the eigenvector equation. Compactness rules out infinitely many mutually
orthogonal eigenvectors whose eigenvalues have magnitude bounded below.
Thus the finite cutoff and nonnegative complement arguments in §§4,8
need no separate full spectral theorem. Diagonalization of the finite
dimensional self-adjoint restriction gives the displayed finite bases.

## D. Smooth distributions and scope of the imports

The incident map θ↦e^{ikx·θ}|Γ is smooth into H^{1/2}(Γ) with every
fixed angular derivative. The exterior estimates above and the cutoff
construction show smoothness in both variables of the far-field kernels.
The formula T=H_{R,0}*W makes evaluation of Te a bounded functional of
e, uniformly together with every fixed angular derivative. Its adjoint
extension at δ_d is therefore exactly W*p. Every distributional identity
used in §3 can alternatively be obtained by the mass-one smooth cap
sequence and these bounded maps; no delta is an L² vector and no bound
on the caps' L² norm is required.

The AG2020 source register and the XXZ2017v1 normalization/reciprocity
check accompany this addendum in the submitted proof. The latter's
reciprocity identity is supplementary only. Its single-wave uniqueness
claim for other data models is not imported. The arXiv theorem search
was repeated using complete sound-soft factorization/coercivity and
exterior-DtN statements: the former returned 1709.07878 with an index
number different from the printed numbering; the latter returned unrelated
theorems. Exact theorem numbers used here come from the inspected texts.
The arXiv primary page still lists only v1 for 1709.07878. An AG2020 DOI
open failed; its archived published original remains the mathematical
source. A targeted corrigendum search returned a correction to the distinct
2018 Griesmaier–Harrach *medium* paper, not a correction identified for
the AG2020 obstacle result. This is a targeted check, not an exhaustive
claim about the literature.

No import supplies source separation at the prescribed d. In particular,
no trace theorem, spectral tail result, or auxiliary mathematical Herglotz
test changes the single measured column or discards a real-frequency zero
mode. The proposition remains conditional on a hypothetical matching pair
where it says so, and contains no realization or general uniqueness claim.
