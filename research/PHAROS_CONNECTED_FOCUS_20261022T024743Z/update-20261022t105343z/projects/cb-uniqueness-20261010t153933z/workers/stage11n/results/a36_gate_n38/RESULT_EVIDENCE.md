# stage11n N38 — complete A36 single native gate result

execution_backend: PHAROS. This is the result of the one authorized whole-object submission. No retry or second submission occurred.

## Complete binding

{
  "worker": "stage11n",
  "round": 38,
  "execution_backend": "PHAROS",
  "status": "ACCEPTED_WHOLE_A36",
  "fact_id": "3079f11ab880c409",
  "source_id": "f03f187f29a94ac0",
  "verification_id": "9b34e38709e06182",
  "run_id": "20261022T045240Z_6555fb79e754",
  "predecessors": [
    "710f3a7e2925744b",
    "edce6d1507222d53"
  ],
  "original_statement_sha256": "6555fb79e754e70e76937231c7443535ee3608658975fa02fd489f1514d93be1",
  "submitted_statement_sha256": "6555fb79e754e70e76937231c7443535ee3608658975fa02fd489f1514d93be1",
  "original_proof_sha256": "f82f1cb8dc1f0a12af7501315f8b9b7a82e19d2f096bbbec2bfa558ad75a4885",
  "submitted_proof_sha256": "f82f1cb8dc1f0a12af7501315f8b9b7a82e19d2f096bbbec2bfa558ad75a4885",
  "fact_get_statement_sha256_without_terminal_LF": "c82d7046469acee06d36283c01ba10fac2bfca2243e0e0b9c456ff52ef8b9fb1",
  "fact_get_proof_sha256_without_terminal_LF": "5c49da0af99067e4e6931b02e72d1a40a299d44ea3273d65f68c380d73922729",
  "full_request_sha256": "2ca45aa8e7a6f23d269ea21498366419bd1e5019f0f8dde3d9987494faca34d3",
  "raw_native_response_sha256": "e7deb2f6b43b2f22bcebd59155a60b066bacff8d08b65b2d152c275002ef2089",
  "verdict_file_sha256": "3d4e3be93d9b92b8e70256044194373b7de9bad2847e7378095a67efb3c7f52b",
  "full_log_sha256": "1a89413ccd493f593f955f9dec055d7bf19ed8835a05aeb6659015857a935d08",
  "native_fact_readback": {
    "statement_exact_with_final_LF": true,
    "proof_exact_with_final_LF": true,
    "predecessors_exact": true,
    "note": "Native fact_get returns each field without the one terminal LF present in the submitted original file. All other characters are identical; no mathematical edit."
  },
  "accepted": true,
  "verdict": "correct",
  "critical_errors": [],
  "gaps": [],
  "repair_hints": "",
  "write_error": null,
  "submission_count": 1,
  "retry_count": 0,
  "appendix_added": false,
  "source_finding_still_unverified": true,
  "source_evidence_unchanged": true,
  "author_packet_unchanged": true,
  "mathematical_computations": 0,
  "new_actors": 0,
  "report_path": "worker_report/stage11n/20261022T045750Z.md",
  "packet_path": "workers/stage11n/results/a36_gate_n38",
  "route_worth_continuing": "yes",
  "success_scope": "Only the complete A36 theorem; original CB target remains open.",
  "autonomous_successor": false
}

## Actual native fact_submit response

{
  "content": [
    {
      "type": "text",
      "text": "{\n  \"accepted\": true,\n  \"fact_id\": \"3079f11ab880c409\",\n  \"verify_log\": \"/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/log.md\"\n}"
    }
  ],
  "structuredContent": {
    "result": {
      "accepted": true,
      "fact_id": "3079f11ab880c409",
      "verify_log": "/home/ddd/src/Pharos/runtime/projects/cb-uniqueness-20261010t153933z/verifier/runs/20261022T045240Z_6555fb79e754/log.md"
    }
  },
  "isError": false
}

## Full actual verifier verdict

{
  "verification_report": {
    "summary": "The statement and proof were checked sequentially, including the complete control spaces, real dual pairing, and all claimed identities. No critical errors or gaps were found.\n\nSection 1 correctly constructs the incoming surface-source adjoint for H^{-1/2} densities using the complete exterior inverse and the bounded interior trace functional. Positive surface separation supplies smooth inner conormal data, and no shell or interior layer inverse is assumed. Section 2 gives the correct Green pairing: conjugating the incoming adjoint produces two outgoing fields, whose bilinear Wronskian vanishes at infinity. The jump and inner-normal signs yield exactly (3).\n\nSection 3 correctly derives a single real phase constant even when O is disconnected: the one total-integral constraint allows tests transferring mass between components. Section 4 propagates the resulting zero Cauchy data through the connected shell by zero extension and interior analyticity. Section 5 then determines the density from the observation jump, proves the converse inclusion, and correctly obtains the pointwise survival condition delta_*. This also rules out additional annihilators supported at conormal zeros or arising from shell topology or resonance.\n\nSection 6 correctly applies real Hilbert-space separation to obtain the range closures. For every t <= 1/2, the inclusion H^{-t} into H^{-1/2}, together with smoothness of lambda_*, justifies the same classification in H^t. Section 7 correctly combines bounded-shell energy, bilinear DtN reciprocity, and the FF4 flux factor k/(16 pi^2). These establish strict positivity for nonzero T, nonvanishing of lambda_* in both cases T != 0 and T = 0, ell_*(T) = -P(T), the exact distance formula, and the scalar compatibility for exact and approximate corrections. Section 8 preserves the original incident-plane contribution and independently verifies the off-root correction and its sign. Section 9 correctly obtains an admissible annulus from a transverse conormal zero without asserting nonlinear realization or an exact second body.\n\nThe statements of cited facts 710f3a7e2925744b and edce6d1507222d53, and their relevant analytic proof sections, were read and match the uses made here. Neither cited statement contains a prohibited residual-narrowing premise. The candidate cites no external paper directly. Its hypotheses and notation are self-contained, and no P1, P3, P5, or P6 violation was found. The retained material and boundary connectedness assumptions are compatible restrictions; connectedness of the shell and the own exteriors supplies the continuation and uniqueness actually used.",
    "critical_errors": [],
    "gaps": []
  },
  "verdict": "correct",
  "repair_hints": ""
}


