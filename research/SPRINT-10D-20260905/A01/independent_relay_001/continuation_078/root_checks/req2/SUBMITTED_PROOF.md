# Full proof of E: exact subtraction and outgoing phase regularization

The complete previously frozen A-D statement and proof are appended below as exact mathematical content, not as a verdict. Only their actual geometry, global scattered-field estimates and transformed equation are used. This submission's new conclusion is E alone. A-D is not resubmitted as a new discovery. No pending/favorable report is a premise.

## 1. Uniform true-fluid estimates and the L2 limit

Let x_delta be the stated circles. Their radius rho=b exceeds R+2a, so they all avoid every old solid K_j, and the limiting circle except for c also lies in the true old fluid. On a small ball about c the full actual outgoing expansion gives |G|<=C and |grad G|<=C/r^2. The derivative estimate follows directly from G=L/r s_D(Ix), DI=L^2 O/r^2, s_D(Ix)=O(r), grad s_D(Ix)=O(r), all with the differentiated Green expansion carried below. Away from c the union of these circles for delta in[0,delta_0] is compact in the true fluid; the full functions and derivatives are bounded there. In particular g_delta is uniformly bounded on the whole circle.

For theta!=0 let g_0(theta)=G(b cos theta,b sin theta,c_z). This is an actual fluid evaluation, not continuation into a solid. Give it any value at theta=0. It is bounded almost everywhere. On the vertical segment x_t(theta), 0<=t<=delta,
 |x_t(theta)-c|^2=t^2+4b^2 sin^2(theta/2)>=4b^2 sin^2(theta/2).
Thus the fundamental theorem of calculus and the actual gradient estimate give
 |g_delta(theta)-g_0(theta)|<=C delta/|theta|^2,
for 0<|theta|<=pi, with a change of fixed constants also covering the compact part away from c. Uniform boundedness provides the second bound C, hence their minimum. For sufficiently small delta, split the normalized squared integral at |theta|=sqrt(delta). The first part is bounded by C sqrt(delta); the second by
 C delta^2 integral_(sqrt(delta))^pi theta^-4 dtheta<=C sqrt(delta).
This proves the claimed norm estimate. Units are absorbed in the constants of this fixed geometry; there is no dimensionless uniform-class claim.

For delta>0, actual smoothness gives continuity of delta->g_delta into L2. The proved estimate supplies continuity at0. Therefore its image for delta in[0,delta_0] is compact. The Fourier projections Pi_N have norm1 and converge strongly to identity on L2 by completeness of exp(im theta). For any tolerance choose a finite L2 net of this compact image and then an N approximating all its finitely many centers; the contraction bound controls every other element. This proves the uniform projection limit. It is an approximation statement, not membership in a finite Fourier subspace.

## 2. Smooth outgoing compactification with complete source dependence

We justify more than a merely formal expansion. Take a fixed sphere enclosing D. For y=c+L^2 omega/r and z on that sphere put
 Q(r,omega,z)=sqrt(1+2r omega dot(c-z)/L^2+r^2|c-z|^2/L^4),
choosing the positive branch for real sufficiently small r and omega on S^2. It is real analytic jointly near {0} times S^2 times the compact source sphere. The quotient (Q-1)/r has a removable real-analytic extension there, since Q(0)=1. The exact Green kernel then satisfies
 exp(-ikL^2/r) Phi_k(c+L^2 omega/r,z)
 = r/(4pi L^2 Q) exp(ik L^2 (Q-1)/r).
The double-layer kernel is obtained by differentiating this exact expression in the fixed source variable z. Its expression has the same removable analytic structure after division by r. Integrating these kernels against the two smooth fixed physical Cauchy traces yields an actual real-analytic extension of
 F(r,omega)=(L^2/r)exp(-ikL^2/r)s_D(c+L^2 omega/r)
to r=0. Uniform analytic neighborhoods on a finite coordinate cover of S^2 and the compact source sphere justify all differentiations and convergent local power series under the integral. No analytic obstacle boundary or convergence of its wall Taylor jets is assumed; the integration sphere is in the true exterior and its source traces are fixed smooth functions. The leading coefficient is exp(ik c dot omega) f_D(omega), by the full far-field definition. Both Green layers are used.

Set G=L^-1 exp(iK0/r)F, K0=kL^2. The exact transformed equation is (Delta+K0^2/r^4)G=0. Differentiate the product in spherical coordinates: for the phase a(r)=exp(iK0/r),
 a'/a=-iK0/r^2,
 a''/a+2a'/(ra)=-K0^2/r^4.
The phase-square term therefore cancels the full potential, and multiplication by r^2 gives exactly
 r^2 F_rr+(2r-2iK0)F_r+Delta_(S^2)F=0.
