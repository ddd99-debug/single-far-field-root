# Cost and density on the true two-sided sector

## PW5. Measurements and thresholds

Keep the actual one-room pressure pair and the gluing test of PD1. The connected open face $\Sigma$ is real analytic. Require both radial sectors (PW.1). Put
$$
                   \lambda_*=\pi/(2\alpha)<1 .
$$
Use any fixed $\lambda>\lambda_*$. Each of the following is sufficient for equality of **both full far fields**, hence for a counterexample with the prescribed incoming wave in this class.

1. In the weak version it suffices that both real discrepancies vanish on complete lines $s=s_i$ in one parameterization of PW1, tending to zero with $\sum_i s_i^\lambda=\infty$. In the strong version use the meridian hypotheses of PD1 with the exponent $\lambda$ instead of one. In particular at distinct complete equality graphs with physical radii comparable to $s_i$, the same divergence suffices in that version.
2. In the weak version it suffices to have on a sequence $r_j\downarrow0$ real intervals $r_j\le u\le2r_j$ on which both discrepancies have supremum over all real angles at most $e^{-M_j}$ with $M_j r_j^\lambda\to\infty$. In the strong version one may instead require this for each fixed angular derivative at one common angle $\theta_0$, allowing the sequences and bounds to depend on the derivative.
3. Suppose additionally the fields are smooth on their respective real closed quadrants and the true conormal discrepancies vanish to all orders at the indicated centers. In the weak version use **all** centers on the seam and take uniform costs there. In the strong version one center suffices. Write $L_N$ as in (RP.2), using the signed real graph at the centers in question, and put
$$
                          A_N=L_N\log(e+N).
$$
Then the following strictly real growth condition suffices:
$$
                \limsup_{N\to\infty}N (N A_N)^{-\lambda}=\infty .  \tag{PW.8}
$$
For example real Taylor remainders of the height through total degree $m-1$ bounded by $C^{m+1}(m!)^{s-1}$ times the $m$th power of distance suffice when
$$
                           1\le s<1+2\alpha/\pi .                  \tag{PW.9}
$$
The ordinary Gevrey-$s$ derivative bounds $C^{m+1}(m!)^s$ in a real neighborhood imply these remainders by Taylor's formula. Only the height estimate at the indicated center or centers is charged in (PW.8).

If the sector hypotheses hold for **every finite** $\alpha$, with constants and radii allowed to depend on $\alpha$, then all three tests can use any $\lambda>0$. In particular a nonmatch in item 3 implies
$$
              \frac{\log L_N}{\log N}\longrightarrow+\infty,       \tag{PW.10}
$$
and in item 1 with each prescribed parameterization valid for every finite sector the admissible sums must converge for every $\lambda>0$. In the strong case with a single angle, item 2 concerns *all* its angular derivatives; an uncontrolled zero on just one meridian is not used as a full measurement.

## PW6. Proof of the first two assertions

Use (PW.2) with $\alpha'>\pi/(2\lambda)$. In the weak case take each Fourier coefficient of either physical discrepancy. In the strong case take the stipulated meridian or each fixed angular derivative there. Call any one of the resulting functions $f$. The function
$$
                G(w)=w^B f(w^{1/\lambda})
$$
is bounded on a short right half-disk, with $B$ a sufficiently large integer, by PW. Use the positive-real branch of the power in the logarithmic coordinate; its image stays in the required sector even if it traverses several turns. If $G$ is not identically zero, in a disk $|w-h|<h$ with sufficiently small $h>0$ and $G(h)\ne0$ its positive zeros $w_i<h/2$ have finite sum, counting multiplicities, by the argument of (PD.6). This proves the first assertion for each required measurement. In the weak version all Fourier coefficients vanish on a common real interval; in the strong version use angular and open-face analyticity as in PD1. In either case the real equalities on the whole face give the conclusion by PD6.

For the smallness test we record a uniform propagation estimate for a bounded holomorphic function $G$ on a right half-disk. Take a fixed center $x_0$ on a short positive interval. Normalize by a fixed upper bound so that $|G|\le1$. For $\delta>0$ sufficiently small, let $|G|\le e^{-m}$ on $[\delta,b\delta]$ with fixed $b>1$. Then
$$
                        |G(x_0)|\le \exp(-c m\delta)              \tag{PW.11}
$$
for $m\ge0$, where $c>0$ depends on the disk, $x_0,b$. Here is a direct proof. In the half-disk of radius $R>2x_0$ use the positive half-plane Green function integrated over this interval,
$$
    U(w)=\int_1^b\log\left|\frac{w+t\delta}{w-t\delta}\right|\,dt .
