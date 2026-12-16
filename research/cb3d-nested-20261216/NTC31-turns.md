# NTC31. Endpoint extrema and the wall crossing count

In NTC31-projective use the real pencil and a regular pressure point of a true wall at positive radius. Put $m=\rho|q|^2>0$ there. We record two endpoint effects which the interior-parameter saddle calculation alone would miss.

## 1. Endpoint extrema

At $\nu_\rho=0$, $\kappa h\ne0$, the derivative field $Y$ has a simple vortex on the wall. In fact
\[
       Y_\tau=\kappa\nu_z q,\qquad Y_\nu=\nu_z q',
\]
so $[Y_\rho,Y_z]=[Y_\tau,Y_\nu]=\kappa |q|^2 h$. At a zero of a scalar field its stream Hessian is $\rho[f_\rho,f_z]$ times the identity, by differentiating the two current components. Thus the Hessian of $L_0$ is $m\kappa h$ times the identity. At the same point (3) of NTC31-projective gives
\[
         P_t=-m t(h\,i\nu_z+kt).
\]
The critical point persists with displacement $t\nu/\kappa+O(t^2)$. In particular a positively curved such turning point gives a genuine exterior extremum for all sufficiently small positive $t$.

At $\nu_z=0$, $\kappa(h+k\nu_\rho)\ne0$, one has instead $v=0$ and
\[
      v_\tau=-\kappa\nu_\rho q,\qquad v_\nu=-\nu_\rho q'-ikq.
\]
Here the Hessian of $L_1$ is $m\kappa(h+k\nu_\rho)$ times the identity. The wall gradient equals $-m(1-t)(h\nu_\rho+kt)$ in complex coordinates. The critical point for $t$ near 1 has displacement
\[
                        (1-t)\nu/\kappa+O((1-t)^2).                 \tag{1}
\]
Both assertions use the implicit function theorem for the critical equation with a finite smooth extension for one-sided data, retaining only the physical side. They follow from the inverse Hessian times the negative parameter derivative. These are extrema, whereas the transverse crossings at $0<t<1$ classified by (4) of NTC31-projective are saddles.

If a true match existed, each such positive-curvature point of the inner wall would create an index $+1$ extremum **in the shell** near the corresponding endpoint parameter. A negative-curvature point of the outer wall satisfying the same tests would create one on the inside of that wall. Nothing in this claim asserts these pointwise tests on every possible wall.

## 2. Counting regular radial crossings

If all radial normal points on a signed wall are nondegenerate ($\kappa\ne0$ when $\nu_z=0$), their number is finite. For $t>0$ with $hN+kt\ne0$ throughout, the divided phase contribution to NTC31-degree is then
\[
  W_{D_0}(t)
       =\sum_{\nu_z=0,\ -h\nu_\rho/k>t}\operatorname{sgn}\kappa,     \tag{2}
\]
over the signed loops. This follows by counting crossings of the negative real ray by $hN+kt$ with counterclockwise traversal of the material loop. A crossing on that ray has $h\nu_\rho<-kt$, hence $h\ne0$. Its imaginary derivative in this traversal is $h\kappa\nu_\rho$, since the normal turns at rate $\kappa$ in the counterclockwise orientation. A downward crossing contributes $+1$, proving (2). The formula uses the divided value of $h$ at a pressure zero. The pressure detours in the degree still have to be added separately. Without nondegeneracy the continuous winding definition in NTC31-degree is the one being used.

## 3. A test using an actual complete wall

For every fixed $k$ there are genuine smooth ball scatterers with $2k\rho>1$ at their equator for which (1) gives an actual exterior extremum. This is only a check of an attempted exclusion of positive indices in the pure experiment. No second wall or choice of radius is used as a hypothesis of the strict-nesting problem.

Indeed for a ball of radius $R$ about the origin let $s=kR$, $c=\cos\theta$. The exact pressure is
\[
             q(c;s)=\frac{-ik}{s^2}
               \sum_{n\ge0}\frac{(2n+1)i^n P_n(c)}{h_n^{(1)}(s)}.
\]
For clarity, project $e^{ik r c}$ onto $P_n(c)$ using the Legendre orthogonality relation; its radial coefficients are $(2n+1)i^n j_n(kr)$ with $j_n(x)=(2i^n)^{-1}\int_{-1}^1 e^{ixc}P_n(c)\,dc$. The Legendre differential equation and integration by parts give the spherical Bessel equation with the regular normalization. The outgoing radial solution is
\[
 h_n^{(1)}(s)=(-i)^{n+1}\frac{e^{is}}s
                \sum_{p=0}^n\frac{i^p(n+p)!}{p!(n-p)!(2s)^p},
\]
as follows by substitution in that equation and the leading outgoing term. Its incoming conjugate is linearly independent at every positive real argument by the constant radial Wronskian after multiplication by $s^2$, so $h_n^{(1)}(s)\ne0$ there. The regular and outgoing radial Wronskian is $j_n(h_n^{(1)})'-j_n'h_n^{(1)}=i/s^2$, from their leading terms at zero ($j_n\sim s^n/(2n+1)!!$ follows by the Legendre integral and Rodrigues' formula). Subtracting the outgoing multiple to enforce the Dirichlet trace and taking the normal derivative now gives the displayed pressure.

For local analyticity and termwise angular derivatives, the ratio of $h_n^{(1)}(s)$ to $-i(2n-1)!!s^{-n-1}$ tends uniformly to 1 on complex compacta away from zero. In the explicit formula the ratio is
\[
      e^{is}\sum_{q=0}^n\frac{(-2is)^q}{q!}
                \frac{n!}{(n-q)!}\frac{(2n-q)!}{(2n)!}.
\]
The products are at most $2^{-q}$ and tend to that limit at fixed $q$. This also controls the ratio as $s\to0$. The Legendre polynomials and finitely many derivatives grow at most exponentially on bounded angular compacta by the three-term recurrence and Cauchy estimates. Thus the pressure and its angular derivative are real analytic in positive $s$. The leading two terms give
\[
              q(c;s)=(k/s)e^{-is}
                           \{1+3is c+O(s^2)\}
\]
near the equator with the same remainder order after one angular derivative. There $\nu_\rho=1$, $\nu_z=0$, $\kappa=1/R$ and $\partial_\tau c=-1/R$, so $h=-3k+O(ks)$. The real analytic quantities $|q|^2$ and $[q,\partial_\tau q]+k|q|^2$ at that point are therefore nonzero except for discrete positive $s$. Choose $s>1/2$ avoiding both zero sets. Formula (1) produces the claimed extremum in the strict $2k\rho>1$ region. The sign of its Hessian agrees with N223 because $K_\nu=-m(h+k\nu_\rho)$ there. The pure far behavior and a full physical boundary therefore do not imply that all critical points of an interior projective height have nonpositive index.
