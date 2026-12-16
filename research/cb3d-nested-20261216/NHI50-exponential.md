# NHI50-3. Exponential rigidity for N404 and actual separation on a whole word

Use N402, N404 with the same bounded parameter sets and fixed constants. The conclusion sharpens to
\[
               |a-b|+\sup_{\rm pair}|u-v|\le e^{-cR}                \tag{1}
\]
for some $c>0$ and all sufficiently large $R$. Here $b$ is the second low argument called $c$ in N404. This is under the **same** smallness and holomorphic-annulus hypotheses of N404. The gain applies even when the two low ancestors approach the same physical limit.

## 1. Finite holomorphic tests after the simultaneous turn

By N404 the offsets $\Delta$ tend to zero, its §4 having excluded the unbounded subsequences. By (5) there, on $|v|=K_2R$ the single-valued holomorphic function
\[
 B(v)=f_a(v)-\beta'\sqrt{s(v)/v}\,f_b(s(v)),\qquad
              s(v)=v+\Delta-\kappa^{-1}\log(s(v)/v)
\]
has modulus at most $e^{-c_1R}$, using the square root near one. The $\beta'$ stay in a compact subset of $\mathbb C^*$. For $\Delta$ near zero the solution $s$ exists jointly holomorphically in $\Delta,v$ on a fixed exterior, by the implicit function theorem near $1/v=0$ in the unknown $s-v$. Thus every Laurent coefficient $b_l(a,b,\Delta,\beta')$ of $B$ on that exterior is holomorphic in these four parameters by integration over a fixed circle. By the moving large circle
\[
                       |b_l|\le (K_2R)^{-l}e^{-c_1R}                \tag{2}
\]
at actual test parameters, for each fixed integer $l$.

At a common zero of all the coefficients $B$ vanishes identically. The relation $s e^{\kappa s}=e^{\kappa\Delta}v e^{\kappa v}$ gives the plane relation with a nonzero constant on a local simply connected disk. The sine relation holds there too. N402 forces $a=b,s=v$, hence $\Delta=0$, and then $\beta'=1$ since the sine factor does not vanish identically. This argument imposes no extra dependence among the four parameters.

Use Noetherianity of the convergent power series ring in finitely many complex variables and the local analytic Nullstellensatz (the ideal of the common zero germ is the radical of the defining ideal). At any accumulation point of actual test parameters all coefficients vanish by (2). In its local ring choose finitely many of the $b_l$ generating their ideal. Their common zero germ is contained in $a=b,\Delta=0,\beta'=1$. To see this for the infinite family, take irreducible representatives of the finitely many components of the finite zero germ inside a small open set where **all** $b_l$ are holomorphic. Each coefficient vanishes on each component near the base point, hence on the entire representative by analytic identity. The preceding N402 argument therefore applies.

Powers of $a-b$ and $\Delta$ now belong to that finitely generated ideal. They are finite analytic linear combinations of the selected Laurent coefficients on a smaller neighborhood, with multipliers bounded after shrinking once more. Thus (2) gives $|a-b|+|\Delta|\le e^{-c_2R}$ there. A finite covering of the compact accumulation set gives uniform exponents. On the original path (4) of N404 uses the same near-identity logarithm when $\Delta$ is small; the contraction estimate gives $s-v=O(|\Delta|)$ uniformly there. The exponential replacement error of N404 §1 finishes (1).

## 2. Physical separation of true low ancestors

For any fixed $\lambda_0>0$ and fixed depth $J$, off events of finite integrated probability, every two low positions $a,b$ in ancestor–descendant order on the tree of NHI50-1 obey
\[
                             |a-b|\ge e^{-\lambda_0n}.              \tag{3}
\]
Indeed on the retained segment their disk depths are ordered by at least the factor $\lambda>1$ by expansion along the chain. Their pseudohyperbolic distance is bounded below uniformly, so near physical distance $r$ both distances to $L$ are at most $C r$ by Schwarz–Pick as in NLG49-3 §1. For the two disk endpoints $X,Y$ the bounded nonvanishing product $(\psi(X)-\psi(Y))Y$ of that note still works even without a direct edge.

Start checking at the launch of the last edge while the selected ancestors are active. The last parent has compact starting depths by NHI50-1 §1 and thus the last child is in a compact subset of the ordinary disk. The first coordinate can already be close to the unit circle, but its physical distance to the last child is bounded below by compactness of the latter, the pseudohyperbolic gap and local continuity of the chart. Hence the positive harmonic negative log of the product plus a fixed constant has uniformly bounded initial value. At the end of the whole segment (parent or ancestor return, or true death), Fatou gives a uniform bound on the integral of the negative log of the final physical separation. Upon first entering distance $r=e^{-\lambda_0n}$ further motion by $\sqrt r$ costs $O(r^\gamma)$ by the annular escape estimate in the two marginal clocks. The integrated probability in $dn$ of such entrance is bounded by the negative-log tail integral and that exponential error. Use the finite expected number of launches exactly as in NHI50-1. This proves (3). Arbitrary siblings are not covered.

Consequently N404 with $R\ge c_3 n$, for fixed $c_3>0$, is impossible on a positive normalized pressure mass of contacts when the low arguments are these two actual ancestor positions or exponentially accurate freezes of them. There is no need for distinct physical limits. The required sustained comparison and the opposite sign price are separate issues.
