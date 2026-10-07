# A007 — finite joint REAL-wall update with source cancellation retained first

AUTHOR_RESEARCH; appended following the lead's request after A006. This is an exact calculation of a possible joint update, followed by its explicit first unproved gain conditions. It is not a claimed correction, nearroot, or another source-only inverse. Both geometry functions may be nonsymmetric with all angular modes.

## 1. Lawful finite update domain

Let A,B be smooth real positive radial materials with K contained in {|x|<=rho}, rho<min a and inf(b-a)>0. For this update test choose REAL smooth alpha,beta and set

    a'=a+alpha, b'=b+beta,
    alpha>=0,  min a'-rho>=delta_s>0,
    inf(b'-a')>=delta_w>0.                              (A007.1)

Positive fixed delta_s,delta_w are actual margins, not limits to a diagonal. The one-sided restriction alpha>=0 ensures EVERY old-field evaluation below is in A's own fluid, including its wall. This tests one lawful joint construction route; it is not asserted to exhaust all shape motions. Beta may have either sign subject to (A007.1).

Let U_A=p+P_A[-p_A] be the ACTUAL original-plane total field of the old inner material. Its outer residual is F(omega)=U_A(b(omega)omega). Its complete source representation, if attained, is already fixed modulo exterior-zero densities by A005; no independent source change is retained in the following formula.

Define the exact radial averages

    A_alpha(omega)=int_0^1 partial_r U_A((a+t alpha)omega)dt,
    B_beta(omega)=int_0^1 partial_r U_A((b+t beta)omega)dt. (A007.2)

They use the actual full field and depend on the finite real changes. The first complete new-wall trace is exactly

    g=U_A|partial A'=alpha A_alpha.                     (A007.3)

This follows from U_A(a omega)=0 and the fundamental theorem of calculus. Every segment for B_beta remains outside A since both radial endpoints exceed a. There is no evaluation of U_A in its solid.

## 2. Exact finite simultaneous value and normal update

On A's smaller exterior G_A' the old field is lawful. Exterior uniqueness, with the SAME p and outgoing remainder, gives

    U_A'=U_A-P_A'[g] on G_A'.                           (A007.4)

Let T'=gamma_B' P_A', with the actual new surface parametrizations. Pulling all displayed boundary functions back to omega gives

    F'=U_A'|partial B'
       =F+beta B_beta-T'[alpha A_alpha].                (A007.5)

This is an exact finite joint source/geometry relation: the source is forced by the newly corrected A', while a' and b' are independently REAL geometric unknowns. T' itself changes with a',b'. It is not frozen at the old geometry, nor expanded into a few modes. There is no Taylor remainder in (A007.5).

Let Q'=partial_nuB' U_A' and let q_B'[p] be B's NEW actual original-plane normal. Then on the actual B' surface

    Q'-q_B'[p]=Lambda_B'^out F'.                        (A007.6)

Indeed the two total fields have the same original plane and their difference is an outgoing solution with boundary F'. This pays BOTH complete Cauchy components once F'=0. At arbitrary residual it keeps their exact correlation, including every exterior angular mode. It does not identify an arbitrary shell normal from one single-layer equation.

The selected internal densities h1',h2' must represent this U_A' if the update is to stay in A003's class. They do not alter (A007.5) after first-wall matching.

## 3. An exact phase condition on the REAL outer displacement

Set W=T'[alpha A_alpha]. If F'=0, then at every omega

    Im(conj(B_beta)(F-W))=0.                            (A007.7)

At points with B_beta!=0 it further requires

    beta=-Re(conj(B_beta)(F-W))/|B_beta|^2.              (A007.8)

At points where B_beta=0 the condition is F-W=0; there is no division or normal nonvanishing assumption. Equations (A007.7)-(A007.8) are implicit because B_beta and T' use the NEW real geometry. They cannot be satisfied by selecting complex beta, by dropping a phase, or by replacing W with an arbitrary boundary load. Even allowing arbitrary complete internal source coefficients does not change this exact requirement.

The missing phase cancellation (A007.7) is a specific pointwise obstruction/gain target on the SAME generated actual field. It is not a new uniqueness result and is not claimed sufficient without (A007.8), the geometry margins, and source realizability.

## 4. The correct volume-source budget, not the surface j_l-zero test

FULL C004 and C007 reads were made before this section. C004 concerns a single-layer density on ONE sphere. Its multiplier j_l(rho) can vanish. That is NOT the multiplier of a radial VOLUME density.

For an L2 volume density supported in the full ball B_rho, the farfield coefficients in the real Y_lm basis satisfy

    f_lm=(-i)^l int_0^rho j_l(r)sigma_lm(r)r^2 dr.

