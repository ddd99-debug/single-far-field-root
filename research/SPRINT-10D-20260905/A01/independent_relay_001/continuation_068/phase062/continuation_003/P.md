# Complete proof of the new exact-mass control theorem S(A–E)

The original k,d and coefficient-one plane are fixed throughout. All domains, fields, E,N(E),Q and normals are exactly those in S. The appended frozen continuation002 statement and complete proof contain the outgoing existence/uniqueness, Green, full sphere inverse, regularity and shell matching foundations. Their verdict is not a premise. The new argument below proves exact physical mass-level control and its downstream tests; it does not reclassify the original problem.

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

## 3. Nonproportional complete far fields: a positive four-center packet

Write V(ω)=v∞(ω), T(ω)=2Z∞(ω). Suppose V is not λT for any real constant λ. The set of real vectors

    Re[e^{iφ}(V(ω),T(ω))], ω∈S², φ∈R                 (3.1)

spans R². Otherwise a nonzero real pair (a,b) annihilates them all. Varying φ shows aV+bT=0 as a complex function. Since T(-d)=M/(2π)>0, a=0 is impossible. Thus V=-(b/a)T with real ratio, a contradiction. Restricting ω≠-d leaves the same span by continuity.

Select two independent vectors b_1,b_2 from (3.1) with directions different from -d and phases φ_1,φ_2, and also their negatives using phase+π. Put α(ω)=k(1+d·ω)>0. The actual two original-plane fields have U_X(Rω)=exp(ikR d·ω)+O(R^{-1}), and v,Z have full outgoing far expansions. Consequently

    (j(Rω),μ(Rω))=-(4π/R)Re[e^{iα(ω)R}(V(ω),T(ω))]
                            +O(R^{-2}).                (3.2)

Choose R tending to infinity with αR=φ modulo2π for each of the four choices. Radii can be chosen distinct and separated, even if directions coincide, and beyond any prescribed enclosing radius. The normalized actual vectors -R(j,μ)/(4π) are as close as desired to b_1,-b_1,b_2,-b_2. The origin lies strictly inside the convex quadrilateral generated by these four limiting vectors, so it remains interior after sufficiently small perturbation. Multiplying columns by positive constants does not change their positive cone or the existence of a strictly positive kernel vector. Negating all columns likewise preserves these properties. Thus the actual four columns d_j=(j_j,μ_j) have rank2, their positive cone is R², and there is w∈R⁴ with all w_j>0 and Σw_jd_j=0.

For completeness, strict positivity can be seen by taking a small positive weight on every one of the four vectors: because0 is interior, the remaining compensating vector still lies in their convex hull. Cone fullness gives nonnegative coefficients for (-1,0); adding a sufficiently large positive multiple of w makes every coefficient strictly positive without changing that value. We obtain a_j>0 satisfying

    Σa_j μ_j=0, Σa_j j_j=-γ<0,                         (3.3)

and rank2 ensures at least one μ_j≠0. All these are exact values of the current physical fields at finite centers; far asymptotics were used only to select a configuration satisfying strict open inequalities. No approximate value is substituted in (3.3).

## 4. Real-proportional complete far fields: actual simple mass zeros

Now suppose V=λT for a real λ. Equations(1.2),(1.4) force λ=q=J/M>0. Since both v and2qZ are outgoing and homogeneous on connected G_(D_B), Rellich and unique continuation give

    v=2qZ on G_(D_B).                                  (4.1)

This conclusion requires the whole far-field relation; F∞(-d)=0 alone would not imply it. The product W∞V is nonzero on a nonempty open subset of S². Indeed each factor is a nonzero analytic far field; its zero set has empty interior, so the two nonzero open dense sets intersect.

Choose ω in that open set with α=k(1+d·ω)>0 and β=k/α irrational. Such a choice exists: on any open spherical patch d·ω varies through an interval, and the countably many latitudes making1/(1+d·ω) rational have empty interior. Denote V₀=V(ω)≠0 and W₀=W∞(ω), so W₀V₀≠0. Full radial far expansions, differentiated once, imply

    f(r):=r Re[U_A(rω)v(rω)]
         =Re(e^{iαr}V₀)+O(r^{-1}),
    f'(r)=Re(iαe^{iαr}V₀)+O(r^{-1}).                   (4.2)

The error and its derivative have these orders: the next plane/outgoing term and the product of the two outgoing terms are oscillatory bounded coefficients divided by r. Standard complete Green representation on a fixed enclosing sphere gives differentiated expansions uniformly on this fixed ray. No high angular truncation is used.

Let t_n=(π/2-arg V₀+nπ)/α for sufficiently large integers n. On the interval t_n±L/t_n, with fixed L large enough, the leading sine crossing in(4.2) dominates the O(1/t_n) endpoint errors. Its derivative has magnitude at least α|V₀|/2 throughout that interval for all large n. Hence there is exactly one simple actual root r_n there, with

    r_n=t_n+O(t_n^{-1}), f(r_n)=0, f'(r_n)≠0.         (4.3)

The phases exp(2ik t_n) form an irrational rotation because their increments are2πβ. Every tail of an irrational rotation is dense on the circle. An elementary proof is to use the pigeonhole principle to obtain arbitrarily small nonzero rotation increments modulo2π; their integer multiples approximate every circle point. The closure of the orbit is a closed subgroup containing such increments, hence the full circle; deleting a finite prefix does not change density. Thus for some fixed c>0 there are infinitely many n with Re(e^{2ik t_n}W₀V₀)<-2c. The perturbation r_n-t_n tends to0, so for those large n the same real part at r_n is below-c. The full outgoing product satisfies

    Re[W(r_nω)v(r_nω)]
         =r_n^{-2}Re(e^{2ik r_n}W₀V₀)+O(r_n^{-3})<0. (4.4)

Choose any such sufficiently large finite r₀. It may be beyond any prescribed radius. At c₀=r₀ω, (4.1) gives

    μ(c₀)=-(4π/q)Re(U_Av)(c₀)=0,
    ∂r μ(r₀ω)=-(4π/q)f'(r₀)/r₀≠0,
    j(c₀)=-4πRe[(U_A-W)v](c₀)=4πRe(Wv)(c₀)<0.      (4.5)

This is an actual mass-neutral center, not a zero of the leading asymptotic term alone. Continuity now supplies two distinct fixed nearby centers c_-=(r₀-δ)ω and c_+=(r₀+δ)ω with μ_-μ_+<0 and j_-,j_+<0. They remain outside all old solids. Positive a_-,a_+ balance their mass derivatives, while their J combination is negative. Their two derivative columns have nonzero determinant since the first components are both negative and the second components have opposite signs. Thus (3.3) and rank2 hold with m=2.

There is also the proposed one-ball version. For the actual response with radius ε and center rω define H(ε,r)=(M(ε,r)-M₀)/ε, smoothly extended at ε=0 by integrating the ε derivative from0 to1. By(4.5), H(0,r₀)=0 and H_r(0,r₀)≠0. IFT gives r(ε)=r₀+O(ε), M(ε,r(ε))=M₀ exactly. Since J(0,r)=J₀ is independent of r, its path derivative is j(c₀)<0. For positive small ε this is a genuine separated ball. We use the two-fixed-center version for the remainder of the proof because its rank2 packet is robust under later perturbations.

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

## 6. Local finite-component control and optimization topology

The m-column Jacobian of (J,M) in the radius parameters at0 has rank2 by sections3–4. An invertible two-column minor remains invertible near0 by the complete smooth response, hence at every sufficiently small positive-radius point of the path. Holding other radii fixed, the real inverse function theorem proves the asserted local inverse, including further small exact-M decreases of J with the same components. This is an actual geometry neighborhood because the current radii are positive and all separations strict.

A useful bound makes its limitation precise. At such a point let the selected2×2 derivative matrix have smallest singular value σ>0, and let L bound the Lipschitz constant of its derivative on a radius-variation ball of size h. Choose h so no radius becomes nonpositive, no ball meets another solid, and Lh/σ≤1/2. The map

    u ↦ A₀^{-1}{δy-[F(r+u)-F(r)-A₀u]}

is a contraction of the closed h ball into itself when |δy|≤σh/2 (decrease h further if needed); its fixed point obeys |u|≤2|δy|/σ. This directly realizes F(r+u)=F(r)+δy, where F=(J,M). At a newly nucleated packet with radii O(t), a safe h must be O(t). The theorem has no bound preventing σ from shrinking, response derivative bounds from growing, or geometry allowances from closing along a long path. It is not a global nonlinear inverse.

For each positive J point of any actual mass level, B supplies a curve with M exactly unchanged, J smaller, and t→0. Its common-indicator L¹ difference is its added volume, tending to0. Section2 gives U_A convergence in H¹(Ω), G and both far fields in every fixed C^m norm. Thus it converges in precisely S(C)'s topology and contradicts a positive relative local minimum, and in particular a positive global minimum. No Hausdorff or fixed-topology neighborhood is claimed. C is proved.

## 7. Robust packets with the actual changing adjoints

We prove D, rather than infer endpoint failure from missing estimates. At initial C₀, select the fixed packet of m=2 or4 centers c_j* and coefficients a⁰ from sections3–4. Denote its actual derivative columns by (j_j⁰,μ_j⁰). They satisfy mass balance, strict negative J sum and μ_l⁰≠0. In small disjoint closed neighborhoods W_j of these centers, separated from B∪C₀, all four initial fields U_A,U_B,v,Z are smooth and bounded. The selected inequalities persist under small changes of their values and centers. More explicitly, for columns near the selected ones use

    a_j=a_j⁰ (j≠l),
    a_l=a_l⁰-[Σ_j a_j⁰ μ_j]/μ_l.                       (7.1)

This makes Σa_jμ_j=0 exactly. In a sufficiently small column neighborhood, all a_j stay bounded above and below by positive constants, |μ_l| is bounded below, and -Σa_jj_j≥γ_*>0. Shrink W_j so their initial columns lie in half of this neighborhood.

Choose a small δ>0 and unit directions e_j with all

    c_(j,n)=c_j*+δ2^{-n}e_j, n≥1

strictly inside W_j. Require every future radius at that center to be less than δ2^{-n}/16. Across j the neighborhoods are disjoint. Within j this bound ensures pairwise separated closed balls, even over all future indices; each cluster point remains outside every finite union. The only possible center accumulation points are the finitely many c_j*.

At step n the set K_n consisting of all cluster points and all future centers c_(j,p), p>n, is compact and positively separated from the current solids and the new centers of this step. We need actual continuity of ALL four fields on K_n as this step's radii tend to0. For U_A,U_B it is(2.2). For v_new, set δz=Q(G_new-G_old) and first solve on the OLD B∪C domain the outgoing problem

    vhat=v_old+E_(B∪C)[conjugate(δz) on B,0 on old C].

Then impose zero on the new spheres using the same complete Green block system. This yields exactly the actual v_new, including its changed B trace, and v_new-v_old→0 on K_n.

For Z_new use the separate OLD A∪C Green operator to form

    Zhat=Z_old+∫Ω G_(A∪C)(x,·)
                         conjugate(U_A,new-U_A,old)(x)dx.

It has the ACTUAL new volume source and zero values on all old A/C walls. Its difference from Z_old tends to0 on K_n and on neighborhoods of the step's new centers, because U_A,new→U_A,old in L²(Ω) and the kernels there are smooth. Now impose zero on the new spheres with the full block system, using -Zhat as its boundary data. The resulting outgoing solution has source -bar U_A,new 1_Ω and zero on ALL new and old A/C walls. By uniqueness of this volume problem it is exactly Z_new. The correction tends to0 on K_n. This argument retains the volume load and every feedback block; no old adjoint is frozen.

Consequently the four-field change on K_n can be made smaller than any prescribed σ_n>0. Choose a summable sequence σ_n whose sum, with the finite initial field bounds, keeps the resulting products j=-4πRe(U_Bv), μ=-8πRe(U_AZ) within the remaining half of the robust column neighborhood at every future center. This is elementary product continuity, e.g. |UV-U₀V₀|≤|U-U₀||V₀|+|U₀||V-V₀|+|U-U₀||V-V₀|. At the step-n centers all preceding changes were controlled since these centers belonged to every preceding K_i. Hence the actual current columns satisfy (7.1) and the strict descent conditions.

Apply the exact mass IFT of section5 with these CURRENT columns, CURRENT full background, and the fixed step-n centers. It supplies a positive-radius path, all M values exactly the current M=M₀. Choose t_n>0 so small that its radii satisfy the separation rule, the four-field change on K_n is below σ_n, and

    0<J(C_(n-1))-J(C_n)<η2^{-n-1}.                      (7.2)

All these requirements hold for sufficiently small t_n: the derivative of J on the actual mass level is strictly negative, while every response change tends to0. Simultaneously require the H¹(Ω) difference of U_A to be ≤2^{-n}, and the C^m differences of G and BOTH complete far fields to be ≤2^{-n} for all m≤n. There are only finitely many norm requirements at this step, each supplied by the exact fixed-background continuity in section2. No uniform estimate over n is assumed.

This induction constructs every finite geometry and its actual fields, with all previous balls retained. Summing(7.2) proves the positive limiting J bound; exact conservation proves M_n=M₀. The norm choices make the claimed sequences Cauchy. In particular the H¹ shell limit has L² mass M₀>0; this test does not fail by amplitude collapse.