## Review and source scope

# A36 complete consistency read before the sole native submission

Worker stage11n, round38. execution_backend: PHAROS.

The entire S.md (227 lines), P.md (360 lines), RESULT.md (83 lines),
SOURCE_READINGS.md (92 lines), SELF_AUDIT.md (40 lines), author report
20261022T042922Z.md (160 lines), and independent whole report
A36_COMPLETE_RANGE_INDEPENDENT_READ.md (106 lines) were read.

Original statement SHA256:
6555fb79e754e70e76937231c7443535ee3608658975fa02fd489f1514d93be1
Original proof SHA256:
f82f1cb8dc1f0a12af7501315f8b9b7a82e19d2f096bbbec2bfa558ad75a4885
The complete native GM f03f187f29a94ac0 evidence contains each exact S/P
string including its final newline. Its initial status was
proof_attempt / unverified / fact_id=null.

The current TASK.md and all 242 lines of expert_guidance/GUIDANCE.md,
including Do not cite / superseded, were read. PROBLEM.md was read in full.
Own local-memory tails and indexed native GM/fact recall were consulted.
No sibling private memory was read. Initial overlong tool output was not
credited as full reading; relevant sources were individually re-read.

Native fact_get(with_proof=true) fetched both accepted dependencies.
Both complete statements were read. Needed proof readings, counted within
the returned proof field rather than the enclosing Markdown fact file:
- 710f3a7e2925744b: lines 1–72 (general exterior inverse through line 52;
  later geometry is not needed), 519–584 (entire section 6), and 659–700
  (entire section 8).
- edce6d1507222d53: lines 1–109 (complete analytic applicability section),
  238–366 (complete section 2); part 1 of its statement supplies the full
  outgoing-pair flux identity. A36 rederives its own flux and reciprocity.

My own complete consistency checks:
1. The incoming trace-source solution exists in local H1 for every
   H^(-1/2) density via the full truncated inverse and bounded trace RHS.
   Smooth approximation gives the weak jump. The layer correction has
   smooth inner trace and no new observation-surface jump.
2. Bilinear Green applied to outgoing w and conjugate(incoming v) gives
   the positive identity integral_Sigma w conjugate(lambda)
   = integral_Gamma g conjugate(a). Its r coefficient is +Im(a/q).
3. Arbitrary real h forces Re(a/q)=0 only where division is allowed.
   All zero-total-integral compact r give a single constant Im(a/q),
   including across disconnected O.
4. Both Cauchy traces of v-icU vanish on a smooth patch. Zero extension
   removes both interface distributions; constant-coefficient analytic
   continuation reaches the whole connected shell without assuming an
   analytic wall, a nonresonant shell, or nonzero q elsewhere.
5. Continuation stops at Sigma. The incoming exterior is ic E_B^-T.
   Its derivative jump is ic(Lambda^-T-Q)=-lambda, so
   lambda=c i(Q-Lambda^-T). Converse gluing proves sufficiency.
6. The complete real sigma tests yield c delta*=0 pointwise and do not
   divide by Q. Real separation supplies exactly the stated closures.
   For t<=1/2, H^(-t) is a subset of H^(-1/2); the unique density is
   smooth, which preserves the same annihilator in all those duals.
7. The bounded-shell imaginary flux is zero for the actual total U.
   The outgoing lift E_B^+T has positive FF4 flux k||F||^2/(16 pi^2)
   unless T=0. Bilinear DtN symmetry gives ell*(T)=-P(T).
   At T=0, also Q=0 would contradict the original unit plane by
   Cauchy continuation. Hence lambda* is nonzero in every case.
8. The distance denominator is exactly the spectral H^(-1/2) norm
   because the real functional norm equals the complex dual norm.
   The specified sigma0 matches the radiative scalar with the stated sign.
9. The identity Q=j_p+Lambda^+T retains the original unit incident
   work. An independent shell Green calculation yields the precise
   off-root error of iQ, canceled by -iLambda^-T.
10. The transverse-zero body is only an optional accepted instance.
    The theorem uses neither N37 nor any other unverified physical
    realization. Density, closed range, bounded inverses, physical
    costs, analytic widths and nonlinear roots remain distinct.

Outcome of this read: no substantive defect found in the ENTIRE candidate.
This is an internal review, not mathematical acceptance. Only the native
fact_submit verdict controls acceptance.

