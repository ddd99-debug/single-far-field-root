# Complete proof and physical-source audit

stage11b round18. PHAROS. **AUTHOR_UNVERIFIED; no verifier submission.**
The statement is S.md. All new steps below belong to this one author
candidate. The unaccepted round17 and n27/n29 work is reconstructed at
the used interfaces, with its full original evidence also retained in
sources/. It is not cited as fact-graph truth.

## 1. Actual differentiability, first variations and the entire Hessian

Fix one smooth positive-channel body throughout this section. Its
complete exterior Dirichlet inverse exists at every real \(k>0\).
For clarity, it can be constructed by the combined layer
\(D_k-i\zeta S_k\), \(\zeta\) real and nonzero, on the entire boundary.
The trace operator is Fredholm of index zero. A null density gives a
zero-trace outgoing exterior solution; the imaginary Green identity and
the full outgoing spherical expansion make it zero. The interior layer
then satisfies a homogeneous impedance condition with nonzero imaginary
coefficient. Its imaginary energy identity, the layer jumps and Cauchy
continuation give zero density. This establishes invertibility without
an interior Dirichlet nonresonance assumption.

Pull back a fixed smooth normal-graph curve to the original complete
wall. Differentiating the layer kernels is legitimate on the smooth
Sobolev scale: each extra kernel derivative is accompanied by a
displacement difference of its two surface arguments, of first order
at the diagonal. The resulting weak singularities have the same order
after the appropriate surface derivatives. The operator families and
their inverses are twice differentiable along each fixed smooth curve.
Evaluation on the separated observation wall is smooth. This proves
the actual second-order Taylor expansion used below, at each fixed
positive \(h\). No assertion uniform in \(h\) or in an oscillation
frequency is made.

Construct the adjoint (2) by taking \(S_\Sigma\overline T\) and
subtracting its outgoing zero-Dirichlet correction at \(\Gamma\).
Thus it has the full stated layer source and jump.
For any homogeneous outgoing \(w\) with complete trace \(f\) at
\(\Gamma\), Green's bilinear identity, split at \(\Sigma\), gives
\[
                 \int_\Sigma\overline T\,w=\int_\Gamma f q.       \tag{16}
\]
The fluid-outward normal at the inner boundary is \(-n\), and the
outgoing/outgoing Wronskian at infinity vanishes. These signs fix (16).

Write \(H_\Gamma=\operatorname{div}_\Gamma n\).
For real \(\rho,\alpha\in C_c^\infty(P)\), and real smooth
\(\eta,\beta\) on the complete \(\Sigma\), use the graph curve
\[
 f(t)=t\rho+\tfrac12t^2\alpha,\qquad
 \sigma(t)=t\eta+\tfrac12t^2\beta .
\]
Let \(w=-{\cal E}_\Gamma(\rho g)\) be the first physical derivative,
where \({\cal E}_\Gamma\) is the complete outgoing solution operator.
Let \(a_2\) denote the Eulerian second physical derivative. Differentiating
the zero trace on the moving material wall gives
\[
 w|_\Gamma=-\rho g,\qquad
 a_2|_\Gamma=2\rho\Lambda_\Gamma(\rho g)
                  +H_\Gamma\rho^2g-\alpha g.                     \tag{17}
\]
Here \(\partial_n^2U=-H_\Gamma g\), since the original Dirichlet
trace is zero on the whole wall. Put \(W=w|_\Sigma\). Direct
differentiation of the pulled-back residual gives
\[
 \dot T=W+\eta r,\quad
 \ddot T=a_2|_\Sigma+2\eta\partial_Nw
                        +\eta^2\partial_N^2U+\beta r .
\]
Consequently
\[
 K'=-\int_P\rho\,\operatorname{Re}(gq)
                   +\int_\Sigma\eta\,\operatorname{Re}(\overline T r).
                                                               \tag{18}
\]
At joint stationarity the entire Hessian is
\[
 \begin{split}
 K''(\rho,\eta)&=Q(\rho)+2\int_\Sigma\eta B_\rho
                                      +\int_\Sigma c_\Sigma\eta^2,\\
 Q(\rho)&=\|W\|_{L^2(\Sigma)}^2
            +2\operatorname{Re}\int_P\rho q\Lambda_\Gamma(\rho g),\\
 B_\rho&=\operatorname{Re}(\overline r W+\overline T\,\partial_Nw),\\
 c_\Sigma&=|r|^2+\operatorname{Re}(\overline T\,\partial_N^2U).
 \end{split}                                                    \tag{19}
\]
Every term is actual. Acceleration and material curvature terms vanish
by the two first-stationarity equations; none was dropped before using
them. The complete material DtN includes the cavity, channel, mouth,
all remaining wall and all radiating modes.

The reference-area convention is significant. On the deformed
observation wall the physical adjoint density is
\(\overline{T_t}/J_t\), where \(J_t\) is its surface Jacobian.
The differentiated full source is therefore
\[
 (\Delta+k^2)\dot v
   =-(\overline W+\eta\overline r)\delta_\Sigma
               +\operatorname{div}(\eta\overline T N\delta_\Sigma),
 \qquad \dot v|_\Gamma=-\rho q.                                \tag{20}
\]
It has jumps \([\dot v]=\eta\overline T\) and
\([\partial_N\dot v]=-\overline W-\eta\overline r\).
Indeed differentiation of
\(\int_\Sigma\overline{T_t(x)}\varphi(x+\sigma(t,x)N)dS_x\)
gives exactly the two distributions in (20), with the displayed signs.
Thus (19) is consistent with the full moving-layer adjoint, rather than
an adjoint falsely continued as homogeneous through \(\Sigma\).

## 2. Smooth division, the exact local symbol and actual phase circles

