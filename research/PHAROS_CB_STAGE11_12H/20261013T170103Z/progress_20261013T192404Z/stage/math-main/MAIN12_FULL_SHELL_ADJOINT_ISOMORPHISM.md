# Main12 — reconstructing the entire shell space from the adjoint middle kernel

AUTHOR_UNVERIFIED, Stage11. Personal continuation of Main11 within the actual N source comparison. All definitions below are those of accepted2abf707933a28273; its statement and carrying Sections1--5 have been read. This note proposes a COMPLETE two-way identification, without an interior nonresonance assumption. It is advice to the existing N03 author, not a fact or a new review assignment. No mathematical computation.

## 1. Claim, objects and exact scope

Fix the original strict nested smooth CB pair closure(D_-) compactly contained in D_+, its original k, full walls and own exteriors. Set Omega=D_+ minus closure(D_-), and let E_Omega be the ENTIRE complex Dirichlet eigenspace at k^2, with all multiplicities. The material-outward normals are nu_- and nu_+. Let S_j^+ and S_j^- denote outgoing and incoming single-layer potentials, with boundary maps Lambda_j and Lambda_j^dagger. Let P be the actual outgoing separated-wall Dirichlet transfer, J=Lambda_(+,i), and

    B*=J^-1(Lambda_+-P Lambda_-P^dagger).

Proposed theorem: the map

    E_Omega -> ker B*,   e -> r_e=partial_(nu_+)e

is a complex-linear isomorphism, and its inverse is explicitly

    q=P^dagger r,
    e=(S_+^+r-S_-^+q)|Omega.                          (12.1)

The potentials in(12.1) vanish throughout D_- and throughout G_+, not merely on a trace. For the recovered e, its true inner material-normal derivative is exactly q. All real-frequency kernels are retained; only the imaginary-frequency J is inverted. No matching-plane assumption is needed for this isomorphism. For a hypothetical matching plane it identifies which full finite-dimensional kernel carries the actual r, but does not force that source out of the kernel.

## 2. Forward map and injectivity, including every component

For e in E_Omega, Green's second identity against the complete outgoing solution w_f with arbitrary inner trace f gives

    <r_e,Pf>_+ - <q_e,f>_-=0,
    q_e=P^dagger r_e.                                 (12.2)

The full layer representation gives e=S_+^+r_e-S_-^+q_e on Omega and equality of the two potentials on G_+. Hence

    Lambda_+r_e=P Lambda_-q_e,

so B*r_e=0. This is Main11's direct whole-shell argument.

If r_e=0, (12.2) gives q_e=0 as well. Extend e by zero outside Omega. Zero Dirichlet and BOTH complete conormal traces make this extension a distributional global solution of (Delta+k^2)e=0, with compact support. Interior regularity/unique continuation, or the elementary Fourier-transform equation and continuity of the transform off the characteristic sphere, give e=0. Thus injectivity does not require silently assuming that every component meets the outer wall. This completes the component qualification in Main11: BOTH conormals, not just the outer Cauchy data, remove every component.

## 3. An adjoint identity on the separated interfaces

For any inner density q in H^(-1/2)(Gamma_-), the outgoing potential S_-^+q is the unique outgoing exterior solution with inner trace Lambda_-q. Therefore

    P Lambda_-q=(S_-^+q)|Gamma_+.

The two walls have positive separation, so the cross-wall kernel is smooth. Taking the specified dual adjoint, using ordinary complex conjugation of the outgoing fundamental solution, gives

    Lambda_-^dagger P^dagger r=(S_+^-r)|Gamma_-       (12.3)

for every r in H^(-1/2)(Gamma_+). There is no inverse of Lambda_- in this identity. Its possible kernel is still present.

## 4. Converse: all incoming/outgoing and interior terms retained

Take r in ker B* and put q=P^dagger r. Define on each fluid/material component away from the walls

    V^+=S_+^+r-S_-^+q,
    V^-=S_+^-r-S_-^-q.