The request uses the exact original S/P without an appendix, editing,
shortening, weakening, or splitting. Both dependency fact_get calls
succeeded; the declared predecessor IDs are the source references.
Known readable sources:
../../fact_graph/facts/710f3a7e2925744b.md
../../fact_graph/facts/edce6d1507222d53.md
No direct external theorem is newly imported; external references inside
accepted predecessor proofs retain their predecessor provenance.
No external_refs entries are required for this submission.

Only one native fact_submit is authorized. No retry, repair submission,
or autonomous follow-on research is authorized, whatever its outcome.


## Complete original/submitted statement — unchanged contiguous block

# Complete-wall range closure for the prescribed balanced phase controls

Worker stage11a, round36 / A36. execution_backend: PHAROS.
Status: **AUTHOR_UNVERIFIED**. This is one complete candidate proposition.
No native verification gate is assigned or invoked. All assertions below
are conclusions of the accompanying author proof, not newly accepted facts.

## Fixed actual objects and pairing

Fix \(k>0\) and \(d\in\mathbb S^2\) before choosing geometry, and retain
the coefficient-one plane \(p(x)=\exp(ikd\cdot x)\). A legal CB material
is a nonempty bounded path-connected open subset of \(\mathbb R^3\) with
compact, connected, smooth, embedded, one-sided complete boundary and
connected complete own exterior. Let \(D\) be such an actual material,
\(\Gamma=\partial D\), and \(G_D=\mathbb R^3\setminus\overline D\).
Its actual sound-soft field is \(U=p+s_D\), where
\((\Delta+k^2)U=0\) on all \(G_D\), \(U|_\Gamma=0\), and \(s_D\)
is outgoing. The normal \(\nu\) points from \(D\) into \(G_D\), and
\(q=\partial_\nu U\).

Let \(B\) be any legal CB material with \(\overline D\Subset B\), put
\(\Sigma=\partial B\), and assume the entire shell
\(\Omega=B\setminus\overline D\) is connected. Its boundary normals are
\(-\nu\) on \(\Gamma\) and \(N\) on \(\Sigma\), with \(N\) pointing
out of \(B\). Set
\[
T=U|_\Sigma,\qquad Q=\partial_NU|_\Sigma.
\]
The wall \(\Sigma\) is an observation surface; it is not inserted into
the scattering problem defining \(U\). All surfaces and surface measures
are complete physical surfaces. No second matched body is hypothesized.

Choose any nonempty relatively compact open subset \(O\) of \(\Gamma\)
on which \(q\) never vanishes. It need not be connected. Define
\[
\mathcal R_O=\{r\in C_c^\infty(O;\mathbb R):\int_\Gamma r\,dS=0\}.
\]
Extend \(r/\bar q\) by zero off \(O\); its support is compact inside
\(O\), so this is smooth on the whole \(\Gamma\). Every zero of \(q\)
outside \(O\) remains in the problem.

Write \(E_D^+g\) for the unique outgoing exterior Dirichlet solution
with trace \(g\) on \(\Gamma\), and
\(E_D^-g=\overline{E_D^+\bar g}\) for its incoming counterpart.
Use \(E_B^\pm\) analogously on \(G_B=\mathbb R^3\setminus\overline B\),
and define the complete DtN maps
\[
\Lambda^\pm f=\partial_NE_B^\pm f|_\Sigma,
\qquad \Lambda^-f=\overline{\Lambda^+\bar f}.
\]
They map \(H^{1/2}(\Sigma)\) to \(H^{-1/2}(\Sigma)\). Incoming means
the conjugate of an outgoing field. The FF4 convention for any outgoing
field \(w\) is
\[
w(R\theta)=\frac{e^{ikR}}{4\pi R}F_w(\theta)+O(R^{-2}).
\]

The target is the complete real Hilbert space
\(Y=H^{1/2}(\Sigma;\mathbb C)_{\mathbb R}\). Surface Sobolev norms use
the weights \((1+\lambda_j)^s\) of the area-orthonormal eigenbasis of
\(-\Delta_\Sigma\). Identify its real dual with
\(H^{-1/2}(\Sigma;\mathbb C)\) by
\[
[f,\lambda]_{\mathbb R}
 =\operatorname{Re}\langle f,\bar\lambda\rangle_\Sigma,
\]
where the bracket on the right extends the **bilinear** area integral.
For smooth data this is \(\operatorname{Re}\int_\Sigma f\bar\lambda\).

For real smooth \(h\) on the complete \(\Gamma\), \(r\in\mathcal R_O\),
and real smooth \(\sigma\) on the complete \(\Sigma\), define
\[
K(h,r)=\gamma_\Sigma E_D^+[-qh+i r/\bar q],\qquad
L(h,r,\sigma)=K(h,r)+Q\sigma.                         \tag{1}
\]
The \(r\) variable is the specified enlarged mathematical control
space. Its physical nonlinear realization is not a premise or a conclusion.

## Exact adjoint and the single candidate annihilator

For \(\lambda\in H^{-1/2}(\Sigma)\), let \(v_\lambda\) be the incoming
surface-source solution on \(G_D\) satisfying
\[
(\Delta+k^2)v_\lambda=-\lambda\delta_\Sigma,\qquad
v_\lambda|_\Gamma=0.
\]
It is locally \(H^1\), is homogeneous on each side of \(\Sigma\), and
has same-normal jumps
\[
[v_\lambda]_{\rm out-in}=0,\qquad
[\partial_Nv_\lambda]_{\rm out-in}=-\lambda.           \tag{2}
\]
Set \(a_\lambda=\partial_\nu v_\lambda|_\Gamma\), a smooth function
because the source and \(\Gamma\) are separated. The exact real transpose is
\[
\begin{split}
[L(h,r,\sigma),\lambda]_{\mathbb R}
={}&-\int_\Gamma h\operatorname{Re}(q\bar a_\lambda)
 +\int_O r\operatorname{Im}(a_\lambda/q)\\
 &+\operatorname{Re}\langle Q\sigma,\bar\lambda\rangle_\Sigma.
\end{split}                                                       \tag{3}
\]

