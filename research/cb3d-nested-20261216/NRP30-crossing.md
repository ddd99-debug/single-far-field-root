# NRP30. Earlier activation of all replacement marks

Use the same actual marked law as in NRP30-law, and put $R'=\bigcup_Z R_Z$ on $A$. Fix $0<\gamma<1$ and count
\[
   N_\gamma=\#\{Z\text{ initially low}:
               |Z|\text{ reaches }m^\gamma\text{ before or at }\tau_m\}.
\]
For each such mark use its own first crossing time $\sigma_Z$. Then
\[
 \mathbb E_*\mathbf1_A N_\gamma=\frac{\Pr_*(A,R')+o(1/v)}{\gamma},
 \qquad
 \mathbb E_*\mathbf1_A \sum_{\sigma_Z\le\tau_m}
       |\Pr_*(R_Z\mid\mathcal F_{\sigma_Z})-\gamma|=o(1/v).           \tag{1}
\]
Here the notation $\sigma_Z\le\tau_m$ means a crossing occurs. On replacement events of order $1/v$, the winner with probability tending to one starts exterior to $K_m$ and remains exterior through the joint stop of $X,Y$. In particular these winners really do have a path in the common exterior while $Y$ falls and $Z$ grows. This assertion is on the scale $1/v$, not on the smaller scale $\alpha/v$ when $\alpha$ tends to zero.

For proof use the conditional excesses of the stopped $g_m(Z)$ submartingales in N213 §2. The total over the initially low list on $A$ is $o(1)$ in normalized expectation, since the sum before old-high normalization is bounded by
$(s_m-s_n)\alpha_m+O(n^{-c})=o(\alpha_n)$.
For any separate selection of a stopping time per label between the two contacts, the total of the expected conditional excesses from that time to $\tau_m$ on a corresponding stopped event is bounded by the same quantity. This follows by applying the submartingale property both before and after the intermediate stop. The uniformly integrable majorants needed here are those of N213. In particular at a first visit to $K_m$ (including a start there) the value is zero. A subsequent high at $\tau_m$ costs $\ge c v$ except for power-small expected count by NFA28-gap. Summation proves the claim on remaining exterior.

Apply the intermediate estimate instead at $\sigma_Z$ on the crossing event. There the Green value is $\gamma v+s_m+o(1)$ uniformly. At the full later contact one may replace the Green value by $(v+s_m)\mathbf1_{R_Z}$ with total absolute error $o(1)$ over this list: this is the terminal low estimate, high logarithmic uniform integrability restricted to vanishing mass, and power-small excess cost in N219 (1). The same absolute estimate holds for conditional expectations at the individual crossed histories by summing errors. Hence
\[
 \mathbb E_*\mathbf1_A \sum_{\sigma_Z\le\tau_m}
   \left|(v+s_m)\Pr_*(R_Z\mid\mathcal F_{\sigma_Z})
                                    -\gamma v-s_m\right|
             \le o(1)+o(1)\,\mathbb E_*\mathbf1_A N_\gamma .
\]
The expectation on the right is finite by NRP30-tests (2). The left side bounds $(\gamma v+s_m)\mathbb E_*\mathbf1_A N_\gamma-(v+s_m)\Pr_*(A,R')$ from below. Since $\Pr_*(A,R')=O(1/v)$ by N215, this gives $\mathbb E_*\mathbf1_A N_\gamma=O(1/v)$. Conversely every actual winner crosses except for power-small count by NFA28-gap at cutoff $m^\gamma$. Thus summing the displayed comparison gives the first assertion of (1), and division by $v+s_m$ gives the second using $s_m=o(v)$.

When the mass is of order $1/v$, N215 §3 and N217 show that at the joint stop the replacement is already of order at least $c m$ except at smaller cost. Hence the projected path can also be stopped there for the assertion that the winner has crossed. The two heights may pass through a region of simultaneous intermediate size before this stop. The estimates do not show that this region has the low price needed for N201 or a common controlled inverse chart for N221.
