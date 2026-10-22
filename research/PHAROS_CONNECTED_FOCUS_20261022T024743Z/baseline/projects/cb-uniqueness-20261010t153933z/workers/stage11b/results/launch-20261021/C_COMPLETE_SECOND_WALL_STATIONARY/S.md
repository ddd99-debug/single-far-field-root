# Complete second-wall variations and a global constant-lock obstruction

Worker stage11b, continuation round17. execution_backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.**

This is a bounded stationary-system probe, not an original counterexample
or a proof that all nonzero stationary residuals are impossible.

## 1. Same physical body, field, and observation wall

Fix the original \(k>0\), \(d\in S^2\), and the coefficient-one plane
\(p(x)=e^{ikd\cdot x}\). Fix ONE legal finite-positive-\(h\) member \(D\)
of the n27 six-channel source family, with its actual real inner matrix
\(\mathsf B_0\) fixed. The following derivation in fact applies to every
legal CB \(D\): nonempty bounded connected material, complete connected
one-sided embedded smooth boundary \(\Gamma\), and connected own exterior
\(G=\mathbb R^3\setminus\overline D\). No asymptotic model of this body
is substituted for its actual solution.

Let \(P\subset\Gamma\) be a nonempty smooth open outer-wall patch, separated
from all six ports. All material controls have compact support in \(P\);
their ambient extensions are supported away from the ports, cavity,
and inner-matrix deformation. They fix \(\mathsf B_0\). The actual
scaled real cavity Schur matrix follows the shape; it is not
constrained or retuned. Its n27 coordinates are recorded in
SOURCE_SCOPE.md but are not inputs to any estimate here.

Let \(\Sigma=\partial E\) be a complete connected smooth embedded closed
surface with legal CB bounded side \(E\), with
\(\overline D\Subset E\) and positive separation. Put
\(\Omega=E\setminus\overline D\). This contains the entire enclosed fluid,
including the cavity and channels, and is connected. The normals \(n\)
on \(\Gamma\) and \(N\) on \(\Sigma\) point out of \(D\) and \(E\),
respectively. Let \(H_\Gamma=\operatorname{div}_\Gamma n\) and
\(H_\Sigma=\operatorname{div}_\Sigma N\).

The sole physical field is
\[
 LU=0\text{ in }G,\quad U|_\Gamma=0,\quad U=p+s_D,\quad
 L=\Delta+k^2,\quad s_D\text{ outgoing}.
\]
Put
\[
 T=U|_\Sigma,\quad r=\partial_NU|_\Sigma,\quad
 g=\partial_nU|_\Gamma,\quad M=\int_\Sigma|T|^2.
\]
Assume \(M>0\). Let \(D_f\) be the material obtained by the complete
graph \(x\mapsto x+f(x)n(x)\), with real \(f\) supported in \(P\).
In the normal-graph chart, with real observation graph \(\sigma\),
the objective is
\[
 K(f,\sigma)=\frac12\int_\Sigma
       |U_{D_f}(x+\sigma(x)N(x))|^2\,dS_x .
\]
The reference area is fixed. \(\Sigma\) is an observation surface and
is never added as a physical scatterer.

The unique mathematical outgoing adjoint \(v\) satisfies
\[
 Lv=-\overline T\,\delta_\Sigma\text{ in }G,\qquad
 v|_\Gamma=0.
\]
It is continuous on \(\Sigma\), and, with the same normal \(N\) on both
sides, \([\partial_Nv]_{\rm out-in}=-\overline T\). Put \(q=\partial_nv\)
on the complete \(\Gamma\).

For any smooth exterior boundary let its outgoing Dirichlet solution
operator and its complete material-outward DtN map be denoted by
\(\mathcal E_\Gamma,\Lambda_\Gamma\), or by
\(\mathcal E_\Sigma,\Lambda_\Sigma\). The latter maps are mathematical
operators on the exterior of \(E\), not a replacement physical problem
for \(U\). No interior Dirichlet inverse is used.

## 2. Exact first and second variations

