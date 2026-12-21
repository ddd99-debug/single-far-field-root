# A quantitative obstruction to iterating the encoded edge directions

This author calculation addresses the specific update (C8)–(C9) in the CR coding manuscript, with the fixed impedance (C3). It uses the setup and finite-order expansions in (R1), (R2), (R7), (C3), (C4), (C7). It does not require a smooth expansion of a normalized error or a lower bound for any fixed finite set of trace readings. The obstruction already applies over finitely many dyadic levels.

## P1. Result

Keep the same actual envelope, experiment, pressure and impedance \(C_*=i\,\mathrm{Id}+J\) as in (C3). Thus \(J\) is bounded with
\[
 \eta=\|J\|\le2\epsilon\mathcal B
        =\frac{\mathcal B}{2(1+\mathcal B)}<\tfrac12,\qquad
                  d=1-\eta>\tfrac12.
\]
At the current room put \(t=\gamma v\), \(\Phi_*=\sum_j\int\overline{t_j} H_*t_j\), \(\tau=\sqrt{\Phi_*}\). As in (C4) write \(v=v^0+v^a\) with \(v^0=\mathcal Rg\), using the same room, \(g\), and the local auxiliary condition \(\partial_n v^0+i\gamma v^0=g\). Define
\[
                    t_0=\gamma v^0,\qquad \Phi_0=\|t_0\|_2^2 .
\]
This is a simultaneous comparison quantity computed on the actual current room. The objective used for the step and for recording the decrease is always \(\Phi_*\). No gains from different objectives are added.

Assume the current states lie in a compact smooth family with positive margin in a common safe reference graph chart, as for the conditional cost implication following (C9). The argument only needs the finite-order uniform bounds identified below. Use at each positive small state the actual successful direction of (C8), with the following properties.

* The order is \(e=1+\alpha_p\), \(p=5\) or \(6\). The radial moment removes every other degree in the product expansion below \(D_0=2-1/16\), in particular the constant and linear terms. In current wall coordinates the unnormalized speed has the form \(\pm\psi_e(y/r)L_{nl,i}(\theta)/J_I\) of (C8), with \(\int |L_{nl,i}|=1\).
* Put \(E_*=1+57/128\). The scale satisfies \(r\to0\) and \(n^{P+1}r^{D_0-E_*}\to0\) as \(\tau\to0\). These limits hold for the displayed (C8) choices with fixed exponents. They hold also for varying positive \(\beta,\kappa\) satisfying the same strict exponent inequality and \(r\to0\). Indeed \(n\le2\tau^{-2\kappa}\), \(r=\tau^\beta\), and
  \[
     n^{P+1}r^{D_0-E_*}\le
       2^{P+1}r^{(D_0-E_*)/(2P+3)} .
  \]
  The estimate uses the small-state scale selection of (C8). An imposed minimum scale index \(n_0\) can be absorbed in the constant.
* Denote by \(M>0\) the signed leading gain from (C7) for the unnormalized speed, including \(r^{1+e}\). Thus \(M\ge c\tau n^{-P-1}r^{1+e}\) with \(c>0\) uniform. For the full directional gain the error in using \(M\) has absolute value at most \(\theta_0 M\), with \(\theta_0=1/2\) or smaller. This is exactly the small-remainder condition used for (C8), since the error estimate before taking the favorable sign is two-sided.
* Transfer to the common reference height and multiply by a positive scalar to have \(C^1\) norm at most one. Denote this reference increment by \(h\), \(u=-D\Phi_*[h]>0\). Make the actual step \(w\mapsto w+q h\) with \(0<q\le C u\) for a fixed finite \(C\). The step \(q=c u\) in the coding proof is included.

Then for any fixed
\[
                a>\frac{\theta_0}{1+\theta_0},\qquad a<d ,
\]
all sufficiently small such steps satisfy
\[
  \Phi_0(w)-\Phi_0(w+qh)
       \ \le\ a\big(\Phi_*(w)-\Phi_*(w+qh)\big),\qquad
              \Phi_*(w+qh)<\Phi_*(w).                                  \tag{P1}
\]
Consequently every finite stretch from a sufficiently small \(\Phi_{*,i}>0\) to \(\Phi_{*,f}\), on which these assumptions hold at each step, satisfies
\[
               \frac{\Phi_{*,f}}{\Phi_{*,i}}\ge
                        \frac{d-a}{d^{-1}-a}>0 .                       \tag{P2}
\]
In particular four successive halvings are impossible with the original half-remainder threshold. Indeed the right side tends as \(a\downarrow1/3\) to a number strictly larger than \(1/10\) since \(d>1/2\). If the full relative remainder tends to zero, any fixed small \(a>0\) is available at sufficiently small states. Then the lower bound tends as \(a\downarrow0\) to \(d^2>1/4\), so even two successive halvings are impossible. These conclusions apply equally to stretches crossing the indicated total factors in more steps.

The bounds do not exclude different velocities or choices for which an uncancelled contribution from the local problem is of leading size. They give no positive lower bound on \(\Phi_*\) over arbitrary geometries.

