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


# APPENDIX: EXACT PHASE059 SUBMITTED STATEMENT (historical dependency)

# Whole-zero rotational chambers in an actual fixed-plane response

This is a complete standalone scoped candidate, not the original full-class uniqueness theorem. Fix the ORIGINAL k>0 and d in S^2, and p(x)=exp(ik x dot d) with coefficient ONE. An original-admissible obstacle D is bounded and open, has one-sided C-infinity boundary and connected exterior G_D=R^3 minus closure(D); every allowed number of components and topology is permitted. Write U_D=p+s_D for its physical sound-soft field; only s_D is outgoing.

Let ell=o+R a, |a|=1, and R_t be rotation through t about ell. Let L=[a cross (x-o)] dot grad. By a whole-zero chamber for U_D we mean a nonempty bounded connected open Omega subset G_D with C-infinity boundary, such that U_D restricted to Omega is C-infinity up to its WHOLE boundary and has zero trace there. Parts of that boundary may coincide with physical obstacle walls; no extension through those walls is assumed.

## (A) Incident-axis and invariant-sector necessities

If a whole-zero chamber Omega is invariant under EVERY R_t, then d is parallel to a. Moreover, the real rotation-invariant Dirichlet eigenspace

E_0(Omega,k)={v in H_0^1(Omega;R): -Delta v=k^2 v weakly in Omega, v composed with R_t=v for every t}

has real dimension at least TWO.

More precisely, put R_perp=sup_{x in Omega}|a cross (x-o)| and M=floor(k R_perp). With

P_M(z)=z product_{m=1}^M(z^2+m^2),
Q_M(z)=product_{m=1}^M (z^2+m^2)/m^2

(empty products equal one), P_M(L)U_D=0 throughout the ACTUAL connected exterior G_D. On Omega, V=Q_M(L)U_D is the complete rotation average of U_D. Once the necessary alignment holds, V=p+Q_M(L)s_D on G_D and its real and imaginary restrictions to Omega are linearly independent elements of E_0(Omega,k). No boundary condition on V at the rest of partial D is asserted. No physical incidence has been changed by this local differential argument.

## (B) Full incompatibility for nonseparable nested rotational walls, retaining common obstacles

Let A and B be nonempty bounded open one-sided C-infinity sets with closure(A) strictly inside B, such that Omega=B minus closure(A) is connected and invariant under every rotation about ell. Let C be empty or a bounded open one-sided C-infinity set with closure(C) disjoint from closure(B). Suppose D_1=A union C and D_2=B union C are original-admissible. C need not have any symmetry, and no separability, confocality, analyticity, star-shapedness, size bound or spectral nonresonance is imposed on Omega.

If either (i) d is not parallel to a, or (ii) dim_R E_0(Omega,k)<=1, then the actual U_{D_1} has NONZERO whole complex trace on partial B. In particular its L2(partial B) trace norm is strictly positive, and D_1,D_2 have different COMPLETE complex far fields for the same fixed unit plane.

For (i) this covers, for example, arbitrary nested circular solid tori with a common major radius R and minor radii 0<r_1<r_2<R, whose axis is oblique to the prescribed d, as well as arbitrary smooth nonseparable rotational meridian profiles satisfying the stated topology. Arbitrary disjoint common C remains subject only to original admissibility. No numerical or uniform positive residual lower bound is claimed.

## Exact scope and original boundary

These are necessary conditions for an ACTUAL whole-zero chamber and a complete exclusion in the stated infinite-dimensional geometric family. They are not a reduction of arbitrary original competitors to nested or rotational geometry, not proof of the existence of any such chamber or pair, and not a global uniqueness result. An aligned chamber with invariant-sector multiplicity at least two is NOT proved realizable or impossible. General nonsymmetric chambers and transverse contacts remain outside this exclusion. Original alternative A/B remains UNRESOLVED; original formalization NOT_COVERED. The outer Goal is paused and this is one finite stage only. Mathematical lead and fresh review are independently configured gpt-6-astra/ultra; hidden backend UNVERIFIED.


# APPENDIX: EXACT PHASE059 SUBMITTED PROOF (complete carrying text)

