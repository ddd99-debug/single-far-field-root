# NCM23-2. Moving the controlled center inside a growing normal window

Use either the axial puncture of N169, N171, or the two fixed toroidal cusp components in NCM23-1. Use the **same** reduced physical families for all height bounds and subsequent comparisons. In the axial case write $b(u)=b_0\exp(-u/\beta)$; in the toroidal case write $b(u)=c(u)=e+\exp(-\eta_{i0}-u/\beta)$. Let $t=-\log|b_0|$ or $\Re\eta_{i0}$ respectively. Use $s$ for the actual height at the center, $G=\log s$. Suppose
\[
 D\to\infty,\qquad D^2=o(G),\qquad
 D/\beta\to0,\qquad e^{-t}D^2/\beta\to0.                               \tag{1}
\]
On $|u|\le D$ assume $|a|\le (1+o(1))s e^{\Re u}$ for all roots above the fixed lower geometric cut $R_1$ of N169 or NCM23-1. There is a near-maximal center root of modulus $(1+o(1))s$ and phase $\gamma$ (which can depend on the scale). The logarithmic short-coefficient cost in the toroidal case is $o(s)$ on the whole disk as in NCM23-1. We retain the lift and compactness properties there.

In the axial case use the weighted scattered field of N169, and in the toroidal case the single common weighted complementary period of NCM23-1. Denote the two scalar fields by $P_h$ with $h=\pm ik/2$ in the first case and $h=\pm k/2$ in the second. Test their first derivatives $H_h=(P_h)_q$ in the $q$ variable on the whole one-turn or two-turn annulus
\[
                  {\cal A}=\{R<|q|<10s e^D\}.
\]
Use the fixed inner cutoffs there with $R_1>R+2$. Replace the constant initial bound (C) by the weaker bound
\[
        \max_h\log^+\|H_h(\cdot,0)\|_{L^4({\cal A})}
                                           \le s\exp(o(D)).            \tag{2}
\]
The angular growth tests are still on the actual fields. For example in the toroidal case $\log M_\pm(e^{-t})\le s\exp(o(D))$ suffices, by the fixed-anchor rectangle estimate with enlargement loss $O(\sqrt{s e^D}+\log s+D)=o(s)$. No estimate at a shifted point in the small coordinate is assumed.

For any fixed $0<\alpha<1$ there is a fixed $\epsilon>0$ such that
\[
 \sup_{\substack{|u|\le\epsilon D\\ |a|\ge s^\alpha}}
                    \left|a/(s\gamma e^u)-1\right|\longrightarrow0 .    \tag{3}
\]
The high divisor has constant positive degree over the interior of this disk. On this high part the axial case has degree one. In the toroidal comparison, two different fixed unsigned intersections cannot both contribute even one high root to the disk. Thus the constant initial-cost assumption can be weakened to (2) on these windows. The argument giving (3) only needs (2) on one sign.

## A running estimate at a line, with the needed probability

Put $\delta=C e^{-t}D/\beta$ with $C$ sufficiently large so that $|b(u)-b(0)|\le\delta$ in the disk. Then $\delta D\to0$. For $0\le q_0<D$ stop the projected motion before leaving the disk, before hitting $|a|=R_1$ and before crossing $\Re u=q_0$. Use later notation $S=s e^{q_0}$ for the moving upper scale, so $|a|\le 2S$, with the starting point on the left of the line. Throughout any such path the expected terminal first-coordinate clock is $O(S^2)$ and the expected $b$ clock is $O(\delta^2)$ by bounded conformal martingales. For $p_h(a)=\Re(ha)$ and initial unweighted log derivative norm $C_{\rm in}$ at the starting point of this path, one has the following bound for every fixed $\lambda>0$ outside probability $o(1/D)$:
\[
 \begin{split}
 \log^+\|H_h(\cdot,u)\|_{L^4({\cal A})}
 &\le \max(C_{\rm in},0,\sup_{\rm past}p_h(a))+\lambda S,\\
 \log^+\sup_{R+2<|q|<3s e^D}|P_h(q,u)|
 &\le \max(C_{\rm in},0,\sup_{\rm past}p_h(a))+\lambda S .             \tag{4}
 \end{split}
\]
Here the current point is included and the bounds are simultaneous up to the stop. Use (4) only for starts with a finite independent bound on $C_{\rm in}$ as below.