The radius restriction forces every sequence of newly added radii to0. The reach of the full boundary is at most an added sphere's radius: at its center the entire sphere consists of nearest boundary points, all other walls farther by separation. Every individual sphere is isolated from all other boundary components in the limiting closure, while infinitely many such components accumulate at the c_j*. If that closure's boundary were a compact C¹ manifold, its connected components would be open (manifolds are locally connected), and compactness would allow only finitely many. This contradicts the infinitely many isolated sphere components. Thus the limiting obstacle is not in the original smooth class. This is an actual physical sequence, not an abstract cost countermodel. D is proved.

## 8. Rate, costs and the unproved terminal arrow

For any recursive selection obeying section5's bounds let θ_n=γ_n t_n/J_n<1/3, J_n the pre-step value. Then

    J_n(1-3θ_n/2)≤J_(n+1)≤J_n(1-θ_n/2).

For0≤θ<1/3, log(1-3θ/2)≥-3θ and log(1-θ/2)≤-θ/2. Multiplying gives E's assertions. A finite number of these sufficiently small conservative steps leaves J positive. The construction in section7 deliberately chooses a summable total decrease at exact M; it proves that no automatic convergence to zero follows from mass preservation. It does not show that every selection stalls.

For the fixed packet ε_j(t)=a_jt+O(t²), disjointness gives added volume exactly(4π/3)Σ ε_j(t)³=(4π/3)t³Σa_j³+O(t⁴). Its new boundary curvature is1/ε_j and reach is no larger than min ε_j. Finite small volume and exact M do not yield a positive reach. Infinitely many disjoint added balls in a fixed bounded container with reach≥r*>0 would each have radius≥r*, violating the finite volume bound; a fixed positive component separation similarly fails by packing their centers. Section7 realizes degeneration even with controlled old output norms and nonzero mass.

The finite local inverse of section6 is a genuine repair beyond a formal derivative. Its controlled objective neighborhood, however, has size at most the available σh/2, with geometry and response-dependent σ,h,L. No argument here supplies a sequence of such neighborhoods covering the remaining distance to J=0 while maintaining positive radii, separation, a finite smooth boundary, bounded response and an admissible endpoint. Nor has inf_(M=M₀)J=0 been proved. A positive unattained infimum on that level is consistent with all local conclusions. Conversely an isolated zero or a successful different control remains possible. This is the precise first terminal gap, not a global impossibility claim.

## 9. Contribution, source and scope audit

The exact shell matching interface, outgoing foundations and first-order common-ball response are antecedents carried in full. Old036's value-trace quotient kept its volume source and did not prove normalized descent; old037's shielding allowed actual mass collapse. The new input here is the two ACTUAL backgrounds, their self-consistent residual and mass adjoints, the far-span/proportional dichotomy, the actual outgoing-product sign at exact simple mass-neutral centers, and the positive-radius nonlinear mass correction. The local rank2 continuation and exact-M physical stalling test are downstream uses, not separate original solutions.

Targeted native theorem retrieval returned unrelated corner stability, shape perturbations and other data settings, not this exact mass-level theorem. Primary author/institutional pages for Le Louër–Rapún, 'Topological sensitivity analysis revisited for time-harmonic wave scattering problems', Parts I/II (Engineering Computations39(2022),232–271/272–312; DOI10.1108/EC-06-2021-0327 and10.1108/EC-06-2021-0341), confirm the classical topological-sensitivity context. No unavailable full proof from those papers is imported. All new steps are proved above. No worldwide novelty is inferred from this bounded search.

The theorem concerns a nested-shell construction subclass and does not reduce arbitrary comparison geometry to it. No original terminal proof or admissible same-data pair has been obtained. Original formalization remains NOT_COVERED.


---
# FROZEN DEPENDENCY: OLD continuation002 A-E statement

# Actual common-ball insertion, zero infimum, and two distinct endpoint failures

## Fixed physical setting and notation

First fix k>0 and d in S², and p(x)=exp(ik x·d) with coefficient exactly one. A and B are nonempty bounded open one-sided C∞ obstacles in R³, cl(A) compactly contained in B. The shell Ω=B\cl(A) is connected and smooth. Their exteriors are connected. E is the COMPLETE complex Dirichlet eigenspace of -Δ in Ω at k² (possibly zero), N(E)={∂ν_B φ|∂B:φ∈E}, and Q is the complex L²(∂B) orthogonal projection onto N(E)⊥. These objects are fixed throughout.

An allowed common obstacle C is empty or a bounded open one-sided C∞ set, cl(C) disjoint from cl(B), such that the exteriors of C, A∪C and B∪C are connected. All components/topologies satisfying these conditions are allowed. Write U_C=p+s_C for the actual sound-soft total field of B∪C, with s_C outgoing and total trace zero on EVERY boundary component. Set G_C=∂ν_B U_C, z_C=QG_C, and J(C)=||z_C||²/2. Normals point from solids into fluid. The actual residual adjoint v_C is outgoing, has whole B trace conjugate(z_C), and whole C trace zero. Far fields use exp(ik|x|)/|x|. No freely chosen dual, projected modes in place of the complete E, or auxiliary incidence is used.

## A. Signed nonlinear insertion for every positive residual

For every allowed C with J=J(C)>0 there are R₀,ε₀>0 and a finite K, depending on this complete background, such that for R≥R₀, c=-Rd, and 0<ε≤ε₀, the added open ball P=B_ε(c) has closure separated from B∪C and Cε=C∪P is allowed. The EXACT full physical response satisfies, in L²(∂B),

    G_Cε = G_C - 4πε U_C(c) ∂ν_B G_D(·,c) + ε² R_G,
    ||R_G|| ≤ K/R,                       D=B∪C,
    J(Cε) = J(C)-4πε Re(U_C(c)v_C(c))+ε²R_J,
    |R_J| ≤ K/R.

Here G_D is the complete outgoing Dirichlet Green function of the old D, with (Δ+k²)G_D=-δ and zero on ALL old walls. It is not the free kernel substituted for the background. In particular, after reducing ε₀ if necessary,

    J(1-3ε/R) ≤ J(Cε) ≤ J(1-ε/R),      ε/R<1/6.       (A1)

Thus every such positive residual has an actual finite, strictly positive, strictly smaller residual after addition of ONE common ball. The same unit-plane scattering problems for A∪Cε and B∪Cε both exist and are original-admissible. No equality of their far fields is asserted.

## B. Exact optimization scope

J has no positive global minimum over the allowed common-component class. It also has no positive local minimum in the topology generated by L¹ convergence of common-obstacle indicators together with C^m(S²) convergence, for every finite m, of BOTH complete physical far fields f_(A∪C), f_(B∪C). This topology permits a new small component. This does not exclude a positive local minimum for fixed-topology C∞ normal-graph variations, and does not assert Hausdorff-closeness of a remote ball insertion.

## C. Zero infimum using only finite disjoint-ball additions, retaining any prescribed C₀

Given ANY allowed C₀, there exist finite radii R₁<R₂ with B∪C₀ strictly inside B_R₁(0), and a sequence of positive-radius open balls P_j with pairwise disjoint closures contained in W={R₁<|x|<R₂}, such that their union has full measure in W. Every finite prefix

    C_n=C₀∪P₁∪...∪P_n

is allowed. For X=A and X=B, let U_n^X be the actual total field for X∪C_n, extended by zero through all its solids. Then, on every fixed ball in R³,

    U_n^X → U_* strongly in H¹,
    U_*=0 for |x|<R₂,
    U_*=U_(B_R₂(0)) for |x|>R₂.

In particular G_Cn→0 in C^m(∂B) for every finite m, J(C_n)→0, and both complete far fields converge in C^m(S²) to that of B_R₂(0). The actual shell mass ∫Ω|U_n^A|² tends to zero. All signed wall sources are retained: (Δ+k²)U_n^X converges strongly in H^{-1}_loc to the nonzero distribution (∂ν U_(B_R₂))δ_(∂B_R₂).

Consequently the infimum of J over FINITE disjoint-ball additions in this one bounded annulus is zero, with the entire old C₀ preserved. The finite prefixes need not decrease J one ball at a time. If none has zero residual, there is a subsequence of finite prefixes with at least a factor-two decrease between consecutive selected prefixes. No uniform bound on the number or radii of balls needed for one such batch is asserted.

The closures converge in Hausdorff distance to cl(C₀)∪cl(W). This limiting common solid disconnects the exterior and is not allowed. Filling the bounded fluid cavities of either limiting full obstacle yields the SAME ball B_R₂. Component count diverges and the minimum added radius, hence the reach of the whole boundary, tends to zero. Thus this zero-infimum statement does not construct an admissible distinct endpoint.

## D. Strict actual descent can have a positive limit even with bounded support

For every allowed C₀ with J₀>0 and every 0<η<J₀, there is a bounded open ball W₀ whose closure is separated from B∪C₀ and an infinite sequence of positive-radius balls P_n⊂W₀ with pairwise disjoint closures such that every C_n=C₀∪P₁∪...∪P_n is allowed and

    J₀-η < J(C_n) < J(C_(n-1)),
    lim J(C_n) ≥ J₀-η >0.

The centers can converge to a single point c* in W₀ while every other added sphere is isolated. The old-wall traces G_Cn and both complete far fields can simultaneously be made Cauchy in every C^m norm. This statement concerns the actual self-consistent z_Cn and v_Cn, including the changed adjoint B trace at every step.

One can also arrange that at the time of insertion the actual maximum normal derivative on the new sphere tends to infinity. Its radius and boundary reach tend to zero. The closure of the infinite union has infinitely many isolated sphere boundary components accumulating at c*, so it is not a compact C¹ boundary. These are actual finite physical sequences, not counterpairs or uniform moving-domain estimates.

## E. Rate and admissibility boundary of the conservative insertion rule

For any sequence of actual insertions satisfying (A1) at each current background, put a_n=ε_n/R_n<1/6. If Σa_n<∞, then

    J_n ≥ J₀ exp(-6 Σ_(j<n) a_j)>0.

If Σa_n=∞ and the upper bound in (A1) holds throughout, then J_n→0. Neither alternative supplies the existence of a uniformly controlled sequence: the admissible ε thresholds depend on the complete current background. In a fixed bounded region, infinitely many disjoint-ball additions cannot preserve a positive lower bound for boundary reach, nor for pairwise component separation. A finite number of the conservative steps (A1) keeps J strictly positive. Nonconservative finite insertions, subsequent merging/reshaping, and an isolated exact zero are not excluded by these facts.

## Exact result grade and limits

This is a supporting physical control theorem in the stated nested-shell construction subclass, not a reduction of arbitrary competing obstacles. Common-ball descent for a different whole target-trace functional and source-retaining shielding limits are antecedents. The present statements concern the complete projected NORMAL response, arbitrary retained old C₀, an additive finite-ball-only approximation class, and the two explicitly different endpoint tests above. The exact old matching interface says J=0 would yield a same-data pair, but no such finite zero is constructed here. Original full-class uniqueness/counterpair alternative remains UNRESOLVED; original formalization NOT_COVERED.


---
# FROZEN DEPENDENCY: OLD continuation002 complete carrying proof and its complete parent appendices

# Complete new proof: physical insertion and its endpoint tests

This proof proves exactly S(A-E). No verdict is a premise. k,d and the coefficient-one p are fixed from the start; there is no normalization of incidence. The old exact shell matching/adjoint foundations and the complete fixed-sphere outgoing form are included as appendices in P.md. The new argument below treats arbitrary retained common C and the finite-ball additive class. It does not assume a smooth path of equal-data pairs.

## 1. Fixed physical foundations and conventions

Write Γ_B=∂B, D=B∪C, L=Δ+k². The outgoing fundamental solution is Φ(x,y)=exp(ik|x-y|)/(4π|x-y|), so LΦ=-δ_y. The full exterior Dirichlet Green function is

    G_D(x,y)=Φ(x,y)+H_D(x,y),

where H_D(·,y) is the actual outgoing correction with boundary value -Φ(·,y) on ALL of ∂D. It is symmetric in x,y by the outgoing bilinear Green identity. The Dirichlet solution operator E_D maps a complete boundary value to its unique outgoing solution. It is continuous between the usual Sobolev boundary spaces and local exterior solution spaces; on disjoint smooth sets its kernels and all their derivatives are smooth. These standard fixed-domain facts are reconstructed in the appended outgoing foundations; none asserts a uniform inverse for moving geometry.

With normals from solid to fluid, Green representation for a homogeneous outgoing field w is

    w(x)=∫∂D [w(y)∂ν_y Φ(x,y)-Φ(x,y)∂ν_y w(y)]dS_y.

Using the full zero-boundary G_D instead gives w(x)=∫∂D w(y)∂ν_y G_D(x,y)dS_y. Thus for the actual v with B value bar z and C value0,

    v(c)=∫Γ_B bar z(y)∂ν_y G_D(y,c)dS_y.                 (1.1)

The complete mixed reciprocity identity with U=p+s, including the contribution of p at infinity, is

    4πv∞(-d)=∫∂D v∂ν U = ∫Γ_B bar z G = ||z||²=2J.    (1.2)

Here Q is the fixed Hermitian orthogonal projection onto the orthogonal complement of the FULL N(E), so ∫bar z G=||z||². The C integral is zero because v has zero C value, not because its normal derivative or U's C source is deleted. A direct check of the sign is the free kernel: Φ(x,c)∞(-d)=exp(ik d·c)/(4π), consistent with the solid-outward convention. The full derivation of (1.2), with the actual field and all boundaries, is in the appended phase061 dependency. No stationarity is needed anywhere in this proof.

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

