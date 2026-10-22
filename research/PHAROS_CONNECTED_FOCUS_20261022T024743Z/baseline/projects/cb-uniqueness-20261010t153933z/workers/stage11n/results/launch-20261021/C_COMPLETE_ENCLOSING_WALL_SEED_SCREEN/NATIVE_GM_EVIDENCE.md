# Complete stage11n round30 author packet

AUTHOR_UNVERIFIED. No verifier gate. No original CB pair. All five complete artifacts follow.

{
  "plan_id": "stage11n-round30-complete-enclosing-wall",
  "attempt_type": "direct",
  "status": "partial",
  "subgoal": "Find a complete original-plane enclosing zero-wall seed, or give a specified-family obstruction.",
  "attempt_summary": "The passive rank-one circle yields a smooth nonzero real quadrature, a whole-shell spectral obstruction and a fixed comparison-barrier residual lower bound. No complete seed is found in the remaining family.",
  "counterexample_search_for_stuck_subgoal": {
    "performed": true,
    "summary": "The rank-two stratum has no smooth quadrature; actual real symmetric passive rank-two choices exist. An auxiliary radial standing wave shows why the nonzero-quadrature step needs the original plane.",
    "result": "inconclusive"
  },
  "key_stuck_points": [
    "No complete original-plane enclosing zero wall for the rank-two family or for rank-one shells outside the proved geometric restriction.",
    "No real functional correction or joint degree for the actual finite-h residual at an existing seed."
  ],
  "is_fragile": false,
  "fragility_reason": "",
  "suggested_followup": "none",
  "scope": "branch",
  "branch_id": "C1-original-physical-construction",
  "source_status": "AUTHOR_UNVERIFIED; no fact_submit"
}

## Complete artifact: S.md

# The passive rank-one family and its complete-shell obstruction

Worker stage11n, continuation round30. Execution backend: PHAROS.
**AUTHOR_UNVERIFIED. No fact_submit is authorized or performed.**
This is one bounded whole-wall consumer investigation. It does not construct
an original equal-FF4 pair and does not exclude the full rank-two family.

## 1. The original field, including every port and the actual background

Fix the original \(k>0\), \(d\in\mathbb S^2\), and
\(p(x)=e^{ikd\cdot x}\), with coefficient exactly one. Let
\[
 K_f=\{r\omega:0\le r<a(\omega)\},\qquad a=L+f>0,
 \qquad \Gamma_f=\partial K_f ,
\]
where \(L>0\) is fixed and \(f\) is a real smooth function. The origin
belongs to the material. The normal \(\nu_f\) points from \(K_f\) into
its connected exterior \(G_f=\mathbb R^3\setminus\overline{K_f}\).
Let \(V_f\) be the actual sound-soft total field for this same \(p\).

Choose \(m\) distinct points \(y_1,\ldots,y_m\) on \(\Gamma_f\) and a
real matrix \(M\in\mathbb R^{m\times n}\) of column rank \(n\).
Let \(P_f(x,y)\) be the full outgoing exterior Dirichlet Poisson kernel,
normalized by physical surface area:
\(\operatorname{Tr}_{\Gamma_f}P_f(\cdot,y)=\delta_y\).
Define all columns, ordinary far fields, Gram entries, and the load by
\[
 H_j(x)=\sum_{p=1}^m M_{pj}P_f(x,y_p),\quad
 F_j=H_j^\infty,\quad
 G=F^*F,\quad b_j=4\pi F_j(-d).                         \tag{1}
\]
Ordinary far field means \(H_j(r\omega)=e^{ikr}F_j(\omega)/r+O(r^{-2})\).
Thus the original FF4 is \(4\pi F_j\). These are the complete kernels,
not a finite angular truncation. The real reciprocity identities make
\(G\) real symmetric and positive definite.

For a real symmetric matrix \(A\), keep the linked coefficient and field
\[
 c=(A-ikG)^{-1}b,\qquad W=V_f+Hc,\qquad
 \operatorname{Tr}_{\Gamma_f}W=\sum_p(Mc)_p\delta_{y_p}. \tag{2}
\]
In particular \(b,G,H,V_f\) all belong to the SAME \(f,M,y_p\) and
original plane. None is an independently prescribed complex trace.

This formulation includes the round28 six-port limit, with its real
signed \(6\times3\) matrix and real exposed function \(f\). It also includes
every fixed round29 multiplet at \(f=0\), where \(m=n=2l+1\) and
\(M=\gamma_l\operatorname{diag}(e^{\mu\beta_p})E\) is invertible.
The statement about general \(f\) and square \(M\) is a kernel theorem;
it does not assert an unproved simultaneous finite-h realization of those
two author constructions.

## 2. Exact passive rank-one selection

Call \(c\ne0\) rank one when
\(\operatorname{rank}_{\mathbb R}[\operatorname{Re}c,\operatorname{Im}c]=1\).
Write \(c=e^{i\theta}z\), \(z\in\mathbb R^n\setminus\{0\}\).
Then the full passive condition is exactly
\[
 z=z_\theta=-k^{-1}G^{-1}\operatorname{Im}(e^{-i\theta}b),
 \qquad A z_\theta=\operatorname{Re}(e^{-i\theta}b).     \tag{3}
\]
For every \(\theta\) with \(z_\theta\ne0\), a real symmetric \(A\) exists.
One has a choice with
\[
 \|A\|\le 3\,|\operatorname{Re}(e^{-i\theta}b)|/|z_\theta|. \tag{4}
\]
This is a finite, geometry-dependent cost; no uniform bound at
\(z_\theta=0\) is asserted. If the physical construction restricts \(A\)
to a fixed compact set, only the corresponding angles are allowed.
When \(z_\theta=0\), the formula \(c=0\) is passive only if \(b=0\).

For fixed geometry the nonzero rank-one fields are therefore precisely
\[
 c_\theta={i\over2k}G^{-1}(b-e^{2i\theta}\overline b),\qquad
 W_\theta=B_0+e^{2i\theta}B_1,                          \tag{5}
\]
where
\[
 B_0=V_f+{i\over2k}HG^{-1}b,\qquad
 B_1=-{i\over2k}HG^{-1}\overline b .
\]
Changing a symmetric \(A\) while keeping its action on \(z_\theta\)
does not change this field. On a putative wall where \(B_1\ne0\),
the complete zero condition is
\[
 -B_0/B_1=e^{2i\theta}.                                \tag{6}
\]
Both its modulus and its phase must hold with ONE constant \(\theta\).
At a point where \(B_1=0\), one must also have \(B_0=0\).
The single real level \(|B_0|=|B_1|\) is not a completed zero wall.

## 3. Complete enclosing walls force a real shell eigenfunction

Let \(\Sigma\) be a compact connected smooth embedded closed one-sided
surface. Let \(D_\Sigma\) be its bounded interior and assume
\(\overline{K_f}\Subset D_\Sigma\). Require the original legal CB
properties: connected material \(D_\Sigma\), connected whole boundary
\(\Sigma\), and connected complete exterior. No genus, convexity,
analyticity, or graph condition is imposed on \(\Sigma\).
The open shell
\[
 \Omega=D_\Sigma\setminus\overline{K_f}                 \tag{7}
\]
is connected. For a bounded smooth connected domain, \(\lambda_j(\Omega)\)
denotes its real Dirichlet eigenvalues, counted with multiplicity.

