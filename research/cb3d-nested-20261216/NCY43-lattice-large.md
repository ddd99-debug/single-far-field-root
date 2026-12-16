# NCY43-18. The lattice test on histories with very large final low depth

Use the finite directed low chain of NCY43-07–08 on the common event of N297. Write $x_i$ for the disk positions and $a_i$ for the corresponding physical positions, with $a=a_1,c=a_m$. Write $A,C$ for the two physical pole outputs. Use $h=k/2>0$. Put
\[
 b_i(u)=\max\{1,\sup_{v\le u}\log^+(1/t(x_i(v)))\},\quad
 H_n=\inf\{u:\max(|A|,|C|)=e^n\}.
\]
The maximum starts at a late ordinary restart. These depths satisfy $b_1\ge\cdots\ge b_m$ up to fixed restart changes by expansion. Let $\mathcal L_0=(\pi i/(2k))\mathbb Z$ in these coordinates. We have
\[
 \limsup_n e^{-n}b_m(H_n)>0
                  \quad\Longrightarrow\quad
                  c_\infty-a_\infty\in\mathcal L_0                 \tag{1}
\]
almost surely on these true tilted paths. The lattice is independent of the number of intervening low edges. There is no compactness assumption on the relative approach rates of the low arguments.

## 1. Prices on the finite chain

Select paths with $b_m(H_n)\ge\epsilon S$ for infinitely many $S=e^n$, $\epsilon>0$ fixed. Up to $H_n$ the signed exterior derivative log prices for both end slots on $T_0\le|q|\le C_* S$ are bounded by $hS+o(S)$ by NCY43-11 §1, applied with the high tag over its own low slot. This argument needs no second high output over that slot. Here $C_*$ may be fixed arbitrarily large. A primitive is given by the true plane plus the sine correction at that tag, so on the whole prefix the two signed low anchor prices $\log(2+|E_1|)$ are at most $hS+o(S)$. The same bound holds on the prefix for every low anchor and every memory in the edge equations NCY43-08 (3), with $o(S)$ errors.

Here and below these last assertions use the following precise interpretation. Use countable ordinary restarts, fixed separated disks, and fixed bounds on total low clocks and drift variations in a common law as in NCY43-08 §1. For a deterministic cap $D$ on $|E_1|$ before stopping, the expected square of the supremum of each memory and each inferred anchor other than $E_1$ up to the cap is $\le K(1+D)^2$, with $K$ depending on the localization. Indeed eliminate the anchors successively using the equations starting from $E_1$. The resulting linear equations for all memories have uniformly bounded coefficients with driving term $O(1+D)$ integrated against the low coordinates. Partition by the sum of clocks and drift variations and absorb the squared state term as in NCY43-08. Use $D=e^{hS+\delta S}$ and error factor $e^{\delta S}$ for each positive rational $\delta$, stop at first failure, and use summability. Removing the localizations on the common event proves the assertion. The constants in the regular terms may be included in the localization.

From $H_n$ use the two unsigned races at $2S$ and $JS$ with $J>4$ fixed, in radial buffers as in NCY43-11. On the indicated paths the remaining physical drift and square root of remaining clock in **each** low slot are bounded by $e^{-c\epsilon S}$ eventually with some $c>0$. This follows from NCY43-03, the cone estimate in NCY43-02 and the Cayley band argument, applied separately to each low slot. The estimate holds also in the common law after the likelihood localization of NCY43-08, by Cauchy–Schwarz for the added drift. The current disk depth logarithm differs from its running maximum by $O(\log(2+b_i))$ on those paths.