Assume first stationarity near \(x_*\). The inverse function theorem
allows the genuine coordinates
\((x,y)=(\operatorname{Re}g,\operatorname{Im}g)\) on a disk centered
at the transverse zero. Write \(q=A+iB_1\), with \(A,B_1\) real smooth.
The equation is
\[
                         xA-yB_1=0.                            \tag{21}
\]
Setting \(x=0\) gives \(B_1(0,y)=0\) for \(y\ne0\), and continuity
gives it at \(y=0\). The fundamental theorem of calculus gives
\[
 B_1(x,y)=x b(x,y),\quad
 b(x,y)=\int_0^1\partial_x B_1(tx,y)\,dt.
\]
Substitution in (21) gives \(A=yb\) for \(x\ne0\) and then everywhere.
Thus \(q=i b\overline g\) with real smooth \(b\), including the zero.
No quotient by \(g\) was used there.

We now derive the symbol that is NECESSARY for (19) to be nonnegative.
Locally the full exterior DtN is a classical operator of order one,
with principal symbol \(-|\xi|\). One way to see the sign and the
orders needed here is to factor the normal-coordinate equation
\(\partial_t^2+H(t)\partial_t+\Delta_{\Gamma_t}+k^2\).
The solution decaying into the fluid has leading normal derivative
\(-|\xi|\); the Riccati symbol recursion determines the lower orders.
At each stage the new coefficient is divided by \(2|\xi|\).
The zeroth-order potential \(k^2\) first enters the order-minus-one
coefficient. A boundary-supported Poisson parametrix obtained from
this factorization has a smoothing error; correcting its compact
forcing with the complete outgoing inverse preserves that local
symbol. It is not an inverse of a possibly resonant single layer.

For a primary proof of this local factorization, the exact source read
is R. Gabdurakhmanov, *On the Dirichlet-to-Neumann operator for the
Connection Laplacian*, arXiv:2112.13466v1, Proposition 3.2,
Proposition 3.4 and Corollary 3.5, equations (3.6)--(3.10).
The stated result is that, in boundary normal coordinates, the DtN
map has the full symbol of the factor \(A\), is classical of order one,
and has leading term \(-\sqrt{g^{ij}\xi_i\xi_j}\) for differentiation
into the domain. Its proof constructs the coefficients recursively.
Here the bundle is scalar with trivial connection, the inward
coordinate is our fluid coordinate, and adding \(k^2\) changes only
the zeroth-order \(q_0\) in that written recursion. The full exterior
condition affects the smoothing correction. No global compact-manifold
uniqueness assertion from that paper is transferred to this scattering
problem.

Write \(\Lambda_\Gamma=R_{\rm op}+iI_{\rm op}\) by its real and imaginary
kernels. Both real operators are bilinearly symmetric, by outgoing
Green symmetry. The imaginary kernel is smooth: the outgoing Green
kernel minus its conjugate has no real fundamental singularity, and
its imaginary part equals its full outgoing flux pairing. Taking both
boundary normal derivatives expresses \(I_{\rm op}\) as an integral
over the sphere of smooth Poisson far-field functions. This also
proves the assertion on a wall with a cavity and positive channel.
Thus \(R_{\rm op}\) has leading symbol \(-|\xi|\), while \(I_{\rm op}\)
is smoothing.

On a nonzero-\(g\) patch write \(g=u+ia_1=|g|e^{i\theta}\).
The real symmetric operator representing the material term in (19) is
\[
 \begin{split}
 {\cal A}={}&M_{a_1}[M_b,R_{\rm op}]M_u
                   -M_u[M_b,R_{\rm op}]M_{a_1}\\
 &-M_{bu}I_{\rm op}M_u-M_uI_{\rm op}M_{bu}
   -M_{ba_1}I_{\rm op}M_{a_1}-M_{a_1}I_{\rm op}M_{ba_1}.
 \end{split}                                                    \tag{22}
\]
For example its first line is
\(M_{a_1}[[M_b,R_{\rm op}],M_u]
 -M_u[[M_b,R_{\rm op}],M_{a_1}]\); the apparent order-zero
terms cancel exactly. In local orthonormal cotangent coordinates the
double-commutator symbol is
\[
 \sigma_{-1}({\cal A})(x,\xi)
   =\frac{|g|^2}{|\xi|}
       \{db\cdot d\theta-(db\cdot\widehat\xi)
                             (d\theta\cdot\widehat\xi)\}
   =\frac{|g|^2}{|\xi|}db(\tau)d\theta(\tau),                    \tag{23}
\]
where \(\tau\) is either unit tangent perpendicular to \(\xi\).
The identity follows from
\(\partial_\xi^2(-|\xi|)
 =-(I-\widehat\xi\otimes\widehat\xi)/|\xi|\) and
\(u\,da_1-a_1\,du=|g|^2d\theta\).
The map \(\rho\mapsto W\) is smoothing because the two walls are
positively separated.

If (23) is negative at one nonzero covector, choose a real bump \(A_0\)
and a local real phase \(\varphi\), with \(d\varphi\ne0\), so it is
negative throughout the bump support. For
\(\rho_N=A_0\cos(N\varphi)\), the local symbol expansion gives
\[
 Q(\rho_N)=\frac1{2N}\int A_0^2
                         \sigma_{-1}({\cal A})(x,d\varphi)\,dS
                                +O(N^{-2}) .                  \tag{24}
\]
The smoothing terms decay faster than any fixed inverse power of \(N\).
This expansion follows directly by substituting the oscillatory input
in the symbol integral; the two same-sign phases have nonstationary
phase and the opposite-sign phases give the factor \(1/2\).
Choose a sufficiently large but FINITE integer \(N\), then freeze it.
It gives a fixed negative actual second derivative.

Therefore \(Q\ge0\) for all real controls would force
\(db(\tau)d\theta(\tau)\ge0\) for every tangent direction. If a nonzero
covector \(\beta\) and another real covector \(\alpha\) have
\(\alpha(w)\beta(w)\ge0\) for every \(w\), then
\(\alpha=\lambda\beta\), \(\lambda\ge0\): any nonzero value of
\(\alpha\) on \(\ker\beta\), combined with a vector where \(\beta=1\),
would give products of both signs. Apply this with \(\beta=d\arg g\).
It is nonzero at every point of the punctured \(g\)-coordinate disk.
This proves (5); \(\lambda\) is smooth there.

