# Exact geometric window for the fixed beta3 repaired direction

RH_MODE=RETHLAS_ONLY. Model policy gpt-6-astra/ultra; effective backend identity UNVERIFIED. This is a bounded dependent C2 calculation. No response solve, verifier call, descendant, parameter search, or change to frozen parent artifacts occurred.

## 1. Fixed segment and exact selected parameter

Use normalized coordinates k=1,d=e3 and the SAME coefficient-one plane wave. The starting beta3 coefficients and repaired direction are exactly those of A1/focus_departure/STATEMENT.md:
\[
b_+=\tfrac7{10}e_0+\tfrac25e_1,\qquad b_-=-\tfrac85e_8.
\]
The two whole-wall radii about centers \(\pm2e_3\) are
\[
r_\pm(t,\mu)=6+\sum_{j=0}^8(\beta_{\pm,j}^3+t b_{\pm,j})B_j^8((1+\mu)/2),
\quad 0\le t\le1.
\]
All coefficients throughout this segment lie in the original box \([-1/5,9/5]\), as proved in the frozen focus packet. In particular the bodies are positive radial bodies both about their own centers and about0, with the protected distinctness margins.

Only the assigned value \(t_*=3/10\) was computed. Its plus j0,j1 coefficients are exactly
\[
0.12285324336488729,\qquad1.4010722682230195,
\]
and its minus j8 coefficient is \(33/25\); all other entries equal beta3. WIDTH_CERTIFICATE.json records every coefficient as an exact rational. The replay checks that the increments are precisely \(21/100,3/25,-12/25\), so no nearby parameter or different direction was substituted.

## 2. Whole-direction exact width certificate

Let \(\rho_\pm(t,\omega)\) denote origin-radial radii, and put
\[
L_+(t)=\sup_{\omega\in S^2}(\rho_+(t,\omega)-\rho_-(t,\omega))_+.
\]
The exact outward algorithm is the frozen C2 ray-root algorithm, copied into this subdirectory. Its carrying estimates are recalled to fix the scope. For every coefficient vector in the original box,
\[
29/5\le r\le39/5,\quad |r_\mu|\le8,
\]
and the local outward nonunit normal satisfies
\[
x\cdot n=r+c\mu-\frac{c r_\mu}{r}(1-\mu^2)\ge151/145>0,\qquad c=\pm2.
\]
Thus each origin ray has exactly one transverse outward wall crossing. With origin-ray cosine \(\eta\), define
\[
q(s,\eta)=\sqrt{s^2+4-2cs\eta},\quad
\mu=(s\eta-c)/q,\quad F(s,\eta)=q-r(\mu).
\]
At a root, \(F_s>1/10\) and \(|F_\eta|\le18500/841\), so
\(|\partial_\eta\rho_\pm|<220\). Hence the directed difference has Lipschitz constant440. These estimates use the actual current radius polynomial, not a sphere base.

certify_linear_window.py encloses both roots at each of2001 exact points
\(\eta_j=(j-1000)/1000\). Each root uses38 bisections, exact rational coefficients, integer outward intervals of denominator \(S=2^{100}\), de Casteljau evaluation, and integer square-root bounds. A bracket endpoint is accepted only with a strict certified sign of F. No floating-point sign enters.

The maximum grid upper numerator is
\[
3143773488597737315518604378112
\]
over denominator
\[
1267650600228229401496703205376.
\]
Adding the unsampled allowance \(440/2000\) proves
\[
L_+(3/10)\le
B_*:=\frac{4638564679723}{1717986918400}<3<\pi. \tag{1}
\]
The maximizing grid index is2000, but no claim that the true maximum occurs there is needed. The positive-axis gap is exactly \(62/25\).

The independent replay uses Fraction arithmetic with a140-bit rational square-root enclosure and rechecks all8004 saved root endpoint signs. It also recomputes the rational bound (1). The complete source, all root brackets and actual raw logs are preserved.

## 3. Independent set and radial monotonicity proof

For every local direction, \(B_j^8\ge0\), hence
\[
\partial_t r_+=\tfrac7{10}B_0+\tfrac25B_1\ge0,\qquad
\partial_t r_-=-\tfrac85B_8\le0.
\]
Because the own centers remain fixed, this pointwise ordering of their own-center radial functions gives actual set inclusions
\[
D_+(s)\subseteq D_+(t),\qquad
D_-(t)\subseteq D_-(s),\qquad 0\le s\le t\le1. \tag{2}
\]
These are inclusions of the whole physical solids, not merely comparisons of selected boundary points.

All these bodies are also origin-radial. Intersect (2) with each fixed origin ray: the intersections are intervals from0 to their radial endpoints. It follows that
\[
\rho_+(s,\omega)\le\rho_+(t,\omega),\qquad
\rho_-(s,\omega)\ge\rho_-(t,\omega).
\]
Therefore the directed difference, its positive part, and its supremum \(L_+(t)\) are nondecreasing. Combining this with (1),
\[
L_+(t)\le B_*<3<\pi,\qquad 0\le t\le3/10. \tag{3}
\]

