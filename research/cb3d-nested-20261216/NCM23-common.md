# NCM23-1. Different angular intersections cannot share a controlled high window

Use the isolated-pair toroidal alternative of NTG-7, NMQ and NPH. The planes of the physical pair are $\exp(h(a+c))$, $h=\pm k/2$, in $a=\rho+iz,c=-\rho+iz$. Fix one of the two missing points $e$ in the $c$ variable, and work at large $|a|$. The following comparison is local to the scaled disk. It is useful even for windows shorter than a single turn of the logarithm. It compares **different** angular intersections and does not require a second translate of the same cusp component.

## Hypotheses

Take two fixed components $V_i$ of NPH-1 for this same focus, with unsigned intersections $m_i>0$. Use the logarithms $\eta_i=-\log(c-e)$ on their large-$a$ pieces as in NPH-5. On a sequence of windows let
\[
 \eta_i(u)=\eta_{i0}+u/\beta,\quad
 c(u)=e+\exp(-\eta_i(u)),\quad
 \eta_{20}-\eta_{10}\in 2\pi i\mathbb Z,\quad
 \Re\eta_{10},\beta,s\longrightarrow+\infty .
\]
The difference of the initial logarithms can vary with the window. For a fiber of group $i$ take all points of $V_i$ with the indicated value of its logarithm and $|a|\ge R_1$, where the fixed geometric cutoff is large as in N158. We require the following on every fixed $u$ disk.

1. Both lifted families have the deterministic bound $|a|\le (1+o(1))s\exp(\Re u)$. There is a root at $u=0$ with $|a|/s\to1$ in one family. The cost of the short coefficient satisfies $\log(2+|\eta_{i0}|)=o(s)$ for both families.
2. Fix a common weighted complementary period $P_h(q,u)$ at $c(u)$ in a bounded-sector cusp frame at $u=0$, then continue it in the disk. The regular short column is $D_h(q,u)$, with the same weight $\sqrt{q-c}$ up to a fixed normalization. For some fixed $R<R_1-4$ in the outer $q$ annulus, for both signs and every fixed outer multiple $C$,
\[
 \limsup\frac1s\log^+\left(\int_{R<|q|<Cs}
                   |\partial_q P_h(q,0)|^4\,dA(q)\right)^{1/4}\le C_0
                                                                    \tag{1}
\]
with one finite $C_0$ independent of $C$.

The second condition concerns **one** physical profile. A sufficient condition is the bound $\log M_\pm(e^{-\Re\eta_{10}})=O(s)$ of NPH-4, by its rectangle propagation on the path from a bounded-sector anchor and Cauchy estimates. The fixed chart choices can absorb the fixed normalization of the weight. For example, the first condition holds at a normal maximum of the combined envelope of finitely many fixed components with the same focus and penalty $B=1+\log\eta$ of N156, for the maximizing window and any other lifted center at the same $c$ with $|B(\eta_{20})|\le (1+o(1))|B(\eta_{10})|$. Here $s$ is the actual modulus of the maximizing height. In this example $|B(\eta_{10})|/s\to0$ and also $\log(2+|\eta_{20}|)=o(s)$. This example by itself supplies neither (1) nor a root in the second family.

**Claim.** If each family has at least one root of size $\ge s^\alpha$ somewhere on a common fixed disk, for some fixed $\alpha>0$ along the sequence, then $m_1=m_2$. In particular different fixed intersections cannot both carry such roots. The conclusion also holds for variable positive intersections and individual short coefficients under the same common bounds and the estimates on the regular errors below, in the weaker form $\log(m_1/m_2)=o(1)$ when $\log m_i=o(s)$. The fixed-component statement is the one used here.

## Common column and the concentration of heights

In the chosen frame a high root in family $i$ has the two exact equations
\[
 \sqrt{a-c}\{\exp(h(a+c))+S_h(a,c)\}
          +\epsilon_i m_i P_h(a,u)+n_i D_h(a,u)=0,\quad h=\pm k/2.    \tag{2}
\]
Here $S_h$ is the entire physical sine layer with its actual sign, and $\epsilon_i=\pm1$ includes the scale determination. Coefficients refer to the chosen local $q$-disk and the same comparison frame in both entries. In particular $n_i$ is locally constant and $|n_i|\le C_i(1+|\eta_{i0}|)$ even when a path has many earlier turns, by NPH-1,5 and N158 §1. The complementary **period** in (2) satisfies the homogeneous equation
\[
               (P_h)_{qu}= c'(u)\left(h^2+\frac1{4(q-c)^2}\right)P_h.
                                                                    \tag{3}
\]
There is no subtraction of a nonconstant logarithmic multiple. On the whole annulus $P_h,D_h$ are single valued in $q$ because the overall sign at large $q$ is canceled by the weight. The regular corrections $n_iD_h$, $\sqrt{q-c}S_h$ and their local derivatives are $\exp(o(s))$ on each fixed enlarged annulus by NPH-4,6 and the short bound of N158. The constants in this small cost may depend on that enlargement. On a lifted path the absolute-value bounds are independent of the local weight signs.

