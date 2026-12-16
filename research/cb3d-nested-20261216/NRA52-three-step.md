# NRA52-2. A three-step return is impossible, and a phase restriction on longer returns

In the genuine expanding steep-record alternative of N424, on every active three-step word
\[
                     X_j\longrightarrow Y_j\longrightarrow Q_j
                                  \longrightarrow P_j
\]
one has $|P_j-X_j|/r_j\to\infty$. This adds a third excluded length to N426 and N430. There is no regularity hypothesis on the omitted physical continuum. The argument also controls longer returns when too few steps connect nearby physical images. It does not exclude all even cycles.

## 1. Passage to a finite directed cycle

Suppose there is a bounded return at any fixed positive length $m$. By expansion all angular depths on this word are comparable to $r_j$ with factors bounded for this word. N428 and NEE51-9 give a subsequence starting nontangentially at a fixed angle $\alpha_0$ and successively visiting fixed angles $\alpha_1,\ldots,\alpha_m=\alpha_0$. Every edge is available on the limiting half-plane with dilation $z\mapsto\Lambda_i z$, $\Lambda_i\ge\lambda>1$. Choose common subsequences with one profile per distinct angle, and the same winning sign of N424. Every genuine pair at these bounded angular depths has bounded prescribed weighted cosine values by NNT42. No location of the continuum is prescribed.

The first angle change is strict by N426. The second profile $F_{\alpha_1}$ is nonzero by the argument in N430. Indeed if it vanished, at the original first step the second terminal and every bounded backward segment would vanish after normalization, since its limiting real depth ratio exceeds 1. The exponent 4 tail bound makes the remainder negligible. The first endpoint has limiting modulus 1 and its integral costs at most $.17$, impossible at the true root. Thus the first profile too is nonzero by NRA52-1. This propagates around the word by NRA52-1, since a self-step at a nonzero profile is impossible by N426. More explicitly, the proof of N426 from its nonzero $F$ onward needs only that nonzero profile, the global N424 scaled bounds and the same-window dilation, all available at a subsequent angle as well.

Put $l_i=\log\Lambda_i$, $L=\sum l_i>0$ and write $f_i=f_{\alpha_i}$ as in NRA52-1. Choose the origin of the cycle at a maximizing index of
\[
 M=\max_i\sup_{s>0}e^{ps}|f_i(s)|>0,\qquad p=14/3 .
\]
This relabeling does not require any additional record at the new origin. By using the same determination at repeated angles, (1) of NRA52-1 on each edge has the form
\[
 f_i(s)-\omega_i f_{i+1}(s+l_i)=E_i(s),\qquad
           \omega_i\in\{i,-i\},\quad |E_i'(s)|\le c_i M e^{-ps}
\]
with $c_i=37/38$. Here the imaginary unit in the possible factors is unrelated to the index. Whenever both limiting physical charts of an edge are constant one can take $c_i=0$ by (2),(3) there. This includes physical separation large compared with both clearances at the two scaled centers, since distortion then forces both normalized charts to be constant. When just one chart is constant one may take $c_i=1/2+3/38=11/19$. In fact the nonconstant leg has $b_v=0$ in that ordering, so its derivative integral costs at most $2(A/2)=A$ by NRA52-1 (9), and its lower endpoint costs at most $1/2$.

## 2. Inverting a nontrivial cyclic phase

Let $\omega=\prod\omega_i$ and $t_i=\sum_{k<i} l_k$ in the order just chosen. Then
\[
 f_0(s)-\omega f_0(s+L)=E(s),\qquad
 E(s)=\sum_i\left(\prod_{k<i}\omega_k\right) E_i(s+t_i),\qquad
 |E'(s)|\le M e^{-ps}\sum_i c_i e^{-pt_i}.
\]
Since $f_0$ decays, $f_0(s)=\sum_{n\ge0}\omega^n E(s+nL)$. For $\omega=\pm i$ the partial geometric sums have modulus at most $\sqrt2$, and for $\omega=-1$ at most 1. Write this bound as $B_\omega$. By summation by parts, using the variation of $E$ on the disjoint translates of the interval of length $L$,
\[
 |f_0(s)|\le B_\omega\sum_{n\ge0}|E(s+nL)-E(s+(n+1)L)|
 \le \frac{B_\omega}{p}\,M e^{-ps}\sum_i c_i e^{-pt_i}.               \tag{1}
\]
Consequently a necessary inequality whenever $\omega\ne1$ is
\[
                p\le B_\omega\sum_i c_i e^{-pt_i}.
\]
For length three the product is always imaginary and the right side is at most $3\sqrt2(37/38)<14/3$, a contradiction. For length four a return must have product $+1$, since $4(37/38)<14/3$. More generally the imaginary phase is impossible with at most three nonconstant pairs of charts, or with at most five such pairs each having just one nonconstant chart, regardless of the intervening number of free transfers. The negative real phase is impossible with at most four nonconstant pairs. Here a nonconstant pair means at least one member is nonconstant.

A variant independent of length excludes nontrivial phase for sufficiently large $\lambda$ by the geometric sum in (1), with $e^{-pt_i}\le\lambda^{-pi}$. The length-three conclusion uses no uniform gap on $\lambda$ across different physical problems.

No conclusion at product $+1$ follows from (1). The countertest of NEE51-7 permits gain at a single edge at small $l_i$. Cycles with exact unit product and arbitrarily many fresh angular windows are not handled by this argument. In particular the result does not assert the first pressure moment needed in NEE51-3, nor uniqueness in general N.