For each sufficiently small \(s>0\), use the ACTUAL closed curve
\(\gamma_s(t)=g^{-1}(s e^{it})\), \(0\le t\le2\pi\).
It obeys \(d\arg g(\dot\gamma_s)=1\), regardless of the orientation
of the physical wall chart. Hence
\[
 0=b(\gamma_s(2\pi))-b(\gamma_s(0))
                      =\int_0^{2\pi}\lambda(\gamma_s(t))\,dt .
 \]
The continuous nonnegative integrand is zero on that circle.
All radii together fill the punctured disk; thus \(db=0\) there and
\(b=c\) is one real constant. Smoothness extends it through the zero.
An orientation-reversing transverse zero causes no change: the
curves were oriented by increasing actual phase, not by an invented
surface orientation.

## 3. Continuation through the entire fluid and the retained outer jump

The region \(\Omega=E\setminus\overline D\) is connected. Join any
point to infinity by a path in the connected \(G\), and stop at the
first crossing of \(\Sigma\). The preceding path lies in \(\Omega\).
The interior collar of the complete connected \(\Sigma\), disjoint
from \(D\), is connected. Every component of \(\Omega\) therefore
meets this same collar. This includes the cavity and the entire channel.

For a constant lock put \(z=v-ic\overline U\) in \(\Omega\).
It has zero Dirichlet and Neumann data on a nonempty open material
patch. Extending by zero across that patch produces a distributional
homogeneous Helmholtz solution: both interface sources vanish.
Constant-coefficient elliptic analyticity and continuation imply
\(z=0\) throughout \(\Omega\). At the observation wall, the outgoing
exterior solution for the trace of \(v\), together with its actual
jump, then yields
\[
              ic(\Lambda_\Sigma\overline T-\overline r)
                            =-\overline T.                     \tag{25}
\]
We have stopped continuation at \(\Sigma\) and used its jump; no
homogeneous propagation of this identity to infinity is asserted.

The full Green identity for \(U\) on \(\Omega\) gives
\(\operatorname{Im}\int_\Sigma\overline T r=0\).
Whole-\(\Sigma\) stationarity gives its real part zero. Multiplying
(25) by \(T\), integrating on the COMPLETE wall, and putting
\(A_\Sigma=\int T\Lambda_\Sigma\overline T\), gives
\[
                         ic A_\Sigma=-M .                      \tag{26}
\]
If \(c=0\), (25) implies \(T=0\), contrary to \(M>0\).
Otherwise \(A_\Sigma=iM/c\) and in particular
\({\cal E}_\Sigma(T)=0\).
Let \(u_{\rm ext}\) be the homogeneous outgoing exterior solution with
Dirichlet trace \(\overline T\) on \(\Sigma\). The full FF4 flux
normalization of accepted **edce6d1507222d53**, part 1, also gives
\(\operatorname{Im}A_\Sigma
 =k\|F_{u_{\rm ext}}\|^2/(16\pi^2)>0\),
so \(c>0\). This extra sign is consistent with round17 but is not
needed for the contradiction.

It follows that at a joint stationary point satisfying S §2 there
must be a negative symbol direction in (23). Formula (24) gives an
actual material-only negative second variation of the full (19).
Thus using the full Hessian has not been replaced by a scalar
surrogate energy; a necessary restriction of that Hessian is enough
to produce its negative direction.

## 4. The full one-port source construction at the same real root

Here we give the scalar carrying proof, rather than invoking an
unverified source theorem as a premise. It specializes the entire
n29/n27 source argument, including the receiving estimate and the
relative effect of tuning. The exact original source evidence is
also reproduced in sources/N29_COMPLETE_SOURCE_EVIDENCE.md.

### 4.1 Geometry and the whole complementary inverse

Use precisely (8)--(9), with fixed cutoffs as in S.md.
The smoothed minimum is at most the minimum, differs from it by at
most \(h^2/100\), and its partial derivatives are nonnegative and sum
to one. A separated minimum is unchanged. A tube constraint is active
only near the positive \(\xi\) pole: on the cutoff transition its
transverse squared distance is bounded below independently of \(h\).
At either true tube/sphere edge, the sphere normal has a nonzero
axial component and the cylindrical normal is transverse. Their
nonnegative convex combinations do not vanish for sufficiently small
\(h>0\). Thus the rounded complete boundary is smooth and one-sided.

Before rounding the material is a disk times an interval: a sphere
minus one open cap, times the radial shell interval. Its boundary
double is a sphere. In each corner chart the two active constraint
values are coordinates, and the smoothed zero graph is obtained from
the minimum-zero graph by a displacement at most \(h^2/100\) along
the \((1,1)\) direction. This identifies the rounded topology.
The material and its complete boundary are connected. The open
cavity, tube and outer fluid are connected through the positive
passage, including its rounded ends. The ambient map (9) is a
diffeomorphism whenever \(\|DT_s-I\|_\infty<1/2\); it is identity
near \(S_L\). These observations prove every CB condition at positive
\(h\), without declaring the closed \(h=0\) cavity legal.

On a fixed ball \(B_T\), \(T>L\), let \(V_h\) be the \(H^1\) functions
vanishing in the reference material and let
\(\ell(u)=\int_{B_R}\phi u\), with \(\phi\) in S §3. Put
\(W_h=\ker\ell\cap V_h\). The complete pulled-back bilinear form is
\[
 {\cal B}_s(u,v)=
    \int_{B_T}(A_s\nabla u\cdot\nabla v-k^2J_suv)
                   -\langle\Lambda_{S_T}u,v\rangle ,
 \quad A_s=J_s DT_s^{-1}DT_s^{-T}.
                                                               \tag{27}
\]
The full outgoing DtN on \(S_T\) includes every spherical harmonic.
The reference form with the Laplace exterior DtN is coercive on
ambient \(H^1(B_T)\); gradient plus the negative Laplace boundary
form controls constants as well as mean-zero functions. The mass
term and \(\Lambda_{k,S_T}-\Lambda_{0,S_T}\) are compact
perturbations. The latter has multipliers \(O((l+1)^{-1})\).
This gives the complete Fredholm framework, including all low modes.

