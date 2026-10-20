# P_001 result

**CHECKPOINT** — general author research; no complete U/B or general branch.

RH_MODE=RETHLAS_ONLY; TERMINAL_DUAL_TRACK.
Problem `cb2d/CB2D-R001-20261016`; fresh P, requested Astra/ultra,
backend weights UNKNOWN. Original hard end: 2026-10-21T01:14:23Z.
The first substantive derivation was frozen at
2026-10-20T19:47:11.0146914Z, before any current C exchange.
SHA256: `175843bedb43b3432403b65496021e0ab13a13499d3c36b8f82f6e8753e19b1c`.

For any actual wall define

\[
 \mathbf q=(\Re q,\Im q)^T,\qquad
 \mathsf M_D(o)=\int_{\Gamma_D}(x-o)\cdot\nu_D\,
                              \mathbf q\mathbf q^T ds.
\]

The strongest formula is the exact complete-wall relation

\[
 \boxed{\mathsf M_+-\mathsf M_-
       =2k^2\int_{D_+\setminus\overline D_-}
          (\Re U_-,\Im U_-)^T(\Re U_-,\Im U_-)\,dx\succ0}
\]

at every hypothetical original nested equal-data pair. The difference is
independent of o. In scalar complex notation its strict condition is
Delta I>|Delta J|, where the two boundary differences use |q|^2 and q^2.
It allows all normal zeros, arbitrary smooth Jordan walls and all resonances.

For a nonnested pair the complete hull satisfies
M_*-M_j=2k^2 sum_{V in Q_j} int_V u_j u_j^T \succ0 for each j.
Each full Q_j includes hidden fluid; the two fields there are not equated.
Their two positive mass matrices need not be ordered.

The derivation also gives the exact nonlinear off-root formula
M_+-M_-=2k^2 G_A+C_o(T,b), with
T=U_-|Gamma_+, b=partial_nu U_- and actual q_+=b-Lambda_out T.
Section 6 retains every tangential, mixed and full DtN term and proves a
trace-norm bound. The correction is not generically quadratic in T.

**First open arrow:** the complete original incoming condition, imposed
on both real phases and both complete walls, has not supplied an
incompatibility with these positive comparison mass matrices. Equal F
determines the translation-force matrices, including
int nu q^2=-2ik d F(-d), but has not been shown to impose the required
opposite order on the dilation matrices. Thus no whole original branch
is newly excluded.

Other routes were actually calculated:

- The plane gauge gives equal, orthogonal Dirichlet energies for its two
  real phases. The formula holds for every bounded Dirichlet eigenfield,
  so it does not isolate original-plane realization.
- The full incoming coefficient test requires b_n=c_n/2 for every integer
  n. A smooth bounded real nodal annulus with incoming Dirac terms is
  constructed exactly, disproving a proposed smoothing shortcut. Its
  embedding in p+epsilon^(-1)H_0 has no complete complex wall; the original
  optical theorem explicitly rejects it. It is not a counterpair.
- Multiplying the fixed actual U by exp(tau Phi), Phi holomorphic,
  leaves the exact body source 4 tau exp(tau Phi) Phi' partial_barz U.
  No correction tending to zero in L2_loc can make that field homogeneous.
  This blocks that particular CGO transfer, not CGO mathematical tests.

**Next executable general proof attack:** compute the complete incoming
coefficient map on the actually continuable part of the full real
comparison eigenspace, using the exact circle formula (7.4). Test the two
independent atomic columns at d and -d together with their entire smooth
remainders, against the mass Gram form above. Section 10 writes the
all-integer system explicitly. Finite dimension and a single real nodal
wall cannot replace this simultaneous two-phase calculation.
`SCOPE_CLARIFICATION_001.md` specifies that a general continuation is first
handled as a coefficient sequence; a distributional atom split requires
its own growth condition. Both actual phases satisfy it by (7.5)--(7.6).

| Grade / original branch | Disposition |
|---|---|
| U | Not established |
| B | Not established |
| N | No certified near-root or controlled nonlinear sequence |
| P | No complete general branch; no promotion requested |
| D | Scoped author identities and rigorous failed-route diagnostics |
| General N2 / X2 | Both OPEN |
| X0 / M | No change or new exclusion |
| Full numerical residual / root radius | UNKNOWN; none computed |
| Whole verifier / Lean | Not submitted / no success claimed |

The full proof, scopes, false steps, reproduction instructions and reading
dependencies are in `PERSONAL_DERIVATION_001.md`. No current C work,
nested model, Git, Goal, memory/search MCP, service repair or old-file
change was used. A supported local paper download failed authentication;
the failure is preserved and no theorem from that paper carries the work.
This freezes P_001 only. Main retains round scheduling and stopping.
