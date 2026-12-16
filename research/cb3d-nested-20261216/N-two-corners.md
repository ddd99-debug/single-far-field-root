# N233. Two parabolic variables, opposite corners and a common positive spectral pencil

We use both parabolic variables at once. Compare N48 and the older 75-KS1, 75-PSL1–3, 75-FH4 and 76-CO1. NFL34 independently obtains the forward two-variable formula in the axial setting. We work here in three-dimensional space, allow general angular distributions, and use both germs and a pencil on physical domains.

## 1. The actual pressure transform and its two missing terms

Use $D_z=-i\partial_z$, $d=e_z$, $k>0$, and a real focus $c$. Write $r=|y-c|$, $z=d\cdot(y-c)$, $x=r+z$, $v=r-z$. For $t,s$ in the upper half-plane define
\[
 \alpha=k(1+t)/(1-t),\quad \beta=k(1+s)/(1-s),\qquad
 K(t,s;y)=\frac{\exp(i(\alpha x+\beta v)/2)}{(1-t)(1-s)} .
\]
Let $U=U_D^0$ be the physical total extended by zero in its material, $q=\partial_\nu U\,dS$ from the fluid, with normal pointing into the fluid. Put
\[
 Z(t,s;c)=\int_{\mathbb R^3}\frac{K(t,s;y)}{4\pi r}U(y)\,dy,\quad
 H(t,s;c)=\int K(t,s;y)\,dq(y),\qquad E=t\partial_t+s\partial_s .
\]
The prescribed input is $\mu=\delta_d$. For a countertest, allow temporarily an arbitrary angular distribution $\mu$ with incident wave $I(y)=\langle\mu(\theta),e^{ik\theta\cdot y}\rangle$ in bilinear distribution notation. It and all spatial derivatives have at most polynomial growth. The actual scattered field still has a smooth outgoing amplitude $F$, and $U-I$ has that same outgoing expansion beyond a ball. Put
\[
 a(\theta)=(1-\theta\cdot d)/2,\quad b=1-a,\qquad
 L_\nu(t,s;c)=-\frac{1}{4k^2}
             \left\langle\nu,\frac{e^{ik\theta\cdot c}}{at+bs}\right\rangle,\qquad
 \mu'=\mu+\frac{ik}{8\pi^2}F\,d\theta .
\]
The denominator is smooth and nonvanishing on the real sphere. Then
\[
 \begin{split}
  8\pi ik(E+1)Z&=H,\\
  Z(t,s;c)&=L_\mu(t,s;c)+\frac{1}{8\pi ik}
              \int_0^1 H(ut,us;c)\,du,                                  \tag{1}\\
  Z(t,s;c)&=L_{\mu'}(t,s;c)-\frac{1}{8\pi ik}
              \int_1^\infty H(ut,us;c)\,du.                               \tag{2}
 \end{split}
\]
The remainder in (1) is jointly holomorphic near the origin in $t,s$. That in (2) is $(ts)^{-1}$ times a holomorphic function of $1/t,1/s$ near their origin. The equalities include the absolute normalization, in the convention $e^{ikr}F/(4\pi r)$ for the scattered field measured at the original spatial origin.

Indeed, on functions of $x,v$ the operator $\Delta+k^2$ is $(2/r)(T_x+T_v)$ with $T_x=\partial_x x\partial_x+k^2 x/4$. The exponential factor with its prefactor in $x$ obeys $T_x K=ik(t\partial_t+1/2)K$, and likewise for $v$. The distributional identity $(\Delta+k^2)U=q$ gives the first equation. No boundary term at a pole of the parabolic system arises in Cartesian variables. At $y=c$ the test $K$ is Lipschitz with bounded first derivatives away from the tip, its Laplacian locally integrable, and one may shrink a spherical excision or smooth $r$ under the integral. Spatial exponential decay is uniform in angle for the indicated parameters.

Put
\[
 A_\xi=|\xi|^2-k^2,\qquad B_\mp=|\xi\mp kd|^2,\qquad
 P(t,s;\xi)=(1+ts)A_\xi-tB_- -sB_+ .
\]
The spatial multiplier is $1/P$. In fact $P/[(1-t)(1-s)]$ is
$|\xi_\perp|^2+(\xi_z+\alpha)(\xi_z-\beta)$, and the decaying free fundamental solution at $(\alpha+\beta)/2$ with axial modulation gives just the displayed kernel. On $\xi=k\theta$, $P=-4k^2(at+bs)$. Hence the incident term gives $L_\mu$, homogeneous of degree $-1$.

The contribution of $U-I$ is holomorphic near $t=s=0$. On a bounded region this is direct. On the infinite end the compact outgoing layer at the real focus gives $e^{ikr}r^{-1}A(1/r,\omega)$, $\omega=(y-c)/r$, with a convergent analytic expansion in $1/r$ uniformly for real $\omega$. This follows by expanding the compact fundamental solution kernel. Rotate just the remote radial integral up through a small positive angle. The combined linear phase coefficient is near $2k$ with initially positive imaginary part, so the deformation is valid and yields a holomorphic germ. This proves (1) by integrating the Euler equation along the simultaneous scaling from zero.

The free identity for the difference of the two fundamental solutions is
\[
 G_k^+(x-y)-G_k^-(x-y)
       =\frac{ik}{8\pi^2}\int_{S^2}e^{ik\theta\cdot(x-y)}\,d\theta .
\]
Since $U=I-G_k^+*q$ and $F(\theta)=-\int e^{-ik\theta\cdot y}\,dq(y)$, also $U=I_{\mu'}-G_k^-*q$. At the opposite corner the incoming layer now has the germ just claimed by **downward** rotation of the remote radial integral, with combined coefficient near $-2k$. In particular $u(Z-L_{\mu'})(ut,us)\to0$ as $u\to\infty$. This proves (2) with its sign. The same conclusion about the germ follows in (2) by substituting $u\mapsto1/u$.

