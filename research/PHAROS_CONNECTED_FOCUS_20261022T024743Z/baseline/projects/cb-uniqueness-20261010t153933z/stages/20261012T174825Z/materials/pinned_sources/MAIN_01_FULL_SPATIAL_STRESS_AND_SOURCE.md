# Initial stage06 main derivation: spatial stress and the full source interface

AUTHOR / UNVERIFIED. This is a concrete candidate screen, not an accepted fact or a uniqueness conclusion. Formal task a185812a governs; stage06 T0=2026-10-12T14:37:36.342476UTC and ALL-model stop18:37:36.342476UTC. The fixed original pair, k,d, coefficient-one plane and complete outgoing responses remain unchanged.

## 1. Candidate and the two arrows

Test whether the two ORIGINAL zero walls give a useful spatially correlated stress restriction, rather than an angular trace-hull lower bound:

    two actual zero walls + actual Helmholtz/source
       => a signed/coercive full-space stress restriction R
       => incompatibility with a specified full exterior Cauchy pairing.

The new question is the first arrow, including the sign and all meridian/cap terms. Merely writing the identity below does not establish R. The intended second arrow must keep both the radiation quadratic and incident-response cross term displayed below; neither is generally zero. Accepted X25 prevents recycling its unrestricted finite-sum short-arc bound but does not rule out spatially correlated estimates. Exact cosine/slope geometry is a first testing class, not a reduction of general smooth X.

## 2. Full Euclidean identity, without an arbitrary-data propagator

For a complex actual Helmholtz field U, define the REAL tensor

    T_ab=2 Re(partial_a U conjugate(partial_b U))
                    -(abs(grad U)^2-k^2 abs(U)^2) delta_ab.

A direct derivative, using Delta U=-k^2 U, gives partial_a T_ab=0. For a real smooth vector field V and real smooth scalar a put

    J = T V + a Re(conjugate(U) grad U) - (1/2) grad(a) abs(U)^2.

Then, with the full symmetric gradient of V,

    div J = [2 sym(DV)-(div V)I+a I] : Re(grad U tensor conjugate(grad U))
          + [k^2 div V-k^2 a-(1/2)Delta a] abs(U)^2.       (M1)

No angular, meridional or mixed derivative is removed. On an actual zero wall with outward normal n for the integration region, tangential derivatives of U vanish and

    J dot n = (V dot n) abs(partial_n U)^2.               (M2)

This holds on the physical fluid side; a wall-crossing mathematical extension is unnecessary. On any artificial cap, the full J dot n remains. Corners are dealt with by smooth truncation and retained edge limits, not deletion. For example V=x-o,a=1 in dimension3 makes the bulk exactly2k^2 abs(U)^2. This elementary virial identity alone supplies no source contradiction: caps and the difference of original fluid domains remain.

A useful X candidate would find a geometrically justified V,a (or a finite collection with an explicitly controlled combination) whose two actual wall weights and bulk have an advantageous sign and whose cap/source term is controlled on the SAME physical field. Tangency to both walls only deletes the wall flux and leaves a commutator bulk; it is not a symmetry or a new restriction by itself. The author probe must determine whether the actual nonrotation/slope geometry supplies the missing estimate or only an unabsorbed term.

## 3. Exact original-source obstruction for a rotational test

Let Sigma_R be a sphere centered at o containing BOTH obstacles, n its outward radial normal. Set u=U|Sigma_R and t=partial_R U there. The original exterior relation is

    t=Lambda_out u+b_p,
    b_p=(partial_R-Lambda_out)p.

Let K=((axis) cross (x-o)) dot grad be the genuine Euclidean rotation generator, tangent to Sigma_R. It commutes with Delta, partial_R and the spherical exterior Lambda_out. Its sphere adjoint is -K. Put w=K U. The exact sesquilinear Green boundary flux is

    I_K = integral_Sigma [conjugate(u) partial_R w-w conjugate(t)]
        = integral_Sigma conjugate(u)(Lambda_out-Lambda_out^*)K u
                            -2 Re integral_Sigma (K u) conjugate(b_p).   (M3)

To check the first term, move Lambda_out from the conjugated factor with its adjoint. For the source part integrate K once on the closed sphere; no source derivative or angular channel is dropped. Both terms are real because Lambda_out-Lambda_out^* is skew adjoint and commutes with skew-adjoint K. Equivalently the radiation term is2i integral conjugate(u)(Im Lambda_out)K u.

For either original own exterior G_j cut off at Sigma_R, Green's identity and its material-outward normal nu_j give

    I_K + integral_Gamma_j (Kx dot nu_j) abs(q_j)^2 =0,      (M4)

where Kx here denotes the vector axis cross(x-o), and q_j=partial_nu_j U_j. The sign uses the fluid integration normal -nu_j on its inner boundary. Equal far fields make the full exterior state and I_K common, hence the two COMPLETE torque integrals agree. This is a balance, not their vanishing. Even for axial incidence Kp=0, the first radiation term in (M3) remains and has no general definite sign: positive and negative angular modes have opposite K eigenvalues. A source-free or zero-torque replacement would be unpaid.

For non-Killing V the corresponding Green comparison has the additional exact volume term

    [Delta,V dot grad]U = (Delta V) dot grad U
                              +2(partial_a V_b) partial_ab U,          (M5)

and its sphere data need not commute with Lambda_out. The entire mixed derivative and source defect must accompany any geometric wall-tangent correction. This is the essential control question, not a bounded propagator assumption.

## 4. Bounded N screen and overlap

The actual N force/axial-rotation balances already belong to accepted ccec61f8b1a236b2. Accepted0432438feecbf0d8 already warns that a signed Rellich leading term can repeat the original source quadratic and that absolute bulk control can fail on actual translations. The earlier main real-adjoint stress note is another overlap to inspect before using this method as new. These nested statements cannot simply be imported as general-X estimates.

No new q/r or homology input killing N26's critical cycles is present. Equations(M1)–(M4) do not kill phase periods. Thus no separate N author is allocated now. Main will inspect the exact exterior source functional and the historical stress overlap while X tests the local spatial coercivity question. General N/X/CB/SC are OPEN. This initial derivation is recorded so the80min decision can distinguish an actual new estimate or justified obstruction from a mere identity.

Scope: smooth actual own-fluid regions for(M1)–(M5); any use of the exact analytic cosine collar adds all accepted X25 entrance/side/slope/lower-jet hypotheses. The route to Sigma_R must use U_j on its own connected exterior or the actual unbounded common component E, never hidden-fluid equality or propagation through material. No mathematical computation used.
