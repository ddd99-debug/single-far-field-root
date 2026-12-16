# NDD42-05. Small coordinate and kernel commutators suppress even large inhomogeneous trace terms

This concerns one fixed disk of the type in NBC41-05 or NDD42-04 (2). Use normalized coordinates. On a disk of radius at least one about zero let $W_r$ be the component of the original domain in the concentric radius-$r$ disk containing an ordinary point $z_0$ with $|z_0|<1/8$. Use $1/2\le r\le1$, and assume a fixed small disk about $z_0$ lies in $W_{1/2}$. The trace $F$ is fixed on the large component. Take finitely many local returns carrying the actual trace with phase one,
\[
 F(p(z))=F(z)+A_p(z)+\int_{z_0}^z K_p(z,t)F(t)\,dt .                \tag{1}
\]
The coordinate maps and kernels are uniformly sufficiently close to identity and zero on full disks and squares, respectively, and the analytic additions $A_p$ have finite norms there, possibly huge. Use open buffers or shrink the initial disk. Assume the local component transport of NBC41-05 §3 or the corresponding statement on all slightly smaller components for both directions. The lower limit is fixed, and (1) uses a consistent determination. Only one fixed disk and its finite starting system are used in this lemma.

Start with the maps and their inverses as level zero. At level one take all commutators of two level-zero elements and their inverses. Thereafter take all commutators of one element of level $j$ and one of level $j$ or $j-1$, and their inverses, to make level $j+1$. Then all the resulting germs and their transfers exist on one common smaller disk, and
\[
        \|p-\operatorname{id}\|+\|K_p\|+\|A_p\|\longrightarrow0        \tag{2}
\]
uniformly at high levels. Smallness at the start is required only for the coordinate and kernel, with a threshold independent of the possibly large additions.

## 1. Calculation on a shrinking disk

Let $M\ge1$ bound the fixed trace on the small interior disk at $z_0$. Take $B\ge M$, and use the norm
\[
       a_p=\max(\|p-\operatorname{id}\|,\|K_p\|,\|A_p\|/B).
\]
Suppose we have margin $\tau$ from the larger disk to a smaller disk, with $a_p,a_q<c\tau$ for a sufficiently small numerical $c$. Displacements must also keep the anchor moves in the fixed interior disk, ensured for all steps by the initial smallness. Intermediate shrinks by fixed fractions of $\tau$ are understood in the estimates.

For composition $q p=q\circ p$ the kernel is
\[
   K_{q p}=K_p+\widetilde K_q+\widetilde K_q*K_p,\qquad
   \widetilde K_q(z,t)=K_q(p(z),p(t))p'(t),
\]
where $K*L(z,t)=\int_t^z K(z,b)L(b,t)\,db$. The addition is
\[
 A_{q p}(z)=A_p(z)+A_q(p(z))+
     \int_{z_0}^{p(z_0)} K_q(p(z),t) F(t)\,dt
                    +\int_{z_0}^z\widetilde K_q(z,t)A_p(t)\,dt .
\]
These formulas follow by splitting at the moved anchor and substituting (1) in the variable part. The anchor move uses the ordinary interior disk. The kernel operations and the last integral use full analytic disks in the evaluation variables. Ordered integration on the actual component proves the formulas before using path independence of the inner kernels. On a smaller component a near-identity map sends it into the corresponding larger component: the image lies in the larger disk and in the domain by component transport and meets the right component at the anchor. The same argument applies at each successive composition, with the total displacement kept inside the margin.

