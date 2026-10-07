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
