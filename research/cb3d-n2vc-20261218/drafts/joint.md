# Lemma G1. Orthogonal parity rows at either real rank

## statement

Use F1 through F4 above. Write $\tau=kT$, $s=k\rho\sqrt{1-\mu^2}$ on the open propagating band, $K_p=K(-is)$ there, and put
\[
 c(\mu)=\frac{\cosh(\tau\mu)}{\cosh\tau},\qquad
 l(\mu)=\frac{\sinh(\tau\mu)}{\sinh\tau},\qquad
 A_c=\frac{2\cosh^2\tau}{1+\mathsf I_0(2\tau)},\quad
 A_l=\frac{2\sinh^2\tau}{\mathsf I_0(2\tau)-1}.
\]
For $a=c,l$ set
\[
 E_a=\frac{k}{\pi}\int_{|\mu|>1}|f(\mu)|K(k R_B\sqrt{\mu^2-1}) |a(\mu)|\,d\mu,
 \qquad E_0=\frac{2M}{\pi k(\Delta-T)^2}.
\]
At every prescribed $0<T<\Delta$ a match at either rank requires
\[
   I>R_B\{A_c(1-E_c)_+^2+A_l(1-E_l)_+^2\},\qquad E_c\le E_l\le E_0.    \tag{G1}
\]
Here $x_+=\max(x,0)$. In particular $A_l>A_c>1$. For fixed inner data and $0<\theta<1$, substituting $T=\theta\Delta$ and $E_0$ for both costs gives an upper radius threshold determined by a single scalar equation.

## proof

Use the two zeros of F1. Take the sum and the difference (lower height minus upper) of (F4), normalized respectively by $2\cosh\tau$ and $2\sinh\tau$. The incident term is the *same* $e^{ikx}$ both times. The two propagating rows on the complex space $L^2[-1,1]$ have kernels $(k/\pi)e^{ik\mu x}K_p a$. They are orthogonal by parity even if $f$ has no symmetry. Since
\[
 \int_{-1}^1\frac{a^2}{\sqrt{1-\mu^2}}\,d\mu=\frac{\pi}{A_a},
\]
F3 bounds their squared norms by $k/(2\rho A_a)$. Each absolute output must be at least $(1-E_a)_+$ by the positive decreasing kernel off the band. Apply Bessel's inequality with $\|f\|^2=2I/k$, then use $\rho>R_B$ and $I>0$. This proves the strict sign also when both lower estimates vanish.

For $m\ge1$, $c(m)\le l(m)\le m e^{\tau(m-1)}$ by monotonicity of tanh and concavity of $1-e^{-2\tau m}$ with value zero at $m=0$. With $\lambda=\sqrt{m^2-1}$, $m\,dm=\lambda\,d\lambda$. Using $|f(\pm m)|\le M e^{kR_A\lambda}$, the same double integral as in F4 gives $E_l\le E_0$. In the open band $|l|<c<1$, and both absolute weights decrease strictly as $\tau$ increases at $0<|\mu|<1$ by the strict increase of $v\tanh v$ and $v\coth v$ for $v>0$. The integral formula proves the assertions about $A_c,A_l$. With $T=\theta\Delta$, the right side using $E_0$ is continuous, zero for small gaps and strictly increasing from zero to infinity once positive. Its unique crossing of I bounds $\Delta$ strictly from above.

# Lemma G2. The rank-one companion costs a second row

## statement

At rank one use F4 and $H(-\mu)=\overline{H(\mu)}$, with $\|H\|^2=kI/2$ on the propagating interval. Set $J=J_0(s)$ and $B_p=(2/\pi)\Re K_p$. Use the point $(\rho,x+iT)$ from F1. Put $\vartheta=kx+\arg\alpha$ and
\[
 E=\frac{2}{\pi}\int_{|\mu|>1}H(\mu)K(k\rho\sqrt{\mu^2-1})e^{ik\mu (x+iT)}\,d\mu,
 \quad e=(\Re E/\cosh\tau,\Im E/\sinh\tau)^t,
\quad
 Z=\begin{pmatrix}\cos\vartheta&-\sin\vartheta\\-\sin\vartheta&-\cos\vartheta\end{pmatrix}
      -\binom{0}{1}e^t .
\]
Writing $\|\cdot\|_*$ for the sum of singular values, one necessarily has
\[
 I>\rho A_c\|Z\|_*^2\ \ge\ \rho A_c \max(1,2-E_l)^2,\qquad
 \rho>R_B,\qquad \min_{\bar A}y_3-M\le x\le\max_{\bar A}y_3+M .        \tag{G2}
\]
Consequently $I>R_B A_c\max(1,2-E_0)^2$ for every $0<T<\Delta$. The latter bound, with $T=\theta\Delta$, also has a unique threshold in $\Delta>0$ if $I>R_A$ and already contradicts a match if $I\le R_A$.

