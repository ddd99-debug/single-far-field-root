# Interior representation lower bound and a stronger path test

R002 N2 author derivation. RH_MODE=RETHLAS_ONLY. This tests one further property of the ACTUAL physical generator, then shows that the resulting estimate alone still does not exclude endpoint return. No obstacle counterexample is asserted.

## 1. A physical estimate absent from arbitrary Gaussian smoothing

Let B_r(o) have closure strictly inside D. The zero-extension representation is valid for every angular distribution g by linearity and continuity:

    H_g = S_D N_D g                      in D.

The single-layer kernel is smooth on B_r(o) times Gamma_D because the sets are separated. Therefore

    ||H_g||_L2(B_r(o)) <= C ||N_Dg||_H^(-1/2)(Gamma_D).

If an outward family has h_t uniformly positive, its generator Q_t=beta N_t* h_t N_t controls the square of the left side, with a locally uniform constant for a compact smooth family sharing that interior ball. Translate o to zero by the exact unitary angular multiplication exp(ik d(alpha) dot o); this preserves the physical source and changes its center convention. In particular delta_alpha becomes exp(ik d(alpha) dot o)delta_alpha, the known physical center phase; this scalar is not silently reset to one.

Using the original angular Fourier convention a_m=<g,exp(-im alpha)>, Parseval gives

    ||H_g||²_L2(B_r)
       =2pi sum_m |a_m|² integral_0^r |J_m(k s)|² s ds.

For any 0<a<kr/2 there is c_a>0 such that

    integral_0^r |J_m(k s)|² s ds
       >= c_a a^(2|m|)/(|m|!)²             for every integer m.

For large |m| this follows uniformly from the defining Bessel series on [0,r], whose integral has leading size r²(kr/2)^(2|m|)/(2|m|+2)(|m|!)². The factor (a/(kr/2))^(2|m|) absorbs the polynomial loss. The remaining finitely many positive integrals have a positive minimum after normalization.

Thus, up to the known center conjugation, an actual strictly outward generator obeys a factorial weighted bound

    <Q_t g,g> >= c ||W_a g||²_L2,
    W_a e_m = a^|m|/(|m|!) e_m.                          (1)

This is stronger than mere distributional injectivity. The Gaussian B*TB from the initial root stress test does not have this bound, as a pure high Fourier mode shows.

## 2. The exact finite-band differential recurrence

The bound(1) still does not by itself enforce no return. Rotate alpha to0 and retain

    h=sin² theta, f=2+cos(2theta), B u=h(fu'-f'u).

Expanding gives

    B=(3/4-(1/2)cos2theta-(1/4)cos4theta) partial_theta
         +sin2theta-(1/2)sin4theta.

For v=Bu and every integer n,

    v_n=(i/8)[6n u_n-2n(u_(n-2)+u_(n+2))
                   -(n-6)u_(n-4)-(n+6)u_(n+4)].           (2)

Solving(2) forward for n>=1 and backward for n<=-1 gives constants C0,C1 such that, for |n|>=5,

    |u_n| <= C0 11^|n|[||P_4u|| + sum_(1<=|j|<=|n|) |v_j|]. (3)

Here P_4 is the exact Fourier projection |m|<=4. To verify(3), in the forward recursion divide by n+6; the four coefficients of preceding u values have total absolute value at most11, and the forcing coefficient is at most8. The initial indices needed are all between -4 and4. The backward recursion is the conjugate-index analogue. No unknown mode is dropped: P_4 supplies initial data for an exact infinite recurrence.

Take 0<b<=1. Since W_b(j)=b^|j|/|j|! is decreasing for nonnegative |j|,

    sum_(|j|<=n)|v_j| <= (2n+1) n! b^(-n) ||W_b v||_L2.

Multiply(3) by a^|n|/|n|!, choose 0<a<b/22, and sum squares. The geometric series converges. The finitely many small indices are absorbed into P_4. Hence

    ||W_a u||² <= C [||P_4u||² + ||W_b B u||²]             (4)

for EVERY periodic distribution u. Polynomial coefficient growth is enough to justify every weighted sum; there is no L2 assumption on u.

## 3. Exact path with the physical factorial lower bound

Replace the Gaussian multiplier in the root construction by T_b=W_b² and put

    K=epsilon B* T_b B,

with epsilon>0 chosen so ||K||<2pi. Its distribution kernel remains exactly

    E=span{f,f chi_(0,pi),delta_0,delta_pi}.

The proof is unchanged: T_b is injective on distributions, maps them to analytic functions, and B* is injective on smooth functions. The quadratic form is epsilon||W_b Bu||². Its kernel is entire periodic in both angles; factorial coefficients survive the finite shifts and polynomial multipliers of B. Powers and exponentials retain entire kernels by the row/column bound used in POSITIVE_PATH_STRESS.md.

Now take P=P_4 (which is injective on E since P_2 already is), R=I-2P, K'=RKR, A_t=exp(-i pi tP), C_t=exp(-itK'), and V_t=A_t C_t A_t. The same exact identities give

    V_1=exp(-iK),   V_1 delta_0=delta_0,
    Q_t=i V_t* dot V_t
       =pi P+A_t* K' A_t+pi A_t* C_t* P C_t A_t.

Apply(4) to w=R A_tu. Both R and A_t commute with W_a and P and are diagonal unitary on Fourier modes. Consequently

    ||W_a u||²=||W_a w||²
       <= C[||Pu||²+||W_b B R A_tu||²]
       <= C' <Q_tu,u>.                                    (5)

The constants are uniform in t. Thus the exact singular endpoint return persists despite a physical-type factorial lower bound, strict positivity on all distributions, reciprocity, entire kernels and finite total phase winding. Sandwiching by the original base phase as before retains the common nonzero unit-atom endpoint far-field column. Since P_f acts in modes0,+/-2, it commutes with P_4 and is boundedly invertible in every W_a norm, so the lower bound survives that final sandwich too.

## First physical property still unused

The actual representation H_g=S_D N_Dg is an operator identity involving a Euclidean single-layer kernel and one actual closed boundary. Passing to its norm consequence(1) loses that range structure. The stress path satisfies the norm consequence without claiming that any N_t is a physical Neumann map on an actual nested family. Thus a successful next step must use exact physical range compatibility or some other geometric information, not only injectivity, positivity, growth class or this weighted lower bound.

## Scope and reproducibility

The physical estimate follows directly from the already given source representation; the stress extension is elementary Fourier algebra and weighted sequence estimates. There are no numerical claims. Recompute(2), the coefficient sum11, the geometric estimate for a<b/22, and the exact endpoint identity. The factorial lower bound is an exact mathematical obstruction to a proposed implication, not a realization or optimization of a physical counterexample.
