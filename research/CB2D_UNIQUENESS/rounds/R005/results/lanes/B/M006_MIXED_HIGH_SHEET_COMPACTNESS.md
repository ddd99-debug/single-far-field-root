# R005 B M006: local boundedness of actual log sheets at every finite mixed base

Status: AUTHOR_RESEARCH. This is a source-dependent local compactness candidate on the same S. It does not exclude positive mixed arrival mass, and does not establish M.

## Statement and dependencies

Under the actual R002 M004 construction, R is locally bounded on the inverse image in S of a neighborhood of every finite mixed base point in `Gamma x G*` or `G x Gamma*`. Thus an actual sequence with unbounded R and bounded base can accumulate on the source boundary only at a corner. There is no assumption of angular genericity for this assertion.

Dependencies fully read: the actual proper normalization and canonical R from M004; full one-sided reference-source C2 regularity from R004 `LOCAL_SOURCE_CHART_003.md` and R002 N2b; and the elementary discrete-source-critical-set proof reconstructed in B M004. The latter is still a new author candidate, not independently accepted.

## 1. A regular mixed base cannot carry an unbounded-sheet sequence

Consider a sequence of actual interior S points whose bases converge to `b=(b_z,b_w)` with `b_z in Gamma`, `b_w in G*`, and whose canonical |R| tends to infinity. Choose one local logarithm L0 on a product neighborhood and put `n_j=(R_j-L0)/2pi i`. The original reference phases u0,v0 are bounded there, so `|n_j|->infinity` and their exact zero equations give `H(b)=H#(b)=0`.

If H_w(b) is nonzero, the fixed C2 extension and parameter implicit theorem of B M004 give unique graphs `w=phi_j(z)` for `H+2i u0/n_j=0`, converging in C1 to the entire H-zero graph. Unlike the corner case, no tangent sign is needed: b_w is strictly inside G*. On one fixed full z neighborhood, all phi_j stay a definite distance inside G*. Therefore their genuine-fluid domains are one and the same connected z-fluid half-rectangle.

For each j the actual interior point supplies an open actual C branch of this regular first-phase graph. The second phase continues by the identity theorem on the connected half-rectangle. The graph is the same actual component with the same n_j and its canonical lift. One fixed interior z_* gives graph points in a common compact subset of Omega. Properness of the actual normalization and boundedness of its holomorphic R there contradict `R=L0+2pi i n_j`. Thus a finite z-mixed unbounded-sheet accumulation would require H_w(b)=0. The reflected argument requires H_z(b)=0 for a w-mixed accumulation.

This proof uses arbitrary actual interior points, not a replacement angular measure or a good-corner assertion.

## 2. Critical mixed points are removed by a first-exit path

The entire set `Z_w={H=H#=0,H_w=0}` is contained in the discrete entire set `Z={H=H#=0,H_z H_w=0}` of B M004. Suppose a hypothetical unbounded-sheet sequence converges to a z-mixed point b. By the first step b lies in Z_w.

Choose a sufficiently small full ball about b so that its closure remains separated from the w-source boundary, admits one logarithm L0, and its boundary sphere contains no point of Z_w. Choose the ball small enough that the same connected S has a fixed anchor with base outside it. On this ball's actual fluid portion the complete reference fields are uniformly bounded.

For each point of the sequence inside the ball, follow a path in connected S to the anchor and take its first base exit from the ball. Until that exit the integer `(R-L0)/(2pi i)` is continuous and hence stays equal to n_j. Consequently the exit points still have unbounded actual sheets. Their bases lie on the compact sphere, so pass to a convergent subsequence with limit c in the closure of Omega. The w-coordinate remains strictly inside G*.

If c lies in Omega, normalization properness on a smaller compact neighborhood bounds R, a contradiction. Otherwise c is a z-mixed point. The bounded reference equations give H(c)=H#(c)=0. Since the sphere contains no Z_w, one has H_w(c) nonzero. Step 1 then contradicts this actual unbounded-sheet sequence as well. All alternatives fail.

Hence no such sequence converges to b. If R failed to be locally bounded near a fixed finite mixed base, choosing a sequence from neighborhoods of radius 1/j with |R|>j would give the excluded sequence. This proves the statement. The w-mixed case is symmetric.

## Limitations and first unpaid implication

The lemma permits arbitrary positive mass of finite-sheet mixed arrivals and permits unbounded mixed base coordinates. It does not make the source face compact, identify the two coordinate marginal measures, or prove zero harmonic defect in the mixed case. Its useful conclusion is only that high-sheet loss cannot accumulate at any finite mixed base. To turn this into M still requires an actual-source obstruction to the finite-sheet mixed collars or a separate global argument controlling their unbounded coordinates.

Reproduce the regular mixed graph with the other coordinate uniformly interior, then the constant-integer first-exit path and the compact sphere dichotomy. No physical source variation, action-constant adjustment, auxiliary incident wave or external theorem is used.
