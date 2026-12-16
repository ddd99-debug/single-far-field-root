# NUC44-3. Two ordinary lifts cannot persist even on a short winding approach

Consider the actual axis-meeting one-sheet case with $L\Subset K^\circ$ as in NUC44-2. Low ties, arbitrary degree, and infinite total charge are allowed. Let $a(r)\in D$ be a rectifiable terminal arc parametrized by remaining length $0<r\le r_0$, $a(r)\to a_*\in L$, and suppose
\[
                         |a(r)-a_*|\ge c r,\qquad c>0.
\]
There cannot be two continuous distinct reduced true root lifts over its final part whose opposite positions $b(r),c(r)$ both stay in one fixed compact subset of $D$. The lifts may pass through isolated coincidences if their actual determinations continue, and the two positions are required to come from distinct analytic germs at ordinary points. One need not assume convergence of the two positions, smoothness of the arc, any clearance from $L$, symmetry of the positions, or control of any other lift.

This includes a straight ray with no clearance hypothesis as long as both lifts persist there. The proper annular alternative is not used. The signs, square roots and physical notation are those of NUC44-1 and N325.

## 1. Normal families supplied by the pair itself

The two compact positions imply boundedness of $F=Z^0(a,T_0)$ along the arc. Indeed at each position one can integrate the weighted cosine derivative from an actual zero in the fixed compact system; the primitive there is bounded by the known half-sum, on either mark. The derivative satisfies $d(Z^0)_t=V Z^0\,da$ with bounded coefficient on this system. Gronwall along the bounded-length terminal arc gives the claim, as in N325 §1. Choose finitely many buffered test disks and compact connecting paths inside $D$ for the compact set and the anchor. For late $a$ the weighted cosine sign on these paths is consistent, since a loop with nonzero index about $L$ has the same index about $a$ and its two sign changes cancel. At the low variable the entire terminal arc lies in a small disk not containing all of $L$, so any loop there has zero index about $L$.

Use the vector $N(a)=\int_{a_*}^a F\,da$ on the arc, and continue it locally with derivative $F$. Its value on the arc is $O(r)$. The expansion (1) of NUC44-2 holds along the whole arc with $O(r^2)$ errors by §4 there. For each late position the scale $d=\max(|a-a_*|,|N(a)|)$ is comparable to $r$. The clearance and local bounds of NUC44-2 hold uniformly at all late positions with some fixed scale factor. Otherwise take a sequence, normalize by $d$, and pass to convergent subsequences of $x/d,N/d$ and both positions and marks on the compact sets. NUC44-2 gives the contradiction. If needed, ordinary pairs arbitrarily close on the arc at each exceptional position suffice by continuity; the lifts are germs on the reduced normalization and the exceptional ordinary projection values are countable.

Let $r_n\downarrow0$ be arbitrary. The low curves
\[
              w_n(s)=\frac{a(r_n s)-a_*}{r_n},\qquad s>0
\]
have Lipschitz constant one and $cs\le |w_n(s)|\le s$ on the eventual domain. Pass to local uniform convergence to $w(s)$ on $0<s<\infty$. The functions $F$ and $N/r_n$ have bounded holomorphic continuations to scaled disks of radii $\ge c_1 s$ along each path on compact parameter ranges. For $N/r_n$ use the value on the arc and the bound for $F$ on the disks. Use the actual primitive along the path, so a possible period on a loop outside one disk is not canceled by fiat. The local primitive at a later point of a subarc contained in one disk agrees with that of this disk, by integrating the exact derivative. A diagonal extraction gives coherent limiting holomorphic elements $f(w),n(w)$ along the entire limiting path with $n'=f$ and
\[
       |f(w(s))|\le C,\qquad |n(w(s))|\le C s .
\]
For precision, on each compact parameter interval partition into finitely many sufficiently short subintervals so that the subarc over each is contained in a disk with half-radius buffer from its center, using the common Lipschitz bound and the positive minimum of $s$. Use Montel on the smaller disks and agreement on the overlapping subarcs and neighborhoods. One can take an increasing exhaustion of the positive axis and continue the limiting elements in the parameter order. At unrelated returns of the path one need not identify primitive elements. The nonconstant-limit assertion of NUC44-2 rules out any constant $f$ element.

The actual $M_i$ expansion in those disks is
\[
 M_i(a,t)=\Gamma_i(t)+r_n\{w K_i(t)+(j(t)-j(T_0))n_n(w)\}
                                       +O(r_n^2),                  \tag{1}
\]
where $w=(a-a_*)/r_n$ is the running complex coordinate and $n_n=N/r_n$ denotes the local analytic continuation. This is the same integration of (2) of NUC44-2 along the original terminal path and one extra segment of length $O(r_n)$ on each specified compact scaled range. Its error bound uses the bounded forcing from that disk.

## 2. Continuous limiting positions and the determinant

Pass to further subsequences of the lifted positions and their local determinations along the parameter $s$. The limits can be taken continuous on all compact subintervals. Here is a justification that does not presume an unramified limit of the original projections. For either sign work on the two-turn test surface over a compact neighborhood of the positions. The limiting $\Gamma$ there is a nonconstant analytic vector. The two possible half-sum signs can equivalently be encoded by the root determination on that surface. A lift continued in the actual mark has a continuous state on it. The weighted cosine part and its primitive normalization at the anchor are single valued for fixed test loops at late $a$. The square root $\sqrt{t-a}$ differs from a chosen $\sqrt{t-a_*}$ by the single-valued factor tending to one. Thus the compact chart states and the functions $\Gamma,K_i$ are fixed, with finitely many sign descriptions. For $K_i$ the primitive of $V(Z^0-F)_*$ has zero periods on these paths: pass to the limit in the periods of (2) of NUC44-2 after subtracting the signed entire term; the $F$ coefficient has the rational primitive $j$. The current $\partial_a(Z^0-F)$ has no periods on fixed paths. In particular the values of $K_i$ remain bounded under arbitrarily many turns on the compact set.

