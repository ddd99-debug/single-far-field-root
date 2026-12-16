# NCY43-12. Subexponential log-depth growth is incompatible with a direct double pole

Keep the multiple direct pole event, the ordinary restart and $B_n,H_n$ of NCY43-10. Almost surely on that event
\[
              \liminf_{n\to\infty}\frac{\log(2+B_n)}{n}>0 .          \tag{1}
\]
The real scale in (1) is $|q|\asymp e^n$. Thus this argument still permits log depth of order $|q|^\alpha$, $0<\alpha<1$. It uses the actual scalar pressure derivatives and a linear, instead of cubic, symmetric differential.

## 1. Good blocks and derivative-freezing scale

By NCY43-10 assume $B_n/n\to\infty$. Suppose $\log(2+B_N)=o(N)$ on a subsequence. Use the same blocks $[n,n+J]$ in $[N/2,N]$ as NCY43-10, the same three randomized signed gates at indices $n+1,n+j+1$, and the same fixed radial cutoffs $e^{n+J}$. For every fixed $\eta>0$, only a vanishing proportion on that subsequence have $B_{n+J}>(1+\eta)B_n$, by summing increments of $\log(2+B_n)$ instead of $B_n$. The actual depth throughout a remaining block is between $(1-\eta)B_n$ and $(1+\eta)B_n$ in the negative logarithmic scale, by the Cayley estimates. Also
\[
                         n\ll B_n\le e^{o(n)}
\]
in the sense $n/B_n\to0$. The selection of adequate radial buffers and high-frequency initial and future gates is as in NCY43-10 §2. We now establish the actual differential tests needed on such blocks.

Use $\mathcal B=B_n$. If convenient take a dyadic value $b$ with $\mathcal B/2<b\le\mathcal B$. All three gates are a fixed multiplicative amount above the prior maximal modulus $e^n$. Thus the two exterior derivative prices at $H_n$ have upper log bound $(k/2)e^n+o(e^n)$ in the full buffered test annulus as in NCY43-11. At the beginning of a block the remaining physical martingale clock and drift variation are each at most $e^{-\mathcal B/3}$ eventually, by the Cayley estimate in NCY43-11. For a tested sign $h$ and its gate level $L_0$ of order $e^{n+O(1)}$, the estimate from $H_n$ to that gate gives
\[
             \sup_q |Z_{h,q}(q,a)|\le \exp(|h|L_0-c\mathcal B)       \tag{2}
\]
for an absolute small $c>0$, e.g. $1/1000$. This is the stopped square estimate of NCY43-11 with the dyadic $b$ in the cutoff, not with a fixed fraction of the height. The initial term is negligible since $\mathcal B\le e^{o(n)}$, and the signed primitive forcing before the first signed hit is at most $C\sqrt{e^{n+J}}\exp(|h|L_0)$: the sine term costs only $\exp(O(e^{(n+J)/2}))$. More explicitly for each deterministic dyadic $b$ in $K_* n\le b\le e^{n/2}$ stop the martingale and drift at the deterministic bounds $e^{-b/3}$ and use the derivative norm threshold $\exp(|h|L_0-4cb)$. The failure probability is at most $e^{C n-b/4}$ after localization, with $C$ fixed. Taking $K_*$ large makes these exceptional probabilities summable over $n,b$. The independent random gate levels are harmless since they are fixed before starting the path. All eventual bounds on the common event follow by absolute continuity as before. At every such contact all the tagged high roots are on the same signed side within bounded signed distance of $L_0$, and separated by a fixed positive distance, by the comparison of NCY43-11. This includes the later negative sign, since its gate is tested under the prescribed first-hit buffer.

## 2. First derivatives at these contacts

Let $z=(x-x_*)/t_*$ denote the low coordinate normalized at the tested gate. On a fixed buffered $z$ disk the total opposite height $\sum_{i=1}^d t(y_i(x))$ is positive harmonic and at its center at most $C_J n$ by the high buffer and boundedness of the other outputs. Harnack bounds it by $C'_J n$ on a smaller fixed disk. Thus **all** its physical roots have modulus at most $e^{C'_J n}$. The high cluster can be separated on a still smaller disk by the fixed Blaschke argument of NCY43-09. The winning pressure derivative (2) and the nonvanishing plane imply that the high roots are simple at the center. Their normalized first derivatives and the derivatives of any fixed-degree symmetric polynomials in them have size at most $e^{C''_J n}$ at the center, by the separation and implicit differentiation of the monic polynomial. For a chosen $J$ all these exponents are fixed. In fact the constants multiplying $n$ may be taken independent of $J$ by requiring $n\gg J$. The physical derivative of $a$ has size at most $e^{-\mathcal B/2}$ since $|\psi'|=t_*^{o(1)}$ and $\eta$ is small.

