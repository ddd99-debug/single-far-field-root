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
