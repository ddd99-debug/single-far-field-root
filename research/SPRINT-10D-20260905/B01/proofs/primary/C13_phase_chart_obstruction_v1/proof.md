# Complete scoped phase-chart theorem and physical inverse obstruction

This proof supplies an actual local analytic elimination of the real boundary equations, conditional geometric identities for smooth physical families, and a physical high-harmonic obstruction to finite-loss inversion of the remaining phase map. It neither constructs a nonlinear equal-data pair nor resolves terminal A/B. All needed spherical and seed calculations are supplied explicitly. No external research-paper theorem is used.

# definition def:outgoing-spherical-functions

## statement

At wavenumber1 define

\[
 h_\ell(r)=(-i)^{\ell+1}\frac{e^{ir}}r
 \sum_{m=0}^{\ell}\frac{(\ell+m)!}{m!(\ell-m)!2^m}\frac{i^m}{r^m}.
\tag{P1}
\]

Direct differentiation verifies $h_\ell''+2h_\ell'/r+(1-\ell(\ell+1)/r^2)h_\ell=0$ and $h_\ell(r)\sim(-i)^{\ell+1}e^{ir}/r$ at positive infinity. These are the outgoing spherical radial functions. Write $P_\ell$ for the Legendre polynomials, orthogonal for $d\mu/2$ with squared norm $1/(2\ell+1)$ and satisfying $|P_\ell|\leq1$ on[-1,1]. Their three-term recurrence is $(\ell+1)P_{\ell+1}=(2\ell+1)\mu P_\ell-\ell P_{\ell-1}$.

# lemma lem:normalized-hankel-estimates

## statement

For every positive r, $h_\ell(r)\ne0$. Put $d_\ell=(2\ell-1)!!$, with $d_0=1$. There are entire functions z_l such that

\[
 h_\ell(r)=-i d_\ell r^{-\ell-1}z_\ell(r),\qquad
 z_\ell(r)\longrightarrow1
\tag{P2}
\]

uniformly on every complex compact set, with convergence also of each fixed derivative. Consequently for fixed r>0