In the notation of NCY43-09 put the *linear* differential
\[
                           R_h=D'/2+B/(2h).                         \tag{3}
\]
Here $B$ is that note's logarithmic-derivative sum, not the running depth $B_n$. Then
\[
                         |R_h|\le e^{-c_1 \mathcal B}               \tag{4}
\]
with a fixed $c_1>0$. To see this differentiate the *equality* for the two true growing primitives at $q_i,q_j$ in the low coordinate. The partial derivative in the high variable is controlled by (2). The difference of the partial low derivatives at the two high points is bounded by $C e^{n+J}\sup_q |Z_h|$ by integrating the genuine mixed equation along exterior paths. This last supremum is $O(\sqrt{e^{n+J}}e^{|h|L_0})$ by the primitive at the winner and (2). Equivalently differentiate
\[
        Z_h(q_i,a)-Z_h(q_j,a)=\int_{q_j}^{q_i} Z_{h,q}(q,a)\,dq .
\]
The endpoint terms are small by (2), and the integrand derivative is $a' V Z_h$. When taking logarithmic derivatives of the two primitives, their values agree relatively to $e^{-c\mathcal B+O(n)}$. Their total derivatives divided by their values have modulus at most $e^{C n}$ from the exact root formula $Z_h(q_i,a)=\epsilon_i\sqrt{q_i-a}(e^{h(q_i+a)}+S_h(q_i,a))$, its entire sine derivative bound and the first-derivative estimates above. Thus the difference of their logarithmic derivatives is at most $e^{-c\mathcal B+O(n)}+e^{-\mathcal B/2+O(n)}$. Since $\mathcal B=o(e^n)$ the sine error is smaller. Multiply by $\Delta_{ij}/h$, sum and use $n=o(\mathcal B)$ to obtain (4).

## 3. The opposite sign lower bound

We need a lower bound on one actual normalized derivative at the earlier contact. Fix an arbitrarily small $\epsilon_1>0$. Almost surely at all sufficiently large qualifying gates on the indicated subsequence
\[
                     \max_i |q_i'|\ge e^{-\epsilon_1\mathcal B}.     \tag{5}
\]
Here is a direct justification that the true ramification does not cost this scale. Use the online disks of NCY43-07 §2 for the one low variable, through negative log depths $\le e^{n/2}$. For a dyadic depth band $b\le -\log t\le 3b$, $K_*n\le b\le e^{n/2}$, at most a fixed polynomial in $b$ such disks are needed, almost surely eventually, by the Cayley subdivision. Select all disks whose center negative log depth lies in $[b/2,4b]$, so the relevant current disk is included. For each use the polynomial approximation of NCY43-04 with scale $e^b$ and degree $O(b)$ in the normalized disk variable, since all roots are bounded by $e^{C b}$ there. The exceptional values of the inverse can be avoided within radius **$e^{-\epsilon_1 b/4}$**, with total excluded real length $O(\operatorname{poly}(b)e^{-\epsilon_1 b/4})$. The proof of NCY43-04 works with this smaller radius: the lower bound from $P(0,Q)$ is now $e^{-C b}$ since the monic degree in $Q$ is fixed, and the ratio argument in §1 there still needs only a fixed larger Taylor precision. The claim holds simultaneously in all qualifying charts almost surely by summability over $b,n$ and the independent uniform gate level, conditionally on the paths. This list is formed without reference to the gate.

