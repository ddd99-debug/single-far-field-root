# NGD52-5. Strict improvement at the two-extreme threshold

In NEE51-3 let $P>2$ and $0<p\le1$. If
\[
                       I(p,P,1/(P-1))=1 ,                          \tag{1}
\]
the conclusion of NEE51-3 still holds. In particular a global short log pressure price $P$ at the exact first-moment threshold suffices. In fact for each fixed candidate configuration the condition can be relaxed in an open neighborhood of (1), with a possibly very small configuration-dependent margin. This uses additional constraints of the physical two-entry system, including NGD52-4. It is not an improved scalar gambler bound without those constraints.

## 1. Two-extreme test in one octave

Use a normalized hitting family from NEE51-3 under the contrary divergence, with three ordered marks chosen as in NGD52-4. Fix the middle parent as the scalar driver $z=\Re((k/2)A)$ rather than the first parent of the tree. The necessary scalar chronology in NEE51-3 §2 is unchanged: the chosen middle high leaf has the same oriented attained heights and upper history bounds throughout the launched interval. N418 on the middle-to-last pair supplies the necessary prices and the absolute mesh retreat bound is taken at the last node. The starting high label may be below the root; all the candidate choices are among a fixed finite number of words over the initial retained tree. Fix a finite number of octaves now, with the precise number to be chosen later. All mesh, clock and history slacks can be chosen subsequently for this finite list. Choose the scale-independent positive mass and finite word depth before the number of octaves. For each octave $\{s\le R\le2s\}$ used, the two-sign tests of NGD52-4 at $s/2,(1+2\eta)s,3s/2$ are included. We will use only octaves strictly below the overall final threshold, and begin the true histories at a root proportional level smaller than one third of the smallest $s$.

Write $\beta=1/(P-1)$ and use $R,x,y,V$ from NEE51-2 with parameter $q=p$. At (1) the coefficient $f$ in that lemma has $f(\beta)=0$, $f'>0$ on a neighborhood of $[\beta,1]$. Here the letter $f$ in formulas for $V$ denotes that coefficient only. Allow $x\ge\beta-\xi$ with $\xi>0$ arbitrarily small by the finite meshes in NEE51-3 §2. Formula (3) of NEE51-2 extends to that interval as a martingale with
\[
          -C\xi R^q\le V\le C R^q,\qquad
          V= R^q f(x)\ \text{at an active absolute record}.
\]
At an exit downward through $x=\beta-2\xi$, $y=R$ since only increasing $R$ can cause that exit; hence $V\le0$. Use that lower barrier with stopping there, and retain only the paths not reaching it. We may complete the ordinary scalar by independent Brownian motion after any actual stopping or failure, stopping the completed test at that barrier or $R=2s$. More explicitly one can use the ordinary time change of the scalar local martingale up to the actual end and append an independent motion if needed. All required geometric trajectory events are tested in the original filtration, before such completion. The scalar optional identities hold for the completed process, including conditionally at starts before completion, with bounded stopping values.

Starting at the first absolute hit of $s$, $R=s$, $y=s$, write $V_{\rm in}^+=s^q\max(0,f(x))$. If $x>\beta$, define
\[
                 a_x=\min(\eta/2,(x/\beta-1)/2).
\]
Before the current sign reaches $(1+a_x)s$, require $z$ to reach the **opposite** level of modulus $s$. In the completed scalar the probability is exactly $a_x/(2+a_x)$ from the starting value in the original orientation. In particular it is between positive constants times $V_{\rm in}^+/s^q$. During this approach neither budget decreases, and $R\le(1+a_x)s$; hence the cut at $\beta-2\xi$ cannot intervene. Upon this first arrival at the opposite level both budgets are at least
\[
                    s\,\frac{P-1-\eta}{P-1}
\]
because both signs have reached $s$ with $R\le(1+\eta)s$. From there force $M$ further alternations to the opposite fixed levels, each before leaving $|z|<(1+\eta)s$. A full scalar Brownian motion has conditional probability
\[
                          g^M,\qquad g=\eta/(2+\eta)
\]
for this pattern. It is important that this is the same fixed interval each time; a switch is not required to set a higher record. Throughout the pattern the ratio $x$ is bounded below by
\[
                 x_*=\frac{P-1-\eta}{(P-1)(1+\eta)}>\beta
\]
taking $\eta$ small also in terms of the fixed $\beta<1$. Thus at the end of the pattern $V\ge c_* s^q$ with a fixed $c_*>0$, regardless of current orientation or of whether the two original extrema have increased slightly.

