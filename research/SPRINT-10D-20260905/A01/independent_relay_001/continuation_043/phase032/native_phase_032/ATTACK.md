# Downstream actual-screen contact test — AUTHOR_ONLY, outside req1

This is work performed while the complete source-capture candidate was with the independent verifier. No verdict on req1 is extended to this file. The initial target here was stronger than a mask limit: test whether the complete second zero wall forces the limiting outer field to vanish on an open neighborhood of the inner screen, so that the screen cannot remain part of its physical exterior source support. The attempted global conclusion is NOT established.

## 1. Actual specialization and what would be gained

Keep the SAME fixed k,d and p. Take K={z=0, |x'|<=a}, a>0, and the actual inner solids A_n={|x'|^2/(a+1/n)^2+n^2 z^2<1}. Suppose the actual strictly nested same-data B_n of S exist; this is still a hypothesis, not a constructed sequence. Use their actual fields and the actual limiting U_K, never a freely specified source. All notation u_n,v_n,w_n,u,v,M is as in the complete candidate P.

If one could show v=0 on a full fixed neighborhood of K and control all remaining zero-interface singularities, the inner screen would be safely inside a limiting outer solid rather than on an uncontrolled part of its boundary. Neither condition follows just from the nonzero source detector in P. The following argument does give a local answer at every noncritical point of both screen faces, at arbitrary fixed frequency. It is not another small-screen size estimate.

## 2. Uniform local boundary convergence on the ACTUAL ellipsoids

Fix a relatively compact disk P' in {|x'|<a}. The upper and lower inner graphs are

 f_n(x')=n^(-1) sqrt(1-|x'|^2/(a+1/n)^2),  z=+f_n(x'), z=-f_n(x').

All fixed-order derivatives of f_n tend uniformly to0 on a slightly larger compact disk. Pull the upper exterior field back by (x',y)->(x',y+f_n(x')), y>=0; pull the lower field back by (x',y)->(x',-y-f_n(x')), y>=0. Both are ACTUAL exterior fields. Each satisfies a uniformly strongly elliptic divergence-form equation on a fixed half-box, with coefficients converging in every fixed C^r norm to the Euclidean ones and with zero trace on y=0. No estimates are used across the shrinking solid or its edge.

Their H1 norms on this half-box are uniformly bounded by the actual H1 convergence in P and the uniform graph bounds. The usual local boundary estimate can be derived here without a moving global inverse: test tangential difference quotients of a cutoff zero-trace solution to bound the second tangential derivatives, use the uniformly positive normal principal coefficient to solve for the second normal derivative, and iterate on smaller half-boxes. Commutators contain only the retained finite coefficient derivatives and lower solution derivatives. Thus every fixed H^m norm on a smaller closed half-box is bounded uniformly in n. The estimates require only nested half-box margins, not a uniform estimate near the equatorial edge.

After compact Sobolev embedding, the pulled fields converge in every fixed C^r norm on smaller closed half-boxes. The limit is the actual one-sided U_K: on positive-y compact subsets, this follows from P's exterior C^r convergence and f_n->0; uniqueness of the limit then identifies all boundary derivatives. Thus no assumption about convergence of unknown outer parametrizations is involved.

By odd reflection of a zero-Dirichlet Helmholtz field across the flat screen patch, each one-sided limit is real analytic across that patch. The weak odd extension solves the same constant-coefficient equation: zero trace prevents a value jump and the reflected first normal derivatives agree, so the distribution has no plane delta term. Interior elliptic regularity and the harmonic lift then give analyticity. Define

 a_+(x')=partial_z U_K(x',0+),
 a_-(x')=-partial_z U_K(x',0-),

with both normals directed from the screen into their respective half-spaces. These functions are real analytic on the interior disk. Neither is identically zero on an open patch: value and normal derivative would then both vanish there, and analytic Cauchy uniqueness would make U_K zero in one open half-space and hence in the connected complement of K, contradicting its coefficient-one plane behavior.

## 3. Actual exclusion of outer-wall collapse at a regular face

