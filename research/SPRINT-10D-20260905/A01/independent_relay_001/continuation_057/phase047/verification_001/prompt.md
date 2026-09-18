Run_id: 20260918T020718Z_3dd19b98c5eb. Statement: # Exact global incidence-extraction test, with whole-wall conditions retained

This is a scoped standalone statement, not the original uniqueness theorem. Fix k>0 and d in S^2. Put H_mu(x)=integral exp(ik theta.x) dmu(theta), with unnormalized area measure dS on S^2. Outgoing far fields use s(r omega)=exp(ikr) f(omega)/r+O(r^-2). All obstacles below are bounded open one-sided C-infinity sets with connected exteriors; components are allowed.

(A) Suppose the SAME entire incidence q has actual total fields U_j=q+s_j on one or more such obstacles, with zero WHOLE boundary traces and a common outgoing far field f. On EACH actual exterior separately, conjugation gives the actual total field conjugate(U_j) with common entire incidence

Jq=conjugate(q)+H_h,    h(theta)=-ik/(2pi) conjugate(f(-theta)),

and common outgoing far field Jf(theta)=conjugate(f(-theta)). This operation is antilinear and its square is the identity. No equality through solids or inaccessible components is used. If q=c exp(ik d.x)+H_g with c nonzero and g a nonzero smooth density, no field obtainable from this one collection {U_j} by finitely many scalar linear combinations and these exact conjugations has pure incidence exp(ik d.x). Indeed the resulting incidence space is span_C{q,Jq}, and the plane has positive L2 distance from that span on every nonempty bounded open set. The positive constant depends on that set and the given fields; no uniform bound is claimed.

(B) For the same q=c exp(ik d.x)+H_g, there is no constant-coefficient finite-order differential operator P(partial) such that P(partial)q=exp(ik d.x). More generally the conclusion holds for any nonzero continuous density g. This is an incidence obstruction before imposing walls; it does NOT exclude variable-coefficient operators, coupled combinations of separately filtered fields, or nonlinear changes of geometry.

(C) For any one actual field U=q+s as in (B), define, wherever all evaluations are in its actual exterior,

A_L U(x)=L^-1 integral_L^(2L) exp(-iks) U(x+s d) ds.

As L tends to infinity, A_L U tends to c exp(ik d.x) in C^m on every fixed compact set, for every finite m. Consequently on each fixed old whole boundary the normalized trace c^-1 A_L U tends uniformly to the nonzero plane trace and has modulus at least 1/2 for all sufficiently large L. This conclusion applies separately to both members of an actual auxiliary same-data pair. The averaged fields have translated sources; they do not retain the original walls. If a zero extension of U is used, its full distributional source is alpha delta_boundary with alpha=partial_nu U, and averaging translates this entire source. No normal source is discarded.

(D) A concrete actual two-wall test, reconstructed here rather than assumed, is the following at k=1,d=e3,tau=1/1000:

q_tau=(1-i tau) sin(r)/r+tau cos(z), s_tau=tau exp(ir)/r,
V=q_tau+s_tau=sin(r)/r+tau cos(z)+tau cos(r)/r.

There are unique real analytic positive radial roots rho_n(theta) in |rho_n-n pi|<1/10, n=1,2, and the two radial interiors D_n have zero total field on BOTH entire boundaries, connected exteriors and the same nonzero outgoing far field tau. Their complete common-entire-incidence space is span_C(q_tau). This explicit pair and classification are antecedents of the present test, included with full proof, not new original-plane results. Here V is real and Jq_tau=q_tau, so time reversal produces no new incidence. For every L>=10000 and every |x|<=7,

|(2/tau) A_L V(x)-exp(iz)| <= 2(1+tau)/(tau(L-7))+1/L < 1/2.

Thus the extraction fails on BOTH whole old walls, quantitatively. Moreover for every L>1 the entire incidence A_L q_tau is NOT in span_C(q_tau). No outgoing common correction can make this SAME averaged incidence a same-data solution on both fixed obstacles. The same is true for the pure plane. Separate old-wall corrections therefore do not preserve a common far field. This does not prohibit changing the walls in a coupled construction.

