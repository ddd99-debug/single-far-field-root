# NCY34-1. Paired slice primitives with strictly signed dissipation and no missing axis term

This concerns the full axial N problem and the physical coefficient-one plane. The axial symmetry of the outer competitor under a match is used only as in R191. No spectral hypothesis on the shell is imposed. The following identities supply strict inequalities and a pure incidence test, not a proof that a second wall cannot exist.

Fix **any** axial focus off the walls and use
\[
 x=r+z,\qquad y=r-z,\qquad \rho=\sqrt{xy},\quad z=(x-y)/2
\]
with $z$ measured from the focus. Thus $x,y\ge0$. The factor from translating the focus is included in the actual $p=e^{ikd\cdot X}$. The physical three-dimensional volume after the azimuthal integral is $\pi(x+y)dx\,dy/2$. The flat $dx\,dy$ which appears below is the lifted measure, not the physical volume. Work separately on each actual exterior or on the bounded shell, writing $W=U/p$ for the true total there. The axial plane is exactly constant in this gauge. The full cylindrical Helmholtz equation is equivalent in the open quadrant to
\[
  \big[x\partial_x^2+(1+ikx)\partial_x+
       y\partial_y^2+(1-iky)\partial_y\big]W=0.
\]
At an ordinary free axis, axial smoothness means smooth dependence on $\rho^2,z$. The same smooth extensions in these variables up to the walls near their axis endpoints follow from smooth extension and averaging over rotations. At a free focus use the same dependence with $\rho^2=xy$. In particular all finite derivatives in $x,y$ used below are bounded on compact portions up to the regular axis. Normal integrals in the note are Euclidean arclength and normals in the **lifted meridian quadrant**. They can equivalently be pulled back using the stated change of variables.

## A pair of critical slice actions

For an integer $m\ge3$ put
\[
  Z=\partial_x^m\partial_y^m W,\qquad
  V=x Z_{xx}+(m+1+ikx)Z_x
      =-y Z_{yy}-(m+1-iky)Z_y .
\]
The equality follows by differentiation: the two additional scalar terms $ikm$ and $-ikm$ cancel. For $s>0$ set
\[
 h(s)=s^m e^{-iks}\int_s^\infty e^{ikt}\frac{dt}{t^{m+1}}
      =\frac1{m!}\int_0^\infty\frac{t^m e^{-t}}{t-iks}\,dt,\qquad
 A(s)=1/h(s)=u(s)-iv(s).
\]
The second formula follows by writing the inverse power as a Laplace integral; absolute integration is valid for $m>0$. In particular $\Re h>0$, and
\[
           s h'=(m-iks)h-1,\qquad s A'=(-m+iks+A)A.                \tag{1}
\]
Define the two commuting first-order transforms and their images
\[
    \mathcal P=1+x\bar h(x)\partial_x,\qquad
    \mathcal Q=1+y h(y)\partial_y,\qquad
    P=\mathcal P Z,\quad Q=\mathcal Q Z .
\]
These are the differentiated analogues of the two one-dimensional terminal solutions in 76-CO1: they remove the respective homogeneous tails
$\int_x^\infty e^{-ikt}t^{-m-1}dt$ and $\int_y^\infty e^{ikt}t^{-m-1}dt$ while preserving constants. More precisely
\[
      P_x=\bar h(x)V,\qquad Q_y=-h(y)V,\qquad
      \mathcal Q P=\mathcal P Q.                                     \tag{2}
\]
Thus on a regular slice including one wall or several, endpoint data on **every** segment occur in the integral of (2). On the unbounded terminal interval $P=-\int_x^\infty\bar h(s)V(s,y)ds$, $Q=\int_y^\infty h(s)V(x,s)ds$ for the actual field, by the decays below. On finite intervals the omitted endpoint value cannot be set to zero. The expression $Z$ is not itself Dirichlet on either wall.

Commuting the complementary operator through (2) gives
\[
 \begin{split}
    &xQ_{xx}+(m+1+ikx)Q_x+yQ_{yy}+(2A(y)-m+iky)Q_y=0,\\
    &xP_{xx}+(2\bar A(x)-m-ikx)P_x+yP_{yy}+(m+1-iky)P_y=0.          \tag{3}
 \end{split}
\]
For example the first two terms are $\mathcal Q V=-\mathcal Q(Q_y/h)$, giving the first equation by (1). The operators are at the **actual** frequency, with the three-dimensional radial coefficients retained.

## Strict sign of the coefficient

