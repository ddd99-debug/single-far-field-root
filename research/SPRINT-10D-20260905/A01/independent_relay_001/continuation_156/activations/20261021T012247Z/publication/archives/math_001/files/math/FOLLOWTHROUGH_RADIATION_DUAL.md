# C156 followthrough: the physical radiation dual at the same candidate

Author derivation, not independently verified. This document responds to
the coordinator's requests to continue the DIRECT Hankel attempt and to
check the same-candidate sphere and convergence issues. It supplements,
and does not change, the files bound by PRE_FOLLOWTHROUGH.sha256.
No new mechanism, complex defect, verifier or model role is introduced.

## FT.1. Exact objects, forcing, and the attempted nonzero argument

Use the original quartic geometry, normals, complete real orthonormal
shell eigenbasis \(\phi_1,\ldots,\phi_r\), and all rows \(B,c\) in
BLOCK_AND_FORCING.md. Write
\[
q_j=\partial_{\nu_D}\phi_j,\qquad q_j^\Sigma=\partial_{\nu_K}\phi_j,
\qquad h_j=S_\Gamma q_j|_D.
\]
There is no independent choice of either wall trace. Let \(B_N\) be the
same complete-degree full-column-rank block and
\[
z_0=(B_N^*B_N)^{-1}B_N^*c_N.
\]
We investigate the still undecided low-compatible branch \(B_Nz_0=c_N\).
This branch condition is not an extra hypothesis in a claim of exclusion.

Define actual physical quantities
\[
F_j(\theta)=\frac1{4\pi}\int_\Gamma
 q_j(y)e^{-ik\theta\cdot y}\,dS_y,\qquad
\mathcal A z=\sum_jz_jF_j,\quad F_z=\mathcal A z,
                                                        \tag{FT.1}
\]
\[
C_{ij}=\int_\Gamma q_i(x)(S_\Gamma q_j)(x)\,dS_x,\qquad
b_i(d)=\int_\Gamma q_i(x)e^{ikd\cdot x}\,dS_x.
                                                        \tag{FT.2}
\]
The weakly singular double integral defining \(C\) is integrable on the
smooth closed surface. All these integrals are bilinear; \(*\) always
denotes conjugate transpose or Hilbert adjoint. In particular
\[
b_i(d)=4\pi\overline{F_i(d)}.                              \tag{FT.3}
\]
The conjugation in this formula uses the reality of \(q_i\), not an
incorrect replacement of a bilinear test by a Hilbert test.

If \(\mathcal H\sum z_j\phi_j=p\), continuity up to \(\Gamma\) implies
\(Cz=b(d)\). Therefore the candidate-specific vector
\[
\delta_C(z_0,d)=Cz_0-b(d)
 =\left(\int_\Gamma q_i(h_{z_0}-p)\,dS\right)_{i=1}^r       \tag{FT.4}
\]
is a genuine necessary forcing test. It is not DC.9, an outer copy of a
Hankel row, or a functional of a freely chosen density.

The attempted argument was to exploit the outgoing imaginary part of
\(C\) to show either that \(b(d)\notin\operatorname{Ran}C\), or that its
real/imaginary compatibility forces a nonzero value of (FT.4). Sections
FT.2–FT.5 prove the exact limitation of the first assertion and test the
second at the same low-compatible candidate. Neither assertion is
silently assumed.

## FT.2. Radiation identity, with its full outgoing phase

Symmetry of \(\Phi_k(x-y)\) gives \(C^T=C\). The elementary spherical
integral, including its continuous value at \(x=y\), is
\[
\int_{S^2}e^{ik\theta\cdot(x-y)}\,d\theta
 =4\pi\frac{\sin(k|x-y|)}{k|x-y|}.
\]
For nonzero \(x-y\), align the polar axis with \(x-y\) and integrate
\(2\pi\int_{-1}^1e^{ik|x-y|t}\,dt\); the zero case follows by continuity.
Consequently
\[
\Im\Phi_k(x-y)=\frac{k}{16\pi^2}
 \int_{S^2}e^{ik\theta\cdot(x-y)}\,d\theta .
\]
Fubini applies to these bounded imaginary kernels. Since the \(q_j\)
are real, it gives the matrix identity
\[
C=R+ikG,\qquad R=R^T\in\mathbb R^{r\times r},\qquad
G=\mathcal A^*\mathcal A=G^T\in\mathbb R^{r\times r},
\qquad \frac{C-C^*}{2i}=kG.                               \tag{FT.5}
\]
The reality of \(G\) also follows directly from the real sinc kernel.
This is the outgoing, rather than static or real-part-only, pairing.

