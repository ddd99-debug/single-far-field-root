# NCY34-2. Simultaneous slice action, reversal with the focus, and the exact free companion of both remote terms

Use NCY34-1 and its notation with $m\ge3$. All operators act in the open quadrant. The commutation in (2) there allows **both** slice actions on the same physical field. We record the complete terminal flux and a countertest to treating it as independent information about the prescribed beam.

For $\ell\ge0$ write
\[
 L_{\ell,x}=x\partial_x^2+(\ell+1+ikx)\partial_x,\qquad
 L_{\ell,y}=y\partial_y^2+(\ell+1-iky)\partial_y,\qquad
 Z_\ell=\partial_x^\ell\partial_y^\ell W .
\]
Then $(L_{\ell,x}+L_{\ell,y})Z_\ell=0$. Define
\[
 \begin{split}
 R_0&=\mathcal P\mathcal Q Z_m,\\
 R&=\bar A(x)A(y)R_0
       =(x\partial_x+\bar A(x))(y\partial_y+A(y))Z_m,\\
 T&=L_{m-1,x}(L_{m-1,x}-ik)Z_{m-1}.
 \end{split}                                                        \tag{1}
\]
We use $l=m-1$. For any such amplitude $F$, the physical field with that angular order is $\rho^l e^{il\varphi}p F$. Its meridian current in the lifted quadrant, in a fixed normalization common to both fields, is
\[
 J[F]=(xy)^l\big(x([F,F_x]+k|F|^2/2),\
                   y([F,F_y]-k|F|^2/2)\big).
\]
Indeed direct differentiation of the physical field in the meridian equation multiplies $(L_{l,x}+L_{l,y})F$ by $4\rho^l e^{il\varphi}p/(x+y)$, with the angular potential $-l^2/\rho^2$ included. This also explains the current density.

## The two equations

The free companion $T$ solves $(L_{l,x}+L_{l,y})T=0$ since the two summands commute. In contrast the transformed field satisfies
\[
 (L_{l,x}+L_{l,y}+\bar B_m(x)+B_m(y))R=0,\qquad
      B_m(s)=-ik-2A'(s)+A'(s)/A(s).                                  \tag{2}
\]
Indeed in NCY34-1 (3) both first-order coefficients are transformed for $R_0$, as the two actions use separate variables. Substituting the factor $h(y)$ into the $y$ expression changes its first-order coefficient to $m-iky$ by (1) there. With $r_0=y h'/h=m-iky-A$ its constant term becomes $r_0'+(A-1)r_0/y=B_m$. The $x$ calculation is the conjugate. Since $\Im B_m(s)=2v'(s)-v(s)/s=a_m(s)+k/2$, this gives
\[
 \operatorname{div}J[T]=0,\qquad
 \operatorname{div}J[R]=(a_m(x)-a_m(y))(xy)^l |R|^2 .               \tag{3}
\]
All axis terms vanish in these integrals. The functions $A,A'$ are bounded near zero, and the actual $W$ has bounded derivatives in the lifted quadrant on compact fluid pieces up to the axis. In particular one does not omit a point mass at the real focus.

## Coincident remote amplitudes

Use $S=x+y$, $\mu=(x-y)/S$, and the remote expression
\[
 W=1+e^{iky}(f_+(x,y)+O(S^{-2}))
        +e^{-ikx}(f_-(x,y)+O(S^{-2})),\qquad
 f_\pm=F_\pm(\mu)/S.
\]
Use the differentiated symbol estimates of NCY34-1. In the pure problem $F_-=0$. Keeping both signs tests the argument on smooth added incident densities. All identities below are for the leading terms at the actual focus, including its constant phase.

Both $-R$ and $T$ have the same two leading terms
\[
    e^{iky} (ik)^{m+1}x^2\partial_x^{m+1}f_+(x,y)
       + e^{-ikx}(-ik)^{m+1}y^2\partial_y^{m+1}f_-(x,y).             \tag{4}
\]
Each amplitude here has degree $-m$. More precisely, after factoring each displayed phase the amplitude multiplied by $S^m$ converges at every interior angle and is uniformly bounded on the full remote angular segment. The radial derivative $S\partial_S$ of these factored, rescaled amplitudes stays bounded as well. The following computation verifies these assertions.

For $R$, write $g_+=(ik)^m\partial_x^m f_+$, of degree $-m-1$. The leading oscillatory derivative in $y\partial_y+A(y)$ cancels because
\[
                 A(y)=m+1-iky+O((1+y)^{-1}).
\]
This expansion with bounded scaled derivatives follows from the integral for $h$ by the first three terms of the large-argument expansion and boundedness on $[0,1]$. Thus on the outgoing term the leading action is $(y\partial_y+m+1)g_+=-x\partial_x g_+$. The remaining $x\partial_x+\bar A(x)$ has leading action $ikx$ on the amplitude. Thus the leading amplitude of $R$ equals
\[
       -ik x^2 \partial_x g_+
           =-(ik)^{m+1}x^2\partial_x^{m+1}f_+ .                     \tag{5}
\]
The incoming computation gives the conjugate expression with $x,y$ interchanged. With $A=1/h$ as in NCY34-1 both branches of $R$ carry the same minus sign relative to (4), which leaves its current unchanged. For clarity the same sign is also visible before normalization: $1+iky h(y)=i(m+1)/(ky)+O(y^{-2})$, so the leading $\mathcal Q Z_m$ is $-i x\partial_x g_+/(ky)$ times the outgoing phase, consistent with (5). The errors after extracting the outgoing phase of $R$ are $O(S^{-m-1}+S^{-m}/(1+y))$ and the incoming errors interchange $x,y$. The endpoint bounds follow also for $S\partial_S$.

