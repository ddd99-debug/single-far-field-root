# Phase060 complete new proof, with exact old dependency boundary

## 0. Definitions and the reused dependency

All fields and coordinates refer to the already fixed physical k,d and p(x)=exp(ik x dot d). For a unit vector a and o on ell let R_t x=o+Q_t(x-o), where Q_t is the proper rotation fixing a, and L=[a cross (x-o)] dot grad. Thus L is a smooth Cartesian differential operator, and away from the axis it is partial_phi in oriented cylindrical coordinates.

We use the following precise consequence of phase059(A). Suppose D is original-admissible and its ACTUAL total field U_D has a nonempty bounded connected smooth rotationally invariant chamber Omega contained in G_D, with U_D smooth up to and zero on its whole boundary. Boundary portions may be physical walls approached from the fluid. Then d is parallel to a and, with

R_perp=sup_{x in Omega}|a cross (x-o)|, M=floor(k R_perp),
P_M(z)=z product_{m=1}^M(z^2+m^2),

one has P_M(L)U_D=0 throughout the actual connected G_D. M is a nonnegative integer and the roots of P_M are precisely im for integers -M<=m<=M, all simple. This conclusion does NOT require dimension at most one in any eigenspace. Nor does it give LU_D=0 on G_D.

The full exact phase059 statement and proof, including its fixed-obstacle foundation F, are appended to this submission. Their arguments establish the consequence just stated: the COMPLETE finite Dirichlet eigenspace is invariant under the circle action; its characters have |m|<=k R_perp by the energy identity; P_M(L) annihilates the chamber field; [Delta,L]=0 and analytic continuation extend that identity ONLY on G_D; the polynomial growth of P_M(L)p for oblique incidence contradicts the O(1/|x|) outgoing angular derivatives. This is a dependency synopsis, not a replacement proof or a new claim. The appended proof is the carrying text. Its invariant-sector lower bound is not needed here.

The other reused fixed-domain facts, proved in that same full appendix F, are smooth boundary regularity, exterior Dirichlet uniqueness with the outgoing condition, the outgoing O(1/|x|) expansion, Rellich from complete complex far-field equality, and interior unique continuation for Helmholtz. No moving-domain inverse, uniform geometry estimate, numerical truncation or parameter continuation is used. In particular no independent forcing in a cavity is prescribed.

## 1. Exact finite-angular filling lemma

Let A be invariant under every R_t, with connected G_A. Let C=B_r(c), closure(C) disjoint from closure(A), and h=dist(c,ell)>r. Set G=G_(A union C). Suppose u is C-infinity on G, solves (Delta+k^2)u=0 there, and satisfies P_M(L)u=0 there for some integer M>=0. Then there is a C-infinity Helmholtz solution F on ALL of G_A such that F=u on ALL of G. If u is smooth up to the physical boundaries, the construction matches all its exterior derivatives at boundary(C) and retains its trace on every component of boundary(A). The lemma assumes no rotational invariance of u and no data inside either solid.

Choose orthonormal vectors e_1,e_2,a with e_1 cross e_2=a and write

x(rho,phi,z)=o+rho cos(phi)e_1+rho sin(phi)e_2+z a,
c=o+h e_1+z_c a.

This is only a coordinate choice for the same physical x and c. In these coordinates the actual plane is still exp(ik x(rho,phi,z) dot d); any factor exp(ik o dot d) remains. No incidence is multiplied by a new constant, no scaling k=1 is made, and no data are renormalized.

Define the open meridian set

H={(rho,z): rho>0 and x(rho,pi,z) is in G_A}.

Because A and its closure are invariant under all rotations, (rho,z) belongs to H if and only if its ENTIRE circular orbit lies in G_A. This uses complement invariance, not continuation through A. No connectedness of H is required. The safe section is genuinely in G because

|x(rho,pi,z)-c|^2=(rho+h)^2+(z-z_c)^2>r^2.

For each j=0,...,2M set b_j(rho,z)=(L^j u)(x(rho,pi,z)). These are smooth functions on H: the section is a smooth map into the OPEN actual G, u is smooth there and L has smooth coefficients. The section is never evaluated on or inside C.

Let V be the constant square matrix indexed by j=0,...,2M and m=-M,...,M with

V_(j,m)=(im)^j exp(im pi).

The convention at j=0 is (im)^0=1, including m=0. V is invertible: its columns are nonzero scalar multiples of the Vandermonde columns on the 2M+1 DISTINCT nodes im. Define a=(a_-M,...,a_M)^T=V^(-1)b. Every a_m is consequently C-infinity on H, with no inverse depending on rho or z. Define, for rho>0 and (rho,z) in H,

