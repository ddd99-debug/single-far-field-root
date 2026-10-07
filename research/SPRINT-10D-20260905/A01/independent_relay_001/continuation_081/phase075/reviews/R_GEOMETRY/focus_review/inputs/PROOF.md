# C2 focus: exact beta3 widths, legal escapes, and the A2 amplitude screen

RH_MODE=RETHLAS_ONLY. All files here are additive to the frozen first-round C2 packet. The earlier phrase “verification pending” meant **NOT_REQUESTED / awaiting lead selection**: no C2 independent verifier request had been dispatched at that time. C2 has made no verifier call; the lead owns the actual request state. Arithmetic replays below are not independent mathematical verifier requests.

This is a scoped geometric/physical-obstruction proof, not a full solution of the original obstacle problem. There is no claim about a newly computed physical response or far-field decrease.

## 1. Exact input and the beta3 certificate

The exact A1 STATEMENT was parsed as rational strings, with Unicode minus normalization and explicit token boundaries separating “eta” from “beta”. Let beta2 be the frozen input in the first C2 packet. A1 adds
\[
\eta_+=(-6159317/125000000,\;202073909/500000000,\;0,\ldots,0),
\]
and
\[
\eta_-=(0,\;-6777881/1000000000,\;0,0,0,0,0,\;-356188033/500000000,\;0).
\]
Thus beta3 is exactly
\[
\begin{aligned}
\beta_+^3={}&[-0.08714675663511271,\;1.2810722682230195,\;-.2,\;-.2,\;-.2,\;-.2,\;-.2,\;-.2,\;-.2],\\
\beta_-^3={}&[-.2,\;.6055706029476737,\;-.2,\;-.2,\;-.2,\;-.2,\;-.2,\;.9273929928037537,\;1.8].
\end{aligned}
\]
The radius is \(6+\sum\beta_jB_j^8((1+\mu)/2)\), NOT its square, about centers \(\pm2e_3\). All these are exact decimal rationals.

The complete ray-root algorithm and analytic radial derivative estimate in the frozen C2 PROOF, Lemmas1–2, apply to every vector in the original box \([-1/5,9/5]^9\). They are reused through an unmodified local copy, width_kernel.py, of the exact integer interval functions. At each of2001 origin direction cosines \(\eta_j=(j-1000)/1000\), 38 sign-certified bisections bracket each root. The uniform radial derivative bound is220 on each body, hence440 on a directed difference. Adding the exact unsampled allowance440/2000 gives
\[
L_+(\beta^3)\le
B=\frac{7627861917771}{3435973836800}<\frac94.
\tag{1}
\]
This is the SAME certified upper bound as beta2; it is newly computed from beta3, not copied from the old output. The reverse width is bounded by
\[
L_-(\beta^3)\le \frac{28224097599517}{6871947673600}.
\]
It is already larger than pi, because the negative-axis reverse gap is exactly
\(3.88714675663511271>\pi\). The positive-axis gap is exactly2.

The exact sources, inputs, rows, and actual log are certify_focus_widths.py, beta3_width_certificate.json, and focus_widths_raw.log. The code does not accept floating-point root signs.

Consequently the complete Dirichlet eigenspace at normalized frequency1 in the actual positive defect remains zero:
\[
\ker(-\Delta_{D_+^3\setminus\overline{D_-^3},D}-1)=\{0\}.
\]
This is an all-mode conclusion, by the frozen full radial-Poincare and actual-field restriction proof, not an assertion based on the reverse defect or a finite spectral fit.

## 2. Two distinct proposed departures, preserved separately

Write \(e_j\) for a coefficient unit vector. The first departure is
\[
\widehat\beta_+=\beta_+^3+\tfrac12e_0,\qquad
\widehat\beta_-=\beta_-^3-\tfrac85e_8. \tag{2}
\]
The later repair is a separate endpoint and a separate segment:
\[
\beta_+^{\rm rep}=\beta_+^3+\tfrac7{10}e_0+\tfrac25e_1,\qquad
\beta_-^{\rm rep}=\beta_-^3-\tfrac85e_8. \tag{3}
\]
No proof or output for (2) was overwritten by (3).

For (2), plus coefficients j0,j1 are
\(0.41285324336488729,1.2810722682230195\).
For (3), they are
\(0.61285324336488729,1.6810722682230195\).
Both minus j8 coefficients are \(1/5\). All other coordinates equal beta3. Every coefficient of both endpoints lies in \([-1/5,9/5]\); convexity keeps the entire straight coefficient segment in that box.