For real \(\rho\in C_c^\infty(P)\), extended by zero on \(\Gamma\), put
\[
 w_\rho=-\mathcal E_\Gamma(\rho g),\qquad
 W_\rho=w_\rho|_\Sigma.
\]
Along the simultaneous normal graphs
\[
 f(t)=t\rho+\tfrac12t^2\alpha,\qquad
 \sigma(t)=t\eta+\tfrac12t^2\beta,
\]
where all functions are real, \(\alpha\in C_c^\infty(P)\), and
\(\eta,\beta\in C^\infty(\Sigma)\), the Eulerian second physical field
\(a_{\rho,\alpha}\) is outgoing, homogeneous in all of \(G\), and has
complete trace
\[
 a_{\rho,\alpha}|_\Gamma
 =2\rho\Lambda_\Gamma(\rho g)+H_\Gamma\rho^2g-\alpha g. \tag{2.1}
\]
The first and second pulled-back residuals are
\[
 \dot T=W_\rho+\eta r,\qquad
 \ddot T=a_{\rho,\alpha}|_\Sigma+
          2\eta\partial_Nw_\rho+\eta^2\partial_N^2U+\beta r. \tag{2.2}
\]
In particular
\[
 \dot K=-\int_P\rho\operatorname{Re}(gq)
        +\int_\Sigma\eta\operatorname{Re}(\overline T r). \tag{2.3}
\]
Stationarity under all these controls is exactly the two real
stationarity equations in TASK.md.

At such a stationary point set
\[
\begin{split}
 Q_P(\rho)&=\|W_\rho\|_{L^2(\Sigma)}^2
       +2\operatorname{Re}\int_P\rho q\Lambda_\Gamma(\rho g),\\
 B_\rho&=\operatorname{Re}
             (\overline r W_\rho+\overline T\,\partial_Nw_\rho),\\
 c_\Sigma&=|r|^2+\operatorname{Re}(\overline T\,\partial_N^2U).
\end{split}
\]
Then the entire joint Hessian is
\[
 \ddot K=Q_P(\rho)+2\int_\Sigma\eta B_\rho
                         +\int_\Sigma c_\Sigma\eta^2. \tag{2.4}
\]
There are no acceleration or curvature terms missing from (2.4):
their disappearance uses both stationarity equations.
There is no moving-area term because the objective uses reference area.
The wall coefficient also has the exact formula
\[
 c_\Sigma=|r|^2+|\nabla_\Sigma T|^2-k^2|T|^2
                         -\tfrac12\Delta_\Sigma|T|^2. \tag{2.5}
\]
These formulas divide by neither \(g\), \(T\), \(r\), nor \(c_\Sigma\).

For completeness, the Eulerian derivative \(\dot v\) of the corresponding
adjoint family has full boundary data \(-\rho q\) on \(\Gamma\) and source
\[
 L\dot v=-(\overline{W_\rho}+\eta\overline r)\delta_\Sigma
              +\operatorname{div}
                   (\eta\overline T\,N\delta_\Sigma). \tag{2.6}
\]
Its jumps are \([\dot v]=\eta\overline T\) and
\([\partial_N\dot v]=-\overline{W_\rho}-\eta\overline r\).
At a deformed surface the adjoint density is
\(\overline{T_t}/J_t\), where \(J_t\) is the area Jacobian of the
reference parametrization. This is necessary for (2.6).

The old localized symbol remains
\[
 |g|^2|\xi|^{-1}\,db(\tau)d\theta(\tau)
\]
where locally \(g=|g|e^{i\theta}\ne0\),
\(q=i b\overline g\), \(\xi\) is a nonzero surface cotangent vector,
and \(\tau\perp\xi\) is a unit tangent.
It is only a necessary test of a positive-residual local minimum.
The condition \(db=\lambda\,d\theta,\lambda\ge0\) is not sufficient.

If \(c_\Sigma<0\) somewhere, pure observation-wall motion descends.
If \(c_\Sigma\ge0\), define, for each \(\rho\),
\[
 S_\rho=\int_{\{c_\Sigma>0\}}\frac{B_\rho^2}{c_\Sigma},
\]
with the extended-value convention supplied by
\[
 S_\rho=\sup_{\eta\in C^\infty(\Sigma;\mathbb R)}
       \left(2\int_\Sigma\eta B_\rho-\int_\Sigma c_\Sigma\eta^2\right).
 \tag{2.7}
\]
This convention retains all degeneracies, including divergence at
zeros. Nonnegativity of the complete Hessian is equivalent to
\(c_\Sigma\ge0\) and \(Q_P(\rho)\ge S_\rho\) for every real \(\rho\).
**This Schur-complement condition is an equivalent second-order
restatement, not a newly paid sign estimate or a new consumer.**

