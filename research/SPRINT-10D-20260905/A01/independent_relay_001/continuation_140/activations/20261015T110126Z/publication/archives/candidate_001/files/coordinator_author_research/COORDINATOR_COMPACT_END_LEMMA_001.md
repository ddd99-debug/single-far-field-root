# Compact radial exceptional set: proposed replacement for zero-end comparison

Author-level derivation, no native acceptance. This is useful only if the SAME actual full two-phase field really gives the hypotheses. It does not supply those hypotheses or T_pro.

Let Omega=C\[-1,1]. Let C be a closed connected pure 1-dimensional analytic subset of C_eta x Omega_xi. Assume (i) |xi| is bounded on C over every bounded eta disk; and (ii) |Im((eta-1)xi)|<=L(1+|eta|) on C, with a single finite L>=1. Suppose C contains a point with real xi=b>1. Claim to attack: xi is constant on C.

The important change from C138 is that added ends over the removed segment are not assigned xi=0. They have |xi|<=1, and their full nonzero comparison value is retained.

For R>2 set a_R=1/[4L(1+R)] and

    H_R(eta,xi)=tanh(a_R(eta-1)xi)/(eta-1),

with removable value a_R xi when eta=1. Assumption (ii) gives |Im(a_R(eta-1)xi)|<=1/4, so tanh is holomorphic and bounded by 1 in modulus there. On |eta|=R, |H_R|<=1/(R-1). At any added finite end with xi in [-1,1], |a_R(eta-1)xi|<=1/(4L)<=1/4. The elementary bound |tanh w|<=2|w| for |w|<=1/4 gives |H_R|<=2a_R, including eta=1. By (i) the closure over the eta disk is compact. A strictly larger maximum would be attained on the actual analytic curve away from the cut and base circle, violating the holomorphic maximum principle (or its epsilon*|(eta,xi)|^2 strict version). Thus

    |H_R|<=max(1/(R-1),2a_R).

At a fixed point of C, multiply by 1/a_R and let R tend to infinity to obtain |xi|<=4L. This pays the segment boundary explicitly instead of deleting it.

Now define on the full eta plane

    u(eta)=max(0,sup{log|xi|:(eta,xi) in C}),

where an empty fiber gives u=0. The just-proved global bound bounds u above. Upper semicontinuity follows from compactness over bounded disks: if a maximizing sequence goes to the deleted segment its limsup is <=0, while a limit outside the segment lies in C by closedness. Whenever u(eta)>0 its maximum is attained at |xi|>1, hence at an interior point of Omega.

For harmonic comparison on a disk, let h be harmonic and continuous on its closure with h>=u on the circle. Then h>=0 throughout by the minimum principle. Added cut ends have log|xi|-h<=0. If u-h were positive somewhere, choose sufficiently small epsilon>0 so

    log|xi|-h(eta)-epsilon(R^2-|eta-eta0|^2)

has a positive maximum over the curve above the closed disk. It is attained away from the cut and base boundary. On every local nonconstant parametrized analytic branch this is subharmonic. If eta is nonconstant, epsilon|eta-eta0|^2 makes it non-harmonic on every branch disk, contradicting an interior maximum. If eta is constant locally and xi varies, log|xi| has the same maximum-modulus contradiction. Alternatively exclude an entire vertical component using (i) and the identity theorem in the connected unbounded Omega. This establishes harmonic comparison and subharmonicity of u on C_eta.

Bounded-above entire subharmonic Liouville makes u constant. Because the original point has b>1, this constant is positive. A fiber maximum is attained at some xi_* of modulus exp(u)>1. Every local branch at such a point has |xi| bounded by this global maximum, so xi is constant on that branch. The locus xi=xi_* is then relatively open and closed in the connected analytic curve; propagate across all branches at singular intersections to obtain xi identically xi_*. In particular the original positive radius b is that constant.

Please independently check: compact-maximum proof when projections are not proper; local analytic-branch exhaustion; the strict harmonic-comparison perturbation; and open/closed propagation at singular points. None of these may assume an algebraic curve, finite global sheets, or a radial graph. Existing C138 local analytic-set arguments can be reused at their accurate scope.

The main UNPAID physical input remains a full all-n bound on the two normalized outgoing amplitudes, strong enough to imply (i) and (ii) for the same actual common zero curve. Separate-mode analyticity and compact convergence do not provide it. If it fails, this lemma has no physical conclusion.