Define the actual smooth functions and real functional
\[
\lambda_* = i(Q-\Lambda^-T),\qquad
\ell_*(f)=[f,\lambda_*]_{\mathbb R},\qquad
\delta_* =\operatorname{Im}(\bar Q\Lambda^-T)
          =-\operatorname{Im}(Q\Lambda^+\bar T).         \tag{4}
\]
Then \(\lambda_*\ne0\). The complete annihilators are exactly
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}K
       =\mathbb R\lambda_*,                             \tag{5}
\]
\[
\operatorname{Ann}_{\mathbb R}\operatorname{Ran}L
 =\begin{cases}
   \mathbb R\lambda_*,&\delta_*\equiv0\text{ on all }\Sigma,\\
   \{0\},&\delta_*\not\equiv0.
  \end{cases}                                          \tag{6}
\]
In particular, no additional continuous annihilator comes from any
conormal zero, wall handle, shell resonance, or unused part of either wall.
This refers to the stated complete topology and control space.

More explicitly, every annihilator of \(K\) has a single real constant
\(c\) such that
\[
a_\lambda=i c q\quad\hbox{on }O,\qquad
v_\lambda=i c U\quad\hbox{throughout }\Omega,\qquad
\lambda=c\lambda_* .                                  \tag{7}
\]
The outgoing bilinear-dual convention is \(z_\lambda=\bar v_\lambda\):
its source is \(-\bar\lambda\delta_\Sigma\), its shell value is
\(-ic\bar U\), and its jump is \(-\bar\lambda\). Continuation of the
locked field stops at \(\Sigma\); (2) determines its exterior extension.

## Complete range closures and the actual correction residual

In \(Y\),
\[
\overline{\operatorname{Ran}K}=\ker\ell_*,\qquad
\overline{\operatorname{Ran}L}
 =\begin{cases}
   \ker\ell_*,&\delta_*\equiv0,\\
   Y,&\delta_*\not\equiv0.
  \end{cases}                                          \tag{8}
\]
The same formulas hold for the closure of these smooth-control ranges in
\(H^t(\Sigma;\mathbb C)_{\mathbb R}\) for every real \(t\le1/2\),
including \(L^2\). No stronger spatial topology is asserted here.

Let
\[
\mathcal P(T)=\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\frac{k}{16\pi^2}\|F_{E_B^+T}\|_{L^2(\mathbb S^2)}^2. \tag{9}
\]
It is strictly positive when \(T\ne0\). The exact off-root identities are
\[
\ell_*(T)=-\mathcal P(T),\qquad
\ell_*(L(h,r,\sigma))=\int_\Sigma\sigma\delta_* .       \tag{10}
\]
Consequently, if \(T\ne0\) and \(\delta_*\equiv0\), the actual Newton
target \(-T\) is outside even the closure of the full range, and
\[
\operatorname{dist}_{Y}(-T,\overline{\operatorname{Ran}L})
 =\frac{\mathcal P(T)}{\|\lambda_*\|_{H^{-1/2}(\Sigma)}}>0. \tag{11}
\]
Every exact solution of \(L(h,r,\sigma)=-T\) would have to obey
\[
\int_\Sigma\sigma\delta_*=\mathcal P(T).                \tag{12}
\]
The same scalar equality holds in the limit for any sequence approximating
\(-T\). If \(\delta_*\not\equiv0\), choose the fixed smooth real
\[
\sigma_0=\mathcal P(T)\delta_*/\int_\Sigma\delta_*^2.
\]
Then \(-T-Q\sigma_0\in\overline{\operatorname{Ran}K}\). This gives
qualitative approximation, with no bound on the inner controls.

The incident-plane work and the whole exterior DtN are explicit. With
\(p_\Sigma=p|_\Sigma\) and
\[
j_p=\partial_Np-\Lambda^+p_\Sigma,
\]
one has
\[
Q=j_p+\Lambda^+T,\quad
\lambda_*=i\{j_p+(\Lambda^+-\Lambda^-)T\},\quad
\operatorname{Im}\int_\Sigma\bar T j_p=-\mathcal P(T).  \tag{13}
\]
Thus the original coefficient-one incident work has not been replaced by
a free density or suppressed by an outgoing assumption on \(U\).

For a fixed-wall output \(W=K(h,r)\), the tempting root density \(iQ\)
has the precise off-root error
\[
[W,iQ]_{\mathbb R}
 =\operatorname{Im}\int_\Sigma\bar T\Lambda^+W
 =\operatorname{Im}\int_\Sigma W\Lambda^+\bar T.         \tag{14}
\]
The correction \(-i\Lambda^-T\) in (4) cancels exactly this term.

At \(T=0\), \(\lambda_*=iQ\ne0\), \(\delta_*=0\), and
\[
\overline{\operatorname{Ran}L}
 =\{f\in Y:\operatorname{Im}\int_\Sigma f\bar Q=0\}.  \tag{15}
\]
This is the one real flux compatibility at an exact root, stated only
conditionally on such a root. No existence of an enclosing zero wall is
asserted.