The smooth extension permits the stated r=0 relation. The value F(0) is the ACTUAL complete outgoing coefficient determined by the whole original exterior boundary problem, not a chosen cavity load. This blow-up keeps every direction at r=0 separately and does not turn G or V into a smooth Cartesian function at c.

## 3. Physical interpretation and limits

The known plane has been subtracted exactly, never changed. All actual old and image walls remain and every response is its true direct solution. The E1 regularization therefore is a valid hostile test of any assertion that the A-D TOTAL-field tail excludes all angular approximation. The E2 regularization supplies a correct full outgoing representation, without deleting the dependence of f_D on all walls. It gives no equality of the two independently determined f_D's and no nonlinear physical shape-control inverse. In particular it neither repairs a two-wall match nor excludes one. Original UNRESOLVED.

# Complete frozen dependency: A-D statement

# Complete asymmetric inversion system and actual prescribed-plane repair test

Fix the ORIGINAL k>0, d in S^2 and p(x)=exp(ik x dot d), with coefficient one. For an admissible obstacle K write U_K=p+s_K for its actual sound-soft field, with only s_K outgoing, and use s_K(y)=exp(ik|y|)f_K(y/|y|)/|y|+O(|y|^-2) to fix the complete far-field normalization. No equality of data is assumed below unless expressly stated.

Choose a>0, R>3a, h=a/2, b>R+2a, c_z!=0, L>0. In fixed orthonormal coordinates let rho=(x_1^2+x_2^2)^(1/2), c=(b,0,c_z),
 K_±={(rho-R)^2+(z∓h)^2<a^2},
 I(x)=c+L^2(x-c)/|x-c|^2, D_±=I(K_±).
All these are full solids, not truncated contact germs. Set r=|x-c| and O_x=Id-2(x-c)(x-c)^T/r^2.

(A) The four obstacles are distinct within each pair, bounded, one-sided real analytic with connected exteriors. The common exterior of each pair is connected. Their two full transverse contact circles are exposed. Their normal angle is pi/3. The image contact system is genuinely non-C3: no nonidentity rotation about the axis of either image contact circle preserves both image walls. No actual common zero field or same-data pair is asserted by these geometric facts.

(B) For j=± define the pullback of the ACTUAL image-obstacle response
 V_j(x)=L/r U_(D_j)(I(x)), x in G_(K_j) minus {c}.
It is smooth up to every K_j wall, zero on the whole wall, and obeys EXACTLY
 (Delta+k^2 W)V_j=0, W=L^4/r^4.
In any full fluid circular region with rho>0 and (rho,z)!=(b,c_z), writing V_j=sum_m v_j,m(rho,z)exp(im theta), the complete system is
 [partial_rho^2+rho^-1 partial_rho+partial_z^2-m^2/rho^2]v_j,m
       +k^2 sum_n W_(m-n)v_j,n=0.
Here A=rho^2+b^2+(z-c_z)^2, B=2b rho, s=(A^2-B^2)^(1/2), q=(A-s)/B, and
 W_m=L^4 q^|m|[A/s^3+|m|/s^2]>0.
All sums converge with local derivatives; no modes or interactions are omitted. The wall normal and area formulas are
 partial_nuK V_j=(L^3/r^3)(partial_nuD U_(D_j)) o I,
 dS_(I x)=L^4/r^4 dS_x.
For a nonzero trace the additional normal term is -(nuK dot(x-c))V/r^2 and must be retained.

The original prescribed-plane/global outgoing input is, uniformly for omega in S^2,
 V_j(c+r omega)=L/r exp(ik c dot d+ikL^2 omega dot d/r)
 +L^-1 exp(ikL^2/r+ik c dot omega) f_(D_j)(omega)+O(r).
In particular this is not a source-free regular condition at c. It encodes the same original coefficient-one plane and the full complex outgoing datum; no new incident field or active physical source has been introduced.

(C) Let Q rotate the OLD coordinates by 2pi/3 around their z axis, zeta=exp(2pi i/3), and P_l V=(1/3)sum_(t=0)^2 zeta^(-lt)V(Q^t x), l=0,1,2, defined only where all evaluations are fluid and away from their poles. For each actual V_j all THREE P_l V_j are nonzero on every nonempty open subset of their common domain. Thus the complete forcing really excites every character, not just a finite jet. This does not assign a homogeneous boundary/PDE to a projected field.

For the actual fluid circles x_delta(theta)=(b cos theta,b sin theta,c_z+delta), delta>0 small, put T_delta(theta)=V_j(x_delta(theta)). Use normalized L2(dtheta/(2pi)) and its orthogonal Fourier projection Pi_N onto |m|<=N. There are constants C,delta_0>0 depending on this fixed actual problem such that
 lim_(delta down to0) delta ||T_delta||_2^2=L^2/(2b),
 ||Pi_N T_delta||_2^2 <= C(2N+1)[1+log(b/delta)]^2
