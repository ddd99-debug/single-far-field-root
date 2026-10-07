# No finite-order activation of the original plane from a high-multiplicity radial coincidence

AUTHOR_RESEARCH, C088 R4. RH_MODE=RETHLAS_ONLY. This is a scoped complete candidate; no verifier or formal proof is claimed. The original arbitrary-obstacle problem remains UNRESOLVED. The C1 predecessor and its simple-E first version are preserved separately.

## 1. Selected theorem and hypotheses

Fix the original k>0 and d in S². Let

    L=2pi,
    s=(-15+sqrt(40L²-375))/4,
    A=(-L+sqrt(L²+4s))/2, B=A+L,
    a=A/k, b=B/k,
    I0(x)=sqrt(4pi) j0(k|x|).

For any finite integer N>=1, no family satisfying all the following conditions exists:

1. D1(0)=B_a and D2(0)=B_b. For 0<=t<epsilon their boundaries are complete real radial graphs r=r_j(t,omega) over the reference spheres, with r_1(0)=a and r_2(0)=b. Each r_j is a right-C^N curve in C∞(S²); in particular all real graph derivatives through order N exist in every spatial C^m norm.
2. The common incident field is

       I_t=alpha(t) I0+epsilon(t) p_d,

   where alpha,epsilon are scalar right-C^N functions, alpha(0)=1, epsilon(0)=0, epsilon^(j)(0)=0 for 1<=j<N and epsilon^(N)(0)!=0. Complex alpha and epsilon are allowed. The special choice alpha=1-epsilon includes the intended interpolation from I0 to the coefficient-one original plane. No change in k or d is made.
3. Each actual sound-soft scattered field is outgoing, and the two complete complex far fields agree for every t in that interval.

The reference shell has dim E>=8 at eigenvalue k². Thus this statement retains a genuinely degenerate full defect space; it is not the old simple-eigenvalue real-phase obstruction. No assumption says that an arbitrary original ambiguity can be reached by any such path.

## 2. Exact physical seed and multiplicity

The constants satisfy 0<s<5: use pi>3 for positivity and pi²<10 for sqrt(40L²-375)<35. Then 0<A=s/B<s/L<5/6. Using additionally pi<22/7 gives B<44/7+5/6=299/42, hence B²<56. In particular the radii are positive and strictly separated.

On r>a define

    U0(r)=sqrt(4pi)e^(-iA) sin(kr-A)/(kr),
    s0(r)=-sqrt(4pi)e^(-iA) sin A e^(ikr)/(kr).

Expanding the sine proves U0=I0+s0. It vanishes at r=a,b, and s0 is outgoing and nonzero because 0<A<5/6. Exterior Dirichlet uniqueness identifies this as the complete ACTUAL solution for either obstacle. Its pole at the origin is strictly inside both materials. The whole physical normal derivatives are

    q_a=sqrt(4pi)e^(-iA)/a,
    q_b=sqrt(4pi)e^(-iA)/b.                       (2.1)

Both e^(iA)q_j are real, nonzero constants. There is no omitted common component or hidden-fluid branch in this exact spherical seed.

For the multiplicity check, the radial sine is one shell eigenfunction. The recurrence for spherical outgoing Hankel functions gives

    h3(t)=e^(it)P(t)/t⁴,
    P(t)=t³+6it²-15t-15i.

Expanding the polynomials gives

    Im(P(B)conjugate(P(A)))
      =-(B-A)[6(AB)²+45AB+225-15(B-A)²].          (2.2)

By AB=s, B-A=L=2pi and 2s²+15s+75-5L²=0, (2.2) is zero. Thus Im(h3(B)conjugate(h3(A)))=0. Writing h3=j3+i y3, the nonzero radial solution

    R3(r)=j3(kr)y3(A)-y3(kr)j3(A)

has zero endpoints. Nonzero follows from j3 y3'-j3' y3=1/t², obtained from the radial ODE and its large-t normalization. The seven degree-three spherical harmonics multiply R3 to seven further linearly independent eigenfunctions. Other low modes are neither excluded nor discarded.

## 3. Parameter-dependent physical solutions through order N

This paragraph justifies the required higher derivatives; a first-derivative citation alone is insufficient.

Fix a large outer sphere Sigma_R. For each obstacle separately extend its radial graph displacement to a C^N curve of C∞ diffeomorphisms T_j(t) of its truncated reference exterior, equal to the prescribed graph map near the material wall and equal to the identity near Sigma_R. A radial cutoff in a thin reference collar does this; the smallness of the displacement guarantees positive Jacobian. Pull back the total field to the fixed exterior Omega_j^R=B_R\closure(D_j(0)). Its material Dirichlet trace is zero.

Use the exact outgoing exterior Dirichlet-to-Neumann map Lambda_R on Sigma_R, with outward radial derivative. The total-field weak equation has the fixed outer forcing

    (partial_r-Lambda_R)I_t,

