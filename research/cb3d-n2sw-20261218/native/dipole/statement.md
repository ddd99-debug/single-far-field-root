Fix $k>0$ and the coefficient-one single incident plane $p=e^{ikz}$ in $\mathbb R^3$. Let D be a nonempty bounded connected open sound-soft material invariant under rotations around the z axis and meeting that axis in its open material. Assume a connected, compact, embedded, one-sided $C^\infty$ full wall and a connected exterior. Take the physical Helmholtz total $U_D$ with zero full Dirichlet trace and three-dimensional Sommerfeld scattered wave with leading term $e^{ikR}f(\mu)/R$, $\mu=\hat X\cdot e_z$, in coordinates about the origin. On the meridian $\Gamma_D$ write $x=\rho$, use the material normal $\nu=(a,b)$, tangent $\tau=(-b,a)$ and arclength l increasing from the southern to the northern pole. Write $q=\partial_\nu U_D$, $W=\Im(\bar q\partial_\tau q)$ and
\[
 A_D(v)=\Re\int_{l_1<l_2}x_1x_2\Im(\bar q_1q_2)v_1\bar v_2\,dl_1\,dl_2.
\]
For t in the open material axis interval $I_D$ put
\[
 r_t^2=x^2+(z-t)^2,\qquad G_t=e^{ikr_t}/r_t,\qquad
 g_t=\partial_t G_t=(1/r_t-ik)((z-t)/r_t)G_t,
\]
\[
 K_D(t)=\int_{\Gamma_D} x W
 \frac{x(a^2-b^2)-2(z-t)ab}{r_t^2}\,dl .
\]
With $h(\mu)=-ik\mu$, set
\[
 B_{t,h}(\mu)=-ik\int_{-1}^{\mu}\overline{f(v)}e^{-ikvt}h(v)\,dv,\quad
 M_h(t)=\int_{-1}^1\overline{B_{t,h}}\,\partial_\mu B_{t,h}\,d\mu
          +e^{-ikt}h(1)\overline{B_{t,h}(1)} .
\]
Then
\[
 A_D(g_t)+K_D(t)=-2\Im M_h(t).                                     \tag{9}
\]

If q is everywhere nonzero with strictly monotone continuous phase of sign $\sigma$, span $0<\ell_D<\pi$ and midpoint $\beta_D$, write
\[
 P_D[v]=\tfrac12\int xqv\,dl,\quad V_D[v]=\tfrac12\int x\bar q v\,dl,\qquad
 U_D^{\rm arc}(v)=\frac{2\Re(e^{-2i\beta_D}P_D[v]\overline{V_D[v]})
         -\cos\ell_D (|P_D[v]|^2+|V_D[v]|^2)}{\sin\ell_D}.
\]
Then $\delta(t)=U_D^{\rm arc}(G_t)-\sigma A_D(G_t)>0$ and
\[
 \sigma K_D(t)>
 R_D(t):=\frac{\delta'(t)^2}{4\delta(t)}-U_D^{\rm arc}(g_t)-2\sigma\Im M_h(t).
                                                                        \tag{10}
\]
The transverse flux and the simultaneous necessary estimates of Lemmas 5 and 6 hold.

For two such coaxial axis-meeting materials with $\bar A\subset B$ and equal complete complex far fields for the same incident plane, without the short-arc or phase assumptions, one has $A_A(g_t)+K_A(t)=A_B(g_t)+K_B(t)$ for every $t\in I_A$. In the positive-radius meridian M of the shell put $u=U_A$ and $\nabla S=x(\Im(\bar u u_z),-\Im(\bar u u_x))$ with zero boundary value. If $s=\varepsilon S$ with $\varepsilon=\pm1$, define $\mathcal B(g,g)=-2\int_M x\Delta_2 s\,|g|^2dx\,dz$. Then
\[
 K_A(t)-K_B(t)=4\int_M x S
       \left\{r_t^{-6}+k^2\left(1-4(z-t)^2/r_t^2\right)r_t^{-4}\right\}dx\,dz
       =-\varepsilon\mathcal B(g_t,g_t).                              \tag{8}
\]
No claim of impossibility of such matching or of a dipole formula at a fluid pole is made.