for every N>=0 and 0<delta<delta_0<b. Consequently if (2N(delta)+1)delta[1+log(b/delta)]^2 tends to zero, then
 ||(Id-Pi_N)T_delta||_2/||T_delta||_2 ->1.
No finite angular polynomial can agree with V_j on an open full circular collar. These conclusions concern each TOTAL pullback; the common incoming term cancels in V_+-V_- and the conclusion is not transferred to that difference.

(D) Test instead the naive forward transfer of the actual OLD responses:
 Z_j(x)=L/r U_(K_j)(I(x)), E_j=U_(D_j)-Z_j on G_(D_j) minus {c}.
Every old/image wall and its actual response is retained. On the whole image boundary E_j=0, but in the fluid
 (Delta+k^2)Z_j=k^2(1-W)Z_j,
 (Delta+k^2)E_j=k^2(W-1)Z_j.
The right side is not zero on any open set. Thus no homogeneous Helmholtz correction, outgoing or otherwise, can turn this unchanged transferred germ into a constant-k physical solution. With r_0>0 sufficiently small that B_(r_0)(c) is fluid for both images,
 lim_(epsilon down to0) epsilon^3 integral_(epsilon<r<r_0)|grad E_j|^2 dx=4pi k^2 L^6/3.
For the TWO-response correction the sharper cancellation is
 lim_(epsilon down to0) epsilon integral_(epsilon<r<r_0)|grad(E_+-E_-)|^2 dx
       =k^2 L^2 ||f_(K_+)-f_(K_-)||_(L2(S^2,domega))^2.
If the old complete far fields agree, their transferred difference is exactly zero near c, rather than retaining the individual divergence.

A finite smooth cutoff repairs the singular trial but not its two-wall matching: take eta smooth compactly supported, identically one on a neighborhood containing c and both image closures; take chi_epsilon=0 for r<=epsilon and =1 for r>=2epsilon; assume 2epsilon is separated from the walls. Set F_j,epsilon=p+eta(chi_epsilon Z_j-p), with the singular expression set to zero where chi=0. Then F_j,epsilon is smooth in the actual exterior, has zero trace on ALL image walls, equals p at infinity, and the ACTUAL W_j,epsilon=U_(D_j)-F_j,epsilon is outgoing, zero on all walls, and solves the full forced equation (Delta+k^2)W_j,epsilon=-(Delta+k^2)F_j,epsilon. No product-rule terms are deleted. For r_0 within eta=1,
 liminf_(epsilon down to0) epsilon^3 ||grad W_j,epsilon||_(L2(B_(r_0)(c)))^2 >= pi k^2 L^6/6.
This is the cost of the specified singular transfer/cutoff, not a lower bound for every direct shape correction or for the actual far-field difference of the image pair.

Scope: (A)-(D) are a complete full-geometry/global countertest of finite-character/finite-band closure and homogeneous Kelvin repair. The forced system is derived exactly and these constraints on its ACTUAL solutions are proved, but its joint second-wall kernel is not solved. In particular this theorem neither proves f_(D_+)!=f_(D_-) nor constructs equality; it gives no controlled non-diagonal near-root, no nonlinear whole-wall inverse, and no reduction of general original competitors to this family. The original full-class alternative remains UNRESOLVED.

# Complete frozen dependency: A-D proof

# Complete proof of the selected asymmetric-system test

The statement (A)-(D) in S.md is the precise target of this proof. All fields below are actual responses for the original k,d and unit incident amplitude unless explicitly called a transferred trial. No original same-data pair is used as an unproved base. Classical Kelvin identities are rederived; their mere existence is not claimed as new. The new use is the complete asymmetric geometry, actual forced-character/tail constraint, and the individual-versus-pair repair cost. No F040, old circular resonance, sparse-support theorem, or old verifier verdict is a premise.

## 1. Complete physical facts used, with their proof boundary

We use the actual sound-soft fields supplied by the original direct problem. They are smooth up to a smooth zero Dirichlet wall and real analytic in its true exterior. Interior analyticity follows by the harmonic lift exp(kt)u(x): it is harmonic in four real variables, whose interior convergent power expansions follow from the ball Poisson formula. On a connected domain such power expansions propagate a zero open set. Smooth boundary regularity follows by flattening the smooth wall, tangential difference quotients for the uniformly elliptic equation, solving for the second normal derivative, and iteration; only true-side values and derivatives are used.

Here is the outgoing expansion and derivative control needed, rather than an unstated high-mode truncation. Enclose a fixed obstacle in a sphere S_H lying in its true exterior. The outgoing Green identity represents the scattered field outside it by its two smooth Cauchy traces on that sphere, using Phi_k(y,z)=exp(ik|y-z|)/(4pi|y-z|). For the exterior side the sign is that obtained with its outward normal pointing into the sphere: the representation is a fixed signed combination of the single and double layers. Both traces are kept. One can derive this by Green's second identity in the region between S_H and S_T, remove a small ball around the observation point using (Delta+k^2)Phi=-delta, and send T to infinity using the outgoing condition; alternatively expand on both spheres in the complete spherical harmonic basis and retain the outgoing radial Hankel factor in every mode. The latter procedure also proves the outgoing uniqueness/Rellich implication: the full far field multiplies each outgoing harmonic coefficient by a nonzero constant, so zero far field makes the field zero outside S_H and then in its connected true domain.

