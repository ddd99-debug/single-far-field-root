# Actual seed rank structure and conditional local compatibility

AUTHOR_RESEARCH, C110/T015, role C. This record follows the user's explicit request to preserve the previous scope and delay the author's return. The earlier report's proposed return was not an actual context closure. No new context, numerical test, interval sweep, source control, or memory call is made. Requested model: gpt-6-astra / ultra; backend UNKNOWN. NATIVE_MEMORY_UNAVAILABLE remains in force.

## Statement and hypotheses

At the ACTUAL C105 spherical seed, retain the complete real operator A(u), its complete shifted high inverse B(u)^-1, both low rows, v=1/10, zeta=u+iv, gamma=-a^-2, alpha=-(ab)^-1 and beta=-1/(b^2 E_3). Here E_l=H_l(b)/H_l(a), and M is multiplication by P_3 with its full four-diagonal product coefficients. The parameter interval is [.08,.09]. All pairings below use the exact seed and original unit plane p=exp(ix_3), not free right-hand sides.

The result of the structural reduction is an exact criterion, not a proof of nonvanishing: C_seed(u) is the zero matrix precisely when two specified COMPLEX plane-load pairings Z_1(u),Z_2(u) both vanish. The physical real-linear/Green structure read here establishes that their underlying two functionals are independent, but has not established that this particular plane-load vector avoids their joint kernel for every u. No rank-one assertion is promoted.

## Dependencies and exact source scope

Read the complete embedded C095 infinite_inverse.tex in inputs/c108/C105/PROOF.md, lines1583-2049, including seed, all high rows/backward feedback, low compatibility, weighted Hilbert completion, actual regular-mismatch construction, and its finite-span argument. Also read FULL C105 CORE_NORMALIZATION_AND_RANK.md and ROOT_ANALYTIC_BRANCH_SCOPE_TEST_004.md. The complete main C105 proof and actual analytic d were read previously. The old seed inverse and analytic section are reused at their stated local scope; certificate scripts are not newly run. No historical verdict is a premise.

Current lead SEED_PENCIL_SIGN_TEST_003.md was read during this test. Its actual indefinite quadratic coefficient reinforces the absence of a naive positivity argument, but no conclusion below assumes a determinant sign from that coefficient. Author B is separately examining signed whole-inverse derivatives; this record does not repeat that test.

## 1. Whole-operator annihilators, with fixed normalization

Write T r=(r_(n+3)/D_n)_(n>=0), Lh=((Ah)_1,(Ah)_2), and Pi r=(r_1,r_2). Define

    lambda(r) = Pi r - L B^-1 T r,
    lambda_j(r) = its j-th component, j=1,2.

These are the actual two cokernel coordinates after high elimination. For every admissible full h, lambda(Ah)=0. Moreover lambda_j(P_k)=delta_jk for k=1,2, and lambda_j(P_0)=0. No finite block substitutes for B^-1. The actual convention is C(g)=-lambda(r(u,g)).

Put S=alpha I+u beta M, and let f=x+iy be the actual complete plane mismatch. Then

    r(u,f)=gamma^-1(S y-v beta M x),
    r(u,-i f)=gamma^-1(-S x-v beta M y).

Complexify lambda only as a functional, keeping all shape corrections real in the two original columns, and define

    Z_j(u)=lambda_j((alpha I+beta conjugate(zeta) M) f).

Direct expansion gives the exact row identity

    (C_(j,0),C_(j,1))=gamma^-1(-Im Z_j, Re Z_j).

In particular

    det C = gamma^-2 Im(conjugate(Z_1) Z_2),
    C=0 iff Z_1=Z_2=0.

Thus any determinant zero at which |Z_1|+|Z_2|>0 has rank one. The missing nonzero inequality concerns these actual two plane pairings, with all tail and backward feedback retained.

## 2. Physical radial relation in the pairings

The actual spherical mismatch and transfer coefficient satisfy

    f_l=(2l+1)i^l [j_l(b)-E_l j_l(a)],
    e_i,l=Im E_l=-phi_l(b)/|H_l(a)|^2,
    j_l(b)-E_l j_l(a)=i phi_l(b)/H_l(a),
    f_l=-i(2l+1)i^l conjugate(H_l(a)) e_i,l.

These follow by division of the actual Hankel ratios; in particular f_0=f_3=0. The physical source is therefore not arbitrary. If psi_j,l=lambda_j(P_l)/(2/(2l+1)), the weighted self-adjointness of multiplication by P_3 gives

    Z_j = -2i sum_(l>=0) i^l conjugate(H_l(a)) e_i,l
                      [(alpha I+beta conjugate(zeta) M) psi_j]_l.

One may equivalently keep the bounded-functional formula in section1, which avoids any formal-dual convergence issue. For the displayed series, boundedness of lambda on the weighted analytic output space gives at most exponential times polynomial growth of its coefficients; f_l decays faster than any fixed exponential by the complete radial-tail bounds. Multiplication by M has only four shifts, so this particular series is absolutely convergent. The resonant zero terms 0 and3 are retained as zero, not discarded as missing physical equations.

This identifies the exact unresolved physical cancellation: the two full adjoint response functionals, evaluated on B-sharp times this radiation-constrained plane mismatch, may or may not vanish simultaneously. Nonconstant normal phase and a whole high inverse do not themselves evaluate this pair.

## 3. What the physical Green/real structure does establish

