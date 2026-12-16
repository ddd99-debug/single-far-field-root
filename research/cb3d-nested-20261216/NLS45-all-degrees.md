# NLS45-09. The product estimate, polynomial pressure and extinction of the singular charge in every finite active degree

Use the one-sheet finite expanding alternative of NNT42, with $L$ a nondegenerate full continuum and **any fixed $d\ge2$**. Keep the actual signed physical coordinates of N351–355 and the one prescribed coefficient-one plane. Then the conclusions of N351,353,355 extend as follows. For $R$ sufficiently large and $C_0$ fixed,
\[
  \max_{\ell\le d}|q_\ell|\le R,\qquad
  \log(2+\mathcal P_R(a))\le C_0R
  \quad\Longrightarrow\quad
                     |q_i q_j|\le C R\quad(i\ne j).                 \tag{1}
\]
With $s=\log(1/g(a))$ in the sufficiently small collar, and the moduli rearranged as $Q_1\ge Q_2\ge\cdots\ge Q_d$,
\[
  \max_{t\in\mathcal T}|Z(a,t)|\le C e^{C s},\qquad
          Q_2\le C\sqrt{1+s},\qquad Q_1\le C(1+s)^{5/2}.             \tag{2}
\]
The two measures $\mu,\nu_s$ of N293–295 vanish. The norm $\mathcal P_R$ is the actual weighted exterior test of N351 and $\mathcal T$ the fixed remote anchor circle of N353. In (1) the cap is on **all** the initial labels. In (2) all but at most one active position obey the square-root bound. No bound on continuation of an individual high label through a terminal point of the omitted continuum has been assumed.

## 1. Excluding a comparable pair under a full initial cutoff

First fix $p\ge1$ and suppose a sequence has (1) of N321 on some selected pair at scale $S$, with the additional initial bound $\max_{\ell\le d}|q_\ell|\le S(\log S)^p$. Thus its two moduli are comparable with $S$, their gap is $o(S)$ and the log area norm at $\eta=S^{-1/4}$ is $O(S)$. Use the coefficient $K$ of N321 (2) now valid by NLS45-06. On any fixed scaled radial band of the selected pair, impose the additional depth barrier $b=(K+1)\log S$. Its hitting probability before band exit tends to zero by the global norm estimate of NLS45-07 and N321 (2), exactly as in N321 §2. For the two holomorphic expressions defining $v_{\pm h}$ of NLS45-08 (2), on the whole stopped interval one has
\[
                     v_{\pm h}\le K_* \log S                        \tag{3}
\]
with $K_*>2$ independent of any fixed enlargement of radial constants, of the fixed norm allowance and of $p$. Indeed use $3b+C_d\log S$ there. Constants depending on a fixed band outside the powers of $S$ only change the threshold of sufficiently large $S$.

Choose a sign $g=\sigma h$ and use the first-tag uniform gate of N319 with $J$ fixed sufficiently large relative to the current constants. Use a fixed scaled radial band so broad that the chance of a missed gate is below any fixed $\epsilon$ for all large $S$. This is the two-projection argument of N321 §2: the first marginal moves to its line before a sufficiently large or small radial exit with arbitrarily high probability by planar scaling and the annulus estimate. The second remains in the larger band up to that stop off probability $o(1)$ by N311. The extra depth barrier and all-label cutoff $S(\log S)^{p+1}$ cost $o(1)$ by NLS45-07. At good gates (1)–(2) of NLS45-08 give
\[
                         v_{-g}\ge v_g+.7\log S .
\]
All norms, band and gap conclusions of the next N321 start hold there up to the prescribed negligible exceptions. The upper bound (3) and subharmonic sampling allow selection of a good ordinary point with $v_g^{\rm end}\ge v_g^{\rm start}-.1\log S$, by choosing $\epsilon<.01/K_*$. The next initial bound for all labels uses $p+1$ instead of $p$. The same scale $S$, degree $d$, two selected labels and compensating power $S^{20d}$ are used at each step. The coefficients $K,K_*$ are uniform throughout. Alternate signs a fixed finite number greater than $2K_*$ of times as in N321 §2. All the later exponents $p+1,p+2,\ldots$ are fixed, so the respective thresholds and constants cause no problem after subselection. This contradicts (3). Hence no such sequence exists.

## 2. Two scales and product sampling

