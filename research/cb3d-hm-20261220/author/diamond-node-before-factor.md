SUPERSEDED. Cubic integral and X coefficient corrected in diamond-node.md.

# A true angular node and the exceptional spectrum with no finite angular representation

HM author theorem. Use the setting of diamond-angles.md, including the narrow buried sector and no condition (D1). Use diamond.md §§2–3 for the axis identity, diamond-angles.md §3 for the differentiated kernel bounds and diamond-exception.md for the two-weight test. The tangent pairing is shared with the different-degree analysis in the coverage notes.

**Theorem.** There cannot be two real solutions of different leading meridian degrees $m<l$ with the same normalized angular coefficient $A$ satisfying $PA=0$. The same conclusion applies to proportional such coefficients. No common parity is required. This rules out the putative exceptional pair even if the exposed displacement has arbitrary angular concentration and has not been parametrized. It does not by itself show that all other unequal-degree pairs reduce to this case.

Here $A$ is a real sinusoid of order $j_0>0$. The key issue is control near all its real zeros, where division by the leading pressure is not uniform. These zeros will eventually remove the low Fourier components from the obstruction. We use no approximation by nonvanishing leading coefficients.

## 1. Holomorphic lifting at a real pressure node

Use the notation $u_i$ for the density-corrected fields, as in diamond-angles.md. In the characteristic product take
$$
           G(t,v,\phi)=t^{-m}u_1(tv,t,\phi),\qquad
                     |\arg t|<\pi/2+\delta_1 ,
$$
with small fixed $|v|$ and a small complex angular strip. The same construction could be made with the higher order field. The holomorphic function $G$ tends with every fixed number of $v,\phi$ derivatives to $p_m(v)A(\phi)$ where $p_m(0)=0$ and $p_m'(0)=1$. Indeed the whole transverse leading part is the harmonic homogeneous term of §2 of critical.md, with sign as in (D4). Also $G(t,0,\phi)$ is uniformly flat by the product Taylor bounds and the actual zeros.

At each real simple zero $\phi_0$ of $A$, the limiting function has invertible Hessian in the two variables $(v,\phi)$ at $(0,\phi_0)$, with zero diagonal.
For all sufficiently small $t$ in the sector there is a unique nearby critical point $(v_*,\phi_*)$, holomorphic in $t$ by the uniform implicit function theorem. For real positive $t$ its critical **value** is zero. To see this, on the true graph $v=h(t,\phi)/t$ the real function $G_v$ changes sign across $\phi_0$ by convergence to $A$. At a zero of $G_v$ on that graph one also has $G_\phi=0$ by differentiation along the true zero. The critical point so obtained is the preceding one. The critical value therefore vanishes throughout the sector by analytic continuation.

For $q=\phi-\phi_*$ solve
$$
            q^{-2}G(t,v_*+b q,\phi_*+q)=0 .
$$
There is a removable singularity at $q=0$. The limiting equation there is $A'(\phi_0)b=0$. Thus a unique branch with small $b$ is holomorphic in a fixed disk and tends to zero uniformly on a smaller disk as $t\to0$, since $b=0$ solves the entire limiting equation. It gives a holomorphic graph $v$ through the critical point. On any fixed small circle centered at $\phi_0$, $A$ is bounded away from zero and this graph agrees with the unique small simple root, uniformly flat as in diamond-angles.md §2. The maximum principle gives the same flatness inside. On the real positive radius the graph is the true one even through the node. Indeed the true graph is uniformly small in $C^1$, passes through the critical point and hence has small slope quotient $(v-v_*)/q$ there, selecting exactly this root.

Gluing at the finitely many nodes proves that the negative of the exposed graph extends as a uniformly flat holomorphic $H(t,\phi)$ on a full angular strip and a sector wider than $\pi$ about the positive real ray. The sign is $H=-h(t,\phi)$ there on the real experiment. Both zero identities $u_i(-H,t,\phi)=0$ hold there by continuation. In particular the lift cannot be replaced by an angular meromorphic extension with poles approaching the real zeros of $A$.

## 2. The cubic row

Use $a,b_\pm,Z,E,K$ from diamond-angles.md §2, and $Y=Z-2a-b_+-b_-$. Work on the two entire angular lines $\phi=\theta\pm i\sigma$ for a sufficiently small fixed $\sigma>0$ in the interior of all strips. Both are free of zeros of $A$. Use the sum of their squared $L^2$ norms as the angular Hilbert norm squared. Take $n=4j+1/2$ along the sequence of diamond-exception.md. We have $\|Z\|_n\ge cN$ and $\|K\|_n=O(N),\ \|E\|_n=o(N)$ from the single-row estimates in diamond-angles.md §4. That step only uses one degree at a time.

