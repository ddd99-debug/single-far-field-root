# N193. Quantitative common motion, including powers of a double logarithm

Continue with N191 and N135. Let $s\to\infty$, $T=\log s$, $l=\log T$. Fix an arbitrary $B>1$ and use a fixed $0<\alpha<1$. Start from distinct paired germs over $b$ with
\[
 s\le |a_j|\le s l^B,\qquad
 \log^+\sup_{\sigma,\ R\le |t|\le Ks}|H_\sigma(t,b)|
                   \le C s(1+K^\alpha) \quad(K\ge2).                \tag{1}
\]
All comparisons are on the full radial cover of the axial puncture problem. The bound holds if $\lambda(b)\le s$ with the constants of NCT23-01. We quantify the common-motion conclusion by making a first crossing in the norm of the entire cone, using the last interval idea of NSH26-4.

For any fixed $B_1>B$, up to the first time either height falls below $s^{15/16}$ or exceeds $s l^{B_1}$, the probability of a displacement of $a_1-a_2$ by more than $\epsilon s$ is $O_\epsilon(T^{-2/3})$. The probability of reaching the lower stop before the upper is $O((\log l)/T)$. The displacement assertion alone with no lower enlargement holds if stopping at any earlier time. Implicit constants allow fixed powers of $l$, absorbed by the slack in the exponent.

## 1. Larger stops in the two projections

Choose $D=l^M$, with $M>B_1+10$ so large that $M(1-\alpha)/2>4$ and $M(1+\alpha)/2>B_1$. Put
\[
   N=sD^{(1+\alpha)/2},\quad h=\lfloor s^{3/4}\rfloor,\quad
   \mathcal V=\{R< |t|<10Ds\}\text{ on the double cover}.
\]
Use the scattered quantities $G_\sigma,H_\sigma$ of N135. Put
\[
        J(b)=\max_\sigma\left(\int_{\mathcal V}
                       (|G_\sigma|^4+|H_\sigma|^4)dA\right)^{1/4}.
\]
The starting $\log J<N/2$ by (1), integration from the prescribed value $G(a_1,b)=-P(a_1,b)$ on its mark, and a path of length $O(Ds)$ on the cone. The function $J$ is continuous subharmonic on $0<|b|<1/2$ by the holomorphic norm inequality and the sheet permutation.

Independently choose an integer $n$ uniformly in $[N,2N]$. Use the planar motion in $b$ and let $\tau_j$ be its first exit from $\{0<|b|<1/2,\ J<e^j\}$. Stop the common lift at $\tau_n$ or the earlier departure of either height from
\[
                s^{15/16} <|a_j|<Ds .                           \tag{2}
\]
R2243 keeps $|b|<1/4$ in that band for large $s$; all other continuation assertions follow as in N137. The random choice of $n$ does not change the common motion up to any prescribed geometric stop. If the lift stops early the base motion can continue separately. For each height the lower band exit probability is bounded by $\log D/(T/16+\log D)=O((\log l)/T)$ by the elementary annular test.

Before the larger stops the two true plane values and the interior mean inequality give
\[
                 k|\Im a_j|/2\le n+O(\log s).
\]
Hence the probability of an outer exit is $O(\exp(-cDs/N))=O(T^{-10})$ by the planar strip bound in N191. All charges in this argument are unconditional.

## 2. The final interval

Use $h$ residue classes on the integer levels, spaced by $h$, in N139. Each has length comparable to $N/h$. Starting from the given $b$ the first index can be taken one step before the first member in each residue class. Hence
\[
                 \tau_n-\tau_{n-h}\le s^{-1/2+1/40}                 \tag{3}
\]
except on a set of probability $O(s^{-c})$ with $c>0$. This uses N139 with a **fixed** containing disk, so it requires no rate for the convergence $b\to0$.

For each height, stop just at the edges of this wider band, independently of $n$, and extend constantly after that stop. Its total expected bracket before the band stop is $O(D^2s^2)$. On summing over the random index each increment between $\tau_{n-h}$ and $\tau_n$ occurs at most $h$ times. Consequently on this last interval one can require
\[
 \Delta[a_j]\le s^{7/4+1/40},\qquad
 \sup |a_j-a_j(\tau_{n-h})|\le s^{9/10}                               \tag{4}
\]
outside another set of probability $O(s^{-c})$. Here use Markov's inequality on the averaged clock and the Brownian maximum bound before the clock cutoff. The estimates also apply on paths surviving in the band, without conditioning on survival.

On such survivors fix either root and the sign attaining $J=e^n$ at the terminal point. To handle the choice, make the next estimates separately for every sign and each root. On this interval use (3)–(5) of N135 with the full cone $\mathcal V$ and $\eta=s^{-9/16}$. The constants there are uniform in these radii. Indeed the moving center is separated from the outer edge by at least $9Ds$ and from the inner edge by more than $4/\eta$ for large $s$. The inner-edge estimate from N135 uses $|t|>R$ on both turns. Its paths of bounded excess and the outer-edge transverse approach have the same absolute estimates when the outer radius is increased. The polynomial factors involving the largest possible height can use $Ds$ in place of $s$.

The initial weighted fourth norm is bounded by $e^{n-h}$ by the choice of $J$. Use adaptive stopping at the clock limits (3),(4) and the band edges. Both the drift budget and bracket bound from (5) of N135 are
\[
              O(\eta^2s^{7/4+1/40}+\eta^{-2}s^{-1/2+1/40})
                                      =O(s^{13/20}).
\]
The remaining martingale contributes at most $s^{7/10}$ outside probability $O(s^{-c})$ by the maximal inequality. Undoing the weight costs $O(\eta Ds)$ in the logarithm. The fourth norm of $G_\sigma$ is bounded by integration from the moving root as in (3),(4) of N135, without taking any supremum on the outer rim. Thus at this same terminal sign
\[
      n\le\max(n-h,\ \sup_{\tau_{n-h}\le u\le\tau_n}
                      (-\sigma k\Im a_j(u)/2))+o(h).
\]
The corresponding upper bound $n+O(\log s)$ comes from the actual zero value and the interior mean inequality. By (4), $|\Im(a_1-a_2)|\le C s^{9/10}$ at this stop, outside probability $O(s^{-c})$ plus the two band exit costs. No terminal sign was fixed in advance.

## 3. Return from the larger stops

The imaginary difference at every combined stop is bounded by $2Ds$. Its normalized second moment is thus
\[
 O\!\left(s^{-1/5}+D^2(s^{-c}+T^{-10}+(\log l)/T)\right)
                                              =O(T^{-3/4}).
\]
Both components of the holomorphic difference have the same bracket. By martingale isometry and the maximal inequality the displacement conclusion follows up to the combined stop. To remove the extra stop $\tau_n$ at the smaller upper scale in the statement one must check that it is unlikely to occur with both heights below $s l^{B_1}$. On the good terminal event just proved $-\sigma k\Im a_j/2\ge n-C s^{9/10}$, which is impossible at either smaller height. The band exits and all failure probabilities are already within the allowed error. Since $n$ is independent and the smaller stopping rule is geometric, this proves the asserted estimate for the original motion.

This proof uses the true two plane exponents to test the same sign on both labels. It yields no pointwise control of the real shift. The aim of the quantitative version is to charge loss of simultaneous motion in a narrow projected strip.
