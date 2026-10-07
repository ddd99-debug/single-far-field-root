# Complete new proof: exact-mass correction of the complete second-wall trace

All notation and geometric hypotheses are those in S. L=Δ+k². Norms without subscripts on boundary pairs mean X=L²(Ω)⊕L²(∂B). Complex solutions are regarded as real vectors for controls. No actual incidence is varied. The outgoing/Green and complete scaled-sphere foundations are reproduced as exact, bounded excerpts in the dependency appendix; no historical verdict is a premise. The principal new steps are sections2–6, not the antecedent exterior theory.

## 0. Physical scope and the retained old matching interface

For the fixed background D=A∪C, the actual total field u=p+s is smooth to every wall, zero on them, and s is outgoing. The analogous actual B∪C field is U_B. Since Ω is an open subset of connected G_D, M=0 would imply u=0 there and then throughout G_D by unique continuation; this contradicts p+O(1/r) at infinity. Thus M>0. The complete shell eigenspace E is finite dimensional by compact Dirichlet resolvent and smooth by elliptic regularity. Its normal-trace map to ∂B is injective by zero Cauchy continuation from an outer boundary patch and connectedness of Ω. No simplicity is assumed.

For reference, the exact old interface is F=0 iff J=0 iff equality of complete far fields. If F=0, the already defined u in Ω belongs to E; outside B∪C it solves the same Dirichlet problem as U_B, so equals U_B there. Normal matching gives G∈N(E), hence J=0 and equal data. Conversely if G∈N(E), choose φ∈E with ∂ν_Bφ=G and glue φ inside Ω to the actual U_B outside B∪C. Both B values are zero and both derivatives in the SAME solid-outward ν_B agree. Distributional testing produces no B source; elliptic regularity and exterior uniqueness identify the glued field with u. It is zero on every A/C wall and has the same unit plane plus outgoing scattered part. Thus F=0. Equality of complete data conversely gives equality only on the connected exterior of B∪C, which suffices to infer zero B trace of u. No continuation through a solid was used.

The previously author-only TRACE_BRIDGE can also be checked directly. Write P=I-Q, let φ_P∈E have ∂ν_Bφ_P=PG, and glue φ_P to U_B as above without assuming normal matching. The resulting w0 has continuous zero B value and derivative jump z=QG, hence Lw0=zδ_B on the actual exterior of A∪C. The full background single layer e=∫_B G_A(.,y)z(y)dS_y has Le=-zδ_B and zero A/C values, and is outgoing. Therefore w0+e=u, by exterior uniqueness, and T=trace_B e. This is genuine source cancellation of two displayed opposite B distributions. It does not remove the A/C normal sources or give a uniform moving-C bound. The new construction below works directly on T and does not assume such a bound.

## 1. Fixed-background potentials and the actual several-ball family

Use Φ(x,y)=e^(ik|x-y|)/(4π|x-y|), LΦ=-δ_y, and G_A=Φ+H_A, the symmetric outgoing Dirichlet Green kernel with zero value on ALL A/C walls. The fixed exterior inverse and boundary regularity in the appended foundation give these kernels and their full far expansions. On compact output sets reaching the smooth fixed A wall, x↦G_A(x,c) is smooth and homogeneous for c outside cl B. No kernel is replaced by free space.

For finitely many separated centers c_i outside B∪C, use the exact scaled system, separately for X=A and X=B,

 S^X_(ε_i,c_i) μ_i(ξ)+Σ_(j≠i) ε_j∫_(S²)G_X(c_i+ε_iξ,c_j+ε_jη)μ_j(η)dSη
       =-U_X(c_i+ε_iξ),

 S^X_(ε,c) μ(ξ)=∫_(S²)[e^(ikε|ξ-η|)/(4π|ξ-η|)+εH_X(c+εξ,c+εη)]μ(η)dSη.

At ε=0 its diagonal is the all-degree Laplace sphere single layer S0:H^(-1/2)→H^(1/2), with eigenvalues1/(2l+1) and S0 1=1. Its exact inverse persists by a Neumann series for a sufficiently small real parameter vector. Smoothness of the diagonal expansion and all separated cross kernels gives C∞ dependence in all fixed output Sobolev orders. Negative radii here are ONLY a formal algebraic parameter extension; actual obstacles are used only when all radii are positive.

The actual fields at positive radii are exactly

 U_X,ε(x)=U_X(x)+Σ_j ε_j∫_(S²)G_X(x,c_j+ε_jη)μ_j(η;ε)dSη.                 (1.1)

The boundary system enforces the WHOLE new spheres, G_X retains every old wall, and outgoing uniqueness identifies (1.1) with the full physical solution. Thus, in H¹(Ω), in whole B trace norms and in every finite smooth far-field norm,

 ∂_(ε_j)u_ε|0=b_cj=-4πu(c_j)G_A(.,c_j).                              (1.2)

In particular all first and second derivatives restricted to Ω are smooth homogeneous solutions zero on A; the actual second response is not left out. The corresponding B/C solution in (1.1) is recomputed with its OWN full kernel. Its G and J need not decrease in the following construction.

Removing finitely many closed small balls contained with collars in a connected fluid region preserves connectedness: polygonal joining paths that enter a ball can be rerouted through the connected spherical collar. Apply separately to the exteriors of C,A∪C,B∪C. Disjoint spheres plus all old compact smooth components give a bounded one-sided smooth obstacle at every finite positive parameter. No topological limit is asserted.

## 2. Positive cone density in the COMPLETE trace-and-volume norm