The condition B*r=0 means that the continuous outer trace of V^+ is zero:

    Lambda_+r-P Lambda_-q=0.

V^+ is outgoing in the connected actual outer exterior. Exterior uniqueness therefore gives V^+=0 throughout G_+. Its complete FF4 farfield is

    rho(omega)=integral_(Gamma_+) exp(-ik omega.y)r(y)dS_y
                 -integral_(Gamma_-) exp(-ik omega.y)q(y)dS_y=0.

For Sobolev densities these formulas are interpreted by smooth-kernel dual pairing; rho is smooth. The global sine-kernel identity now gives

    V^+(x)-V^-(x)=i k/(8pi^2) integral_(S^2)
                                   exp(ik omega.x)rho(omega)d omega=0. (12.4)

The difference kernel is smooth across both walls, so this equality holds also on both materials, not only in G_+. It is equality of the actual layer potentials, not a continuation of a physical field through an obstacle.

Equation(12.3) says that the inner trace of V^- is zero. By(12.4), the inner trace of V^+ is zero as well. Thus e=V^+|Omega has zero traces on both complete walls and solves Helmholtz there, so e belongs to the full E_Omega. Local H1 mapping of the layers suffices for this assertion; smoothness up to the separate smooth walls then follows from homogeneous Dirichlet regularity. In particular e has its ordinary smooth conormals.

One still must NOT discard the possible interior Dirichlet mode v=V^+|D_-. It has zero Dirichlet trace, but that trace alone need not kill it. The full derivative jump of S_+^+r and the already zero exterior field gives r_e=r on the outer wall. On the inner wall the derivative jump of -S_-^+q gives

    q_e-partial_(nu_-)v=q.                            (12.5)

The forward Green identity(12.2), now applied to the recovered e, gives q_e=P^dagger r_e=P^dagger r=q. Thus(12.5) forces partial_(nu_-)v=0. The zero interior Dirichlet AND Neumann data kill v by zero extension and unique continuation. In particular the interior resonant mode was retained until the actual second boundary relation removed it. This proves V^+=0 throughout D_- and proves that the q in(12.1) is exactly the true shell conormal. Surjectivity follows.

The smoothness of r itself is a conclusion: it equals the recovered smooth r_e by the derivative jump. No unproved smoothness of a generic kernel vector or pseudodifferential inverse was assumed at entry. The same applies to q.

## 5. Consequences and limits

The whole shell eigenspace is finite dimensional, so dim ker B*=dim E_Omega with no multiplicity deletion. Since accepted2abf proves B=I+compact, its Fredholm index is zero; therefore also dim ker B=dim E_Omega, if the standard index-zero alternative is included with its precise proof/source when used in a submission. The two-way potential construction above itself does not use that functional-analytic corollary and may be stated without it.

For a matching original plane, accepted2abf supplies q_d in ker B with Lambda_+^dagger q_d=p|Gamma_+, whereas the actual shell source r lies in ker B* and satisfies S_+^+r=p on WHOLE D_+. Main11's sine-kernel test shows r!=q_d. This distinction persists after the full kernel identification. The isomorphism does not place r in ker B, prove Br=0, produce a second incident direction, or give a reverse source estimate. In particular it is a complete source-interface lemma, not general N uniqueness.

The remaining N03 task is the actual correlated comparison, for example the precise incoming-response relation r=q_d+i alpha T*F and its effect on Br. An identity saying only that q_d and r live in these two full kernels is now structurally understood; a contradiction still requires additional physical information.

All used scattering/layer mapping/jump/uniqueness inputs must retain their exact accepted source locations if this candidate is submitted. New contents are the assembled two-way argument, especially(12.4)--(12.5); no external source or native acceptance is asserted for it here. No hidden-fluid identification, extra incidence, physical counterpair or altered geometry was used.