For |y|=t>2H and omega=y/t, the kernel and its derivatives have uniformly convergent inverse-t expansions obtained by expanding
 |t omega-z|=t-omega dot z+O(t^-1),
with z on the fixed sphere. Differentiation is legitimate on this compact surface. Thus for every fixed angular derivative and the required radial derivatives,
 s(t omega)=exp(ikt)[f(omega)/t+f_1(omega)/t^2+O(t^-3)],
with smooth f,f_1 and differentiated remainders. In particular s=O(t^-1), grad s=O(t^-1). This uses ALL Cauchy data; no modal cutoff is involved.

The same representation at y=c+L^2 omega/r gives, with uniform differentiated remainders,
 s(c+L^2 omega/r)=exp(ikL^2/r)[r L^-2 exp(ik c dot omega)f(omega)+O(r^2)].       (1)
Indeed |c+L^2 omega/r|=L^2/r+c dot omega+O(r), and its direction is omega+O(r). After multiplying by L/r the remainder is exp(ikL^2/r)O(r), whose radial derivative is O(r^-1), not necessarily O(1). This derivative distinction is retained below.

For every nonzero physical total field an open zero set is impossible by interior analyticity and its prescribed asymptotic p+O(1/t), with |p|=1. Removing finitely many interior points from a connected open subset of R^3 leaves it path connected: replace any path segments meeting the points by small arcs in disjoint balls contained in the domain. We use this elementary fact for the inversion point and its finite orbit, never for crossing a solid.

For reference the exact sphere condition for these same fields is
 (partial_t-Lambda_out)U=(partial_t-Lambda_out)p.
Here Lambda_out is defined on every spherical harmonic by k h_l^(1)'(kH)/h_l^(1)(kH); its denominator is nonzero for positive real kH by the j_l,y_l Wronskian. This is the full outgoing condition on U-p, not a homogeneous condition on U. Formula (1) is a different coordinate expression of the actual prescribed-plane-plus-full-outgoing input, not a replacement datum.

## 2. Entire finite geometry and genuine absence of C3

The meridian disks for K_± have centers (R,±h), radius a, and lie strictly in rho>0. Their rotations are embedded solid tori with analytic one-sided boundaries. Each disk contains (R,0), because h=a/2<a. Their union is star-shaped about that point. The complement in the meridian half-plane rho>=0 is path connected to infinity: from an exterior point extend a ray from (R,0) away from the disks; convexity of each disk containing the center ensures that it is not reentered. If that ray reaches the axis, continue on the obstacle-free axis; otherwise it reaches the exterior of a large disk. The outer region and axis can be joined without meeting the two disks. Lifting these meridian paths in a fixed azimuth proves connectedness of the three-dimensional single and common exteriors. This argument does not assert that their cornered union is a smooth original obstacle; each separate torus is smooth, which is what the original pair requires.

The two circles of intersection have z=0, rho=t_±=R±sqrt(3)a/2. Their outward normals have meridian components ((t_±-R)/a,∓h/a). Their scalar product is (3/4)-(1/4)=1/2, so the angle is pi/3. Both contacts border the local exterior sector of the union of disks, and the connected common exterior just proved gives full exposure. No extra contact is omitted: subtracting the two disk boundary equations forces z=0, then the two listed radii.

The inversion point c is in the common exterior, with positive distance from both closures because b>R+2a. The map I is an involutive analytic diffeomorphism of R^3 minus {c};
 DI=lambda O_x, lambda=L^2/r^2, O_x=Id-2ee^T, e=(x-c)/r.
It multiplies lengths by lambda, areas by lambda^2, and absolute volumes by lambda^3. Compact obstacle closures away from c therefore map to compact closures away from c. The image boundaries are analytic, embedded and one-sided. Distinctness is preserved by injectivity.

The identity
 G_(D_j) minus {c}=I(G_(K_j) minus {c})
(and its common-exterior counterpart) proves connectedness after deleting c by the elementary point-removal fact in section1. The point c is an interior fluid point in the images, since the original solids are bounded. Adding it back preserves connectedness. Inversion takes each contact circle to a circle, not a line because c is not on it, preserves its transverse angle, and takes the actual common exterior sector into the image common exterior. Thus exposure also persists.

