# A smooth CB obstacle with an actual critical latitude circle

Worker stage11r2a, native continuation round 11, U3/X share.
Execution backend: PHAROS.
Status: **AUTHOR_UNVERIFIED complete candidate. No fact_submit is authorized
or made.** The historical C045 root certificate is reused at its original
reviewed scope; it is not a native fact or a new certificate execution.

Fix \(k>0\) and a real unit vector \(d\) before choosing the obstacle. The
incident wave is exactly \(p(x)=\exp(ikd\cdot x)\). A legal CB obstacle is a
nonempty bounded path-connected open material with a complete compact,
connected, one-sided embedded \(C^\infty\) boundary and connected own exterior.
For an obstacle \(D\), \(U_D=p+s_D\) denotes its complete outgoing sound-soft
total field, and \(u_D\) is its extension by zero in the material. The full
complex far field has convention

\[
s_D(r\theta)=\frac{e^{ikr}}{4\pi r}F_D(\theta;d,k)+O(r^{-2}).
\]

Use aligned dimensionless coordinates \(y=kx\), with axial coordinate

\[
z=y\cdot d,\qquad \rho=|y-zd|.
\]

All decimal constants below are exact rationals. Set

\[
a=3,\quad C=7.898134241737266,\quad M=0.858404163805996,
\quad \delta=10^{-13},\quad \eta=0.005,
\]
\[
I=[C-\delta,C+\delta],\quad
J=[M-\eta/2,M+\eta/2],\quad
Q=I\times[M-\delta,M+\delta].
\]

Let

\[
\kappa(s)=Z^{-1}\begin{cases}e^{-1/(1-s^2)},&|s|<1,\\0,&|s|\geq1,
\end{cases}
\qquad Z=\int_{-1}^1e^{-1/(1-s^2)}\,ds,
\]
\[
f(t)=\int_{-1}^1\max\{t-s,1\}\kappa(s)\,ds,
\qquad h=h(\varepsilon)=\frac{\varepsilon}{1+100\varepsilon}>0.
\]

For each finite \(\varepsilon>0\), \(c\in I\), and \(|z|<c+a\), define

\[
q_c(z)=a^2-(|z|-c)^2,
\qquad
g_{h,c}(z)=
\begin{cases}
h^2f(q_c(z)/h^2),&|z|\leq c,\\
q_c(z),&c\leq|z|<c+a.
\end{cases}                                                    \tag{S1}
\]

The agreement at \(|z|=c\) is exact on a neighborhood. Define the complete
dimensionless material and its two-ball reference by

\[
\mathcal D_\varepsilon(c)=
\{y: -c-a<z<c+a,\ \rho^2<g_{h,c}(z)\},
\qquad
\mathcal D_0(c)=B_3(cd)\cup B_3(-cd).
                                                               \tag{S2}
\]

The physical obstacle is \(D_\varepsilon(c)=k^{-1}\mathcal D_\varepsilon(c)\).
For dimensionless scattering write \(U_{\varepsilon,c}\), \(u_{\varepsilon,c}\),
and \(F_{\varepsilon,c}\), with incident wave \(e^{iz}\) and wavenumber one.
The same symbols with subscript zero refer to the complete two-ball response.
On the unchanged upstream spherical band set

\[
y=-cd+r\omega,\quad \omega\in\mathbb S^2,\quad \mu=\omega\cdot d,
\qquad
\alpha_\varepsilon(c,\mu)=\partial_rU_{\varepsilon,c}(-cd+r\omega)|_{r=3}.
                                                               \tag{S3}
\]

The normal in (S3) points out of material into fluid. Axisymmetry makes the
quantity independent of the azimuth. Physical material conormal is

\[
q^{\rm phys}_\varepsilon(c,\mu)=k\alpha_\varepsilon(c,\mu).
\]

**Candidate conclusion.** The following all hold for the explicit family.

1. For every finite positive \(\varepsilon\) and every \(c\in I\),
   \(D_\varepsilon(c)\) is legal CB. It contains the two open reference balls
   and has a cylindrical middle neck of positive radius \(h/k\). The full
   closed symmetric difference, including the smooth junction regions, has
   Newtonian capacity tending to zero uniformly in \(c\). The whole upstream
   band \(\mu\in J\), with a larger spherical band and a fixed radial collar,
   is separated uniformly from every changed cap and neck point.

