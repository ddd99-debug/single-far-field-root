# NWB51-6. Exact single-pressure defect, powers and the reversed angular kernel

The issue in NWB51-5 can be seen at the actual prescribed atom without taking any other measured data. Use $c=k/(8\pi^2)$, $c_0=c/2$, $W=S_B^*S_A$, $V=S_A S_B^*=S_B W S_B^*$, $C g(\omega)=\overline{g(-\omega)}$, and $Q$ the true conormal map for $B$. Suppose the unit plane matches. In any formula with an auxiliary $g$ assume it too matches, i.e. $Wg=g$. All angular distribution products below are pairings with smooth far outputs, not squares of atoms.

Put $F=F_Bg$. Then for the comparison outgoing maps $V^rD_0$ of NWB51-5 the Green-transpose pressures of $g$ all remain $Qg$. But the optical discrepancy is exactly
\[
 \Im\langle g,V^r F\rangle-c_0\|V^r F\|^2
                =-c_0\|(V^r-I)F\|^2 .                               \tag{1}
\]
In fact $V^r S_Bg=S_Bg$. Write $g=S_B g-ic F$, use this invariance in the first slot paired with $V^r F$, then take the imaginary part and use the ordinary optical identity at $g$. The latter extends to distributions by smoothing approximation. In particular at $g=\delta_d$, $r=1$, the right side of (1) equals
\[
                  -c_0\|F_A\delta_{-d}-F_B\delta_{-d}\|^2.             \tag{2}
\]
Indeed $(V-I)g=-ic(V-I)F$, and $V^*(V-I)g=-(V^*-I)g$ has the same norm. But $(V^*-I)g=S_B(S_A^*-S_B^*)g$, and $S_D^*=CS_DC$ by physical reciprocity. Formula (2) concerns a mathematical property of the unknown pair. It presupposes no observation at $-d$.

## The case of multiple modes

On the axial angular Hilbert space let $K_0=\ker(W-I)$ and $K_1=\ker(V-I)=S_BK_0$. These have dimension at most $m-2$, where $m$ is the full axial chamber multiplicity. All matching inputs inject linearly into the chamber by restricting the total for $A$. This follows by the two real Dirichlet traces and continuation, with injectivity because an entire outgoing incident is zero. The two matching distributions $\delta_d,C S_B\delta_d$ have independent atomic parts at the two poles. The latter matches since its physical total is the conjugate, giving the dimension bound.

One can always select $g=\delta_d+j$ with $j\in K_0$ so that $F_Bg\perp K_1$. To prove solvability let $P_0$ denote orthogonal projection on $K_0$. The required linear equation on $K_0$ is
\[
 P_0 F_B^* j=-P_0 F_B^*\delta_d
\]
by $S_B^*F_B=F_B^*$. The annihilator of its left operator is precisely $K_0\cap\ker F_B$. Indeed if $z\in K_0$ and $P_0F_B z=0$, the optical identity for $z$ gives $F_B z=0$. This subspace also annihilates the right side. Finite-dimensional solvability follows, and the resulting $F_Bg$ is independent of the ambiguity.

For clarity, $F_Bg\ne0$ even for this possibly only $L^2$ correction. One can use the one-atom proof of R485 with integrable density. If it vanished, $P=p+Hj$ would vanish on the complete wall by Rellich. On a real transverse line $b(s)$ crossing the projection of a material ball, consider $P(b(s)+zd)$ and its reflected conjugate, entire in both $s,z$. For real $s$ their common zeros stay in a fixed bounded set of $(s,z)$. For $\Im z\to-\infty$ divide by the plane exponential and use dominated convergence on $|j|e^{k(\Im z)(1-\omega_z)}$. Use the reflected function for $\Im z\to+\infty$. With $\Im z$ bounded, the diffuse Fourier integral tends uniformly to zero at real spatial infinity by $L^1$ approximation on the sphere by smooth densities, uniformly for the compact family of imaginary heights. Each real-$s$ fiber of common zeros is finite since the first function is not identically zero. Their projection onto the real $s$-line is locally a finite union of analytic zero sets: isolate the finitely many common roots, use Weierstrass preparation in $z$ on both germs and take their local resultants, with compactness excluding other roots. Consequently the bounded closed projection cannot contain an interval. Indeed continuation at an endpoint of an interval would extend it. Every vertical line over the projection interval of the chosen ball must meet the wall, contradiction.

For this $g$, (1) gives
\[
   \lim_{N\to\infty}\frac1N\sum_{r=1}^N
        \Im\langle g,V^r F_Bg\rangle=-c_0\|F_Bg\|^2<0 .               \tag{3}
\]
This follows by summing the unitaries on the orthogonal complement of their fixed space, where their Cesàro mean tends strongly to zero. For example use the telescoping sum on the dense range of $V-I$ there and uniform boundedness.

When $m=2$, $j=0$ and (3) holds for the uncorrected prescribed atom. Also the opposite input cannot match in that case, since subtracting it from $C S_B\delta_d$ would give a nonzero $L^2$ element of $K_0$. Thus (2) is strictly negative then. For arbitrary $m$, the same Cesàro computation on the original atom gives $c_0(2\|\Pi_{K_1}F_B\delta_d\|^2-\|F_B\delta_d\|^2)$, with no assumed strict sign. The correction $j$ used to obtain (3) is only an auxiliary test.

Pressure preservation and the use of real scattering unitaries do not make $V^r D_0$ a physical trace map for the original free input. In particular a negative value in (1)–(3) is a failure of this proposed completion, not a contradiction to the original single-column hypothesis.