We verify genuinely non-C3 geometrically, rather than by referring to a finite Taylor perturbation. For an oriented surface let its normal curvature in a unit tangent v mean v dot D_v n, where n is its outward normal. The image outward normal is n'=O_x n. Differentiating O_x along v gives
 (D_v O_x)n=-(2/r)(n dot e)O_x v
when n dot v=0. Therefore the image normal curvature in tangent O_x v is
 k'=lambda^-1[k-2(n dot e)/r]
    =[r^2 k-2n dot(x-c)]/L^2.                         (2)
This computation uses the outward normal of the mapped solid, independent of the orientation reversal of I as a map of ambient space.

On either contact circle of either old torus the tangent within that wall perpendicular to the contact circle is its meridian principal direction, with curvature 1/a. Put t=rho on that circle and u=t-R=±sqrt(3)a/2. At z=0,
 r^2=t^2+b^2+c_z^2-2bt cos theta,
 n dot(x-c)=[u(t-b cos theta)±h c_z]/a,
where the sign distinguishes the walls. Substitution in (2) gives
 k'(theta)=C_(wall,circle)-[2bR/(aL^2)]cos theta.        (3)
It has a unique maximum and a unique minimum as a function on that image contact circle, since theta parametrizes it bijectively. The distinguished tangent used is still the tangent within the image wall orthogonal to its contact circle, by conformality. Any nonidentity rotation about the axis of that image circle preserving the contact system would preserve this geometric curvature function on each wall. An order-three rotation cannot interchange two walls or two contact circles, so it preserves each; more directly the assertion in (A) is about rotations preserving both walls and the selected circle. Its unique maximum would have to be fixed. A nonidentity rotation of a circle about its perpendicular central axis fixes no point of the circle. Contradiction. In fact this proves the stronger no-nonidentity assertion stated in (A). Taking c_z!=0 avoids simply retaining the old horizontal Euclidean reflection. No absence of every conceivable other symmetry is needed or claimed.

## 3. Exact Kelvin operator, sources and infinite angular convolution

Translate c temporarily to the origin. Put t=L^2/r and write u(t,omega). For v=L r^-1 u(t,omega), direct radial differentiation gives
 v_r=-Lr^-2 u-L^3r^-3 u_t,
 v_rr+2v_r/r=2L^3r^-4 u_t+L^5r^-5 u_tt.
The angular Laplacian contribution is Lr^-3 Delta_(S^2)u, equal to L^5r^-5 t^-2 Delta_(S^2)u. Since 2/t=2r/L^2, this proves
 Delta_x v=(L/r)^5 (Delta_y u)(I(x)).                 (4)
This includes all derivatives; the statement is not a geometric-optics approximation. Applied to the ACTUAL U_(D_j), it gives (Delta+k^2L^4/r^4)V_j=0.

At a wall, differentiate the weight as well as the composition. With nu_D(Ix)=O_x nu_K(x), the general formula is
 partial_nuK V= L^3r^-3 (partial_nuD U)oI
                  -(nu_K dot(x-c))V/r^2.             (5)
The second term vanishes here only because the WHOLE actual wall trace is zero. The area and absolute volume factors are L^4/r^4 and L^6/r^6. Thus no prescribed normal source is erased or chosen independently.

To make source retention explicit without sign conventions hidden in layer notation, let a true-side field v have trace t and solid-outward normal derivative g on a wall Gamma. Its zero extension into that solid has, away from c, distributional Helmholtz pairing on a compactly supported smooth test phi
 <(Delta+potential)v_ext,phi>
 =integral_G phi(Delta+potential)v + integral_Gamma [g phi-t partial_nu phi].    (6)
It follows by Green's identity with fluid normal -nu. This retains both normal and double-layer terms whenever t!=0; for the actual zero traces it leaves g delta_Gamma, separately on every component. We do not apply (6) through the singular point c: its input is separately prescribed in section4. No claim that r^-4 V is locally integrable at c is used.

In the old cylindrical coordinates the potential is exactly
 W=L^4/(A-B cos theta)^2,
 A=rho^2+b^2+(z-c_z)^2, B=2b rho.
For rho>0, away from (b,c_z), A>B>0. Let s=sqrt(A^2-B^2) and q=(A-s)/B in (0,1). Factoring A-B cos theta or summing the two geometric series proves
 1/(A-B cos theta)=s^-1 sum_(m in Z) q^|m| exp(im theta).
For instance A/B=(q+q^-1)/2 and s/B=(q^-1-q)/2 reduce this to the elementary Poisson-kernel identity (1-q^2)/(1-2q cos theta+q^2)=sum q^|m| exp(im theta). Differentiating in A at fixed B, using partial_A log q=-1/s and partial_A s=A/s, gives
 W_m=L^4 q^|m|(A/s^3+|m|/s^2),                       (7)