Suppose \(c=e^{i\theta}z\) is a nonzero passive rank-one coefficient and
\(\operatorname{Tr}_{\Sigma}W=0\) as a COMPLETE complex function.
Then
\[
 v_\theta=\operatorname{Im}(e^{-i\theta}W)
 \in C^\infty(\overline\Omega)\cap H^1_0(\Omega;\mathbb R)
 \setminus\{0\},\qquad -\Delta v_\theta=k^2v_\theta .    \tag{8}
\]
The imaginary quadrature is smooth even at every inner port: the
singular part of a real-frequency Poisson kernel is real. Its finite,
ordinary inner conormals obey the stronger physical identity
\[
 M^T\big(\partial_{\nu_f}v_\theta(y_p)\big)_{p=1}^m=0. \tag{9}
\]
Consequently every such wall has \(k^2\) in its Dirichlet spectrum.

If \(M\) is square and invertible, every conormal in (9) is zero.
Thus every inner port is a critical boundary zero of the smooth real
quadrature \(v_\theta\). It follows that \(v_\theta\) changes sign in
\(\Omega\), and
\[
                 \lambda_2(\Omega)\le k^2.             \tag{10}
\]
The same sign-change conclusion holds when \(\operatorname{range}M\)
contains a nonzero vector with all entries nonnegative.
It does not follow merely from column rank for a rectangular signed
matrix. In particular (9) for the round28 antipodal matrix is only
three weighted relations, not six pointwise zero conormals.

The source-zero case \(c=0,b=0\) also cannot have an enclosing zero wall
with \(k^2<\lambda_1(\Omega)\). Its two real quadratures are smooth;
the nonzero-quadrature argument in the proof still applies.

## 4. A specified whole geometric family has no seed

For \(\delta>0\) define the radial outer container
\[
 K_{f,\delta}=\{r\omega:0\le r<a(\omega)+\delta\}.
\]
For every complete legal \(\Sigma\) satisfying
\[
 \overline{K_f}\Subset D_\Sigma\subset K_{f,\delta},
 \qquad 0<\delta<\pi/k,                                \tag{11}
\]
and every passive rank-one or passive source-zero coefficient in (2),
\[
                     \operatorname{Tr}_\Sigma W\ne0.  \tag{12}
\]
This excludes ALL walls in (11), including nongraph walls with handles,
not only concentric spheres or small deformations of one sphere.
It allows every real exposed \(f\) for which the stated kernels exist.
For square invertible \(M\), or the nonnegative-range condition above,
the endpoint \(\delta=\pi/k\) is also excluded.

For the round29 one-port endpoint \(l=0\), every nonzero scalar
coefficient has rank one. Thus this is an exclusion of the ENTIRE
passive coefficient family of that fixed-degree source in the stated
collar, not merely of a stratum there.

This follows from the complete radial inequality
\(\lambda_1(\Omega)\ge\pi^2/\delta^2\), proved in P.md with no deleted
angular modes. The actual requirement outside this class is stronger
than a large diameter: the same prescribed \(v_\theta\) must be a shell
eigenfunction, and the independent real quadrature must vanish on the
entire wall as well. Neither condition is supplied by choosing an
arbitrary shell with an eigenvalue \(k^2\).

## 5. A positive residual margin for all walls in a fixed collar

Fix \(f,M,y_p\) and
\(0<\delta_0<\delta_1<\delta_2<\pi/k\).
Set \(Q_{\delta_2}=K_{f,\delta_2}\setminus\overline{K_f}\).
There is a unique real smooth comparison solution
\[
 (\Delta+k^2)\psi=0\text{ in }Q_{\delta_2},\qquad
 \psi|_{\Gamma_f}=0,\quad
 \psi|_{\partial K_{f,\delta_2}}=1.
\]
It is positive in the open band and has positive inner inward
conormal. Define, using only this fixed geometry,
\[
 m_\psi=\min_{\delta_0\le r-a(\omega)\le\delta_1}\psi(r\omega)>0,
 \qquad C_\psi=\|\partial_{\nu_f}\psi|_{\Gamma_f}\|_\infty>0.
\]
Put \(\Psi=V_f-k^{-1}\operatorname{Im}H\,G^{-1}b\), let
\(q_R=\operatorname{Re}\partial_{\nu_f}\Psi\) and
\(q_I=\operatorname{Im}\partial_{\nu_f}\Psi\), and let
\[
 \mathcal C_\Psi=
 \begin{pmatrix}\int_{\Gamma_f}q_R^2&\int_{\Gamma_f}q_Rq_I\\
                 \int_{\Gamma_f}q_Rq_I&\int_{\Gamma_f}q_I^2
 \end{pmatrix},\qquad
 \kappa_\Psi=\sqrt{\lambda_{\min}(\mathcal C_\Psi)/|\Gamma_f|}.
\]
The matrix \(\mathcal C_\Psi\) is positive definite, so
\[
 \eta_*={m_\psi\kappa_\Psi\over C_\psi}>0,\qquad
 \|W|_\Sigma\|_{C^0(\Sigma)}\ge\eta_*                  \tag{13}
\]
for EVERY passive rank-one field and every complete legal wall with
\[
 \overline{K_{f,\delta_0}}\Subset D_\Sigma
                         \subset K_{f,\delta_1}.
\]
The passive source-zero case is included. There is no compactness,
curvature, genus, or parametrization bound on this wall family.
The comparison field \(\psi\) is a mathematical barrier, not a physical
illumination or an additional complex shape control.

If an actual exactly retuned positive-h field satisfies, at the SAME
parameters and on the complete closed observation band,
\[
 \|U_h-W\|_{C^0}\le\epsilon_h\longrightarrow0,           \tag{14}
\]
then \(\|U_h|_\Sigma\|_{C^0}\ge\eta_*-\epsilon_h\) for all those walls.
The bound is uniform in any compact source family on which the fixed
comparison constructions and complete fields depend continuously and
the stated geometric margins persist; take the positive minimum of
\(\eta_*\) on that source family. No surface compactness is needed.
It also persists for field perturbations within \(\eta_*/4\), provided
their own complete source-comparison error is less than \(\eta_*/4\).

In particular, the complete original round27 candidate
\[
 \Sigma_\zeta=\{r=L+\pi/(2k)+\zeta Q(\omega)\},\quad
 Q(\omega)={5\over2}\sum_{j=1}^3\omega_j^4-{3\over2},
 \qquad |\zeta|<\pi/(16k)
\]
lies in the excluded family. This remains so for the round28 filled
graphs with \(\|f\|_\infty<\pi/(32k)\), using
\(\delta_0=3\pi/(8k)\), \(\delta_1=5\pi/(8k)\),
and \(\delta_2=3\pi/(4k)\). The field must have passive rank one
(or be passive source zero); the rank-two family is not excluded.

(14) is an explicit source-interface premise, not a newly verified
source theorem. Rounds27–29 supply AUTHOR_UNVERIFIED versions at their
separate fixed-degree/lower-width scopes. In their permitted compact
subfamilies this is a conditional finite-h exclusion, not a claim about
every positive h, arbitrary moving mouths, shrinking gaps, unbounded
degree, or a joint degree/aperture limit.

The complementary rank-two passive family remains open. No complete
enclosing zero-wall seed was found, either there or beyond the shell
restriction for rank one. No real functional correction or nonlinear
degree has consequently been attached to a genuine seed. The exact
first gap and all retained physical derivative obligations are in
P.md section 8 and RESULT.md. None of the new assertions in this packet
is a fact-graph result.

## Complete artifact: P.md

# Whole-field proof, physical scope, and the unresolved seed

