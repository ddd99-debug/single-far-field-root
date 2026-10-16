# R002/L — isolated punctured ends are automatically meromorphic

RH_MODE=RETHLAS_ONLY. This is a separate scoped derivation accompanying the independent M004 audit. It is not a full-target proof and is not a correction to the validity of M004's lifting theorem.

## Statement

Let D be a nonempty bounded planar Jordan material, G=C minus cl(D), a0 in D, Omega=G x G*. Let C be a closed reduced analytic curve in Omega, nu:S->C its proper normalization, and suppose P o nu has a global holomorphic logarithm on S, where P(z,w)=(z-a0)(w-conjugate(a0)).

Then S has no punctured-disk end in the following precise sense: there is no holomorphic map phi:Delta*->S such that phi(t) leaves every compact subset of S as t->0. In particular there is no conformally punctured-disk end of S. Any holomorphic map Delta*->Omega has coordinate functions meromorphic at 0. Thus an essential singularity of either coordinate at an isolated puncture is unavailable even before imposing the logarithmic condition.

## Hypotheses and dependencies

The material contains a disk centered at a0 of positive radius rho. The map nu is proper into Omega and P o nu has a global logarithm. Only bounded removable singularities, local orders of holomorphic zeros, the open mapping theorem and the elementary argument principle are used. The proof does not assume a proper coordinate projection, finite global sheet degree, analytic material boundary, or finite topology of S.

The normalization and logarithmic hypotheses are exactly the scoped output of M004. The conclusion is conditional on that output. Native theorem retrieval was run for this key claim and is saved in SEARCH_PUNCTURE_RETURN.json; none of its research-paper results is used.

## Proof

First let j=(z,w):Delta*->Omega be holomorphic. Because B(a0,rho) is inside D, |z(t)-a0|>=rho. Hence
    f(t)=1/(z(t)-a0)
is holomorphic and bounded on Delta*. It extends holomorphically to Delta. This extension is not identically zero because it was nowhere zero on Delta*. If f(0)=0, its zero has finite positive order m, so z=a0+1/f has a pole of order m. If f(0) is nonzero, z extends holomorphically at 0. Applying the same argument to 1/(w-conjugate(a0)) proves that w too is meromorphic. This excludes isolated essential coordinate singularities without a Picard theorem.

If z is removable, its limit cannot lie in D, by continuity from G. It also cannot lie in Gamma=partial D. Indeed, if the extension is nonconstant then the open mapping theorem says every sufficiently small parameter disk maps onto a set containing a neighborhood of its boundary value; that neighborhood contains a material point distinct from the center value, whose preimage is necessarily nonzero, contradicting z(Delta*) subset G. If the extension is constant equal to a boundary value, the original map did not lie in G. Thus every removable coordinate has its limiting value in G; analogously for G*.

Now take j=nu o phi and a small positive parameter circle. A pole of z of order m_z contributes -m_z to the winding of z-a0. A removable coordinate contributes zero because its limiting value lies in G and differs from a0. The same applies to w. A global logarithm of P o nu implies that the sum of these two windings along the image loop is zero. Consequently neither coordinate can have a pole.

Both coordinates therefore extend to a point of Omega. Choose a compact polydisk K contained in Omega around this point. For all sufficiently small nonzero t, j(t) lies in K. Properness of nu makes nu^(-1)(K intersection C) compact in S, so phi(t) cannot leave every compact set. This contradiction proves the assertion.

## Scope limitation and first open arrow

The theorem excludes isolated punctured-disk ends, including a hypothetical essential-coordinate version. It does not assert that an arbitrary end has a punctured-disk parameter domain. Ends with a finite-modulus annular collar, boundary continua, infinite topology, or approaches to characteristic infinity without such a punctured neighborhood remain possible.

For example C={zw=R0^2} in {|z|>a,|w|>a}, a<R0, normalizes to the finite annulus a<|z|<R0^2/a. Its ends are boundary circles, not isolated punctures. It satisfies the product-log condition and demonstrates the surviving domain obstruction. It is not a physical same-data example.

The first open arrow is unchanged: the actual fixed-source two-wall geometry must force an incompatible boundary constraint or a controlled end.

## Reproducibility

Choose rho with B(a0,rho) subset D, apply bounded removal to each reciprocal, compute the two local orders, and apply properness only to a compact subset of Omega. No numerical claim is involved.

Terminal verdict: CHECKPOINT