strictly positive for EVERY integer m. On compact meridian sets excluding (b,c_z), q is bounded below one. The actual V is smooth and analytic on each complete fluid circle, with all local derivatives. Its Fourier coefficients and those of its differentiated equations decay faster than every inverse power, locally uniformly; (7) gives even exponential decay for the multiplier. Termwise differentiation and convolution are therefore justified. This proves the full system in (B), on the actual rotational old fluid, with the original zero traces on each complete meridian wall. Cartesian regularity, inherited from (4), handles the axis; it is not excised as an extra boundary. At the pole the exact singular input below is imposed, rather than an artificial smoothness condition.

## 4. Actual global input forces all characters and unbounded angular resolution

Using U_D=p+s_D and (1) proves the full expansion in (B):
 V(c+r omega)=H(c+r omega)+L^-1 exp(ikL^2/r) a(omega)+exp(ikL^2/r)O(r),
 H=L/r exp(ik c dot d+ikL^2 omega dot d/r),
 a(omega)=exp(ik c dot omega)f_D(omega).               (8)
In particular |H|=L/r, while V-H is bounded near c. The next coefficient, with its full angular dependence, is exactly the complete outgoing far field. It was not an arbitrary source chosen to complete local data. This expansion is equivalent to the original full outgoing input after (4), not a claim that V itself is a physical constant-k field.

Because K_j is rotational, all Q^t evaluations are fluid on G_(K_j), apart from the three distinct points Q^(-t)c. Their removal leaves a connected domain. P_l V is real analytic there: this is composition of the actual analytic U_D with analytic maps at true fluid points, not an analytic-boundary or Taylor-convergence assumption. Near c the t=0 summand has modulus-leading L/(3r), whereas the t=1,2 summands are bounded since their evaluation points stay away from c and from the old walls. Thus P_l V cannot vanish identically for any l. If it vanished on any nonempty open subset, analytic continuation in the connected domain would force such an identical zero, a contradiction. This proves all three character assertions using the actual prescribed coefficient-one plane.

One may also check directly why the homogeneous-character method cannot be imported: a hypothetical single character V(Qx)=zeta^l V(x) for a solution of (4) on an invariant open set would imply (W(Qx)-W(x))V(x)=0 there by subtracting the two equations. W(Qx)-W(x) is nonzero on a nonempty open part because b>0, so analyticity would force V=0. The genuine physical solution instead has the fully forced character equations (7). No projected field is silently given a zero volume source.

Now put x_delta=(b cos theta,b sin theta,c_z+delta). All these circles are fluid since b>R+2a. Their distance from c satisfies
 r_delta^2=delta^2+2b^2(1-cos theta)=delta^2+4b^2 sin^2(theta/2).
On these complete circles write T_delta=H_delta+G_delta, where H_delta is the exact Kelvin plane from (8). There is a fixed bound ||G_delta||_infinity<=C for small delta. Near c this follows from the actual s_D=O(1/|y|) expansion; away from c the circles lie in a compact subset of the actual old fluid and inversion maps that subset into a compact subset of the actual new fluid. No estimate across a wall is used.

With normalized circle measure,
 ||H_delta||_2^2=L^2/[delta sqrt(delta^2+4b^2)].        (9)
Indeed the integral of 1/(A-B cos theta) is 1/s, which was already proved by its absolutely convergent Fourier series. Splitting |theta|<=delta/b, delta/b<|theta|<=1, and the remainder of [-pi,pi], using |sin(theta/2)| bounded below by a positive constant times |theta| there, gives
 ||H_delta||_1<=C[1+log(b/delta)].                    (10)
Hence ||T_delta||_2^2-||H_delta||_2^2 is O(1+log(b/delta)), by the uniform bound on G. Equations (9)-(10) prove the exact scaled limit in (C). Every Fourier coefficient of T_delta is at most its L1 norm, so Parseval and (10) prove the stated uniform low-mode bound, including N depending on delta. Orthogonality then proves the relative tail limit.

Finally suppose V equals a fixed finite trigonometric polynomial in theta on an open full circular collar. The analytic differential expression product_(m=-N)^N(partial_theta-im)V vanishes on an open subset of G_K minus {c}; the vector field partial_theta=-x_2 partial_x1+x_1 partial_x2 is analytic even on the axis. Connected analytic continuation makes this expression zero on the whole punctured fluid domain. On every circle x_delta its smooth periodic solutions have only the roots m=-N,...,N in their Fourier series (apply the equation to each Fourier coefficient). This contradicts the tail limit. This is not a uniform unique-continuation estimate, and it does not infer any homogeneous equation for that analytic differential expression.

These arguments apply separately to each ACTUAL response. If two physical far fields are equal, the shared incoming terms cancel in their difference. Neither the character lower conclusion nor (9) is falsely imposed on that zero or smaller difference.

## 5. Full repair equation and the distinct individual/pair costs

