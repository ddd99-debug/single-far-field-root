# Physical comparison on full angular distributions

R002 N2 author chain; RH_MODE=RETHLAS_ONLY. Scope: exact physical operator identities and a failed endpoint argument. This is not N2 exclusion.

## 1. Spaces and the fixed source

Let D be any legal smooth Jordan material, G its connected exterior. For g in D'(S1), define the entire incident solution

    H_g(x)=<g(alpha),exp(ik d(alpha) dot x)>.

The distribution pairing here is complex linear, without conjugation in the test. On compact x sets, each derivative of the exponential is a smooth angular test, so H_g is a smooth Helmholtz solution; its convergent power series proves real analyticity. For g=delta_alpha it is exactly the original coefficient-one plane wave. Distributions are mathematical domain extensions of the comparison operator, not additional measured data.

Let s_D[g] be the unique outgoing Dirichlet solution with boundary -H_g and put U_D[g]=H_g+s_D[g]. The maps g->U_D[g] and g->q_D[g]=partial_nu U_D[g] are continuous into smooth functions on compact exterior sets and on the smooth wall, respectively. This follows by continuity of the incident trace and the exterior boundary solution operator. Define N_Dg=q_D[g] and F_Dg as the far field. F_D is a smooth-kernel map D'->C-infinity. The usual dependence on complex angular directions is analytic because the exterior solution operator is linear continuous on the fixed boundary trace space.

There is no interior nonresonance restriction: exterior uniqueness uses the outgoing Green imaginary-part identity, Rellich, and connected exterior continuation. A combined-field or physical-circle Fredholm construction gives existence at every k>0.

## 2. Injectivity of the physical Neumann map on distributions

If N_Dg=0, U_D[g] has both zero Dirichlet and zero Neumann data on the original wall. Extend it by zero locally across any wall patch. The zero Dirichlet trace gives H1, and zero conormal eliminates the distributional wall source. Interior elliptic regularity and analyticity imply U_D[g]=0 near that patch and hence throughout connected G. Thus H_g=-s_D[g] is outgoing outside a large circle.

For completeness, at a circle centered at zero the all-index Fourier expansion is

    H_g(r,theta)=sum_{m in Z} i^m a_m J_m(kr) exp(im theta),
    a_m=<g,exp(-im alpha)>.

The coefficients a_m grow at most polynomially. Every outgoing exterior solution has each radial mode proportional to H_m^(1)(kr). A J_m radial mode can be proportional to H_m^(1) on an interval only if its coefficient is zero, by the nonzero J_m,Y_m Wronskian. Consequently all a_m=0 and g=0. This establishes injectivity on D', not merely L2. No high mode or zero mode was discarded.

## 3. Exact nested comparison factorization

Assume cl(D_-) is strictly inside D_+, and A=D_+ minus cl(D_-). Define

    C g=trace_(Gamma_+) U_-[g].

Let G_+ map arbitrary Dirichlet boundary data f in H^(1/2)(Gamma_+) to the far field of its unique outgoing exterior solution. On G_+ the difference s_+[g]-s_-[g] is outgoing and has boundary -Cg. Therefore exactly

    F_+-F_- = -G_+ C                     on D'(S1).

G_+ is injective: zero far field gives zero outgoing solution by Rellich and continuation, and hence zero trace. Thus the full distributional comparison kernel is precisely ker C. This identity uses the original two walls, not a modified measurement circle.

If Cg=0, U_-[g]|A belongs to the FULL complex Dirichlet eigenspace E_k(A), retaining all resonant terms. The map g->U_-[g]|A is injective: if the restriction vanishes, continuation in G_- gives U_-[g]=0 and the preceding incoming/outgoing separation gives g=0. Therefore ker_D' C embeds into E_k(A). It is finite dimensional, but this does not regularize its elements and does not exclude delta_alpha.

## 4. Shape derivative in the actual source normalization

Consider any smooth family of original walls Gamma_t with real normal speed h_t and fixed k. On one large physical circle containing the family, impose the same exact outgoing DtN map. Pullback to a fixed bounded exterior collar turns the variational problem into a smooth family of Fredholm operators; exterior uniqueness makes each inverse bounded. Differentiating the inverse gives differentiability of U_t[g]. Equivalently, directly differentiating the wall condition in a smooth parametrization gives the outgoing shape derivative v_t[g]=dot U_t[g]=dot s_t[g] with

    v_t[g]|Gamma_t=-h_t N_tg.

This derivation never solves a resonant interior Dirichlet problem. Smooth angular-distribution inputs produce smooth wall data, so the same argument applies to every g in D'.

Use the complex Hilbert pairing linear in its first slot. The source Green identity, with beta=1/(4pi) in the original two-dimensional normalization, is

    integral_Gamma f conjugate(N_t a)
       = <F_v,a> - i beta <F_v,F_t a>.

Initially take smooth a; the identity follows by testing against H_a+s_t[a] on a large physical circle, retaining both the incoming H_a term and the outgoing-outgoing term. The latter has coefficient i/(4pi), as derived in ROOT_FULL_SOURCE_RADIATION_001.md. Both sides are smooth sesquilinear kernels and therefore extend to a,g in D' by distribution duality. For a=delta_alpha this is the exact fixed-source identity from that file.

Write S_t=I+i beta F_t. Substitution f=-h_t N_tg, F_v=dot F_tg gives

    <S_t* dot F_tg,a> = -integral_Gamma h_t N_tg conjugate(N_ta),
    i S_t* dot S_t = beta N_t* h_t N_t.

The identity includes all off-diagonal angular tests as an operator derivation. It does not claim that those tests were measured or that an equality for delta_alpha extends to other inputs.

For h_t>0, the right-hand quadratic form is strictly positive for every nonzero g in D', because N_t is injective. In fact h_t>=0 with positivity on an open wall patch suffices, using patch Cauchy uniqueness. The expression <Q_tg,g> is well defined because Q_t is smoothing, and equals the explicit finite integral beta integral h_t |N_tg|².

## 5. Why the generator does not finish N2

Strict outward motion gives a strictly signed instantaneous generator. It does not give equality of fields at intermediate t, and it does not turn the fixed atom into an L2 eigenvector. The exact construction in POSITIVE_PATH_STRESS.md retains strict positivity on EVERY distribution, reciprocity, entire kernels, finite winding, a finite-dimensional endpoint kernel, and the original nonzero unit-atom column, yet the atom returns at the endpoint.

The first unsupported implication in this route is therefore:

    physical boundary-generator compatibility along a nested family
      => its endpoint comparison kernel contains no prescribed delta_alpha.

Neither finite phase winding nor positive generators alone supplies it. The exact identities above do not prove that such a return is physically realizable either.

## Dependencies, limitations and reproducibility

Dependencies: the complete authoritative problem; lane I full source/interface reconstruction; the independently recalculated source Green constant from ROOT_FULL_SOURCE_RADIATION_001.md; smooth exterior elliptic solvability, Rellich, local zero-Cauchy continuation and the all-index Wronskian. No retrieved paper is imported into the proof. Native searches are retained but did not return an applicable theorem.

To reproduce, derive C by taking the outer-wall trace of the outgoing difference, check the mode Wronskian for distribution injectivity, differentiate the actual zero wall condition, and insert its trace in the full incoming-plus-outgoing Green identity. Then compare the exact abstract path in the companion file. These are mathematical identities; no numerical result or physical counterexample is claimed.
