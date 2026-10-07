# Downstream hostile test: a nonspherical even cavity with two non-entire eigenfields

AUTHOR_RESEARCH, not an original physical candidate. This remains mechanism C. The tested proposed extension is: replace the spherical pocket in the transplantation test by a smooth strictly convex reflection-symmetric chamber and still infer that its entire Dirichlet eigenspace extends to whole space. That assertion is false. The following exact construction also retains two independent real fields and even reflection parity, so simplicity/constant-phase is not the explanation.

## Exact construction

Fix the original k>0. Choose orthonormal coordinates (x,y,z) with z-axis normal to a prospective reflection seam; it can be chosen perpendicular to the fixed d without changing d or k. Let alpha be the first positive zero of j_1, equivalently the unique zero of sin(alpha)-alpha cos(alpha) in(pi,3pi/2). Put a=alpha/k. The zero is simple: j_1'(alpha)=j_0(alpha)=sin(alpha)/alpha<0.

Choose R>3a and pole points q_+=(0,0,R), q_-=(0,0,-R). Define
G(s)=cos(ks)/(4pi s),
F(s)=G'(s)/s=-(ks sin(ks)+cos(ks))/(4pi s^3),
b(r)=j_1(kr)/r
with the regular value b(0)=k/3. For a sufficiently small real epsilon !=0 set

f_epsilon(x,y,z)=b(|x|)+epsilon(F(|x-q_+|)+F(|x-q_-|)),
v_1=x f_epsilon, v_2=y f_epsilon.                              (C1)

Here |x| in b means the three-dimensional radius, and x,y in v_j are the Cartesian coordinates. The two summands x b and y b are regular l=1 Helmholtz waves. Also x F(|x-q|)=partial_x G(|x-q|), y F=partial_y G, because both q lie on the z-axis. Differentiation commutes with Helmholtz away from q. Thus BOTH real v_1,v_2 solve(Delta+k^2)v_j=0 throughout R3 minus the two poles.

The coefficient f_epsilon is real analytic on a neighborhood of the closed ball of radius2a, invariant under rotations about z, and even under z->-z. At epsilon=0 its zero sphere r=a is simple, since
b'(a)=k j_1'(alpha)/a=k^2 sin(alpha)/alpha^2<0.
Choose a fixed small annulus [a-delta,a+delta] where b'<0. The perturbing F terms and every derivative are bounded there. Uniform analytic implicit-function theory on the compact sphere gives one positive real analytic radial graph r=r_epsilon(omega), near a, satisfying f_epsilon=0. More explicitly choose epsilon small enough that the radial derivative stays below b'(a)/2<0 after shrinking delta, and that the values at a-delta and a+delta retain their opposite signs; the unique radial root then patches the local analytic graphs. The graph is rotation-invariant and even in z by uniqueness.

Let Omega_epsilon be its bounded interior. For small epsilon the graph is C2 close to the round sphere, so its second fundamental form is positive definite: Omega_epsilon is strictly convex, connected, bounded, and has real analytic one-sided boundary. In particular its exterior is connected. These are exact sufficiently-small-parameter assertions from uniform derivative bounds, not a finite numerical fit. Both v_j vanish on the WHOLE boundary by(C1) and belong to H^1_0(Omega_epsilon). They are independent: f_epsilon is nonzero on a small ball around0 by b(0)>0 and sufficiently small epsilon, so a linear combination (c_1 x+c_2 y)f_epsilon can vanish identically only when c_1=c_2=0. Thus dim E_{k^2}(Omega_epsilon)>=2. Each v_j and their complex combination V=v_1+i v_2 are even under z-reflection, while Re V and Im V are independent.

The graph is genuinely nonspherical. If it were a sphere centered at0, b would be constant on it whereas F(s_+)+F(s_-) would have to be constant there; even without proving that directly, the entire-extension contradiction below already excludes any round-ball domain (with any center), since every ball eigenfield has the complete finite regular multipole extension. Thus the exact non-entire property proves it cannot be any sphere.

## Non-entire extension, without a numerical test

Near q_+, G(s)=1/(4pi s)+O(s), so
c_1 partial_x G+c_2 partial_y G
=-(c_1 (x-q_+)_x+c_2 (x-q_+)_y)/(4pi |x-q_+|^3)+O(1).
For (c_1,c_2) nonzero this has an unbounded dipole along some real ray approaching q_+. The contribution from q_- and regular waves is analytic near q_+, hence cannot cancel it.

If a whole-space smooth Helmholtz E agreed with c_1v_1+c_2v_2 on the open chamber, analytic unique continuation in connected R3 minus {q_+,q_-} would identify E with that explicit function everywhere there. The dipole singularity contradicts smoothness of E at q_+. Therefore NO nonzero member of this two-dimensional subspace extends to an entire Helmholtz solution.

This falsifies the proposed all-smooth-convex-chambers extension of the spherical-pocket proof, even when even reflection parity and two independent real eigenfields are retained. It does NOT falsify a theorem specifically about the actual unit-plane field, which these v_j are not.

## The physical downstream test of the selected field

Can this chosen V itself be inserted as an exact cavity field of some admissible original-plane obstacle? No. Away from the fixed poles all terms in V are O(1/|x|) uniformly at infinity: regular l=1 waves and derivatives of cos(ks)/(4pi s) each have that decay. They carry standing incoming/outgoing spherical waves, with NO coefficient-one incident plane.

Suppose an actual connected exterior G_D contains a nonempty open portion of the chamber and its U_D equals c_1v_1+c_2v_2 there, for nonzero constants. The set G_D minus the at most two pole points lying in it is still connected (an open connected subset of R3 is path connected and a path can detour around finitely many points). Both fields are analytic there, so they agree throughout that set. If a pole lies in the fluid, its nonremovable singularity is already incompatible with U_D; regardless, the equality holds near infinity. But U_D=p+O(1/r) has modulus tending to1, while the selected field is O(1/r), a contradiction. No placement of ordinary sound-soft walls supplies the missing plane coefficient.

Therefore the explicit construction is an exact countertest of an eigenfield-extension inference, not a realized original response or counterpair. To escape both the spherical-pocket obstruction and this mismatch, a DIFFERENT chamber field must arise from the actual unit-plane exterior and match every aperture Cauchy trace. Multiplicity or non-entire extendability alone does not accomplish that. No active source is treated as part of the original admissible class.