At any one axial focus for an axially symmetric geometry and axially symmetric incident distribution, knowledge of $t Z(t,\lambda t;c)$ as $t\to0$ and $t\to i\infty$ along the imaginary axis, for any set of positive $\lambda$ accumulating at a positive number, determines both angular distributions. In fact (1) and (2) give their transforms with denominator $1+(\lambda-1)b$. Taylor expansion at $\lambda=1$ after continuation in the right half-plane determines every polynomial moment in $b$. This determines the compactly supported pushforward distribution by the entire Fourier transform. Axial averaging of a smooth test gives a smooth function of $b$ up to the endpoints by rotation symmetry and evenness near either pole. The phase at the axial focus is a nowhere vanishing smooth function of $b$, so recovery at this one focus includes distributions supported at the poles. For a parallel displaced axis use coordinates centered on the axis, accounting for the phase in the input. In general geometry varying $c$ on any open set and using just one positive ratio suffices, by analyticity and injectivity of the Fourier transform. In particular the exact pure pole is $-p(c)/(4k^2 s)$ in the first corner. A smooth correction as in R998 cannot have this same first term for the stated axial tests.

## 2. Real spectral interval, including at the two walls

Fix $\lambda>0$. On a physical open domain $G$ take the forms on $H^1_0(G)$ with zero extension,
\[
 a[u]=\|\nabla u\|^2-k^2\|u\|^2,\qquad
 b_\lambda[u]=\|(D-kd)u\|^2+\lambda\|(D+kd)u\|^2,\quad D=-i\nabla.
\]
The $b_\lambda$ norm is equivalent to the ordinary $H^1$ norm. Write $T_\lambda$ for the bounded self-adjoint representative of $a$ in this space. For $s=\lambda t$ the same pencil $P$ in weak Dirichlet form is represented by
\[
                   (1+\lambda t^2)T_\lambda-t .
\]
It works on $G_A$, its split at $B$, the shell by itself or the whole space. No derivative of the real wall geometry is included in the multiplier assertion on the full space, and no translation-invariant representation of the split inverse is intended. The spectrum is in $[-1/(2\sqrt\lambda),1/(2\sqrt\lambda)]$ with neither endpoint an eigenvalue. This follows by zero extension from
\[
  (B_-+\lambda B_+)^2-4\lambda A_\xi^2
       =(B_--\lambda B_+)^2+16\lambda k^2|\xi_\perp|^2 .
\]
The inequality is strict a.e. The inverse at $\Im t>0$ always exists by the quadratic formula, including $1+\lambda t^2=0$.

