# Joint amplitude/frequency windows

Author mathematics; the actual W2 state enters Window I. Its entry into Window II is unproved. All constants below are the new actual state's constants in PROOF §§1–5, after normalizing phi=e phibar and r=e rbar. No n,h is reselected.

## I. Arbitrary finite smooth debit, positive finite progress

Choose s≥6, p=s+1, L=s+3, a=1/2. All derivatives needed for L integrations by parts, the C8 second-order tests, phase amplitudes, complete kernels and the graph/ambient costs through s are charged before N. Define C_err,C_geo,m exactly as PROOF §6. For a chosen graph threshold eta_m>0 at each m≤s and 0<tau_cap≤1/4, set

    N=1+ceil max{N0,1,128 C_err,
                 max_(m≤s) C_geo,m/eta_m,
                 [a²/(e tau_cap)]^(1/(2p+1))},
    delta=a N^−p, tau=a²/(e N^(2p+1)).                    (I.1)

| Constraint | Joint payment |
|---|---|
| Linear leakage relative to tau e | (C_leak,L/a) N^(p+1−L)=(C_leak,L/a)/N |
| Full outgoing quadratic error | Cosc/(2N) |
| Complete nonlinear remainder | Cnl a N^(6−p)≤Cnl a/N |
| Ordinary/oscillatory mixing | M2 P1[a_h a N^(1−p)+(a_g/2)a²N^(4−2p)+(P1/2)a²N^(−2p−1)]≤its recorded constant/N |
| Taylor reduction | delta N³=aN^(3−p)≤1 |
| Graph order m≤s | G_m≤C_geo,m/N≤eta_m |
| All mixed/straight segments | sum of the three absolute heights is ≤G1, chosen inside the complete analytic ball |
| Physical path slacks | tau<tau_cap, with the absolute path error ≤tau e/128; no u²-normalized leakage bound |
| Ambient path, inverse, composition | eta_m is reduced using the finite extension/inverse/chain bounds of PROOF §1.3 |

Every entry in the maximum is finite on the actual state. Thus this is an honest nonempty intersection. It makes no claim that tau is bounded below over infinitely many updates.

For a requested ambient debit b_m, one concrete procedure is: bound the inverse/chain polynomials on E_i G_i≤1, E1G1≤1/16, then take eta_i≤1/max(1,E_i) and eta_i≤min_(m≥i) b_m/[max(1,D_m)(s+1)]. Also include the actual graph-ball, conormal and geometry thresholds. This finite positive minimum pays all m≤s. The requested debit is for the current step; it is subsequently summed in one fixed ambient frame.

## II. A prescribed advance t: a lower AND an upper frequency bound

Fix t>0 and put x=t e, delta=sqrt(x N). Let epsilon=1/1024. Split the six error terms in PROOF (5.4), requiring each≤epsilon. This gives total≤6/1024<1/128. Use zero-term conventions: a vanished term contributes no restriction. Positive constants may instead be enlarged to at least one for conservative divisors.

Define

    N_min=max{N0,1,Cosc/(2epsilon),
                   [C_leak,L/(epsilon sqrt(x))]^(1/(L−1/2))}. (II.1)

Define N_max as the minimum of

    [epsilon/(Cnl sqrt(x))]^(2/13),
    [epsilon/(M2 P1 a_h sqrt(x))]^(2/3),
    [2epsilon/(M2 P1 a_g x)]^(1/5),
    x^(−1/7),
    [eta_m/(3 A_h,m sqrt(x))]^(1/(m+1/2))   (0≤m≤s),
    [2eta_m/(3 A_g,m x)]^(1/(m+4))          (0≤m≤s).       (II.2)

In addition require

    (M2/2) x P1²≤epsilon,
    x P_m≤eta_m/3 for every m≤s,
    ceil(N_min)≤floor(N_max),                             (II.3)

and t≤tau_cap when retaining the primary whole-path eligibility constants. Set N=ceil(N_min). Then all six relative errors, delta N³≤1, every G_m≤eta_m, the complete graph ball and its mixed segments hold. This proves the sufficient fixed-progress window, including its integer condition. It does not assert necessity: failure of (II.3) can be a failure of these estimates.