(E) Suppose U=q+s on an actual connected exterior, q=c exp(ik d.x)+H_g with c nonzero and smooth g, and s is outgoing and NOT identically zero. For all sufficiently large |x|, q is nonzero and the normalized trial V=(exp(ik d.x)/q)U has the form exp(ik d.x)+w, with w satisfying the Sommerfeld condition and far field f/c. If V solves the homogeneous Helmholtz equation outside any sufficiently large ball, then g=0. Thus for nonzero g this exact pointwise normalization, even where it preserves old zero traces, fails the global homogeneous-field condition already in the remote exterior. It leaves an actual volume residual; it does not give a physical same-plane pair. No assertion is made about a different multiplicative factor or an additional coupled field/wall correction.

The elementary arithmetic certificate concerns only the stated uniform margins, not numerical PDE approximation. No new original-admissible same-plane pair, full-class uniqueness, physical continuation or formalization is asserted. Original Goal ACTIVE_UNRESOLVED.
. Proof:
# Complete proof, exact dependencies and physical applicability

## Definitions and foundation boundary

The original obstacle class and the SAME unit plane remain the goal. This proof addresses a proposed global operation on already actual whole-wall fields. It neither assumes nor constructs an original distinct same-plane pair. An incidence is an entire solution of (Delta+k^2)q=0 on real R^3. Here every constructed incidence is also holomorphic on C^3. A physical total field is smooth on its open exterior and up to the smooth boundary, with zero complete Dirichlet trace and an outgoing scattered part. The outward normal nu points from the obstacle into its exterior. The argument works on each connected exterior separately, even if two exteriors have additional inaccessible common components.

Only elementary complex/real analysis, Green's formula, the implicit function theorem, density of smooth compactly supported functions in H_0^1, and completeness of spherical harmonics are background. The exact scattering and measure consequences needed below are proved, as is the entire auxiliary-pair dependency. No earlier PASS, source hash, finite numerical point or uninspected inverse theorem is a premise. The explicit pair in section 6 is the earlier scalar example; its reuse is for a new global extraction test, not a new discovery claim.

Primary context checked in full where relevant: David Colton, 'Inverse Acoustic and Electromagnetic Scattering Theory', Inside Out: Inverse Problems, MSRI Publications 47 (2003), pp.67-110, paper_id Colton_MSRI47_2003, no arXiv identifier used. Actual primary PDF: https://library.slmath.org/books/Book47/files/colton.pdf. Its equations (2-3), (2-5), (2-6), Theorems 3.1-3.4 and the complete proofs of the relevant Rellich and operator assertions were read. They use the same exp(ikr)/(4pi r) fundamental solution and unnormalized sphere area, with S=I+ik F/(2pi) for L2 Herglotz densities. Their full-angle uniqueness theorem 3.5 is NOT a single-column theorem and is not imported. The plane atom is NOT treated as an L2 density. We reconstruct the needed identities directly for actual fields and finite angular measures below, rather than import a distributional extension of an operator theorem. No time-domain refocusing theorem is used.

## 1. Exterior representation and exact uniqueness facts

Write Phi_+(x,y)=exp(ik|x-y|)/(4pi|x-y|), Phi_-=conjugate(Phi_+) for real x,y. They satisfy (Delta_x+k^2)Phi_+=-delta_y and likewise for Phi_-. Let s be outgoing outside a compact set, and take a sphere Sigma_R enclosing that set, with normal pointing out of its interior. For |x|>R, Green's formula and the outgoing condition give

s(x)=integral_Sigma_R [s(y) partial_nu_y Phi_+(x,y)-Phi_+(x,y) partial_nu s(y)] dS_y.       (1)

