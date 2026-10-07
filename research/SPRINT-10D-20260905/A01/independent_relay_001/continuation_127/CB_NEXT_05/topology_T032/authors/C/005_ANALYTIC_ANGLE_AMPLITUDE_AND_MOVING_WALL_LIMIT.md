# C005 — bounded integration of A005/A006 with C004, including M008

AUTHOR_RESEARCH, author collaboration only. A005, A006, A007, B002, M007 and M008 were read FULL. C004 remains unchanged. This note closes C's assigned nonlinear/amplitude work at the same fixed actual pair; it does not assert a matched state or independent acceptance.

## 1. The complete complex-angle norm is a bounded fixed observation

Fix sigma>0 and

    K_sigma={zeta in C3: zeta.zeta=1, |Im zeta|<=sigma},
    ||F||Y_sigma=sup_(K_sigma)|F|.

This compact set has |Re zeta|^2=1+|Im zeta|^2. It concerns outgoing ANGULAR analyticity. It is not a complex neighborhood of either wall and is not an analytic-width assumption on a smooth supported deformation.

On C004's fixed enclosing sphere Sigma, an outgoing field with trace v has the exact entire far-field representation

    T_Sigma v(zeta)=integral_Sigma
          {v partial_n exp(-ik zeta.x)
                         -exp(-ik zeta.x) Lambda_out v}.   (C5.1)

For v in H1/2(Sigma), both terms are Sobolev dualities. On K_sigma all H1/2 and H-1/2 norms of the exponential and its normal derivative are uniformly finite, because Sigma and K_sigma are compact. The fixed full Lambda_out is bounded H1/2->H-1/2. Therefore

    ||T_Sigma v||Y_sigma<=C_sigma ||v||H1/2(Sigma).        (C5.2)

Equivalently use C(K_sigma) as the output Banach space; the actual output functions are restrictions of holomorphic functions. Thus EXACTLY the fixed H1 analytic solution argument of C004 applies, with C_sigma replacing C_r. The original p contributes the fixed scattered-trace subtraction at Sigma; its nonzero forcing in C004(5) remains unchanged. No continuation estimate from real-angle L2 is invoked.

In particular the whole bound C004(C4.2) holds in Y_sigma:

    ||R_(j,N,t)||Y_sigma
       <=C_sigma { |t|^3N^5+|t|^4N^8
                          +( |t|N+|t|^2N^4 )^3 }.       (C5.3)

All constants refer to the SAME fixed actual pair and profiles. Both full outgoing imaginary DtNs, source updates and area/normal effects remain inside the exact variational solutions and physical jets. The norm conversion adds no unproved uniform inverse over new domains.

## 2. Nonzero exact first responses and source-dependent amplitude

Use the two nonzero profiles of A005. Each h_j,N=a_j cos(N phi_j) is nonzero: a_j is nonzero on an open set, and a noncritical phi_j cannot make its cosine identically zero on that set. On the support q_j!=0, so q_j h_j,N is nonzero. The complete outgoing Dirichlet-to-far-field map is injective, by Rellich and exterior uniqueness. Consequently

    m_N=max_j ||W_j,N^infinity||Y_sigma>0

for every finite N. No computed approximation or lower numerical bound for m_N is asserted. Its positivity follows from exact injectivity and the inclusion of real directions in K_sigma.

A005(5.12), from smooth actual kernels tested uniformly on K_sigma, gives m_N=O(N^-L) for EVERY fixed L. Define precisely as A006

    t_N=sqrt(N m_N),   epsilon_N=m_N=t_N^2/N.            (C5.4)

For every fixed P, choose L>2P+1; then t_N N^P tends to zero. This deduction uses only an upper bound of arbitrary fixed order, not a uniform bound in L or an analyticity assumption on the wall.

The first-order output is negligible at exactly this scale:

    ||t_N W_j,N^infinity||Y_sigma/epsilon_N<=t_N ->0.     (C5.5)

Every term of (C5.3) is also negligible. Their normalized bounds are, respectively,

    C t_N N^6,   C t_N^2 N^9,   C t_N N^4 (eventually), (C5.6)

where the last estimate uses t_N N^3<=1 to bound
(t_N N+t_N^2N^4)^3 by C t_N^3N^3. Each tends to zero by the preceding superalgebraic property. This checks the MIXED h/g term as well as the cubic-in-displacement term; no term is absorbed without its N power being paid.

## 3. Exact assembled outgoing increment and factor

A005's full estimate, independently derived by its author and now read by C, is

    N Z_j,N^infinity=L_j+O_Ysigma(N^-1),
    L_j=(i/2) T_j[ rho_j/conjugate(q_j) ],
    rho_j=div_Gammaj{a_j^2 |d phi_j|^-1 P_perp J_qj}.    (C5.7)

C checks that this is precisely the jet entering (C5.3): the compensating g_j,N uses the same actual q_j,Lambda_j, physical normal and source p as C004. No substitution of a trial load is needed. Inserting (C5.5)-(C5.7) gives

    [F_j(D_j,rho_N)-F_j(D_j)]/epsilon_N
           -> L_j/2=(i/4)T_j[rho_j/conjugate(q_j)]       (C5.8)

in the FULL Y_sigma norm. The extra factor1/2 is the ordinary Taylor factor. The pair increment is the signed difference of these two actual limits. Their nonzero single-wall character and the option of scaling one real amplitude by2 to avoid exact cancellation are as in A005/A006; scaling changes the quadratic direction by4 and requires recomputing m_N for that exact chosen pair of profiles. It does not align the limit with the current residual.

