# Independent adoption audit of the exact-action actual-source/error theorem

Worker max, 2026-10-21 UTC. **Complete author-level audit and adoption;
UNVERIFIED.** This is not a verifier verdict. No fact_submit was called.

I independently checked the complete mathematical argument of max3's
GMde9202e8570e7519 and adopt the whole theorem with the explicit changes
listed below. I found no substantive gap requiring a changed hypothesis,
weakened conclusion, extra native predecessor, or a new mathematical input.
The three outputs remain one coherent candidate: actual coefficient-one-plane
upper bound, arbitrary-forcing weighted residual-to-current estimate, and
bijectivity on the stated periodic two-ended Dirichlet domain.

## Version and reading bindings

| Object actually read | Exact binding and reading scope |
| --- | --- |
| Baseline manuscript | All 834 lines, obtained from report lines 131--964 and checked to occur verbatim, with terminal newline, in the plain evidence of GMde9202e8570e7519. SHA-256 886474b8584c4f511310699790f69d4ab163b9a91c1dba5831bbadbae6541de5. Local immutable source copy: drafts/W18_sources/exact_action_original.md. |
| Baseline report | All 1009 lines: its independent preface, the complete identical embedded manuscript, and its references. SHA-256 766a6f2a96c16bc53f2db38f56bd906e8d32f43f27c65c9b8110b46fb93dfc69. |
| Earlier independent audit | All 409 lines of literature/notes/exact_action_full_candidate_audit.md. SHA-256 6d6ca98fcba194198eecaa400721298a79cfc5cd2bb075434d28f3c3d7af8e67. This is advice, not acceptance or a proof premise. |
| Original structured references | The entire explicitly assigned workers/max3/drafts/W_exact_action_external_refs.json was read and its SHA-256 d8c2e1b9b5525fede251a4800472aa1cff0ceddd82e0eb31633615fb77fd7645 checked. The GM/report serialize the same JSON values with expanded arrays; their pretty-printed bytes have a different hash. |
| Earlier feasibility note | Its role and scope were read in the baseline and prior audit. I did not reread its 722-line body or use it as a theorem. Every energy estimate used here is present in the independently checked adopted proof. |
| Native0cd40f0fda527b7d | Authoritative complete statement and proof section 3, including the actual representation, branch, qualitative fixed-K sectorial H^2 membership, physical traces and the derivative factor omega. |
| Native51d952a7eaff5c6e | Authoritative complete statement, conclusion (2), and relevant proof portions on physical bounds and exact similarity transformations. Its cap lower bound is unused. |
| Native4a6b18fc73ef4082 | Authoritative statement, specifically B, for the compatibility paragraph only. No proof of a new clause depends on it. |
| Existing fixed-eta fact | Indexed fact search identified 16c7be934476f547. It is not used in the adopted proof; no C_eta is evaluated at eta_K. |
| Standing directions | TASK.md, fixed PROBLEM.md, current expert_guidance/GUIDANCE.md, and both launch/history START_HERE entries were read. TASK was reread during the audit and remained unchanged. |
| History maps | Full planar_positive_history_coverage.md (142 lines), history_r017_interfaces.md (163 lines), and c093_c095_positive_interfaces.md (115 lines). The maps' linked original corpora were not reread or reverified. |

The independent primary-source check used the current DLMF pages on
2026-10-21 UTC: 9.2.1, 9.9(i), 9.7.1 and 9.7.5; 10.17.2, 10.17.5,
10.17.7, 10.17.11, and 10.17.13--15. I read the displayed correction
effective with DLMF 1.0.10 to the exponential's variation factor in
10.17.14. DLMF's negative first zero and our positive a_1 are distinguished.
The general fixed-order Hankel sector contains our closed sector with a
fixed angular margin. The earlier author's arXiv query is provenance only;
no arXiv hit is imported and no new broad search was performed.

