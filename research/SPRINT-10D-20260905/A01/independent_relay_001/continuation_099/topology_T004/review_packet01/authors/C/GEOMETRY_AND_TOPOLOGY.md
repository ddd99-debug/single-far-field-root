# Exact geometry and topology certificate

Use the entire family in STATEMENT.md, not a limiting slit, connector, or zero-thickness material.

The complete proof is PROOF.md Lemma C5. Its key certificate is the explicit stereographic transformation

t=(|y|^2-1)/(1+|y|^2),
h=(r-R)/a,
v=sqrt(1-c)y,
w=sqrt(1+|y|^2)h,

which maps D_+^0 diffeomorphically to {|v|^2+w^2<1+c}, including smooth extension to both closed boundaries. The opposite bowl is reflected geometrically, and the real positive radial map T_epsilon preserves the ball certificate. It is a diffeomorphism in a neighborhood of each entire closed material; its lack of smoothness at the origin is irrelevant because the materials stay a fixed positive distance from the origin. It is a global homeomorphism, so it preserves fluid component counts.

For the explicit instance the undeformed inner radial bound is (4-sqrt(3/2))/k>0, and after the deformation the material stays at radius at least (9/10)(4-sqrt(3/2))/k>0. Each whole boundary is a smooth embedded sphere, each material is a ball, and each physical exterior is connected. These directly verify SC and CB.

The common walls consist only of the curves

t=0, r=[1+(1/10)cos(12 phi)](4+-sqrt(1/2))/k.

There is no common open patch and no exposed old-wall connector. Individual boundaries are smooth even though the boundary of the union envelope has seams. The proof permits those seams.

The two hidden-fluid and exterior boundaries are different radial graphs of s(omega)[R+-a sqrt(c+|t|)]. They are not additional physical materials. All their wall/interface conditions are listed in REAL_PAIR_AND_FIELDS.md.

A bounded symmetry-breaking comparison family is also explicit:

D_sigma,delta=Psi_delta(D_sigma),
Psi_delta(x)=[1+delta(x.d)/|x|]x, |delta|<1.

This is a real radial homeomorphism, smooth near the materials, so topology, nonnesting and absence of common open walls are preserved. For nonzero delta it breaks the twelve-fold symmetry about e. Its complete actual responses must be solved again. No physical near-root or equality is supplied for this latter family.