# Complete proof of S(A)-(B)

## 0. Dependency and novelty boundary

This proof concerns the exact actual-field statement S, not the full original conjecture. The fixed-obstacle foundation F is appended in full. Its only uses are smoothness up to a fixed smooth Dirichlet wall, the outgoing expansion/Green representation, Rellich's zero-far-field implication, and interior continuation on the actual connected exterior. Neither parameter analyticity nor a moving-domain inverse is used. Existence of the physical responses is already part of the setup of S, and F also supplies their fixed-obstacle realization.

The polynomial-in-rotation continuation, the oblique-plane leading-term test, and the aligned constant-phase test below are reused from phase035/A, section6, read in full. They are NOT new claims of discovery in this stage. Their complete argument is supplied here with all variables defined, so no old verdict or unavailable proof is a premise. Phase038/A's confocal angular separation and phase045's translation-separable local test were inspected for deduplication but are NOT dependencies. The new physical application is the derivation of the finite rotational orbit from BOTH entire zero walls of an arbitrary bounded rotational chamber, without confocal separation, and the resulting invariant-sector multiplicity restriction and nonconfocal nested exclusion with C retained.

All arguments below are analytical and at the original k,d. No finite collocation, numerical solve, tail guess, auxiliary forcing, normalization of incidence, or formalized axiom is used.

## 1. Whole Dirichlet eigenspace and exact action of rotations

Let E be the complex vector space of all v in H_0^1(Omega;C) such that

integral_Omega grad v dot grad conjugate(psi) = k^2 integral_Omega v conjugate(psi), for every psi in H_0^1(Omega;C).  (1)

The space E is finite dimensional. Indeed each v in E satisfies ||grad v||_2^2=k^2||v||_2^2 by taking psi=v. The inclusion H_0^1(Omega)->L2(Omega) is compact: extend by zero into a containing cube, use the cube sine basis (or Fourier basis after zero extension to a larger periodic cube), and bound the squared L2 tail above frequency N by a constant times N^-2 times the gradient norm squared. The finite head is precompact; this proves compactness. An infinite L2-orthonormal sequence in E would then have a convergent L2 subsequence while its pairwise distances are sqrt(2), a contradiction. This proof does not assume a simple eigenvalue, an eigenvalue gap or a spectral formula for Omega.

Every element of E is smooth up to the boundary. Interior regularity follows from the constant-coefficient equation; at a smooth Dirichlet boundary flatten the graph, take localized tangential difference quotients in (1), and recover second normal derivatives from the elliptic equation. Iterating on smaller charts gives every Sobolev order and hence smoothness. This is the fixed-chart Dirichlet regularity mechanism in the complete appended F; no moving-family estimate is inferred. In particular L can be applied classically any finite number of times to elements of E.

Define T_t v(x)=v(R_t x) for x in Omega. Exact rotation invariance of Omega means that this is a well-defined unitary map of L2(Omega) and of H_0^1(Omega); all boundary components are preserved as a set. Isometry and a change of variables in (1) show T_t E=E. The family T_t restricted to E is a differentiable one-parameter unitary group, with period 2pi. Differentiability follows directly from the smoothness of a finite basis on the compact closure. Its infinitesimal matrix is L|_E, which is skew-Hermitian: differentiate <T_t v,T_t w>=<v,w>. A skew-Hermitian finite matrix has an orthonormal basis of eigenvectors with eigenvalues i mu for real mu. One elementary proof is the complex spectral theorem for the Hermitian matrix L/i, obtained by maximizing its real quadratic form on the unit sphere and then on orthogonal complements. The group equation T'_t=L T_t implies T_t v=e^{i mu t}v on each such line. Periodicity gives e^{2pi i mu}=1, so mu is an INTEGER m.

Thus E is an exact finite orthogonal sum of eigenspaces E_m with Lv=imv. This is not a chosen angular cutoff. Because the coefficients of the equation and rotations are real, conjugation maps E_m to E_{-m}. The invariant subspace E_0 is the complexification of the real space E_0(Omega,k) in S.

The elementary energy estimate identifies one complete finite set that contains all possible m. Put b(x)=a cross (x-o), R_perp=sup_Omega|b(x)|. This number is positive and finite since Omega is a nonempty bounded open set. For v in E_m,

