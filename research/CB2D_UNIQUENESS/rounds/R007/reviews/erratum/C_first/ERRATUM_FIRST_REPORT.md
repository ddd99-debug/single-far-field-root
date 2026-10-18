# R007 C — independent frozen erratum reconstruction

Date: 2026-10-18. problem_id: cb2d/CB2D-R001-20261016.
RH_MODE=RETHLAS_ONLY; role C, fresh nonauthor algebra/domain audit.
Allowed history: authorized task packet and the bearing originals in READ_LEDGER.json.
No new author response, author adjudication, additional model, subagent, service,
Goal operation, Git operation, or external workspace read was used.

**Terminal verdict: CHECKPOINT.**
**Scoped assessment: ACCEPT the frozen erratum's fixed-cut representation,
derivative signs, two-phase bookkeeping and overlap laws, under its stated
regular one-sided chart hypotheses.** Separately, MATH_START (Z)->(T) is
accepted as a derivative identity on that collar. Neither acceptance proves M,
general N2, X2, CB2D, or a new source-exclusion statement.

## 1. Exact review object and dependency boundary

The sole erratum review object is
\`data/cb2d/CB2D-R001-20261016.refs/RECOVERY/reviews/final_author_response/SOURCE_ENDPOINT_ERRATUM.md\`,
SHA256
\`1cfbcd4637adf5033ba79fcc17c1debda24e165d3f6d5672341a13760c323c43\`.
Its location under final_author_response does not constitute acceptance.
No NEW response to this R007 report was read before freezing it.

The source calculations were reconstructed from the complete R002 N2b
\`CHARACTERISTIC_BOUNDARY_JUMPS_001.md\`,
SHA256 \`f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3\`,
and complete R006 B002,
SHA256 \`eea1559ad07a7b88bac49d900297897a7131b33a3be8672a6b862eccbd7f4fe7\`.
Old R005 A004 was read completely. The frozen recovery FIRST_REPORT was read
at its scope table, full endpoint objection, B002/A004 reconstruction, and
final scope; the old POSTHOC_INTEGRATION was read at §§6.1–6.3 bearing clauses.
Their hashes and exact ranges are in this reviewer's READ_LEDGER.json.
The erratum replaces the integration's (6.5), whose variable T(t) was not
supported by its unchanged reference field.

For graph domains I also read the complete R006 M001 and R003
M_MIXED_COLLAR_004 proof. I reconstructed its local one-sided implicit-graph
step and identity continuation. I do not newly certify the global determinant,
angular uniqueness, all nineteen R005 C dependencies, or the complete route
to positive mixed mass. C is retained only at its supplied audited scope.

All original hypotheses remain: the fixed k,d, coefficient-one plane, actual
inner source q, two phases, complete kernels, actual normalized component and
sheet; when the physical pair is mentioned, both complete walls and their
distinct q_- and q_+ remain. No inner-wall analyticity is assumed.

## 2. Source logarithms, not an inferred endpoint convention

Let gamma be positive unit-speed, of period P, and b=gamma(t), tau=gamma'(t).
Fix a cut not in the current source arc. Write
\[
 t_s=(z-\gamma(s))(w-\overline{\gamma(s)}),\qquad
 J_s=J(t_s),\quad
 A_f(t;z,w)=\int_t^P J_sf(s)\,ds,\quad
 B_f=\int_0^P J_sf(s)\,ds.
\]
Here f=q or bar(q), with the *same* source logarithms. The two complete
reference fields use respectively (p,E,q) and (p^{-1},E^c,bar(q)).
No regular E term, plane term, J term or source logarithm is suppressed.

The source derivative of ell_z is gamma'(s)/(gamma(s)-z).
For a positive source curve its interior-minus-exterior trace increment is
2 pi i on the part already crossing the observation point. Thus, with
matched initial logarithms,
\[
 \ell_z^e(s;b)-\ell_z^i(s;b)=-2\pi i\,1_{s>t}.
\]
The conjugated source curve has opposite orientation:
\[
 \ell_w^e(s;\bar c)-\ell_w^i(s;\bar c)=+2\pi i\,1_{s>u}.
\]
Multiplication by the original kernel coefficient 1/(4 pi) gives respectively
-i A_f/2 and +i A_f/2. This verifies the signs directly from the complete
source formula, not from the author's acceptance of an earlier correction.

A positive total-log deck increment 2 pi i contributes +i B_f/2 to U_f.
Consequently the z-source trace for the actual sheet is exactly
\[
 U_f^{ee,\mathrm{act}}(b,w)
 =V_{f,0}^{ie}(b,w)-\frac i2 A_f(t;b,w)+\frac{in}{2}B_f(b,w).
 \tag{C1}
\]
The integer n is inherited, locally constant, and common to the q and bar(q)
equations. It is not the winding of a closed physical loop. For the bar(q)
phase the jump remains -i A_bar(q)/2: conjugating i while retaining the same
off-physical point would give the wrong sign and the wrong field.

The logarithmic singularity in the value trace is locally integrable.
For the first derivative the only Cauchy singularity is the local
f/gamma' density; subtract its value at b. The residual numerator vanishes
to first order and the remaining logarithmic and regular terms are
integrable. Smooth source data therefore give the needed continuous
one-sided derivative traces, uniformly with w in a compact subset of G*.
This is a trace statement, not continuation through the source.

## 3. Fixed-w reconstruction, including the lower-end sign

Before making w depend on b, hold it fixed. Since J_t(b,w)=J(0)=1,
\[
 \frac d{dt}A_f(t;\gamma(t),w)
 =-f(t)+\tau\int_t^P (J_s)_z(b,w)f(s)\,ds.
\]
Differentiating (C1) along the smooth z-boundary trace and dividing by
tau (which is nonzero) gives
\[
 (U_f^{ee,\mathrm{act}})_z
 =(V_{f,0}^{ie})_z+\frac{i f(t)}{2\tau}
 -\frac i2\int_t^P(J_s)_z f(s)\,ds+\frac{in}{2}(B_f)_z.
 \tag{C2}
\]
On the actual regular common-zero graph, d(U_f|S)=0 and hence
\[
 \omega_f=-i((U_f)_z\,dz-(U_f)_w\,dw)
          =-2i(U_f)_z\,dz.
\]
Multiplication of (C2) by -2i tau gives
\[
 q_{\mathrm{mix},f}
 =f(t)-\tau\int_t^P(J_s)_z f(s)\,ds
      -2i\tau(V_{f,0}^{ie})_z+n\tau(B_f)_z.
 \tag{C3}
\]
In particular (-2i)(i/2)=+1: the lower-end density is positive.
Also (-2i)(in/2)=+n: the sheet derivative is
**+n tau partial_z B_f**. These confirm both boxed erratum formulas and E7.

The derivative inside the integral can be checked without notation:
\[
 (J_s)_z=J'(t_s)(w-\overline{\gamma(s)}),\qquad
 (J_s)_w=J'(t_s)(z-\gamma(s)).
\]
Both are full entire functions, not their leading Taylor terms.

The second conormal formula is (C3) with f=bar(q), E replaced by E^c and
p replaced by p^{-1}. At a mixed point it is not the complex conjugate
of (C3). There is no positive modulus-square identity here.

A useful independent sign check is the physical empty-arc corner:
the two crossing corrections cancel their integral parts and give
U_z=i q/(2 tau), U_w=-i q/(2 bar(tau)).
Then -i(U_z tau-U_w bar(tau))=q, as required by the material-to-fluid
normal nu=-i tau. This is only a check at the physical diagonal.

## 4. A genuine moving-endpoint challenge

Take an upper endpoint sigma(t) and keep the old reference field.
Then already at the value level
\[
 A_{f,\sigma}=A_{f,P}+C_f,\qquad
 C_f=\int_P^{\sigma(t)}J_sf(s)\,ds.
\]
The resulting expression changes the field by -i C_f/2. It is generally
a different function, before any differentiation is attempted.
Its derivative also contains
\[
 \sigma'(t)J_{\sigma(t)}(b,w)f(\sigma(t)),
\]
and its purported conormal acquires
\[
 -\sigma'(t)J_{\sigma(t)}(b,w)f(\sigma(t)).
\]
Neither mixed zero equations nor J(0)=1 remove this term: the upper source
point is generally not b. In the elementary kernel test J=1,f=1,
d_t integral_t^{sigma(t)}1 ds=sigma'-1, so even the endpoint operation
alone detects the error. This last test is algebra only (the k=0 kernel);
it is not a physical construction and is not used as a k>0 theorem.

To represent the same field one would need the reference FAMILY
V_old+i C_f/2. Its explicit t derivative cancels the extra upper-end
term. This is diagnostic algebra, not an independently accepted new
moving-cut theorem. The frozen erratum correctly avoids this additional
construction by keeping P fixed. Thus the actual challenge rejects the old
integration, while the replacement survives it.

## 5. All fixed-cut overlaps and actual-sheet bookkeeping

Use one unwrapped positive parameter on a connected overlap. If the two
fixed upper endpoints are c_a,c_b, set
\[
 C_{f,ab}=\int_{c_a}^{c_b}J_sf(s)\,ds,\qquad
 A_{f,b}=A_{f,a}+C_{f,ab}.
\]
There is also a direct check from the logs: in the ie branch the total
source logarithm gains +2 pi i after one positive source turn. Moving
the length-P integration window from [c_a-P,c_a] to [c_b-P,c_b] replaces
the overlapped end piece by its continuation one turn later. The change
of the complete mixed field is +i C_ab/2. E,p,J are periodic in the
source variable and have no additional window term. Independent choices
of initial ee logs can add the constant deck shift i ell_ab B_f/2.
Thus
\[
 V_{f,b,0}^{ie}=V_{f,a,0}^{ie}
       +\frac i2 C_{f,ab}+\frac{i\ell_{ab}}2B_f,\qquad
 n_b=n_a-\ell_{ab}.
 \tag{C4}
\]
The ee source total logarithm is periodic, so its reference difference on
a connected overlap is a constant integer deck shift, not an arbitrary
function of the field point.

Substitution in (C1) cancels both C_ab and ell_ab. Substitution in (C3)
gives the three differences
\[
 -\tau(C_{f,ab})_z,\qquad
 +\tau(C_{f,ab})_z+\ell_{ab}\tau(B_f)_z,\qquad
 -\ell_{ab}\tau(B_f)_z,
\]
whose sum is zero. The same calculation holds for the w derivative and
for D_phi wherever the common graph exists.

On triple overlaps, with coherent unwrapping,
C_ab+C_bc=C_ac and ell_ab+ell_bc=ell_ac. The reference transformations
and the n transformations therefore compose correctly. Reparameterizing
a positive unit-speed source chart merely shifts its unwrapped parameter;
it does not introduce a new Jacobian or a free choice of lift.

If c_b=c_a+mP, then C_ab=m B_f. Keeping V_0 unchanged corresponds in
(C4) to ell_ab=-m, and requires n_b=n_a+m. Alternatively shifting V_0
by i m B_f/2 permits n_b=n_a. Keeping both V_0 and n unchanged would
select sheet n-m and fails the same-lift test. A partial arc C_ab is
generally not an integer multiple of B_f and cannot be paid by changing n.

Crossing a cut requires another fixed chart and these transitions.
There is no derivative of a discontinuous integer label inside a chart.
Chart overlaps also do not identify different roots at a collision.

For completeness the other source face has the opposite jump:
\[
 U_f^{ee,\mathrm{act}}(z,\bar\gamma(u))
  =V_{f,0}^{ei}+\frac i2 A_f(u)+\frac{in}{2}B_f.
\]
Writing sigma=bar(gamma'(u)), its regular conormal density is
\[
 f(u)-\sigma\int_u^P(J_s)_w f(s)\,ds
       +2i\sigma(V_{f,0}^{ei})_w-n\sigma(B_f)_w.
\]
Here V_b,0^{ei}=V_a,0^{ei}-i C_ab/2+i ell_ab B_f/2 and
n_b=n_a-ell_ab. The same cancellation holds. This is a check of the
reflected bookkeeping, not permission to identify the two source faces.
Under conjugation of a lifted point the logarithm is conjugated as well;
one must rematch reference labels, not assume n remains unchanged merely
because the two phases at one point share it.

## 6. Independent (Z)->(T) calculation and the exact domain needed

Assume the regular one-sided collar actually supplied by R003 M004:
z ranges over an exterior half-neighborhood of an open smooth source arc;
phi is holomorphic there and C1 up to the arc; its image stays compactly
inside G* after shrinking; both full phase equations vanish on the graph;
one actual integer n is fixed on this connected collar. The field traces
in (C1) are C1 up to their respective source sides.

These assumptions suffice; neither analytic inner-wall continuation nor a
positive-measure interval is needed. R003 constructs the graph from an
actual detector F with F_w nonzero using a finite-order smooth extension
and the real implicit-function theorem. Holomorphy on the exterior side
follows by differentiating in bar(z). The actual branch occupies an open
piece of this graph, so the identity theorem gives BOTH zero equations
throughout the connected collar. This local argument pays the arc identity.
Its global nonzero-detector and almost-everywhere-arrival premises remain
historical dependencies, not new certifications by this report.

At b=gamma(t), write D_phi=partial_z+phi'(b)partial_w. Then
\[
 \frac d{dt}V(b,\phi(b))=\tau D_\phi V,\qquad
 \frac d{dt}A_f(t;b,\phi(b))
 =-f(t)+\tau\int_t^P D_\phi J_s\,f(s)\,ds.
\]
The full derivative of the zero trace is therefore
\[
 0=\tau D_\phi V_{f,0}^{ie}+\frac i2 f(t)
   -\frac{i\tau}{2}\int_t^P D_\phi J_sf(s)\,ds
   +\frac{in\tau}{2}D_\phi B_f.
\]
Solving for f gives exactly
\[
 f(t)=2i\tau D_\phi V_{f,0}^{ie}
      +\tau\int_t^P D_\phi J_sf(s)\,ds
      -n\tau D_\phi B_f. \tag{C5}
\]
In particular the sheet sign in (C5) is negative, while that in (C3)
is positive; these are different equations, not a discrepancy.

Explicitly
D_phi J_s=J'(t_s)[w-bar(gamma(s))+phi'(b)(b-gamma(s))].
The lower endpoint remains -f because the endpoint value is J(0)=1,
even with w moving. One may not omit phi' times any w derivative.

If only isolated zero arrivals or measurable E were known, differentiating
(Z) along an entire arc would be unjustified. If a root only had a continuous
boundary trace at a collision, (C5) would likewise require more regularity.
Those are real domain challenges. They do not reject MATH_START here,
because it expressly uses a regular collar and the bearing R003 theorem
provides its C-infinity trace. Positive original mu mass selects a collar;
it does not itself supply this differentiability or mean identities.

## 7. Scope, unsupported arrow, and reproducibility

No unsupported algebraic line remains in the frozen erratum within its
stated fixed-chart and regular-graph scope. Its last paragraph correctly
withholds source exclusion. The first unsupported mathematical promotion
would be:
**these complete fixed-source collar equations exclude the same actual
positive-original-mu mixed witness.**
Nothing above supplies that implication.

B002's continuous primitive traces concern a conditional closed lifted path,
and open paths retain endpoints. Old A004's dt source-kernel pairing contains
no derivatives of root labels and already works with controlled measurable
labels and integrable logarithmic domination. Neither result creates the
global path or proves positivity. This audit does not restore B002's old
overstatement of a derivative debt relative to A004.

The extra calculations in this report, including the explicit window-change,
other-face and domain explanations, are this reviewer's reconstruction.
They carry no separate independent acceptance as new research results.
The original erratum needs no replacement invented here to pass the narrow
check. No whole-problem verifier was called.

Reproduction: verify the ledger hashes; read N2b's full source formula before
its jump; compute the two source-log windings; differentiate at fixed w;
multiply by -2i tau; expand the actual n term; apply the cut changes to the
values and derivatives; finally differentiate the graph identity with its
C1 one-sided trace. All calculations are exact and symbolic; there is no
numerical certificate or computational mathematical claim.

This report is saved and SHA256-frozen before the direct alternative starts.
Finishing this audit does not finish R007. M, N2, X2 and CB2D remain open.