Let $V_{\rm out}^+$ be the positive part at $2s$ in the completed experiment, set to zero at the lower cut. By optional sampling,
\[
 \mathbf E[V_{\rm out}^+\mid{\rm start}]\le V_{\rm in}^++C\xi s^q,
\]
where one uses the negative-part bound at **both** kinds of stops. On the scalar pattern just described its conditional expectation at the end of the pattern is at least $c_*s^q$, by the martingale equality and taking positive part. Therefore the part of this expectation carried by the entire pattern, including the first approach, is at least
\[
              c_*s^q\,\frac{a_x}{2+a_x}\, g^M .
\]
Among paths of that same pattern the ones still satisfying all the required actual tests through this octave contribute at most
\[
        C s^q\,\frac{a_x}{2+a_x}
                  \left[2^M(C'/M)^{\lfloor M/2\rfloor}+o(1)\right].
\]
Indeed after the first opposite reach, if that reach is a genuine one, apply NGD52-4 in the original filtration at this reached level, testing all successive caps and the required retained motion. The cost of this first genuine reach under the ceiling is at most the ordinary gambler probability. If the full motion had stopped earlier, its independent scalar continuation is counted only on the side of the completed experiment. The bound uses no comparison under conditioning on future observations.

Choose $M$ fixed so the last coefficient (without its $o(1)$) is less than half $c_*g^M$ after the constant factors. It is possible because the combinatorial cost in NGD52-4 is superexponentially small in $M$. The leading constants in that argument were fixed by the initial pressure floor, the signs and the finite-depth geometry, before the finite modulus and motion tolerances for the scales were selected. Subtraction proves the **conditional** inequality
\[
 \mathbf E\big[1_{\rm retained\ through\ octave}V_{\rm out}^+
                 \mid{\rm start}\big]
         \le (1-\theta)V_{\rm in}^+ + (C\xi+o(1))s^q               \tag{2}
\]
for some $\theta>0$ independent of $s$ and the number of tested octaves. For $x\le\beta$ the unrestricted upper bound gives (2) with $V_{\rm in}^+=0$. The retained test in (2) may consist just of the actually checked barrier and the necessary capped pattern tests up to the next record, so it is adapted for iteration. At the first arrival of the pattern all required signed and unsigned comparisons for the prior and future low lists can instead be imposed by checking the actual derivative peak, lock and height conditions through the fixed-level strokes. On paths eventually retained these tests are satisfied. No future event is used to stop the original scalar before an earlier peak.

## 2. From finite iteration to the moment

Choose a small initial proportional root level $r n$, and seed the budgets at $2rn$ as in NEE51-3. Use $s_0=4rn$, $s_i=2^i s_0$ for $0\le i\le J$. Take $r=2^{-J-5}$, so $s_J=n/8$. On the necessary trajectories the same middle leaf reaches all these levels. Before the beginning of each tested layer it has passed the corresponding root half-level, by the earlier absolute ceilings. Conditional on the reached root start, the initial value at $s_0$ is bounded by $C s_0^q$. The base test only charges currently present labels; a fixed finite number of candidates may be summed. We require through the successive scalar stops the barrier and the checks in (2) whenever its pattern is present. An entire fixed pattern is completed or abandoned before $2s$. The start of the scalar test can be the true slot over the initial low word before any later choices. Ordering all candidate paths produces the same upper bound with a fixed factor.

The last stage asks just for scalar survival from $s_J$ to $2s_J$ without crossing the barrier. This costs at most
\[
                   C\big(V_{\rm in}^+/s_J^q+\xi\big).               \tag{3}
\]
Indeed at the start $y=s_J$. Unless the oriented coordinate hits zero, the smaller signed budget cannot increase, so remaining above the barrier while the modulus increases requires first reaching zero before the active side exceeds $s_J x/(\beta-2\xi)$. If this upper threshold is below $2s_J$, the ordinary gambler probability is at most $1-(\beta-2\xi)/x$ for $x\ge\beta-2\xi$. This is bounded by the right side of (3). Otherwise $x-\beta$ is bounded below for small $\xi$, and the trivial bound suffices. These statements at a first record use the ratio with the **active** budget equal to $R$, true for either sign.

Iterate (2) then (3) by the tower property. One obtains the following upper bound on the original normalized retained mass (fixed multiples absorbed):
\[
 C r^{-p}\Big[(1-\theta)^J(s_0/s_J)^q
                       + C_J\xi + o(1)\Big].                        \tag{4}
\]
Here the initial reached probability contributes the same factor $r^{-p}$ as in NEE51-3. The sum of all additive errors in the conditional iteration divided by $s_J^q$ costs at most $C_J\xi+o(1)$ for fixed $J$. The $o(1)$ terms tend to zero as the original thresholds grow, with the number of octaves and the preparatory constants fixed. Other normalized exceptional losses have already been removed on the side of the retained positive lower bound.

For precision about order of choices, use NEE51-3 §1 with the three marked positions to choose a positive normalized lower bound and word length, leaving a fixed reserve for subsequent losses. The pressure floor and motion constants in NGD52-4 may use the original polynomial exponent, independently of any sharp estimate desired here. Fix $M$ and $\theta$ as in §1. Since $p=q$, the first term of (4) is a constant times $(1-\theta)^J$. Choose $J$ large enough, then $\xi$ small, to bring (4) below half the available lower bound. The scalar grid in NEE51-3 §2 is now chosen fine enough to ensure $x\ge\beta-\xi$ throughout on retained paths; it need not test the actual alternation times, only the chronology of the two budgets. Use all the additional finitely many proportional layers and choose the final caps, slacks and separation tolerances to preserve the lower bound, including those of NGD52-4. The lower estimate and (4) are incompatible. This proves the moment assertion.

The strict improvement at a fixed candidate can be seen without differentiating the integral threshold. For this finite test, use the same $P,p$ satisfying (1) in the scalar martingale. In the actual lower bounds for disk depth in NEE51-3 §2 it suffices to use the exponent $P+\tau$ in the true pressure estimate. The induced additive change in the inequalities for $x$ is at most $C_{r,P}\tau$ for the fixed scales: in (4),(5) there the heights are divided by $n$ and the desired lower bounds change by $O_P(\tau)$, while the seed is $2rn$. Thus one may choose $\tau>0$ small enough after $J,\xi$, allowing half the ratio slack for the mesh and half for this change. At a fixed exponent $p$ this supplies a positive, not explicitly uniform, neighborhood on the pressure side of (1). Equivalently, in a supposed divergence there must be observations with pressure **strictly above** the exact critical threshold by some positive margin even when the scalar inequality only excludes the strict subcritical side.

## 3. Limits

This does not prove that the unspecified genuine polynomial bound is below the improved threshold. The gain $(1-\theta)$ may be small. It avoids a product of conditional probabilities of two events started from the same history: the scalar comparison uses the lower value carried by a pattern of an independently completed *single* martingale, and the upper bound for its actual continuations. On the actual path every derivative charge is incurred after a fresh fixed-level transition. The mixed-belt counterexamples need not satisfy the unit-plane locks or the two-price estimates behind this argument.