Here is the usual justification of the outer-boundary removal. Apply the second Green identity in the annulus between Sigma_R and a large sphere, with a small sphere around x removed. The small sphere gives s(x) using the singularity -delta_x; the inner sphere has the opposite domain normal. For fixed x and large outer radius r, both Phi_+(x,y) and s(y) are O(r^-1), their outward derivatives equal ik times their value plus O(r^-2) (or an o(r^-1) remainder initially for s from the uniform Sommerfeld condition). The leading products cancel, leaving an integral tending to zero. The O(r^-1) bound for an exterior outgoing solution follows also from separation on an enclosing sphere: each spherical harmonic coefficient solves the radial Bessel ODE and its incoming term is excluded by Sommerfeld; the smooth fixed-sphere data give convergence outside any larger sphere. Once (1) is obtained, all uniform far-field and derivative expansions follow directly by differentiating this fixed-sphere integral. The same proof gives (1) with Phi_- for an incoming solution.

In particular

f(theta)=1/(4pi) integral_Sigma_R [s(y) partial_nu_y exp(-ik theta.y)-exp(-ik theta.y) partial_nu s(y)] dS_y.       (2)

This is smooth (indeed real analytic) in theta. Fixed spatial derivatives of s are O(|x|^-1) at infinity, with constants depending on the field and derivative order.

For clarity, zero far field implies zero outgoing field on a connected exterior. Expand on spheres outside Sigma_R in orthonormal spherical harmonics. The degree l,m coefficient has radial form a_lm h_l^(1)(kr). The Sommerfeld condition excludes h_l^(2). At each FIXED l,m its far-field coefficient is a_lm (-i)^(l+1)/k. If f=0 each coefficient is zero; completeness gives s=0 outside Sigma_R. Constant-coefficient elliptic solutions are real analytic on their open domains: a Green representation on a ball with evaluation points separated from its boundary gives a locally convergent differentiated analytic-kernel expansion. Overlapping balls propagate zero across the connected exterior. No unbounded-degree interchange is needed in the far-field argument.

An outgoing solution w with zero whole Dirichlet trace is zero. Integrate its equation times conjugate(w) in a truncated exterior. The volume integral is real and the inner boundary flux vanishes because the trace is zero. Thus the imaginary part of the outer flux is zero. Formula (1) and its differentiated expansion show its limit is k integral |w_infinity|^2. Hence the far field is zero, and the preceding argument applies. The same reasoning without an inner boundary shows that an entire solution outgoing outside a ball is identically zero. These are uniqueness statements; they do not erase the normal source on a Dirichlet wall.

Consequently an entire-incidence/outgoing decomposition, when it exists, is unique: subtract two decompositions and use entire-outgoing uniqueness. Any explicit smooth candidate with zero whole trace and outgoing remainder is the actual solution for its incidence. We do not need an independent existence theorem for the explicit test fields.

## 2. Angular measures, uniqueness, and the incoming-to-outgoing identity

For a finite complex Borel measure mu on S^2 define H_mu(x)=integral exp(ik theta.x) dmu(theta). Differentiation under the finite integral proves entire analyticity and the Helmholtz equation. In particular H_dS=4pi sin(kr)/(kr), by rotating x to the polar axis and integrating 2pi integral_-1^1 exp(ikr u) du.

The map mu -> H_mu is injective. If H_mu is zero, all its derivatives at zero give zero integrals of every monomial in theta. Restrictions of real coordinate polynomials form a unital algebra separating points on compact S^2, so their uniform closure is C(S^2) (real Stone-Weierstrass, applied separately to real and imaginary parts). Every continuous test has zero integral against mu; hence mu=0. If the waves agree only on a nonempty open set, analyticity first extends equality throughout R^3. This proves uniqueness also for mixtures of atoms and continuous densities; no L2 assumption is made on the atom.

The following kernel identity is exact for real x,y, including its removable diagonal value:

Phi_-(x,y)-Phi_+(x,y)
 =-i sin(k|x-y|)/(2pi|x-y|)
 =-ik/(8pi^2) integral_S2 exp(ik theta.(x-y)) dS_theta.       (3)

Conjugate (1), subtract from it the outgoing layer with the CONJUGATED Cauchy data on Sigma_R, and apply (3), including its normal y derivative. The difference is an entire Herglotz wave. Using (2), its density is exactly