## Actual-body instantiation and scope

One may freeze any sufficiently small but strictly positive member of the
actual original-plane family of accepted fact **710f3a7e2925744b**, part B.
Around either of its transverse conormal zeros there is a small deleted
chart disk with no other zero; a relatively compact annulus there supplies
\(O\). The argument works for every \(D\) and \(O\) above and does not
require the transverse-zero construction beyond this instantiation.

This determines the continuous compatibility of the specified enlarged
space. It proves no closed range, bounded inverse, analytic-width estimate,
physical realization of all \(r\), summable geometric cost, nonlinear
correction, or original counterpair. The survival condition in (6) is an
exact criterion, not a claim that it always holds or always fails off root.


## Complete original/submitted proof — unchanged contiguous block

# Proof of the complete-wall annihilator and off-root defect

AUTHOR_UNVERIFIED, stage11a round36. The notation and complete hypotheses
are those defined before the claims in S.md. This is one candidate proof;
its internal steps are not separately promoted to facts.

## 1. Accepted analytic inputs and the actual full forward problem

Accepted fact **710f3a7e2925744b**, Definitions and proof §6, supplies the
complete smooth-exterior Dirichlet solution, the separated-surface source
construction, the material normal convention, and the full fixed-wall
Green pairing. Its proof §8 gives the smooth-boundary zero-extension
argument and shows explicitly that continuation must stop at the
observation source. These inputs are used at their stated linear analytic
scope. The nonlinear Hessian or finite-descent conclusion is not used.
The FF4 flux convention is also contained in accepted fact
**edce6d1507222d53**, part 1, for arbitrary outgoing fields and their full
wall traces. We reproduce the needed Green calculations below, including
the different source density and conjugations in the present problem.

The geometry is fixed throughout. No uniform inverse as the shell gap
shrinks is needed. Outgoing and incoming Dirichlet problems on a complete
smooth exterior are unique; the incoming one follows by conjugation.
All data used for the forward control problems are smooth. Complete
exterior elliptic regularity makes their restrictions to \(\Sigma\)
smooth. Positive separation from \(\Gamma\) ensures this even for weak
inner data. No inversion of a shell Dirichlet problem occurs, so the
frequency may be a Dirichlet eigenfrequency of the shell.

For clarity, the full incoming fundamental solution is
\(\Phi^-(x)=e^{-ik|x|}/(4\pi|x|)\), with
\((\Delta+k^2)\Phi^-=-\delta_0\). For
\(\lambda\in H^{-1/2}(\Sigma)\), define its incoming single layer
\[
S^-_\Sigma\lambda(x)
 =\langle\Phi^-(x-\cdot),\lambda\rangle_\Sigma
\quad(x\notin\Sigma).
\]
Its local finite-energy extension is continuous across \(\Sigma\), and
its normal derivative has out-minus-in jump \(-\lambda\). This also
follows by testing the distributional equation against a smooth test
function: for a continuous piecewise homogeneous field, the surface
coefficient in \((\Delta+k^2)v\) is precisely the difference of the two
same-normal derivatives. The energy trace mapping can be checked with
the full truncated inverse of fact 710f3a7e2925744b, proof §1, as follows.
Fix an enclosing sphere \(S_R\) outside \(\overline B\), let
\(X_R=\{z\in H^1(B_R\setminus\overline D):z|_\Gamma=0\}\), and impose
the complete incoming sphere DtN \(\Lambda^-_R\). The incoming form is
the conjugate of that fact's Fredholm-invertible outgoing form:
\[
\mathfrak a^-(v,z)=
\int_{B_R\setminus\overline D}(\nabla v\cdot\nabla\bar z-k^2v\bar z)
-\langle\Lambda^-_R\gamma_Rv,\overline{\gamma_Rz}\rangle.
\]
The functional \(z\mapsto\langle\lambda,\overline{\gamma_\Sigma z}\rangle\)
is bounded on \(X_R\) by the interior trace theorem. Solving
\(\mathfrak a^-(v,z)=\langle\lambda,\overline{\gamma_\Sigma z}\rangle\)
and extending through the exact incoming sphere DtN gives
\(\|v\|_{H^1(B_R\setminus\overline D)}
\le C_R\|\lambda\|_{H^{-1/2}(\Sigma)}\).
This solution has distributional source \(-\lambda\delta_\Sigma\).
For smooth densities it is the Dirichlet-corrected layer (P1) below.
Approximation of \(\lambda\) by smooth densities now proves that the
source construction and the weak jump identity extend to all
\(H^{-1/2}\) densities. No layer boundary operator is inverted at an
interior eigenfrequency.

The trace \(b_\lambda=\gamma_\Gamma S^-_\Sigma\lambda\) is smooth,
since the two compact surfaces have positive distance. Define
\[
v_\lambda=S^-_\Sigma\lambda-E_D^-b_\lambda.             \tag{P1}
\]
The correction is homogeneous through \(\Sigma\); it creates no jump
there. Thus (P1) has zero trace on all \(\Gamma\), is incoming at
infinity, is locally \(H^1\), and has exactly source and jumps (2).
The difference of two such solutions is a homogeneous incoming
Dirichlet solution on all \(G_D\), hence vanishes. This proves existence
and uniqueness of the adjoint at the claimed regularity. The conormal
\(a_\lambda\) is smooth on \(\Gamma\) by boundary regularity and the
gap. All of \(\Gamma\), not just the controlled patch, is present in
(P1).