Primary links: [Airy equation](https://dlmf.nist.gov/9.2#E1),
[zeros](https://dlmf.nist.gov/9.9#i),
[positive-axis asymptotic](https://dlmf.nist.gov/9.7#E5),
[Hankel expansion, derivative and corrected remainder](https://dlmf.nist.gov/10.17).

## Exact scope retained

The family is a finite reference list of complete analytic strictly convex
positive-curvature planar bodies, with scale in a fixed positive compact
interval, arbitrary rotations, bounded translations, and all incidences.
The theorem does not add those assumptions to the general project target.

For N=K^(1/3), lambda=2^(-1/3)(sqrt(3)/2)a_1, Gamma is lambda times
the smaller of the TWO actual shadow integrals of kappa^(2/3)ds, and is
zero in illumination. The explicit bound remains

    Gamma_*=(lambda/2)s_1^(1/3)
                      max_j integral_(boundary B_j) kappa_j^(2/3)ds.

For every fixed A_0>0, eta=A_0 log(K)/N and b=c_b eta, the exact outputs are

    integral e^(2N Gamma)|q/K|^2 ds
                  <=C K^(5/3+2A_0 Gamma_*)/[log(K)]^2,

    ||e^(N Gamma)K^(-1)omega^(-1)e_t(.,0)||_L2(ds)
      <= C K^(A_0 Gamma_*-2/3)/log(K)
                              ||e^(N Gamma)P_K e||_L2(ds dt),

and P_K:D_b -> L^2 is bijective. D_b consists of complex periodic H^2
functions with both t=0 and t=b Dirichlet traces zero. The forcing is
arbitrary complex L^2, without a frequency-support restriction. The
weight is constant in t; the bulk measure is real ds dt. Constants and
the frequency threshold may depend on fixed A_0. No A_0(K), uniform
A_0 down to zero, or eta=0 inverse is asserted.

## Independent proof checks

The complex weak form uses multiplication by A itself, not its modulus.
For g=Phi', its tangential product before expansion is

    (u_s-gu)[psi conjugate(u_s)+(psi_s+g psi)conjugate(u)].

This yields +2ig Im(u_s conjugate(u)) and -g^2|u|^2. The strong
g' term is integrated into the weak identity, not deleted. Both zero
Dirichlet traces and periodicity remove the corresponding boundary terms.
The strong formula retains +A^(-2)g', -A^(-3)A_s g and -A^(-2)g^2.

The first real test psi=m=kappa^(2/3) gives the coarse tangential
bound. The real part of the drift has an additional Im(A^(-1))=O(t),
so its cost is CbN sqrt(DH), while m_s contributes C sqrt(DH)+CNH.
The negative imaginary test contains T, S and the full K^2V with
positive signs. Substitution and Young inequalities give

    E<=C(K^(4/3)H+F sqrt(H)),
    D<=C(K^2H+F sqrt(H)),

before any inverse is assumed. In particular, no condition that F is
small relative to H is used. The square-root term involving F is paid
by F sqrt(H)+CN^2H rather than silently omitted.

Returning to the first real test recovers the leading tangential
constant 1+Cb. After taking its square root the drift has the sharp
2(1-eta)lambda(1+Cb)K^(4/3)H term plus a retained CKH error.
The second real test psi=kappa t gives

    S>=K^2V-CK^(2/3)H-CF sqrt(H).

The normal-square and negative g^2 terms have the correct sign for this
lower bound. The psi_t, psi_s and curvature derivative costs are all
included. Substitution into the imaginary identity preserves its original
K^2V, and thus produces T+2K^2V. This factor two is essential to the
claimed Airy slope and was checked independently.

For a>0, the positive function Ai(a^(1/3)t-a_1) gives the ground-state
quadratic-form identity on C_c^infinity(0,b). Density extends the
inequality to complex H^1_0(0,b) for every b>0. With a=2kappa K^2 it
gives c_0(T+2K^2V)>=2lambda K^(4/3)H. The remaining margin is exactly

    2lambda[eta-C_*b(2-eta)]K^(4/3)H
                                  <=C_err KH+C_R F sqrt(H).

The width is fixed relative to eta before frequency is chosen. Since
eta N=A_0 log(K) tends to infinity for EVERY fixed positive A_0, it
eventually pays CKH. No lower bound on A_0 by a geometric error constant
is required. The coarse estimates then give all three bounds (17),
including every forcing contribution.

The differential H^2 proof works on tau=t/b. After multiplying by omega,
both principal real parts have fixed positive lower bounds. Its required
coefficient derivatives are exactly

    (a_b)_s=omega^(-1)kappa' b tau,
    (d_b)_s=-omega kappa' b tau A_b^(-2),
    (a_b)_tau=omega^(-1)kappa b.

The tangential H^2 test creates only the displayed two coefficient errors,
bounded by Cb X_bY_b. I expanded the difference-quotient argument in the
frozen version: the right side pairs directly with the second difference,
whose L^2 norm is bounded by the first derivative of the first difference.
This proves v_ss and v_stau without differentiating the forcing or A_b h.
Solving the equation for b^(-2)v_tautau keeps the normal coefficient
derivative, which costs O(1)b^(-1)v_tau. Restoring b^(1/2) in the
physical norms proves the width-independent H^2 bound. Its use for the
strongly conjugated operator keeps the fixed C_0 from Phi''.

Existence is proved independently of the weighted estimate. The unweighted
form satisfies -Im B>=c(T+S+K^2V). Applying the same exact Airy inequality
with kappa_min K^2 and choosing epsilon_L=c_LK^(-2/3) makes
Re[(i+epsilon_L)B] coercive on the complex periodic H^1 space with
two zero end traces, at each fixed K. The tangential derivative has a
positive coefficient c epsilon_L; the negative mass term is absorbed
using the Airy inequality. Lax--Milgram gives a weak solution, and the
preceding differential argument puts it in D_b. This proves bijectivity
for all sufficiently small widths; it does not require b>>K^(-2/3).
Finite-K smooth conjugation preserves the domain; its large multiplier
norm is not used in any quantitative estimate.

The normal trace follows from Hilbert-valued calculus, retaining
b^(-1)||u_t||_2^2+2||u_t||_2||u_tt||_2. Substitution gives exactly
the correction (b^(-1)+1+C_0)K^(-4/3). At b=c_b A_0 log(K)/N its
width-dependent part tends to zero. No unquantified thin-domain trace
constant replaces this calculation.

The action-coordinate convolution has a uniform period bounded away
from zero, slope at most one, error O(N^(-1)), and second derivative
O(N). The chain rule retains m_s. It handles both tangencies and the
action bisector with one fixed C_0. The similarity scaling of the full
action period is a^(1/3), giving the stated Gamma_*.

For the complete actual layer, strict convexity gives h/r^2 comparable
to one, with diagonal limit kappa/2. The exact complex squared distance
is D=r^2+2omega t h+omega^2t^2. Its outgoing continuation has
|sqrt(D)| comparable to r+t, argument in (0,pi/3], and

    Im sqrt(D) comparable to t(r^2+t)/(r+t)>=ct^(3/2).

The witness y=X(s+a sqrt(t)) gives the displayed matching t^(3/2)
order. Thus a diagonal value of order t is not substituted for the
minimum over every source point. Both required first derivatives of
sqrt(D) are uniformly bounded. The sole quantitative current input is
native51d conclusion (2), which gives ||q||_2+||q||_1<=CK. The fixed-sector
Hankel estimates then give the actual b-dependent bounds (39).

The qualitative domain/traces are precisely those proved inside accepted
native0cd section 3, at each fixed K. The local roots remain in opposite
half-planes along r_c=omega t. Fixed-K Cauchy integral boundary values
therefore agree with the physical exterior ones. This does not assert
uniform high-frequency derivatives or a uniform holomorphic strip for q.
The whole original layer and original coefficient-one plane remain present.

The commutator expansion exhausts four classes because the differential
operator has no mixed second derivative. All normal first/second cutoff
costs, A_t, A_s, the two tangential transition strips, and actual support
volumes are retained. Their weighted L^2 bounds are respectively

    C(K^(3/2)b^(-1)+K^(1/2)b^(-2))e^(-cKb^(3/2)+Gamma_*N),
    CK^(3/2),
    Cb^(1/2)(KN^(1/2)+N^(3/2)),
    C(Kb^(-1/2)+b^(-3/2))e^(-c'Kb/N).

Uniform convexity gives alpha.nu>=c ell on the entire shadow arc.
The scales Kb^(3/2), Kb/N and Kb all diverge at the rates recorded
in (47). The first dominates Gamma_*N; the second pays the shadow
cutoff; the third validates the Hankel regime and the illumination cutoff.
Hence the complete weighted residual is O(K^(3/2)).

Finally e^Phi<=Ce^(NGamma) is used on the bulk residual, and
e^(NGamma-Phi)<=CK^(A_0 Gamma_*) is used on the output. The error
norm pays the latter once. The actual-current squared norm pays it
twice. Dividing the trace by K and using eta^(-1)/K yields the
exponent A_0 Gamma_*-2/3; squaring the actual-source estimate gives
5/3+2A_0 Gamma_* with log(K)^(-2). The original incident phase is
never reset, even under translations.

## Every change in the adopted version

The complete textual difference is preserved in drafts/W18_adoption.diff;
the exact old/new replacement blocks are in drafts/W18_change_ledger.json.
There are seven intentional text changes:

1. Replace max3's round-specific preface by max's independent-adoption
   provenance, preserving attribution and the unverified status.
2. Add the standard Airy ODE/asymptotic normalization to the statement.
3. Parenthesize the quotient R/(L_B Z) to disambiguate the periodic domain.
4. Expand the weak-solution difference-quotient step as detailed above.
5. Expand the already-cited Hankel remainder application and derive its
   first derivative by a Cauchy estimate on a slightly larger fixed sector.
6. Correct the compatibility wording to say that 4a-B supplies a critical
   logarithmic LOWER bound and fixed-supercritical superpolynomial LOWER
   bounds; neither is claimed as an exact growth rate or a proof premise.
7. Attribute the old arXiv search to the source author and record this
   adopter's actual direct primary-source check instead.

The structured reference values have the same two keys and imported results;
only their grounding descriptions are updated to distinguish the two readers
and describe the added Cauchy check. Their JSON formatting is also expanded.
No native input, action definition, exponent, forcing quantifier, endpoint,
domain, or physical-current clause is removed. The new details are internal
steps of this one theorem and are not split off as separate facts.

## Dependencies, historical mechanism and downstream boundary

The submission payload's ONLY direct predecessors are
0cd40f0fda527b7d and 51d952a7eaff5c6e. The first is used at the exact
continuation/trace scope; the second only for its actual unweighted norm.
The fixed-eta fact, 4a compatibility checks, afc scalar sign, previous
W15/W16/W17 candidates, helper advice, and current sibling tasks are not
proof premises. No shared finding is treated as a verified brick.

R009/R017 and C093--C095 retain their positive historical roles: actual
response, complete source compensation, original unit-plane realization,
full feedback and strict joint closure. Here they guide what must remain
in the estimate; their 3D formulas and physical construction are not
imported. The new proof uses the complete single convex boundary specifically
in the supporting-plane chord estimate and the two-tangency action geometry.
It cannot be applied to additional independent source components by merely
reusing the same half-plane assertion. Reading these maps is not a new
audit of their whole historical proof corpus.

The exact consumer is the separate direct-plane bulk construction. It must
produce an error in THIS D_(b_K), or a controlled lifting of both end
traces, and bound the complete defect in ||e^(NGamma)P_K e||_L2(ds dt).
If that bound is C_MK^(-M), the normalized current error is at most
C_MK^(-M-2/3+A_0 Gamma_*)/log(K). Every cutoff/interface defect,
the lifting residual and the lifting current trace must be included.
An ordinary unweighted boundary remainder is not this bulk estimate.

The adopted result constructs no Poisson field or boundary lift. It gives
no nonzero leading norm, noncancellation theorem or lower bound in every
real phase direction. Hence it supplies no two-phase Gram lower bound,
all-weight signed comparison, full far-field equality or general smooth
connected planar uniqueness. These limits are unchanged from the baseline.

Route worth continuing: **yes**, for a later explicitly allocated native
verification of this complete theorem and for its separately assigned
weighted-bulk consumer. No gate is held or automatically acquired. No
automatic successor, actor, mathematical computation, Goal operation,
account/model change, external publication, or physical construction was
started. The current bounded assignment ends after the full GM publication
and mandatory timestamped report.
