# Stage11 N04 natural round report

Worker stage11n. Actual report clock: 2026-10-13 20:04:11 UTC.
Execution backend: PHAROS. This completes the bounded N04 author
assignment, not Stage11. The original ALLSTOP remains
2026-10-14T05:01:03.796838UTC. No stage or Goal status was changed.

The complete mathematical objects are:

- stages/20261013T170103Z/authors/N/round04/SOURCE_INTERFACE_COMPLETE.md
- stages/20261013T170103Z/authors/N/round04/ENERGY_DERIVATION.md

Both are AUTHOR_UNVERIFIED. No fact_submit was authorized or made, no
independent verifier was called, and there is no new fact_id. General
N and general CB remain OPEN; no scoped original pair was excluded.

## Work completed

The first object is ONE precise statement and complete proof of the
whole N03 finite-shell/source interface. It contains both inclusions in

    ker B*={r_e:e in the ENTIRE complex shell eigenspace E_Omega},

with weak jumps, smoothness of recovered kernel densities, every shell
component and all resonances retained. It supplies the actual incoming
conormal source G_j^dagger g=(partial_nu-N_j^-)Hg, rather than only its
boundary equation; proves the bounded invertible correction
M=I-i alpha T*T A and M ker B=ker B*; and retains the actual original
and next outgoing sources

    r=M z_d=z_d+i alpha T*F,
    Delta F=TBr/(i alpha),
    r_(HF)=T*F+i alpha T*mathcal F_+F.

The entire incoming-transfer defect and the common regular-input bound
dim K_2<=dim E_Omega-2 are included. The physical endpoint is the whole
D_+ equality S_+r=p, not merely a boundary trace. The auxiliary 2x2
unitary example is explicitly outside the physical proposition.

I read Main11 and Main12 fully and compared their exposed arguments
with N03. The same kernel mechanism is not counted twice. The complete
candidate reproduces both the N03 incoming-gluing converse and the
Main12 layer-difference converse; the latter keeps the interior
Dirichlet mode until its COMPLETE Neumann trace vanishes. Neither note
is an unverified predecessor. The final file obtains finite dimension
directly from accepted B=I+compact, after the kernel isomorphism.

The second object carries out the fixed ORIGINAL-direction energy test.
The equal-eigenvalue mean-momentum relation for complex multiplicities
is already accepted in 4cd51a75ed22d09d; it was cited and reconstructed,
not presented as a new result. The new complete cross calculation is

    I_e=integral_Omega D_d e.dot conjugate(D_d v_e)
       =integral_Gamma+ r_e x.dot conjugate(D_d psi_e)
        -integral_Gamma- q_e x.dot conjugate(D_d psi_e)
        -2k²||e||².

Every normal and tangential derivative is displayed before simplification.
The inner shell/material normal jump is retained explicitly, and the
full v_e energy is evaluated on BOTH Omega and D_-. At psi_e=p on the
whole D_+, I_e=-2k²||e||² and ||D_d v_e||²_D+=2k²||e||². Thus this
proposed sign consumer returns the full Rellich identity exactly.

A nonconstant original-direction weight was also expanded, including
its explicit volume commutator R_w, the normal derivative of the weight,
and the actual sourced current. Its endpoint is the corresponding
weighted Rellich return. Targeted memory search found the older A33
exponential-stress calculation, so that mechanism is acknowledged as
overlap and not offered as a new general estimate.

I then tested a genuinely different bounded nonlocal pairing. For fixed
mu>0 set R_mu=(-Delta_D+ +mu²)^(-1), E=1_Omega e inside D_+,
f=D_d E, B_mu=R_mu f and zeta_mu=-div B_mu+ik d.dot B_mu. The complete
source formula, with Q_mu(E)=(f,R_mu f)>0, is

    (k²+mu²)(D_d v_e,B_mu)
      =conjugate(I_e)
        +integral_Gamma+ D_d v_e.dot partial_nu+ conjugate(B_mu)
        -integral_Gamma- q_e conjugate(zeta_mu).

The inner term includes its normal derivative, mean curvature,
tangential derivative of q_e and both gauge contributions. The outer
term retains normal and tangential components of D_d v_e. The exact
two-wall value is

    integral_Gamma+ r_e conjugate(zeta_mu)
      -integral_Gamma- q_e conjugate(zeta_mu)
       =sum_(l,a) [(lambda_l-k²)/(lambda_l+mu²)] |f_(l,a)|²
       =2k²||e||²-(k²+mu²)Q_mu(E).

All Dirichlet modes of the WHOLE D_+ are present; lambda_l=k² modes
still contribute to Q_mu(E). Positivity of R_mu does not sign the
different form I-(k²+mu²)R_mu. The limited sign check uses ordinary
eigenvectors only to refute that unconditional operator inference; it
does not replace the actual source and is not a physical counterpair.

At the original plane endpoint the full wall value pays exactly the
negative cross term. This second test therefore also provides no
independent opposite bound. The retained term has been evaluated,
rather than hidden in a norm definition or assigned a sign by renaming.

## Published evidence and dependencies

Published findings:

- e7852310ce1bc2aa: first complete original-direction cross formula.
- 2b3a654e53edebfe: change to the whole-D_+ positive-inverse test.
- ff8e6c5298b43c4d: complete source-interface first freeze.
- f62e8d9b4fb1e1f4: complete energy derivation.
- 4bc6eb44c9c07339: exact failure synthesis for the sign implementations.

The final source file differs from its first published body only by
replacing the standard compact-embedding sentence with the explicit
finite-kernel argument using accepted B=I+compact. Its conclusions are
unchanged. The saved full object and object hashes identify that version.

Only 2abf707933a28273 carries the source-interface proof. The energy
body additionally uses 4cd51a75ed22d09d at part 1 / proof §§0,2.
The exact carrying clauses and fresh read scopes are in DEPENDENCIES
and READ_LOG. New results are proved inside their respective whole
manuscripts and are not used as accepted facts.

The actual historical C087 REQ3 statement and proof §§2–5 were read.
Its E⊂rad(Q|X_H) scope and exact original-e correction cancellation
were retained. No acceptance was inferred from its filename, and it
was not confused with REQ4. No external theorem or PDF version was
newly imported in this round.

## Continuation decision

Route worth continuing: **uncertain** for a new general-N source
estimate; **no** for repeating these local-weight or positive-inverse
identities alone. The complete kernel/source interface is worth
preserving and, if main later releases it, reviewing as one whole lemma.

The first unpaid arrow is an independent physical restriction on the
SAME complete r=M z_d, or on the explicit mixed wall response above,
that conflicts with the original plane. The derived equalities do not
give that restriction. A demand for strictness at the endpoint merely
restates the original unproved condition.

Recommended next step: compare this fully evaluated source response
with the main's global source restriction before selecting another
multiplier. Do not repeat automatic commutation, the unitary flux
identity, the local weighted Rellich return, or positivity of a test
inverse without controlling its complete correlated wall term.

The exact assignment copy, FIRST_FORMULA, complete candidate,
ENERGY_DERIVATION, DEPENDENCIES, READ_LOG, NEXT_GAP, STATUS and object
hash list are saved in authors/N/round04. Local memory records the
argument and branch decision. This report satisfies the round-report
contract.

No helper, descendant, mathematical computation, physical construction,
new measured incidence, shape optimization, account/model/Goal/Git/API
configuration or control change was made. Installed CLI version remains
UNKNOWN because --version is unsupported; actual worker-bound Pharos
retrieval and publication calls succeeded. This report does not close
the stage or authorize an automatic next stage.

