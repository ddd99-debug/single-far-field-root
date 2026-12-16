# NVC46-12. Necessary quantitative flattening of the true return on whole complex disks

Under the hypotheses of NVC46-11 (including a convergent regular curved compact companion) an infinite same-side return has the following stronger necessary property. Write
\[
       L_p=\phi(p)-p,\qquad
       m_p(r)=\max_{|z|\le r}|\phi(p+z)-\phi(p)|
\]
on the fixed log strip from NVC46-7. For every sufficiently small fixed $r>0$,
\[
         \limsup_{p\to-\infty}
          \frac{\log^+\log^+(1/m_p(r))}{L_p}\ \ge\ 1/10 .            \tag{1}
\]
Interpret the numerator as zero where $m_p(r)\ge e^{-1}$. Thus for each $0<\eta<1/10$ there must be arbitrarily late **whole disks** of that radius where the return oscillation is less than $\exp(-(y/x)^\eta)$. There is no uniform bounded-valence assumption in this implication. The proof uses all the oriented real inverse positions of the actual root.

Suppose instead for some $0<\eta<1/10$,
\[
                m_p(r)\ge\exp(-C e^{\eta L_p})                      \tag{2}
\]
eventually. Take $10r$ inside the fixed uniform strip so $\phi(p+z)-\phi(p)$ is uniformly bounded there. By NVC46-9 the nonexponential selection needed in NVC46-11 applies irrespective of folds. Use all the same notation for the actual inverses, normalized coordinates and equations (3)–(5) of NVC46-11.

## 1. How much of a real segment can a small image cover?

For a cell $[p,p+r]$ put $d_p=e^{-L_p}$. The number of real preimages of one level and the number of critical points in this cell are bounded by $C_1 d_p^{-\eta}$. For the first statement consider levels met there. The absolute value of $\phi-\text{level}$ is at least $m_p(r)/2$ at some point of the disk of radius $r$, by comparison with the center. Jensen in a disk about this point of radius $4r$ bounds the number within $2r$ by the claimed estimate. For the derivative use the line integral to a point attaining the maximum to find a derivative of modulus at least $m_p(r)/r$ in that disk, and then apply the same argument with Cauchy's derivative bound.

If an interval of length $h$ in the cell has image of real diameter at most $b<1/2$, then
\[
                         h\le C_2 \exp(-c d_p^\eta\log(1/b)).        \tag{3}
\]
Indeed take $N\ge2$ equally spaced nodes there and subtract the value at one node. Interpolating at these nodes gives on $|z-p|\le r$ a polynomial of modulus at most $b(C_3 r/h)^N$ by the Lagrange formula. The denominators for the $j$-th node are $(h/(N-1))^{N-1}j!(N-1-j)!$ for $0\le j<N$. The remainder from the Cauchy circle of radius $6r$ is at most $C_4(2/5)^N$ by the product of the node factors. The function after subtraction has sup at least $m_p(r)/2$. With $N=\lceil C_5 d_p^{-\eta}\rceil$ sufficiently large the remainder is bounded by $m_p(r)/4$ using (2). Solving for $h$ gives (3).

## 2. A logarithmic modulus for the oriented error

On any fixed real window write $\mathcal L_b$ for the continuous functions having bounded sup and modulus of continuity at most a constant times
$(1+\log(1/\delta))^{-b}$ at distances $0<\delta<1/2$. Use the sum of sup and least such constant as norm. On a fixed localization circle we use the analogous norm with circular distance. For $b>1$ the Hilbert transform on this circle maps $\mathcal L_b$ to $\mathcal L_{b-1}$. Subtract the pole value; up to distance $2\delta$ integrate the modulus divided by distance, and beyond that use the difference of the kernels and the modulus of the subtracted value. The latter costs at most the modulus times $C\log(1/\delta)$. This also proves the same estimate for the commutator with multiplication by a function in $\mathcal L_b$ applied to a bounded function, directly by its kernel $(A(x)-A(y))\cot((x-y)/2)$.

Choose $0<\sigma<1/2$ sufficiently close to $1/2$ that $\sigma/\eta-1>4$, then fix $4<b_0<\sigma/\eta-1$. All the kernel errors $E_{j,n}(t,\delta)$ in (5) of NVC46-11 may be taken uniformly $C^\sigma$ in the two independent variables. Indeed NVC46-10 §1 with independent lower endpoint gives exactly the estimates through exponent $1/2$ on the arcsine term, on the lower cutoff by $L^2$ in the scaled physical measure, and on the moving log term by choosing the incoming $L^{p_0/j}$ exponent large. No inverse derivative or sublevel bound is needed for these estimates.

For every such two-variable family vanishing at $\delta=0$, the oriented sum in (4) of NVC46-11 tends uniformly to zero and is bounded in $\mathcal L_{b_0}$. For the sup use the cell counts and the factor $d_p^\sigma$, summing $C d_p^{\sigma-\eta}$. The applicable $d_p$ are uniformly small, and at a fixed translated level comparable to $e^{p-r_n}$ on each cell contributing to a fixed test window. For the modulus compare two nearby regular levels at distance $b<1/2$. Use the oriented fundamental sum of NVC46-11 §2 over all pieces after cutting at the cell boundaries and turns. Each piece costs at most
\[
              C\min\{d_p^\sigma,\ \exp(-c_1 d_p^\eta W)\},
                  \qquad W=1+\log(1/b),
\]
by the diameter estimate (3), the derivative upper bound on $\phi$ and the joint Hölder norm. The number of pieces per cell is $O(d_p^{-\eta})$. To sum, interpolate the two bounds with a small weight $\lambda>0$ on the exponential, and use
$\exp(-c_1\lambda d_p^\eta W)\le C_\lambda(d_p^\eta W)^{-b_0}$. The remaining power of $d_p$ is $\sigma(1-\lambda)-\eta(1+b_0)>0$ for small enough $\lambda$. This gives $C W^{-b_0}$ and continuous extension at the critical levels.

