# Two real monopoles: complete scoped exclusion

Status: CHECKPOINT — complete author candidate, not a native verification
result. Original A remains open; B is untouched.

For every fixed \(k>0,d\), every pair of distinct real centers, and every
pair of nonzero complex coefficients, the exact field
\[
 e^{ikd\cdot x}
 +c_1e^{ik|x-a_1|}/|x-a_1|
 +c_2e^{ik|x-a_2|}/|x-a_2|
\]
has no embedded \(C^1\) two-dimensional zero surface patch away from the
centers. Therefore it cannot have a complete smooth sound-soft boundary
enclosing the two sources. No orientation restriction is required.

The new argument combines the real differential rank condition on a
zero surface with modulus identities:

* For a center axis not parallel to \(d\), local coordinates
  \((d\cdot x,r_1,r_2)\) determine both source/plane ratios algebraically.
  A nontrivial Nash constraint then forces both radial-minus-plane
  phases to be constant, contradicting surface dimension. The exceptional
  plane is handled separately.
* For a parallel axis, the rank condition determines the imaginary
  cross-term with the everywhere positive denominator
  \(L/k+kr_1r_2(L+r_2-r_1)\). Its modulus gives a nontrivial Nash
  constraint. Two algebraic exponential identities force both distances
  constant, again leaving only a one-dimensional set off the axis.

Complete proof: TWO_MONOPOLE_NO_SURFACE.md.

Proof SHA256:
46e00282faf0df7c5ab9d07bb3a20deb5f3cb65accc35b2e8a2aa937506c5a74.

The standard-library exact Laurent-polynomial check passed every
coefficient identity. Its script and actual output are included.
Primary sources for the algebraic analytic lemmas were read and recorded
in SOURCES.md. The single-center M1 proof was read in full before this
attack, including its exact infinite-series countertest.

No extension is asserted for three or more active centers, higher
multipoles at multiple centers, or smooth/infinite limits. No complete
original equal-data physical pair was produced or excluded in general.
No native verifier, recursive worker, installation, paid API, B action,
old-file modification, or publication was performed.