**AUTHOR_UNVERIFIED.** This is the proof of the single integrated
statement S.md, not a chain of accepted intermediate facts.
All formulas below retain the full exterior fields and their angular
tails. There is no mathematical computation, collocation, verifier
submission, new source module, or claimed CB counterexample.

## 1. Smooth imaginary kernels and the precise load/Gram identities

We first justify the facts about point ports used by the shell argument.
In this section \(f\) is fixed and subscripts \(f\) are suppressed.
Let \(\mathcal G^+(x,y)\) be the outgoing Dirichlet Green kernel of
\(\Delta+k^2\) in \(G=\mathbb R^3\setminus\overline K\), with
\[
 (\Delta_x+k^2)\mathcal G^+(x,y)=-\delta_y(x).
\]
It is symmetric in \(x,y\). Green's formula, with the normal from
material into exterior, gives
\[
 P(x,y)=\partial_{\nu_y}\mathcal G^+(x,y),\quad y\in\Gamma. \tag{1.1}
\]
The sign is important: the outward normal of the exterior domain at its
inner boundary is \(-\nu\). With physical surface measure, (1.1) has
boundary trace \(+\delta_y\).

The full real-frequency flux identity is
\[
 \operatorname{Im}\mathcal G^+(x,y)
 =k\int_{\mathbb S^2}
       \mathcal G^\infty(\omega,x)
       \overline{\mathcal G^\infty(\omega,y)}\,d\omega .
                                                               \tag{1.2}
\]
For completeness, apply the second Green identity to
\(\mathcal G^+(x,z)\) and \(\overline{\mathcal G^+(y,z)}\)
on the exterior truncated by a large sphere, removing small balls about
\(x\) and \(y\). Their point-source terms give
\(-2i\operatorname{Im}\mathcal G^+(x,y)\); their outgoing/incoming
radial terms give \(-2ik\int\mathcal G^\infty(\omega,x)
\overline{\mathcal G^\infty(\omega,y)}\,d\omega\).
The Dirichlet inner-boundary terms vanish. The remaining far terms
tend to zero by the full outgoing expansions. Dividing by \(-2i\)
gives (1.2). Symmetry also identifies the right-hand side as real.

The same Green representation, first taking a far field in the source
variable, yields the mixed reciprocity identity
\[
 4\pi\mathcal G^\infty(\omega,x)=V_{-\omega}(x),\qquad
 4\pi P^\infty(\omega,y)=\partial_\nu V_{-\omega}(y).     \tag{1.3}
\]
Here \(V_{-\omega}\) is a mathematical plane-wave solution used to
write the complete kernel; it is not an additional adjustable or
measured illumination. One may verify the first identity directly:
the free-space term has far coefficient \(e^{-ik\omega\cdot x}/(4\pi)\);
the boundary correction is the outgoing solution cancelling that
plane's Dirichlet trace, divided by \(4\pi\), by reciprocity. Taking
its boundary normal derivative gives the second identity.
In particular, at the single original direction,
\[
                 b=M^T q_V,\qquad
 q_V=(\partial_\nu V(y_p))_{p=1}^m.                     \tag{1.4}
\]

Every \(V_{-\omega}\) is smooth up to the fixed smooth boundary, with
all finite derivatives continuous in \(\omega\). Formula (1.2) is
therefore smooth jointly up to that boundary even when \(x=y\):
the real fundamental singularity has disappeared. Differentiating it
in the source normal and then in the receiving normal proves that
\(\operatorname{Im}P(\cdot,y)\) is smooth up to every port, vanishes
on all \(\Gamma\), and satisfies
\[
 \partial_{\nu_x}\operatorname{Im}P(x,y)\big|_{x\in\Gamma}
   =k\,\mathcal K(x,y),\qquad
 \mathcal K(x,y)=
   \int_{\mathbb S^2}P^\infty(\omega,x)
                  \overline{P^\infty(\omega,y)}\,d\omega .       \tag{1.5}
\]
The kernel \(\mathcal K\) is real symmetric: it is the two normal
derivatives of the real symmetric kernel in (1.2).
There is no evaluation here of the divergent REAL part of
\(\partial_\nu P\) on its diagonal.

Let \(\mathcal K_P=(\mathcal K(y_p,y_q))_{p,q}\).
Since \(M\) is real, (1.5) gives
\[
 G=M^T\mathcal K_P M,\qquad
 M^T\big(\partial_\nu\operatorname{Im}H_j(y_p)\big)_{p,j}
                      =kG.                            \tag{1.6}
\]
These formulas contain every cross term. Positivity of \(G\) follows
without a diagonal approximation. If \(Fz=0\), the outgoing field
\(Hz\) vanishes outside a large sphere by its complete spherical
expansion and vanishing far field. Analytic unique continuation makes
it zero on \(G\), so its distributional boundary trace is
\(\sum_p(Mz)_p\delta_{y_p}=0\). Distinct point masses are independent,
and the column rank of \(M\) then gives \(z=0\).

This argument proves the used smoothness and normalizations internally.
No literature theorem about outgoing Runge approximation or nodal
prescription is being invoked.

## 2. The physical rank-one family is one circle of fields

Positive definiteness of \(G\) makes \(A-ikG\) invertible: a null vector
\(x\) would give \(0=\operatorname{Im}(x^*(A-ikG)x)=-kx^*Gx\).
For \(c=e^{i\theta}z\) with \(z\) real and nonzero, the equation
\((A-ikG)c=b\) has real and imaginary parts
\[
 Az=\operatorname{Re}(e^{-i\theta}b),\qquad
 -kGz=\operatorname{Im}(e^{-i\theta}b).                  \tag{2.1}
\]
Thus (3) is necessary. Conversely, put
\(a_\theta=\operatorname{Re}(e^{-i\theta}b)\).
For \(z=z_\theta\ne0\) the real symmetric matrix
\[
 A_\theta={a_\theta z^T+z a_\theta^T\over |z|^2}
          -{(a_\theta\cdot z)zz^T\over |z|^4}           \tag{2.2}
\]
sends \(z\) to \(a_\theta\) and has norm at most \(3|a_\theta|/|z|\).
One may add any real symmetric matrix annihilating \(z\). This addition
does not change \(c\) or \(W\), so it supplies no additional wall control.

The complex identity
\[
 e^{i\theta}z_\theta
 =-{e^{i\theta}\over k}G^{-1}
                   {e^{-i\theta}b-e^{i\theta}\overline b\over2i}
 ={i\over2k}G^{-1}(b-e^{2i\theta}\overline b)            \tag{2.3}
\]
gives the circle (5). Its zero at an angle with \(z_\theta=0\) is
inadmissible when \(b\ne0\); that exception is not hidden in the
parameterization. The cost (2.2) also records exactly why approaching
such an angle cannot silently stay inside a bounded physical \(A\) box.
If \(b=0\), invertibility instead gives only \(c=0\).

A useful complete, smooth field for analyzing this family is
\[
 \Psi=V-{1\over k}\operatorname{Im}H\,G^{-1}b.           \tag{2.4}
\]
It obeys Helmholtz, is smooth up to every inner port, and vanishes on
\(\Gamma\). Formula (1.6) gives
\[
 M^T\big(\partial_\nu\Psi(y_p)\big)_p=0.                \tag{2.5}
\]
The imaginary quadrature of the actual rank-one field is exactly
\[
 \begin{split}
 v_\theta
 &=\operatorname{Im}(e^{-i\theta}V)
                         +\operatorname{Im}H\,z_\theta\\
 &=\operatorname{Im}(e^{-i\theta}\Psi).                 \tag{2.6}
 \end{split}
\]
Neither \(\Psi\) nor its quadrature is asserted to have an outgoing
scattered part: taking an imaginary part introduces the conjugate
incoming part. They are used as real local Helmholtz fields.
The actual \(W\) in (2), of course, still is the original plane plus
an outgoing field.

