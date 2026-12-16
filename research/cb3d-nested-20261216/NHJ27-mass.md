# NHJ27. A one-high contact set with mass exceeding every fixed logarithmic loss

In the setting of NHJ27-clocks there exist levels $n\to\infty$ at the **fixed short test** $1\le |T|\le2$ such that a measurable set of exterior contacts carrying an actual high marked root has harmonic measure
\[
             \ge c f_n/\log n,\qquad f_n/D_n\longrightarrow\infty .       \tag{1}
\]
For a fixed large $M$ the root $a$ can be required to satisfy
\[
  |a|\le Mn,\quad
  k|\Im a|/(2n)=1+o(1),\quad \lambda_*(b)\le C_M n .                  \tag{2}
\]
N201 then gives uniqueness including multiplicity above any fixed fraction of $n$. This uses the full reciprocal mass, strengthening the $c/\log n$ bound of NSH26-visible without specifying the real direction.

## All labels on the last interval

Use (1) of NHJ27-clocks. Independently choose $n$ uniformly among integers of $[N,2N]$, $h=\lfloor N^{3/4}\rfloor$, with a common unrestricted trajectory up to all the $\tau_j$. Choose $0<\gamma<1/2$. Consider all terminal labels
\[
                      N^\gamma\le|y_i(\tau_n)|\le MN .                 \tag{3}
\]
Their expected number is comparable to $q_N=f_{2N}/\log N$. Indeed (2) of NMA26-price excludes $1\le |y|\le N^\gamma$ up to expected count $O((\log N)N^{2\gamma-1}D_n\ell_n^2)=o(q_N)$ and (3) of NHJ27-clocks absorbs the upper tail for fixed large $M$.

Each time increment between $\tau_{N/2}$ and $\tau_{2N}$ participates in at most $h$ of the intervals $[\tau_{n-h},\tau_n]$, up to endpoints of zero clock measure. Therefore (5) of NHJ27-clocks gives for the three corresponding expectations on this random last interval
\[
      o(h q_N/N),\qquad O_M(hN q_N),\qquad
                                 O_M(h(\log N)^2 q_N/N).            \tag{4}
\]
Use the enlarged band $[N^\gamma/2,2MN]$ and its indicator $\mathcal I_i$ there. Apply the second moment maximal inequality to $\int\mathcal I_i\,dy_i/y_i$. Except for expected count $o(q_N)$ by the last bound, the terminal labels (3) stayed in the enlarged band all along. Indeed any crossing from outside the band into (3) requires a subinterval inside the band with log-modulus displacement at least $\log2$. The real part of the integral on that subinterval is that displacement. Similarly use $\int\mathcal I_i dy_i$ and the middle bound of (4) with tolerance $N^{15/16}$ to obtain
\[
        \sup_{v\in[\tau_{n-h},\tau_n]}|y_i(v)-y_i(\tau_n)|=o(N)         \tag{5}
\]
outside a further expected count $o(q_N)$. These estimates sum over the entire list by localization and nonnegative summation.

## Radial estimates

At either contact $j=n-h,n$ restrict to the angles with $A_j\le \exp(N^{3/5})$ in the notation preceding (4) of NHJ27-clocks. The failure probability is exponentially small since the contact law is $\omega_j$. Its cost counted with all terminal labels (3) is still $o(q_N)$ by (4) there and Cauchy–Schwarz, even for the earlier stop.

At these points, on both marks and for both signs, one has
\[
  \log^+ |H_\sigma(t,b)|\le j+C\sqrt{|t|}+C\log(e|t|)+C N^{3/5}
                      \qquad (|t|\ge1/2),                            \tag{6}
\]
where $G_\sigma=\sqrt{t-b}\,s_\sigma$ is the scattered term, $H_\sigma=\partial_t G_\sigma$. Indeed take the radial path to this same $b$, starting its last part in a fixed compact annulus strictly below $1/4$. The anchor $G_\sigma(1,b)$ is bounded by $e^j+O(1)$, the path length by $C(1+\sqrt{A_j})$, and the homogeneous propagator to radius $T$ by $e^{C\sqrt T}$ as in (4) of NMA26-price. Use the uniform fixed annulus starting bound of R2243 and Cauchy on a larger strip with smaller inner radius, at each dyadic scale. The bound is valid for $G_\sigma$ itself as well. Thus at the terminal point $\lambda_*\le C'N$ by the weight of N196, first on its plateau and then by the faster growth of the excess. Plane cancellation at a root gives $k|\Im y_i(\tau_n)|/2\le n+o(h)$ throughout (3).

