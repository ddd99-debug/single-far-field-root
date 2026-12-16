# N442. First moment in the finite expanding case, with no prescribed pressure exponent

Assume the actual interior omitted continuum, single-sheet finite expanding alternative of NLG49-4 and NHI50-1. Use the physical pure wave and both actual determinations as in N287. Let $X$ be an ordinary disk marginal, with pole at 0, stopped at its own circle. Write $t(X)=-\log |X|$, $B(X)=\log(1/(1-|X|^2))$ and $f(X)$ for the short log maximum evaluated at the corresponding physical position, including the compact cutoff. Then
\[
                \mathbb E_0\sup f(X)<\infty,\qquad
                \int_M |b(\xi)|^{-1}\,d\ell(\xi)<\infty.            \tag{1}
\]
The exponent $P$ of NLS45-09 need only be finite. The argument uses the finite-length physical opposite-sign obstruction N416 at **two distinct scales**, and uniform transmission down a much longer actual word at just the later scale. It needs no uniform separation of the phases on that long word. This result is within a continuation alternative and does not decide N.

## 1. Earlier observations and a choice with a bounded last list

Use the active collar $0<t<b_0$, degree $d\ge2$, expansion $t(Y)\ge\lambda t(X)$ with $\lambda>1$. Shrink $b_0$ as in NEE51-6, so every input in the collar has physical modulus $<1$. Set $p_v(Z)$ equal to the probability of a full marginal hit of $f\ge v$ before circle death. For each compact $K$ of the disk,
\[
                      \sup_K p_v \longrightarrow 0.                \tag{2}
\]
Indeed the ordinary trajectory supremum is almost surely finite by N293 §1 (alternatively the **fractional** moment of NEE51-3, with any sufficiently large finite $P$). The estimate is uniform by harmonicity and Harnack on fixed compacta for large $v$. No integrability of the supremum to power one is used.

At a stopping time $S$, take an already observed vertex $V$ whose continuation matters up to a later observation $T$, and assume $t(V)<u<b_0/2$. Choose the following finite word at $S$, using a Borel ordering for ties. At the current input, if some active output has $t<u$, choose one of these as next input. Otherwise stop, keeping the list of **all** $d$ outputs at that last input. Write $V_0=V,\ldots,V_l$ for the chosen inputs. Expansion gives
\[
 t(V_i)\le u\lambda^{i-l},\qquad
 l\log\lambda\le\log(u/t(V))\le B(V)+\log(2u).
                                                                    \tag{3}
\]
Indeed $1-|V|^2\le2t(V)$. All $d$ last outputs are in the fixed compact disk $K_u=\{|Z|\le e^{-u}\}$, which includes the pole. This choice uses no later values.

Continue these actual incidences, up to any earlier termination of the original motion or the launch of $V$. On histories where that launch persists, losing a chosen input through the inner cut before $T$ costs conditional probability at most
\[
                  \sum_{i=0}^l t(V_i)/b_0
                         \le u/[b_0(1-\lambda^{-1})].               \tag{4}
\]
For each first such loss, the corresponding marginal must reach $t=b_0$ before death; use its nonnegative harmonic height up to that time. Earlier killing cannot increase this cost. A child cannot reach the outer circle while its input persists in the open collar, by expansion. Properness keeps each active list available while its input stays there, with the usual permutations. A finite chain may be followed along the ordinary path avoiding the polar branch values of all finite diagrams. No continued analytic chart across the actual death is needed. These estimates also apply when $V$ is a finite-level descendant with its own clock.

On the surviving paths the conditional cost that **any** last output attains $f\ge v$ by $T$ is bounded above by
\[
                             d\sup_{K_u} p_v.                       \tag{5}
\]
In fact use ordinary marginal completion after $S$ separately on each of those $d$ motions until any earlier loss. These conditional upper bounds hold in the whole observed filtration by the conformal local martingale property and the Brownian clock. One may localize in the current open charts and complete after earlier stopping. They apply to intersections with the subsequent requirements, without conditioning on those requirements. In particular, even if almost all of a long earlier list of high outputs were to return to bounded modulus, this would not exempt the selected last list from (5).

## 2. Two true pressure stops on the same shallow word

Suppose the first expectation in (1) is infinite. Use the pole motion and first absolute contacts $S_s$ at level $s$. Normalize integrated probabilities on $1\le n\le L$ by $A_L=\int_1^L p_n(0)\,dn\to\infty$. For every fixed $0<a<1$,
\[
             \int_1^L p_{an}(0)\,dn\le a^{-1}(A_L+O(1)).             \tag{6}
\]
Use NHI50-2 and NHI50-5 §1 to select a fixed tree depth $J_0$ admitting an ancestor pair of high parents with the nonlattice separation of N416 on a fixed positive normalized mass of final $S_n$ hits along a subsequence. Count enough levels to include the two high children. Fix this depth before the two scales. For any fixed $0<r<1/8$, on a positive part of these events, set
\[
                  S=S_{(1-\rho_r)rn},\qquad T=S_{(1-\rho)n}
\]
with $\rho_r,\rho$ positive fixed numbers $<1/10$ sufficiently small. The **last low parent** $V$ of the selected pair is on one and the same continued word at $S,T$, with
\[
                     B(V(S))\le 2rn,\qquad B(V(T))\le 2n.          \tag{7}
\]
Here are the precise inputs to (7).