m^2 ||v||_2^2 = ||Lv||_2^2 <= R_perp^2 ||grad v||_2^2 = k^2 R_perp^2 ||v||_2^2.  (2)

Consequently E_m=0 whenever |m|>M=floor(k R_perp). There are no exceptional modes at the rotation axis: b is a smooth Cartesian vector field that vanishes there, and (2) is a global Cartesian inequality. All azimuthal modes and all multiplicities have been accounted for.

By their exact scalar values at im, the REAL polynomials P_M and Q_M in S satisfy

P_M(L)v=0 for every v in E;
Q_M(L)v=the projection of v onto E_0.                              (3)

On E_m, the rotation average (2pi)^-1 integral_0^{2pi} T_t v dt equals v for m=0 and zero otherwise. Thus Q_M(L) is precisely this COMPLETE rotation average on E. The finite polynomial is used only because (2)-(3) have been derived from the entire boundary value problem, not because finitely many moments of that problem were matched.

## 2. Inserting the actual field and preserving domains

The restriction of U_D to Omega belongs to E. To justify the trace issue explicitly, a smooth function on the closure of a bounded smooth domain with zero whole boundary trace belongs to H_0^1: in normal boundary charts it is O(distance to boundary); cut it off in a strip of width epsilon. The L2 gradient error tends to zero because the strip volume tends to zero and the factor epsilon^-1 from the cutoff is multiplied by this O(epsilon) value. Smooth compactly supported approximation after that cutoff proves the assertion. Green integration against compactly supported tests and density then gives (1). The given U_D is not identically zero on Omega: otherwise its Helmholtz analyticity on connected G_D would give U_D=0 throughout G_D, contradicting p+s_D with |p|=1 and s_D=O(1/r).

Equation (3) now proves P_M(L)U_D=0 on the nonempty open Omega. Rotation is a Euclidean isometry, so [Delta,L]=0. This can also be checked directly: the first derivatives of b form a constant skew matrix, the symmetric second derivatives of a function cancel against it, and Delta b=0. Hence any polynomial in L commutes with Delta+k^2 on ANY open set. In particular P_M(L)U_D is a homogeneous Helmholtz solution on G_D even if D, its components, and G_D are not rotationally invariant. A differential operator evaluates the field locally; it does not require U_D at a rotated point outside its physical domain.

Interior unique continuation gives

P_M(L)U_D=0 on all G_D.                                            (4)

For completeness, the continuation used here is the constant-coefficient fact: if w solves (Delta_x+k^2)w=0, then exp(kt)w(x) is harmonic in one extra real variable. Harmonic mean-value estimates imply real analyticity locally. A zero on an open subset propagates along chains of overlapping balls in a connected domain. Thus (4) uses ONLY G_D; it neither continues through a solid nor asserts equality inside an inaccessible fluid component. This is the same elementary continuation supplied in F.

## 3. Reused global rotation obstruction, with its full proof

For every fixed integer j>=0, an outgoing smooth Helmholtz solution s outside a ball satisfies

L^j s(x)=O(1/|x-o|), uniformly in direction as |x-o| tends to infinity. (5)

Here no global boundary condition on L^j s is needed. To verify (5), take a sphere centered at o containing all obstacles. Exterior Green representation expresses s using BOTH its fixed smooth Cauchy densities on this sphere, multiplied by Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its y-normal derivative. The outgoing condition removes the outer sphere term; the complete outgoing foundation F supplies the representation and radiation expansion. Write x=o+r omega. For y in the fixed sphere, |x-y|=r|omega-(y-o)/r|. Each positive-order angular derivative of this distance is O(1), with the same assertion after any fixed number of bounded y derivatives, whereas the distance itself is comparable to r. The product and chain rules therefore bound every fixed angular L_x derivative of both kernels by C_j/r. Differentiation under the integral of the two smooth fixed densities proves (5). In particular the O(r) coefficients of L cause no lost power: it is tangential differentiation at fixed r.

Let P be any monic polynomial of positive degree N. Put

beta(x)=[a cross (x-o)] dot d.

