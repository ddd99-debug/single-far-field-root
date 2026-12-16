# NHI50-4. A common continuous high excursion for the actual finite word

Under NHI50-2 choose $m\ge2$, its fixed depth $J$, and a positive normalized integrated mass of contacts at level $n$ carrying $m$ high incidences on one directed low word. Require the root to carry one. There are fixed $0<\varrho<1/8$, $K<\infty$, and $c>0$ such that on a positive normalized part one can follow these same incidences throughout the **continuous** interval
\[
              [S_{(1-\varrho)n},S_n]
\]
of the original root's first two short hitting times. Here a first time is the absolute first hit from the original ordinary marginal start. The levels are separated by a fixed fraction. On the entire interval:

1. The actual low word, including every ancestor, stays within physical distance $e^{-cn}$ of its final positions. Any prescribed fixed bound $e^{-\lambda_0 n}$ with $\lambda_0>0$ can be imposed as lower separation between its distinct positions in word order after shrinking $c$ in the motion assertion or using a still smaller $\lambda_0$. More precisely (3) of NHI50-3 applies at the final positions for every fixed $\lambda_0$, and the whole interval has that lower bound with a constant factor when $\lambda_0<c$.
2. Every retained high child $A$ has $|A|\le K n$ and $-\sigma h\Im A\ge n/2$ with the same winning sign $\sigma$. Its diameter on the interval is at least $\varrho n/(2h)$. Consequently after passage to the $a,t$ convention of N404, the displacements from the corresponding frozen low arguments meet the size, sign and diameter requirements there, allowing adjusted fixed constants.
3. The spatial high incidence word can be identified at both contacts by continuing the actual low lifts. One is free to restrict to a positive subsequence for any of the finitely many choices of indices or signs. This statement concerns positions; it does not yet compare arbitrary pressure derivatives along the interval.

## Proof

Choose the mass bound of NHI50-2 §4 first, depending only on the fixed collar and $J$. The bounded-proportion cutoff can be made at the end. Put $v=(1-\varrho)n$ with $\varrho$ small to be specified and use both contact trees at $v,n$ from the same root. Use NHI50-1 with slack $\eta\le\varrho^2$, taking any still smaller fixed slack if needed. Every integrated exception for the $v$ tree is integrable also in $n$. No conditional estimate given eventual attainment of $n$ is used.

All positions low at $S_v$ remain exponentially close to those values until $S_n$ off integrable errors. Indeed they lie at distances $\le e^{-c_0 n}$ from $L$, with fixed $c_0>0$, and escaping the disk of radius $e^{-c_0 n/3}$ before the physical marginal meets $L$ costs at most $C e^{-c_1 n}$ by the annular estimate. First apply to the root, then to each low child until the first departure of its parent list, and iterate finitely. The lists stay proper and active because these displacements cannot reach the fixed inner circle in physical coordinates. This uses precisely the launch histories of NHI50-1; earlier entry is immaterial and no new or post-lifetime lift is used.

For every high leaf of this initial tree put $p=-\sigma_v h\Im A$, with the winning sign at $v$. Its initial value is $v+O(\log n)$ by (1) there. The retained histories up to $S_n$ have the upper bound $p\le(1+\eta)n$ from NHI50-1 §2 after discarding integrable errors. To apply the estimate before knowing that a particular high leaf persists, follow the list of its **low parent**, which has just been shown to persist. The upper bound is for every output on that launch, without assuming the output was high at all earlier times or is still high at the final observation.

If this leaf reaches $p=n/2$ before $S_n$ with the upper bound maintained, it does so before $p=(1+2\eta)n$. By the ordinary vertical gambler estimate from $S_v$ the cost is at most
\[
          C(\varrho+\eta+\log n/n)\Pr\{S_v\text{ reached}\} .
\]
The estimate is for a crossing before any earlier loss in the true observed clocks, since one can always complete that one vertical motion. Sum over the at most $C_J$ leaves. After integration to $L$ and division by $A_L$ the upper bound on the lost mass is $C'_J(\varrho+\eta)$ by the threshold substitution of NHI50-2. Thus choose $\varrho$ small and then $\eta$ small so this costs less than half the fixed mass. Next impose $|A|\le K n$ on the whole history by §5 there. All constants in the strip bound are allowed to use the fixed parameters, and $K$ may be chosen afterwards.

On this remaining part every initially high leaf stays high with the initial sign and the earlier low portion stays low in the collar. By the full tree construction and the identical active lists the later word thus continues from the earlier one, with no replacement of a marked high phase. There is no loss from switching labels: the lists are identified along their actual paths, and the ordinary projections avoid branch values in the interior a.s. NHI50-1 at the two contact times gives the vertical difference $\varrho n+O(\log n)$ in the variable $p$, proving the required diameter. Use NHI50-3 §2 for separation. The sign in the $a,t$ convention is obtained by multiplying physical coordinates by $i$ after the consistent exchange of the slots of N287.

The union estimate is finite for each fixed depth. It does not claim uniform constants as word length tends to infinity and does not imply that every low parent encountered has a high child.
