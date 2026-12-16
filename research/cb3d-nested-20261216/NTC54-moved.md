# NTC54-3. Gradient of the compensated pure action and passage through its pole from moved centers

Keep the true pure assumptions and $Q_D(\alpha)=D_D(\alpha)+\Phi(\alpha)-\mathscr P/|\alpha-1|$ filled in continuously at 1. For some $\delta>0$ and small $t=|\alpha-1|$,
\[
 |Q_D(\alpha)-Q_D(1)|\le C t^\delta,\qquad
                  |\nabla Q_D(\alpha)|\le C t^{-1+\delta}             \tag{1}
\]
where the gradient inequality is a.e. or in local Lipschitz bounds on annuli. Consequently the cofactor Hessian of $Q_D$ is evaluated at the pole against any smooth matrix test by punctured integration with circular holes and **no added distribution there**. Subtracting the constant test matrix at the pole makes the residual integral there absolutely convergent. In particular one can propagate the actual stress across the pole from heat centers different from 1. There is a finite-part prescription below if the leading term $\mathscr P/t$ is kept in the potential.

## 1. First derivatives from the mixed and radial entries

Use $u=\log t$ and the angular variable $\theta$ of NTC54-2. Write $Q=Q_D$ for short. The cofactor formula of NFA53-5 in the orthonormal frame $n,l$ about 1 gives, on small punctured neighborhoods,
\[
 \begin{split}
 Q_{u\theta}-Q_\theta&=-4\pi^2 t^2 E_{nl}-\Im F,\\
 Q_u+Q_{\theta\theta}&=t^2(4\pi^2 E_n-Z_*+\mathcal R_n).
 \end{split}                                                         \tag{2}
\]
The terms are as in NTC54-1. The first ray $L_0$ stays away since $\Im F>0$, and the other is radial from 1 so its mixed entry is zero. Its radial component after multiplication by $t^2$ has angular mass $O(t)$ at each positive radius. These identities hold distributionally. The first follows because the mixed entry of the Hessian is $(Q_{u\theta}-Q_\theta)/t^2$ and cofactor negates that entry.

The first right side has angular $L^1$ norm $O(e^{\delta u})$ for a.e. $u$ by NTC54-2 (3). The second is a family of measures with angular total variation $O(e^{\delta u})$ after decreasing $0<\delta<1$ if necessary. Indeed $Z_*=O(t^{-2+\delta})$ by NFA53-8, and $t\int E_n\,d\theta\le C(1+|\log t|)$ by NFA53-6. The angular ray mass was just noted. It is important here to keep the exact optical constant in the first identity, since without its cancellation the same argument would give only an order-one bound.

Solve the first equation of (2) for $Q_\theta$ backward from a fixed ordinary $u_0$ in this neighborhood. If its right side is $B$, the formula is
\[
    Q_\theta(u,\cdot)=e^{u-u_0}Q_\theta(u_0,\cdot)
                    -\int_u^{u_0}e^{u-v}B(v,\cdot)\,dv .
\]
This is valid in $L^1$ along a.e. slice by the distributional equation and local Lipschitz regularity on punctured annuli. Thus both $Q_\theta$ and $Q_{u\theta}$ have angular $L^1$ norm at most $Ce^{\delta u}$. The angular mean of $Q_u$ is bounded by that order from the second identity in (2). The one-dimensional variation bound on $Q_u$ now gives its essential supremum of the same order. The second identity then gives the same bound on the angular variation of $Q_\theta$. Since this angular derivative has mean zero, its essential supremum has that bound too. This proves the gradient in (1), and integration in $u$ with the established continuity at 1 gives the first estimate.

## 2. Distribution through the pole

Set $\mathcal H=\operatorname{cof}D^2 Q$. Off the pole it is a locally finite measure given by NFA53-5 (4) with the correction
\[
               -\mathscr P(2I-3nn^t)/t^3 .
\]
The total variations of its $nn,nl,ll$ entries on $r<t<2r$ are bounded respectively by $Cr^\delta,Cr^\delta,Cr^{-1+\delta}$ after another harmless decrease of $\delta$. This follows from NTC54-2 and (2), including the ray measure and the signed bound of NFA53-8. In particular
\[
                     \int_{0<t<r}t\,d|\mathcal H|\le C r^\delta.      \tag{3}
\]
For a fixed smooth test $T$, subtraction of $T(1)$ near 1 therefore yields absolute convergence of that portion. For the constant term, or directly for the whole test, integrate by parts once on the punctured disk. The inner-boundary term has size $O(r^\delta)$ by (1), and the integral of $|\nabla Q|$ over the disk is $O(r^{1+\delta})$.

