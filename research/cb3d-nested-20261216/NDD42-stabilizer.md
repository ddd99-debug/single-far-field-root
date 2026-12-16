# NDD42-02. The return stabilizer at a genuine hyperbolic end is a discrete group of scalings

Use NDD42-01. Consider a group of two-sided through-return germs fixing the same physical point and preserving the same access as the hyperbolic map. Precisely, for each germ $f$ and its inverse and every sufficiently small copy $\lambda^j W$ some smaller copy is carried into it. The actual unit-phase transfer equation holds on a sufficiently small copy, with ordinary interior anchoring and analytic coefficients through a full coordinate disk. This is preserved under finite compositions by the ordinary-anchor Volterra rule. The hyperbolic germ belongs to the group.

**Conclusion.** In the one linearizing coordinate of NDD42-01 every such $f$ is $f(z)=\mu z$. The possible complex multipliers form a discrete subgroup of $\mathbb C^\times$ with finite quotient by the powers of $\lambda$. No finite trace limit at the fixed point is required.

## 1. There is no nonidentity tangent germ

The transfer equation, after the fixed change of trace in NDD42-01, is
\[
       G(f(z))=\delta G(z)+A_f(z)+\int_{z_*}^{z} K_f(z,t)G(t)\,dt,
                  \qquad \delta^4=1.                                \tag{1}
\]
Indeed substitute (2) and its inverse from that note, use a compact path to change the lower limit in the target, then substitute $f$ in its remaining integrals. Products of the scalar Volterra operations have analytic kernels, and compact changes of lower limit contribute analytic additions. The equality is on a whole sufficiently small copy, with $z_*$ taken there.

Suppose $f(z)=z+b z^{p+1}+O(z^{p+2})$, $p\ge1$, $b\ne0$. Replace the lower limit in (1) by $0$ along the chain of NDD42-01 §2, incorporating the convergent fixed part in a new analytic $A$. Use ordinary compact subsets of $W$ for the next calculation, starting on a small disk about $z_0$. Take $m$ a large multiple of four and write $s=\lambda^m$, $C_m=c_m$ of (4) there. Thus $C_m$ is either zero or $mc$. With $z$ in that ordinary disk, $f(sz)/s$ remains in $W$, so (1) becomes
\[
 \begin{split}
 G(f(sz)/s)-\delta G(z)+(1-\delta)C_m
   &= A(sz)+s\int_0^z K_f(sz,st)\{G(t)+C_m\}\,dt .                  \tag{2}
 \end{split}
\]
The chain to zero in the integral is the same shifted chain as before. Changes of compact connecting paths inside $W$ do not change these primitives. The coefficient integrals converge since $(1+|G|)$ is integrable along the chain. In particular the integral multiplied by $s$ tends to zero. Taking differences of (2) at two $z$ first gives $\delta=1$, since $G$ is not constant.

Both sides of (2) now have ordinary convergent Taylor expansions in the small variable $s$, with the right side of the form $A_1(s,z)+m A_2(s,z)$ for analytic $A_1,A_2$. The coefficient comparison is valid even though originally $s=\lambda^m$: divide by each successive $s^j$, using $m|s|\to0$. At a given degree the term linear in $m$ must vanish, then the constant term at that degree must vanish. Apply this through degree $p$. The first nonzero left degree is $p$, and one obtains
\[
 b z^{p+1}G'(z)=a_p z^p+
          \sum_{a+d=p-1}k_{ad}z^a\int_0^z t^d G(t)\,dt,              \tag{3}
\]
where $a_p$ is a constant vector and $k_{ad}$ are scalars. The terms coming from $C_m$ do not enter this coefficient.

Equation (3), together with the differential equations for the finitely many displayed primitives, is a finite affine linear ODE with coefficients holomorphic at every nonzero point of the disk. The actual initial data on the ordinary disk therefore continue along every compact path avoiding zero; bounded coefficients along such a path prevent finite-time blowup. This contradicts NDD42-01 §2. Thus any tangent return is the identity.

## 2. Linear and discrete stabilizer

The commutator of $f$ and $z\mapsto\lambda z$ is tangent to the identity, hence is the identity. The power series of $f$ commuting with a strict contraction gives $f(z)=\mu z$. The multiplier uniquely determines the germ.

Suppose distinct such multipliers approach one. For each fixed multiplier sufficiently close to one, choose a fixed ordinary disk $B$ with $\mu B$ compactly in $W$. Use (2) for $f(z)=\mu z$ and take differences at points of $B$. Letting $m\to\infty$ gives $G(\mu z)-\delta G(z)$ constant on $B$. This argument needs bounds only for the one germ at a time. The phases are from a finite set, so along a subsequence $\delta$ is fixed, and passing to $\mu\to1$ gives $\delta=1$. Taking differences again and dividing by $\mu-1$ proves $zG'(z)$ is constant on $B$. This is the excluded logarithmic or constant germ of NDD42-01 §2.

A subgroup with no accumulation at one meets every compact subannulus of $\mathbb C^\times$ in finitely many elements, by taking quotients of a convergent sequence if necessary. The subgroup contains $\lambda$, so every coset modulo its powers has a representative with $|\lambda|\le|\mu|\le1$. This proves the conclusion.

The access qualification is needed: maps that fix the projected point but permute infinitely many disjoint local components do not by projection alone define this group. The result is local to hyperbolic ends and does not presume such ends on the measured unmarked graph.