Then Lp=ik beta(x)p, and induction gives P(L)p=p times a polynomial in x-o of degree at most N. If d is not parallel to a, beta is a nonzero real linear form, and the homogeneous degree-N part is exactly (ik beta)^N. Indeed applying L to a polynomial preserves degree, whereas multiplication by ik beta raises it by one; lower powers of L cannot cancel that top degree. Along a ray x=o+r v with beta(o+v) nonzero, |P(L)p| grows like a nonzero constant times r^N.

Use P=P_M, of degree 2M+1, in (4). Since U_D=p+s_D, (5) gives P_M(L)p=O(1/r), contradicting that growth unless d is parallel to a. This proves the first conclusion of (A) at the original fixed k,d and unit amplitude. No rotation of the incident direction, replacement by several incidences, or exterior active load has occurred.

Now assume the necessary alignment d=+a or d=-a. Then Lp=0, Q_M(0)=1, and

V=Q_M(L)U_D=p+Q_M(L)s_D=p+O(1/r) on G_D.                         (6)

On Omega it is exactly the rotation-invariant projection of U_D by (3). Suppose Re(V)|_Omega and Im(V)|_Omega were linearly dependent over R. There would be real A,B, not both zero, such that A Re V+B Im V=0 on Omega. The same real combination is a homogeneous Helmholtz solution on all connected G_D, so it is zero there by unique continuation. But along x=o+r d, (6) gives

A cos(k r+k o dot d)+B sin(k r+k o dot d)+O(1/r)=0.                 (7)

The nonzero sinusoid on the left before its O(1/r) error has amplitude sqrt(A^2+B^2). Choose a sequence r tending to infinity at its positive maximum. Equation (7) is impossible. Thus those two real functions are independent. Their membership in E_0(Omega,k) follows from (3), the real coefficients of the equation and Q_M, and the whole boundary condition in E. This proves the invariant-sector dimension assertion in (A), including the case M=0 with Q_M=1. It is stronger than saying that the total eigenvalue multiplicity is at least two: multiplicity confined to nonzero m cannot supply the incident-compatible sector.

The preceding global obstruction is the reused phase035 mechanism. The source of its finite-mode and invariant-sector hypotheses in this proof is section1's complete bounded-chamber action, not phase035's spherical contact jets or phase038's separated confocal radial equations.

## 4. Actual nested application with arbitrary common C

Under (B), the shell Omega=B minus closure(A) is a subset of G_{D_1}; no point of C lies in its closure. The actual U_{D_1} has zero whole trace on partial A, is smooth up to that wall, and is smooth in a full neighborhood of partial B because closure(A) is inside B and closure(C) is disjoint from closure(B). Suppose its complex trace on partial B were identically zero. Then it is zero on the WHOLE boundary of Omega, which consists of partial A and partial B. All hypotheses of (A) hold, contradicting either (i) or (ii). Thus that trace is not identically zero. Since it is continuous on a compact smooth surface, it is nonzero on a patch of positive surface measure and has strictly positive L2 norm. No size for that positive norm or uniformity in geometry is asserted.

If the two complete far fields were equal, the outgoing difference s_{D_1}-s_{D_2} would have zero far field on G_{D_2}. Indeed G_{D_2} is a subset of G_{D_1}, since closure(A) is inside B. Rellich outside an enclosing sphere and continuation in the connected ACTUAL G_{D_2} imply U_{D_1}=U_{D_2} there. Taking the exterior trace on all of partial B would give U_{D_1}=0 there because U_{D_2} satisfies its complete Dirichlet condition. This contradicts the preceding paragraph. The equality was propagated only in G_{D_2}; no equality inside C, B or another inaccessible component was used.

