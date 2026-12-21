# Relative open families beyond the five-jet obstruction

This is an author addendum to edge-orders.md. Use all its physical conventions, the full exposed right-angle circle, $b=4,K=1$, and the single unit plane. Let $H_*=-1409/2520$.

**Claim.** There is a fixed $\epsilon_*>0$ such that the complete mirror far fields differ for every legal material with
$$
 h=P(\phi)v^4+L(\phi)v^6+R(\phi)v^7+E(\phi)v^8+
                             H(\phi)v^9+O(v^{10})
$$
in the scaled parabolic chart of that manuscript, provided
$$
 \|(P-1,L,R+4,H-H_*)\|_{C^4(S^1)}<\epsilon_* .
$$
Here $E$ and all higher coefficients are unrestricted. In particular the four displayed restricted coefficients need not have any angular symmetry. This is relative openness within the specified degenerate lower jets. Perturbations changing those lower jets are not covered.

**Proof.** By (C8) for $j=1$ a matched physical phase of first transverse order $m=2\bmod4$ has a nonzero smooth periodic coefficient function $A$ in the kernel of
$$
  \mathscr D_m=M(\mathcal B+\mathcal P+\mathcal Q),\qquad
  a=m+1,\quad c=m+7,\quad M=a(a+2)(c-2)c .
$$
Use the superscript $0$ for constant data $(1,0,-4,H_*)$. At angular frequency $n$ let $d=(m+3)(m+5)$ and $T=1/4-n^2$. By (C9) the multiplier of $-\mathscr D_m^0$ is
$$
 -M H_*-2[256-T^2+(d-2)T].
$$
At $n=0$ it is zero for $m=2$ and at least $c_1 m^4$ for $m\ge6$, by strict decrease of the positive fraction in (C9) and the lower bound on $M/m^4$. Its increase from $n=0$ is exactly $2 n^2(d-5/2+n^2)$. Parseval gives
$$
 -\langle A,\mathscr D_m^0 A\rangle
       \ge c_2(\|A''\|_2^2+m^2\|A'\|_2^2+m^4\|A\|_2^2),       \tag{S1}
$$
for all $m\ge6$, and for $m=2$ when $\int A=0$. All inner products here are real.

Writing $\mathscr D_m-\mathscr D_m^0=\sum_{j=0}^4 a_j\partial_\phi^j$, for perturbations of the indicated size $\epsilon\le1$ one has
$$
          \|a_j\|_{C^{\max(0,j-2)}}\le C\epsilon\,m^{4-j}.      \tag{S2}
$$
For explicit verification collect the coefficients in (C8) **after** multiplying by $M$. The coefficients of the fourth, third and second derivatives before subtracting the constant data are respectively
$$
\begin{aligned}
 &-2P,\qquad 4(a+2)P',\\
 &\frac{3M}{ac}(L-R-4P^2)
      +[2(m^2+8m+13)-1]P
      +\left(\frac{M}{2ac}-\frac{3M}{2c(c-2)}\right)P'' .
\end{aligned}
$$
Indeed $X_0Y=2(\lambda^2-\mathcal T^2)$ and $Z=-4\mathcal T$ in that notation. In the first derivative from $M\mathcal Q$ one needs the cancellation
$2M P P'-(2M(m+3)/c)P P'=8M P P'/c$. All other first derivative terms have coefficients of size $O(m^3)$ or less times a polynomial in the wall data and derivatives through order three directly in (C5),(C8). The undifferentiated terms have size at most $O(m^4)$ times such polynomials through order four. Subtracting the constant profile proves (S2).

Integrate by parts twice at $j=4$, once at $j=3$, and use Cauchy–Schwarz in each term. Equation (S2) yields
$$
 |\langle A,(\mathscr D_m-\mathscr D_m^0)A\rangle|
       \le C'\epsilon(\|A''\|_2^2+m^2\|A'\|_2^2+m^4\|A\|_2^2).
$$
Formal self-adjointness of the varied operators is unnecessary. Taking $C'\epsilon_*<c_2$ in (S1) excludes every nontrivial leading order except $m=2$. For that order no nonzero kernel element has mean zero. If both independent real phases start there, a constant real combination kills the mean of their leading coefficient. Either a nonzero mean-zero coefficient remains, impossible, or the combined phase starts at a higher order, also impossible. Nontriviality and finite order for this combination follow as in §1 of edge-orders.md from the true unit plane and the own-wall frequency argument.

**Comparison.** All the five-jet equations (C5)–(C6) vanish in this class, and the lower rows through $m+7$ still permit arbitrary leading angular data in the formal problem. The construction in §6 of edge-orders.md works unchanged for trigonometric-polynomial perturbations of these four angular coefficients, since all radial inversion steps use only fixed finite orders. Taking such perturbations and the same divergent Taylor tail supplies legal radial examples satisfying (10) with no formal analytic transverse normal arc, positive symmetric difference, and polar radial width greater than $\pi$. Neither a fixed analytic circle collar nor a fixed chamber spectrum is assumed. The exclusion does not cover all orthogonal circles, let alone general CB.
