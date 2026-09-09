# Exact high-degree compatibility and one full-tail scan

Status: **CHECKPOINT — new analytic input and local Arb evidence, not fresh native verification.**

The actual central two-radius load has not been proved to lie outside the smooth second-order range. This pass supplies an exact commutator decomposition, an explicit double-factorial cancellation scale, a sufficient all-tail inequality which would settle nonrealizability for this fixed tangent, and one new finite window of rigorous full-load enclosures. The window also disproves a tempting fixed-sign continuation of the even coefficients.

Here “all degrees” means all angular indices, not all orders of the deformation parameter. We did not derive third or later shape derivatives. Even failure of this particular second-order problem would exclude only the specified c006 tangent and incident interpolation. It would not prove unrestricted fixed-plane obstacle uniqueness.

## 1. Input and actual coverage

The seven files in READ_MANIFEST.json were captured as actual bytes before analysis: the two requested Python scripts, FULL_LOAD_001.json, resonance/PROOF.md, CORE_PROOF.md, STATEMENT.md, and SOURCES.md. The three staged c006 dependencies in C006_MANIFEST.json were then captured separately. This is not an atomic freeze of the source tree and does not cover subsequent author changes.

Read in full: both requested scripts, resonance/PROOF.md, CORE_PROOF.md, STATEMENT.md, SOURCES.md, the bound c006 eleven-section construction and higher-order asymptotic note. The c006 proof and certificate bytes agree with the preceding independent comparison: proof SHA `7981c6d507e0aaf211ca8a2c865c645b4a330a121b1cffbcf8759c93f9504b11`; certificate SHA `ddcd76c83290d9040506a19e98b72643d9a229f7ca634112bdfb5500b83f3436`. FULL_LOAD_001.json was inspected for its complete claim schema, quantitative enclosures, error bounds and exclusions. The old l=200 certificate was not rerun as a separate task.

This is a focused study of the central high-degree necessary equation. It does not independently recertify the new side-operator finite inverse, every source paper, or the complete M78 submission. The central equations below follow directly from the displayed boundary equation; none needs a pending verifier outcome. The full c006 inverse norm <2000 and its all-index radial estimates remain explicit mathematical/computational dependencies of the new scan.

No author file, earlier audit, control file, or source manifest was modified. No additional model/API, B, native verifier, Git/GitHub, installation or publication operation was invoked. All new writes are within this private audit directory.

## 2. Exact residual and its cancellation scale

Keep k=1, the exact a,b, and the actual infinite first-order solution from the input. The real central loads are

