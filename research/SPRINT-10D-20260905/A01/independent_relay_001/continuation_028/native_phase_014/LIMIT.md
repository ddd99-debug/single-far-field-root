# Actual downstream test of the curvature mechanism

No statement in this file is part of req1. The attempted general extension has been tested beyond the orthogonal-sphere calculation.

1. Constant-potential right-angle planes are compatible with nonzero Helmholtz fields, for example sin(aX)sin(bY)exp(icZ) with a^2+b^2+c^2=k^2 and a,b nonzero real. Hence the transformed variable potential cannot be replaced by its value on the edge.

2. Both curved walls and orthogonal normals do not alone imply the spherical obstruction. Let H(x,y,z)=(x+i y)(4z^2-x^2-y^2), a degree3 homogeneous harmonic polynomial: Delta(4z^2-x^2-y^2)=4, while 2 grad(x+i y) dot grad(4z^2-x^2-y^2)=-4(x+i y), so Delta H=0. For k>0,

 U(x)=j_3(k r) H(x)/r^3

has its removable entire extension at r=0 and solves Helmholtz, by the degree3 radial Bessel equation. A positive zero r=R of j_3(k r) gives a whole spherical nodal wall. The cone 4z^2=x^2+y^2 is another nodal surface away from its vertex; it meets the sphere orthogonally since the gradient of its homogeneous quadratic defining function is perpendicular to x on the cone. Near their intersection, both surfaces are smooth and curved, and H's (x+i y) factor supplies nonconstant complex phase. The simple positive spherical Bessel roots make the two transverse factors nontrivial. This field is O(1/r) on real large spheres, so it is auxiliary and is NOT the required plane-plus-outgoing field. Its role is precise: it refutes promoting the local spherical-patch lemma to all curved orthogonal nodal surfaces merely by counting nonzero curvatures. The full curvature/PDE coefficients must be retained.

3. The explicit 60-degree calculation in A60 extends the algebra to some further spherical contacts but leaves an exact equal-radius exception. Its first projection is zero by symmetry. The displayed next-resonance recurrence retains tangent derivatives and free coefficients; they cannot be replaced by a finite coefficient chosen in isolation.

4. Any separated nested hypothetical pair has no exposed intersection curve at all. The new contact mechanism supplies no constraint there. Translating only one obstacle until it touches would multiply its far field by exp(ik a dot(d-hat_x)); equality with the unshifted obstacle is not preserved. Translating both keeps equality but also keeps their separation. Thus the elementary sliding argument does not reach the new contact theorem. No smooth zero envelope or third actual member is constructed.

These are tests of the actual scope needed for the original pair problem. Neither the newly proved local condition nor its author extension establishes the global second wall or singleton fiber. The original canonical separated families remain unexcluded.