## Cost of every moving anchor

Apply N135 with the small-center convention of N169 §2 on the two-turn cone $1/2<|t|<8MN$. Take
\[
                        \eta^2=\epsilon_N/N
\]
where $\epsilon_N\to0$ sufficiently slowly, $\epsilon_N\ge N^{-1/10}$ and the first little-oh in (4) still a little-oh after division by $\epsilon_N$. Then
\[
 {\bf E}\sum_i\int_{\tau_{n-h}}^{\tau_n}
      {\cal I}_i\big(\eta^2\,d[y_i]+\eta^{-2}\,d[b]\big)=o(h q_N).    \tag{7}
\]
The common $b$ clock here is charged with its full multiplicity through the first estimate in (4).

Start the N135 bounds on each label inside the enlarged band at the earlier contact, stopped at its first exit or the final contact. The coefficient $V(t-b)$ is bounded uniformly since $|b|<1/8$ on this band by R2243. Use the inner bypass circle $3/4$, and for centers $|y_i|\le3/\eta$ use $|t|$ as weight distance, interpolating to the smoothed intrinsic distance up to $4/\eta$. The fourth-norm primitive estimate costs $C/\eta$ by the same path calculation and fixed fractional outer margin as N135. The relative first and second weight derivatives are $O(\eta),O(\eta^2)$. The forcing prefactor may use $C\sqrt{MN}$.

With the actual identity $G_\sigma(y_i,b)=-\sqrt{y_i-b}\exp(\sigma ik(y_i+b)/2)$, formula (5) of N135 now supplies an increasing error bounded by a constant times the corresponding clock in (7), and a martingale with the same bound on bracket. Markov and the maximal inequality make both errors $o(h)$ except for expected count $o(q_N)$. Explicitly, for a bound $e_N h q_N$ in (7) use tolerance $h(e_N^{1/4}+h^{-1/4})$. One may impose the earlier angular bounds after this argument because the clock estimates are uniform in starting energy.

The starting weighted log norm is at most $n-h+O_M(N^{3/5}+\log N)$ by (6), and removing the weight on the short terminal annulus costs $O_M(\eta N+1)=o(h)$. Consequently
\[
 \log^+\sup_{1\le |t|\le2}|G_\sigma(t,b(\tau_n))|
 \le \max\{n-h+o(h),\ \sup_{\tau_{n-h}\le v\le\tau_n}p_\sigma(y_i(v))\}
                 +o(h),\qquad p_\sigma(y)=-\sigma k\Im y/2 .           \tag{8}
\]
The maximizing sign on the short test has left side at least $n-o(1)$ since the plane there is bounded. Thus (5) forces $p_\sigma(y_i(\tau_n))\ge n-o(N)$ for every retained label of (3). The reverse bound follows from (6).

## Counting the remaining paths

There are still at least $c q_N$ retained labels in expectation over the block. On the terminal angular set with the indicated cost bound, N201 permits at most one such marked height because its modulus is at least $c_k N$ and $\lambda_*\le C'N$. Applying N201 with any fixed smaller fraction of $N$ gives the uniform exclusion of every other root above that fraction. Thus the whole path event, including (5), has probability at least $c q_N$ averaged over the block, hence along a sequence of deterministic levels. This implies (1),(2), and in particular $q_N=O(1)$ on these blocks, which was not assumed in the estimates. A sign receiving a fixed positive fraction may be selected on a subsequence. The use of actual plane growth in the radial estimates and the anchored equation excludes treating a nonzero smooth supplementary illumination by the same calculation.