Write $U(p)=(p-\operatorname{id},K_p,A_p/B)$. The composition formulas and Cauchy estimates give
\[
                 \|U(q p)-U(q)-U(p)\|\le C a_p a_q/\tau .           \tag{3}
\]
In particular the anchor integral divided by $B$ is at most $a_pa_q$, and the term with $A_p$ is at most $C a_pa_q$ in this norm. The inverse exists on a slightly smaller disk with
\[
                    a_{p^{-1}}\le C a_p,\qquad
                    \|U(p^{-1})+U(p)\|\le C a_p^2/\tau .
\]
For detail, the coordinate inverse is obtained by the displacement bound and Cauchy derivative bound. To invert (1) substitute $p^{-1}$ and split the integral at $p^{-1}(z_0)$, giving a self-kernel of size $O(a_p)$ and a known anchor term on the interior disk. Invert the Volterra operator by its series; the kernel is $O(a_p)$, and the analytic addition divided by $B$ is $O(a_p)$. For (3) with exact inverse data one can take the formal inverse under the displayed composition formulas: solve $K_{p^{-1}p}=0$ using the inverse Volterra kernel then undo the coordinate substitution, and solve $A_{p^{-1}p}=0$ for $A_{p^{-1}}(p(z))$. This is the actual inverse on an interior neighborhood by (1) and hence on the indicated smaller component. The ordered-integral formulas compose associatively, since the anchor terms are evaluated on the actual trace and (1) holds there. Equivalently they implement changes of variable and lower limit in a full affine Volterra identity, retaining the unknown part as an arbitrary input away from the fixed anchor terms.

For the commutator estimate it is useful to avoid any need for cancellation of inverse errors of size $a_p^2$ when $a_q$ is much smaller. The two products $p q$ and $q p$ differ in the displayed coefficient norm by $O(a_pa_q/\tau)$ by (3). Take one product composed on the right with the inverse of the other. For a fixed right factor $r$, subtraction in the explicit composition formulas bounds $\|U(vr)-U(wr)\|$ by $C\|U(v)-U(w)\|$ on the smaller disk, since $r'$ is bounded and the endpoint integration terms are linear in the left kernels. Choose the inverse so the matching product has exactly zero coefficients. To see this also for a prescribed **right** inverse $r$ of $w$, set its coordinate to $w^{-1}$ and solve $K_{wr}=0$ by the inverse Volterra operator of $\widetilde K_w$. Then solve $A_{wr}=0$ for $A_r$ with the same operator; the fixed short integral to $r(z_0)$ is known. The true equation for $F\circ r$ follows by the same Volterra inversion. Thus without any choice of large noncanonical kernels we have a genuine transfer with
\[
                          a_{[p,q]}\le C a_p a_q/\tau.               \tag{4}
\]
For its inverse reverse the roles of the products. This direct proof of (4) only uses the exact right inverse, not a uniqueness assertion for all possible representations.

## 2. Iteration and the hyperbolic obstruction

Take $B$ large enough to make $\|A_p\|/B$ as small as the chosen initial threshold, simultaneously for the finite family. Include inverses with the preceding estimates. Distribute a total radius loss less than $1/2$ by margins $c_1 2^{-j}$, allowing the fixed number of intermediate operations in each level. If $a_j$ is the maximum at level $j$, then
\[
               a_{j+1}\le C_1 2^j a_j\max(a_j,a_{j-1})
\]
with $a_{-1}=a_0$. For example $a_j\le b4^{-j}$ follows inductively for sufficiently small $b$ and $a_0\le b$, also meeting all smallness conditions relative to the margins. Since $B$ was fixed once for the starting family, (2) follows. The constants never require a bound on the trace at the singular terminal itself.

Suppose the preserved component in this smaller disk contains a hyperbolic access of NDD42-01, including a small full linearizing disk and the relevant component there. More precisely take the disk strictly inside the smaller disk and its singular access component inside $W_{1/2}$. Then the high levels consist entirely of identity germs. Indeed (2) and ordinary changes of anchor and linearizing coordinate give uniform transfer bounds on a fixed copy of the hyperbolic access. The maps of a still smaller copy lie in its larger component by connectedness and testing a single ordinary point. NDD42-03 first forces the maps to fix the hyperbolic point at all sufficiently high levels. For maps fixing the point, the uniform derivative closeness gives $|p(z)-z|\le o(1)|z|$ in the centered coordinate. Applying this at the scaled interior disks of the access and using (1) on the same component for the map and inverse shows the two-sided access condition of NDD42-02. Its discrete stabilizer then forces identity.

In particular if nontrivial commutators persist to arbitrarily high levels, **no such hyperbolic access exists anywhere on this smaller component**. This result concerns actual analytic returns, not whether all their steps belong to the chosen charged subdiagram. Termination of the indicated levels has not been equated with commutativity of all the initial returns or with amenability of a general measured graph.
