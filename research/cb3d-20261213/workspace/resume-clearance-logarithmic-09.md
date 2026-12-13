# A near-cubic volume bound from one-dimensional complex zeros

For a distinct physical matching pair, let \(E,W,M(s)\) have the same definitions as in [the quantitative clearance theorem](resume-clearance-doubling-09.md). Write
\[
       m=M(2r)/M(8r),\qquad t=kr,\qquad
       \delta=|W\cap B_{8r}(x)|/r^3,\qquad S=1+t+\log(1/m).
\]
Suppose \(m>0\) and \(B_r(x)\) meets the complement of \(E\). Absolute constants give
\[
 \boxed{\qquad \delta\ \ge\ \frac{c}{[S\log(2+S)]^3}.\qquad}        \tag{1}
\]
In particular the actual field mass on the inner ball satisfies
\[
       m\ \le\ C\exp\!\left[Ckr-
         \frac{c\,\delta^{-1/3}}{\log(2+\delta^{-1/3})}\right].
                                                                        \tag{2}
\]
The estimates apply at every scale, including \(kr\to0\). The only physical estimate required is the source inequality on the complete walls, including when the two actual fields differ in bounded common fluid components. Compared with the preceding sixth-power result, the use of an analytic function on each horizontal ray avoids a cover by exponentially many small spatial balls.

## Initial replacement and a derivative at the center

We record the inherited estimates with their domains. Work at unit scale with jointly normalized \(L^2(B_8)\) mass, \(A=\delta^{-1/3}\), and choose the same real quadrature on both sides at a point of \(B_2\) where one has magnitude at least \(cm\). The case \(\delta=0\) is excluded by the zero-source and unique continuation argument in the preceding theorem. A four-dimensional harmonic replacement \(H_{i,s}\) on \(B_s^4\) has boundary data \(g_i(y,\eta)=e^{t\eta}u_i(y)\), where \(u_i\) is that quadrature zero extended through its own solid. The lifted positive-source bounds give its approximation error
\[
       \|g_i-H_{i,s}\|_{\infty,B_s^4}
              \le e^{st}\sup_{B_s^3}(2|w_i|+|w_{3-i}|),
       \qquad w_i=\mathbf 1_{W_i}u_i.                                \tag{3}
\]
If \(|W\cap B_R^3|\le b,\ B_R^3\subset B_7^3,\ t b_0 b^{1/3}\le1\), the four-dimensional mean inequality on successive overlapping radii gives
\[
      \sup_{B_{R-h}^3}|w_i|\le C e^{Ct-c h b^{-1/3}}.               \tag{4}
\]
Here \(b_0\) is an absolute constant. The proof of (3) and (4), including the factor \(e^{Ct}\) from the normalized physical \(L^2\) bound, appears in the preceding note. The two zero-extended fields differ only by \(w_1-w_2\).

Let \(N=\lceil C_0 S\rceil\) and suppose
\[
                         A\ge C_1N\log(2+N).                        \tag{5}
\]
Then \(t b_0/A\le1\). Equations (3),(4) with \(s=6,R=7\) give initial error \(\epsilon_{-1}=C e^{Ct-cA}\). Both \(H_{i,6}\) have magnitude at least \(c'm\) at the same real point in \(B_2\). Their sup norms on \(B_6^4\) are at most \(C e^{Ct}\). On the horizontal ray from the origin to that point, the harmonic power series on \(B_4^4\) has coefficients bounded by \(C e^{Ct}(j+1)^3 4^{-j}\); this follows by expanding the four-dimensional Poisson kernel. A tail after \(N\) of at most \(c'm/2\) gives, on each side, an order \(0\le j_i\le N\) and a horizontal unit vector \(e_i\) such that
\[
            |\partial_{e_i}^{j_i}H_{i,6}(0,0)|/j_i!\ge e^{-C N}.    \tag{6}
\]

