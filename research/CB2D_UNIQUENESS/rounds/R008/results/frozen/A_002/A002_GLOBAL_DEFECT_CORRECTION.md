# R008 A002: corrected finite-base support and the retained mixed-to-corner source constraint

RH_MODE = RETHLAS_ONLY. New numbered author correction. A001 originals are preserved.

## 1. Exact withdrawal and first unsupported line

This note supersedes sections 6-7 and the corresponding conclusions of A001_GLOBAL_DEFECT_AND_SOURCE_INFINITY.md. It also supersedes RESULT_001.md item 2 insofar as it asserts that all weighted defect is at coordinate infinity and its Green-height corollary. The unbounded-x moment proof in A001 section 3, the original-disk collar lower bound, and the two-wall source Gram/forcing proof remain intact.

The first unsupported line is A001 global equation (6.1):

    support(lambda) subset Iinf union Ecrit'.             (GAP-001)

The finite critical set in old R005 C controls high-sheet sequences of ACTUAL GOOD CORNER ARRIVALS. A weighted sequence of MIXED arrivals can instead tend to a corner. Local boundedness at each finite mixed base is not uniform as the other coordinate reaches its source wall. Treating such a sequence as a sequence of good corner arrivals silently adds the old negative-orientation hypothesis at its limit. No supplied theorem permits that step.

Consequently A001 global (1.2), (1.3), (6.3), (7.1)-(7.3), its unconditional height restriction, and the matching claim entries in STATE_DELTA_001 are NOT ESTABLISHED. This finding is a missing implication, not a counterexample to those statements. SELF_CHECK_001's no-gap sentence for that support argument is superseded by this explicit finding.

The retained gap has a more precise actual-source description, proved next.

## 2. Unchanged original quantities and valid weighted moments

Keep the original fixed k,d and unit plane, complete sources V,H,V#,H#, SAME normalized S, canonical R, and ORIGINAL disk mu. Let A=R-2log rho, A_b=x+iy, a=A(s0)>0, xi=exp(-A_b), f_t(y)=t y^2/(t^2+y^2), and D=a-int x dmu. As proved in the fully read R003 defect body and reconstructed in A001,

    int f_t dmu ->D>=0,
    D=2g(z0)-int[g(z_b)+g(bar w_b)]dmu.                  (2.1)

The two-region moving-pole estimate in A001 section 3 is independent of the mistaken support assertion. It proves

    int f_t(y) xi^m dmu ->0, m>=1.                       (2.2)

It also proves a useful stronger version. If F is any bounded holomorphic function on the original S with a bounded angular boundary value F_b, then

    int f_t(y) xi^m F_b dmu ->0, m>=1.                   (2.3)

Indeed multiply the bounded holomorphic G_(t,m)(A) by F. Its disk mean is G_(t,m)(a)F(s0)->0. Multiply the SAME L1 error estimate (A001 equation (3.3)) by ||F||_infinity. No new interchange is involved. In particular (2.3) applies to every polynomial in the two bounded reciprocal coordinates f=rho/(z-a0), g_*=rho/(w-bar a0).

These formulas preserve the true layer N through y=2pi N+Arg[(z_b-a0)(w_b-bar a0)]. No absolute moment of N is assumed.

## 3. The valid finite mixed bound, with its nonuniform boundary

The reconstructed R005 B/M006 argument in A001 section 5.1 remains valid: R is locally bounded over every FINITE MIXED base with the other coordinate strictly in its fluid exterior. Its proof uses the complete fixed reference, a first-exit sphere staying away from that other wall, both actual phases, and normalization properness over a true fluid compact.

Therefore for every compact subset K of

    (Gamma_- x G*) union (G x Gamma_-*)

separated from the corner torus and from infinity,

    int_{base in K} f_t(y)dmu ->0.                       (3.1)

There is no uniform version of this proof as dist(other coordinate, source wall) tends to zero. The next sections analyze exactly that omitted limit.

## 4. Proposition: a regular finite corner cluster requires opposite-side tangency

### Statement

Let actual INTERIOR S points have bases P_j tending to a corner b=(gamma(s0),bar gamma(u0)), with |R_j|->infinity. This includes interior points chosen sufficiently close to any sequence of finite-sheet mixed arrivals whose |N| tends to infinity. Then H(b)=H#(b)=0. If H_z(b)H_w(b)!=0, necessarily

    lambda_H=-H_z(b)tau(s0)/[H_w(b)bar tau(u0)] >0 real. (4.1)

