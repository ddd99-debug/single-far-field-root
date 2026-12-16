# NEN45-5. Strict gap growth and the full monomial cusp spectrum

The integer-power conclusion of NEN45-2 extends to any positive integers $l<m$. Suppose the two real traces $a,b$ on that same spectrum with no derivative atoms have polynomial local norm growth as there and
\[
                           a^m=b^l .
\]
Then both are constant. This includes common compositions and any admissible real signs at the cusp. We supply a stronger gap calculation for the conical zeros.

## 1. Strict decrease of the phase derivative

Use the notation of NEN45-2 §§2–3, including $d=\tanh T$, $K,\alpha,L,\theta$. The phase satisfies
\[
        \theta''(\lambda)<0\quad\text{for}\quad \lambda T\ge3\pi/4 .
\]
If $T\ge 3\pi/2$ this holds for every $\lambda>0$. Write $N,D$ for the positive measures on pairs $(v,w)\in(0,2\pi)^2$ with common density
$e^{-\lambda(v+w)}|K(v)K(w)|$ multiplied respectively by
$(v-w)\sin(\alpha(w)-\alpha(v))$ and $\cos(\alpha(v)-\alpha(w))$. Denote normalized means by $\mathbb E_N,\mathbb E_D$. The log derivative of (1) there is $\mathbb E_D(v+w)-\mathbb E_N(v+w)$. We prove strict negativity directly.

### Frequencies at least one, $\lambda T\ge3\pi/4$

Use the independent gamma variables $V=\lambda v,W=\lambda w$ of shape $1/2$, unit rate, and $M(v),S$ from NEN45-2 §2 at this rate. We show
\[
        \mathbb E_D(V+W)<1.9<\mathbb E_N(V+W) .
\]
Write $s=V+W$, exponential of mean one under the baseline gamma product. Conditionally on $s$, the mean of $(V-W)^2$ is $s^2/2$, by the beta integral. The $D$ weight relative to that product is proportional to $M(v)M(w)\cos(\alpha(v)-\alpha(w))$. For $s\le1.9$ this weight without the constant is at least $.78$. Indeed $1/(4\lambda^2\sinh^2 T)<.046$, $1/(4\lambda d)<.275$ using $\lambda\ge1$ and $\lambda T\ge3\pi/4$, so the product bound is $(1+.046s^2)^{-1/2}\cos(.275s)$. The negative contribution to the centered first moment in absolute value is at least $.78(.9+e^{-1.9})>.81$. On $v,w\le\pi$ the positive contribution is at most $(\pi/2)e^{-1.9}<.236$. For one large variable use $\mathbb EM<1.32$, $\mathbb E(VM)<.88$ from the same bounds as NEN45-2, and
\[
 \mathbb E[M;v>\pi]<.058,\qquad
 \mathbb E[(V-1.9)M;v>\pi]<.143.
\]
Indeed the one-variable integrated density on $[\pi,2\pi]$ is bounded by $\sqrt\lambda\, e^{-\lambda v}/\sqrt{2\pi-v}$. In either integral the bound including the possible factor decreases with $\lambda\ge1$, since $1/2+v/(v-1.9)-v<0$ for $v\ge\pi$. At rate one split at $3\pi/2$ as in NEN45-2. The remaining positive contribution is at most $2(.143\cdot1.32+.058\cdot.88)<.49$, as required.

The $N$ weight is proportional to $(V-W)^2 M(v)M(w)S$. On $s\le1.9$ the product $M(v)M(w)S$ is at most $1.1$: $S\le1$ and $\sin x/x\ge1-x^2/6$ gives $(1-s^2/24)^{-1/2}<1.1$. Thus the negative part costs at most
$1.1\int_0^{1.9}(1.9-s)s^2e^{-s}\,ds/2<.207$.
On $s\le6$ the product is bounded below by
\[
          (1+.046s^2)^{-3/2}\,\operatorname{sinc}(.275s)
\]
by the derivative formula for $\alpha$ and the two bounds above. On the eight successive half-unit intervals from 2 to 6 the lower bounds $.63,.52,.43,.35,.28,.22,.17,.13$ follow by evaluating at the right endpoints. Multiplication by $(s-1.9)s^2e^{-s}/2$ and integration gives $>.30$, since a primitive with minus sign is $e^{-s}(s^3+1.1s^2+2.2s+2.2)/2$. This proves the second strict inequality.

### Smaller frequencies