* Use the absolute two-sign chronology of NEE51-3 §§1–2 with the two scales $rn,n$, or the argument there restricted to those scales. It uses the NHI50-1 history ceilings at every fixed contact and the linear physical modulus cutoff $Kn$ of NHI50-2 §5 up to $S_n$. The same finite list is retained at $S,S_{rn},T,S_n$. Low inputs stay in their launches by the exponentially small displacement or height bound at the earlier hit and marginal escape. A high incidence at an earlier stop has modulus $\ge c_r n$, and reaching modulus one before $2Kn$ costs $O_{r,K}(1/\log n)$ after that stop, negligible by (6). This uses only finitely many ordered slots. Thus the pair can be selected at the final hit and its actual earlier incarnations used. Their physical nonlattice bound persists by exponential low displacement and separation to every fixed exponential tolerance on the original word.
* At both scales require the corresponding high excursions on the final bands of NHI50-4,5. At each fixed scale the mass lost in the vertical gambler estimate can be made arbitrarily small by taking its width and history slack small, after fixing $r,J_0,K$. The needed lower excursion size is then a fixed positive multiple of that scale. For the scaled application all $o(1)$-times-earlier-reach errors have vanishing normalized cost by (6), and integrated errors stay negligible after rescaling. The estimate N416 (1) applies to each pair on each such band, as in the use of N418 in NEE51-3. In units of its own scale the last depth is at most $1+o(1)$ since the intermediate prices are at most $1+o(1)$ and expansion orders the depths. An adjacent pair, already excluded by that estimate, is unnecessary. This proves (7) with slack. In particular no analogous upper bound on the original root is assumed. The last parent's two observations lie in one tracked interval. At the earlier one $t(V(S))$ is exponentially small by the true short value and NLS45-09.

Call the resulting positive lower bound for the normalized mass $a_*>0$. The finite set of candidate words to $V$ at $S$ has size bounded by a constant $C_0$ depending on $J_0,d$ only. Their actual labels can be tested at $S$ before any future selection. Neither a boundary limit of the word nor a measurable choice using future increments is needed.

## 3. The late pressure reaches every retained list

Use NEE51-6 at the root contact $T$, in units $N=(1-\rho)n$. Its proof gives a fixed $\delta>0$ such that all the actual low descendants of $V(T)$ for at least $\lfloor\delta n\rfloor$ further steps have short values $\ge n/2$ and each earlier low vertex has at least $d-1$ such low children. This is off exponentially small cost on the events of §2. The constant $\delta$ can be chosen **before** $r,\rho_r,\rho$. We specify the localization because $B$ of the original root need not be $\le D N$.

Use NEE51-6 §§1–2 on the entire tree to depth $J_0+\lfloor\delta n\rfloor+1$, starting at the pole. Their first upper stop and absolute low transfer have no upper depth constraint. At the upper stop, a short value $(1+\eta)N$ would transmit with fixed exponentially small relative error up its tracked bounded ancestors to the original root, which has not yet reached $N$. The exceptional sum uses at most $C_2^{J_0+\lfloor\delta n\rfloor+2}$ expected intervals and per-launch error $O(e^{-cN})$. At $T$ the retained word to $V$ stays in the active collar, so the same bounded transfer gives $f(V)=N+O(e^{-c'N})$. We need §3 of NEE51-6 only **from this vertex downward**. By (7), $B\le 3N$ there and at every low descendant. The second-output bound and exclusion of outputs of physical modulus between one and $C\sqrt N$ therefore apply with $D=3$. Consequently at least $d-1$ children are low, and every physically bounded child of modulus at most one gets the same short amplitude up to the absolute error $O(e^{(1-\kappa)N})$ per edge. The total loss on $O(n)$ edges is negligible. All such low inputs are inside the half-collar and hence tracked. Choose $\delta$ small enough for the exponential union in §§2–3 of that proof for $N\ge0.9n$. This works for all the finitely many possible earlier words. No estimate of a high phase, high modulus or signed excursion on a linearly growing number of levels is required.

## 4. Incompatibility

Choose $r>0$ so small that $2r/\log\lambda<\delta/2$, then take the stops and mass in §2. Fix $u>0$ arbitrarily small after those choices. At $S$ test all candidate vertices $V$ with $t(V)<u$ and $B(V)\le2rn$, using the word of §1 separately for each. By (3) its last outputs have generation at most $\lfloor\delta n\rfloor$ below $V$ for large $n$. On the retained events pick the actual candidate from §2. Unless (4) occurs, every chosen input through $V_l$ is still in the collar at $T$. It is then physically of modulus $<1$ and is counted among the low descendants in §3, inductively along this very word. Hence **some** member of its entire last list has short value $\ge n/2$ by $T$, since $d-1\ge1$. This is the event in (5). It is important to stop only when *all* next outputs are in $K_u$ at $S$; any one specified output could instead be the high leaf at $T$.

Taking expectations at $S$ for the at most $C_0$ candidates bounds the retained mass before normalization, up to negligible integrated cost, by the integral of
\[
 C_0 p_{(1-\rho_r)rn}(0)
        \left(\frac{u}{b_0(1-\lambda^{-1})}+d\sup_{K_u}p_{n/2}\right).
\]
By (2),(6), after dividing by $A_L$ and passing to the subsequence the second term vanishes for each fixed $u$. Thus $a_*\le 2C_0 u/(r b_0(1-\lambda^{-1}))$, impossible as $u\downarrow0$. This proves the first assertion of (1); NLG49-4 supplies the second and the uniformly integrable outer log majorant.

The argument depends on the pure two-entry line comparisons for N416 and NEE51-6, including the compact-source estimate and the opposite sine uniqueness test N402. The actual R998 belt fails those growth inputs (NRY47-6 §2). Neither general mixed illumination nor the alternatives without a finite expanding list are covered. Finite ordinary survivor moment permits nonconstant interior terminal data; there is no deduction of unique walls just from (1).
