# R007 C — first report on the final A002 source theorem

RH_MODE = RETHLAS_ONLY. Independent nonauthor algebra/domain reconstruction by the existing native C role.
Problem: cb2d/CB2D-R001-20261016. Review scope: REVIEW_SCOPE_003.md.

## 1. Exact object, decision, and first literal defect

The review object is input/frozen_A002_final/A002_FULL_SOURCE_REFERENCE_TRANSPORT.md,
SHA256 **113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21**, 36141 bytes.
Its hash and size were checked before it was read completely. The supplied earlier snapshot and full author delta distinguish this final object from the object sent separately to R1; they are not review verdicts. No R1 finding or later author response was read before this report was frozen.

**Scoped finding: AUDIT_FINDING_ONLY for the source-domain conclusions.** The complete original ii identity does give the specified ie and ei reference fields their entire interior-coordinate extensions; their sum is the actual field on the refined coordinate cover; and the two actual sources differ in their splittings by a determined entire Helmholtz transition. The reflected transition identity holds with the conjugacy-compatible cuts, initial logs and exchanged lifts stated below. The new density formula and physical-sheet comparison also reconstruct correctly.

There is a literal domain omission in equation (1.2). Its stated premise q!=0 does not exclude A=B=0, where the displayed quotient |q||d|/(|A|+|B|) is 0/0. The quotient is valid only on |A|+|B|>0. The quotient-free reverse-triangle bound remains valid everywhere. Section 4 explicitly retains A=B=0, and the domain-extension and transition proofs do not use this undefined quotient. Thus this is a precise algebraic-domain erratum, not a refutation of those source theorems. I do not silently delete the sector.

A second wording qualification concerns the sentence following (2.5) that the trace is not supplied by values near a remote c through any already proved continuation. The actual h is holomorphic on its connected exterior coordinate cover and has the established one-sided source traces. Its germ near c therefore determines those traces uniquely by continuation INSIDE the known domain followed by the one-sided limit. What has not been proved is holomorphic continuation THROUGH the transverse source boundary, an analytic boundary parametrization, or a stable/analytic recovery as the geometry varies. Read in that precise sense, the intended limitation is correct. Denying one-sided determinacy would be too strong.

No further false line or missing implication was found in the scoped source-domain proofs. In particular no repair theorem supplied by C is used to accept them. None of the reviewed calculations excludes an actual mixed-arrival class, establishes a new original-mu null set, proves M/N2, or covers X2.

## 2. Complete source cross: genuine domains and the two Cauchy estimates

For each ORIGINAL phase f=q or bar q, retain p_f=p or p^{-1}, E_f=E or E^c, J and the complete fixed source logarithms. N2b gives, on the simply connected Jordan interior D,