Put I_l(rho)=int_0^rho j_l(r)^2r^2 dr. It is strictly positive for every l, since j_l is not the zero analytic function on (0,rho). Radial Cauchy–Schwarz and angular Parseval give the exact minimum squared source norm

    S_rho(f)=sum_(ALL l,m) |f_lm|^2/I_l(rho).            (A007.9)

When the sum is finite, its minimizing L2 source has
sigma_lm(r)=i^l f_lm j_l(r)/I_l(rho). This reconstructs all phases. For the SMALLER smooth compact K class of A003, finiteness is necessary and is not asserted sufficient. Since |sigma|^2=h1^2+h2^2, the same lower cost is paid by the two real source functions.

The all-degree tail follows directly from the regular Bessel series:

    I_l(rho)=rho^(2l+3)/[(2l+3)((2l+1)!!)^2]*(1+O_rho(1/l)).

On [0,rho] the relative absolute correction after the leading term is bounded by exp(rho^2/[2(2l+3)])-1; squaring and integrating pays the uniform tail. Small degrees remain exact. There is no surface-resonance exclusion when j_l(rho)=0.

## 5. Joint all-order source change forced by the REAL geometry

Let E_A' map a whole boundary datum on A' to the complete farfield of its actual outgoing Dirichlet solution. Taking the full farfield of (A007.4) yields

    f_A'=f_A-w,   w=E_A'[alpha A_alpha].                (A007.10)

The same g=alpha A_alpha drives BOTH the physical second-wall change W and the entire source-cost change w. Neither can be selected independently. In particular T'g and E_A'g are traces of one outgoing field on one actual exterior.

If f_A and w lie in the exact weighted space of (A007.9), then

    S_rho(f_A')=S_rho(f_A)-2 Re <f_A,w>_rho+||w||_rho^2, (A007.11)
    <u,v>_rho=sum_(ALL l,m) conj(u_lm)v_lm/I_l(rho).

Membership of w in this space is itself nonautomatic. If f_A is in it but w is not, then f_A-w is not in it; the new field cannot have ANY L2 source in B_rho. The expression (A007.11) is used only after membership, never as a formal subtraction of divergent costs.

For a proposed finite squared source budget M2, a necessary exact gain inequality is

    2 Re <f_A,w>_rho >= ||w||_rho^2-[M2-S_rho(f_A)].     (A007.12)

It involves the actual physical scattering response of the real displacement, not a free vector of desired moments. No positivity or favorable sign of this correlation has been proved.

## 6. Precise first unproved joint gain

For one finite step, pull back functions on B' by its radial chart and use the complete Cauchy graph norm

    ||u||_X(B')^2=||u||_Hs(partial B')^2
                    +||Lambda_B'^out u||_H(s-1)(partial B')^2,

at a fixed s>2. Each norm and area belongs to the ACTUAL new wall. This is a full function-space norm, not samples or finite moments. Let J=beta B_beta-T'[alpha A_alpha]. A true contraction factor 0<theta<1 would require the explicit inequality

    2 Re <F,J>_X(B')+||J||_X(B')^2
                   <= -(1-theta^2)||F||_X(B')^2.       (A007.13)

The finite joint problem is to produce REAL alpha,beta satisfying (A007.1), with the SAME actual g and w satisfying weighted-space membership and (A007.12), while (A007.13) holds. If exact closure is claimed, replace (A007.13) by F+J=0 and enforce (A007.7)-(A007.8), including their zero cases.

THIS is the first unproved joint gain inequality for the proposed correcting route: (A007.13) under the simultaneous actual source constraint (A007.12). No alpha,beta or attained starting non-diagonal source/geometry has been exhibited for it. One cannot prove it by increasing source norm or by assigning an outgoing farfield: A005 cancels that source freedom first, and (A007.10) ties the farfield change to the very same real wall datum that enters the phase condition.

Even a single such step would not establish an iteration without controlled actual geometry norms, persistent finite gaps, source support regularity, and a justified summable nonlinear sequence. None is silently asserted. This record offers a concrete all-order finite-step test for the lead/B rather than generic inverse terminology.

## Scope and provenance

The finite update is based on exterior uniqueness and radial integration, with no approximation and no hidden total-field radiation assumption. The volume source cost was independently rederived from its exact kernel and compared with C007; its extra smooth-K restriction is retained. C004's surface j_l zeros were explicitly not imported. No old near-round state, ellipsoid, auxiliary incident wave, or older homotopy was restarted. No computation, numerical sweep, or service call occurred.

Reproduce (A007.3) by integrating the actual radial derivative, (A007.4) by outgoing boundary uniqueness on A', (A007.5) by the second radial integration, (A007.6) by outgoing Dirichlet uniqueness on B', and (A007.9)-(A007.13) by full Parseval and exact Hilbert-space algebra. These identities are verified analytic author derivations; the gain and existence assertions are explicitly unpaid.
