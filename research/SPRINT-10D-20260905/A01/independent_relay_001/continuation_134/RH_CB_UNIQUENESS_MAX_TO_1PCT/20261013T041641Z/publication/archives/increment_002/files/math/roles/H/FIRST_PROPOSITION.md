# H: first actual proposition and applicability arrow

RUN_ID=20261013T041641Z. RH_MODE=RETHLAS_ONLY. AUTHOR_UNVERIFIED.
History visibility: TASK, run contract, J-U001; no peer verdict used.
Requested model/effort: gpt-6-astra/ultra; expected inheritance; backend UNKNOWN.
No descendants, memory/theorem-search/fresh calls, Goal/Git/service actions.

## Proposition H-P1

Under the actual J-U001 strict nesting hypotheses, put Omega=D2\cl(D1) and
E_k=ker(-Delta_D,Omega-k^2), with the full real Dirichlet eigenspace.
If the original one-plane far fields agree, dim_R E_k >= 2.

## Proof

Rellich and connectedness of G2 imply U1=U2 throughout G2. The smooth trace
of U1 on Gamma2 is zero, while its own trace on Gamma1 is zero. Thus Re U1
and Im U1 restricted to Omega belong to E_k. Suppose they are real linearly
dependent. Then there are real a,b, not both zero, for which
a Re U1+b Im U1=0 on Omega. This real Helmholtz solution vanishes on an open
subset of the connected actual G1, so unique continuation gives its vanishing
throughout G1. At infinity it equals
a cos(k d.x)+b sin(k d.x)+O(1/|x|). For any fixed t choose a unit e perpendicular
to d and x=t d+R e. Letting R tend to infinity gives
a cos(kt)+b sin(kt)=0 for every t, forcing a=b=0. This contradiction proves
real linear independence and the claimed dimension bound.

## Dependencies and scope

Exterior uniqueness/Rellich, interior unique continuation for constant real
Helmholtz operator, smooth boundary regularity and the actual outgoing O(1/r)
asymptotic. No simple-spectrum assumption or continuation through solid is
used. This excludes only nonresonant/simple-eigenvalue shells. It does not
prove general N or CB, and does not make a finite-dimensional distribution
space contain only regular incoming profiles.

## First open applicability arrow

For arbitrary smooth strict nesting, exclude the higher-dimensional shell
eigenspace from containing a solution with the original unit-plane incoming
profile and its actual exterior outgoing response. Finite dimension alone
does not exclude a delta profile.

## Reproduction

Check J-U001, apply real unique continuation only in G1, and use the transverse
line x=t d+R e at infinity. No numerical assertion and no service acceptance.
