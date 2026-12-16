# N195. A normal window for the second height with an imbalance penalty

Assume the single-puncture alternative of N119–N191. Keep a fixed choice of NCT23-01 with $L>e^{15}+R$, $K>kL$ and $\alpha=3/4$. Take the normalized incidence of pairs of distinct marked joint heights above one $b$. Delete diagonal components but retain collision limits with their local multiplicities. On compact nonzero coordinate ranges this is the usual local fiber product of finite normalized curve maps. In particular the nonconstant common projection has the Brownian lifting properties of N191. Every estimate below concerns the genuine pair of physical signs.

Assume there exist pairs on this incidence with $s=\min(|a_1|,|a_2|)\to\infty$, $\max|a_j|\le C s$ and $\lambda(b)\le C s$ for some fixed $C$. We will choose a **different sequence** of pairs. We first give the selection up to the available-height bound. This hypothesis is **not** inferred from two real walls.

## A family of scores

For $0<p<1$, set $m=\min |a_j|$, $M=\max |a_j|$, $x=\log m$, $y=\log M$, $\kappa=1+1/40$, and for $x>\log(R+3)$ put
\[
 F=F_p(x,y)=-p^{-1}\log(e^{-p x}+e^{-p y})
                     -1600\, (y-\kappa x)_+^2/x.                     \tag{1}
\]
Use the symmetric extension by sorting. Its maximum is sought only on *available* pairs, meaning $\lambda(b)\le m,\ 0<|b|\le1/4$. If $F\ge t>0$, then $x\ge t$ and $y< (1+1/20)x$. In this range the derivatives, in sorted variables, satisfy $F_x\ge1/2$, $|F_x|+|F_y|\le C_*$ with an absolute constant. The penalty derivative in $x$ has the favorable sign. In a bounded log displacement from such a point the Taylor error is bounded by
\[
           C(p+1/x)(|\delta x|^2+|\delta y|^2),                      \tag{2}
\]
also using the unsorted variables with the corresponding initial gradient, since the transition and the sorting are $C^1$ with these local Lipschitz derivative bounds.

For each fixed $p$ the available score is unbounded. Indeed from the assumed initial pair follow N191 up to the first hit of $\max |a_j|=10(C+1)s$, increasing $C$ to be at least 1. With probability tending to one the displacement of the difference is $o(s)$, so the smaller height then exceeds $5(C+1)s$. Throughout the motion the probability of falling to $R+3$ is $o(1)$ by the annular test. Clip $\log\lambda$ below at $\log((C+1)s)$ and use NCT23-01 up to this stop. Wherever the function is not constant, the existence of a height below $10(C+1)s$ and above $R$ gives its uniform local Lipschitz bound, since $10<L$. The projected disk is shrinking in probability by R2243 and the annular test with a slowly growing lower cutoff. Thus with probability tending to one the final price is below $2(C+1)s$. The terminal ratio is bounded and $F\to\infty$.

For a fixed mesh $0<d<1/8$ use $t_i=i d$ and
\[
 v_i=\min\{\log |1/b|:\ \text{available pair},\ F\ge t_i\},\qquad
                   P_i=v_{i+1}-v_i .
\]
At large indices these minima are attained by local properness and the height bounds of R2243 on compact opposite annuli. They tend to infinity and are nondecreasing. When $P_i>0$ a chosen minimizer has $t_i\le F<t_i+d$. Write $s_i=m$, $M_i=M$ and $X_i=\log s_i$. Index $i$ is exceptional if $P_i>0$ and any minimizer has $\lambda\ge e^{-4}s_i$; choose such a minimizer then. Otherwise at a positive step one has $F=t_i$ by strict availability and openness of the projection.

## 1. Motion before the next line

Use $z=-\log b$ and the same projected strips as in N173, with center $z_i$ a lift of the minimizer and right line $\Re z=v_i+P_i$. Set $s=s_i$, $r=M_i/s$, $X=X_i$. Before this line, including earlier cutoffs for the base motion, stop on $m=R+3$ or $m=e^2s$, or upon oscillation by $1/4$ of
\[
                   f_i=\max(\log\lambda,\log s-5).
\]
On the open set where some height lies strictly between $R$ and $e^2s+1$ this function has the uniform local Lipschitz estimate of NCT23-01. This is why a lower control of the *smaller* height matters.

There are further early failures with total probability $O(t_i^{-2/3})$. After excluding them, the lower stop cannot occur and the upper stop cannot precede the right line unless the price stop intervenes first. Here and below probability bounds can be used for unrestricted projected hit laws by continuing the base motion independently after an early stop.

