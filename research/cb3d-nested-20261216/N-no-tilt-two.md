# N355. The diffuse singular law is impossible in degree two

Use the genuine degree-two collar of N353. We claim
\[
 \max_j |q_j(a)|\le C(1+s)^{5/2},\qquad
               s=\log(1/g(a)),                                     \tag{1}
\]
and the singular measures $\mu$ and $\nu_s$ in N293–295 must both vanish. The measure conclusion uses the genuine pole law and the finite-path comparisons. A bound on the growth of the harmonic sum alone is not being substituted for absolute continuity.

## 1. Both signs at a large root

For $|q|$ large, via the two traces in §1 of N353, this time without radial damping, one has
\[
          \log(2+|Z_\sigma(a,q)|)
              \le C(1+s)+C(1+s)^{1/4}\sqrt{|q|}.
\]
Indeed the low length is $O(1+\sqrt s)$ and the high length is $O(1+|q|)$. On either actual determination (1) of NNT42 gives at each true root, choosing the growing sign and including the sine error,
\[
                |\Re q|\le C(1+s)+C(1+s)^{1/4}\sqrt{|q|}.            \tag{2}
\]
The smaller modulus is $\le C\sqrt{1+s}$ by N353. Thus the holomorphic symmetric sum $Q=q_1+q_2$ obeys (2) with a new constant, and the larger modulus is bounded by $|Q|+C\sqrt{1+s}$.

Take $M(T)=1+\max_{s_0\le s\le T}|Q|$. Along any radial path the derivative of $Q$ per unit $s$ is bounded by a constant times the supremum of $|\Re Q|$ on a small fixed hyperbolic disk by harmonic interior estimates. Use disks reaching at most one more unit of $s$ and absorb the first compact band into the constants. Integration gives
\[
            M(T)\le C(1+T)^2+C(1+T)^{5/4}\sqrt{M(T+1)} .
\]
Thus $N(T)=M(T)/(1+T)^{5/2}$ satisfies $N(T)\le C_1(1+\sqrt{N(T+1)})$. It is uniformly bounded: if larger than a sufficiently large fixed constant at any $T$, the values at successive unit steps would satisfy $N(T+1)\ge N(T)^{3/2}$, contradicting even the finite exponential bound in $T$ from NNT42-1. This proves (1) without individual branch disks.

## 2. The singular law

For the ordinary first-shooting measures use N293–299. We give the chain of implications to avoid assuming that pole-bearing inputs are distributed according to ordinary angles. By N291 ordinary stops have positive measure. If $\mu$ has nonzero mass, the tilted paths of N297 and the two-pole criterion N299 apply. Alternative (i) there, two direct poles, is excluded by NCY43-17. For (ii) it remains to consider a fixed finite chain joining two pole-bearing low vertices in that law. Keep the genuine poles $A,C$ at the first and last low positions respectively. Use the real races $T_j$ of NDT44-07 with $S_j=M^j$ for fixed large $M$ and $B_j=b_m(T_j)$ the running negative log depth at the **last** low vertex.

Suppose the two terminal low positions have difference outside $(\pi i/(2k))\mathbb Z$ on a positive part of this law. Localize to a fixed positive separation. By NDT44-07 §1 (in particular NCY43-18 §3 with both real prefixes bounded by the joint running maximum), on almost every such path
\[
    B_j=o(S_j),\qquad |C(T_j)|\le S_j^{1+o(1)},\qquad
                   |\Re C(T_j)|\ge S_j-O(\log S_j)                 \tag{3}
\]
eventually. The last statement concerns the losing tag as well as the winning one. In the proof there, the two actual tags and every intervening low memory are carried up to the next line using log budget $hS_j$, the earlier cost $h S_{j-1}+o(S_{j-1})$ and exponentially small remaining low clocks in terms of $B_{j-1}$. This uses $B_{j-1}/\log S_j\to\infty$ given by subpower growth (also immediate from (1) and the tag log comparison). It gives the signed comparison at all the lines on the common event; no assertion on all ordinary trial outcomes or rate of confidence is needed in (3).

But (2) at the very last input bounds the real part by
\[
      C_2(1+B_j)+C_2(1+B_j)^{1/4} S_j^{1/2+o(1)}=o(S_j).
\]
This contradiction proves the fixed lattice condition for each chain. By N299, on a nonzero tilted part one could choose infinitely many successive pole-bearing vertices along a path, each time going first to a low successor since there are two outputs and never two poles. Almost sure finite accessibility of a pole after every such step is N293, N297. No circle angle is repeated by N295, whereas their physical terminal points must lie in one translate of a fixed lattice in the bounded continuum, with at most two angles per typical physical point by N297. This contradiction gives $\mu=0$ and hence $\nu_s=0$ by N295.

The argument concerns the singular Poisson part on the actual one-sheet finite degree-two collar. It does not imply bounded heights or eliminate ordinary non-through transitions. It is not a claim for arbitrary low ties or other first inward surfaces.
