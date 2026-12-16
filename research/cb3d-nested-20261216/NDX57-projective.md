# NDX57-05. Quantitative angular cancellation by holomorphic projective area

Retain NDX57-03 and NDX57-04. Let $D_n=o(1)$ be a radius enclosing the physical images of the real interval and its fixed small complex neighborhoods. Write $J_n(c)=\{s\in J_n:|v'(s)|\ge c n\}$. There exist $r_c>0$, $C_c<\infty$ such that
\[
 \int_{J_n(c)}
       \sup_{|\zeta|\le r_c}\left|\int_{I_p}
                 e^{\sigma(p-i\gamma)\zeta}\,d\nu_s(p)\right|^2 ds
                       \le C_c(nD_n+n^{-5}).                        \tag{1}
\]
In particular the same angular bound with constants depending on the degree holds for each fixed polynomial frequency moment, by Cauchy estimates. This controls a whole disk of tests at each angle and the quantitative error is not divided by a level spacing of the Fourier grid. The proof gives additional control of the coefficient vector itself along the moving low argument.

## 1. Uniform small-energy control

For a nowhere-zero holomorphic vector $f$ on a disk, in any finite dimension, use the projective derivative
\[
     d_f^2=\frac{\|f'\|^2}{\|f\|^2}
                   -\frac{|\langle f',f\rangle|^2}{\|f\|^4}
             =\tfrac14\Delta\log\|f\|^2.
\]
On the unit disk, if $\mathcal B=\int d_f^2\,dA$ is less than an absolute constant, then $\sup_{|z|\le1/2}d_f(z)\le C\sqrt{\mathcal B}$ uniformly in dimension. For a direct proof maximize $(3/4-|z|)d_f(z)$ on the closed radius-$3/4$ disk and denote the maximizing derivative by $m$ and the available radius by $\rho$. If the maximum is positive, on the concentric disk at this point of radius $\rho/2$ about the maximizer the derivative is at most $2m$. Take the smaller radius $r=\min(\rho/2,1/(16m))$. On it the projective image lies in a bounded affine chart after sending the central line to the first coordinate. Indeed along each radius normalize $f$ to norm one and choose phase with derivative orthogonal to the vector. The speed is exactly $d_f$ along that radius and the displacement is at most $1/8$. The affine coordinates $F$ (ratios to the first component) thus have norm less than one, with $d_f\le\|F'\|\le2d_f$ by the displayed formula. Submean gives $\mathcal B\ge c r^2m^2$. Small $\mathcal B$ rules out $r=1/(16m)$ and proves the bound. Rescaling yields the analogous assertion on every fixed disk.

## 2. The true low dependence of all the terms

Omit zero coefficients and set
\[
             f_j(x)=\sqrt{|C_{j,n}|}\,
                          \exp\big(n a_j(x-x_*)/2\big).
\]
This holomorphic vector has $\|f\|^2=E(x)$. Pull the projective derivative back by the univalent angular chart $x(s)$. Its energy on the whole complex parameter strip used here is $O(nD_n)$ since the physical image lies in the enclosing disk and $\int\Delta\log E\le C n D_n$ there by NDX57-04. Let $\mathcal B_s$ be the integral of this energy over a fixed small parameter disk about $s$. Then
\[
                    \int_{J_n}\mathcal B_s\,ds\le C nD_n
\]
by bounded overlap in the real center parameter. For any $s$ with $\mathcal B_s$ small, §1 gives the following estimate uniformly on a fixed smaller disk in $u$:
\[
 \inf_{|\theta|=1}
   \left\|
      \left(\frac{C_{j,n}e^{n a_j(x(s+u)-x_*)}}{E(x(s+u))}\right)_j
       -\theta
      \left(\frac{C_{j,n}e^{n a_j(x(s)-x_*)}}{E(x(s))}\right)_j
   \right\|_{\ell^1}
                                   \le C\sqrt{\mathcal B_s}.         \tag{2}
\]
In fact the corresponding normalized vectors $f/\|f\|$ in Euclidean norm are at distance at most $C\sqrt{\mathcal B_s}$ up to phase. Multiply their componentwise squares by $C_{j,n}/|C_{j,n}|$ and use Cauchy–Schwarz on the difference of squares. This does not divide by the smallest component. In (2) the phase is permitted to depend on $u$. The estimate gives variation of the **entire set of coefficients**, including their relative phases, before the high-variable translation.

## 3. Proof of (1)

Use (2) on a disk where NDX57-04 (2) holds. Multiplication by
\[
       \exp\big(b_j v(s)/n-\gamma n\Re\tau(s)\big)
                 \exp\big(b_j V_n(u)\big),
          \qquad V_n(u)=\frac{v(s+u)-v(s)}n ,
\]
costs a bounded factor in $\ell^1$, since the band and $V_n$ are uniformly bounded. Therefore the actual cancellation (2) of NDX57-04, together with NDX57-03 (3), gives
\[
       \left|\int e^{\sigma(p-i\gamma)V_n(u)}d\nu_s(p)\right|
                   \le C_c\big(n^{-3}+\sqrt{\mathcal B_s}\big).
\]
The factor by which the true vertical weight changes is bounded above and below, and the common phase cancels in modulus. At the large derivative centers, $V_n(0)=0$, $|V_n'(0)|\ge c$, and these holomorphic maps have a common bound on a larger fixed disk. By Taylor's formula and Rouché their images of the small disk contain one fixed disk $|\zeta|\le r_c$. This proves the integrand bound whenever $\mathcal B_s$ is small. At the other points the trivial uniform total variation bound is already $O(\sqrt{\mathcal B_s})$ after adjusting the constant. Squaring and integrating gives (1).

The angular estimate is with respect to the absolute amplitude $E$ of the Fourier synthesis and not the actual pressure. In particular the rate in (1) can tend to zero more slowly than loss from cancellation on a fine grid. Positive Hardy integrability of the short trace by itself gives no reverse comparison in this estimate.
