# Nonlinear obstruction on the actual wall for the concentrated helical profile

This chapter tests the boundary layer of **cost15-local** against exact matching. It excludes a leading profile and a class of smaller corrections, without continuing a correction through the true wall. The obstruction is a quadratic term detected by the angular mean. It works even though the first-order angular mean passes identically. It does not treat arbitrary angular mixtures.

## 1. Statement

Fix the field $\dot Y$ of (AT1)–(AT7), with $t,n,L$ fixed as there. In the holomorphic chart of that construction write $z=\sigma+i v$ and retain $\eta=\bar z$. The first reference wall is $v=0$, and
$$
       P_0(\sigma)=V_v(\sigma,0)=\sqrt b\,\sigma+O(\sigma^2).
$$
Here $V$ is (AR3a) expressed in this chart. In particular $Y_0=e^{i\theta}V$. Use the following constants and positive function for $s>0$:
$$
 A=L t^\alpha e^{-i\phi},\qquad A_0=\Re A>0,\qquad
 E(s)=\exp[-A_0 s^{-\alpha}],\qquad \alpha=1/8 .                  \tag{AU1}
$$

Suppose a real smooth graph $v=k(\sigma,\theta)$ is flat along $\sigma=0$ relative to the reference. Suppose $Y/\sqrt\rho$ is a true Helmholtz solution on the upper side $v>k$ in a neighborhood of the entire seam, smooth to the wall, with $Y=0$ there and the same jets as $Y_0$ to every order at the seam. Fix a real $\lambda\ne0$ and put
$$
                    R=Y-Y_0-\lambda\dot Y .
$$
All fields are in the physical chart, without flattening this new graph. The explicitly known $\dot Y$ is available on this whole side near the seam, since the slightly enlarged angular sector of (AT4) contains it. In that sector $\dot Y$ is smooth and flat at the tip for the fixed parameters.

**Claim.** It is impossible that for some $m>2+2\alpha$ all the following bounds hold on the actual wall for $s=|\sigma|\downarrow0$:
$$
   |R(\sigma,k,\theta)|\le C s^m E(s),\qquad
   |\nabla R(\sigma,k,\theta)|\le C s^{m-1-\alpha} E(s).           \tag{AU2}
$$
Here $\nabla$ includes the two meridian derivatives and $\partial_\theta$. In fact only the trace and the outward conormal derivative in the equation below are needed. In particular a correction with any strictly faster exponential coefficient, for both quantities, cannot work. The constants in this result need not be uniform in the profile parameters. We do not require $R$ on $v<k$ and we do not assume its angular frequencies are bounded.

## 2. The compulsory mean of the correction

Let $F=\Re(e^{-i\theta}\dot Y)$, $W=\Im(e^{-i\theta}\dot Y)$, and denote the average over the full angular circle by brackets. At fixed $\sigma,v$ both averages are zero. On the negative reference arm $\sigma=-s$,
$$
 B(-s)=\exp[\,2L\cos\phi-A s^{-\alpha}
                                    - L e^{i\phi}t^{-\alpha}s^\alpha\,].
$$
The unswapped terms of $\dot Y$ have there the trace described in **cost15-local**. All swapped terms, as well as all the terms on the positive arm, have for some $\delta>0$ bounds $C\exp[-(A_0+\delta)s^{-\alpha}]$, also after any fixed finite number of derivatives with a smaller $\delta$. Indeed (AT6) uses the radial segment. At each of the other arms the limiting value of the cosine in (AT3) is strictly larger than $\cos\phi$, and the reflected chart radius is $s(1+O(s))$. The same estimate holds between these arms and their displacements by any flat graph. On the first negative arm and up to its flat displacement, derivatives of order $j$ have bounds $C_j s^{-j(1+\alpha)}E(s)$, for the meridian derivatives. This follows from (AT6) and Cauchy estimates with complex radii $c s^{1+\alpha}$, because the exponent in the bound changes by at most a constant there. These estimates are local as $s\downarrow0$, with $n,L,t$ fixed.

For the derivative of the imaginary part one needs the cancellation of the two large diagonal derivatives. With $D_\pm=D_{1\pm n}$ and $c_\pm=c_{1\pm n}$ from (AT4), set
$$
 I(\sigma)=\int_0^\sigma
   [\,c_+(\xi,\sigma)D_+(\xi,\sigma)
                   -c_-(\xi,\sigma)D_-(\xi,\sigma)\,]\,d\xi .
