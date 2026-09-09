# Global Cauchy realization and an exact plane obstruction for the canonical analytic shell

RH_MODE = RETHLAS_ONLY. This is a fresh author-side mathematical packet for
`relay001/continuation_010`. It is not a proof of either original alternative.
The analytic-shell theorem used below is stated and proved in
`analytic_gauge.md`; its verification is a separate controller task.

## Definitions and dependency boundary

Work first at frequency one. Write
\(h_l=j_l+i y_l\), \(D_l=(2l-1)!!\), and \(E_l=(2l+1)!!\), with
\((-1)!!=1\). Use a real orthonormal spherical-harmonic basis. In degree
zero take \(Y_{00}=1/\sqrt{4\pi}\); in degree one take
\(Y_i=s\theta_i\), \(s=\sqrt{3/(4\pi)}\), \(i=x,y,z\).
Complex fields have complex coefficients in this real basis.

Let \(D_a\Subset D_b\) be positive radial balls with smooth boundaries,
and let \(\Omega=D_b\setminus\overline{D_a}\) be their connected shell.
Choose a fixed sphere \(S_\rho\) and a spherical collar about it contained
in \(\Omega\). Let \(U\in C^\infty(\overline\Omega;\mathbb C)\) solve
\((\Delta+1)U=0\) and vanish on both boundaries. No global continuation of
\(U\) is assumed.

For \(r\) in the collar define
\(u_{lm}(r)=\int_{S^2}U(r\theta)Y_{lm}(\theta)\,d\theta\). Define
\[
 A_{lm}=\rho^2\{y_l'(\rho)u_{lm}(\rho)-y_l(\rho)u'_{lm}(\rho)\},
\quad
 B_{lm}=\rho^2\{j_l(\rho)u'_{lm}(\rho)-j_l'(\rho)u_{lm}(\rho)\},
\tag{1}
\]
and the **incoming regular coefficient**
\[
 Z_{lm}=A_{lm}+iB_{lm}
       ={\rho^2\over i}\{h_l'(\rho)u_{lm}(\rho)-h_l(\rho)u'_{lm}(\rho)\}.
\tag{2}
\]
The adjective incoming here refers to the coefficient of the entire
regular field in an incident-plus-outgoing split; the coefficient of
\(h_l^{(2)}\) in the total field is \(Z_{lm}/2\).
In particular \(A\), the TOTAL-field regular coefficient fixed by the
analytic gauge, is different from \(Z\).

Only elementary spherical harmonic facts, the radial ODE, and the
analytic frame established in the companion packet enter the proofs
below. For primary-source context we downloaded and read Stefanov,
*Scattering and Inverse Scattering in Rn*, updated 29 March 2023,
Chapter V, Section 1 and the complete proof of its Theorem 1.1,
and Chapter II, Section 1.6--1.7. Our conventions use \(j_l,y_l,h_l\)
directly, without relying on the extra normalization symbol in the notes.
The exact imported radial identity, also checked in NIST DLMF, is
\[
 j_l(r)y_l'(r)-j_l'(r)y_l(r)=r^{-2},\qquad l\geq0,
\quad r>0.\tag{3}
\]
Its `paper_id` is `NIST_DLMF`, `theorem_id` is `10.50.1`, and no arXiv
identifier applies. It follows directly by differentiating the
Wronskian with the radial ODE and evaluating the leading sine/cosine
terms. Source: https://dlmf.nist.gov/10.50.E1 . No global-extension theorem
is imported from a search result.

# lemma lem:exact_cauchy_coefficients

## statement

In the collar the harmonic coefficients of \(U\) are
\(A_{lm}j_l(r)+B_{lm}y_l(r)\), with (1); (1)--(2) are independent of
the choice of sphere within that collar. The same coefficient is obtained
along any connected spherical subannulus where the solution exists.
If \(U=I+S\), where \(I\) is globally smooth Helmholtz and \(S\) is
outgoing in the exterior of \(D_a\), the coefficients of \(I\) are
exactly \(Z_{lm}\).

