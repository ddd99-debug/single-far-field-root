# NLG49-2. Signed survivor multipoles and the exact contributions of every tie

Use the one-sheet, two-oval setting of NLG49-1. For the **truncated** identities allow arbitrary additional ties down to zero, even infinite total charge. Continue to use the real disk chart for $z+i\rho,z-i\rho$, so $X=\bar Y$ on the real lifts. Write $t=-\log|X|$ on a tie, $\alpha=\arg X$, $\beta=\arg Y$, $\Delta=\alpha-\beta$, $\Sigma=\alpha+\beta$. Phase functions are used modulo $2\pi$. Put $\nu=-\Delta_{\mathcal C}\min(t(X),t(Y))$ in the unnormalized potential convention.

## 1. Truncated identities, with no assumed boundary family

For a.e. $s>0$ consider $X=e^{-s}\xi$, $\xi=e^{i\theta}$. In the two sums below take every actual active $Y$ with $t(Y)>s$, counting local degree. For each positive integer $n$,
\[
\begin{split}
 I_n(s)&=\int_0^{2\pi}\bar\xi^n\sum
           ( e^{ns}Y^{-n}-e^{-ns}\bar Y^n )\,d\theta
       =\int_{t>s} \sinh(2nt)e^{-in\Sigma}\,d\nu,\\
 J_n(s)&=\int_0^{2\pi}\xi^n\sum
           ( e^{-ns}Y^{-n}-e^{ns}\bar Y^n )\,d\theta
       =2n\int_{t>s} (t-s)\cos(n\Delta)\,d\nu .                    \tag{1}
\end{split}
\]
In the right sides only genuine ties contribute. The first integral is real by conjugation. Neither the growing factor in $I_n$ nor the subtraction of $s$ in $J_n$ can simply be omitted.

Indeed the portion $t(X)\ge s,\ t(Y)\ge t(X)$ is compact on the actual normalization by NLT43-1 §1. Its active interior is cut out by $\log|X/Y|>0$. It has piecewise analytic boundary for regular $s$ as in NLT43-5, with at most finitely many singular crossings on each such compact truncation. The difference is nonconstant on every retained component, as is seen on its genuine real analytic wall arc by the nonconstant ratio $X/\bar X$. Orient the tie boundary in the **opposite** direction from positive boundary orientation of this active region. Then
\[
                    d\Delta=d\nu
\]
there, by the local holomorphic coordinate $\log(X/Y)$ off its critical points and the jump formula for the minimum. Critical points have no atoms. At the outer cuts $t(X)=s$, positive boundary orientation has increasing $\theta$.

For each integer $l\ne0$ the holomorphic differential $(XY)^l d\log X/i$ has no pole on the truncated region. Its integral on the outer cuts equals the integral on the reversed tie boundary. The actual exchange $X\leftrightarrow Y$ preserves the ties as a set and reverses their specified orientation. Averaging therefore replaces $d\log X/i$ on the tie integral by $(d\log X-d\log Y)/(2i)=d\nu/2$. Apply this with $l=-n$, then subtract the conjugate of the calculation with $l=n$. On the ties $XY=e^{-2t+i\Sigma}$. This proves the first identity. The same boundary calculation with $(X/Y)^n d\log X/i$ less the conjugate of the corresponding integral of $(Y/X)^n d\log X/i$ gives on the ties
\[
                     2i \int_{t>s} e^{in\Delta}\,dt .
\]
Integrate by parts with the primitive $t-s$, zero at each outer cut. At an internal singularity opposite endpoint terms cancel, since these arcs form the effective boundary of the active chain. Equivalently one can cut off small circles at those finitely many points and pass to the limit. The result is $2n\int_{t>s}(t-s)e^{in\Delta}d\nu$ and the imaginary part is zero by exchange. This proves (1) even without persistent branch labels or a smooth family of growing active regions.

## 2. The actual compensated longitudinal dipole

Now assume the finite expanding case. By NLS45-09 the active roots in these coordinates satisfy
\[
         \max_j |Y_j|^{-1}\le C(1+\log(1/s))^{5/2}
\]
for small $s$, since the physical inverse chart has a simple pole at zero. Thus for each fixed $n$ the exponential factors in the left sides of (1) can be replaced by one with total error $o(1)$. There is a distributional outer limit
\[
       B_n(\xi)=\lim_{s\downarrow0}\sum_j
                     (Y_j(e^{-s}\xi)^{-n}-\overline{Y_j(e^{-s}\xi)}^n).
\]
Indeed the sums of the positive and negative powers are holomorphic in the annulus. For the negative powers use Laurent coefficients on the circle $s=1/l$ to bound the $l$-th coefficient, $l\ge1$ sufficiently large, by $C_n(1+\log l)^{5n/2}$, while coefficients of negative index decrease exponentially by moving to a fixed smaller circle. The positive powers are bounded. This also proves convergence against smooth angular tests without interchanging a high-power integral with a pointwise limit.