For fixed price bounds, fixed positive eta_m and L>s+1, this interval eventually exists as x decreases: the only x-dependent lower power is x^(−1/(2L−1)); among the upper bounds the slowest possible power at s≥6 is x^(−1/(2s+1)). Since 2L−1>2s+1, the upper bounds eventually exceed the lower one with room for an integer. The two x-linear restrictions also eventually hold. This argument is UNIFORM ONLY when those price bounds are independently available. It does not let the actual controls or domain vary while silently freezing their prices.

For actual D0 and t=1/4, neither (II.3) nor the six-step continuation of this test has been proved. The old W1 parameter choices only pay its initial macro optical/source inequalities. They did not compare e0 to these new inner prices and eta_m. They may not be revisited.

## III. Conditional direct halving on one graph

Use target Tquarter=eV/(4v) on the SAME current state and rebuild its controls; the optical correction has norm≤e/128 because |ell_D(R−Tquarter)|≤3gamma e²/2. The control error is still≤3e/128. Apply Window II with t=1 to these newly priced controls, including its geometry/graph constraints. It yields

    7e/32≤e_new≤9e/32<e/2.

This avoids any claim that prices persist across six updates. It is conditional on the displayed, entirely forward entry inequalities; actual D0 entry is UNPROVED. If all intermediate ac6 angle/positive-residual tests are also demanded, their absolute-path inequalities must be included separately; t=1 need not meet the primary tau_cap. Legal complete geometry and the endpoint estimate alone do not pay those additional tests.

## IV. Progress versus the certified cost rate

For any admissible delta,N the graph-cost upper estimate per unit tau is exactly

    G_m/tau=e A_h,m N^(m+1)/delta
                        +(e A_g,m/2)N^(m+4)+e P_m.       (IV.1)

The Eulerian debit has the further current extension/composition factor D_m. Smaller delta reduces one-step size but increases the first term in the certified cost per progress. Raising N reduces leakage and the finite-test remainder but increases these geometry prices. For Window I this first term is e A_h,m N^(m+p+1)/a. These are upper estimates, not actual lower bounds on cost, and their divergence is not a physical obstruction.

The exact missing comparison for a block is simultaneous payment of

    sum tau_n≥(32/15)log 2,
    sum c_(n,6)<the allocated remaining fixed-environment safety,
    sum c_(n,m)≤the allocated block budget, m≤s_j,

with controls, N and delta evaluated on the generated actual states. The windows above supply all individual quantities but do not establish this comparison at D0.

## V. What a useful actual price-growth estimate would have to pay

The following substitution makes the missing rate relation explicit; it is a diagnostic conditional calculation, not an extra hypothesis asserted at D0. At a fixed order s, suppose along the relevant actual states the coefficients of the six relative errors are bounded by constants times e to the following negative powers:

    C_leak,L: u_L; Cosc: u_o; Cnl: u_n;
    M2 P1 a_h: u_1; M2 P1 a_g/2: u_2;
    M2 P1²/2: u_3.

Likewise write A_h,m≤H_m e^(−v_h,m), A_g,m/2≤G_m^price e^(−v_g,m), and P_m≤P_m^price e^(−v_p,m). For t fixed, q>0 and N=ceil(e^(−q)), the six errors tend to zero if

    q>(u_L+1/2)/(L−1/2),   q>u_o,
    q<(1/2−u_n)/(13/2),
    q<(1/2−u_1)/(3/2),     q<(1−u_2)/5,   u_3<1.

To pay graph allowances eta_m≥eta_m^price e^(z_m), with z_m>0 for geometric decay across half blocks, the additional strict conditions are

    q<(1/2−v_h,m−z_m)/(m+1/2),
    q<(1−v_g,m−z_m)/(m+4),
    v_p,m+z_m<1,          q<1/7.

Ambient conversion growth must be included in the exponents or in the allowances before using this test. Integer rounding contributes only finite factors for e≤1. If all these strict inequalities hold with uniform prefactors and a positive gap, every error and graph quotient tends to zero by direct substitution, so sufficiently small e pays the fixed-order window. Actual entry still requires an explicit threshold comparison or a paid finite prefix. Increasing s also requires new derivative prefactors and gaps; one fixed-order calculation is not an all-order schedule.

No such favorable exponent package is proved for the actual trajectory here. In particular Bhat involves (C_Q LZ)^(1/beta), and P_m adds the actual mollifier powers. Absolute strong bounds alone give a normalized bound proportional to 1/e, not the exponents needed above. Conversely these sufficient inequalities can fail while sharper correlated estimates or different actual controls work. This calculation is not a mechanism obstruction.