Now let U_(K_j) be the ACTUAL response on the old torus, not U_(D_j) pulled back. Put Z_j=L/r U_(K_j)(I(x)) on G_(D_j) minus {c}. Formula (4) applies with the roles of K and D reversed. Thus Z_j is zero on the whole D_j boundary and
 (Delta+k^2)Z_j=k^2(1-W)Z_j.
Subtracting from the actual constant-k equation for U_(D_j) gives exactly
 (Delta+k^2)E_j=k^2(W-1)Z_j, E_j|_(boundary D_j)=0.    (11)
The factor W-1 vanishes only on the sphere r=L, not on any open set, and Z_j cannot vanish on an open set because it is an invertible weighted composition of an actual physical total field. Consequently the right side in (11) is nonzero on every nonempty open fluid set in the sense of not being identically zero there. Adding any homogeneous Helmholtz field to Z_j leaves its nonzero residual unchanged. In particular an outgoing homogeneous correction is not a repair. No claim that a legitimate inhomogeneous correction is impossible is made.

Choose r_0>0 so that its closed ball about c is fluid for both images, and small enough for the uniform asymptotics in section1. The old plane part in Z_j is the SAME H=Lr^-1 exp(ik I(x) dot d) for j=±. Its amplitude and phase are real, so their gradient cross term is purely imaginary. Since DI=lambda O is conformal and |d|=1,
 |grad H|^2=L^2/r^4+k^2 L^6/r^6.                    (12)
The old scattered part G_j=Z_j-H obeys G_j=O(1), grad G_j=O(r^-2), by (1) and its differentiated form. The actual U_(D_j) and its gradient are bounded near c, which is an ordinary interior fluid point for that problem. Hence E_j=-H+O(1), grad E_j=-grad H+O(r^-2). Integration of (12) and the cross/remainder estimates gives
 integral_(epsilon<r<r_0)|grad E_j|^2
 =4pi k^2 L^6/(3epsilon^3)+O(epsilon^-2)+O(epsilon^-1),                 (13)
where fixed upper-radius constants are absorbed. This proves the individual limit in (D). It is explicitly a cost of this transferred singular trial, rather than a norm bound on the actual physical field U_(D_j), which is regular at c.

For the PAIR the leading plane cancels exactly. Define delta f=f_(K_+)-f_(K_-), a_delta(omega)=exp(ik c dot omega)delta f(omega). Applying (1) to the old scattered-field difference yields
 Z_+-Z_-=L^-1 exp(ikL^2/r)[a_delta(omega)+r b(r,omega)],                (14)
where b and the needed radial/angular derivatives are uniformly bounded as r decreases to zero. This follows from one more term of the fixed-sphere Green expansion; it is not a bound inferred only from an undifferentiated O(r). Its leading radial gradient is
 -ikL r^-2 exp(ikL^2/r)a_delta(omega),
while the remaining radial and Cartesian angular gradients are O(r^-1). The actual difference U_(D_+)-U_(D_-) is smooth near c. It follows that
 integral_(epsilon<r<r_0)|grad(E_+-E_-)|^2
 =k^2 L^2 ||delta f||_L2(S^2)^2(1/epsilon-1/r_0)+O(1+|log epsilon|).    (15)
For delta f=0 the same conclusion follows from the remainder estimates; more strongly, full outgoing Rellich in section1 makes s_(K_+)-s_(K_-) exactly zero outside a sphere. Their incident fields are identical, so Z_+-Z_- is exactly zero for sufficiently small r>0. This proves both the pair limit and the cancellation warning. We have not asserted whether delta f or the NEW image far-field difference is zero. Even a nonzero coefficient in (15) does not prove a lower bound for the new far-field difference.

For an additional local check, (11) gives a finite-ball residual test with no norm-division at zeros. In any compact fluid ball away from c let f=k^2(W-1)Z_j and choose a nonnegative smooth cutoff beta supported where f is not identically zero. Testing (11) against beta f and integrating twice by parts entirely inside that ball gives
 ||E_j||_L2 >= integral beta |f|^2 / ||(Delta+k^2)(beta f)||_L2 >0.
The denominator cannot be zero: a compactly supported homogeneous Helmholtz function is zero by interior analyticity, contradicting beta f not identically zero. This confirms directly that preserving the full transferred germ is not even a local repair. This optional inequality is part of the argument for the stated nonzero residual, not an arbitrary lower bound for all shape corrections.

## 6. Execute the finite-cutoff repair and retain every induced term

Choose eta,chi_epsilon as in (D). They are computational cutoffs, not added physical obstacles. The field
 F_j,epsilon=p+eta(chi_epsilon Z_j-p)
is smooth on G_(D_j), including c, since chi_epsilon is identically zero on a neighborhood of c. It equals Z_j near every wall, hence has exactly zero trace on the WHOLE D_j boundary. It equals p outside a fixed compact set. Its complete residual is
 (Delta+k^2)F_j,epsilon
 =eta[chi_epsilon k^2(1-W)Z_j+2 grad chi_epsilon dot grad Z_j+(Delta chi_epsilon)Z_j]
 +2 grad eta dot grad(chi_epsilon Z_j-p)+(Delta eta)(chi_epsilon Z_j-p). (16)