Let H be exactly the real closed subspace specified in S. Each b_c belongs to H. Fix any R0 large enough to enclose the old solids. We prove that a continuous real functional ℓ on H nonnegative on all b_c, |c|>R0, annihilates H. Extend it to X by real Hahn–Banach and use real Riesz representation to write

 ℓ(h)=Re[∫_Ω f(x)h(x)dx+∫_B g(y)h(y)dS_y], f∈L²(Ω), g∈L²(B).        (2.1)

Conjugates are absorbed into f,g in this bilinear expression. Form the ACTUAL full-background potential

 W(c)=∫_Ω G_A(x,c)f(x)dx+∫_B G_A(y,c)g(y)dS_y.                       (2.2)

It is outgoing, zero on A/C, with LW=-f1_Ω-gδ_B. L² volume and surface data define a compactly supported H^(-1) load in the truncated variational problem; the same invertible fixed outgoing form gives W∈H¹_loc, with the usual continuous single-layer trace and conormal jump. On the exterior of B∪C it is smooth and homogeneous. By symmetry,

 ℓ(b_c)=-4π Re[u(c)W(c)].                                            (2.3)

For c=Rω, ω≠-d, write β=k(1+d·ω)>0. The genuine complete far expansion gives

 u(Rω)W(Rω)=e^(iβR)W∞(ω)/R+O_ω(R^(-2)).                             (2.4)

If W∞(ω)≠0, the real part of the leading coefficient takes both signs, bounded away from zero, along arbitrarily large radii. The remainder cannot prevent a negative value of ℓ(b_c). Hence W∞(ω)=0 for every ω≠-d; continuity gives the last direction too. Rellich and connectedness give W=0 on G_(B∪C), and only on that actual domain at this stage.

Consequently the continuous trace of W is zero on B, as well as on A. In Ω it solves LW=-f. Dirichlet regularity there gives W∈H²(Ω), so its interior normal derivative is defined. Distributionally across B, exterior derivative minus interior derivative equals -g. Since the exterior derivative is zero,

 W|B=0,  ∂ν_B W|inside=g.                                           (2.5)

For every smooth local solution h with h|A=0, Green's identity in Ω now gives

 ∫_Ω f h=-∫_Ω h LW=-∫_B h∂ν_BW=-∫_B gh.                            (2.6)

At A both h and W are zero; their normal derivatives were NOT assumed zero. The identities are also valid by weak testing/approximation for the initial L² densities. Thus ℓ=0 on the dense defining subspace and hence on H.

If the closed convex cone generated by the b_c were a proper subset of H, real separation of a point from that cone would provide a nonzero functional nonnegative on the cone and negative on some point of H. This contradicts the conclusion just proved. Therefore the positive cone is dense in H. This is not a nonlinear Runge theorem for obstacles. It gives finite packets to a prescribed finite error, with no bound on their number, radii coefficients, locations or inverse cost. The same proof permits excluding any previously selected finite set of centers, since the sign sequences in (2.4) can avoid it.

## 3. Exact linear mass balancing by a strictly positive finite packet

The real functional m(h)=2Re∫_Ω bar u h is nonzero on H, since m(u)=2M>0. Cone density implies that there are generators b_+,b_- with μ_+=m(b_+)>0 and μ_-=m(b_-)<0. Fix distinct such remote centers. This conclusion uses actual field derivatives, not a freely chosen complex boundary load.

Given h∈H with m(h)=0 and tolerance η>0, first approximate h by a finite positive packet v0 in H, avoiding those two centers. Put r=m(v0). Add

 α_+ b_+ + α_- b_-,
 α_+=(δ+max(-r,0))/μ_+,
 α_-=(δ+max(r,0))/(-μ_-),                                           (3.1)

where δ>0 is small. The added mass derivative is -r and both coefficients are strictly positive. Its X norm is bounded by a fixed multiple of δ+|r|. Taking the first approximation and δ sufficiently small gives a finite packet v=Σa_jb_cj, a_j>0, with m(v)=0 EXACTLY and ||v-h||_X<η. Repeated centers can be combined; all centers are distinct and remote. In particular the packet contains an index l with m(b_cl)≠0 and a_l>0. Any strict finite set of continuous inequalities on h persists for this v.

## 4. Which first-order obstruction is actually present?

F=||T||²/2 and M=||u||² have first differentials f(h)=Re∫_B bar T h and m(h). If f is not proportional to m, its restriction to ker m is nonzero. Choose the sign of h∈ker m to give f(h)<0. Section3 supplies a finite positive mass-balanced v with f(v)<0.

If f=λm on H, evaluate at h=u to obtain 2F=λ2M, hence λ=q=F/M>0. In this case, testing h=e and h=ie for each e∈E yields ∫_Ω bar u e=0, so P_Eu=0. The complete constrained quadratic form

 Q_c(h)=||h|B||²-2q||h||²_Ω                                       (4.1)

is strictly negative on every nonzero e∈E. It is continuous on X. Section3 supplies a finite positive v with m(v)=0 and Q_c(v)<0; it may be chosen arbitrarily close to any prescribed nonzero e∈E. Because f=qm on ALL H, f(v)=0 EXACTLY despite approximation of e.

This algebraic case has an exact physical adjoint interpretation. Define V=G_A[bar T δ_B], Z=G_A[bar u1_Ω]. The potential W=V-2qZ represents f-qm by (2.1)–(2.3). If f=qm, the same far-phase test shows W∞=0 and hence W=0 on G_(B∪C). Conversely if W vanishes there, the source-retaining Green argument (2.5)–(2.6) gives f=qm on H. The relation does NOT remove its interior sources: LW=2q bar u1_Ω-bar Tδ_B, and its A/C normal sources remain on zero extension. It is a nonradiating source relation, not homogeneous continuation through Ω. This is why the old first-order quotient contradiction fails but the present second-order argument can proceed when E≠0.