h(theta)=-ik/(2pi) conjugate(f(-theta)).                    (4)

Thus, outside Sigma_R,

conjugate(s)=H_h+w,
w(x)=integral_Sigma_R [conjugate(s(y)) partial_nu_y Phi_+(x,y)-Phi_+(x,y) partial_nu conjugate(s(y))] dS_y.       (5)

This w is outgoing and its far field is

w_infinity(theta)=conjugate(f(-theta)).                    (6)

For any actual exterior containing Sigma_R's outside, define w=conjugate(s)-H_h on the ENTIRE actual exterior. This agrees with (5) outside the sphere, solves Helmholtz on the actual exterior, and is outgoing. It is not an extension of the layer formula through an obstacle; it is defined from the already existing field there. Formula (4) depends only on f, not on hidden interior Cauchy data.

## 3. Whole-wall conjugation, its orbit, and the single-atom obstruction

On each actual exterior put Jq=conjugate(q)+H_h and Js=conjugate(s)-H_h. Then Jq+Js=conjugate(U), which is zero on that entire boundary. Equations (4)-(6) show that if several obstacles shared q and f, they now share Jq and Jf=conjugate(f(-theta)). No Rellich identification in buried components has been used. This map on physical solutions is antilinear, because conjugation is antilinear and so is (4).

It is an involution, not a procedure generating an unlimited list of independent illuminations. Indeed the second density is h_2(theta)=-ik f(theta)/(2pi), whereas the density of conjugate(H_h) is conjugate(h(-theta))=+ik f(theta)/(2pi). They cancel, giving J(Jq)=q; direct conjugation of the total field gives the original U and the same s. Hence any finite sequence of complex scalar linear combinations and this conjugation, starting from a single common field collection, stays in span_C{U,conjugate(U)}. Its incidences are precisely contained in span_C{q,Jq}; conversely any such scalar combination is an actual zero-trace solution with the corresponding outgoing remainder on each old exterior. The identity J^2=I concerns this full field operation, not the far-field-only refocusing operator F^*F used in other settings.

Now q=c p_d+H_g with c nonzero and smooth nonzero g. Its finite angular measure is c delta_d+g dS. The measure of Jq is

conjugate(c) delta_-d + [conjugate(g(-theta))-ik conjugate(f(-theta))/(2pi)] dS.       (7)

Suppose A q+B Jq=p_d. Equality of finite angular measures implies, at the atom -d, B conjugate(c)=0, since d and -d are distinct. Thus B=0. At d it gives A c=1. The absolutely continuous part now gives A g=0, contradicting g nonzero. This proves the asserted impossibility without assuming any spectral simplicity or particular obstacle geometry.

The same obstruction cannot be evaded by a sequence of scalar coefficients with a convergent incidence limit. On any nonempty bounded open set O, q and Jq are linearly independent in L2(O): a linear dependence extends by analyticity to all space and is ruled out by their distinct nonzero atoms. Their Gram matrix is therefore positive definite. Its finite-dimensional range is closed in L2(O). The plane is not in that range by the preceding argument, so its distance is a strictly positive number. This number is not claimed uniform as the obstacle, q or O varies.

## 4. The differential-filter repair fails before boundary matching

Let P(partial) be any polynomial in the constant derivatives, with complex coefficients. Applying it to a finite-measure wave multiplies the measure by P(ik theta), by differentiation under the integral. If P(partial)(c p_d+H_g)=p_d, angular-measure uniqueness gives P(ik theta)g(theta)=0 almost everywhere and c P(ik d)=1.

Since continuous g is nonzero, it is nonzero on some nonempty relatively open part of S^2. There P(ik theta)=0. The restriction of this polynomial to the connected real analytic sphere is analytic; its zero on an open set extends to the whole sphere by overlapping analytic charts. In particular P(ik d)=0, contradicting c P(ik d)=1. This proves (B). The same reasoning applies to a nonzero continuous density together with finitely many atoms when one attempts to isolate a nonzero one of those atoms.

