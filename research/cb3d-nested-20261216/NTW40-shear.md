# NTW40. Eliminating same-intersection different-logarithm pairs via the opposite growing plane and N270

Use the hypotheses of NTW40-unwrapped and NTW40-barrier. In particular use a **fixed** finite list of connected cusp components at the same focus with pairwise distinct unsigned intersections, one component per chosen intersection. Enlarge the pairs in NTC39-pair and NTW40-unwrapped to all distinct normalized points of this list, **including two points of the same component with arbitrary distinct values of the actual logarithm**. Include local nontrivial collision limits with their normalization multiplicities as before. Assuming the scalar short-column estimate of N270 (N-short-regular.md), the product conclusion
\[
        s M\le C_0\max(T_1,T_2),\qquad
             s=\min |a_i|>R_0,\quad M=\max |a_i|                   \tag{1}
\]
of NTW40-unwrapped holds with this enlargement, for exactly the actual lifted prices (3) there. No uniformity in an unbounded list of angular intersections is claimed.

## 1. The two selected graphs and the shrinking width

We need to prove the bounded-ratio, bounded-logarithm prohibition NTC39-pair (3) for the enlarged pairs. Its §§2–5 through (15) apply unchanged. Indeed the labels under motion have a common differential of their two actual logarithms. The finite gates still cap both logarithms, the height gate and penalty-free score are unchanged, and every replacement used there remains an admissible pair. Compactness at a finite log gate is unchanged: take distinct points and their nontrivial normalization collision limits. In the large-ratio case the prohibition of a second point **within** the larger logarithm chart is sufficient, as before. The argument of §6 still applies there since its real conclusion $\log(M/s)=2\log(m_B/m_A)+o(1)$ excludes an unbounded ratio even with equal intersections.

For a bounded ratio these arguments give the two small divisors from (14)–(15) at a new scale denoted by $s$. Different intersections are handled by NCM23-1. Within each individual logarithm chart the two real tests give degree one by N171 with the real values $h=\pm k/2$, as detailed in NTC39-pair immediately after (15): for that *one* chart the same-sign scalar profiles really coincide, and for opposite signs an odd integer is nonzero. Thus in the only new case there is one holomorphic graph in each of two different logarithm charts, denoted $A(u),A_2(u)$, with
\[
       A/s,\ A_2/s\ \longrightarrow\ \alpha e^u,\qquad
       c=e+B e^{-w u},\qquad B\longrightarrow0,\quad |\alpha|=1     \tag{2}
\]
locally uniformly on disks tending to the plane. The corresponding initial homogeneous complementary derivative has
\[
 \log^+\sup_{R<|q|<C s}|\partial_q P_h(q,c(0))|
                         \le C_0' s+o_C(s)                          \tag{3}
\]
for both signs, with $C_0'$ independent of every fixed $C$. This is (2) of NTC39-pair on the translated center by its deterministic price estimate, restoring the bounded-sector logarithmic correction. The angular costs of both restored charts are $\exp(o(s))$ on fixed scaled disks, by the log gate and the short-column estimates there.

We detail why $w\to0$ here, as N270 requires $\beta=1/w\to\infty$. In NTC39-pair the pre-translation mesh has $w=p_i/d$, real center $v=\widehat v_i$, log score $t=t_i$, heights with smaller modulus $s_0$ and $\log s_0=t+O_p(1)$, block parameter $B_0\sim t$. The score parameter $p$ of that note tends to zero. In its mesh diagonalization choose indices so late that $1/p\le\log t$, in addition to all other requirements there. Then $\log s_0=t+O(\log t)$, $v\le e^{0.0004 B_0}=o(s_0)$ and $\log(2+|\eta_i|)=O(t)$ at the two selected roots.

Suppose $w\ge c_0>0$. By the deterministic price bound from (13) on the right half-plane we have $\lambda_*(b)\le C s_0$ on the entire projected annulus $v\le-\log|b|\le v+c_0$. Indeed a fixed $u$ compactum suffices to cover it, using the finite limiting ratio in (13). If necessary use the inner half of this annulus for the compactum. At the fixed exterior anchor $q_*$ of NPH-4, Cauchy in $b$ and NTC39-pair (1) yield
\[
                  \log^+|Y_h(q_*,b)|\le C s_0+v+C
\]
on the middle circle. The coefficient $h^2+1/(4(q_*-c)^2)$ stays away from zero. The correction with $1/b$ costs $O(e^v)$ before taking logs. By single-valuedness of $Y_h$ and the maximum principle out to a fixed ordinary circle, then adding the bounded-sector logarithmic correction as in NCM23-5 §6, this yields
\[
                 V_h(v+c_0/2)=\log\log M_h(e^{-v-c_0/2})
                                      \le t+O(\log t)
\]
for both signs. The NTA-6 lower bound gives $v=O(\log t)$.