The concentration argument of N169 applies jointly to the two lifted families and gives, for a subsequential unit phase $\gamma$,
\[
              a/s=\gamma e^u+o(1)
                  \quad\hbox{uniformly for } |a|\ge s^{\alpha'}
                                                                       \tag{4}
\]
on each fixed disk, for each fixed $0<\alpha'<1$. Here are the points needed for this use of its proof. Above the cutoff, the projected motion lifts until the cutoff or disk exit. At a fixed scale $c$ is in a compact ordinary annulus, $|a|$ is bounded, and local normalization and the logarithm restriction give compact continuation by NMQ-3, N152 and NPH-1,5. Projection-critical values are countable. The near-maximal martingale in N169 §1 is unchanged, since the logarithm of the scaled height modulus still has the same upper bound, with a cutoff value of the normalized height tending to zero. For the running estimate in N169 §2 take $P_h$ for the entire homogeneous moving profile, using (3), the one-turn annulus and $|q|>R$ separated from the small $c$ disk. The fourth-norm primitive estimate is the same as in N156 §4 with the lower height cut $R_1$. At the moving root its logarithmic forcing is at most $\max(0,h\Re a)+o(s)$ by (2), and at a root with $h\Re a\ge c_* s>0$ the same equation gives the lower bound $h\Re a-o(s)$. The relevant $c$ clock has expectation $O_D(e^{-2\Re\eta_{10}})$ and the height clock $O_D(s^2)$ by boundedness. With weight parameter $\mu=\sqrt{\max(2e^{-\Re\eta_{10}},s^{-1/2})/s}$ the logarithmic errors of N169 §2 have expected bracket and drift bounds $O_D(\mu^2s^2+\mu^{-2}e^{-2\Re\eta_{10}})=o(s)$. The short and sine corrections enter only at the root in this estimate. There is no new term in (3).

Consequently the running estimate and the subharmonic whole-disk estimate of N169 §§2,4 hold with $\Re(ha)$ as the directional functional, including
\[
 \limsup\sup_{|u|\le D}\frac1s\log^+\|\partial_qP_h(\cdot,u)\|_4
                         \le \max(C_0, |h|e^D) .                        \tag{5}
\]
For the concentration argument the directional trials of N169 §3 now aim at $\gamma e^{i\Im u}$ within $O(\epsilon)$ of $\operatorname{sgn}h$. On the last near-record strip every earlier height meeting the directional lower bound must be within $O(\epsilon)$ of the normalized phase. A lift starting at $s^{\alpha'}$ survives to the disk exit with probability at least $\alpha'-o(1)$ by optional stopping of $\log(|a|/R_1)$. The probability of reaching a small disk about $1$ in the normalized coordinate from a fixed positive distance is $O(1/|\log\epsilon|)$ by the same logarithmic stopping test as in N169. The whole-disk version uses first-line harmonic measure of the near-maximal lift from the center as in N169 §5, so it does not require a maximizer at each new starting point. This proves (4). Perturbing critical initial fibers is justified inside the same logarithm chart.

Choose $\alpha'$ smaller than $\alpha$ and $1/2$. For each group the portion $|a|>s^{1/2}$ is a finite proper divisor over the interior of each fixed disk at large scales, by the compact continuation just checked and (4). It has positive degree in each group by the assumed occurrences and openness. The degrees $d_i$ need not be bounded independently of scale. Denote all the heights by $a_{ij}$ with multiplicities and use $A$ for the mean over both lists. Then $A/s\to\gamma e^u$ locally uniformly with derivatives. In particular there is no requirement of following one selected root from the growing sector of one entry to the growing sector of the other.

## The two opposite comparisons

For each $h$ choose a fixed growing rectangle of N171 §1 with $h\gamma e^{i\theta}=|h|$. Write $p(u)=\Re(hA)$ and $\delta_s=\sup|c'|=o(1)$ there. Take its initial real part $x_0$ large, then its half-angle small, so $p$ increases with $\partial_x p\ge c_*s$ and the bound (5) at $x_0$ is strictly below $p(x_0+1+i y)/s$ by a fixed margin. In the following estimates $q$ runs over a common annulus $c_1s<|q|<C_1s$ enclosing all the root values in the rectangle with room to spare. For fixed $m_i$, a root with $\Re(h a_{ij})\le p$ gives
\[
          \sup |P_h|\le C\sqrt{s}\exp p +Cs\sup|\partial_qP_h|.
\]
Integrate (3) along the real direction and apply Gronwall exactly as in N171 §1. On the final unit subrectangle this gives
\[
       \sup|\partial_qP_h|
            \le C(\delta_s+e^{-c's})s^{-1}\sqrt{s}\exp p,\qquad
                        |P_h|\asymp\sqrt s\exp p.                      \tag{6}
\]
For the lower bound use a root with $\Re(h a_{ij})\ge p$ and oscillation on the annulus. Equations (2),(6) imply that the heights are simple graphs in their respective local marks. Indeed at each root the derivative of the weighted plane dominates the derivatives of all other terms. Restrict to a fixed small disk in the last rectangle whose heights all lie in one ordinary $q$-disk of radius comparable with $s$, and choose common logarithms of the weight there. The discrete sign and short coefficients of each local branch are fixed there. Continuation inside the disk permits the usual nonramified labeling, with separate copies retained if projected branches cross. The height derivative identities below also follow branchwise and do not use the absence of such crossings.

Put $L=(P_h)_q/P_h$. For one root from each group write $\Delta=a_{1j}-a_{2l}$. The ratio of (2) at the two roots gives
\[
 h\Delta+\tfrac12\log\frac{a_{1j}-c}{a_{2l}-c}
       -\int_{a_{2l}}^{a_{1j}}L(q,u)\,dq
       =\log(m_1/m_2)+i\pi n_{jl}+O(e^{-c's}) .                       \tag{7}
\]
The sign convention follows by solving (2) for the weighted plane as $-\epsilon_i m_i P_h$ up to exponentially small relative error. The integer $n_{jl}$ is constant on the disk and may depend on the sign experiment. The errors are holomorphic with exponentially small derivatives on smaller disks. The same formula within a group has zero real logarithmic constant. Since $L=O(1/s)$, all differences deviate from their constant leading values by $O(|\Delta|/s)+O(e^{-c's})=o(1)$. Cauchy estimates on a smaller disk give $a_{ij}'=A'+O(1)$ uniformly.

Now use $D_P=(P_h)_u/P_h$. Differentiating (2) at a root, using (6), gives $D_P=hA'+O(1)$ there. Since $(D_P)_q=L_u=O(1/s)$ by Cauchy, this holds throughout a smaller common $q$ disk by integration. Equation (3) gives on that disk
\[
                              L=\frac{h c'}{A'}+O(s^{-2}).             \tag{8}
\]
This is the motion correction of N171 §2. A mere bound $L=O(1/s)$ would not by itself give the needed precision for transfer between the two rectangles.

Use the holomorphic calibration
\[
 T_h(a,u)=\left(1-\frac{c'}{A'}\right)a
                  +\frac{1}{2h}\log\frac{a-c}{A-c},
 \qquad
 J_h(u)=\frac1{d_1}\sum_j T_h(a_{1j},u)
                 -\frac1{d_2}\sum_l T_h(a_{2l},u).
\]
The same lists occur for both signs. All logarithms use the disk near $1$ supplied by (4), so these symmetric means are defined on arbitrarily large fixed disks at large scales and are $O_D(s)$ there. In the small disk just used, average (7),(8) over all cross pairs to obtain
\[
                   J_h=\kappa_h+O(s^{-1}),\qquad
                   \Re\kappa_h=h^{-1}\log(m_1/m_2).                  \tag{9}
\]
Here $\kappa_h$ is constant in $u$ and $O(s)$, since every height difference is $O(s)$. No bound on the number or sum of the shear integers is required. Three circles about the center of this small disk, with an arbitrarily large fixed outer radius, transports (9) as $J_h=\kappa_h+o(1)$ to every prescribed fixed compact set. In fact choose the interpolation weight of the outer bound $O_D(s)$ below $1/4$. The inner bound is $O(s^{-1})$.

On the common compact set $J_{k/2}-J_{-k/2}=o(1)$ by (4): the linear terms agree identically and all logarithmic ratios tend to zero uniformly. But (9) gives its real part as $(4/k)\log(m_1/m_2)+o(1)$. Thus $m_1=m_2$, as claimed for fixed components.

## Variant with varying marks

If the intersections vary with the window, assume the same compact continuation and envelope hypotheses, $\log m_i=o(s)$ and $\log(2+|n_i|)=o(s)$ on all the marked branches in the comparison windows. In (6) one must adjust the mean used for the growing estimate. Use
\[
           \widetilde p=\Re(hA)-
                 (d_1\log m_1+d_2\log m_2)/(d_1+d_2).
\]
It differs from $p$ by $o(s)$ and has the same derivative. Select the lower and upper test roots by the extrema of $\Re(h a_{ij})-\log m_i$, including the term at every use of (2) to estimate $P_h$. The weighted sine and short corrections divided by $m_i$ still cost $\exp(o(s))$. This gives (6) with $\widetilde p$, in particular the same relative bound for $L$. The derivative estimates at each root compare $m_i|\partial_qP_h|$ with $m_i|P_h|$. All subsequent errors, including (9), remain uniform. This proves $\log(m_1/m_2)=o(1)$ in this variant. No uniform estimate on marks from an uncontrolled history has been assumed in the fixed-component proof.

## Scope

The fixed cusp components and the nonzero intersections come from the true prescribed physical pair, by N149, NMQ, N152 and NPH. The two opposite real exponents and the subexponential compact sine term of (2) are necessary in this comparison. An extra incident field with its own directional growth cannot be silently inserted there. This is not a contradiction to the mixed-wall cases.

The proof gives no reason that the second component has a high root at the same $c$ window. It requires the common initial norm bound (1) and the indicated control of the lifted logarithms. It does not rule out multiple close projections of the same intersection and different shears by the real logarithmic comparison. In particular no full exclusion of the isolated toroidal pair follows here.