In a complete real orthonormal spherical-harmonic basis \(T_{na}\), put
\[
J_{na,j}=\int_\Gamma q_j(y)j_n(k|y|)T_{na}(\widehat y)\,dS_y,
\quad d_n=(2n-1)!!,\quad a_n=d_n/k^n,\quad\beta_n=k^{n+1}/d_n.
\]
Every \(J_{na,j}\) is real. The old negative-Hankel rows have the exact split
\[
B_n=A_n+i\beta_nJ_n,\qquad
(A_n)_{a,j}=-\beta_n\int_\Gamma q_jy_n(k|y|)T_{na}\,dS .
                                                        \tag{FT.6}
\]
The plane expansion on the bounded source surface is absolutely
convergent, so
\[
F_z(\theta)=\sum_{n=0}^\infty\sum_a(-i)^n(J_nz)_aT_{na}(\theta),
\qquad G=\sum_{n=0}^\infty J_n^TJ_n.                      \tag{FT.7}
\]
For example the power-series bound on \(j_n\) used in FT.7 below gives
factorial convergence for bounded \(k|y|\). Parseval then proves the
second equality. Thus (FT.5) keeps every \(n,a\), the \(j_n\) part of
every outgoing row, and its phase. No angular cutoff is imposed.

## FT.3. Exact kernel and range: the proposed annihilator does not exist

**Proposition FT-A.** For the complete original shell eigenspace,
\[
\ker C=\ker C^*=\ker\mathcal A,\qquad b(d)\in\operatorname{Ran}C
\quad\hbox{for every }d\in S^2.                           \tag{FT.8}
\]
This statement includes singular \(C\), all multiplicities, and every
direction. It asserts solvability of the compressed equations only.

**Proof.** If \(Cz=0\), (FT.5) gives
\(0=\Im(z^*Cz)=k\|\mathcal A z\|_2^2\), so \(\mathcal A z=0\).
If \(C^*z=0\), the same argument with the negative imaginary part of
\(C^*\) gives \(\mathcal A z=0\).

Conversely, if \(\mathcal A z=0\), the outgoing single layer
\(u=S_\Gamma\sum z_jq_j\) has zero far field. The full-mode exterior
Rellich theorem and connected-exterior unique continuation make \(u=0\)
outside \(D\). Continuity gives its zero value on \(\Gamma\); hence
\(Cz=0\). Also \(Gz=\mathcal A^*\mathcal A z=0\), and
\(C^*z=Cz-2ikGz=0\). This proves the three kernel equalities, without
discarding possible nonradiating combinations.

If \(w\in\ker C^*\), then \(F_w\) vanishes in \(L^2(S^2)\).
It is continuous (indeed analytic), and therefore \(F_w(d)=0\).
By the exact forcing conjugation (FT.3),
\[
w^*b(d)=4\pi\overline{\sum_jw_jF_j(d)}
       =4\pi\overline{F_w(d)}=0.
\]
Finite-dimensional range/kernel orthogonality now gives
\(b(d)\in(\ker C^*)^\perp=\operatorname{Ran}C\). QED.

This proves that any left-null dual vector of \(C\) annihilates the
prescribed plane forcing as well. It is a strict failure theorem for
that proposed elimination. It is not a failure theorem for all Hankel
tests, and it does not say that the fixed \(z_0\) solves \(Cz=b\).
Equivalently the complete real system
\[
\begin{pmatrix}R&-kG\\kG&R\end{pmatrix}
\binom{\Re z}{\Im z}=\binom{\Re b}{\Im b}
                                                        \tag{FT.9}
\]
is always consistent; real/imaginary splitting creates no range
obstruction that was absent in (FT.8).

