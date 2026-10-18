# R007 main 002 — original-source spectral transport and its exact residual

Date: 2026-10-18. Same native main and problem. RH_MODE=RETHLAS_ONLY.
Status: AUTHOR_RESEARCH; no new independent acceptance. This is the
second substantive main attempt, not the terminal round result.

## 1. Goal, actual objects, and what the new attempt must use

The original preselected k>0,d and coefficient-one plane
\[
 p=e^{ikd\cdot x}=e^{\lambda z+\eta w},\quad
 z=x_1+ix_2,\ w=x_1-ix_2,\quad
 \lambda=\tfrac{ik}{2}e^{-i\alpha},\quad
 \eta=\tfrac{ik}{2}e^{i\alpha},\quad
 \lambda\eta=-c,\ c=k^2/4
\]
remain fixed. Only the actual scattered part s=U-p is outgoing.
The hypothetical nested pair has annulus
A=D_+\setminus\overline{D_-}, different actual normals q_- and q_+,
and the same physical U on A and outside D_+. The complete source is
U=p-S_-q_- in G_-; no density is varied.

The earlier same-source C statement and the mixed collar entrance are
unchanged. This attack aims directly at N2 using the complete physical
annulus. It neither changes S or its original angular measure nor
presumes a relation between L2(A) and that measure.

I first tested whether off-shell full-source information adds a
constraint to the on-shell equality. It does not: the exact remainder
is the Fourier-Laplace transform of the retained annular eigenfunction.
I then changed mechanism to the original-plane annihilator and the
ENTIRE resonant spectral projection. This gives a concrete global
projection/alignment identity and exposes a second unpaid step. The
standard commutator identities used in that calculation are not
registered as new source estimates.

## 2. First attack: the complete off-shell two-source relation

Define, for independent complex physical coordinates
\(\zeta=(\zeta_1,\zeta_2)\in\mathbb C^2\),
\[
 Q_\pm(\zeta)=\int_{\Gamma_\pm}e^{\zeta\cdot a}q_\pm(a)\,ds_a,
 \quad {\cal U}(\zeta)=\int_A e^{\zeta\cdot x}U(x)\,dx.
\]
These are entire functions, since the complete walls and annulus are
bounded and all physical traces are smooth. The source normals point
out of their OWN materials. Zero extension of the annular U gives
\[
 (\Delta+k^2)(1_AU)=q_-\delta_{\Gamma_-}-q_+\delta_{\Gamma_+}.
\]
Testing this distribution with the exponential, using a cutoff equal
to one on the compact support, proves the exact OFF-SHELL identity
\[
 Q_+(\zeta)-Q_-(\zeta)
 =-(\zeta_1^2+\zeta_2^2+k^2){\cal U}(\zeta).                 \tag{2.1}
\]
No continuation of the material-interior zero field is involved.
The conjugate physical phase has the same identity with U,q replaced
by bar(U),bar(q) and the SAME test exponential. At complex z,w this
physical conjugation is subsequently complexified as #; it is not
pointwise conjugation at a mixed point.

On \(\zeta=-ik\theta\), the factor vanishes and (2.1) is the known
full far-field equality. Off that characteristic quadric the annular
volume term survives. For example at \(\zeta_0=-ikd\), differentiating
in the mathematical test direction d, NOT differentiating a measurement
or changing incidence, gives
\[
 \partial_d(Q_+-Q_-)(\zeta_0)
   =2ik\,{\cal U}(\zeta_0).                                \tag{2.2}
\]
The opposite phase retains its own volume transform. The physical
identity S_\pm q_\pm=p in D_\pm does not set the right side to zero.

**Exact method failure.** Every member phi of the FULL annular
Dirichlet eigenspace satisfies (2.1) with its two conormals, by the
same distribution calculation. Thus divisibility by the characteristic
polynomial, or all its normal test derivatives, is automatic for the
retained resonant field. Proving that polynomial divisor zero does not
prove its quotient zero. No measured radial/frequency derivative has
been supplied. Angular derivatives stay tangent to the characteristic
quadric and do not eliminate the quotient.

This is also why replacing the entire source by a high complex-direction
leading term is not justified. The exact q_+-q_- cancellation contains
the compact annular volume, with both phases. All regular and logarithmic
kernel contributions are already incorporated in this physical source
identity; none is declared negligible. This first attack is screened
out as an equivalent representation, and is not the principal advance.

## 3. Different input: the original plane produces one outgoing derivative

