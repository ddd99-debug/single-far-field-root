# A004 — complete action calculation and exact unforced/real-geometry rejection

AUTHOR_RESEARCH. This is a countertest of the A003 construction template. It is not a claim that the original CB pair cannot exist.

## 1. Hypotheses, spaces and all-mode exterior condition

Use A003's strictly nested, positively separated bounded C-infinity materials, with connected full boundaries and connected own exteriors. Choose B_R containing their closures with positive clearance. Omega=D2 minus closure(D1) is connected: each point can be joined to infinity in G1; the segment until its first crossing of Gamma2 joins it to the connected inner collar of Gamma2, which is disjoint from D1. A=B_R minus closure(D2) is the truncated true exterior.

Take smooth complex fields v on closure(Omega) and u on closure(A), with v=0 on Gamma1 and Gamma2, u=0 on Gamma2. One may define the action on H1 spaces with the stated zero traces, and evaluate the derivation on smooth stationary fields. The bilinear trace terms use H^(1/2)-H^(-1/2) duality without conjugation. All deformations are smooth real normal fields of sufficiently small size to keep embeddings, positive separation and topology; no endpoint surgery or iteration is claimed.

In a complete real orthonormal spherical harmonic basis on Sigma, the outgoing DtN multiplies the (l,m) trace coefficient by

    lambda_l = k (h_l^(1))'(kR)/h_l^(1)(kR),

for EVERY l,m. The denominator has no positive real zero because the real j_l and y_l have nonzero Wronskian and cannot vanish together. Thus Lambda_out is symmetric for the bilinear pairing, including its full outgoing imaginary part. Put g=(partial_r-Lambda_out)p, with the actual fixed p. There is no incident rescaling or deletion of a tail.

Define E by (3.1) in A003. A complex critical point means both real and imaginary directional derivatives vanish for every allowed real variation; fields may be varied in real and imaginary directions independently. This is not a real minimization assertion.

## 2. Field equations

For v variations of zero boundary trace, integration by parts gives (Delta+k^2)v=0 in Omega. For u variations of zero Gamma2 trace but arbitrary Sigma trace, symmetry of Lambda_out gives

    (Delta+k^2)u=0 in A,
    (partial_r-Lambda_out)u=g on Sigma.

Consequently u extends to the actual original-p total field U2 in G2: extend u-p from its Sigma trace by the unique outgoing exterior solution, and glue by the displayed derivative condition. The extension satisfies all of Gamma2's zero trace. No first-kind layer inverse or chamber nonresonance is assumed. The whole eigenspace at k^2 remains available for v.

## 3. Shape calculation without assuming an eigenfunction branch

There is no presumption that a nonzero chamber eigenfield persists when a wall is deformed. The functional is defined on off-shell field/geometry triples. At a stationary field, differentiate any smooth pullback field path preserving the moving zero traces; this is legitimate even when the perturbed field does not solve Helmholtz. Eulerian derivatives have boundary value -h partial_n w on a wall moving with outward-domain velocity h.

For the bilinear interior energy on any region Q, the field derivative at a Helmholtz solution equals integral_boundary(Q) partial_n w times its Eulerian derivative. The domain derivative contributes (1/2) integral_boundary(Q) h((grad w)^2-k^2w^2). On a zero wall grad w=(partial_n w)n, hence their sum is

    -(1/2) integral_wall h (partial_n w)^2.             (4.1)

The fixed Sigma terms cancel its field contribution by the exact field Euler equation; Sigma itself is not moved. On Gamma1, the outward normal of Omega is -nu1 and its velocity in that normal is -h1, so (4.1) gives +(1/2)b^2 h1. On Gamma2, Omega contributes -(1/2)a^2 h2 and A, with its opposite inner normal, contributes +(1/2)q^2 h2. Thus

    delta E = (1/2) integral_Gamma1 b^2 h1
              +(1/2) integral_Gamma2 (q^2-a^2)h2.     (4.2)

All normal orientations are explicit. This is a field-and-geometry variation, not free density reweighting. The monopole/dipole transport in M001 is consistent with recomputing the exterior actual q; it cannot add an independent q correction to (4.2).

## 4. Exact rejection of the unforced two-free-wall construction

Independent arbitrary real h1,h2 in (4.2) force b^2=0 and q^2=a^2 pointwise. Complex numbers have no nonzero square-zero element, so b=0 on Gamma1. Both Cauchy data of v vanish on that smooth wall. Extend v by zero across any small wall patch; value and normal zero eliminate both distributional interface sources, so the extension solves Helmholtz. Interior analytic continuation gives v=0 on connected Omega. Hence a=0, then q=0. The actual U2 has zero value and zero normal on an open Gamma2 patch and is consequently zero throughout its connected exterior. This contradicts U2=p+O(1/r), |p|=1.

Thus (3.1) has no smooth critical configuration in the declared class. This rejects that variational construction mechanism; it says nothing about configurations which were never stationary for this artificial action.

## 5. Real geometric rescue with one complex coefficient also fails

Let B(D1) be a real-valued differentiable geometric functional whose first variation is integral_Gamma1 beta h1 for a real smooth beta. Replace E by E+cB, with any fixed complex coefficient c. A real geometric constraint and one complex Lagrange multiplier have the same local equation. The wall equations are

    b^2=-2c beta,       a^2=q^2.                        (4.3)

If b vanishes everywhere, section4 applies. Otherwise choose a connected open Gamma1 patch on which beta and b are nonzero and beta has fixed sign. On that patch the values of b lie on one fixed real line in C: b=exp(i alpha) r for a real smooth r. The function Im(exp(-i alpha)v) has zero Dirichlet and zero normal data there. The preceding zero-extension argument and connectedness imply it vanishes throughout Omega. Thus v has constant phase and a=exp(i alpha) r2 with r2 real.

From a^2=q^2 it follows pointwise that exp(-i alpha)q is real. This conclusion includes points at which a=q=0 and does not require dividing by q. Now Im(exp(-i alpha)U2) has zero value and zero normal on Gamma2. It vanishes in the actual exterior, impossible for the unit traveling plane: along x_n=((alpha+pi/2+2pi n)/k)d its value is 1+O(1/|x_n|).

This excludes a volume term, an area term, or any single real geometric shape-work term times one complex coefficient in this template. It does not cover arbitrary phase-dependent geometric functionals, multiple independent complex multipliers, fixing Gamma1 as external input, or a different action. No general variational impossibility is claimed.

## 6. Exact next attempted rescue

A source-specific known term c integral_D1 p^2 has shape work c p^2 h1, not fixed complex phase on the wall. It evades section5's premise. Stationarity would give b^2=-2c p^2, hence |b| is constant. The queued next test uses the full original-plane momentum identity, not another phase-lift or simple-eigenvalue argument. The possibility of arbitrary interior zeros/phase circulation has been retained throughout this calculation.

## Dependencies, limitations and reproduction

All steps are displayed differentiation, smooth boundary Cauchy gluing, interior analytic continuation, and the complete spherical outgoing expansion. The full original C033 was read, but no finite-boundary-order result is required for sections1-5. No C084/C088/C097 claim, historical verdict, numerical residual or model consensus is a premise. Reproduce (4.1) with the two opposite domain normals to check the sign, then test each proposed added work term in (4.2). The first unproved J031 arrow is still actual source-specific free-boundary realization; rejection of this template does not close it.