* If $r\le(\log X)^{12}$, use N193 with larger fixed powers for the upper stops. Stop also if the displacement of $a_1-a_2$ reaches $s/10$, or if either height reaches $s^{15/16}$. These cost $O(X^{-2/3})$. Up to them $M\le m+(1+r+1/10)s$ so no larger upper cutoff intervenes while $m\le e^2s$. At $m=e^2s$ one has $M/s\ge\max(e^2,r-1-1/10-e^2)$, hence $M/M_i\ge 1/3$. The penalty is zero. The smaller logarithm has increased by 2, the other has decreased by at most $\log3$, and the weight of the smaller in the negative power mean is at least $1/2$ all along the segment of sorted logarithms. Thus $F$ has risen by at least $(2-\log3)/2>d$. Since the price is below $2s$, this contradicts the definition of $v_{i+1}$ before its line.
* For $r>(\log X)^{12}$ keep the two labels in their original order and stop also if the larger changes by more than $\epsilon M_i$, for a sufficiently small absolute $\epsilon>0$. Its probability is $O(X^{-2})$ up to the other stops. Indeed $\lambda\le2s$ and the smaller anchor $G_\sigma(a_{\rm small},b)=-P_\sigma(a_{\rm small},b)$ give by integration of $H$ on the cone to the larger point
\[
                  k|\Im a_{\rm large}|/2\le C s r^\alpha.
\]
Use the weight of NCT23-01 with $2s$, the cone length $O(sr)$ and $r\le s^{1/20}$. A displacement of $\epsilon M_i$ in the resulting strip has probability at most $C\exp(-c\epsilon r^{1-\alpha})$ by the planar exit argument of N191. In this case the lower stop costs $O(1/X)$ by the smaller height clock stopped between $R+3$ and $e^2 s$. At the upper stop the large log has changed by at most $2\epsilon$. The smaller log has increased by 2, giving $F$ an increase at least $1-2C_*\epsilon>d$ (enlarge $C_*$ on a one-unit collar). This is again impossible before the right line.

The stopping rules are hitting rules on the lifts. All exits used are legitimate by compact normalization and time change, with a bounded strip exit in the base or an earlier cutoff. One may start on the normalized pair at a critical point by the same time change, or use approximating regular starts with vanishing slack.

## 2. Exceptional widths

We give the changes to N173 §§2–3, retaining its Green estimate, half-disk estimate and the vertical strip density (7). One has
\[
                   P_i\le C v_i/t_i^{2/3}+e^{-v_i}.                   \tag{3}
\]
Indeed use the left line $v_*$ fixed large in N173 §2. The unrestricted left probability is $Q=P_i/(P_i+v_i-v_*)$. The price stop costs at most $C e^{-v_*}Q+C e^{-v_i}\min(1,\sqrt{P_i})$ by that argument applied to $f_i$. A left hit on the lift with no early failure forces bounded heights there by R2243. For large ratios the probability of this is $O(1/X_i)$ by the same annular test at a larger fixed lower cutoff. In the smaller-ratio case the $s_i^{15/16}$ cutoff already excludes it. Together with §1, this bounds $Q$ by $O(t_i^{-2/3})$ plus the price cost. Absorb the latter as in N173 when $P_i\ge e^{-v_i}$.

For each exceptional step put
\[
       r_i=\epsilon_0\min\{t_i^{2/3}P_i,\sqrt{P_i e^{v_i/2}}\}
\]
with a sufficiently small fixed $\epsilon_0$. Then $P_i/r_i\to0$ and $r_i\le v_i/100$ by (3). The sets in the log cylinder
\[
 E_i=\{v_i-4r_i\le\Re z\le v_i-r_i,\quad
                      X_i-5\le\log\lambda(e^{-z})\le X_i+1\}         \tag{4}
\]
are additionally restricted when $M_i/s_i>(\log X_i)^{12}$ by requiring that there is a marked height of modulus in $[(1-\epsilon)M_i,(1+\epsilon)M_i]$. They have area at least $c r_i\min(1,r_i)$. Indeed the hitting densities (7) of N173 on each vertical segment at distance in $[r_i,4r_i]$ are at least $cP_i/r_i^2$ up to vertical offset $4r_i$. The loss estimate (8) of that note applies with $C/t_i$ replaced by $C/t_i^{2/3}$ from §1, including the additional restriction on the large height. Thus by taking the localization constant large and $\epsilon_0$ small, the loss is less than any prescribed small fixed multiple of $P_i/r_i$. The periodic covering argument there gives the stated area.

For fixed $p,d$ the sets (4) have bounded overlap. For indices without the additional restriction, $t_i=X_i+O_p(1)$ since the penalty vanishes. For two restricted sets meeting at the same projected point, $|X_i-X_j|\le6$. We claim that $|\log M_i-\log M_j|\le 2$ there for sufficiently late indices. Otherwise order them with $M_i>M_j$. The two transported large labels at the meeting point are distinct. They form an available pair since their smaller modulus is much larger than $\exp(X_i+1)$ as $j\to\infty$. Their new larger logarithm agrees with $\log M_i$ within $2\epsilon$, and their new smaller logarithm exceeds $X_i$ by an amount tending to infinity. Increasing the smaller logarithm raises $F$ at speed at least $1/2$; in this comparison the ratio of the larger to smaller **logarithms** stays below $1+1/20+o(1)$. The new score thus exceeds $t_i$ at a point with $\Re z<v_i$, impossible. This proves the claim. The bounded first derivatives then bound $|t_i-t_j|$ for all these indices, proving bounded overlap. This use of both labels is needed because $X_i$ alone need not control $t_i$ in the penalized range.

