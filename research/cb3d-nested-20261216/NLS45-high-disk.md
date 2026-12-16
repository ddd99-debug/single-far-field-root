# NLS45-08. Arbitrary-degree high disk at a randomized signed gate

Use N317 and N319 in the selected-pair setting of NLS45-07 (1), with $d\ge2$ fixed, $\eta=S^{-1/4}$, the first tagged position $Q=q_1$ and $g=\sigma h$ with $h=k/2$. The first-tag gate and band are exactly those of N319. Outside probability tending to zero, at a reached gate with the prior hypotheses of N319, the **unmodified** independent pair quantities $D=(q_1-q_2)^2$ and $T_g^a$ of N319 (1) obey
\[
        |D|\ge c,\quad
        |T_g^a|\le C e^{3b}|D|S^{.1},\quad
        |T_{-g}^a|\ge c e^{3b}|D| S^{.9}.                            \tag{1}
\]
Both selected labels are then separated by a fixed positive distance from all other labels. We supply the changes needed to obtain the whole disk and to sample a holomorphic scalar in the presence of other labels.

## 1. First-tag approximation

Take $e=10^{-8}/d$ in N319, $R=S^{1-e}$, $m=S^{1-3e}$. All positive slack inequalities in §§1–2 of N319 persist. By NLS45-07, stop additionally at any label exceeding $S(\log S)^{p+1}$, which costs $o(1)$ on the given bands. On the online normalized physical disks selected up to this stop, the full degree $d$ monic **physical** coefficients are bounded by a fixed power of $S$. NCY43-04 is for any fixed degree. It gives the inverse approximants and exceptional levels of N319 §1. The list of disks and the stopping band are chosen before the independent level, and the discarded interval length divided by $S$ is at most a polylogarithm times $S^{-e}$. Coherence of a single inverse element throughout the last ascent and further connected continuation inside the buffers uses the separation of distinct bounded polynomial inverse branches exactly as in N319. Monic perturbation in either direction now loses a factor $d$ in a precision exponent. All required fixed powers, including errors $S^{-100}$ after transfer, can be obtained by increasing the initial Taylor order. Indeed a residual $S^{-B}$ gives distance at most $S^{-B/d}$ to the multiset, and simultaneous matching with multiplicities follows by Rouché on disjoint connected clusters of disks about the true roots, using larger powers for the polynomial coefficient bounds.

The signed price at ascent start uses the actual first root alone by NLS45-07. The approximant $a_*(Q)$, with physical derivatives $O_j(r R^{-j})$ in terms of low disk radius $r$, is used in the *mixed equation itself*, where no other label is required. The nearby high zero for each value of $Q$ suffices for the weighted primitive bound. Thus the analytic normalization $Y(t,Q)$, horizontal derivative estimate and iteration of N319 §2 give (5),(6) there. In particular, on a $Q$ disk of radius $c m$ about the gate and a fixed small **scaled** $t$ disk about that tag, one has
\[
      Z_t/Z=g a_*'(Q)+O(S^{-2+20 e})
\]
and the primitive is nonzero. The $t$ disk can contain the second genuine root at the gate with a fixed scaled margin since the gap is $o(S)$ by N311. There is no assertion that the second label belongs to the much smaller $Q$ disk.

## 2. A high cluster of bounded product

Return to the gate $a_f$, and put $z=(a-a_f)/r_f$, $r_f=\operatorname{dist}(a_f,L_{\rm miss})$. At the center the two tags have moduli comparable with $S$, every label has modulus at most $S(\log S)^{p+1}$, and the log area norm is $O(S)$. We first produce a whole normalized disk of radius $c S^{-e}$ on which a cluster containing the two tags has **all** physical moduli $\le C S(\log S)^{p+1}$. This is a geometric bound on a disk, not the probabilistic upper cutoff on the past.

In disk values $Y_i=\phi(q_i)$ the full polynomial coefficients are bounded in a fixed normalized disk, so each value moves by $O(|z|^{1/d})$ from the center multiset. Put $\rho=S^{-e/(4d)}$. Select a separating circle of radius in $[\rho,2\rho]$ with distance at least $c_d\rho$ from all center values. On $|z|\le S^{-e/2}$ a whole cluster of $l\ge2$ roots remains inside this circle by the preceding variation estimate. It contains both high tags. Its symmetric functions are holomorphic, and every one of its physical moduli tends uniformly to infinity. The sum of its $l$ Green heights is positive harmonic on that disk, with center value $\le l\log(S(\log S)^{p+1})+O(1)$. On $|z|\le S^{-e}$ the variation is $O(S^{-e/2}\log S)$ by Harnack. The simple pole of $\psi$ therefore gives
\[
       \prod_{\rm cluster}|q_i|\le C(S(\log S)^{p+1})^l .
\]
In particular at least one usable high root of size $\le C S(\log S)^{p+1}$ is present at every point, and the maximum $B(r)$ of all cluster moduli for $|z|\le r\le S^{-e}$ is at most $C(S(\log S)^{p+1})^d$. The root used as the smaller one may vary.