Define
\[
       w(s)=s^{m-1}|A(s)|^2,\qquad
       a_m(s)=-k/2-2ku(s)+(4u(s)-2m-1)v(s)/s .
\]
Then
\[
       k\left(\frac12-\frac9{16(m-1)}\right)
         \le a_m(s)\le k\left(\frac12+\frac1{m-1}\right).            \tag{4}
\]
Here is a proof of the needed positive integral representation. On $L^2(t^m e^{-t}dt/m!)$ take multiplication by $t$, and let $e=1$ be the normalized constant. Compress its nonnegative form to $e^\perp$, with associated selfadjoint operator $T$. This is the ordinary Dirichlet form restriction to a closed subspace of the form domain in the sense of nonnegative forms; it is dense in $e^\perp$ by projecting domain approximations off $e$. Relative to $e$ the remaining coupling vector is $b=(t-m-1)e\in e^\perp$. Solving the two block equations for the resolvent applied to $e$ (or eliminating the orthogonal component in the weak form) gives
\[
 B(z)=\left(\int_0^\infty \frac{t^m e^{-t}}{m!(t+z)}\,dt\right)^{-1}
     =z+m+1-\int_{[0,\infty)}\frac{d\mu(t)}{t+z},
\]
where $\mu$ is the positive spectral measure of $b$ for $T$. This holds first for $z>0$ and then off the nonpositive real axis by analytic continuation. The reciprocal has no pole there, by the strict imaginary part off the real axis and positivity at positive real $z$. Taking derivatives at $0+$ gives
\[
          \int t^{-2}\,d\mu(t)= B'(0+)-1=\frac1{m-1},
\]
because the first two inverse moments of the original probability are $1/m$ and $1/[m(m-1)]$. In particular there is no atom at zero. At $z=-iks$ this yields
\[
       v(s)=ks+ks\int\frac{d\mu(t)}{t^2+(ks)^2}.
\]
By (1), $s v'=(2u-m)v-ksu$, so $a_m=-k/2+2v'-v/s$, or
\[
       a_m(s)=k/2+k\int\frac{t^2-3(ks)^2}{(t^2+(ks)^2)^2}\,d\mu(t).
                                                                    \tag{5}
\]
Use $-9/16\le (1-3r)/(1+r)^2\le1$ for $r\ge0$ to prove (4). In particular $a_m>0$ everywhere for the indicated orders. Also $a_m(0+)=k/2+k/(m-1)$, $a_m(\infty)=k/2$. This positivity is not the zeroth-order sign assertion for the undifferentiated 76-CO1 pair.

## Opposite currents