\[
 \operatorname{Re}\frac{h_\ell'(r)}{h_\ell(r)}
 =-\frac{\ell+1}{r}+o(1),\qquad
 \operatorname{Im}\frac{h_\ell'(r)}{h_\ell(r)}
 =\frac1{r^2|h_\ell(r)|^2}>0.
\tag{P3}
\]

For any fixed a>0, all sufficiently large l and all real r>=a satisfy

\[
 r\left|\frac{h_\ell(r)}{h_\ell(a)}\right|\leq2ae^a,
 \quad
 r\left|(\partial_r-i)\frac{h_\ell(r)}{h_\ell(a)}\right|
 \leq\frac{2ae^a(\ell+1)}r.
\tag{P4}
\]

## proof

Reverse the finite sum in(P1), putting j=l-m. Elementary cancellation gives

\[
 z_\ell(r)=e^{ir}\sum_{j=0}^{\ell}\alpha_{\ell j}\frac{(-ir)^j}{j!},
 \qquad
 \alpha_{\ell j}=\prod_{s=0}^{j-1}\frac{2(\ell-s)}{2\ell-s}.
\]

Every alpha lies in[0,1], and for each fixed j it tends to1 as l tends to infinity. On a complex disk, the absolute exponential series dominates uniformly. Splitting off a finite initial segment and then its uniformly small tail proves convergence to $e^{ir}e^{-ir}=1$. Cauchy estimates on a slightly larger disk give convergence of derivatives. Logarithmic differentiation proves the real-part asymptotic in(P3).

The radial ODE with real coefficients shows that $r^2\operatorname{Im}(\overline h_\ell h_\ell')$ is constant for real r>0. Its outgoing asymptotic makes the constant1. A zero of h_l would contradict this flux identity. Division gives the imaginary-part formula(P3). That formula and(P2) also show that the imaginary multipliers decay faster than every inverse polynomial in l.

For large l, (P2) gives $|h_\ell(a)|\geq(d_\ell/2)a^{-\ell-1}$. The positive absolute coefficients in(P1) imply, for r>=a,

\[
 r|h_\ell(r)|\leq\sum_{m=0}^\ell
 \frac{(\ell+m)!}{m!(\ell-m)!2^m}a^{-m}
 =d_\ell a^{-\ell}\sum_{j=0}^\ell\alpha_{\ell j}\frac{a^j}{j!}
 \leq d_\ell a^{-\ell}e^a.
\]

Applying $\partial_r-i$ to a summand removes the exponential derivative and contributes the factor -(m+1)/r. Bounding it by (l+1)/r gives the second estimate after division by the same denominator. Finitely many smaller l have their usual outgoing asymptotics and need no uniform-in-l bound.


# Explicit seed and coordinate convention

All local constructions below are auxiliary to the unchanged terminal problem. Work first at wavenumber one and put
\[
 P=\frac{-15+\sqrt{160\pi^2-375}}4,\quad
 a=-\pi+\sqrt{\pi^2+P},\quad b=a+2\pi,\quad \rho=a/b.
\]
Then $P=ab>0$, $0<a<1$, $b>6$, and
\[
 2P^2+15P+75-20\pi^2=0.
\]
For example $3<\pi<22/7$ makes $P<25/4<2\pi+1$, proving $a<1$ directly from its definition. Define $j_\ell=\operatorname{Re}h_\ell$ and $y_\ell=\operatorname{Im}h_\ell$ on the positive real axis and extend them holomorphically. The functions $j_\ell$ are the regular radial solutions: cancellation of the negative powers in the explicit formula gives their convergent regular series starting with $r^\ell/(2\ell+1)!!$. Define
\[
 f_\ell(r)=j_\ell(r)y_\ell(a)-y_\ell(r)j_\ell(a),\qquad
 Y=P_3(\mu),\quad U_0=\gamma[f_0+i v f_3Y],
\]
where $v$ is any fixed real number and $|\gamma|=1$. Both $f_0$ and $f_3$ vanish at $a,b$. Here is a direct check of the only resonance needed. The finite formula gives
\[
 j_3(s)=\frac{A(s)\sin s-B(s)\cos s}{s},\quad
 y_3(s)=\frac{-A(s)\cos s-B(s)\sin s}{s},
\]
where $A(s)=(15-6s^2)/s^3$ and $B(s)=(15-s^2)/s^2$. Since the endpoint trigonometric factors agree,
\[
 A(a)B(b)-A(b)B(a)=\frac{3(b-a)}{a^3b^3}
 [75-5(a^2+b^2)+25ab+2a^2b^2]=0.
\]
The last equality follows from $a^2+b^2=4\pi^2+2P$ and the quadratic identity for $P$. This proves the degree-three resonance. Degree zero follows from $b-a=2\pi$.

The positive flux identity proved above is exactly $j_\ell y_\ell'-j_\ell' y_\ell=r^{-2}$. Hence $f_\ell'(a)=-a^{-2}$. At a resonant degree $h_\ell(b)=p_\ell h_\ell(a)$ with real nonzero $p_\ell$, and the same Wronskian gives $f_\ell'(b)=-1/(b^2p_\ell)$. In degree zero $p_0=\rho$. In degree three $h_3(s)=-e^{is}(B(s)+iA(s))/s$. The two endpoint real vectors $(B,A)$ are proportional with opposite sign since $a<1$ and $b>6$, so $p_3<0$. With $\kappa=-\rho/p_3>0$, in the rotated coordinates $\widehat U=\bar\gamma U$ one obtains
\[
 g_a=c_a(1+i vY),\qquad g_b=c_b(1-i\kappa vY),\quad
 c_a=-a^{-2},\quad c_b=-(ab)^{-1}.
\]
These normal derivatives are nowhere zero on the real spheres. The real part of the rotated seed is the radial function $f_0$, with two simple roots as required below.

Each radial term has the exact decomposition
\[
 f_\ell(r)=-i h_\ell(a)j_\ell(r)+i j_\ell(a)h_\ell(r).
\]
Thus $U_0$ is a finite entire regular incident field plus a finite outgoing field. Both centered balls are admissible and have this common exterior total field under that auxiliary incidence. No identification of this finite incident sum with the coefficient-one plane wave is made. The fixed phase rotation is only a coordinate convention for taking real and imaginary components: it does not replace the physical field or alter its prescribed incoming coefficient.

# lemma lem:uniform-holomorphic-radial-root-chart

## statement

Let A_0(r) be holomorphic near a real r_0>0, real on the real axis, with A_0(r_0)=0 and c=A_0'(r_0)!=0. Let Omega be a bounded conjugation-invariant complex neighborhood of[-1,1]. Choose delta>0 such that the disk |r-r_0|<=2delta lies in the holomorphy region and

\[
 |A_0'(r)-c|\leq |c|/4\quad (|r-r_0|\leq2\delta).
\]

If V(r,mu) is bounded and holomorphic on that radial disk times Omega, has real values for real r,mu, and $\|V\|_\infty<|c|\delta/4$, then A=A_0+V has a unique root r=R_A(mu) within |r-r_0|<=delta/2. The root is holomorphic on Omega, real on the real interval, and satisfies

\[
 \|R_A-r_0\|_\infty\leq2\|V\|_\infty/|c|.
\]

The map from V to R_A is real analytic on this open Banach ball (complex analytic before restriction to the real-conjugation subspace). There is no loss of angular domain in this root map.

## proof

For |r-r_0|<=delta, Cauchy's derivative estimate gives $|\partial_r V|\leq\|V\|_\infty/\delta$. Define

\[
 \Phi_A(r,\mu)=r-\frac{A_0(r)+V(r,\mu)}c.
\]

Its r derivative has magnitude at most1/2 on that disk, while its displacement at r_0 is at most delta/4. It maps the closed disk of radius delta/2 into itself and is a contraction there, uniformly in mu. Iteration beginning with r_0 gives its unique fixed point, which is exactly the required root. The estimate follows from the contraction inequality at r_0. Iterates are holomorphic in mu and converge uniformly, proving holomorphy; conjugation symmetry proves reality.

The same contraction acts on the Banach space of bounded holomorphic functions on Omega. The composition map (V,R) to V(R(mu),mu) is analytic on the stated smaller radial ball: its expansion in R-r_0 has coefficients bounded by Cauchy's estimates on the larger radial disk and converges geometrically in the sup norm. Thus the iterates are analytic in V, and their locally uniform convergence gives analytic dependence. Equivalently differentiate the fixed-point equation, whose R derivative has norm at most1/2, and use its convergent Neumann inverse; the same uniform holomorphic bounds give every higher analytic derivative. No angular derivative has been taken.

# definition def:two-real-root-phase-map

## statement

Work at k1. For the actual seed $U_0=\gamma_*[f_0(r)+ivf_3(r)P_3(\mu)]$, use the auxiliary coordinates $\widehat U=\overline{\gamma_*}U$, so that

\[
 \widehat U_0=A_0+iB_0=f_0(r)+i v f_3(r)P_3(\mu).
\]

The real part A_0=f_0 has simple zeros at a and b with derivatives c_a,c_b nonzero. For a nearby actual complex field U, write the real-conjugation components A and B of the auxiliary coordinate field $\widehat U$: on real r,mu they are its real and imaginary parts, and off the real set they are their holomorphic extensions. The actual field U and its incident coefficient are unchanged; multiplication by $\overline{\gamma_*}$ is used only to define these coordinates. Restrict fields to finite product neighborhoods in complex (r,mu) containing both radial disks in the preceding lemma. Define R_a(U),R_b(U) as the two roots of A, and define the real phase residual pair

\[
 F(U)=(B(R_a(U),\mu),\ B(R_b(U),\mu)).
\tag{55}
\]

For sufficiently small field perturbations, these maps are real analytic in the indicated field sup norms, their real graphs are positive and strictly nested, and those enclosed domains are admissible. The full two-sphere zero-boundary problem for that field is locally equivalent to F(U)=0. Any prescribed incident/outgoing decomposition of U is unchanged by this elimination.

## proof

Apply the preceding root chart on disjoint radial disks about a,b, reducing their sizes if necessary to preserve positivity and separation. The imaginary component B is holomorphic on the larger radial disks, so its composition with the root graphs is analytic by the same Cauchy estimate. On the real interval the functions are real; the roots yield real analytic radial graphs. Their enclosed domains are bounded, with smooth analytic boundary and connected exterior. A vanishes on both graphs by construction, so U vanishes there exactly when both entries of F vanish. The roots are unique among nearby real graphs. This changes neither the field nor its incoming or outgoing parts.

# lemma lem:actual-fixed-flux-projection-for-phase-residual

## statement

Restrict the previous field neighborhood to actual Helmholtz fields on a region containing the moving annulus. Put

\[
 \lambda_0(f_a,f_b)=b^2c_b\int_{S^2}f_b\,d\omega
                    -a^2c_a\int_{S^2}f_a\,d\omega,
 \qquad Y_0=(0,1),
\]
\[
 \Pi_0 F=F-Y_0\lambda_0(F)/\lambda_0(Y_0).
\]

Then, after shrinking the field neighborhood in a fixed C1 norm on the real annulus if necessary,

\[
 \Pi_0 F(U)=0\quad\Longleftrightarrow\quad F(U)=0.
\tag{56}
\]

This is an actual nonlinear equivalence on the stated field neighborhood, not just a coefficientwise identity.

## proof

Both A and B solve the real-wavenumber Helmholtz equation. Green's identity in the moving annulus gives $\int_{\partial\Omega}(A\partial_\nu B-B\partial_\nu A)=0$. Since A vanishes on both root graphs, it follows that the oriented integral of $B\partial_\nu A$ is zero. Pulling the two graphs back to S2 defines a real linear functional $\lambda_U$ on the phase residuals with $\lambda_U(F(U))=0$. Its value at the seed is lambda_0, up to an irrelevant common sign convention.

If the projected residual is zero then $F(U)=sY_0$ for a real scalar s. Hence $s\lambda_U(Y_0)=0$. The latter factor is the outer integral of its normal derivative of A. At the seed this is $4\pi b^2 c_b!=0$, and by C1 continuity it remains nonzero on a sufficiently small neighborhood. Thus s=0. The reverse implication is immediate. Angular C1 control on the real sphere follows from the holomorphic bounds on a fixed complex neighborhood, so the earlier chart and this neighborhood are compatible.

# lemma lem:derivative-of-the-real-root-phase-map

## statement

For a first field variation $\dot U=\dot A+i\dot B$ at the phase-rotated seed, the graph and phase derivatives are

\[
 \dot R_j=-\dot A_j/c_j,
 \qquad \dot F_j=\dot B_j-(d_j/c_j)Y\dot A_j,
\]

where $\partial_r B_0|_{r_j}=d_jY$. If dotF=0 and a second field variation is specified, the second phase variation has the exact form

\[
 \ddot F_j=\ddot B_j-(d_j/c_j)Y\ddot A_j
 +2\dot R_j\left(\partial_r\dot B_j-(d_j/c_j)Y\partial_r\dot A_j\right).
\tag{57}
\]

## proof

Differentiate A(R_j,mu)=0 and B(R_j,mu). The first formulas follow immediately. At second order eliminate ddotR using the twice-differentiated A equation. The remaining pure quadratic radial term is $\dot R_j^2(B_0''-(d_j/c_j)Y A_0'')$. At a zero sphere the radial Helmholtz equation gives $A_0''=-2c_j/r_j$ and $B_0''=-2d_jY/r_j$, so this term is exactly zero. This yields(57). The first-order zero condition identifies these graph derivatives with the original common-boundary first displacements.


# proposition prop:normal-phase-and-weighted-velocity-evolution

## statement

Let Gamma_t be a smooth moving closed sound-soft boundary, parametrized with velocity $\partial_t X=h\nu$ and surface Jacobian J relative to fixed reference coordinates. The normal points from the obstacle into the exterior; let $\mathcal H=\operatorname{div}_\Gamma\nu$ be the sum of its principal curvatures. Suppose $U_t=I_t+w_t$ is a physical Helmholtz family at fixed real k, with w_t outgoing and $U_t|_{\Gamma_t}=0$. Assume enough joint smoothness for two time derivatives and all displayed spatial derivatives, and that the first two Eulerian derivatives of w_t are outgoing in the instantaneous exterior. At a time under consideration suppose $g=\partial_\nu U$ is nonzero on the boundary. Dots on boundary quantities mean material derivatives. Put $q=\partial_t I_t$ and

\[
 Qq=\partial_\nu q-Tq,\quad
 B_g h=\operatorname{Re}\frac{T(gh)}g,\quad
 C_g h=\operatorname{Im}\frac{T(gh)}g,
\]

where T is the outgoing Dirichlet-to-Neumann map of the instantaneous exterior domain. Then

\[
 \dot g=Qq-T(gh)-\mathcal Hgh,\qquad
 \dot J=\mathcal HhJ,
\tag{58}
\]
\[
 \dot\theta=\operatorname{Im}(Qq/g)-C_g h,
 \quad \theta=\arg g\text{ with any locally chosen phase},
\tag{59}
\]

and for the real weighted normal velocity $m=h|g|^2J$,

\[
 \frac{\dot m}{|g|^2J}
 =\dot h-2h B_g h-\mathcal Hh^2
                  +2h\operatorname{Re}(Qq/g).
\tag{60}
\]

At a reference sphere, normal motion and radial graph motion have the same first speed and normal second acceleration. Thus $\dot h=H$, $\mathcal H=2/r$, and the real change $\widetilde H=H-2hB_g h-2h^2/r$ is exactly

\[
 \widetilde H=\frac{\dot m}{|g|^2J}-2h\operatorname{Re}(Qq/g).
\tag{61}
\]

More generally, on any such moving boundary its second-order boundary equation, with $V_2=\partial_t^2U$ the Eulerian second derivative, can be written

\[
 V_2+g\frac{\dot m}{|g|^2J}+2i g h\dot\theta=0.
\tag{62}
\]

## proof

Let V be the Eulerian first field derivative. Differentiating the zero boundary condition gives $V=-gh$ on Gamma. Because $V=q$ plus an outgoing field, its normal derivative is $\partial_\nu V=Qq+TV=Qq-T(gh)$.

Differentiate $g=\nu\cdot\nabla U$ along the normal motion. The derivative of the unit normal is tangent, while $\nabla U=g\nu$ on a zero Dirichlet boundary, so their scalar product vanishes. The remaining terms give $\dot g=\partial_\nu V+h\partial_\nu^2U$. In normal coordinates, Helmholtz and the zero tangential trace give $\partial_\nu^2U=-\mathcal H g$, since U and its surface Laplacian vanish. This proves the first identity(58).

For the Jacobian identity, choose any local reference coordinates y^alpha. The induced metric is $G_{\alpha\beta}=\partial_\alpha X\cdot\partial_\beta X$. Its derivative under $\partial_tX=h\nu$ is $\dot G_{\alpha\beta}=h(\partial_\alpha\nu\cdot\partial_\beta X+\partial_\beta\nu\cdot\partial_\alpha X)$; derivatives of h multiply a normal vector orthogonal to the surface tangents. Hence $\dot J/J=(1/2)\operatorname{tr}(G^{-1}\dot G)=h\operatorname{div}_\Gamma\nu$. This proves the second identity and fixes its sign convention (an outward expanding sphere has increasing area).

Taking imaginary and real parts of $\dot g/g$ proves(59) and

\[
 \partial_t\log|g|=\operatorname{Re}(Qq/g)-B_g h-\mathcal Hh.
\]

Differentiate $m=h|g|^2J$ and substitute these two logarithmic derivatives to obtain(60), without dividing by h. On a reference sphere, the difference between a radial graph path and a normal parametrization has only tangential second acceleration; the zero-boundary gradient is normal, so the second trace formula depends only on H. Substituting $\mathcal H=2/r$ gives(61), where $\widetilde H=H-2hB_g h-2h^2/r$.

For completeness, derive(62) directly without relying on a previously proved second-order formula. Twice differentiating $U_t(X(t,y))=0$ gives

\[
 V_2+2h\partial_\nu V+\dot h\,g+h^2\partial_\nu^2U=0.
\]

Indeed $X_{tt}=\dot h\nu+h\dot\nu$, and its tangential part pairs to zero with $\nabla U=g\nu$. Substitute $\partial_\nu V=Qq-T(gh)$ and $\partial_\nu^2U=-\mathcal H g$ to obtain

\[
 V_2+g(\dot h-2hB_g h-\mathcal Hh^2)
                 +2hQq-2igh C_g h=0.
\]

Using(60), the real incident terms cancel and the last imaginary term becomes $2igh[\operatorname{Im}(Qq/g)-C_g h]=2igh\dot\theta$. This proves(62) on the general instantaneous boundary.


# definition def:analytic-spectral-norms

## statement

Use normalized spherical area and the real orthonormal axisymmetric basis $\psi_\ell=\sqrt{2\ell+1}P_\ell(\mu)$. For $s,\sigma\in\mathbb R$, define on coefficient sequences

\[
 \|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2.
\tag{63}
\]

The completion is denoted $\mathcal H^s_\sigma$. At $\sigma=0$ it is a Sobolev sequence norm equivalent to the usual axisymmetric spherical $H^s$ norm. Positive $\sigma$ imposes exponential angular regularity. All test functions used below are real polynomials, so they belong to every such space.

Suppose a complex Helmholtz seed vanishes at two spheres $a<b$ and, after a fixed unit phase rotation used only for coordinates, has derivatives

\[
 g_a=c_a(1+i\alpha Y),\qquad g_b=c_b(1+i\beta Y),
 \quad Y=P_3(\mu),\quad c_a c_b\ne0,
\tag{64}
\]

with $c_a,c_b,\alpha,\beta$ real. This includes the exact degree-zero/degree-three seed with $\alpha=v$, $\beta=-\kappa v$.

# lemma lem:actual-coupled-phase-linearization

## statement

For a polynomial $f=\sum f_\ell\psi_\ell$, define its finite outgoing field by $E_a f(r,\mu)=\sum f_\ell h_\ell(r)\psi_\ell(\mu)/h_\ell(a)$. Its trace at $b$ is $\mathcal P f$, with diagonal entries $p_\ell=h_\ell(b)/h_\ell(a)$. All formulas in this lemma use the rotated field coordinates. Given a real polynomial $h$, put $V_h=E_a(-g_a h)$. The corresponding unrotated physical outgoing variation is $\gamma V_h$. The first derivative of the inner phase residual in the scalar real-root chart is zero. The outer phase derivative is

\[
 Lh=-\operatorname{Im}\mathcal P(g_a h)
                  +\beta Y\operatorname{Re}\mathcal P(g_a h).
\tag{65}
\]

These variations have zero incident derivative. They are legitimate directions of the actual analytic field chart: for each fixed $h$, $U_0+\varepsilon\gamma V_h$ lies in that chart for sufficiently small real $\varepsilon$. The candidate graphs given by the chart are actual positive strictly nested analytic graphs. Only their inner phase derivative vanishes; their exact phase residuals are not asserted to vanish.

## proof

The inner trace is $-g_a h$, whose real and imaginary parts are $-c_a h$ and $-c_a\alpha Yh$. The derivative of its real root is therefore $h$. Its phase derivative is $-c_a\alpha Yh+\alpha Yc_a h=0$. At the outer sphere the trace is $-\mathcal P(g_a h)$. Applying the outer phase derivative $\dot B-\beta Y\dot A$ gives(65). Since $g_a h$ is a polynomial, its outgoing extension is a finite sum of outgoing spherical waves and is holomorphic at every positive radius in both independent variables $(r,\mu)$. On each fixed product neighborhood it has finite norm. Thus a sufficiently small scalar multiple is in the actual chart. Multiplying it by the fixed unit phase gives the physical variation and changes no incident part.

# lemma lem:unavoidable-fixed-analytic-width-loss

## statement

Put $\rho=a/b$ and $\eta=\log(b/a)>0$. For any real $s,t,\sigma,\tau$ with $\tau-\sigma<\eta$, the exact operator(65) extends compactly from $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$. More precisely, for

\[
 e_n=(1+n)^{-s}e^{-\sigma n}\psi_n
\]

one has

\[
 \|e_n\|_{s,\sigma}=1,\qquad
 \|Le_n\|_{t,\tau}\leq C(1+n)^{t-s}
                      e^{-(\eta+\sigma-\tau)n}.
\tag{66}
\]

The same obstruction survives any finite number of scalar gauges, any finite collection of added scalar control columns, and any bounded invertible linear changes of the specified input and output norms. Specifically, if $\Lambda_1,\ldots,\Lambda_m$ are continuous real linear functionals on $\mathcal H^s_\sigma$, there are real polynomials $u_N$ of unit input norm, supported in degrees $N,\ldots,N+m$, for which every $\Lambda_j(u_N)=0$ and $\|Lu_N\|_{t,\tau}\to0$. Hence no bounded linear left inverse on this gauged subspace, and no norm estimate with any fixed finite Sobolev loss when $\sigma=\tau$, is possible.

The conclusion is a necessary obstruction only. It asserts neither a bounded inverse at the threshold $\tau-\sigma=\eta$ nor nonlinear nonexistence.

## proof

The explicit finite Hankel formula gives

\[
 h_\ell(r)=-i(2\ell-1)!!\,r^{-\ell-1}z_\ell(r),
 \qquad z_\ell(r)\to1
\]

at every fixed positive radius. Consequently $p_\ell=\rho^{\ell+1}z_\ell(b)/z_\ell(a)$ and

\[
 |p_\ell|\leq C_0\rho^\ell\quad(\ell\geq0).
\tag{67}
\]

The finitely many initial indices are absorbed into $C_0$, since their denominators do not vanish. Multiplication by $Y$ has bandwidth three in the Legendre basis. Its matrix coefficients have absolute value at most $\|Y\|_\infty\leq1$, by orthonormality. Formula(65) has two such multiplications and a diagonal propagation, so its matrix has bandwidth at most six. For a contributing entry $L_{\ell n}$ every propagation index differs from $n$ by at most three. Thus

\[
 L_{\ell n}=0\ (|\ell-n|>6),\qquad
 |L_{\ell n}|\leq C_1\rho^n.
\tag{68}
\]

Constants absorb the finite factors $\rho^{-3}$, the number of bands, and the coefficients in(64). The polynomial and exponential output weights at $\ell$ differ from their values at $n$ by bounded factors on these finitely many bands, proving(66). Conjugating by the two diagonal norm weights yields finitely many weighted shifts whose coefficients tend to zero, because the remaining exponential has strictly negative exponent. Truncating each such shift to finitely many columns gives operator-norm convergence to a finite-rank operator. This proves compactness directly.

The $m+1$ dimensional real span of $e_N,\ldots,e_{N+m}$ has a nonzero intersection with the common kernel of the $m$ functionals. Choose a unit vector $u_N$ in that intersection. The uniform version of(66) on this fixed-length block, followed by Cauchy--Schwarz, makes its output norm tend to zero. Therefore an estimate $\|u\|_{s,\sigma}\leq C\|Lu\|_{t,\tau}$ on this subspace is impossible. Adding finitely many scalar control columns produces a map $(u,c)\mapsto Lu+Bc$; take the same $u_N$ and $c=0$. Adding the gauges as output coordinates also does nothing since they vanish. Bounded invertible coordinate changes preserve this contradiction by their upper and lower norm bounds. This covers finite controls without assuming that the controls themselves annihilate high modes.

Finally, when $\sigma=\tau$, the strictly decaying exponential dominates every fixed choice of $t-s$. Thus no fixed finite derivative loss restores the lower estimate.

# lemma lem:no-differentiable-inverse-in-these-norms

## statement

Suppose a nonlinear reduced physical phase map is differentiable at the seed in one of the norm pairs of the preceding lemma, with derivative $L$ on the zero-incident directions(65), with or without the stated finite gauges and controls. It cannot have a differentiable local inverse whose derivative is bounded in those norms. The same applies after a differentiable change of coordinates having bounded invertible derivative in those norms.

## proof

The chain rule for an inverse gives a bounded left inverse to the derivative on those directions. Applying it to $u_N$ would give $1\leq C\|Lu_N\|_{t,\tau}\to0$, a contradiction. This is an implication conditional on the indicated norm differentiability; it does not presume the nonlinear phase map is defined between every one of these completed sequence spaces. The actual polynomial field directions used to derive its derivative were already constructed above.


# lemma lem:fixed-target-dilation-and-scope

## statement

All local statements above transfer exactly to the original fixed $k>0,d$ by $y=kx$, with physical seed radii $a/k,b/k$. The logarithmic propagation loss remains $\eta=\log(b/a)$. A unit-phase rotation used as a coordinate convention changes no physical incident field. The conditional material identities were already stated for arbitrary fixed real $k$.

## proof

If $U(y)$ solves $(\Delta_y+1)U=0$, then $U(kx)$ solves $(\Delta_x+k^2)U(kx)=0$. The outgoing finite radial factors become $h_\ell(k|x|)$; since $\partial_{r_x}=k\partial_{r_y}$, their radiation condition has exactly the original wavenumber. Physical root radii and first displacements are the dimensionless ones divided by $k$, and normal derivatives are multiplied by $k$, so their products in each first boundary equation are unchanged. Propagation entries remain $h_\ell(b)/h_\ell(a)$, and their ratio of geometric radii is still $a/b$. Norm bounds acquire only fixed nonzero constants, which cannot remove the singular sequences. Dilation takes the positive nested analytic graphs to positive nested analytic graphs and preserves boundedness and connected exteriors. Throughout $\mu=\widehat x\cdot d$ uses the originally prescribed direction.

If the incident homotopy includes the term $e^{iy\cdot d}$, the same pullback gives exactly $e^{ikx\cdot d}$ with coefficient one. The coordinate components $A,B$ of $\bar\gamma U$ are used only to locate zeros and take derivatives; the physical field remains $U$. These observations do not remove the finite auxiliary incident part of the annular seed or show exact equal far fields for a pure-plane pair.

# theorem thm:actual-phase-chart-and-unavoidable-propagation-loss

## statement

For the explicit degree-zero/degree-three annular seed with any fixed real amplitude v and unit complex phase, normalized radii $a=-\pi+\sqrt{\pi^2+P}$, $b=a+2\pi$, $P=(-15+\sqrt{160\pi^2-375})/4$, and its exact dilation to the originally fixed k>0,d, the following scoped conclusions hold.

1. On sufficiently small fixed finite complex radial and angular field neighborhoods, the two real boundary equations have unique real analytic radial roots. The roots and the two remaining imaginary phase residuals depend real analytically on the field, with no angular-domain loss in the root construction. For actual Helmholtz fields on the moving annulus, vanishing of a fixed codimension-one projection of the phase residuals is equivalent to their full vanishing. The candidate graphs are positive, strictly nested, and bound admissible real analytic obstacles. Any given incident/outgoing decomposition is unchanged.

2. For any sufficiently smooth normal motion of a physical zero-Dirichlet boundary with nonvanishing complex normal derivative g, normal speed h, and surface Jacobian J, put $q=\partial_t I$, $Qq=\partial_\nu q-Tq$, $B_g h=\operatorname{Re}(T(gh)/g)$, $C_g h=\operatorname{Im}(T(gh)/g)$, $\mathcal H=\operatorname{div}_\Gamma\nu$, and $m=h|g|^2J$, where T is the instantaneous outgoing Dirichlet-to-Neumann map. With material dots and $V_2=\partial_t^2U$ the Eulerian second derivative, the exact identities are $\dot g=Qq-T(gh)-\mathcal Hgh$, $\dot J=\mathcal HhJ$, $\dot\theta=\operatorname{Im}(Qq/g)-C_g h$, $\dot m/(|g|^2J)=\dot h-2h B_g h-\mathcal Hh^2+2h\operatorname{Re}(Qq/g)$, and $V_2+g\dot m/(|g|^2J)+2igh\dot\theta=0$. At a sphere this identifies the quadratic real displacement change with an actual material density. These identities are conditional on a smooth physical family and do not assert its existence.

3. In the real-root chart at the seed, the actual outgoing zero-incident variations $E_a(-g_a h)$ in rotated coordinates (physical variations $\gamma E_a(-g_a h)$), for real polynomial h, have zero inner phase derivative and outer phase derivative Lh=-Im P(g_a h)+beta Y Re P(g_a h). Use $\|h\|_{s,\sigma}^2=\sum_{\ell\geq0}(1+\ell)^{2s}e^{2\sigma\ell}|h_\ell|^2$ in the normalized orthonormal Legendre basis. For every real spectral norm pair $\mathcal H^s_\sigma$ to $\mathcal H^t_\tau$ with $\tau-\sigma<\log(b/a)$, this operator is compact and has real polynomial unit input sequences with output tending to zero, even after imposing arbitrarily many fixed finite scalar gauges. Consequently finite control columns and bounded invertible coordinate changes cannot yield a bounded left inverse, and a differentiable nonlinear inverse with bounded derivative in those norms is impossible whenever the corresponding nonlinear map is defined and differentiable there. This includes every fixed finite Sobolev loss at equal exponential weights.

These conclusions establish an actual local geometric reduction and an exact physical obstruction to finite-loss coupled inversion. They do not exclude inversion in more singular or geometry-dependent analytic spaces, do not integrate the formal or smooth-flat annular family into an exact nonlinear equal-data family, do not eliminate the auxiliary incident modes, and do not resolve terminal alternative A or B.

## proof

The elementary spherical and seed calculations construct the stated auxiliary Helmholtz seed and its two nowhere-zero derivative polynomials. The uniform root lemma applied to its radial real part at each simple zero proves the actual analytic chart, and the Green identity proves the fixed-flux equivalence. The direct differentiation and induced-metric calculation prove the material density identities, including the general second trace identity. The actual outgoing polynomial variations yield exactly the linear map L, and the finite-band propagation estimate constructs the claimed singular sequences and proves all finite-gauge, finite-control, and bounded-coordinate invariances. The chain rule proves the nonlinear inverse obstruction in the stated norm setting. The preceding dilation lemma gives the fixed-target scaling and admissibility checks. All conclusions retain the explicit local and auxiliary-incidence scope stated here.