Equivalently the open positive discrepancy domains
\(\Omega_+(t)=D_+(t)\setminus\overline{D_-(t)}\)
satisfy \(\Omega_+(s)\subseteq\Omega_+(t)\). They are nonempty throughout: their positive-axis gap is exactly \(2+(8/5)t\ge2\).

## 4. Complete spectral and physical consequence on the initial window

For a positive origin-radial discrepancy of maximum interval length L, the exact substitution \(w=rv\) gives
\[
\int_a^b r^2|v_r|^2\,dr=\int_a^b|w'|^2\,dr
\ge\frac{\pi^2}{(b-a)^2}\int_a^b r^2|v|^2\,dr.
\]
Integrating over all directions, adding the nonnegative angular energy, and taking H01 closure gives
\[
\lambda_1(\Omega_+(t))\ge\frac{\pi^2}{B_*^2}>1
\quad(0\le t\le3/10). \tag{4}
\]
This includes every mode and every connected component, even when the two smooth walls form rough intersection seams. Thus the COMPLETE eigenspace at1 and its normal-trace space are zero throughout this window.

The carrying physical implication is the full C2 PROOF, Lemmas3–6. It is recalled here rather than replacing the physical field with a cavity eigenfunction. Equal full far fields would give equality of the two actual unit-plane total fields on the connected common exterior. Restrict the actual minus field to \(\Omega_+(t)\); it is defined there physically, and its whole boundary trace is zero, by its own sound-soft wall and equality at the exposed plus wall. At crossings use continuity. The zero extension across its own smooth wall is Lipschitz, and a boundary-distance cutoff using \(|U|\le C\,\mathrm{dist}(x,\partial\Omega_+)\) puts the restriction in H01 even at rough seams. It would therefore be an eigenfunction at1, contrary to (4), unless zero. Interior unique continuation in its connected exterior and the plane-plus-outgoing asymptotic exclude that zero possibility.

Consequently no t in this initial window is an exact same-data endpoint. This does NOT exclude a decrease of its actual nonlinear residual.

## 5. Combination with the separately supplied actual first-order bounds

Let \(\Delta_0\) be the actual full far-field mismatch at beta3 and
\(A b=\Delta_b'(0)\) its actual outgoing derivative in this SAME fixed direction. Let \(J_0=\|\Delta_0\|^2\). The response dependency is A1/focus_departure/ACTUAL_REPAIR_BOUNDS.json, carried by A1's complete physical proof and supplied by the lead. C2 does not independently re-audit or solve that PDE calculation here.

The exact stored integer lower bounds, not their display floats, are
\[
\|A b\|\ge
\frac{959357755389439762328444140823098531660093284977011335660561653845755894620145}{2^{256}}
>\frac{207}{25},
\]
and
\[
J'(0)\ge
\frac{-2184963648680950673015007121210851929122892512454888741158837836206071839677742}{2^{256}}
>-19.
\]
The replay checks both rational threshold comparisons and stores the exact source records and SHA256 in LINEAR_INPUT_DEPENDENCY.json. The mathematical import is explicitly these actual-field inequalities with this normalization and direction; a finite fitted derivative would not suffice.

By the Hilbert-space identity,
\[
Q(t)-J_0:=\|\Delta_0+t A b\|^2-J_0
=tJ'(0)+t^2\|A b\|^2
>t\left[-19+\left(\frac{207}{25}\right)^2t\right],
\qquad t>0.
\]
The bracket at the prescribed boundary is exactly
\[
-19+(207/25)^2(3/10)=9797/6250>0.
\]
It is increasing in t, so
\[
Q(t)>J_0\qquad \text{for every }t\ge3/10. \tag{5}
\]
The physical-segment interpretation of (5) is restricted to the legal interval \(0\le t\le1\); as a statement about a fixed affine vector it is algebraically valid for all t above3/10.

Combining (3) and (5): every strictly contracting step predicted by this FIXED beta3 first-order b model, among \(0\le t\le1\), lies in \(0<t<3/10\), where the actual geometry is already screened by (4). In particular there is no first-order-contracting parameter along this ray that exits the certified initial interval or passes its spectral width barrier.

This is not a statement about the actual nonlinear \(J(t)\) for \(t>3/10\), about relinearizing at a later geometry, about another control, or about all endpoints of the b path. The nonlinear remainder can alter contraction outside the initial window, and no bound on it is supplied here.

## 6. Scaling, reproduction and first remaining arrow

For the original fixed k,d use \(x=k^{-1}Ry\), \(Re_3=d\). The incident amplitude remains one; widths divide by k, eigenvalues multiply by k², and squared far-field norms and (5) divide by k². The dimensionless parameter3/10 is unchanged.

Run certify_linear_window.py and replay_linear_window.py with
C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe.
There was exactly one selected parameter and no tuning. The certificate passed on its first computation, and failed bounds would have been retained rather than adjusted. No parent proof or checksum was edited.

The first open arrow is a certified nonlinear remainder analysis beyond t=3/10 sufficient to decide actual contraction. The original unrestricted inverse obstacle problem remains unresolved.

