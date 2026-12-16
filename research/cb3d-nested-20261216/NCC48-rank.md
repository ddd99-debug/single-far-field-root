# NCC48-04. A two-step first loss is necessarily simple

Under NCC48-03 let the first unpriced step have marked-start length $k_0=b+1$. Use the full moving disagreement order $m$ and the regular two-column equation
\[
             P\,dc-p\,dA=\sum_{i=0}^{b} C_i\,da_i .                  \tag{1}
\]
If $m=2$, the matrix of columns $C_i$ has rank two as a germ and $k_0\ge3$. If $m=4$ it has rank at least one and $k_0-\operatorname{rank} C\ge2$. Thus if $k_0=2$ the only possible order is $m=1$, with both $T C_0$ and $T C_1$ nonzero. Here $k_0$ denotes length, distinct from the physical frequency $k$.

## 1. A first nonzero column cannot be parallel to the ordinary pressure at multiple contact

Assume $m=2$ or $m=4$. On the selected members of NCC48-03,
\[
           A_\zeta=B(c)c_\zeta+O_*(S^2)                              \tag{2}
\]
for a holomorphic $B$ on the physical output disk, with the notation of that proof. This was proved explicitly in its §3 for $m=2$ and follows from $dA=\lambda dc$ and regularity of $\lambda$ for $m=4$. Consequently a relation $dA=f\,da_i$ for a nonzero regular state function $f$ is impossible: freeze $f$ by NCC48-03 §2, then the primitive of $B$ forces univalence by the segment lower bound for $a_i$ there. As usual one can impose any individual purported failure event as the countable terminal test before using the inverse list.

Normalize the ordinary equation and successive joint equations by the incidence factors used to obtain (1). At slot $i$ the two consecutive equations have the same nonzero coefficient on its free input, so their partial derivative difference in that variable is $C_i$ up to the fixed overall sign. Take $a_{-1}=A$ and $a_{b+1}=c$. Suppose $C_j=0$ identically for $j<i$. In the **incoming** incidence at $i$ the derivative in $a_i$ times $da_i$ then equals $-p\,dA$ in these normalizations. Indeed this holds at $0$ by its ordinary equation, and changing to the outgoing partial adds zero at each preceding vertex; passing to the opposite partial on its edge reverses the sign. Allowing the resulting alternating sign, write this as $\epsilon_i p\,dA$ with $\epsilon_i=\pm1$.

As in NDT44-01 (3), differentiation of the partial difference gives
\[
          d C_i = L_i\,da_i+\epsilon'_i I_i p\,dA,\qquad
 I_i=J_{a_i}(a_{i+1})-J_{a_i}(a_{i-1}),\qquad \epsilon'_i=\pm1.       \tag{3}
\]
Here $L_i$ is a regular column and $J_x(t)=k^2t/4+1/(4(x-t))$. Indeed the moving opposite derivatives are mixed partials at actual zeros and vanish, the highest own input derivative cancels, and the next derivative has primitive difference $I_i$ by the same calculation as NCC48-01 (2). Replacing that input differential by the incoming equation supplies (3); the alternating signs or a common nonzero constant normalization have no effect on the following pivots.

If $C_i\ne0$ and $T C_i=0$ as germs, differentiate $\det(C_i,p)=0$ using $dp=p_2 dA$ and (3). The coefficient on $dA$ is $\det(C_i,p_2)\ne0$, so this gives the forbidden regular relation. If $C_i=0$ and $I_i\ne0$ as germs then (3) again gives that relation.

It remains possible at a vanishing column only that $I_i=0$. The opposite positions are distinct, so the primitive identity gives
\[
          (a_i-a_{i-1})(a_{i+1}-a_i)=1/k^2 .                        \tag{4}
\]
If **all** columns vanish, apply (4) successively. With $v=a-A$ we obtain
\[
                c=a+n_0 v+n_1/(k^2v)
\]
for the counts $n_0,n_1$ of even and odd indices among $1,\dots,k_0$. Since $v$ is nonconstant by ordinary mark nonextension, the partial derivative with respect to $a$ at fixed $A$ is a nonzero regular pivot. Differentiate, solve for $da$ in terms of $dc,dA$, and freeze the regular coefficients as in NCC48-03. By (2) this gives an approximate primitive of $c$ for $a$, which again contradicts univalence failure. Hence the first nonzero column exists, and it is not parallel to $p$.

## 2. Consequences of the column rank

For $m=2$ we have $P=\lambda p$ and the right side of (1) is a nonzero multiple of $p$ as a differential. Otherwise $dA=\lambda dc$ and the second agreement would hold by differentiation, contrary to exact order two. Thus by §1 the rank is two. Also $\sum T C_i da_i=0$ supplies a nonzero row relation on the velocities. If $k_0=2$, this gives $da_0=f\,da_1$ with $f$ a regular nonzero pivot. The scalar form in NCC48-03 (2nd case) becomes a single nonzero regular multiple, impossible.

For $m=4$ the right side of (1) vanishes. Its rank is positive by §1. If the kernel has dimension one, all the nonzero low velocities have regular nonzero ratios given by minors. This contradicts the order-four restriction of NCC48-03. For $k_0=2$ this excludes order four. Higher orders are already excluded by NCC48-02 and order three by NPR47-04. The two-step claim now follows from NCC48-03 at order one.

No restriction on a generic simple contact has been inferred beyond the stated nonzero columns and recurrent cancellation. A genuine first loss at length greater than the shortest return remains an open possibility.