One precise justification without trace assumptions is to replace the sharp inner circle of radius $r$ by a smooth radial cutoff between $r$ and $r+\epsilon$ for $0<\epsilon<r$, with first derivative bounded by $C/\epsilon$. Estimating one derivative by (1) and the other on the test or cutoff gives an error at most $C_T r^\delta$, uniformly in $\epsilon$. The Hessian has no mass on any such sufficiently small circle, since the energy densities are absolutely continuous off the pole and the only cut there is a radial ray. Pass to the sharp disk by bounded convergence on a fixed annulus. The result is
\[
         \langle\mathcal H,T\rangle
           =\lim_{r\downarrow0}\int_{t>r} T:d\mathcal H .
\]
This argument does not assert that the transverse entry is a finite measure up to the pole.

If instead one uses $D_D+\Phi$ before subtracting the leading scalar pole, its cofactor Hessian is given by
\[
 \left\langle\operatorname{cof}D^2(D_D+\Phi),T\right\rangle
    =\lim_{r\downarrow0}\left[
       \int_{t>r} T:d\big(\operatorname{cof}D^2(D_D+\Phi)\big)
                  -\frac{\pi\mathscr P}{r}\operatorname{tr}T(1)
                    \right].                                        \tag{4}
\]
For this formula integrate the Hessian of $1/t$ twice by parts outside a disk. The term from the gradient has leading integral $\pi\operatorname{tr}T(1)/r$ also for the cofactor by linearity and $\int nn^t d\theta=\pi I$. The linear Taylor term in $T$ integrates to zero by oddness. The other boundary term, containing the differentiated test times $1/t$, has the same odd cancellation at constant order, and the remainders vanish. Equivalently one can do this entrywise on the Hessian and then interchange the diagonal entries and negate the mixed terms.

## 3. A shifted wall test with the pole strictly inside the time interval

Take $c\in\mathbb C$ with $0<|c|<|1-c|$. Write $r_0=|c|$, $\theta_0=\arg(-c)$, $u=|\alpha-c|$, $\xi=(\alpha-c)/u$ and choose $R>|1-c|$ beyond the full target range of the actual field measured from $c$. With the mass-one kernel $P_\sigma$ of NFA53-8 put
\[
          T_c(\alpha)=P_{\log(u/r_0)}(\theta_0-\arg\xi)\,\xi\xi^t
                         \quad (r_0<u<R).
\]
Then
\[
 Q_D(0)=
   \big(\mathsf H_{\log(R/r_0)}Q_D(c+R e^{i\cdot})\big)(\theta_0)
   -\lim_{\epsilon\downarrow0}
       \int_{r_0<u<R,\ |\alpha-1|>\epsilon}T_c:d\mathcal H .            \tag{5}
\]
In particular the integrand in (5) includes the complete transverse stress relative to 1 when the two radial directions differ. At the pole $T_c$ is smooth and its value has strictly positive trace. For the uncorrected potential $D_D+\Phi$, replace the integral by its finite part in (4) with this same test. The wall target and outer circle terms then use that uncorrected potential too.

To see (5), the identity $u\partial_u Q+\partial_{\arg\xi}^2Q=u^2\xi^t\mathcal H\xi$ holds in distributions in the annulus, since it is an identity of linear differential operators with smooth coordinate coefficients there. Integrate the heat equation as in NFA53-8, first on $r_0+\eta<u<R$ with its terminal value convolved to $r_0$. For sufficiently small $\eta$ the pole is interior, where (3) and the preceding cutoff argument justify the distribution pairing. At fixed positive distance from the pole, the time slices have no atoms of the stress for $u>0$: the smooth density parts are absolutely continuous, and the cuts are line measures. Near the final point 0 the kernel has at most $C(u-r_0)^{-1/2}$ growth by the elementary heat kernel series. There the negative part of the directional source is bounded below by a constant times minus area by local semiconvexity, so its negative integral is finite. The positive part has a monotone limit as $\eta\to0$, finite by the equation, continuity at the final point and the preceding bounds. This proves the formula for all the specified centers. The same proof with (4) gives the finite-part version.

The moved-center identity takes the pole through the physical wall test, but the pure pole itself is common to both exteriors. Its finite-part subtraction is the same for both at a match. No separation is claimed from the linear shifted identity alone.