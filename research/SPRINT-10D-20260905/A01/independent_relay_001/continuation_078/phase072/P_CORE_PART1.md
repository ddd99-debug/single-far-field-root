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
