# Complete AUTHOR_UNVERIFIED actual oblate focal nonextension certificate

Worker stage11r2b, continuation round26. execution_backend: PHAROS.
No fact_submit; no new fact or verifier verdict. Exact original C142 analytic inputs are stated in full at their reviewed historical scope. The previous zero-volume source theorem is not a predecessor.

<!-- BEGIN S.md -->
# Actual axial oblate fields have a nonzero focal-disk value jump

Worker stage11r2b, continuation round26. execution_backend: PHAROS.
Status: AUTHOR_UNVERIFIED. This is one complete author theorem, with no
fact_submit and no new accepted fact. The exact C142 continuation and its
fixed-obstacle estimates are reused at their original reviewed scope.

## Fixed physical field and coordinates

Fix the original \(k>0\), \(d\in\mathbb S^2\), and the coefficient-one
incident field \(p(x)=e^{ikd\cdot x}\) before choosing a reference.
For arbitrary \(c\in\mathbb R^3\), focal radius \(a>0\), and shape
parameter \(s>0\), put \(y=x-c\), \(y_\parallel=y\cdot d\), and

\[
 A=\left\{x:
 \frac{|y-y_\parallel d|^2}{a^2(1+s^2)}
 +\frac{y_\parallel^2}{a^2s^2}<1\right\},\qquad
 K=\{c+y:y\cdot d=0,\ |y|\le a\}.                     \tag{1}
\]

Thus \(A\) is any genuine oblate spheroid whose symmetry axis is
parallel to \(d\). Write \(K^\circ=\{c+y:y\cdot d=0,\ |y|<a\}\)
for the relative interior of its focal disk. Let \(U_A=p+s_A\) be its actual sound-soft total
field, with outgoing scattered field \(s_A\), and let \(H_A\) be its
C142 single-valued real analytic Helmholtz continuation to
\(\mathbb R^3\setminus K\). C142 identifies this continuation with
the actual original-plane field on the complete exterior of \(A\).

Choose any orthonormal \(e_1,e_2,d\), and write \(q=ka\), \(t=qs>0\).
The real oblate coordinates, with ordinary sphere charts at the axes,
are

\[
 X(\xi,\eta,\phi)=c+a\left[
 \sqrt{1+\xi^2}\sqrt{1-\eta^2}
 (e_1\cos\phi+e_2\sin\phi)+\xi\eta d\right],
 \quad \xi>0,\quad -1\le\eta\le1.                       \tag{2}
\]

The reference wall is \(\xi=s\). Define the complete real orthonormal
basis \(S_n\), \(n=0,1,\ldots\), in \(L^2((-1,1),d\eta)\) by the
smooth axisymmetric realization of

