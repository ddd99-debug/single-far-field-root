# R2 independent review of the frozen K40 equator object

Terminal verdict: **PROVED**, restricted to the exact source-specific statement bound below. This is this nonauthor review's mathematical conclusion, not a root-state promotion, a verifier-service verdict, a claim of formalization, or a general CB/SC result.

**First unsupported implication: none identified.** I reconstructed the entire analytical and physical argument, inspected both submitted programs, reproduced the original computation from byte-identical code, and independently recomputed every accepted cell with a different arithmetic implementation and different special-function evaluations. The conclusion does not rest on a program's success label.

**Literal statement/proof equivalence: yes.** Section 7 of PROOF.md contains the supplied STATEMENT.md text, with equality checked after line-ending/trailing-linebreak normalization. The proof establishes all its quantifiers and both corollaries. Its broad zero-wall corollary does not acquire the smoothness or connected-exterior assumptions needed only for the physical far-field corollary.

## 1. Exact object and independence

- Statement SHA256: `ebf8dd7116e7ac5ecce9aa427ee119926694bab3d7f59caab5d7da31b43b985d`.
- Proof SHA256: `c84a02e4e9976f8f6cf9af3ce1a2ff9bfec1e04df90178ac65e1142142a8d981`.
- Packet: `results/c018_topology/T003/submission01_equator/`.
- Role: R2, fresh NONAUTHOR context as assigned, fork none, no helpers or nested agents.
- RH_MODE: RETHLAS_ONLY. Requested model/effort: gpt-6-astra / ultra. Actual backend execution identity: UNKNOWN; the requested pair is not represented as independently attested runtime identity.
- Reads were confined to the permitted packet and this R2 directory. No author directory, stage result/resume, memory, other review, historical proof, or verifier output was read. No source URL was opened. Sources already supplied in the packet were sufficient for this audit.
- No Goal, Git/GitHub, device, account, service, installation, configuration, database, verifier, or memory action was issued. No mathematical packet file was modified.

See EXPOSURE.md for the precise unavoidable ambient and packet-internal historical labels. None is a premise. See RUNTIME_STATUS.json for returned requests and absence of pending work.

## 2. Complete theorem reconstructed

For **every** real k>0 and unit d in R^3, retain p(x)=exp(ik d·x) with coefficient one, set R=40/k, and define, on x != 0,

\[
U_R(x)=\sum_{l=0}^\infty(2l+1)i^l
\left[j_l(k|x|)-\frac{j_l(40)}{h_l^{(1)}(40)}h_l^{(1)}(k|x|)\right]
P_l\left(\frac{d\cdot x}{|x|}\right),
\qquad h_l^{(1)}=j_l+i y_l,
\quad P_l(1)=1.
\]

No order is discarded. The claimed and established conclusion is

\[
d\cdot x=0,\quad 0<k|x|<40\quad\Longrightarrow\quad\operatorname{Re}U_R(x)<0.
\]

It follows that there is no bounded open E containing 0, with its closure compactly contained in B_R, on whose **entire boundary** U_R vanishes. This allows nonspherical, nonstarshaped and irregular E and in particular excludes the stated smooth embedded-ball inner zero wall. For every smooth bounded material E satisfying those containment conditions and having connected exterior, its actual sound-soft far-field pattern for this **same p and k** differs from the sphere's pattern. Equality means equality of the full complex pattern, not intensity, finitely many directions, or an approximation. The theorem concerns fixed kR=40 only; it supplies no stability estimate or general CB/SC uniqueness.

The proof proves this exact source response, not a retuned source, a finite physical truncation, or an arbitrary pair of Helmholtz fields. Scaling t=k|x| accounts for all positive k; the Legendre variable accounts for every fixed d without changing its amplitude or phase.

## 3. Source, identities, convergence and regularity

The j_0,j_1,y_0,y_1 formulas in the proof fix the standard real spherical conventions. Differentiation and the order recurrence give