Suppose a_+(x'_0)!=0. On a sufficiently small fixed closed half-box, write the upper pulled actual field as

 U_n^+(x',y)=y b_n(x',y),
 b_n(x',y)=integral_0^1 partial_y U_n^+(x',s y) ds.

The complete C1 boundary convergence just proved implies b_n->b uniformly, with b(x'_0,0)=a_+(x'_0). Shrink the box so that |b|>=c>0; then |b_n|>=c/2 for large n. Consequently the only zeros of the ACTUAL U_An in this closed upper half-box are on its inner graph y=0. This argument uses a complex modulus; it never divides by an unproved nonzero normal derivative or assumes a constant complex phase.

The second whole boundary is zero for U_An by nesting and actual full far-field equality. It is disjoint from closure(A_n). Therefore partial B_n cannot enter the upper half-box. The half-box is connected and meets the inner graph, which lies strictly inside B_n. It follows that its whole connected interior belongs to B_n. Passing to the limit gives v=0 in a fixed upper half-neighborhood of x'_0. The same reasoning on the lower face applies when a_-(x'_0)!=0.

In particular, when BOTH a_+ and a_- are nonzero at x'_0, v is identically zero on a full neighborhood of (x'_0,0). The ACTUAL outer source T_out consequently vanishes there. This tests both real walls rather than prescribing an arbitrary exterior load.

Let Z_+={a_+=0}, Z_-={a_-=0} in the interior disk. The preceding analytic nontriviality makes each a closed relative set with empty interior and planar measure zero (apply the real-analytic zero-set argument to a nontrivial real or imaginary component). Thus a dense open full-area part of the screen interior is swallowed by the limiting outer zero region. Possible contact with K remains confined to Z_+ union Z_- and the edge circle. The sizes of the local neighborhoods are not shown uniform as those exceptional sets are approached.

## 4. Exact reflection diagnostic, with its actual limitation

For the flat screen, reflection R(x',z)=(x',-z) leaves the screen problem invariant. Its scattered field s satisfies s(Rx)=s(x): both outgoing fields have the same Dirichlet datum -p(x',0) on K, and the variational uniqueness proof in P applies. Hence the ACTUAL identity is

 U_K(x',z)-U_K(x',-z)=2i exp(ik d_parallel dot x') sin(k d_z z).

Taking the one-sided derivative at z=0 gives

 a_+(x')-a_-(x')=2ik d_z exp(ik d_parallel dot x').

If d_z!=0, the two face derivatives cannot vanish simultaneously at a point. This does NOT show they are each nonzero. At a zero of a_+ the lower face is regular, while the upper face may still permit a limiting zero interface to meet the screen. If d_z=0, the derivatives coincide and may have common critical zeros. Neither case supplies a global zero-free collar for the outer boundary.

## 5. First unsupported line and executed repair

The proposed promotion 'v vanishes near the dense regular part of K, therefore v vanishes on a neighborhood of all K' is unsupported. These neighborhoods may shrink to zero at critical face zeros or at the screen edge. The exact reflection identity removes simultaneous criticality for non-tangential incidence, but leaves one-sided criticality and the edge. This is the first point at which the attempted full-neighborhood argument stops.

A second tempting promotion is 'the exceptional contact set has small capacity, therefore the whole outer source is removable near K.' Even if a capacity-zero assertion for that set were supplied, it would only annihilate an H^-1 distribution supported SOLELY on that set. Here T_out also has actual zero-interface support away from K; those interfaces may approach the exceptional set. No open neighborhood on which its support is only the exceptional set was established. A global H^-1 distribution also cannot be split into arbitrary restrictions to closed subsets without justifying those restrictions. Thus the source-removal step cannot be obtained by erasing a putative edge term from the signed identity.

The repair actually executed was to retain the two separate local face equations and the exact reflection identity, obtaining the local exclusion in section3 rather than the invalid global conclusion. No actual singularity or outer-wall contact was proved to occur. No abstract load or unrelated local Helmholtz example is offered as a physical counterpair.

## 6. Original implication and researched boundary

The argument shows how the second whole wall controls actual collapse on regular screen faces. It does not construct the hypothesized B_n, classify the remaining critical/edge contacts, exclude the bounded nodal selection forced by P, or turn its boundary into an admissible smooth whole wall. In particular it does not improve the old small-frequency screen estimate by increasing a cutoff or radius.

The unresolved step for this tested route is a global classification or physical realization of the bounded nodal selection of the ACTUAL U_K, including its critical and edge contacts. The complete original uniqueness/counterpair alternative remains unresolved; the special screen degeneration is not imposed on that original class.

Status: complete author derivation/test only, not submitted to the verifier and not independently accepted. It is preserved to identify the exact next physical obstruction, not counted as a second scoped pass.