## P2. Uniform comparison without a geometry-dependent inverse norm

Let \(B=\gamma\mathcal R\) be the local Robin-to-trace operator, acting separately on each component. Use the complex inner product \(\langle x,y\rangle=\int\bar x y\), summed over components. The imaginary part of the local variational equation for arbitrary complex datum \(f\) gives
\[
                   \Im\langle Bf,f\rangle=\|Bf\|^2 .
\]
Thus \(S=\mathrm{Id}-2iB\) is isometric, by expanding the square and using \(\Im\langle f,Bf\rangle=-\|Bf\|^2\). From (C4), \(t_0=t+BJt\). Put
\[
                A=t-\tfrac i2 Jt,\qquad D=\tfrac i2 SJt.
\]
Then \(t_0=A+D\), \(\|D\|=\|Jt\|/2\), and
\[
 \|A\|^2-\|D\|^2=\|t\|^2+\Im\langle t,Jt\rangle
                       =\Phi_*\ \ge d\|t\|^2 .
\]
If \(\tau>0\), \(\rho=\|D\|/\tau\le\eta/(2\sqrt d)\). The triangle and reverse triangle inequalities place \(\|t_0\|/\tau\) between \(\sqrt{1+\rho^2}-\rho\) and \(\sqrt{1+\rho^2}+\rho\). Evaluating at the upper bound for \(\rho\) gives
\[
                         d\Phi_*\le\Phi_0\le d^{-1}\Phi_* .              \tag{P3}
\]
Both sides vanish together at \(\tau=0\). There is no dependence in (P3) on proximity to a Dirichlet eigenvalue, on the trace-to-solution operator norm or on the chamber shape.

## P3. What the moment direction actually changes

Write \(b=b^0+b^a\) for the buried normal derivatives in (C4). For clarity, (R7) for \(b^0\) has just constant and linear terms below \(D_0\) with remainder \(O(y^{D_0})\), uniformly on the indicated family. This is the local problem with real input \(g\), including its \(sG+O_*(s^{2-1/16})\) expansion and no fractional feedback. For \(b^a\), the six-power expansion and **all** its coefficient and remainder bounds at this finite order have size \(O(\tau)\) by (C4) and its finite-regularity estimates for \(Jt\).

By (R2) for the two problems, the integrand for \(-D\Phi_*+D\Phi_0\) is
\[
 \Im\big(2(b^0)^t b^a+(b^a)^t b^a\big).
\]
Every term has a correction factor. Hence the error of its finite expansion below \(D_0\) is bounded by \(C\tau y^{D_0}\), without a loss in the power of \(\tau\). Terms of higher degree from products of the displayed coefficients satisfy the same bound in a small collar. The coefficient of \(y^e\) for \(e=1+\alpha_p\) is precisely that of the full integrand, because the local product has no term there. Applying the very same moment and sign as in (C8), the unnormalized difference of directional gains therefore equals
\[
                   M+O(\tau r^{1+D_0}).
\]
The angular integral uses the unit \(L^1\) bound, and dividing by \(J_I\) in the speed removes the actual area density. Relative to \(M\) the error is at most \(C n^{P+1}r^{D_0-e}=o(1)\). No claim that the full integrand has remainder \(O(\tau y^{D_0})\) is needed here.

Under transfer to the reference increment both gains and the leading number \(M\) are multiplied by the same positive normalizing factor. Write the scaled leading number as \(\widetilde M\), and \(u_0=-D\Phi_0[h]\). We have
\[
   u-u_0=(1+o(1))\widetilde M,\qquad
   (1-\theta_0)\widetilde M\le u\le(1+\theta_0)\widetilde M.
\]
It follows, including when the local problem increases, that
\[
           u_0\le\left(\frac{\theta_0}{1+\theta_0}+o(1)\right)u .       \tag{P4}
\]
This is the key distinction between a positive instantaneous gain of the coded objective and the simultaneous decrease needed of its local comparison quantity.

## P4. Actual nonlinear step

Use the fixed chart and the tapered extension in the last part of the Robin proof. Both trace maps, written \(T(w)=t\), \(T_0(w)=t_0\), have uniformly bounded first and second derivatives from the reference \(C^1\) norm to \(L^2(\Sigma)^2\) on a neighborhood of the compact family. Indeed both pulled forms have the same smooth functions of the volume deformation matrix and unchanged boundary operators. Each has continuous inverse by the same coercive-plus-compact argument and imaginary uniqueness as in (R1). Operator inversion and compactness give the asserted derivative bounds on a common neighborhood. In particular \(u\le C_1\tau\), so \(q\to0\) and the entire segment is in this neighborhood.