For either signed budget $hL$ up to a race $L=2S$ or $JS$, the two endpoint exterior derivatives are bounded by $e^{hL-\delta_0 S}$ eventually on the buffered event, by NCY43-11 (2) with fixed $\delta_0>0$ sufficiently small. In particular either endpoint anchor is bounded there by $S^3 e^{hL}$, using its own moving high argument and the true sine correction of log cost $O(\sqrt S)$. The memories remain at most $e^{hL-\delta_1 S}$ for some fixed $0<\delta_1<\delta_0$. Indeed at $H_n$ use the preceding price bound. Apply the same stopped square estimate on the rest of the prefix with drift and clock cutoffs $e^{-c\epsilon S}$ and $e^{-2c\epsilon S}$ (decrease $c$ as needed), stopping at the anchor cap and the proposed memory cap. On this stopped part the expected squared size of the increments is at most $K(1+S^3e^{hL})^2e^{-2c\epsilon S}$. Use summability and take $\delta_1<c\epsilon/2$. Thus at either race and for the winning sign $\sigma$,
\[
 E_1=(\theta_1\cdots\theta_{m-1})E_m+O(e^{hL-\delta_1 S}),\qquad
                           \theta_i=\pm i .
\]
Both true high arrivals then have signed real part in $[L-O(1),L]$. In fact the winning high value at its true root has modulus comparable to $\sqrt S\,e^{hL}$, and its derivative bound transfers it to the fixed low anchor. Transfer along the low equations, then out to the opposite high root by its derivative bound. The exposure of both planes is necessary here.

## 2. Returning both signed comparisons to the first race

Put $\tau=(-1)^{m-1}$ and
\[
             F_\sigma=(A-a)e^{\sigma k(A+a-C-c)}-\tau(C-c).
\]
These are holomorphic on the actual labelled lift. At both contacts the signed comparison just proved, squared to remove the signs of determination, gives
\[
                    |F_\sigma|\le e^{-\delta_2 S},\qquad
                    |F_{-\sigma}|\le K S
\]
for fixed $\delta_2>0$, with constants adjusted for the fixed buffers. The exponential rate can be chosen independently of the fixed buffer radii, which enter through polynomial factors and a fixed constant in the sine log estimate. On the whole stopped region either log is bounded above by $2kJS+O(\log S)$. These upper bounds and the two successful-sign probabilities allow the two applications of subharmonic sampling in NCY43-11 §§2–3, verbatim with $G=g(A)+g(C)$. Namely choose a fixed first radial buffer so the first contact has probability at least $4/5$ from $H_n$ on the confident starts; take $J$ much larger than the first buffer, and the second buffer much larger than $J$. On successful contacts the densities $G/(2n)$ tend to one, and conditional prediction gives arbitrarily small loss at some selected first contacts. The free real Brownian exit test of either tag gives ordinary probability at least $1/4$ for each successful sign at the second race. The buffer estimates depend only on the radial motion and the finite count of two poles, not on the regularity of any inverse between their low slots. Stopping also at the earlier loss of any low component chart is included among failures. Hence both $F_\pm$ are exponentially small at some first contacts on any positive event under consideration. All statements about additional eventual properties at these first contacts can be included in the confidence localization of NCY43-11.

At the first contact the sum $(A-a)+(C-c)$ has modulus $\gtrsim S$ by the common winning sign. Multiplying the two signed formulas now yields $A-a=C-c+o(1)$. Either formula gives $e^{2k(a-c)}=\tau+o(1)$. Restricting the purported exceptional event in (1) to a fixed positive distance from the lattice at the terminal limits contradicts this at the selected contacts. This proves (1).

## 3. Width version

For the remaining use write $W$ for the running real width of $A$ including zero, $n=\log W$. On a nonlattice event we also have $b_m/W\to0$ **provided the two signed real coordinates stay within $O(W)$ on the prefix**, with $|A|,|C|\le W^{1+o(1)}$. The latter modulus bound follows from the strip bound and the equal log-height ratios in NCY43-08. For the width conclusion take initial tagged width $e^j$ as in NCY43-14 §1, allow radial buffer $S^{1+\epsilon'}$ for small fixed $\epsilon'>0$, and take both unsigned races beyond the fixed initial real upper bound. The price bound before the initial passage is now $K h S+o(S)$ for a fixed $K$, by the two separate NCY43-05 proofs and their continuation as in NCY43-14. The first race exceeds this by a fixed factor. All other estimates in §§1–2 are unchanged, except the real alignments have errors $O(\log S)$ and the logarithmic terminal bound at a successful opposite contact remains $O(\log S)$. As in NCY43-14, choose moduli at the first contact with log ratio to $\log S$ arbitrarily close to one by the strip bound, the equal log-height ratios and terminal prediction. This gives the conclusion at the integer log widths, hence at all widths by monotonicity. It is essential here that **every** low slot is already at the large depth. The inequality applied to $b_1$ alone has not been proved.