# A paired straight chamber and the obstruction to winding it with two angular frequencies

This is a test of one approach to the half-turn equality. It constructs a chamber in a straight periodic tube with two exact paired Helmholtz modes, winds the defining real sheets into a finite torus, and tests whether the two phases can be corrected by arbitrary meridian functions in the same angular channels. The straight problem is an auxiliary separation model only. The calculation in the finite torus is for the Euclidean three-dimensional Helmholtz equation, not a surface or thin-tube approximation.

## 1. A straight chamber with paired crossings

Use frequency one. Put $\omega=2\sqrt2/3$, $\ell=2\pi/\omega$. In a straight tube use cylindrical variables $(s,\theta,y)$ with $y$ axial and put $v=s-a$, $a$ large. For $j=0,1$ take real solutions
\[
    f_j''+\left(1-j^2\omega^2-\frac{3}{4(a+v)^2}\right)f_j=0,\qquad
    f_j(0)=1,\qquad f_j'(0)=0.
\]
Then
\[
 U_0(s,\theta,y)=s^{-1/2}e^{i\theta}
              \big(f_0(v)-f_1(v)\cos(\omega y)\big)                       \tag{M1}
\]
solves the Helmholtz equation wherever used. The term $-3/(4s^2)$ includes the angular index one. Both real components are independent on every open set of the tube. They are periodic under $y\mapsto y+\ell$.

There are two complete crossing graphs in the straight tube. To see this, take $|v|\le 7\pi/8$. As $a\to\infty$ the ODEs converge in every fixed derivative to the constant-coefficient equations with solutions $\cos v,\cos(v/3)$, by the integral equations and differentiation. The denominator $f_1$ stays positive there. Write $q=f_0/f_1$. Then
\[
 q\longrightarrow 4\cos^2(v/3)-3,
 \qquad q(0)=1,\quad q'(0)=0,\quad q''(0)=-\omega^2.
\]
The limiting ratio decreases strictly from $1$ to a value below $-1$ on the positive half-interval, with negative derivative away from zero, and increases on the negative half. The same conclusions hold at large finite $a$ by $C^2$ convergence near zero and $C^1$ convergence elsewhere. Thus
\[
     J(v)=\operatorname{sign}(v)\sqrt{2(1-q(v))}
\]
is strictly increasing, regular and real analytic, including at zero by the double zero of $1-q$. Its range contains $[-2,2]$ in the interior. Use
\[
        v_\pm(y)=J^{-1}(\pm 2\sin(\omega y/2)).
\]
Both sheets are analytic and are interchanged by axial translation by $\ell$. They meet at multiples of $\ell$ with slopes $\pm1$ up to interchange, since $J'(0)=\omega$. The bounded chamber
\[
          0<y<\ell,\qquad a+v_-(y)<s<a+v_+(y)
\]
has a connected annular face on each sheet, and two boundary circles. Both components of (M1) are actual Dirichlet modes in its weak energy space by smoothness and zero trace. Their all-order seam jets agree upon the translation, with no sign change of the functions. No assertion of exact multiplicity two is needed here.

## 2. The physical bend and its first residual

For a positive integer $N\equiv2\pmod 4$ put $L=N/\omega$, choosing $N$ large enough that $L>a+7\pi/8$. Use the torus coordinates
\[
       \rho=L+s\cos\theta,\qquad z=s\sin\theta,
       \qquad (x_1,x_2,x_3)=(\rho\cos\phi,\rho\sin\phi,z).
\]
Use as the two material radii $a+v_-(L\phi)$ and $a+v_+(L\phi)$. The radii are single-valued because $N$ is even, and are interchanged by $R:\phi\mapsto\phi+\pi$ because $N/2$ is odd. Each material includes the central circle and the radial segments below its graph. They have smooth embedded toroidal boundaries and connected interiors. The own and common exteriors are connected: in the normal disk bundle one moves radially out to a radius larger than both graphs and less than $L$, after which the exterior of the closed standard torus is connected, since in the meridian half-plane one goes around the closed disk. The two materials differ on an open set. Each sector between successive seams has one connected chamber with two annular faces. This construction permits multiple chambers; for $N>2$ it does not assert the one-room equivalence on a single face. Matching would require the actual fields on **every** chamber.

The natural correction of (M1) preserving both zeros and the exact pairing is
\[
      U_{\rm trial}=\sqrt{L/\rho}\,s^{-1/2}e^{i\theta}
                  \big(f_0(v)-f_1(v)\cos N\phi\big).
\]
In the torus collar the three-dimensional residual is exactly
\[
 (\Delta+1)U_{\rm trial}
 =\sqrt{L/\rho}\,\frac{e^{i\theta}}{\sqrt{s}}\!
  \left[
    \frac{f_0(v)}{4\rho^2}
       -\left(\frac{1}{4\rho^2}+\omega^2-\frac{N^2}{\rho^2}\right)
             f_1(v)\cos N\phi
  \right].
\]
Indeed conjugation by $\sqrt\rho$ leaves the meridian Laplacian plus $1+(\partial_\phi^2+1/4)/\rho^2$. The term $N^2/\rho^2$ varies around the circle, whereas the straight problem has $\omega^2$. In particular this candidate fails in the PDE itself, irrespective of the pressure. We now allow the two meridian functions, their phases, the sine channel, and the two walls away from the seam to change.