## 5. Exact nonlinear mass constraint and the FULL second variation

Fix a packet from section4. For real t,b use ε=t(a+b e_l) in the full system(1.1). Define

 H(t,b)=[M(t(a+b e_l))-M]/t
       =∫_0^1 DM(st(a+b e_l))[a+b e_l]ds.                            (5.1)

The integral defines its C∞ extension through t=0. H(0,0)=m(v)=0 and ∂_bH(0,0)=m(b_cl)=μ_l≠0. The ordinary REAL IFT gives b(t)=O(t), b(0)=0 and H(t,b(t))=0. Thus every ε_j=a_jt+O(t²) is positive for sufficiently small positive t and the actual mass is EXACTLY M. The genuine full field u(t) is C∞ in X and H¹(Ω), with u'(0)=v and u''(0)=w2∈H. All its second feedback is included in w2.

Differentiating the actual complete functionals gives

 F'(0)=f(v),
 F''(0)=||v|B||²+f(w2),
 0=M''(0)=2||v||²_Ω+m(w2).                                         (5.2)

In the independent-functional case F'(0)<0. In the dependent case use the exact identity f=qm on H, INCLUDING w2, to obtain

 F''(0)=||v|B||²-2q||v||²_Ω=Q_c(v)<0.                              (5.3)

No frozen adjoint, discarded response term, or assumed sign of the actual second normal derivative is used. Put γ=-f(v)>0 in the first case and γ=-Q_c(v)/2>0 in the second; Taylor expansion proves F(t)=F-γt^p+O(t^(p+1)), p=1 or2.

For actual step bounds choose a rectangle where |H_b-μ_l|≤|μ_l|/2 and |H(t,0)|≤L|t|. The monotonicity/IVT proof of the IFT gives |b(t)|≤2L|t|/|μ_l|. Require 2Lt/|μ_l|<a_l/2, all radii below a quarter of every center-center and center-solid distance, and membership in the full block inverse neighborhood. A finite bound on the required Taylor derivative gives |remainder|≤Kt^(p+1). Impose Kt≤γ/2 and 3γt^p/2<F/2. The displayed strict-decrease bounds and positivity in S follow. All constants belong to the complete current geometry and chosen packet; none is inferred from samples.

The two actual responses converge, as t↓0, to their old backgrounds in H¹ shell norm and in every prescribed old smooth trace and far-field norm. The added indicator volume is (4π/3)t³Σa_j³+O(t⁴). This proves the local and global nonminimality assertions in the stated nucleation topology on the exact mass level. It does not give a normal-graph direction at the old C, or contradict a fixed-topology local minimum.

## 6. Execute the next physical step: grow the actual E component

In the exceptional case P_Eu=0. Choose the packet v close enough to e∈E\{0} so P_Ev≠0. The actual field then has

 P_Eu(t)=tP_Ev+O(t²),
 H_E(C(t))=t²||P_Ev||²/M+O(t³)>0.                                  (6.1)

If the real eigenspace has dimension at least2, choose real independent e1,e2 and e=e1+i e2. Independence of real/imaginary parts is an open condition in this finite-dimensional space, so v and then tP_Ev+O(t²) retain it for small t>0. These are actual field projections produced by positive balls and full scattering, not separately chosen cavity coefficients.

For ANY actual background with F>0 and v0=P_Eu≠0, let H0=||v0||²/M. Then H0<1, for otherwise u=v0 in Ω and T=0. The smooth local solution

 h=v0/H0-u                                                        (6.2)

satisfies m(h)=0, trace h=-T, f(h)=-||T||²<0. At fixed first-order mass, the derivative of H_E is 2Re∫_Ω bar v0 P_Eh/M=2(1-H0)>0. Apply section3 with sufficiently small error to retain both strict inequalities and then the SAME exact-M IFT. The resulting finite physical path decreases the complete trace and increases actual E fraction at first order. No claim that these local steps concatenate for a uniform time is made.

## 7. Integrated FIELD correction is finite; geometric implementation is distinct

Write u=v0+w0 with v0=P_Eu and w0 orthogonal to E. The comparison curve in S is explicitly

 H(s)=1-(1-H0)e^(-2s),
 w(s)=sqrt(H(s)/H0)v0+e^(-s)w0.                                   (7.1)

It consists of local homogeneous solutions zero on A, with squared norm M, projection fraction H(s), and complete trace e^(-s)T. Direct differentiation gives w'=P_Ew/H(s)-w. The two orthogonal directions v0/||v0|| and w0/||w0|| parametrize a circle of radius sqrt(M); its angle θ satisfies cos θ=sqrt(H). It traverses from θ0=arccos sqrt(H0) to0 with L² length sqrt(M)θ0. This proves S(D)'s comparison assertion without identifying w(s) with any original-plane scattering field. In particular the limiting eigenfield is a local comparison object, not a physical pair.

The comparison exposes a concrete control cost. For a FIXED actual background and any bounded output shell/whole B, the full mixed Green far expansion and its fixed-order derivatives give, uniformly for |c|≥R0,

 ||G_A(.,c)||_X≤C/|c|,   |u(c)|≤C,
 ||b_c||_X≤K0/|c|.                                                (7.2)

This includes the A-wall collar by fixed Dirichlet boundary regularity. Therefore triangle inequality proves ||Σa_jb_cj||_X≤K0Σa_j/|c_j|. In particular a packet approximating a nonzero prescribed h to error at most||h||_X/2, with centers outside radius R, must have Σa_j≥R||h||_X/(2K0). The positive cone provides no upper control on this required radius coefficient budget.