## 3. The bounded shell and the forced critical port zeros

All topology in this argument concerns complete sets. The radial body
\(K\) is a smooth ball topologically. For a legal connected enclosing
\(D_\Sigma\), removing \(\overline K\) leaves a connected shell:
connect two points by a path in \(D_\Sigma\), and replace each portion
passing through \(K\) by a path in a small exterior collar of its
connected boundary. Compact containment supplies a collar inside
\(D_\Sigma\). A small path perturbation makes only finitely many such
replacements necessary. Thus \(\Omega\) in (7) is a bounded connected
smooth domain with COMPLETE boundary \(\Gamma\cup\Sigma\).

If \(W|_\Sigma=0\), equations (1.5) and (2.6) show that \(v_\theta\)
is smooth up to both boundary components and zero on them. It has no
hidden boundary point masses or missing disks, and hence belongs to
\(H^1_0(\Omega)\). Its homogeneous equation gives (8) weakly and
classically.

It cannot be zero. If it were zero throughout \(\Omega\), real-analytic
unique continuation for the constant-coefficient Helmholtz equation
would make it zero on all the connected exterior of \(K\). But
\[
 v_\theta(x)=\sin(kd\cdot x-\theta)+O(|x|^{-1})
                 \quad (|x|\longrightarrow\infty).     \tag{3.1}
\]
Take points \(x_j=t_jd\), where \(t_j\to+\infty\) and
\(kt_j-\theta=\pi/2+2\pi j\). The right side tends to one, a contradiction.
This is exactly where the coefficient-one original plane is essential.

Taking normal derivatives of (2.6), using (1.4) and (1.6), yields
\[
 M^T q_{v_\theta}
 =\operatorname{Im}(e^{-i\theta}b)+kGz_\theta=0.         \tag{3.2}
\]
Every entry of \(q_{v_\theta}\) is an ordinary finite derivative.
For square invertible \(M\), (3.2) gives \(q_{v_\theta}(y_p)=0\)
for each port separately. Tangential derivatives also vanish since
\(v_\theta|_\Gamma=0\). Thus \(\nabla v_\theta(y_p)=0\).
These are critical zeros of the SMOOTH QUADRATURE on the inner wall,
not smooth zeros of the singular complex field \(W\) there.

The first Dirichlet eigenfunction of a connected smooth bounded domain
has one strict sign inside and a strictly nonzero inward normal
derivative at each boundary point. The needed form follows directly
from the variational minimum of \(\int|\nabla v|^2/\int v^2\):
replacing a minimizer by its absolute value preserves the quotient,
elliptic regularity and the strong maximum principle make it positive,
and the local Hopf boundary lemma applied to
\(\Delta v=-\lambda_1v<0\) gives the strict normal derivative.
A sign-changing eigenfunction at \(\lambda_1\) would have an absolute
value that is such a strictly positive minimizer while still vanishing
at an interior sign-change point, which is impossible.

It follows that (3.2) with invertible \(M\) excludes \(k^2=\lambda_1\).
More generally, if \(Mz_0\ge0\) entrywise and is not zero, a first
eigenfunction has all inner normal derivatives of one strict sign, so
\[
 0=z_0^T M^T q_{v_\theta}=(Mz_0)\cdot q_{v_\theta}
\]
is impossible. An eigenfunction above the first eigenvalue is
orthogonal to the positive first eigenfunction, so it changes sign.
This proves (10). The Dirichlet spectrum is discrete by the
compact embedding of \(H^1_0(\Omega)\) into \(L^2(\Omega)\).

For the rectangular round28 matrix the three columns have opposite
signed entries at their paired ports. Its column range need not contain
a nonzero nonnegative vector. No first-eigenvalue exclusion is inferred
from that matrix without the stated additional condition.

## 4. A full radial inequality, with arbitrary enclosing-wall topology

Suppose \(D_\Sigma\subset K_{f,\delta}\). Extend any
\(u\in H^1_0(\Omega)\) by zero to the larger radial band
\[
 Q_\delta=\{r\omega:a(\omega)<r<a(\omega)+\delta\}.
\]
The extension lies in \(H^1_0(Q_\delta)\). First take a smooth compactly
supported approximation there and put \(w(r,\omega)=r u(r,\omega)\).
For each fixed \(\omega\), integration by parts, with zero endpoint
values, gives the EXACT identity
\[
 \int_{a(\omega)}^{a(\omega)+\delta}r^2|\partial_ru|^2\,dr
 =\int_{a(\omega)}^{a(\omega)+\delta}|\partial_rw|^2\,dr. \tag{4.1}
\]
The two terms involving \(|w|^2/r^2\) cancel; no assumption that
\(a(\omega)\) is constant was used.
The one-dimensional Dirichlet inequality on an interval of length
\(\delta\) gives
\[
 \int|\partial_rw|^2\,dr
       \ge{\pi^2\over\delta^2}\int|w|^2\,dr.
                                                               \tag{4.2}
\]
It follows, after integration in \(\omega\), retaining the nonnegative
full angular energy and passing by density, that
\[
 \int_\Omega|\nabla u|^2
 \ge{\pi^2\over\delta^2}\int_\Omega|u|^2,\qquad
 \lambda_1(\Omega)\ge{\pi^2\over\delta^2}.               \tag{4.3}
\]
Holes, nonradial portions, and handles in \(D_\Sigma\) do not change
this proof, since it was applied to the zero extension.

If \(\delta<\pi/k\), (4.3) contradicts the nonzero eigenfunction (8).
If \(\delta=\pi/k\), the existence of (8) would force
\(k^2=\lambda_1(\Omega)\); section 3 excludes this when \(M\) is
invertible or satisfies the nonnegative-range condition.
The strict case also works for \(c=0\), taking any nonzero quadrature
of \(V\). If \(b=0\), (1.4) gives the same relation (3.2) for this
quadrature, so the stated square-matrix endpoint also holds in the
passive source-zero case. This proves the complete exclusion (12).

For scale, the undeformed fixed-degree shell source has filled radius
\(L_l=(z_l+1)/k\). The excluded outer collar has physical thickness
\(\pi/k\), independently of the cavity multiplicity; this is not a
degree-uniform aperture estimate. For the round28 six-port function
family the strict thickness exclusion holds for the actual real
filled graph \(L+f\), not for an independently frozen reference ball.

## 5. A comparison barrier pays a whole-wall residual lower bound

The nonzero trace assertion can be strengthened without compactifying
the possible walls. Fix the source geometry and
\(0<\delta_0<\delta_1<\delta_2<\pi/k\).
The radial inequality gives
\(\lambda_1(Q_{\delta_2})>k^2\). Consequently the real form
\(\int|\nabla u|^2-k^2u^2\) is coercive on
\(H^1_0(Q_{\delta_2})\). Lift the smooth boundary values zero on the
inner wall and one on the outer wall and solve with this coercive
form. This constructs the unique real \(\psi\) in S.md.
Elliptic regularity makes it smooth up to both smooth walls.