Use the bracket $[f,g]=\Im(\bar f g)$. Define the two currents
\[
 \begin{split}
 J_Q&=x^m w(y)\big(
        x[Q,Q_x]+kx|Q|^2/2,\
        y[Q,Q_y]+(ky/2-v(y))|Q|^2\big),\\
 J_P&=w(x)y^m\big(
        x[P,P_x]+(v(x)-kx/2)|P|^2,\
        y[P,P_y]-ky|P|^2/2\big).
 \end{split}
\]
Then
\[
        \operatorname{div}J_Q=-a_m(y)x^m w(y)|Q|^2,\qquad
        \operatorname{div}J_P= a_m(x)w(x)y^m |P|^2.                 \tag{6}
\]
Indeed $s w'/w=2u-m-1$, so the real second-order and first-order coefficients are precisely the weighted divergence coefficients in (3). Multiplication by the conjugate and taking imaginary parts leaves half the weighted divergence of the imaginary drift times the squared modulus. For $Q$ the coefficient after removal of the weight is
\[
  \tfrac12[k(m+1)+(2u-m-1)(k-2v/y)+k-2v']
       =k/2+2ku-(4u-2m-1)v/y.
\]
This check is important: replacing the first $k/2$ here by $k$ is incorrect. The $P$ law follows by interchanging $x,y$ and conjugating. At zero, $A(0+)=m$, $v(s)=O(s)$, $w(s)=O(s^{m-1})$, and $h,h'$ are bounded. Hence neither divergence identity has an axis charge. One can excise small strips from the axes in the quadrant and use bounded derivatives and the indicated powers to pass to the limit, including at the focus. For singular grazing cuts one can use the whole two-dimensional divergence theorem with the strips excised; all the complete wall arcs occur with their own normals and no projected branch choice is necessary.

## Why the true outgoing sign matters

Write $R=x+y=2r$ and $\mu=(x-y)/(x+y)$. For the pure incident plane,
\[
              W=1+e^{iky}f(x,y),\qquad
    f=\frac{F_+(\mu)}R+O(R^{-2})
\]
on the remote quadrant with the constant carrier phase at the focus absorbed into $F_+$. The error after any fixed $a,b$ derivatives is $O(R^{-2-a-b})$. This follows by the outgoing representation from a compact physical source, with smooth axial angular coefficients up to both poles and the smooth variables $(1/R,\mu)$. Thus
\[
    Z=e^{iky}O(R^{-m-1}),\quad
    Q=e^{iky}O\big(R^{-m-1}/(1+y)\big),\qquad
    P=e^{iky}O(R^{-m-1}).                                           \tag{7}
\]
In the estimate for $Q$ use $1+ikyh(y)=O((1+y)^{-1})$ and $yh(y)=O(1)$. First derivatives preserve the indicated bounds by differentiating (1) or the integral, using bounded $h,h'$ at zero. Since $w(y)\le C y^{m-1}(1+y)^2$,
\[
  x^m w(y)(|Q|^2+|\nabla Q|^2)
      \le C x^m y^{m-1} R^{-2m-2}.
\]
The right side integrates to a finite value in the quadrant exterior. The flux of $J_Q$ through $R=\mathrm{constant}$ tends to zero since the extra coefficient costs at most $O(R)$ and the segment length is $O(R)$, leaving $O(1/R)$. This proof does not assert the same decay for $J_P$.

More precisely consider also a smooth axial Herglotz correction, with the scattered solution changed accordingly. Then the same representation for $W$ has the additional term $e^{-ikx}(F_-(\mu)/R+O(R^{-2}))$ with differentiated symbol estimates. In this normalization $F_-$ is a nonzero constant times the incident angular density at the antipodal direction with the corresponding translation phase. This follows by stationary phase on the sphere, or by fixed angular integration about the observation ray and repeated integration by parts in its cosine. Put
\[
  b(\mu)=(-ik)^m R^{m+1}
           \partial_y^m\big(F_-((x-y)/R)/R\big).
\]
This expression is homogeneous of degree zero. The extra contribution to $Q$ is $e^{-ikx}R^{-m-1} b(\mu)+O(R^{-m-2})$, uniformly for $0\le x,y\le R$, $x+y=R$, since $yh$ is bounded and the extra phase has no $y$ derivative. Therefore
\[
 \lim_{L\to\infty}\frac1L
        \int_{R<L} x^m w(y)|Q|^2\,dx\,dy
      =\frac{k^2}2\int_{-1}^1
          \left(\frac{1+\mu}2\right)^m
          \left(\frac{1-\mu}2\right)^{m+1}|b(\mu)|^2\,d\mu .          \tag{8}
\]
The domain on the left is the fluid. Indeed $dx\,dy=R\,dR\,d\mu/2$, $w(y)/y^{m+1}\to k^2$, and dominated convergence on the angular segment uses $w(y)\le C y^{m-1}(1+y)^2$. Use (7) and Cauchy-Schwarz to drop all outgoing cross terms after division by $L$. If $b$ vanished identically, for every fixed $x>0$ the function $F_-(\mu)/R$ would be a polynomial of degree at most $m-1$ in $y>0$ tending to zero at infinity. Hence $F_-=0$. Thus the left integral is finite for the actual pure experiment and diverges **linearly** for every nonzero smooth correction, even one supported away from both poles. The $P$ analogue with $x,y$ interchanged detects the outgoing amplitude $F_+$, with density obtained by $(ik)^m R^{m+1}\partial_x^m(F_+(\mu)/R)$ and the two endpoint weights interchanged. This treats the two real branches asymmetrically in the way required by the experiment.

## Consequences for the two complete physical walls

Write $\nu_D$ for the meridian normal pointing from the material into the fluid, and
\[
                  \Phi_Q(D)=\int_{\Gamma_D}J_Q\cdot\nu_D\,ds,
                  \qquad \Phi_P(D)=\int_{\Gamma_D}J_P\cdot\nu_D\,ds .
\]
These are local complete wall integrals of the actual derivatives. All of them can be computed from the full complex conormal and its tangential derivatives by the Dirichlet equation in smooth boundary coordinates, since the coefficient of the second normal derivative is nonzero away from the axes. The endpoint bounds above use the actual regular axis.

For an original strict match the estimates and signs imply
\[
  \begin{split}
    \Phi_Q(A)&=\int_{G_A} a_m(y)x^m w(y)|Q|^2
       >\int_{G_B} a_m(y)x^m w(y)|Q|^2=\Phi_Q(B)>0,\\
    \Phi_P(B)-\Phi_P(A)&=\int_{\Omega}a_m(x)w(x)y^m|P|^2>0 .
  \end{split}                                                       \tag{9}
\]
The domains on the right are the meridian images with $dx\,dy$. The fields used on the two boundaries in (9) agree as the continuations from the true nested pair. We did not delete either terminal background in (2). To check strictness, if $Q=0$ on an open patch, it vanishes throughout the connected open meridian exterior by analyticity. Then $V=0$ by (2). On the remote full horizontal rays $y$ large, $Z$ solves $xZ_{xx}+(m+1+ikx)Z_x=0$ with regular axis, so it is constant in $x$, and zero by (7). The same follows from $P=0$. If $Z=0$ in that end, $\partial_y^m(W-1)$ is a polynomial of degree at most $m-1$ in $x$ tending to zero at infinity, hence zero, and then $W-1$ is a polynomial in $y$ tending to zero at infinity. This would give $U=p$ throughout the exterior, contrary to the nonempty material Dirichlet condition.

The two **differences** of wall works follow by bounded-shell integration and are not, by themselves, pure-incidence obstructions. The **absolute** $Q$ identity and its zero far-end work use the true outgoing sign. On R998 the nonzero added density is retained in (8). It cannot satisfy that finite-energy identity. No claim follows yet that the two strictly ordered $Q$ works of (9) have to coincide, or that a prescribed-plane double wall violates the opposite $P$ ordering. Both are serious additional steps if this mechanism is to decide the original question.