There is an exact nonlinear version. On the product maximum H^(-1/2)(S²) space, multiply the scaled several-ball system by the fixed diagonal inverse S0^(-1), and call the resulting operator I+K_ε. If ||K_ε||≤1/2, its inverse norm is at most2. For |c_j|≥R0 and 0≤ε_j≤ε_* (fixed small ε_*≤1), the whole right sides U_A(c_j+ε_jξ) have uniformly bounded H^(1/2)(S²) norms, since the fixed physical plane and its full old scattered field do. Consequently max_j||μ_j||_H^(-1/2)≤C_* independently of the number of balls under the displayed operator test. The output operators obey

 ||∫_(S²)G_A(.,c_j+ε_jη)μ_j(η)dSη||_X≤(C_*/|c_j|)||μ_j||_H^(-1/2).

This follows from (7.2) with η derivatives through order1, enough for H^(1/2) dual pairing, and fixed old-boundary regularity. Formula(1.1) proves

 ||u_new-u||_X≤K1Σ ε_j/|c_j|.                                     (7.3)

All off-diagonal interactions are in K_ε; the condition is not a monopole or pairwise-only estimate. The reverse triangle inequality on the COMPLETE B trace now gives the claimed lower bound whenever ||T_new||≤θ||T||. These are genuine physical cost inequalities. They do not imply that their lower bounds are achievable, or that K0,K1 stay bounded as the background changes.

For successive controlled steps let p_n∈{1,2}, γ_n,t_n be their actual coefficients and a_n=γ_nt_n^(p_n)/F_n<1/3. The proved Taylor bounds give F_n(1-3a_n/2)≤F_(n+1)≤F_n(1-a_n/2). Thus nonsummable a_n would imply F_n→0 IF all full estimates and admissibilities continue; summable a_n can leave a positive lower bound. Meanwhile the actual increment in sum of radii is t_nΣ_j a_(n,j)+O(t_n²), not the field-space length in(7.1). Neither cone density nor(7.1) bounds the accumulated sum or the radii/centers/interaction operator needed to obtain each derivative approximation. Finite local field length is therefore insufficient to establish a finite-geometry physical endpoint. No actual infinite sequence is being asserted here.

## 8. Hostile tests, sharp hypotheses, sources and contribution

If E=0, section4 has no negative eigenfield direction. Indeed in any fixed smooth nonresonant shell, the full Dirichlet solution operator obeys ||h||_L²(Ω)≤C||h|B||_L²(B) for local homogeneous h zero on A. To see this without a boundary-data regularity shortcut, solve Lw=h in Ω with zero whole boundary. The fixed Dirichlet inverse maps L² to H², hence ||∂ν_Bw||_L²≤C||h||_L². Green's identity gives ||h||²=∫_B bar h∂ν_Bw, yielding the bound. Thus positive fixed M has a positive F lower bound in E=0. This classical test is not the new theorem, and the old E=0 shield is not offered as a candidate. Nonzero E is a real premise of B, not a full-class restriction silently inserted in the original target.

The cone contains approximations in X, not exact full-field realizations of its limit vectors. All actual corrections use finite centers/positive radii with the old unit plane. No nonzero entire/active field is made into a physical incident field. Scalar mass is preserved by the full nonlinear response, and the entire complex B trace is used in F and its derivatives. The actual zero-extended physical fields retain their signed normal source on EVERY old and new wall. Surface/volume adjoints additionally retain their displayed forcing. Normal and double-layer terms for nonzero boundary data are never silently discarded.

The old multiple-mode phase040 construction supplies no viable endpoint here: its actual affine target test excludes those targets, and its nonaffine note supplies neither independent closed/outgoing control nor a whole wall. No concrete original counterpair or verified near-root was located or presumed. The present result instead applies at every actual allowed background of any fixed nonzero-E shell, whether or not an exact pair exists for that shell. A simple eigenspace still has the old constant-phase endpoint obstruction; we do not relabel local decrease there as attainability. For dimensions at least2, independent modal phases in section6 remove only that scalar-phase issue, not the complete exterior Cauchy matching problem.

The new physical arrow is a finite EXACT-M decrease of the COMPLETE value trace, with a second-order mechanism that genuinely includes the exceptional nonradiating first adjoint. Old value-trace descent without mass, old projected-normal exact-M descent, and Runge/Green/IFT foundations are antecedents. The first open terminal arrow remains enough accumulated complete-wall correction with uniformly controlled actual response and finite admissible distinct geometry. Nothing here proves original full-class uniqueness, a physical exact pair, a general zero infimum, an admissible limit, or exhaustion of other mechanisms.


# DEPENDENCY APPENDIX: Old full Green/multi-ball derivation

The following is a complete needed antecedent argument, reproduced with its original bytes. Its older labels and objective J remain contextual; no old verdict is a premise.

## 1. Domains, actual mass, and the two adjoints

Let D_X=X∪C for X=A,B, and L=Δ+k². Smooth exterior Dirichlet scattering on a connected exterior gives U_X=p+s_X, with s_X outgoing, and smooth total traces up to all walls. The fixed shell Ω is in G_(D_A). If M=0, U_A vanishes on Ω and then on connected G_(D_A) by unique continuation. This contradicts U_A=p+O(1/r) at infinity. Thus M>0 without an imposed amplitude.

Use Φ(x,y)=exp(ik|x-y|)/(4π|x-y|), LΦ=-δ_y. The full outgoing Dirichlet Green function G_X=Φ+H_X is symmetric and zero on every D_X wall. It includes the actual old-wall response. The standard solid-outward representation of an outgoing homogeneous w is

    w(c)=∫∂D_X [w∂νΦ-Φ∂νw]
        =∫∂D_X w(y)∂ν_y G_X(y,c)dS_y.                 (1.1)