This is not a claim that all operators preserving Helmholtz fields are polynomials. It does not exclude separately filtered combinations of U and its conjugate, nonlocal operators, or geometry changes. Nor do arbitrary derivatives preserve a wall: for example on an exact Dirichlet wall, a directional derivative has trace (v.nu) partial_nu U, not zero in general. Even a successful incidence filter would have a separate complete trace obligation.

## 5. Translation averaging: plane extraction and loss of the fixed walls

For x in any fixed compact K and L sufficiently large, x+s d lies outside a sphere enclosing the obstacle for every s in [L,2L]. Thus A_L U is well defined and solves Helmholtz in a neighborhood of K. It is not assumed to satisfy the old wall conditions.

The plane contribution is exactly c p_d. For the density contribution, Fubini gives

A_L H_g=H_{K_L g},
K_L(theta)=L^-1 integral_L^(2L) exp(ik s(theta.d-1)) ds.       (8)

We have |K_L|<=1, and K_L(theta)->0 for every theta !=d. The exceptional point has area measure zero. Since g is integrable, dominated convergence shows integral |K_L g| ->0. A derivative in x merely adds a bounded factor (ik theta)^beta. Uniformly on real compact sets |exp(ik theta.x)|=1. Therefore this contribution tends to zero in every C^m(K). The outgoing part and all its fixed derivatives are O((L-sup_K|x|)^-1), uniformly over the averaging interval, by (1). Its average also tends to zero. This proves A_L U -> c p_d in C^m(K).

Choose K containing all the fixed old boundaries. Since |p_d|=1 on real space, uniform convergence gives |c^-1 A_L U|>=1/2 on each WHOLE old boundary for sufficiently large L. This is the opposite of a whole-wall endpoint. For a pair the same argument is applied in each exterior; far away the fields agree if their original incidences and far fields agree, but that does not confer a zero trace at the old walls after translation.

Sources make the loss explicit. Extend one physical U by zero inside its obstacle. For any smooth compactly supported test phi, Green's identity over the exterior, whose inner normal is -nu, gives

< (Delta+k^2) U_tilde, phi >
=integral_boundary [U partial_(-nu)phi-phi partial_(-nu)U] dS
=integral_boundary phi partial_nu U dS.                  (9)

The trace is exactly zero, so only that trace term vanishes; the signed normal layer alpha delta_boundary, alpha=partial_nu U, remains. Translation gives the source supported on boundary(D-s d) with the translated density, and linear averaging gives its complete weighted integral over s. On any fixed compact these supports eventually leave, but they have not been deleted from the finite-L field. For a pair there is one such identity for each source, including any common components. The limit plane on fixed compacts is consistent with the sources escaping to infinity and with its nonzero old traces. No vanishing-moment implication is used.

For each finite L, A_L q remains entire and A_L s is outgoing outside the compact union of translated obstacle closures. The latter statement follows directly from integrating the translated fixed-sphere representations: on a sphere enclosing that union the outgoing asymptotics are uniform for the finite interval of translations. This does not make that union an asserted admissible zero-wall obstacle, or turn the old boundaries into zero walls.

## 6. Complete actual auxiliary two-wall hostile test

We give the entire needed antecedent proof for the explicit test rather than invoke its old accepted label. Work first at k=1,d=e3. Put tau=1/1000, r=|x|, z=x_3,

V=sin(r)/r+tau cos(z)+tau cos(r)/r,
q_tau=(1-i tau) sin(r)/r+tau cos(z), s_tau=tau exp(ir)/r.       (10)

The sum identity is exact. The power series for sin(r)/r is sum_m (-1)^m (x.x)^m/(2m+1)!, entire on C^3; the radial ODE shows its Helmholtz equation. The cosine is entire Helmholtz as well. The monopole s_tau is outgoing and homogeneous off 0, with far field tau and radial radiation residual -tau exp(ir)/r^2.

To construct the walls put W(r,mu)=rV=sin r+tau cos r+tau r cos(r mu), mu=theta_3. In I_n=[n pi-1/10,n pi+1/10], n=1,2, elementary 3<pi<22/7 gives 0<r<32/5. For |mu|<=1,

