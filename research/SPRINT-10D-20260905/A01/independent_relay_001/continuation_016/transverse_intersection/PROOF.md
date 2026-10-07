# Complete local and compactness argument, pending fresh verification

The exact quantified assertion is in STATEMENT.md. All references below concern
standard PDE foundations or comparison literature, not a presumed original
uniqueness result. In particular a plane-nodal theorem is not directly applied
to smooth curved obstacle boundaries.

## 1. Local equality and one-sided jets

Rellich uniqueness and interior unique continuation give U1=U2 on E, the
unbounded common exterior component. Fix an exposed transverse intersection a.
Smooth boundary elliptic regularity gives C∞ one-sided extensions of Uj at a,
since the Dirichlet trace is zero on the whole smooth boundary patch. Their
Taylor coefficients are intrinsic: any two smooth extensions agreeing on one
side have the same derivatives at the boundary by continuity of derivatives.

Since a belongs to boundary(E), choose points a_l in E approaching a. Equality
of U1 and U2 on the open set E gives equality of every Cartesian derivative at
each a_l. Smooth boundary regularity makes these derivatives continuous up to
a from their respective exteriors. Taking the limit shows that every Taylor
coefficient at a agrees. This observation in fact does not need transversality.
No global connectedness of G1 intersection G2 is asserted, and its bounded
components need not be entered. The arbitrary smooth extensions are only used
to speak conveniently about Taylor polynomials; they are not claimed to solve
the PDE in the missing common-interior sector.

## 2. A finite nonzero leading term

We use the following precisely scoped standard boundary strong unique
continuation consequence: a C∞ solution of (Delta+k²)u=0 on one side of a
C∞ hypersurface, with zero Dirichlet values on a whole hypersurface patch,
cannot have all boundary Taylor derivatives zero at one point unless it is
zero on a neighborhood on that side. This applies separately to real and
imaginary components. A detailed normal-coordinate reflection/lifting proof
and the exact standard elliptic-UCP interface are supplied independently
in ../boundary_finite_order/PROOF.md, fully read by root in tool1bd790. That
proof derives the required frequency estimate explicitly. Its entire statement
and proof accompany the fresh verification input. This is an established
foundational consequence being proved in the packet, not a new assumption
on physical obstacles; no verifier acceptance is yet claimed.

Uj cannot vanish on any open part of Gj: interior unique continuation in the
connected Gj would force Uj=0 throughout Gj, whereas Uj=p+O(1/|x|) at infinity
and |p|=1. Hence the boundary consequence gives a finite first nonzero Taylor
degree m at a. By Section1 it is common to the two fields. Write this term as
P_m. It is a nonzero complex homogeneous polynomial, and m>=1 since Uj(a)=0.

If m>=2, the lowest-degree term of (Delta+k²)Uj=0 in its exterior cone is
Delta P_m at degree m-2. Taking one-sided Taylor coefficients therefore gives
Delta P_m=0 on an open cone and thus everywhere. For m=1 the same conclusion
is automatic. For every tangent vector v to boundary(Dj) at a, choose a smooth
boundary curve gamma(t)=a+t v+O(t²). The zero boundary condition and the absence
of lower Taylor terms give 0=Uj(gamma(t))=t^m P_m(v)+O(t^(m+1)). Thus P_m
vanishes identically on each of the two tangent planes. A nonzero linear
polynomial cannot vanish on two distinct planes, so m>=2.

## 3. Polynomial reflection and the denominator bound

First prove an elementary algebraic fact. If a harmonic polynomial P vanishes
on a plane Pi, then P is odd under reflection R_Pi in that plane. In coordinates
where Pi={x1=0}, write P=sum_j x1^j A_j(x2,x3). The zero trace says A_0=0.
The harmonic equation says

  (j+2)(j+1) A_(j+2) = -Delta_(x2,x3) A_j.

It follows inductively that every even A_j is zero, which is exactly oddness.
The argument applies to complex coefficients without modification.

