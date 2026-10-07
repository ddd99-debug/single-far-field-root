# B native connected torus full-response diagnostic

AUTHOR_RESEARCH, pending exact independent review. This is a bounded construction exclusion, not P1/P2 or the original target theorem.

Fix the original k>0,d and coefficient-one incident exp(ik d·x). Normalize only x=Oy/k with Oe3=d. In normalized coordinates rho=sqrt(y1²+y2²), define the complete finite solid tori

    D_R,1={(rho-R)²+y3²<1},
    D_R,2={(rho-R)²+y3²<4}.

There exists a finite R_*>2 such that for every fixed finite R>=R_*, these two smooth strictly nested, disjoint-boundary CB materials have different entire complex far fields for the same original plane. Each whole material is connected, each whole boundary is connected, and each full exterior (including central-hole fluid) is connected. They are solid tori and are NOT SC.

The source-specific tested quantity is the actual total field U_R,1 on the whole outer torus, pulled back to its meridian by

    X_R,2(theta,phi)=((R+2cos theta)cos phi,
                      (R+2cos theta)sin phi,2sin theta).

For normalized p=exp(iz), exact symmetry makes this field independent of phi. There is a finite constant K, independent of R>=R0, such that its COMPLETE meridian trace V_R satisfies

    ||V_R-V_disk||_C(S1) <= K R^-1/2,

where V_disk is the entire actual two-dimensional sound-soft unit-disk total field for incidence exp(iv), evaluated on radius2. This is obtained from the full interacting one-torus combined-field inverse and the full physical source area, retaining every meridian Fourier degree and its finite-R coupling. It is not a diagonal approximation to the finite-R torus.

Its third meridian Fourier coefficient obeys the exact strict bound

    |(V_disk)_3| >= delta0,
    delta0=2 log(2)/(pi |H_3^(1)(1)|)>0.

Thus for R large enough that K R^-1/2<=delta0/2,

    |(V_R)_3| >= delta0/2 >0.

If the two actual torus far fields were equal, exterior continuation and the larger complete zero wall would instead imply V_R=0, contradiction. The finite threshold is existential in rigorously defined operator constants; no numerical value or computational certificate is claimed.

Dependencies: exact C095 ring-kernel, uniform first-derivative, source-area and positive-disk-inverse modules, fully reproduced in evidence/C095_TORUS_OPERATOR_EXACT.tex and read completely. Their estimates are applied at fixed tube radius1; the new separated-target estimate on radius2 is proved in TORUS_PROOF.md. The old small-tube beam coefficient, degree -2, central inverse and certificate are not used.

Scope excludes only this specified sufficiently large-major-radius torus family. It does not show a far-field norm lower bound, a limit at a fixed spatial observation compact, any SC result, or any full-class CB uniqueness. Whole-device feedback cancellation remains a separate diagnostic. First open arrow: a source-specific return/feedback estimate for a genuinely coupled connected geometry beyond this rejected native torus mechanism.
