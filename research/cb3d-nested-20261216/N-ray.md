# N123. Directional records of the full null series at a physical puncture

Use R2243 (N2)–(N5) and N119, with axial reciprocal coordinates \(X=y/t\), \(Y=1/(ty)\), \(a=1/Y\), \(b=1/X\). The two series are \(A_+(X)=A(X)\), \(A_-(X)=\overline{A(\bar X)}\). These are the two actual quadratures, continued with the same plane and no correction. For \(\sigma=\pm1\) set
\[
 P_\sigma(X)=\log^+\max_{0\le v\le1}|A_\sigma(vX)|.
\]
At every joint zero with \(s=|X|\ge2,\ |a|\ge 8\) one has
\[
   -\sigma k\Im a/2\ \le\
      P_\sigma(X)+C\{1+\sqrt{s|a|}+\log(s|a|)\}.                 \tag{1}
\]
Only the segment to \(X\) is used. No bound on the order at the puncture enters.

For a second assertion let \(r\to\infty\), fix any ray \(\zeta\) of modulus one (it may vary with \(r\)) and take \(r^{3/4}\le r_0\le r\). Suppose \(M=M(r)\) dominates all powers of \(r\) and bounds all \(|a|\) on a chosen family of joint roots over \([r_0,r]\zeta\). For each \(s\) let \(E_s\) be its \(a\) values of modulus at least 8. Denote
\[
 P_\sigma^0=\max\left(P_\sigma(r_0\zeta),\ 
               \sup_{r_0\le s\le r,\ E_s=\emptyset}P_\sigma(s\zeta)\right).
\]
Then
\[
 \frac k2\sup_{s,a\in E_s}(-\sigma\Im a)_+
 \le P_\sigma(r\zeta)+o(M)
 \le \max\left(P_\sigma^0,\ \frac k2\sup_{s:E_s\ne\emptyset}
                \inf_{a\in E_s}(-\sigma\Im a)_+\right)+o(M).       \tag{2}
\]
All suprema of empty sets of nonnegative numbers in these formulas count as zero. In particular, on a real ray with conjugation-invariant fibers, wherever the values at initial and empty fibers cost \(o(M)\), every such root has \(|\Im a|=o(M)\). This concerns the projection of a specified family. It does not assume any continuation of its real arcs past a singular point. The little-oh estimates are uniform in the indicated rays and families for fixed physical data.

## Ray norms

Fix \(X\), suppress the sign of \(A\), and put \(q=\sigma kt,\ \eta=Y/X\), so \(|q|=k\sqrt{|a|/s}\), \(|\eta|=1/(s|a|)\). For a series \(f\) of initial degree at least \(m\), define
\[
 \|f\|_m=\sup_{0<v\le1} v^{-m}|f(vX)|.
\]
On these series the inverse-degree factor \(1/(n-c)\) with real \(c<m\) has norm at most \(1/(m-c)\) by integration on the segment. Put \(D=\max(1,\max_{|w|\le2}|A(w)|,\exp P_\sigma(X))\). For the high-degree cutoff at \(m\) we have
\[
                \|A_{\ge m}\|_m\le C D(2s)^m.                       \tag{3}
\]
Indeed for \(v\le1/s\) use the coefficient estimates on the disk of radius 2. For larger \(v\) bound the whole function and the deleted monomials separately after multiplying by \(v^{-m}\).

The angular factor at index \(j\le n\), before \(\eta^j\), has norm at most one on degrees with \(m\ge j\): it is
\[
   C_j\prod_{h=0}^{j-1}(1+1/(2(n-h)-1)),
\]
whose norm is bounded by its value at \(n=m\). The radial factor of index \(l\le n\) before \(e^{iq}(-iq)^l/l!\) is \(\prod_{h<l}(1-h/(2n-h))\), of norm at most \(2^l\) if \(m\ge l\). Here \(C_j=4^{-j}\binom{2j}j\). Apply (3) with \(m=\max(j,l)\). The joint sum on the left in (N5), or its mate, has modulus at most
\[
 C D e^{|q|}\sum_{j,l\ge0}(2s|\eta|)^j(4s|q|)^l/l!
 \le C D\exp(C s|q|).
\]
These estimates can first be made for Taylor polynomials, passing to the limit by uniform convergence on compact disks. The term from the actual plane has modulus \(|t|\exp(-\sigma k\Im(a+1/X)/2)\), proving (1).

## Large records on a ray

