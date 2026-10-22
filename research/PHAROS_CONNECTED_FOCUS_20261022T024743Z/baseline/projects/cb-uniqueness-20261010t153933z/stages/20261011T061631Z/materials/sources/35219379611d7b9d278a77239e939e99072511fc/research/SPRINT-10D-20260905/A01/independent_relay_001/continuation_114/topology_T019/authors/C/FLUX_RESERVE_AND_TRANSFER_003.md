# Seed reserve checked; actual-anchor transfer remains unpaid

## Exact seed calculation and its scope

This section tests root steering001. It concerns the exact two-sphere diagnostic only, using the original C095 seed sources and the material-outward radial normal. Let a,b=a+2pi be the seed radii, v=1/10, zeta=u+iv, and H0(r)=-i exp(ir)/r. The complete degree-zero plane response is

    Wp,0(r)=exp(-ia)sin(r-a)/r,
    partial_r Wp,0(b)=exp(-ia)/b.

Indeed j0(r)-H0(r)j0(a)/H0(a)
= [sin r-exp(i(r-a))sin a]/r=exp(-ia)sin(r-a)/r.
Since m=-iH0(a)j0, its degree-zero response is

    Wm(r)=-sin(r-a)/(a r), partial_r Wm(b)=-1/(ab).

The complete seed auxiliary field divided by exp(i chi)zeta is Wm/zeta+Wh. Wh is degree three, whose sphere integral is exactly zero. All nonzero plane harmonics likewise integrate to zero at this diagnostic sphere. Consequently

    Omega_seed=4pi b v/(a|zeta|^2)>0,
    OmegaP_seed=4pi b Im[exp(-i(chi+a))/zeta],
    |OmegaP_seed|/Omega_seed<=a |zeta|/v.

Using only the inherited .7<a<.71 and u in[.08,.09],

    (a|zeta|/v)^2 < (71/100)^2(1+(9/10)^2)
                    =912421/1000000
                    <921600/1000000=(24/25)^2.

Thus for real |ell|<=1, Omega_seed+ell OmegaP_seed>(1/25)Omega_seed. The little integer check in exact_flux_check.ps1 validates just the displayed rational arithmetic; it is not a scattering certificate replay. The signs in the proposed seed calculation are consistent with material-outward normals and the fixed normalization.

## Actual coefficient/area comparison required

Let j*=M_1*sqrt(J_1*) be the true anchor outer area density in the uncentered chart; let bs, bPs be the diagnostic seed normals and b0,bP the actual complete anchor normals. Define the actual errors

    E0=|integral_S2 Im(j* b0-b^2 bs)dOmega|,
    EP=|integral_S2 Im(j* bP-b^2 bPs)dOmega|.

Then, for the SAME parameters and frame in both terms,

    Omega0+ell OmegaP >= (1/25)Omega_seed-E0-EP,
       |ell|<=1.

A useful strict reserve requires E0+EP<(1/25)Omega_seed. One admissible real-area upper estimate for each error is

    |integral (j* bX-b^2 bsX)|
       <=||j*||_2 ||bX-bsX||_2
                  +||j*-b^2||_2 ||bsX||_2.

No degree above zero may now be deleted: multiplication by j* and the actual nonspherical response mix them into the integral. The actual t0 field differs from the diagnostic auxiliary field as well as the walls; this enters b0-bs. The complete finite-phase plane response is not a freely chosen source coefficient.

## Correct centering is another explicit term, not a second control

If the comparison is first made in uncentered coordinates and the true inner barycenter is z, translating both bodies by -z e3 multiplies the pulled-back normalized field and its material normal by exp(-iz). The raw complex integral K=integral bbar dS therefore becomes exp(-iz)K, and the scalar used by fixed P0 is Im(exp(-iz)K). It need not equal Im K. An additional comparison term is bounded exactly by

    |exp(-iz)-1| |K| <= |z| |K|  (z real).

Equivalently incorporate this factor and the current translated source directly into E0,EP from the start. Counting both would charge the center twice; counting neither would freeze the wrong scalar. The underlying zero flux identity is phase invariant, but this particular real-constant recovery coefficient is not.

## How the full B solver enters an actual transfer estimate

For any one of the actual total fields V with entire incident J and outgoing scattered part, its restriction to the complete exterior of B satisfies that exterior problem with total trace f. Thus its physical integrated normal is exactly

    integral_B partial_n V dS
      = integral_B partial_n J dS + <Lambda_B(f-J|B),1>.

Here Lambda_B is B's OWN outgoing conormal in reference area, not a shell inverse and not A's conormal. The true f is zero for V*, and f=fP for P*. C113 packet002 V5-V9 give a conditional full conormal-difference estimate with all rotations and correct input orders, but applying it here also requires actual incident-trace differences, the full fP, geometry/area/center errors, the global pullback, and the old complex inverse constants at their correct domain. Real exterior uniqueness does not supply these quantitative values.

## Transfer result and failed inference

The staged C111 construction chooses tau through original SECTION, finite-core and column estimates. Its actual t0=tau_old/4 is fixed for this stage. No bound evaluating E0+EP, including the frame term if required, was located in the read scope. Reducing tau until a continuity argument gives the desired reserve would choose another anchor; it would not prove this additional quantitative claim for the task's existing one. Consequently the seed reserve is supported by exact algebra, but its transfer to the actual anchor is UNKNOWN. This is missing evidence, not a proof of a vanishing or adverse Omega.

## Dependencies and reproduction

Source definitions: C113 packet002 DEFINITIONS.md and C095_central/infinite_inverse sources; inherited radius bounds are stated and derived through the complete seed dependency chain in C111_PROOF.md section1. No old interval certificate was rerun. Forward scope: C113 PROOF.md Part I and C105_PROOF.md an:variational/an:rotation. Center: CENTER_FRAME_REPAIR_007.md equationsC1-C8. Root steering is the research claim tested, not acceptance. All actual files/bytes are listed in READ_SCOPE.md and READ_BINDINGS.json.