The same inequality proves its positivity. Testing its negative part
in the homogeneous equation would give zero coercive energy, so it
has no negative part. It is nonzero because of its outer boundary
value. Now \(\Delta\psi=-k^2\psi\le0\); the strong minimum principle
makes it strictly positive in the connected band. The Hopf lemma
gives \(\partial_{\nu_f}\psi>0\) on the inner boundary.
It follows that \(m_\psi,C_\psi\) in S.md are finite and strictly
positive. These are constants of the fixed comparison band, not of
an unknown candidate surface.

The two real inner conormal functions \(q_R,q_I\) of \(\Psi\) are
linearly independent. Otherwise some nonzero real \((\alpha,\beta)\)
would make \(\alpha\operatorname{Re}\Psi+
\beta\operatorname{Im}\Psi\) have both zero trace and zero conormal
on \(\Gamma_f\). Extension by zero through a local inner-wall patch
solves Helmholtz distributionally, because both jumps are zero;
analytic unique continuation then makes the field zero on all \(G_f\).
But \(\Psi=p+O(|x|^{-1})\), by (2.4), and
\(\alpha\cos(kd\cdot x)+\beta\sin(kd\cdot x)\) does not tend to zero
along all sequences on the incident axis. This is a contradiction.
Therefore \(\mathcal C_\Psi>0\). Since
\[
 \partial_\nu v_\theta=-\sin\theta\,q_R+\cos\theta\,q_I,
\]
its full boundary norms satisfy
\[
 \|\partial_\nu v_\theta\|_\infty
 \ge { \|\partial_\nu v_\theta\|_2\over\sqrt{|\Gamma_f|}}
 \ge\kappa_\Psi>0                                      \tag{5.1}
\]
for EVERY angle, including any angle whose algebraic \(c_\theta=0\)
is not in the physical class. Enlarging to those angles does not
weaken the lower bound for the physical subset.

Let \(\Sigma\) now be ANY complete legal wall with
\(\overline{K_{f,\delta_0}}\Subset D_\Sigma\subset K_{f,\delta_1}\),
and set \(\epsilon=\|W_\theta|_\Sigma\|_\infty\).
On \(\Sigma\), \(|v_\theta|\le\epsilon\) and \(\psi\ge m_\psi\);
on \(\Gamma_f\), both fields vanish. Thus
\[
 t_\pm={\epsilon\over m_\psi}\psi\pm v_\theta
\]
are nonnegative on the entire boundary of \(\Omega\) and solve
Helmholtz in it. The domain satisfies \(\lambda_1(\Omega)>k^2\).
Testing the negative part of \(t_\pm\) proves \(t_\pm\ge0\)
throughout \(\Omega\), by the same coercivity argument.
Taking one-sided difference quotients from the inner wall gives
\[
 |\partial_{\nu_f}v_\theta|
 \le {\epsilon\over m_\psi}\partial_{\nu_f}\psi
 \le {\epsilon C_\psi\over m_\psi}
                    \quad\hbox{on }\Gamma_f.           \tag{5.2}
\]
Combining (5.1) and (5.2) proves
\(\epsilon\ge m_\psi\kappa_\Psi/C_\psi=\eta_*>0\).
This covers the whole trace; no angular degree, patch, source atom,
or surface component has been removed. In particular the proof
uses no curvature or compactness assumption on \(\Sigma\).

For \(f=0\), one may instead use the explicit positive comparison
field \(\psi_0(r)=\sin(k(r-L))/r\) on \(L<r<L+\delta_2\);
its boundary value at the outer container need not be one for the
comparison. Then \(C_{\psi_0}=k/L\) and
\[
 \eta_*={L\over k}
 \left[\min_{\delta_0\le t\le\delta_1}
                 {\sin(kt)\over L+t}\right]\kappa_\Psi>0. \tag{5.3}
\]
This is an explicit fixed-radius full-kernel constant, not a
computed numerical value and not a bound uniform in multiplet degree.
The nonradial comparison construction above is what retains the
actual exposed function \(f\).

Here is a complete object already present in the source construction,
rather than a new collocation surface. For
\[
 Q(\omega)={5\over2}\sum_j\omega_j^4-{3\over2},
 \qquad
 \Sigma_\zeta=\{r=L+\pi/(2k)+\zeta Q(\omega)\},
 \quad |\zeta|<\pi/(16k),
\]
one has \(-2/3\le Q\le1\), and in particular \(|Q|\le1\).
The gap from the original filled sphere is between
\(7\pi/(16k)\) and \(9\pi/(16k)\).
For the actual deformed filled graph \(L+f\), with
\(\|f\|_\infty<\pi/(32k)\), its full pointwise radial gap is between
\(13\pi/(32k)\) and \(19\pi/(32k)\).
Hence its entire bounded interior satisfies
\[
 \overline{K_{f,3\pi/(8k)}}\Subset D_{\Sigma_\zeta}
                                      \subset K_{f,5\pi/(8k)} .
\]
Choose the comparison band thickness \(3\pi/(4k)\).
The complete trace lower bound just proved excludes every one of these
actual whole candidates for every passive rank-one coefficient in the
six-port function family. This use of the old geometric object does
not infer any failure for its passive rank-two fields.

For the square one-port endpoint \(l=0\), the same theorem excludes
ALL passive coefficients on ALL walls in the stated thin collar:
there is no nonzero rank-two vector in \(\mathbb C^1\).
Its filled radius is \(L_0=(\pi+1)/k\). This is a corollary of the
whole finite-port theorem, not a fresh small-degree source construction.

At the SAME source parameters the complete comparison (14) now gives,
uniformly for every wall in this entire collar class,
\[
       \|U_h|_\Sigma\|_\infty\ge\eta_*-\epsilon_h.       \tag{5.4}
\]
The assertion concerns the actual exactly retuned source body.
Its positive passages and material are retained. It does not replace
that body by the filled comparison body or tune its coefficients with
frozen load and Gram. In the fixed-degree round29 interface, source
uniformity is only on its fixed compact \(A,\beta\) sets and complete
collars. In round28 it uses the stated complex-function-ball comparison
and a smaller positive output width. The full observation band in
(5.4) must lie inside that controlled exterior region. In particular,
for the round28 spherical observation interface its inner radius must
be beyond the common sphere used there.

For a compact family of source geometries with continuous full fields,
smooth domain identifications for the comparison bands, and uniform
positive radial and spectral margins, the Dirichlet comparison
solutions and their conormals vary continuously. So do the finite
matrices \(\mathcal C_\Psi\), the positive \(m_\psi\), and \(C_\psi\).
Taking the positive minimum of \(\eta_*\) gives a uniform source-family
version of (5.4). This does not supply uniformity as \(\delta_0\to0\),
\(\delta_2\to\pi/k\), or the degree tends to infinity.

Finally, a field perturbation within \(\eta_*/4\) in the full
observation-band norm has residual at least \(3\eta_*/4\) on each of
these walls. If its own actual-source error is below \(\eta_*/4\),
the positive-h residual remains at least \(\eta_*/2\). This includes
small rank-two perturbations when these TWO complete field bounds
are paid; it does not exclude the full rank-two family.

This is a residual LOWER bound. No small seed residual in this class
is available for a real nonlinear correction to consume.

## 6. Why the argument does not exclude the full passive class

If \(c=x+iy\) has real rank two, the real vectors \(Mx,My\) are
independent because \(M\) is injective. For every real \(\theta\),
\[
 \operatorname{Im}(e^{-i\theta}Mc)=
             (\cos\theta)My-(\sin\theta)Mx\ne0.         \tag{6.1}
\]
Therefore that quadrature of \(W\) still has at least one nonzero
Dirichlet delta at an inner port. It is not the smooth member of
\(H^1_0(\Omega)\) used in section 3. The spectral and thickness proof
cannot be transferred by ignoring those singularities.