Their exact directed axis gaps are:
\[
\begin{array}{c|c|c}
 &+\!e_3\text{ gap }\rho_+-\rho_-&
-\!e_3\text{ reverse gap }\rho_--\rho_+\\ \hline
(2)&18/5&338714675663511271/10^{17}\\
(3)&18/5&318714675663511271/10^{17}.
\end{array}
\tag{4}
\]
Both entries in each row exceed22/7, hence exceed pi. The classical bound \(\pi<22/7\) follows directly from
\(\int_0^1 x^4(1-x)^4/(1+x^2)\,dx=22/7-\pi>0\).
Therefore neither orientation can be excluded by the earlier directed-width-at-most-pi criterion at either endpoint.

This does NOT prove resonance, nonzero spectral multiplicity, normal-trace matching, or far-field equality. Passing a necessary geometric screen is not a sufficient condition.

Whole-direction interval certificates were also executed:
\[
L_+((2)),L_+((3))
\le \frac{26250840113317}{6871947673600},
\]
\[
L_-((2))\le\frac{12394346846921}{3435973836800},\qquad
L_-((3))\le\frac{23413734228067}{6871947673600}.
\]
The exact axis bounds (4), not a sampled maximum, establish passage beyond pi. Full rows are in escape_width_certificate.json and repair_width_certificate.json.

The lead reported that a diagnostic physical norm for (2) worsened relative to beta3. C2 has not recomputed or certified that response; it is recorded only as the operational reason for considering (3). Neither response sign is a premise of this geometric proof.

## 3. Legality and exact added costs of the two straight segments

These facts follow from the coefficient box, rather than a new physical field computation. Put \(r=6+\sum\beta_jB_j^8\). Bernstein positivity gives
\(29/5\le r\le39/5\), \(|r_\mu|\le8\), and \(|r_{\mu\mu}|\le56\). The surfaces are real analytic, positive radial graphs about their own centers. For \(c=\pm2\), their outward nonunit normal obeys
\[
x\cdot n=r+c\mu-\frac{cr_\mu}{r}(1-\mu^2)
\ge r-2-\frac{16}{r}\ge151/145>0.
\]
Thus they are also strictly radial about0. Individual and common exteriors are connected.

They contain \(B_{19/5}(0)\), their closures lie in \(B_{49/5}(0)\subset B_{10}\), and the union contains the closed \(B_5\) in its interior. For the latter, choose the center having the sign of \(x_3\); when \(|x|\le5\), its distance is at most \(\sqrt{29}<29/5\).

For \(P_\pm=\overline B_{1/4}(\pm(15/2)e_3)\), every point is at distance at most23/4 from its own center. Since every radius is at least29/5, own-side clearance is at least1/20. Its distance from the opposite center is at least37/4; since every opposite radius is at most39/5, opposite-side clearance is at least29/20. Thus both exclusive balls and distinctness persist throughout both complete segments.

A direct reach estimate is also uniform. Along a unit-speed great circle, \(|r'|\le8\), \(|r''|\le64\), so \(|X''|\le439/5\). A chord over angular distance \(s\le\pi\) has length at least \((58/(5\pi))s\). Orthogonality of \(X'\) to the surface normal gives
\[
|\nu_X\cdot(X(\eta)-X(\omega))|\le(439/10)s^2.
\]
Hence the squared-chord to twice-normal-projection ratio is at least
\[
\frac{3364}{2195\pi^2}>\frac3{20},
\]
using \(\pi^2<10\). If a point at smaller distance had two nearest boundary points, subtracting the two squared distances and using its normal displacement at one minimizer would contradict this bound. Therefore reach exceeds3/20.

For (2), the material radial velocities are \(\frac12B_0\) and \(-\frac85B_8\). For (3), they are \(\frac7{10}B_0+\frac25B_1\) and \(-\frac85B_8\). If \(u=(1+\mu)/2\), then
\[
\frac7{10}B_0+\frac25B_1=(1-u)^7(\tfrac7{10}+\tfrac52u),
\]
whose derivative is \((1-u)^6(-12/5-20u)\le0\). Its maximum is exactly7/10 at the south pole. Therefore the exact additional integral of the maximum material speed across the two surfaces is8/5 for EACH segment. The sums of the two separate sup-speed integrals are21/10 for (2) and23/10 for (3).

For THESE SPECIFIC axisymmetric segments the maximum normal-speed integral is also exactly8/5: normal speed is bounded by material speed everywhere, and the bound is attained at the minus north pole, where the normal is radial throughout the segment. This is a direct computation, not an inferred general conversion between origin-radial and normal costs.

