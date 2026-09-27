# Optional finite-kernel follow-through of the root actual-column test

AUTHOR_RESEARCH exploratory derivation, not a completed proof or physical construction. This improves a specific weakness of ROOT_ACTUAL_COLUMN_OPERATOR_TEST: a rank-one operator difference has an infinite L² coincidence kernel, whereas an actual distinct pair has finite-dimensional coincidence constraints from its defect spectrum. Only pursue if that gap matters to the current angular argument; do not let abstract polishing displace actual physical work.

## Proposed mechanism retaining finite-dimensional coincidence

Take the actual centered sound-soft ball with ka=1/2 and standard S_1=I+i gamma F_1. Its degree-l eigenvalue is sigma_l=-h_l^(2)(ka)/h_l^(1)(ka). Define the real compact self-adjoint Cayley operator K_1 with degree-l eigenvalue -j_l(ka)/y_l(ka), so

    S_1=(I-i K_1)(I+i K_1)^-1.

At sufficiently small fixed positive ka (1/2 should suffice), j_l>0,y_l<0 for every l, hence K_1 is positive and injective; this uniform-in-l sign and the complete kernel regularity are obligations to prove, not premises accepted here. It is rotation/parity invariant and real symmetric. Let

    h=(I+iK_1)^-1 delta_d = delta_d+g,

where g is smooth/analytic because K_1 is smoothing. Let V be the finite real span of Re g, Im g and their antipodal reflections, deleting dependent vectors. Let J be a positive injective real reciprocal smoothing kernel on L²(S²) with J delta_(+/-d)=0. The reviewer already constructs such J=f exp(theta dot omega) f; if physical joint exponential-type bounds are also needed, try instead

    J(theta,omega)=f(theta) j_0(b sqrt((theta-omega) dot(theta-omega))) f(omega),
    f(theta)=1-(theta dot d)^2,

with small fixed b>0. On the real sphere, the middle kernel is the Gram integral of exp(i b xi dot theta) over real xi in S², so positivity is exact. Injectivity reduces to nonzero j_l(b) for all l. Its entire extension has joint linear exponential-type bounds, unlike exp(theta dot omega). Normalization factors must be fixed in a full proof.

Choose a real basis v_1,...,v_m of V, write W for the column map and form the positive Schur complement

    A=J-JW(W*JW)^-1 W*J.

Since J is positive injective, the Gram matrix is positive definite. A is positive, ker_L2 A=V, real symmetric, and commutes with antipodal reflection because both J and V do. Its canonical distributional extension has A delta_d=0 (both endpoint factors of J vanish at d), and A g=0. Thus Ah=0. If V is empty, use A=J.

For t>0 put K_2=K_1+tA and

    S_2=(I-i K_2)(I+i K_2)^-1.

K_2 is positive injective, so S_2 is unitary and S_2-I is compact/normal/injective. Reality and symmetry of K_2 and its parity commutation imply the corresponding reciprocal kernel relation. The resolvent identity gives

    S_2-S_1=-2it (I+iK_2)^-1 A (I+iK_1)^-1.

Therefore (S_2-S_1)delta_d=0, so its column is exactly the full actual ball's original unit-plane column. At the same time

    ker_L2(S_2-S_1)=(I+iK_1)V,

which is finite-dimensional. The operators differ since A is not zero on the infinite-dimensional complement of V. This addresses the infinite-kernel defect in the simpler rank-one change.

## Genuine remaining proof obligations and scope

Check the Cayley/scattering normalization, uniform Bessel signs and smoothing bounds at the chosen finite radius, the precise distributional resolvent extension, and all kernel reciprocity/growth statements. Entire joint growth of a resolvent correction should follow by representing it as a first kernel term plus kernel–bounded-L²-operator–kernel, with endpoints separately controlled. Do not assert these complete claims without providing those bounds.

Even if all obligations close, S_2 is an AUXILIARY operator, not a sound-soft obstacle response. The result would only prove that the listed operator properties, actual shared plane-wave column, and finite L² coincidence dimension together do not characterize physical realizability. It does not refute an argument using the full defect eigenfunction/Cauchy realization, and it creates no original counterpair or controlled near root. The first real terminal arrow is still geometry-to-operator realization/exclusion, not algebraic completion of this model.