Rank-two coefficients are not forbidden by a single incoming plane.
For clarity, whiten \(G\): write
\(T=G^{-1/2}AG^{-1/2}\), \(\widehat b=G^{-1/2}b\), and
\(\widehat c=G^{1/2}c\). Then
\(\widehat c=(T-ikI)^{-1}\widehat b\).
If \(\widehat b\) already has real rank two, taking \(T=tI\) retains
that rank. If \(\widehat b\ne0\) has rank one and \(n\ge2\), choose a
real orthonormal basis in which its real vector has two nonzero
components, and choose distinct real diagonal entries of \(T\)
in those two directions. Their factors \((t_1-ik)^{-1}\) and
\((t_2-ik)^{-1}\) have nonreal ratio. The resulting coefficient has
rank two. This is an actual real-symmetric passive choice for the
fixed \(b,G\). It is a scope check, not a new source-controllability
claim or a constructed zero wall.

There is also no basis for discarding all rank-one shells with
\(k^2\ge\lambda_2\). A sign-changing real eigenfunction can have
isolated critical boundary points. Finite critical values do not
constitute zero Cauchy data on an open patch. We have not produced
the particular shell and the particular \(v_\theta\) required here,
but neither the Hopf argument nor unique continuation forbids them.

As a separate check on the illumination assumption, the radial real
field \(\sin(k(r-L))/r\) has full zero spheres at \(L\) and
\(L+\pi/k\). Its imaginary quadrature after a suitable constant
rotation is identically zero. It is not the coefficient-one plane
plus an outgoing field: its incoming spherical component remains.
It therefore does not refute S.md, but shows why the nonzero argument
(3.1) cannot be replaced by a claim about arbitrary Helmholtz fields.

## 7. Whole-wall geometry and the singularity test still required

For any phase rank, a hypothetical complete zero wall gives
\[
 W=U_{D_\Sigma}[p]\quad\hbox{on }G_{D_\Sigma}            \tag{7.1}
\]
by outgoing exterior Dirichlet uniqueness. The bounded interior of
\(\Sigma\), including ALL of the filled material and source locations,
is the intended second body. Choosing only a central zero patch and
leaving the filled source body outside would not give (7.1) for the
requested geometry.

The analytic continuation from (7.1) through the connected shell must
have the inner distributional trace
\(\sum_p(Mc)_p\delta_{y_p}\). Each active atom is a genuine
singularity. If that continuation were smooth across an active port,
its boundary trace near the port would be a smooth function equal to
an isolated nonzero Dirac mass, which is impossible. A continuation
regular at every port therefore forces \(Mc=0\), hence \(c=0\).
This is a necessary singularity matching condition, not a general
continuation theorem for an unknown enclosing body.

This condition and the exclusion of spherical enclosing walls were
already identified in the public C2 whole-wall screen. They are reused
as awareness, not claimed as new results of this round, and are not
needed to prove sections 1–5. The accepted strong-analytic reference
facts likewise do not cover every nonperturbative candidate \(\Sigma\).

At a hypothetical outer wall put \(r=\partial_{\nu_\Sigma}W\).
Its zero set is closed and cannot contain an open wall patch:
zero trace and zero conormal on a patch allow extension by zero
across that patch as a distributional Helmholtz solution; interior
analyticity then forces zero on a neighborhood and subsequently
on all \(G_f\), contrary to \(p+O(|x|^{-1})\).
At each \(r\ne0\) point a suitably rotated real part of \(W\)
has nonzero normal derivative; its analytic implicit-function
surface agrees locally with \(\Sigma\).

No number or topology of the possible outer critical set \(r=0\)
is supplied. The critical INNER zeros forced in section 3 do not
imply critical OUTER zeros, nor do they remove them. A complete seed
and any correction must cover those outer zeros without division
by \(r\). No seed topology has been manufactured: the excluded
family includes every legal topology satisfying (11), while the
topology of any surviving candidate is undetermined.

## 8. The exact first gap and the retained repair obligations

The present controls do not select a complete seed. For fixed
geometry, even on rank one, one must first find a connected embedded
closed component where BOTH real equations (6) hold with a single
angle, or equivalently where \(v_\theta=0\) and the independent real
quadrature vanishes. Sections 3–4 rule this out throughout (11);
for the square family any remaining candidate must meet (10) and
the critical-port conditions. Merely choosing a shell with the
right eigenvalue does not choose the original-plane field.

On rank two, one must instead solve the full complex common-zero-wall
problem with the same \(f,M,b,G\) and a real symmetric \(A\).
There is no smooth-quadrature reduction. The existing finite
interpolation and positive-width convergence do not assert this
global zero set or its topology. This is the first unresolved
existence step; no negative theorem about all such walls is claimed.

Even a limiting root would require a separate real correction of the
actual finite-h residual. At the round28 base point the already
specified physical derivative, retaining all linked quantities, is
\[
 \dot W=-P(\dot f\,q_0)+H\dot c,\qquad
 \dot c=(A-ikG)^{-1}\{\dot b-\dot A\,c+ik\dot G\,c\},
                                                               \tag{8.1}
\]
\[
 \dot H_j=-P(\dot f\,\Lambda\operatorname{Tr}H_j),\quad
 \dot b=4\pi\dot F(-d),\quad
 \dot G=\dot F^*F+F^*\dot F.                             \tag{8.2}
\]
The finite point-motion terms vanish only under that family's actual
jet restrictions; they must return if the control family changes.
An outer REAL normal velocity \(g\) adds \(rg\).
The full second phase is tested by
\(\operatorname{Im}(\overline r\,\dot W)\), including the finite term.
We do not re-prove the known finite-source phase cokernel or the
strong-width failure.

At positive h the inner root must also move. For fixed h, including
any allowed finite parameter variation, the differentiation of
\(\operatorname{Re}Z_h(f,B_h,\beta)=t_h^2 A\) is
\[
 \dot B_h=(D_B\operatorname{Re}Z_h)^{-1}
 \{t_h^2\dot A-D_f\operatorname{Re}Z_h\,\dot f
                    -D_\beta\operatorname{Re}Z_h\,\dot\beta\}.  \tag{8.3}
\]
Here \(t_h=h^3e^{-\mu/h}\) is fixed on that parameter variation.
All derivatives are at the same actual geometry and contain its
complete complement. Differentiating (8.3) again also retains its
root acceleration and mixed terms. No frozen-source derivative
can replace these identities.

For an eventual genuine seed, an independent constructive ingredient
would have to do TWO jobs. First it must construct the complete
original-plane common zero wall, with every active port singularity,
the filled material enclosed, and any critical outer normal zeros
accounted for. Second it must pay a full real functional correction
or a corresponding joint degree for the actual finite-h residual.
That payment includes the phase range, load/Gram/column/background
derivatives, root retuning, positive embedding and separation radius,
analytic width losses or the stated alternative function spaces,
and nonlinear remainder bounds on that same radius.

The fixed-patch C090 budget is not automatically a moving-mouth
budget; finite vanishing jets do not give fixed support distance.
Nor does an unnormalized resonant inverse lower bound prove blow-up
of the retuned exterior Hessian: the two transmission factors can
cancel it. The current packet uses neither shortcut. A non-small
complex forward inverse is also not a real phase correction.