Use the original N351 proof with the all-label observation of NLS45-07 §2. To spell out its use, take $S=R$ with both members of the selected pair above the fixed lower bound $r_1$ there. Otherwise (1) is immediate. At a good real-line stop the prescribed plane in the winning sign has log magnitude $hJR+O(\log R)$. The running two-tag minimum in N351 (2) thus forces an earlier simultaneous position of both moduli $\ge cR$, with every label $\le R(\log R)^2$ by the new cutoff. Also N351 (3) holds there. A sequence of such ordinary positions is impossible: take the second scale $S=R(\log R)^4$ and $\theta=2R^{-1/3}$. The first (3) ensures the initial weighted supremum bound for this new weight. All initial labels are $\le S$ and the two selected ones are $o(S)$ with logarithms asymptotic to $\log S$. The logarithmic annulus estimates give lower-cutoff probability $o(1)$ and the upper-cutoff probability is $o(1)$ by NLS45-07 §2. At the next real-line stop both selected real parts are on the winning side within $o_{\Pr}(S)$ by the simultaneous minimum and the one-dimensional fall estimate of N351 §2. Their real difference divided by $S$ is bounded at the stops, so its terminal second moment tends to zero. The imaginary difference has the same increment variance by conformality and initial gap $o(S)$. With probability bounded below both final moduli are in fixed scaled bands by the strip estimate. Formula (3) of N351 implies log area norm $\le C S$ with $\eta=S^{-1/4}$, since $2R^{-1/3}=o(S^{-1/4})$. These positions are forbidden by §1 here with $p=2$. All motions concern actual labels, and strict inequalities can be retained by a small perturbation off critical values.

Consequently in the first motion real-line stops have probability $o(1/\log R)$, and all-label radial stops likewise. At the lower stop the bounded stopped harmonic quantity $\log|q_iq_j|$ costs at most $\log R+\log r_1+\log^+(\max(|q_i|,|q_j|)/R)$, whose last term has uniformly bounded expectation by the strip estimate in the two actual clocks. At all other stops it is at most $O(\log R)$. Ordinary sampling proves (1), with a uniform constant since there are only finitely many pair choices. This sequential argument also covers a putative violation with changing starts. At multiple fibers all applications below follow by ordinary limits, allowing a fixed factor in the scale if needed.

## 3. Pressure and individual heights

Use the length density $L(s)$ and running anchor price $P(T)$ of N353. Its estimates (2),(3) depend only on the one-sheet domain and the genuine exterior cosine and not on the degree. Put $R=\max\{1+T+P(T),Q_1\}$ at the position in question, increasing a fixed lower bound if necessary. By (1),
\[
            Q_1 Q_2\le C R,\qquad
            Q_2\le C'\sqrt{1+T+P(T)} .
\]
Indeed if $R=Q_1$ the second largest modulus is bounded, and otherwise use $Q_2^2\le Q_1 Q_2$. The steep-record proof of N353 §§2–3 requires only **one** smaller genuine root. Use the one of modulus $Q_2$. It satisfies the active inequality $g(q)\ge\lambda g(a)$ whether or not it is the least member of the fiber. Both the bounded-exterior test and the case of the two bent radial legs use only that inequality, its upper modulus and the signed prescribed value at that single root. All the constants $M$ in the penalized maximum and near-diagonal kernel proof can therefore be kept fixed. The same contradiction gives $P(T)=O(1+T)$, establishing the first two bounds in (2).

Now (2) of N355 holds at **each** root by exactly its two-sign physical estimate. The symmetric sum $Q=\sum_{\ell=1}^d q_\ell$ is holomorphic and $Q_1\le |Q|+(d-1)Q_2$. Consequently
\[
               |\Re Q|\le C_d(1+s)+ C_d(1+s)^{1/4}\sqrt{|Q|}
\]
after enlarging constants. The radial harmonic derivative estimate and the $M(T+1)$ recursion of N355 §1 apply to this sum without any change of exponent. NNT42-1 supplies the finite exponential prior bound in that recursion. This gives the last assertion of (2).

## 4. Extinction of the tilted measure

The argument of N355 §2 now holds for every fixed degree. In detail, suppose $\mu\ne0$. On the tilted law at most one pole occurs at an input by NCY43-17 (or apply the existing multiple-tag test with the new growth bound). For a nonlattice finite transition between two pole-bearing inputs take $T_j$ of NDT44-07 with joint real levels $S_j=M^j$. At the last input the running negative log depth $B_j$ is $o(S_j)$, whereas its actual tag $C$ has $|\Re C|\ge S_j-O(\log S_j)$ and modulus $\le S_j^{1+o(1)}$ there. This contradicts (2) of N355 at that last input, which gives
\[
              |\Re C|\le C_*(1+B_j)+C_*(1+B_j)^{1/4} S_j^{1/2+o(1)}
                           =o(S_j).
\]
Equivalently the signed primitive transfer to the fixed final anchor contradicts the first bound of (2) here. Thus every such finite displacement belongs to the fixed lattice of NCY43-18. Since $d\ge2$, N299 yields the contradiction by finite successor access, no repeated angles and boundedly finite lattice positions. Hence $\mu=0$, and $\nu_s=0$ by N295. The additional consequences NLS45-01 through 05 for a hypothetical nonlattice part are not needed for this contradiction.

This is an exclusion of the singular-law alternative on the actual one-sheet finite expanding surface, subject to the stated antecedents. It does not dispose of ordinary exits with zero singular charge, arbitrarily low ties or other first-inward surfaces. It has not been used as a verdict on the full physical nesting question.