Fix a parameter value $s_0$. On this compact set the preimage of $-f(w(s_0))$ by $\Gamma$ consists of finitely many points. Take disjoint neighborhoods of arbitrarily small diameter around them. By (1), the actual roots for $s$ near $s_0$ and all sufficiently large $n$ must lie in the union of those neighborhoods. Each lift stays in one by continuity. The finite-cover argument on compact intervals gives equicontinuity for subsequential extraction, with no choice of an inverse at a collision. We obtain two continuous limiting states denoted $b,c$.

At each limiting point the corresponding analytic elements satisfy
\[
   \Gamma_1(b)=\Gamma_2(c)=G=-f,\quad
   J=j(b)-j(c),\quad K=K_1(b)-K_2(c),\quad E=K-JG .                 \tag{2}
\]
We specify what it means to use analytic identities on the possible branches at a parameter value. Starting at its actual approximants, in a sufficiently small fixed scaled disk the two positions can be continued from ordinary points along short paths with values in arbitrarily small fixed ordinary disks about $b,c$ by NUC44-2 §1 and the just established clearance. For an exceptional start choose an ordinary perturbation tending to it at speed $o(r_n)$ with positions converging to the designated limits. Over a smaller scaled disk the equations $\Gamma_i(t)=-f(w)$ have only a finite number of local inverse elements, allowing ordinary algebraic branching. One obtains this by first using a nonconstant scalar entry of $\Gamma_i$, Weierstrass preparation and a smaller target disk with no loss at the test-disk boundary. The true pairs on the scaled disks have subsequential limiting pairs of these inverse elements belonging to the designated base states. Concretely one may take a smaller open subdisk away from the finitely many scalar critical values of the limiting equations and zeros of $f'$ after shrinking. The true roots reach a point there by the short ordinary paths. Near that point the scalar equations have simple continuing solutions by convergence with buffers. Those selected by actual roots solve both vector equations by analytic identity. Continue the limiting scalar inverse elements back over a punctured disk to the chosen base states, using only the finite local inverse disks. The other scalar equation continues identically. This construction supplies at least one nonconstant analytic pair through each designated limiting state in the finite correspondence. If the disks and signs coincide, also pass the divided difference to the limit. The two positions cannot agree identically, since that would make the nonconstant profile derivative vanish on a nonconstant graph. For opposite marks, identical nonconstant positions would force the half-sum to vanish identically, impossible by (1) of NUC44-1. Thus there is a regular coincidence subgerm with distinct arguments.

On that germ, with $n$ the limiting primitive on the current low disk, one has
\[
                       \det(dG,wK+Jn)=0 .                           \tag{3}
\]
Indeed the regular coincidence graph is $c=\varphi(b)$. Near any regular ordinary subdisk giving the above limits, the true arguments $b_n,c_n$ have $c_n-\varphi(b_n)=O(r_n)$ by (1) and one nonzero scalar derivative. Subtract (1) for the two roots and take the determinant with $\Gamma_1'(b_n)$ as in NUC44-2. The profile term is $O(r_n^2)$, leaving (3). The identity extends on the corresponding finite limiting normalization. No derivative of a moving scaled root had to be estimated beforehand.

## 3. First integral and contradiction

On each of these limiting germs put $U=n+wG$. Since $dn=-G\,dw$ and $dK=G\,dJ$,
\[
      dU=w\,dG,\qquad dE=-J\,dG,\qquad
               d\det(U,E)=\det(dG,wK+Jn)=0.
\]
As a function of the real parameter $s$, $\det(U,E)$ is continuous and locally has only finitely many possible values. For the latter statement fix a small scaled disk at a parameter value and the buffered inverse disks used above, restricting the parameter to a short enough interval that all limiting positions stay in them. There are finitely many local normalized pairs for the scalar inverse equations. The ones supplying actual limiting germs have (2) and (3), hence one constant on each connected branch. Every designated limiting state in a smaller interval is supplied by such a germ by the construction of §2. Thus the value is constant on the full connected parameter range, even if the limiting path pauses, returns to itself or passes through a critical value. As $s\downarrow0$, $U=O(s)$ and $E$ is bounded by compactness, so the constant is zero.

On the contributing germs through each state, $\det(U,E)$ therefore vanishes identically. The rational deck exclusion gives $J$ nonconstant there, and $E$ cannot be identically collinear with $dG$: differentiating such collinearity using $dE=-J\,dG$ and generic independence of $dG,d^2G$ in a regular argument would force $E=0$, then $J=0$. Generic independence follows from the non-affine profile. Equations (3) and $\det(U,E)=0$ thus imply $wE+JU=0$. Differentiation gives $E\,dw+U\,dJ=0$ and $J/w$ is a nonzero constant. Again this ratio is continuous with locally finitely many possibilities along the parameter path, hence one nonzero constant there. But $J$ is bounded on the compact opposite set while $|w(s)|\ge c s\to\infty$. This is impossible.

## Scope

This extends N325 to a pair of genuine continuously persistent compact branches independent of any other branches, including in the alternative of accumulating Green ties. It does not assume that the two opposite positions converge, even on a selected full family of low circles. Unlike the sequential finite-trace restriction of NUC44-2, this argument for a bounded but possibly oscillating trace uses continuous persistence of the pair. Pointwise existence of different, possibly unrelated compact pairs at successive points is not by itself such a persistence assumption. No conclusion at a nonphysical analytic return through a missing open rim slit is asserted.