For clarity about singularity, \(\ker\mathcal A\) has a physical
description: it is isomorphic, by restriction to the shell, to the
Dirichlet eigenspace on \(K\) at \(k^2\) whose members also vanish on
\(\Gamma\). Indeed for \(z\in\ker\mathcal A\), the paired-layer identity
and exterior zero of \(S_\Gamma q_z\) show that
\(v=S_\Sigma q^\Sigma_z\) equals \(h_z\) in \(D\), equals \(\phi_z\) in
the shell, and has zero boundary value on \(\Sigma\). It is a homogeneous
smooth solution throughout \(K\), vanishes on \(\Gamma\), and belongs
to that eigenspace. Conversely a \(K\)-Dirichlet eigenfunction vanishing
on \(\Gamma\) has an inner single layer equal to it in \(D\) and zero
outside \(D\), by the two-term Green formula with its zero boundary
value. Its shell restriction is in \(E\) and has zero far field.
Restriction is injective by unique continuation. This also explains
why one may not assume \(C\) invertible merely from injectivity of
\(\mathcal H\).

## FT.4. Both correlated walls and the exact same-candidate scalar

For each column let \(v_j=S_\Sigma q_j^\Sigma\), the already paid
real-\(K\) continuation of \(h_j\). Green's identity for \(\phi_i,v_j\)
on the shell, with normals \(-\nu_D,\nu_K\), gives
\[
\int_\Gamma q_i v_j=\int_\Sigma q_i^\Sigma v_j.
\]
At the walls the paired-layer identity makes \(v_j=S_\Gamma q_j\)
on \(\Gamma\) and \(v_j=S_\Sigma q_j^\Sigma\) on \(\Sigma\). Thus
\[
C_{ij}=\int_\Sigma q_i^\Sigma S_\Sigma q_j^\Sigma,\qquad
b_i=\int_\Sigma q_i^\Sigma p.                            \tag{FT.10}
\]
The same Green identity with \(p\), regular spherical waves, and the
negative-Hankel tests gives, respectively,
\[
b^\Gamma=b^\Sigma,\qquad J^\Gamma=J^\Sigma,\qquad
B^\Gamma=B^\Sigma.                                       \tag{FT.11}
\]
The negative tests are smooth on the closed shell: their center is in
\(D\), not in the integration region. The paired exterior identity
also gives \(F^\Gamma=F^\Sigma\). All these are equalities of matrices
from the same eigenbasis; none supplies independent outer coefficients.

The imaginary part of the candidate-specific scalar residual is
\[
\Im[z_0^*\delta_C(z_0,d)]
 = k\|F_{z_0}\|_{L^2(S^2)}^2+4\pi\Im F_{z_0}(d)
 =:\mathcal O(z_0,d).                                    \tag{FT.12}
\]
Here \(z_0^*b=4\pi\overline{F_{z_0}(d)}\). The second term can have
either sign. No sign estimate for (FT.12) at the original quartic
candidate has been established.

There is an exact way to see why radiation positivity alone cannot
repair this sign issue. Set \(V=(\ker\mathcal A)^\perp\). The matrix
\(C\) maps \(V\) bijectively onto \(V\), by FT-A; denote the restriction
by \(C_V\). Define the finite-rank operator on \(L^2(S^2)\)
\[
T=\mathcal A|_V\,C_V^{-1}(\mathcal A|_V)^* .
\]
All maps here are actual physical trace maps. Using (FT.5),
\[
C_V^{-1}-C_V^{-*}=-2ik C_V^{-*}G|_V C_V^{-1},\qquad
T-T^*=-2ikT^*T.
\]
Hence \(I-2ikT\) is unitary. To see surjectivity as well as isometry,
it is the identity on the orthogonal complement of
\(\operatorname{Ran}\mathcal A\) and acts as an isometry on that finite
dimensional invariant space. For each \(d\), the actual solution
\(z_C=C_V^{-1}b(d)\in V\) of the compressed system satisfies
\(\mathcal O(z_C,d)=0\). This assertion is also immediate from (FT.12)
and requires no use of a Dirac delta as an \(L^2\) input.

It is not claimed that \(z_C=z_0\). The possible difference is precisely
what the unchanged low Hankel block and subsequent rows must test.
If \(B_Nz_0=c_N\), any left-null row \((\alpha^*,\beta^*)\) of
\(\binom{B_N}{C}\) has
\[
\alpha^*c_N+\beta^*b=-\beta^*\delta_C(z_0,d).               \tag{FT.13}
\]
This follows by multiplying its column annihilation by \(z_0\).
Thus the augmented dual does not remove the need to establish a
nonzero correlated value at this very candidate.

