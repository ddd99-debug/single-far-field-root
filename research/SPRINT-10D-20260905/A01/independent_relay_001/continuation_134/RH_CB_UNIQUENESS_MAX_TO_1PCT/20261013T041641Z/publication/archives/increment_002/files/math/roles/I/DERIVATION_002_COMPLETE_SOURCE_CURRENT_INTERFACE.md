# I-002: Complete source/current interface for J-U001

Author reconstruction. FRESH_NOT_SUBMITTED; NOT_FORMALIZED. The four foreign verdicts are not premises. This note uses their displayed proofs, with the precise provenance and limitations in FOREIGN_EVIDENCE_LEDGER_001.md. All original N/X/CB/SC targets remain OPEN.

## Hypotheses and notation

Use the entire fixed J-U001 contract and the definitions in FIRST_DERIVATION_001.md. All q_j are actual complete-wall densities; nu_j points into own fluid. Let t=d.x, y=x-td, D=partial_t-ik, v_j=DU_j, and z_j=p^(-1)U_j=a_j+ib_j. Set O_j=G_j\closure(E), H=(G_1 intersect G_2)\closure(E), M_1=D_2 intersect G_1 and M_2=D_1 intersect G_2. The field u_j=U_j|O_j is always its own physical field; no cross-material evaluation occurs.

The name D in this note's differential operator is not a material D_j. The derivative v_j is the negative of B29's v_D; its far field is -ik(1-d.omega)F. Radiation energies are unchanged by this sign. The origin in p, the far field and all spheres is fixed.

## 1. Filled entrance without regular intersections

Every O_j is bounded since E contains the outside of a large ball. At a point off Gamma_1 union Gamma_2, material membership and common-fluid component membership are locally constant; hence boundary(O_j) lies in that union. At its own wall U_j=0. A boundary point of O_j inside G_j is on boundary(E) and the other wall. Continuity of U_j and of the other field from E, where they agree, gives U_j=0 at that point too.

Smoothness up to its smooth own wall and the zero trace make the mathematical extension of U_j through that wall locally Lipschitz. On an enclosing ball it follows that |u_j(x)|<=C dist(x,boundary O_j). Multiply by a Lipschitz distance cutoff, zero for distance<=epsilon and one for distance>=2epsilon. The error involving the cutoff derivative is bounded uniformly on a strip whose volume tends to zero. The remaining H^1 errors tend to zero by integrability. Interior mollification proves u_j in H_0^1(O_j), with the weak equation

    integral_Oj grad u_j.grad conj(phi)=k^2 integral_Oj u_j conj(phi).

This proves the entrance used below. No smoothness of O_j, finite number of cells, simple eigenvalue or extension of a physical field into its own material is needed. A nonempty O_j has nonzero u_j: otherwise interior continuation in connected G_j would kill the actual coefficient-one incident field. This is the full B33 proof Section 0 entrance reconstructed at general geometry, rather than importing the collar of A32.

## 2. Compact current and weighted longitudinal identity

For u=u_j, use the weak test chi u with real smooth chi. The imaginary part shows that the zero-extended current j_u=Im(conj(u)grad u) is divergence free. It is compactly supported L^1. Testing with a function of t and a transverse cutoff equal to one on the support shows that

    integral_(d-perp) j_u(td+y).d dy=0 for almost every t.       (2.1)

Indeed that compactly supported L^1 function has distributional derivative zero, so is zero. This is a complete-plane statement; it neither gives pointwise zero current nor zero phase transport of q_j on a wall.

For any real smooth h(t), the real part of the weak test h u and one integration by parts give

    integral h(|grad u|^2-k^2|u|^2)=(1/2)integral h''|u|^2.

Use |Du|^2=|u_t|^2+k^2|u|^2-2k j_u.d and (2.1). Then

    integral_Oj h(|Du|^2-|grad_perp u|^2)
          =2 integral_Oj h|u_t|^2-(1/2)integral_Oj h''|u|^2.  (2.2)

Set P(U)=T(U)d-2k Im(conj(U)grad U). Direct differentiation gives div P=0, while the gauge expansion cancels every incident term:

    P(U)=2Re(grad z conj(z_t))-|grad z|^2 d.

At the own wall P(U).nu=(d.nu)|q|^2. Thus for any real C^3 f and every enclosing R,

    integral_(E intersect B_R) f'(t)(|v|^2-|grad_perp U|^2)
                  +A_j[f]+W_j[f]=integral_SR f(t)P(U).omega,
    A_j[f]=2 integral_Oj f'|u_t|^2-(1/2)integral_Oj f'''|u|^2,
    W_j[f]=integral_Gammaj f(t)(d.nu_j)|q_j|^2.          (2.3)