At the axis points the origin-radial departures from beta3 are exactly:
- (2): plus outward1/2 on \(-e_3\), minus inward8/5 on \(+e_3\);
- (3): plus outward7/10 on \(-e_3\), minus inward8/5 on \(+e_3\).

Thus their sums of origin-radial L-infinity departures are at least21/10 and23/10, respectively. This is a lower bound on those origin-radial norms, not a false identification with the own-center graph norm.

All lengths and costs divide by the original k under \(x=k^{-1}Ry\), \(Re_3=d\). The coefficient-one incident plane is unchanged by this normalization.

## 4. The exact A2 geometry and its full-amplitude envelopes

A2 starts at beta2, not beta3. Its radii are
\[
r_{\sigma,t}(\mu,\phi)=r_{\sigma,0}(\mu)+tH_\sigma(\mu)\cos(2\phi),
\quad |t|\le2,
\]
with an arbitrary relative azimuth rotation allowed on the minus side, and
\[
\begin{aligned}
H_+&=(1-\mu^2)(59P_0-42P_1+19P_2+P_3-11P_4)/100,\\
H_-&=(1-\mu^2)(-59P_0+39P_1+24P_2-78P_3+35P_4)/100.
\end{aligned}
\]
The Legendre polynomials here have their usual explicit degree-at-most-four expressions. The following exact degree8 Bernstein coefficient arrays represent \(H_\pm\) on \([-1,1]\):
\[
h_+=[0,27/50,341/350,221/350,218/875,31/100,167/350,13/100,0],
\]
\[
h_-=[0,39/200,-367/175,-2291/1400,-82/875,439/1400,-11/35,-39/200,0].
\tag{5}
\]
The code obtains them by exact power expansion under \(\mu=2u-1\), followed by
\(b_j=\sum_{\ell\le j}a_\ell\binom j\ell/\binom8\ell\).
No fit is involved.

Consider the larger pointwise parameter range
\(r_\sigma(\mu,\tau)=r_{\sigma,0}(\mu)+\tau H_\sigma(\mu)\), \(-2\le\tau\le2\).
Every actual A2 radius, including every relative azimuth rotation, lies in this range at each point. The two endpoint radial bodies \(\tau=\pm2\) are axisymmetric envelopes about the same respective centers.

### Exact star-shapedness computation

For \(c=\pm2\), define
\[
Q(\mu,\tau)=r^2+c\mu r-c(1-\mu^2)r_\mu.
\tag{6}
\]
For the full, possibly nonaxisymmetric A2 surface, \(x\cdot n=Q/r\): the azimuthal derivative contributes nothing to \(e_3\cdot\nabla_Sr\), so it does not alter (6).

certify_quadrupole_starshape.py subdivides \([-1,1]\times[-2,2]\) into256 by64 exact rectangular cells. On each, de Casteljau evaluation of \(r\) and its degree7 derivative, using integer outward intervals with denominator \(S=2^{100}\), encloses Q. Both minima are strictly positive:
\[
Q_+\ge22820508706290872195875560794339/S,
\]
\[
Q_-\ge19324295806867339534593315276957/S.
\]
The exact radius lower bounds are respectively
\(5876720730662142601064736902923/S\) and
\(4844719112879111724521156937028/S\), both greater than2.
Thus all surfaces contain0 and are strictly origin-star-shaped, including the four endpoint envelopes and the actual nonaxisymmetric walls.

The same exhaustive interval calculation gives global bounds \(a\le r\le b\), \(|r_\mu|\le M\), and \(Q\ge q>0\), stored as exact integers in quadrupole_starshape_certificate.json. At an origin-ray root, \(s\le b+2\), and
\[
F_s=\frac{Q}{rs}\ge\frac{q}{b(b+2)},\qquad
|F_\eta|\le\frac{2(b+2)}a+
M\left(\frac{b+2}a+\frac{2(b+2)}{a^2}\right).
\]
Taking exact rational ratios and ceilings yields uniform origin-direction derivative bounds112 for every plus envelope and164 for every minus envelope. They cover the entire parameter range, not merely the endpoint values.

### Envelope reduction and exact width

For each side, the actual body contains the intersection of its two endpoint bodies and is contained in their union: its radius is pointwise between the endpoint radii. Since all are origin-radial, the actual origin radius lies between the minimum and maximum of their two endpoint origin radii. Consequently, for every \(|t|\le2\), every relative rotation, and every origin direction,
\[
\rho_+^{\rm actual}-\rho_-^{\rm actual}
\le \max(\rho_+^{-2},\rho_+^{2})
-\min(\rho_-^{-2},\rho_-^{2}). \tag{7}
\]
The right side is axisymmetric and Lipschitz in the origin cosine with constant112+164=276.