In fact \(\|DT(w)h\|_2=o(1)\) uniformly for these normalized directions as \(r\to0\). The supports on the reference wall lie in a collar of size \(O(r)\) by uniform graph comparison. The tapered extension has uniformly bounded first derivatives and is supported in a volume tending to zero. In the pulled variational equation for the first derivative, the right hand side consists of differentiated bulk coefficients applied to \(v\), with zero boundary contribution. Its dual norm is bounded by a fixed constant times the \(H^1\) integral norm of the pulled field on this shrinking set. Those fields form a compact subset of \(H^1(Q_{\rm ref})^2\) by continuity on the compact family. Their integrals there tend uniformly to zero by a finite net and absolute continuity for each element. The uniform inverse and trace bounds prove the claim.

Taylor expansion of \(T\) in the fixed Hilbert trace space gives
\[
 \Phi_*(w+qh)=\Phi_*(w)-qu
    +O\!\left(q^2(\tau+\|DT(w)h\|_2^2+q^2)\right).
\]
Here the quadratic trace remainder is bounded by \(Cq^2\) and the change of trace has squared norm at most \(2q^2\|DT(w)h\|_2^2+2C^2q^4\). Since \(q\le Cu\) this yields
\[
                   \Phi_*(w)-\Phi_*(w+qh)=(1+o(1))qu .
\]
For the local quantity one needs only the lower tangent inequality for a squared norm. Expand \(T_0(w+qh)\) to first order, keep the nonnegative squared change or drop it for a lower bound, and use (P3). The result is
\[
                \Phi_0(w)-\Phi_0(w+qh)\le q u_0+C\tau q^2 .
\]
Together with (P4) this proves (P1). This one-sided estimate avoids any assumption that the local second derivative is positive.

Finally sum (P1) over the actual steps and use (P3) at the two endpoints. This gives
\((d-a)\Phi_{*,i}\le(d^{-1}-a)\Phi_{*,f}\),
proving (P2). All constants are uniform under the prescribed assumptions. The same differential comparison follows from (P4) alone for a piecewise smooth trajectory following such directions up to positive rescaling.

## P5. Variants, including bounded radii and high-frequency escape

The preceding proof allows the half-remainder condition exactly as used in (C8), with shrinking \(r\). There is a version that uses a slightly specified choice of the constants in (C8) and does not require \(r\to0\).

Suppose the absolute error bounds for the local integrand and the difference integrand in P3 are added before imposing the half-remainder threshold. This is legitimate in (C8). The local expansion remainder has size \(C_\kappa\tau^{1-\kappa} y^{D_0}\) by (C5) for \(\Im v^0\), and the difference remainder has size \(C\tau y^{D_0}\) by P3. After normalization this choice gives
\[
                  |u_0|+|u-u_0-\widetilde M|
                        \le\theta_0\widetilde M.
\]
For \(u_0>0\) we have \(u\ge(1-\theta_0)\widetilde M+2u_0\) and \(u_0\le\theta_0\widetilde M\), so \(u_0/u\le\theta_0/(1+\theta_0)\). For \(u_0\le0\) the bound is immediate. Without any shrinking-support estimate, choose the fixed upper step constant \(q/u\) small enough that the uniform second derivative bound of \(\Phi_*\) gives an actual decrease at least \(9qu/10\). The local lower tangent inequality in P4 remains valid. Thus (P1) and (P2) follow with any \(a>\tfrac{10}{9}\theta_0/(1+\theta_0)\) less than \(d\), at small enough levels. For \(\theta_0=1/2\) this still rules out four halvings, since at \(d=1/2,\ a=10/27\) the right hand side of (P2) is \(7/88>1/16\).

Under either comparison there is an additional obstruction for errors escaping to high frequencies. If along a sequence of such stretches both endpoint traces divided by their respective \(\tau\) tend weakly to zero in the fixed trace space, compactness of \(J\) gives \(\|Jt\|=o(\tau)\) at both endpoints. Indeed \(J\) is the operator norm limit of finite-rank sums in (C3). Then the identity of P2 gives \(\Phi_0/\Phi_*\to1\) at both endpoints, using \(\|D\|=\|Jt\|/2\). Summing (P1) with any fixed \(a<1\) as above forces \(\Phi_{*,f}/\Phi_{*,i}\to1\). Thus the proposed direction cannot even obtain a fixed relative decrease along stretches having this property.

For arbitrary alternative steps an exact necessary budget is also visible. Write \(D_{0,j}\) and \(D_{*,j}\) for the two actual decreases on step \(j\). Over a stretch with ratio \(\xi=\Phi_{*,f}/\Phi_{*,i}\) one necessarily has
\[
 \sum_j (D_{0,j}-aD_{*,j})\ \ge\
        \big((d-a)-(d^{-1}-a)\xi\big)\Phi_{*,i}.                        \tag{P5}
\]
At the moment steps of (P1) every summand is nonpositive. Replacing the failed steps therefore requires a quantitatively positive contribution from other motions if one seeks a much smaller ratio. In particular a summable geometric cost derived solely by iterating the displayed small-remainder directions cannot by itself give an invariant family. This conclusion is specific to those directions and bounds, even with a spanning \(G\). It is not a contradiction to stationarity exclusion, existence of some isolated descending steps or the possibility of an exact match.