At \(h=0\), the zero-extension space splits into
\(H_0^1(B_R)\) and the filled-ball exterior space with zero trace
on \(S_L\). The positive \(\phi\) is the simple ground state of
the ball at eigenvalue \(k^2\). For a compactly supported test the
identity
\(\int(|\nabla u|^2-k^2u^2)
 =\int\phi^2|\nabla(u/\phi)|^2\)
shows the ground-state inequality; by density and connectedness its
nullspace is exactly \(\mathbb R\phi\). Compact embedding gives a
strict gap on its entire orthogonal complement. The exterior block
has zero kernel by outgoing uniqueness.

The \(W_h\) inverses are uniformly bounded for small \(h\). Otherwise
take normalized approximate null vectors with residual tending to
zero. Their weak ambient limit vanishes in the whole shell except
possibly the single radial axis, a set of measure zero, and has zero
traces on both limiting spheres by its global \(H^1\) membership.
It lies in \(W_0\). Testing every fixed \(W_0\) vector identifies the
limit as zero by the two preceding inverses. Compact mass and boundary
terms then tend to zero, contradicting the coercive reference energy
of the normalized sequence. A small real or complex \(s\) ball follows
by form-norm perturbation. No channel or cavity mode has been removed
except the one complete ground-state direction.

### 4.2 Exact tuning, physical forcing, load and radiation

Let \(w_s=\phi+z_s\), \(z_s\in W_h\), be the lift satisfying
\({\cal B}_s(w_s,t)=0\) for \(t\in W_h\), and define
\(Z_h(s)={\cal B}_s(w_s,w_s)\).
At \(s=0\), integration by parts in \(B_R\) leaves the aperture
functional \(\int_{\rm cap}q_*t\). The cap has area \(O(h^2)\).
The fixed-sphere trace inequality \(H^1\to H^{1/2}\to L^4\) bounds
this functional by \(Ch^{3/2}\|t\|_{H^1}\).
Thus \(w_0-\phi=O(h^{3/2})\) in the full ambient norm; pairing the
functional a second time gives \(Z_h(0)=O(h^3)\).