For $T$, on the outgoing term of $Z_{m-1}$ the leading part is $ik x\partial_x$ applied to $(ik)^{m-1}\partial_x^{m-1} f_+$. Hence the two factors in $T$ give $(ik)^2 x^2\partial_x^2$ there. On an incoming amplitude of degree $-m$, $L_{m-1,x}$ has leading action $-ik(x\partial_x+m)=ik y\partial_y$ by homogeneity. The two factors again give $(ik)^2 y^2\partial_y^2$. This proves the signed assertion, with uniform one-order remainders for $T$ by the ordinary symbol estimates.

Let $C_\pm(\mu)$ be the respective amplitudes in (4) multiplied by $S^m$. The physical fluxes through $S=\text{constant}$ tend for both currents to
\[
             \mathcal F=\frac k4\int_{-1}^1
               \left(\frac{1-\mu^2}{4}\right)^l
                       (|C_+(\mu)|^2-|C_-(\mu)|^2)\,d\mu .          \tag{6}
\]
To check the factor, the integral uses $J_x+J_y$ against $dx=S\,d\mu/2$ on that segment. The imaginary radial derivative and the explicit drift combine to give the two diagonal coefficients $kS/2$ and $-kS/2$ inside the weight. The cross terms cancel. The bounded scaled amplitude derivatives give a vanishing remainder after integration, with the endpoint bounds above justifying dominated convergence. In the actual pure problem the flux is strictly positive. If $C_+$ vanished, $\partial_x^{m+1} f_+=0$ throughout the open quadrant. The polynomial in $x$ so obtained at fixed $y$ tends to zero at infinity, forcing $F_+=0$ in contradiction with the nonempty Dirichlet obstacle and the unit plane.

## Complete wall information and a real focus reversal

Let $\Phi_F(D)=\int_{\Gamma_D}J[F]\cdot\nu_D\,ds$ at a given axial focus as in NCY34-1, with $F=R,T$. The signed volume density in (3) is absolutely integrable at infinity. Indeed $|a_m(s)-k/2|\le C/(1+s)^2$ by (5) of NCY34-1 and the finite mass of its spectral measure; also $(xy)^l|R|^2\le C S^{-2}$. On the segment $x+y=S$ the integral of $(1+x)^{-2}+(1+y)^{-2}$ against $dx$ stays bounded. Thus
\[
 \Phi_T(D)=\mathcal F,\qquad
 \Phi_R(D)=\mathcal F-\int_{G_D}
             (a_m(x)-a_m(y))(xy)^l|R|^2\,dx\,dy.                     \tag{7}
\]
For a match, using the same fields on the two walls with their stated normal convention gives
\[
 \Phi_R(B)-\Phi_R(A)=
        \int_{\Omega} (a_m(x)-a_m(y))(xy)^l|R|^2\,dx\,dy.             \tag{8}
\]
The companion $T$ has exactly equal works on the two walls. The flux $\mathcal F$ alone is therefore not an independent new remote functional that can be assigned to only one of the two transformed fields.

Translate the focus a large positive distance along $d$. Then uniformly on the physical shell $x$ is small and $y$ large, hence $a_m(x)-a_m(y)$ is strictly positive, by their two endpoint values in NCY34-1. The difference in (8) is strictly positive, since $R$ is analytic in the connected open meridian fluid and cannot vanish on a shell open set by the nonzero amplitude in (5). With the focus far below the shell along the axis, the sign is reversed. The right side is continuous in the focus on the whole real line, defining it at a wall pole by the same integral. For bounded focus intervals the actual $W$ has bounded derivatives in the coordinates $\rho^2,z_{\rm physical}$ up to the closed shell. The substitutions $\rho^2=xy$, $z_{\rm physical}=z_{\rm focus}+(x-y)/2$ give uniform bounds on the required derivatives. The Jacobian back to the physical meridian is $2\rho/r$ and is bounded by $2$, apart from the immaterial point of the focus. The coefficients $A,a_m$ have continuous endpoint values. Dominated convergence proves the assertion. At the axis poles one can define wall works by the same excision convention or use the continuous volume difference. In particular a focus with equality of the two $R$ works must occur.

The positive single-column value (6), the reversal (8), and the two opposite single-transform orderings of NCY34-1 are mutually compatible. The $R$ divergence has no fixed sign globally, and its two terminal terms have the free companion shown here. In R998 both terms of (6) must be retained. There is no deduction of an exact second wall, or of its impossibility, from this comparison.