F(x(rho,phi,z))=sum_{m=-M}^M a_m(rho,z) exp(im phi).             (1)

Integer m makes this definition periodic and single-valued. It is smooth in Cartesian coordinates away from the axis. The case M=0 is included: (1) is the constant angular solution with its one initial value.

### 1.1. Equality on the ENTIRE angular fluid set

For a fixed (rho,z) in H, put

q(rho,z)=[rho^2+h^2+(z-z_c)^2-r^2]/(2h rho).

The numerator is strictly positive since h>r, so q>0. A point on this orbit is in closure(C) exactly when cos(phi)>=q. Thus the fluid portion of the circle is as follows:

* q>1: the entire circle;
* q=1: the circle with the single point phi=0 removed;
* 0<q<1: the connected open arc arccos(q)<phi<2pi-arccos(q).

In the last two cases choose these intervals in a lift with pi in the interval. In the first case choose the entire real lift. In every case ALL fluid angles are reached from pi in a connected interval on which u is defined. Along that interval L=partial_phi, so the restriction of u satisfies the scalar constant-coefficient ODE P_M(partial_phi)u=0. Expression (1) satisfies the same ODE and agrees with its first 2M angular derivatives and value at pi by construction. ODE uniqueness gives F=u on the entire interval, hence on every fluid point of the orbit. To see that no analyticity assumption in phi is hidden here, convert the order 2M+1 equation into a first-order system y'=K y with a fixed companion matrix K; a difference with zero initial vector is zero by the integral equation and the elementary Gronwall inequality on each compact subinterval. Union of those intervals covers the fluid arc. The q=1 tangent case requires no continuation of u through its missing point.

It follows that F=u pointwise on the OPEN set G away from the axis, not merely on one selected surface or a collection of derivatives. Since both are smooth there, all their Cartesian derivatives agree on that open set.

### 1.2. The full transverse equation, including the newly filled ball

The cylindrical Laplacian at rho>0 gives

(Delta+k^2)F=sum_{m=-M}^M B_m(rho,z) exp(im phi),               (2)
B_m=partial_rho^2 a_m+rho^(-1)partial_rho a_m+partial_z^2 a_m
                         +(k^2-m^2/rho^2)a_m.

All these derivatives exist by smooth recovery on the OPEN H. At any fixed (rho,z) in H there is a nonempty open angular interval around pi, and a meridian neighborhood of (rho,z), whose product maps into G. Such a product exists by openness at the safe section. On it F=u and the entire Helmholtz equation holds. Therefore the finite trigonometric polynomial (2), at the fixed (rho,z), vanishes on an open angular interval. Its coefficients are zero: multiplication by exp(iM phi) gives an ordinary polynomial in exp(i phi), and a nonzero polynomial cannot vanish at infinitely many distinct points. Hence B_m(rho,z)=0 for every m. This works at EVERY (rho,z) in H, including those whose orbits intersect or touch C. It proves the PDE for F everywhere in G_A away from the axis. Equality on a lone orbit without a meridian neighborhood would not have justified this step; the product-neighborhood argument supplies the needed transverse derivatives.

### 1.3. Axis and boundary matching

Every point of C has rho>h-r>0. In the full cylindrical collar rho<h-r, the ball is absent. On its intersection with G_A at rho>0 the already proved equality is F=u. Define F=u also at axis points belonging to G_A. Each such point has a small Cartesian neighborhood contained in G_A and avoiding C. The function thus defined equals the actual smooth u in that neighborhood. This proves Cartesian smoothness and the Helmholtz equation on the axis, without imposing separate mode-asymptotic conditions or reading u at a point of A.

The whole closed ball is contained in G_A. In fact the rotational sweep of closure(C) is a compact subset of G_A: every orbit through closure(C) avoids closure(A), by rotation invariance of closure(A), and the sweep is the continuous image of the compact product of the circle and closure(C). Thus F is genuinely smooth in a full neighborhood of closure(C). At every point of boundary(C), equality F=u on the exterior open side, together with the assumed smooth exterior boundary regularity of u, gives equality of all limiting derivatives and in particular of the normal derivative and value. This includes the tangent-circle points, which were never evaluated as fluid in the ODE argument. One takes ordinary exterior Cartesian limits there.