The condition is nonvacuous for genuinely nonconfocal geometry. In cylindrical coordinates (rho,z,phi) about ell define T(R,r) by (rho-R)^2+z^2<r^2 with 0<r<R. The closure avoids the axis, so the defining function is smooth in a neighborhood of its boundary and has nonzero gradient there. It is a bounded one-sided smooth solid torus. Its exterior is connected: in the meridian half-plane rho>=0, the removed closed disk is separated from the axis and its complement is path connected to infinity; rotating a meridian path gives a physical exterior path. For 0<r_1<r_2<R, the corresponding meridian annulus is connected, and its product with the circle is precisely T(R,r_2) minus closure(T(R,r_1)). Its boundary is smooth, it is invariant under all rotations, and strict nesting follows from the positive radial gap. Thus C empty gives an actual admissible class of two distinct geometries for every such R,r_1,r_2. Any additional separated common C for which both unions remain admissible is retained by the same proof. When ell is oblique to the original d, (i) excludes exact same data for this whole class. The proof also applies to arbitrary smooth rotational profiles satisfying the hypotheses; no separation of the meridian PDE has been used.

## 5. Signed sources, exact hypotheses, and downstream boundary

This proof never erases an obstacle source. For a smooth exterior field w with trace g on a physical obstacle, its zero extension through that obstacle satisfies for compactly supported smooth test functions phi

< (Delta+k^2)w_ext,phi > = integral_{partial D}[partial_nu w phi - g partial_nu phi],       (8)

where nu points out of the solid. This follows by Green integration over the exterior and its normal -nu. For the actual total field g=0, the normal layer remains on EVERY component, including C. For P_M(L)U_D or V, no zero boundary condition is asserted on all of partial D, so their possible double layers in (8) are not removed. In contrast, zero-extending U_D|_Omega through the complement of the chamber has the opposite orientation convention: its distribution is -partial_{n_Omega}U_D on partial Omega. Neither distribution is declared zero. The equation (4) is an interior equation on G_D, not an equation for a zero extension.

No all-class reduction to an invariant chamber is proved. Exact continuous rotational symmetry is a real hypothesis; discreteness or an approximate symmetry does not make L tangent to the entire boundary. In the aligned case, dim_R E_0>=2 is necessary only: arbitrary amplitudes in that closed eigenspace do not realize the exterior plane or its full normal matching. Nor does an eigenvalue multiplicity supply an actual second wall.

The attached hostile test records a concrete ACTUAL translated-ball boundary where L U has nonzero trace, demonstrating the exact omitted term if one tries to export the invariant-space argument to a nonsymmetric wall. It is outside the scope of S; the present proof does not rely on it. No large test, numerical solver, finite residual or formalization is required for S.

All statements have been proved directly at the already fixed k,d. There is no k=1 substitution to undo. Any illustrative choice of an oblique axis changes only the selected obstacle geometry, never the incident plane, its coefficient, radiation convention or measured data.

## 6. Contextual primary reference and reproducibility

The native theorem search was executed. Its Maxwell, phaseless and shape-criticality hits do not provide this scalar single-plane implication and are not used. Public primary retrieval obtained Marcus A. M. Marrocos and Antonio Luiz Pereira, *Eigenvalues of the Neumann Laplacian in symmetric regions*, paper_id=arXiv:1310.5178v1. The complete relevant definitions in section4.1 and the arguments in section4.2 were read. Their Proposition2 states, in their bounded G-invariant Neumann setting, that each symmetry space decomposes into subspaces invariant and irreducible under the compact-group action, each consisting of eigenfunctions of one eigenvalue. Its proof decomposes the invariant eigenspaces under that action. Their exact Neumann, compact-group, and (elsewhere) generic finite-group hypotheses are not converted into a present Dirichlet inverse theorem. That result is CONTEXT ONLY; section1 above proves the needed finite-dimensional circle action directly. No external theorem is imported as a black box, and no generic simplicity or worldwide novelty claim is made.

Analytic reproduction: verify (1)-(3) for the full Dirichlet space; verify [Delta,L]=0 and (5) on the true exterior; apply the old leading-term and constant-phase tests to obtain (A); then check the nested Rellich/whole-trace implication and the torus geometry to obtain (B). F below is the exact previously read fixed-obstacle foundation, included in full. Every carrying dependency is present in this submitted text. The first unproved original arrow remains realization or exclusion of whole second walls outside these conditions, in particular aligned rotational chambers with at least two invariant eigenfields and nonsymmetric/contact configurations.

## Complete fixed-obstacle foundation F (verbatim appended by build.py)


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