\[
d_R(t)=\frac2{\kappa_R}\operatorname{Im}\{K_RP_R+(1-t^2)K_R^\#L_R\},
\qquad d_R=\sum_{l\ge1}d_{R,l}P_l'.
\]

The symbol # denotes Schwarz reflection, reducing to conjugation on the real interval. At every nonresonant degree the outgoing coefficient c_l=u_l+i v_l must satisfy

\[
y_l(R)u_l+j_l(R)v_l=d_{R,l},\qquad R=a,b.
\tag{2.1}
\]

For all sufficiently large l, y_l(a) is nonzero. Define

\[
r_l=\frac{y_l(b)}{y_l(a)},\quad
\Delta_l=d_{b,l}-r_ld_{a,l},\quad
B_l=j_l(b)-r_lj_l(a).
\tag{2.2}
\]

Then, exactly,

\[
v_l=\Delta_l/B_l,\qquad
u_l=(d_{a,l}-j_l(a)v_l)/y_l(a),
\]

\[
z_l:=c_lh_l(a)
=\frac{j_l(a)}{y_l(a)}d_{a,l}
-\frac{|h_l(a)|^2}{y_l(a)B_l}\Delta_l+i d_{a,l}.
\tag{2.3}
\]

Thus the decisive quantity is the **whole two-radius residual**, not either load or a single quadratic summand.

Let D_l=(2l-1)!!, E_l=(2l+1)!! and

\[
\chi_l=\frac{a^{l+1}b^l}{D_lE_l},\qquad e_l=\Delta_l/\chi_l.
\tag{2.4}
\]

The fixed-radius asymptotics justified in the retained c006 note give

\[
j_l(R)=R^l/E_l\,[1+O(l^{-1})],\quad
y_l(R)=-D_lR^{-l-1}[1+O(l^{-1})].
\]

Consequently r_l=(a/b)^{l+1}[1+O(l^{-1})], B_l=b^l/E_l[1+O(l^{-1})], because the relative subtraction in B_l is O((a/b)^{2l+1}). In particular

\[
\chi_l\frac{|h_l(a)|^2}{y_l(a)B_l}\longrightarrow-1.
\tag{2.5}
\]

The sequences d_{a,l},d_{b,l} are rapidly decreasing (indeed entire-angular coefficients), while j_l(a)/y_l(a) is bounded and tends to zero. Equations (2.3)-(2.5) therefore prove the equivalence

\[
z_l\text{ rapidly decreasing}
\quad\Longleftrightarrow\quad
\Delta_l/\chi_l\text{ rapidly decreasing}.
\tag{2.6}
\]

Here rapid decrease means bounded l^M times the absolute value for every fixed nonnegative integer M. Multiplication by the coefficient in (2.5), bounded above and away from zero eventually, preserves exactly this property; finitely many degrees do not matter.

This exposes the required cancellation explicitly: the residual must be on a **two-double-factorial denominator** scale, with arbitrary additional negative powers. Mere entireness of d_a,d_b, or a one-double-factorial bound for Delta, is insufficient. Formula (2.6) is a new normalization of the input's central criterion, not a proof that the actual load passes or fails it.

## 3. A sufficient all-tail inequality that can actually be targeted

At indices where Delta_l is nonzero put

\[
Q_l=-(2l+3)(2l+5)\frac{\Delta_{l+2}}{\Delta_l}.
\tag{3.1}
\]

The double-factorials give the following exact relation, with no large-l approximation:

\[
\frac{|e_{l+2}|}{|e_l|}
=|Q_l|\frac{(2l+1)(2l+3)}{a^2b^2}.
\tag{3.2}
\]

Indeed chi_(l+2)/chi_l equals a^2b^2 divided by (2l+1)(2l+3)^2(2l+5). This proves (3.2) by direct cancellation.

**Conditional all-tail obstruction.** Suppose Delta_L is nonzero at one sufficiently large index, and for every later index of that parity,

\[
|\Delta_{l+2}|\ \ge\ \frac{|\Delta_l|}{(2l+3)(2l+5)}.
\tag{3.3}
\]

Then the central trace cannot be smooth. To prove this, (3.3) preserves nonzero coefficients and implies |Q_l|>=1. Since a<5,b<8, the multiplier in (3.2) is greater than l^2/400. It is eventually greater than 2, so |e_l| grows at least geometrically on that infinite parity sequence. It is not rapidly decreasing, and (2.6) excludes a smooth central trace. No sign assumption and no precise asymptotic constant are needed.

In particular, the finite scan establishes a nonzero base at L=699. A proof of (3.3) for every odd l>=699 would now be a sufficient genuinely infinite completion. The scan does **not** prove that inequality beyond its checked window. This is a concrete new proof target, not an assertion that the target is true.

A second analytic diagnostic is available. If z is rapidly decreasing, the exact lower Hankel bound gives

\[
|v_l|\le |c_l|\le C_Ml^{-M}a^{l+1}/D_l.
\tag{3.4}
\]

Hence the ordinary generating series V(zeta)=sum_(l>=2) v_l zeta^l must be entire: the majorant has successive ratio asymptotic to a|zeta|/(2l). A proved finite-radius singularity, or a positive value of limsup |v_l|^(1/l), would therefore also exclude smoothness. Conversely, entireness of this generating series alone is not claimed sufficient for (3.4). This supplies another precise analytic condition on the complete load, without an unjustified inference from the finite numbers below.

## 4. Exact commutator decomposition of the complete central load

This section is **new analytic input in this pass**, suggested by root and independently derived here. It has not received a fresh native verifier assessment.

Fix R and write M for multiplication by 1-t^2. Let Lambda_0 act diagonally on P_l, and Lambda_2 act diagonally on P_l'', with the common radial symbol

\[
\lambda_l(R)=h_l'(R)/h_l(R)=\alpha_l(R)+i\beta_l(R).
\]

Both alpha and beta are real multipliers. The Wronskian gives

\[
\beta_l(R)=\frac{1}{R^2|h_l(R)|^2}>0.
\tag{4.1}
\]

Denote the corresponding real diagonal operators by alpha_0,alpha_2,beta_0,beta_2. The exact first-order identities, including the plane residual, are

\[
P=\Lambda_0(MK^\#)+G,\qquad L=\Lambda_2K,
\quad
G=\sum_{l\ge0}\frac{-i(2l+1)i^l}{R^2h_l(R)}P_l.
\tag{4.2}
\]

Define the real operator

\[
C_R=\alpha_0M-M\alpha_2.
\tag{4.3}
\]

Then the complete exact identity is

\[
\begin{split}
\frac{\kappa_R}{2}d_R
={}&\frac{K C_R(K^\#)-K^\# C_R(K)}{2i}\\
&+\operatorname{Re}\{K\beta_0(MK^\#)+M K^\#\beta_2K\}
+\operatorname{Im}(KG).
\end{split}
\tag{4.4}
\]

**Proof.** Substitute (4.2) in Im(KP+MK#L). Its alpha part is Im[K alpha_0(MK#)+M K# alpha_2K]. Its Schwarz conjugate is K# alpha_0(MK)+M K alpha_2K#, since the alpha operators have real coefficients. Subtracting gives K(alpha_0M-Malpha_2)K#-K#(alpha_0M-Malpha_2)K. Division by 2i is the first line of (4.4). The remaining radial terms are i times K beta_0(MK#)+M K# beta_2K; Im(iH)=Re H. The remaining incident term is Im(KG). This proves every sign and factor. All series are convergent with derivatives, so these operations are valid for the full input functions, not merely polynomials.

### Exact strictly degree-lowering matrix

Put k_l=h_l(R)Y_l/h_l(a), so K=sum_(l>=2) k_l P_l''. The retained all-degree identity is

\[
MP_l''=-l(l-1)P_l+2\sum_{0\le j<l,\ j\equiv l\ (2)}(2j+1)P_j.
\]

Applying (4.3) term by term gives

\[
C_RK
=2\sum_{j\ge0}(2j+1)
\left[\sum_{\substack{l>j\\l\equiv j\ (2)}}
(\alpha_j-\alpha_l)k_l\right]P_j.
\tag{4.5}
\]

The diagonal term cancels **exactly**. The only matrix entries are j<l, of the same parity; j=0,1 are retained. In matrix language this is strictly triangular with respect to increasing degree, mapping each input degree only to lower output degrees. Calling it “lower triangular” without declaring the row/column ordering could be ambiguous; equation (4.5) is the authoritative convention.

For a fully explicit projection, define the rational polynomial integral

\[
\mathcal G_{n;mj}=\frac{2n+1}{2n(n+1)}
\int_{-1}^1(1-t^2)P_n'(t)P_m''(t)P_j(t)\,dt.
\]

The alpha contribution to d_(R,n) is exactly

\[
\frac4{\kappa_R}
\sum_{m,l\ge2}\ \sum_{\substack{0\le j<l\\j\equiv l\ (2)}}
(2j+1)(\alpha_j-\alpha_l)
\operatorname{Im}(k_m\overline{k_l})\mathcal G_{n;mj}.
\tag{4.6}
\]

All sums converge absolutely on the real interval, by the first-order factorial bounds and polynomial derivative estimates. Orthogonality and parity imply G_(n;mj)=0 unless n<=m+j-1 and n+m+j is odd. Thus a contributing term also has n+m+l odd. These exact rules can be used before any asymptotic estimate.

### What the decomposition does not authorize

The alpha diagonal cancellation does not eliminate the commutator, nor prove its complete high-degree projection nonzero. Positivity of beta_l is not a sign theorem for a higher Legendre coefficient of the quadratic beta expression. Its rapidly decaying symbol also does not by itself make that entire product negligible: a fixed low beta mode can multiply a high K mode and contribute at high total degree. The plane residual G must remain present. Finally, the a and b projections must still be combined into Delta_l. Any claimed leading term needs errors after **all three terms of (4.4)** and the two-radius subtraction, not an estimate of one favorable summand.

## 5. The one new full-tail computation

Command: run `scan_rescaled_defect.py` with the existing Rethlas Python. It performed one finite solve at N=1024 and precision 12288 bits, then enclosed the true infinite-load coefficients for every 2<=l<=700. Runtime was about 80.12 seconds. No additional solve was used to produce the postprocessing file.

The source-controlled engine is the captured author polynomial probe up to its output section, with its data directory changed to the independent snapshot and its dense parity solves replaced by interval Thomas elimination for the identical tridiagonal matrices. Every pivot excludes zero, and every finite row residual contains zero. These facts certify the finite interval solve; they do not alone establish the infinite load.

For the latter, the code reevaluates the all-index bounds from CORE_PROOF 6.1-6.3 at J=1025. It checks the finite solution sup<10^6, all six weighted-ratio bounds, and uses the retained inverse norm<2000. It obtains

\[
\|S-S^N\|_\infty<2\cdot10^{-1709},
\]

with full central sup errors less than 5e-1685 at a and 8e-1685 at b. The projection radius (2l+1)ec_R/2 is added before calculating Delta, c and z. Both quadratic products and the omitted physical incident derivative/correction are included. The actual saved finite intervals are rounded outward for readable display; inequality flags are evaluated before that display conversion.

The one solve and its entire calculation are reproducible from `scan_rescaled_defect.py`, `DERIVED_FINITE_ENGINE.py`, the ten captured input files and the existing python-flint installation. `analyze_scan.py` only reads the saved intervals.

### Results that distinguish possible continuations

- All 699 defects, 2<=l<=700, exclude zero. This is a finite window, not an infinite subsequence.
- All 599 computed two-step trace ratios, l=100,...,698, are greater than 1.
- For every odd l=101,...,697, 50<Q_l<100.
- A fixed positive-phase cone for all even indices is already false: Q_558=9.64780372554..., Q_560=-284.6448651235..., and Q_562=139.7298134649.... The sign change is contained in the **full infinite-load** enclosures, not just the truncated polynomial. It does not contradict the weaker absolute-value condition (3.3).
- For all 300 odd indices l=101,...,699, the post hoc normalized quantity (-1)^((l+1)/2) v_l/l^15 lies strictly between 2e-16 and 4e-16. This finite envelope is evidence worth explaining analytically, but exponent 15 was selected after inspecting the data. No nonzero limiting constant, eventual envelope, rational generating function, or pole has been proved.

Selected values (rounded summaries; full interval records are retained):

| l | log10 magnitude of z_l | Q_l | (-1)^((l+1)/2) v_l/l^15, odd only |
|---:|---:|---:|---:|
| 101 | 137.0930835 | 83.32986367 | 2.76767224e-16 |
| 201 | 323.4498667 | 68.80842941 | 2.53905346e-16 |
| 301 | 530.5366887 | 65.94493146 | 2.20032479e-16 |
| 401 | 751.6523146 | 64.38889872 | 2.30632774e-16 |
| 501 | 983.2935193 | 63.39045909 | 2.40464484e-16 |
| 601 | 1223.3804513 | 62.71400987 | 2.41182770e-16 |
| 699 | 1465.5242886 | outside scan | 2.33899911e-16 |

The scan reproduces the previous l=200 value as an overlap check, but that is not its research conclusion. The new information is the residual scale, its parity behavior, the actual failed even sign cone, and the candidate odd normalization. Huge finite coefficients remain consistent with smoothness.

## 6. Precise unfinished work and next usable input

There is currently no proof of (3.3), a nonzero actual all-l asymptotic, or a finite-radius singularity of the actual v-generating function. The input's first-order Y_l asymptotic alone does not supply one: products with reflected phases, strict triangular commutator terms, low beta modes, G, and the outer-minus-inner subtraction can all matter. The verified l=1 flux cancellation remains a warning that removing one component can reverse the conclusion.

The next author can work directly from (4.4)-(4.6) to bound the **complete** residual difference needed in (3.3), or derive an actual generating-function/asymptotic statement that violates (3.4). It is sufficient to close one infinite parity tail; a fixed sign on both parities is not required and the naive even version has already failed at l=560. Merely extending a finite table or fitting l^15 would leave the mathematical gap unchanged.

If a full-tail inequality is proved, its consequence is nonexistence of a smooth second-order outgoing central trace for this one c006 tangent, hence no C2 equal-data path having exactly this first derivative and prescribed incident interpolation. It is not a proof about all tangents, all auxiliary bases, or the original coefficient-one plane endpoint.

## 7. Files and preservation

- `READ_MANIFEST.json`, `C006_MANIFEST.json`: actual captured source bytes, time and SHA.
- `snapshot/`: private unchanged source copies.
- `scan_rescaled_defect.py`, `DERIVED_FINITE_ENGINE.py`: the one new mathematical computation.
- `RESCALED_DEFECT_SCAN.json`: full-load intervals and ratio flags, finite window only.
- `analyze_scan.py`, `SCAN_ANALYSIS.json`: deterministic postprocessing, including the contrary even-mode evidence.
- `NEXT_NATIVE_INPUT.md`: concise handoff preserving all quantifiers and source ownership.
- `CHECKSUMS.sha256`: sealed file hashes, excluding itself.

This report contains new derivations and a new calculation. It must not be represented as old c006 content, an author source update, or a fresh native verifier verdict.