No such constructive ingredient has been established in this round.
The bounded outcome is the explicit whole-shell obstruction and
conditional finite-h lower bound on its stated phase/geometric
family, together with the exact unresolved complement. The original
counterexample direction remains open; this packet is not a
replacement claim of general CB impossibility.

## Complete artifact: RESULT.md

# Bounded result: a whole-wall exclusion, not an enclosing seed

stage11n, continuation round30. **AUTHOR_UNVERIFIED. No gate.**

No complete enclosing zero-wall seed was obtained for the full physical
family \(W=V_f+H_f(A-ikG_f)^{-1}b_f\). The original two-body equal-FF4
construction remains open. The new result is a concrete obstruction
to every seed in a specified part of that family, with a complete
residual lower bound.

For fixed geometry the nonzero passive rank-one coefficients are exactly
\[
 c_\theta={i\over2k}G_f^{-1}(b_f-e^{2i\theta}\overline{b_f}),
 \qquad
 z_\theta=e^{-i\theta}c_\theta\in\mathbb R^n\setminus\{0\}.
\]
This is the full vector phase condition, including the real symmetric
reactance cost; independent complex coefficients were never selected.
The imaginary quadrature
\(\operatorname{Im}(e^{-i\theta}W)\) is smooth through every inner port.
If a whole enclosing wall existed, this quadrature would be a nonzero
real Dirichlet eigenfunction on the entire intervening shell.
For the square full-multiplet matrix, passivity also forces its inner
conormal to vanish at every port. It must change sign, so the shell has
\(\lambda_2\le k^2\). For the rectangular six-port family only the
correct three weighted conormal relations are asserted.

Consequently no passive rank-one or passive source-zero field has ANY
complete legal enclosing zero wall contained in a radial collar of
thickness less than \(\pi/k\) about its actual filled graph \(L+f\).
This covers nongraph walls and arbitrary handles within that collar.
For the square family the endpoint thickness \(\pi/k\) is also excluded.
It is not a repetition of a sphere or infinitesimal near-sphere test.
For the one-port endpoint \(l=0\), this covers its ENTIRE passive
coefficient family. It also excludes the source packet's complete
quartic wall family \(r=L+\pi/(2k)+\zeta Q(\omega)\),
\(|\zeta|<\pi/(16k)\), on the rank-one stratum, including the actual
round28 exposed graphs with \(\|f\|_\infty<\pi/(32k)\).

For fixed positive inner separation and a strict upper thickness below
\(\pi/k\), the proof constructs a positive real comparison solution in
a larger fixed band. It yields
\[
 \|W|_\Sigma\|_\infty\ge
 \eta_*={m_\psi\over C_\psi}
     \sqrt{\lambda_{\min}(\mathcal C_\Psi)/|\Gamma_f|}>0
\]
uniformly over ALL legal candidate walls in that band. The constants
depend only on the fixed full source field and comparison geometry,
not on the unknown wall's curvature, genus, or compactness.
Thus an actual SAME-root comparison error
\(\|U_h-W\|_{C^0}<\eta_*/2\) excludes positive-h zero walls throughout
that class. This finite-h consequence is explicitly conditional on
the author source convergence at its actual fixed-degree/lower-width
scope. Neither an effective h threshold nor a verified source theorem
has been invented.

The argument fails at a precise place for real rank-two coefficients:
every real quadrature retains at least one boundary delta, and hence
is not the smooth shell eigenfunction used above. Such coefficients
do occur in the real symmetric passive class. The result therefore
does not rule out the full multiplet or exposed-function family.
Rank-one shells beyond the thickness/spectral restrictions also remain
open. No ordinary normal-velocity inverse, arbitrary complex trace
control, or topology of a surviving seed has been supplied.

The first unresolved step is still a particular original-plane field
and a complete connected embedded enclosing common zero wall. The
new analysis identifies a whole phase/geometric family where that
step is impossible and a full residual margin that survives small
finite-h errors. Outside that family the same field must meet the
complete modulus AND constant-phase conditions, all active port
singularities, and legal enclosure. A subsequent correction would
still need a proved real functional phase mechanism or joint degree,
with every load/Gram/column/background derivative, exact root retuning,
critical outer-normal zeros, geometry radius, and nonlinear cost.

Route worth continuing: **uncertain** for the full source construction;
**no** for a rank-one seed in the excluded collar. The bounded assignment
is complete. No new task, actor, computation, verifier submission,
original counterpair, or general CB impossibility claim is made.

## Complete artifact: SOURCE_SCOPE.md

# Sources, actual read scope, and status

stage11n, continuation round30. **AUTHOR_UNVERIFIED.**

The current TASK.md is the governing bounded assignment. It forbids a
new gate, private-memory reads, another source-module-only round, and
automatic continuation after the natural report. Those restrictions
are retained. The report and native shared-memory publication are the
requested internal deliveries.

## New mathematics and its dependency boundary

S.md and P.md give one integrated author argument about the complete
outgoing Dirichlet Poisson family, its exact passive rank-one circle,
its smooth imaginary quadrature, the resulting shell eigenfunction
and critical port conditions, and the real comparison-barrier
whole-wall residual lower bound. The smoothing/load/Gram
normalizations are proved in P section 1. The spectral inequality,
maximum-principle comparison, and positive conormal Gram are proved
internally. No new result is asserted to be accepted.

No unverified previous source theorem is promoted to a fact. The new
kernel obstruction applies to the explicitly defined limiting objects
in its own statement. Its positive-h consequence has an EXPLICIT
uniform complete-source comparison premise. Its intended realizations
from rounds27–29 remain author inputs, not native predecessors.
There is no new external theorem imported into this proof and no
external_refs entry or fact_submit.

## Public original-plane source packets

- Round27, native proof_attempt **535eeb81ecc5d821**:
  C_TUNED_UNEQUAL_PORT_ORIGINAL_FIELD/S.md was read in full.
  This round read P lines 1–210, 258–325, 840–867 and the targeted
  load/reciprocity locations. The complete positive-channel source
  construction is not re-proved here. Used interface: all material
  remains, exact real root, full outgoing columns, linked original
  load and full Gram, convergence in complete fixed collars.
- Round28, native proof_attempt **6259d8982a77091c**:
  C_EXPOSED_WALL_FUNCTIONAL_CONTROL/S.md was separately read in
  full. The first combined P display was truncated, so it is not
  credited as a full-P reading. P lines 387–455 and 510–553 were
  separately read, including the actual derivative and port-singularity
  interface. Used scope: real function controls, fixed port jets,
  complete same-geometry derivative, uniform complex-ball comparison
  with LOWER positive output width. No exact-width bound, fixed
  support distance, or real phase inverse is inferred.
- Round29, native proof_attempt **a7ad7c098eff198c**:
  C_FULL_MULTIPLET_PASSIVE_SYNTHESIS/S.md was read in full.
  The combined P output was truncated and is not a full-P read.
  P lines 543–604 and 600–710 were separately read for the passive
  class, complete coefficient/error formula, fixed-degree scope, and
  unresolved consumer. The exact rank-one algebra is reconstructed
  internally here. For each fixed degree the port matrix is a real
  invertible square matrix. No joint degree/aperture claim is reused.

The labels above name existing public directories under this worker's
results/launch-20261021/. Native gm_search confirmed the three
author identities and their unverified status. Their complete native
evidence was not re-fetched or newly verified during this round.
No other worker's private state was read.

## Shared cards and verified references consulted

