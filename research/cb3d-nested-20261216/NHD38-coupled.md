# NHD38-07. Removing the safety stop and allowing coupled thresholds

Keep NHD38-05 in its one-axial-puncture alternative on the same selected blocks. For either external choice of thresholds $u_+,u_-\in[N,2N]$ follow the joint normalization from the compact positive start law. Stop at the first of the four **short** tests, now without a safety line. Let $x$ be the contacting component, $\sigma$ the sign, $y$ the other component. Then
\[
 \left\langle \mathbf E\,{\bf1}_{\{|y|>1\}}\,
                   |u_\sigma-p_\sigma(y)|\right\rangle=o(1) .
\]
This holds for the square average, the common uniform threshold, or any coupling with both marginal densities bounded by $C/N$ for a fixed constant. The brackets denote the specified averaging law, not a change in the Brownian motion.

First keep the safety stop of N245. For the charge of one sign at $X$, all upper bounds of NHD38-05 use only the average in the one level $q=u_\sigma$. Indeed it suffices to stop with the **other** threshold equal to $2N$. Every counted $X$ hit under an arbitrary smaller opposite threshold is an $X$ hit at the same time in this enlarged experiment. This works on one underlying joint path for fixed $q$, including any ties by allowing all the possible choices for upper bounds. In N245 §§1,4 use the overshoot and earlier-crest estimate only for the given signed $p_\sigma(Y)$ and its own level $q$, integrated in $q$. Neither the other sign's overshoot nor its averaging is used for this reduction. The shift levels in NHD38-05 are translations of $q$, and all other global path restrictions are at the upper two-sign level $2N$. Thus the positive deficit for this sign and orientation is $o(1)$ integrated in $dq/N$ even with the fixed other upper level. The positive excess is $o(1)$ by N245 §1 for that sign. Sum these nonnegative estimates for the finitely many possibilities under the coupling of levels.

For removing safety, use $p=1.01$ in the overshoot proof of NHP38-1 (5). It uses only the $21/20$ moment from NHA37-reverse, the strip tail and the vanishing probability of reaching a fixed fraction of $N$ in radial modulus before the common $2N$ short stop. Each of these estimates survives bounded marginal densities. A safety hit incurs overshoot at least $N$, so its averaged probability is $o(N^{-1.01})$. The genuine unsafeguarded motion has maximal radial moments of every fixed degree $a$ bounded by $C_a N^a$ by the upper-level tail estimate in NHP38-1 §4 from NLG37-3 (2). Thus the additional linear charge is at most
\[
                C N\,o(N^{-1.01(1-1/a)})=o(1)
\]
by taking $a>101$. The proof of the unsafeguarded estimate uses both marginal bounds. A single fixed opposite upper level was used only for the stopped conditional estimate. No unbounded angular multiplier is controlled by this argument.
