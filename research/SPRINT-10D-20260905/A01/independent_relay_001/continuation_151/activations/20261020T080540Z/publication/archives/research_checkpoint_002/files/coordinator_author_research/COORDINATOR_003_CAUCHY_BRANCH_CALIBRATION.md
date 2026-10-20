# Coordinator reconstruction 003 — actual branch calibration

Status: COORDINATOR_RESEARCH / reuse and sign check, not a new domain theorem.
This records the physical identities used to assess a two-wall alternative.
The original real D, both actual phases, k, incident plane and all wall components are retained.

Let `L=Delta+k^2`, `L Phi_sigma=-delta`,
`gamma_sigma=partial_nu_D U_sigma`, and use normals out of the bounded materials/sublevel bodies.
The actual exterior scattered field is `s_sigma=U_sigma-p_sigma`.
Its complete Cauchy integral is
`J_D=-D_sigma p_sigma-S_sigma gamma_sigma+S_sigma(partial_nu_D p_sigma)`.
For real evaluation points it equals `s_sigma` outside D and zero inside D:
the latter follows by applying the outgoing (respectively conjugate incoming) exterior Green identity with no pole in the exterior integration region.
The plane identity is
`D_sigma p_sigma-S_sigma partial_nu_D p_sigma=0` outside D and `-p_sigma` inside D.
It follows WITHOUT an interior Dirichlet inverse that `S_sigma gamma_sigma=p_sigma` in D.

These raw evaluation facts must not be conflated:

| Expression with the real-wall raw kernel | Outside D | Inside D |
|---|---|---|
| `p_sigma-S_sigma gamma_sigma` | `U_sigma` | `0` |
| `p_sigma+J_D` | `U_sigma` | `p_sigma` |

Only the exterior germs are identified with the required actual U.
Their analytic continuation along a chosen history keeps all jumps; the inside entries do not prescribe that continuation.

For an actual artificial enclosing wall Gamma_mu define
`I_mu(Z)=integral_Gamma_mu (Phi_sigma partial_nu U_sigma-U_sigma partial_nu Phi_sigma)`.
On real points outside Gamma_mu it is `p_sigma-U_sigma`.
On the real annular region between D and Gamma_mu, bounded Green gives
`I_mu-S_sigma gamma_sigma=U_sigma`, hence `I_mu=p_sigma`.
On D, the annular Green identity has no evaluation pole and gives
`I_mu=S_sigma gamma_sigma=p_sigma`.
Thus the raw kernel on the whole inside of Gamma_mu evaluates to p_sigma, although the actual field U is not zero in the intervening physical fluid.

For nested Gamma_0 and Gamma_lambda, the raw difference `I_0-I_lambda` is:
zero outside both; U_sigma in their intervening real shell; zero inside both.
Crossing a wall changes the evaluation branch by the full ambient U_sigma germ, with orientation determined by which wall is crossed.
The displayed identity is not a holomorphic gluing of these three real regions.

In particular, on any specified inner-disk boundary open germ whose real center is outside Gamma_0, the uncorrected two-wall difference is zero and cannot equal the required nonzero actual ambient U_sigma germ.
To use the intermediate-shell branch there requires retaining a jump/period containing U_sigma.
No conclusion is drawn against a complete corrected representation that actually transports that germ.

The first use of original physical information here is the actual exterior Green identity with its unit incident plane and the Dirichlet trace on every component of D.
This supplies the exact branch identities. It supplies no new positive analytic radius, no full inner-disk history, and no extension of the complete Xi interval.
These standard identities and their local application must not be counted as a new general physical rigidity theorem.