\[
(t^2f_l')'=[l(l+1)-t^2]f_l,\quad
j_l y_l'-j_l' y_l=t^{-2},\quad
f_l'=f_{l-1}-(l+1)f_l/t.
\]

The Wronskian prevents simultaneous vanishing of j_l and y_l on t>0, so every h_l(40) denominator is nonzero. The l=0 derivative is handled separately as f_0'=-f_1, as it must be in the code.

I checked the full identities (1)--(3), including their normalizations:

\[
j_l(t)=t^l\sum_{m\ge0}\frac{(-t^2/2)^m}{m!(2l+2m+1)!!},
\]
\[
h_l(t)=(-i)^{l+1}\frac{e^{it}}t
\sum_{m=0}^l\frac{(l+m)!}{2^m m!(l-m)!}(i/t)^m,
\]
\[
|h_l(t)|^2=\sum_{m=0}^l
\frac{(2m)!(l+m)!}{2^{2m}(m!)^2(l-m)!}t^{-2m-2}.
\]

The last coefficient is D_l^2, where D_l=(2l-1)!! and D_0=1. The modulus polynomial is not an asymptotic estimate: squaring the finite Hankel polynomial cancels odd powers. Independently checking the displayed third-order equation for H=j_l^2+y_l^2 yields

\[
s_{m+1}=\frac{(2m+1)(l-m)(l+m+1)}{2(m+1)}s_m,\qquad s_0=1,
\]

which gives exactly the asserted coefficients and their positivity. The finite Hankel formula follows from the same initial values and recurrence, so it does not depend on an undefined coefficient convention in the short source extract.

The supplied DLMF extracts correspond to paper_id DLMF-Ch10, equations 10.53.1, 10.49.6, 10.49.17 and 10.49.18; arXiv is not applicable. The proof also mentions 10.49.1. The 10.49.6 extract alone uses a_k(n+1/2) without defining it, but the explicit factorial coefficient and recurrence derivation in the proof remove that dependency. I checked mathematical content against those derivations, not the authenticity of a web download. Documentary limitations are recorded in Section 10.

The following bounds really follow:

\[
|j_l(t)|\le\frac{t^l}{(2l+1)!!}e^{t^2/[2(2l+3)]},\qquad
D_l t^{-l-1}\le |h_l(t)|\le D_l t^{-l-1}e^t.
\]

For the upper Hankel estimate, reversing its polynomial divides each coefficient by the last one and bounds the relative degree-j term by t^j/j!. The lower estimate follows from the positive modulus polynomial, not a potentially cancelling finite complex sum. Thus on any compact 0<a<=t<=b, a scattered summand is at most a constant times

\[
\frac{(2l+1)40^{2l+1}}{(2l+1)!!\,t^{l+1}}.
\]

The ratio of its successive positive majorants tends to zero for every fixed a>0. Incident terms have the same factorial convergence. Fixed-order radial derivatives, and angular derivatives on a smaller compact annulus, introduce at most polynomial factors in l. This justifies termwise Helmholtz differentiation and boundary evaluation. Analytic elliptic regularity then gives real analyticity on punctured space. Smooth differentiated convergence alone is not used as a general theorem that arbitrary smooth sums are analytic.

There is **no asserted extension through 0** and no interchange of t->0 with the infinite series. The argument near 0 controls a finite upper sum while retaining a strictly signed, pointwise convergent infinite remainder.

For the incident wave, Rodrigues' formula and l integrations by parts give its Legendre coefficient

\[
\frac{2l+1}{2}\int_{-1}^1e^{it\mu}P_l(\mu)d\mu
=\frac{(2l+1)(it)^l}{2^{l+1}l!}
\int_{-1}^1e^{it\mu}(1-\mu^2)^l d\mu
=(2l+1)i^l j_l(t).
\]

The beta integral recovers precisely the j_l series above. Uniform convergence fixes the expansion as the coefficient-one plane, including every angular order.

Every radial bracket vanishes at t=40, and the scattered sum is outgoing. In detail, extracting e^{it}/t from each h_l leaves a polynomial in 1/t. On t>=t0>0, its coefficientwise absolute bound and differentiated bounds are dominated by the already summable factorial majorant evaluated at t0. Dominated convergence therefore gives the full far-field expansion and t(partial_t-i)u^s->0 uniformly in direction. This is a statement about u^s, not about the incident plane or the total field. Exterior Dirichlet uniqueness identifies the displayed U_R with the actual sphere response.

## 4. Equatorial sign and all omitted orders

Set w_l(t)=j_l(t)y_l(40)-j_l(40)y_l(t). Algebra gives the bracket i w_l(t)/h_l(40). At the equator all odd P_l vanish. For l=2n, the two factors i^{2n}=(-1)^n and P_{2n}(0)=(-1)^n binom(2n,n)/4^n cancel, leaving the positive c_l. Since Re(i/h_l)=y_l/(j_l^2+y_l^2), the exact formula is

\[
\operatorname{Re}U(t,0)=\sum_{l\ {m even}}a_lw_l(t),\qquad
a_l=(2l+1)c_l\frac{y_l(40)}{j_l(40)^2+y_l(40)^2}.
\]

There is no missing i, alternating sign, coefficient-one normalization, or real-part operation. The source tests establish the strict rational inequalities

\[
-51/1000<y_{40}(40)<-50/1000,
\quad -14/1000<y_{41}(40)-y_{40}(40)<-13/1000,
\quad 22/1000<j_{40}(40)<23/1000.
\]

For z_l=-y_l(40), z_41>z_40>0. For l>=41, z_{l+1}=((2l+1)/40)z_l-z_{l-1}>z_l because the coefficient is >2. Thus all y_l(40)<0 for l>=40. These inequalities were checked as numbers, not inferred from the three Boolean flags in the original output.

The Wronskian gives w_l(40)=0 and w_l'(40)=-1/1600. For l>=40 the coefficient l(l+1)-t^2 is strictly positive on (0,40). The derivative makes w_l positive just to the left of 40. A further zero a would, after integration by parts, force

\[
\int_a^{40}t^2(w_l')^2+\int_a^{40}[l(l+1)-t^2]w_l^2=0,
\]

contradicting its nonzero derivative. Therefore w_l>0 throughout (0,40), and a_lw_l<0 for **every** even l>=40. No high-order j_l sign assertion or finite-mode extrapolation is needed.

With S=sum_{l=0,2,...,40}a_lw_l and V=tS, absolute convergence and at least one strictly negative omitted term give Re U<S for each t in (0,40). Proving S<0 is consequently a valid upper-bound proof of the full-field sign.

## 5. Both analytic endpoints

### Singular endpoint: 0<t<=1/10

From the explicit bounds, |j_l(t)|<=2t^l/(2l+1)!! and |h_l(t)|<=2D_lt^{-l-1}. The inequality |j_l(40)/h_l(40)|<=1 and c_l<=1 then bound each low even summand l<=38 by

\[
2(2l+1)\{t^l/(2l+1)!!+D_lt^{-l-1}\}.
\]

Reversing the Hankel polynomial about its leading singular term gives
|h_l+iD_lt^{-l-1}|<=D_lt^{-l-1}(e^{2t}-1). Since e^{2t}<=1/(1-2t)<=5/4, one obtains -y_40(t)>=3D_40 t^{-41}/4. Combining this with j_40(40)>0 and y_40(40)<0 gives the stated lower bound for w_40. Multiplication by a_40<0 reverses that inequality correctly.

The resulting upper bound for **t^41 S=t^40 V**, not t^41 V, is

\[
B(t)=\sum_{l=0,2,...,38}2(2l+1)
\left[\frac{t^{l+41}}{(2l+1)!!}+D_lt^{40-l}\right]
+\frac{2|a_{40}||y_{40}(40)|t^{81}}{81!!}
-\frac34|a_{40}|j_{40}(40)D_{40}.
\]

All nonconstant coefficients are nonnegative and all displayed exponents are positive, so B(t)<=B(1/10). The exact original upper endpoint is less than -10^59 (its magnitude begins 2241970907566968... and is approximately 2.2419709076e59). The independent dyadic computation lies inside the original rational interval and independently verifies that same strict inequality. Hence S<0 for arbitrarily small positive t. No bound on the singular order of the complete infinite field is asserted.

### Original wall endpoint: 3999/100<=t<40

For g_l=tw_l, g_l''=[l(l+1)/t^2-1]g_l and g_l(40)=0, g_l'(40)=-1/40. With delta=1/100 and v=1+41/(40-delta), the proof's norm estimate gives

\[
|g_l|\le\frac{\delta}{40(1-v\delta)},\qquad
|g_l'-g_l'(40)|\le\frac{\delta^2v^2}{40(1-v\delta)}.
\]

The second estimate follows by integrating g_l''; it uses a permissible uniform bound and does not need a missing factor 1/2. Therefore V'(t)>=d0-error, with d0=-(1/40)sum a_l and error=delta^2 v^2 sum|a_l|/[40(1-v delta)]. The denominator is positive. The original interval lower endpoint is
0.6841192654124630536402385349411940368742141578733234645562215104594418963308871096786781274950087167,
strictly above 684/1000. The separate engine encloses the same expressions inside their submitted intervals. V(40)=0 now gives V(t)=-integral_t^40 V'(s)ds<0. No quotient at the wall, extrapolated root, or outgoing sign principle is involved.

## 6. Whole-cell inequality and exact arithmetic audit

For a cell [a,b], c in that cell, and h>=max(c-a,b-c), put v=1+41/a. For all even l<=40,

\[
|l(l+1)/t^2-1|\le1+1640/a^2<v^2.
\]

Along either directed path from c, the upper derivative of |g_l'|+v|g_l| is <=v times that norm. Integrating the resulting scalar inequality, then using e^{vh}<=1/(1-vh) when vh<1, gives

\[
V(t)\le V(c)+\frac{h}{1-vh}\sum_{l\ {m even}\le40}|a_l|
\{|g_l'(c)|+v|g_l(c)|\}.
\]

The radius is only a bound on the path length. The coefficient estimate is needed on [a,b], not on a potentially larger symmetric interval about c. This distinction makes the maximum-of-two-distances construction valid even for odd integer widths.

I audited the submitted arithmetic as follows:

1. At scale 10^100, `down` correctly converts truncation toward zero into floor, including negative numerators and denominators; `up=-down(-a,b)` gives ceiling. Divisors containing zero cause an exception. Multiplication and division include all four endpoint combinations. Addition and subtraction are exact. Squaring a sign-indefinite interval may be wide but remains an enclosure; coefficient denominators here exclude zero. `abs=[0,max]` is deliberately wide, not falsely precise.
2. Every relevant mathematical integer passed through JavaScript Number is below 2^53: mode indices, Taylor denominators, small coefficients and powers. Double factorials and products that can be large are BigInt. Formatting and loop counts do not supply a floating acceptance decision.
3. Trigonometric terms m=0,...,180 are interval-enclosed recursively. The first omitted cosine/sine terms use denominators 361*362 and 362*363 respectively. Every later absolute ratio is <=1600/(361*362)<1/2, so twice the enclosed first omitted absolute term bounds the complete tail. Cancellation in large Taylor sums is covered by directed rounding; no library trigonometry is used.
4. The j/y recurrences enclose all orders through 41. Poor forward stability for j at small t enlarges an interval but cannot invalidate it. The code propagates that enlargement. The derivative recurrence, the exceptional l=0 case, g=cw, g'=w+cw', c_l recurrence, and denominators agree with the proof.
5. The small-endpoint arrays have dfac[l]=D_l and dfac[l+1]=(2l+1)!!. Thus all exponents and the 81!! denominator match the displayed bound. The negative term uses -a_40, whose positivity has been established, rather than the zero lower endpoint of the wide abs interval. Outer-endpoint expressions also match the proof exactly.
6. Cell center C=floor((L+H)/2) and J=max(C-L,H-C) give exact containment. The subdivision [L,C],[C,H] has no gaps. Only a strictly negative whole-cell upper endpoint accepts a cell; recursion/visit caps throw rather than accept. Initial endpoints are exactly 1/10 and 3999/100 at this decimal scale.

Both submitted source files were copied byte-for-byte into the new reproduction directory before execution:

- `code/equator_certificate.cjs`: `bba3ec2e3a693a2a08e677e01343554c576df046f310c14f43c98bf555da7045` (6557 bytes).
- `code/check_coverage.cjs`: `9eca9679886cc5e8d5d91033dda211782e3099f77150d7ca05f323c4e04b6bce` (2263 bytes).

The code fences in the proof also agree with the corresponding source files after line-ending normalization. The embedded historical default path was never used. The actual run supplied the new R2 path `reproduction_01/raw/rerun_certificate.jsonl`, whose exclusive-create flag succeeded.

## 7. Original reconstruction, fresh reproduction and independent enclosure check

The two supplied mathematical text parts were concatenated without any added byte. Result: exactly **1101447 bytes**, SHA256 **d505e1dfe3af9695e56a9c7c46a3db392fbb979b4de67d0b0dfe8cd88bf72145**. Every file listed in packet BINDING.json matched its advertised length and hash.

The copied certificate returned exit 0 and produced exactly 1101447 bytes with SHA256 **16ffef95febd9420f6b2bde07c2fcfccb9bb55421a58c81bc0920a682080ec8c**. There are 1230 rows. Only the first and last rows differ, solely through their top-level utc fields; deleting only those fields gives exact equality of every mathematical row. The copied coverage checker also returned exit 0.

The independently written `independent_dyadic_audit.cjs` imports no packet code. It uses scale 2^512, a separately written signed Euclidean floor/ceiling implementation, explicit j power series, the finite complex Hankel polynomial for y, the positive modulus polynomial for source denominators, and exact central-binomial coefficients. Its sin/cos enclosures use degree-420/421 Taylor polynomials with Lagrange remainder bounds. The j series has 200 terms after m=0, followed by a checked geometric-tail bound. These are alternative evaluations of formulas already in the submitted proof, not new carrying mathematics.

For g', the audit uses the alternate adjacent-order identity
g'=(l+1)w_l-t[j_{l+1}(t)y_l(40)-j_l(40)y_{l+1}(t)]. The source coefficients in this bracket retain order l. Replacing that bracket by w_{l+1} would be wrong; the independent implementation explicitly avoids this possible cross-order mistake.

The audit independently checked all 21 source coefficient intervals; the three strict source inequalities; both endpoint expressions; and each of the **1221** accepted cells. Every re-evaluated center upper bound and variation upper bound is <= its submitted bound. Every independently recomputed total upper bound is strictly negative. Each source/endpoint enclosure is contained within the original logged enclosure. Thus the full numerical assertion was checked from different special-function formulas and a different rational grid.

It also independently parsed each exact decimal, checked C and J, adjacency, ordering, positive widths, containment, upper=center_upper+variation, and all signs. It reconstructed each cell as an actual depth-d leaf of the stated binary subdivision. The union is exactly [1/10,3999/100], max depth 18, and visits=2441=2*1221-1. There happen to be zero odd-width accepted cells in this run; correctness of the radius formula nevertheless does not rely on that accident. The largest submitted upper bound is the exact rational

\[
-1825255959778314985337374550003045023620621097597566351528561140664052041889045117022876139420666/10^{100},
\]

which is below -1/10000. The independent audit returned exit 0 and reached its final complete-coverage row. It did not check only midpoints.

Combining the finite cover with Sections 5's analytic intervals proves S<0 on all (0,40); Section 4's signed infinite tail then proves the full equatorial conclusion.

## 8. Nonstarshaped ray exit and actual physical far-field implication

Choose any unit e perpendicular to d. Because 0 is interior to E, the entire initial segment r e, 0<=r<epsilon, lies in E. Compact containment gives a rho<R beyond which no point of E can lie. The supremum r_* of initial segment lengths contained in E therefore satisfies 0<r_*<R. All smaller points on the initial segment approach r_*e from E. If r_*e were in E, openness would extend that segment, a contradiction. Thus r_*e is on the boundary. The field is defined and continuous there because r_*>0. Its negative real part contradicts a whole zero boundary.

This argument permits subsequent exits and reentries, nonspherical geometry, disconnected additions to E, and irregular boundary. It assumes neither star-shapedness nor a unique ray intersection. It does not identify the continued sphere solution with a physical field inside the original solid.

For the separate physical corollary, the needed standard statements have their actual hypotheses:

- Exterior sound-soft Dirichlet uniqueness at real k>0: for a smooth bounded obstacle with connected exterior, a prescribed entire incident field has at most one total field satisfying Helmholtz, zero full boundary trace, and an outgoing scattered remainder. There is no assumption that k avoids an interior eigenfrequency.
- Rellich's lemma: a radiating homogeneous Helmholtz field outside a ball whose full far-field pattern is zero vanishes outside that ball.
- Analytic unique continuation: a Helmholtz solution vanishing on a nonempty open subset of a connected open domain vanishes on that domain.

These are precisely the named PDE dependencies already declared in Section 6A; no stability or hidden material extension is included. The proof does not give bibliographic source identifiers for these standard PDE statements. I checked their applicability, not a nonexistent source citation or a service opinion.

If a smooth E's far field equalled the sphere's for this p and k, the difference of their outgoing scattered fields would vanish outside B_R by Rellich. The separately defined U_R continuation and the actual U_E both solve Helmholtz on the **connected exterior of E**. That domain avoids 0 since 0 is interior to E and contains the open region outside B_R. Unique continuation gives equality throughout it. Smooth boundary regularity and continuity of U_R then give U_R=0 on every boundary component of E. The ray contradiction excludes this.

Conversely, a hypothetical whole zero wall would make U_R restricted outside E a Helmholtz total field with exactly the same incident plane and outgoing remainder, so exterior uniqueness would identify it as U_E. This confirms the meaning of the wall construction. No field was evaluated inside an opponent's material as though it were an actual physical solution. Connected exterior is essential to the stated physical continuation step and is explicitly present.

## 9. Reproduction, errors and reviewer-added material

From the generation workspace, reproduce with a **new** explicit output name under an authorized R2 directory:

```powershell
node results/c018_topology/T003/reviewers/R2/reproduction_01/code/equator_certificate.cjs NEW_R2_OUTPUT.jsonl
node results/c018_topology/T003/reviewers/R2/reproduction_01/code/check_coverage.cjs NEW_R2_OUTPUT.jsonl
```

Do not rerun into the already existing output. The separate dyadic audit source is also preserved; its current raw output is exclusive-created, so use a new version/directory if repeating it. No package is required. Runtime used: Node v24.21.0.

The original/reproduced mathematical logs and independent audit log have exact .txt aliases with deterministic sub-1000000-byte parts, ordered concatenation and full/part hashes in ARCHIVE_TEXT_MANIFEST.json. SHA checksums bind the complete R2 delivery. Input/proof bytes were never silently overwritten.

Two review-harness setup issues were retained: the available `python` command returned exit 1 without output, and the first Node binding helper assumed CRLF text and failed when splitting the proof. The latter had already checked packet file hashes, both copies and the reassembled original bytes. A separately preserved v2 helper uses newline-neutral text comparison only after byte hashing and completed successfully. These are harness errors, not mathematical defects. All source versions, error records and repaired output are retained; the packet was not repaired.

**Reviewer-added carrying mathematics: none.** The dyadic audit is additional independent evidence for the same finite inequalities, not a replacement lemma or a rescue of a failed bound. The explanatory reconstructions above spell out the packet's identities, inequalities and named standard PDE facts. If the frozen object is edited later, this review does not transfer automatically to those bytes.

## 10. Issues reported to lead and closeout

No blocking mathematical or arithmetic issue was found. Two documentary inaccuracies should be tracked without changing the frozen object under this acceptance:

1. PROOF.md Section 6 refers to `BYTE_BINDING.json`; the supplied packet's binding file is `BINDING.json`. The actual latter file and its listed bytes were checked directly. The nonexistent name is not a dependency used in the proof.
2. The source description says NIST pages and equation TeX are downloaded. The permitted sources directory contains four equation TeX extracts, not the pages or a separate 10.49.1 definition. The explicit identities and their internal recurrence derivations suffice mathematically. This review therefore does not certify an unprovided page download or bibliographic authentication. The named PDE facts also lack detailed bibliographic citations, as noted above.

The complete bound proof and its two corollaries survive both issues without changing any mathematical line. They are documentary limitations, not reasons to claim the theorem false or to silently broaden its scope.

All owned computation has returned. The one asynchronous execution session (79667) was joined and returned exit 0. There are no owned authors, reviewers, model helpers, verifier requests, background processes, or service requests pending. All work is safely saved in R2's permitted directory. No assertion is made about root-owned runtime or other roles.