## 4. Optimization topology: proof of B

At any C with J>0, fix ONE sufficiently remote finite c as in section3, and let ε→0 through positive radii satisfying A. Every resulting Cε is allowed and has strictly smaller J. Its indicator differs from that of C by a set of volume 4πε³/3. By section2, both actual complete far fields converge in each C^m norm. Thus Cε→C in the explicitly stated topology generated by these quantities. A positive local minimum in that topology, or a positive global minimum, is impossible. The added component is far from C, so closure Hausdorff convergence generally fails; no fixed-topology normal graph represents these additions. Nothing here supplies a negative fixed-topology Hessian direction.

## 5. A finite-ball packing with zero residual infimum

### 5.1 Choosing an actual nonresonant interior cavity

Fix any allowed C₀. For X=A,B put D_X=X∪C₀. For R larger than a fixed enclosing radius, Ω_X(R)=B_R\cl D_X is a bounded connected smooth domain. Connectedness follows by rerouting any exterior path that leaves B_R through a free annular collar between the old enclosing ball and S_R. Its Dirichlet eigenvalues λ_j^X(R), counted with multiplicity, are strictly decreasing functions of R in the sense λ_j(R')<λ_j(R) when R'>R.

Here is the strictness argument, including multiplicity. Monotonicity follows by zero extension/min-max. If λ_j(R')=λ_j(R)=λ, zero extend the span of the first j eigenfunctions of the smaller domain into the larger. Its Rayleigh quotients are at most λ. The larger eigenspaces with eigenvalues <λ have dimension at most j-1, so choose a nonzero vector in that j-dimensional span orthogonal to them. Spectral expansion in the larger domain forces its quotient to be ≥λ, and equality forces it to be a λ-eigenfunction there. But it vanishes on the open outer annulus. Connectedness and unique continuation make it zero, a contradiction. Thus for each j the equation λ_j^X(R)=k² has at most one solution. The union of the bad radii for the two X and all j is countable. Choose R₁ outside it and larger than both old solids, and any R₂>R₁. This is a choice of construction geometry, not an imposed spectral restriction on the original target.

### 5.2 Packing the fixed annulus by actual separated balls

Let W={R₁<|x|<R₂}. Every bounded nonempty open set V contains finitely many closed grid cubes of one sufficiently small mesh, with disjoint interiors, closures inside V, and total volume at least |V|/2. This follows from exhaustion by compact subsets and the convergence in measure of inner grid approximations. In each cube of side l put a ball of radius l/4 at its center. The closures of these balls are strictly separated, including across neighboring cubes. Their total volume is π/48 times the cube volume, hence at least π|V|/96.

Remove these finitely many closed balls and repeat in the remaining open set. At batch n the remaining measure is at most (1-π/96)^n|W|. Enumerate the balls batch by batch. Their closures are pairwise disjoint, individually strictly inside W, and their union fills W up to a null set. Every finite prefix is allowed by section3. The union is dense in W because a nonempty open uncovered region would have positive measure. Increasing finite unions of the closures therefore converge in Hausdorff distance to cl W, by compactness (a finite subcover of any fixed-radius neighborhoods of the dense union suffices).

### 5.3 Actual outgoing variational convergence with a proved uniform inverse

Fix T>R₂. All total fields below are extended by zero through their sound-soft solids. On H=H¹(B_T) use the outgoing exterior-sphere DtN operator T_k and the bounded form

    a(u,w)=∫_(B_T)(∇u·∇bar w-k²u bar w)
                       -〈T_k tr u,tr w〉_(S_T).

The common plane load is ℓ(w)=〈∂r p-T_k p,tr w〉_(S_T). This exact outer boundary equation applies to the TOTAL field; only U-p is outgoing. Let T₀ be the zero-frequency exterior DtN operator with degree-l eigenvalue -(l+1)/T. The form

    a₀(u,w)=∫∇u·∇bar w-〈T₀tr u,tr w〉

is coercive on H. For example failure of coercivity plus the gradient term would give a nonzero constant with vanishing sphere trace, impossible. Equivalently use Poincaré with boundary mean and the positive l=0 sphere term. The full spherical-wave estimate T_k-T₀ has eigenvalues O(1/l), so a-a₀ is a compact operator H→H*. The volume term is compact by Rellich; the boundary difference is compact by its order -1 and the trace map. The exact Hankel/DtN foundation, with the whole angular series and outgoing uniqueness, is supplied in the appended phase037 F. No high-frequency or angular cutoff is being assumed.

For X=A,B define closed subspaces

    V_n^X={u∈H:u=0 a.e. on D_X∪P₁∪...∪P_n},
    V_∞^X={u∈H:u=0 a.e. on D_X∪W}.

V∞ is contained in every V_n. Any weak H¹ limit of u_n∈V_n lies in V∞: for every fixed ball P_j, all sufficiently late u_n vanish there, and the countable union has full measure in W. This proves both needed convergence properties of the actual spaces; no implicit capacity-to-collar inference is used.

Since W is an entire open annulus, the limiting space is the direct sum of H₀¹(Ω_X(R₁)) and the H¹ space on B_T\cl B_R₂ with zero trace at S_R₂, each zero extended to H. The limiting form is invertible: its interior part is nonresonant by section5.1; its outer part is exactly the exterior Dirichlet ball problem with an exact outgoing condition at S_T, whose homogeneous solution is zero. Coercive-plus-compact Fredholm theory then gives invertibility on V∞.

Each finite-n problem is also invertible by the same Fredholm decomposition and actual connected-exterior sound-soft uniqueness. We now PROVE that their inverse norms on V_n are uniformly bounded for all large n. If not, there are u_n∈V_n, ||u_n||_H=1, with

    sup_(w∈V_n,||w||=1)|a(u_n,w)|→0.

Pass to a weakly convergent subsequence u_n⇀u∞∈V∞. Testing against each fixed w∈V∞ gives a(u∞,w)=0, so u∞=0. Compactness of K=a-a₀ implies Ku_n→0 in H*. Testing with w=u_n now yields a₀(u_n,u_n)→0, contradicting coercivity and unit norm. This proves the uniform inverse without an assumed moving-domain resolvent estimate.

The actual total fields u_n solve a(u_n,w)=ℓ(w) for w∈V_n. Uniform boundedness and the same weak-limit argument give u_n⇀u∞, the unique limiting solution. Its inner component is zero because the load is only on S_T and the interior is nonresonant; its outer component is precisely the unit-plane scattering total field of B_R₂. Moreover u∞∈V_n for every n. Test the nth equation with e_n=u_n-u∞. The fixed continuous functionals ℓ and a(u∞,·) vanish on the weakly null sequence e_n in the limit; hence a(e_n,e_n)→0. Compactness of K and coercivity of a₀ imply ||e_n||_H→0. This is strong H¹ convergence, not merely convergence in measure of obstacles.

The same argument works for any T>R₂, or use the outgoing solution operator beyond one fixed sphere, proving the asserted local H¹ convergence throughout R³. On a fixed fluid collar of Γ_B, u_n^B solves the homogeneous PDE with homogeneous B trace and converges to zero in H¹. Boundary elliptic estimates with nested fixed collars give every higher Sobolev norm and then C^m convergence of its normal derivative on Γ_B. Since Q is fixed and finite-rank-complement smooth on smooth data, J(C_n)→0. For X=A the same strong H¹ limit is zero on the fixed shell Ω, so its shell mass tends to zero. A fixed sphere outside R₂ and ordinary boundary-to-far-field smoothness give full C^m(S²) far-field convergence for both X.

### 5.4 Source and endpoint accounting

For a smooth actual Dirichlet obstacle, zero extension of the total field satisfies, in distributions,

    L u_n^X=Σ_(all walls) (∂ν U_n^X)δ_wall.             (5.1)

Indeed Green integration on the fluid domain has outward fluid normal -ν; the zero trace removes the double-layer term and leaves the displayed positive solid-outward normal source. For a nonzero trace that term could not be removed. Strong H¹_loc convergence implies strong H^{-1}_loc convergence of L u_n^X, yielding the full limiting source (∂ν U_ballR₂)δ_S_R₂. This source is nonzero: vanishing of both value and normal derivative on the entire sphere would give U_ballR₂=0 in an exterior neighborhood by boundary Cauchy uniqueness, then everywhere by unique continuation, contradicting the fixed unit plane plus outgoing condition.

No individual signed source is set to zero by moments. In the limit the distributed ball-wall sources produce the remaining outer layer. The limiting obstacle C₀∪W has a nonempty bounded fluid region inside R₁, separated from infinity by W. Its exterior and those of the limiting full solids are disconnected. Filling all bounded fluid regions gives the same closed ball of radius R₂ for either full obstacle. Added balls remain distinct components at every finite stage; infinitely many positive volumes in a bounded set force their radii to approach zero along a subsequence, so the prefix minimum radius tends to zero. The reach of the whole smooth boundary is no larger than any added sphere's radius (its center has many equally nearest points on that sphere). Thus there is no uniform positive reach or finite component bound.

The zero-infimum conclusion follows for this finite-ball class. If every prefix J is positive, convergence to zero lets us inductively choose n_(j+1)>n_j with J(C_n_(j+1))≤J(C_n_j)/2. This selection proves a finite-batch descent, not an effective bound on its ball count and not descent at each intermediate prefix. If a finite prefix happens to have J=0, the exact old matching interface would supply a pair; this proof neither locates nor asserts such a prefix. This completes C.

## 6. An actual strictly decreasing path with positive limiting cost

We prove D constructively with radii chosen by genuine continuity estimates at each finite physical geometry. Begin with C₀, J₀>0. By (3.1), choose a remote point c* and a small closed neighborhood W̄₀ disjoint from all old solids on which

    Re(U₀v₀)≥2m>0,   |U₀|≥2u*>0.

Shrink W₀ if needed. Choose a unit vector e and a>0 so all c_n=c*+a2^{-n}e lie well inside W₀. Radii satisfying ε_n<a2^{-n}/16 give disjoint closures for all these balls. Their only possible center accumulation is c*.

Suppose the first n-1 balls have been chosen and put U=U_(C_(n-1)), v=v_(C_(n-1)). We will preserve positive product and nonzero U at ALL remaining centers. The compact set

    K_n={c*}∪{c_j:j>n}

is separated from the current solids and from c_n. At this fixed background, insertion at c_n has the exact expansion (2.5), now with a center-dependent finite O(ε²) constant. If Re(U(c_n)v(c_n))≥m, sufficiently small positive ε yields strict decrease, and the decrease tends to zero with ε.

It is essential to check the SELF-CONSISTENT adjoint after insertion. Let δz=Q(G_new-G_old), which tends to zero in every C^m on B by section2. First solve on the OLD domain the outgoing problem with B trace bar z_new and old C trace0. Its solution is

    vhat=v_old+E_D[bar(δz) on B, 0 on old C].

Then impose zero on the new sphere by exactly the same scaled Green single-layer solve (2.1), with vhat in place of U. This gives the unique actual v_new. Both terms tend to zero on K_n, with all fixed derivatives. In particular

    ||U_new-U_old||_(C⁰(K_n))+
    ||v_new-v_old||_(C⁰(K_n))→0.                         (6.1)

This explicitly retains the changed B trace; holding the old z fixed would not prove D.

Choose a summable sequence σ_n>0 so small that if the cumulative changes in both U and v at any point of W̄₀ are bounded by Σσ_n, then |U|≥u* and Re(Uv)≥m there. Such a bound follows from

    |Uv-U₀v₀|≤|U-U₀||v₀|+|U₀||v-v₀|+|U-U₀||v-v₀|,

using finite bounds on U₀,v₀ on W̄₀. At step n choose ε_n small enough that (6.1) is ≤σ_n, its radius obeys the separation rule, and

    0<J(C_(n-1))-J(C_n)<η2^{-n-1}.                      (6.2)

For c_n, the bounds required to start this step were preserved at every preceding step because c_n∈K_j for j<n. Thus induction is valid; no future-domain value is being assumed. We can additionally require ||G_new-G_old||_{C^m(B)} and the C^m differences of BOTH actual complete far fields to be at most 2^{-n} for every m≤n. These are finitely many conditions at the nth step, all attainable by reducing ε_n. Therefore every fixed-m sequence is Cauchy. Summing (6.2) gives J_n>J₀-η and strict descent, hence a positive limiting residual.

Finally apply (2.6) at this current background. Its constant may be large but is finite. Reduce ε_n further so the O_c(1) remainder is at most u*/(2ε_n). Since |U(c_n)|≥u*, the actual normal derivative on the newly inserted sphere has modulus at least u*/(2ε_n) at that stage. The radii tend to zero, so these maxima diverge. This reduction preserves every preceding inequality. All fields remain genuine physical solutions, not MFS fits or point sources.

The limiting closure has each sphere as an isolated boundary component, with infinitely many such components accumulating at c*. If it were a compact C¹ boundary, it would be a compact manifold. A manifold is locally connected and its connected components are open; compactness then implies finitely many components, contradicting these isolated spheres. Equivalently a single boundary chart at c* cannot contain infinitely many entire separated spheres accumulating at its center. This is a precise failed admissibility condition, while all finite prefixes are allowed. D is proved.

## 7. Rate, geometric cost, and what has not been constructed

Iterating the lower bound in (A1) and using log(1-3a)≥-6a for 0≤a<1/6 gives

    J_n≥J₀∏_(j<n)(1-3a_j)≥J₀ exp(-6Σ_(j<n)a_j).

The upper bound gives J_n≤J₀∏(1-a_j)≤J₀ exp(-Σa_j). These prove E's alternatives. The constants selecting a permitted ε depend on the whole CURRENT background, its inverse and its positive residual. The proof gives no lower bound on ε/R and cannot force Σa_j=∞ under a specified geometric budget.

If all added balls lie in a fixed bounded container and the whole boundary has reach≥r*>0, each added radius is at least r*. Disjoint volume then bounds their number by |container|/(4πr*³/3). If instead a positive pairwise component separation is imposed, center packing in the bounded container likewise permits only finitely many balls. Thus an infinite additive scheme cannot preserve either condition. The conservative finite scheme keeps J positive by (A1). The annular packing in C does yield arbitrary accuracy by finite batches, but explicitly loses component count/reach and closes the exterior in its limit. D supplies a separate actual bounded-support strict-descent sequence with positive limiting cost, even while old B traces and both output far fields remain bounded and Cauchy.

Neither construction supplies a finite-component nonlinear wall repair, a uniform inverse in a controlled admissible family, or an attained distinct zero. The absence of such an implication is not a proof of nonattainment for other controls. The old exact interface would still turn any actual zero into the desired special physical pair; it is not an all-class reduction. No statement here proves full-class uniqueness.

## 8. Hostile checks and dependency/contribution boundary

1. The backward coefficient is the actual nonzero residual identity (1.2), not an arbitrary complex phase chosen for the adjoint. The sign in (2.5) uses the solid-outward Green derivative and J=||z||²/2.
2. Both A and B physical problems are solved separately after each insertion. Nothing is continued through B or a common solid. Every old C component and its response remain.
3. The shell eigenspace and Q are fixed and complete throughout; projection is not silently varied or replaced by finite mode tests.
4. A bounded smooth Dirichlet obstacle has finitely many boundary components; every finite constructed geometry does. Infinite unions are used only for limits with explicitly failed original admissibility.
5. Section5 does not obtain resolvent convergence merely from volume convergence: its nested spaces, fixed limiting nonresonance, compact outgoing form and normalized approximate-null contradiction are the required proof.
6. Section6 is not the same sequence as section5. It proves that strict descent does not imply zero; section5 proves that the additive class nevertheless has zero infimum. There is no contradiction.
7. Phase036's different target-trace objective already had a common-ball descent argument; phase037 had a nonresonant apertured shielding limit. Those principles, classical single-layer theory, min-max, unique continuation and compact-form convergence are antecedents, not claimed discoveries. The new use is the full projected normal-response objective for arbitrary retained C and the finite-disjoint-ball-only class with the two precise endpoint outcomes.
8. Daners, 'Dirichlet problems on varying domains', JDE188(2003)591–624, DOI10.1016/S0022-0396(02)00105-5: Definition1.1 imposes weak-limit closure of zero-extended H₀¹ spaces and strong recovery; Theorem3.3 (1)-(3), under its real elliptic operator framework and common resolvent point, equates that convergence PLUS a uniform L² resolvent bound with strong H¹ resolvent convergence. Definitions, Theorem3.1 proof and Section9 proof through Corollary9.5 were read. Its exact operator framework is not imported for the complex outgoing DtN problem. Section5 proves the needed version directly, including uniform inverse; the reference is contextual only.

All calculations are exact analytical arguments. No finite numerical residual, optimizer or executable arithmetic certificate is used as proof. Original formalization remains NOT_COVERED. The first unproved terminal arrow is an exact legal zero within a controlled finite-component class, or a full-class uniqueness argument; the presented descent and zero infimum do not supply it.


# Carrying dependency appendix A: exact prior phase062 I-III statement/proof

Only its complete physical scattering, shell matching, mixed-reciprocity and scaled-layer arguments are used above. The other old results are not new submissions. Historical editorial correction: I-Q, not Q, is finite rank; the needed estimate uses ||Qw||<=||w||. No verdict is a premise. The exact original text follows.

# Complete scoped statement: self-consistent stationary Hessian tests and an actual degeneration test

Fix the original k>0 and d in S2 FIRST, and p(x)=exp(ik x dot d) with coefficient one. Let A,B,C be nonempty bounded open obstacles in R3 with one-sided C-infinity boundaries, closure(A) compactly contained in B and closure(C) disjoint from closure(B). Assume Omega=B minus closure(A) is connected and smooth, and the exteriors of A, B, C, A union C and B union C are connected. No connectedness of any obstacle or boundary is assumed. Let E be the COMPLETE complex Dirichlet eigenspace at k^2 on Omega, N(E) its outer normal-trace image on Gamma_B, and Q the L2(Gamma_B;C) orthogonal projection onto N(E)^perp. A,B,E,N(E),Q remain fixed as C moves.

Let U=U_(B union C)=p+s be the ACTUAL sound-soft field, with outgoing scattered part s and total trace zero on EVERY boundary component. Put G=partial_nuB U, z=QG, J(C)=||z||^2/2. All normals point from solid into fluid. Let v be the ACTUAL outgoing homogeneous solution with boundary traces conjugate(z) on B and zero on C. Write g=partial_nuC U and q=partial_nuC v. All operators below include the entire B/C geometry and every interaction. Controls are real smooth normal graphs on C, realized by ambient diffeomorphisms fixing A,B and infinity. At a stationary C, H_C(rho) denotes the complete second derivative of J along that graph, including the positive squared first-response term.

## I. Regular zeros force an actual stationary saddle

Suppose z!=0 and J is stationary under EVERY real smooth C normal control. If x0 in Gamma_C satisfies g(x0)=0 and the surface differential of (Re g,Im g) is invertible at x0, then EVERY neighborhood of x0 contains a real smooth compactly supported rho for which H_C(rho)<0. One such fixed rho gives J(C_t)<J(C) for every sufficiently small t!=0 of either sign, with actual original-admissible C_t and the same unit incident plane.

Consequently a nonzero stationary configuration with nonnegative complete Hessian in every real direction has no such regular zero of g. No assertion that regular zeros must exist, or that degenerate zeros obey this conclusion, is made.

## II. A complete contour inequality inside a surviving phase-locked band

Continue to assume z!=0 and full stationarity. Suppose a connected closed smooth curve Gamma in Gamma_C has an annular neighborhood V where g!=0, a smooth real phase theta with g=R exp(i theta), R>0, and theta:V -> (theta0-a,theta0+a) has connected compact regular level curves with Gamma={theta=theta0}. Suppose the actual q on V has q=i beta(theta) conjugate(g), where beta is real smooth and beta'>=0. These are the surviving local phase-lock hypotheses; no such actual stationary band is asserted to exist.

Let kappa=|grad_GammaC theta| on Gamma. Let K_BC(y,x) be the full outgoing Dirichlet-to-normal kernel from C to B with zero B data, and F_C(omega,x) the full outgoing far-field kernel for the same boundary solve, with the exp(ikr)/r normalization. For real a in C-infinity(Gamma) define

    (K_Gamma a)(y)=integral_Gamma K_BC(y,x) a(x)/kappa(x) ds_x,
    (F_Gamma a)(omega)=integral_Gamma F_C(omega,x) a(x)/kappa(x) ds_x.

Use gradient-flow coordinates (s,t) on V, where s is arclength on Gamma and t=theta-theta0. Fix a nonnegative real chi in C_c^infinity((-1,1)) with integral chi=1. For small delta>0 set

    rho_delta(s,t)=a(s) chi(t/delta)/(delta R(s,t)),

and extend by zero outside V. Each rho_delta is a genuine finite smooth real direction. Then the COMPLETE objective Hessian has the exact limit

    lim_(delta->0) H_C(rho_delta)
       = ||Q K_Gamma a||_L2(B)^2
         + beta'(theta0)/pi * ||a||_L2(Gamma)^2
         - 2 k beta(theta0) ||F_Gamma a||_L2(S2)^2.          (L)

All other boundary/source/radiation terms are retained in the two full kernels. In particular the imaginary DtN term is not discarded. If the right side is negative for one real smooth a, a fixed sufficiently small delta yields an actual admissible strict descent for every sufficiently small nonzero graph parameter of both signs. Therefore a stationary configuration with nonnegative full Hessian must satisfy (L)>=0 for every such contour and every real a.

Equivalently, on the REAL Hilbert space L2(Gamma),

    beta'(theta0)/pi >= sup spectrum
        [2 k beta(theta0) F_Gamma^* F_Gamma - K_Gamma^* Q K_Gamma],

where adjoints are real Hilbert adjoints. This is a necessary global-kernel test, not a sufficiency theorem for the full Hessian. For beta(theta0)<=0 it supplies no new obstruction beyond beta'>=0. No line-supported deformation or limiting obstacle is asserted to be admissible.

## III. An actual shell family with vanishing relative derivatives but no stationary small-sphere seed

There is a concrete instance of the exact shell system above with a positive residual limit and the following properties. Set a0=1/k, b0=a0+pi/k, A=B_(a0)(0), B=B_(b0)(0). Then E is exactly span{sin(k(r-a0))/r}, N(E) is the constant B traces and Q removes precisely those constants. For the ACTUAL field of B alone let G0=partial_nuB U_B, z0=QG0 and J0=||z0||^2/2. Then J0>0.

There are a compact angular patch K subset S2 with nonempty interior and -d not in K, R0>0, epsilon0>0 and c0>0 such that for EVERY omega in K, R>=R0 and 0<epsilon<epsilon0, the actual objective at C=B_epsilon(R omega) obeys

    |partial_epsilon J|^2
      + |partial_R J/[epsilon k(1+d dot omega)]|^2 >= c0/R^2.   (R)

Thus this complete physical family has NO exact stationary point for all real C-shape directions: radius and radial-center variations cannot both vanish. This excludes only the displayed attempted seed family, not arbitrary C or an original pair.

Nevertheless fix any one c=R omega from this set. For smooth real h in a sufficiently small C^(6,1/2)(S2) ball, let K_h have radial boundary (1+h(eta))eta and C_(epsilon,h)=c+epsilon K_h. The actual scalar objective, pulled back to this reference graph, has a C2 extension on that Banach ball and

    ||J(epsilon,.)-J0||_C2 <= C epsilon.                    (D)

Here the C2 norm includes the function, first derivative and second derivative operator norms on the fixed reference space. All smooth h give actual original-admissible obstacles. Therefore actual objective values approach positive J0 while all unit-reference first and second derivatives vanish uniformly. This is NOT exact stationarity or Hessian nonnegativity at a positive epsilon. Physical control size is epsilon times reference size, reach/component volume collapse, and the limiting original pair A,B has positive mismatch. Fixed support and positive B/C separation do not prevent this failure of a derivative-to-endpoint inference.

## Exact scope

These are supporting physical tests of mechanism P. A regular-zero saddle, a contour inequality, an actual failed stationary seed and a degenerate chart limit do not prove that every nonzero stationary residual is unstable, do not establish or exclude a positive-residual local minimum in general, and do not provide controlled descent to an exact whole zero boundary. The complete original uniqueness/counterpair alternative remains UNRESOLVED. No original formalization or original-scope terminal audit is claimed.


# Complete new proof, with old and new steps separated

The exact complete preceding A-E statement/proof is appended to P.md as dependency D. Its direct scattering, smooth response, whole DtN, phase-symbol descent and shell interface are used with their exact hypotheses and proofs. No verifier verdict is a premise. This core supplies the new regular-zero argument, the contour limit including all lower terms, and the actual self-consistent degeneration test.

## 1. Fixed physical notation and the reused identities

Let Y=L2(Gamma_B;C) as a real Hilbert space. For a real smooth rho, the actual Eulerian first response w is outgoing, w|B=0, w|C=-rho g, and T rho=partial_nuB w. At stationarity the exact identities of D give

    Re(gq)=0 on C,
    H_C(rho)=||Q T rho||^2+2 Re integral_C rho q Lambda_CC(rho g).  (1)

The full outgoing Lambda uses solid-outward normals. It is bilinearly symmetric; its real kernel K_R has local singularity 1/(2pi dist(x,y)^3) with remainder O(dist^-2(1+|log dist|)); its imaginary kernel K_I is real smooth symmetric. With F_C the full far-field map for Dirichlet data on C and zero B data, Green's identity gives

    integral_C conjugate(f) K_I f = k ||F_C f||^2.              (2)

The cross DtN K_BC is smooth on B times C. For completeness, the symmetry identifies K_I=(Lambda-Lambda^*)/(2i), so (2) is the sesquilinear radiation identity, not cancellation of an outgoing/outgoing bilinear infinity term. All formulas apply to smooth inputs, which suffice below.

Where g!=0 write g=R exp(i theta), q=i b conjugate(g), b real. The full Hessian principal-symbol test D(E), including ||QT rho||^2, says that nonnegativity in all local real directions requires db=lambda dtheta, lambda>=0 wherever dtheta!=0. If that fails there is one fixed finite smooth direction with a negative complete Hessian. The proof and all exact source terms of this reused assertion are supplied in D, not asserted anew from a summary.

## 2. Regular zero: smooth division and the physical contradiction

At the regular zero use (x,y)=(Re g,Im g) as a smooth surface chart. Write q=q1+i q2. Equation (1) says x q1-y q2=0. Setting x=0 shows q2(0,y)=0, including y=0 by continuity. Thus

    q2(x,y)=x b(x,y),  b(x,y)=integral_0^1 partial_x q2(t x,y)dt,

with b real smooth on the whole chart. The equation gives q1=y b for x!=0 and then everywhere. Therefore q=i b conjugate(g), including at the zero.

If every real control supported in some neighborhood had nonnegative Hessian, D(E) on its punctured coordinate disk would give db=lambda darg(x+i y). On each radial segment the phase differential is zero, hence b is constant there. Its continuity at the origin makes all these constants equal. Thus b is constant on an open patch.

The actual field v-i b0 conjugate(U) now has zero Cauchy data on that patch. The local zero extension has neither a value-jump nor a normal-jump source. It solves Helmholtz distributionally in a small full neighborhood, hence is analytic and zero there. Unique continuation in the actual connected exterior gives v=i b0 conjugate(U) throughout that exterior. If b0!=0 this contradicts v=O(1/r) and U=unit plane+O(1/r). If b0=0 it gives v=0 and its B trace gives z=0. Both contradict z!=0. This proves I. The C2 actual shape expansion at a fixed negative direction gives the asserted two-sided strict decrease. No continuation through an entire solid is assumed.

## 3. Exact quadratic kernel in a phase band

On V set f=rho R, so rho g=f exp(i theta). Expanding the second term of (1), then symmetrizing by bilinear symmetry, yields its real-kernel part

    H_R=integral_VxV (b(y)-b(x)) sin(theta(y)-theta(x))
                        f(x) f(y) K_R(x,y) dS_x dS_y,        (3)

and its imaginary-kernel part

    H_I=-integral_VxV (b(x)+b(y)) cos(theta(y)-theta(x))
                        f(x) f(y) K_I(x,y) dS_x dS_y.        (4)

There is no hidden diagonal multiplication in (3). Indeed the exact real symmetric operator in D(E2) is the double-commutator

    M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v,

where g=u+i v and Rop has kernel K_R. It has order -1. Multiplying its off-diagonal order-one kernel by the numerator in (3), which vanishes to second order on the diagonal, gives an integrable kernel of order |x-y|^-1. Possible diagonal ambiguities of the original order-one distribution are killed by this second-order zero; alternatively two operators of order -1 with the same off-diagonal kernel differ by an operator supported on the diagonal, which must be a differential operator and is zero at negative order. Thus (3) is the complete form. Formula (4) is an ordinary smooth-kernel integral.

## 4. The contour limit with uniform local remainders

Let s parametrize Gamma by arclength and t=theta-theta0 be the gradient-flow coordinate. Compactness and regularity give a smooth annular chart with area j(s,t)dsdt and j(s,0)=1/kappa(s). The coordinate tangents are orthogonal on Gamma, with metric diag(1,kappa^-2). The connected-level assumption and db parallel dtheta give b=beta(theta) consistently on this band.

For f_delta=delta^-1 chi(t/delta)a(s), the distributions f_delta dS converge to a(s)ds/kappa(s). Since K_BC and F_C are smooth, this convergence holds after applying them in every output derivative norm. Hence the first term of (1) tends to ||QK_Gamma a||^2; the factor exp(i theta0) is a scalar unit phase and Q is complex linear. Equation (4) and (2) give the limit -2k beta(theta0)||F_Gamma a||^2.

We calculate (3). Outside any fixed thin diagonal strip |s'-s|<eta the kernel is bounded, its numerator is O(delta^2), and the total variation of f_delta dS is uniformly bounded. That part tends to zero. Inside the strip put u=s'-s and Delta=t'-t. Uniformly for |t|,|t'|<=delta,

    (beta(theta0+t')-beta(theta0+t)) sin(Delta)
       =beta'(theta0) Delta^2+O(delta Delta^2).

The exact chart distance differs relatively from

    r0=(u^2+Delta^2/kappa(s)^2)^(1/2)

by O(|u|+delta), after reducing eta if necessary. The area factors differ from kappa(s)^-2 by O(|u|+delta), and a(s')=a(s)+O(|u|). The leading integral in u is

    integral_R Delta^2/[2pi(u^2+Delta^2/kappa^2)^(3/2)]du=kappa^2/pi   (Delta!=0). (5)

Truncating at eta gives an error O(Delta^2/eta^2). The errors with a factor |u| or delta have u-integrals bounded by C(delta+delta^2(1+|log delta|)). The order-zero remainder in K_R, after its Delta^2 numerator, has u-integral bounded by C |Delta|(1+|log|Delta||), hence by C delta(1+|log delta|). These bounds are uniform over the compact curve and integrable against the normalized absolute chi factors.

Rescale t=delta alpha, t'=delta beta. For alpha!=beta, (5), multiplied by the two area factors kappa^-2, tends to 1/pi. The exceptional diagonal alpha=beta has measure zero. The integrals are uniformly bounded, so dominated convergence applies; integral chi=1 supplies a factor one. Patching finitely many arclength charts, with a partition of unity in the first curve variable, gives

    H_R(rho_delta) -> beta'(theta0)/pi integral_Gamma a^2 ds.

Together with the already computed complete cross and radiation terms this proves (L). This calculation retains every lower term: the real lower-order terms vanish with explicit bounds in this particular limit; the smooth imaginary/radiation and B-response terms survive.

If the limiting form is negative, choose one finite delta at which the complete Hessian is negative. The fixed-direction physical C2 expansion proves actual two-sided descent, as in section2. The operators K_Gamma and F_Gamma are bounded smoothing maps from the real L2 curve space into their output spaces. Their real-adjoint compositions are compact self-adjoint. The quadratic inequality for all smooth real a extends by density to real L2 and is equivalent to the displayed spectral bound. This proves II. No independent choice of beta,z or N has been made; they are those of the given actual stationary system.

## 5. Concrete genuine shell projection and positive base residual

Choose A,B as in III. For phi with zero traces, put w(r,omega)=r phi(r,omega). Integration by parts at the two zero endpoints gives

    integral_Omega (|grad phi|^2-k^2|phi|^2)
      =integral_(a0,b0)xS2 (|w_r|^2-k^2|w|^2+r^-2|grad_S2 w|^2).

Wirtinger on an interval of length pi/k gives a nonnegative right side. Equality holds exactly when w=c sin(k(r-a0)) with c independent of omega. Every Dirichlet k^2 eigenfunction has equality, and this displayed function is an eigenfunction. Hence the full E and N(E) are exactly those stated, without ignoring angular modes.

The Legendre degree-one part of the coefficient-one plane incident on B is 3i j1(kr)P1(omega dot d). The outgoing radial correction satisfying its Dirichlet condition is -3i j1(kb0)h1(kr)/h1(kb0). The Wronskian j1 h1'-j1' h1=i/(kr)^2 gives the degree-one normal coefficient 3/[k b0^2 h1(kb0)]!=0. Here h1(t)=-(t+i)exp(it)/t^2 is nonzero for positive real t. Thus QG0!=0. This uses an exact projection of the complete physical solution, not a truncated field. Direct exterior uniqueness justifies its separated radial component. All coordinates use the given original k,d; no incoming amplitude is altered.

Let v0 be outgoing with whole B trace conjugate(z0). The Green representation and the bilinear identity with the outgoing scattered part U_B-p give

    4pi v0^infinity(-d)=integral_B conjugate(z0)G0=||z0||^2.   (6)

For clarity the representation formula for an outgoing v is integral_B[v partial_nu p-p partial_nu v] at observation -d, divided by 4pi. Replacing p by U_B in this boundary expression changes it by the vanishing outgoing/outgoing Wronskian. Since U_B=0 on B, the expression is precisely the integral in (6). Orthogonality of Q gives its last equality. It follows that the smooth far field of v0 is bounded away from zero on some compact angular patch K not containing -d and with alpha(omega)=k(1+d dot omega)>=alpha0>0. Choose the patch close to, but disjoint from, -d.

## 6. Exact scaled boundary equation and differentiable uniform bounds

Fix an enclosing ball for B. Its Dirichlet Green function is

    G_B(x,y)=Phi^+(x,y)+H_B(x,y),

where H_B is the outgoing correction with B trace -Phi^+(.,y). For y in a fixed-radius neighborhood of c=R omega, R large, that boundary trace and every fixed spatial derivative in y are O(R^-1) on B in every fixed smooth norm. The fixed combined-field inverse is bounded. Evaluating the resulting outgoing potential, or its fixed finite derivatives, at x near c supplies another O(R^-1). Thus H_B and its mixed fixed derivatives are O(R^-2) there, uniformly on K. Similarly K_B(.,c)=partial_nuB G_B(.,c), its first center derivative and any other finite center derivatives needed below are O(R^-1) in Y. These estimates retain the reflected field from B and use only its fixed direct-scattering inverse.

For the sphere C_epsilon, set its Green-single-layer density sigma(c+epsilon eta)=mu(eta)/epsilon. The exact pulled-back boundary operator is

    S_(epsilon,c)mu(xi)=integral_S2 [exp(ik epsilon|xi-eta|)/(4pi|xi-eta|)
                  +epsilon H_B(c+epsilon xi,c+epsilon eta)]mu(eta)dS_eta.

Solve S_(epsilon,c)mu=-U_B(c+epsilon xi). At epsilon=0 this is the Laplace single-layer S0. On spherical harmonics its eigenvalues are 1/(2l+1); hence it is an isomorphism H^-1/2 -> H^1/2, and S0 1=1. Taylor expansion of the kernel in epsilon is bounded on these spaces: the leading derivative is smooth and successive derivatives are weakly singular or smoother with uniform bounds. The smooth background term has the estimates above. Consequently ||S_(epsilon,c)-S0||=O(epsilon), uniformly in c. A Neumann-series inverse exists for all small epsilon, with uniform bounds and as many finite epsilon/center derivatives as used here. This is an actual full operator inverse in this restricted scaled problem, not a collocation inverse.

It follows, by differentiating the inverse identity, that

    mu=-U_B(c)1+epsilon mu1(epsilon,c),

where mu1 and its first epsilon and center derivatives, and higher derivatives needed for Taylor remainders, are uniformly bounded in H^-1/2. The field

    U_epsilon(x)=U_B(x)+epsilon integral_S2 G_B(x,c+epsilon eta)mu(eta)dS_eta

has zero whole B trace and zero whole C trace, and its scattered part is outgoing. Its constructed boundary equality is exact. Uniqueness identifies it with the actual physical solution. The B normal source and the induced C density are retained; no active exterior source is introduced.

Differentiating at the fixed B and Taylor expanding the smooth cross kernel yields

    G_epsilon=G0-4pi epsilon U_B(c)K_B(.,c)+epsilon^2 R_G(epsilon,c),
    ||R_G||_Y+||partial_epsilon R_G||_Y+||partial_R R_G||_Y <= C/R.   (7)

The bounds for the divided Taylor remainder follow from the uniform finite derivatives of the inverse just established; Taylor's integral remainder can be used at epsilon=0. Reciprocity of G_B and the Dirichlet representation of v0 give integral_B conjugate(z0)K_B(.,c)=v0(c). Hence, including the squared perturbation norm,

    J(epsilon,R,omega)=J0-4pi epsilon phi(R,omega)+epsilon^2 R_J,
    phi=Re(U_B(c)v0(c)),
    |R_J|+|partial_epsilon R_J|+|partial_R R_J| <= C/R.        (8)

The squared term is O(epsilon^2/R^2) and is included, not dropped. The actual residual is QG_epsilon throughout this calculation.

## 7. Radius/translation test excludes the proposed exact stationary seed

The complete differentiated far-field expansions give uniformly on K

    phi=R^-1 Re(exp(i alpha R)v0^infinity(omega))+O(R^-2),
    alpha^-1 partial_R phi=R^-1 Re(i exp(i alpha R)v0^infinity(omega))+O(R^-2).

The Euclidean norm of the two leading real entries equals |v0^infinity(omega)|/R. Since that amplitude and alpha are bounded below, for large R the norm is at least m/(2R) for one m>0. Differentiating (8) gives

    (partial_epsilon J, partial_R J/(epsilon alpha))
       =-4pi(phi,partial_R phi/alpha)+O(epsilon/R).

Choose epsilon0 uniformly small and R0 uniformly large. The triangle inequality supplies (R) with a fixed positive c0. Radius changes and center translations are actual admissible C variations at every positive epsilon, so their simultaneous vanishing is necessary for full stationarity. This proves the claimed exact failure of the specified seed family. No assertion about a different C geometry or a finite-distance exceptional stationary point is inferred.

## 8. Uniform reference-chart degeneration: actual fields, not an approximate pair

For h in a sufficiently small C^(6,1/2) ball, pull the last boundary equation from partial K_h to S2. Surface Jacobians and normals are included. The Laplace operator S_(0,h) is a small operator perturbation of S0 and remains invertible H^-1/2 -> H^1/2 after the standard pullback. Its first two shape derivatives are bounded uniformly: differentiating each weakly singular kernel introduces displacement differences h(x)x-h(y)y, which compensate its extra singular derivative, and the Jacobian derivatives are smooth bounded multipliers. A finite number of tangential derivatives controls these estimates; six Holder derivatives are more than needed. The same Taylor-kernel argument gives a C2 operator family in h with uniform bounds and a uniform inverse by the Neumann series. Differentiating A^-1 gives -A^-1 A' A^-1 and its second derivative, so all asserted inverse derivatives are controlled on this ball.

Let mu_h^eq solve the reference Laplace equation S_(0,h)mu_h^eq=1 and define Cap(K_h)=integral_(partial K_h)mu_h^eq dS, with Cap(S2)=4pi. This coefficient is C2 by the just established inverse and Jacobian formulas. The scaled actual solution gives

    G_(epsilon,h)=G0-epsilon Cap(K_h)U_B(c)K_B(.,c)+O_C2(h;Y)(epsilon^2).

The formula is exact up to an operator-norm Taylor remainder, not up to samples. Taking the fixed-Q squared norm proves (D). The Banach extension is used for derivative bounds; the obstacles claimed to belong to the original class use smooth h only.

At fixed c, J tends to positive J0 while these relative derivatives tend to zero. The physical graph velocity is epsilon h. The sphere's reach is epsilon, its curvature is epsilon^-1 and its volume is 4pi epsilon^3/3. A containing ball and positive B/C separation remain uniform, but a nondegenerate common-component shape chart does not. At positive epsilon the exact nonstationarity test in section7 still holds. At the limit C disappears; the remaining original A,B balls are admissible but their residual is positive. The chart second derivative at a nonstationary point is not an invariant semistability assertion. This proves exactly III, and not a level-2 stationary example or a legal zero endpoint.

## 9. Safe finite descent versus an unproved terminal iteration

For any fixed negative direction from I or II, extend rho nu_C to a smooth compactly supported vector field V in a tubular neighborhood disjoint from A,B. If |t| ||DV||_infinity<1/2, the proper map Id+tV is a global diffeomorphism fixing A,B and infinity. Its boundary is the specified normal graph. Thus topology, separation and all connected exteriors persist. On a smaller such interval the pulled-back boundary operator remains invertible with bound at most twice its base inverse norm, by the same inverse perturbation identity.

The actual J along this fixed direction is C3. If H_C(rho)=-h<0 and |J'''(t)|<=M on that interval, then stationarity and Taylor's formula give

    J(t)<=J(0)-h t^2/2+M|t|^3/6<=J(0)-h t^2/4

whenever |t|<=3h/(2M), with the M=0 case interpreted without this bound. The interval must also satisfy the geometric and inverse bounds just stated. These are finite, well-defined background-dependent bounds, not a numerical certificate of their values.

For the contour controls ||rho_delta||_C^m=O(delta^-m-1). Accordingly the diffeomorphism/Taylor bounds can degenerate as delta decreases. Normalizing controls to unit C^m cost scales their Hessian gain by O(delta^(2m+2)). No uniform iterative gain follows. III gives a separate actual geometric degeneration in which even all relative derivatives vanish at a positive residual.

Neither I nor II decides the remaining zero-free or degenerate-zero self-consistent system, and no simultaneous solution of its global inequalities has been constructed. No descent sequence with proved residual convergence and nondegenerate smooth endpoint has been supplied. These are the precise limits of the new supporting statements, not assumptions promoted to original completion.


---

# Dependency D: exact prior submitted A-E statement

# Localized real physical shape control through second order

This is a complete supporting statement for mechanism P, not the original uniqueness theorem or an original counterpair.

Fix the original k>0,d in S2 and p(x)=exp(ik x dot d), coefficient one. Let B,C be nonempty bounded open one-sided C-infinity obstacles with disjoint closures. Assume the exteriors of B, C and B union C are connected. No connectedness of the obstacles or their boundaries, symmetry, convexity, size or spectral-multiplicity restriction is imposed. Let Xi be ANY nonempty relatively open subset of Gamma_C=boundary C. All normals point out of the solid into the fluid.

For real rho in C_c^infinity(Xi), let C_(t,rho) be the obstacle with boundary x+t rho(x)nu_C(x), for all sufficiently small positive and negative t. It is realized by a smooth ambient diffeomorphism fixing B and infinity. Let U_t=p+s_t be the ACTUAL sound-soft solution for B union C_(t,rho), with outgoing s_t and zero total trace on ALL boundaries. Set

    G(t,rho)=partial_nuB U_t|Gamma_B,
    J1(rho)=d_t G(0,rho),
    J2(rho)=d_t^2 G(0,rho).

The derivatives are Eulerian on the fixed B and exist smoothly there. View Y=L2(Gamma_B;C) as a REAL Hilbert space with pairing Re integral conjugate(z)y.

**(A) Full real adjoint.** Put g=partial_nuC U_0. For z in Y let v_z be the outgoing homogeneous exterior Dirichlet solution with whole traces conjugate(z) on B and zero on C, interpreted by the L2 boundary solution. It is smooth near C; put q_z=partial_nuC v_z. Then

    <z,J1(rho)>_R = -integral_C rho Re(g q_z).

Thus z annihilates all J1(rho), rho supported in Xi, exactly when Re(g q_z)=0 on Xi. No division at zeros of g is intended.

**(B) A first-order annihilator cannot persist through every second physical response.** If z annihilates all J1(rho) and all J2(rho), rho in C_c^infinity(Xi;R), then z=0. Equivalently, every NONZERO first-order annihilator is detected by some actual second shape derivative supported in Xi. Consequently

    closure_R span {J1(rho),J2(rho):rho in C_c^infinity(Xi;R)} = Y.

For a first-order annihilator the exact quadratic formula is

    <z,J2(rho)>_R = 2 Re integral_C rho q_z Lambda_CC(rho g),

where Lambda_CC is the FULL outgoing Dirichlet-to-Neumann block on C with zero Dirichlet trace on B. Every interaction with B and all components of C is retained.

**(C) Projected and actual-family scope.** The same dense-real-span statement holds after orthogonal projection Q onto the complement of ANY finite-dimensional complex subspace N of smooth functions on Gamma_B. In every sufficiently small C-infinity normal-graph neighborhood of C, using controls supported in Xi, the closed real affine hull of the ACTUAL normal traces G is all Y (and its projection is QY). This is a statement about affine hulls and shape jets. It asserts neither density of the nonlinear attainable set, a two-sided quadratic cone, a bounded right inverse, quantitative correction, nor attained zero.

**(D) Exact physical consequence for a hypothetical nested ambiguity with a common obstacle.** Additionally let A be original-admissible, closure(A) compactly contained in B, Omega=B minus closure(A) connected and smooth, and assume A union C has connected exterior. Let E be the COMPLETE complex Dirichlet k^2 eigenspace on Omega, with no multiplicity bound, and N(E)={partial_nuB phi|Gamma_B:phi in E}. If the actual fields for A union C and B union C have identical complete complex far fields for the SAME fixed unit plane, then for EVERY Xi above there exists one real smooth rho supported in Xi such that, for ALL sufficiently small t!=0, the complete complex far fields of A union C_(t,rho) and B union C_(t,rho) differ. The projected normal mismatch leaves zero at first or second order in t. All old A/B and common C components remain; topology and original admissibility persist.

This last assertion starts from an explicitly hypothetical exact pair and explicitly perturbs its common C. It does not construct such a pair, exclude isolated pairs, infer an arbitrary connecting path, cover the no-common-component or transverse-contact alternatives, or prove original full-class uniqueness. Original problem remains UNRESOLVED; no original formalization is claimed.


---

# New downstream extension (E): actual descent and the remaining phase-lock

Retain ALL definitions and hypotheses of S(A)-(D), supplied in full with this statement. Fix N and Q as in (C), independently of the controlled C-shape. Define the actual complete normal-mismatch objective

    F(C)=Q partial_nuB U_(B union C),
    J(C)=1/2 ||F(C)||_L2(Gamma_B)^2.

Suppose F(C)!=0 and J is stationary under every real smooth normal graph supported in Xi. Let z=F(C), let v_z and q_z be the ACTUAL outgoing adjoint boundary solution in (A), and put g=partial_nuC U_(B union C). On any small patch V compactly contained in Xi where g!=0, write

    g=R exp(i theta), R>0,    q_z=i b conjugate(g), b real smooth.

Then:

1. If at some x in V the two surface covectors db and dtheta are nonparallel, or dtheta!=0 and db is a negative scalar multiple of dtheta, there exists ONE real rho in C_c^infinity(V) such that for every sufficiently small nonzero t, the ACTUAL admissible same-unit-plane solution satisfies J(C_(t,rho))<J(C).

2. Consequently a nonzero local minimum in the C-infinity normal-graph topology must satisfy, on every such patch,

       db=lambda dtheta, lambda>=0 wherever dtheta!=0.

   In a local phase coordinate this means b=beta(theta), beta'>=0. At critical phase points this principal-symbol conclusion alone imposes no additional pointwise condition.

The proof uses the complete second derivative and every B/C interaction. It selects a finite smooth high-frequency real shape and THEN a sufficiently small physical deformation; it gives no uniform step size, bounded inverse or infinite iteration. It does not exclude the monotone phase-locked case, prove existence/absence of positive-residual local minima in general, establish attained zero, or solve the original inverse problem. In the shell case N=N(E), J=0 is the exact OLD matching interface (8.1); no spectral subspace is allowed to vary independently of the walls.


# Dependency D: exact prior submitted complete proof

# Complete proof of new extension (E)

The entire submitted proof of (A)-(D) is appended as an exact dependency below. The following proof adds a physical objective test; it does not use the first verifier verdict as a premise. All boundary normals, fields, shape charts and the full outgoing DtN block are those already defined. In particular B and N are fixed while C moves.

## E1. Exact complete objective Hessian

The actual normal trace G is smooth under every fixed smooth normal-graph direction. Since Q is fixed and orthogonal, stationarity and the C2 expansion give

    J'(0)=<z,J1(rho)>_R=0,
    J''(0)=||Q J1(rho)||^2 + <z,J2(rho)>_R,     z=QG(0).       (E1)

The adjoint statement (A), proved in dependency section4, gives Re(gq_z)=0 on Xi. On V choose a smooth phase of the nonzero g, and put b=-i q_z/conjugate(g), which is real by that condition. This division is local only; no conclusion is made at zeros of g. By dependency section5,

    H_z(rho):=<z,J2(rho)>_R
             =2 Re integral_C rho q_z Lambda_CC(rho g).      (E2)

The curvature term was canceled by actual stationarity, not omitted from the physical derivative. Every B and C interaction remains in Lambda_CC. A second normal acceleration would add a first derivative, also invisible at stationarity.

## E2. Full symmetric operator, including the diagonal

Let Rop and Iop be the real and imaginary kernel parts of Lambda_CC. Dependency section2 proves that Rop is a real, bilinearly symmetric classical pseudodifferential operator of order1 with principal symbol r_1=-|xi|, and Iop has a smooth symmetric real kernel. Localize inside V; kernels involving disjoint cutoffs are smooth. Write g=u+i v with real boundary functions u,v, and use M_f for multiplication. Expanding (E2) and symmetrizing gives H_z(rho)=integral rho A rho with

 A = M_v[M_b,Rop]M_u-M_u[M_b,Rop]M_v
     -M_(bu)Iop M_u-M_u Iop M_(bu)
     -M_(bv)Iop M_v-M_v Iop M_(bv).                         (E3)

To check the first line without losing a diagonal term, expand it as

 M_(bv) Rop M_u+M_u Rop M_(bv)
 -M_(bu) Rop M_v-M_v Rop M_(bu).

Its quadratic form is precisely twice integral rho b[v Rop(u rho)-u Rop(v rho)]. The four Iop terms similarly equal minus twice integral rho b[u Iop(u rho)+v Iop(v rho)]. Thus (E3) is an operator identity for the quadratic form, not just an off-diagonal kernel calculation. The radiation term is retained and is smoothing.

Set T=[M_b,Rop]. Because multiplication commutes,

    M_v T M_u-M_u T M_v = M_v[T,M_u]-M_u[T,M_v].              (E4)

Two commutators therefore lower the order from1 to-1. In particular any order0 or lower symbol of Rop contributes only order-2 or lower in (E4). There is no uncanceled order0 multiplication term.

Here are the leading-symbol calculations, with their convention explicit. In a local chart use left quantization with kernel exp(i(x-y) dot xi)/(2pi)^2. Taylor expansion of a multiplier a(y) about x in the oscillatory integral gives

    sigma([Op(t),M_a])_(m-1)=(1/i) partial_xi t_m dot da.

The remainder has order m-2 by the next Taylor term and integration by parts in xi. This establishes the commutator rule being used rather than requiring an extra inverse theorem. For T=[M_b,Rop],

    t_0=i db dot partial_xi r_1=-i db dot xihat.

Consequently the order-1 symbol of (E4) is

    [u db dot (I-xihat tensor xihat)dv
       -v db dot (I-xihat tensor xihat)du]/|xi|
      =R^2[db dot dtheta-(db dot xihat)(dtheta dot xihat)]/|xi|,
                                                                  (E5)

since u dv-v du=R^2 dtheta. Calculations at a geodesic frame prove the invariant surface-metric formula. The smoothing Iop terms do not change (E5). In tangent dimension2, with tau a unit vector perpendicular to xi, (E5) equals R^2 db(tau)dtheta(tau)/|xi|. This confirms both the sign and the coefficient.

## E3. A genuine real physical descent direction

If the two covectors are nonparallel, their product is negative in some direction tau. If they are negatively parallel and dtheta!=0, it is likewise negative in any direction not orthogonal to dtheta. Pick the perpendicular cotangent direction xi and shrink to a chart on which the symbol remains strictly negative at the nonzero differential of a smooth real coordinate phase psi. Choose a nonzero real smooth bump chi supported compactly in that chart and set rho_n=chi cos(n psi).

The B/C cross map J1 has a smooth kernel: multiply the fixed smooth g by rho, solve the full exterior Dirichlet problem, and restrict the normal derivative to separated B. This is exactly the separated smoothing assertion of dependency section1; it does not neglect multiple scattering. Repeated integration by parts against exp(plus or minus i n psi), whose phase has no critical point on the support, gives ||QJ1(rho_n)||=O(n^-L) for every L. Finite-rank Q changes neither smoothness nor this bound.

For the localized operator A of order-1, its full classical symbol and the same oscillatory Taylor expansion give

    A(chi exp(i n psi))
      =exp(i n psi)[n^-1 a_-1(x,dpsi)chi+O_L2(n^-2)].

This formula can be obtained by splitting its kernel into a diagonal chart and a smooth remainder, shifting the Fourier variable by n dpsi, and using the first symbol Taylor term. The compact support and |dpsi|>0 bound make the remainder uniform on this one chart. For a general coordinate phase the stationary-phase expansion gives the identical leading term; a linear coordinate phase suffices here. The symbol a_-1 in (E5) is real and even in xi. Pairing the two signs in cos, with cross terms removed by integration by parts, yields

    H_z(rho_n)=(1/(2n)) integral chi^2 a_-1(x,dpsi)dS+O(n^-2).

The leading integral is strictly negative. Equation(E1) is therefore negative for all sufficiently large integers n. Choose ONE such finite n, and fix rho=rho_n. C2 Taylor expansion of the ACTUAL physical objective, together with J'(0)=0, now gives

    J(C_(t,rho))=J(C)+(t^2/2)J''(0)+o(t^2)<J(C)

for every sufficiently small t!=0 of either sign. Since rho is a fixed smooth compactly supported real function, those graphs are embedded and arise from an ambient diffeomorphism fixing B and infinity, as in dependency section3. All original topology, components, radiation and unit-plane normalization remain intact. The required smallness of t may depend badly on n; no quantitative nonlinear inverse or iterative convergence is asserted.

## E4. Necessary phase-lock at a positive-residual local minimum

A C-infinity local minimum admits every sufficiently small t rho along each fixed smooth rho. It therefore cannot have a point with a negative direction in (E5). In a two-dimensional real tangent plane, the eigenvalues of sym(db tensor dtheta) are

    (db dot dtheta plus or minus |db||dtheta|)/2.

Nonnegativity in all directions, when dtheta!=0, is equivalent to db=lambda dtheta with lambda>=0 (including db=0). At a phase-regular point, use theta as one coordinate. The relation annihilates derivatives of b along the other coordinate, so locally b=beta(theta), beta'=lambda>=0. No assertion about a global single-valued phase or passage through zeros of g is made. This proves exactly(E).

## E5. Physical scope and first remaining implication

This is a test of the complete actual objective, not a scalar inclusion-order conjecture. In the shell setting J=0 has the exact interface proved in dependency section8, with every old A and C wall retained. Nevertheless (E) leaves the monotone variable phase-lock unresolved and supplies no compactness, uniform step size, common inverse or attained zero. A no-positive-local-minimum statement would itself still not guarantee existence of a minimizing admissible geometry. No original uniqueness/counterpair conclusion follows. The separately saved local Cauchy hostile example and global flux tests are AUTHOR_RESEARCH, not parts of this submitted assertion or proof.

The only pseudodifferential inputs are the full local DtN construction and shape regularity already proved in the appended dependency. The new commutator and oscillatory-test computations are supplied above. No numerical truncation, formalized opaque bridge, old verdict or private unavailable proof is used.


---

# Complete exact dependency: prior submitted proof (A)-(D)

# Complete proof of S(A)-(D)

## 0. Scope, conventions and dependence boundary

All notation and hypotheses are exactly those of S. This proof establishes a nonlinear-response tool and the stated conditional destruction of a nested common-component ambiguity; it never assumes that such an ambiguity exists. The shell matching equivalence in section8 is an old construction interface, reproduced completely for checking the new downstream use. It is not a reduction of arbitrary original pairs. No prior correct verdict or historical numerical result is a premise. The new argument is the second-order local kernel test in sections5--7 and its physical application.

Write L=Delta+k^2 and Phi^+(x,y)=exp(ik|x-y|)/(4pi|x-y|), so L Phi^+=-delta_y. Phi^- is its complex conjugate. The normal nu points from each obstacle solid into its exterior. An outgoing homogeneous solution w has w(r omega)=exp(ikr)w^infinity(omega)/r+O(r^-2), with differentiated asymptotics. The total physical U=p+s is NOT outgoing; s and its shape derivatives are outgoing.

We give the boundary-solution, local kernel and differentiation arguments below. They are standard direct-scattering foundations reconstructed at the needed scope, not newly claimed inverse results. Primary sources used to check these foundations and their actual applicable statements are listed in section10. They supply no uniqueness or attainability theorem for the original problem.

## 1. Direct exterior facts and rough dual fields

For a finite union of disjoint compact smooth boundary components Gamma with connected exterior, the outgoing Dirichlet problem is uniquely solvable for smooth traces and in the L2 boundary-solution sense. One construction uses the combined potential D^+mu-i eta S^+mu, eta real nonzero, and its exterior boundary operator A=I/2+K^+-i eta S^+. Here S has kernel Phi, D has kernel partial_nu_y Phi, and K is the principal-value boundary double layer. On a smooth two-dimensional surface S and K have order minus one; their off-component blocks are smooth. Thus A is Fredholm of index zero on L2 and on the standard Sobolev scale.

For completeness, injectivity has no interior eigenvalue exception. A density in its nullspace produces an outgoing exterior field with zero whole trace. Green's identity gives zero imaginary flux at infinity, hence zero far field and zero exterior field. The jump relations then give its interior field on each occupied component a homogeneous impedance boundary condition with nonzero purely imaginary coefficient. Its interior Green identity forces zero boundary value, and then zero Cauchy data imply zero interior field. The jumps give zero density. The Fredholm alternative yields the inverse. This proof works component by component on the bounded side and uses connectedness only for exterior uniqueness; it assumes no connected obstacle or boundary. If desired eta's sign can be reversed together with the potential convention; its nonzero imaginary impedance is the only point used.

The radiation and uniqueness assertions can be checked directly: outside an enclosing sphere the complete spherical-harmonic radial expansion has only outgoing spherical Hankel factors. The leading outgoing coefficient of each factor is nonzero, so zero far field forces all coefficients to vanish. Analytic unique continuation then gives zero in the connected fluid. Green's first identity yields the nonnegative infinity flux k||w^infinity||_L2(S2)^2. Constant-coefficient unique continuation follows, for example, by harmonic lifting e^(kt)w(x) into four dimensions and harmonic analyticity. No continuation through an obstacle is inferred.

The same combined-potential construction for L2 data gives an outgoing solution smooth in the open exterior. If the data vanish on Gamma_C and are merely L2 on the separated Gamma_B, the solution and its normal trace are smooth to C: in the boundary equation the B-to-C block is smoothing, and elliptic regularity for the order-zero diagonal equation gives smooth C density. This also follows from local Dirichlet regularity. The far-field kernel is smooth jointly in angle and boundary position. The cross maps between separated boundary components, including trace-to-normal maps, have smooth kernels. In particular the bilinear pairings below extend to every z in L2(Gamma_B) by smooth approximation. If v_z=0 in the fluid, its L2 Dirichlet trace gives z=0.

The incoming problem is defined by complex conjugating the outgoing one, with conjugated data. It has the same Sobolev mapping properties. These are boundary solutions, not extra physical incident fields.

## 2. Local Dirichlet-to-Neumann kernel, with resonance and radiation retained

Let Lambda^+ be the outgoing DtN map for the WHOLE exterior of B union C; Lambda^- is incoming. Both use the solid-outward nu. They act from H^s(Gamma) to H^(s-1)(Gamma). The following exact local facts will be used:

1. Lambda^+ is bilinearly symmetric; its off-diagonal distribution kernel K(x,y), measured against surface area, satisfies K(x,y)=K(y,x).
2. Im K is smooth everywhere on Gamma times Gamma.
3. At x in any component and y=exp_x(te), with unit tangent e and t>0 small,

       Re K(x,y)=1/(2pi t^3)+O(t^-2(1+|log t|)).                 (2.1)

The CC block has these facts locally on C. Remote components change lower and smooth terms but not (2.1).

Here is a derivation that does not invert a possibly resonant single layer. Exterior Green representation, with these normals, is w=D^+f-S^+Lambda^+f. Taking the exterior trace of D gives

       S^+ Lambda^+ = -I/2 + K^+.                              (2.2)

On a smooth surface S^+ is elliptic of order minus one with principal symbol 1/(2|xi|_Gamma). To see the symbol, flatten in geodesic coordinates. Its leading kernel is 1/(4pi|x-y|); in two tangent dimensions the Fourier transform of 1/|h| is 2pi/|xi|. The remaining kernel terms have one lower order. The normal numerator in K^+ is nu_y dot(x-y)=O(|x-y|^2), so K^+ has order minus one. The smooth Taylor expansions of the surface and exp(ik r) give the usual classical symbol expansions to any order; off-component terms are smooth.

An elliptic parametrix P of S^+ is obtained by taking principal symbol 2|xi|_Gamma and recursively canceling the successive lower-order symbols. At each step multiplication by the nonzero principal symbol determines the next correction; smooth cutoff summation of these homogeneous corrections gives P S^+=I+R with R smoothing. This is a LOCAL high-frequency construction, not a global inverse, and is unaffected by interior Dirichlet eigenvalues. Equation (2.2) gives

       Lambda^+ = P(-I/2+K^+) - R Lambda^+.

Thus Lambda^+ is a classical operator of order one, with principal symbol -|xi|_Gamma and remainder of order zero. The composition R Lambda^+ is smoothing by the Sobolev mapping property. In tangent geodesic coordinates the off-diagonal inverse Fourier kernel of -|xi| is +1/(2pi|h|^3). The sign and constant can also be checked by differentiating at x_3=0 the halfspace Poisson kernel x_3/[2pi(|h|^2+x_3^2)^(3/2)]. An order-zero symbol has off-diagonal kernel O(|h|^-2(1+|log|h||)): decompose into dyadic frequency annuli, integrate by parts on each annulus to get C_N 2^(2j)(1+2^j|h|)^(-N), and sum; the harmless logarithm accommodates exceptional homogeneous terms. Geodesic area and metric corrections do not change the leading coefficient. This proves (2.1).

For the imaginary part, subtract the incoming version of (2.2):

 S^+(Lambda^+-Lambda^-)
     =(K^+-K^-)-(S^+-S^-)Lambda^-.

The difference Phi^+-Phi^-=i sin(kr)/(2pi r) is a smooth function of r^2 even at r=0. Both S differences and K differences are therefore smoothing. Applying the SAME parametrix shows Lambda^+-Lambda^- smoothing, including the remainder R(Lambda^+-Lambda^-). Since Lambda^- is entrywise conjugate to Lambda^+, this proves smoothness of Im K. Equivalently the sesquilinear flux identity gives (Lambda^+-Lambda^{+*})/(2i)=k F^*F, whose kernel is smooth; no infinity term may be dropped in that identity.

Finally outgoing-outgoing Green identity on a truncated exterior gives integral f Lambda^+ h = integral h Lambda^+ f. The infinity terms cancel bilinearly: the leading ik terms are equal and the remainder integral tends to zero by differentiated outgoing asymptotics. This proves symmetry and justifies use of the symmetric off-diagonal kernel. All of these statements apply to arbitrary finite boundary component sets in the stated smooth connected exterior.

## 3. Smooth physical normal graphs and complete first/second response

For each fixed rho in C_c^infinity(Xi;R), extend rho nu to a smooth compactly supported vector field in a tubular neighborhood of C, zero near B. For small positive and negative t its normal graph is embedded and bounds an obstacle obtained by an ambient diffeomorphism. All original components/topology and the connected exteriors persist. The same construction fixes A too when section8 is used.

The actual solution and its pullback to a fixed collar are twice smoothly differentiable in t, and smoothly so on every fixed fluid compact set. One way to check this without a nonlinear inverse assumption is to pull the combined-field equation in section1 back to the fixed boundary. Its kernels are smooth in t as bounded operators on each smooth-boundary Sobolev scale. Every differentiated singular kernel contains displacement differences V(x)-V(y), which compensate its extra singular derivative; the surface Jacobian and normal derivatives are included. Taylor's formula with integral remainder gives the operator derivatives. The inverse is differentiable by A_t^-1-A_0^-1=-A_0^-1(A_t-A_0)A_t^-1, iterated once more. The pulled-back plane data are smooth. Potentials away from the moving boundary are differentiated directly. Local elliptic regularity for the pulled-back smooth-coefficient equation gives the smooth one-sided boundary derivatives. These observations establish the needed C2 dependence for each fixed smooth rho, not a uniform inverse over arbitrary moving geometries.

Differentiating U_t(x+t rho nu)=0, holding the base point and base normal fixed, gives the EULERIAN fields w=U'_0 and a=U''_0:

       w|B=0,                 w|C=-rho g,
       a|B=0,                 a|C=-2rho partial_nu w-rho^2 partial_nu^2 U.

Both w,a are homogeneous and outgoing because the prescribed incident plane is fixed. On the old C, U=0 and all tangential derivatives of its trace vanish. The normal-coordinate Laplacian is partial_nu^2+H partial_nu+Delta_Gamma at the boundary, so partial_nu^2 U=-H g. Therefore

       a|C=2rho Lambda_CC(rho g)+H rho^2 g.                   (3.1)

Lambda_CC is the FULL block with zero B data; it includes all interaction with B and all C components. In particular it is not a free-space or single-component approximate multiplier. B is fixed, so J1=partial_nuB w and J2=partial_nuB a without omitted normal-motion terms. A curve with a second normal acceleration eta would add -eta g on C, hence J1(eta); that addition vanishes when tested by a first-order annihilator.

## 4. Exact real adjoint and the fixed-plane phase facts

For z smooth first, v=v_z is outgoing with traces (conjugate(z),0). Green's bilinear identity with w, using the negative obstacle normals on the fluid side, gives

       integral_B conjugate(z) partial_nu w
          = integral_C w partial_nu v
          = -integral_C rho g q,                             (4.1)

where q=partial_nu v on C. The outgoing-outgoing infinity integral is zero as in section2. The corresponding identity with a has +integral_C a q on the right. Smooth approximation in z, and the smooth cross-boundary kernels from section1, extend (4.1) to all z in Y. Taking real parts and using arbitrary compactly supported real tests proves (A).

Two elementary but essential physical facts hold on EVERY nonempty C patch. First g cannot vanish identically on an open patch. Second, where g is nonzero its phase cannot be constant on any open patch. Indeed, zero Cauchy data for a smooth Helmholtz field on a smooth boundary patch permit zero extension across that patch: both the normal delta and the Dirichlet double layer vanish. The extension is distributionally homogeneous, hence analytic by elliptic regularity; it is zero locally and then in connected G. If g vanished on a patch this applies to U. If g had constant phase theta_0, it applies to Im(exp(-i theta_0)U). Both conclusions contradict the fixed plane at infinity: U=p+O(1/r), and along suitable points t_n d the real or imaginary component of exp(-i theta_0)p equals one. This does not require an analytic obstacle.

There is also a constant-multiplier obstruction. If on some open C patch

       q=i a_0 conjugate(g),       a_0 real constant,

then v-i a_0 conjugate(U) has zero Cauchy data there. Unique continuation on the ACTUAL connected G gives v=i a_0 conjugate(U) on G. The left side is outgoing and O(1/r); for a_0!=0 the right side has modulus |a_0|+O(1/r) at infinity. Thus a_0=0, then v=0 and z=0. This uses no incoming-part deletion and no extension through a whole obstacle solid.

## 5. Full quadratic response and the singular-kernel test

Suppose z annihilates every first derivative for rho supported in Xi. Then Re(gq)=0 on Xi. Pair (3.1) with v using (4.1)'s Green relation. The curvature term is zero precisely because of this condition, yielding

       <z,J2(rho)>_R=2 Re integral_C rho q Lambda_CC(rho g).    (5.1)

Now suppose this is zero for every real rho supported in Xi. Polarization, first for functions with disjoint supports, and the symmetry of K, give the pointwise off-diagonal identity

       Re{[q(x)g(y)+q(y)g(x)]K(x,y)}=0                       (5.2)

for every distinct x,y in Xi. More explicitly, polarization gives the integral of this smooth off-diagonal function against arbitrary pairs of disjoint real bump functions; shrinking their supports gives (5.2). No claim about the kernel on the diagonal is needed.

Choose a small connected patch V compactly inside Xi with g nonzero. This is possible by section4. On V write

       g=R exp(i theta), R>0,        q=i b conjugate(g),

where theta is a smooth local phase and b is REAL and smooth; the last assertion follows from Re(gq)=0. This notation is local only and never divides at a zero of g.

Put Z=conjugate(g(x))g(y). Direct expansion gives

 q(x)g(y)+q(y)g(x)
       =-(b(x)-b(y)) Im Z + i(b(x)+b(y)) Re Z.

Thus (5.2) is equivalent, after multiplying by minus one, to

 (b(x)-b(y)) Im Z Re K(x,y)
       +(b(x)+b(y)) Re Z Im K(x,y)=0.                        (5.3)

Fix x in V and a unit tangent e. Set y=exp_x(te), t>0. Smooth Taylor expansion gives

 b(x)-b(y)=-t db_x(e)+O(t^2),
 Im Z=t R(x)^2 dtheta_x(e)+O(t^2).

The first product in (5.3), using (2.1), therefore equals

       -R(x)^2 db_x(e)dtheta_x(e)/(2pi t)+O(1+|log t|).

The other product is bounded because Im K is smooth. Multiply (5.3) by t and let t decrease to zero. It follows that

       db_x(e)dtheta_x(e)=0 for EVERY tangent direction e.    (5.4)

Two nonzero real linear forms on a two-dimensional tangent plane cannot have identically zero product: the union of their two kernel lines is not the whole plane. Hence, at each x, either db_x=0 or dtheta_x=0. The set where dtheta is nonzero is dense in V: otherwise theta would be constant on a nonempty smaller connected open patch, forbidden by section4. Thus db=0 on a dense set and by continuity throughout V. Since V is connected, b is constant there. The constant-multiplier obstruction of section4 forces z=0.

This proves the first assertion of (B). Notice the genuine three-dimensional surface singularity: the quadratic numerator is O(t^2), the DtN kernel is O(t^-3), and the resulting t^-1 term cannot be canceled by the smooth imaginary kernel. No finite modes, numerical coefficients, or positivity assumption about a complex field was used.

## 6. Hilbert-space conclusion and the limits of the real span

If the closed real span of the first and second derivatives were a proper closed subspace of Y, the real Hilbert orthogonal projection would give a nonzero z annihilating both sets. Section5 excludes it. This proves the dense-real-span assertion of (B). The argument treated every L2 dual: q is smooth on C by separation, and zero v implies its whole B trace z=0.

For a finite-dimensional complex N of smooth B functions, let Q be the L2 orthogonal projection onto N^perp. A real annihilator z in QY pairs with QJ exactly as with J. The same result proves density in QY.

Finally suppose a continuous real linear functional is constant on the actual normal traces of all sufficiently small graphs supported in Xi. Subtract its value at the base graph and differentiate along every t rho. It annihilates J1 and J2, hence is zero. By the affine version of real Hilbert separation, the closed real affine hull of that actual local image is Y. Every C-infinity neighborhood admits t rho for all sufficiently small t for any fixed smooth rho, so the argument applies to each such neighborhood.

This conclusion allows arbitrary SIGNED real affine combinations of distinct physical outputs. Those combinations are not themselves asserted to be physical outputs. Likewise a single graph has a nonnegative t^2 coefficient for its quadratic term. The conclusion does not identify the nonlinear attainable set or its cone, and provides no bounded right inverse or exact matching. These are substantive missing implications, not technical omissions silently filled by density.

## 7. Source and interaction accounting

For a homogeneous fluid field v with possibly nonzero trace f on a fixed wall, its zero extension across the solid satisfies

       L(1_G v)=(partial_nu v)delta_Gamma
                     +div(f nu delta_Gamma).

Testing this formula gives integral_Gamma phi partial_nu v-f partial_nu phi. Hence w and a above retain BOTH terms whenever their C traces are nonzero. The whole B normal source is also present although their Dirichlet trace there is zero. The DtN solve and its differentiated boundary conditions incorporate the induced normal response on every component. No moment identity removes any local layer. The same fixed p is used at every real deformation, with no cavity forcing or active fluid source.

## 8. Old exact shell interface, supplied completely

Under the extra hypotheses of (D), let E be the Dirichlet k^2 eigenspace on the fixed bounded smooth connected shell Omega. Standard compactness of H_0^1(Omega) into L2(Omega) makes this eigenspace finite dimensional; elliptic regularity makes its elements smooth to the boundary. The outer normal-trace map is injective: if phi and its normal trace vanish on all of B, zero Cauchy extension on any B patch followed by continuation in connected Omega gives phi=0. Thus N(E) is a finite-dimensional complex smooth subspace of Y. No multiplicity is prescribed.

For ANY sufficiently small admissible C_t separated from B, the following equivalence is exact:

    f_(A union C_t)=f_(B union C_t)
       if and only if g_B(t) belongs to N(E).                (8.1)

For the forward direction, equal complete far fields give equality of the actual fields in the connected exterior of B union C_t by Rellich and unique continuation. U_(A union C_t) is already defined through the entire shell; it is zero on A and, by exterior equality and smoothness, on B. Its restriction phi is in E and its normal trace at B is g_B(t).

Conversely choose phi in E with outer normal trace g_B(t). Glue phi in Omega to the ACTUAL U_(B union C_t) outside B union C_t. The traces on B are both zero and the normal derivatives measured with the SAME nu_B agree. Green testing shows no delta or double-layer remains at this artificial interface. The glued function is weakly homogeneous and elliptic regularity makes it a smooth solution on the whole connected exterior of A union C_t. It vanishes on the WHOLE A and C_t boundaries and has exactly p plus an outgoing scattered part at infinity. Exterior uniqueness identifies it with U_(A union C_t), proving the far-field equality. The A and C normal sources remain; only the legitimately matched B interface is removed. No field has been assumed equal in an inaccessible solid.

## 9. New application: localized common-component perturbations break a given match

At the hypothetical exact pair in (D), (8.1) gives QG(0)=0 for N=N(E). The space QY is nonzero (indeed infinite dimensional), since Y is infinite dimensional and N finite. From section6 there exists rho supported in the prescribed Xi such that QJ1(rho) or QJ2(rho) is nonzero. If some QJ1 is nonzero, choose it and use the C1 expansion QG(t)=t QJ1+o(t). Otherwise all first derivatives vanish after Q, and choose QJ2 nonzero; then QG(t)=t^2 QJ2/2+o(t^2). In either case QG(t)!=0 for every sufficiently small t!=0, in L2 and hence as a complete smooth normal trace.

All these are actual admissible normal graphs and actual fields. Applying (8.1) at each such t proves that the TWO actual complete far fields differ. This is an instability statement conditional on a given exact pair, not a construction of that pair or a contradiction to its isolated existence. It preserves C and all components, and neither deletes the core nor assumes a path connecting an arbitrary pair to a different geometry. It proves exactly (D).

## 10. Primary sources checked; statements, context and limitations

1. M.S. Joshi and W.R.B. Lionheart, *An inverse boundary value problem for harmonic differential forms*, arXiv:math/9911212, Proposition3.1 and its adjacent DtN argument. In the paper's smooth compact Riemannian boundary setting, the Laplace system factors modulo smoothing into normal first-order factors whose tangential principal symbol is |xi| times identity; the boundary DtN agrees with the chosen factor modulo smoothing. Its proof recursively cancels symbol errors. We read that proof and its definitions. Only the scalar local principal-symbol method is relevant here; the paper's metric-recovery theorem and differential-form boundary conventions are NOT imported. Section2 independently derives the needed outgoing Helmholtz kernel by layer parametrices, retaining resonance and the sign of our normal.

2. E.L. Lakshtanov, *Spectral properties of the Dirichlet-to-Neumann operator for exterior Helmholtz problem and its applications to scattering theory*, arXiv:0810.3268, Theorem1 proof, equation(6). For real positive k, a smooth exterior outgoing solution with Dirichlet trace f satisfies Im integral_boundary conjugate(f) partial_nu w = k||w^infinity||^2 in the exp(ikr)/r convention. Its direct Green proof and definitions were read. This is a radiation foundation, not a fixed-plane inverse theorem. Our bilinear and incoming/outgoing identities are given separately in sections1--2.

3. M. Costabel and F. Le Louer, *Shape derivatives of boundary integral operators in electromagnetic scattering*, author preprint CoFLL_shape_derivatives_20100206.pdf, Lemma3.5, Theorem4.4 with proof, Corollary4.5, Examples4.7--4.8, Theorem4.9 with proof. The applicable statements concern smooth pulled-back weakly singular pseudo-homogeneous boundary kernels on smooth surfaces: parameter derivatives preserving the kernel class give bounded operator derivatives; an invertible operator family has derivative of inverse -A^-1 A' A^-1; potentials are smoothly differentiable away from the moving surface. We read the relevant proof and pullback definitions. We apply this only to scalar acoustic combined layers, as reconstructed in section3, not to an electromagnetic inverse result or a nonlinear inverse theorem.

Exact downloaded files, extraction commands and hashes are retained in primary/ and PRIMARY_RETRIEVAL.json. Bounded theorem/web searches did not establish priority or a direct antecedent of sections5--9. No worldwide novelty is claimed. The proof above contains its carrying local calculations and exact old interface; no unavailable historical parent or service verdict is used.

## Final scope

S(A)--(D) follows. The original full-class uniqueness/counterpair alternative remains UNRESOLVED. The next physical question is the actual SIGNED nonlinear attainable cone and a controlled exact correction of the complete shell mismatch; density of a real affine hull does not answer it. No original formalization or original terminal audit is claimed.


# Carrying dependency appendix B: exact complete phase037 foundation F

This is the full F section, from its heading up to but excluding the new shielding proof. It supplies the fixed-sphere compact outgoing form, not a black-box moving-domain result.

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