Apply this to P_m and both tangent planes. The composition of their reflections
is a rotation by twice their angle about their intersection axis, and P_m is
invariant under that rotation. Choose cylindrical coordinates (r,phi,z) about
the axis, taking one tangent plane to phi=0 modulo pi. Restrict to r>0. Since
P_m has total degree m, its angular Fourier modes have integer frequencies
n with |n|<=m. Write

  P_m(r,phi,z)=sum_(n=-m)^m c_n(r,z) exp(i n phi).

Oddness under phi->-phi removes the n=0 mode. Nonzero P_m has a nonzero mode
with 1<=|n|<=m. Rotation invariance gives exp(2 i n theta)=1 for every such
mode. Thus n theta is an integer multiple of pi. In particular theta/pi=p/q
is rational in lowest terms and q divides n, so q<=m. Transversality excludes
theta=0,pi, and hence q>=2. If the composition uses the supplementary or
negative angle, the identical condition follows, since n is an integer.

## 4. Constancy and compactness of the transverse intersection set

The outward normals are continuous on each smooth boundary. Hence theta/pi
is a continuous map from the exposed transverse intersection set to Q. The
continuous image of a connected set is connected; a connected subset of Q
contains at most one point (an irrational number separates any two distinct
rational numbers). Thus theta is constant on any connected subset in question.

Finite order is uniformly bounded on the boundary of each *fixed* obstacle
for its fixed physical field. Indeed at each a in boundary(D1) there is a
Cartesian derivative of some finite order with nonzero value. Continuity of
that derivative up to the boundary makes it nonzero throughout a relative
neighborhood of a. Compactness of boundary(D1) gives a finite such cover;
the maximum order M of its selected derivatives bounds the first nonzero
Taylor degree everywhere. This uses no uniform geometry over different
obstacles. Increase M to2 if necessary; if the boundary is empty take M=2,
in which case T is empty and every assertion about it is vacuous. The angle values on the exposed
transverse set T therefore belong to the finite set

  {p*pi/q: 2<=q<=M, 1<=p<q, gcd(p,q)=1}.

For any sequence a_n in T converging in the compact boundary intersection,
the limit a also lies in boundary(E), which is closed. Continuity of the
normals and finiteness of this angle set put theta(a) strictly between0 and pi.
Thus the limit is still transverse and lies in T. Hence T is compact.

The transverse intersection I_reg of the two smooth hypersurfaces is a smooth
one-dimensional embedded manifold without boundary (it need not itself be
closed). T is relatively open in I_reg. To check the exposure issue carefully,
near any a in T choose smooth defining functions rhoj positive in Gj and
coordinates (rho1,rho2,z) as in the submersion theorem. In a coordinate box,
the common exterior is the connected positive quadrant rho1>0,rho2>0. Since
a is in boundary(E), this quadrant meets E and hence is wholly in E. Every
nearby point of I_reg in the coordinate box, represented by (0,0,z), is in
the boundary of that same quadrant and hence in boundary(E). It belongs to T.

Thus T is a compact embedded one-manifold without boundary. A compact
manifold has only finitely many components: it has a finite cover by connected
coordinate neighborhoods, each contained in one component. Each connected
compact one-manifold without boundary is diffeomorphic to a circle. This
proves the last assertion, including the exclusion of transverse curves
ending at tangent contact or losing exposure along an endpoint. No bound on
the number of circles across all possible obstacles is asserted.

## 5. Exact limitations and continued original-target attack

Only necessary conditions on hypothetical pairs have been derived. Rational
constant-angle local nodal configurations exist for Helmholtz solutions, so
this proof supplies no contradiction there. In particular, the entire real
Helmholtz field sin(a x1) sin(b x2) with a²+b²=k² vanishes on two orthogonal
planes. It is not the coefficient-one plane plus an outgoing scattered field
outside a bounded obstacle. This local example prevents mistaking the angle
constraint alone for a physical uniqueness argument.

The missing global step would have to exclude every remaining equal-data
configuration, including disjoint/nested walls and tangent contacts. Neither
finite order, the rational-angle conclusion, nor local analyticity in an
exterior domain supplies that step. No original endpoint is claimed.
