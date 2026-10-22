# M / R003 / generic source phase and zero physical-diagonal arrival mass

This is an author addendum to the angular arrival measure. It is not an independent new boundary-jet theorem and does not claim N2 exclusion.

## Statement

Use the original actual nested configuration and the PARTICULAR angular measure mu constructed in M_ANGULAR_ARRIVALS_001. Then A's harmonic-measure domination holds for this same mu. In addition:
1. On its z-source face, q(z) is nonzero mu-almost everywhere.
2. For every fixed real phase alpha, the subset of that face where Re(exp(-i alpha) q(z))=0 has mu-measure zero. A countable list of phases may be excluded simultaneously; this is not an uncountable simultaneous claim.
3. H and H# are nonzero at mu-almost every arrival, and the physical source diagonal {(b,conj(b),ell): b in Gamma} has mu-measure zero.

These statements allow mixed arrivals and arbitrary off-diagonal source corners. They do not make the two source phases proportional or make an arc action positive.

## Dependencies

The complete R001 math/B/BOUNDARY_JET_PROOF_001.md, ROOT_TWO_PHASE_CONTACT_001.md and ROOT_ERRATA_001.md were reread in this workspace. Only B sections 1-5 and its explicit every-fixed-phase nontriviality are used here. Its self-contained conformal flattening, reflected bounded-potential Carleman estimate, finite boundary jet and normal-quotient proof show that each real projected actual normal has finitely many zeros. This is historical reuse, not a new finding. No C033 accepted label is used.

The complete R002 M_DIAGONAL_CORNER_BARRIER_008 was reread. Its source C2 regularity, expansion q/2(t_z+t_w+2i delta)+O((t_z+t_w+|delta|)^2), and H-nonzero sheet identification are used exactly as stated. It remains a historical author proof with no inherited independent promotion. The original A/M drafts and their exact frozen audit scopes must be distinguished.

## Proof

Let b be any nonnegative continuous function on Gamma, and u_b its bounded harmonic extension to G, continuous at infinity. The composition u_b(z(pi(zeta))) is bounded harmonic on the disk. At almost every angle, the actual finite z-limit exists. Its boundary value is u_b(z_b), including b(z_b) on the source face. Bounded convergence and the disk mean-value identity give
  integral u_b(z_b) dmu = u_b(z0).
The non-source-face contribution is nonnegative. Thus the z-face marginal nu_z is dominated by omega_G^{z0}, precisely as in A. The reflected formula holds on the other face. This proves the domination for the SAME angular measure; it does not identify it with every exhaustion weak limit.

The ordinary harmonic measure has no point atoms. Here is a direct argument avoiding an imported smooth-density theorem. Invert G plus infinity to a bounded smooth Jordan domain Y. For a selected boundary point a choose R greater than the diameter of cl(Y) and let
  v_epsilon(y)=log(R/|y-a|)/log(R/epsilon).
On Y outside the epsilon disk, v_epsilon is positive harmonic and equals one on that circle. If 0<=b_epsilon<=1 is continuous boundary data supported in the epsilon neighborhood of a, its harmonic extension is at most v_epsilon outside that neighborhood, by the maximum principle. At a fixed interior pole y0, the bound tends to zero as epsilon tends to zero. Taking b_epsilon equal to one on a smaller neighborhood and using regularity of the representing Borel measure gives omega_Y^{y0}({a})=0. Inversion preserves the asserted harmonic-measure identity. Hence every finite subset of Gamma is omega_G^{z0}-null.

For each FIXED alpha, the original real field Re(exp(-i alpha)U) is nontrivial, because its nondecaying incident cosine cannot be canceled on the entire far exterior by the O(r^-1/2) scattered field. R001 B's full finite-order proof makes the zeros of its real normal trace finite on the compact original wall. Domination and the preceding nonatomicity make that finite set nu_z-null. The complex zero set of q is a subset of the alpha=0 zero set. This proves assertions 1 and 2.

By the angular Privalov argument, H and H# are nonzero almost everywhere for this particular mu, since neither vanishes identically on the actual S. At a physical-diagonal source arrival, assertion 1 and this genericity would give q(b) H(b,conj(b))!=0 except on a mu-null set. But M008 excludes every such physical-diagonal point from the closure of the actual component in G x G*. Actual arrival points lie in that closure, a contradiction. Thus the physical source diagonal is mu-null.

## Scope and first open implication

The improvement is an almost-everywhere genericity statement for the global arrival measure, using already proved finite-phase zeros and the actual diagonal barrier. It does NOT claim that all exceptional ends are absent, that every A weak limit has H-zero avoidance, or that a corner has zero mass when its two source points differ.

The first unpaid implication remains: the complete original-source boundary relations, including the common action and these coupled generic arrivals, exclude the actual N2 component. No such exclusion is established.

Reproduce by bounded harmonic pullback, the logarithmic point-capacity barrier, the exact R001 real-phase normal-zero theorem, and M008 at its actual physical diagonal only. Status: author addendum pending independent checking.