## 2. Derivation of the transpose, with both radiation signs

Let \(w=E_D^+g\), for smooth \(g\) on \(\Gamma\). The conjugate
\(\bar v_\lambda\) is outgoing. Apply the bilinear Green identity to
\(w,\bar v_\lambda\) separately on \(\Omega\) and on the portion of
\(G_B\) inside a large sphere. The combined contribution of the inner
boundary is
\(-\int_\Gamma g\bar a_\lambda\), because the fluid normal there is
\(-\nu\). The two contributions at \(\Sigma\) combine to
\[
-\langle w,[\partial_N\bar v_\lambda]\rangle_\Sigma
 =\langle\gamma_\Sigma w,\bar\lambda\rangle_\Sigma.
\]
The terms containing \(\partial_Nw\) cancel because the adjoint trace
is continuous. The bilinear Wronskian on the large sphere tends to zero:
both \(w\) and \(\bar v_\lambda\) are outgoing. One must not replace
this with a same-sign sesquilinear Wronskian, which generally has a
nonzero radiative limit. Consequently
\[
\langle\gamma_\Sigma E_D^+g,\bar\lambda\rangle_\Sigma
 =\int_\Gamma g\bar a_\lambda.                        \tag{P2}
\]
One can first prove (P2) for smooth \(\lambda\) and pass by continuity
using (P1), so no classical normal trace is incorrectly imposed on an
arbitrary dual density at \(\Sigma\).

For \(g=-qh+i r/\bar q\), take real parts. On \(O\), write
\(z=a_\lambda/q\). Since
\(\operatorname{Re}(i\bar z)=\operatorname{Im}z\), the second term is
\(\int_O r\operatorname{Im}(a_\lambda/q)\). Adding the direct
observation variation gives exactly (3). In the outgoing bilinear
notation \(z_\lambda=\bar v_\lambda\), the same identity is
\(\int_\Sigma w\bar\lambda=\int_\Gamma g\partial_\nu z_\lambda\).
These are two conventions for the same transpose, not two independent
adjoints.

## 3. The phase constraint forces a single constant

Suppose \(\lambda\) annihilates all \(K(h,r)\). The complete real
\(h\) tests imply
\[
\operatorname{Re}(q\bar a_\lambda)=0\quad\hbox{on }\Gamma.
                                                               \tag{P3}
\]
In particular, \(\operatorname{Re}(a_\lambda/q)=0\) on \(O\).
The \(r\) tests say that the smooth real function
\(b=\operatorname{Im}(a_\lambda/q)\) is orthogonal to all compactly
supported smooth tests on \(O\) with total integral zero.

Choose once a real \(\psi\in C_c^\infty(O)\) with integral one. For
each real \(\varphi\in C_c^\infty(O)\), the function
\(r=\varphi-(\int\varphi)\psi\) is allowed. Therefore
\[
\int_O\varphi b=(\int_O\varphi)\int_O\psi b.
\]
The fundamental test-function identity gives \(b=c\) on all \(O\),
where \(c=\int_O\psi b\in\mathbb R\). This also handles disconnected
\(O\): only one total-integral constraint was imposed, so there is one
constant, not a separate constant for each component. Together with
(P3),
\[
a_\lambda=i c q\quad\hbox{on }O.                       \tag{P4}
\]
Division has been used only on \(O\), where it is authorized by the
nonvanishing assumption.

## 4. Cauchy propagation through the entire connected shell

Set \(z=v_\lambda-i c U\) in \(\Omega\). It solves the homogeneous
Helmholtz equation, and its Dirichlet and \(\nu\)-normal data vanish
on \(O\). Choose a smaller nonempty smooth wall patch compactly
contained in \(O\). Extend \(z\) by zero through that patch into a
small material-side neighborhood. Its distributional Helmholtz equation
has no surface value or derivative source, because both Cauchy traces
are zero. The extension is therefore a homogeneous solution through
the patch. Such solutions are analytic in the Euclidean interior: the
lift \(e^{kt}z(x)\) is harmonic in one additional real variable.
It vanishes on an open material-side set and hence throughout a small
connected neighborhood. Interior continuation on the connected
\(\Omega\) now gives
\[
v_\lambda=i c U\quad\hbox{on all }\Omega.               \tag{P5}
\]
No analytic wall, simple eigenvalue, absence of handles, or continuation
through a conormal zero was required. In particular (P5) supplies the
inner Cauchy data on every piece of \(\Gamma\), including every zero
of \(q\). It also shows that the controls off \(O\) introduce no
further annihilator.

## 5. The observation jump determines the density completely

As an \(H^1\) field the adjoint has one trace across \(\Sigma\).
Equation (P5) makes it \(icT\). Its incoming exterior restriction is
therefore \(icE_B^-T\), by the complete exterior Dirichlet uniqueness.
The inner derivative is \(icQ\), and the outer derivative is
\(ic\Lambda^-T\). The actual jump equation, not continuation of
\(icU\) into \(G_B\), gives
\[
-\lambda=ic(\Lambda^-T-Q),\qquad
\lambda=c\lambda_* .                                  \tag{P6}
\]
This proves in particular that any continuous annihilator, initially
only in \(H^{-1/2}\), is smooth.