Use \(R_0=3/2,\ h_n=2^{-n-3},\ s_n=R_n-h_n/2,\ R_{n+1}=R_n-h_n\), so \(R_\infty=5/4\). Let \(\delta_n=\delta^{2^n}\). Assuming \(|W\cap B_{R_n}^3|\le\delta_n\), equations (3),(4) give errors for both replacements and chamber amplitudes bounded by
\[
                 \epsilon_n=C e^{Ct-c\,2^{-n}A^{2^n}}.               \tag{7}
\]
On \(B_{R_{n+1}}^4\), the difference of consecutive harmonic replacements has every normalized directional derivative of order at most \(N\) bounded by \((C2^n)^{N+1}(\epsilon_{n-1}+\epsilon_n)\), by the harmonic expansion on radius \(h_n/2\). Here \(s_{-1}=6\). The sum of these errors is less than half the right side of (6) already when \(A\ge C N\) with large \(C\). Indeed \(2^{-n}A^{2^n}\ge A4^n\) for \(A\ge8\). Thus (6), with a changed constant, holds at the origin for \(H_{i,s_n}\) at all available stages.

## A real good point close to the center

At each such stage and on each side there exists \(y_{i,n}\) in the horizontal ball of radius \(a_n=h_n/64\) about the origin with
\[
              |H_{i,s_n}(y_{i,n},0)|\ge e^{-C N(n+1)} .            \tag{8}
\]
Here it matters that \(y_{i,n}\) is real. On the horizontal line in (6), write \(F(z)=H_{i,s_n}(z e_i,0)\) by analytic continuation. The real harmonic expansion from radius one gives \(F\) holomorphic and bounded by \(C e^{Ct}\) on \(|z|\le 1/2\). For a fixed sufficiently large integer \(L=\lceil C_2N\rceil\), let \(T_L\) be its Taylor polynomial of degree \(L\) at zero. For any degree-\(L\) polynomial \(p\) on \([-1,1]\), the magnitude of every coefficient is at most \(4^{L+1}\sup_{[-1,1]}|p|\). Expand \(p(\cos\theta)\) in its finite cosine series; its coefficients are bounded by twice this sup norm, and the sums of absolute monomial coefficients of the Chebyshev polynomials are bounded by \((1+\sqrt2)^\ell\) by their recurrence. From (6) applied to \(T_L(a_n z)\),
\[
    \sup_{[-a_n,a_n]}|T_L|\ \ge\ 4^{-L-1} e^{-CN}a_n^N .
\]
The uniform Taylor tail there is at most \(C e^{Ct}(2a_n)^{L+1}\). It is less than half the displayed lower bound if \(C_2\) is large: \(a_n\le1/512\), \(N\ge C_0t\), and \(8^{L+1}a_n^{L+1-N}\le8^{L+1}(1/512)^{L+1-N}\). This proves (8).

## Zeros on a real radius inside a complex disk

Suppose \(F\) is holomorphic near the closed unit disk, \(\sup |F|\le B,\ |F(0)|\ge b>0\), and set \(\mathcal L=1+\log(B/b)\). For \(0<g<1/16\), if \(\log(B/\epsilon)\ge C\mathcal L/g\), then
\[
 \left|\{s\in[-1+4g,1-4g]:\ |F(s)|\le\epsilon\}\right|
       \le C\exp\!\left[-\frac{c g}{\mathcal L}
                                 \log(B/\epsilon)\right].           \tag{9}
\]
Jensen's formula bounds the number \(q\) of zeros in \(|z|\le1-2g\), counted with multiplicity, by \(\mathcal L/[-\log(1-2g)]\le C\mathcal L/g\). Divide out their unit-disk Blaschke factors. The resulting \(G\) has modulus at most \(B\) on the unit disk, is zero-free in \(|z|<1-2g\), and satisfies \(|G(0)|\ge b\). Harnack's inequality for \(\log(B/|G|)\) on that smaller disk gives \(|G|\ge B e^{-C\mathcal L/g}\) in \(|z|\le1-4g\). Each factor of the Blaschke product has modulus at least \(|z-a_j|/2\) there. Thus \(|F|\le\epsilon\) implies
\[
                  \prod_{j=1}^q |s-a_j|
                     \le 2^q \exp[-\tfrac12\log(B/\epsilon)]
\]
if the threshold constant is chosen large enough. If \(q=0\), the sublevel is empty. The sublevel set \(|p|\le u\) for a monic complex polynomial of degree \(q\ge1\) has real length at most \(C u^{1/q}\). To verify it, select \(q+1\) ordered real sublevel points at separation at least \(\ell/[2(q+1)]\), where \(\ell\) is its positive measure on the indicated interval. Their divided difference is the leading coefficient \(1\), and its modulus is at most \(u[2(q+1)/\ell]^q 2^q/q!\). This proves the bound with an absolute constant. Applying it to the product and using the upper bound on \(q\) proves (9). Jensen's formula with boundary zeros is obtained by a radius limit.