## FT.5. Hostile calibration at the same low-compatible coefficient

This is the coordinator's specified calibration of the proposed test,
not a new physical exclusion for the quartic or a new sphere result.
Let the spherical shell have \(0<a<b\), \(k=\pi/(b-a)\), and
\[
L=\sqrt{2\pi(b-a)},\qquad
\phi(r)=\frac{\sin(k(r-a))}{Lr}.
\]
It is normalized in \(L^2\) of the three-dimensional shell and positive
in its interior. The full eigenspace at \(k^2\) is one-dimensional:
for \(g=r u\), the radial Dirichlet Poincare inequality has lower bound
\(\pi^2/(b-a)^2\); the angular energy
\(\int r^{-2}|\nabla_{S^2}g|^2\) is nonnegative and is zero only in
degree zero. Equality in the radial inequality gives just the stated
sine. Thus no higher degree or accidental multiplicity is omitted.

The normals out of both balls point radially outward, and
\[
q_\Gamma=\frac{k}{La},\qquad q_\Sigma=-\frac{k}{Lb},\qquad
h(r)=\frac{k e^{ika}}L j_0(kr).
\]
The same \(B_0\) and coefficient-one plane forcing give
\[
B_{00}=\frac{\sqrt{4\pi}\,k e^{ika}}L\ne0,\qquad
c_{00}=\sqrt{4\pi},\qquad z_0=\frac{Le^{-ika}}k.
                                                        \tag{FT.14}
\]
Consequently \(h_{z_0}=j_0(kr)\), exactly the angular average of the
original plane, not the plane itself. Direct integration gives
\[
C=\frac{4\pi k e^{ika}\sin(ka)}{L^2},\quad
b(d)=\frac{4\pi\sin(ka)}L,\quad
F_{z_0}(\theta)=\frac{e^{-ika}\sin(ka)}k.                  \tag{FT.15}
\]
These formulas imply \(Cz_0=b(d)\) and \(\mathcal O(z_0,d)=0\) exactly
for every direction. They include the degenerate case \(j_0(ka)=0\):
then \(\sin(ka)=0\), \(C=b=F_{z_0}=0\), but \(B_{00}\ne0\) still.
This is the nonradiating kernel allowed by FT-A.

A nonsingular exact choice is \(k=1,a=\pi/4,b=5\pi/4\).
Then \(L=\sqrt2\pi\), and
\[
B_{00}=(1+i)/\sqrt\pi,\quad z_0=\pi(1-i),\quad
C=(1+i)/\pi\ne0,\quad b=2,\quad F_{z_0}=(1-i)/2.
                                                        \tag{FT.16}
\]
Here \(Cz_0=2\) and
\(k\|F_{z_0}\|^2+4\pi\Im F_{z_0}(d)=2\pi-2\pi=0\).
For every \(n\ge1\), however, the full degree-\(n\) block \(B_n=0\),
whereas
\[
\|c_n\|=\sqrt{4\pi(2n+1)}\,k^n/(2n-1)!!>0.
\]
Thus the compressed equations and their radiation sign identity can
vanish at the same unique low-compatible candidate while an appended
physical Hankel block has a strict defect. This refutes sufficiency of
the compressed test. It supplies no value, zero or nonzero, of the
quartic \(\delta_C(z_0,d)\).

## FT.6. Convergence obstacle and the precisely restricted valid expansion

**Rejected boundary argument.** The addition series for
\(S_\Gamma q_j\) centered at zero is directly valid only for
\(|x|<\min_\Gamma|y|=\rho r_*\). A nonspherical \(\Gamma\) contains points
with larger radius. Real analyticity in \(D\) does not justify integrating
that centered series termwise over all of \(\Gamma\). Such an argument
would leave the boundary formula below unproved. It is not used.