The second equality uses G_X's zero boundary, not deletion of the response layer. The actual v has B value bar z, all C values0, and hence

    v(c)=∫∂B bar z(y)∂ν_y G_B(y,c)dS_y,
    4πv∞(-d)=∫∂(B∪C) v∂νU_B=∫∂B bar z G=2J.        (1.2)

Here the complete mixed reciprocity identity and sign are the carrying Green argument, and Q=Q*=Q² gives the last equality. The C pairing is zero because v's Dirichlet value is zero; its normal source remains.

For c in G_(D_A) set Z(c)=∫Ω G_A(x,c)bar U_A(x)dx. This is the unique outgoing solution of LZ=-bar U_A 1_Ω, with zero trace on all A/C walls, obtained by the full Green potential. The discontinuity of 1_Ω at B causes no singularity in neighborhoods disjoint from cl Ω; those are all center neighborhoods used here. Its source is in L² on a fixed bounded set and the usual fixed-domain volume resolvent gives local H² and smoothness where the equation is homogeneous. In particular all derivatives used outside cl B∪cl C exist.

Mixed reciprocity for a point Green source is

    4π G_A(x,·)∞(-d)=U_A(x).                            (1.3)

For clarity, take the far expansion in c of Φ(x,c) and of its old-wall Dirichlet correction. The free coefficient is exp(ik d·x)/(4π); the correction, by symmetry and the same complete boundary response, is s_A(x,d)/(4π). This proves (1.3) with the original unit coefficient, including all A/C interactions. It also follows directly from (1.1) and the bilinear Green identity with the incident plane. Far expansion and integration on the fixed bounded shell commute, by smooth kernel bounds and local regularity. Therefore

    4πZ∞(-d)=∫Ω U_A bar U_A=M.                          (1.4)

No homogeneity of Z in Ω is asserted. On G_(D_B) it is outgoing and homogeneous, which is the only domain on which it is compared to v.

Finally W=U_A-U_B is defined and homogeneous/outgoing on connected G_(D_B). If W=0 there, U_A has zero B trace and normal trace G on B. Its actual restriction φ=U_A|Ω lies in E, since it is homogeneous in Ω and zero on A and B. Smoothness of U_A across the virtual B wall gives ∂ν_Bφ=G. Thus QG=0, contrary to J>0. Hence W≠0. Rellich gives W∞≠0. Also v∞≠0 by (1.2). All of this uses only actual fluid values, not continuation through B.

## 2. A complete several-ball operator and actual derivatives

Choose finitely many distinct centers c_1,...,c_m in G_(D_B), separated from each other and from the old solids. Each also lies in G_(D_A). For either X, use separate full G_X and U_X. Set x_i=c_i+ε_iξ, y_j=c_j+ε_jη, ξ,η∈S². The scaled density on sphere j is σ_j(y_j)=μ_j(η)/ε_j. The EXACT boundary equation is the block system

    S_(ε_i,c_i)^X μ_i(ξ)
      +Σ_(j≠i) ε_j ∫S² G_X(c_i+ε_iξ,c_j+ε_jη)μ_j(η)dSη
      =-U_X(c_i+ε_iξ),                                  (2.1)

where the complete diagonal operator is

    S_(ε,c)^X μ(ξ)=∫S² [exp(ikε|ξ-η|)/(4π|ξ-η|)
                         +εH_X(c+εξ,c+εη)]μ(η)dSη.

At the zero vector of radii, the operator is diagonal with copies of the Laplace sphere single layer S₀, whose degree-l eigenvalue is1/(2l+1) and S₀1=1. On the product H^{-1/2}→H^{1/2} spaces it is an isomorphism. In every sufficiently high fixed Sobolev order needed for classical traces the same elliptic inverse and regular kernel estimates apply. The operator perturbation is smooth in the real ε vector and center coordinates. The weakly singular diagonal kernel has a convergent expansion exp(ikεs)/s=1/s+ikε+... on0≤s≤2; its ε derivatives have the stated bounded mapping orders. Every off-diagonal kernel is smooth on separated compact sets. Neumann inversion therefore gives a smooth exact inverse in a real neighborhood of ε=0, with all fixed finite-order derivative bounds there.

This is a FORMAL operator extension when some ε_j<0: only its algebraic kernel is used to apply ordinary calculus at0. No signed-radius object is called an obstacle. If every ε_j>0 and small, the field

    U_X,new(x)=U_X(x)+Σ_j ε_j∫S²G_X(x,c_j+ε_jη)μ_j(η)dSη  (2.2)

is homogeneous in the actual new exterior, zero on all old walls by G_X, zero on the entire new spheres by (2.1), and differs from p by an outgoing field. Uniqueness identifies it as the actual field of D_X plus the balls. All off-diagonal and old-wall feedback is present. In particular μ_j(0)=-U_X(c_j), and the partial radius derivative on any fixed separated output set is

    ∂_(ε_j) U_X,new|0=-4πU_X(c_j)G_X(·,c_j).            (2.3)

These derivatives hold in H¹(Ω) for X=A, including up to its fixed A wall, and in every C^m norm of the B normal trace for X=B, by the fixed smooth cross kernels and boundary regularity. They also hold in every C^m far-field norm. Squaring and differentiating the actual functionals, keeping Q fixed, yields

    ∂_(ε_j)J=-4πRe[U_B(c_j)∫∂B bar z∂ν_B G_B(·,c_j)]
             =-4πRe(U_B(c_j)v(c_j))=:j(c_j),
    ∂_(ε_j)M=-8πRe[U_A(c_j)∫Ω G_A(x,c_j)bar U_A(x)dx]
             =-8πRe(U_A(c_j)Z(c_j))=:μ(c_j).           (2.4)

