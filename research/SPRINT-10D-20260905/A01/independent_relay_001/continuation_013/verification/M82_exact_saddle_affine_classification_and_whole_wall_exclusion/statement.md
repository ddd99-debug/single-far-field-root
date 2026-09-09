# A complete saddle-trace kernel in the second transverse annihilator class

Status: independently derived scoped candidate, not native-verifier accepted. This is a new private exploration. No M81 candidate or verdict is a premise. The original fixed-plane inverse obstacle alternatives remain unresolved.

Fix any real k>0. In the original physical coordinates (y1,y2,z), set

    p=y1+y2, q=y1-y2,
    X=p/sqrt(2), Y=q/sqrt(2).

Thus (X,Y,z) are orthonormal physical coordinates, the original saddle is z=y1^2-y2^2=2XY, and the Helmholtz operator is partial_X^2+partial_Y^2+partial_z^2+k^2. Define Q=z-2XY and the entire function of one complex variable

    Phi_k(S)=sum_{n=0}^infinity (-k^2/4)^n S^n/[n!(n+1)!].

For an angular distribution g in D'(S^2), use the bilinear convention

    W_g(x)=g(omega -> exp(ik x dot omega)),

with no conjugation in the pairing. Write omega_X,omega_Y,omega_z in the same orthonormal coordinates.

1. **Complete entire-wave classification in a restricted class.** An entire Helmholtz solution W satisfying partial_Y^2 W=0 and vanishing on any nonempty real open patch of z=2XY has the unique form

       W(X,Y,z)=c (z-2XY) Phi_k(X^2+z^2),  c in C.

   Conversely every such function is entire, solves Helmholtz, satisfies partial_Y^2 W=0 and vanishes at every real and complex point of that saddle. The constant is c=W_z(0). The case c=0 is the zero wave. Equivalently, if the entire quotient in W=Q A is assumed independent of Y, these are all its possible Helmholtz solutions. The independence of that quotient is an additional restriction, not a conclusion for a general saddle-trace wave.

2. **Exact angular-distribution kernel and its support.** Let e_X,e_Y,e_z be the physical orthonormal basis. For |t|<1 set

       omega(theta,t)=sqrt(1-t^2) cos(theta)e_X+t e_Y
                       +sqrt(1-t^2) sin(theta)e_z.

   Define the intrinsic distribution G_{k,c} on S^2 by

       G_{k,c}(psi)=c/(pi k) integral_0^{2pi}
         [-i sin(theta) psi(omega(theta,0))
          +(2/k) cos(theta) partial_t psi(omega(theta,t))|_{t=0}] dtheta.

   Here dtheta is ordinary arclength on the unit great circle, not normalized arclength, and the derivative is the displayed derivative of the test function, not a silently signed delta derivative. The trace kernel in the entire class {g in D'(S^2): omega_Y^2 g=0} is exactly {G_{k,c}: c in C}. For every angular distribution, the multiplication equation omega_Y^2 g=0 is equivalent to partial_Y^2 W_g=0. It is stronger than set support on the great circle.

   For c!=0, G_{k,c} has exactly first angular normal order along the full great circle C={omega_Y=0}, support equal to all of C including both axial poles, and it cannot be represented by a finite complex measure. It is intrinsic on the sphere: its radius-k ambient pushforward has sphere-normal order zero and obeys (k^2-|xi|^2)w=0. For c=0 it is the zero distribution and has empty support.

3. **Strict-cap exclusion in this class, with no other order bound.** If g is any finite-order complex angular distribution, omega_Y^2 g=0, supp g is contained in {omega_z>=a} for some a>0, and W_g has the saddle zero trace above, then g=0. The permitted tangential order along the great circle is otherwise arbitrary. This is not a theorem for all cap-supported distributions without the multiplication equation.

   More explicitly, for c!=0 and every t>0,

       |W(0,0,it)|=|c| t Phi_k(-t^2) >= |c|t.

   Any finite-order strict-cap angular distribution instead gives |W_g(0,0,it)|<=C(1+t)^m exp(-ka t/2), which tends to zero. This supplies a direct independent incompatibility, in addition to the explicit support description.

4. **All real zero points and the complete bounded-wall obstruction.** For c!=0 put Z_k={S>0:Phi_k(S)=0}. Every element of Z_k is a simple zero; Z_k has no finite accumulation. The real zero set of the classified wave is exactly the union of the whole saddle Q=0 and the cylinders X^2+z^2 in Z_k. A real zero is regular (complex gradient nonzero) exactly when it belongs to just one of these two sets. Their intersections are precisely its singular real zeros. In particular the saddle vertex is regular and W_z(0)=c. For c=0 there are no regular zero points.

   More generally, no nonzero entire W with partial_Y^2 W=0 can vanish on the entire boundary of any nonempty bounded open subset of R^3. This conclusion needs neither the saddle condition nor Helmholtz, smooth boundary, connectedness or spectral simplicity. Consequently none of the nonzero waves above has a complete bounded zero wall; pieces of its saddle and cylindrical zeros cannot supply one.

The distributional construction is an exact whole-unbounded-saddle countertest only when the cap restriction is removed. It is not a strict-cap counterexample, finite-measure example, bounded-obstacle construction, physical total field or original fixed-incidence equal-far-field pair. General saddle trace injectivity for arbitrary strict-cap D' remains unproved here. The next explicit unproved class is omega_Y^3 g=0 (an affine-in-Y quotient after division); mere great-circle support permits all higher angular normal orders and is not settled.