$$
At $z=\eta=\sigma$, $\partial_v D_\pm=iB'-2i\partial_\eta D_\pm$ and the difference of the last two $\eta$ derivatives is $I$. Thus, writing $O_{\rm fast}$ for an error with the strictly larger exponential coefficient above,
$$
 F(-s,0,\theta)=t^2\Re(e^{in\theta}B(-s))+O_{\rm fast},\qquad
 W_v(-s,0,\theta)=-t^2\Re(e^{in\theta}I(-s))+O_{\rm fast}.          \tag{AU3}
$$
The nonzero contrast at the tip is $K_0=c_+(0,0)-c_-(0,0)=n/b^2>0$. We have
$$
      I(-s)=-\frac{K_0}{\alpha A}\,s^{1+\alpha}B(-s)(1+o(1)).     \tag{AU4}
$$
In fact, for $0<r\le s$ the radial supremum of $|B|$ up to $-r$ is $|B(-r)|$ for small $s$. Equation (AT4) and its bound give
$D_\pm(-r,-s)=B(-r)+O(s^2|B(-r)|)$. The coefficients differ from their tip values by $O(s)$. To integrate the leading term, put $r=s-s^{1+\alpha}y$. For fixed $y$ the ratio $B(-r)/B(-s)$ tends to $\exp(-\alpha A y)$ and its magnitude is at most $C\exp(-\alpha A_0 y)$ by convexity of $r^{-\alpha}$. Dominated convergence yields (AU4), including the estimates for the errors.

Now impose the real part of the exact wall condition. The factor
$V(\sigma,k)=k(P_0(\sigma)+O(k))$ has $|P_0+O(k)|\ge c s$ by flatness. Consequently $|k|\le C s^{-1}E(s)$, by (AU2) and the field bounds. Substitution once more gives
$$
              k=-\lambda F(\sigma,0,\theta)/P_0(\sigma)
                                      +O(s^{m-1}E(s)).
$$
Here and below any fixed inverse power of $s$ times $E(s)^2$ is negligible in comparison with $s^{m-1}E(s)$. Put
$$
 G(\sigma)=\left\langle
             \Im(e^{-i\theta}R(\sigma,k(\sigma,\theta),\theta))
            \right\rangle .
$$
The imaginary condition gives $G=-\lambda\langle W(\sigma,k,\theta)\rangle$. At $v=0$ the average vanishes. By Taylor expansion, (AU3)–(AU4) and the preceding estimate on $k$,
$$
 \begin{split}
 G(-s)&=-\frac{\lambda^2 t^4}{2P_0(-s)}
                    \Re(\overline{B(-s)} I(-s))
                              +o(s^\alpha E(s)^2)\\
      &=-c_* s^\alpha E(s)^2(1+o(1)),\qquad
                  G(s)=o(s^\alpha E(s)^2),                       \tag{AU5}\\
 c_*&=\frac{\lambda^2 t^4 K_0 e^{4L\cos\phi}}
              {2\sqrt b\,\alpha}\Re(1/A)>0 .
 \end{split}
$$
For this estimate the derivative of $W$ on the first negative arm is $O(s^{1+\alpha}E)$ by (AU3)–(AU4). Hence the stated error in $k$ contributes $O(s^{m+\alpha}E^2)$. The quadratic Taylor remainder in the shift of $W$ is bounded by a fixed inverse power of $s$ times $E^3$. On the positive arm the strict improvement in exponential coefficient suffices. Thus (AU5) is a forced sign for the actual mean of the remaining trace. It did not use a nonzero first-order mean discrepancy.

## 3. Singular tests in the true fluid

The physical conjugated operator in these coordinates has the form
$$
 \mathcal L=\partial_\sigma^2+\partial_v^2+
                \omega(\sigma,v)\partial_\theta^2+w(\sigma,v),
 \qquad \omega>0 ,
$$
with coefficients independent of $\theta$, analytic in the meridian. Thus $\mathcal L R=0$ and the divergence matrix is $\operatorname{diag}(1,1,\omega)$. For a positive even integer $p$ we construct $e^{-i\theta}X_p$ solving the same equation in the upper sector. The function $X_p$ is real. In $z,\eta$ variables the scalar equation for this mode is $X_{z\eta}=c(z,\eta)X$ with $c=c_1$ of (AT4).

For independent complex variables in a fixed polydisc let
$$
 D(z,\eta;\xi)=1+
       \int_\xi^z\int_\xi^\eta c(r,s) D(r,s;\xi)\,ds\,dr .
$$
Successive substitution with the two ordered segments gives convergence with two factorials in the denominator. Thus $D$ is analytic in all three variables and $D(z,\xi;\xi)=D(\xi,\eta;\xi)=1$. On the real slice put
$$
        X_p=\Re\left(\frac{1}{2i}
           \int_\eta^z \xi^{-p}D(z,\eta;\xi)\,d\xi\right).         \tag{AU6}