|W-sin r| <=tau(1+32/5)=37/5000,
|W_r-cos r| <=tau(1/10+1+32/5)=3/400.       (11)

At either endpoint |sin r|=sin(1/10)>=1/10-(1/10)^3/6=599/6000>37/5000. On I_1, cos r<=-199/200; on I_2, cos r>=199/200. Hence W is strictly decreasing on I_1 and increasing on I_2, with |W_r|>=199/200-3/400=79/80. Opposite endpoint signs give one root rho_n per direction. Analytic implicit function and uniqueness give a globally real analytic function rho_n(theta); theta ->theta_3 is analytic also at the poles. Positive radial graphs are embedded one-sided analytic boundaries of bounded open star-shaped sets containing 0. Their exteriors are connected by radial escape paths to a larger sphere. The disjoint radial bands give strict nesting and distinctness, and both lie in |x|<7. The whole zero traces follow directly from W(rho_n,theta_3)=0. By section 1 uniqueness, s_tau is the actual scattered field of q_tau for BOTH obstacles, with no exterior source.

For completeness V<0 in the entire connected shell Omega=D_2\closure(D_1). In the portions of the endpoint bands between the roots this follows from the derivative signs. In [pi+1/10,2pi-1/10], sin r<=-sin(1/10), while the perturbation is bounded by 37/5000, so W<0 there as well. Let v=-V>0. It is smooth on the closed shell, zero on its boundary, and solves (Delta+1)v=0.

The entire complex Dirichlet eigenspace of that shell at eigenvalue 1 is span_C(v). Indeed for f compactly supported and smooth, set f=vw and integrate

integral (|grad f|^2-|f|^2)=integral v^2 |grad(f/v)|^2.       (12)

To check it directly, |grad(vw)|^2=v^2|grad w|^2+grad v.grad(v|w|^2); integrate the latter term using -Delta v=v. For a weak H_0^1 eigenfunction phi at 1, its form value is zero. Approximate phi in H^1 by compactly supported f_j. The form values tend to zero. On each interior compact, division by the positive smooth v is continuous in H^1; (12) therefore gives grad(phi/v)=0 there. Connectedness forces phi/v constant. This proof needs no assumed uniform gap or simplicity citation.

Let now any entire q have equal outgoing far fields on these two FIXED obstacles. Rellich gives equality in the connected outer exterior. The inner total U_1 therefore has zero outer trace and zero inner trace, so belongs to H_0^1(Omega) and is a scalar multiple of V in the shell. Both fields are homogeneous on the connected inner exterior (0 lies inside D_1), and analytic continuation gives U_1=aV throughout that exterior. Hence q-aq_tau=a s_tau-s_1 is entire and outgoing outside a ball; section 1 gives q=a q_tau. Conversely every such multiple is explicitly shared. This proves the complete incidence-space classification used in the test. It does not assume equality through either solid.

The angular measure of q_tau is

(1-i tau)/(4pi) dS + (tau/2)(delta_e3+delta_-e3).       (13)

The unit plane is not a multiple: its atom at -e3 is zero whereas its atom at e3 is one. This is an antecedent fact of this explicit auxiliary pair, not a general plane exclusion.

The field V is real. Formula (4) has constant h=-i tau/(2pi), so H_h=-2i tau sin(r)/r. It follows directly that Jq_tau=q_tau. Exact time reversal cannot change its incidence at all.

Now for |x|<=7 and L>7, r_s=|x+s e3|>=L-7. The radial terms of V have magnitude at most (1+tau)/(L-7). The cosine term splits exactly as

exp(-is) tau cos(z+s)= (tau/2) exp(iz)+(tau/2) exp(-iz) exp(-2is).

The modulus of integral_L^(2L) exp(-2is) ds is at most 1. Therefore

|(2/tau) A_L V-exp(iz)| <=2(1+tau)/(tau(L-7))+1/L.       (14)