### Full shell diagonalization

On a bounded smooth shell, let $\phi_j$ be a real orthonormal Dirichlet eigenbasis with eigenvalues $\kappa_j^2>0$. Keep all angular orders, or apply this within the axial sector. If $\lambda\ne1$, there are **two** roots $\tau_j^\pm$ for every $j$:
\[
 \kappa_j^2[1-(1+\lambda)\tau]^2=k^2(1-4\lambda\tau^2).
\]
One root lies strictly below $1/(1+\lambda)$ and one strictly above. A complete orthogonal basis for the $b_\lambda$ metric is
\[
 f_j^\pm=e^{i c_j^\pm z}\phi_j,\qquad
 c_j^\pm=\frac{k(\lambda-1)\tau_j^\pm}{1-(1+\lambda)\tau_j^\pm}.
                                                                    \tag{3}
\]
Here $z$ is the axial coordinate, with its origin immaterial. Indeed the weak eigenvalue equation is
\[
 C(-\Delta) f-2k(\lambda-1)\tau D_z f-k^2(1+(1+\lambda)\tau)f=0,
 \qquad C=1-(1+\lambda)\tau .
\]
At $C=0$ a nonzero constant-coefficient axial first-order equation cannot hold for a nonzero $H^1_0$ function. Its zero extension would solve the same equation on space and its Fourier transform would be supported on a null set. At $C\ne0$ complete the square, which gives (3) in both directions. The locations of the roots follow by evaluating the quadratic at $C=0$ and at either end of the allowed interval. The operator $T_\lambda-(1+\lambda)^{-1}$ is compact by the bounded shell's compact $H^1_0$ embedding into $L^2$, moving the single derivative onto the other slot when needed. This proves completeness. On a common $\kappa_j$ eigenspace the matrix of $D_z$ is zero by testing the Dirichlet commutator with $z$, so the chosen basis is orthogonal even within each multiple eigenspace. Explicitly the squared norm is
\[
              (1+\lambda)\kappa_j^2+(c_j^\pm-k)^2
                                    +\lambda(c_j^\pm+k)^2.
\]
For $\lambda=1$ one has only the ordinary Laplace basis with eigenvalues $(\kappa_j^2-k^2)/(2(\kappa_j^2+k^2))$. In particular the high axial translate in (3) must not be obtained by setting $\lambda=1$. At $\lambda=0$ the same two-root proof works on the shell because $b_0$ is coercive there by conjugation and Poincaré. The two shifts are then $k\pm\kappa_j$.

For $\kappa_j=k$ and $\lambda>0$ other than one, the first root is zero, giving exactly the original mode. The other gives
\[
 \tau'=\frac{2(1+\lambda)}{(1+\lambda)^2+4\lambda},\qquad
                      c'=-2k(1+\lambda)/(\lambda-1).
\]
Thus all axial translates with $|c'|>2k$ appear, but in different metrics. On any bounded shell the chamber part of the pencil has a complete second family. Dropping that family would miss a true resonant translate of every putative matched mode.

### What the physical source condition does

In a pure match let $w=U_A^0-U_B^0$, compactly supported on the closed shell, and $\sigma=q_B-q_A=(-\Delta-k^2)w$. For the **free** inverse of $P$ one has
\[
 P(t,\lambda t;D)^{-1}\sigma
       =w+t (D-kd)^2 P^{-1}w+\lambda t (D+kd)^2 P^{-1}w
                                     -\lambda t^2(-\Delta-k^2)P^{-1}w .
\]
All derivatives act on the zero extension. Here and below $(D-kd)^2$ denotes the sum of the three component squares. The two corner poles of $Z_A-Z_B$ vanish, including the full angular jump, but the remaining function equals the transform of $w$ and need not vanish. In fact at every fixed $\lambda>0$ this function, as a spatial field, has strictly nonzero pairing with $w$ when $t=i/\sqrt\lambda$ because it is then $i\sqrt\lambda$ times the inverse of the positive symbol $B_-+\lambda B_+$. That pairing is also nonzero for a compact difference of a mixed match. The basis calculation applies equally to mixed eigenmodes. The individual first pole of (1) retains the missing input. No necessity of a non-pure pole for two walls follows just from spectral compression and no incompatibility has been obtained from (3).