The seed contains two real shell eigenfunctions phi_0 and phi_3 P_3. For a real first wall motion h_A,h_B and its genuine first field W, the bilinear shell Green identities against these two eigenfunctions give a real symmetric two-by-two shape matrix G with

    G_ab = integral_(r=b) (partial_r phi_a)(partial_r phi_b) h_B dS
         - integral_(r=a) (partial_r phi_a)(partial_r phi_b) h_A dS,

where phi_3 here includes P_3 and phi_0 includes P_0. The correct inner orientation is accounted for by the minus sign. Since W=-e^(i chi)(partial_r phi_0+zeta partial_r(phi_3 P_3))h on both walls, Green gives G(1,zeta)^T=0. Because G is real and v is nonzero, both columns vanish: G=0. These are the actual three symmetric shell moment constraints, with area and both walls present.

This conclusion is homogeneous in the wall corrections and does not evaluate their response to the plane f. It supplies no sign for Z_j. In particular the shell Helmholtz energy is not a positive pairing for arbitrary fields at this resonant seed; replacing it by a positive norm would lose the actual radial factors.

There is also a complete finite-regular-source separation argument. If a real combination lambda_c of the two functionals annihilated the compatibility loads from EVERY finite regular mismatch F with F_0=F_3=0, testing F=P_l and F=iP_l would force both M psi_c and S psi_c to be supported in {0,3}. Since alpha is nonzero, psi_c itself is supported there; since M_(6,3)>0, its degree-three coefficient must vanish. The normalization lambda_c(P_1)=c_1, lambda_c(P_2)=c_2 then forces c=0. This is the old actual-source proof that the two cokernel coordinates are independent.

The crucial quantifier is EVERY finite regular mismatch. Simultaneous Z_1=Z_2=0 for the single actual plane gives only the two complex sums in section2. It does not permit testing each P_l and iP_l separately. Thus applying that old independence argument to rule out C(u)=0 would be an invalid change of quantifier. No abstract matrix example is used to establish this gap.

## 4. Conditional use of the actual analytic d

Keep the actual selected C105 analytic section, c_sec=t d(t,u,chi), d(0,u,chi)=C(u)e_chi, and no legal Q control. Suppose at a specific u_* in the interior that det C(u_*)=0, C(u_*) has rank one, and e_chi* spans its real kernel. Then

    d_chi(0,u_*,chi_*)=C(u_*) J e_chi* != 0.

Choose a unit row ell along this nonzero vector and a perpendicular unit row n, with the two-row matrix of positive determinant. The scalar equation ell d=0 solves chi=varphi(t,u) analytically near this actual point by the ordinary one-equation implicit function theorem. Set g(t,u)=n d(t,u,varphi(t,u)). At t=0, with the continuous choice of kernel sign,

    g(0,u)= +/- det C(u) / |ell C(u)|.

Therefore if this particular determinant root is sign-changing with finite odd multiplicity k, actual positive-t compatibility exists for all sufficiently small t>0 near u_*. Indeed g(t,u)-g(0,u)=O(t) uniformly; taking u=u_* +/- K t^(1/k), with a sufficiently large fixed K, gives opposite signs. Each resulting zero obeys |u-u_*|=O(t^(1/k)); its phase obeys the same bound. The already-read C105 analytic-arc result can select an arc in this actual zero set. This is entirely INSIDE the old analytic section, not a new range.

Rank one alone is insufficient to infer this positive-t persistence at an even-order determinant root. Nor does rank one alone prove a genuinely non-Lipschitz rate. If k>1 is odd and the actual projected load

    b_* = partial_t g(0,u_*) = n d_t(0,u_*,chi_*)

is nonzero, then the actual balance is a_*(u-u_*)^k+b_* t+o(|u-u_*|^k+t)=0, so |u-u_*| is asymptotic to a nonzero constant times t^(1/k), which is not Lipschitz in t. The equality for b_* uses n d_chi=0 at the base point. Evaluating this projected d_t is an additional physical second-order load calculation. Its value is not supplied by C alone or by endpoint determinant signs.

## Scope limitations and first unproved line

No proof of C(u) != 0 for every u, or at every determinant zero, has been obtained from these actual Green/real-linear identities. This is a missing source-specific nonvanishing estimate, not a counterexample to it. The first unproved line for a rank-one conclusion is

    |lambda_1((alpha+beta conjugate(zeta)M)f)|
      +|lambda_2((alpha+beta conjugate(zeta)M)f)| > 0

at the determinant zero of interest. Endpoint signs exclude an identically zero determinant, and ensure a sign-changing zero exists, but do not establish this inequality there. Even if it closes, only conditional old-section compatibility follows; a genuinely ramified rate additionally requires the projected actual d_t pairing above (and odd multiplicity greater than one).

## Reproduction

Use the full actual A, f, D_n and B from the cited infinite_inverse source; form lambda as in section1 and expand real and imaginary parts. Derive the radial identities by multiplying H_l(a) and its conjugate. Apply the shell bilinear Green formula to each of phi_0 and phi_3 P_3 with the actual differentiated Dirichlet traces. No numerical solve, truncation, scan, floating approximation or new interval calculation is required. All formulas are author derivations, not independently verified results.

Terminal verdict: CHECKPOINT. Review/service: NOT_SUBMITTED for this incomplete structural test. Original CB/SC remain unresolved.
