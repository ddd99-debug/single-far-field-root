# N408. Band prices from the genuine two physical entries

In the setting of NHI50-1–5 retain the actual word at the two strong stops $S_{(1-\varrho)n},S_n$, with the clock and displacement conclusions of NHI50-5 §1. Work in the $a,t$ variables of NNT42 with the transported weights. Denote the winning sign by $h$ ($h=\pm k/2$), the weak sign by $-h$. The following estimates are up to arbitrarily small losses as specified there, and events of finite integrated probability. We always test both possible signs before making a selection. No physical endpoint is continued after death.

Use the weighted **cosine** $Z(x,y)$ of the entry being estimated, locally with a fixed determination. For each low vertex use a fixed exterior anchor $F_i(x)=Z_i(x,T)$ at a fixed modulus in the short annulus. These are genuine analytic elements continued along the observed paths. At each low edge $(x,y)$, exchange and orientation give factors $s_x,s_y$ of modulus one determined by the continuations to the respective anchors. They have $(s_x/s_y)^2=-1$ by the opposite orders of the square root. A different determination at a vertex only changes the associated signs. For both entries one can use the same factors, or keep independently compatible signs.

Assume one sign has previously cost at most $rn$ in all the indicated low short records through the observation, with $r>0$ fixed. Use its own exterior at $(r+\zeta)n$, $\zeta>0$ arbitrarily small. On the whole high band the following hold for every fixed $\epsilon>0$, taking $\zeta$ sufficiently small:
\[
 \begin{split}
 |\partial_x Z(x,y)-s_x F_i'(x)|+
 |\partial_y Z(x,y)-s_y F_j'(y)|&\le e^{(r+\epsilon)n},\\
 \sup_{T_1\le |t|\le K_1 n}
 (|Z_i(x,t)|+|\partial_x Z_i(x,t)-F_i'(x)|)
       &\le e^{(r+\epsilon)n}.                                      \tag{1}
 \end{split}
\]
In the exterior line take compatible weight and cosine signs and any fixed sufficiently large $T_1,K_1$. The upper annulus may be enlarged at the outset. Only the subtracted derivatives are bounded in this assertion. The price $r$ may be much smaller than one and the size of the other sign need not be reduced.

## 1. The estimate at a stop

Use any bounded observation stop on this band before violation of the record bounds, including the first violation of a claimed estimate. Retain only endpoints near $L$ and mutually separated on the word as in NHI50-5, using separation $e^{-\lambda_0 n}$ for any fixed small $\lambda_0>0$. The depth in the one-sign exterior is at most $e^{-c n}$, with $c$ fixed by the low confinement, after reducing it if necessary. Indeed the disk heights in $D$ at the band start are exponentially small by NHI50-1 and the actual physical distances to $L$ are exponentially small throughout. For the latter implication back to heights use the lower distance bound in NLG49-3 §2 in the fixed chart $D$. Inclusion gives the upper bound in the smaller exterior. Histories start in compact parts of the exteriors and do not cross their filled compacta by continuity and the strict pressure slack.

For a low edge draw the two oppositely bent paths in this shared chart as in NHI50-1 §3. For $b_1,b_2>0$ take
\[
        \lambda_0\ll b_1,\qquad 40 b_1<b_2\ll c .
\]
At either cutoff depth $u_i=e^{-b_i n}$ terminal pieces have length at most $u_i^{1/4}$ by the stopped area estimate of NLG49-3 §2, off integrable errors. Stop the first path at $x_0$ at depth $u_2$. On the second path $\Lambda_y$ all points through depth $u_1$ have distance $\ge c' u_1^2$ from $L$, and the remaining part is within $u_1^{1/4}$ of $y$. Thus the entire short piece $\Lambda$ from $x_0$ to $x$ stays at distance $\ge c''u_1^2$ from $\Lambda_y$. The latter has length $O(1+n)$.

The proof of NLG49-3 §3, on the first truncated leg and **every prefix** of $\Lambda_y$, gives
\[
                \sup_{z\in\Lambda_y}|Z(x_0,z)|
                    \le e^{(r+\zeta+C b_2)n+o(n)} .
\]
Here the initial data use both turns of this one sign, which bound the cosine by taking the difference of the two genuine determinations. The paths are in a common chart and no change of chart at $x_0$ is needed. The backward regular kernel parts and the remaining metric length $O(1+b_2 n)$ there only use the separation and the cutoff lengths just stated. The terminal parameters cannot be closer than a fixed fraction of their larger depth by distortion and physical separation. The analytic corner data are bounded on the initial separated tests, and the estimate does not charge the total hyperbolic length to $y$. Absorb the Volterra term on $\Lambda\times\Lambda_y$, whose integrated norm is $O((1+n)u_2^{1/4}u_1^{-4})=o(1)$. This proves the same bound with $x$ replacing $x_0$. In particular by the exact equation, at the terminal $x$
\[
 \partial_x Z(x,y)-\partial_x Z(x,b)
       =\int_{\Lambda_y}\left(h^2+\frac1{4(x-z)^2}\right) Z(x,z)\,dz
\]
for the second initial anchor $b$. Continuing from $b$ to $T$ in the fixed short annulus costs $O(e^{rn})$ by the same formula. This proves the first difference in (1), choosing $b_2,\zeta$ small in terms of $\epsilon$. The exchanged argument gives the other difference. The sign used in this subtraction is unambiguous locally: in the exterior of a single continuum the cosine has only sign monodromy, nontrivial on each coordinate generator by NNT42. For fixed $x$ the weighted continuation along two paths from the outer annulus to $y$ could differ by a sign from winding around $x$ separately from $L$. Use paths in the same class as the bent path, as detailed below.

In fact all the relevant $\Lambda_y$ avoid a fixed small disk containing the whole $x$ motion on this band and a point of $L$. Take its radius exponentially small, much larger than the motion and the initial distance to $L$ but much smaller than $u_1^2$ and the separation. Join the varied terminal $y$ points by their observed tiny motion. Any closed comparison path then has the same winding about $x$ and about $L$, so has trivial weighted monodromy. Variation of $x$ along its own path is compatible by the same clearance. This proves that the factors at one valid test persist at every other valid test. Determine those factors at the band start by the initial legs.

For the exterior line use the radial leg to $x$ at the stop in the one-sign exterior. Its length is at most $n^{7/12}$ off an integrable error by NLG49-4 §3. Use the separated initial opposite ray and the ordered rectangular estimate there on the weighted cosine. The exterior upper bound in the one sign is
\[
                   \exp((r+\zeta)n+O(\sqrt n+n^{19/24})).
\]
Indeed the distant test ranges over lengths $O(n)$ with fixed clearance and the initial exterior compact-source cost is $O(1+\sqrt n+\log n)$ in log. The exponent of the two-factorial cost is $(1+7/12)/2=19/24$. One can also take differences on the two turns of the scattered field. Integrate the mixed equation at $x$ from $T$ to the variable test. A fixed compact outer connector has the same estimate by the separated rectangle. Exterior weighted monodromy is trivial. This proves the second line of (1).

Use a first violation stop with exponent slack to get the assertion for the whole band, stopping also on the first violation of the record, separation, motion or launch caps. Set up for all the words present at the starting time, before retrospective selection. Use NHI50-1 §1 for the finite expected number of prior launches. No uniform bound at arbitrary points of the exterior is claimed.

## 2. Consequence and scope

This supplies the arbitrary one-sign version of the price estimate in NHI50-6, with the shorter first leg followed by terminal absorption as an alternative to the full two-leg kernel estimate there. The maximal martingale argument in NHI50-6 §§2–3 now works with squared error bound $C n^2 e^{2(r+\epsilon-c_0)n}$ for the **cosine minus anchor increments** on the whole annulus and low chain, with $e^{-c_0 n}$ bounding the square roots of physical clocks. In particular for every fixed $r<c_0$ those increments have an absolute exponential saving after decreasing $\epsilon$. The full sine comparison requires the further smallness of $r$ prescribed by N404. NHI50-6 proves the application to the small-history case, independently with the same signs. When both signed histories have large records (1) alone need not give an absolute saving.
