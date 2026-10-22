# W11: advisory audit of the actual-source bridge and its pressure transfer

2026-10-21, sub3. **Advisory critical reading only; W11 remains UNVERIFIED.**
No native submission, additional actor, mathematical computation, physical
construction, or outward publication was made.

## Assessment

**I found no concrete mathematical gap in the requested reading scope.**
In particular, §§1–3 contain an actual-source attachment, not merely an
auxiliary complex-collar inequality. The complete outgoing single layer,
its exterior trace, and the cut-off coefficient-one incident plane are
connected to the weighted inverse. The resulting powers give the claimed
full-current upper norm
\[
 \int_{\partial B}e^{2\gamma K^{1/3}\ell}|w|^2\,ds\le CK^{7/3}.
\]
The estimate includes glancing itself. Its polynomial loss suffices for
the fixed-order logarithmic matching in §5.

I also found no gap in the checked transfer from this upper norm to the
small, fixed positive \(t_*\) pressure interval in §§5–8. The proof bounds
the entire shadow contribution, including its complex-square encoding.
It does not need a two-path lower expansion for this purpose. Its final
interval is \(S_*\le \sigma\le t_*K^{1/3}\), not all positive bounded
\(\sigma/K^{1/3}\).

This is a finding about the arguments inspected, **not an acceptance or a
replacement correctness gate**. The qualitative sectorial layer regularity
at W11 lines 265–273 is the most compressed analytic passage; the precise
checks and remaining review boundary are recorded below.

## Object read and native inputs

All line references below refer to the following complete draft:

- [W11](../../workers/max/drafts/W11_actual_log_glancing_pressure.md),
  all 693 lines, SHA256
  5bf698f0b268551ff97ba8dc3a025ea7dbeb73e7e054073ce6fabfa5c4087f99.
- [Completed report](../../worker_report/max/20261021T145127Z.md),
  all 244 lines, SHA256
  2620ab226d1689fa545fa6339f4c3507005de0ee2480f6c063e3519b531a2164.
- [Previous primary-source audit](logarithmic_glancing_primary_source_audit.md),
  all 355 lines reread, SHA256
  5a3b18a467610073dcd47a2d4c427e0c0c0a4e45d4907d9f00282b8909e70ec6.

The fixed PROBLEM, its launch authorization, OPERATOR's current preferences,
and current GUIDANCE were read. Fresh native fact_get readbacks confirmed
the statements of **51d952a7eaff5c6e** and **459d8bd60c5aab79**. Their proofs
were not re-audited. The former's equation (2) supplies the uniform
\(\|q\|_{L^2}\le CK\) for precisely the finite-list compact-similarity class;
the latter supplies the selected sequence, exact zero-weight balance, and
the controlled glancing geometry. Its positive local matrix without a
signed normal factor is not being used as a complete-pressure theorem.

W10 is not a predecessor of this audit or of the reasoning checked in W11.
The current separate W10 gate was not touched. C093–C095 and R017 retain
their complete-source/method and scope roles; no three-dimensional formula
or new physical family enters the argument assessed here.

## 1. Complex density, coercivity, and the Dirichlet inverse

