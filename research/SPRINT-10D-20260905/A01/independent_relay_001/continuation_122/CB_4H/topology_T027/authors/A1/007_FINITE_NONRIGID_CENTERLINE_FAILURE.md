# C122 A1 — finite nonrigid centerline test on the SAME torus

## Claim A1-TORUS-CENTERLINE-001

Fix L>a>0 and the SAME original p=exp(ikz), k>0. Let

    c_j(phi)=z_j+b_j cos(3(phi-tau_j)),
    D_j={(rho,phi,z):(rho-L)^2+(z-c_j(phi))^2<a^2},

with the whole CB materials and own connected exteriors already verified by vertical shear. Put delta(phi)=c_2(phi)-c_1(phi). If

    max_phi |delta(phi)| < 2a

and the full complex far fields agree, then c_1=c_2 and D_1=D_2.

This is a FINITE nonrigid same-radius statement, not an infinitesimal gain or a small-k exclusion. Its carrying physical obstruction is the fully read exact C033 exposed-contact theorem, not a new general contact theorem. It does not cover two different tube radii or centerline separations reaching/exceeding 2a.

## Exact imported source and scope

Source: inputs/c108/C033/EXPOSED_COMPONENT_COMPLETE.md, SHA256 afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c. The complete statement and full proof were read, including its finite-boundary-order lemma, actual common exterior selection and rational-angle step. No historical verdict is a premise.

The portions needed are: for two bounded one-sided smooth obstacles with connected own exteriors, their original coefficient-one p fields zero on ALL walls and outgoing scattered remainders, equal entire complex far fields imply that (i) an exposed contact with equal normals has locally coincident walls and sides, and (ii) each connected transverse exposed intersection circle has constant angle in pi Q intersect (0,pi). Exposed means incident to the common UNBOUNDED fluid component. This theorem does NOT say all transverse contacts are impossible, and it makes no equality assertion in hidden fluid cells. Its published-in-project source identifier is C033; paper_id/arXiv/theorem_id external publication: not applicable.

## Proof: centerline crossing creates an exposed equal-normal contact

Assume delta is not identically zero. If delta(phi0)=0, put rho=L+a and z=c_1(phi0)=c_2(phi0). This is on both full boundaries, with both outward unit normals e_r(phi0), since the meridian vertical coordinate relative to the center is zero. Increasing rho at fixed z,phi immediately leaves BOTH materials and then reaches infinity: all their points have rho<L+a. Thus this is a genuinely exposed contact, irrespective of any other hidden common-fluid cells.

C033(i) forces local boundary coincidence. At azimuths near phi0, equality of the nearby circular meridian arcs forces equality of their center heights; equal-radius circles with different centers cannot share an arc. Hence delta vanishes on an interval. It is a trigonometric polynomial, so it vanishes identically, contradiction. Therefore in a nontrivial possible pair delta has a fixed strict sign. Interchange indices so 0<delta(phi)<2a everywhere.

## Proof: two actual normals have unequal extremal angles

Define

    u(phi)=sqrt(a^2-delta(phi)^2/4)>0,
    rho_plus(phi)=L+u(phi),
    z_mid(phi)=(c_1(phi)+c_2(phi))/2.

The outer exposed intersection is the smooth embedded circle

    gamma_plus(phi)=(rho_plus(phi)e_r(phi),z_mid(phi)).

Every point is exposed: increasing rho at fixed phi,z_mid strictly increases both disk-defining functions, remains in common fluid, and reaches infinity. The two unnormalized material-outward normals there are

    ntilde_1=u e_r-[delta c_1'/(2rho_plus)]e_phi+(delta/2)e3,
    ntilde_2=u e_r+[delta c_2'/(2rho_plus)]e_phi-(delta/2)e3.   (14)

They cannot be parallel: their positive radial components prevent opposite orientation, and their nonzero opposite vertical components prevent equal orientation. Thus gamma_plus is a connected transverse exposed intersection circle and C033(ii) requires its angle to be constant.

delta is a constant plus ONE harmonic of frequency 3. If it is nonconstant, choose phi_plus where it is maximal, and phi_minus=phi_plus+pi/3 where it is minimal. At both points delta'=0, so c_1'=c_2'. The individual derivatives have no constant term and change sign under phi->phi+pi/3. Therefore they have common values w and -w at the two extrema, with the SAME w^2.

At either extremum (14) consists of two vectors u e_r +/- (delta/2)[e3-(w/rho_plus)e_phi]. Their angle is

    Theta(delta)=2 arctan{ delta/(2sqrt(a^2-delta^2/4))
                  *sqrt[1+w^2/(L+sqrt(a^2-delta^2/4))^2] }.  (15)

For 0<delta<2a this is strictly increasing: delta/u strictly increases, u decreases, and the second positive factor is nondecreasing. Since delta_max>delta_min, the two actual angles differ. This contradicts C033(ii). No rational-angle approximation, numerical scan, spectral assumption, or normal-derivative division is used.

If delta is a nonzero constant, D_2 is a nonzero axial translate of D_1. The finite covariance calculation in 001 forces their nonzero far fields to differ. The entire mechanism also appears in the fully read C015/M87 original at inputs/c107/corpus_text/07714a2c9452b6f283f31d878753636192956767.txt, Parts A and B; its earlier result is explicitly reused, not claimed new.

Every nontrivial case is excluded, proving the claimed same-radius statement.

## Contribution and limitation

This is an explicit finite geometric application of old complete contact/covariance tools. It narrows the selected construction beyond generic first derivatives and proves why centerline retuning alone cannot supply a close overlapping two-torus pair. It is not a new all-CB obstruction and does not establish a constructive real correction. Different radii, in particular genuinely nested toroidal shells without shared walls, remain open on this SAME family and keep the exact original-p system in 006.

No external public source is used in this proof. No numerical computation, source surrogate, discarded wall or equality on hidden fluid has been inserted. Independent verification remains absent.