Since closure(A) and closure(C) are separated compact sets, a sufficiently small exterior collar of ALL of boundary(A) avoids C. On that collar F=u. It follows that F retains every prescribed old-wall trace and every exterior derivative on boundary(A). The assertion includes every component of A. If A is empty, this step is vacuous. This proves the lemma.

## 2. Physical identification and source accounting

Now suppose that u is the ACTUAL U_(A union C)=p+s_(A union C) and satisfies the finite annihilator of section1. It is smooth up to both old walls and zero on their entire boundaries. The constructed F solves Helmholtz in G_A and has zero whole trace on boundary(A). Outside the bounded ball C it agrees with u, so F-p equals the same outgoing scattered field in a neighborhood of infinity. It therefore has exactly the original incident field, outgoing condition and complete far field. Exterior Dirichlet uniqueness in the connected G_A yields

F=U_A on G_A.                                                   (3)

The empty-A case uses the same outgoing uniqueness with no inner boundary, also covered by the appended foundation. There is no equality assumed or continued inside A. Equality in C is a NEW extension constructed and proved above, not a use of Rellich through a solid.

For explicit distributional accounting, let nu denote the normal pointing out of each solid, and let psi be a compactly supported smooth test function. Extend u by zero through A union C, denoting the extension by u_0. Green integration on its actual exterior gives

<(Delta+k^2)u_0,psi>=integral_(boundary A) alpha_A psi
                                  +integral_(boundary C) alpha_C psi,  (4)

where alpha is the ACTUAL exterior partial_nu u; both normal layers are retained. The traces here are zero. More generally the exterior formula is integral[partial_nu u psi-u partial_nu psi], and neither term may be suppressed for a nonzero trace.

Let v equal F inside C and zero elsewhere. Because F is a genuine solution on a neighborhood of closure(C), has zero value on boundary(C), and its interior normal derivative matches alpha_C, interior Green integration gives

<(Delta+k^2)v,psi>=integral_(boundary C)[F partial_nu psi
                                            -partial_nu F psi]
                               =-integral_(boundary C) alpha_C psi.  (5)

Thus u_0+v is the zero extension of F through A and has exactly the surviving A source in (4). The C cancellation follows from the proved matching of Cauchy data and opposite integration orientations. It is NOT a claim that the original C layer vanished, or that u_0 solves a source-free equation. No moment condition was used. Formulas (4)-(5) make explicit what legitimate smooth filling means in this proof.

## 3. The aligned actual field cannot satisfy that finite annihilator

Assume now d is parallel to a. In the original physical coordinates, p(R_t x)=p(x) EXACTLY: the displacement of a rotation about ell is perpendicular to a and hence to d. For each t the field U_A composed with R_t solves the same exterior Dirichlet problem as U_A, since A is rotationally invariant. The scattered part composed with R_t is outgoing. For clarity, radiation is invariant under this fixed Euclidean rotation about o: outside a ball centered at o, use the outgoing expansion, or rotate both kernels and densities in exterior Green representation. This is a statement about the same physical scattered field and does not change its incoming coefficient. Forward uniqueness therefore gives

U_A(R_t x)=U_A(x) for every x in G_A and every t.                (6)

Equation (6) is deduced only AFTER (3). It has not been inferred from P_M(L)u=0 on the nonsymmetric exterior of A union C.

Let

K={(rho,z): (rho-h)^2+(z-z_c)^2<r^2}.

This is a nonempty open disk contained in rho>0 because h>r. For each (rho,z) in K, x(rho,0,z) belongs to C. Hence the entire circular orbit is in G_A by rotational invariance of A and closure(C) disjoint from closure(A). In particular K is contained in H. The formula for q now gives q<1, while q>0 was already proved. The two points

x(rho, arccos(q), z),   x(rho, -arccos(q), z)

belong to boundary(C). By genuine smooth matching, F is zero at both points, since u has zero whole trace on that sphere. By (3) and (6), U_A must then vanish on the ENTIRE orbit for this (rho,z). Consequently U_A vanishes on

T={x: (rho(x)-h)^2+(z(x)-z_c)^2<r^2}.                           (7)

T is a nonempty open toroidal subset of G_A. Openness is ordinary Cartesian openness: it lies away from the axis and is defined by a strict inequality in smooth functions rho,z. Its avoidance of A was proved orbit by orbit, and does not follow just from calling it a torus. Since G_A is connected, interior Helmholtz unique continuation gives U_A=0 throughout G_A. This contradicts U_A=p+s_A with |p|=1 and s_A=O(1/|x|). Thus an aligned actual U_(A union C) cannot satisfy P_M(L)U_(A union C)=0 for ANY finite integer M>=0 under this geometry.