At a good point the relevant normalized true high roots are simple and separated. On a low disk of radius $e^{-C_2 n}$ in $z$ they continue without collision and vary by at most a fixed small fraction of their separation; this follows from the monic coefficient bounds $e^{C n}$ by Cauchy and the root perturbation estimate. Increase the constant $C_2$ if necessary. For a current dyadic $b$ with $\mathcal B/2<b\le\mathcal B$, the lower inverse radius $r_b=e^{-\epsilon_1 b/4}$ is much smaller than any fixed inverse power of $e^n$. On the disk in $z$ of radius $r_b e^{-C_3 n}$ a given root therefore stays within $r_b/100$ of its central value by the derivative bounds on a smaller disk and $C_3$ large. Apply the coherent inverse approximation of NCY43-06 §1 with this radius; for the coherence estimate one only needs connectedness and staying within the buffer, already known here. The inverse branch composed with the actual root equals the normalized low coordinate of the chosen online disk to accuracy $e^{-10 b}$ after taking high enough Taylor precision. Cauchy gives a derivative error $o(1)$ at the center. The scale change between the two normalized low coordinates is bounded above and below. The approximate inverse has derivative bounded by $C/r_b$. This proves (5), in fact for every high root. Nothing here asserts small inverse complexity at the original high scale alone.

Using (4)'s pairwise differentiated identities before summation gives
\[
 |q_i'-q_j'|\le C|\Delta_{ij}|\,e^{-2n}(|q_j'|+|a'|)
                                  + e^{-c_1\mathcal B},
\]
by writing the difference of logarithmic derivatives using the first denominator for the difference of numerators and absorbing a term $O(e^{-n})|q_i'-q_j'|$. Hence all normalized derivatives have a common nonzero leading value $\mathcal M'$ by (5). The reciprocal circle calculation of NCY43-09 §2 now gives
\[
                   |R_h-R_{-h}|\ge e^{-2\epsilon_1\mathcal B}        \tag{6}
\]
after choosing $\epsilon_1$ much smaller than $c_1$. Indeed the signed real differences are $O(|\Delta_{ij}|e^{-n})+O(e^{-c_1\mathcal B})$ by (2), so the reciprocal sum is bounded below by $c|D| e^{-2n}$ and the error in replacing the derivative numerators by $\mathcal M'$ is relatively $O(e^{-n})+O(e^{-(c_1-2\epsilon_1)\mathcal B})$. The separation gives $|D|\ge c$.

## 4. Returning both estimates

Apply the conditional block selection of NCY43-10 §§2–3 using (4), (6) and the new depth increment condition $B_{n+J}\le(1+\eta)B_n$. Include in the observable tests that throughout the block the actual negative log depth is between $(1-2\eta)B_n$ and $(1+2\eta)B_n$. Include $B_n\ge K_*n$ for a fixed large $K_*$, and the indicated radial and high-group buffers. The favorable tests still have arbitrarily high frequency on the postulated subsequence by the same martingale strong law. No comparison of different integer values is needed. At the resulting starting point of height $e^{n+O(1)}$, with arbitrarily high conditional success also in ordinary projection as in NCY43-10, test the two signs separately up to their gates with these larger stopping bounds.

In the **fixed initially normalized coordinate** the two analytic differentials $R_h$ have upper log bound $C n+5\eta\mathcal B$ throughout the stopped region. Indeed at each point first normalize by its own depth; Harnack on the positive total opposite height starting there bounds all root coefficients by $e^{C n}$ on a fixed buffered normalized disk. Separation of the cluster from the rest, or Cauchy on a smaller disk of radius $e^{-C'n}$ from the fixed physical gap, suffices for the symmetric derivatives. The low derivative in the current normalization is bounded by Cauchy since $\psi$ is bounded on the outer collar. The linear differential change back to the initial normalization costs at most $5\eta\mathcal B$ in log. At each successful gate (4) gives a log bound $-(c_1-5\eta)\mathcal B$ instead. Choose $\eta,\epsilon_1$ sufficiently small, $K_*$ sufficiently large and the loss of conditional success sufficiently small. Subharmonic sampling of the two logarithms with lower truncation at $-2\mathcal B$ then gives both initial upper bounds $\exp(-c_1\mathcal B/2)$, contradicting (6). This proves (1).

The remaining band is not empty as a matter of growth rates. For example $B_n=e^{n/2}$ or $B_n=e^n/n$ satisfies the inequalities of NCY43-10–12. These sequences are not physical constructions. In this band the error in the logarithm of a differential due to the ratio of two input depths can be comparable to its signed gain, even when the two high moduli have bounded ratio.