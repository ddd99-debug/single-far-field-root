# NHR57-2. An absolute late oscillation test at an actual high output

Assume the one-sheet finite expanding geometry of NLS45-09 and NHQ46-01. Use the actual weighted nonplane $G_\sigma$ and $P_\sigma=\sqrt{v-x}\exp(h_\sigma(v+x))$, $h_\sigma=\sigma k/2$, in the signed coordinates of N466. In particular $G_\sigma=-P_\sigma$ at a true zero with the corresponding choice of weight, and $(G_\sigma)_{xv}=V G_\sigma$ with $V=k^2/4+1/(4(x-v)^2)$. Fix an exterior anchor $b$ in N454, for example on the remote circle of N353. Take both short determinations and both physical signs when testing at $b$. Choose the length unit and the sufficiently late fixed collar as in N454. For large enough fixed $s_0$ use the rays
\[
 X(s)=\xi e^{-e^{-s}},\qquad x(s)=\psi(X(s)),\qquad |\xi|=1,\quad s\ge s_0 ,
\]
also for shifts $s+w$, $|w|\le c_0$ with $0<c_0<1/8$. They all lie in the small low disk there. The compact initial portions to this collar may be included with fixed costs. Put
\[
 H=1+\left(\int_{\exp(-e^{-s_0})}^1|\psi'(u\xi)|^2\,du\right)^{1/2},\qquad
 A(S)=1+\sup_{s_0\le s\le S,\ |w|\le c_0,\ \sigma,\text{ determination}}
                 |G_\sigma(x(s+w),b)|.
\]
The low length from $s\ge s_0$ to the end of the ray is $\le H e^{-s/2}$ by Cauchy–Schwarz. Distortion controls the bounded shifts at the same rate, with a fixed factor, using an adjacent real interval at unit distance or less. We allow $H=\infty$. It is finite a.e. by bounded area on the collar. All comparisons below are uniform in $\xi$.

## 1. A short early test

For each fixed $K>0$ there is $\eta=\eta(K)\in(0,1)$ such that, for all large $R$,
\[
 H+A(K\sqrt R)\le e^{\eta\sqrt R}
 \quad\Longrightarrow\quad
        \max_j |q_j(x(s))|<R/4\quad(s_0\le s\le K\sqrt R).            \tag{1}
\]
Here $q_j$ are the genuine active labels, with their multiplicities.

If false take $R\to\infty$ with $\log(H+A(K\sqrt R))=o(\sqrt R)$ and a violating depth $T$. NHQ46-01 gives $c\sqrt R\le T\le K\sqrt R$. Use the local zero-slope case of N468, for which only one fixed width of shifts is needed. To spell this out, take any fixed $\delta>0$. On all $s\in[\delta T,T]$, $|w|\le c_0/2$, we have
\[
                    \max_j|\Re(h_+q_j(x(s+w)))|=o(T).
\]
Indeed a violation by $\epsilon T$ forces a root at modulus $>rT^2$ for some small fixed $r>0$. On the low path along the ray to $s$ and then to the shift, N454 up to that modulus costs $o(T)+C\sqrt r\,T<\epsilon T/2$ in log, by choosing $r$ small. The offending plane could not be paid on this disk. Follow the root back to its last hit of $rT^2$. Its depth on that portion stays above $c_r T$ by NHQ46-01, and its length is $O(T^2)$ by the symmetric sum derivative and unique large label argument of N468 §1 (all other labels are $O(\sqrt T)$ by NLS45-09). The low length is $O(H e^{-c_rT/2})=o(T^{-2})$, including the bounded adjustment. The high disk log is $O(T)$ by N454. The whole bounded-turn access to the initial modulus $rT^2$ with either short determination costs less than $\epsilon T/2$ in log. This violates N470 (1), or N466 applied at the maximal plane. This reasoning uses no shifted depths past the available terminal test tube.

For the holomorphic sum $Q=\sum_j q_j$ the real part on the fixed shift disks is therefore $o(T)$. The interior harmonic derivative estimate gives $|(d/ds)Q(x(s))|=o(T)$ uniformly on the real interval. Since $|Q(x(\delta T))|\le C(1+\delta T)^2$, integration and then $\delta\downarrow0$ give $|Q(x(T))|=o(T^2)$. All but the largest label are $O(\sqrt T)$. This contradicts the violation and proves (1).

## 2. The high approach after the early test

Choose $K$ sufficiently large, depending on the fixed constants in N454, and $\eta(K)$ as above. Suppose (1)'s hypothesis holds but $|q_j(x(T))|=R$ at some later $T$. Follow a continuous lift $v_s$ through that true root back to its last entry into $[R/4,4R]$ in modulus, at depth $s_*$. Such an entry exists by (1), with $s_*>K\sqrt R$. On a compact radial interval the finite analytic correspondence can be lifted through any ramification by the local finite power coordinates. Only the part in the high annulus is used, with coherent actual zero determinations. No uniqueness of a large label at arbitrary later depth is needed. Write $I=[s_*,T]$ and
\[
 M=\max_{s\in I,\sigma}|P_\sigma(x_s,v_s)|,\qquad
 W=\max_{\sigma,\text{ determination}}
       \operatorname{osc}_{K\sqrt R\le s\le T} G_\sigma(x_s,b),
 \quad x_s=x(s).
\]
Oscillation means the complex diameter along the indicated lift of the short trace. Then for a uniform $c>0$ and all large $R$,
\[
                            W\ge c M\ge c'\sqrt R .               \tag{2}
\]
This is an *unscaled* terminal oscillation, with no assumption on the later prices or on the length of the high trajectory.

Suppose to the contrary that $W=o(M)$. Take a maximizing position $(x_a,v_a)$ and sign. The two endpoints of the high path on $I$ are at least $3R/4$ apart. From $v_a$ go towards one endpoint up to the first exit of the disk $|v-v_a|<\epsilon R$ for small fixed $\epsilon>0$, say $\epsilon=1/64$. Use one fixed determination on this disk transported from the position. For each high point $v_t$ of this subpath take a bounded-turn access from $b$ to $v_a$ and a segment in the disk to $v_t$, total length $O(R)$. On the product with the low interval the determinations are coherent by separation and continuation in the disk. Choosing either short determination as necessary is allowed. In particular no bound on the length or winding of the *actual* path before the chosen disk is needed.

Set $A_e=A(K\sqrt R)$. The entire real short leg to this product costs at most $A_e+W$ up to a compact initial constant. By N454 all corresponding high values, including on these accesses and on the disk, are bounded by
\[
              C(1+H)(A_e+W)e^{C_1\sqrt R}.
\]
Integrating the mixed equation at fixed high argument after subtracting the values at $b$ gives
\[
 G_\sigma(x_a,v_t)
 =-P_\sigma(x_t,v_t)+G_\sigma(x_a,b)-G_\sigma(x_t,b)+E_t ,
\quad
 |E_t|\le C R H e^{-K\sqrt R/2}
                    (1+H)(A_e+W)e^{C_1\sqrt R}.                  \tag{3}
\]
The entire correction $1/(4(x-v)^2)$ is retained. Since $M\ge c\sqrt R$, $H+A_e\le e^{\sqrt R}$ and $W=o(M)$, taking $K/2>C_1+5$ makes $E_t=o(M)$. Thus $G_\sigma(x_a,v_t)=-P_\sigma(x_t,v_t)+o(M)$ throughout the crossing.

The holomorphic function $-G_\sigma(x_a,v_a+z)/P_\sigma(x_a,v_a)$ on $|z|<\epsilon R$ has upper log $O(\sqrt R)$ there and modulus $\le2$ on a path from zero to the boundary. The slit estimate of N466 §2 gives a subsequential entire limit bounded by $2\exp(C\sqrt{|z|})$. On the path up to the first unit exit the moving low argument changes by $o(1)$ and the square-root ratio tends uniformly to one. The limit agrees with $\exp(h_\sigma z)$ on a set accumulating at zero, using points of radii $1/j$. This contradicts the growth bound and proves (2).

Both parts concern this conditional continuation geometry only. The crucial small order in N454 and the exponential of nonzero fixed linear type on the actual path are not available as a pair for the mixed incident constructions. In particular no step treats large finite modes as a pure incidence by approximation.