Thus the negative good-corner orientation from old C cannot be assigned to these limits. The positive sign is precisely the opposite-side tangency where a genuine fluid strip can shrink away.

### Proof with the complete source

Choose a full finite chart and one local logarithm L0. Retain

    u0=V-H L0/(4pi), v0=V#-H# L0/(4pi),
    H+2i epsilon_j u0=0, H#+2i epsilon_j v0=0,
    epsilon_j=1/n_j, n_j=(R_j-L0(P_j))/(2pi i).

The full one-sided smooth source bounds imply H(b)=H#(b)=0 and |n_j|->infinity. Assume H_z H_w!=0. A fixed C2 real extension and the parameter implicit theorem give full real graphs w=phi_j(z) for the first equation, converging in C1 to the holomorphic H-zero graph phi_0. On their genuine exterior-product parts these graphs are holomorphic. They contain the relevant actual S patches and their actual n_j.

Let z=Z(s,r)=gamma(s)+r nu(s), nu=-i tau, and let a_j(s,r) be signed distance of phi_j(Z(s,r)) to Gamma_-*, positive in G*. At the limiting corner,

    partial_s a_0=Im(lambda_H),
    partial_r a_0=-Re(lambda_H).                         (4.2)

The identities follow by pairing the derivative lambda_H bar tau(u0) with the conjugate outward normal bar nu(u0)=i bar tau(u0).

If Im(lambda_H)!=0, the real map T_j:(s,r)->(r,a_j(s,r)) has a uniformly invertible Jacobian near b for large j. The parameter inverse theorem supplies one fixed small target rectangle about (0,0) for all j, with C1-convergent inverses. The positive quadrant in this rectangle is connected. For large j the actual points map into that quadrant; choose one fixed point (epsilon,epsilon) in it. Its inverse points give graph bases in one compact subset of G x G*. The second phase vanishes on the connected positive-quadrant graph by identity continuation from the actual patch. The graph stays on the same normalization branch, so R=L0+2pi i n_j there. This contradicts properness and bounded R over that common fluid compact.

If lambda_H<0 is real, partial_r a_0>0. The same fixed-chart construction gives genuine domains r>max(0,h_j(s)), with h_j converging in C1 and h_0(s0)=0. A common interior strip lies in these connected epigraphs. Propagate BOTH phases from the actual patch to that strip, with the actual integer, to obtain exactly the same compactness contradiction. This argument uses the sign of the LIMITING H graph; it does not assume any arrival was a good corner.

Lambda_H is nonzero and finite under H_z H_w!=0. The only remaining possibility is positive real lambda_H. This proves (4.1). If either derivative is zero, the limit belongs to the finite critical set Ecrit from the exact old C proof, which is retained separately.

### Explicit surviving thickness formula

In the surviving positive-real case, partial_r a_0=-lambda_H<0, and locally the actual product inequalities have the form

    0<r<h_j(s).                                         (4.3)

At s=s0 the first-equation root variation is

    phi_j(b_z)=b_w+epsilon_j v1+O(epsilon_j^2),
    v1=-2i u0(b)/H_w(b).

Consequently

    h_j(s0)=(epsilon_j/lambda_H)
               Re[v1 overline(bar nu(u0))]+O(epsilon_j^2). (4.4)

All coefficients are the FULL actual source traces, including its reference/plane/regular remainders. The sign and size are not free parameters. Formula (4.4) does not prove that a valid two-phase strip exists. It identifies the concrete possible scale missed by the purported common-strip argument: a positive strip of order 1/|n_j| would have no common interior fluid compact. The second full equation is still required.

## 5. Further actual-source restriction: a shared entire branch and a residual equation

At any regular corner limit in section 4, the entire H# must vanish on the local holomorphic H-zero curve w=phi_0(z), not just at b.