$$
It vanishes on the imaginary diameter, is $O_b(\delta/R)$ on $|w|=R$ and is bounded by a fixed constant on the slit by integrability of the logarithm. More precisely on the outer circle it is at most $C_b\delta\,\Re w/R^2$ by the squared-distance identity. Subtract $C_b\delta\,\Re w/R^2$ throughout and divide by a sufficiently large fixed bound so the new function is at most one on the slit and nonpositive on the rest of the boundary. At any fixed sufficiently small $x_0>0$ it is at least $c\delta$, using the leading term $2\delta\int_1^b t\,dt/x_0$. The subharmonic maximum principle for $\log|G|$ on the slit half-disk gives (PW.11) at these small centers, which suffice here. For a larger fixed interior center one may propagate from a small interval of such centers by the same fixed-domain two-constants estimate, or just choose the smaller center.

Apply this with $\delta=r_j^\lambda$ and $b=2^\lambda$. Apart from a fixed normalization, multiplication by $w^B$ only improves the smallness. Thus each $G$ vanishes at all sufficiently small centers by (PW.11). The full equalities follow as in the first assertion; in the one-angle derivative case use the vanishing of all angular Taylor coefficients at the same angle and open-face analytic continuation.

## PW7. From real height cost to true pressure smallness

Assume (PW.8). Only $\lambda<1$ can give this condition. Pass to an unbounded sequence of integers $N$ with
$$
                 A_N\le N^{1/\lambda-1}.
$$
Choose $\lambda_*<\lambda'<\lambda$ and $\eta>0$ with $(1/\lambda+\eta)\lambda'<1$. We use just the real part of the remainder estimates of RP2 and OP3. For precision, (RP.5) at degrees $k\le n=\lfloor N/K\rfloor$ gives for the wall entries through derivative order two the real remainder bound
$$
                             (A')^k k!\,r^k,\qquad
                  A'=C N^\eta A_N .                               \tag{PW.12}
$$
Here $K$ is the fixed order enlargement in (RP.5), and $r$ denotes real distance in that Taylor estimate. Indeed the extra square in (RP.5) is absorbed by $N^{\eta k}$ once $k$ is greater than a fixed threshold depending only on $\eta,\lambda$, because $k\le N$ and $A_N\le N^{1/\lambda-1}$. At the finitely many smaller $k$ use smoothness of the fixed real graph, uniformly on the compact circle in the all-center version. This uses no high complex Taylor costs.

Scale by $A'$ as in OP3. Its coefficient estimates and its induction for (OP.10) use exactly (PW.12) on real arguments, without requiring the complex comparison in OP4. On returning to physical coordinates the real conormal discrepancy and each requested fixed angular derivative at the center have bounds
$$
      C_j e^{-c_j n}\qquad
          \text{for}\quad \frac{\epsilon_1}{n A'}\le u\le
                                 \frac{2\epsilon_1}{n A'} ,       \tag{PW.13}
$$
for a sufficiently small fixed $\epsilon_1>0$. To check the scale, use a real scaled ball of radius $C\epsilon_1/n$ in (OP.10). The factor $K_0^n n!(C\epsilon_1/n)^{n-1}$ is exponentially small by choosing $\epsilon_1$ small. Scaling back and restricting to a smooth half-ball of comparable physical size costs only powers of $N$, since $A'$ has a polynomial upper bound. Subtract the real Taylor polynomial there as in OP3. Its derivatives of each fixed order have polynomial bounds by the monomial coefficient estimate there, summing $C_3^{i+1}i!(C\epsilon_1/n)^i$ with the necessary fixed derivative powers. The field itself has bounded fixed derivatives before scaling by the assumed smoothness. Thus interpolation of the $L^2$ estimate with sufficiently many fixed real derivatives, followed by the ordinary scaled trace or Sobolev estimate, gives the exponential bound for each required derivative of the Taylor error at the center on the wall. The two signed normal Taylor derivatives agree by the all-order discrepancy hypothesis, using the same nonvanishing geometric factor and the sign on the chamber chart. This gives (PW.13), with polynomial factors absorbed into a smaller exponential rate. In the weak version take just the zeroth derivative and use the same constants at every center.

Since $n(nA')^{-\lambda'}\to\infty$ by choice of $\eta$, assertion 2 applies with $\lambda'$ and proves the match. For (PW.9), one has $A_N\le C\log(e+N)N^{\max(0,s-2)}$ from the definition, and one can choose $\lambda>\lambda_*$ with $\lambda\max(1,s-1)<1$. Then (PW.8) holds. For sectors of every finite half-angle, failure of (PW.10) would give a subsequence with $L_N$ bounded by one fixed power of $N$; choose $\lambda$ correspondingly small. This proves all the stated consequences.

These are criteria on **one physical geometry and its true modes**. In the wide-sector result it is important not to infer that all-order agreement by itself gives (PW.8). In particular estimates for each fixed derivative order in a constructive sequence do not provide the uniform control in the order that is being tested.