The first inequality in (2) follows at once. To prove the other, assume along some sequence that \(P_\sigma(r\zeta)\) exceeds the maximum on the right by at least \(\delta M\), \(\delta>0\). Choose \(N=\lfloor M/\sqrt r\rfloor\). Maximize \(|A_\sigma(s\zeta)|s^{-N}\) on \(1\le s\le r\). The maximizing \(X=s\zeta\) has
\[
 \log |A_\sigma(X)|\ge P_\sigma(r\zeta)-N\log r,\quad s>r_0,\quad E_s\ne\emptyset
\]
since the fixed unit disk costs \(O(1)\), and \(N\log r=o(M)\). For \(v\ge1/s\), \(v^{-N}|A_\sigma(vX)|\le |A_\sigma(X)|\). Using the deleted low coefficients and the disk of radius 2 on the shorter segment as in (3) gives
\[
 \| (A_\sigma)_{\ge N}\|_N \le |A_\sigma(X)|+C_0(2s)^N,
 \quad \exp P_\sigma(X)\le s^N |A_\sigma(X)|.
\]
Here \(C_0\) depends only on the coefficients. In particular the first norm is at most \((1+o(1))|A_\sigma(X)|\).

For any \(a\in E_s\), the joint sum has value
\[
                       A_\sigma(X)+o(|A_\sigma(X)|).                 \tag{4}
\]
We detail the high-index estimates because the norm is only along one ray. Degrees \(n<N\) contribute \(O(C_0(2s)^N e^{2|q|})\), using the entrywise raw radial bound and bounded angular sum. This is negligible. On \(n\ge N\), expand the radial multiplier in powers of \(q\), including the exponential. Terms through degree \(2\lfloor N/4\rfloor\) have the form
\[
       \sum_{l=0}^{\lfloor N/4\rfloor}
       \frac{q^{2l}}{2^l l!\prod_{h=1}^l(2n-2h+1)}
\]
by the radial equation. The difference from 1 in \(N\)-norm is \(O(\exp(C|q|^2/N)-1)=o(1)\). The angular terms through index \(N\) also differ from 1 by \(O(|\eta|)\) in this norm.

For the remaining terms, first consider raw radial polynomial indices \(l\le N\) coupled with angular indices \(j\le N\), and Taylor expansion index \(h\) of the exponential. The omitted orders \(l+h>2\lfloor N/4\rfloor\) cost at most \(C\sum_{p>2\lfloor N/4\rfloor}(3|q|)^p/p!\) in that norm. If \(j>N\) or \(l>N\), use (3) on the actual series with \(m=\max(j,l)\), and the full exponential. Relative to \(|A_\sigma(X)|\) the bound is
\[
 C s^N e^{|q|}
  \sum_{\max(j,l)>N}(2/|a|)^j(4s|q|)^l/l!.
\]
For \(l>N\) this is negligible since \(s|q|\le C\sqrt{rM}\), \(N\asymp M/\sqrt r\), and \(\log M/\log r\to\infty\). For \(j>N,\ l\le N\), the factor \(s^N\) would be too costly at fixed \(|a|\). In (3) on this tail we can instead use
\[
              \|A_{\ge j}\|_j\le s^j |A_\sigma(X)|+C_0(2s)^j .
\]
Indeed \(v^{-j}|A_\sigma(vX)|\le s^{j-N}|A_\sigma(X)|\) on \(v\ge1/s\) by the maximizing choice, and the coefficient estimates are unchanged. Thus the angular tail costs at most \(C\exp(C s|q|)\sum_{j>N}(2/|a|)^j=o(1)\) relative to \(|A_\sigma(X)|\). This proves (4) without truncating either physical determination.

Taking logarithms in (4) and the actual equation gives \(\log |A_\sigma(X)|=-\sigma k\Im a/2+o(M)\) uniformly for **all** \(a\in E_s\), contradicting the selected gap. This proves (2).

## A strict test of the double-oval model in NEG-F1

Take \(g(X)=X\exp(-e^X)\), \(g(X)g(Y)=c>0\) and \(A_{\rm mod}=\exp(\exp(2e^X))\). At \(X=R+i\pi\), the inverse branch of \(g\) at zero gives
\[
 a=\frac{X}{ce}\exp(e^R)+O(1).
\]
Hence \(|\Im a|\sim \pi\exp(e^R)/(ce)\). On the entire segment \(vX,\ 0\le v\le1\), \(\Re e^{vX}\le e^{R/2}\) by the sign of \(\cos(\pi v)\). Thus \(P_-(X)\le\exp(2e^{R/2})\). The right side of (1) is \(o(|\Im a|)\). This excludes even a single such curve with that specified model series, although the maximum-point and circular-mass constraints are compatible with it. This uses the precise plane term. For a mixed incoming field an additional entire term enters before taking the logarithm. The estimate does not prescribe which null series can accompany an arbitrary divisor and does not imply single-wall uniqueness.
