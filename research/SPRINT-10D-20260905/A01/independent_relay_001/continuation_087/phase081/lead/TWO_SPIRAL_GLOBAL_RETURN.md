# Two nonreal monopole centers: complete planar accessibility return

AUTHOR_RESEARCH. Lead derivation, current C087, not part of REQ2. The single-center accepted proof does not establish this claim. Original UNRESOLVED.

## Precise candidate and physical scope
Fix the original k>0 and d. Let c1,c2 lie in the same plane P={x:x·d=s0}. Let beta1,beta2>0 and assume the complete closed planar disks Kj={x in P:|x-cj|<=betaj} are disjoint. Let Rj=sqrt((x-cj-i betaj d)·(x-cj-i betaj d)), with Re Rj>0 off Kj. Take two NONZERO constants C1,C2 and q=sum Cj exp(ikRj)/Rj. This is a two-monopole source family, not arbitrary multipoles, not arbitrary physical wall controls. All full disks/rims remain excluded from its true analytic domain. Proposed conclusion: q's outgoing far field cannot equal that of ANY nonempty original admissible sound-soft obstacle for p=exp(ikx·d). No disk-containment hypothesis is needed if the accessibility proof below holds.

## 1. Exact spiral rigidity
For f(r)=exp(ir)/r, r>0,
 f'=exp(ir)(ir-1)/r²,
 |f'|=sqrt(1+r²)/r²,
 Im(conj(f')f'')=1/r²,
 kappa=r⁴/(1+r²)^(3/2),
 d kappa/d ell=r⁵(r²+4)/(1+r²)^3.
Thus I=(d kappa/d ell)/kappa²=(r²+4)/r³ is strictly decreasing, I'=-(r²+12)/r⁴<0. Multiplication by a nonzero complex constant is an orientation-preserving similarity: curvature scales by inverse length and its arclength derivative by inverse squared length, so I is invariant. Translation has no effect.

For nonzero complex a,b and nonzero c, the real solution set of a f(r)+b f(s)=c in (0,infinity)^2 is locally discrete. Suppose solutions accumulate at (r0,s0). One real component of b f'(s0) is nonzero. The real-analytic implicit-function theorem solves that component as s=sigma(r); the other component is a one-variable analytic function with accumulating zeros, hence vanishes identically on an interval. The derivative identity shows sigma' never zero. Equality of the two oriented plane curves a f(r) and c-b f(sigma(r)), both with positive signed curvature in their own increasing parameters, forces sigma'>0. Their similarity-invariant I values agree, so strict monotonicity forces sigma(r)=r. Then (a+b)f(r)=c on an interval; differentiation forces a+b=0 and therefore c=0, contradiction.

Zero-coefficient warning: if one coefficient is zero, the two-variable solution set need NOT be discrete (one radius may be fixed, the other free). The lead's preliminary message claiming that case elementary by the same argument was false; STRATEGY correctly identified it. The proposed theorem explicitly requires both coefficients nonzero. The accepted single-center theorem is separate evidence, not silently substituted in this proof.

## 2. Planar zero set
On P outside K1 union K2, each Rj is positive real and p=P0=exp(iks0) is a nonzero constant. Put r=kR1,s=kR2. Then p+q=0 iff (kC1)f(r)+(kC2)f(s)=-P0. The pair-distance map x in P ->(r,s) has fibers of cardinality at most two: subtracting the two squared-distance equations gives a line, and either equation gives a circle. Centers are distinct. A convergent sequence of distinct zeros would map to an accumulating solution of the two-radius equation, unless eventually the pair were constant, in which case the fiber is finite. Both alternatives are impossible. Hence Z={p+q=0} in P outside K is closed and locally discrete relative to P outside K.

## 3. Actual exterior return without an assumed enclosure
Assume an admissible actual obstacle D has exactly q's scattered far field. Its total field U=p+s is smooth in G_D and continuously smooth up to its own complete wall. The difference s-q is outgoing outside a ball with zero far field, hence zero there by the full spherical Rellich argument. Unique continuation gives U=p+q only in the unbounded component of the actual common domain G_D outside K, not through solids and not in an assumed hidden component.

Let F_infty be the unbounded component of the open planar set P outside (closure D union K). Every point of F_infty has a planar path to the far exterior; this path stays in the actual three-dimensional common fluid. Thus U=p+q on F_infty. For x in the planar boundary of F_infty outside K, approaching from F_infty shows x belongs to closure D but not interior D, hence to the genuine material wall. Boundary regularity and its zero trace imply p(x)+q(x)=0. Therefore boundary_P F_infty outside K is contained in Z.

The planar set M=P outside (K union Z) is connected. Indeed the complement of two disjoint disks is connected and polygonally path connected. A compact path away from K meets only finitely many points of the relatively closed locally discrete Z in a sufficiently small compact tube; small detours avoid them. The set F_infty intersect M is nonempty (far away) and relatively open, and its relative boundary in M is empty by the preceding boundary inclusion. It is therefore all of M. Consequently closure D intersect (P outside K) is contained in Z.

Choose any point y on the rim of K1. It cannot lie in interior D: a planar neighborhood inside D would contain an open subset outside K, whereas such material points are confined to discrete Z. Approach y by a sequence in P outside K and outside Z along the exterior side of the first disk. Such points belong to M and hence F_infty. Along this sequence R1 decreases to zero, so C1 exp(ikR1)/R1 diverges in modulus, while the second term stays bounded because the disks are disjoint. Thus |U|=|p+q| diverges. But y is either in G_D or on its smooth boundary, and in both cases the actual physical field is bounded on an exterior neighborhood of y. This is a contradiction.

Every equality here is on a fluid path connected to infinity or a limit at an actual smooth wall. No value of U in its solid, no continuation through a branch disk, no arbitrary zero extension or omitted signed source was used.

## 4. First remaining limitations and hostile tests
This candidate excludes two nonzero monopoles with parallel imaginary displacements and coplanar real centers having disjoint full disks. It does not exclude more centers, multipoles at both centers, overlapping disks, nonparallel imaginary directions or general actual scattering fields. The decisive nonautomatic step is curvature/similarity rigidity, replacing the single-center algebraicity lost under superposition. Meeting the optical theorem is not enough: C1's exact equal-coefficient optical choice is included, without assuming a particular enclosing wall. The topology/access step and boundedness at a rim are under independent physical and geometric review. This is not a same-data pair or full uniqueness theorem.

Reproduction: differentiate f twice, compute signed curvature and I; apply the analytic implicit-function argument; then reconstruct the planar exterior-component boundary argument with both full disks. No numerical approximation or mode truncation enters.