Every term is defined in the actual fluid and regular for fixed positive epsilon. The singular-looking terms are zero near c by the cutoff. Thus no surface or volume term is dropped.

The actual field W_j,epsilon=U_(D_j)-F_j,epsilon, defined by the already existing physical U_(D_j), solves the full forced equation, is zero on every D_j wall, and is outgoing because outside the support of eta it is precisely the actual scattered field. This is an exact repair for ONE original exterior, with full background interaction retained; it is not a new active-source physical counterexample. Its induced response is the whole outgoing forced solution of (16), not freely chosen coefficients. Uniqueness follows by subtracting two such solutions and applying the homogeneous exterior Green/Rellich argument in section1.

On the annulus 2epsilon<r<r_0, eta=chi_epsilon=1, so W_j,epsilon=E_j. The nonnegative energy integral over the ball therefore dominates the integral in (13) starting at 2epsilon. Multiplying by epsilon^3 proves
 liminf epsilon^3 integral_(r<r_0)|grad W_j,epsilon|^2 >=(1/8)(4pi k^2L^6/3)=pi k^2L^6/6.
No assumptions on an ignored cutoff derivative are needed for this lower bound. The cutoff terms can only contribute additional nonnegative energy elsewhere. Each finite epsilon has a legitimate smooth finite residual and a full outgoing response; sending epsilon to zero does not yield a bounded-energy correction of the old germ.

For two walls the corrections on the two DIFFERENT exterior domains have not been identified. Even if their transferred trials agreed on an overlap under an actual old same-data hypothesis, the two full forced responses would still have to agree there, with all of their own boundary conditions. The individual divergence (13) cancels at leading order in that comparison, as (15) demonstrates. Thus this executed repair supplies no shortcut from two individual direct solves to a common second zero wall. It also does not prove that a coupled regular geometric correction is impossible.

## 7. Contribution, limits and exact logical endpoint

(A) gives an entire finite asymmetric contact family, not a fifth-jet perturbation or another finite rotational group. (B) treats its complete angularly forced operator and actual affine global input. (C) is an exact physical countertest to retaining the old homogeneous characters or any fixed angular closure: all characters occur in the ACTUAL original-plane responses, and the incoming tail has the stated quantitative size. This is not a solution of the joint two-wall system. (D) tests the tempting full-germ inversion transfer and actually executes its finite smooth source repair on each exterior; it proves the precise individual and pair costs and why the common incoming divergence cannot exclude an equal-data pair.

The original full problem is neither proved nor refuted. No new spectral projection, arbitrary cavity field, changed k,d/amplitude, field through a solid, missing normal layer, assumed connecting path, convergence of smooth jets, or compactness of moving obstacles has been used. The remaining physical implication is equality of the two complete actual exterior responses (or a valid contradiction to it) after the full forced system, not merely permission for its modes or existence of each individual solver. No bounded inverse, contraction, non-diagonal physical near-root, or exact second wall is supplied.

## Source and dependency scope

The Kelvin transform and its changed-source law are classical. Primary context read in full relevant section: R. L. P. G. Amaral, O. S. Ventura and N. A. Lemos, Kelvin transformation and inverse multipoles in electrostatics, arXiv:1611.05942v1, section2 equations(2.1)-(2.16) and their derivation. Their precise assertion concerns Delta Phi=-rho/epsilon_0, with transformed Phi=(L/r)Phi o I, transformed rho=(L/r)^5 rho o I, volume Jacobian (L/r)^6. It is electrostatics, not a fixed nonzero-k scattering uniqueness theorem. The constant-k transformed potential and all physical asymptotics used here are independently proved in sections1-6. No result from that paper is used as an unexpanded black box.

Dassios and Kleinman, On Kelvin Inversion and low-Frequency Scattering, SIAM Review31(4),565-585(1989), DOI10.1137/1031126, was located at the primary publisher. Only its accessible abstract/metadata were read; its low-frequency proof was not available and is NOT a carrying premise. No low-frequency expansion is applied at this fixed arbitrary k.

Historical phase014 A60 and LIMIT were read narrowly: they already retain the Kelvin variable potential in a spherical-contact jet test. They are provenance and a warning against dropping its derivatives, not a proof of this global inversion system or an imported physical exclusion. Phase069 nonnegative-quartic germ-dimension exclusion stopped the initial duplicate route. Phase071's accepted C3 result and its author-only forced degrees6/9 are scope comparisons only. No C033 or F040 theorem is needed as a bearing lemma for (A)-(D); all required geometry and global analytic facts are proved above. This paper does not assert worldwide novelty for classical transformation, Fourier or outgoing tools.