The public
control/launch-20261021/C_TUNED_PORT_WHOLE_ZERO_WALL_SCREEN.md
was read in full through its explicitly linked shared path, recovered
from native finding **14a3770235587560**. Its inward singularity
test, sphere/near-sphere exclusion, compact energy envelope, and
finite-control phase cokernel are PRIOR ADVICE. This packet credits
them and does not present them as its new result or as accepted facts.
In particular P section 7's singularity test is scope information;
sections 1–5 do not depend on that screen.

The following explicitly assigned public cards were read at the
following limited ranges:

- C_EXPOSED_FUNCTION_WHOLE_INDEPENDENT_REVIEW.md, lines 1–115:
  review is ADVICE_ONLY, not acceptance; fixed jets do not create
  fixed support distance; the complete function-ball input and
  lower-width output are genuine author interfaces.
- C_ACTUAL_NONLINEAR_SHAPE_BUDGET_SCREEN.md, lines 1–110:
  precise fixed-patch scope; all retuning terms and actual two-factor
  cancellation remain; the bare resonant inverse does not by itself
  prove a retuned Hessian lower bound.
- C_C104_C124_PHYSICAL_INPUT_REUSE.md, lines 1–115:
  preserved C105/C111 positive auxiliary-section results, C109
  complex forward scope, and C120-D's particular shell exclusion.
  Their original proofs were not read anew or used as black boxes.

Native gm_get was used for **14a3770235587560**,
**3fddebcc6750c15f**, and **ab17acccee55ebd5** to recover actual
shared links and source status. These are awareness, not mathematical
predecessors.

Native fact_search was used before the attempted shell subgoal. Its
results included accepted reference and capacity results but no fact
identical to the proposed passive-port shell statement. Search
nonappearance is not a novelty proof. Accepted **c9b870abbc056ca4**
was retrieved with proof: its complete statement and the initial
continuation part were displayed, but the long returned proof was
truncated and is not claimed as a full proof read. This fact, and
the other reference exclusions named by TASK, were used only to keep
the scope of the old reference exclusions clear. They are not
predecessors needed by this new author argument.

## Work and evidence discipline

The query-memory, obtain-immediate-conclusions, direct-proving, and
construct-counterexamples skills were read from their exact configured
paths. Their procedures were used subject to TASK's stricter bounded
scope: no private-memory recall, new fact submission, subagents, or
automatic next task. The stress tests are incorporated into this one
packet rather than published as unrelated small lemmas.

No mathematical script or numerical check was run. Source/file reads,
patches, hashes, native evidence assembly, and byte comparison are
administrative operations only. There was no new literature search,
outgoing Runge/nodal-prescription search, C067 rereading, other-project
or C158 access, actor creation, external message, or external
publication. No root, truth, or shared-memory backing file was edited.
Only native tools perform the requested shared-memory publication.

The full new S/P/RESULT/SOURCE_SCOPE/SELF_AUDIT bodies are to be carried
in one native proof_attempt. NATIVE_READBACK.md records its actual id
and exact round-trip comparison. That administrative readback is not a
mathematical review.

## Complete artifact: SELF_AUDIT.md

# Author self-audit

stage11n, continuation round30. **AUTHOR_UNVERIFIED.**
This audit is not a verifier opinion.

1. The original \(k,d\) and coefficient-one plane are unchanged.
   The mathematical comparison barrier is not added to the physical
   illumination. The angular solutions in the Green identity only
   represent the already complete kernel.
2. \(V_f,H_f,b_f,G_f\) share one actual filled geometry.
   Every real port weight and every Gram cross term is retained.
   No coefficient is selected outside the passive class.
3. The rank-one vector condition was used, not just the scalar optical
   identity. Its exact circle formula was checked at \(A=0\) in the
   scalar real-load case: \(\theta=\pi/2\) gives \(c=iG^{-1}b/k\).
   The real symmetric construction and its cost are written explicitly.
   Angles with \(z_\theta=0,b\ne0\) are excluded as physical parameters.
4. The exterior normal convention and the ordinary/FF4 factors were
   checked against the physical reciprocity identity.
   \(P=\partial_{\nu_y}\mathcal G^+\),
   \(b=M^Tq_V\), and
   \(\partial_{\nu_x}\operatorname{Im}P=k\mathcal K\);
   there is no erroneous minus sign or omitted \(4\pi\).
5. The proof evaluates only the SMOOTH imaginary kernel at coincident
   ports. It never evaluates the singular real conormal of a Dirac
   Poisson column on its diagonal.
6. The chosen quadrature is shown smooth at ALL ports by the complete
   Green identity, not by deleting singular terms informally.
   Its boundary trace is zero on the entire filled wall.
7. The nonzero quadrature is justified by the plane-wave far behavior.
   Taking imaginary parts does not preserve outgoingness, and the
   proof never claims that it does.
8. The shell contains all fluid between the whole filled body and
   the complete enclosing wall. Its connectedness is proved using
   the connected inner collar. No open patch, central auxiliary wall,
   missing source material, or transverse complex nodal curve is
   offered as a complete second wall.
9. Invertible square port matrices give individual zero inner
   conormals. Rectangular column rank alone does not. The six-port
   antipodal family retains only its actual weighted relations.
   Hopf's argument uses the correct extra square/nonnegative-range
   hypothesis.
10. The radial Poincare inequality is for zero extensions on full
    intervals and includes the nonnegative angular energy. It works
    for the actual nonconstant radial inner graph and for arbitrary
    enclosing-wall topology inside the container.
11. The quantitative residual bound uses a REAL coercive comparison
    BVP on a FIXED band. Its positive minimum, maximum conormal, and
    the positive two-by-two conormal Gram are all proved to exist.
    These constants do not involve the unknown candidate surface.
    There is no unproved compactness assertion for all smooth walls.
12. The comparison maximum principle is justified by testing the
    negative part and \(\lambda_1>k^2\). Normal derivative comparison
    uses nonnegative one-sided differences. It does not require a
    normal lower bound on the unknown outer wall.
13. Rank-two sources survive in the actual passive class, as checked
    after whitening \(G\). Every quadrature then retains a delta
    source, which is the exact failed hypothesis of the spectral
    argument. No extension of the exclusion to all phases is made.
14. The radial standing-wave example tests the necessity of the
    original incidence. It violates that assumption and is expressly
    not a counterexample to the new statement or to the original CB
    problem.
15. The critical inner zeros belong to the smooth quadrature.
    They are not confused with the singular complex port values or
    with outer critical normal zeros. Any outer critical set is
    retained in the future repair obligation; no division there occurs.
16. The positive-h statement is conditional on the complete same-root
    source comparison in the observation band. No rate, effective
    threshold, uniform degree limit, arbitrary real residual inverse,
    or unverified simultaneous n28/n29 finite-h extension is claimed.
17. Full load/Gram/column/background variations and inner root
    retuning are displayed at their actual scopes. A fixed-patch
    nonlinear budget is not transferred to moving mouths, and a
    resonant inverse bound is not turned into an exterior-Hessian
    impossibility argument.
18. The prior inward singularity and spherical-wall screen is
    credited as prior advice. It is not the new result and is not
    needed by the new proof. No full source review or truncated
    fact-proof reading is overstated.
19. No limiting root has been found. There is no finite-h repair
    mechanism attached to an actual seed and no exact equal-FF4
    CB pair. The new scoped exclusion is author-unverified; only
    the fact graph may supply accepted truth.
20. TASK forbids a gate and automatic next task. None was started.
    No private memory, other worker state, new actor, mathematical
    computation, or external message was used. The mandatory natural
    report and native evidence readback complete this bounded round.