There is a valid restricted derivation from the already paid *outer*
representation. Set
\[
r_*=\sqrt{(\sqrt5-1)/2},\quad
R=R_{\max}=\sqrt{(\sqrt{21}-3)/2},\quad s_0=\rho R,\quad
\tau=s_0/r_* .
\]
For this paragraph through FT.7 impose solely the explicit
representation-domain condition
\[
\rho R<r_*.                                               \tag{FT.17}
\]
It is not a physical exclusion hypothesis. All of \(\Gamma\) now lies
strictly inside the real centered ball of radius \(r_*\), while every
source point of \(\Sigma\) has radius at least \(r_*\).
Apply the uniformly convergent addition theorem to
\(S_\Sigma q^\Sigma_z\), whose equality to \(h_z\) in \(D\) and on
\(\Gamma\) follows from the full paired-layer identity. Its coefficients
are \(B^\Sigma_nz=B^\Gamma_nz\), by (FT.11). This proves, with uniform
convergence on \(\Gamma\),
\[
h_z-p=\sum_{n=0}^\infty a_n j_n(k|x|)
 \sum_a(B_nz-c_n)_a T_{na}(\widehat x)
 \quad (x\in\Gamma).                                    \tag{FT.18}
\]
Integrating this now justified series against the actual \(q_i\) gives
\[
\delta_C(z_0,d)=\sum_{n=0}^\infty
 a_nJ_n^T(B_nz_0-c_n)
=\sum_{n>N}a_nJ_n^T(B_nz_0-c_n)                          \tag{FT.19}
\]
on the low-compatible branch. The transpose in (FT.19) is bilinear,
not an adjoint; \(J_n\) is real. Both the regular and negative-Hankel
parts of the actual sources remain present. This is a different
correlated quantity from DC.9, with fixed, physical matrix weights.

For \(\rho R\ge r_*\), no assertion (FT.18) or (FT.19) on the whole
wall is made. The boundary integral (FT.4), FT-A, and FT.10–FT.16
remain valid for all original \(0<\rho<1\). A strict-inner-sphere
pairing would be a different functional, and has not been substituted
for \(C\). No unpaid complex continuation or continuation norm is
hidden in (FT.17).

## FT.7. An actual finite dual row and its complete tail

Under (FT.17), define for \(M>N\)
\[
D_{N,M}=\sum_{n=N+1}^M a_nJ_n^T B_n,\qquad
f_{N,M}=\sum_{n=N+1}^M a_nJ_n^T c_n .
                                                        \tag{FT.20}
\]
This is an explicitly weighted finite set of the original physical
rows, with no freely loaded moments. Put
\(Q=(\sum_i\|q_i\|_{L^1(\Gamma)}^2)^{1/2}\) and
\(Q_\Sigma(z_0)=\|q^\Sigma_{z_0}\|_{L^1(\Sigma)}\).
These are finite, actual trace norms of the same complete block.

For real \(t\ge0\), the full power series yields
\[
|j_n(t)|\le\frac{t^n}{(2n+1)!!}
 \exp\!\left(\frac{t^2}{2(2n+3)}\right)
\le\frac{t^n}{(2n+1)!!}e^{t^2/6}.
                                                        \tag{FT.21}
\]
Indeed after its leading term the \(p\)-th absolute coefficient
is at most \(t^{2p}/[2^pp!(2n+3)^p]\).
The normalized outgoing finite polynomial is
\[
H_n(t)=e^{it}\sum_{s=0}^n(-i)^s a_{ns}t^s,\quad
a_{ns}=\frac{2^s n!(2n-s)!}{s!(n-s)!(2n)!}\le\frac1{s!}.
\]
The inequality follows by writing its factor apart from \(1/s!\)
as \(\prod_{j=0}^{s-1}2(n-j)/(2n-j)\le1\); for \(n=0\) use the empty
product. Hence \(|H_n(t)|\le e^t\). No outgoing \(j_n\) phase was
deleted to obtain this bound.

