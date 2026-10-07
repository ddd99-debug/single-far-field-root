# Aligned Gaussian web: source-specific nonvanishing correction

AUTHOR_RESEARCH. This is a route diagnostic, not CB/SC uniqueness and not an inherited-root argument. The tilted-axis idea was dropped on the lead's dedup directive.

Keep the precise family in EARLY_GEOMETRY with a=e3. Write beta_j=b+(j-1)h and

    R_j(mu)=beta_j+H exp(-(mu-c)^2/delta^2),   p=exp(i z).

Let U_j,delta be its actual coefficient-one-plane total field. Let V_beta denote the actual field of the sound-soft ball of radius beta for the SAME plane. In the actual fluid of D_j,delta,

    w_j,delta=U_j,delta-V_beta

is well-defined and outgoing. No field is evaluated in its opponent's solid. The complete spherical formula is

    V_beta(r,mu)=sum_(l>=0) (2l+1)i^l [j_l(r)-j_l(beta)h_l^(1)(r)/h_l^(1)(beta)]P_l(mu), r>beta.

No angular truncation or new scattering computation is involved.

Fix I=[beta+H/3,beta+2H/3]. The exact positive quantity

    A_beta,c,H = 2pi integral_I |V_beta(r,c)|^2 dr

is strictly positive for EVERY beta,H>0 and -1<c<1. If it vanished, interior analyticity restricted to this ray would make V_beta(r,c)=0 for all r>beta. But V_beta(r,c)=exp(i r c)+O(1/r) as r tends to infinity, a contradiction. This uses the actual unit incident amplitude and outgoing scattered part, not an arbitrarily assigned two-phase field.

The upper new web face over I is exactly

    mu_delta(r)=c+delta sqrt(log(H/(r-beta))).

It tends uniformly to c. On this real wall, the actual boundary condition gives

    w_j,delta(r,mu_delta(r),phi)=-V_beta(r,mu_delta(r)).

Consequently for all sufficiently small positive delta,

    integral_(I x S1) |w_j,delta(r,mu_delta(r),phi)|^2 dr dphi >= A_beta,c,H/2 >0.       (1)

The whole one-sided angular collar

    Q_delta={r in I, mu=mu_delta(r)+t, 0<t<t_*, phi in S1}

is ACTUAL FLUID, where t_*>0 is fixed small enough that mu remains strictly between -1 and 1. Indeed mu>mu_delta implies r>R_j(mu). It contains no artificial interior source. An elementary one-dimensional trace inequality along t, the exact volume element r^2 dr dt dphi, and |partial_mu w| <= r(1-mu^2)^(-1/2)|grad w| give a uniform finite C with

    integral_(I x S1)|w(r,mu_delta(r),phi)|^2 dr dphi <= C ||w||_(H1(Q_delta))^2.          (2)

Combining (1)--(2) gives

    ||U_j,delta-V_beta||_(H1(Q_delta)) >= sqrt(A_beta,c,H/(2C)),                          (3)

independent of delta. Both beta=b and beta=b+h satisfy it. The domains in (3) are the actual changed local fluid domains; no extension through the web is used. Rotation symmetry is exact for this axis and plane, so m not equal to 0 vanish by uniqueness; all l in the m=0 sector remain.

First nonautomatic information: the complete physical correction to the ball baseline cannot be made small near the web by shrinking its volume. This is not a claim that all possible connected implementations fail, nor does it show that a different limiting screen response cannot be used as a new baseline. It supplies no positive lower bound independent of beta,c,H, and no comparison to a preassigned old degree margin. Its role is to reject a disappearing-web perturbation argument in the actual local H1 norm.

Next issue under examination: whether this nonzero correction persists on a FIXED fluid observation set away from the moving wall. If established, that would test physical feedback away from the connector, rather than only its boundary trace. No such stronger assertion is claimed in this first note.
