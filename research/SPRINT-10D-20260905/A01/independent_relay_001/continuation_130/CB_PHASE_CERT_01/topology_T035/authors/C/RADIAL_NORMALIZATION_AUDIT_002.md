# C002: hostile check of M002's outgoing normalization

AUTHOR_RESEARCH, not a nonauthor review or acceptance. Read M001_RADIAL_ALGEBRA_AND_SCHEME.md and M002_RADIAL_SERIES_PROOF.md completely after current steering. The following independent interface checks use the actual angular eigenfunction, not arbitrary coefficients. T025 packet005 PROOF_A, STATEMENT_A, ENDPOINT_DETAIL_A, DEPENDENCIES_AND_DELTA_A and SOURCE_BINDINGS were read completely; the proof, not its verdict, is used.

## ODE, branch, and project factor

For f_l(x)=i^l h_l^(1)(x), the spherical Bessel ODE gives

    L_rad[f_l(c xi)]=(l(l+1)-lambda)f_l-c^2 f_l''.

The second-derivative recurrence f_l''=-C_l f_(l-2)-D_l f_l-A_l f_(l+2) therefore gives exactly M001's angular recurrence after summation and reindexing. In particular A and C must not be interchanged when extracting coefficient l.

For one summand,

    lim_(xi->infinity) xi exp(-ic xi) i^l h_l(c xi)=-i/c,

independent of l, since i^l(-i)^(l+1)=-i. Consequently the prefactor MUST be ic/s_u. M002 provides a summable bound Q_l(x0) for all x>=x0, using the actual angular tail; this repairs the infinity interchange that the optional ROOT note left unpaid. One can obtain the stronger remainder O(x^-1) for x exp(-ix)h_l by bounding every polynomial term of positive degree at x>=x0 by x0/x times its value at x0. The summed Q_l bound is finite. The differentiated polynomial has summable polynomial-in-l domination. Thus the sum has the actual outgoing branch and its derivative normalization, rather than merely a formally oscillatory expression. No incoming addition survives these asymptotics. The flux is then

    (xi^2-1) Im(conj(H_n) H_n')=c,

and hence H_n(a) is nonzero on the real xi>1 axis. This is qualitative nonvanishing; a finite interval denominator still requires a positive numerical lower bound.

The real parity relation provides a second normalization test. Writing epsilon=(-1)^n and using that all nonzero u_l have parity n gives

    H-epsilon conj(H)=(ic/s_u) I_u,
    I_u=2 sum_l u_l i^l j_l(c xi).

This is exactly the incoming-plane coefficient relation reconstructed in T025. Any proposed series with a different sign or missing factor 2 fails this check.

The boundary projection of the ACTUAL scattered field is -(I_u(a)/N_u)H_n(xi)/H_n(a) times u_n(mu). Since r=c xi+O(xi^-1), H_n(xi) has physical outgoing coefficient c. Thus in the project's convention s=exp(ir)F/(4pi r),

    F_a=-4pi c sum_n I_u(a) u_n/(N_u H_n(a)).

At c=2 this is -8pi, as stated in M002. Passing to ordinary orthonormal output e_l multiplies u_l by sqrt(2/(2l+1)). No additional 2pi enters the coefficient itself; 2pi enters the spherical L2 norm. Rescaling u by any nonzero real constant cancels between I_u, N_u and u; H is invariant. Physical restoration is F_x=F_y/k, E_x=E_y/k^2, transverse displacement tau/k.

## Small explicit radial-tail costs

M002's ratio is independently recovered by canceling

    A_l (2l+1)(2l+3)=(l+1)(l+2).

For a certified eigenvalue upper bound Lambda, and a same-parity index L with (L+2)(L+3)>Lambda, let u_L be the first omitted ACTUAL angular coefficient. No eigenpair or radial approximation error is omitted by calling it actual.

At x=5/2, the ratio is <=4/5 for every l>=L if

    (L+2)(L+11)>=5 Lambda.

At x=6 it is <=1/4 if

    (L+2)(5L+23)>=9 Lambda.

Both sufficient inequalities are monotone in L>=0. Using e<3, hence exp(5/2)<27 and exp(6)<729, the full outgoing H tails satisfy

    |H-H_head| <= 270 |u_L| (2L-1)!! (5/2)^(-L-1) / |s_u|,
    |H-H_head| <=1944 |u_L| (2L-1)!! 6^(-L-1) / |s_u|,

respectively. Here H_head uses the EXACT denominator s_u and coefficients below L; interval errors in s_u and those retained coefficients are separate. These conservative rational constants remove the exp(x) symbol from this interface. For a finite certificate use a strict positive enclosure s_min<=|s_u|. The formula is not applicable with an unproved floating s_min.

## Remaining hostile checks

M002 repairs the outgoing representation; it does not produce low-mode eigenpair intervals, endpoint-normalization intervals, finite actual coefficient values, or an ordinary-output tail. A finite n cutoff must still include every high angular eigenmode's response. A high-n spheroidal tail alone is not epsilon_j,N in the ordinary Legendre basis. Both ordinary output interface rows N-1 and N must be included.

ROOT_HIGH_MODE_ATTACK_002 was read as an unproved proposal. Its lower/upper sign mechanism is compatible with the parity phase in the series, but the actual finite y_l starting values and their error enclosure are not present in that input. This lane does not duplicate B's assigned check or report it as executed. Its numerical denominator is not inherited from qualitative flux.

First unpaid actual-field input remains a rigorously enclosed finite set of actual response coefficients with their full transformed tail, adequate to separate Theta from zero. No sign conclusion, review acceptance, or CB/SC endpoint follows from this normalization check.