Indeed take the N135 weight with
\[
                  \mu^2=\max(\delta,S^{-1/2})/S.
\]
Use the N169 modification near the fixed lower cutoff. The fourth-norm primitive estimate N135 (3) has a constant independent of the outer enlargement when that enlargement increases beyond $10S$: the small-radius and interior pieces use only the intrinsic area bound on distance balls, and the remaining $2/\mu$ outer edge uses a positive lower bound on the outward speed of the final chord. This bound is uniform since $|a|$ is at most a fifth of the outer radius. The estimates for one and two turns agree up to fixed factors. Removing the weight costs $O(\mu s e^D)=o(s)$ in the log norm since $D=o(\log s)$ and $\mu\le s^{-1/2}$ eventually. The weighted plane at a moving root costs $p_h(a)+O(G+D)$; the toroidal short and sine additions cost $\exp(o(s))$ on the indicated whole annulus. The mixed equations retain their respective potentials $h^2+1/(4(q-b)^2)$. In N135 (5), with the monotone forcing term enlarged for these small additions, the expectation of the drift upper bound and of the martingale bracket are
\[
                O(\mu^2 S^2+\mu^{-2}\delta^2)
                       =O\big(S(\delta+S^{-1/2})\big).
\]
Markov's inequality and the martingale maximal inequality give failure probability $O_\lambda(\delta+S^{-1/2})=o(1/D)$. The initial weighted norm is bounded by the unweighted one. Integrating the derivative from the actual moving value, or using the same primitive estimate and an interior mean inequality, costs only the additional $o(s)$ after removing the weight. This gives (4).

A Brownian lift from the center near-maximum has lower-cut loss $O(D/G)+o(1/G)=o(1/D)$ in any of these stopped disks or rectangles before their free exit. Indeed $\log(|a|/R_1)$ is bounded harmonic in the stopped band with initial value $G-\log R_1+o(1)$ and upper value $G+D-\log R_1+o(1)$. At the same time the normalized root $a/(s\gamma e^u)$ is a bounded complex martingale with modulus $\le1+o(1)$ starting at $1+o(1)$. Its maximal distance from $1$ tends to zero in probability, as in N169 §1. For this latter assertion there is no prescribed error rate.

## Uniform concentration in an interior fraction of the disk

Choose $\epsilon>0$ small, to be decreased in terms of $\alpha$. During a lift from the center to exit of the disk of radius $3\epsilon D$ use (4) with $q_0=3\epsilon D$. Bound (2) is $o(s e^{3\epsilon D})$. It follows that for every $|u|\le\epsilon D$ the log derivative norm in (2) at $u$ is at most
\[
                              C_1s e^{3\epsilon D} .                   \tag{5}
\]
Here and below one may use a fixed $C_1>|h|+2$. Otherwise a connected open superlevel of this continuous subharmonic log norm reaches from the smaller disk to the boundary of the larger disk in closure. The probability of crossing it is bounded below independently of $D$ by rescaling both disks to fixed size and using the loop test of N169 §4. This contradicts (4) and the lower-cut bound. The derivative norm is single valued on the $u$ disk; in the axial case it includes both sheets and in the toroidal case a single continued frame is fixed over this simply connected window.

Take a violating root of (3) at $u_*$ in the smaller disk and start there. The probability of surviving up to the exit of the full $D$ disk is at least $\alpha-o(1)$ by optional stopping of $\log(|a|/R_1)$. Use the directional trials of N169 §3, but take the first target line at $q_1=10\epsilon D$, with $q_j=q_1+3(j-1)$. For a fixed small angular tolerance $\xi>0$ choose a finite number $J=J(\alpha,\xi)$ so the free planar motion has probability at least $1-\alpha/8$ of one successful trial by the first hit of $q_J$. The construction uses the same uniform tube probability at the first level $q_j-2$, choosing a displacement of modulus $\le\pi$ to the required angle. Earlier real parts lie at least $2$ below the terminal line before that trial. The disk-exit loss before the first hit of $q_J$ can be made $<\alpha/8$ by choosing $\epsilon$ small independently of the fixed $J$, then $D$ sufficiently large. For example the motion of $q_J-u$ before hitting the imaginary axis is a half-plane Brownian motion from real part at most $11\epsilon D+O(J)$. The probability of a displacement comparable with $D$ before hitting that axis is $O(\epsilon+J/D)$ by the interval and Cauchy exit estimates of NPH-3. This argument does not condition the trials on survival.

At each target line use (4) with the **individual** $S_j=s e^{q_j}$. Bound (5) is $o(S_j)$. For the comparison with the first height on that line, the following argument avoids a nonvanishing truncation error in the harmonic measure. In the disk cut by the line, designate the part of that line with no root within a fixed small tolerance of normalized phase $1$. The harmonic measure of this bad part from the center tends to zero by the peak martingale, stopped at the line or disk exit. From any $u_*$ in the smaller disk the same is true uniformly by the positive harmonic Harnack inequality on a concentric disk of radius $5\epsilon D$ contained on the left of the line. This compares the **killed** harmonic measures directly. The sets are measurable by local normalization. Finitely many lines suffice for fixed $\xi$.