Consequently the area bounds (9) of N173 apply, with constants depending on $d,p$. In particular
\[
  \sum_{i<N,\ {\rm exceptional}}P_i=o(v_N).
\]
Indeed $P_i\le C(r_i/t_i^{2/3}+e^{-v_i/2}r_i^2)$ and $\sum t_i^{-4/3}<\infty$. Use Cauchy–Schwarz for $r_i\le1$ and the linear area bound for larger $r_i$.

## 3. Local concavity with an adjustable error

At any nonexceptional positive step run to the two lines $v_{i-1},v_{i+1}$. The former is strictly to the left since the center has strict availability. In addition to the stops of §1 use $m=e^{-2}s$. We have probability $o(1)$ of a price stop since the projected disk is shrinking. Up to the others, $\lambda\le s e^{-15/4}$ so all pairs in this smaller band are available. Stop also when $M/M_i$ leaves $[1/100,100]$. In the large-ratio case §1 suffices to prevent this with probability tending to one. In the smaller-ratio case replace the displacement stop in §1 by any fixed sufficiently small $\epsilon s$ and use N193. The bounds
\[
        \max(m,(r-1-\epsilon)s-m)\le M\le m+(r+1+\epsilon)s
\]
give the required range for $m\in[e^{-2}s,e^2s]$, for example on $r\ge6$ at the lower edge, and on the entire band using $\max(m,(r-1-\epsilon)s-m)\ge (r-1-\epsilon)s/2$ for $r\ge2$. For estimates using labeled logarithms, in this case there is no interchange while $r>20$ since the difference magnitude exceeds $2e^2s$. For $r\le20$ both labeled log displacements are bounded by an absolute constant on the stopped band.

At a lower stop $F$ has decreased by more than $d$: for the smaller initial ratios $M/M_i\le 3$ there, so use $(-2+\log 3)/2$. For large ratios use $F_x\ge1/2$ and the small larger log displacement. On either line the score is at most $t_i\pm d$ respectively, using continuity from the left at the right line and openness at the strictly available left line. The price and other premature bad stops have probability $o(1)$, with bounded variation of $F$ up to the stops. Taylor expansion (2) in the **labeled** harmonic logs with bounded stopped displacements gives expected terminal score at least $t_i-Cp-o(1)$ with an absolute $C$. The unrestricted right exit probability is $P_{i-1}/(P_i+P_{i-1})$. It follows, for $Cp<d/2$, that
\[
                  P_i\le (1+C' p/d+o(1))P_{i-1}.                     \tag{5}
\]

## 4. Selection

For fixed mesh and fixed sufficiently small $p$, sum the positive increments in (5), including exceptional indices by §2. This gives
\[
 \limsup_{N\to\infty}v_N^{-1}\sum_{i<N}|P_i-P_{i-1}|\le C''p/d .
\]
The last finite number of widths in the sum of widths is negligible by (3). For any fixed integer $j$ and tolerance $\eta>0$, a failure of $|P_{i+l}/P_i-1|<\eta$ for some $|l|\le j$ at a positive center costs $\eta P_i$ in the variation on its neighboring block. Taking $p$ sufficiently small compared to $d\eta/(2j+2)$ leaves arbitrarily late nonexceptional positive steps passing all these tests. As in N173 §4, take successively $d\downarrow0$, $j d\to\infty$, $\eta j d\to0$, and then the required $p\downarrow0$ and sufficiently late centers for each choice. Require $X_i,t_i\to\infty$, $pX_i\to\infty$ and $v_{i-j}\to\infty$. Thus with $\beta=P_i/d$ and $b(u)=\exp(-z_i-\beta u)$ we obtain
\[
 \begin{gathered}
 b(u)\to0,\qquad
 F_p\le t_i+\Re u+o(1)\quad\text{for all available pairs},\\
 F_p(0)=t_i\quad\text{on the selected pair},\qquad
              \lambda(b(0))<s_i e^{-4}.                              \tag{6}
 \end{gathered}
\]
All assertions about $u$ hold on every fixed compact, using the next mesh line to the right. The first line concerns the score and not the individual heights. At the selected center
\[
               s_i\le M_i< s_i^{1+1/20}.
\]
The cost parameters $L,K,\alpha$ have stayed **fixed** throughout the selection. No regularity of the accessible end or rate of global convergence of $b$ was used.

The selection is conditional on actual starting pairs. In particular two real signed ovals alone have not supplied the large-branch premise. The pure unit plane is needed in the band controls through N193 and in the pointwise bound at the much larger label. The assumed one-puncture geometry is not established for general nesting.