The complete harmonic addition inequality
\(\sum_a|T_{na}(\widehat x)T_{na}(\widehat y)|
\le(2n+1)/(4\pi)\) follows by Cauchy--Schwarz and the addition
formula. Combining it with (FT.21), for \(x\in\Gamma,y\in\Sigma\),
the sum of absolute values of the degree-\(n\) terms of the outgoing
kernel is at most
\[
\frac{e^{(ks_0)^2/6+kR}}{4\pi r_*}\tau^n .
\]
Therefore its full omitted tail, uniformly in both surfaces, is at most
\[
K_M=\frac{e^{(ks_0)^2/6+kR}}{4\pi r_*}
       \frac{\tau^{M+1}}{1-\tau}.                        \tag{FT.22}
\]
For the plane, Cauchy--Schwarz on all harmonics bounds the absolute
degree-\(n\) contribution by
\(e^{(ks_0)^2/6}(ks_0)^n/(2n-1)!!\).
If \(ks_0<2M+3\), its full tail is bounded by
\[
P_M=e^{(ks_0)^2/6}
 \frac{(ks_0)^{M+1}}{(2M+1)!!}
 \frac1{1-ks_0/(2M+3)} .                                \tag{FT.23}
\]
The consecutive ratios in this positive tail are
\(ks_0/(2n+1)\), starting at \(n=M+1\).
Integrating the two uniform field tails against \(q_i\) proves
\[
\|\delta_C(z_0,d)-(D_{N,M}z_0-f_{N,M})\|_2
\le Q\{Q_\Sigma(z_0)K_M+P_M\}.                           \tag{FT.24}
\]
This pays all surface integration and norm factors in this restricted
domain. It does not estimate a signed value of the left-hand side
away from zero. In particular a bound from above, even tending to zero,
is not the requested nonzero certificate.

If a strictly positive lower bound for the actual
\(\|\delta_C(z_0,d)\|\) were established and exceeded the right side
of (FT.24), then this *particular* finite dual row would certify an
appended physical residual. Such a lower bound has not been established,
and is not inserted as an assumption of any claimed exclusion.

## FT.8. Exact remaining correlation and outcome of the attempt

The radiation-only left-null elimination fails by the proved
\(b(d)\in\operatorname{Ran}C\), for the original quartic itself.
The same-candidate scalar has the exact, unsigned value (FT.12).
The calibration proves that neither compatibility nor the optical
identity is sufficient for full plane matching, even at a unique
low-compatible candidate. It does not prove the quartic value zero.

In the valid domain (FT.17), the precise unpaid vector is
\[
\boxed{\ \sum_{n>N}\frac{(2n-1)!!}{k^n}
 J_n^T(B_nz_0-c_n)\ } .                                  \tag{FT.25}
\]
It is a correlation between the regular \(j_n\) moments and the
negative-Hankel mismatches of the same two-wall eigenfield.
There is no sign in this bilinear sum. Radiation positivity measures
\(\sum_n\|J_nz_0\|^2\); it neither lower-bounds (FT.25) nor prevents its
cancellation against the plane term. Globally the same unpaid vector
is the boundary integral (FT.4). Showing this compressed vector zero
would still leave all uncompressed residuals to test.

No original surviving complete block has been computed or eliminated.
No new quartic physical parameter region, strict nonzero certificate,
or complex \(J\) is obtained. This is a concrete forcing-sensitive
attempt with an exact annihilator failure and a properly limited finite
row/tail construction. It does not assert that A156 is impossible.

The one first open arrow for the main target is unchanged:
derive from the original complete block and coefficient-one plane
data a finite actual residual \(B_{(N,M]}z_0-c_{(N,M]}\ne0\)
(or establish low-block incompatibility), throughout an explicitly
claimed surviving original range. Nonzero is not a hypothesis.

## FT.9. Dependencies and reproduction

The carrying analytic inputs are the full-mode exterior uniqueness,
layer traces/jumps, shell Cauchy uniqueness, Green formula and complete
spherical addition expansion in the fully read repaired C155 and C152
proofs, plus PHYSICAL_EQUIVALENCE.md. The spherical average, matrix
kernel argument, conjugation, tail estimates, and calibration constants
are derived above. Formula conventions can be checked in the primary
[NIST DLMF spherical Bessel formulas](https://dlmf.nist.gov/10.49),
[power series](https://dlmf.nist.gov/10.53), and
[spherical harmonics](https://dlmf.nist.gov/14.30).
No newly retrieved paper theorem is used as a black box.

Reproduce by checking FT.5 from the sphere integral; FT-A by both
kernel inclusions and the conjugated forcing; FT.10 by shell Green;
FT.14–FT.16 by the constant-density sphere addition formula; and
FT.18 only via the outer representation under FT.17.
The finite exact algebra checks are in scripts/exact_checks.py and
logs/exact_checks.log. They do not independently verify the analytic
proof or prove A156.