$$
Choose $\arg z$ between $-\epsilon$ and $\pi+\epsilon$ and take $\arg\eta=-\arg z$. The path goes from that angle to $\arg z$ via angle zero, for instance along the circle of radius $|z|$. This convention covers the actual upper fluid near the tip by flatness of the graph. Away from zero it gives a locally holomorphic function of $z,\eta$ before taking the real part, by deforming the endpoints. Differentiating first in $z$ gives the upper endpoint $z^{-p}$ inside the prefactor, independent of $\eta$. On differentiating in $\eta$ the lower endpoint contribution of the remaining integral is zero since $D_z(z,\eta;\eta)=0$. The equation for $D$ now proves the required equation. Taking the real part on the real slice is valid because the scalar coefficients there are real.

On either side of the graph with $\sigma\ne0$ close to zero, compare the integral at $v=k$ to the vertical segment from $\sigma-i k$ to $\sigma+i k$. For $\sigma>0$ these paths agree up to deformation. For $\sigma<0$ there is one additional full circuit about zero. It may be taken at a fixed small positive radius in the polydisc, giving an error bounded by $C^p$ including first derivatives. Every point of the vertical segment has modulus at least $s=|\sigma|$. Its endpoint values of $\xi^{-p}$ differ from $\sigma^{-p}$ by at most $p|k|s^{-p-1}$. Differentiating the segment integral by its endpoints, using the diagonal normalizations of $D$, therefore gives
$$
 \begin{split}
 |X_p|&\le C |k|s^{-p}+C^p ,\\
 |(X_p)_v-s^{-p}|+|(X_p)_\sigma|
       &\le C (p+1)|k|s^{-p-1}+C^p .                            \tag{AU7}
 \end{split}
$$
The derivatives in (AU7) are spatial derivatives before substitution of $k$. Constants are independent of $p$. In particular no continuation of the unknown residual across the moved wall has entered the construction.

## 4. Moment contradiction

Apply the bilinear Green identity to $R$ and $e^{-i\theta}X_p$ on the actual side, between two meridian circles about the tip. The outer one is fixed small. Its contribution is bounded by $C^p$ using the circular path in (AU6). The inner one tends to zero for each $p$, since (AU6) has at most a fixed power singularity for that $p$ and the residual and its first derivatives are flat. On the graph the outward conormal times graph area is the operator
$$
             k_\sigma\partial_\sigma-\partial_v
                                  +\omega k_\theta\partial_\theta
$$
times $d\sigma\,d\theta$. Its action on the test is $-e^{-i\theta}s^{-p}$ plus the errors given by (AU7) times bounded factors. The second Green term uses $X_p$ itself. Take imaginary parts, integrate around the circle, and restrict the graph integrals to $|\sigma|<r_0$ for a fixed sufficiently small $r_0>0$, absorbing the exterior pieces into $C^p$. From (AU2), (AU7) and $|k|\le Cs^{-1}E(s)$ we get
$$
 \left|\int_0^{r_0} s^{-p}\big(G(-s)+G(s)\big)\,ds\right|
 \le C^p + C\left[(p+1)J_p(m-2)+J_p(m-2-\alpha)\right],
 \qquad
 J_p(d)=\int_0^{r_0}s^{d-p}e^{-2A_0s^{-\alpha}}\,ds .             \tag{AU8}
$$
Every term on the right uses only data in the actual fluid and on its own wall. On the left (AU5) gives a lower bound $c_*J_p(\alpha)/2$ after decreasing $r_0$.

For fixed $d$, the substitution $x=2A_0 s^{-\alpha}$ gives
$$
 J_p(d)=\frac{(2A_0)^{(d+1-p)/\alpha}}{\alpha}
       \int_{2A_0r_0^{-\alpha}}^\infty
                 x^{(p-d-1)/\alpha-1}e^{-x}\,dx .
$$
The omitted part of the complete gamma integral is negligible as $p\to\infty$. By Stirling's formula $J_p(\alpha)$ grows faster than $C^p$ for any fixed $C$, and $J_p(d)/J_p(\alpha)=O(p^{-(d-\alpha)/\alpha})$. Thus the two remaining terms in (AU8) divided by $J_p(\alpha)$ are $O(p^{-(m-2-2\alpha)/\alpha})$. This tends to zero, contradicting the lower bound for large even $p$.

This proves the claim for the specified helical layer and all corrections satisfying (AU2). It supplies an actual nonlinear incompatibility for this profile class, with no condition at infinity needed. It is not a sign result for arbitrary flat solutions. For instance reversing the sense of the helical mode exchanges $c_+$ and $c_-$ and reverses the contrast in (AU4). A combination can lose the forced mean. No restriction here proves that a general candidate must admit this leading profile.