This implication has used the full zero sphere and both actual exterior responses through the proved identification (3). It is not an exclusion for arbitrary auxiliary incidences or arbitrary common sets. It supplies precisely the new obstruction needed below.

## 4. Main theorem: no second whole rotational wall and no equal full far fields

Take the exact geometry in S. Write D_1=A union C, D_2=B union C and u=U_(A union C). Suppose, for contradiction, its whole complex trace on boundary(B) is zero. The shell Omega=B minus closure(A) lies in the ACTUAL G_(A union C), is bounded, smooth, connected and invariant under every rotation about ell. It is nonempty by hypothesis. Its entire boundary consists of the whole inner A wall and the whole outer B wall. The field u is smooth up to the inner wall and in a full neighborhood of the outer wall, because both closure(A) and closure(C) are separated from boundary(B). It is zero on all of this shell boundary. If A is empty, Omega=B and only the outer part occurs.

The exact phase059(A) dependency therefore implies d parallel to a and P_M(L)u=0 on all of G_(A union C), for its specified finite M. If the original d is oblique, the first conclusion is already a contradiction. If aligned, section3 is a contradiction with no assumption at all on the dimension of E_0(Omega,k). Hence the whole trace of u on boundary(B) is NOT identically zero. Its continuity on that smooth compact surface makes its L2 norm strictly positive: a nonzero value has a neighborhood of positive surface measure with modulus bounded below. No geometry-independent size is claimed.

Finally suppose the complete complex far fields of D_1 and D_2 were equal. The outgoing difference of their scattered parts solves Helmholtz on G_(B union C), which is contained in G_(A union C) by strict nesting. Rellich first gives zero difference outside a sufficiently large sphere; connectedness of the ACTUAL G_(B union C) then gives equality there by unique continuation. Taking the exterior trace on the WHOLE boundary(B) gives u=0 there, because U_(B union C) satisfies that Dirichlet condition. This contradicts the preceding conclusion. No equality was invoked in B, C, or any inaccessible region. This proves the theorem.

## 5. Hostile checks, scope, and literature boundary

The argument does not lose the circle tangent to C: its fluid is the connected punctured circle, recovered by ODE on (0,2pi), and the missing point is handled by smooth exterior limits of F. Nor does it lose transverse derivatives: the safe section has an open meridian neighborhood before the Helmholtz residual is formed. Axis regularity is obtained from actual equality on a full ball-free collar, not from a guessed Fourier asymptotic. Coefficients need not extend through any part of A and no meridian connectedness is assumed. The signed source of C cancels only after full Cauchy matching, while the source on every component of A survives.

The explicit h>r hypothesis provides both q>0 and the axis collar, and the single ball provides one connected free angular arc meeting the same safe section on every orbit. This proof does not assert these properties for arbitrary common C, several balls, or merely h>0. No conclusion for those geometries follows from a failure of this particular construction of F. Absence of a common ball is likewise not handled by the final open-torus argument. Exact continuous symmetry is indispensable to the statements proved, and is not replaced by approximate or finite symmetry.

Targeted native theorem search and public primary retrieval were actually performed. The closest primary comparison read in full at its relevant statement/proof is Carlos Borges and Jun Lai, *Inverse scattering reconstruction of a three dimensional sound-soft axis-symmetric impenetrable object*, paper_id=arXiv:2005.01541v1, Theorem3.1. It concerns two axis-symmetric scatterers sharing their axis and coincident scattered boundary measurements for one plane with direction d different from the two axial directions. Its proof uses angular modes to contradict finite eigenvalue multiplicity. Its setup generates the whole obstacle from a meridian curve. This is contextual only: the added off-axis ball destroys symmetry of the full obstacle, and that theorem explicitly omits the aligned case. We import no theorem from it. Our old phase059 finite-mode dependency and the new filling proof are fully supplied, rather than inferred from this citation. Bounded search found no direct match for this precise mixed-geometry result; that is not a priority claim.

The original fixed k,d, coefficient one and full complex datum have been used throughout. Coordinates were orthonormal descriptions of the same space, not a physical normalization requiring an amplitude or far-field transformation back. The selected infinite-dimensional rotational class and its single separated ball remain restrictions. The first remaining ORIGINAL arrow is exclusion or realization of an admissible exact second zero wall outside this restricted family; no all-class reduction to it has been established. Full original uniqueness/counterpair remains UNRESOLVED. The exact old proof appended below contains its historical status prose; such prose is not a current control action or a mathematical premise.