Write $U=S(\log S)^{p+1}$. Repeat the radial argument N319 §3 with the cluster. At $a_f$ the log derivative bound on $2t_0\le|t|\le2B(r)$ is $C S+2\eta B(r)+O(1)$ by the area mean. At each point on the low radius use the available smaller high root and the true zero equation to bound the primitive there by $e^{CU}$. Integrating in $t$ over paths of length $O(B(r))$ and using $d Z_t=V Z\,da$ on physical lengths $O(S^{-e})$ gives a log bound
\[
                             C U+C S^{-e} B(r)
\]
for the derivative and the primitive throughout the annulus, absorbing polynomial factors and $\eta B(r)$. The two true plane signs then give
\[
          \max_{\rm cluster}|\Re q_i|\le C U+C S^{-e}B(r).
\]
The sine term allows an extra $C\sqrt{B(r)}$, absorbed by $C S^e+C S^{-e}B(r)$.

Use now the **sum of squares** $P_2(z)=\sum_{\rm cluster}q_i^2$. Its real part is bounded above by $l$ times the square of the preceding real bound, and its center value in modulus is $O(U^2)$. Borel–Carathéodory on the half disk gives the same bound up to constants for $|P_2|$ there. Since
\[
               \sum_{\rm cluster}|q_i|^2
                   =2\sum_{\rm cluster}(\Re q_i)^2-\Re P_2 ,
\]
it follows that $B(r/2)\le C U+C S^{-e}B(r)$. Iterate a fixed number greater than $(d+2)/e$ to get the asserted disk. The sum of the roots alone would not exclude large imaginary cancellations among three or more unknown labels.

## 3. True separation and the differential

On a disk $|z|\le S^{-40de}$, Cauchy and monic perturbation applied to the cluster in variables $q_i/(C U)$ show that every connected cluster moves at most
\[
           C U S^{-(40d-1)e/d}\ \le\ S^{1-30 e}
\]
from its central values, for all large $S$. Overlapping small disks cause only a bounded factor from the number of roots. This keeps the first tag in its $Q$ disk and the second in the fixed scaled $t$ disk. As in N319 §3, connected continuation gives $a_*(q_1(z))=a(z)+O(r_f S^{-100})$, with the accuracy increased as needed. At that approximant the matched positions are genuine roots to use in the scalar test: the approximant has true roots near the ones at $a(z)$ by monic comparison, and the estimate on $Z_t/Z$ excludes even two such roots in a sufficiently small disk of fixed physical radius in the buffered test region. In fact on that disk $Z$ is constant to relative $o(1)$, while the normalized growing plane has logarithmic derivative $g+o(1)$. The two determinations are separated, and comparison on the circle with $1-\exp(g(t-q_i))$ gives one simple root for the chosen scalar equation. A projected ramification there is also impossible by implicit uniqueness and reduction. Thus multiplicity-preserving matching excludes a collision of **either** selected label with **any** other on the true disk, even though the other roots among themselves need not be simple. This can first be applied up to a prospective first collision and at its limit. Both selected labels therefore continue holomorphically throughout the simply connected smaller disk. This proves their separation at the gate as well.

Use $e_*=d e$ in derivative losses. Cauchy now gives $|q_i'|\le C S^{1+40e_*}$ in $z$, and the coherent inverse lower estimate gives $|q_1'|\ge c S^{1-e}$. The transfer of the radial logarithm and the two true plane factors in N319 (7) is unchanged with the harmless increase of $e$ to $e_*$ in its error. The scalar signed integer is locally constant and nonzero as there. In §4 the shrink costs at most $S^{40 e_*}$, and the bounds on $|T_g|$, $|T_g-T_{-g}|$ in $z$ become $C |D| S^{170 e_*}$ and $\ge c |D| S^{1-3e_*}$ respectively. Thus (1) follows on returning to the physical coordinate. All powers of logarithms in the cluster estimate above were absorbed before the use of the derivative bounds.

For the intervening points keep $E$ of NLS45-06 and use the subharmonic tests
\[
                  v_g=\log^+|S^{20d} E^4 T_g^a|.                    \tag{2}
\]
These are holomorphic inside the absolute value on the ordered high pair. To see this expand N319 (1) in the physical coordinate: the denominators $M'$ cancel, leaving products of at most three first derivatives and terms with $M''$, and the high-to-low denominators bounded on the chosen scaled bands. Thus (1) of NLS45-06 suffices, with a spare power of $E$. On the bands
\[
                       v_g\le 3b+C_d\log S
\]
with one finite coefficient independent of the fixed band constants for sufficiently large $S$ depending on those constants. At a good gate $S^{20d}|E|^4\ge1$ eventually by (2) of NLS45-06 and the separation from every other label. Both signed tests use the same factor. Thus (1) implies $v_{-g}\ge v_g+.7\log S$, even under truncation at zero, by $|D|\ge c$ and $b\to\infty$. Using $E$ without the common compensating power of $S$ would not give this conclusion from the truncated logs.