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