**W11 lines 100–187, equations (1)–(7).** The measure in the norms is real
\(ds\,dt\), whereas the integration-by-parts pairing contains the complex
factor \(A=1+\omega\kappa t\). These choices are consistent. Multiplying
\(P_K\) by \(A\) puts both differentiated terms in the displayed divergence
form. Periodicity and the two zero Dirichlet traces remove their boundary
terms. No \(\kappa'\) term has been omitted.

The signs in (3) check directly:
\[
 -\Im(\omega^{-2}A)=\tfrac{\sqrt3}{2}(1+\kappa t),\quad
 -\Im(A^{-1})=\tfrac{\sqrt3}{2}\frac{\kappa t}{|A|^2},\quad
 -\Im(-K^2A)=\tfrac{\sqrt3}{2}K^2\kappa t.
\]
The last term is present in the full operator. Replacing the complex
density by a real volume density would not give this calculation.

The elementary split in (4) has the correct scale and inequality direction:
with \(h=a^{-1/3}\), its two bounds control \(a^{2/3}\|v\|^2\) by
\(\frac12\|v'\|^2+a\int t|v|^2\). The condition \(h<b\) holds after one
uniform frequency threshold. The resulting powers in (5) are
\(K^{-4/3}\) for \(u\) and \(K^{-2/3}\) for \(u_t\). Using the real part
of the same identity gives \(K^{-1/3}\) for \(u_s\), as in (6).

The existence argument is not an inference from injectivity alone.
For \(\eta=cK^{-2/3}\), the negative mass contribution is
of size \(cK^{4/3}\|u\|^2\), which the Airy estimate absorbs after reserving
a fixed part of (3). The remaining positive tangential term is
of size \(\eta\|u_s\|^2\). This gives coercivity on the stated \(H^1_0\)
space for each \(K\); its coercivity constant need not be uniform in \(K\).

The separate \(H^2\) estimate can have a constant independent of \(K\).
After moving the mass term to the right, the differential coefficients
have uniform smooth bounds and admit a fixed ellipticity rotation
(one can use the rotation through \(\pi/3\) with sufficiently small fixed
collar width). The periodic direction and the two flat Dirichlet ends
fit the stated difference-quotient/normal-derivative argument. Combining
this estimate with (5) gives (7), with loss \(K^{2/3}\). I found no
unpaid \(K\)-dependent elliptic constant in this step.

## 2. The smoothed exponential weight

**Lines 191–225, equations (8)–(12).** The distance is only Lipschitz,
including at glancing and the shadow midpoint, so its smoothing matters.
The displayed bounds imply
\[
 \Phi'=O(\gamma N),\qquad \Phi''=O(\gamma N^2),\qquad N=K^{1/3}.
\]
They are exactly the orders required by (9). The first-order part of
\(B_\Phi P_K^{-1}\) costs \(O(\gamma N K^{-1/3})=O(\gamma)\).
The \(\Phi''\) and \((\Phi')^2\) terms cost
\(O((\gamma+\gamma^2)K^{-2/3})\); the coefficient-derivative term is
smaller. Thus (10) accounts for the growing weight derivatives.

The order of the factors in (11) is correct. Its \(H^2\) conclusion uses
the already bounded map \(P_K^{-1}:L^2\to H^2\), followed by the bounded
Neumann factor. It does not require a uniform \(C^2\) bound on \(\Phi\).
For each fixed \(K\), multiplication by \(e^\Phi\) preserves the
Dirichlet domain; its large unweighted norm is not used as an estimate.

The resulting \(\gamma>0\) is fixed before logarithmic cutoffs are chosen.
It is not an optimal creeping action and is not selected after \(K\).

## 3. Actual outgoing layer, exterior trace, and complete residual

### Source continuation

**Lines 229–263, equations (13)–(16).** Equation (14) is the representation
of the actual scattered field with the complete current \(q\). No inverse
of a potentially resonant single-layer boundary equation is used.
The normal convention and the minus sign agree with the stated outgoing
two-dimensional fundamental solution.

For each real boundary point \(y\), strict convexity gives
\((X(s)-y)\cdot\nu(s)\ge0\). Formula (15) then places the squared complex
distance in the open upper half-plane. The square-root choice is connected
to the positive real exterior branch: rotating a positive real normal
displacement to \(\omega t\) does not cross a zero or branch cut.

On a fixed closed depth interval, compactness gives a uniform positive
lower bound for the imaginary part of the square root. Derivatives of
the distance are uniformly bounded there. The outgoing Hankel expansion
and its differentiated version therefore give a polynomial factor times
\(e^{-cK}\), using only the \(L^2\) norm of \(q\), not its derivatives.
The cited sectors include this first-quadrant configuration; this was
checked directly in [DLMF §10.17, (10.17.5) and (10.17.11)](https://dlmf.nist.gov/10.17).

### Trace and domain membership

**Lines 265–280, equation (17).** The direction of approach has
\(\Re r>0\), so it is the exterior jump. In the local arclength variable
\(v\), the flat singular denominator satisfies
\[
 |v^2+\omega^2t^2|^2=v^4-v^2t^2+t^4
 \ \ge\ \tfrac14(v^2+t^2)^2.
\]
Small curved-coordinate corrections preserve this separation locally.
The model kernel \(r/(v^2+r^2)\) has the same integral \(\pi\) throughout
\(\Re r>0\). Thus the singular contribution does not pick up an
additional jump when the approach is rotated to the chosen ray.
The regular part has the usual exterior limit.

The factor \(\omega\) in \(\partial_t(p_c+s_c)=\omega q\) is necessary
and is retained. The trace being zero is the physical Dirichlet
condition for the same complete \(q\), not a newly imposed condition on
an unrelated collar solution.

The text compresses the smooth layer mapping up to the sectorial boundary
into lines 267–273. I checked the branch and local singular-kernel
mechanism; I found no failure of this assertion for the stated smooth
density and analytic, strictly convex walls. What is needed to use the
inverse is \(U_c\in H^2\cap H^1_0\), not merely a pointwise scalar jump.
The stated smooth sectorial regularity supplies that membership.
It is only a qualitative claim at each fixed \(K\): **no uniform bound on
derivatives of \(q\), or on an analytic extension radius of \(q\), is
needed here**. The later \(H^2\) bound is obtained from the exact residual.
This distinction prevents a hidden high-frequency regularity assumption.

### Every commutator class

**Lines 284–327, equations (19)–(21).** Near \(t=0\), all three normal
cutoffs equal one. Near \(t=b\), they vanish. Thus \(U_c\) has zero
Dirichlet data at both ends and keeps derivative \(\omega q\) at zero.
Both uncut fields solve the pulled-back equation, so the entire defect
is the two commutators in (20).

| Residual part | Support and weighted size checked | Consequence |
| --- | --- | --- |
| \([P_K,\zeta]s_c\) | Fixed positive depth; \(e^\Phi\le e^{CN}\), while the complete layer is polynomial times \(e^{-cK}\). | Smaller than every fixed inverse power of \(K\). |
| Normal derivatives of \((1-\chi_N)\eta_0\) | \(t=O(K^{-1})\); illumination or \(\ell\le2/N\), so \(e^\Phi\) is bounded. The exact plane has bounded modulus here, even in illumination. | Pointwise \(O(K^2)\) over normal measure \(O(K^{-1})\), hence \(L^2=O(K^{3/2})\). |
| Tangential derivatives of \(\chi_N\) | Two shadow transition arcs of total length \(O(N^{-1})\). The weight is bounded and \(\lvert p_c\rvert\le1\); \(p_{c,s}=O(K)\lvert p_c\rvert\). | \(O(NK+N^2)\) pointwise, hence \(O(K^{7/6})\) in \(L^2\). |
| Normal derivatives of \(\chi_N\eta_1\) | Fixed positive depth and \(\ell\ge1/N\). Uniform convexity gives \(\alpha\cdot\nu\ge c\ell\). | A polynomial times \(e^{-cK^{2/3}}\) after weighting. |

There is no mixed \(\partial_s\partial_t\) term in (1) that would require
another cutoff class. The tangential terms contain \(\eta_1-\eta_0\)
and its \(\chi_N\) derivatives; no derivative of \(\eta_0\) is lost there.
Normal first-order coefficient terms are of lower order than the
normal second-derivative cutoff terms already counted.

Consequently the checked chain is
\[
 \|e^\Phi f_K\|_2=O(K^{3/2})
 \ \Longrightarrow\
 \|e^\Phi U_c\|_{H^2}=O(K^{13/6})
 \ \Longrightarrow\
 \|e^\Phi q\|_{L^2(\partial B)}=O(K^{13/6}).
\]
The weight is independent of \(t\), so the normal trace introduces no
\(\Phi_t\) term. Dividing by \(K\), squaring, and using
\(N|\ell_N-\ell|=O(1)\) gives precisely \(K^{7/3}\) in (S).

Uniformity uses the finite-list compact-similarity geometry, the native
uniform current norm, and normal-angle tangency cutoffs. Real translations
contribute only a unit-modulus incident phase. The midpoint cusp of
\(\ell\) does not affect \(\chi_N\), which is constant there.
Global strict convexity is essential to (15); this reusable estimate
should keep the same convex-body scope as 51d, not be read as applying
to arbitrary analytic nonconvex or disconnected obstacles.

## 4. Algebraic Airy input and fixed logarithmic choices

**Lines 344–404, equations (22)–(25).** The ER preprint explicitly keeps
\(\alpha\) in the current, coefficients, and \(Z\), with remainder
constants indexed by the finite orders. The 2009 published theorem
suppresses \(\alpha\) in its displayed notation. The precise citation
for the explicitly parameterized version is therefore the preprint,
read together with the published physical-current setup, rather than
an assertion that every published display shows \(\alpha\).

There is also a harmless version distinction in remainder exponents:
W11's normalized \(-1-\min(2P/3,Q+1/3)\) is the preprint exponent;
the published Theorem 2.1 displays \(-1-\min(2P/3,Q)\) after dividing
the current by \(K\). Both allow any prescribed **fixed** algebraic
accuracy. W11 identifies its stronger displayed exponent as the
preprint's, so I found no consequential source mismatch.

DGS supplies the exponential negative-argument behavior of the Fock
function and its fixed derivatives, not an exponentially accurate
actual-current remainder. Its global extension proof supplies the
GO identity \(a_0b_{00}Z=2i\alpha\cdot\nu\) on illumination.
The resulting estimate (24) is used only there. The exact similarity
identity (25) has the correct normal-derivative scaling: the factor
\((Ls)^{-1}\) times the reference frequency \(sK\) becomes \(k\).
Thus no variable-shape Airy theorem is silently required.

**Lines 415–466, equations (26)–(31).** A decay rate \(\lambda\) may be
fixed below the common Fock rate before choosing the finite truncation.
The polynomial factors from any subsequently fixed derivative orders
are absorbed into its constants by the reserved exponential gap.
Uniformity in truncation order is not needed.

The parameter choices are consistent and noncircular:
\[
 \gamma,\lambda\ \longrightarrow\
 T\le\min(1,\gamma/4,\lambda/4)\ \longrightarrow\
 D,\ M\ \longrightarrow\ P,Q,
\]
where \(2(\gamma-T)D\ge8\) and \(M>TD+3\). All are fixed before \(K\).
The logarithmic strip then lies in fixed tangency charts for sufficiently
large \(K\). Similarity factors change frequencies and distances only
by uniform constants.

On the tail, (S) and (29) give exponent
\(7/3-2(\gamma-T)D\le-17/3\). On the strip, the squared algebraic
error costs at most \(K^{-2M+2TD}\), with exponent strictly below
\(-6\). These are stronger than the asserted \(O(K^{-5})\) in (31).
The discontinuity of \(w_{\rm app}\) at the truncation is harmless:
no differential equation or differentiated estimate is imposed on it.

## 5. Squared-error control, trace, and chi

**Lines 473–491, equation (32).** In the approximation strip,
\(|a\cdot\nu|\le C_Z(\ell+\sigma^{-1})\). Integrating the exponentially
decaying current envelope yields exactly
\(O(N^{-4}+N^{-3}/\sigma)\). Adding the squared residual by
\(|w|^2\le2|w_{\rm app}|^2+2|w-w_{\rm app}|^2\) proves the
stated absolute bound on the complete actual shadow current.

This suffices for both matrix encodings: pointwise
\(|w^2|=|w|^2\). A possibly nonoscillatory two-path cross term is
therefore included, rather than assumed to average away.
More generally, with positive measure
\(d\mu=e^{2\sigma a\cdot Y}|a\cdot\nu|\,ds\) and
\(r=w-w_{\rm app}\), either square-difference integral is bounded by
\[
 \|r\|_{L^2(\mu)}
 \bigl(2\|w_{\rm app}\|_{L^2(\mu)}+\|r\|_{L^2(\mu)}\bigr).
\]
Thus the squared-error norm is strong enough for transfer. It would
be incorrect to identify this bound itself with \(O(K^{-5})\)
without the extra factors, but W11 does not make that inference:
its pressure estimate uses (32).

## 6. Illuminated errors and the fixed small positive interval

**Lines 495–544, equations (33)–(36).** The illuminated square-error
bound follows from (24) with \(|V_0|\le Cv\), retaining both
\(\lvert |V|^2-|V_0|^2\rvert\) and \(|V^2-V_0^2|\).
In the largest integral, \(u=Nv\) gives a contribution
\(1/(K\sigma)\) from the \(v^2\) part and
\(\log(2+N/\sigma)/(K\sigma)\) from the \(v/\sigma\) part.
The other terms have the orders listed in (35).

Multiplying by \(\sigma^4\) gives
\(t^3\log(2+1/t)+t^4\), while the remaining terms tend to zero
uniformly for \(S\le\sigma\le TN\).
In particular, the shadow \(N^{-3}/\sigma\) term becomes \(t^3\);
it has not been dropped. No derivative of an actual remainder is taken.

**Lines 549–614, equations (37)–(42).** I checked the two endpoint
normal signs, the arclength factor, and the constants in \(F_r\).
The upper contribution is
\(e^{2rz}[z/(4r^2)-3/(8r^3)]\); the lower uses \(-z\).
For the explicit illuminated GO complex square, the endpoint phase
derivative is of size \(K/\sigma\), so the scaled integration by parts
costs \(O(\sigma/K)\). The middle illuminated arc is bounded
absolutely. This averaging is not applied to the unknown shadow current.
The derivative and quadratic minimum giving \(11/16\) in (42)
also check.

**Lines 617–657, equation (43).** After fixing the truncation, its
possibly large but finite constants are included in \(C_Z\).
Choosing a smaller positive \(t_*\le T\) after that causes no change
of truncation order. The function
\(t^3\log(2+1/t)+t^4\) tends to zero, so this choice is possible.
Then \(S_*\) and \(K_*\) are fixed in the stated order.
The margin \(2c_\epsilon\) minus the combined error \(c_\epsilon\)
gives the claimed constant in (T).

Nothing in this reasoning covers all fixed \(t>0\), all forward
weights, or all directions. The exact signed Fock-profile monotonicity
question beyond this small-error range was not investigated here.

## Remaining uncertainty and primary reading ledger

The remaining correctness decision belongs to the native gate for the
whole candidate. The most compressed passage deserving that gate's
attention is sectorial layer regularity and membership in the Dirichlet
inverse domain, not the signs of (3) or a missing cutoff residual.
I have not identified a concrete defect there, and am not labelling it
an open mathematical gap merely because its justification is concise.
The published ER notation clarification above is likewise a provenance
precision, not a failed estimate.

The earlier source audit remains accurate: none of Popov, HL, or Laubin
was found to print the desired complete logarithmic plane-current
interface. W11 proposes to supply that interface directly. Repeating
that earlier literature limitation would not refute §§1–3.

| Source | Actual reading in this continuation | Scope retained |
| --- | --- | --- |
| ER06, [local text](../papers/ecevit-reitich-2006.txt), Theorem 2.1, (2.12)–(2.13) and current setup | Reread the parameterized expansion, remainder and physical-current definition. | Actual unit-plane current; fixed algebraic orders, with incidence kept explicit. |
| ER09, [local text](../papers/ecevit-reitich-2009.txt), §2.1–2.2, Theorem 2.1 and Corollary 2.1 | Reread current normalization, outgoing kernel, theorem, corollary and version-specific remainder. | Published setup avoids requiring invertibility of the simple integral equation; its displays suppress incidence notation. |
| DGS07, [local text](../papers/dominguez-graham-smyshlyaev-2007.txt), §5, Theorem 5.1, Remark 5.2, Corollary 5.3 and proof through (5.15) | Reread normalization, Fock decay, fixed-order remainder and GO matching/extension. | No use of Theorem 6.5 or Remark 6.6 as a logarithmic actual-current estimate. |
| [DLMF §10.17](https://dlmf.nist.gov/10.17), (10.17.2), (10.17.5), (10.17.11) | Exact primary page checked narrowly for outgoing sector and derivatives. | Fixed-depth complex Hankel estimate only. |
| Hargé–Lebeau 1994, [local scan](../papers/harge-lebeau-1994-gdz.pdf) | Reused the previous audit's actual visual reading: pp. 161–168, 174–179, 191–196. No fresh claim of reading the entire proof this turn. | Methodological provenance: complex normal deformation and weighted inverse; not a printed stationary-current theorem. |
| Popov 1987, [local paper](../papers/popov-1987-shadow.pdf) | Reused the prior complete reading and checked scope through the previous audit. | Actual unit-plane fixed-shadow decay; shrinking-interface constants were not supplied by that theorem. |
| Laubin 1988, [local paper](../papers/laubin-1988-parametrix.pdf) | Reused the prior §1 and §4 reading and visually checked residuals recorded in the audit. | Local FBI-parametrix mechanism; not an actual plane-current attachment by itself. |

The remote-source Appendix A.2 access search was not repeated. There
was no new broad literature survey. No acceptance, allocation change,
new physical counterexample, S_W conclusion, or solution of the original
fixed-single-plane-wave uniqueness problem is asserted by this note.