Smoothness gives bounded quadratic remainders on each selected fixed finite parameter neighborhood; center derivatives commute with these expansions there. A is proved. The quotient derivative, if desired, is (j-qμ)/M=-(4π/M)Re(U_Bv-2qU_AZ), q=J/M. It is not the proof of exact mass preservation below.



# DEPENDENCY APPENDIX: Old exact several-ball mass IFT and topology

The following is a complete needed antecedent argument, reproduced with its original bytes. Its older labels and objective J remain contextual; no old verdict is a premise.

## 5. Exact positive-radius mass correction and admissibility

In either case fix the m centers and exact coefficients a_j>0 from(3.3). Select an index l with μ_l≠0. For small real t,b set the radius vector ε=t(a+b e_l), and form the smooth divided constraint

    H(t,b)=[M(t(a+b e_l))-M₀]/t
          =∫₀¹ DM(st(a+b e_l))[a+b e_l]ds.             (5.1)

Here the right side defines the extension at t=0. It gives H(0,0)=0 and H_b(0,0)=μ_l≠0. The ordinary real IFT yields smooth b(t) with b(0)=0 and H(t,b(t))=0. Thus b(t)=O(t) and ε_j(t)=a_jt+O(t²), with every radius positive for t>0 sufficiently small. Formula(2.2) then identifies the two responses as actual scattering fields, so this is EXACT conservation of actual M, not a formal constrained derivative.

One can make the local size bound explicit in terms of finite derivative bounds: choose a parameter rectangle on which |H_b-μ_l|≤|μ_l|/2 and |H(t,0)|≤L|t|. Monotonicity in b and the intermediate value theorem give |b(t)|≤2L|t|/|μ_l|. Impose additionally 2Lt/|μ_l|<a_l/2, all radii below a quarter of the minimum center-center and center-old-solid distances, and the full operator inverse neighborhood from section2. Taylor's theorem on the resulting path gives

    J(C(t))=J₀-γt+R(t), |R(t)|≤Kt²                  (5.2)

for a finite actual K. Taking Kt≤γ/2 and γt/J₀<1/3 gives B's inequalities and J(C(t))>J₀/2. The constants are allowed to depend on this entire current geometry and packet. They are not estimated by a finite residual.

Each new ball has a slightly larger closed concentric collar contained in the connected old fluid region. Removing such a ball from a connected open subset of R³ preserves connectedness: replace any portion of a polygonal joining path entering the ball by radial and spherical arcs in that collar. Apply successively to the exteriors of C, A∪C and B∪C. Smooth disjoint sphere boundaries plus the unchanged old smooth boundary give a bounded one-sided C∞ obstacle at each finite t. There is no loss of old components or sources, and only the scattered correction is outgoing. This proves B.

For explicit source accounting, the zero extension of any actual new total field satisfies

    L u_X,new=Σ_(ALL old and new walls) (∂νU_X,new)δ_wall.

The zero Dirichlet trace is what removes the double-layer term in this distributional identity. It cannot be removed from representations for a nonzero boundary trace such as v on B. For Z, zero extension through A/C retains both its volume source -bar U_A 1_Ω and all its normal surface layers. None is erased by a moment equality.



# DEPENDENCY APPENDIX: Old full remote small-ball remainder

The following is a complete needed antecedent argument, reproduced with its original bytes. Its older labels and objective J remain contextual; no old verdict is a premise.

## 2. Complete small-ball solve and uniform remote remainder

First let c have positive distance from the fixed old D, and take ε>0 sufficiently small that cl B_ε(c) is disjoint from cl D. On the unit sphere define

    Sε,c μ(ξ)=∫S² [exp(ikε|ξ-η|)/(4π|ξ-η|)
                         +ε H_D(c+εξ,c+εη)] μ(η)dSη.

The physical density on ∂B_ε(c) is σ(c+εη)=μ(η)/ε. The exact whole new-wall equation is

    Sε,c μ(ξ)=-U(c+εξ).                                 (2.1)

At ε=0 the operator is S₀, the Laplace single layer on S². On every spherical harmonic of degree l its eigenvalue is 1/(2l+1), and S₀1=1. Consequently S₀:H^{-1/2}(S²)→H^{1/2}(S²) is an isomorphism on ALL degrees. The perturbed operator differs by O(ε) in this operator norm. For higher regularity the corresponding H^s→H^{s+1} estimates follow either from its smooth-kernel perturbation expansion and the Laplace elliptic inverse, or from the spherical Helmholtz eigenvalues plus the smooth H_D term. Thus the bounded Neumann inverse is an exact inverse for small ε, not a finite angular truncation. The same argument in arbitrarily high fixed Sobolev orders gives

    μ=-U(c)·1+O(ε).                                     (2.2)

The constants are for the fixed background and a specified compact set of centers, unless remote uniformity is stated below. Define

    Uε(x)=U(x)+ε∫S² G_D(x,c+εη) μ(η)dSη.                (2.3)

This is homogeneous in the actual new exterior, has zero trace on EVERY old wall because G_D does, has zero trace on the entire new sphere by (2.1), and differs from the SAME p by an outgoing field. Exterior uniqueness identifies it with the actual new physical field. In particular both layers would have to be retained in a free-kernel representation of its old-boundary response; (2.3) incorporates that response exactly through G_D rather than omitting it.

Taking the normal derivative on the fixed B wall and Taylor expanding only a smooth cross kernel gives

    Gε=G-4πε U(c) K(·,c)+ε²R_G,
    K(y,c)=∂ν_y G_D(y,c).                               (2.4)