At $d=1$ use the alternating gamma expansion of NEN45-2:
\[
 -\theta_\infty''(\lambda)
     =16\lambda\sum_{j\ge1}(-1)^{j-1}j/(j^2+4\lambda^2)^2 .
\]
For $0<\lambda\le1$ the first pair is positive and decreases in $4\lambda^2$, as do the subsequent pairs. This follows by differentiation, using $1/(1+4)^2>2/(4+4)^2$ and monotonicity in $j$ from 2 on. Put $R=-\theta_\infty''/\theta_\infty'$. From (3) there and these lower sums:
\[
 R>.49\lambda\quad(0<\lambda\le .75),\qquad
 R>.8\quad(.75\le\lambda\le .9),\qquad
 R>1.1\quad(.9\le\lambda\le1).
\]
The first bound uses the first pair only, the second two pairs, the last three pairs, with lower interval endpoint for the prefactor and the upper endpoint in each pair. For $\lambda T\ge3\pi/4$, the measures at $d$ after normalization compare with the infinite-$T$ measures by factors $d^{\pm3}$ as in (2) there. Also $\mathbb E_{D,\infty}(v+w)\le2\sqrt2\pi$ by $\Re K\ge|K|/\sqrt2$ and the tilted symmetric absolute density of mean at most $\pi$. Thus it suffices that $R>2\sqrt2\pi(d^{-6}-1)$. On the three intervals the right sides are respectively at most $2\sqrt2\pi\cdot13 e^{-3\pi/(2\lambda)}$, $.60$, and $1.03$, implying strictness.

If $T\ge3\pi/2$, to include also $0<\lambda T<3\pi/4$ compare the two normalized expectations with those at $d=1$ starting at $\lambda=0$, where their differences vanish by reflection. Their derivatives are negative variances. By normalized density comparison the variances compare by the same factors $d^{\pm3}$ (take the infimum over centers of the second moment). Each variance is at most $4\pi^2$ by support. Thus the error in the difference of expectations is at most $8\pi^2(d^{-3}-1)\lambda<.05\lambda$, which is smaller than $R$ here. This proves the extra claim for low frequencies; the case $\lambda\ge1$ already satisfies the product threshold.

## 2. Reduction of the two traces

If needed divide the exponents by their gcd after choosing a sign: when the gcd is even, $a^{m/g}=\pm b^{l/g}$ can in principle have both signs on measurable pieces. We do not need a sign choice at this step. The compact group argument of NEN45-2 §1 still applies with the closed algebraic relation carried by both functions. For the determinant estimate replace it with
\[
       \|l a\,\Delta b-m b\,\Delta a\|_2=o(\|\Delta(a,b)\|_2).
\]
Indeed away from the origin the real algebraic locus is smooth and the indicated covector annihilates its tangent. The scalar quotient by $|\Delta(a,b)|$, taken as zero at ties, tends to zero in measure by translation continuity and the same annihilation on compact regular sets, with the origin controlled directly by the vanishing covector. Its absolute value is bounded by $C|(a,b)|$ in $L^4$, so it tends to zero in $L^4$. Use the pair-sum estimate for the other factor. No inverse powers of $a$ occur. If the nonconstant coefficient directions are collinear, the intersection of any affine line with $a^m=b^l$ is finite since $m>l$. Apply the finite-values argument there. Otherwise the same two independent fixed coefficient directions and the sum uniqueness give the finite support result: in the derivative identities replace $m$ there by $m/l$.

The finite pair consists of Laurent polynomials in a free basis of the additive group generated by the finitely many frequencies. The time orbit is dense, so the identity holds in the Laurent ring. Unique factorization, including the monomial units, gives $a=C F^{l_0}, b=C' F^{m_0}$ for reduced exponents $l_0<m_0$, nonzero constants and a common Laurent polynomial $F$. One can take $F$ real on the orbit since an integer combination of $l_0,m_0$ gives one, so it is proportional to a quotient of powers of $a,b$. If $l_0=1$, NEN45-2 applies. Otherwise take the two highest terms of this nonconstant real $F$, of frequencies $\alpha>\beta\ge-\alpha$, $\alpha>0$. The two largest frequencies in each power are $l_0\alpha,l_0\alpha-\Delta$ and $m_0\alpha,m_0\alpha-\Delta$ with $\Delta=\alpha-\beta>0$, by uniqueness of the top two products. Both smaller frequencies are nonnegative. The phase formula forces
\[
 \theta(l_0\alpha)-\theta(l_0\alpha-\Delta)
      =\theta(m_0\alpha)-\theta(m_0\alpha-\Delta)
\]
because each side belongs to $(0,\pi/4)$. Strict concavity proved above excludes this when all four are positive, and also when $T\ge3\pi/2$. If one frequency is zero and $T<3\pi/2$, all positive zeros exceed $1/2$. The first increment is then greater than $\pi/8$ and the second is smaller by the same phase bound in NEN45-2. This finishes the proof.
