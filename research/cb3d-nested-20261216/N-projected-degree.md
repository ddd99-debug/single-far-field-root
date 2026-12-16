# N272. Simplicity over every controlled high point, with no condition on other prices

Work on a fixed finite list of actual toroidal cusps as in NTW40-shear, including comparison *within* any one cusp. We use the conclusion of that note, so this argument depends in particular on N270. The assertion here changes the quantifier on the second point in the product estimate. There is no assertion for an unbounded list of prior marks or outside the isolated-pair alternative.

Take the exterior price $T$ of NTW40-unwrapped (3). Fix $C\ge 1$. Choose $R_*$ large enough depending on $C$ and the list, and avoiding the discrete simultaneous zeros of $D(q,e)$ on $|q|=R_*$. For every sufficiently high point $P$ in the list with
\[
                        t=|a(P)|,\qquad T(P)\le Ct ,
\]
the preimage of $b(P)$ in all these cusps with $|a|\ge R_*$ consists of $P$ alone, with local degree one. In particular this holds over an open neighborhood of $P$ on taking $t$ sufficiently large. The projection to $b=c-e$ is used here, not the projection to a logarithmic covering, and not its joint projection with $a$.

## 1. The controlled path from the specified point

As in NTW40-barrier §3 we can continue from the given $P$ along actual points with $t$ tending to infinity, $b$ tending to zero, and $T\le C' t$ throughout, where $C'$ is a fixed multiple of $C+1$. Indeed start at height $s$ with $T\le (C+1)s$. On running to height $2s$ before $s/2$, clip at $(C+1)s$ (increase $C+1$ to at least $2$ and take $L\ge1$). The probability that the clipped price exceeds $2(C+1)s$ before those exits tends to zero uniformly by NTW40-unwrapped §§2–3 and N152. The probability of the required upper exit without price stopping is $1/2$. On a successful segment the price is at most $4(C+1)$ times the height. Iterate from the upper exit. These are existence choices, with no assertion about an infinite event of positive probability. At regular points the projected $b$ motion avoids every critical value from the list almost surely, as these are countable and polar. It suffices to prove uniqueness for initial regular values. Distinct points, and any nontrivial degree of the $b$ map at the initial point, persist as multiple distinct points over nearby regular values, with arbitrarily small perturbation of the first height and price. We allow slack on the initial constants and use an ordinary exclusion at the lower circle.

## 2. No exit at the lower circle

For completeness one does not need enlarged charts to exclude another point of modulus $R_*$ over any sufficiently high point of price at most $C't$. Use (1)–(3), (5) of NTW40-unwrapped in the exterior chart. By the root value at the high point and the derivative tests,
\[
          \log^+ \max_h |G_{1,h}(q,c)|
              \ \le\ C_1 t+o_{R_*}(t)
                   \qquad (|q|=R_*) .
\]
Indeed the path from the high root in the annulus can have length $O(t)$ and the off-plateau term for $|q|\le t$ is $o(t)$ even if the actual price is small. The leading constant $C_1$ depends on $C'$ and the original price constants, not the fixed $R_*$. At a second point on this circle $G_2$ has its own bounded root value, and $G_2-G_1=\chi D$ in the common chart. The positive lower bound on the vector $D$ on this fixed circle for small $b$ thus gives
\[
                    \log(1+|\chi|)\le C_1t+o_{R_*}(t).
\]
Adding $\chi D_q$ in the price tests gives $T_2\le C_2 t$ with $C_2\ge C'$ independent of $R_*$. Here and below use the short derivative bound $C_3\exp(C_3\sqrt{|q|})$ and monotonicity of the test weight. At a test price $C_2t$ the additional short cost on the plateau, and up to twice its radius, is absorbed by increasing $C_2$ by a fixed factor. Beyond twice the radius the off-plateau growth absorbs the square-root term uniformly. Choose $R_*$ above the product threshold and $C_0 C_2+1$, where $C_0$ is the product constant of NTW40-shear (1). The product then contradicts $R_* t\le C_0 C_2 t$. This proves the ordinary exclusion with constants chosen in noncircular order.

## 3. Continuation of an arbitrary high partner

Suppose there is a second point above the regular starting value in the stated range. Along the projected path of §1 continue this point using its actual inverse. It cannot reach the lower circle by §2. On any finite time interval $b$ lies in a compact subset of a small punctured disk. At heights at least $R_*$ the corresponding $(x,y)$ then lie in a compact subset of $(\mathbb C^*)^2$ including the formally possible $x=1$. NMQ-3 and N152 give compactness on the normalization, with no point over $x=1$. The cusp cannot reach its outer edge by the smallness of $b$, uniform at these heights. The inverse therefore continues, by local inversion and compactness, along each finite segment. The points cannot merge by the regular-value choice.

On this continued pair the shear difference $\chi$ is fixed. Both heights are exterior and changing the first exterior coordinate winds the ratio by no additional turns, since $x$ stays close to $1$. The common $b$ turns add the same normalized shear, as in NTW40-unwrapped (2). Hence throughout the path $T_2\le C_2t$ once $t$ is sufficiently large depending on the **initial finite** $\chi$, by the same derivative test. The product at that time gives $R_* t\le C_0 C_2 t$ again. The contradiction proves the claim, including the initial regular-value reduction.

One can also exclude every other ordinary point on a preassigned compact set away from the two foci and the short zeros by using the enlarged price of NTW40-barrier throughout. That stronger price is unnecessary for the high-to-high conclusion here. The argument does not by itself prove impossibility of a cusp with simple projected high arms. The infinite valence of NPH-2 is in the other coordinate.
