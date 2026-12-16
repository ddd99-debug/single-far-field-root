# NEL55-07. Ordinary survivors have an inverse half-power exponential moment with a logarithmic loss

Use NEL55-06, the physical units and two short determinations of N287 and the active labels and survivor $b$ on $M$ of NLG49-4. Then
\[
                \int_M \exp\left(
                  \frac{c\,|b|^{-1/2}}{\log^{62}(e+|b|^{-1})}
                               \right)\,d\ell<\infty              \tag{1}
\]
for some $c>0$. The corresponding tail holds for the maximum physical modulus of each actual output from a compact initial collar launch until its termination. Consequently for all integers $j\ge1$,
\[
          \left(\int_M |b|^{-j}\,d\ell\right)^{1/j}
                        \le C j^2\log^{124}(e+j).                   \tag{2}
\]

## Proof

Use one fixed ordinary intermediate collar start from NLG49-4 §3. Its marginal short cost is bounded by a constant times (1) of NEL55-06 by interior Harnack. Take a large physical radius $R$ and put $u=\sqrt R\,\log^{62}R$. On an output path, reaching radius $R$ before either of the two lines $|\Re(h A)|=u$ in the rotated coordinates has cost $\le C e^{-cR/u}$ by the ordinary planar strip bound, including earlier termination. At its first line hit with modulus at most $R$, if the input short history has stayed below $u/3$, use the higher short exterior at $u/2$ for its radial comparison. The part of its leg before the fixed exponential cutoff has length $O(1+\sqrt u)$ by N444 §2. The remaining portion has length $\le e^{-c_1u}$ off probability $\le Ce^{-c_2u}$ by the stopped area estimate there. Apply N454 after the final entry into the small low disk, with the genuine determination and compact-source trace. This bounds the weighted nonplane log by
\[
                    u/2+O(\sqrt R+\log u)<3u/4
\]
for large $R$. The growing plane at the genuine high zero has weighted log at least $u-O(1)$, which is impossible. The exceptional probabilities and the cost of the short history by NEL55-06 therefore give
\[
 \Pr\{\sup|A|\ge R\}
      \le C\big(e^{-cR/u}+e^{-c u}+e^{-c u/\log^{124}u}\big)
      \le C'e^{-c'\sqrt R/\log^{62}R}.
\]
All stopping comparisons use the observed lift up to its actual termination. The law of the input outer exit dominates a fixed positive multiple of angular length, and the $d$ active lifts give the actual unordered list at that exit. As in N444, $|b|^{-1}\le C(1+|\psi(b)|)$ there. Integration proves (1).

For (2), for sufficiently large $x$ set $y=\sqrt x/\log^{62}(e+x)$, so $\log(e+x)\le C\log(e+y)$ and $x\le C y^2\log^{124}(e+y)$. With $c$ from (1), the supremum of
$y^2\log^{124}(e+y)e^{-cy/j}$
over $y\ge0$ is $\le C j^2\log^{124}(e+j)$. This follows by $y=jv$ and the exponential bound on every fixed logarithmic power of $v$. Integrating against the exponential moment yields (2).

The logarithmic loss in (1) prevents deduction of a full order-$1/2$ exponential moment solely from this comparison. In particular an arbitrary factor growing like $e^{C\sqrt{|A|}}$ cannot be integrated absolutely by (1) without further estimates. The pure line test above would fail for additional incident components of nonzero exponential type in the high variable.