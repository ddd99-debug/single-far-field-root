# R015 R_001 result

Verdict: CHECKPOINT. RH_MODE = AUDIT_RH. Stage finished; R015 remains
active under the coordinator. Requested gpt-6-astra/ultra; backend
weights UNKNOWN. New mathematics below is R author work awaiting
nonauthor review. No current P/C/main draft was supplied in this stage.

## Strongest exact result

For a fixed smooth nested shell A, a real protected deformation Theta=id+V,
and an exact finite spectral projection P containing every resonant mode,
the full pulled-back shell equation reduces exactly to

    M(V)=P T0 P+P E P-P E Q(Q T0 Q+Q E Q)^(-1)Q E P,
    w_a=a-(Q T0 Q+Q E Q)^(-1)Q E a.

The original physical endpoint is equivalent to the COUPLED equations

    M(V)a=0,
    N_V a=q_(Theta(Omega)) composed with Theta.

The second equality is a whole boundary equality for the actual outer
normal source, not a free coefficient choice. At any original nested
same-data endpoint dim_R ker M(V)>=2.

Let delta=||DV||<=1/2, r=7delta^2/(1-delta)^2, epsilon=2delta+r, and
mu=inf_Q |(lambda_j-k^2)/(lambda_j+k^2)|. For epsilon<mu,

    ||M(V)-(P T0 P+P E1 P)|| <= r+epsilon^2/(mu-epsilon).

Thus a second-smallest singular value of the linear approximation above
that explicit bound excludes the nonlinear endpoint. At an exactly
double reference eigenvalue the WHOLE 2 by 2 reduced matrix must vanish,
not just its determinant. All complementary modes and all original
resonant modes are retained.

Separately, section 10 derives an actual full L2 far-field remainder:

    ||F_(Theta(D))-F_D-DF_D[V]||_L2
      <= (C_R^out ||U_D||_H / mu_D)
             [r+epsilon^2/(mu_D-epsilon)],

where mu_D=1/||T_D^(-1)|| for the COMPLETE outgoing forward operator and
epsilon<mu_D. These norms are defined and finite; no candidate-specific
numeric inverse bound or contraction is claimed.

## Interface finding and concrete challenges

The standard identities were reconstructed from complete supplied
C001/C002 and R013 section 9:

    R=B_Sigma T,  q_Omega=b-Lambda_Sigma T,
    DR=B_Sigma(DT-g Lambda_Sigma T).

Root equivalence therefore does not identify off-root Newton equations.
The radiation factor is 1/(8pi) with original measure dtheta. Normal
zeros, both real controls, the shell body field, and all tails remain.

The attempted upgrade 'double shell resonance implies physical closure'
fails: resonant concentric annuli have finite angular normal-trace spans,
while the actual outer-circle plane-wave source has nonzero coefficients
at EVERY integer order. A universal sign obstruction also fails the
exact common-translation test. Sign-definite shell motions instead admit
the explicitly paid local nonlinear exclusion in section 8.

## First gap and next attack

Exactly one first open arrow: solve the reduced spectral equation AND
the complete actual outer Cauchy equation simultaneously on a protected
non-diagonal geometry, or prove them incompatible in the stated class.

Next attack: apply the full normal-trace projection defect (7.4) to a
mature nonlinear candidate and test its proposed controls against both
equations. For an actual inexact far-field step, evaluate the constants
in section 10 in the SAME L2 output norm. No renewed 2/6 certificate or
radius scan is justified by this stage.

## Exact scope

| Item | Stage status |
|---|---|
| U | Not established |
| B | No exact original-plane counterpair |
| N | No certified continuable non-diagonal near-root |
| P | No complete general original branch |
| D | Author spectral/Cauchy reduction, explicit nonlinear bounds, standard interface reconstruction, and failed upgrades |
| General N2/X2/X0/M | Remain open; no branch promotion |
| Prior finite-fiber / R014 linear result | Exact prior scope unchanged; not rerun |
| MAIN005 | Read for scope only; no inherited acceptance or carrying numeric claim |
| Whole verifier / Lean / final nonauthor audit | Not submitted / not run / not claimed |

The proofs and geometry/reach bounds are in TARGETED_CHALLENGE_001.md.
FIRST_REPORT_001.md was frozen before author exchange and remains
unchanged. The Node exact polynomial replay passed eight algebra
predicates; its raw output and both interpreter attempts are preserved.
The external PDF download failed authentication and was not retried;
no theorem from that paper is used. No memory/search-service retry,
nested role, outside file read, Git/Goal/service operation, permission
change, or controller stop was performed.