Consequently, for $f_n=P_1$ and $g_n$ the oriented sum of its actual earlier values, we have locally after Hilbert localization
\[
      g_n+H f_n,\qquad g_n^2+H(f_n^2)
                  \quad\text{uniformly bounded in }\mathcal L_{b_0}. \tag{4}
\]
The algebra in passing to the square is the one in NVC46-11 §3. To check the regularity there with this new modulus, the residual using $T=T_{1,n}$ and $E_{1,n}(t,\delta)$ is still uniformly $C^\sigma$ in the two variables since $h_n T$ is uniformly $C^\sigma$ by the original strip estimates. The signed residual sum is therefore controlled as just proved. For its single term with $\bar b$ one uses only the algebra property of $\mathcal L_{b_0}$ and the bounded analytic factor in the normalized Taylor formula. For the cubic correction $\Psi_n(g_n)-g_n^2$ write $g_n=T+\bar b$. The pure $T$ term is small in some positive Hölder norm by interpolation with the local $L^{p_0}$ and crude $O(1/h_n)$ Hölder bounds as in NVC46-10. The coefficients of each mixed term are bounded in a positive Hölder norm: $h_n T^j$ for $j\le2$ is bounded there by the same interpolation, and the other analytic factors depend on $h_n(T+\lambda\bar b)$ with uniformly bounded $\mathcal L_{b_0}$ norm. Equivalently use the first difference of $h_n z^3$ times the analytic remainder factor between $T$ and $T+\bar b$. Thus the mixed terms are bounded in $\mathcal L_{b_0}$ and tend to zero in sup. The real graph error has the same signed estimate using its Lipschitz physical bound. On the late side any small Hölder remainder inside $H$ retains a positive Hölder order. This proves (4). All original local $L^{p_0}, L^{p_0/2}$ bounds are unchanged. The signed sums approximate every individual lifted value in sup, by the uniform smallness just shown.

## 3. Closing the sup estimate before taking the limit

The logarithmic estimate (4) does not justify replacing the Hölder exponents by zero in a negative-projection product inequality with $L^{p_0}$ on the other factor. We instead close a bound for the full sup norm. Let $\chi$ be a real smooth cutoff inside the working interval and periodize
\[
       z=\chi(f_n-i g_n),\qquad w=\chi^2(f_n^2-i g_n^2)
\]
on a fixed larger circle. These functions are individually continuous by the oriented summation argument. Let $P_-$ be the projection on strictly negative modes and $M=1+\|z\|_\infty$, finite but not yet uniformly bounded. The smooth localization commutators have uniform smooth bounds from the underlying local norms. Thus (4) gives uniform $\mathcal L_{b_0-1}$ bounds on $P_-z,P_-w$. Write $A=P_-z$, $B=z-A$. The pure analytic square $B^2$ has zero negative projection. For $A^2$ use the algebra bound and one Hilbert transform. For $A B$ use $[P_-,A]B$ with $\|B\|_\infty\le C M$ and the commutator estimate in §2. This proves
\[
                      \|P_-(z^2)\|_{\mathcal L_{b_0-2}}\le C M .
\]
Identity (1) of NVC46-10 is exact for these cutoffs. It gives the same estimate for the negative part of $-i\,\chi^2(f_n-g_n)^2$. The mean is uniformly bounded by the local norms, and the other half is recovered by conjugation with no additional logarithmic loss. Taking a continuous signed square root as in NVC46-10 gives
\[
           \|\chi(f_n-g_n)\|_{\mathcal L_{(b_0-2)/2}}\le C\sqrt M .
\]
Now $(1-i)z$ has this real part. Its negative projection is already controlled and the imaginary mean is bounded, so Hilbert recovery gives
\[
                 \|z\|_{\mathcal L_{(b_0-4)/2}}\le C(1+\sqrt M).
\]
As $b_0>4$, this first bounds $M$ uniformly and then yields uniform compactness through a positive logarithmic modulus.

## 4. The physical contradiction

Pass to the exact limiting equations $g=\mathcal S f$ and $g^2=\mathcal S(f^2)$ as in NVC46-11, now in distributions for the principal transform if needed. Local uniform convergence suffices by boundedness on localized $L^{p_0}$, and exponential tails use the same estimates as before. The unit oscillation is retained. For the limit, NVC46-10 §2 applied to the exact two equations gives a positive Hölder modulus: the local pole remainders have that modulus from the log-kernel estimate and the local norms, with no oriented sum any more. The same argument on all translated windows after division by the fixed exponential envelope yields the required growth. Thus NVC46-10 §3 gives strict monotonicity and nonescape of the maximizing windows. The comparison of the actual earlier values at **all** lifts with the same limiting value from §2 supplies the true ordering contradiction as in NVC46-11 §4.

We have contradicted (2) for every fixed $\eta<1/10$, proving (1). An analytic map on a log strip may conceivably have such small local oscillation. Neither this estimate nor bounded local derivative above asserts a lower speed or rules out such disks on its own. A folded return with such disks and the other unaddressed physical alternatives remain open.
