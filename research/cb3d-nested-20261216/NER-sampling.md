# N-ER. A signed shell-energy obstruction in the real-source construction

Research note, no independent verification. This addresses the actual illumination in R970 at $\lambda=0$. It separates finite-control feasibility from a missing compactness estimate. It is not a counterexample or a proof of uniqueness.

## A one-sided scalar bound forces near-field compactness

Fix the unit plane $p$ and $k>0$. Suppose $A_n\Subset B_n$ are smooth nested axial bodies converging smoothly to a legal strictly nested pair $A\Subset B$, in the sense of smooth boundary graphs. Let $U_n=p+s_n$ solve Helmholtz in the exterior of $A_n$, smooth up to that wall with **no** boundary condition, with $s_n$ outgoing. Write $F_n$ for the scattered FF4 pattern. Suppose
\[
 \sup_n\|F_n\|_{L^2(S^2)}<\infty,\qquad
 \sup_n E_n<\infty,\qquad
 E_n=\int_{B_n\setminus\bar A_n}(|\nabla U_n|^2-k^2|U_n|^2).
\]
Only an upper bound for the signed shell integral is required. Then the shell $H^1$ norms stay bounded. After subselection the pulled back shell fields converge weakly in $H^1$ and strongly in $L^2$. The limit is the restriction of a Helmholtz field $p+s$ on the exterior of $A$, with $s$ outgoing. The far fields converge uniformly on the real sphere and locally uniformly as entire Fourier surface-integral extensions to complex vectors. The extensions meant here are those supplied by a fixed intermediate surface, not arbitrary continuations from real angular coordinates.

Indeed, if the shell $H^1$ norms $L_n$ tend to infinity along a subsequence, divide by $L_n$. Transport the shells by smooth maps converging to the identity, chosen to be the identity on a neighborhood of a fixed smooth intermediate wall $\Sigma$, for instance a small outward parallel of $\partial A$. Weak $H^1$ compactness and compact embedding give a limit in the shell, strongly in $L^2$. On fixed interior compact sets ordinary elliptic estimates give smooth convergence after subselection. In particular the Cauchy data of $s_n/L_n$ converge smoothly on $\Sigma$, since $p/L_n\to0$. The exterior Green formula on $\Sigma$ determines all these outgoing fields beyond it. Thus the limit there is outgoing with pattern zero by the assumed $L^2$ bound after division. It vanishes by Rellich. Unique continuation makes the normalized limit zero on the connected shell. The normalized $L^2$ mass goes to zero, whereas the normalized gradient norm squared goes to one. This contradicts the upper bound for $E_n/L_n^2$. Boundedness and the conclusions without division follow by the same extraction. Far-field convergence follows directly by inserting the convergent Cauchy data in the surface formulas with kernels $e^{-ik\theta\cdot x}$ and their normal derivatives.

In fact a constant $C$ uniform in such a compact geometric family satisfies
\[
 \|U\|_{H^1(\Omega)}^2
 \le C\big(1+\|F\|_{L^2(S^2)}^2+\max(E_\Omega,0)\big).
\]
Otherwise divide a violating sequence by its shell norm as above. This is an existence estimate, not a numerically certified constant.

## Weak sampling version of R970

Use the normalized setting of R970, $U=p+iM s_q$, $q$ real and supported in a fixed core $K$ strictly within the first meridian wall, $h=\widehat q|_{S^2}$ and $F=iM h$. The real quadrature walls are determined by $\cos z-(cM/2)Hh$, $c=1/(8\pi^2)$. Fix the continuous smooth-density reference path $g_f$ of that proof, and for each $n$ require $\|h_n-g_{f_n}\|_2\le\epsilon'_n$ with $\epsilon'_n\to0$. The actual walls are uniformly close in every fixed smooth norm to the corresponding reference walls. A subsequence has $f_n\to f_*$ and smoothly convergent uniformly separated walls. All these assertions follow from the finite dimensional continuous path used for $g_f$, bounded Herglotz evaluation on spatial compact sets with every derivative, and uniform real nonzero normal derivatives.

