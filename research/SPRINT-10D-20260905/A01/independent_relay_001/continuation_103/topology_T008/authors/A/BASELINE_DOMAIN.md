# Exact baseline domain and old/new comparison

AUTHOR_RESEARCH; RH_MODE=RETHLAS_ONLY. This reconstructs mathematical premises from full staged proofs, not historical verdicts. No torus return is used.

## Statement of the old domain

The C095 local-input section uses the real Banach space of complex-valued axisymmetric regular Helmholtz fields

    X_L={g=sum a_l (2l+1)!! j_l(r)P_l(mu): sum |a_l|L^l<infinity}.

Its complete angular spaces use orthonormal zonal harmonics and

    ||f||_(tau,s)^2=sum_(l>=0) exp(2tau l)(l+1)^(2s)|f_l|^2,
    p_*=1/4.

Choose a sufficiently small compact I inside (0,1), with Qbar=a/b in its interior. Choose sigma_*>0 and H0>Hinf>max_I log(1/Q)+sigma_*. In the actual iteration Hinf=H0-8delta0, delta_n=delta0*2^(-n-1), H_(n+1)=H_n-8delta_n. L is chosen BEFORE the input radius, large enough that the required complex embeddings and derivative neighborhoods are inside |x|<=M with 3M<L and positive margin.

The uniform input domain is

    lambda=(u,chi) in [.08,.09] x (R/2pi Z), v=1/10,
    ||g-q0(lambda)||_L<rho0.

The radius rho0 is existential. Neither a numerical rho0, a maximal t interval, nor the entire coverage set of the selected section is supplied. A smaller radius chosen for a new estimate is not a new continuation interval.

## Geometry, fields and lower bounds

The real-symmetric common meridian map Phi is close to bw in the norm

    max_(0<=j<=12) sup_A_H |(w partial_w)^j(Phi-bw)|.

The two revolved curves correspond to |w|=Q and |w|=1. Positive radius, injectivity, nesting, positive separation, ball-like material interiors and connected exteriors follow from small real C2 distance with the retained margins. Actual fields are evaluated in the complete exterior of the inner material; the outer wall lies there. A positive limiting annulus supplies every fixed real spatial derivative on smaller domains.

The source controls are precisely the two entire Q_j in C095 an:control-definition, with REAL coefficients. The theorem solves

    g+c1 Q1+c2 Q2+w=0 on BOTH complete walls,

where w is the actual whole-exterior outgoing solution. Its t-path is zero-control only when the actual selected c is exactly zero.

The inverse requires the full outgoing transfer, both actual normals, the corrected r=0,4 input regularities, and the actual projection. Put zeta=u+iv,

    R f=(zeta f#-bar(zeta)f)/(2iv), S f=(f-f#)/(2iv),
    b_R=R c_b, J_b f=S f-(S c_b/b_R)R f.

The denominator 2iv is fixed. At the seed b_R=alpha=-1/(ab), gamma=-1/a^2, and the real scalar shell-flux coefficient is -4pi b^2 v alpha. A sufficiently small old neighborhood preserves nonzero b_R on the FULL declared complex ellipse and a nonzero actual flux coefficient with true surface measure. Nonzero physical normals at real points alone do not imply either complex reciprocal bound.

## Complete high rows and finite input

All physical rows l>=3 are solved, with row l=n+3 normalized by

    D_n(Q)=(Q/Qbar)^(n+1)D_n(u),

where the original definitions distinguish n<32 and n>=32. Keeping Qbar in this formula when Q changes is invalid. Rows 1,2 are the remaining compatibility coordinates. The deformed constant row is recovered by weighted physical flux; it is not identically the old zero row.

The old complete-tail estimate includes backward columns and has off-diagonal row sum <.035965. The stored directed finite input, read together with its ORIGINAL Decimal/Fraction code and exact payload, supplies the full preconditioner bound <.288140 on [.08,.09] and preconditioner norm <5.623. The proof combines this with every tail row and then establishes the weighted Hilbert completion, rather than inferring an l2 inverse from l-infinity alone. The two boundary determinant enclosures are (53365,53367) at .08 and (-41184,-41181) at .09. These are historical computational premises with their full tail error bound; no certificate was rerun here.

The corrected conormal estimate is A_tau^(r+1/4) -> A_tau^(r-3/4) for r=0,4, not an estimate with undifferentiated input at positive r. The original correction ERRATUM_1364 was read in full.

## What regularity is actually established

The original selected iteration proves continuity in fixed smaller analytic geometry norms, modulus, controls and fixed-sphere outgoing Cauchy data. It proves real residual bounds

    e_n <= A_*^-1 2^(-40n)(A_*e0)^(2^n),
    ||Delta Phi_n||_(12,H_(n+1))<=C delta_n^-15 e_n,
    |Delta Q_n|+|d_n|<=C e_n.

It does not STATE C1, C2 or real-analytic dependence of its limiting selected section on (t,u,chi). Finite-step forward residual holomorphy is present; a quantitative complex extension of the COMPLETE selected update requires additional accounting. COMPLEX_PARAMETER_AUDIT.md gives the exact common-disk and weaker C2 tests. Neither upgrade is treated as proved in this author packet.

## Old versus this role

| Object | Evidence and scope | This role's classification |
|---|---|---|
| Round auxiliary seed at t=0 | Exact radial identities, whole outgoing field, all walls | Old attained state |
| Selected zero-control states for small t>0 | Same section, complete certificate/tail, opposite boundary winding | Old attained SET; no regular lambda choice presumed |
| Centered versions | Actual barycenter and source/field covariance | Old attained SET in task gauge |
| Conditional C2 summability test | Explicit complex-radius versus increment estimate | Unclosed regularity test; no new state |
| Nonround shells retaining the exact axial double eigenvalue | Complete elliptic complement solve plus three outer controls | New author-side spectral chart countertest; NOT a zero-control scattering state |
| Actual q0 residual on that shell chart | Exact full radial field, quantitative nonzero lower bound | Source-specific rejection of spectral sufficiency |

No larger attained zero-control set, t interval, fold, original-plane endpoint, or full CB/SC result is supplied. Positive width on the old neighborhood is not a cumulative global budget.

## Dependencies and reproduction

Read central.tex, infinite_inverse.tex and analytic_foundations.tex completely; read certificate.tex, original certificate sources, CERT.json, radial_replay.json and ERRATUM_1364.md. SOURCE_EXPOSURE.json binds used staged bytes. Reconstruct the scalar recurrence and normalization exactly as displayed above; no floating scattering or new numerical continuation is involved.