Conversely define a piecewise field by \(icU\) on \(\Omega\) and
\(icE_B^-T\) on \(G_B\). Its traces coincide, it has zero trace on
all \(\Gamma\), and its derivative jump is \(-c\lambda_*\).
It is an incoming solution of precisely the adjoint problem with that
density, hence is \(v_{c\lambda_*}\). Its inner derivative is
\(icq\), and (3) for the inner controls reduces to
\(c\int_O r=0\). Thus every \(c\lambda_*\) annihilates \(K\).
Nonvanishing of \(\lambda_*\) is checked in §7. This proves (5).

For the observation motion, pointwise calculation gives
\[
\operatorname{Re}(Q\bar\lambda_*)
 =\operatorname{Re}[-i|Q|^2+iQ\Lambda^+\bar T]
 =-\operatorname{Im}(Q\Lambda^+\bar T)=\delta_* .         \tag{P7}
\]
This calculation uses \(\overline{\Lambda^-T}=\Lambda^+\bar T\).
The real \(\sigma\) tests on the complete \(\Sigma\) annihilate
\(c\lambda_*\) exactly when \(c\delta_*=0\) as a smooth real
function. The two alternatives (6) follow. At no point is division by
\(Q\) used; its complete zero set remains allowed.

## 6. Duality gives range closure, without an inverse assertion

Every continuous real-linear functional on \(Y\) has the stated
pairing with a unique \(\lambda\in H^{-1/2}(\Sigma;\mathbb C)\).
The annihilator of a linear subspace equals the annihilator of its
closure. If a vector lies outside a closed linear subspace of a real
Hilbert space, its orthogonal projection onto the orthogonal complement
gives a continuous real functional separating it from that subspace.
Applying this fact to (5) and (6) proves exactly (8).

For \(t\le1/2\), a continuous dual density for \(H^t\) belongs to
\(H^{-t}\subset H^{-1/2}\), so any annihilator in that dual was already
classified above. Conversely \(\lambda_*\), being smooth, belongs
to every such dual. The same real separation argument proves the
claimed \(H^t\) closures. This is an upgrade of the adjoint's regularity
and a compatible family of weaker target topologies; it does not make
a claim in an unexamined stronger or analytic topology.

No statement here bounds control norms. In particular, density says
that each target in the stated closure can be approximated by smooth
controls; it does not assert a convergent control sequence, membership
in the exact range, or a right inverse. Positive-gap smoothing of the
inner propagation is fully consistent with the result.

## 7. Full radiation and the strictly positive off-root compatibility

The bounded-shell energy identity for the actual total field is
\[
\int_\Omega(|\nabla U|^2-k^2|U|^2)
  =\int_\Sigma\bar T Q,
\qquad \operatorname{Im}\int_\Sigma\bar T Q=0.          \tag{P8}
\]
The term on \(\Gamma\) vanishes because the complete Dirichlet trace
of \(U\) is zero. This is a bounded-domain identity. It does not
assume that \(U=p+s_D\) is outgoing.

For smooth \(f,g\) on \(\Sigma\), apply the bilinear Green identity
to \(E_B^+f,E_B^+g\) in the truncated exterior. Its outgoing-outgoing
Wronskian at infinity is zero, so
\[
\int_\Sigma f\Lambda^+g=\int_\Sigma g\Lambda^+f.         \tag{P9}
\]
Together with \(\Lambda^-g=\overline{\Lambda^+\bar g}\), this says
that the sesquilinear adjoint of \(\Lambda^+\), in the natural trace
duality, is exactly \(\Lambda^-\):
\(\int(\Lambda^+f)\bar g=\int f\,\overline{\Lambda^-g}\).
In the sesquilinear energy identity for \(w=E_B^+T\), the imaginary
outer flux equals the imaginary \(\Sigma\) flux. Its FF4 expansion
gives
\[
\operatorname{Im}\int_\Sigma\bar T\Lambda^+T
 =\lim_{R\to\infty}\operatorname{Im}\int_{S_R}\bar w\partial_Rw
 =\frac{k}{16\pi^2}\int_{\mathbb S^2}|F_w|^2.           \tag{P10}
\]
The normalization agrees with accepted fact edce6d1507222d53, part 1.
If the right side is zero, outgoing Rellich uniqueness makes \(w=0\)
in the connected exterior, hence \(T=0\). Therefore (9) is strictly
positive for nonzero \(T\). Bilinear reciprocity (P9) also gives
\(\int T\Lambda^+\bar T=\int\bar T\Lambda^+T\); thus either of
these full quadratic expressions has the same radiation term.

Using (P8), (P9), and the exact definition of \(\lambda_*\),
\[
\begin{split}
\ell_*(T)
 &=\operatorname{Re}\int_\Sigma T[-i\bar Q+i\Lambda^+\bar T]\\
 &=\operatorname{Im}\int_\Sigma T\bar Q
   -\operatorname{Im}\int_\Sigma T\Lambda^+\bar T
 =-\mathcal P(T).                                      \tag{P11}
\end{split}
\]
If \(T\ne0\), this proves \(\lambda_*\ne0\). If \(T=0\) and
\(Q=0\) as well, the same zero-extension and continuation argument
applied at \(\Sigma\) would make \(U=0\) on the connected \(G_D\).
That contradicts \(U=p+s_D\), \(|p|=1\), and \(s_D=O(|x|^{-1})\).
Thus \(T=0\) implies \(Q\not\equiv0\), and
\(\lambda_*=iQ\ne0\). Nonvanishing in (5) is now proved in all cases.