Differentiation of the complete form gives
\(Z_h'(s)={\cal B}_s'(w_s,w_s)\), since lift derivatives have zero
moment. At zero, replacing the lifts by \(\phi\) costs \(O(h^{3/2})\).
The boundary divergence formula for a real shape velocity yields
\[
 Z_h'(0)=-R q_*^2|S_R|+O(h^{3/2})
                         =-2k^2+O(h^{3/2}),\qquad
 |Z_h''(s)|\le C .                                            \tag{28}
\]
The derivative and second derivative bounds follow from the same
uniform complete inverse, not a truncated spectral model.
Expanding \(\operatorname{Re}Z_h(s)\) at zero and solving
\[
 s=(\operatorname{Re}Z_h'(0))^{-1}
  [t_h^2A_\varepsilon-\operatorname{Re}Z_h(0)-{\cal R}_h(s)]
 \]
by contraction on \(|s|\le Ch^3\) proves (10).
For each fixed finite \(A_\varepsilon\), its target satisfies
\(|t_h^2A_\varepsilon|\le C_0h^3\) eventually.
There is no second imposed condition on the closed eigenvalue.

Let \(f_h\) be the ordinary far field of the physical lift \(w_s\),
and let \(v_h\in W_h\) solve the full complementary equation for the
original incident plane. Moment decomposition gives EXACTLY
\[
 U_h=w_s^{\rm phys}\alpha_h+v_h^{\rm phys},\quad
 Z_h\alpha_h=b_h,\quad b_h=4\pi f_h(-d),\quad
 Z_h=\operatorname{Re}Z_h-ikG_h,\quad
 G_h=\int_{S^2}|f_h|^2 .                                    \tag{29}
\]
The lift itself is volume forced:
\[
 -(\Delta+k^2)w_s^{\rm phys}
       =Z_h\,(\phi/J_s)\circ T_s^{-1}
 \]
in the deformed cavity, with zero wall trace. Its whole source has
not been replaced by an arbitrary exterior column.
The load identity in (29) is the exterior Wronskian with the original
plane, taken beyond all volume forcing. The imaginary Green identity
gives its full radiation Gram with coefficient \(k\) in ordinary
far-field normalization. The total combination in (29) is the actual
homogeneous physical field. A zero \(Z_h\) would make its lift
homogeneous outgoing with zero boundary, contradicting its unit
moment; hence \(Z_h\ne0\).

The filled-ball background \(V\), extended by zero inside \(B_L\),
belongs to \(W_0\subset W_h\). Its error in the complementary equation
is the outer aperture functional \(\int_{\rm cap}g_0t\).
The same trace estimate gives
\(\|v_h^{\rm phys}-V\|_{H^1(B_T)}\le Ch^{3/2}\).
On \(S_L\) this difference is supported in the entire aperture cap
and has \(L^1\) norm at most \(Ch^3\).

### 4.3 Full receiving estimate and relative aperture mass

These are the steps needed to avoid multiplying an uncontrolled
absolute error by \(\alpha_h\), which is of order \(t_h^{-1}\).
In dimensionless coordinates cut the actual reference tube at
distances \(Mh\) from both poles, with a fixed \(M>4\).
The intermediate tube is an exact cylinder at \(s=0\); the complete
receiving piece contains its terminal stub, rounded outer mouth and
the exterior out to the truncation sphere.

On homogeneous outgoing receiving solutions, its real energy is
bounded below by \(c\|u\|_{H^1}^2\), uniformly for small \(h\).
To prove this, reflect a solution across the cut disk into a strip of
length \(h\) and cut it off in one further strip. Transverse Poincare
pays the \(h^{-2}\) cutoff term, giving a uniform ambient \(H^1\)
extension. If the claimed bound failed, a normalized sequence has a
weak limit solving the complete filled-ball outgoing zero-trace
problem. A cutoff around the limiting mouth point costs \(O(r)\)
in squared gradient, so no test functions or point source survive
there. The limit is zero. Compact mass and outgoing-minus-Laplace
terms vanish, contradicting the positive reference energy.
This is positivity on ACTUAL receiving solutions, not on arbitrary
Helmholtz test functions.

For complex \(|s|\le c_0h^2\) the pulled-back complete lift is a
holomorphic family with
\(\|w_s-\phi\|_{H^1}\le Ch^{3/2}\).
Rescaling an inlet strip by \(h\), and values by \(h^{-1}\), gives
a bounded \(H^1\) norm; elliptic estimates on the fixed smaller strip
give an inlet flux bound \(Ch^3\). In the entire intermediate tube
use the real weight \(e^{b_h t}\), \(b_h=\mu/h-C_*\), and on the
whole receiving piece use its constant terminal value. Internal
conormal terms cancel. Transverse Poincare gives
\[
 (1-O(h^2))\mu^2/h^2
       -(1+O(h^2))(1+b_h^2)\ \ge c/h
 \]
for fixed sufficiently large \(C_*\). The complex pullback loss is
only \(O(1)\). The receiving piece supplies its positive full energy.
It follows that
\[
 \|w_s\|_{H^1(\mathrm{receiver})}\le
            Ch^{3/2}e^{-\mu/h},\qquad
 \|\operatorname{Tr}_{S_L}w_s\|_{L^1}\le Ct_h              \tag{30}
\]
throughout that complex ball. Actual rounded junctions belong to
the receiving piece and have not been discarded.

Here is the coefficient, with the full disk operators. On
\(X=H^{1/2}_{00}(\mathbb D)\), let
\(D_0=\sqrt{-\Delta_{\mathbb D}}\) in the entire Dirichlet eigenbasis
and let \(\Lambda_{\rm half}\) be the positive half-space DtN for
zero-extended disk traces. With \(\psi_1>0\) normalized in \(L^2\),
\[
 f_{\rm in}=(D_0+\Lambda_{\rm half})^{-1}1,\quad
 A_{\rm in}=\langle f_{\rm in},\psi_1\rangle>0,\quad
 f_{\rm out}=(D_0+\Lambda_{\rm half})^{-1}(2\mu\psi_1).
 \]
Both inverses are the coercive full energy forms. Testing the
negative part and the harmonic maximum principle prove
\(A_{\rm in}>0\). Symmetry gives
\(\int_{\mathbb D}f_{\rm out}=2\mu A_{\rm in}\).
These coefficients are determined by the cells, not additional
amplitude controls.

At zero deformation the ambient bound
\(\|w_0-\phi\|_{H^1}=O(h^{3/2})\) gives a bounded
\(D^{1,2}\) correction after entrance blow-up and division by \(h\).
The sphere becomes a plane, the rounding width divided by \(h\)
tends to zero, the mass term is \(O(h^2)\), and the lift volume
forcing tends to zero. The limiting cavity jet is
\((q_*/k)\min(t,0)\). Uniqueness of the finite-energy entrance
correction therefore fixes the first decaying coefficient divided
by \(h\) to \(-(q_*/k)A_{\rm in}\).

On the entire circular cylinder each transverse eigenmode has rate
\(\kappa_j=\sqrt{\lambda_j/h^2-1}\) and the exact two-end block
\[
 \kappa_j
 \begin{pmatrix}\coth(\kappa_j l)&-\operatorname{csch}(\kappa_j l)\\
 -\operatorname{csch}(\kappa_j l)&\coth(\kappa_j l)\end{pmatrix}.
 \]
These blocks act in the full energy trace sequence space.
The receiver bound (30) controls the reflected coefficients.
After first-mode normalization, the complete higher incoming block
is bounded by a polynomial in \(h^{-1}\) times
\(\exp[-(\sqrt{\lambda_2}-\mu)(1-2Mh)/h]\), and tends to zero.
Reflected modes are retained in the exit-cell problem.
Also \(\kappa_1=\mu/h+O(h)\), so its full-length exponential divided
by \(e^{-\mu/h}\) tends to one.

Normalize the exit by \(h e^{-\mu/h}\). Bound (30), after spatial
rescaling, gives finite Dirichlet energy in the receiving half-space
and on fixed tube pieces. The unique exit limit has growing
component \(-(q_*/k)A_{\rm in}e^{-\mu t}\psi_1\).
The difference of two candidate limits would be a zero-wall
finite-energy harmonic function on the connected exit cell; testing
with cutoffs makes it zero. Compact \(L^2\) trace convergence on fixed
disks, together with the uniform \(L^4\) trace bound, handles the
vanishing-area rim and the spherical graph. Restoring physical area
gives
\[
 t_h^{-1}\int_{S_L}\operatorname{Tr}w_0\,dS
       \longrightarrow
      -(q_*/k^3)A_{\rm in}\int_{\mathbb D}f_{\rm out}=m .          \tag{31}
\]

The \(L^1(S_L)\) trace is a Banach-valued holomorphic map on
\(|s|\le c_0h^2\). Cauchy's estimate and (30) give a derivative bound
\(Ct_h/h^2\) on the half-sized ball. The SAME real root \(s_h=O(h^3)\)
from (28) therefore changes its full trace by only \(O(ht_h)\).
Thus (30)--(31) hold at that exact root, including its target
\(t_h^2A_\varepsilon\). This is the relative estimate; an absolute
\(O(h^3)\) estimate would not suffice.

The exact exterior Poisson representation now proves, at this root,
\[
 t_h^{-1}w_h^{\rm phys}\to mP_y,\quad
 t_h^{-1}f_h\to mP_y^\infty,\quad
 t_h^{-2}G_h\to m^2J,\quad t_h^{-1}b_h\to mB .                    \tag{32}
\]
For the far field the convergence is in every fixed \(C^j\) norm,
because its complete kernel is smooth in the boundary point.
The reciprocity \(4\pi P_y^\infty(-d)=g_0(y)\) follows by taking
the far field of the outgoing Dirichlet Green kernel and then its
source normal derivative. Its incident term is precisely
\(e^{ikd\cdot x}/(4\pi)\); this is a mathematical kernel identity,
not another physical illumination.
If \(J=0\), the full outgoing expansion and continuation make \(P_y\)
zero, contradicting its distributional boundary trace \(\delta_y\).
Hence \(J>0\).

Finally, divide the actual scalar equation in (29) by the two powers
of \(t_h\):
\[
 (A_\varepsilon-ik\,t_h^{-2}G_h)(t_h\alpha_h)=t_h^{-1}b_h .
 \]
Its limit is \(c=(A_\varepsilon-ikm^2J)^{-1}mB\).
Thus \(mc=B/(a_\varepsilon-ikJ)=z_\varepsilon\).
This pays passive realizability, the original load, the complete Gram,
and the same-root requirement simultaneously.

## 5. Differentiated near-port kernel and the two actual limiting zeros

Let
\(K_y(x)=\partial_{r_x}P_y(x)|_{x\in S_L,\ x\ne y}\).
All boundary derivatives here are from the exterior fluid.
The exact Laplace exterior Poisson kernel is
\[
 P_y^{(0)}(r\omega)
       =\frac{r^2-L^2}{4\pi L|r\omega-y|^3},
 \qquad \partial_rP_y^{(0)}(L\omega)
                         =\frac1{2\pi|L\omega-y|^3}.            \tag{33}
\]
It follows by summing all multipliers \((L/r)^{l+1}\) using the
Legendre generating function; it is not a finite harmonic formula.

The factorization recursion in §2 has the same order-one and
order-zero symbols for \(k\) and zero on this same sphere. Therefore
\(\Lambda_{k,S_L}-\Lambda_{0,S_L}\) is order minus one.
For completeness, its local kernel and first derivative bounds follow
directly from the symbol estimates: on a frequency shell
\(|\xi|\sim2^j\), a derivative of order \(m\) has kernel bounded by
\(C_N2^{j(1+m)}(1+2^j|x-y|)^{-N}\).
Sum below and above \(2^j|x-y|=1\) to obtain
\(C|x-y|^{-1-m}\) for \(m=0,1\).
Smoothing remainders and other coordinate charts contribute bounded
derivatives. This proves the differentiated asymptotic
\[
 K_y(x)=\frac1{2\pi|x-y|^3}+R_y(x),\qquad
 |R_y(x)|\le C|x-y|^{-1},\quad
 |\nabla_\Gamma R_y(x)|\le C|x-y|^{-2}.                        \tag{34}
\]
It also supplies every fixed higher off-diagonal derivative needed
later. On a sphere one can check the orders independently by the
exact recurrence
\[
 k(h_l^{(1)})'(kL)/h_l^{(1)}(kL)
   =-(l+1)/L+k^2L/(2l-1)+O(l^{-3}).
 \]
We do not infer the differentiated bound merely from the bounded
remainder of that last series; the local symbol estimate proves it.

The imaginary part of \(K_y\) extends smoothly across \(x=y\).
In ordinary far-field normalization its exact kernel is
\[
 \operatorname{Im}K_y(x)
       =k\int_{S^2}P_x^\infty(\omega)
                    \overline{P_y^\infty(\omega)}\,d\omega .    \tag{35}
\]
This follows from the Green flux identity applied to the Dirichlet
Green kernel, then differentiated in both source normals.
The right side is real symmetric and smooth up to the complete wall,
including the diagonal. Only the real part has the singularity in (34).

By accepted **2c98210dc59fde04**, part 1, the actual filled-ball
current \(\operatorname{Im}(\overline{g_0}dg_0)\) cannot vanish
on every open patch. At a point where it is nonzero, \(g_0\ne0\)
and (6) holds. This is the ONLY use of that fact: it supplies a
phase-regular port location, not a source zero.

Use orthonormal geodesic coordinates at \(y\). For \(z\) in compact
annuli in the tangent plane define \(X_\varepsilon(z)=\exp_y(\varepsilon z)\)
and
\[
 F_\varepsilon(z)=
 \left(\operatorname{Re}\frac{\partial_rW_\varepsilon(X_\varepsilon z)}B,\
       \varepsilon^{-1}\operatorname{Im}
                \frac{\partial_rW_\varepsilon(X_\varepsilon z)}B\right).
 \]
Since
\[
 z_\varepsilon/B=-2\pi\varepsilon^3
                     +i4\pi^2kJ\varepsilon^6+O(\varepsilon^9),
 \quad
 g_0(X_\varepsilon z)/B
                =1+\varepsilon(dg_0/B)_y(z)+O_{C^1}(\varepsilon^2),
 \]
(34)--(35) imply
\[
 F_\varepsilon\longrightarrow
        F_0(z)=(1-|z|^{-3},\,a(z))\quad\hbox{in }C^1
                                                               \tag{36}
\]
on every fixed compact annulus. Indeed the real kernel error
multiplied by \(\varepsilon^3\) is \(O_{C^1}(\varepsilon^2)\);
the imaginary smooth kernel contributes \(O_{C^1}(\varepsilon^3)\)
before division by \(\varepsilon\), and the small imaginary
coefficient multiplying the real singular kernel has that same order.
Chord distance and geodesic distance differ relatively by
\(O_{C^1}(\varepsilon^2)\).

In the frame \(e_1=a^\sharp/|a|,e_2\), \(F_0\) has exactly the two
zeros \(z_\pm=\pm e_2\) on its unit circle. Its Jacobian rows there
are \(3z_\pm^T\) and \((|a|,0)\); their determinants are
\(\mp3|a|\ne0\). Choose disjoint closed disks of radius \(r_0<1/8\)
about these points so that, with \(J_\pm=DF_0(z_\pm)\),
\(\|I-J_\pm^{-1}DF_0(z)\|<1/4\) on each disk.
For small enough \(\varepsilon>0\), (36) changes this bound to
\(<1/2\) and gives
\(\|J_\pm^{-1}F_\varepsilon(z_\pm)\|<r_0/2\).
The map \(z\mapsto z-J_\pm^{-1}F_\varepsilon(z)\) is an invariant
contraction on the disk. It has a unique zero there and an invertible
Jacobian. This proves (13).

Multiplication by \(B\) has real determinant \(|B|^2\);
undoing the imaginary-output factor contributes \(\varepsilon\),
and undoing the two scaled input coordinates contributes
\(\varepsilon^{-2}(1+O(\varepsilon^2))\).
This gives (14). The winding indices are opposite, as they must be
for this pair; no global nonzero index on the closed wall is claimed.

## 6. Convergence of the full physical conormal at a fixed wall patch

This step cannot be replaced by convergence in a separated exterior
collar. Fix \(\varepsilon>0\) as in §5 and then take \(h\) small.
The ambient inner tuning is identity near \(S_L\); outside the
mouth cap the actual wall is EXACTLY \(S_L\).
Let \(\mu_h=U_h|_{S_L}\,dS\), with its actual trace on the aperture
and zero trace elsewhere. It is a complex measure, supported in a
cap of radius \(Ch/k\) about \(y\).
Equations (29)--(32) and the complementary background bound give
\[
 \sup_h\|\mu_h\|_{\rm TV}<\infty,\qquad
                         \mu_h(S_L)\longrightarrow z_\varepsilon .
                                                               \tag{37}
\]
These statements retain the total variation bound and mass convergence
separately; no total-variation convergence to a Dirac mass is claimed.
All cavity amplification has already been multiplied by its
relatively normalized trace in obtaining (37).

Outside \(S_L\), the EXACT representation is
\[
                   U_h=V+\int_{S_L}P_\zeta\,d\mu_h(\zeta).       \tag{38}
\]
It follows by outgoing uniqueness and the full Dirichlet trace.
For a compact wall patch \(K\Subset S_L\setminus\{y\}\), the kernel
\(\partial_{n_x}P_\zeta(x)\), with any fixed tangential derivatives
in \(x\) and one derivative in \(\zeta\), is smooth on
\(K\times\{\zeta:\operatorname{dist}(\zeta,y)<\operatorname{dist}(K,y)/2\}\).
Taking its true fluid-side derivative in (38) yields, for every
fixed \(j\),
\[
 \begin{split}
 \|g_h-(g_0+z_\varepsilon K_y)\|_{C^j(K)}
 &\le C_{K,j}|\mu_h(S_L)-z_\varepsilon|\\
 &\quad+C_{K,j}(h/k)\|\mu_h\|_{\rm TV}\longrightarrow0 .
 \end{split}                                                   \tag{39}
\]
This is the required FULL boundary-derivative convergence, including
the first tangential derivative of the conormal. It includes every
mode in the mouth trace and every physical source in (29).

Apply (39) with \(j=1\) on the two fixed disks from §5, after scaling
the fixed \(\varepsilon\) coordinates and outputs. Choose \(h>0\)
so the same contraction bounds are \(<3/4\) and its center error
is \(<r_0/4\). The actual \(g_h\) has a unique transverse zero in
each smaller disk. Its real Jacobian is close to the nonzero one
in (14). Since \(\varepsilon\) is now fixed, this needs no uniform
estimate as \(\varepsilon\to0\).

Decrease \(h\) further so that the entire aperture and rounding cap
has physical radius \(<\varepsilon/8\). Each zero disk is centered
at distance between \(7\varepsilon/8\) and \(9\varepsilon/8\)
from \(y\), up to the already small geodesic error, and has radius
\(<\varepsilon/8\). A smaller open patch \(P\) containing either
actual zero is therefore at distance \(>\varepsilon/4\) from the
complete mouth. Its inward collar can be taken of width
\(\min(\varepsilon/32,1/(8k))\); it is also disjoint from the
support of the inner tuning (9). This gives fixed positive geometric
margins before any descent control is selected.

This is an actual original-plane source zero at a finite positive
channel width. It is not the zero of an independently chosen
combination: (29), (32) and the scalar real root fixed the combination
from that same physical body and that same incident plane.

## 7. Finite legal descent, with costs chosen in the correct order

Fix the constructed \(D\), its scalar inner tuning and its zero patch
\(P\). Fix any \(\Sigma\) satisfying S §2. If
\(F_\Gamma=\operatorname{Re}(gq)\) is not identically zero on \(P\),
choose a nonnegative real bump \(\chi_0\in C_c^\infty(P)\) meeting
its nonzero set and take \(\rho=\chi_0F_\Gamma,\eta=0\).
Then (18) gives \(K'=-\int\chi_0F_\Gamma^2<0\).
If \(F_\Gamma=0\) but \(F_\Sigma=\operatorname{Re}(\overline T r)\)
is not zero, take \(\rho=0,\eta=-F_\Sigma\), yielding
\(K'=-\int_\Sigma F_\Sigma^2<0\).
If both vanish, §§2--3 and (24) give a fixed finite-frequency
\(\rho\) with \(Q(\rho)<0\), and we take \(\eta=0\).
All these directions use actual \(T,q,U\).

Here are the legal costs. A chosen \(\rho\) extends by a fixed
normal cutoff in the collar of §6 to a smooth ambient field
\(V_\rho\). There is a finite geometric constant \(C_P\), depending
on that fixed collar, with
\(\|V_\rho\|_{C^1}\le C_P\|\rho\|_{C^1}\).
The same construction on a tubular collar of the fixed complete
\(\Sigma\) gives \(V_\eta\) and a finite \(C_\Sigma\).
For a parameter \(t\), impose
\[
 |t|(\|DV_\rho\|_\infty+\|DV_\eta\|_\infty)<1/4,\qquad
 |t|(\|\rho\|_\infty+\|\eta\|_\infty)
                   <\tfrac14\operatorname{dist}(\overline D,\Sigma),
                                                               \tag{40}
\]
and make both displacements smaller than half their collar widths.
The ambient maps are global diffeomorphisms, preserve complete
material/fluid topology and positive nesting, and fix the cavity,
channel and inner tuning. Constants are allowed to depend on
the fixed positive \(h\). For the oscillatory direction they also
depend on its now-fixed finite \(N\).

Finally use the actual Taylor expansion from §1. In a first-order
case choose \(t>0\) so its remainder is at most \(-tK'/2\).
In the stationary case choose it so the remainder is at most
\(-t^2Q/4\). Further decrease \(t\) to keep the change in \(K\)
less than \(K(0,0)/2\). Then
\[
                    0<K(t\rho,t\eta)<K(0,0).
 \]
This is a finite legal descent of the whole wall integral.
At no stage is the limiting formula differentiated along the
descent: the full finite-\(h\) physical problem supplies (17)--(20).
The actual changed Schur matrix, plane load and radiation Gram
are allowed to change. Only the inner geometric parameter \(s_h\)
is held fixed.

## 8. An independently paid energy condition on non-spherical walls

For every sphere of radius \(\mathcal R\) its full outgoing DtN
has the real estimate
\[
 \operatorname{Re}\int_{S_{\mathcal R}}\overline f\Lambda f
                         \le-\|f\|_2^2/\mathcal R .              \tag{41}
\]
Here is a direct all-mode verification. In harmonic degree \(l\)
the multiplier is \(k(h_l^{(1)})'(k\mathcal R)/h_l^{(1)}(k\mathcal R)\).
For real \(z>0\), put \(P_l(z)=|z h_l^{(1)}(z)|^2\).
The finite outgoing radial formula and its ODE give
\[
 P_l(z)=\sum_{j=0}^l a_{lj}z^{-2j},\quad a_{l0}=1,\quad
 a_{l,j+1}=
  \frac{(2j+1)(l(l+1)-j(j+1))}{2(j+1)}\,a_{lj}>0 .
 \]
For example the recurrence follows by inserting this polynomial into
\(P'''+4(1-l(l+1)/z^2)P'+4l(l+1)z^{-3}P=0\).
Thus the real multiplier is
\[
 -\frac1{\mathcal R}
 -\frac1{\mathcal R}
       \frac{\sum j a_{lj}(k\mathcal R)^{-2j}}
            {\sum a_{lj}(k\mathcal R)^{-2j}}
                         \le-\frac1{\mathcal R}.
 \]
Summing every degree proves (41), first for finite sums and then
by density on \(H^{1/2}\). The multipliers grow at most linearly,
so the complete quadratic pairing converges in its natural trace
space. Apply (41) to \(f=\overline T\).

For the fixed constructed actual body, its outgoing decay gives
a sufficiently large \(\mathcal R\) with
\(|s_D|\le1/2\) on \(S_{\mathcal R}\). Hence
\(M_0=\int|T_0|^2>0\) and
\({\cal E}_0\le-M_0/\mathcal R\).
Choose the entire non-spherical family (15).
The complete pulled-back exterior Dirichlet maps depend
continuously as operators \(H^{1/2}\to H^{-1/2}\) under this
smooth small graph: the combined-layer construction in §1 gives
operator-norm continuity, invertibility at zero and continuity of
its inverse; the normal trace has the corresponding order-one
continuity. The actual \(U_D\) is smooth in a full fluid neighborhood
of these separated surfaces, so its pulled-back trace is continuous
in every needed norm, as is the surface Jacobian.
Therefore
\[
 |{\cal E}_{\Sigma_\delta}(T_\delta)-{\cal E}_0|
                         <M_0/(2\mathcal R)
 \]
for all sufficiently small \(|\delta|\).
Choose any nonzero such \(\delta\), also small enough to preserve
strict enclosure and smooth embedded radial graph geometry.
This proves the energy condition for an actual non-spherical
complete observation wall. For arbitrary other \(\Sigma\),
\({\cal E}_\Sigma(T)\ne0\) remains a separate required condition.

## 9. Scope stress tests

An isolated zero with nonflat current is insufficient. The smooth
local pair
\(g=(x^2+y^2)e^{ix}\), \(q=i x\overline g\)
has only one zero, exact first stationarity and \(db=d\arg g=dx\);
the symbol product is nonnegative although \(b=x\) is nonconstant.
Its current \((x^2+y^2)^2dx\) has a nonzero finite jet.
It has rank-zero derivative and winding index zero at the origin.
This is a smooth-function diagnostic, not a physical scattering
counterexample. It explains why accepted source nonflatness alone
did not settle the task.

The two zeros in §6 have opposite indices, avoiding any claim that
a global complex scalar on a closed wall must have nonzero total
index. No global phase was chosen, no singular quotient at a zero
was allowed, and no common phase of the physical original solution
was asserted.

The one-port fields belong to the passive rank-one class. The
separate n30 exclusion of complete zero walls in certain thin
shells, if its author proof is accepted, is consistent with this
construction: conormal zeros on the original material do not
provide an enclosing zero wall. This packet does not use that
exclusion as a premise.

The accepted sphere whole-fiber and strong analytic neighborhood
theorems are likewise unaffected. The constructed material has a
real cavity and a positive thin passage; the observation wall
has positive residual. Descent has not made their far fields equal.
No cumulative radius, uniform efficiency, infinite iteration,
complete zero-wall endpoint or original CB counterpair has been
proved.
