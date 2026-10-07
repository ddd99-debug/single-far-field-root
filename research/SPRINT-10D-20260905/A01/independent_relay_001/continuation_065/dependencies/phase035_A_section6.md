## 6. Differential continuation of the local finite angular support

Let L=[a cross (x-o)] dot grad_x, the infinitesimal Euclidean rotation about the axis of centers. On T it is partial_phi. Its coefficients are globally polynomial and it commutes with Delta+k^2, because rotations are Euclidean isometries. This remains true on any open set: applying L differentiates a field locally, and does NOT require that the whole domain be preserved by rotations.

If F_K is empty, (B) makes U1 zero on an open subset of G1. Helmholtz unique continuation makes it zero throughout connected G1, contrary to U1=p+outgoing. Otherwise set

  P(s)=product_(m in F_K)(s-im).

The symmetric set F_K makes this a real monic polynomial. The actual local finite Fourier expansion shows P(L)U1=0 on Omega1. The expression P(L)U1 solves Helmholtz on all of connected G1, so it is zero throughout G1 by interior unique continuation. No rotational averaging of a field across a global obstacle is used.

We will need the following precise exterior estimate. If s is an outgoing smooth Helmholtz solution outside a ball, then for every fixed integer j>=0,

  L^j s(x)=O(1/|x-o|), uniformly in direction.        (6)

One direct proof uses the exterior Green representation on a sphere centered at o enclosing the obstacles. Its two fixed smooth Cauchy densities multiply Phi_k(x-y)=exp(ik|x-y|)/(4pi|x-y|) and its normal derivative in y. The outgoing radiation condition eliminates the outer-sphere term, by the standard radial outgoing expansion just described. All finitely many angular L_x derivatives of these kernels are O(1/r), uniformly for bounded y and r=|x-o| tending to infinity. To see the bound without a loss from the coefficients of L, write x=o+r omega and |x-y|=r|omega-(y-o)/r|. Any positive angular derivative of this distance is O(1), while the distance itself is comparable to r; the same holds after any fixed number of angular or bounded y derivatives. The product/chain rules give the asserted kernel bound, and differentiation under the fixed-sphere integral proves (6). This also proves the ordinary O(1/r) decay used below. Only decay, not any global boundary trace of a differentiated field, is required.

Write U1=p+s1 in the identity P(L)U1=0. By (6), P(L)p=O(1/r) at infinity. But

  Lp=ik b(x)p, b(x)=[a cross (x-o)] dot d.

For a monic polynomial of degree N>=1, P(L)p is p times a polynomial in x-o of degree at most N, with leading term (ik b(x))^N. This follows by induction: differentiating a polynomial by L preserves its degree, whereas multiplication by the nonzero linear b raises it by one. If d is not parallel to a, then b is a nonzero real linear form. Along a ray where b is nonzero, the leading term grows as r^N. Since |p|=1 for real x, this contradicts the O(1/r) bound. Thus d must be parallel to a.

In that case Lp=0 and P(L)p=P(0)p. The same bound forces P(0)=0, hence 0 in F_K. The remaining nonzero modes can be eliminated by the real polynomial

  Q(s)=product_(m>0, m in F_K)(s^2+m^2)/m^2,

with empty product1. It satisfies Q(0)=1 and Q(im)=0 for every nonzero m in F_K. Define the global differentiated field V=Q(L)U1 on G1. It is Helmholtz there and equals p+O(1/r) at infinity by (6). On Omega1 it is exactly the zeroth local Fourier coefficient f_10.

If f_10 vanishes, unique continuation makes V vanish everywhere, impossible for p+O(1/r). If it does not vanish, the actual constant-phase conclusion in (B) implies Im(exp(-i beta)V)=0 on Omega1 for some constant beta. This real Helmholtz solution must then vanish everywhere in connected G1. Along the ray x=o+r d outside an enclosing ball, however,

  Im(exp(-i beta)V(x))=sin(kr+k o dot d-beta)+O(1/r).

Choose a sequence of positive r tending to infinity on which the sine is1. This is a contradiction. We have used the exact incoming coefficient one; multiplying by the nonzero constant exp(ik o dot d) only shifts this displayed phase. There is no change of incidence and no assumption of global axial symmetry or a new physical boundary condition on V.