## Spatial sublevel and iteration

Fix \(i,n\) and write \(y_*=y_{i,n}\), \(a=a_n\). On any horizontal real unit ray \(e\) from \(y_*\), consider \(F_e(z)=H_{i,s_n}(y_*+ze,0)\). Its Taylor expansion defines a holomorphic function for \(|z|<s_n-a\). Its coefficients there are bounded by \(C e^{Ct}(j+1)^3(s_n-a)^{-j}\), by the Poisson estimate on concentric balls inside \(B_{s_n}^4\) and taking their radii up to \(s_n-a\). Thus on the complex disk of radius \(R'=s_n-a-h_n/16\) it is bounded by \(B=C e^{Ct}h_n^{-4}\). At its center (8) gives a lower value \(b=e^{-C N(n+1)}\). In particular \(\mathcal L\le C N(n+1)\). All the real endpoints needed to reach \(B_{R_{n+1}}^3\) have \(|z|\le R_{n+1}+a\), which after division by \(R'\) is at most \(1-4g\) for \(g=h_n/100\). This follows from \(R'-(R_{n+1}+a)=7h_n/16-2a\) and \(R'\le3/2\).

On \(W_i\cap B_{R_{n+1}}^3\) the true \(u_i\) equals \(w_i\), so \(|H_{i,s_n}(y,0)|\le2\epsilon_n\) by (7). On the radial disk, \(\log[B/(2\epsilon_n)]\ge c\,2^{-n}A^{2^n}\), after increasing \(C_1\) in (5). This meets the threshold \(C\mathcal L/g\) at every stage, since \(A\ge C N\) and \(2^{-n}A^{2^n}\) grows faster than \((n+1)2^n A\) up to a fixed factor. Apply (9) and integrate in real polar coordinates centered at \(y_*\). The radial variable and \(R'\) are bounded by absolute constants, so the area weight in the volume integral stays bounded. Summing the two sides gives
\[
       |W\cap B_{R_{n+1}}^3|
       \le C\exp\!\left[-\,\frac{c\,4^{-n}A^{2^n}}{N(n+1)}\right]
       \le \delta_{n+1}.                                          \tag{10}
\]
For the last inequality \(4^{-n}A^{2^n}/(n+1)\ge A2^n\) for \(A\ge16\), while \(\log(1/\delta_{n+1})=6\cdot2^n\log A\). Condition (5) makes \(cA/N\ge 6\log A+C\) for all \(A\) above its threshold. This closes the induction at the same fixed physical index. The openness of \(W\) gives \(W\cap B_{5/4}^3=\varnothing\). The zero extensions are now both free on that ball by (3) of the preceding theorem, and coincide. The persistent derivative (6) identifies a nonzero germ at the center of their common harmonic lift; the replacements converge uniformly there by (7), hence converge in derivatives on any smaller ball. A nonzero analytic field excludes open material. By closure from the solid interior it excludes the walls as well. The resulting joint-fluid ball belongs to \(E\), since every other joint-fluid component lies in \(W\). This excludes the bad ball under (5).

Taking the contrapositive proves (1). If \(A>1\) and \(S\log(2+S)\ge cA\), then \(S\ge c'A/\log(2+A)\), either directly when \(S\ge A\) or by bounding \(\log(2+S)\) by \(\log(2+A)\). This and the trivial bounded-\(A\) case give (2). At a fixed boundary germ of finite Taylor order \(q\) the density in equation (12) of the preceding note consequently improves to \(c/[(1+q)\log(2+q)]^3\). These bounds allow a positive-volume chamber of size comparable to the wavelength and do not settle unrestricted single-plane obstacle uniqueness. This finding is **AUDIT_FINDING_ONLY / NOT_LEAN_FORMALIZED**.