2. The complete original-load material-zero fields satisfy

   \[
   \sup_{c\in I}\|u_{\varepsilon,c}-u_{0,c}\|_{H^1(B_{16})}\longrightarrow0,
   \qquad
   \sup_{c\in I,\,\mu\in J}
   |\partial_\mu^j(\alpha_\varepsilon-\alpha_0)(c,\mu)|\longrightarrow0,
   \quad j=0,1,2.                                             \tag{S4}
   \]

   The \(H^1\) norm includes the function and all three weak first spatial
   derivatives on the entire ball. In physical coordinates the ball is
   \(B_{16/k}\). The full sources
   \(\Sigma_{\varepsilon,c}=(\Delta_y+1)u_{\varepsilon,c}\), including the
   complete neck reaction, converge uniformly in \(H^{-1}(B_{16})\).
   The full complex far fields converge uniformly, and in each fixed
   \(C^m(\mathbb S^2)\) norm. For each fixed positive \(\varepsilon\),
   \((c,\mu)\mapsto\alpha_\varepsilon(c,\mu)\) is continuous on \(I\times J\).

3. There exists a qualitative \(\varepsilon_*>0\) such that for every
   \(0<\varepsilon<\varepsilon_*\) there is a pair

   \[
   (c_\varepsilon,\mu_\varepsilon)\in\operatorname{int}Q
   \]

   for which the actual field of \(D_\varepsilon(c_\varepsilon)\) vanishes,
   together with its entire spatial gradient, on the complete circle

   \[
   \Gamma_\varepsilon=
   \{x: |kx+c_\varepsilon d|=3,\quad
            (kx+c_\varepsilon d)\cdot d/3=\mu_\varepsilon\}.
                                                                 \tag{S5}
   \]

   Its radius is \(3\sqrt{1-\mu_\varepsilon^2}/k>0\). The scattered far
   field is nonzero. At this circle,

   \[
   \alpha_\varepsilon=0,\qquad
   \partial_\mu\alpha_\varepsilon\ne0,\qquad
   \operatorname{Im}
   \frac{\partial_\mu^2\alpha_\varepsilon}
        {\partial_\mu\alpha_\varepsilon}>3.87.                 \tag{S6}
   \]

4. The actual fluid field is \(C^\infty\) up to the unchanged wall near the
   complete circle. For each fixed such positive \(\varepsilon\), there
   are \(b_\varepsilon,t_\varepsilon>0\) such that, with
   \(n=|kx+c_\varepsilon d|-3\) and
   \(\mu=(kx+c_\varepsilon d)\cdot d/|kx+c_\varepsilon d|\), it has no zero
   when

   \[
   0<n<t_\varepsilon,\qquad
   |\mu-\mu_\varepsilon|<b_\varepsilon,
   \]

   at any azimuth. On the closure \(0\leq n<t_\varepsilon\) its zero set is
   exactly the spherical wall \(n=0\). Thus no distinct real zero-wall patch
   can enter this fluid collar through the critical circle. This is the
   smooth **one-sided** alternative explicitly permitted in TASK.md;
   no assertion about the zero extension inside material is intended.

The historical input is the original reviewed C045/phase034 S(A–C), together
with its complete physical conormal on the parameter square and the strict
degree and derivative enclosures in its original P.md. Its identity and
precise read scope appear in SOURCE_READINGS.md. Native inputs are the
fixed-reference capacity/response argument in fact 788781237016f43a,
proof §1, and the independent forward form/pullback argument in fact
f0504a2b98a31670, Part F. No weak-reference hypothesis \(W\) is imported.

The candidate gives one connected obstacle with a critical circle. It gives
no pair of different obstacles with equal data and no general CB uniqueness
theorem. It claims neither uniqueness nor a smooth nondegenerate branch of
the roots, no convergence of \(\partial_c\alpha_\varepsilon\), no numerical
lower bound for \(\varepsilon_*\), and no uniform local rigidity radius.