## proof

Write $He^{ik\mu x}=h_c+ih_l$ with real even and real odd parts on the real line. The two equations (F5), split at the upper complex height, give
\[
  Z=\int_{-1}^1 \binom J{B_p} (c h_c,\,-l h_l)\,d\mu .
\]
Indeed the imaginary part of the first integral in (F5) is $-\int J h_l\sinh(\tau\mu)$ and the companion row has target $-Q_0-E$. The norm of the normalized tail vector is bounded by $E_l$: its integrand is $(2/\pi)K(c h_c,-l h_l)^t$ off the band with $c\le |l|$ there and $2|H|=k|f|$. The first row of Z has length one, while the unperturbed matrix has two unit singular values, so the triangle inequality gives $\|Z\|_*\ge\max(1,2-E_l)$.

On the band $|l|\le c$. Use the triangle inequality for the nuclear norm, the product formula for a rank-one matrix, and scalar Cauchy–Schwarz. This gives
\[
 \|Z\|_*^2\le\int c^2(J^2+B_p^2)\,d\mu\ \int |H|^2\,d\mu
  < \frac{2}{k\rho A_c}\frac{kI}{2}.
\]
Indeed $J^2+B_p^2=4|K_p|^2/\pi^2$, and F3's ray estimate is strict for each $s>0$ because $|2+iv|>2$ at $v>0$ on the rotated ray. For the x bound, at the lower zero of F1 use $|\Im r|\le T$ and $|r|^2\ge\Re(r^2)>(x-y_3)^2$. The outgoing layer must equal the plane of modulus $e^\tau$, forcing the stated distance bound to the height interval. The threshold claim follows by strict increase, as in G1, with the right-hand limit at gap zero equal to $R_A$.

# Lemma G3. Simultaneous interpolation and the flux budget

## statement

Under G2 take $t>0$, $d_t=t(1+\mu^2)+(1-\mu^2)$, and use the real Hilbert space of Hermitian functions on $[-1,1]$ with inner product $\Re\int d_t H_1\bar H_2$. For any finite set of real double height zeros of $W=\Re(\alpha U)$ in its entire representation (including open wall radius extrema), take the two rows
\[
 J e^{-ik\mu x}/d_t,\quad -i\mu J e^{-ik\mu x}/d_t
 \quad\text{with targets }\cos\vartheta,\ -\sin\vartheta .
\]
At any upper nonreal height zero of the entire W take
\[
   J e^{-ik\mu x} c/d_t,\quad -i J e^{-ik\mu x} l/d_t
   \quad\text{with targets }\cos\vartheta,\ -\sin\vartheta .
\]
Use each point's own $\rho,x,T$, including any further known W contact. For the points of F1 include also both rows with $B_p$ replacing $J$ and targets the second row of $Z$. Use only one calibrated phase and one actual continued H for every tail. Write $K_t$ for the real Gram matrix of all the listed vectors and b for the target column.

Take $X=U_z/k-iU,\ Y=U_\rho/k$. Write $\Gamma_F=\int_{\partial B}\Im(\bar F\partial_{\nu_B} F)\,dS$. For any common budget $\Gamma_X^2/D_X+\Gamma_Y^2/D_Y\le \mathcal B$ with finite positive $D_X,D_Y$ (e.g. when supplied by a shell estimate), necessarily $b\in\operatorname{Ran}K_t$ and
\[
 \frac{8\pi}{k}b^t K_t^\dagger b
 \ \le\ t\Gamma_X+\Gamma_Y
 =\frac{8\pi}{k}\|H\|_{d_t}^2
 \ \le\sqrt{\mathcal B(t^2D_X+D_Y)} .                                \tag{G3}
\]
A procedure separating the new companion equations from the standing-wave interpolation is given in the proof.