All equalities are finite-radius identities. Subtracting them gives exactly

    W_1[f]-W_2[f]=-(A_1[f]-A_2[f]).                   (2.4)

The common E contribution, any local collar contained in E, and the entire outer flux all cancel. The complete signed filled difference survives. In particular, with f_lambda=e^(lambda t)/lambda for real lambda!=0,

    A_j[f_lambda]=2||partial_t(e^(lambda t/2)u_j)||_2^2.

This is nonnegative, and is strictly positive when O_j is nonempty: equality would make the compact zero extension e^(lambda t/2)u_j constant on almost every d-line, hence zero. The common exponential outer compensation is not dropped from either individual identity. The nonnegative squares become a difference of squares in (2.4).

## 3. A distributional wall-height interface

This is an explicit consequence of the complete weighted identity, valid without regular height level sets. Define the finite signed pushforward measure

    omega_j(B)=integral_{Gamma_j intersect {d.x in B}}(d.nu_j)|q_j|^2 dS

and the compactly supported L^1 slice densities

    m_j(t)=integral_(d-perp) |u_j(td+y)|^2 dy,
    e_j(t)=integral_(d-perp) |partial_t u_j(td+y)|^2 dy,

where each u_j has been zero extended from O_j. Then (2.4), tested against every f in C_c^infinity(R), is exactly

    omega_1-omega_2=2 partial_t(e_1-e_2)
                                  -(1/2)partial_t^3(m_1-m_2). (3.1)

The sign follows from <e',f>=-integral e f' and <m''',f>=-integral m f'''. This relation retains all wall points, including horizontal patches and height critical points; no coarea division by a vanishing tangential gradient is needed.

For strict nesting closure(D_1) subset D_2, O_2 is empty and O_1 is the full shell. Consequently (2.4) implies W_1[f_lambda]<W_2[f_lambda] for every real lambda!=0, and W_1[t]-W_2[t]=-2||u_t||^2<0. The latter strictness again follows from compact support on d-lines. These are necessary original-source wall orderings, not a contradiction to nesting: wall densities and signed pressure measures are different actual responses. General X has two signed slice contributions. An unsupported monotonic comparison of those responses would be the first new gap.

## 4. Transverse current, including the forward term

Define Q_perp(w)=T(w)y+2Re(conj(w)grad w). Since Dy=Id-d tensor d and div y=2, direct contraction yields

    div Q_perp(w)=2|grad_perp w|^2

for a Helmholtz field w. At a zero wall Q_perp(U_j).nu_j=(y.nu_j)|q_j|^2. Since grad_perp p=0, Q_perp(p)=0 and the cross current Q_perp(p+s)-Q_perp(s) has zero divergence.

On each own wall s_j=-p and grad s_j=q_j nu_j-ikdp. Substitution gives

    Q_perp(p+s_j).nu_j-Q_perp(s_j).nu_j
                                      =2Re(conj(p)q_j).

The complete source formula F(theta)=-integral_Gammaj exp(-ik theta.x)q_j gives, at theta=d,

    integral_SR[Q_perp(p+s)-Q_perp(s)].omega=-2Re F(d).

Therefore, writing Y_j=integral_Oj |grad_perp u_j|^2 and W_perp,j=integral_Gammaj(y.nu_j)|q_j|^2,

    2Y_E(R)+2Y_j+W_perp,j=B_perp^s(R)-2Re F(d),
    W_perp,1-W_perp,2=-2(Y_1-Y_2).                    (4.1)

This reproduces foreign06 part 3 from its complete round34 proof. In explicit own-fluid pieces,

    Y_1-Y_2=integral_M1 |grad_perp U_1|^2
             -integral_M2 |grad_perp U_2|^2
             +integral_H (|grad_perp U_1|^2-|grad_perp U_2|^2). (4.2)

The hidden term has not been identified across j.

To audit the tail, the fixed compact-source formula gives the differentiated full expansion

    s(r omega)=e^(ikr)(A/r+B/r^2+O(r^-3)),
    A=F/(4pi), B=Delta_S2 A/(2ik).

Let mu=d.omega, g=1-mu^2, D_S=(d-mu omega).grad_S2. The exact sphere integrand is

    Q_perp(s).omega=Rg(|s_r|^2+k^2|s|^2)
       -2mu Re(D_S s conj(s_r))-(g/R)|grad_S2 s|^2
       +2Re(conj(s)s_r).