For each reference wall use its meridian polar angle $\alpha$. Replace or supplement finitely many point constraints by finitely many conditions
\[
 \int \chi_j(\alpha)\Im U_n(x^b_{n,\ell}(\alpha))\,d\alpha=0 ,
 \qquad j\le n,\quad \ell=1,3 .
\]
Here $x^b_{n,\ell}$ is the reference polar graph shifted radially outward by $\epsilon_n>0$, with $\epsilon_n\to0$ and $\epsilon'_n=o(\epsilon_n)$. Thus both sampling surfaces are on the fluid side of the corresponding actual walls for sufficiently small error. For each wall choose a countable family of smooth real tests with dense span in $L^2$ of the angle circle, linearly independent in each finite list, and with the union of the supports of each finite list missing an open interval. For example take a dense sequence of smooth compactly supported tests in one circle cut at a point, removing linear dependencies. The geometry is away from the rotation axis.

These linear conditions for $\Re s_q$ are permitted by the density argument of R970. To see the extra point, an annihilator now gives a sum of single layers of real cosine kernels supported on finitely many proper bands of the two shifted walls, in addition to the previous entire angular terms. The complement of the support bands is connected because each of the nested surfaces has an open passage. In meridian coordinates one can join the three complementary regions through the two missing arcs. The full field vanishes first near the core by the source tests and then throughout that complement. As the layers are locally integrable, the distribution is zero. Applying the Helmholtz operator recovers the densities on the disjoint shifted surfaces, so all coefficients vanish by independence. Optional ring controls may be retained on distinct unshifted reference walls as finite measures and treated by the same argument. The old angular annihilator and optical normalization steps are unchanged. In particular independence of angular variables, correction of finitely many outputs by preimages of a basis, and continuity in $f$ still hold. The imaginary constraints prescribe fixed integrals of $-\sin z/M$ for the real source. The uniform source closeness tolerance may be made as small as needed at each finite $n$.

If one could keep $E_n$ bounded above for this sequence, the first part gives a genuine limiting outgoing field. Its real trace vanishes on both limiting walls. The imaginary traces vanish distributionally by the sampled integrals. At the inner wall this follows by the uniform $H^1$ bound, since the $L^2(d\alpha)$ difference between the sampled values and the actual trace is bounded by $C\sqrt{\epsilon_n}\|\nabla U_n\|_{L^2(\Omega_n)}$ by integration along the short radial segments. The transported traces converge weakly. At the outer wall the fixed intermediate surface already gives smooth convergence in a neighborhood. Density of the tests proves the two zero traces in full. Exterior uniqueness on each legal body would then give a pure-plane match. No rate of growth of the arbitrary buried source norm is used. This argument is **conditional on a bound which has not been obtained**.

## A class of finite-control paths where the bound is impossible

There is a concrete obstruction even before sampling. The reference path $g_f$ of R970 may be taken supported in a fixed closed reversible angular band away from both poles. Indeed the Runge annihilator far field vanishing on the open allowed directions vanishes everywhere by real analyticity. Reflection and rotation preserve a symmetric zonal band. The compact parameter selection uses only finitely many smooth densities. The resulting path retains a positive lower bound on $\|g_f\|_2$ by the choice of tolerance that produces the regular toroidal graphs, which $\cos z$ alone cannot have.

For **every** sequence of the above compact-source attempts with $\|h_n-g_{f_n}\|_2\to0$ in this band choice, the signed shell energy tends to $+\infty$. Otherwise a subsequence with upper bound would give uniform convergence to an analytic far field. After subselection its real angular restriction would have to be $iM g_{f_*}$, zero on an open cap and nonzero elsewhere. This contradicts analyticity. Equivalently the scalar optical identity in R970 would force $\Re g_{f_*}(d)=(cM/2)\|g_{f_*}\|_2^2$, impossible for this band. More generally one incompatible prescribed angular point value and a smooth limiting target already suffice, because the energy bound upgrades angular $L^2$ convergence to uniform convergence.

The divergence result does not depend on whether the extra weak sampling constraints are imposed. It rules out taking this particular realization of the real-source Runge freedom to a bounded-shell limit. It does not rule out changing the angular target family, or a true match with a different geometry. It uses the shell integral itself, not the full-space integral of N27 which includes an arbitrary interior part.