Set
\[
 D=\partial_z-\lambda,\qquad v=DU=Ds=-D(S_-q_-).             \tag{3.1}
\]
The last equality uses Dp=0, which is special to the ORIGINAL single
plane direction. It would fail for a general Herglotz incident field.
Its coefficient one is still retained in U=p+s; the annihilator alone
does not normalize the amplitude.

v is a nonzero outgoing Helmholtz solution in G_-. Nonzero follows
directly: if DU=0, the Helmholtz equation implies U_w=eta U,
so U=Cp on connected G_-. The zero inner trace forces C=0, inconsistent
with the original incident term. Equivalently apply this to s and its
outgoing decay. Its COMPLETE far field is
\[
 F_v(\theta)=\tfrac{ik}{2}
       (e^{-i\theta}-e^{-i\alpha})F(\theta).                \tag{3.2}
\]
This field is a derivative of the existing field, not an auxiliary
physical illumination. All angular modes remain.

On either actual complete zero wall,
\[
 v=\tfrac12\bar\nu q,\qquad
 v_w=-\tfrac{\lambda}{2}\nu q.                             \tag{3.3}
\]
Here nu is the complex material normal. The reflected actual companion
is \(v^\#=(\partial_w+\eta)U^\#\), not a second outgoing scattering
experiment. Equations (3.1)-(3.3) and their source-normal conventions
are reconstructed in the fully read R005 M010 and main M007; they
are reused. Their inverse retains the two wall constants and an
indefinite annular energy. Neither is silently replaced by positivity.

## 4. The full resonant projection: commutator and exact norm calculation

Let
\[
 E=\ker(-\Delta_A^{D}-k^2),\qquad P=P_E:L^2(A)\to E,\qquad Q=I-P.
\]
E is the FULL complex weak Dirichlet eigenspace, finite dimensional,
smooth up to both C-infinity walls. No eigendirection is omitted and
no inverse at k is taken. Its basic regularity and compactness are the
read R002 interface and R005 M007. For the following computations use
\(\langle f,g\rangle=\int_A f\bar g\), linear in the first slot.

### Lemma 4.1: zero compression of each translation derivative

For any phi,psi in E and j=1,2,
\[
 \langle\partial_j\phi,\psi\rangle=0,\qquad
 P\partial_zP=0.                                         \tag{4.1}
\]
Indeed x_j phi lies in the Dirichlet operator domain: multiplication
preserves its zero trace and H2 regularity. With H=-Delta,
\[
 H(x_j\phi)=k^2x_j\phi-2\partial_j\phi.
\]
Pairing with psi and using self-adjointness cancels the k² terms and
proves (4.1). This argument works at every multiplicity.

### Lemma 4.2: derivative norm and orthogonal two-piece decomposition

For phi in E,
\[
 \|\partial_z\phi\|_2^2=c\|\phi\|_2^2,\qquad
 P D\phi=-\lambda\phi,\qquad QD\phi=\partial_z\phi,
\]
\[
 \|D\phi\|_2^2=2c\|\phi\|_2^2,\qquad
 \|PD\phi\|_2^2=\|QD\phi\|_2^2.                           \tag{4.2}
\]
For the first identity, integration by parts with zero Dirichlet trace
shows \(\int\phi_{x_1}\overline{\phi_{x_2}}\) is real: it equals
\(-\int\phi\,\overline{\phi_{x_1x_2}}\), and integrating in the opposite
order gives its conjugate. Hence the cross term in
\(\|\tfrac12(\phi_{x_1}-i\phi_{x_2})\|^2\) vanishes.
The Dirichlet energy is k² times the mass. The rest follows from
(4.1), orthogonality and |lambda|²=c.

Polarization also gives
\[
 \langle\partial_z\phi,\partial_z\psi\rangle
        =c\langle\phi,\psi\rangle\quad(\phi,\psi\in E).
\]
Thus \(\lambda^{-1}\partial_z:E\to E^\perp\) is an isometry.
It is NOT an operation preserving the zero boundary condition.

For the ACTUAL hypothetical pair U belongs to E. Consequently
\[
 \boxed{Pv=-\lambda U,\quad Qv=U_z,\quad
             2\|Pv\|_2^2=\|v\|_2^2.}                    \tag{4.3}
\]
The two actual wall densities are then exactly
\[
 q_\pm=-\lambda^{-1}\partial_{\nu_\pm}(Pv)|_{\Gamma_\pm}.
                                                               \tag{4.4}
\]
The normal on the inner boundary is still its MATERIAL normal,
opposite to the annular outward normal. Formula (4.4) does not identify
the two different density functions.

These are global physical-annulus statements using the exact original
outgoing v. They are absent from the nonphysical first-stage geometric
and phase stress tests. The commutator facts themselves are standard
identities; novelty of the calculation is not a claim of a new bound.

## 5. The exact residual, its converse, and the missing phase alignment

The preceding identities suggest testing the original actual v against
the full E even BEFORE an outer zero trace is assumed. Suppose only
that D_- and a smooth enclosing candidate Gamma_+ are fixed. Keep U
as the actual original inner-obstacle field and v=DU. Define
\[
 W=-\lambda^{-1}Pv\in E,\qquad
 {\cal R}_A(v)=v-DW=Qv+\lambda^{-1}\partial_z Pv.            \tag{5.1}
\]
Then
\[
 \boxed{{\cal R}_A(v)=0
       \quad\Longleftrightarrow\quad U|_{\Gamma_+}=0.}     \tag{5.2}
\]
The forward implication requires proof, not just a dimension count.
If the residual is zero, H=U-W solves Helmholtz on A and DH=0.
Since lambda is nonzero, differentiating H_z=lambda H and using
H_zw=-cH=lambda eta H gives H_w=eta H. Hence H=Cp on connected A.
Both U and W have zero trace on the complete inner wall, while p is
nowhere zero, so C=0. Therefore U=W belongs to E and has zero outer
trace. The reverse implication is (4.3).

The equality is in L2(A); both sides are smooth Helmholtz fields in A,
so equality in L2 gives equality pointwise there. The inner trace then
uses their actual smooth traces. No continuation of an arbitrary
eigenfunction outside A is assumed.

In an orthonormal basis e_1,...,e_r of the complete E set
\(a_j=\langle v,e_j\rangle\). The original-source residual is explicitly
\[
 {\cal R}_A(v)=v-\sum_j a_je_j+
                  \lambda^{-1}\sum_j a_j(e_j)_z.          \tag{5.3}
\]
Its nonnegative squared norm is
\[
 \|{\cal R}_A(v)\|^2
 =\|Qv\|^2+\|Pv\|^2+
       2\Re\langle Qv,\lambda^{-1}\partial_zPv\rangle.
                                                               \tag{5.4}
\]
The triangle inequality yields only
\[
 \|{\cal R}_A(v)\|\ge
       \big|\|Qv\|-\|Pv\|\big|.                           \tag{5.5}
\]
Even the half-mass equality is insufficient: zero residual requires
the exact OPPOSITE alignment
\[
 Qv=-\lambda^{-1}\partial_zPv.                            \tag{5.6}
\]
For the actual hypothetical pair this alignment follows from U in E.
It cannot be deleted or replaced by a strict generic Cauchy inequality.

### Exact nonphysical test of the tempting strict inequality

For any nonzero phi in E set v_*=Dphi on A, without asserting ANY
outgoing continuation or physical incident source. Equations (4.1)-(4.2)
give half mass and the exact alignment (5.6), so the residual is zero.
This tests the proposed inference from the annular PDE, full resonance
and Hilbert-space positivity alone. These local facts cannot provide
a strict gap. This test does NOT construct a physical counterexample:
whether v_* has the required original outgoing realization is exactly
the additional issue, not an assumption of the example.

Thus (5.2) is an exact diagnostic, not a solved range separation and not
the main success criterion. A proposal that proves positivity of (5.4)
by omitting its cross term loses the original hypothetical pair.

## 6. Complete original-source coefficients and where a proposed estimate stops

The a_j in (5.3) are fixed, not optimization variables. Substituting
the original layer into (3.1) gives the full expression
\[
 a_j=-\int_{\Gamma_-}q_-(a)
       \left[\int_A D_x\Phi_k(x,a)\overline{e_j(x)}\,dx\right]ds_a.
                                                               \tag{6.1}
\]
This physical Fubini interchange is legitimate. The two-dimensional
kernel has O(1+|log r|) value and O(1/r) first derivative near its
diagonal, each integrable in two physical dimensions; q and e_j are
bounded, A is bounded, and the wall has finite length. Integrating first
over x gives a uniform bound for a on the compact wall. It uses the
COMPLETE Hankel kernel, including all regular terms. It is not the
illegal mixed-point interior Graf-series interchange screened in
R005 A006.

For completeness, on a source-separated complex chart the same
derivative is
\[
 D_xK_a
 =(w-\bar a)E'_k(t_a)-\lambda E_k(t_a)
 -\frac{(w-\bar a)J'(t_a)-\lambda J(t_a)}{4\pi}L_a
 -\frac{J(t_a)}{4\pi(z-a)},\quad
 t_a=(z-a)(w-\bar a).                                    \tag{6.2}
\]
Here L_a is the actual source logarithm. Neither the regular E term
nor the logarithmic term is deleted. A total-log increment 2 pi i n
changes v by \(-in\,D H/2\). The companion is
\((\partial_w+\eta)U^\#\) and uses the reflected E kernel, bar(q),
and the actual reflected lift. This confirms that applying D does not
reset a source sheet, turn # into pointwise conjugation, or remove a
fixed-cut endpoint. The physical calculation (6.1) stays on the
physical branch; (6.2) describes its continued SAME-source field.

The original all-index incoming condition is still
\[
 H_m^{(1)}(kR)b_m
 =-\frac{2i\,p(o)}{\pi R}\,i^m e^{-im\alpha},
 \qquad m\in\mathbb Z,
\]
on one genuine common enclosing physical circle. No finite Fourier
truncation or change of circle was used. The complete source moments
and actual unit normalization determine q for the fixed inner wall,
but they do not yet bound (6.1) in a way that excludes (5.6).

**First unpaid line in this second mechanism:** the actual outgoing
realization and original full source imply
\[
 Qv\ne-\lambda^{-1}\partial_zPv
\]
for every candidate full enclosing zero wall. Formula (6.1) retains the
data needed to test this line. Neither the automatic off-shell identity
(2.1), finite dimension, analytic outer Cauchy data, nor strict positive
radiation supplies such an inequality.

In particular the known positive radiation
\[
 (8\pi)^{-1}\int|F_v|^2>0
\]
is a boundary imaginary flux for the SAME v on either wall. It is not
the physical-volume projection deficit (5.4). The two equal-data wall
fluxes agree. Subtracting them does not control that deficit. This is
the same scope distinction that prevented the old weighted-current
closure, not a new positive difference.

## 7. Connection to the actual mixed witness: no hidden domain transfer

On the actual S one has v=U_z and
\(v^\#=U^\#_w\), with their true arriving lifts. On the physical annulus
(4.3) recovers the actual field from the outgoing derivative.
However arbitrary e_j in the full E need not continue to all of G_-,
let alone to the whole source-separated complex product. Therefore
(5.3) is not a globally holomorphic finite-rank kernel on S. Only the
particular sum equal to the original U has that actual continuation.
Continuing its separate basis summands to the mixed chart without proof
would reintroduce precisely the unpaid global extension problem.

Even if a local representation is available, L2(A) is physical area
measure; original mu is the disk angular measure of the specified S.
No estimate transporting the projection deficit to positive mixed
arrival mass follows from orthogonality. Thus the new calculation does
not annihilate B's R_q and does not pay A's graph-extension premise.
It is a distinct global attempt with a precisely located failure.

The contact theorem, if its pending review passes, remains a local
conditional tool. The fixed-cut erratum has only its already frozen
algebra/domain acceptance. No step here upgrades either to global M.

## 8. Executed cross-term calculation: the outer trace debt survives exactly

The next calculation suggested by (5.4) was actually performed before
this stage was frozen. No outer zero trace is assumed in this subsection.
Let h=U|Gamma_+ be the actual inner-obstacle field trace on the candidate
outer curve, and keep U=0 on Gamma_-. For psi in the FULL E,
Green's identity with x_j bar(psi) gives
\[
 2\int_A U\,\partial_j\bar\psi
       =\int_{\Gamma_+}x_jh\,\partial_{\nu_+}\bar\psi\,ds.
\]
An integration by parts (psi has zero trace) therefore gives
\[
 \langle U_z,\psi\rangle
       =-\frac14\int_{\Gamma_+}w h\,\partial_{\nu_+}\bar\psi\,ds,
 \qquad
 \langle U_w,\psi\rangle
       =-\frac14\int_{\Gamma_+}z h\,\partial_{\nu_+}\bar\psi\,ds.
                                                               \tag{8.1}
\]
Here w=bar(z) only because this integral is on the physical wall.
The unweighted relation
\(\int_{\Gamma_+}h\partial_{\nu_+}\bar\psi=0\) is the usual
Helmholtz compatibility, and does not set either weighted relation
to zero.

Define the actual finite-rank boundary map
\[
 C_w h=\sum_j e_j\int_{\Gamma_+}
             w h\,\partial_{\nu_+}\bar e_j\,ds,\qquad a=Pv.
\]
Then (8.1) yields
\[
 a=-\lambda PU-\tfrac14 C_wh,\qquad
 W=PU+\tfrac1{4\lambda}C_wh.                              \tag{8.2}
\]
For the exact cross term in (5.4), a vanishes on both walls, so the
adjoint integration by parts has NO missing endpoint:
\[
 \langle v,\partial_za\rangle
 =-\langle v_w,a\rangle
 =c\langle U,a\rangle+\lambda\langle U_w,a\rangle.
\]
Since v_w=-cU-lambda U_w, (8.1) gives
\[
 \boxed{\langle Qv,\lambda^{-1}\partial_za\rangle
   =\lambda\langle U,a\rangle
       -\frac{\lambda}{4\bar\lambda}
           \int_{\Gamma_+}z h\,\partial_{\nu_+}\bar a\,ds.}
                                                               \tag{8.3}
\]
The equality with Qv uses \(\partial_z a\perp E\).
The complex conjugates in (8.3) follow from the declared convention
that the L2 pairing is linear in its first slot.

Under the hypothetical pair, h=0 and a=-lambda U. The right side of
(8.3) becomes \(-c\|U\|^2\), exactly the negative term needed to cancel
(5.4), while the outgoing radiation of v remains strictly positive.
This verifies the cancellation on the SAME source without any
abstract freely chosen density. It also proves why replacing the
cross term by zero or by a positive wall norm is incorrect.

Inserting (6.1) into these formulas retains the original source but
does not alter (8.2)-(8.3): those follow for every actual inner field.
Before imposing h=0, the last term is complex and has no proved sign;
after imposing h=0, the calculation is exactly the already assumed
annular resonance. Thus the proposed source-plus-projection estimate
has been reduced to a precise boundary term, not deferred as an
unspecified integral. This is the second mechanism's method boundary.

## 9. What is new, what is reused, and the stage decision

Reused: original physical source signs, full annular E, the actual
plane annihilator/outgoing property, all signed incoming modes and
the old warning about its wall constants. The off-shell relation is a
standard Green consequence and is recorded as a failed representation
route, not new information.

New authored calculation in this stage: the exact full-E decomposition
(4.3), its complete source coefficients (6.1), the necessary-and-
sufficient alignment residual (5.2)-(5.6), and its explicit outer-trace
cross term (8.3), with the physical/complex domain limitation in section
7. These are rigorous derivations at author level, not a new estimate
or proof of source exclusion. No claim of novelty over uninspected
historical files or the literature is made.

The next proposed cross-term calculation was executed in section 8.
It returns the full outer trace and the exact cancellation under the
hypothetical pair. Accordingly this particular spectral route is
screened out as an exclusion method on the currently paid inputs;
another projection renaming would add no information. This decision
does not prove that every possible use of spectral theory fails.

The concrete next CONFLUENCE task is to join A_002's actual coupled
source calculation and the fresh contact review with B's exact
residual: at a positive-original-mu collar, determine whether the new
input proves analytic extension of the SAME graph, controls R_q
without assuming that extension, or supplies neither. The residual
and rank-degenerate part must be checked before claiming continuation.
No result of those still-pending roles is presumed here. This is a
specific comparison to be made on received proofs, not authorization
to start new roles or a substitute research objective.

For the original main chain the single first open arrow is unchanged:
the complete original two-wall source excludes the same-S positive-
original-mu mixed witness (or directly excludes the nested pair).
M and general N2 remain UNPROVED; X2 is NOT_COVERED by this attempt;
original CB2D is UNPROVED. No whole-problem blueprint is present.

## 10. Dependencies and reproducibility

Newly read full originals: R005 B M007/M009/M010, main
M_PLANE_ANNIHILATED_CURRENT_007, R001 ROOT_FULL_SOURCE_RADIATION_001,
and R005 A INTERIOR_ALL_MODE_INTERCHANGE_006 (the last also read in
stage one). Their exact bytes and use are recorded in READ_LEDGER_002.
Earlier unchanged source/interface/C bodies are reused only at their
recorded first-stage scope and hash. No C full-chain audit is repeated.

The full frozen A/B/C stage-one proofs, result/dependency/state/read
records, and ERRATUM_C first report were read before CONFLUENCE_001.
All 31 inbox manifest entries were byte/length checked with zero
mismatches. This is provenance, not mathematical verification.

Native theorem retrieval for the precise annular single-plane range
claim returned unrelated Laplace/corner/elastic/discrete results.
Web retrieval found only scope-limited leads; no external theorem,
proof, or abstract is imported into the derivations above. The complete
actual requests and returns are saved. No model helper or role was
spawned, and no verifier, Goal, Git or service operation was performed.

Reproduce: test the annular zero extension against an off-shell
exponential; compute the Dirichlet commutator with x_j; check the
Wirtinger norm by integration by parts; retain the projection cross
term; prove the converse via DH=0 plus Helmholtz; finally insert the
complete physical source into the coefficients and check its actual
complex log derivative separately. There is no numerical certificate.
