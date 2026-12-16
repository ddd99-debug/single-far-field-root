# N219. The conditional cost of each possible replacement, and the adjacent-height alternative

Use the levels of N213 with N217 imposed. In its normalized law select an old high $Y_n$ over $X_n$, use $v=\log m$, $\alpha=\alpha_m\sim\alpha_n$, and follow the marked fiber to the contact $X_m$. Let $E_m$ denote the set of disk angles carrying some label above 1 at that contact. Write $H_m$ for the bounded harmonic extension of $\mathbf1_{E_m^c}$ to the exterior of $K_m$. Put
\[
       P=\mathbb P_*(|Y_m|\le1\mid\mathcal F),\qquad
       R=\mathbb P_*(|Y_m|\le1,\ X_m\text{ has a high}\mid\mathcal F)
             =P-H_m(X_n).
\]
In this note only, 'high' at a completed contact uses the threshold 1. At an earlier interior point and at the joint stop we specify actual scales.

### 1. Replacement price

Enumerate **all** the labels $Z$ over $X_n$ of size at most 1, and write $p_Z=\mathbb P_*(|Z_m|>1\mid\mathcal F)$, using continued marks. Restrict initial histories temporarily to $A$, where there was only one high at $n$; the excluded probability is power-small by NFA28-gap. Then
\[
 \mathbb E_*\mathbf1_A\sum_Z
     \left|(v+s_m)p_Z-g_m(Z_n)\right|=o(1),\qquad
 \mathbb E_*\mathbf1_A\left|vR-\sum_Z g_m(Z_n)\right|=o(1).           \tag{1}
\]
In particular the random earlier fiber itself, including all low labels **outside the later compactum**, determines the replacement price with an additive $o(1)$ in normalized mean. Individual labels need not be fixed in advance.

Indeed (2) of N213 summed over the whole initial fiber charges the nonnegative conditional defects by $o(\alpha)$ before normalization. The earlier restriction to $A$ prevents reweighting any list twice. At the later contact the sum of all low Green weights has expectation $O(m^{-c})$ before normalization by N209 and N187. In the later high list the total probability charged to the indicated earlier low labels, after normalization, is at most $\mathbb E_* P + O(m^{-c})=o(1)$. To see this, simultaneous terminal highs have power-small excess expectation and any such label alone requires loss of the previously chosen one. Thus their total absolute cost in $\log |Z_m/m|$ tends to zero by the uniform integrability in N213 §1 and domination by the terminal counting law up to $\alpha/\alpha_n$. Expand $g_m$ on the high list and sum the errors. This proves the first estimate in (1). The all-label continuation in NHJ27-clocks accounts also for every terminal high, with the usual removal of polar exceptional values. Therefore $\mathbf1_A\sum_Z p_Z$ differs from $\mathbf1_A R$ in $L^1$ by a power-small error using the excess-count estimate. Apply $s_m=o(v)$ and N213 (1) to obtain the second formula.

### 2. The actual joint stop

Use the earlier of $X,Y$ contact times at $m$, with $(X_*,Y_*)$, $D=\{|Y_*|\le1\}$ and the auxiliary completed $Y$ angle $\zeta$ as in N215. There is a simultaneous-height event $\mathcal J$ at this stop with the following property. For some absolute exponents as in N215 and (1) of N217, on $\mathcal J$ there are three consecutive true edges
\[
            A'\ \longleftrightarrow\ X_*\ \longleftrightarrow\
                        Y_*\ \longleftrightarrow\ C' .
\]
The middle coordinates satisfy the separation, $J(\cdot)$ short-test level and depth conditions in N215. Both terminal heights have
\[
  \big|k|\Im a|/2-m\big|\le C m^{0.94},\qquad |a|\le 2m^{1.01}
                                  \quad (a=A',C'),
\]
with the **same sign** of imaginary part. The new height $C'$ also has the unscaled phase relation (3) there. No separation between $A'$ and $C'$ is imposed. With $G=G_S(Y_n/m,0)$ cut off as in N213, one has
\[
     \mathbb E_*\left(\frac{\alpha}{v}G-H_m(X_n)
                    -\mathbb P_*(\mathcal J\mid\mathcal F)\right)_+
                         =o(\alpha/v).                              \tag{2}
\]
Thus if this simultaneous event has probability $o(\alpha/v)$, the conditional chance of an empty later fiber, even at an earlier high contact, must be at least the indicated fraction of the one-label loss to the precision shown. Equivalently the old branch cannot be replaced on an arbitrarily large portion of the loss without a simultaneous occurrence. The use of $G$ in the small term in (2) is legitimate. In a difference of two terms of order $1/v$, the unquantified $o(1/v)$ in N213 could not instead be treated as $o(\alpha/v)$.

Take all good new high windows of N215 on both banks, using a slowly increasing compact exhaustion and diagonal choices of phase errors tending to zero. By (6) there, the conditional probability of $D$ with a completed good new high has $L^1$ difference $o(\alpha/v)$ from $\alpha\,\mathbb P_*(D\mid\mathcal F)$. The proof of N215 puts this new high back at the actual stop up to the same absolute error. We may insist on the bounds for $C'$ above, narrowing the exhaustion as necessary. On this event the short test at $X_*$ is within a power relative error of $e^m$, so the first $X$ contact at $m-m^{3/4}$ has already occurred. This follows from the definition of the exterior component and continuity along the path, even if the contact is on the boundary of a filled region.

Apply N217 on the ordinary $X$ path, continuing it to its own contact even when $Y$ contacts first. Conditional auxiliary completions can be coupled on an extension of the probability space; the existence of the two labels will be asserted only at the actual stop. The path deletion of power-small probability remains power-small after choosing an earlier high by NFA28-gap and $\alpha_n^{-1}=O(\log n)$. If $X_m$ carries any high it already gives the claimed $A'$ over $X_*$ by N217. Its sign agrees with the new high at $Y_*$ since otherwise N217 would suppress precisely the saturating short-test sign (3) of N215. At this point the triple above exists as a marked analytic incidence; no physical gluing across an unproved cut is involved.

The only excluded alternative of appreciable probability is that $X_m$ carries no high. Its conditional probability is $H_m(X_n)$ by the $X$ Markov property. Hence (2) follows from (1) of N215 after multiplication by $\alpha$. In the same manner, outside a probability $o(\alpha/v)$, $D$ agrees with loss of the selected label at $X_m$: when $Y$ has contacted first and the middle pair is separated and synchronized, N217 prevents this small coordinate from reaching a high at the $X$ contact. On $D^c$ the $X$ contact occurred first. This latter use needs no high over $Y_*$ and uses just N215 §3 and the first paragraph of §4.

The sizes here are all for actual meridional roots of both continued physical fields. In particular this is not an inference based on the dimension of a shell eigenspace. A genuine positive overlap would still need amplification or a separate proof of the access hypotheses in N203, and no incompatibility of the empty-fiber lower bound with physical motion has been shown.
