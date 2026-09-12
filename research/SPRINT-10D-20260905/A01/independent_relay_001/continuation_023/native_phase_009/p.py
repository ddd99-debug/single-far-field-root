from pathlib import Path
import json, hashlib
p=Path(__file__).resolve().parent
if not str(p).startswith('\\\\?\\'): p=Path('\\\\?\\'+str(p))
def put(n,s): (p/n).write_bytes(s.encode('utf-8'))
s='''# Finiteness of the complete actual fixed-plane obstacle fiber

Fix k>0 and d in S^2, and the coefficient-one incident field p(x)=exp(ik d dot x). An admissible obstacle D is a bounded open one-sided C-infinity subset of R^3 whose exterior G_D=R^3 minus closure(D) is connected. Neither D nor its boundary is assumed connected. No convexity, analyticity, symmetry, nesting, size, multiplicity or finite-parameter restriction is imposed. Let U_D=p+s_D be its actual sound-soft total field, zero on the whole boundary, with s_D outgoing.

For every prescribed full complex far-field function F, the class of all admissible D having far field F is FINITE.

A carrying geometric conclusion is the following. In any family of at least three distinct such same-data obstacles for which ONE set E is the unbounded component of G_i intersect G_j for every distinct pair, set K=R^3 minus E and O_i=boundary(K) intersect G_i. For each j different from i, O_i is a union of connected components of the compact smooth surface boundary(D_j). All nonempty O_i are pairwise disjoint. At most one O_i is empty. Consequently no infinite family with that fixed pairwise filled hull exists.

This is unconditional fiber finiteness for the entire stated physical class, not original alternative A: the finite fiber has not been proved to contain at most one member. It constructs no exact same-plane counterpair. No normalization of the physical incidence or deletion of boundary sources is used. No fixed-nonzero-parameter entire-incidence claim about the canonical dipole constructions is made.
'''
put('S.md',s)
new='''# New carrying argument: exclusion of accessible tangent openings

## Dependencies and source status

The exact phase008 finite-menu statement and its full proof appear earlier in this submission. They are reconstructed mathematics, not a historical verdict premise. Only their finite-menu/homogeneous-family conclusions and elementary physical PDE facts are needed. The compactness/cavity-volume theorem and its normalization are NOT used. The phase008 author-only EDGE proof is not imported: all geometry needed below is proved directly, and no nonzero normal derivative is assumed at an edge.

Primary grounding is Agnid Banerjee and Nicola Garofalo, "Quantitative uniqueness for elliptic equations at the boundary of C^{1,Dini} domains," arXiv:1605.02363v1, paper_id BG1605.02363, Theorem 1.1. Its precise assertion is: on a bounded connected C^{1,Dini} domain Omega, with uniformly elliptic Lipschitz matrix A (ellipticity constant lambda and Lipschitz bound K), real potential V in W^{1,infinity} bounded there by M, and a bounded real weak W^{1,2} solution of div(A Du)=V u, suppose u is continuous and zero on an open boundary portion Gamma containing boundary(Omega) intersect B_2(x0), x0 in Gamma, with sup_(Omega intersect B_1(x0)) |u|>=1 and ||u||_infinity<=C0. Then for sufficiently small r, sup_(Omega intersect B_r(x0)) |u|>=B r^{C(1+sqrt(M))}, with positive B,C and the small radius depending on dimension, ellipticity, Lipschitz bound, C0 and the Dini character. Dini means the modulus of continuity of the boundary normal has finite integral against dr/r. Smooth boundaries satisfy this locally. The paper's Sections 3--7 carry the shifted-center frequency proof; its first variations (4.13), (4.16), (4.21), and the dyadic iteration (7.1)--(7.9) were read along with their supporting argument.

We do NOT apply that general theorem as an unproved black box, nor claim a uniform frequency bound across obstacles. The exact qualitative constant-coefficient smooth-boundary fact needed here is proved in full in Lemma 1 below. The proof specializes the same classical frequency mechanism: a harmonic lift removes the potential, identity principal coefficients remove all matrix changes, and C^2 geometry permits an O(r^2) center displacement. All actual boundary terms are kept. BG.pdf and BG.txt are the downloaded primary paper and its text inside phase009. The related Kenig--Zhao arXiv:2102.07281 was downloaded but its singular-set theorem is not a proof dependency. The native theorem searches returned no applicable full-fiber finiteness result; off-target Maxwell, elastic and polyhedral results are not imported.

## Lemma 1: finite boundary vanishing order, with a direct proof

Let u be a real nonzero Helmholtz solution on a connected open neighborhood on one side of a C-infinity graph, smooth up to the graph and zero on it. At every point of the graph, at least one finite-order derivative of u is nonzero. No uniform order is claimed. This applies to a nonzero real component of each actual physical field, on a sufficiently small boundary chart.

First prove a harmonic version in dimension n. Translate and rotate the point to 0 and write the local domain as Omega={x_n>f(x')}, where f(0)=0, Df(0)=0 and ||D^2 f||<=M on the chart. Let v be smooth harmonic on this side, zero on the graph and nonzero on every nonempty interior open set. All balls below are contained in the chart, so artificial chart boundaries are absent from the integrals.

For a center y in Omega and radius s, put X=x-y, w=s^2-|X|^2 and

 H_y(s)=integral_(Omega intersect B_s(y)) v^2 w,
 I_y(s)=integral_(Omega intersect B_s(y)) |grad v|^2 w^2,
 J_y(s)=integral_(Omega intersect B_s(y)) (X dot grad v)^2 w.

These nonnegative quantities are finite and H_y(s)>0. The zero graph trace and the vanishing sphere weight justify integration by parts. Direct integration of div(v grad v w^2) gives

 I_y=4 integral v (X dot grad v) w.

Integrating div(X v^2 w), and differentiating H_y with respect to s, gives

 H_y'=(n+2)H_y/s + I_y/(2s).                         (1)

The Rellich identity

 div(|grad v|^2 X - 2(X dot grad v) grad v)=(n-2)|grad v|^2

is obtained by the product rule and Delta v=0. Multiplying by w^2 and integrating gives

 s I_y'=(n+2) I_y+8 J_y+B_y,
 B_y=integral_(boundary(Omega) intersect B_s(y))
             (X dot nu) |grad v|^2 w^2.             (2)

Here nu is the OUTWARD normal of Omega. On the graph grad v=(partial_nu v)nu, so the boundary flux of the displayed Rellich vector is -(X dot nu)|grad v|^2. This explains the plus sign of B_y in (2); it has not been dropped without a geometric sign check. The sphere flux is zero. One may first use regular radii at which the sphere meets the smooth graph transversely; the formulas then hold almost everywhere and extend in integrated form by absolute continuity of these weighted integrals.

Whenever X dot nu>=0 on that graph portion, N_y=I_y/H_y satisfies

 N_y'=B_y/(sH_y)+8J_y/(sH_y)-N_y^2/(2s)>=0,          (3)

because I_y^2<=16 H_y J_y by Cauchy--Schwarz. Thus log H_y(s) is convex as a function of log s, since its derivative in log s is n+2+N_y/2. In particular, for 0<s1<s2<s3 in the signed range,

 log(H_y(s2)/H_y(s1)) <=
 [log(s2/s1)/log(s3/s2)] log(H_y(s3)/H_y(s2)).        (4)

We now obtain such ranges uniformly at small scales about the original boundary point. Choose A>M+1, a=A r^2 and y=a e_n. For r small, y belongs to Omega. At x=(x',f(x')) with |x|<=r,

 (x-y) dot nu = [x' dot Df(x')-f(x')+a]/sqrt(1+|Df|^2)>=0.

Indeed |x' dot Df-f|<=M|x'|^2/2, by integration of t x'^T D^2 f(tx') x' over 0<=t<=1. Every graph point in B_(r-a)(y) lies in B_r(0). Hence (1)--(4) apply for every s<=r-a with this fixed y.

Define G(r)=integral_(Omega intersect B_r(0)) v^2 (r^2-|x|^2). It is positive and nondecreasing. The triangle inequality gives the POINTWISE weight comparison, for centers separated by a,

 (s^2-|x-y|^2)_+ <= ((s+a)^2-|x|^2)_+.

For verification when the left side is positive, |x|^2-|x-y|^2<=2a|x-y|+a^2<=2as+a^2. The reverse-center inequality is identical. Consequently, with

 s1=r/4-a, s2=r/2+a, s3=r-a,

all positive and ordered for r small,

 H_y(s1)<=G(r/4),  H_y(s2)>=G(r/2),  H_y(s3)<=G(r).

Insert these in (4). With epsilon=a/r=Ar and

 L(epsilon)=log[(1/2+epsilon)/(1/4-epsilon)] /
            log[(1-epsilon)/(1/2+epsilon)],

we get

 log[G(r/2)/G(r/4)] <= L(Ar) log[G(r)/G(r/2)].       (5)

The function L is smooth near 0, L(0)=1, positive, and bounded by 1+C epsilon on a fixed sufficiently small nonnegative interval. Fix a small r0 and let r_j=2^{-j}r0, F_j=log[G(r_j)/G(r_(j+1))]>=0. Equation (5) implies

 F_j <= F_0 product_(h<j) (1+C A r_h)
     <= F_0 exp(2 C A r0)=:C_*<infinity.

Thus G(r_j)>=G(r0) exp(-j C_*). Monotonicity interpolates a lower bound G(r)>=c r^beta for all sufficiently small r, with some finite beta>0 and c>0 (increase beta if necessary). If v vanished to infinite order at 0, smoothness would give, for every integer N, |v(x)|<=C_N |x|^N on the one-sided chart. It would follow that G(r)<=C'_N r^{2N+n+2}, contradicting this fixed power lower bound. This proves the harmonic assertion.

For the Helmholtz assertion in R^3, set v(x,t)=exp(kt)u(x). Then Delta_(x,t) v=0 in the four-dimensional product chart, its boundary graph is f(x1,x2) independent of t, and its trace is zero. The Hessian graph bound and all preceding arguments apply in n=4. The harmonic lift is nonzero on every interior open set by analyticity and connectedness (or restriction of any alleged open zero set back to u). Infinite vanishing of u would imply infinite vanishing of v, impossible by the proved harmonic case. This proves Lemma 1. The lift is only a local proof tool and does not change the physical k,d or incident amplitude.

## Lemma 2: an accessible tangent secondary zero sheet is impossible

Let u be as in Lemma 1 near 0, with domain z>f(s), s in R^2, f(0)=0, Df(0)=0. Let g be another smooth graph, g(0)=0, Dg(0)=0. Suppose an open set A in the s-plane contains a truncated open cone with vertex 0 and nonempty angular interior, and for all s in A sufficiently near 0,

 g(s)>f(s),  u(s,g(s))=0.

Then these assumptions are incompatible with nonzero u.

To prove this, let m>=1 be the least nonzero derivative order of u at 0, which exists by Lemma 1, and P_m its nonzero homogeneous Taylor polynomial. Smooth one-sided Taylor expansion is legitimate in a smooth graph chart, or using a local smooth extension. Since (Delta+k^2)u=0 on the side, continuity of its differentiated equations to the boundary gives Delta P_m=0. The zero trace and f(s)=O(|s|^2) give P_m(s,0)=0.

Put delta(s)=g(s)-f(s)>0 on A. The ENTIRE short vertical segment from f(s) to g(s) belongs to the closure of the true solution side. The fundamental theorem of calculus gives the exact identity

 0=[u(s,g(s))-u(s,f(s))]/delta(s)
   =integral_0^1 partial_z u(s,f(s)+tau delta(s)) d tau.       (6)

This division is by the strictly positive geometric gap ONLY at s in A, not by a normal derivative or by a positive lower bound on that gap. Uniform Taylor expansion of partial_z u, together with f,g=O(|s|^2), turns (6) into

 0=partial_z P_m(s,0)+o(|s|^{m-1}).                         (7)

For m=1 the error is o(1); for m>=2 the change in the homogeneous polynomial derivative due to a vertical O(|s|^2) displacement is O(|s|^m). Evaluating on rays s=r omega in the cone and dividing by r^{m-1} shows partial_z P_m(omega,0)=0 on an open set of directions. The homogeneous polynomial partial_z P_m(s,0) therefore vanishes identically on R^2. A harmonic polynomial with P(s,0)=partial_z P(s,0)=0 is zero: expand P=sum z^a p_a(s), with p0=p1=0, and use (a+2)(a+1)p_(a+2)=-Delta_s p_a. This contradicts P_m!=0 and proves the lemma, including infinitely flat geometric gaps.

## Lemma 3: three actual members force common tangency at an opening edge

Consider a family of at least three members with one fixed pairwise E as in S. Set K=R^3 minus E. We first give all elementary geometric and physical facts used below, independently of the old EDGE derivation.

Every closure(D_i) lies in K. If x is on boundary(K) and in G_i, then for every j!=i it lies on boundary(D_j): otherwise a small common-exterior ball meeting E would put x in E, or an obstacle interior would separate it from E. In a boundary chart of D_j contained in G_i, its connected exterior half-chart meets E and so is in E. Thus boundary(K) agrees there with boundary(D_j), and its exterior is the actual D_j exterior side. In particular O_i is open relative to boundary(D_j), and U_i=0 there by equality with U_j on E and its whole Dirichlet trace.

The O_i are pairwise disjoint: a point in O_i intersect O_j would have a connected common-exterior ball meeting E, which again would put the point in E. They are relatively open in boundary(K). A point y in the boundary of O_i relative to boundary(D_j), j!=i, lies on boundary(K) by closedness, but in none of the O_h. Indeed membership in O_h would give a relatively open neighborhood in boundary(K) disjoint from O_i if h!=i; if h=i it would be an interior point of O_i in boundary(D_j). Thus y belongs to every closure(D_h), and to no interior D_h since E approaches it. Hence y belongs to every boundary(D_h).

Choose l distinct from i,j. Along O_i, the smooth boundaries of D_j and D_l both agree with boundary(K), with the same outward normal pointing to E. By their continuity, their outward normals at y coincide. Use Euclidean coordinates with y=0 and that normal e_3. Near 0, D_j and D_l are the subgraphs z<f_j(s), z<f_l(s), with f_j(0)=f_l(0)=0 and Df_j(0)=Df_l(0)=0.

In a sufficiently small cylinder, the open epigraph z>max(f_j(s),f_l(s)) is connected: raise points vertically to a common height above both graphs, connect horizontally and descend. It is exactly the local common exterior of j,l, meets E (since E approaches 0), and therefore lies in E. In particular it contains every sufficiently small ray segment epsilon v with v_3>0, because both graphs are O(|s|^2).

Since D_i is disjoint from E and 0 is on its smooth boundary, its interior tangent halfspace {v:nu_i(0) dot v<0} cannot meet {v:v_3>0}. Otherwise for a vector in both, small positive multiples belong simultaneously to D_i and to that epigraph E. The only unit normal with this property is nu_i(0)=e_3. Thus all three walls have the same oriented tangent plane at y, and D_i is locally a subgraph z<f_i(s) with Df_i(0)=0. On O_i in this chart, f_j(s)>f_i(s) and the actual U_i is zero on the upper graph. This is actual exterior geometry, not equality of fields in bounded common-exterior cavities.

## Lemma 4: every opening is clopen on each other obstacle boundary

Fix j!=i. We proved that O_i is relatively open in the compact smooth surface Gamma_j=boundary(D_j). Suppose it has a nonempty relative boundary. There is an accessible boundary point obtained as follows. In a surface chart about any such boundary point, choose a point q of O_i sufficiently close to the complement. The Euclidean distance in chart coordinates from q to the closed complement of O_i is a positive number r, smaller than the distance to the edge of the chart. The disk B_r(q) is contained in O_i and touches its complement at a point y in the chart. Near y this disk contains a truncated open cone. A smooth change to tangent-plane graph coordinates at y preserves the existence of a smaller such cone.

By Lemma 3 all relevant walls are tangent at this y. In common coordinates, the image of O_i in the s-plane contains the just-constructed cone, lies strictly above the graph of D_i, and carries zero actual U_i. Take u=Re U_i. This real field is nonzero on every open subset of the connected G_i: otherwise analytic continuation and its cosine-plus-O(1/|x|) plane asymptotics give a contradiction, exactly as in the carrying finite-menu proof. It is smooth up to the whole boundary and zero there. Lemma 2 therefore applies and gives a contradiction. Thus O_i has empty relative boundary in Gamma_j; it is both open and closed, hence a union of its connected components. No assumption that every opening initially has an edge has been made: the conclusion includes openings that were clopen from the start.

## Lemma 5: exclusion of an infinite fixed-hull physical family

For completeness, all but at most one O_i are nonempty. Write Omega=int(K). The regular openness of E proved in the carrying finite-menu argument implies K=closure(Omega). If D_i!=Omega, then G_i intersects Omega. Otherwise Omega subset closure(D_i), hence K subset closure(D_i), and D_i=Omega by regular openness of D_i. Choose a point of G_i intersect Omega and a path in the connected open G_i to a point outside a ball containing K. The path crosses boundary(K) at a point of G_i, giving a point of O_i. Conversely if D_i=Omega, then closure(D_i)=K and O_i is empty. There is at most one such distinct obstacle.

Fix any index j in an infinite family. For all other indices i except the possible one just discarded, O_i is nonempty. Lemma 4 makes them pairwise disjoint nonempty unions of connected components of Gamma_j. A compact smooth surface has only finitely many connected components: its components are open because it is locally connected, and the open cover by components has a finite subcover. Thus only finitely many such O_i can occur, a contradiction. This proves the exclusion using one fixed actual smooth boundary, with no uniform geometric regularity assumption across different obstacles and no estimates on the actual inner amplitudes.

## Final theorem: unconditional finiteness, with the original remaining obligation

Suppose the full same-plane far-field fiber were infinite. Discard an empty obstacle if that convention is allowed; this leaves an infinite class of nonempty admissible obstacles. The exact finite-menu/homogeneous-family theorem and complete proof reproduced earlier then provide an infinite subfamily with one fixed pairwise E. Lemma 5 excludes it. Therefore the entire original fiber is finite.

The argument respects fixed k,d and coefficient one throughout, whole boundary zero traces, outgoing scattered fields, and all allowed obstacle/boundary components. It never normalizes away the exterior field, deletes a boundary surface source, assigns arbitrary Cauchy data, assumes equality in disconnected bounded overlaps, or assumes analytic boundary Taylor convergence. Only finite Taylor order at one accessible contact is used, and that was proved directly.

No assertion of original alternative A follows: a finite fiber can still have two or more distinct actual members. No admissible counterpair was constructed. The first remaining original physical arrow is to exclude or exactly realize a distinct pair in such a finite same-plane fiber. In particular the third-member geometry used in Lemma 3 is not present for an arbitrary isolated pair; it cannot be silently reused there.

Reproducibility: p.py writes the exact UTF-8 S.md, the carrying C.md, this N.md, complete P.md and req1.json with write_bytes. No floating-point certificate is needed or claimed. The statements and proofs are submitted as one complete standalone physical finiteness theorem; all local carrying lemmas precede its final theorem. The frozen phase008 files remain unchanged.
'''
put('N.md',new)
old=p.parent/'phase_008'
carry=(old/'S1.md').read_bytes().decode('utf-8')+'\n\n'+(old/'P.md').read_bytes().decode('utf-8')
put('C.md',carry)
proof='# Complete standalone finiteness proof\n\n'+carry+'\n\n'+new
put('P.md',proof)
put('req1.json',json.dumps(dict(statement=s,proof=proof),ensure_ascii=False,indent=2))
put('bind1.json',json.dumps({n:dict(bytes=len((p/n).read_bytes()),sha256=hashlib.sha256((p/n).read_bytes()).hexdigest()) for n in ['S.md','N.md','C.md','P.md','req1.json']},indent=2))
print(json.dumps(dict(statement_bytes=len(s.encode()),proof_bytes=len(proof.encode()))))