For the cusp containing the smaller selected root, use the weakly penalized envelope $G_{\mathfrak B}$ of N156 §1 with $\mathfrak B(\eta)=1+\log\eta$. This may be the full high section of that fixed cusp as in NTW40-barrier, since the positive maximum is on local finite charts with no lateral exit, its lower geometric boundary is killed by the cutoff, and vertical support is compact on bounded real strips by N152. The selected root gives $G_{\mathfrak B}(v)\ge t-O(\log t)$. Comparing with a fixed left value, convexity forces the right slope at least $c t/\log t$. On $[v+c_0/8,v+c_0/4]$ the envelope is therefore at least $t+c't/\log t$. As in NCM23-5 §6 and NPH-5, choose a normal radius in this interval (the exceptional set has finite length). The normalized disk has width $o(1)$ and the submean argument yields a root in the ordinary sector $\Re a\ge c|a|$ with
\[
       |a|\ge c R_1|\mathfrak B(\eta)|\exp(t+c't/\log t).
\]
In detail the positive-part supremum of the real parts of the normalized height ratios times $e^{-z}$ has the upper bound $1+o(1)$ on the fixed scaled disk and value one at zero. Hence on almost full area one such ratio is close to one, in particular on a subdisk selecting the required sector. The bounded-sector rectangle bound NPH-4 then gives
\[
 c'' |a|\le \log M_+(e^{-v-c_0/2})
                          +O(\sqrt{|a|}+\log(2+|\eta|)).
\]
The first term is at most $C s_0$ by the middle-circle estimate, and the last term is $o(|a|)$ by the weak penalty, a contradiction. This proves $w\to0$ before the translation. In the bounded-ratio case the translation to the right in NTC39-pair changes $B$ and the height scale but does not change $w$, proving the needed property in (2).

## 2. The integer comparison for two different charts

Choose $h=\pm k/2$ so that $D_{-h}(\cdot,e)\not\equiv0$, possible by NTW40-unwrapped (5). We will use the growing $h$ rectangle. In both signs the two equations, on a common growing disk and a common local weight, are
\[
  0=H_{w,\sigma}(a,c)+\epsilon_i m P_\sigma(a,c)+n_iD_\sigma(a,c),
        \qquad \sigma=\pm k/2,\quad a=A,A_2,                        \tag{4}
\]
where $H_{w,\sigma}=\sqrt{a-c}(\exp(\sigma(a+c))+S_\sigma)$, and $n_i$ are the transported integer coefficients. For the same intersection and two different actual logarithms on this single connected cusp, the normalized shears differ by a nonzero even integer. Indeed $\eta_2-\eta_1=2\pi i l$ is a nonzero multiple of $2\pi i$ and the fixed unit in the relation to $\ell$ contributes only a bounded single-valued analytic log. After continuation through the common exterior $q$ disk, the difference of the net cusp turns is exactly $\pm l$. Thus if $\epsilon_1=\epsilon_2$ then $|n_1-n_2|\ge2m$. This statement uses the common determination at the **same test point** of the two profiles. It does not compute integers by comparing principal arguments at the two moving roots.

Put $A_*=(A+A_2)/2$, $\Delta=A-A_2$. For either sign $\sigma$, on its final growing disk apply NCM23-1 (6)–(8). In particular $A_*'/s\to\alpha e^u$ and
\[
 \Big(1-\frac{c'}{A_*'}\Big)\Delta+
             \frac1{2\sigma}\log\frac{A-c}{A_2-c}
       = \frac{i\pi n_\sigma}{\sigma}
                      +O(|\Delta|/s^2)+O(e^{-\kappa s}) .            \tag{5}
\]
The integer is constant in this disk. The errors in NCM23-1 (7) before use of (8) are precisely the exponentially small relative errors from the two sine and short terms. Thus if $n_\sigma=0$ then $\Delta=O(e^{-\kappa s})$ there. If $n_\sigma\ne0$, $\Delta=i\pi n_\sigma/\sigma+O(|n_\sigma|/s)$ there. Since $\Delta=O_D(s)$ on every fixed disk, a zero integer for one sign forces a zero integer for the other by three circles. The same argument applies to any further fixed growing disk of either sign.

If neither integer were zero, square the left side of (5), denoting it by $J_\sigma$. These are holomorphic on every fixed scaled disk at late indices, with the logarithm chosen near 1. On the respective growing disks $J_\sigma/(i\pi n_\sigma/\sigma)^2=1+O(s^{-2})$. On fixed disks the quotient is $O_D(s^2)$. The three-circles estimate with arbitrarily large fixed outer radius, as in N171 §3, gives the same equality up to $o(s^{-1})$ on any fixed disk for both signs. On the first growing disk, expanding the log difference by its straight integral and using (2) yields
\[
      s(J_h/J_{-h}-1)=2s/[h(1-c'/A_*')(A_*-c)]+o(1)
                                     \longrightarrow2/(h\alpha e^u).
\]
This is impossible since the left side would equal a constant depending on the index up to $o(1)$ throughout that disk. Hence the integer on the growing $h$ disk is zero. This step has not inferred distinctness from a shear difference.

## 3. Exponential precision and the opposite entry

Choose the growing $h$ rectangle arbitrarily far to the right, at a **fixed** real position, centered at argument $\theta$ with $h\alpha e^{i\theta}=|h|$. For any fixed large $L$ it can be chosen so that on its final disk
\[
                \min_{a=A,A_2}\Re(h a)\ge Ls .
\]
NCM23-1 (6)–(7) apply there. In the derivation of (7) the two error terms, before replacing them by $e^{-\kappa s}$, are bounded by $\exp(-Ls+o(s))$: each is a sine plus short correction of size $\exp(o(s))$ divided by a weighted plane of modulus at least $\exp(Ls-O(1))$, followed by a logarithm near one. The local constants may depend on this fixed disk. Retain the exact integral of $\partial_q P_h/P_h$ in that formula. Its bound and the log-weight term are $O(|\Delta|/s)$. The integer vanishes by §2; its parity gives equal signs in the common weight convention. Thus
\[
                         |\Delta|\le\exp(-Ls+o(s)) .                 \tag{6}
\]
There is no loss of a power of $s$ in the exponent due to the derivative expansion (5), which is unnecessary in this last deduction.

For the opposite sign continue from $0$ along the imaginary axis to the argument of the target point, then horizontally right to it. On the first part $|A|=(1+o(1))s$, and on the second $\Re(hA)\ge0$ for large indices after fixing a sufficiently small angular width. Use an annulus with radii constant times $s$ enclosing both graphs along these paths with margins; the constants can depend on the final rectangle. By the equation at the root $A$,
\[
             |P_{-h}(A,c)|\le\exp((|h|+o(1))s)
\]
throughout the paths. Let $M$ here denote the sup of $|\partial_qP_{-h}|$ on that annulus at the current point. Integrating from $A$ controls $|P_{-h}|$ by this root bound plus $C_L s M$. The mixed equation gives the integral inequality for $M$ with integrand
\[
                 C_L |c'|\,\{\exp((|h|+o(1))s)+sM\}.
\]
The paths have bounded length depending only on $L$ and the disk, and $\sup|c'|=o(1)$, so the Gronwall factor is $\exp(o_L(s))$. By (3) this proves
\[
                M\le\exp(C_1 s+o_L(s)),\qquad C_1>C_0'+|h|+1,
\]
with $C_1$ independent of the fixed enlargement $L$. The same derivative bound applies to the entire weighted opposite entry on the short segment between $A$ and $A_2$ on the final disk by decay of its plane. The short derivative times either coefficient costs only $\exp(o_L(s))$ there.

Subtract (4) for the **opposite** sign in the same frame. Its two angular signs agree by (6) and are common to the two physical entries. The nonzero shear difference now yields
\[
 |n_1-n_2|\, |D_{-h}(A,c)|
                \le \exp(C_1s+o_L(s))|\Delta|
                \le \exp(-(L-C_1)s+o_L(s)).
\]
Choose $L>C_1+2$. The short column on (2) has positive log growth $O_D(\sqrt{s})$ on every fixed scaled disk by the fixed regular-column estimate. Thus three circles extend the negative exponential bound from this one open disk to every fixed disk with a possibly smaller positive exponent. N270 applies to the nonzero scalar entry with $\beta=1/w\to\infty$, contradicting this conclusion. This proves the bounded-ratio prohibition for all the enlarged pairs.

## 4. Consequences and scope

NTW40-unwrapped §§2–5 now give (1) without any restriction on the difference of the logarithms: the two homogeneous lifts differ by a constant short multiple along every paired motion, and their actual costs, not the winding, are what enter the oscillation and displacement estimates. The argument taking the lifts past any initial winding only needs the just proved bounded-ratio prohibition. No power bound has been added to (1).

In NTW40-barrier one can consequently take $\mathcal C_2=\mathcal C_1$, forbidding **every other ordinary point of this same cusp** over the projected high path, in any preassigned compact $K_0$ avoiding the simultaneous zeros of $D(q,e)$. In the stopped comparison there the second modulus is bounded above by $R_3$ while the first is $\ge\epsilon t>R_3$, so the points stay distinct and the product bound applies at $R_3$. More generally every sufficiently high point with the same enlarged price bound (3) of that note has this exclusion, since its §4 starts from just the price at that point. The high path is one way to obtain such points. Thus the ordinary annulus of NTW40-returns can be cut by a controlled projection of **its own** high section, with the two infinite tails of its ordinary orbits still in the slit domain.

The argument does not identify uncontrolled high returns with controlled ones. It does not yet rule out a complement of very rapid angular growth on the punctured plane. All uses of the pure incident term here retain both signed physical determinations, the weight and its logarithmic derivative; in particular the first and opposite plane bounds in §3 need not hold with general mixed illumination. No verification of the full nested problem has been claimed.