\[
\ell_z^i(s;z)=\log(z-a_*)+\int_0^s\frac{\gamma'(v)}{\gamma(v)-z}\,dv,
\]
\[
\ell_w^i(s;w)=\log(w-\bar a_*)+
\int_0^s\frac{\overline{\gamma'(v)}}{\overline{\gamma(v)}-w}\,dv.
\]

The boundary point a_* is not in D. Thus the initial interior logarithm exists holomorphically on D; its conjugate-compatible counterpart exists on D*. For any compact subset of D the source denominators are separated from zero, uniformly in s in [0,P]. The logarithms and all their field derivatives are bounded there. Their source-parameter endpoint increments are retained: +2pi i for the z interior log and -2pi i for the w interior log. They do not obstruct holomorphy in the field variables.

Consequently, with the author's exact definitions,

* C_f=p_f-integral E_f(t_s)f ds is entire on C²;
* Z_f^i is holomorphic on D x C;
* W_f^i is holomorphic on C x D*.

For the second and third statements, compact subsets in the OTHER coordinate are arbitrary finite compact subsets of C. The entire J factor and all derivatives converge uniformly on those compact products. No analytic parametrization of gamma is used.

The physical interior identity and the compatible total log give U_f^{ii}=C_f+Z_f^i+W_f^i=0 on D x D*. The real-diagonal uniqueness proof applies to both phases separately. Therefore C_f+Z_f^i and -W_f^i agree on that intersection and define a single holomorphic T_f on the cross
(D x C) union (C x D*). Both pieces and their intersection are connected.

At (z0,w0) in D x D*, fix r>0 with both closed r disks strictly inside their respective interiors. Let a_mn be the common Taylor coefficients. For EACH finite R>r, the two complete closed polydisks (r,R) and (R,r) lie in the cross. Their suprema M1(R),M2(R) are finite, though no uniform bound in R is assumed. Two-variable Cauchy gives

\[
|a_{mn}|\le M_1(R)r^{-m}R^{-n},\qquad
|a_{mn}|\le M_2(R)R^{-m}r^{-n}.
\]

Multiplying the inequalities and taking square roots gives

\[
|a_{mn}|\le\sqrt{M_1(R)M_2(R)}(\sqrt{rR})^{-(m+n)}.
\]

For a prescribed finite L, choose one R with sqrt(rR)>L. The double Taylor series on the radius-L polydisk is bounded by the product of two convergent geometric series, with the finite constant sqrt(M1 M2). This proves locally uniform absolute convergence on EVERY compact polydisk and hence an entire function. One does not need to bound M_i(R) as R tends to infinity: R is fixed before summing for each chosen compact set.

The entire sum agrees with the original germ near (z0,w0); the identity theorem on the two connected original pieces gives the required global matching. This is an extension theorem for the specified SOURCE cross, not a compact filling or envelope assertion about S.

Now define

\[
X_f=T_f+W_f^e,\qquad Y_f=C_f+Z_f^e-T_f .
\]

These have exactly the claimed domains C x exterior-w-cover and exterior-z-cover x C. On D x G*, X_f equals the original U_f^{ie}; on G x D*, Y_f equals U_f^{ei}. The complete phase PDE follows by equality on these nonempty open products and analytic uniqueness. Adding them gives C_f+Z_f^e+W_f^e, the complete actual exterior source on matching lifts. Every regular E term and the original unit plane have survived the calculation.

## 3. Independent endpoint proof, its starting sheet, and growth

On the N2b-compatible w-source face,

\[
V_f(z,\bar\gamma(u))=\frac i2 A_f(u;z,\bar\gamma(u)),\quad z\in D.
\]

For u tending to P from below, the remaining source arc has length tending to zero. Its J factor is uniformly bounded on compact z subsets of D, so the trace tends to zero. This specifies the starting lift at w_*=\bar a_*; the other cut-side description has its determined whole-wall period. It is not an additional freely chosen zero of h_f.

For z in a compact interior set the one-sided w-logarithmic traces exist uniformly. The Cauchy derivative is obtained by subtracting the local smooth density value; the logarithmic remainder is integrable. This is the already fully read N2b trace argument. Local cut charts are matched with their period correction; the source cut is not an extra physical singularity.

Take w_epsilon in G* tending to the cut on that lift. In the full Goursat formula the first datum g_epsilon(z)=V_f(z,w_epsilon) tends uniformly to zero on compact interior z sets. Its z derivative tends to zero by Cauchy's formula on a slightly larger compact interior set. Thus the first two terms of A's (2.3) vanish in the endpoint limit.

For the remaining term integrate by parts before taking the limit:

\[
\int_{w_\epsilon}^w J((z-z_0)(w-\eta))h_f'(\eta)d\eta
=h_f(w)-J((z-z_0)(w-w_\epsilon))h_f(w_\epsilon)
+(z-z_0)\int_{w_\epsilon}^wJ'((z-z_0)(w-\eta))h_f(\eta)d\eta .
\]

Continuity and h_f(w_*)=0 give exactly (2.2), with the POSITIVE integral sign. The last expression requires only the one-sided continuous endpoint value; bounded one-sided derivative traces also justify (2.1). On a fixed finite path, the entire J series and every finite derivative converge uniformly on the compact argument sets, proving entire z dependence and joint holomorphy for a local w endpoint chart. Agreement on D identifies this extension with the one in section 2.

For |t| finite or large, the series majorant gives
|J(t)|<=exp(2 sqrt(kappa |t|)); a comparable bound, with at most a polynomial factor, holds for J'. On a fixed finite w path, |(z-z0)(w-eta)|<=C(1+|z|). The bounded path datum then gives (2.4). Constants may depend on the path, endpoint chart and winding. This argument does not produce a uniform bound on unbounded paths or sheets.

The original opposite-plane asymptotics (5.4)-(5.5) follow by subtracting this reference bound from the full original compact-source bound for U_f-p_f, on a fixed sector/sheet with the other coordinate source-separated. Dominant rays of eta w or lambda z prove the asserted constant linear independence of the phases. Constant linear independence is not pointwise gradient transversality and supplies no measure bound for a rank-degenerate set.

## 4. Both jumps, all derivative signs, and the physical corner

The initial log jumps are -2pi i 1_(s>t) on the z face and +2pi i 1_(s>t) on the conjugate w face. The sign reversal comes from the opposite orientation of the conjugated source curve. Integrating the FULL kernel gives (1.3).

Let tau=gamma'(t). With endpoint t held fixed in field derivatives, differentiation of the z-face trace along gamma gives

\[
\tau[U_z]_{z:e-i}
=-\frac i2[-f(t)+\tau A_{f,z}],
\quad [U_w]_{z:e-i}=-\frac i2 A_{f,w}.
\]

Therefore [U_z]=if/(2tau)-i A_z/2. On the w face the same calculation gives

\[
\bar\tau[U_w]_{w:e-i}
=\frac i2[-f(t)+\bar\tau A_{f,w}],
\quad [U_z]_{w:e-i}=\frac i2 A_{f,z}.
\]

These are all four signs in (1.4), including both lower-end terms. For the companion one substitutes the actual bar q and E^c throughout; no pointwise mixed-point conjugation is used.

At the physical corner, start from U^{ii}=0. Crossing z and then w with compatible physical logs cancels the two A_z terms and leaves U_z=if/(2tau). Crossing w then z cancels the A_w terms and leaves U_w=-if/(2bar tau). These values give zero tangential derivative and normal derivative f because the normal is -i tau. The physical companion has normal derivative bar q as required.

For each fixed cut, an actual exterior-log increment adds +im B_f/2, where B_f=-H_f. At a face any such arriving increment and its field derivatives remain. Partial arc changes are not replaced by integer turns. The formulas reviewed above are the compatible base-chart formulas; their transported versions include exactly those entire increments.

## 5. Density recovery is exact but does not regularize the transverse boundary

At z0 in D, differentiate the actual boundary trace

\[
h_f(\bar\gamma(u))
=\frac i2\int_u^P
 J((z_0-\gamma(s))(\bar\gamma(u)-\bar\gamma(s)))f(s)ds .
\]

The endpoint kernel is J(0)=1. Thus

\[
\bar\tau h_f'
=\frac i2[-f+\bar\tau\int_u^P J_w f],
\]
\[
f(u)=2i\bar\tau(u)h_f'(\bar\gamma(u))
+\bar\tau(u)\int_u^P J_w(z_0,\bar\gamma(u);s)f(s)ds .     \tag{5.1}
\]

This verifies (2.5), with its positive local term and the entire remaining arc. The derivative h_f' is the one-sided holomorphic w derivative, transported in the fixed boundary lift. The remote arc, source cut and regular/source contributions in h_f are not free data.

For the FIXED gamma the operator (Tf)(u)=integral_u^P K(u,s)f(s)ds has continuous bounded kernel. If |K|<=M, then
||T^r||<=M^r P^r/r!.
The uniformly convergent series sum T^r a solves f=a+Tf, and if f=Tf the same bound forces f=0. This proves fixed-geometry uniqueness without deleting any annular or interior resonant eigenspace. It is not a spectral inverse of the Helmholtz operator.

The actual h belongs to a specified source class, not the space of arbitrary analytic functions near a contact. It is globally holomorphic only on the exterior w cover and smooth one-sided at its source boundary. Its germ fixes its continuation in that known domain and hence its trace, as noted in section 1. A smooth trace along a smooth gamma need not extend holomorphically across that boundary, and the coefficient gamma is not analytic merely because J is entire. The backwards Volterra formula neither proves a free-boundary analytic-regularity theorem nor makes q analytic at a general source base.

## 6. Refined covers and the physical-sheet comparison

Use separate coordinate covers and denote their winding labels by (m_z,m_w). Relative to the compatible initial logs,

\[
X_f\mapsto X_f+\frac{i m_w}{2}B_f,\qquad
Y_f\mapsto Y_f+\frac{i m_z}{2}B_f .
\]

Only their sum depends on m_z+m_w and descends to the original total-log cover. A change of refinement (r,-r) at fixed total label changes X by -ir B/2 and Y by +ir B/2. Treating both components as single-valued on the total-log cover would be incorrect; the final A002 explicitly avoids doing so.

The boundary trace of X at w=bar b is +i A_f(t;z,bar b)/2 for z in D. Its entire-z extension and the locally uniform trace construction extend that identity to all z. Likewise Y(b,w)=-i A_f(t;b,w)/2 for all w on the matched boundary chart. Evaluating at (b,bar b) gives (3.4), with X+Y=0 on the physical sheet.

For the mixed chart expression
F_f=X_f-i A_f/2+in B_f/2,
transport to the physical corner must first specify the coordinate path and compare its transported X chart with the one just used. If that comparison contributes an additional w integer m, the value is i(n+m)B_f/2. When n already denotes the label after that comparison, the value is exactly in B_f/2 as written in A002. Thus “subject to the specified transport” is essential: an original mixed-chart integer cannot be carried to a physical corner while ignoring an additional winding in the transport.

This is a chart qualification already required by the fixed-source formulas, not a license to choose m to impose zero. On the prescribed physical sheet the net label is zero. On another sheet the value can be nonzero, and if B_f happens to vanish at the point a nonzero label can also give zero. None of these possibilities is deleted.

## 7. Entire two-wall transition and reflected companion

For each original wall, X and Y retain its own cut, its actual density and its opposite-plane companion. On G_+ x G_+*, the sums match by original physical equality and holomorphic uniqueness. The full far fields imply equality of the entire B_- and B_+ functions, separately for both phases.

Consequently X_- - X_+ has zero individual w period and descends to C x G_+*. The negative difference Y_+ - Y_- descends to G_+ x C and equals it on the overlap. For a circle |eta|=R enclosing the outer conjugate material, A's Cauchy integral (6.4) is entire in z and holomorphic for |w|<R. At z in G_+ it equals the entire-w expression by the Cauchy formula. For w in G_+* with |w|<R, equality extends to every z by the identity theorem. Increasing R gives compatible entire extensions to C². Their homogeneous PDE follows from equality on an open original domain. This proves K_f and both signs in (6.2). No surface filling, properness or finite projection degree is involved.

For the reflection audit, let iota lift
(z,w) -> (bar w,bar z).
It exchanges coordinate paths and reverses their winding labels:
(m_z,m_w) -> (-m_w,-m_z).
Conjugacy-compatible interior initial logs satisfy
(ell_z^i)#=ell_w^i and (ell_w^i)#=ell_z^i under that exchanged point; the corresponding exterior logs are transported by the lifted iota.

Because J has real coefficients and E^c(t)=overline(E(bar t)), the FULL source pieces satisfy

\[
C_q^\#=C_{\bar q},\quad
(Z_q^i)^\#=W_{\bar q}^i,\quad
(W_q^i)^\#=Z_{\bar q}^i.
\]

From T_q=-W_q^i and T_barq=C_barq+Z_barq^i on their original domains, analytic uniqueness gives

\[
T_q^\#+T_{\bar q}=C_{\bar q}
\quad\hbox{on C²}.
\]

Substitution into X_q=T_q+W_q^e yields

\[
X_q^\#=C_{\bar q}-T_{\bar q}+Z_{\bar q}^e=Y_{\bar q}.
\]

Similarly Y_q#=X_barq. This proves the coupling using the full companion kernel, rather than assuming a mixed-point conjugation identity. Taking differences on the actual matched inner/outer lifts gives

\[
K_q^\#=Y_{-,\bar q}-Y_{+,\bar q}=-K_{\bar q}.
\]

The required qualification is joint compatibility: the phase logs for each wall must be conjugacy-compatible, and the comparison paths for the phases must be the reflected coordinate paths. For example, a total-label-preserving reference change
X_{j,f}->X_{j,f}+ir_{j,f}B_f/2,
Y_{j,f}->Y_{j,f}-ir_{j,f}B_f/2
changes K_f by i(r_{-,f}-r_{+,f})B_f/2. The same r values in the two phase conventions preserve K_barq=-K_q# because conjugation changes i to -i. Independently chosen phase refinements instead leave the explicit entire correction
i[(r_{-,barq}-r_{+,barq})-(r_{-,q}-r_{+,q})]B_barq/2
in K_barq+K_q#. It cannot be omitted. The final theorem's stated compatible-path hypothesis is sufficient; an unconditional chart-independent equality would not be.

The separately square-root-exponential growth bound for K follows from the Cauchy circle construction and the fixed-path X estimate, and symmetrically from Y. It does not imply K=0. The existing nonzero original B_f belongs to the same separate growth class and solves the same PDE. No new source or counterexample is needed to identify this growth-only obstruction.

## 8. Rank, every zero sector, and the full moving history

Write A=Q_q, B=Q_barq, d=|B|²-|A|² and Delta=qB-bar q A. From the complete derivative equations,

\[
P_q=-\frac{g'A+iq/2}{\tau},\qquad
P_{\bar q}=-\frac{g'B+i\bar q/2}{\tau},
\]

so

\[
P_q B-P_{\bar q} A=-\frac{i}{2\tau}\Delta .
\]

The cancellation of the two g'AB terms proves (4.4) exactly. It concerns the analytic fields with t frozen, not analytic dependence on t.

The conjugacy combination is Bv+bar A bar v=C. Its real determinant is d. If d!=0, direct inversion gives
v=(bar B C-bar A bar C)/d.
Substitution into the q equation leaves the COMPLEX residual in (4.3). Its vanishing and one initial common zero preserve both full zero equations along the specified histories; inversion of the real equation alone does not.

All exceptional sectors must remain:

* If d=0 and (A,B)!=(0,0), both A and B are nonzero, the real rank is one, and bar B C-bar A bar C=0 is the exact consistency condition. One real velocity direction remains; the complex residual still has to hold.
* If A=B=0, then d=Delta=0. Consistency of the real equation requires C=0. The original derivative equations give P_f=-if/(2tau), independently of g'. The quotient in (1.2) is undefined here, even when q!=0.
* If q=0, then Delta=0 for EVERY A,B, while d can be nonzero. Thus the implication d!=0 -> Delta!=0 is restricted to q!=0. The original equations reduce to tau P_f+g'Q_f=0; no density division is available.
* If q=0 and A=B=0, then both P values are zero as well. The rank formulas impose no new velocity condition.
* For q!=0 and |A|+|B|>0, reverse triangle gives
  |Delta|>=|q| ||B|-|A||=|q||d|/(|A|+|B|).
  Thus d!=0 implies Delta!=0 and Delta=0 implies d=0 only in that q!=0 scope. A d=0 sector can still have Delta!=0; real-rank and complex-gradient transversality are different tests.

There is no original-mu null assertion in any of these statements. Neither constant phase independence nor nonconstant normal ratio removes a modulus-equality set by a holomorphic zero-set argument.

For the endpoint evolution, partial_t F_f=i J((z-b(t))(w-bar b(t)))f(t)/2 holds with z,w fixed. Integrating from t0 to t retains the complete F_f(t0), including its original whole-wall term, regular reference and remote source arc. This is exactly (4.5), with no moving upper cut.

Conjugating the q history and adding the bar q history changes i to -i and gives the kernel K(t,s)-overline(K(t,s)) in (4.6). At s=t, J(0)=1 is real, so only the endpoint density cancels. For delta=t-s,

\[
b(t)-b(s)=\tau(t)\delta+O(\delta^2),\quad
g(t)-\bar b(s)=g(t)-\bar b(t)+\bar\tau(t)\delta+O(\delta^2).
\]

Using J(v)=1-kappa v+O(v²) gives the exact leading term in (4.7). The remaining integral is generally present; all derivatives contain actual b,q histories. At q(t)=0 the preceding remote integral is not thereby zero. This is no homogeneous h-equation, and no ambient volume term is deleted.

The nonphysical fixed-t shortcut example (4.8) also checks directly:
for H1=Z K1(ZW), H1_zw=Z[2K1'+vK1'']; the displayed series solves vK1''+2K1'+kappa K1=0. The analogous equation holds for H2. At Z=W=0 the Jacobian is the identity, but its t-dependent root contains the stated nonanalytic flat a(t). This refutes only an analytic-parameter inference without analytic parameters. It is not a counterexample to the actual endpoint system.

## 9. What this pays toward the original witness, and a concrete next test

The specific debt paid is reference analyticity: the entire-in-z field entering a finite z-mixed contact is the SPECIFIED complete ie source, not an arbitrary analytic right side. The remaining exterior-coordinate component carries the full source-contact obstruction. For two original walls it can change only by the determined entire K. The final theorem also prevents treating the two K phases as independent or claiming that a physical zero survives on an arbitrary mixed sheet.

What it fails to pay is analyticity or incompatibility of the moving source history in (4.5), coverage of its degenerate sectors, or global removal of an endpoint of the original S with its original mu. It removes no original mixed mass, corners, zero-set contours, signed circulation, resonant component, infinity/end contribution or hidden fluid.

There is a concrete global question worth testing before main treats K as an additional free constraint: use the OUTER SOURCE CUT as an anchor. On the normalized outer-cut lift, X_+(z,bar a_+*) has zero endpoint trace for every z and Y_+(a_+*,w) has zero endpoint trace for every w. Equation (6.2) therefore proposes characteristic data for K from the INNER references along those two lines. A Goursat reconstruction can test whether this already fixes K entirely from the inner source and the single physical zero U_-(a_+*,bar a_+*)=0. If it does, then “the transition is entire and reflected” is chiefly a determined reanchoring identity, not an unused independent global compatibility condition.

This is a nonleading route assessment, not an accepted additional theorem in this report. A separate C-authored note may perform that calculation after this report is frozen. Its practical purpose is to distinguish an actual additional two-wall constraint from normalization data. The genuinely retained global restriction is that the entire reference germ has the original transverse boundary trace recovering the same q through (2.5), with complete exterior continuation, cut cocycles and both original walls; that constraint cannot be replaced by free analytic coefficients in (4.5). The source theorem itself supplies no new sign or contradiction for it.

## 10. Dependencies, version scope, and reproducibility

Bearing originals reused after exact hash comparison with C's own prior full-read ledger:

* R002 N2b/CHARACTERISTIC_BOUNDARY_JUMPS_001.md, f2f9683713a76ecf89fe7ea2d066152b1ed5b9d6e0161aa29a50f127988890e3: original full source, interior logs, physical ii zero, both jumps and one-sided trace proof. Exact sections 1-3 and 5 were reread in this stage.
* R002 I/GLOBAL_PRODUCT_SOURCE_GROWTH_002.md, e6f55def0a64e49d7b0180d9492a5f66aed21187eb769c8b5eb896824da801dc: full source domain, deck and fixed-other-coordinate growth.
* R003 M_MIXED_COLLAR_004.md, 9f561c4c99ed541d19839d99f5f064d5a3e16ed750d741556ce2ef57de62062a: existing regular same-S collar only.

The original problem, task, MATH_START and binding were reused at their complete prior scopes with verified hashes. AGENTS.md and the current clock were reread. The author ledger is not proof evidence; only its opening metadata was inspected. R005 symbol/phase claims are not imported as genericity premises: all rank algebra used here is recalculated above. No external theorem or author acceptance tag bears the proof.

Reproduce the cross estimates for arbitrary finite R before claiming an entire function; match the actual cut-side endpoint before taking the Goursat limit; keep separate coordinate windings until adding X+Y; differentiate both source faces before evaluating at a physical corner; recover f from the full backwards kernel; and exchange coordinate lifts when conjugating the source pieces. For the inequality, explicitly test A=B=0 and q=0 rather than divide by an unqualified denominator.

This report is frozen before any later author response or R1 finding. It is not an audit of C's own C001/C002 or old erratum additions. Core source findings are AUDIT_FINDING_ONLY, with the literal domain and wording qualifications in section 1. No original proof status is promoted.

M: OPEN. General N2: OPEN. X2: OPEN. Original CB2D: OPEN.
R005 C: unchanged prior same-source/same-S/original-mu scope only.
Whole-problem verifier and Lean: not called.

Terminal verdict: CHECKPOINT.