For each solution use the axis identity (D3) with the right side moved to the left. Divide by $r^{m_i-1}$ and subtract the second normalized row from the first. In the local terms of each row the common leading term is $AE$. The quadratic pressure term is zero since $PA=0$, while the cubic one is
$$
      r^3 C_i(a-K+b_++b_-)= -r^3 C_i(Y+E),\qquad
                 C_i=-k^2 c A/(m_i+1).
$$
For the first potential term of the kernel in §3 of diamond.md use the diagonal datum of $K_q$ to one further order:
$$
      \frac{q(0)(r+y)}4+\frac{q'(0)(r+y)^2}{16}.
$$
In the difference of the kernels at $r,-r$ this gives $q(0) r/2+q'(0)r y/4$. The potentials for the two respective axes in (D3) have derivatives $T/2,-i T/2$ at zero, where $T=4k^2c-P/c$. Thus the first two integral terms in each normalized row, with uncorrected input, are
$$
 \frac{r^2}4 P\mathcal I_{m_i}[A(2Z+E)]
       -\frac{r^3}8 T\mathcal I_{m_i+1}[A(Y+E)] .
$$
For example the second integral uses the combination $a-K+i(-i b_+-i b_-)=-(Y+E)$.

The errors in the difference after division by $r^3$ cost $o(N)$. Here are the bounds using precisely (A1)–(A3) of diamond-angles.md, with $B_0=B(R)$ there. Each bound below is a norm ratio against $N$. The unexpanded local terms cost $O(R)$. For potential count $j\ge3$ retain two powers of $1-x^2$. This costs $O(R^3 B_0^6/n^3)$ in total. For $j=2$ the leading inputs $A$ times the four scalar displacements are identical, with only the dilation weights differing. Their difference has the factor $x^{m-1}-x^{l-1}=O((1-x)x^{m-1})$. With the existing factor of $1-x^2$, this costs $O(R B_0^4/n^3)$. For $j=1$ the same difference gains one power of $1-x$ beyond the displayed quadratic and cubic terms, giving $O(R B_0^2/n^2)$. Input corrections contain at least $(rx)^3$, so for $j=1,2$ cost $O(R^2 B_0^2/n+R^4 B_0^4/n^2)$ without subtraction. All tend to zero. In particular these comparisons take place on the two lines before a Fourier projection and do not assume bounded angular degree for the perturbation.

Put $d=(m+1)(l+1)$ and set
$$
             X=A(2Z+E)+\frac{r}{2c} A(Y+E).
$$
Multiply the row difference by $4/(r^2(l-m))$. The two $P$ terms combine using $\mathcal I_m-\mathcal I_l=(l-m)\mathcal I_m\mathcal I_l$ and $\mathcal I_m(rF)=r\mathcal I_{m+1}F$. The remaining constant-coefficient integral from $T$ has norm $O(N/n^2)$ after division by the extra $r$. Thus
$$
             -P\mathcal I_m\mathcal I_l X=\frac{2k^2 c}{d}\,r B_*+e,
          \qquad B_*=2AY,\quad \|e/r\|_n=o(N).
 \tag{N1}
$$

## 3. The two-line projection

For a function holomorphic across the closed strip, its angular norm on the two lines is equivalent to the Fourier sequence norm with squared weights $\cosh(2\sigma j)$. In this space point evaluation on the real circle is bounded by Cauchy–Schwarz. For every function vanishing at the $2j_0$ real zeros of $A$ the projection $\Pi$ onto $|j|\ge j_0$ controls the full norm. Indeed the lower trigonometric polynomial is bounded in norm by the sum of its values in modulus at those points, by finite-dimensional injectivity as in diamond-exception.md. The lower polynomial's values are the negatives of the higher part's values. The claim applies to $X$, including its errors inside the factor $A$, by §1 and the assumed negative angular strip. On the two lines $|A|$ is bounded below. Hence
$$
                 \|\Pi X\|_n\ge c'\|X\|_n\ge c'' N.
$$
Use (N1) projected onto these modes. On each shifted circle $P$ is the same real-coefficient angular multiplier, with $-P$ nonnegative there on the selected modes. The $n$-line relation (E3) holds with projected variables since $X-2AZ=o(N)$ in norm and $A$ is fixed. It follows on the two-line Hilbert space by the Fourier transform in radius applied to the holomorphic $H$. All cutoff errors including fixed angular derivatives are harmless by the unconditional bounds on a slightly larger strip. The tangent pairing of diamond-exception.md §2 thus applies on both lines, with Plancherel in angle justified by these same strip bounds for each fixed weight. It gives a contradiction, proving the theorem.
