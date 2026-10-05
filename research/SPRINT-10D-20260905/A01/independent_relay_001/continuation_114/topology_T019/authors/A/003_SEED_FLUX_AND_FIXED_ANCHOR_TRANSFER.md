# A003 — root scalar input checked; fixed-anchor transfer not established

## Statement and hypotheses

The root steering001 calculation is a diagnostic at the exact C095 two-sphere seed, with original coefficient-one p, a,b=a+2pi, u in [2/25,9/100], v=1/10 and zeta=u+iv. The ACTUAL research object remains the attained nonspherical S(t0). No anchor is replaced, shrunk or reselected in this file.

## Exact calculation

H0(r)=-i e^(ir)/r. The whole degree-zero component of W[p] is

    j0(r)-H0(r)j0(a)/H0(a)=e^(-ia)sin(r-a)/r.

For m=-i H0(a)j0 its whole response is

    W[m]=-sin(r-a)/(a r).

The material-outward derivatives at r=b are respectively e^(-ia)/b and -1/(ab). The normalized auxiliary seed field is W[m]/zeta+W[h]; the last term has degree3 and its sphere integral vanishes. This is exact full-harmonic orthogonality, not a truncation of the plane. Consequently

    Omega_s,0=4pi b v/(a |zeta|^2)>0,
    Omega_s,P=4pi b Im(e^(-i(chi+a))/zeta),
    |Omega_s,P|/Omega_s,0 <=a |zeta|/v.

Using only the already proved a<71/100 and u/v<=9/10,

    (a |zeta|/v)^2 < (71/100)^2 (181/100)
                    =912421/1000000
                    <921600/1000000=(24/25)^2.

The gap is the exact rational 9179/1000000. Thus, for EVERY real chi and |ell|<=1,

    Omega_s,0+ell Omega_s,P > (1/25)Omega_s,0.             (F1)

This confirms the signs, source normalization and all-angle justification of the root input. There is no scanned phase and no invented loading. The only finite arithmetic is the displayed integer multiplication, which is reproduced in exact_arithmetic.ps1 / exact_arithmetic.log; the field identity is analytic.

## Exact missing transfer budget

Compare the actual fixed-anchor data to this diagnostic at the SAME u*,chi* in the uncentered source frame. Define

    epsilon0=|Omega0-Omega_s,0|,
    epsilonP=|OmegaP-Omega_s,P|.

They include source change t0(p-q0), the full actual geometry, the actual outgoing re-solve, normal changes, actual current area, and any synchronized frame conversion. They are not errors of a finite matrix or mode sample. For the actual fixed-wall slice,

    Omega(t)=beta(Omega0+ell OmegaP)
       >=beta[(1/25)Omega_s,0-epsilon0-|ell|epsilonP].     (F2)

Therefore a sufficient full-slice positive reserve is

    epsilon0+epsilonP < Omega_s,0/25.                    (F3)

No bound establishing (F3) at the ALREADY FIXED t0 is present in the read C111 or C113 carrying premises. C111's selected tau is constrained by the implicit-map derivative variation, global seed-root exclusion, Gamma lower bound and old geometric/field domain. Those conditions do not contain (F3). Continuity would permit another sufficiently small tau for (F3), but substituting it would change the frozen object and is not done here.

For a pointwise pulled-back normal/area comparison, if b*=b_s+Delta b and j*=j_s+Delta j, then

    integral(b*j*-b_s j_s)=integral(Delta b j_s+b_s Delta j+Delta b Delta j).

The cross term must remain. Declaring just a small normal error does not pay this integral without its norm, source and area factors.

## A precise conormal route, and why the available constants do not finish it

Let Lambda_B=j_B T_B be the ACTUAL full outgoing exterior conormal of the outer body, in fixed dOmega measure. For a total field V=J+outgoing with B trace f, exterior uniqueness on the exterior of B gives

    j_B partial_n V=j_B partial_n J+Lambda_B(f-J|B).       (F4)

Thus for the anchor f=0,

    Z0=integral[j_B partial_n J0-Lambda_B(J0|B)]dOmega,

and for the normalized plane response,

    ZP=integral[j_B partial_n Jp+Lambda_B(fP-Jp|B)]dOmega,

with Omega0=Im Z0 and OmegaP=Im ZP. The field on B in (F4) is the actual P_A solution, restricted to B's physical exterior; the B outgoing solve is independently determined by its full boundary data. No opposing solid evaluation occurs.

The bilinear symmetry of Lambda_B also writes its integrated term as the pairing of f-J|B with Lambda_B 1. This permits a source-specific scalar estimate in principle, but does not supply one. C113 V5–V6 bound a conormal difference only after its actual geometric and complete forward-inverse constants are furnished. The epsilonP budget additionally needs the full fP trace difference (or a bound of its pairing with the actual Lambda_B 1). Neither a one-sided output tail nor the seed zero-mode identity bounds that changed-geometry pairing. No actual values for these missing terms have been manufactured.

## Nonautomatic actual fact that survives this failed transfer

A002 (A9)–(A10) proves |K(i fP)|>=5 at this fixed positive anchor from its exact old transversality. Thus fP is nonzero on these walls. This actual coefficient property does not control OmegaP: K is a different full real compatibility map, not the integrated physical conormal. It also does not prove the withdrawn VP!=0.

## Scope, first unsupported line, reproduction

(F1) is established for the exact seed. (F2) is an exact conditional error budget. The first unsupported line in this route is (F3) at the fixed attained S(t0). Its absence is missing evidence, not a counterexample to (F3) or to continuation. No signed joint inverse, original-p pair, new exact state, protected tube or enlarged coverage follows.

Dependencies: root steering001 is the candidate being tested, not a premise of correctness; C095 infinite_inverse seed formulas and a<.71; packet002 whole-field/conormal definitions and V5–V6; C111 (8)–(10) for the actual scope comparison. Reproduce the trigonometric identity, sphere orthogonality, exact integer inequality, then evaluate the actual terms in (F2) only when an independently paid full-field estimate is available. No new scattering computation was performed.