For centers c=Rω with R sufficiently large and |ξ|,|η|≤2, all fixed orders of derivatives of Φ(y,c+εη) on the OLD boundary are O(1/R). Applying the fixed old-boundary solution operator gives the same O(1/R) boundary-to-near-field bounds for the scattered correction. Evaluating that outgoing correction at x=c+εξ, and using its usual far expansion, gives H_D(c+εξ,c+εη)=O(1/R²), with each fixed order of x,y derivatives. This also follows by symmetry and two successive fixed-domain cross estimates. The far expansion is uniform over these centers and bounded offsets. Meanwhile U(c+εξ) and its derivatives are uniformly bounded, and K(·,c+εη) with each fixed order of η derivative is O(1/R) in every fixed Sobolev/C^m norm on Γ_B.

It follows that the Neumann inverse in (2.1) has a smallness threshold uniform for all R large; μ+U(c)=O(ε) uniformly in R; and the remainder in (2.4) obeys ||R_G||_{L²(B)}≤K₁/R. These are estimates for the full sphere operator, not the monopole approximation used as an exact field. Squaring the complete projected response gives

    Jε=J-4πε Re(U(c)∫Γ_B bar z K(·,c))+ε²R_J,
    |R_J|≤K₂/R.                                        (2.5)

Indeed the linear remainder pairs with fixed z, and the squared perturbation has norm O(ε²/R²). All such terms are included in R_J. Formula (1.1) gives exactly the asserted coefficient -4πε Re(Uv).

For later use, at any fixed admissible center c the same full solve gives Uε-U→0 with all derivatives on compact sets away from c and the old solids, Gε-G→0 in every C^m(Γ_B), and the outgoing far-field difference tends to zero in every C^m(S²). The same statement independently holds with old background A∪C. It uses its own full Green operator, never an equality through B\A.

There is one additional local estimate needed below. For a fixed current background and center with U(c)≠0, exterior scaling of (2.3) near the sphere gives

    ∂ν Uε(c+εξ)=U(c)/ε+O_c(1) in C⁰(S²).              (2.6)

To see the derivative, the leading scaled harmonic solution outside S² is U(c)(1-|X|^{-1}); its outward derivative at |X|=1 is U(c). Subtract it from the scaled exact solution. The incident Taylor error, μ+U(c), and the regular Green correction are O(ε) in sufficiently high fixed scaled Sobolev norms; the Helmholtz operator there is Δ_X+(kε)². Boundary regularity on a fixed annulus 1≤|X|≤2 bounds the scaled derivative error by O_c(ε). Division by ε proves (2.6). This is a fixed-background statement at each insertion, not a uniform estimate for an infinite moving geometry.

## 3. Backward sign, constants, and actual topology

Put c=-Rd. The two actual far expansions and (1.2) give

    U(-Rd)=exp(-ikR)+O(1/R),
    v(-Rd)=exp(ikR) J/(2πR)+O(1/R²),
    Re(U(-Rd)v(-Rd))=J/(2πR)+O(1/R²).                 (3.1)

The coefficient is strictly positive since J>0. Choose R₀ so large that the last error is at most J/(8πR) and the entire ball of a fixed small radius at -Rd is separated from the old solids. Therefore 4π Re(Uv) lies between 3J/(2R) and 5J/(2R). Choose ε₀ so that K₂ε₀≤J/2 and ε₀/R₀<1/6. Combining (2.5) with these bounds gives (A1). All constants depend on the current background, including its nonzero J. There is no uniform positive relative step over arbitrary C.

We check the topology rather than infer it from small capacity. If G⊂R³ is connected open and cl B_ε(c)⊂G, with a slightly larger concentric closed ball still in G, then G\cl B_ε(c) is connected. Any two points can be joined by a polygonal path in G. Portions meeting the small ball can be replaced inside the larger ball by paths in its connected annulus; equivalently use radial segments and an arc on a concentric sphere. The replacements stay in G and avoid the closed small ball. Apply this to the actual connected exteriors of C, A∪C, and B∪C. The empty C case is included. The new ball is disjoint from every old boundary, so the union still has a compact one-sided C∞ boundary and is bounded. No old component is changed or removed. Repetition of this finite-step argument proves admissibility for any finite set of disjoint added balls contained in the old common exterior. This proves A completely.



# DEPENDENCY APPENDIX: Old complete fixed outgoing foundation

The following is a complete needed antecedent argument, reproduced with its original bytes. Its older labels and objective J remain contextual; no old verdict is a premise.

# F. Complete outgoing and variational foundation

## 2. Actual analytic dependence for a fixed smooth obstacle

Here are the outgoing and variational foundations needed for differentiating the ACTUAL fields. Let R enclose the closure of a fixed obstacle D with positive distance, set X=B_R minus closure(D), and let V be the H1(X) functions with zero trace on the whole inner boundary. For the empty obstacle use V=H1(B_R). Smooth boundary charts and the one-dimensional trace inequality give the bounded trace V->H^(1/2)(S_R). Compactness H1(X)->L2(X) follows by a finite smooth-chart extension to a fixed cube and truncating the cube Fourier modes: the squared high-frequency L2 norm is bounded by M^-2 times the H1 norm squared. The same Fourier construction on the sphere gives its trace spaces. A local extension is obtained by flattening a boundary graph, reflecting across the flat face and multiplying by a finite partition of unity; bounded first chart derivatives preserve H1. Thus these compactness assertions do not assume compactness of a family of moving geometries.

The nonnegative reference form
 a_0(v,v)=integral_X |grad v|^2+sum_lm (l+1)/R |gamma v_lm|^2