and, after pullback, its volume coefficients are

    J_t DT_t^(-1)DT_t^(-T),   -k² J_t,

while the outer DtN term is unchanged because T_t is identity there. Here J_t=det DT_t. All these coefficient maps are C^N in t in every spatial C^m norm, hence the variational operator is a C^N family of bounded maps from the fixed zero-inner-trace H¹ space to its dual. At t=0 it is invertible: the usual coercive-plus-compact exterior form is Fredholm, and its nullspace is zero by complete-wall outgoing uniqueness. This is the same carrying foundation as C087 REQ3 Appendix A, with an exact outer-sphere boundary condition rather than a radiation truncation.

The inverse remains bounded and C^N for small t by the resolvent identity and the elementary derivative formula (A_t^(-1))'=-A_t^(-1)A_t'A_t^(-1), iterated N times. Thus pulled-back total fields are C^N in H¹. Differentiate their weak equations through order N; smooth parameter and spatial coefficients, zero fixed inner trace, and smooth right sides give the corresponding spatial H^m bounds for every finite m by local elliptic regularity, successively for each parameter derivative. This includes original smooth wall collars. The graph curves are C^N in C∞ precisely to supply all spatial derivatives used in this bootstrapping.

Converting from material to Eulerian derivatives by differentiating composition with T_t^(-1) gives fields

    V_j=partial_t^j U_1(t)|_(t=0), j=0,...,N,

defined on fixed compact subsets of r>a, solving Helmholtz there and possessing smooth one-sided traces on r=a. V_0=U0. The jth scattered derivative is outgoing: at Sigma_R its derivative trace obeys the fixed exact DtN relation, and its unique outgoing extension is a compact-surface outgoing representation. It has a smooth far field and O(1/r) decay. Consequently

    V_j=alpha^(j)(0) I0 + outgoing field,   j<N,
    V_N=alpha^(N)(0) I0+epsilon^(N)(0)p_d+outgoing field. (3.1)

Equality of actual far fields for all t implies equality of the two fields on every fixed sufficiently far compact set, by Rellich. Differentiate through order N and continue in the connected reference region r>b. Hence the two obstacle derivatives agree there. Since the D1-derived V_j are defined smoothly through the reference outer sphere, their full exterior radial jets at r=b equal those of the D2-derived derivatives. No value in a moving solid is used; all Eulerian derivatives were obtained from physical fluid compact sets and their genuine one-sided trace limits.

For background comparison, Kirsch1993, DOI10.1088/0266-5611/9/1/005, Theorem2.1 and Remarks(a),(b), proves the first-order version for C2 real deformations and fixed plane incidence: the far-field derivative is that of the outgoing Helmholtz solution with boundary value −(h·nu)q, with local exterior field convergence. Its full proof was read. The higher-order argument above is given explicitly rather than attributed to that theorem.

## 4. Exact boundary-jet recursion

Let h_(j,n)(omega)=partial_t^n r_j(0,omega), real for all j,n. At either reference radius r_j, differentiate the exact physical zero-wall identity

    U_j(t,r_j(t,omega)omega)=0

n times. The ordinary one-variable composition rule isolates

    V_n(r_j,omega)+q_j h_(j,n)(omega)+R_(j,n)(omega)=0. (4.1)

The remainder R_(j,n) is a finite sum of products of lower graph jets h_(j,m), m<n, and radial spatial derivatives of lower field jets V_l, l<n, together with radial derivatives of U0. For example R_(j,1)=0 and

    R_(j,2)=2h_(j,1) partial_r V_1(r_j)
               +h_(j,1)² partial_r² U0(r_j).

There is no angular derivative in this composition because the graph is evaluated at fixed omega. Formula (4.1) at r=b uses the actual D2 boundary identity and the equality of its exterior jets with the common V_l just proved. It is not inferred by putting U_1 inside D2 material at positive t.

Call an angular function FINITE if it belongs to the sum of finitely many spherical harmonic degree spaces. Products of finite functions are finite, since spherical harmonics are restrictions of polynomials and a finite polynomial restriction has a finite harmonic decomposition. Radial differentiation does not enlarge angular support.

## 5. The full shell restriction and the induction