The right hand side decreases for L>7. At L=10000 its exact rational value is 20029993/99930000, strictly below 1/2. This proves the uniform bound on the entire ball, hence on both whole walls, not just samples.

Finally the entire averaged incidence has measure obtained by multiplying (13) by K_L in (8). Its +e3 atom is tau/2, whereas its -e3 atom is (tau/2)K_L(-e3). For L>1, |K_L(-e3)|<=1/L<1. If A_L q_tau=a q_tau, the +e3 atom would force a=1 and the -e3 atom would force K_L(-e3)=1, a contradiction. The classification above consequently rules out any shared outgoing solution for this averaged incidence on the same fixed pair, including any proposed common outgoing repair to both old walls. If separate boundary corrections are made on the two obstacles, uniqueness identifies them as the separate scattering problems for A_L q_tau; they cannot have equal full far fields. This statement does not require an estimate on their size or a limiting-domain argument.

Scaling x -> kx and rotating e3 to d supplies the same explicit auxiliary test for any fixed k,d, with physical radii rho_n/k and translated distances L/k. The unit coefficient is used only for the normalized extracted plane. At no finite L are the old walls asserted zero for that plane.

## 7. Pointwise incidence normalization: global radiation rigidity

This is a further executed repair, not an assumed property of multiplication. It tests an operation that would preserve both old zero sets wherever the factor is regular, while replacing the incidence algebraically by the unit plane. Let q=c p_d+H_g with c nonzero and smooth g, and let s be a nonzero outgoing solution on an actual connected exterior. No particular shell, spectral multiplicity or geometry is assumed.

First H_g and each of its fixed derivatives are uniformly O(r^-1) as r=|x| tends to infinity. Here is a direct proof of the needed estimate, avoiding an unproved angular asymptotic. For omega=x/r write

H_g(r omega)=2pi integral_-1^1 exp(ikr t) M_omega(t) dt,
M_omega(t)=(2pi)^-1 integral_0^(2pi) g(t omega+sqrt(1-t^2)e_phi) dphi,

where e_phi runs round the unit circle orthogonal to omega. Choose a smooth extension G of g to a neighborhood of the closed unit ball, for example a radial cutoff times g(x/|x|), zero near the origin. Its first two derivatives are bounded. For -1<t<1 differentiation of the displayed average gives DG(y) dotted with omega-t e_phi/sqrt(1-t^2). The circle integral of DG(t omega).e_phi is zero. Subtract that constant vector in the potentially singular term and use

|DG(t omega+sqrt(1-t^2)e_phi)-DG(t omega)| <= ||D^2 G||_infinity sqrt(1-t^2).

It follows that |M'_omega(t)| is uniformly bounded, and M_omega extends Lipschitz to [-1,1], with M_omega(1)=g(omega), M_omega(-1)=g(-omega). Integration by parts in t now gives |H_g(r omega)|<=C/r uniformly in omega. Each spatial derivative is the same integral with smooth density (ik theta)^beta g(theta), so the same proof applies to all fixed derivatives.

Set m=p_d/q=1/(c+exp(-ik d.x)H_g). The denominator has modulus at least |c|/2 outside a sufficiently large ball. There m=c^-1+O(r^-1) and grad m=O(r^-1). Define V=mU=p_d+w, w=m s. From section 1, s=exp(ikr)f(omega)/r+O(r^-2), and (partial_r-ik)s=O(r^-2). Consequently

w=exp(ikr) f(omega)/(c r)+O(r^-2),
(partial_r-ik)w=(partial_r m)s+m(partial_r-ik)s=O(r^-2).       (15)

Thus w has the stated Sommerfeld behavior even before the homogeneous equation is imposed. This is not yet a physical scattered field: the PDE is an independent condition.

If V solved (Delta+k^2)V=0 outside a ball, then w would be a homogeneous outgoing field there. The difference w-c^-1 s would also be homogeneous and outgoing, with ZERO full far field by (15). Rellich on this remote connected exterior makes that difference zero. Hence (m-c^-1)s=0 throughout that open exterior. The nonzero outgoing s cannot vanish on every open subset there, by the analyticity and continuation in section 1; thus there is a nonempty open set on which s is nonzero. On it m=c^-1, equivalently q=c p_d. The entire difference H_g then vanishes identically by analyticity, and the angular-measure uniqueness in section 2 gives g=0. This proves (E).