For $n=1$, take $\psi(X)=c/X+H(X)$ as the physical inverse chart, $c>0$, with $H$ bounded holomorphic on the disk and real-symmetric. The exact signed coordinate $\Im\psi$ has the compensation
\[
 \Im\psi(Y)-P_Y[\Im\psi^*]
       =c\Im(Y^{-1}+Y)=c\Im(Y^{-1}-\bar Y).                        \tag{2}
\]
Here $\psi^*$ is the finite angular boundary value a.e.; the identity follows from the Poisson formula for $H$ and the circle value of $1/Y$. In particular the compensated mode is the one left by the true longitudinal line measurement in N287, not the uncorrected height of a survivor. The boundary calculation by itself does not identify the unknown short-gate payment with this Poisson compensation.

If $1_M|b|^{-n}$ is integrable, then
\[
                  B_n=1_M(b^{-n}-\bar b^n)                          \tag{3}
\]
as an ordinary $L^1$ function. To verify, set $U(x)=\sum_j t(Y_j(x))$. This is positive harmonic on the collar with outer boundary density $1_M t(b)$ and no singular part, by the same physical antecedents as in NLG49-1. Therefore it differs from $P_x[1_M t(b)]$ by a bounded harmonic function near the outer circle: prescribe the finite inner-circle data on a smaller collar and use the zero-outer solution. By convexity
\[
      \sum_j |Y_j|^{-n}\le d e^{n U(x)}
                         \le C_n P_x[\exp(n1_M t(b))].
\]
The right side on concentric circles is uniformly integrable by Poisson approximation in $L^1$. The a.e. radial limits of the unordered roots are their true terminal multisets, by bounded holomorphic symmetric coefficients and N281. Circle outputs contribute zero to the difference in $B_n$, and the only possible other output is the ordinary mark. This proves (3). Without that moment condition (1) remains an Abel calculation. In particular absence of singular **log** measure does not in this proof remove a possible defect in an ordinary first moment.

## 3. Strict signed correlation for two sheets, including the nonsplit case

When $d=2$, N301 gives just the two true ties, on the signed real meridians. They may belong to a common normalization component. On each, $\Sigma=0,\Delta=2\alpha$ and $d\nu=2d\alpha$ for the positive angular traversal. Write $r_i(\alpha)=|X|$ there, $t_i=-\log r_i>0$. Equations (1) give
\[
\begin{split}
 \int \sin(n\theta)\Im B_n\,d\theta
       &=\sum_{i=A,B}\int_0^{2\pi}
              [\,\sinh(2nt_i)-2nt_i\cos(2n\alpha)\,]\,d\alpha>0,\\
 \int \cos(n\theta)\Re B_n\,d\theta
       &=\sum_{i=A,B}\int_0^{2\pi}
              [\,\sinh(2nt_i)+2nt_i\cos(2n\alpha)\,]\,d\alpha>0 .
                                                                  \tag{4}
\end{split}
\]
The strict lower bounds use $\sinh u>u$ for $u>0$. For instance the first at $n=1$ is exactly the sum of the physical annular Dirichlet integrals
\[
                 \sum_i\int_{\mathbb D\setminus\bar O_i}
                                      |1-X^{-2}|^2\,dA_X ,
\]
by radial integration. Under (3), (4) forces a positive-length subset of marks for which $\sin\theta$ and the compensated signed payment (2) have the same nonzero sign. Under the real normalization this says the disk survivor has imaginary part of the opposite sign to the input. Arbitrary independent signed survivor assignments do not suffice.

If $b$ stays away from zero, (3) holds for every $n$ and the first identity in (1) gives
\[
             \operatorname*{ess\,sup}_M |b|^{-1}
                       \ \ge\ \max_{i,\alpha}r_i(\alpha)^{-2}.
                                                                  \tag{5}
\]
Indeed take $n$-th roots and let $n$ grow, using the positive real integrals of $\sinh(2nt_i)$ and continuity. The inequality is automatic for an unbounded inverse survivor. Thus a bounded survivor range still has to extend at least to the squared inverse rim range, in disk units. For a component carrying just one of the loops the same argument applies to its own mark subset separately, by exchange on that component.

## 4. Limits of the mechanism

In larger degree, every regular off-wall tie carries the first factor $\cos(n\Sigma)$ in the real part of (1). This factor need not be one by any of the established comparisons. The nonnegative tie measure alone cannot sign it, and its coefficient $\sinh(2nt)$ can be exponentially larger than $2nt$ in the second test. Even in degree two the signed correlations point in the direction of an allowed ordinary response. They do not annihilate it. In particular the contour calculation applies to proper bounded annular models of the type N68 once the coordinates are symmetrically aligned. It does not force the prescribed pressure primitives at both ends of the same joint chain. The special unit plane in this deduction supplies the high growth bound and the singular log extinction used in §2 via NLS45-09,10, with the mixed obstruction in NRY47-6 §2. The formal contour identities are independent of that incidence. No actual terminal lift has been continued past a one-coordinate death.
