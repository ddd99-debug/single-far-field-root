# Actual nonzero full-residual lower bound from the real two-wall estimate

AUTHOR_RESEARCH, new follow-through, not covered by REQ1 acceptance. Same physical geometry, same fixed real chart, same incidence I_epsilon=(1-epsilon)I0+epsilon p_d as submitted D/E. This is a proposed actual error-versus-cost bound, not a new endpoint or a request to optimize an arbitrary constant.

## Proposed statement
For each fixed 2/3<gamma<1, C0<infinity and tau>0, there are c>0 and eta0>0 such that every admissible smooth real graph pair in the same sufficiently small chart, illuminated by that SAME I_epsilon, with eta=|epsilon| in (0,eta0) and delta<=C0 eta^gamma, obeys

    ||Delta||_(L2(S2)) >= c eta^(3-2gamma+tau),

where Delta is its COMPLETE ACTUAL complex far-field difference in the established normalization. No equality assumption, path assumption, finite angular residual, or free complex loading is used. This is a lower bound for the actual nonzero error within a specified cost budget. It is local to the auxiliary seed, not an original-plane theorem.

## Direct derivation to check
Let Z_l be the normalized real zonal harmonic used in D, D_l=(2l-1)!!, and select the same fixed parity on which the forced real inner velocity has |f*_l|>=c D_l. For ACTUAL nonzero Delta, the exact linear Taylor residual is Delta minus the actual physical outgoing remainder E. The exact real two-wall inverse and the outgoing coefficients give

c eta D_l <= C delta
 + C C2^l(1+l)^p D_l^2(delta^2+eta delta)
 + C C3^l(1+l)^q D_l^3 ||Delta||_2.             (1)

The first two terms are precisely D's estimates (4.5),(5.5),(6.3). For the last term, the outgoing Hankel coefficient of actual Delta in one normalized mode has modulus at most (k/(4pi))||Delta||_2. This follows from the complete far-field expansion/Parseval; no bound on a Dirac distribution is involved. The first row of the real inverse has the same upper bound C C3^l(1+l)^q D_l^3. Thus applying it to Delta-E is legitimate even when the true data are not equal. The material/Eulerian bridge in D_V2 supplies the same derivative throughout.

Choose a small s>0 satisfying s<3gamma-2, and set a=1-gamma+s>0. On the selected parity choose the largest l with D_l<=eta^(-a). Then

eta^(-a)/[(2l+1)(2l+3)]<D_l<=eta^(-a),
l=o(log(1/eta)).

Divide (1) by eta D_l. Under delta<=C0 eta^gamma the first term is O(eta^(s-o(1))); the quadratic physical remainder is O(eta^(3gamma-2-s-o(1))); its mixed term is O(eta^(2gamma-1-s-o(1))). All vanish. Hence for small eta,

||Delta||_2 >= c eta / [C3^l(1+l)^q D_l^2].       (2)

Given arbitrary tau>0, first choose 0<s<min((3gamma-2)/2,tau/4). Then C3^l(1+l)^q <= eta^(-(tau-2s)) for all sufficiently small eta. Combining with D_l<=eta^(-a) proves the displayed lower bound, since 1+2a+(tau-2s)=3-2gamma+tau.

Constants may depend on gamma,C0,tau and the fixed true physical chart. The proof keeps all actual angular modes in the remainder; it merely tests one actual normalized mode to obtain a necessary inequality.

## Possible exact log-rate consequence for the actual E correction
The explicit E graphs satisfy delta<=C_sigma eta^(3/4-sigma) for every sigma>0, and their full residual satisfies ||Delta_E||<=C_sigma eta^(3/2-sigma). For every fixed gamma<3/4 sufficiently close to3/4 the new lower bound applies. Taking gamma up to3/4 and tau down to0 would imply

    lim_(eta->0) log ||Delta_E||_2 / log eta = 3/2.

The upper bound gives the liminf, the proposed lower bound the limsup. Each eta corresponds to the actual changing-cutoff smooth graphs; no continuity in eta is required. This identifies a real full-error limitation, not merely a nonzero declaration or seven-moment obstruction. It does not give a residual lower bound at epsilon=1 or prove any larger-budget exactification.

Please check independently before relying on this new statement. The exact unequal-outgoing-coefficient identity is already recorded in ROOT_APPROX_MODE_IDENTITY.md and the accepted D proof; exact-zero formulas alone must not be used for (1).

Further direct application to check: the same logarithmic residual exponent3/2 would hold for R3's ACTUAL finite-seven corrected graphs as well, because their complete residual upper bound and graph budget have the same powers as E. This would prove that exact repair of those seven coordinates has not improved the complete error power. It is a consequence of the new universal-in-chart lower bound plus the separately proved R3 upper bound, not an inherited REQ1 acceptance of R3.