For reference the actual residual has an exact local formula wherever q is nonzero:

(Delta+k^2)(mU)=U Delta m+2 grad m.grad U
=s Delta m+2 grad m.grad s
=2 grad m.(grad s-s grad q/q).                            (16)

The middle equality uses q Delta m+2 grad q.grad m=0, which follows from mq=p_d and the equations for q and p_d. All products here are complex bilinear, not Hermitian. For nonzero g and s, (16) is not identically zero in ANY remote exterior, by the preceding argument. Multiplication may preserve old zero traces where regular, but it introduces this nonzero volume residual. Solving it away while keeping both walls is a separate, unproved coupled physical problem. Neither its removal nor source-free admissibility follows from a small asymptotic residual.

## Final deduction and first unsupported physical implication

Sections 2-3 prove (A), section 4 proves (B), section 5 proves (C), section 6 proves (D), and section 7 proves (E), with every needed antecedent included. The computation appended below verifies only elementary rational margins and the exact bound in (14). It is not a cutoff experiment, approximate field or interval substitute for the displayed full proofs.

The tested construction route fails at precise steps: operations that retain the fixed walls in (A) do not remove the auxiliary smooth incidence; the differential repair cannot remove that density at all; the averaging operation that does isolate a plane loses the full old traces, and the explicit pair admits no common outgoing old-wall correction. Finally, pointwise normalization preserves zeros where regular but fails the actual remote homogeneous PDE by (E). This does not prove an obstruction for a new coupled change of BOTH physical walls, for independent multiple starting fields, or for an original pair if one exists. No final original uniqueness or counterpair is claimed. Exactly the original task, not this diagnostic, remains unresolved.


## Exact arithmetic source

```python
from fractions import Fraction as F
from pathlib import Path
import json

tau=F(1,1000)
radial_upper=2*F(22,7)+F(1,10)
perturb=tau*(1+F(32,5))
derivative_perturb=tau*(F(1,10)+1+F(32,5))
sin_lower=F(1,10)-F(1,10)**3/6
derivative_lower=1-F(1,10)**2/2-derivative_perturb
L=F(10000)
average_error=2*(1+tau)/(tau*(L-7))+1/L
out={
 'scope':'Exact rational margins only; no numerical PDE or original pair certificate',
 'radial_upper':str(radial_upper),
 'radial_upper_lt_32_over_5':radial_upper<F(32,5),
 'perturb':str(perturb),
 'sin_lower':str(sin_lower),
 'opposite_endpoint_margin':str(sin_lower-perturb),
 'derivative_perturb':str(derivative_perturb),
 'derivative_lower':str(derivative_lower),
 'average_error_at_L10000':str(average_error),
 'whole_ball_error_lt_half':average_error<F(1,2),
 'whole_trace_lower':str(1-average_error)
}
assert radial_upper<F(32,5)
assert sin_lower>perturb and derivative_lower==F(79,80)
assert average_error==F(20029993,99930000) and average_error<F(1,2)
print(json.dumps(out,indent=2))
Path(__file__).with_name('CERT.json').write_text(json.dumps(out,indent=2)+'\n',encoding='utf-8')

```

## Actual exact arithmetic output

```json
{
  "scope": "Exact rational margins only; no numerical PDE or original pair certificate",
  "radial_upper": "447/70",
  "radial_upper_lt_32_over_5": true,
  "perturb": "37/5000",
  "sin_lower": "599/6000",
  "opposite_endpoint_margin": "2773/30000",
  "derivative_perturb": "3/400",
  "derivative_lower": "79/80",
  "average_error_at_L10000": "20029993/99930000",
  "whole_ball_error_lt_half": true,
  "whole_trace_lower": "79900007/99930000"
}

```


Use AGENTS.md to verify the above proof for the statement.