The order R coefficient after integration is 2k^2 integral g|A|^2=2Fgap. The entire constant is

    integral[4k^2 g Re(conj(A)B)-2k mu Im(conj(A)D_S A)]
                         =2k integral mu Im(conj(A)D_S A)=C_F.

Here integration by parts uses grad_S2 g=-2mu(d-mu omega). Uniform differentiated source remainders leave O(R^-1). Hence B_perp^s=2Fgap R+C_F+O(R^-1). This derivation includes all angular modes and produces no logarithmic ambiguity. In (4.1) the positive common growth, constant C_F and forward source term cancel together; only the exact finite offsets remain.

## 5. The transformed relative source: both surviving terms

Use V from I-001 and let mu_src=q_1 delta_Gamma1-q_2 delta_Gamma2. Define the antilinear mathematical transform Jz=p^2 conj(z), also for compact distributions. Direct product differentiation gives

    L(JV)=J mu_src+4ik J(DV),  L=Delta+k^2.             (5.1)

DV is the compact L^2 field 1_G1 v_1-1_G2 v_2. First derivatives produce no wall delta because each original zero extension is continuous with zero own trace. Equation (5.1) has BOTH the transformed surface source and a volume defect. Inside H, DV=v_1-v_2; there is no reason to erase it.

With Fourier transform hat z(xi)=integral exp(-i xi.x)z(x)dx, let eta=k omega and xi=2kd-eta. Then

    hat(Jmu_src)(eta)=(k^2-|xi|^2)conj(hat V(xi)),
    4ik hat(JDV)(eta)=4k(d.xi-k)conj(hat V(xi)).

Their sum is (k^2-|eta|^2)conj(hat V(xi)), as it must be. On |eta|=k the terms are respectively -4k^2(1-d.omega)conj(hat V(xi)) and its opposite. Radiation vanishes exactly. A nonzero off-shell value of hat V is not new incident data; transforming the wall sources alone would create a false obstruction.

For the actual own-exterior correction e_j=JU_j-U_j, f_j=Le_j=4ik Jv_j, the full finite-radius Green identity is

    4ik integral_(Gj intersect B_R) p^2 conj(v_j)^2
       =B_R(v,e)-C_j^p-Fwd,
    C_j^p=integral_Gammaj(d.nu_j)p^2 conj(q_j)^2.

Here B_R(v,e) uses the complete common outer traces. Subtraction at finite R, before any improper limit, gives

    C_1^p-C_2^p=-4ik [integral_O1 p^2 conj(v_1)^2
                                   -integral_O2 p^2 conj(v_2)^2]. (5.2)

In particular the surviving source-sensitive quantities are complex squares, not absolute squares. The complete hidden contribution is integral_H p^2(conj(v_1)^2-conj(v_2)^2). Cauchy--Schwarz bounds the modulus by 4k[X_1+X_2+k^2(N_1+N_2)], with N_j=||u_j||^2, X_j=||u_{j,t}||^2, but it supplies no sign for the wall phase current. This is B33 part 6 with the cancellation exhibited on the unchanged original object.

## 6. Exact first unsupported inference and scope

All above formulas are necessary identities for J-U001. The first open arrow is an independent, actual-source estimate on the surviving signed wall/filled terms that contradicts a distinct CB pair. Nonnegative single-domain squares, strict Fgap>0, or the full resonant inverse do not establish it.

In any scalar linear combination c_1 of the first own identity plus c_2 of the second using the SAME multiplier, the common-E term and the outer source term both have coefficient c_1+c_2. Canceling the tail by c_1+c_2=0 also cancels a common collar signal. Different multipliers change the E integrand and must pay that difference; the statement here is not an impossibility theorem for those other methods.

No cosine collar, spectral simplicity, symmetry, smallness, resonance removal or CB-to-finite-cell reduction was used. CB connectedness itself has not supplied a sign in this reconstruction. Formula (3.1) and the simultaneous (4.1)/(5.2) give precise current interfaces for further work; none closes uniqueness.

Reproducibility: use the weak tests chi u and h(t)u; differentiate T, P and Q_perp; expand the actual compact single-layer source through order r^-2; retain both summands of (5.1). All integration domains and normals are given above. Foreign source coverage and missing primary/predecessor evidence are separate in the ledger.

Verdict: CHECKPOINT.