\[
 -((1-\eta^2)S_n')'+q^2(1-\eta^2)S_n=\Lambda_n S_n,
 \quad \int_{-1}^1 S_nS_m=\delta_{nm},                  \tag{3}
\]

with eigenvalues in increasing order. The sign of each \(S_n\) is
arbitrary; every expression below is invariant under that sign choice.
Let \(O_n\) be the outgoing solution of

\[
 ((1+\xi^2)O_n')'+[q^2(1+\xi^2)-\Lambda_n]O_n=0,
 \quad O_n(\xi)=\frac{e^{iq\xi}}{\xi}(1+O(\xi^{-1}))
 \quad(\xi\longrightarrow+\infty),                    \tag{4}
\]

where the asymptotic also includes
\(O_n'=e^{iq\xi}(iq/\xi+O(\xi^{-2}))\). These big-O constants
may depend on the fixed mode; no uniform mode estimate is asserted by
this asymptotic definition. Set

\[
 b_n=\int_{-1}^1 e^{it\eta}S_n(\eta)\,d\eta,
 \qquad r_n(\xi)=O_n(\xi)/O_n(s).                      \tag{5}
\]

## Complete face formula and quantitative certificate

The eigenfunctions have exact parity
\(S_n(-\eta)=(-1)^nS_n(\eta)\). Each \(O_n\) continues analytically
through \(\xi=0\) as a solution of the regular equation (4), and

\[
 (1+\xi^2)\operatorname{Im}(\overline{O_n}O_n')=q
 \quad(\xi\ge0).                                      \tag{6}
\]

In particular \(O_n(0)\), \(O_n'(0)\), and \(O_n(s)\) are all nonzero.
The complete actual field is

\[
 H_A(X(\xi,\eta,\phi))
 =e^{ikd\cdot c}\left[e^{iq\xi\eta}
              -\sum_{n=0}^{\infty} b_nr_n(\xi)S_n(\eta)\right].
                                                               \tag{7}
\]

The sum in (7) and every fixed derivative converge normally on a
complex neighborhood of \([0,s]\) in the \(\xi\)-plane times every
compact subset of the complex \(\eta\)-plane. This is convergence in
the separated coordinates; it does not assert an ambient continuation
through the physical focal rim.

For a disk point
\(y_\eta=c+a\sqrt{1-\eta^2}(e_1\cos\phi+e_2\sin\phi)\),
\(0<\eta<1\), the two one-sided physical traces from the \(+d\) and
\(-d\) sides exist and their difference is

\[
 J(\eta):=H_A^+(y_\eta)-H_A^-(y_\eta)
  =-2e^{ikd\cdot c}\sum_{n\ \mathrm{odd}}
                  b_n r_n(0)S_n(\eta).                \tag{8}
\]

This formula extends to an entire odd function of \(\eta\), and

\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =B(t):=1-\frac{\sin(2t)}{2t}>0,
 \qquad
 \int_{-1}^1|J|^2
 =4\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2>0.              \tag{9}
\]

These identities retain all modes. Individual coefficients may vanish.
No prescribed first mode, generic-frequency assumption, or finite-mode
approximation is used.

Here is a fixed-data lower bound. The proof gives finite constants
\(C_I,B_I,C_R,H_R,C_S\ge1\), depending only on \(q,s\), such that

\[
 |b_n|\le C_I B_I^n/n!,\quad
 |r_n(0)|\le C_R(n+1)H_R^n,\quad
 \sup_{|\eta|\le2}|S_n(\eta)|\le C_S(n+1)6^n.          \tag{10}
\]

Choose an integer \(N\ge1\) satisfying

\[
 C_I^2e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}
 \le B(t)/2.                                          \tag{11}
\]

Such an \(N\) exists. Define the strictly positive finite-mode flux
bound and the resulting whole-jump mass bound by

\[
 \beta_N=\min_{\substack{1\le n\le N\\n\ \mathrm{odd}}}
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2},\qquad
 L_* =\beta_N B(t)>0.                                 \tag{12}
\]

Then \(\int_0^1|J|^2\ge L_*\). For an explicit analytic majorant put

\[
 T=6B_IH_R,\qquad
 M=\max\{1,,2C_IC_RC_S(T^2+3T+1)e^T\},
 \quad \epsilon=\min\{1/4,L_*/(8M^2)\},
 \quad \gamma=\sqrt{L_*/2},\qquad
 h=\min\{\epsilon/2,\gamma/(2M)\}.                    \tag{13}
\]

There is \(\eta_0\in[\epsilon,1-\epsilon]\) such that
\(|J(\eta)|\ge j_*:=\gamma/2>0\) on
\([\eta_0-h,\eta_0+h]\). Consequently the open annulus

\[
 P=\{y_\eta:\eta_0-h<\eta<\eta_0+h,\ 0\le\phi<2\pi\}
 \Subset K^\circ                                      \tag{14}
\]

satisfies

\[
 |P|=4\pi a^2\eta_0h>0,\qquad
 \int_P|H_A^+-H_A^-|^2dS\ge |P|j_*^2.                 \tag{15}
\]

Here \(P\Subset K^\circ\) uses the topology of the disk plane.
The annulus stays away from the focal rim and the center.

Two concrete quantitative consequences are included. First, any pair
of continuous traces \(h_+,h_-\) on \(\overline P\) satisfying
\(\|h_\pm-H_A^\pm\|_\infty\le j_*/4\) has jump at least
\(j_*/2\) everywhere on \(P\). This is a conditional trace stability
statement, not the production of traces for perturbed obstacles.
Second, for all sufficiently small \(\delta>0\), any
\(v\in H^1(P\times(-\delta,\delta))\) with top and bottom traces
\(H_A(y+\delta d)\) and \(H_A(y-\delta d)\) obeys

\[
 \int_{P\times(-\delta,\delta)}|\partial_d v|^2
 \ge \frac{|P|j_*^2}{8\delta}.                        \tag{16}
\]

The product in (16) is the physical normal cylinder. This is a bound
on an attempted filling across the disk, not an assertion of a
nonintegrable edge energy of \(H_A\) on its deleted-disk domain.

## Main nonextension conclusion and exact scope

For every parameter choice in (1), \(H_A\) has no ambient \(H^1\)
extension across \(K\): if \(V\subset\mathbb R^3\) is any bounded
open neighborhood of \(K\), there is no
\(v\in H^1(V;\mathbb C)\) that equals \(H_A\) almost everywhere
on \(V\setminus K\). In particular there is no ambient
\(H^1_{\rm loc}(\mathbb R^3)\) extension of this continuation.

There are no exceptional allowed \(k,a,s,c\). The excluded limits
\(k=0\), \(a=0\), or \(s=0\) are not covered by a uniform positive
constant. No conclusion about arbitrary incidence or a perturbed
oblate family is asserted. Exact oblate uniqueness remains C142's
historical theorem. The new author claim is the independently needed
actual-field jump and ambient nonextension certificate, with (15)–(16).

<!-- END S.md -->

<!-- BEGIN P.md -->
# Complete author proof: the original-plane oblate focal-disk jump

execution_backend: PHAROS. AUTHOR_UNVERIFIED. No fact_submit.
All new steps below belong to this one proof; no unverified partial
result or previous worker packet is adopted as a predecessor.

## 0. Exact historical input and what is newly proved

The reference and its field are exactly those in S.md, with \(k,d\)
fixed first. We use the following portions of the reviewed original
C142, fixed commit f4788f132341cad3e94de5e98ab789add29b72bb,
paper_id local-C142, PROOF.md sections 1–5 and 9.1:

* At the oblate endpoint \(\alpha=0\), its physical coordinates are
  \(x=c+a\operatorname{diag}(z,z,\sqrt{z^2-1})\omega\), \(z>1\),
  \(\omega\in\mathbb S^2\). They cover \(\mathbb R^3\setminus K\).
  Its commuting angular operators are
  \(A=-\Delta_{\mathbb S^2}+q^2(1-\omega_3^2)\) and
  \(B=-L_{12}^2\), on the entire sphere space, including all
  multiplicities and both physical axes.
* For joint eigenvalues \(\lambda,\beta\), the outgoing solution
  \(R^+(z)\sim e^{iqz}/z\), with its differentiated asymptotic,
  solves
  \[
   z^2(z^2-1)R''+(2z^3-z)R'
       +(q^2z^4-\lambda z^2+\beta)R=0.                 \tag{17}
  \]
  Its flux is
  \(z\sqrt{z^2-1}\operatorname{Im}(\overline R R')=q\).
  Normalization by \(R^+(z_0)\) is legitimate on every real \(z_0>1\).
* For \(r=R^+/R^+(z_0)\), Lemma 3.2 gives a finite fixed-domain
  constant \(C_*\ge1\), independent of the angular mode, such that
  \[
   z_0\sqrt{z_0^2-1}|r_z(z_0)|\le C_*(1+\lambda).     \tag{18}
  \]
  It is paid by the actual exterior Dirichlet inverse, a fixed collar
  lift, the exact normal/area pairing, and the full physical trace
  norms. It is not defined by an unknown continued-field norm.
  Applying this same estimate in the dimensionless physical variable
  \((x-c)/a\) lets \(C_*\) be chosen as a function of \(q,s\) alone:
  the reference semiaxes become \(\sqrt{1+s^2},\sqrt{1+s^2},s\) and
  the wave number in those coordinates is \(q\). This is a rescaling
  of the same boundary-value problem, not new illumination data.
* Lemma 5.1 identifies the complete normally convergent series
  \(e^{ikd\cdot c}[e^{iqd\cdot D_0(z)\omega}
       -\sum_j a_jr_j(z)Y_j(\omega)]\), where
  \(a_j=\int_{\mathbb S^2}e^{iqd\cdot D_0(z_0)\omega}Y_j\),
  with the actual coefficient-one total field on the full exterior
  and its single-valued continuation off \(K\). Its continuation is
  a real physical field, not a selected single separated solution.

These are historical analytic inputs, not a new C142 uniqueness claim.
The actual original review is correct with no errors or gaps, run
20261015T174455Z_bf98fee39a42. SOURCE_SCOPE.md gives the original
paths, hashes, actual reading ranges, and source/review distinction.

The fixed-domain foundation behind (18) is C048 Appendix F, fixed
commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848, paper_id local-C048.
Its complete used statement is: for a fixed bounded smooth obstacle
with connected exterior and an enclosing sphere, the Helmholtz
variational form with exact outgoing spherical Dirichlet-to-Neumann
map is an isomorphism on the space with zero whole inner trace, for
every real \(k>0\). It yields the unique outgoing Dirichlet solution,
the usual local Sobolev bounds, smooth traces for smooth data, and
the full-far-field Rellich implication. The original Appendix F was
read, including the coercive comparison, compact perturbation, and
strict positive outgoing flux. It supplies neither a disk jump nor
an oblate nonextension statement.

The new transition is to the regular radial coordinate
\(\xi=\sqrt{z^2-1}\) and the two physical disk faces. Compact
convergence away from C142's cut does not give convergence at those
faces. Sections 3–5 below pay that transition and prove nonvanishing
for the entire fixed-parameter family.

## 1. The actual axial sector, without deleting any active mode

Take \(e_3=d\). This chooses the orientation of the already prescribed
symmetry axis; it does not change the incident wave. Put
\(z_0=\sqrt{1+s^2}\), \(z=\sqrt{1+\xi^2}\), and
\(\eta=\omega_3\). The C142 plane is exactly
\[
 e^{ikd\cdot c}e^{iq\xi\eta}.                          \tag{19}
\]
In particular its whole-wall angular loading is \(e^{it\eta}\).

The circle of rotations around \(d\) commutes with the angular
operator. The \(B=0\) subspace consists precisely of the functions
independent of longitude. On it, under the isometry
\(S(\eta)\mapsto Y(\omega)=S(\omega_3)/\sqrt{2\pi}\), the
operator \(A\) is exactly (3). The projection of the plane onto every
nonzero longitude order is zero, by integration in \(\phi\). Thus
its C142 expansion has all and only the \(B=0\) coefficients; no
physical active azimuthal mode has been truncated. A basis change
inside a repeated full-sphere joint eigenspace leaves the projection
sum unchanged. In this sector
\[
 Y_n=S_n/\sqrt{2\pi},\quad \lambda_n=\Lambda_n,
 \quad \beta_n^{\rm joint}=0,\quad
 a_n^{\rm C142}=\sqrt{2\pi}\,b_n.                     \tag{20}
\]
The symbol \(\beta_n^{\rm joint}\) in (20) is unrelated to the
positive bound \(\beta_N\) of S.md.

Changing variables in (17), with joint value zero, gives (4).
Indeed
\[
 r_z=(z/\xi)r_\xi,\qquad
 r_{zz}=(z^2/\xi^2)r_{\xi\xi}-r_\xi/\xi^3.
\]
After dividing (17) by \(z^2\), the second-derivative term is
\((z^2-1)r_{zz}\), and the first-derivative term is
\((2z-z^{-1})r_z\). Their sum is
\((1+\xi^2)r_{\xi\xi}+2\xi r_\xi\). This proves the stated
regular radial equation, including its sign and constant shift.

Equivalently, the metric of (2) gives, for axisymmetric fields,
\[
 a^2(\xi^2+\eta^2)(\Delta+k^2)
 =\partial_\xi((1+\xi^2)\partial_\xi)
  +\partial_\eta((1-\eta^2)\partial_\eta)
  +q^2(\xi^2+\eta^2).                                 \tag{21}
\]
The difference between \(q^2\xi^2\) and \(q^2(1+\xi^2)\) in the
radial equation is accounted for by the \(q^2(1-\eta^2)\) convention
in (3). No prolate equation or sign of the spheroidal parameter has
been transferred without this check.

## 2. Real parity and the full plane's factorial loading

Here are the spectral details and estimates used at the disk. They
also make the normalization in (20) explicit.

On the axisymmetric sphere subspace, the nonnegative form of (3) is
the Legendre form plus a bounded real multiplication operator
\(V(\eta)=q^2(1-\eta^2)\), with \(0\le V\le q^2\). The normalized
Legendre polynomials
\(L_\ell=\sqrt{(2\ell+1)/2}\,P_\ell\) give a complete orthonormal
basis with unperturbed eigenvalues \(\ell(\ell+1)\). Their
completeness follows from polynomial density and Gram–Schmidt, or
from the restricted spherical-harmonic construction in C142.
The corresponding form unit ball has squared \(L^2\) tail at most
\([L(L+1)]^{-1}\) times its energy above degree \(L\). Finite-head
compactness and the bounded potential give a compact resolvent.
The real selfadjoint spectral construction gives a complete real
basis; min–max gives
\[
 n(n+1)\le\Lambda_n\le n(n+1)+q^2.                    \tag{22}
\]
Eigenfunctions are smooth invariant functions on the whole sphere,
by fixed-chart elliptic regularity. In the variable \(\eta\) they
and their derivatives extend to \(\eta=\pm1\): in a polar chart a
smooth rotation-invariant function is a smooth function of the
squared transverse radius, which is a smooth local coordinate
equivalent to \(1\mp\eta\).

If two such eigenfunctions have the same eigenvalue, their weighted
Wronskian \((1-\eta^2)(S T'-S'T)\) is constant. It tends to zero at
an endpoint by this smoothness, so the constant is zero. At any
interior point where one solution is nonzero, the other is a scalar
multiple, and ODE uniqueness extends this dependence. Thus every
axisymmetric eigenvalue is simple, even when other longitude orders
share a full-sphere eigenvalue.

Reflection \(\eta\mapsto-\eta\) commutes with (3), so simplicity
makes its action on each real eigenline either (+1) or (-1).
Consider the bounded perturbation \(u(1-\eta^2)\), \(0\le u\le q^2\).
The min–max eigenvalues are Lipschitz in \(u\), and simple eigenlines
are locally continuous: a small circle around an isolated eigenvalue
defines its projection by the resolvent integral, and the resolvent
varies continuously by its Neumann series under a small bounded
perturbation. This rank-one projection provides a continuous local
unit eigenvector. Its reflection sign is continuous and takes only
the two values \(\pm1\), hence is constant. At \(u=0\) it is the
Legendre sign \((-1)^n\). The sign is therefore \((-1)^n\) for all
real \(q\), proving the exact parity used below, including low modes.

For explicit bounds put
\[
 N_0=\max\{2,\lceil q^2\rceil+2\},\qquad
 B_I=e^{t+q^2},\qquad
 C_I=\sqrt2e^t[1+e^t\max(1,t)]+\sqrt2 N_0!.           \tag{23}
\]
We verify the first estimate in (10), using the same compressed
spectral method as C142 Lemmas 2.1–2.3. Multiplication by \(V\) has
Legendre degree bandwidth two: multiply by \(\eta\) twice using the
three-term recurrence. Its operator norm is at most \(q^2\).
Let \(E_j=\|\Pi_{\le j}S_n\|_2\). The compression of the angular
operator to degrees at most \(j\) has spectrum at most
\(j(j+1)+q^2\). Projecting the eigen-equation and inverting that
finite compression, when its gap is positive, gives
\[
 E_j\le \frac{q^2 E_{j+2}}
                   {\Lambda_n-j(j+1)-q^2}.
\]
For \(n\ge N_0\), \(j=n-2r\ge0\), the denominator is at least
\(2r(2n-2r+1)-q^2\ge nr\). Iterating yields
\[
 E_{n-2r}\le (q^2/n)^r/r!,\qquad
 0\le r\le\lfloor n/2\rfloor.                        \tag{24}
\]

The coefficient of \(e^{it\eta}\) in degree \(\ell\) has modulus
at most \(\sqrt2e^t t^\ell/\ell!\): subtract its Taylor polynomial
of degree \(\ell-1\), orthogonal to \(L_\ell\), and bound the
remainder in \(L^2(-1,1)\). Exact parity removes the other degrees
from \(S_n\). By (24) the contribution through degree \(n\), divided
by \(\sqrt2e^t\), is bounded by
\[
 \sum_{r=0}^{\lfloor n/2\rfloor}
 \frac{(q^2/n)^r t^{n-2r}}{r!(n-2r)!}
 =[v^n]\exp(tv+q^2v^2/n)
 \le n^{-n}e^{(t+q^2)n}\le B_I^n/n!.                 \tag{25}
\]
The coefficient bound follows by evaluating the nonnegative
generating series at \(v=n\). The degrees above \(n\), using each
coefficient of the unit vector \(S_n\) bounded by one, contribute at
most
\(\sqrt2e^{2t}t^{n+1}/(n+1)!\), which is bounded by
\(\sqrt2e^{2t}\max(1,t)B_I^n/n!\), since \(t\le B_I\).
For \(n<N_0\), use \(|b_n|\le\sqrt2\) and \(n!\le N_0!\).
Equations (23)–(25) prove the claimed bound at every mode.

For later holomorphy we also spell out the complementary angular
bound. The compression to degrees at least \(j\) has spectrum at
least \(j(j+1)\). With
\(F_j=\|\Pi_{\ge j}S_n\|_2\), the same projection argument gives
\[
 F_{p+2r}\le\frac{(q^2/2)^r}
                  {r!(p+1)\cdots(p+r)}
 \le\frac{(q^2/2)^r}{(r!)^2},
 \quad p\ge\max(n,N_0),\ r\ge0.                      \tag{26}
\]
In fact the successive denominator is at least
\(2r(2p+2r+1)-q^2\ge2r(p+r)\), by (22).

For \(|\eta|\le R\), the Legendre recurrence, starting with \(1,\eta\),
gives \(|P_\ell(\eta)|\le[2(1+R)]^\ell\). To check the induction,
put \(M_R=2(1+R)\); the recurrence coefficients are at most \(2R\)
and (1), and \(2R/M_R+1/M_R^2\le1\). Thus
\(|L_\ell(\eta)|\le\sqrt{\ell+1}M_R^\ell\).
For \(n\ge N_0\), the head through \(n\) is bounded, by
Cauchy–Schwarz, by \((n+1)M_R^n\). Equations (26) and parity bound
the remaining sum by
\[
 \sqrt{n+1}M_R^n
 \sum_{r\ge1}\sqrt{2r+1}
      \frac{(q^2M_R^2/2)^r}{(r!)^2}
 \le\sqrt{n+1}M_R^n e^{2qM_R}.                        \tag{27}
\]
Here \(\sqrt{2r+1}\le2^r\) for \(r\ge1\), and
\(\sum x^r/(r!)^2\le e^{2\sqrt x}\), by the elementary comparison
\((2r)!/(r!)^2\le4^r\). For \(n<N_0\), choose \(p=N_0\) or \(N_0+1\)
of the same parity as \(n\), retain the head through \(p\), and use
(26) on that tail. These estimates prove normal convergence of the
Legendre expansion on every complex compact, so each \(S_n\) is
entire. At \(R=2\) the explicit choice
\[
 C_S=2(N_0+2)6^{N_0+1}e^{12q}                         \tag{28}
\]
gives the third estimate of (10). Cauchy's formula on larger disks
gives all fixed angular derivatives. These are full tails, not
large-mode formal asymptotics.

## 3. Outgoing radial flux through the disk parameter

Set \(O_n(\xi)=R_n^+(\sqrt{1+\xi^2})\) initially for real \(\xi>0\).
C142's normalization at infinity gives exactly (4), since
\(\sqrt{1+\xi^2}=\xi+O(\xi^{-1})\) and its derivative tends to one.
The regular equation (4), whose finite complex singularities are
only \(\xi=\pm i\), extends this solution and its derivative
analytically to a neighborhood of the whole interval \([0,s]\).
This is ordinary ODE continuation of the actual outgoing solution.
It does not assume that the physical field is already regular on
the disk.

Since the coefficients of (4) are real on the real line,
\[
 \frac{d}{d\xi}\left[(1+\xi^2)
       \operatorname{Im}(\overline{O_n}O_n')\right]=0.
\]
The outgoing asymptotic makes the limit at infinity equal to \(q\).
Continuity at zero proves (6). It also follows by changing variables
in C142's original flux, because
\(z\xi R_z=z^2O_\xi=(1+\xi^2)O_\xi\).
If either \(O_n(0)\) or \(O_n'(0)\) were zero, (6) at zero would
give \(q=0\). If \(O_n(s)=0\), its value at \(s\) would give the
same contradiction. All three values are therefore nonzero for
every mode and every allowed fixed parameter. In particular
\[
 |r_n(0)|^2\ge
 \frac{q^2}{|O_n(s)|^2|O_n'(0)|^2}>0.                 \tag{29}
\]
This conclusion does not require a nonzero incident coefficient,
nonresonance of an interior problem, or a large-order estimate.

Joint convergence still requires a bound uniform in \(n\); fixed-mode
ODE regularity alone is insufficient. Write
\(\sigma_n=\sqrt{1+\Lambda_n}\le n+1+q\) and
\(P_\xi=1+\xi^2\). The state
\[
 Z_n=(r_n,P_\xi r_n'/\sigma_n)
\]
satisfies the exact first-order system
\[
 Z_n'=\begin{pmatrix}
     0&\sigma_n/P_\xi\\
     (\Lambda_n-q^2P_\xi)/\sigma_n&0
    \end{pmatrix}Z_n.                                \tag{30}
\]
There is no lost derivative of \(P_\xi\); it is incorporated in the
second component. Under the change of variables, (18) becomes
\[
 (1+s^2)|r_n'(s)|\le C_*\sigma_n^2,
 \quad \|Z_n(s)\|_1\le(1+C_*)(1+q)(n+1).             \tag{31}
\]

For an explicit common neighborhood use the closed rectangle
\[
 \mathcal R=\{\xi:-1/4\le\Re\xi\le s+1/4,
                         |\Im\xi|\le1/4\}.
\]
On it \(|P_\xi|\ge9/16\), \(|P_\xi|\le P_*=1+(s+1)^2\).
The matrix in (30) has induced \(\ell^1\) norm at most
\(C\sigma_n\), where \(C=2+q^2P_*\). The straight path from \(s\)
to each point of \(\mathcal R\) has length at most \(s+1\) and stays
in the rectangle. Complex ODE existence on a slightly larger
rectangle and Gronwall along this path give
\[
 |r_n(\xi)|\le C_R(n+1)H_R^n\quad(\xi\in\mathcal R),
 \quad H_R=e^{C(s+1)},
 \quad C_R=(1+C_*)(1+q)e^{C(s+1)(1+q)}.                \tag{32}
\]
Cauchy estimates on any smaller rectangle give every fixed radial
derivative. The constants use fixed actual boundary data estimates
before continuation; they are independent of \(n\).

## 4. All-mode identification and the two physical faces

Insert (20) into the actual C142 expansion. Its two factors of
\(\sqrt{2\pi}\) cancel, giving exactly (7), with the original phase
\(e^{ikd\cdot c}\). This identifies the whole sum with the same
physical continuation on \(\xi>0\); there is no choice of a new
incident field or a free source density.

On \(\mathcal R\) times any fixed complex angular disk, (23),
(27), and (32) bound the \(n\)-th scattered summand by
\(C(n+1)^2D^n/n!\), for finite fixed \(C,D\). This series converges.
Enlarge the angular disk and use a smaller radial rectangle to
apply Cauchy's derivative estimates. Every fixed mixed derivative
then converges normally, including at \(\xi=0\). Therefore
\[
 W(0,\eta)=1-\sum_{n\ge0}b_nr_n(0)S_n(\eta)           \tag{33}
\]
is an entire function of \(\eta\), and the convergence also holds
uniformly with all real derivatives on \([-1,1]\).

Fix a physical disk point with radius \(\rho\) satisfying
\(0<\rho<a\). Put \(\eta_+=\sqrt{1-\rho^2/a^2}\).
At that point the upper physical face has coordinates
\((\xi,\eta)\to(0,\eta_+)\), whereas the lower face has
\((\xi,\eta)\to(0,-\eta_+)\), always with physical \(\xi>0\).
They are not the same angular sheet.

This limiting assertion also gives actual smooth one-sided traces,
not just a limit along coordinate curves. Near \((0,\eta_+)\)
allow signed \(\xi\). In the meridian plane,
\[
 \rho=a\sqrt{1+\xi^2}\sqrt{1-\eta^2},\quad z=a\xi\eta.
\]
At \(\xi=0\), the Jacobian in \((\xi,\eta)\) has determinant
\(a^2\eta^2/\sqrt{1-\eta^2}\ne0\) for \(0<|\eta|<1\).
The azimuthal direction is nonzero because \(\rho>0\).
The inverse-function theorem gives physical analytic charts across
each face separately; (33) and normal convergence give analytic
extensions from the respective half-neighborhoods. A finite cover
of any compact annulus inside the disk gives uniform convergence to
these one-sided traces. No invertibility at the rim \(\eta=0\) or
at the longitude pole \(|\eta|=1\) is invoked.

Subtracting the two limits of (33), and using the exact parity in
section 2, gives (8). The plane contributes (1-1=0), and the even
terms cancel exactly. In particular the value jump, not merely a
normal-derivative jump, is the quantity being measured.

## 5. A guaranteed nonzero active coefficient for every parameter

The numbers \(b_n\) are real for even \(n\) and purely imaginary for
odd \(n\), directly by integrating the cosine and sine parts against
their respective parity. Completeness of the odd eigenfunctions is
completeness of the odd reflection subspace; hence
\[
 i\sin(t\eta)=\sum_{n\ \mathrm{odd}}b_nS_n(\eta)
 \quad\hbox{in }L^2(-1,1).
\]
Parseval and elementary integration give
\[
 \sum_{n\ \mathrm{odd}}|b_n|^2
 =\int_{-1}^1\sin^2(t\eta)d\eta
 =1-\sin(2t)/(2t)=B(t)>0.                             \tag{34}
\]
The positivity follows because \(t>0\) and the continuous function
\(\sin(t\eta)\) is not identically zero on any neighborhood of zero.
Thus at least one actual odd coefficient is nonzero for every fixed
parameter. This conclusion includes all possible zeros of individual
modal loadings; it does not presume a particular first mode survives.

Normal convergence and (23), (32) imply
\(\sum |b_nr_n(0)|^2<\infty\). Orthonormality applied to the full
series (8) therefore gives
\[
 \int_{-1}^1|J|^2=4\sum_{n\ \mathrm{odd}}|b_n r_n(0)|^2.
                                                               \tag{35}
\]
At least one summand is strictly positive by (29) and (34), and
different modes cannot cancel this norm. The entire odd function
\(J\) is nonzero. This rules out total cancellation on the disk
without exchanging an incomplete series with a trace or discarding
its high modes.

For the more explicit certificate (11), the tail estimate
\[
 \sum_{n>N}|b_n|^2
 \le C_I^2\left(\sum_{n>N}B_I^n/n!\right)^2
 \le C_I^2 e^{2B_I}\frac{B_I^{2N+2}}{((N+1)!)^2}       \tag{36}
\]
follows by factoring the first power from the exponential tail.
The right side tends to zero, so \(N\ge1\) as specified exists.
Equations (34), (36) give
\(\sum_{n\le N,\ n\text{ odd}}|b_n|^2\ge B(t)/2\).
In particular a nonzero odd coefficient occurs among this finite
set, with no frequency exclusion. Each of its radial weights has
the positive lower bound in (29). By oddness of \(J\), (35) now gives
\[
 \int_0^1|J|^2
 =2\sum_{n\ \mathrm{odd}}|b_nr_n(0)|^2
 \ge\beta_N B(t)=L_*.                                \tag{37}
\]
The finite set is used only to lower-bound the exact nonnegative
Parseval sum. The field and its trace still contain every mode.

## 6. A fixed physical patch, a stable jump, and ambient H1 obstruction

Equations (23), (28), (32) give, on \(|\eta|\le2\),
\[
 |J(\eta)|\le 2C_IC_RC_S
       \sum_{n\ge0}(n+1)^2T^n/n!
 =2C_IC_RC_S(T^2+3T+1)e^T\le M.                       \tag{38}
\]
Cauchy's formula on the unit circle about any \(\eta\in[0,1]\),
contained in \(|\zeta|\le2\), also gives \(|J'(\eta)|\le M\).
Consequently the mass lost by deleting the two endpoint intervals
of length \(\epsilon\) is at most \(2\epsilon M^2\le L_*/4\).
By (37), the remaining interval has squared norm at least
\(3L_*/4\). Its length is at most one, so its maximum is at least
\(\sqrt{3L_*/4}\), and in particular is at least
\(\gamma=\sqrt{L_*/2}\). Choose a maximum point \(\eta_0\) there.
For \(|\eta-\eta_0|\le h\), the derivative bound and (13) give
\[
 |J(\eta)|\ge |J(\eta_0)|-Mh\ge\gamma/2=j_*.
\]
The interval stays in \([\epsilon/2,1-\epsilon/2]\), hence away
from the rim and center. In the physical disk,
\(\rho=a\sqrt{1-\eta^2}\) gives
\(\rho|d\rho|=a^2\eta,d\eta\). Thus the complete annulus \(P\)
has area
\[
 2\pi a^2\int_{\eta_0-h}^{\eta_0+h}\eta d\eta
       =4\pi a^2\eta_0h,
\]
which proves (15). The translation phase has modulus one and is
retained throughout; it cannot remove this jump.

The trace-stability assertion is the triangle inequality:
\[
 |h_+-h_-|\ge|H_A^+-H_A^-|
                -|h_+-H_A^+|-|h_--H_A^-|\ge j_*/2.
\]
It assumes the two actual limiting traces have been supplied on the
same physical patch. It does not claim they follow from closeness
of obstacle walls alone.

For the filling estimate, the two analytic face charts from section 4
give uniform convergence
\(H_A(y\pm\delta d)\to H_A^\pm(y)\) for
\(y\in\overline P\). Choose \(\delta_0>0\) so both errors are at
most \(j_*/4\) for \(0<\delta<\delta_0\). The two height values then
differ by at least \(j_*/2\). For an \(H^1\) filling on the normal
cylinder, Fubini's Sobolev slicing property and the one-dimensional
fundamental theorem for almost every normal segment give
\[
 |v(y,\delta)-v(y,-\delta)|^2
 \le 2\delta\int_{-\delta}^{\delta}|\partial_dv(y,z)|^2dz.
\]
Integrating over \(P\) proves (16). Slicing follows, for example,
by approximating in \(H^1\) by smooth functions on this Lipschitz
annular cylinder and applying Fubini to the function and its normal
weak derivative. This bound concerns the attempted filling. No
claim about the actual edge-energy integral has been used.

Finally let \(V\) be a bounded open neighborhood of \(K\), and
suppose \(v\in H^1(V)\) equals \(H_A\) almost everywhere off \(K\).
The compact set \(\overline P\) is contained in \(V\), so some
normal cylinder about it lies in \(V\). On each of its open upper
and lower halves, \(v\) equals the respective smooth physical
branch from section 4. For almost every \(y\in P\), its normal
slice is a one-dimensional \(H^1\) function and therefore has a
continuous representative through zero. Equality almost everywhere
to the two smooth half-slices forces their one-sided limits to
equal that same representative's value. Hence
\(H_A^+(y)=H_A^-(y)\) for almost every \(y\in P\), contradicting
the pointwise bound \(|H_A^+-H_A^-|\ge j_*>0\).
This proves the asserted ambient nonextension.

## 7. Parameter and downstream boundaries

Every positive parameter is retained: \(q=ka>0\), \(t=qs>0\),
and arbitrary translation \(c\). Interior resonances do not affect
the outgoing flux or the fixed exterior inverse. No odd loading
may be assumed nonzero individually; (34)–(36) pay the existential
nonzero coefficient for every parameter. The constants are fixed
reference constants, not uniform as \(q\) or \(s\) degenerates.
At \(s=0\), the odd plane loading becomes zero; that zero-thickness
object is not an allowed obstacle here. At \(a=0\) the coordinate
family degenerates, and \(k=0\) is outside the original problem.

This proof assigns no ambient value on the rim. The analytic odd
jump has \(J(0)=0\) in the angular parameter, which is consistent
with the need to stay away from that rim when making physical face
charts. The nonextension is already forced on the fixed interior
annulus and needs no edge blow-up assertion. The longitude singularity
at the disk center is likewise avoided, without restricting any
allowed reference parameter.

The unverified zero-volume uniform-source theorem of the preceding
round is not used anywhere above. If that independent consumer is
later accepted at its stated scope, this theorem supplies its missing
actual reference non-\(H^1\) input for each exact axial oblate
spheroid. Exact ellipsoid uniqueness was already proved in C142;
that consequence would not be new exact-oblate uniqueness.

A new perturbed-oblate uniqueness family still requires production
of the actual same-\(p\) continuation on the requisite whole domain,
control of its two traces by a margin such as \(j_*/4\), the required
outer-wall/competitor access argument, and a complete permitted gate
for the combined theorem. Ordinary exterior convergence, coordinate
cut notation, or finite \(C^1\) wall closeness does not supply any
of those missing assertions. No arbitrary-incidence statement,
general CB theorem, or new physical counterexample is claimed.

<!-- END P.md -->

<!-- BEGIN RESULT.md -->
# Result and exact handoff

execution_backend: PHAROS. Worker stage11r2b, continuation round26.
Status: AUTHOR_UNVERIFIED complete exact-family certificate.
Native fact_submit calls: zero, as required by the current TASK.md.

For every fixed \(k>0,d\), original coefficient-one plane, center \(c\),
focal radius \(a>0\), and positive oblate shape \(s>0\) with axis parallel
to \(d\), S.md/P.md give a complete proof attempt that C142's actual
continuation \(H_A\) has no ambient \(H^1\) extension across the focal
disk. No allowed exceptional parameter remains in this author proof.
This is not a verifier verdict or a newly accepted fact.

The decisive mechanism is an actual value jump. With \(q=ka,t=qs\),
the two physical faces have angular coordinates \(+\eta\) and \(-\eta\).
Their full difference is

\[
 J(\eta)=-2e^{ikd\cdot c}\sum_{n\ {\rm odd}}
       b_n\,\frac{O_n(0)}{O_n(s)}\,S_n(\eta).
\]

The whole plane loading obeys
\(\sum_{n\ {\rm odd}}|b_n|^2=1-\sin(2t)/(2t)>0\).
Every outgoing radial factor is nonzero at zero and at the reference
wall, because its conserved flux is \(q>0\) and the radial equation
is regular at \(\xi=0\). Factorial loading and mode-uniform exponential
radial propagation pay convergence of the full series and every fixed
derivative up to each physical face. Parseval then precludes complete
cancellation. No particular low coefficient is presumed nonzero.

The theorem gives finite data-dependent constants and a fixed physical
annulus \(P\Subset K^\circ\), away from rim and center, with
\[
 |H_A^+-H_A^-|\ge j_*>0,\qquad
 \int_P|H_A^+-H_A^-|^2\ge |P|j_*^2.
\]
It also gives the explicit \(1/\delta\) lower bound
\(|P|j_*^2/(8\delta)\) for any \(H^1\) filling between the actual
values at heights \(\pm\delta\). This is not a claim of divergent
edge energy of the field on its deleted-disk domain. Equal traces
of an ambient \(H^1\) function already contradict the value jump.

The history/new-gap map is exact:

| Input or conclusion | Ownership and use here |
| --- | --- |
| Exact arbitrary-ellipsoid uniqueness, including oblate | Already C142; not reproved or reclaimed |
| Actual complete same-plane field off the disk | C142 Lemma 5.1 and endpoint 9.1, reused |
| Fixed exterior inverse and normalized derivative bound | C048 Appendix F and C142 Lemma 3.2, reused |
| Compressed angular coefficient estimates | C142 method; scalar normalization and complete real parity paid explicitly |
| Joint continuation to \(\xi=0\), actual opposite-face traces, full nonzero jump, fixed annulus | The independent application certificate proved in this packet |
| Zero-volume arbitrary-confined-body inverse/source budget | Previous GM030158f23ed65c17 remains unverified and unused as a predecessor |
| New perturbed-oblate full-fiber theorem | Not established |

The supplied quantitative stability is precisely this: if two traces
on the same closed patch differ from the reference traces by at most
\(j_*/4\) each, their jump is at least \(j_*/2\). Obtaining those
traces from the actual perturbed same-plane response, on the required
whole continuation domain, remains independent. An outer-wall and
competitor-access consumer is also still needed for a new family.
No ordinary \(C^1\) or finite-\(C^m\) analyticity neighborhood, arbitrary
incidence, or general-CB conclusion is asserted.

Route worth continuing: **yes**. The author proof closes the precise
missing exact-reference input identified by the preceding round. The
next useful action is an independently permitted review/integration of
this whole certificate with the previous source theorem, or a concrete
actual oblate continuation/trace-stability construction for perturbations.
The present task ends after native GM publication, exact readback, and
the mandatory timestamped worker report; it authorizes no such gate or
automatic next round.

<!-- END RESULT.md -->

<!-- BEGIN SOURCE_SCOPE.md -->
# Exact source scope and reuse record

execution_backend: PHAROS. AUTHOR_UNVERIFIED new packet.
This round does not submit any fact or treat a previous author packet
as an accepted predecessor. No project fact is needed as a mathematical
input: the exact reviewed C142 historical analytic inputs are stated
completely in P.md section 0 and the new argument is internal.

## Steering, recall, and exclusions

Read the current TASK.md at entry and again during proof development;
the author-only allocation and natural-stop boundary were unchanged.
Read the fixed PROBLEM.md, current expert_guidance/GUIDANCE.md including
the 3C+3U override and do-not-cite section, and both launch START_HERE
files. Old embedded Rethlas operational instructions are preserved as
history, not executed. The original \(k,d\), coefficient one, complete
response, dimension, model/account, and U-N share are retained.

Read own recent notes/events and the complete preceding
N_ZERO_VOLUME_CORE_UNIFORM_SOURCE/SOURCE_SCOPE.md. The prior uniform
source-budget proof GM030158f23ed65c17 is context only and is not a
premise. Neither it nor C043's existing mass/Mosco result is reproved.
Native gm_search and fact_search preceded proof development. Focused
searches on oblate, focal disk, jump, parity, and radial nonvanishing
returned the prior missing-input packet and broad existing source/
reference theorems; no exact duplicate certificate was identified.
Returned long unrelated statements were only screened, not counted
as whole-proof readings. The saved f0504 source was read only through
its initial definitions/front matter to confirm its separate scope;
it is not used as a predecessor.

A plan was published as GMcb89a4b09ca9b71b. No C-side physical
counterexample construction, prolate gate, or exceptional-X task was
duplicated. Skills read and used: query-memory, immediate-consequence
assessment, direct-proving, and search-math-results. No subagent was
created.

## Original C142 and its actual review

Read-only project repository:

    ../../materials/rethlas-history-20261021/repository.git

Fixed commit:

    f4788f132341cad3e94de5e98ab789add29b72bb

Original archive prefix:

    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_142/activations/20261015T170717Z/publication/archives/

Original candidate files:

    candidate_001/files/math/STATEMENT.md
    candidate_001/files/math/PROOF.md
    candidate_001/files/math/DOMAIN_AND_VISIBLE_WALL.md
    candidate_001/files/math/DEPENDENCIES.md

Actual terminal source records:

    accepted_main_001/files/math/ACCEPTANCE.json
    accepted_main_001/files/math/review_001/ACTUAL_RESPONSE.json

The existing own-directory copies of S/P/domain/acceptance/response were
copied unchanged into this packet's sources/C142/. DEPENDENCIES.md was
read directly from the fixed Git object and saved unchanged.

| File | SHA-256 |
| --- | --- |
| PROOF.md | f2bd1f7e81ae8fb9d6f92874ff57483c7970b658954c1bc376c48452fe281353 |
| STATEMENT.md | bf98fee39a4242e8e2352e5e486c748cbee6569f4871985d0522bcdb33adeaf5 |
| ACTUAL_RESPONSE.json | caaeee74e939d792e0c97ae413acca1abd048b4781c5aa02524981bed385c421 |
| DEPENDENCIES.md | 977980221e06325ec711612c50e2d3dfcfa71e262444b2299c2568cb8b55433f |

The first three bindings and dependency hash agree with the actual
ACCEPTANCE.json. Its genuine original run is
20261015T174455Z_bf98fee39a42, verdict correct, critical_errors=[],
gaps=[]. The candidate's frozen author header is not its terminal
status, and the old verdict is not a verdict on this new certificate.

Personal reading this round:

* Complete mathematical exact T_ell statement and its preserved
  appended historical instructions; the latter were not executed.
* Whole DOMAIN_AND_VISIBLE_WALL.md, DEPENDENCIES.md, ACCEPTANCE.json,
  and ACTUAL_RESPONSE.json.
* PROOF.md lines 1–435: coordinates, exact metric/operators, all-mode
  spectrum and parity estimates, original wall loading, actual outgoing
  radial construction/flux, full fixed-inverse foundation, normalized
  derivative and physical-source bounds, and the two-layer identity.
* PROOF.md lines 512–635: actual outgoing-germ monodromy, uniform
  radial propagation, and complete Lemma 5.1 actual-field identification.
* PROOF.md lines 925–1055: exact confocal energy law, accessible-wall
  closure, full oblate endpoint, and the explicit prolate comparison.
* A targeted text search on this one known original proof for oblate,
  focal/disk, parity, radial, Wronskian, continuation and predecessor
  locations.

The Green-kernel proof between lines 436–511, the intervening compact-cut
curve proof, and later sphere reconstruction were not freshly read in
full, and no such credit is claimed. None is re-proved or newly invoked
as a standalone theorem here. The complete already-reviewed actual
identification of Lemma 5.1 is reused.

No ambient \(H^1\) certificate or two-face jump was found in those
relevant C142 passages or in its complete actual review. The domain
record expressly assigns no disk value and warns that its cut need
not be the smallest singular set. This is a scoped history search,
not a claim of world novelty or of a defect in C142 uniqueness.

## Direct original predecessor: C048

C142 DEPENDENCIES D1 points to this exact source:

    commit 6a5d2a2dc566e78aaf92dfedae0cbd329ba58848
    research/SPRINT-10D-20260905/A01/independent_relay_001/continuation_048/phase038/native_phase_038/P.md

Saved unchanged as sources/C048/P.md. Its measured SHA-256 is

    869c071678c8ce33f99875e461de7b24f17574ce5de22fe1d0ce30b7237127dd

matching C142's dependency declaration. Read the whole Appendix F
(lines 3–43), the confocal proof sections 1–4 (47–132), and its complete
selected statement (172–197). The remaining cavity construction was
not reread. The Appendix supplies the fixed smooth-obstacle outgoing
inverse, including all frequencies, full flux and Rellich argument.
The confocal result is prolate with possible separated common material;
it is not an oblate disk nonextension theorem. Its statement expressly
does not supply a general uniform residual or full uniqueness result.
No separate fresh C048 review reading is claimed: its exact proof
and the actual C142 review of this dependency were read.

C140/C141's exact prolate results and C043's segment-capacity argument
were not imported to a positive-capacity disk. No unavailable original
predecessor is needed to justify a nonzero oblate loading or disk trace.

## Primary normalization check, with no imported asymptotic theorem

The targeted Matlas query asked for real oblate angular parity and
outgoing radial Wronskians at the focal disk. It returned four unrelated
theorem statements (1004.0016, 1910.02854, 2009.13967, 2204.03302).
None was used. A primary-reference fallback read the current NIST DLMF
Chapter 30 material at these exact pages:

* [30.2, differential equation](https://dlmf.nist.gov/30.2), especially
  30.2.1 and the sign convention for the real parameter.
* [30.3, eigenvalues](https://dlmf.nist.gov/30.3), definitions and 30.3.1.
* [30.4, angular functions](https://dlmf.nist.gov/30.4), 30.4.1 and
  30.4.3, normalization and parity.
* [30.14, oblate coordinates and separation](https://dlmf.nist.gov/30.14),
  the coordinate domain including disk/axes, and 30.14.7.
* [30.11, radial functions](https://dlmf.nist.gov/30.11), the definition
  domain, outgoing connection and 30.11.7 Wronskian.

These are public primary reference formulas by Chapter 30 author
H. Volkmer, accessed 2026-10-21 UTC. They are terminology/normalization
checks only. No edition-specific numerical asymptotic or theorem is
imported. In this packet's convention the DLMF angular parameter is
\(\gamma^2=-q^2\) and its \(m=0\) eigenvalue equals \(\Lambda_n\).
Its norm is \(2/(2n+1)\); ours is one. All these identities are checked
again from the actual C142 equations in P.md. In particular the actual
outgoing normalization and flux are derived from C142 and the real
radial ODE, without applying a real-argument DLMF Wronskian blindly
at an imaginary argument. No unknown spheroidal connection coefficient
enters the proof.

No external research paper or unproved external result is needed.
Accordingly there is no PDF download or external_refs gate submission.
The normalization check does not establish the new actual-field theorem;
its complete argument is P.md.

## Operations

Only own artifacts/local memory, the shared native stores via tools,
the exact authorized project sources, and the mandatory worker report
were accessed or written. No private sibling memory or another project
was read. No math computation, pharos compute, helper, verifier, new Goal,
root ledger edit, original-source modification, model/account change,
Git push, external publication, or third-party message occurred.
Document copying, hashing, syntax checks, and exact GM readback are
administrative checks, not numerical mathematical evidence.

All new proof statements remain AUTHOR_UNVERIFIED. The project fact
graph has not changed. The whole native proof_attempt and its exact
readback are preserved beside these documents.

<!-- END SOURCE_SCOPE.md -->

<!-- BEGIN SELF_AUDIT.md -->
# Author self-audit of the complete oblate nonextension certificate

execution_backend: PHAROS. This is author checking, not independent
verification. No fact_submit is authorized or performed.

## Mathematical checks

1. **Original physical normalization.** The axis is oriented by the
   already fixed \(d\); \(q=ka,t=qs\), and the translation phase is
   \(e^{ikd\cdot c}\). The reference semiaxes are
   \(a\sqrt{1+s^2},a\sqrt{1+s^2},as\). No extra illumination, amplitude,
   direction derivative, or free source is introduced.

2. **Actual field, all active modes.** The field is C142's complete
   identified field. Longitude orders different from zero vanish because
   the original axial plane is rotation invariant, not because of a
   finite approximation. In the active sector
   \(Y_n=S_n/\sqrt{2\pi}\), \(a_n^{C142}=\sqrt{2\pi}b_n\).
   Full-sphere degeneracies cause no loss: changing a joint basis does
   not change its projection, and the axisymmetric spectrum itself is
   simple. Every \(n\ge0\) remains in the actual series.

3. **Sign and shift in the radial ODE.** Direct substitution
   \(z=\sqrt{1+\xi^2}\) in the exact C142 equation gives
   \(((1+\xi^2)r')'+[q^2(1+\xi^2)-\Lambda_n]r=0\).
   The shift agrees with the angular potential \(q^2(1-\eta^2)\).
   The normalization at infinity remains \(e^{iq\xi}/\xi\).
   The flux transforms as \(z\xi R_z=(1+\xi^2)O_\xi\).

4. **All real-parameter parity.** A weighted-Wronskian proof gives
   simplicity in the smooth axisymmetric sector. Bounded real potential
   homotopy, continuous simple spectral projections, and commuting
   reflection preserve the Legendre parity \((-1)^n\), including all
   low modes. High-mode parity is not silently substituted for this
   full statement.

5. **No exceptional loading assumed away.** Individual \(b_n\) may be
   zero. The entire odd loading has norm
   \(B(t)=1-\sin(2t)/(2t)>0\) for every \(t>0\).
   The factorial tail gives a finite \(N\) before any coefficient is
   selected and guarantees positive odd mass among \(1,\ldots,N\).
   The theorem does not claim the first odd coefficient is always nonzero.

6. **No radial zero at the disk.** The ODE is regular at \(\xi=0\).
   Conserved flux \(q>0\) forces both \(O_n(0)\) and \(O_n'(0)\) nonzero
   there and \(O_n(s)\ne0\), at every mode. The bound
   \(|r_n(0)|^2\ge q^2/(|O_n(s)|^2|O_n'(0)|^2)\)
   follows directly from \(|\operatorname{Im}z|\le|z|\).
   It retains all interior resonant frequencies.

7. **Convergence is paid before taking traces.** The compressed
   angular resolvents give \(b_n=O(B^n/n!)\) and entire angular growth.
   The actual fixed-inverse initial derivative estimate and scaled
   radial state give \(r_n=O((n+1)H^n)\) on a common complex rectangle
   through zero. Normal summability and Cauchy estimates give every
   derivative on smaller products. Fixed-mode regularity alone is never
   used to justify summing the traces.

8. **Physical faces are different angular sheets.** Upper/lower faces
   of an interior disk point correspond to \((0,\eta)\) and \((0,-\eta)\).
   The local meridian Jacobian is
   \(a^2\eta^2/\sqrt{1-\eta^2}\ne0\) away from rim and center.
   Thus coordinate convergence yields actual smooth half-neighborhood
   traces, uniformly on the chosen closed physical annulus.

9. **Cancellation is excluded only after the full sum.** Parity gives
   the complete odd jump. Its squared norm is the nonnegative full
   Parseval sum \(4\sum_{\rm odd}|b_nr_n(0)|^2\). A finite set supplies
   a lower bound on this exact sum; it does not replace the field.

10. **Quantitative patch constants.** The upper bound
    \(\sum(n+1)^2T^n/n!=(T^2+3T+1)e^T\) is exact.
    The \(|\eta|\le2\) bound also bounds \(J'\) on \([0,1]\) by Cauchy.
    Endpoint deletion costs at most \(L_*/4\). The chosen center,
    width, and \(j_*=\sqrt{L_*/2}/2\) give a closed interval away from
    both endpoints. The physical area weight is \(a^2\eta\,d\eta\,d\phi\),
    so \(|P|=4\pi a^2\eta_0h\); no unweighted angular norm is called a
    disk-area norm.

11. **Ambient \(H^1\), not a derivative-jump surrogate.** The actual
    value traces differ by at least \(j_*\). One-dimensional Sobolev
    slices of any ambient \(H^1\) extension would be continuous across
    the disk and give equal traces almost everywhere. This contradicts
    the full positive-area jump. The supplementary filling-energy
    estimate is for attempted fillings, not the off-disk edge energy.

12. **Excluded degeneracies and incidence.** \(a>0,k>0,s>0\) are required.
    No uniform margin is claimed at their zero limits. The proof uses
    axial incidence; it is not asserted for tangential or arbitrary
    incidence. The focal rim and the center are excluded from the
    certificate's patch, not from the allowed family.

## History and scope checks

The original C142 statement/domain/used analytic sections and actual
review were read, and the exact directly cited C048 foundation was
recovered. No existing disk trace certificate was identified in that
scoped search. Old exact ellipsoid uniqueness and the full continuation
remain historical credit. The new claim is the disk-face nonextension
input, not a new exact-reference inverse-scattering uniqueness theorem.

No step uses GM030158f23ed65c17 as a verified source theorem. Any combined
application still needs its permitted whole gate. The conditional
\(j_*/4\) trace margin does not produce actual perturbed continuations,
give stable singular sets, or supply an outer-wall consumer.

The self-audit identifies no remaining internal gap in the written
argument. This is an author's assessment only. The packet remains
unverified, and no accepted predecessor or fact_id is manufactured.

## Record and operation checks

S.md/P.md math delimiters were checked after correcting document
escaping. Source SHA-256 values match the original C142 acceptance and
dependency declarations. The full five-document evidence, native
publication payload, readback, and exact equality check are retained.
No mathematical computation or external theorem was used to substitute
for the written proof. The mandatory round report is written before the
natural task stop.

<!-- END SELF_AUDIT.md -->