Equations (5) and (P7) give
\(\ell_*(L)=\int\sigma\delta_*\). Combining this with (P11) yields
the exact scalar requirement (12), also for approximation by continuity.
When \(\delta_*=0\) and \(T\ne0\), the distance to the closed
hyperplane \(\ker\ell_*\) is \(|\ell_*(-T)|/\|\ell_*\|_{Y'}\).
The spectral Sobolev duality in S.md gives
\(\|\ell_*\|_{Y'}=\|\lambda_*\|_{H^{-1/2}}\): the real supremum
equals the complex dual supremum by rotating a test vector. This proves
(11). When \(\delta_*\ne0\), the specified \(\sigma_0\) has
\(\int\sigma_0\delta_*=\mathcal P(T)\); hence
\(\ell_*(-T-Q\sigma_0)=0\), proving the stated approximation result.

At \(T=0\), all DtN residual terms vanish, and (6), (8) reduce to
(15). The one real annihilator survives every real outer motion because
\(\operatorname{Re}(Q\overline{iQ})=0\) pointwise. This conditional
root calculation is compatible with any independent obstruction to
the existence of a root in a particular geometric family.

## 8. Original incident work and the naive root-density error

On \(G_B\), the actual scattered field \(s_D\) is outgoing and has
trace \(T-p_\Sigma\). Thus it is \(E_B^+(T-p_\Sigma)\) there. Taking
the complete outward normal derivative gives
\[
Q=\partial_Np+\Lambda^+(T-p_\Sigma)=j_p+\Lambda^+T.
                                                               \tag{P12}
\]
This is an identity for the one fixed field \(U_D\). The expression
\(j_p\) is completely determined by the original plane and the
complete exterior DtN of the chosen test body \(B\). Equivalently it
is the conormal of the ordinary same-plane sound-soft response of
\(B\), whose existence requires no matching assumption. Substitution
in (4) and (P8) proves all three identities in (13). In particular the
incident work \(\operatorname{Im}\int\bar Tj_p\) exactly balances
the positive radiation \(\mathcal P(T)\); neither is discarded.

Finally take \(w=E_D^+[-qh+i r/\bar q]\), \(W=w|_\Sigma\). In the
shell, the bilinear Green identity for \(\bar U,w\), with fluid
normal \(-\nu\) on \(\Gamma\), gives
\[
\int_\Sigma(\bar T\partial_Nw-W\bar Q)
  =-\int_\Gamma(-qh+i r/\bar q)\bar q
  =\int_\Gamma |q|^2h-i\int_Or.                        \tag{P13}
\]
The last term is zero and the remaining right side is real. On the
whole exterior of \(B\), \(w\) is outgoing, so
\(\partial_Nw=\Lambda^+W\). Taking imaginary parts of (P13), and
then using (P9), gives precisely (14). Subtracting the contribution
of \(i\Lambda^-T\) cancels it. This independently checks the
conjugation and orientation in (P6).

## 9. What the result decides

The prescribed local complex freedom modulo its one real integral does
force constant Cauchy locking on the entire connected shell. It leaves
exactly one continuous defect for the fixed observation wall, and either
that one or none after the full real observation motion. The exact
survival test is the full function \(\delta_*\), not just a scalar
integral, and its off-root correction residual is the positive full
radiation \(\mathcal P(T)\).

For the actual 710f3a7e2925744b body one freezes an allowed positive
parameter member. The real inverse function theorem at one of its
rank-two conormal zeros isolates that zero in a smooth chart; choose
any smaller annulus compactly inside the punctured chart for \(O\).
No part of the zero or any other wall is removed from the physical
problem. This supplies the requested actual-body instance without
reconstructing the accepted finite source descent.

The proof is independent of whether the r controls have the C127/n37
nonlinear realization. Establishing that separate arrow, or obtaining
a quantitative inverse and nonlinear budget after it, is not part of
this result. No hypothetical second matched obstacle, prescribed free
source, auxiliary physical incidence, or conclusion of an exact pair
has entered the argument.


## Readback and historical headers

Native fact_get(3079f11ab880c409, with_proof=true) succeeded. Its statement plus one terminal LF equals the complete original/submitted statement, and its proof plus one terminal LF equals the complete original/submitted proof. The predecessor list is exactly [710f3a7e2925744b, edce6d1507222d53]. This is only terminal-newline normalization, with no mathematical change. Native gm_get(9b34e38709e06182) confirms the automatic verification finding and source/predecessor links. Native gm_get(f03f187f29a94ac0) still reports proof_attempt / unverified / fact_id=null with unchanged evidence; old AUTHOR_UNVERIFIED headers remain frozen history. Downstream citations must use actual accepted fact_id 3079f11ab880c409.

## Exact downstream boundary

The accepted result concerns the explicitly specified entire zero-mean real r class on O and all real smooth h and sigma. It gives one fixed-wall annihilator i(Q-Lambda^-T), the exact full-motion survival function delta*=Im(conjugate(Q)Lambda^-T), and positive radiative residual ell*(-T)=k||F_(E_B^+T)||^2/(16pi^2). It gives no physical realization, closed range, bounded inverse, analytic-width or control-cost estimate, summable geometry, nonlinear root, second wall or original counterpair. N37 4829d1a769309ea4 and independent-reader advice are not predecessors. The already accepted spherical/strong-analytic and outer-analytic endpoint restrictions keep their scopes; no fresh endpoint claim is made here.

Route worth continuing: yes, as an accepted compatibility interface for separately authorized physical and quantitative consumers. Main owns the next allocation. This round has no autonomous successor.