## 3. The global outgoing energy quantity

Define the real exterior energy of the conjugate residual by
\[
 \mathfrak E_\Sigma(T)=
       \operatorname{Re}\int_\Sigma T\Lambda_\Sigma\overline T\,dS.
 \tag{3.1}
\]
It is a complete outgoing boundary quadratic form and contains all
angular modes and all exterior geometry. It is distinct from the
local order-minus-one symbol and from the imaginary radiation norm.

For any real \(c\), define the actual interior defect
\[
 z_c=v-i c\overline U\quad\text{in }\Omega,\qquad
 Z_c=z_c|_\Sigma,\quad t_c=\partial_Nz_c|_{\Sigma,\rm in},
\]
and the full boundary pairing
\[
 C_c=\int_\Sigma T(\Lambda_\Sigma Z_c-t_c)\,dS .
\]
Under whole-\(\Sigma\) stationarity, one has exactly
\[
 \operatorname{Im}C_c=-c\,\mathfrak E_\Sigma(T),\qquad
 \operatorname{Re}C_c=-M+
       c\,\frac{k}{16\pi^2}
           \|\mathcal F_\Sigma\overline T\|_{L^2(S^2)}^2, \tag{3.2}
\]
where \(\mathcal F_\Sigma\) is the FF4 far-field map of
\(\mathcal E_\Sigma\). The defect is the same residual-generated field,
not freely assigned Cauchy data.

If on ANY nonempty open subpatch of \(P\) the actual fields obey
\[
                 q=i c\overline g \quad(c\in\mathbb R\text{ constant}),
 \tag{3.3}
\]
then \(z_c=0\) on all of \(\Omega\), and
\[
\begin{gathered}
 c>0,\qquad
 \Lambda_\Sigma\overline T-\overline r
                       =\frac{i}{c}\overline T,\\
 \mathfrak E_\Sigma(T)=0,\qquad
 \frac{k}{16\pi^2}\|\mathcal F_\Sigma\overline T\|^2=M/c. \tag{3.4}
\end{gathered}
\]
Continuation stops at \(\Sigma\); (3.4) uses its full jump to pass to the
exterior response. It does not propagate \(v=i c\overline U\) to infinity.

## 4. An independently evaluated sign and the precise advance

For an enclosing sphere \(\Sigma=S_R(x_0)\), with ANY \(R>0\) that
strictly encloses the complete \(D\), the complete outgoing operator
satisfies
\[
 \operatorname{Re}\int_\Sigma\overline f\Lambda_\Sigma f
                         \le-\frac1R\|f\|_{L^2(\Sigma)}^2
       \quad\text{for every }f\in H^{1/2}(\Sigma). \tag{4.1}
\]
The proof includes every spherical harmonic and proves (4.1) directly.
It is also the three-dimensional real-frequency specialization of
Gräßle--Sauter, arXiv:2503.18837v3, equation (4.13) and Theorem 4.1(ii).

Consequently a nonzero joint stationary residual on an enclosing sphere
cannot have a constant multiplier on even one nonempty open material
patch. More generally the same exclusion holds whenever the separately
computed value \(\mathfrak E_\Sigma(T)\ne0\); strict negativity of the
entire real outgoing DtN form is a sufficient geometric certificate.
For a sphere and \(c>0\), (3.2) gives the explicit actual-defect bound
\[
                  \operatorname{Im}C_c\ge cM/R>0. \tag{4.2}
\]
This is an evaluated global requirement that was absent from the old
local tests. At an assumed monotone lock on a sphere, \(\lambda>0\)
must be dense in each phase-regular patch; a constant-lock open interval
is excluded. No global phase is introduced.

**Limits.** Sphere geometry is an explicitly evaluated subcase, not a
new hypothesis silently imposed on the question. No sign of
\(\mathfrak E_\Sigma(T)\) for an arbitrary enclosing \(\Sigma\), and no
upper bound on \(C_c\) from variable monotonicity on \(P\), is proved.
Thus the full variable monotone phase-lock system is neither constructed
nor excluded. No finite-\(h\) nonzero stationary configuration, complete
zero-wall seed, controlled convergence, original pair, or general
CB/SC uniqueness has been obtained.