## proof

Projection of the PDE gives
\(u''+2u'/r+(1-l(l+1)/r^2)u=0\). The Wronskian (3) makes its two
fundamental solutions \(j_l,y_l\) independent, and the inverse of its
two-by-two Cauchy matrix is (1). This proves independence of \(r\).
If an entire \(I\) exists, smoothness at zero removes its \(y_l\) term;
the outgoing condition removes the incoming Hankel term of \(S\), one
harmonic at a time. Write those coefficients as \(zj_l\) and \(dh_l\).
Then \(A=z+d\), \(B=id\), so \(z=A+iB\) and \(d=-iB\).
Equation (2) follows by substituting \(h_l=j_l+iy_l\). The harmonic
expansions converge in smooth norms on compact subannuli, by the smooth
angular spectral expansion and interior regularity. This proves the
claim with the indicated normalization and sign.

# lemma lem:whole_space_coefficient_criterion

## statement

A coefficient sequence \(z_{lm}\) gives a globally smooth Helmholtz
field \(I=\sum z_{lm}j_l(r)Y_{lm}(\theta)\) on \(\mathbb R^3\) if and
only if
\[
 \forall L>0:\quad
 \sup_{l,m} L^l {|z_{lm}|\over E_l}<\infty.
 \tag{4}
\]
Such a field also extends holomorphically to all of \(\mathbb C^3\).
Equivalently, for \(l\to\infty\),
\[
 \limsup_l\left(\max_m {|z_{lm}|\over E_l}\right)^{1/l}=0.
 \tag{5}
\]
All degrees and their full multiplicities are included.

## proof

The power series obtained by substituting in the radial equation is
\[
 j_l(r)={r^l\over E_l}
 \sum_{q\geq0}{(-r^2/4)^q\over q!(l+3/2)_q}.
 \tag{6}
\]
The absolute value of the sum is at most
\(\exp(|r|^2/[4(l+3/2)])\). For a fixed real positive radius it tends
to one as \(l\to\infty\), uniformly on bounded sets of radii, since
the same exponential estimate bounds its difference from one. Thus
\(j_l(r)\geq r^l/(2E_l)\) for all sufficiently large \(l\).
If \(I\) is global, orthogonal projection at any fixed radius gives
\(|z_{lm}j_l(r)|\leq\|I(r\cdot)\|_{L^2(S^2)}\), uniformly over \(m\).
Choose \(r> L\) and absorb the finitely many remaining degrees; this
proves (4).

Conversely, let \(H_{lm}(x)=r^lY_{lm}(\theta)\) be the homogeneous
harmonic polynomial. The solid-wave formula is
\[
 j_l(r)Y_{lm}(\theta)=H_{lm}(x)
 \sum_{q\geq0}{(-1)^q(x\cdot x)^q\over
          2^q q!(2l+2q+1)!!}.\tag{7}
\]
It has no singularity at the origin or on the complex null cone.
The addition identity bounds \(\|Y_{lm}\|_\infty\) on the real sphere
by \(\sqrt{(2l+1)/(4\pi)}\), uniformly over \(m\). On every complex
ball \(|x|\leq R\), the polynomial bound
\[
 |H_{lm}(x)|\leq C_R^l(1+l)^C
 \tag{8}
\]
holds uniformly over \(m\). For an elementary justification, bound the
homogeneous polynomial first on a real cube inside the unit ball, expand
it in the three tensor Chebyshev bases on that cube, and use their
coefficient integrals. Each coefficient is at most eight times its real
supremum. There are at most \((l+1)^3\) terms, total degree at most \(l\),
and the Chebyshev recurrence bounds their values on a fixed complex cube
by a fixed constant to that total degree. This proves (8).
The remaining series in (7) is at most
\(E_l^{-1}\exp(C_R/(2(2l+3)))\). Condition (4), with an arbitrarily
large \(L\), now gives normal convergence on every complex compact,
including the \(2l+1\) harmonics at each degree. Cauchy estimates on a
slightly larger compact give convergence of every derivative. The
series solves the PDE termwise. The equivalence of (4) and (5) follows
from the root test, with finitely many degrees absorbed in a constant.

# theorem thm:specific_global_cauchy_reduction

## statement

For the shell and field in the definitions, the following are equivalent:

1. There exist a globally smooth Helmholtz incident field \(I\) and an
   outgoing field \(S\) on \(G_{D_a}\), smooth to the inner boundary,
   such that \(U=I+S\) in the shell.
2. The particular coefficients \(Z_{lm}\) computed from \(U\) by (2)
   satisfy (4), or equivalently (5).

If these conditions hold, the split is unique and the two radial balls
have exactly the same scattered far field for that entire incident field.
This conclusion is an auxiliary-illumination conclusion: it is an
original-target solution only when \(I\) is the exact prescribed plane.

## proof

Necessity follows from the two preceding lemmas. For sufficiency use
(4) to construct \(I=\sum Z_{lm}j_lY_{lm}\) globally. For \(r>\rho\)
set \(S=\sum(-iB_{lm})h_l(r)Y_{lm}\). We verify its convergence and
radiation, rather than assume that a formal Hankel sum is outgoing.

The smooth traces \(u(\rho),u'(\rho)\) have harmonic coefficients bounded
by \(C_N(1+l)^{-N}\) for every \(N\). Formula (6) and its derivative
give
\[
 |B_{lm}|\leq C_N{\rho^{l+1}\over E_l}(1+l)^{-N}.
 \tag{9}
\]
Powers of \(l\) from differentiation have been absorbed by changing
\(N\). The finite Hankel formula is
\[
 h_l(r)={(-i)^{l+1}e^{ir}\over r}
 \sum_{q=0}^l {i^q(l+q)!\over q!(l-q)!(2r)^q}.
 \tag{10}
\]
It follows inductively from \(h_0=-ie^{ir}/r\),
\(h_1=-e^{ir}(1+i/r)/r\) and the three-term recurrence. Reversing the
sum gives
\[
 {ir^{l+1}h_l(r)\over D_l}
  =e^{ir}\sum_{q=0}^l{(-ir)^q\over q!}
     \prod_{j=0}^{q-1}{2(l-j)\over2l-j}.\tag{11}
\]
Every product in (11) lies in \((0,1]\). Thus on fixed real compact
annuli \(|h_l(r)|\leq e^{r}D_lr^{-l-1}\); fixed derivatives cost only
polynomial factors and fixed radial constants. Equations (9)--(11),
with \(D_l/E_l=(2l+1)^{-1}\), give smooth convergence on \(r>\rho\).

For a uniform radiation estimate, fix \(R>\rho\). The sum of the
absolute values of the finite polynomial in (10), evaluated at \(r=R\),
is at most \(e^R D_l R^{-l}\), by the same reversal. For every \(r\geq R\)
its positive terms only decrease. Differentiating each
\(e^{ir}r^{-q-1}\) term therefore gives
\[
 |h_l(r)|\leq e^R D_lR^{-l}/r,\qquad
 |r(\partial_r-i)h_l(r)|\leq (l+1)e^R D_lR^{-l}/r.
 \tag{12}
\]
After multiplication by \(B_{lm}\), the series in (12) is summable,
including multiplicity and angular suprema, because \(\rho/R<1\).
It proves the uniform Sommerfeld condition. It also proves a smooth
far-field expansion with coefficient \((-iB_{lm})(-i)^{l+1}\), by
dominated convergence. No nonuniform interchange of high degree with
large radius has been made.

In the spherical collar, \(I+S=U\) coefficient by coefficient. Define
\(S=U-I\) throughout the shell. It agrees with the previous definition
on their connected overlap by unique continuation. The overlap is
connected for positive radial balls. The union of the shell and
\(\{r>\rho\}\) is \(G_{D_a}\), because the entire sphere \(S_\rho\)
lies between the two radial boundaries. This constructs the required
global outgoing field and its smooth inner trace. On both boundaries,
\(I+S=0\). Restriction to the exterior of \(D_b\) is therefore the
same outgoing scattered solution as restriction to the exterior of
\(D_a\), by exterior Dirichlet uniqueness.

For completeness, that uniqueness follows by integrating the imaginary
part of Green's identity on the truncated exterior, using zero inner
Dirichlet data, and then the outgoing expansion (12). The far-field
norm must vanish, so all outgoing spherical coefficients vanish.
Unique continuation in the connected exterior proves the solution is
zero. For uniqueness of the split itself, its incoming coefficients
must equal (2); hence the entire fields agree by (7), and so do the
outgoing fields. This finishes the construction and all geometry checks.

## Application to the actual canonical analytic family

Let \(U_t\) be the family in `analytic_gauge.md`, with the actual fixed
seed, cubic outer graph, five inner quadratic corrections, and every
canonical Taylor coefficient retained. Choose one sphere and collar
within the fixed middle annulus used there. Its Cauchy data, and hence
each \(Z_{lm}(t)\), are real analytic in \(t\). They have the exact
Taylor coefficients of the canonical incidences:
\[
 I_0=j_1(r)(\theta_x+i\theta_y),\quad I_1=p-I_0,
 \qquad I_n=v_n\ (n\geq2).\tag{13}
\]
This follows because coefficient extraction is a continuous functional
on the fixed-sphere Cauchy data and the canonical coefficientwise split
is \((\alpha+i\beta)j-i\beta h\). It does not follow from the regular
degree-one gauge alone.

The construction supplies uniform smooth Cauchy bounds for \(t\) in
any sufficiently small compact parameter interval. From (1), (6),
(10)--(11), and the derivative recurrences, those give
\[
 \max_m {|Z_{lm}(t)|\over E_l}
       \leq C_N\rho^{-l}(1+l)^{-N}\quad\hbox{for every }N.
 \tag{14}
\]
For example \(|y_l'|\leq C(l+1)D_l\rho^{-l-2}\), while
\(|y_l|\leq CD_l\rho^{-l-1}\); substitution in (1) and
\(D_l/E_l=(2l+1)^{-1}\) proves the asserted powers.

Complexifying \(t\) on a smaller analytic disk also bounds the Taylor
remainder on that same sphere. If its radius is \(\tau\), then, after
shrinking the disk, for each fixed smooth norm the remainder after order
\(n-1\) is bounded by \(C(|t|/\tau)^n\). Consequently
\[
 \max_m {|Z_{lm}(t)-\sum_{j<n}t^j Z_{j,lm}|\over E_l}
 \leq C_N(|t|/\tau)^n\rho^{-l}(1+l)^{-N}.
 \tag{15}
\]
This is a genuine estimate for this family. Each finite prefix in (15)
satisfies (4), because each canonical incident coefficient is entire.
For any fixed \(n\), however, taking \(l\)-th roots of the remainder
bound only gives \(\rho^{-1}\). The factor \((|t|/\tau)^n\) does not
improve that limit. Taking \(n=n(l)\) instead requires new estimates on
the growing prefix. The finite-order bounds
\(|Z_{j,lm}|\leq C_j A_j^l\) in the seed recursion contain no such
control on \(C_j,A_j\).

Thus the exact remaining whole-space test is
\[
 \boxed{\text{For the actual }U_t\text{ and a fixed }t\ne0,
 \quad\limsup_l\left(\max_m {|Z_{lm}(t)|\over E_l}\right)^{1/l}=0.}
 \tag{16}
\]
Neither (16) nor its negation is proved here. No generic bad Cauchy data,
moving-source example, or different flat family is offered as a
counterexample to (16). The outgoing part is already controlled by
(9)--(12); the unresolved growth belongs to the particular incoming part.

# lemma lem:plane_low_modes

## statement

For any \(A\in\mathbb C\) and any real unit vector \(d\), the entire
plane \(A e^{ix\cdot d}\) has coefficients
\[
 Z_{00}=\sqrt{4\pi}A,\qquad
 \mathbf Z_1={3iA\over s}d=i\sqrt{12\pi}A d.\tag{17}
\]
If \(A\ne0\), then
\[
 \operatorname{Re}\mathbf Z_1\times\operatorname{Im}\mathbf Z_1=0,
 \qquad {|Z_{00}|\over\|\mathbf Z_1\|}=1/\sqrt3.\tag{18}
\]

## proof

At the origin \(j_0(0)=1\), while the positive-degree terms vanish,
so evaluation there yields the first coefficient. Near zero
\(j_1(r)=r/3+O(r^3)\); all degrees at least two vanish to order at
least two, and the degree-zero mode has zero gradient. Thus
\(\nabla I(0)=s\mathbf Z_1/3=iAd\), which gives the second coefficient.
Its real and imaginary parts are real multiples of the same real vector.
The ratio follows directly from the displayed normalizations.

# theorem thm:no_plane_for_this_analytic_field

## statement

There is a neighborhood of \(t=0\) such that the exact canonical
analytic shell field \(U_t\) is not the restriction of
\(A e^{ix\cdot d}+S\) for any \(A\in\mathbb C\), any real unit
\(d\), and any outgoing \(S\) in the inner exterior. This includes
the fixed coefficient-one plane in the original problem. This theorem
does not assume (16).

## proof

At zero the field is the standing dipole, so (1)--(2) give
\(\mathbf Z_1(0)=s^{-1}(1,i,0)\). Hence
\[
 \operatorname{Re}\mathbf Z_1(0)\times
 \operatorname{Im}\mathbf Z_1(0)=s^{-2}e_z\ne0.\tag{19}
\]
The three coefficients are continuous functions of the actual shell
Cauchy data. The cross product therefore stays nonzero on a neighborhood
of zero. Every alleged plane-plus-outgoing split would have to share
those coefficients by `lem:exact_cauchy_coefficients`, contradicting
(18). The case \(A=0\) would have \(\mathbf Z_1=0\) and is excluded too.
This proves the obstruction for this specific field, rather than for
unrelated data. Indeed (13) even gives
\(\mathbf Z_1(t)=s^{-1}[(1-t)(1,i,0)+3it e_z]+O(t^2)\).

# theorem thm:no_plane_in_nearby_shell_kernel

## statement

In a sufficiently small parameter neighborhood of the finite-dimensional
graph family in `analytic_gauge.md`, no nonzero Dirichlet eigenfield at
eigenvalue one can be the restriction of a single plane of any complex
amplitude and real direction plus an outgoing field. Thus replacing the
chosen complex field by another vector in its shell eigenspace cannot
remove the local plane obstruction.

## proof

Let \(E(\lambda)\) be the real analytic physical frame of the isolated
rank-three cluster, restricted to the fixed middle sphere. Define a
complex \(3\times3\) matrix \(K_1(\lambda)\) by applying (2) in the
three degree-one directions to its columns. Define similarly the
\(1\times3\) row \(K_0(\lambda)\) from degree zero. These are analytic
fixed-surface trace functionals even off the spectral constraint.
No claim that off-constraint columns solve frequency-one Helmholtz
is needed to define these matrices.

Let \(N=\int_a^b j_1(r)^2r^2dr\). At the base the frame is
\(j_1(r)Y_i/\sqrt N\), so
\(K_1(0)=N^{-1/2}I_3\), \(K_0(0)=0\). On a small neighborhood
\(K_1\) is invertible and
\[
 \|K_0(\lambda)K_1(\lambda)^{-1}\|<1/\sqrt3.\tag{20}
\]
Every actual eigenfield at one belongs to this cluster, by its spectral
isolation, and has the form \(E(\lambda)c\). For nonzero \(c\), its
degree-one incoming vector is \(K_1c\ne0\), and
\[
 |Z_{00}|=|K_0c|<\|K_1c\|/\sqrt3.
\]
This contradicts (18) for every nonzero plane. Zero-amplitude incidence
would again require \(K_1c=0\). This proof allows the third eigenvalue
to remain one; it never assumes multiplicity exactly two.

# corollary cor:actual_plane_far_fields_separate_locally

## statement

For every sufficiently small real graph parameter in the companion's
finite-dimensional family, its two nested radial obstacles have different
full complex far fields for every nonzero scalar single plane with real
direction. In particular they do not furnish alternative B at a small
parameter, even if one discards the prescribed field and recomputes the
actual physical scattering solutions.

## proof

If the two far fields were equal, the difference of the scattered fields
would be outgoing with zero far field in the outer exterior. Its outgoing
spherical expansion has zero coefficients; unique continuation therefore
makes the physical total fields equal throughout that connected exterior.
The inner obstacle's total field is smooth across the outer boundary, so
it is zero there by continuity from the common exterior. It is also zero
on its own boundary. Its restriction is consequently a shell Dirichlet
eigenfield at eigenvalue one. It is nonzero: if it vanished on the open
shell, unique continuation in the inner connected exterior would make
the whole field zero, contradicting a nonzero plane plus an outgoing
field decaying as \(O(1/r)\). The preceding theorem excludes exactly this
nonzero physical shell eigenfield. This proves the corollary for the
specified local graph family only.

## Normalization back to the fixed original target

Take any \(Q\in SO(3)\) with \(Qe_z=d\). If a frequency-one pair for
the coefficient-one plane existed, set
\(D_{R,k}=x_0+k^{-1}QD_R\) and
\(U_k(x)=e^{ikd\cdot x_0}U_1(kQ^T(x-x_0))\). The incident term becomes
exactly \(e^{ikx\cdot d}\), with coefficient one. The PDE and zero
boundaries follow by the chain rule. Diffeomorphisms preserve boundedness,
smoothness, distinctness, and connected exteriors. With convention
\(u^s(r\hat x)=e^{ikr}u^\infty(\hat x)/r+O(r^{-2})\),
\[
 u_k^\infty(\hat x)
 ={e^{ik(d-\hat x)\cdot x_0}\over k}
        u_1^\infty(Q^T\hat x).\tag{21}
\]
This follows from \(|kQ^T(x-x_0)|=k|x|-k\hat x\cdot x_0+O(|x|^{-1})\).
It preserves equality of full complex far fields. Conversely any
translation, rotation or scaling of the present field into a prescribed
plane solution would pull back to a scalar plane with real direction,
already excluded by the preceding theorem. No normalization supplies a
missing plane incidence.

## Scope and first unsupported implication

The positive results here are the exact Cauchy criterion, its constructive
sufficiency, and a local obstruction to plane incidence for the actual
canonical field and its whole nearby kernel. They do not prove uniqueness
for arbitrary admissible obstacles. They also do not disprove (16).
The first unresolved implication on the selected global-realization
route is **the exact canonical analytic shell data imply (16) for a
nonzero fixed parameter**. A separate plane endpoint outside the small
neighborhood would still be required even if (16) were established.

## Reproducibility

All formulas use coefficients of \(t^n\), without factorials. Recover
the canonical data from the exact references in `analytic_gauge.md`;
apply the fixed-sphere formula (2) to the resulting physical frame.
The finite rational moment and normalization checks are implemented in
`check_exact_identities.py`, using only Python's standard library. Their
actual output is `logs/relay001/continuation_010/exact_identities.json`.
The first run's erroneous hand-entered determinant expectation and its
real failed output are preserved as `*_rejected_v1.*`. Those finite
checks do not establish an infinite coefficient estimate or verifier
acceptance. No native proof verifier was called on this scoped packet;
the current input assigns that task to the separate controller.