Thus, with probability bounded below by $\alpha/2$, an actually surviving trial ends in the extremal direction with an available near-maximal root there. At that root $p_h\ge |h|(1-O(\xi^2))S_j$. Take the comparison-root tolerance and $\lambda$ in (4) small fixed multiples of $\xi^2$. The true root identities give the same lower bound for the log profile up to $o(S_j)$; in the toroidal case the bounded fixed $m_i$ and the short correction satisfy this test. Equation (4) then forces an earlier comparable directional record for the second lift. As in N169 §3, the height cap localizes this earlier record to the last $O(\xi^2)$ real strip, whose trial phase was confined to $O(\xi)$ of the prescribed one. It follows that the second normalized root comes within $C\xi$ of $1$ before its lower cutoff or disk exit. But from a fixed initial distance $d>0$ the probability of this is at most $\log(3/d)/\log(3/(C\xi))$ by logarithmic stopping. Sending $\xi$ sufficiently small contradicts the lower bound.

All this uses regular starts. Critical initial fibers may be approximated within the same charts as in N169, since at each finite scale the radius of the perturbation can be arbitrarily small. The Harnack comparison is unchanged if the peak start moves by $o(1)$. This proves (3). With a possibly smaller $\epsilon$ apply (3) also to the exponent $\min(\alpha,1/4)$. The upper and lower gaps and compact normalization give finite proper high divisors with constant degree for the cutoff $s^{1/2}$ on $|u|<\epsilon D$; every root in (3) is in this part for large scales. For the toroidal case use separate degrees in the two families.

## A controlled center further out

Put $q_*=\epsilon D/2$ and $S_*=s e^{q_*}$. The derivative norms at $u=q_*$ now satisfy
\[
                   \log^+\|H_h(\cdot,q_*)\|_{L^4({\cal A})}
                                          \le C_2 S_* .               \tag{6}
\]
To prove this, run the original peak lift until first hitting the line $\Re u=q_*+2$ or exiting the $D$ disk. Use (4) on that stopping domain with $q_0=q_*+2$ and (2). The probability of exceeding the bound with $C_2>e^2(|h|+2)$ before free exit is $o(1/D)$ including the lower-cut loss. If (6) failed, an open superlevel passing through $q_*$ would continue to the boundary in closure. The free motion hits this continuum before exit with probability at least $c/D$. Here is a direct local estimate. Use the half-disk centered at $q_*$, of radius $D/2$, lying on the left of the line through $q_*$. It contains the starting point $0$. On its straight edge the harmonic measure of the segment of length $1/10$ about $q_*$ is at least $c_\epsilon/D$: after dilation by $2/D$ the starting point is fixed in the interior and the Poisson density at the center of the straight edge is positive. Equivalently this follows by reflection of the Green function of the unit disk across the diameter, or by scaling and the disk Poisson formula. From that segment a fixed-size Brownian circuit of nonzero winding in the annulus of radii $1/4$ and $1$ about $q_*$ has a uniformly positive probability before leaving the larger stopping domain. Such a circuit intersects the superlevel. This contradicts the $o(1/D)$ bound and proves (6). Only the lower-cut estimate and (4) need this stronger probability rate.

At the new center choose a high point, which exists by the positive degree. By (3) it is near-maximal for the new scale $S_*$. Each fixed translated disk about $q_*$ has the same deterministic height bound at the new scale, and (6) gives (C) or NCM23-1 (1), since $C S_*<10s e^D$ for every fixed $C$ eventually. Apply N171 in the axial case. Its high count is the former degree because $S_*=s^{1+o(1)}$ and the gap (3) was taken down to $s^{1/4}$. In the two fixed toroidal families apply NCM23-1 instead. This proves the stated comparisons on the original interior disk.

## Normal radii and limitations

For a convex increasing log envelope $F(t)$ of unbounded slope $\beta$, one obtains windows $D\to\infty$ with the required deterministic bound on normal radii. For example fix $0<\kappa<1/2$ and choose $\kappa<\ell<1-\kappa$. In the slope band $2^n\le\beta<2^{n+1}$ subdivide into at most $C2^{n\ell}$ intervals of relative width $O(2^{-n\ell})$. Exclude neighborhoods of width $C2^{-n(1-\kappa)}$ around endpoints of all nonempty preimages. Their total length is finite. At the remaining points the error in the tangent formula is $O(2^{n(\kappa-\ell)})=o(1)$ throughout $|u|\le c\beta^\kappa$, by integrating the slope. One can reduce $D$ to $\min(c\beta^\kappa,G^{1/3})$. In the ordinary unpenalized height case $\beta\ge cG/t$ by convexity, so (1) holds. For the weakly penalized toroidal envelope, $G$ here is the log of the actual height, and may exceed the log envelope. Use $D\le F(t)^{1/3}$ instead and $\beta\ge cF(t)/t$; the local weight quotients tend uniformly to one by $D/\beta\to0$. The representative logarithms for the other families must still have the comparable penalty required in NCM23-1.

This argument allows the initial log profile cost to exceed $s$ by an unbounded factor $\exp(o(D))$. It does not imply (2) at any prescribed normal radius, nor does it force distinct physical components to have high roots in the common disk. The angular separation between two neighboring turns can still be much greater than $D/\beta$. The proof uses the same actual moving plane estimates as N169, N171 and NCM23-1. It does not supply those estimates under unspecified mixed incidence. No decision for the original N follows on its own.