## 3. No two independent fields in these angular channels near a circular seam

**Claim.** In the Euclidean Helmholtz problem with $k>0$, take a crossing in the plane $\phi=0$ whose meridian edge is an arc of
\[
          (\rho-L)^2+(z-z_0)^2=a^2,\qquad L>a>0.
\]
Assume the two smooth faces are transverse there, with their opening into the chamber such that for small $\phi>0$ their signed meridian displacements have opposite nonzero derivatives in $\phi$ at zero. Thus at each small positive $\phi$ the meridian points of the edge are locally between the faces. A pair of real Helmholtz solutions on this open chamber of the form
\[
       \sqrt{\rho}\,(u_1,u_2)^{\mathsf T}
              =A(\rho,z)-B(\rho,z)\cos N\phi-C(\rho,z)\sin N\phi,        \tag{M2}
\]
where $A,B,C$ are real two-vectors and $N>0$ is a fixed integer, cannot be independent and have zero Dirichlet traces on both faces. Independence here means real linear independence as functions. It suffices that the representation holds near the seam in the chamber. No assumption that the solutions extend across the whole walls or satisfy any condition at infinity is used. In particular choosing arbitrary meridian amplitudes and phases within (M2) cannot repair the straight solution.

**Meridian coordinates.** Work in the metric $(d\rho^2+dz^2)/\rho^2$. Write $b_0=\sqrt{L^2-a^2}$ and choose $r_0>0$ by $\cosh r_0=L/b_0$, $\sinh r_0=a/b_0$. The coordinates
\[
   \rho=\frac{b_0}{\cosh r-\sinh r\cos\xi},\qquad
   z-z_0=\frac{b_0\sinh r\sin\xi}{\cosh r-\sinh r\cos\xi}
\]
give the metric $dr^2+\sinh^2r\,d\xi^2$ by differentiation. The given circle is $r=r_0$. Set $t=r-r_0$, $s_0=\sinh(r_0)\xi$, $J_0(t)=\sinh(r_0+t)/\sinh(r_0)$. In this part a subscript $s_0$ denotes differentiation in the arc coordinate, unrelated to the radius $s$ in §1. The metric and Laplacian are
\[
      dt^2+J_0^2 ds_0^2,\qquad
      D=\partial_t^2+(J_0'/J_0)\partial_t+J_0^{-2}\partial_{s_0}^2 .
\]
The coefficient functions are analytic even at $t=0$. Indeed choose three fixed small distinct positive $\phi$ in the chamber for all meridian points near a short subarc. The three evaluation rows of $(1,\cos N\phi,\sin N\phi)$ are independent as three distinct points on a circle are not collinear. Invert this evaluation matrix using interior analyticity. The conjugated Helmholtz equation and separation then yield
\[
       (D+V)A=0,\qquad (D+V-N^2)B=(D+V-N^2)C=0,
       \qquad V=\tfrac14+k^2\rho^2.                                    \tag{M3}
\]

**Scalar ratios with a critical contour.** At each $s_0$ the faces have smooth local inverse graphs $\phi_\pm(t,s_0)$ through zero with nonzero opposite derivatives in $t$. On one side of zero for each corresponding graph the zero trace gives $A=B\cos(N\phi_\pm)+C\sin(N\phi_\pm)$. Although the chamber supplies the two equations on different sides, both hold as Taylor series at zero. Subtract and invert the two-by-two scalar system in the ring of Laurent series in $t$; its determinant is $\sin(N(\phi_--\phi_+))$, with a simple zero. Thus in Taylor series
\[
     B=G A,\qquad C=K A,\qquad
     G=\frac{\cos(N(\phi_++\phi_-)/2)}{\cos(N(\phi_+-\phi_-)/2)},
     \qquad K=\frac{\sin(N(\phi_++\phi_-)/2)}{\cos(N(\phi_+-\phi_-)/2)} .
\]
In particular $G=1+O(t^2)$, $K=O(t)$. If $A$ vanishes identically, then $B,C$ have zero Taylor coefficients at all points and hence vanish as well, contrary to independence. Shrink to a subarc with
\[
          A=t^m A_*,\qquad A_*(0,s_0)\ne0
\]
and one fixed component of $A_*$ nonzero. Here $m=0$ or $1$, since zero Cauchy data on an arc in (M3) would force $A=0$ by analytic recurrence. Dividing the corresponding components of $B,C$ by that of $A$ gives actual analytic $G,K$ with the stated jets: the factors $t^m$ in the numerators follow from the Taylor identities. The vector identities then hold analytically since their Taylor series in $t$ agree for all $s_0$. No analytic assumption on the original faces was needed.

Equations (M3) give
\[
    2\nabla G\cdot\nabla A+(DG-N^2G)A=0, \qquad
    2\nabla K\cdot\nabla A+(DK-N^2K)A=0,                               \tag{M4}
\]
using the indicated metric. The constant coefficient of the first equation after division by $t^m$ shows that
\[
        G=1+\tfrac12 h t^2+O(t^3),\qquad h=\frac{N^2}{1+2m}>0.
\]
Thus $G_t$ has a simple zero and for $t\ne0$ we can write
\[
    (A_*)_t=\lambda A_*+\mu (A_*)_{s_0},\qquad
    \lambda=-\frac{DG-N^2G}{2G_t}-\frac{m}{t},\qquad
    \mu=-\frac{G_{s_0}}{J_0^2G_t}.                                     \tag{M5}
\]
The preceding expansion proves that $\lambda,\mu$ are analytic at zero, and $\mu=O(t^2)$. Only $G$ is needed so far.

**Flux forces separation.** Denote $W=\det(A_*,(A_*)_{s_0})$. From (M3) the Wronskian field of the two components of $A$ has zero divergence. From (M5) one has $\det(A_*,(A_*)_t)=\mu W$ and, by differentiation,
\[
 \partial_t(t^{2m}J_0\mu W)+
       \partial_{s_0}(t^{2m}W/J_0)=0,\qquad
 W_t=(2\lambda+\mu_{s_0})W+\mu W_{s_0}.                               \tag{M6}
\]
The coefficient of $t^{2m}$ in the first identity gives $W(0,s_0)=w_0$ constant. This constant is nonzero: otherwise $A_*(0,s_0)$ has constant direction on the subarc, by the nonzero component criterion above. A constant real functional killing that direction kills $A_*$ identically by the first-order transport equation (M5) and analytic recurrence, hence kills $A,B,C$ and contradicts independence.

We show that all coefficients in $G$ depend only on $t$. If the first nonconstant coefficient is $g(s_0)$ at degree $n\ge3$, the first varying terms of $\mu,\lambda$ are respectively
\[
          -\frac{g'}h\,t^{n-1},\qquad
          -\frac{n(n-1+2m)}{2h}g\,t^{n-3}.
\]
For the latter, use the numerator $DG-N^2G+(2m/t)G_t$ in (M5); its value at zero vanishes and variation from the denominator enters only later. The second equation of (M6) yields a first varying term in $W$ equal to
\[
         -\frac{n(n-1+2m)}{h(n-2)}w_0\,g\,t^{n-2}.
\]
All expressions for coefficients here are modulo constants in $s_0$. The first equation of (M6) at degree $2m+n-2$ therefore requires
\[
          -\frac{w_0}{h}(n-1+2m)
                     \left(1+\frac{n}{n-2}\right)g'=0,
\]
a contradiction. Hence $G$ depends only on $t$ by analyticity. Then $\mu=0$ and $\lambda$ depends only on $t$, so $A=F(t)D_0(s_0)$ with $F(t)\ne0$ off zero. The first equation of (M3) now implies that $J_0^2 V$ is a sum of a function of $t$ and a function of $s_0$, by dividing the component with nonzero $D_0$ by $F D_0$ and multiplying by $J_0^2$. This is impossible, since
\[
         J_0^2\rho^2=\frac{b_0^2}{\sinh^2(r_0)}
                          \frac{1}{(\coth r-\cos\xi)^2}
\]
has nonzero mixed derivative on every open set in the sense that the derivative is not identically zero there. The term $J_0^2/4$ is independent of $s_0$ and $k>0$. This proves the claim.

### Consequences and scope

This obstruction applies to both genuine paired chamber modes and physical matching under (M2). A physical field with the specified unit plane has independent real and imaginary parts on every open subset of its own exterior. Otherwise a real linear combination vanishes by continuation up to infinity, contradicting the nonvanishing sine/cosine combination of the plane there and decay of the scattered term. Thus if a physical match were obtained at such a seam, it would have to use meridian dependence beyond (M2). The obstruction does not apply to scalar real fields, to arbitrary angular series or to general noncircular seams. The two-channel straight chamber is useful for detecting exactly where the bend fails, but winding it gives no approximate-to-exact implication and no counterexample for the incident plane.

## 4. An obstruction at first order even if arbitrarily many longitudinal harmonics are admitted at that order

Keep (M1), with $a$ sufficiently large, and the unit frequency. The following stronger test concerns differentiable bending families through this **specific** double phase. It does not assume rotationality of the varied walls, a fixed meridian seam along the variation, or two angular channels in the varied field. It rules out every bend whose first-order field in the projected phases specified below admits a finite longitudinal expansion in the separated harmonics of the straight tube. The number of harmonics is not bounded in advance.

Set $\varepsilon=L^{-1}$, $\rho=L+s\cos\theta$ and $y=L\phi$ in one cell. Use the conjugated complex field $\mathcal U_\varepsilon=\sqrt{\rho/L}\,(u_{1,\varepsilon}+i u_{2,\varepsilon})$ and write
\[
 {\cal L}_0=\partial_s^2+s^{-1}\partial_s+s^{-2}\partial_\theta^2+
                1+\partial_y^2 .
\]
Then the exact equation is
\[
  \left[ {\cal L}_0+
       \big((1+\varepsilon s\cos\theta)^{-2}-1\big)\partial_y^2
           +\frac{\varepsilon^2}{4(1+\varepsilon s\cos\theta)^2}
  \right]\mathcal U_\varepsilon=0.                                      \tag{M7}
\]
This local equation makes sense through $\varepsilon=0$ irrespective of the allowed discrete torus lengths. Assume an expansion $\mathcal U_\varepsilon=U_0+\varepsilon V+o(\varepsilon)$ in $C^2$ on compact room interiors and to first order on compact smooth pieces of both moving walls. For example one may assume a $C^1$ variation in smooth charts up to each face, taking the Eulerian derivative on the reference chamber. The expansion is needed only along a sequence of allowed positive $\varepsilon$ tending to zero. Assume the two moved walls are common zeros and have real first velocities there. Differentiating the equation and the zeros gives
\[
       {\cal L}_0 V=2s\cos\theta\,\partial_y^2U_0,\qquad
       \Im(e^{-i\theta}V)=0\quad\hbox{on both open walls}.               \tag{M8}
\]
Indeed the real wall velocity multiplies a gradient of $U_0$ which on the zero set is $e^{i\theta}$ times a real vector, including when the parametrization has tangential motion. This is a necessary condition for **all** real shape controls, independently of the choices of the two velocities.

Put $b_0(s)=s^{-1/2}f_0(s-a)$, $b_1(s)=s^{-1/2}f_1(s-a)$ in what follows (the constant $b_0$ of the preceding section is no longer used). Let $P_m$ be the real part of the $m$-th complex $\theta$-Fourier coefficient of $V$ for $m=0,2$, with the $1/(2\pi)$ normalization. The projection onto $\sin\theta$ of the imaginary boundary condition in (M8) gives $P_2-P_0=0$ there. Indeed $\sin\theta\,e^{-i\theta}=(1-e^{-2i\theta})/(2i)$. The unperturbed wall locations are independent of $\theta$, so this is a pointwise relation in $s,y$. Average $P_m(s,y)$ with $P_m(s,\ell-y)$, writing this even part as $P_m^+$. The chamber and its two open wall arcs are symmetric under $y\mapsto\ell-y$. Thus $P_2^+-P_0^+$ has zero trace on both arcs. The source for **each** of these two equations is
\[
                   \omega^2 s b_1(s)\cos(\omega y).
\]

Suppose, as a proposed bend, these two even projections have finite expansions
\[
           P_m^+(s,y)=\sum_{j=0}^M u_{mj}(s)\cos(j\omega y),
             \qquad m=0,2.                                             \tag{M9}
\]
Allow arbitrary other $\theta$ channels, all sine terms before averaging and $M$ arbitrarily large (add a zero term if needed so $M\ge1$). Linear independence of the trigonometric polynomials on the open interval of room $y$ at each interior $s$ yields
\[
   \left(\partial_s^2+s^{-1}\partial_s+1-j^2\omega^2-m^2/s^2\right)u_{mj}
           =\mathbf1_{j=1}\omega^2 s b_1(s).                            \tag{M10}
\]
The coefficients are smooth on the interior radial range by inverting evaluations at fixed interior $y$ values near each $s$. They extend real analytically to the whole positive $s$ axis by (M10). With $T_j$ the Chebyshev polynomials defined by $T_j(\cos x)=\cos(jx)$, the zero trace requires
\[
        \sum_{j=0}^M (u_{2j}-u_{0j})\,T_j(b_0/b_1)=0.                  \tag{M11}
\]
The argument uses the two wall values at $y$ and $\ell-y$ for fixed $s$ on either side of $a$. This identity holds on an open interval; multiplying by $b_1^M$ gives an analytic identity on $s>0$.

**Zeros of the denominator.** There are arbitrarily large simple positive zeros of $b_1$ at which $b_0$ is nonzero. To check the possible frequency commensurability, for $\nu=1,1/3$ let $f$ denote $f_0(s-a), f_1(s-a)$ respectively, so
\[
 f''+\left(\nu^2-\frac{3}{4s^2}\right)f=0,\quad f(a)=1,\quad f'(a)=0.
\]
Use $f=r_\nu\cos\alpha_\nu$, $f'=-\nu r_\nu\sin\alpha_\nu$ with $\alpha_\nu(a)=0$ and $r_\nu>0$. Then
\[
 \alpha_\nu'=\nu-\frac{3}{4\nu s^2}\cos^2\alpha_\nu,\qquad
 \delta_\nu(s)=\nu(s-a)-\alpha_\nu(s)
      \longrightarrow \frac{3}{8\nu a}+O_\nu(a^{-2})
                    \quad(s\to\infty).
\]
For the latter, integrate the phase equation using $\cos^2\alpha=(1+\cos 2\alpha)/2$ and integrate the oscillatory part by parts; $\alpha_\nu'\ge\nu/2$ and $\alpha_\nu''=O_\nu(s^{-2})$ on $s\ge a$ for large $a$. Also $|(\log r_\nu)'|\le C_\nu/s^2$ by differentiation, so $r_\nu$ stays bounded above and away from zero. Now
\[
       \alpha_1-3\alpha_{1/3}=3\delta_{1/3}-\delta_1
                   \longrightarrow 3/a+O(a^{-2}).
\]
For sufficiently large $a$ the difference eventually lies strictly between zero and $\pi$. Hence simultaneous zeros are impossible there, and simplicity of the $b_1$ zeros follows from ODE uniqueness.

**All finite higher channels disappear in the projection.** If $M\ge2$, evaluate $b_1^M$ times (M11) at the zeros just found. The nonzero leading coefficient of $T_M$ forces $u_{2M}=u_{0M}$ at every such zero. Set $w_m=\sqrt{s}\,u_{mM}$; by (M10)
\[
     w_m''=\left(M^2\omega^2-1+\frac{m^2-1/4}{s^2}\right)w_m .
\]
The coefficient is positive for large $s$. A nontrivial real solution has at most one zero there by integration by parts between two zeros. If both functions are nontrivial then they each have constant sign eventually, and the derivative of $w_2'w_0-w_2w_0'$ is $4w_2 w_0/s^2$ of strict constant sign. Hence $w_2/w_0$ is eventually strictly monotone and cannot equal one at arbitrarily large zeros of the denominator $b_1$. If one function is zero identically, the other must have arbitrarily large zeros too, and hence vanishes. Therefore both are identically zero. Descending in (M11) removes every $j\ge2$.

**The surviving pair does not close.** Let $\gamma=1/3$. For $j=1$ an exact particular solution of (M10) is
\[
       u_{m1}^{\rm part}
         =-\frac{\omega^2}{4\gamma^2}
              \left(s^2 b_1'+\frac{m^2-2}{2}s b_1\right),\qquad m=0,2.
\]
Indeed $b_1''+s^{-1}b_1'+(\gamma^2-s^{-2})b_1=0$. Applying the left side of (M10) to $s^2b_1'$ gives $(2-m^2)b_1'+2b_1/s-4\gamma^2s b_1$, while application to $s b_1$ gives $2b_1'+(2-m^2)b_1/s$. The remaining inverse-radius coefficient cancels because $(m^2-2)^2=4$. Every homogeneous solution in the $j=0,1$ equations is $O(s^{-1/2})$ towards infinity: multiply by $\sqrt{s}$ to obtain a positive-frequency oscillator with an integrable $O(s^{-2})$ perturbation and differentiate its squared oscillator norm. Consequently
\[
    u_{21}-u_{01}=-\frac{\omega^2}{2\gamma^2}s b_1+O(s^{-1/2}),\qquad
    u_{20}-u_{00}=O(s^{-1/2}),
\]
where the two indices on $u$ are $m,j$ in that order. But (M11) now gives
\[
              (u_{20}-u_{00})b_1+(u_{21}-u_{01})b_0=0 .
\]
At $s=a+6\pi n$, $n\to\infty$, the phase estimates above give $s b_1 b_0$ bounded away from zero for large fixed $a$, whereas every other term is $O(s^{-1})$. This contradiction proves that no first-order repair satisfying (M9) is possible.

**A real functional on the unresolved part of the bend.** On any compact radial interval $I$ of positive length strictly inside one side of the original chamber range and away from $s=a$, let $\mathcal H_M$ be the real span of the traces
\[
         T_j(b_0/b_1)\,h_{mj}(s),\qquad
          m=0,2,\quad 0\le j\le M,
\]
where $h_{mj}$ ranges through the homogeneous solution space of (M10). Define
\[
        R_I(s)=-\frac{\omega^2}{2\gamma^2}s\, b_0(s),\qquad
        \chi_M=R_I-\Pi_{\mathcal H_M} R_I
\]
with the $L^2(I,ds)$ projection. The proof of (M11) excludes $R_I\in\mathcal H_M$ on every such interval, so $\|\chi_M\|_2>0$. For any attempted correction decomposed on these traces into the particular solution, an arbitrary homogeneous contribution in $\mathcal H_M$ and the remaining trace $r_M$, (M8) therefore requires
\[
          \int_I\chi_M r_M\,ds=-\|\chi_M\|_2^2.                         \tag{M12}
\]
In particular the omitted trace must have norm at least $\|\chi_M\|_2$. This uses only one real projected pressure-free wall condition; it does not estimate the complete scattered pressure.

The analytic continuation to $s\to\infty$ in the proof concerns a **finite ODE identity**. No such continuation of an unknown infinite longitudinal series, or of a true exterior field through material, has been assumed. The proof gives neither a uniform lower bound as $M\to\infty$ in (M12) nor a controlled inversion for the remaining trace. A full infinite response could escape this obstruction, and an exact curved geometry need not lie on a differentiable family through (M1).

## 5. A quantitative obstruction with the entire longitudinal tail

The pole calculation admits an infinite-dimensional version. Its premise is a **rate on actual Cauchy data in the middle of the chamber**. No continuation of the actual physical field beyond the chamber is required. The constants below are deliberately loose in order to make a definite rate explicit.

**Tail test.** Retain the differentiable-bend setup of §4, with $a$ sufficiently large. For $m=0,2$ take the even projections $P_m^+$ from (M8), and on $0<y<\ell$ consider the four real functions
\[
                P_m^+(a,y),\qquad \partial_s P_m^+(a,y).
\]
Assume they belong to $L^2(0,\ell)$. Denote the maximum absolute value of their four cosine coefficients for $\cos(j\omega y)$ by $d_j$ (use the usual Fourier series coefficients). Then a necessary condition is
\[
                   \limsup_{j\to\infty} d_j^{1/j}\ \ge\ e^{-100}.      \tag{M13}
\]
In particular even a genuinely infinite correction in the four projections with faster exponential decay cannot solve (M8). This bound concerns two selected even projections; it does not impose any Fourier restriction on other angular components. The bound $100$ is not claimed sharp. We prove it by resolving all four free high-order radial data simultaneously, at two positive-side and two negative-side poles.

### 5.1. Coefficients and analytic identity near the chamber

Suppose the limsup is smaller. Solve the real ODEs (M10) from $s=a$ with initial values and derivatives equal to the indicated cosine coefficients. Write $v=s-a$, $\kappa_j=\sqrt{j^2\omega^2-1}$ for $j\ge2$, and $\lambda_m=m^2-1/4$. Then $w_{mj}=\sqrt s\,u_{mj}$ satisfies
\[
                w_{mj}''=\left(\kappa_j^2+\frac{\lambda_m}{(a+v)^2}\right)w_{mj}.
\]
On the complex rectangle $|\Re v|\le16,\ |\Im v|\le1$ take basis functions
\[
       e^{\sigma\kappa_j v}F^\sigma_{mj}(v),\qquad \sigma=\pm1,
\]
using for each sign the solution with normalized amplitude $F^\sigma_{mj}=1$, $(F^\sigma_{mj})'=0$ at $v_*=-18\sigma$. The amplitudes have, uniformly for large $a$ and $j$,
\[
 F^\sigma_{mj}(v)=1+\frac{\lambda_m}{2\sigma\kappa_j}I_\sigma(v)
                    +O(a^{-2}\kappa_j^{-2}),\qquad
 I_\sigma(v)=\int_{-18\sigma}^{v}\frac{du}{(a+u)^2}.                    \tag{M14}
\]
Indeed the Volterra equation is
\[
 F(v)=1+\int_{v_*}^v
    \frac{1-e^{-2\sigma\kappa_j(v-u)}}{2\sigma\kappa_j}
                      \frac{\lambda_m}{(a+u)^2}F(u)\,du .
\]
On the straight segment the exponential has modulus at most one. The integral inequality first gives $F=1+O(a^{-2}/\kappa_j)$ along the segment by iteration. The exponential term integrates with one further factor $O(1/\kappa_j)$ since $\sigma\Re(v-v_*)\ge2$ and the segment length is bounded. These facts give (M14). Differentiating the integral also gives $(F^\sigma_{mj})'(0)=O(a^{-2}/\kappa_j)$. Thus the two functions are independent for large $j$, with initial matrix having determinant $-2\kappa_j+O(a^{-2})$ when the positive sign comes first. Write the respective coefficients as $c^\sigma_{mj}$.

The data bound implies $|c^\sigma_{mj}|\le C_a e^{-100j}$ for large $j$, by inverting that initial matrix. The series of the $u_{mj}(s)\cos(j\omega y)$ therefore converges normally with derivatives near $s=a$ and real $y$. It agrees with $P_m^+$ inside the chamber near $s=a$: both solve the same analytic inhomogeneous equation and have the same Cauchy data there. Indeed on $0<y<\ell$ equality of the $L^2$ cosine expansions gives pointwise equality of both smooth traces by continuity and the even symmetry. The Cauchy conclusion follows by the analytic Taylor recurrence in $s$; interior analyticity also follows from the original Helmholtz equation and its differentiated equation by angular projection. With the same norm bound the series is smooth on a full real neighborhood of this line, including the seam locations. Continuation in the chamber to the open walls close to $s=a$ gives the convergent sum identity
\[
        \sum_{j\ge0}(u_{2j}-u_{0j})T_j(q(v))=0,
             \qquad q(v)=\frac{f_0(v)}{f_1(v)},                         \tag{M15}
\]
for an open real interval. This derivation does not assume a global longitudinal series in the variable-width chamber.

### 5.2. Four poles with bounded continuation paths

In the rectangle of (M14), $f_0(v),f_1(v)$ converge uniformly to $\cos v,\cos(v/3)$ by their analytic ODEs. There are exactly four simple zeros $\tau_i$ of $f_1$ there for large $a$, close to
\[
                  t_i=-9\pi/2,\ -3\pi/2,\ 3\pi/2,\ 9\pi/2.
\]
This follows by uniform convergence on the complement of small disks around the four simple zeros and the argument principle on each disk. The zeros are real by conjugation. They really are poles of $q$ at finite $a$. For the phases used in §4 the integral formula, now on bounded positive or negative $v$, gives
\[
 \delta_\nu(a+v)=\frac{3v}{8\nu a^2}
         +\frac{3\sin(2\nu v)}{16\nu^2 a^2}+O(a^{-3}).
\]
Here $\alpha_\nu(a+v)=\nu v+O(a^{-2})$ follows by integrating the phase derivative on each bounded interval. Therefore $\tau_i=t_i+O(a^{-2})$, and at $\tau_i$ the phase difference $\alpha_1-3\alpha_{1/3}$ is $3t_i/a^2+O(a^{-3})$, nonzero and smaller in modulus than $\pi$. This excludes a simultaneous numerator zero.

Write in $|v-\tau_i|<1/3$
\[
           q(v)=\frac{R_i}{v-\tau_i}+h_i(v).
\]
Then $R_i\ne0$, $R_i\to0$, and $|h_i|\le10$ for large $a$. Indeed off the limiting roots the quotient tends to $4\cos^2(v/3)-3$, bounded by $8$ on the rectangle. The residue tends to zero by the nonzero limiting denominator derivative; use the boundary circle and the maximum principle for the regular part. The quotient itself is bounded by $10$ outside disks of radius $1/4$ about the $\tau_i$.

Choose $\sigma_i=\operatorname{sign}(\tau_i)$. Near each pole use the local root $\zeta+\zeta^{-1}=2q$ with $\zeta^{-1}$ vanishing at the pole, and put
\[
        z=e^{-\sigma_i\omega v}\zeta^{-1},\qquad r_*=e^{-40}.             \tag{M16}
\]
The local inverse $v=v_i(z)$ is analytic on $|z|\le 2r_*$, takes its values near $\tau_i$ and stays in the rectangle. Here are uniform details despite the small residue. With $u=(v-\tau_i)/R_i$ one has $1/q=u/(1+u h_i)$. The root $\zeta^{-1}$ equals $(1/q)/(1+\sqrt{1-(1/q)^2})$, with the square root near one. On $|u|\le10^{-3}$ this gives
\[
  \left|z-\tfrac12 e^{-\sigma_i\omega\tau_i}u\right|
       \le 0.05\,\tfrac12 e^{-\sigma_i\omega\tau_i}|u|
\]
for large $a$, by $|h_i|\le10$ and $R_i\to0$. The linear modulus on the boundary is at least $10^{-3}e^{-16}/2$. Rouché's theorem gives exactly one inverse counted with multiplicity on the stated disk, proving analyticity. Also $|u|\ge |z|$ there.

Identity (M15) continues to the four contours $|z|=r_*$. At each point on such a contour $|q|\le e^{40}+10$ by the preceding bound. Connect a point on that contour radially out from $\tau_i$ to radius $1/4$ in the $v$-plane; the pole term only decreases in modulus on this path, so $|q|\le e^{40}+10$ remains true. Elsewhere connect to the real starting interval through the complement of the four disks in the rectangle. All paths can be taken in its interior. On neighborhoods of these paths and contours take $|q|\le e^{42}$. The recurrence for $T_j$ gives $|T_j(q)|\le(1+2|q|)^j\le e^{43j}$, while the ODE modes cost at most $C_a e^{16j}e^{-100j}$ by (M14). Thus the series converges normally along the paths and contours, proving the continued identity by the identity theorem. All continuations here involve specified analytic coefficients in the straight linearized equation. They do not evaluate a true total field behind a wall.

### 5.3. Inversion of the principal parts with a summable remainder

To separate the two polarizations despite their near coincidence at large $j$, use
\[
      A^\sigma_j=c^\sigma_{2j}-c^\sigma_{0j},\qquad
      B^\sigma_j=\frac{c^\sigma_{2j}}{a^2\kappa_j},\qquad
      x_j=(A^+_j,B^+_j,A^-_j,B^-_j)^{\mathsf T}.
\]
Here $c^\sigma_{mj}$ has indices $m,j$ as before. In particular $\|x_j\|_\infty\le C_a e^{-100j}$. Define the analytic two-entry row
\[
      D^\sigma_j(v)=
       \left(F^\sigma_{0j},\ a^2\kappa_j(F^\sigma_{2j}-F^\sigma_{0j})\right).
\]
Then
\[
 \sqrt s\,(u_{2j}-u_{0j})
           =\sum_{\sigma=\pm1}e^{\sigma\kappa_j v}D^\sigma_j(v)
                              (A^\sigma_j,B^\sigma_j)^{\mathsf T}.
\]
By (M14), as $a$ and $j$ both become large the row tends uniformly on the rectangle to
\[
                      \left(1,\ 2\sigma(v+18\sigma)\right).
\]
This follows from $a^2 I_\sigma(v)\to v+18\sigma$ and $\lambda_2-\lambda_0=4$. In particular no factor exponential in $j$ is lost in distinguishing the two components of each sign.

Multiply (M15) by $2\sqrt s$ and write $2T_j(q)=\zeta^j+\zeta^{-j}$. On contour $i$, the $\zeta^j$ half of its $j$-th term for large $j$ is $z^{-j}E_{i,j}(z)x_j$, where the two blocks of the row $E_{i,j}$ for $\sigma=\pm1$ are
\[
       e^{(\sigma\kappa_j-\sigma_i j\omega)v_i(z)}
                        D^\sigma_j(v_i(z)).
\]
The other half is analytic at $z=0$ since it contains $\zeta^{-j}$. Stack the four rows as a matrix $E_j(z)$, with the two positive-side poles first. For all sufficiently large $a$ and $j$,
\[
       \sup_{|z|\le r_*}\|E_j(z)\|_\infty\le 1000,\qquad
                  \|E_j(0)^{-1}\|_\infty\le100,                        \tag{M17}
\]
using the matrix norm induced by the maximum norm. Indeed for sign $\sigma=\sigma_i$ the exponent tends uniformly to zero by $\kappa_j-j\omega=O(1/j)$. For the opposite sign the exponential tends uniformly to zero since $\sigma_i\Re v_i(z)>4$. The limiting entries of the $D$ rows have modulus bounded by $72$ on the rectangle. At zero the resulting two diagonal blocks each have rows $(1,2\sigma_i(t_i+18\sigma_i))$ for the two poles of the same sign, so their determinant moduli are $6\pi$, and their inverses have row sums less than $10$. Uniform convergence of the entries gives (M17). The changing coordinate for the different rows is essential; using a common displacement from the four poles without the exponential in (M16) would not yield these bounds.

Let $J$ be a large integer such that the preceding estimates hold for $j\ge J$. For each $n\ge J$ extract the coefficient of $z^{-n}$ by contour integration on $|z|=r_*$ in each identity. The finitely many lower modes have poles of order at most their indices and contribute nothing. The analytic halves of the higher modes also contribute nothing. Normal convergence on the contours justifies termwise integration, without asserting convergence at $z=0$. Thus
\[
             E_n(0)x_n+\sum_{j>n}[z^{j-n}]E_j(z)\,x_j=0 .
\]
By Cauchy's estimate the norm of each coefficient matrix is at most $1000\,r_*^{-(j-n)}$. The weighted supremum $X=\sup_{j\ge J}e^{100j}\|x_j\|_\infty$ is finite. Consequently
\[
             X\ \le\ 10^5\sum_{h\ge1}e^{-60h}\,X\ <\ \tfrac12 X
                     \quad\text{if }X>0 .
\]
This proves that all four high coefficients vanish identically. In particular both even projections have a finite expansion near $s=a$ and satisfy (M11) on an open interval. Section 4 proves that even this is impossible. The contradiction establishes (M13).

### 5.4. What remains after the tail estimate

The first uncut possibility in this family consists of repairs with the four middle Cauchy traces failing the above exponential rate. Smooth traces with only algebraic or subexponential estimates are not excluded, nor is exponential decay with a smaller exponent. The analytic paths in §5.2 are not justified for these traces. In particular there is no inference from regularity in a narrow strip to the four far complex contours. A candidate still has to realize (M8), including the real part and all seam jets, then the exact nonlinear PDE and both genuine wall zeros, and finally the actual outgoing-plane pressure. The differentiable family in this test was an attempted construction, not a deformation known to exist for a fixed true match.