certify_quadrupole_width.py brackets all four envelope roots at each of2001 exact direction cosines. The initial interval is [1,11]; the exact global radius bounds certify the endpoint signs, and each sign is also checked by interval arithmetic. Adding276/2000 for all unsampled directions proves
\[
L_{\mathrm{envelope},+}\le
B_Q=\frac{36730560315517}{17179869184000}
<\frac{11}{5}<\pi. \tag{8}
\]
The four-root rows and complete source are preserved. This is an exact whole-direction bound; the preliminary floating-point selector is not used.

## 5. Physical meaning of the A2 screen

The positive-axis gap of every A2 pair is exactly2 because \(H_\pm(\pm1)=0\); rotating about the axis does not change this. Thus its positive exclusive region is nonempty.

For completeness the carrying all-mode argument is recalled. Along an origin ray interval \((a,b)\) of a positive defect, for \(v\in C_c^\infty\) set \(w=rv\). Integration by parts gives
\(\int_a^b r^2|v_r|^2=\int_a^b|w'|^2\).
The one-dimensional Dirichlet inequality and nonnegative angular energy imply
\[
\int_\Omega|\nabla v|^2
\ge\frac{\pi^2}{L_+^2}\int_\Omega|v|^2.
\]
Density extends this to H01, independently of the regularity of the crossing seams. Hence (8) excludes the COMPLETE Dirichlet eigenspace at1 on every positive-defect component, with
\(\lambda_1\ge\pi^2/B_Q^2>25\pi^2/121>1\).

If two actual unit-plane far fields agreed, outgoing Rellich and connected common exterior would give equality of the two total fields there. The actual minus field, restricted to the positive defect, would vanish on its whole boundary: its own wall by the sound-soft condition, the exposed plus wall by equality from the common exterior, and crossings by continuity. The frozen C2 PROOF Lemma5 supplies the complete crossing-seam H01 justification: extend the minus field by zero through its own smooth wall, obtain a Lipschitz extension, and cut off at distance epsilon from the defect boundary using \(|U|\le C\,\mathrm{dist}(\cdot,\partial\Omega)\). No solid continuation is assumed.

The resulting nonzero actual field would be a Dirichlet eigenfunction at1, contradicting the complete spectral bound. It cannot vanish identically in the nonempty defect because interior unique continuation in its connected physical exterior would force a plane-plus-outgoing field to vanish at infinity.

Thus the ENTIRE stated A2 amplitude range, including every relative azimuth rotation, cannot be an exact same-data endpoint. This is a finite-family physical exclusion derived from geometry, not a physical norm or Hessian claim. It does not forbid finite far-field norm decreases within that family.

## 6. Reproduction, failures, and scope

Run the four geometry producers in this directory:
~~~powershell
python certify_focus_widths.py
python certify_repair_width.py
python certify_quadrupole_starshape.py
python certify_quadrupole_width.py
python replay_focus_endpoints.py
~~~
Use the permitted installed interpreter path in the task contract. No installation or alternative runtime is needed. The replay uses independent Fraction arithmetic and a140-bit rational square-root enclosure, checking all beta3, escape, repair, and four-envelope root endpoint signs.

Two initial focus input-handling failures were preserved: a wrong relative A1 path and an “eta” match inside “beta”. Both stopped before producing an accepted certificate. A preliminary quadrupole selector initially had an extra copied coefficient in the minus list; that selector and its output were rejected and preserved, then replaced by direct import of the frozen exact nine-entry arrays. No accepted certificate or conclusion depends on it. Failed versions and actual logs remain queryable.

The physical-response status of both departures is uncomputed by C2. Crossing the width screen does not prove that either departure improves the complete physical residual, much less attains zero. The original arbitrary-obstacle problem remains unresolved. The first remaining physical arrow is full same-unit-plane Cauchy matching beyond the necessary width screen.

## Scoped conclusion

At the exact A1 beta3 endpoint the positive complete eigenspace at the incident frequency is still zero. The two specified coefficient departures are fully legal, preserve the original protected margins, have exact additional maximum material and normal cost8/5, and pass both directed-width necessary tests. Conversely, A2's full stated amplitude/rotation family remains inside the exact positive-width envelope (8), so cannot yield a same-data endpoint. These statements scale to the originally fixed k,d with lengths and costs divided by k and eigenvalues multiplied by k². They neither select a new incidence nor solve the original unrestricted problem.