## proof

The entire representation follows by the real part of the sine layer identity in F4 (equivalently take the real part of the rotated outgoing formula there on $\rho>R_A$ and continue the real solution). Its right side is entire by the Bessel series. On either wall take real exterior limits, and differentiate tangentially at a radial extremum, where the tangent is vertical. The W equations follow by direct real and imaginary parts as in G2, and by $\partial_z/k$ at the double points. In particular for real points the derivative uses $-i\mu$ in the representative because the second argument of the inner product is conjugated. The companion rows follow from G2. All rows are in the Hilbert space by F3's square integrable endpoint bound and $d_t\ge 2\min(t,1)>0$. For the row operator $R$ one has $K_t=RR^*$, whose range equals the range of $R$ by finite-dimensional orthogonality. If compatible, the least norm solution is $R^*K_t^\dagger b$ by orthogonal decomposition into the row span and its orthogonal complement.

For example, start with the standing rows, with least norm solution $H_s$ and row-span projection $\Pi_s$. Let $D$ send H to the remaining companion outputs, with targets $b_d$. Check
\[
  r=b_d-DH_s\ \in\operatorname{Ran}G,\qquad G=D(1-\Pi_s)D^* .
\]
The minimum squared norm increases by exactly $r^tG^\dagger r$ by the same argument in the orthogonal complement. This is a necessity with frozen tails. When only bounds on tails are available one may weaken it by minimizing over the allowed tails. There is no extension assertion for the minimizing interpolant.

The outgoing solutions $X$ and $e^{i\phi}Y$ (azimuth $\phi$) arise from $(\partial_z/k-i)$ and $(\partial_{x_1}+i\partial_{x_2})/k$ annihilating p, with the second expression smooth on the axis. Their amplitudes are $i(\mu-1)f$ and $ie^{i\phi}\sqrt{1-\mu^2}f$. Integrating the imaginary Green identity to infinity, the azimuthal factor contributes no normal derivative on the axial wall. Thus their material fluxes are $2\pi k$ times the integrals of $(1-\mu)^2 |f|^2$ and $(1-\mu^2)|f|^2$. Now $|f|^2=4|H|^2/k^2$ is even. The two identities yield (G3) by projection and by the two-term Cauchy inequality respectively. In unweighted angular norm the real rows at one radius alone are orthogonal with squared norms $I_0,I_2$ (the two moments of $J^2$ of orders zero and two), yielding $kI\ge2(\cos^2\vartheta/I_0+\sin^2\vartheta/I_2)$.

# Theorem. Joint conditional exclusions for one fixed plane

## statement
For the physical hypotheses of F1, the scalar exclusions (G1) hold at both real ranks. In the real rank-one configuration of F2–F4, (G2) is required for at least one common point at each prescribed height, and the simultaneous test (G3) holds with the calibrated H and any budget as specified in G3. If the real shell mode decomposition there is $\Psi=\beta v+\gamma W$ with $g_v\ne0$, then
\[
 \beta=\frac{\int_{\partial B}[(W_\rho/k)\partial_{\nu_B}(v_\rho/k)
 -(v_\rho/k)\partial_{\nu_B}(W_\rho/k)]\,dS}
 {2\pi k\int_{-1}^1 (1-\mu^2)|g_v|^2\,d\mu}.
\]
These conclusions require no restrictions on folds. They exclude ranges of inner data versus outer radius without deciding all cases.

## proof
The numerator multiplied by $\beta$ equals $\Gamma_Y$ by the real and imaginary components of the rotated Y. Its far amplitude gives the denominator times $\beta^2$ since $f=i\bar\alpha\beta g_v$. The denominator is positive by continuity and nonvanishing as a function. The real basis change $v\mapsto av+bW$, $a\ne0$, scales the numerator by $a$, denominator by $a^2$ and $\beta$ by $1/a$, leaving H fixed. Apply G1–G3 at the roots supplied by F1. The real W interpolation with a given aligned H is automatic at its own zeros. The actual additional equations use simultaneous vanishing of the companion and the specified two values of the unit plane. An added incident superposition alters the parity targets and in general also the derivative fluxes.