To prove this, use the local holomorphic graphs psi_j about the actual interior points P_j, where the first equation has nonzero w derivative. For each fixed derivative order m, implicit differentiation gives bounded formulas in the derivatives of H+2i epsilon_j u0. The actual one-sided source has all fixed finite derivatives continuously up to the wall, so these graph jets tend to the m-jets of phi_0 at b. On each actual graph the second full equation vanishes identically. Differentiate it m times and pass to the limit. The result is

    d^m/dz^m [H#(z,phi_0(z))] at b_z =0, every m>=0.

The limiting function is analytic because H and H# are entire and H_w(b)!=0. Its entire Taylor germ is zero. This does NOT assert analytic regularity of the original smooth source, convergence of its jets, or analytic continuation of the moving histories; only the fixed limiting entire H graph is used.

Holomorphic division by the simple transverse factor H now gives H#=h_ent H in a neighborhood of b. At b,

    h_ent(b)=H#_w(b)/H_w(b).

For all sufficiently large actual points P_j in that neighborhood, the two equations yield

    v0(P_j)-h_ent(P_j)u0(P_j)=0.

Taking their one-sided limit gives the new explicit full-source condition

    V#(b)-[H#_w(b)/H_w(b)] V(b)=0.                       (5.1)

The L0 terms cancel using H#=h_ent H; this cancellation does not remove any part of V or V#. It is independent of a cut relabeling. At a physical point a conjugation may be used, but b is generally off physical and no such substitution is made here.

Define Bplus_src to consist of corner bases satisfying: H=H#=0, H_z H_w!=0, positive real lambda_H, the shared local entire H-zero branch, and (5.1). It may have curves or more complicated intersections with the smooth source torus. No finiteness or null weighted mass is proved for it.

## 6. Corrected global support theorem

Let Bsrc be the union of the finite Ecrit and the closure of Bplus_src in the compact source torus. Consider the positive f_t mu measures in the reciprocal compactification from A001. Every subsequential weak limit lambda satisfies

    support(lambda) subset Iinf union Bsrc',
    lambda(K)=D,
    int xi^m P(f,g_*)d lambda=0
       for every m>=1 and every polynomial P.             (6.1)

Here Bsrc' is the reciprocal image. These are restrictions on the ORIGINAL source/measure, with all actual layers retained.

Proof of support: ordinary arrival bases lie on at least one source face, a closed condition away from coordinate infinity. Finite mixed points are eliminated from the support by (3.1). If unbounded sheets accumulate at a finite corner outside Bsrc, choose actual interior points on the arriving tails with bases arbitrarily close to those arrivals and the same local n. Section 4 places a regular limit in the positive-real case; section 5 places it in Bplus_src. Critical limits lie in Ecrit. This contradiction supplies a local sheet bound outside Bsrc. It implies vanishing weighted mass there. The total mass and the polynomial identities follow from (2.1), (2.3), and weak convergence of the bounded reciprocal tests.

For the submeasures of actual CORNER arrivals, old C still confines finite high-sheet limit support to Ecrit. For the MIXED submeasures it is essential to keep Bplus_src. A set of limiting corner bases can carry weighted mixed-arrival loss even though its ordinary corner-arrival mass is zero. This is the precise distinction missing in (GAP-001).

No finite interpolation polynomial removes Bsrc in general. If an additional argument were to give a polynomial P with Re[xi P]>0 on all Bsrc' (or another sufficient separation), the m=1 identity would remove its finite weighted part. Such a polynomial or source exclusion has not been supplied. It must not be inferred from the finiteness of Ecrit.

The corrected theorem therefore retains TWO possible carriers of weighted defect: coordinate infinity and these constrained mixed-to-corner source limits. It does not prove D=0, a Green-height lower bound, or zero Delta!=0 mass.

## 7. Exact status and reproducibility

Valid new results: unbounded-x weighted moments including bounded holomorphic multipliers; a full-source positive-real tangency condition for regular finite high-sheet clusters; a shared entire source-zero branch and residual equation (5.1); the corrected support restriction (6.1). Also unchanged: the original-mu collar lower bound and the positive source Gram/forced physical-annulus identity.

The single first open arrow remains: the complete original two-wall source equations exclude the existence of actual regular Delta!=0 collars, equivalently this regular class's original-mu mass, without deleting the constrained corner limits, infinity, other classes, or body forcing.

M, general N2, X2, and the original theorem remain unproved. R005 C retains its original exact scope; MAIN005 jets remain author-level. This correction is itself author-level and has no independent review.

Reproduce (4.2) with the material-to-fluid normals, check the common positive quadrant only in the transverse case, retain the shrinking strip (4.3) in the positive-tangent case, differentiate only at genuine interior graph points in section 5, and keep the mixed/corner decomposition in the weak support argument. No numerical or physical counterexample claim is used.
