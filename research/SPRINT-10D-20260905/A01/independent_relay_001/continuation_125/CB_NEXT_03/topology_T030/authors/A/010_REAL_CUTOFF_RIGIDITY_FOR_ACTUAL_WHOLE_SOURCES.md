# A010 — smooth real localization cannot preserve the complete actual sources

Evidence: AUTHOR_RESEARCH, NOT_SUBMITTED. This is a substantive follow-through on the support result and ROOT's localized-regrouping question. It is a conditional construction constraint, not full CB uniqueness or a realized matching pair. No reviewer/service acceptance or novelty claim is made.

## Exact proposition

Let the original distinct actual coefficient-one-plane CB same-data pair be as in A004, with V=W1-W2 and S=support(V). Use the separately reconstructed whole-wall inclusion Gamma1 union Gamma2 subset S. Let chi be a real C-infinity compactly supported function. If

    (Delta+k^2)(chi V)=chi (Delta+k^2)V                  (A10.1)

as distributions on R3, then chi is constant on S. Thus chi V=bV for one REAL constant b. The converse holds whenever chi=b on a neighborhood of S.

In particular a smooth real cutoff that takes value0 on one nonzero part of the actual discrepancy and1 on another must introduce a nonzero commutator source. The conclusion does NOT follow merely by saying that S is connected; the proof uses the complete actual one-wall sources and original plane.

## Domains, norms, source and ordinary product rule

The own zero extensions and V are H1_loc, continuous, and V has compact support. Smoothness up to compact original walls gives bounded local gradients; the proof only needs H1 and continuity. All sources retain their actual material-to-fluid orientations:

    LV=q1 delta_Gamma1-q2 delta_Gamma2,    L=Delta+k^2.

For a smooth real chi,

    C_chi := L(chi V)-chi LV
           =2 grad chi.grad V+(Delta chi)V             (A10.2)

is an L2 function of compact support. This is a VOLUME commutator, not an added physical surface source. No original wall is shortened, no field is evaluated in its solid, and no spectral projection is discarded.

## Step1: no commutator implies a weighted real energy identity

Under A10.1, C_chi=0 almost everywhere. Put rho=|V|^2. The Sobolev product rule gives

    div(rho grad chi)=Re(conjugate(V) C_chi)=0

distributionally. Indeed grad rho=2 Re(conjugate(V) grad V). Testing against the real chi and integrating by parts yields

    integral_R3 |V|^2 |grad chi|^2 =0.                (A10.3)

All integrals are finite since V is compactly supported and H1; chi is smooth. It follows that grad chi=0 wherever V is nonzero. Continuity of V and grad chi then gives grad chi=0 on the closure S. No positive lower bound on V or its normals has been assumed.

## Step2: whole-boundary constants and actual single-wall exclusion

Because Gammaj is a connected smooth surface contained in S, all tangential derivatives of chi on it vanish. Hence chi|Gammaj=bj for a real constant bj. The inherited source in A10.1 is exactly

    L(chi V)=b1 q1 delta_Gamma1-b2 q2 delta_Gamma2.

Subtract b1 LV. The compact function Z=(chi-b1)V satisfies

    LZ=(b1-b2) q2 delta_Gamma2.                       (A10.4)

If b1 differs from b2, Z/(b1-b2) is a compact solution with the ONE COMPLETE ACTUAL source q2 delta_Gamma2. This is impossible by the independently reconstructed A009 single-wall step: subtract T2=W2-p, a globally defined mathematical field equal to actual s2 in G2 and -p inside D2. The difference is entire homogeneous outgoing, hence zero. The compactness would force actual s2=0 throughout connected G2 and p=0 on its whole Dirichlet wall, contradicting |p|=1.

Therefore b1=b2=b. Equation A10.4 is now homogeneous with compact support, so Z=0. Thus chi=b wherever V is nonzero, and by continuity on all S. This closes the proposition without assuming path connectedness of S or connectedness of its interior. It also avoids invoking Sard's theorem to infer constancy from a vanishing gradient on a potentially complicated connected compact set.

## What the result says about actual field blends

For a proposed smooth local blend

    W_chi = W2+chi(W1-W2),

the original p and far field are unchanged near infinity, because V is compact. Its exact source is

    L W_chi = chi q1 delta_Gamma1
             +(1-chi) q2 delta_Gamma2 + C_chi.        (A10.5)

If one promises to retain only the inherited whole-wall surface sources and no new volume source, A10.1 is precisely the necessary condition. The proposition then permits only the GLOBAL blend W_chi=bW1+(1-b)W2. A genuine0/1 selection on two nonzero parts cannot meet that promise.

C084's successful cutoff has transition in E where the actual defect is zero, so it satisfies A10.1. In CB the present result explains why an attempted internal smooth localization cannot gain additional freedom by arranging a cancellation of commutator terms inside active fluid: the weighted identity and actual whole-source condition still force one global coefficient.

## Scope and first unpaid bridge

This does not exclude a nonsmooth cut along newly constructed complete zero walls, a new geometry with recomputed physical fields, a nonmultiplicative construction, or a genuine all-boundary solution of the full matching problem. Such proposals need their own complete sources, traces and physical realization. A10.1 is an explicit condition, not something automatically possessed by every conceivable competitor.

It does not assert connected int(S), connected filled blocks, a neck estimate, support(LV)=Gamma1 union Gamma2, or a coercive estimate for almost-commuting cutoffs. There is no quantitative stability claim.

First unpaid terminal bridge: the arbitrary original-p pocket/source system is not restricted to smooth multiplicative localizations of an already hypothetical pair. The real-cutoff obstruction therefore does not exclude that pair or construct a new one.

## Dependencies and reproducibility

Minimal dependencies: whole-wall inclusion A004 with its full local proof dependency; the distributional zero-extension identity; elementary Sobolev product/integration identities; connected original walls; and the actual one-wall compact-source impossibility proved in A009. No C084 theorem, spectral inverse, public theorem, finite mode or computational certificate is used in this proof. Reproduce A10.2–A10.4, checking REAL chi and the global mathematical definition T2=W2-p.

Correctness remains author-level. The energy identity itself is standard; the exact conclusion combines it with the complete fixed-p source and whole-wall constraints. Its documented-prior/world novelty has not been established. Its useful scope is the explicitly stated source-preserving smooth localization rule.