is equivalent to the H1(X) norm. For its lower bound, otherwise normalized v_n would have gradients and outer traces tending0. Compactness gives an L2 limit constant on X and with zero outer trace, hence zero, a contradiction. X is connected: a path in the connected full exterior can have its excursions outside B_R replaced by arcs in the obstacle-free spherical collar. The usual upper trace bound gives the other inequality. This also covers the empty obstacle.

For completeness the full radial outgoing operator, including low modes, is as follows. For l>=0,
 h_l(z)=exp(iz) sum_{j=0}^l i^(j-l-1)(l+j)!/[2^j j!(l-j)!] z^(-j-1).
It is obtained by substituting an outgoing finite inverse-power ansatz into
 h''+2h'/z+[1-l(l+1)/z^2]h=0;
the leading coefficient is (-i)^(l+1), and the recursion fixes every coefficient. Equivalently
 h_l(z)=-i(2l-1)!! z^(-l-1)exp(iz) B_l(z),
 B_l(z)=sum_{m=0}^l (-iz)^m/m! product_{h=0}^{m-1} 2(l-h)/(2l-h),
where (-1)!!=1 and B_0=1. For a fixed complex disk |z|<=M the products are in[0,1]. Their difference from1 is at most m(m-1)/(2l) for m<=l, by 1-product(1-a_h)<=sum a_h and 2l-h>=l. For m>l the missing coefficient is bounded by m^2/l. Summing m^2 M^m/m! shows
 B_l(z)=exp(-iz)+O_M(1/l).
Cauchy's integral formula on the disk of radius M+1 gives this estimate for every fixed number of derivatives on |z|<=M as well. In particular B_l'/B_l=-i+O_M(1/l) for all sufficiently large l.

For positive real lambda the outgoing h_l(lambda R) never vanishes. One can either use the positive amplitude identity proved in section5 or the following Wronskian: the real and imaginary parts j_l,y_l have j_l y_l'-j_l' y_l=1/z^2, fixed from l=0 and preserved by the radial recursion. Consequently they cannot vanish together. Near any fixed k>0, finitely many low denominators therefore remain nonzero on a common complex neighborhood, while the preceding B_l estimate handles every higher mode. The exterior outgoing DtN is the analytic diagonal operator
 T_lambda,l=lambda h_l'(lambda R)/h_l(lambda R)
     =-(l+1)/R+lambda[i+B_l'(lambda R)/B_l(lambda R)].
It is bounded H^(1/2)->H^(-1/2), analytic in that operator norm near k, and T_lambda-T_0 has entries O(1/l) at large l. It is compact between these trace spaces, because its tail operator norm is bounded by a constant times (l+1)^-2. No small-frequency assumption is made.

The form on V
 a_lambda(v,w)=integral_X(grad v dot grad conjugate(w)-lambda^2 v conjugate(w))
                  -<T_lambda gamma v,gamma w>
is an analytic compact perturbation of the coercive form a_0. Identifying V with its dual by a_0, this is I plus a compact operator. The elementary Fredholm alternative for such an operator follows, for example, by contradiction on the orthogonal complement of its finite-dimensional kernel: an approximate null sequence has a convergent subsequence because its compact image converges; its range is closed, and applying the same fact to its adjoint gives the range orthogonal complement. Finite-rank approximation gives index zero, stable under norm-small changes from I plus finite-rank operators.

At real k the kernel is zero. Extend a homogeneous solution by its full outgoing harmonic series outside S_R. Its imaginary Green identity on X gives Im<T_k gamma v,gamma v>=0, whereas
 Im T_k,l=1/[k R^2 |h_l(kR)|^2]>0.
Every outer trace coefficient is therefore zero; the solution is zero in the collar and then in the connected exterior. Unique continuation here follows from interior analyticity of the constant-coefficient Helmholtz equation: exp(kt)v(x) is harmonic in one extra real variable, and harmonic mean-value derivative estimates imply analyticity. Thus a_k is invertible. The inverse near k is analytic by the ordinary Neumann series for a_k^-1(a_lambda-a_k), not by a hypothetical uniform global resolvent bound.

The total solution is precisely the solution in V to
 a_lambda(U_lambda,w)=<partial_r p_lambda-T_lambda p_lambda,gamma w>.
It is analytic in H1(X), has zero whole inner trace, and U_lambda-p_lambda satisfies the exact outgoing boundary relation on S_R. Smoothness up to the fixed inner boundary, and analytic dependence in each fixed Sobolev order locally there, follow by local elliptic estimates. To spell out the needed mechanism: in flattened smooth charts the Dirichlet trace is homogeneous; testing tangential difference quotients of a cutoff solution gives one extra tangential derivative and the elliptic equation gives the second normal derivative. Iteration, with the fixed chart coefficients and parameter in a compact neighborhood, bounds H^(m+2) on smaller charts by the H^m forcing and H1 solution. Interior charts use the same cutoff Fourier estimate. Apply these estimates also to each parameter-difference equation, or to the analytic H1 Cauchy integral, to obtain the asserted derivative convergence. No chart degeneration or moving-boundary estimate is being claimed.

All harmonic series used here are the genuine outgoing fields. The reciprocal of h_l(lambda R) decays factorially at fixed R, uniformly near real k, by the B_l bound. Hence a trace in H^(1/2) gives an absolutely convergent far-field series with every angular derivative; the finite outgoing radial polynomials give the asymptotic expansion and its derivatives. Equivalently the same expansion follows by Green representation with smooth Cauchy data on a larger sphere. This proves that F_D(lambda) is analytic into C^m(S^2) for every fixed m, and in particular L2. It also proves the Rellich implication used below: an outgoing field with zero full far field has all its harmonic coefficients zero outside a sphere, and then is zero in its connected domain.