This is a conditional composition of the stated A005 asymptotic with C's proved nonlinear estimate, with all signs/factors and physical input bindings checked. C has not acted as final reviewer of A005 or of this joint object. It remains AUTHOR_RESEARCH / NOT_SUBMITTED / NOT_FORMALIZED.

## 4. All fixed smooth geometry norms and real cost

C004 supplies, for every fixed integer m,

    ||rho_j,N||Cm<=C_m(t_N N^m+t_N^2 N^(m+3)) ->0.       (C5.9)

Thus THIS adaptive sequence, unlike a single fixed polynomial t=N^-7, converges to its original wall in every C^m seminorm. It consists of one actual smooth real graph per obstacle and N. There is no assertion of a differentiable selection as a function of epsilon_N, which need not be monotone, and no matching iteration or new endpoint is inferred.

For all sufficiently large finite N, the fixed disjoint collars give an ambient diffeomorphism of each material; the entire wall and own exterior remain connected, the shell remains connected, and the old positive separation/reach margins can be retained. The two base obstacles approach their respective original shapes, not each other. The original residual F_A-F_B is unchanged to zeroth order; these are not near-roots merely because their response increments vanish.

There is no uniform small-cost real inverse. Already the C0 size of a nonzero h_j,N is bounded below along large N, while t_N g_j,N is negligible relative to it, so the nontrivial graph has C0 size comparable to t_N. Its output scale is epsilon_N=t_N^2/N. The ratio of this displacement to the output scale is at least a fixed multiple of N/t_N, which diverges. Stronger geometry norms are costlier. C-infinity smallness in (C5.9) is compatible with this diverging normalized cost.

## 5. M008: fixed observations can be paid; moving walls cannot be conflated

For an INNER-only deformation, choose fixed nested collars of Gamma_B disjoint from the A deformation collar. The pullback is identity there. The actual solution and each of its Taylor coefficients solve the SAME homogeneous Helmholtz equation in this fixed B neighborhood. The Taylor remainder therefore does also. Fixed interior elliptic regularity upgrades its H1 bound from C004 to every finite Sobolev norm on the smaller collar, hence to C^r traces of BOTH value and nu_B derivative on Gamma_B. Combined with the smooth separated-wall observation kernel, this pays M008's same-scale fixed-B Cauchy assertion without inverting a far-field map.

For JOINT wall changes, the actual value residual pulled to Gamma_B is

    r_N(x)=U_A,N(x+rho_B,N(x)nu_B(x)).

Its exact first coefficient is

    -Tr_B P_A(q_A h_A,N)+h_B,N a_0,
    a_0=partial_nuB U_A=q_B+Lambda_B f,
    f=U_A|Gamma_B.                                     (C5.10)

The second term is real evaluation/transport of the physical U_A on the moved B wall. It is not removed by U_B,N being zero on its OWN wall. There is no freedom to replace a_0 by q_B off zero.

If a_B a_0 is nonzero on some part of the selected support, then by the real cosine-square average

    ||h_B,N a_0||L2(B)^2
            ->(1/2)integral_B |a_B a_0|^2 dS>0.         (C5.11)

The first term of (C5.10) is superalgebraically small by separation. All higher graph/evaluation terms cost fixed powers of N at any chosen finite norm, by C004 and fixed-collar interior estimates; after division by t_N they vanish because t_N beats every power. Thus the actual value-residual change has L2 size asymptotic to a positive constant times t_N in this stated case. It is NOT O(epsilon_N), since t_N/epsilon_N=N/t_N diverges. A common same-scale complete moving-wall Cauchy statement would already fail at its value component. Normal rotation and area transport add further terms to a normal-component assertion and cannot repair this failed value bound.

This verifies M008's CONDITIONAL limitation. It does not assert a_0 is nonzero on every possible trial support. Nor does it contradict (C5.8), rule out matching, or rule out the inner-only fixed-wall module. It prevents using this outgoing limit as a cost-free moving-wall residual correction.

## 6. Actual source cone and first remaining arrow

B002's actual two-wall pairing was read. Its opposite-signed cone polar is the old monotone phase-lock condition, with both adjoint normals generated by the ONE actual residual. It correctly does not infer that the lock is attainable or impossible. The exact normalization for the ASSEMBLED ray (C5.8) is half B002's second-jet direction, so the objective pairing is multiplied by1/2; its sign and polar are unchanged.

No contradiction with the optical law is created: A007's current divergence has zero integral, and the generated ray obeys the physical optical tangent identity. Its being outside a SINGLE obstacle's exact real first-jet range is not a statement about the combined two-wall range or its closure.

ONE FIRST UNPAID ARROW: obtain a useful correction of the ACTUAL complete two-wall mismatch from the source-constrained generated cone, with the chosen fixed/moving Cauchy norm and its full nonlinear/geometry costs. The bounded module here does not prove that arrow, a protected matching range, CB uniqueness or a CB counterexample.

## 7. Reproduction and closeout scope

Reproduce the compact-zeta Sobolev duality bound (C5.1)-(C5.2), positivity of m_N by exact full-output injectivity, the three separate ratios (C5.6), the Taylor factor in (C5.8), every fixed seminorm in (C5.9), and the actual moving-wall transport in (C5.10). No additional service/model/agent, formal proof or numerical test was requested. All requested C-owned visible work has now been settled; final administrative read/hash records do not create further mathematical obligations.