For ANY shell solution w with zero endpoints, each degree-l coefficient R satisfies

    integral_a^b [r²|R'|²+l(l+1)|R|²]dr
       =k² integral_a^b r²|R|²dr
       <=B² integral_a^b |R|²dr.                (5.1)

Since B²<56, every l>=7 with zero endpoints is zero. This retains all actual lower shell resonances, especially the degree-three seven-dimensional block. When nonzero boundary forcing is finite angular, the same conclusion holds for every degree above both its support and this fixed cutoff.

We prove by induction for 1<=n<N that V_n has finite angular support for all r>a, and both real h_(j,n) are finite.

Assume the assertion at all lower orders; for n=1 the assertion is vacuous. Then both R_(j,n) in (4.1) are finite. Multiply by e^(iA) and take imaginary parts. By (2.1), the term e^(iA)q_j h_(j,n) is REAL, so

    Im(e^(iA)V_n)|r=r_j=-Im(e^(iA)R_(j,n))       (5.2)

has finite angular support on both complete walls. For every sufficiently large l, its coefficient has zero endpoints. By (5.1) it vanishes in the full shell. Its radial ODE continues this vanishing to all r>a.

For j=n<N, equation (3.1) shows that every degree l>=1 of V_n is purely outgoing. Fix a real orthonormal basis of spherical harmonics and write a sufficiently high coefficient as c_lm h_l^(1)(kr). The condition just proved reads

    Im(e^(iA)c_lm) j_l(kr)+Re(e^(iA)c_lm) y_l(kr)=0

on the shell. Independence of j_l and y_l forces both real numbers, hence c_lm, to vanish. Therefore V_n is finite angular. Then (4.1), division by the NONZERO CONSTANT q_j, and finiteness of R_(j,n) show that each real h_(j,n) is finite angular. This completes the induction. No a priori angular truncation or imposed symmetric deformation was used; finiteness is a necessary consequence of exact physical matching before the original plane is activated.

## 6. The first nonzero plane order is impossible

At n=N all lower field and graph jets are finite by the induction. Hence R_(j,N) are finite. The same argument (5.2) and (5.1), followed by radial ODE continuation, shows that

    W_N=Im(e^(iA)V_N)

has finitely many angular degrees for ALL r>a. Each remaining radial solution is a combination of j_l,y_l and therefore is O(1/r) for fixed l. Thus W_N=O(1/r), uniformly in angle.

On the other hand, (3.1) and outgoing decay give

    W_N(x)=Im(e^(iA)epsilon^(N)(0) exp(ikx·d))+O(1/r).

The radial I0 term decays as 1/r, regardless of the complex alpha derivative. Since epsilon^(N)(0)!=0, the displayed oscillation attains its fixed positive amplitude on a sequence x=r_n d with r_n tending to infinity. Contradiction.

This proves the theorem for EVERY finite N. It is an induction valid for arbitrary N, not a finite Taylor truncation checked to selected orders.

## 7. Independent coefficient contradiction

Above the finite support of the order-N boundary forcing and the full shell cutoff, take the zonal degree-l component of V_N. Let beta=epsilon^(N)(0). Its plane coefficient is beta(2l+1)i^l in the Legendre convention. Writing its outgoing part t_l h_l, condition Im(e^(iA)V_N,l)=0 gives

    t_l=-i e^(-iA)(2l+1) Im(e^(iA)beta i^l).

One parity of |Im(e^(iA)beta i^l)| is at least |beta|/sqrt(2). For each fixed l the outgoing far-field coefficient is (-i)^(l+1)t_l/k in the normalization s=e^(ikr)a_infinity/r+O(r^-2). Parseval and integral_S2|P_l|²=4pi/(2l+1) then force ||a_infinity||² to dominate a positive constant times sum(2l+1) on an infinite parity subsequence. That diverges, whereas the actual outgoing derivative has a smooth far field. The C087 normalization is F=4pi a_infinity; its squared norm differs by16pi² and gives the same contradiction. This confirms the entire nonresonant angular tail, without a fixed-radius Hankel asymptotic or exchanging an infinite sum and a far-radius limit.

## 8. Hostile checks, source scope and remaining arrow

The exact seed has two distinct admissible obstacles, nonzero actual outgoing scatter, both entire original walls and a full shell eigenspace of dimension at least eight. Its incidence is explicitly auxiliary. Changing alpha(t) alone can preserve same-data radial pairs, for example by moving both concentric radii together with their gap fixed at 2pi/k; the theorem does not reject such paths. No restriction to finite angular graph velocities was imposed. Rather, every lower-order velocity is forced finite by actual matching and outgoingness.

Any real-analytic local path with a nontrivial original-plane coefficient epsilon is excluded, since a nonzero analytic function has some finite first Taylor order. A Puiseux-parametrized path is excluded only WHEN a change of parameter makes the graph families C^N and the plane coefficient activate at a finite nonzero order. Arbitrary Hölder paths, nonsmooth paths, and C∞ flat activations such as exp(-1/t²) are NOT covered. No conclusion about all possible global construction paths is made.

The C1 argument uses the standard first shape derivative but the all-N obstruction and its high-multiplicity calibration are the proposed increment. A scoped pass would still not prove the original theorem. First open original arrow: obtain an incidence-specific static argument for an arbitrary unchanged same-data pair, without a path hypothesis, or supply an exact admissible original-plane counterpair.

Reproducibility: verify (2.2) by exact polynomial algebra; check B²<56; verify the pulled-back fixed-DtN variational family; differentiate BOTH physical zero walls to (4.1); then apply the all-N induction. Exact scripts only check algebra, not PDE existence. Raw search output and the downloaded/read Kirsch primary proof are retained in this task directory. No external result is used to assert a new inverse uniqueness theorem.

Terminal verdict: CHECKPOINT.
