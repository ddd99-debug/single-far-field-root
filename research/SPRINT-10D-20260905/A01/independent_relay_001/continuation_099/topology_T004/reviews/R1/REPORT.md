# R1 independent nonauthor audit of C099 researched boundary

Terminal verdict: **CHECKPOINT**.

The selected object supports a researched boundary and the contribution classification **NO_NEW_TERMINAL_BRIDGE**. It supplies complete scoped supporting arguments, conditional calculations and uncertified numerical diagnostics. It supplies neither an exact distinct original-plane pair, nor all-class CB/SC uniqueness, nor a complete attainable joint-control theorem with a nonlinear endpoint. This is an independent boundary audit, not verifier-service acceptance. No service submission was made by R1.

## 1. Exact object, independence and extent

Object: `results/c018_topology/T004/review_packet01/`.

`MANIFEST.json` SHA-256:

`168ceeb95bfcbba7eeaa38c0b1a4ff7bb5ba2833149ecb10ed81d93a8b679c9f`.

All **152** manifest entries match both their byte counts and SHA-256 values. `PACKET_INTEGRITY.json` records every comparison. The manifest hash binds the packet, not the truth of its mathematics. `READ_BINDINGS.json` distinguishes actual text/structured reads from files checked only for integrity, and records precise source hashes and read intervals. All source citations below are relative to the frozen packet unless stated otherwise.

I read the README and the four complete lead core documents before reconstructing the selected A/B/C arguments. Complete mathematical dependency reads include C033, C065 phase059 statement/proof with foundation F, C069 phase063 req2 statement/proof with all appendices, the C089 attachment, the two PRE-N2 provenance documents, and the prior T002 author-B statement/proof/source comparison. Public primary texts were read at the exact relevant scopes recorded in the bindings: Borges–Lai's definitions and complete Theorem 3.1 proof; Kirsch's Section 2 proof and remarks; Galkowski–Mueller–Spence's source/layer definitions and indirect formulation. No claim is made to have read the entirety of those articles or every author log.

No peer review files, peer verdicts, other-agent state or memory were queried. Historical status words and old operational instructions in the selected sources were unavoidable exposure, documented in `ROLE_EXPOSURE.md`; they were not premises or executable authority. The requested configuration is gpt-6-astra / ultra, fork none; backend identity is UNKNOWN. I did not probe model identity or change configuration. The present scope does not attest the root's live Goal, archive or service queues.

## 2. Physical field and trace interface

Fix the original real $k>0$, unit $d$, and **coefficient-one** $p(x)=e^{ikd\cdot x}$. For each material separately, $U_D=p+s_D$, its entire physical boundary has zero Dirichlet trace, and only $s_D$ is outgoing. The convention is

\[
s_D(r\theta)=e^{ikr}f_D(\theta)/(4\pi r)+O(r^{-2}),\qquad
\gamma=k/(16\pi^2).
\]

For strict nesting let $\Sigma=\partial D_-$, $\Gamma=\partial D_+$, $\Omega=D_+\setminus\overline{D_-}$, and use material-outward normals. Then the shell normal is $-\nu_-$ on $\Sigma$. Define

\[
a=\partial_{\nu_-}U_-,\quad F=U_-|_\Gamma,\quad
q=\partial_{\nu_+}U_-|_\Gamma,\quad q_+=\partial_{\nu_+}U_+|_\Gamma.
\]

These are legal traces because the outer wall is in the inner problem's actual fluid. The outgoing difference $U_--U_+=s_--s_+$ has trace $F$, so uniqueness gives

\[
U_--U_+=E_+F,\qquad q-q_+=\Lambda_+F,\qquad
f_--f_+=T_+F.
\]

Consequently $F=0$ is equivalent to equal entire complex far fields. This is an exact-zero equivalence, not a uniform estimate for small $F$. The derivation uses only the common exterior $G_+$, never $U_+$ in its solid. It independently checks the identity in `MASTER_DERIVATION.md` §3; no Schur-space or mixed-DN membership theorem is needed. PRE-N2 membership of the inner-derived $q$ is not substituted for $F=0$.

The exact truncated-domain radiation condition, if used, is

\[
(\partial_r-\Lambda_R^{\rm out})U
=(\partial_r-\Lambda_R^{\rm out})p,
\quad
\Lambda_R^{\rm out}Y_{\ell m}
=k\frac{h_\ell^{(1)\prime}(kR)}{h_\ell^{(1)}(kR)}Y_{\ell m}
\]

for every angular order. At positive real kR, the complex Hankel denominators do not vanish, by the real Bessel Wronskian. The complete C065/C069 foundations give the fixed exterior inverse, outgoing flux, all-mode Rellich implication and local regularity. Their proofs retain the affine plane load. Neither resonance elimination by truncation nor a freely chosen incident phase occurs in the selected arguments.

The combined-field formulation in A is consistent: in scaled coordinates $s=(D-iS)\varphi$ and $(I/2+K-iS)\varphi=-p$. A zero exterior trace gives zero exterior field; the jumps imply interior trace $-\varphi$ and normal derivative $-i\varphi=i s^-$. The imaginary interior identity forces the boundary trace to vanish, hence the density vanishes. This verifies the sign and absence of an interior-eigenvalue exception. The coupling parameter is a representation parameter, not source amplitude.

At a hypothetical matched pair, the actual shell restriction lies in the **whole** Dirichlet eigenspace at $k^2$. Both shell conormals $(-a,q_+)$ are the traces of that same eigenfunction, with the same expansion coefficients in a complete eigenspace basis. Counting eigenfunctions or retuning an eigenvalue does not supply these two physical datasets.

## 3. Real joint control, optical signs, and zeros

For smooth real inner and outer normal velocities $h,t$, the outgoing Eulerian inner derivative is $v_h=P_-[-ah]$. Put $C=\operatorname{Tr}_\Gamma P_-$, $Kh=-C(ah)$. Differentiating outer evaluation gives

\[
L(h,t)=Kh+qt.
\]

It is the inner field's $q$, not $q_+$, that multiplies target-wall velocity. The pure boundary differentiation fixes the negative inner sign. C069's full pullback argument supplies a local quadratic remainder at fixed separated smooth geometry; it does not supply uniform constants for a long moving family. Kirsch's Section 2 confirms the same source/normal convention. The frozen OCR omits some displayed formula images, so I do not claim an image-level transcription check; the boundary datum is independently reconstructed here and in the fully supplied C069 derivation.

With $(\psi,g)_\mathbb R=\Re\int\overline\psi g$, direct adjunction yields

\[
L^*\psi=
\bigl(-\Re(\overline a C^*\psi),\ \Re(\overline q\psi)\bigr).
\]

The incoming background layer realizes the full adjoint, including radiating states. Its derivative jump across $\Gamma$ is $-\psi$. A nonradiating state vanishes outside $\Gamma$, and its shell restriction lies in the complete zero-Dirichlet eigenspace. Conversely such a shell function, extended by zero outside the outer wall, gives this layer precisely when **both** real adjoint constraints hold. This identifies a nonradiating subset, not the whole cokernel. No simplicity or finite cokernel assertion follows.

The current $\Im(\overline{U_-}\nabla U_-)$ has zero divergence. Integrating over the bounded true shell, where every inner trace is zero, gives

\[
\Im\int_\Gamma\overline Fq=0.
\]

For the outgoing difference alone, the exterior imaginary Green identity gives

\[
M:=\gamma\|f_--f_+\|_2^2
=\Im\int_\Gamma\overline F\Lambda_+F
=\Im\int_\Gamma\overline{q_+}F.
\]

The sign is positive with the declared conjugation order. It would be wrong to apply outgoing positivity to the total field, to replace $q$ by $q_+$, or to impose the root-time zero defect off root.

Let $\Lambda_{\rm in}=\Lambda_+^*$, and $\psi_F=i(q-\Lambda_{\rm in}F)$. The shell Green identity for $\overline{U_-}$ and $v_h$, including the inner normal sign, is

\[
\int_\Gamma[\overline F\Lambda_+Kh-\overline qKh]
-\int_\Sigma h|a|^2=0.
\]

The last integral is real. Thus

\[
(\psi_F,Kh)_\mathbb R=0,\qquad
(\psi_F,F)_\mathbb R=-M,
\quad L^*\psi_F=(0,-b_F),\quad
b_F=\Im(\overline{\Lambda_{\rm in}F}\,q).
\]

For unmatched $F$, $M>0$, so $Kh=cF$ is impossible for real nonzero $c$, with the stated fixed-pair norm floor. This is a fixed-outer fact. Joint motion must instead satisfy the necessary moment

\[
\int_\Gamma t b_F=cM.
\]

When $b_F\ne0$, its least $L^2$ real moment solution is $t=cM b_F/\|b_F\|_2^2$. This is not a solution of the other range equations. The layer for $\psi_F$ is $iU_-$ in the shell and $iE_{\rm in}F$ outside, hence is radiating whenever $F\ne0$. It cannot be discarded by retaining only shell eigenmodes.

The finite-chord identity also checks. For a fixed outer obstacle define $\ell(z)=\Im\int\overline{q_+}z$, $Q(z)=\gamma\|T_+z\|_2^2$. Each actual residual obeys $\ell(F_j)=Q(F_j)$. Subtraction and polarization give $(\psi_0,F_1-F_0)_\mathbb R=Q(F_1-F_0)$. A real proportional residual has factor $0$ or $1$; factor $0$, a genuine match, is **not** excluded. Expanding $F_1=\lambda F_0+e$ gives precisely B's quadratic error floor. Its constants are fixed-pair constants.

At $q=0$ the complete complex equation remains $Kh=cF$. Globally one needs $cF-Kh\in qC^\infty(\Gamma;\mathbb R)$, not just the perpendicular scalar equation and pointwise vanishing. The supplied local countertest $q=x^2+y^2$, $e=x$ passes both latter tests but $e/q$ has no continuous extension. It is correctly labeled an algebraic countertest, not a realized physical conormal. B's separate flattened/rotated outer ball is an actual smooth counterexample to universal $q$-nonvanishing: the inner reflection makes $\partial_{x_1}U=0$ on the transverse plane; a remote planar patch there has $q=0$, $|F|\ge1/2$. The explicit ambient maps are invertible, supported away from the inner material, and preserve enclosure and ball topology. This construction is $C^\infty$, not analytic. Odd inner controls and outer transport fail on that patch; even/nonlinear controls remain uncovered.

## 4. B's parallel-wall calculation and finite geometry

The fixed ellipsoid with semiaxes $(1,6/5,7/5)/k$ is analytic, strictly convex and ball-like. The small complete outward parallel body is likewise analytic and ball-like, has exact separation $\delta>0$, and has no common wall. Nonsphericity follows also from central symmetry and its unequal opposite-axis support lengths, which all increase by $\delta$.

For this fixed inner response, put $H=\operatorname{div}_\Sigma\nu$, $\Lambda_0$ its **full** outgoing DtN, and $a=\partial_\nu U$. In the normal collar, $\Delta=\partial_t^2+H(t)\partial_t+\Delta_{\Sigma_t}$. The zero trace has zero tangential derivatives. Therefore

\[
U_{tt}(0)=-Ha,\qquad
b:=U_{ttt}(0)=(H^2-H'-k^2)a-\Delta_\Sigma a.
\]

The derivatives of the varying tangential operator acting on $U(0)=0$ contribute zero at this step. Direct Taylor expansion gives

\[
F_\delta=\delta a-\tfrac12\delta^2Ha+\tfrac16\delta^3b+O(\delta^4),
\quad q_\delta=a-\delta Ha+\tfrac12\delta^2b+O(\delta^3),
\]

\[
\Im(\overline{q_\delta}F_\delta)
=\tfrac13\delta^3\Im(\overline a\Delta_\Sigma a)+O(\delta^4).
\]

In particular, the third-order sign follows from the coefficients $1/6-1/2=-1/3$ multiplying $\Im(\overline a b)$. For a fixed real smooth control,

\[
K_\delta h=-ah-\delta\Lambda_0(ah)+O(\delta^2),
\quad
\Im(\overline{q_\delta}K_\delta h)=-\delta Ah+O(\delta^2),
\quad Ah=\Im(\overline a\Lambda_0(ah)).
\]

All remainders here require fixed sufficiently strong control norms. The expansion is not uniform for controls with unbounded derivatives as $\delta\to0$. Smooth fixed collar regularity and smooth pullbacks of the fixed forward inverse justify these statements; no small-$F$ inverse is being used.

For real $h$,

\[
\int_\Sigma hAh
=\Im\int_\Sigma\overline{ah}\Lambda_0(ah)
=\gamma\|(P_0[ah])^\infty\|_2^2.
\]

If $Ah=0$, radiation uniqueness implies $ah=0$. The actual $a$ cannot vanish on an open wall patch, by zero-Cauchy continuation and the nonzero incident plane. Continuity of $h$ therefore implies $h=0$. This proves injectivity only. Positivity supplies neither surjectivity nor a coercive inverse bound.

An exact regular Newton family $F_\delta+K_\delta h_\delta+q_\delta t_\delta=0$, with $h_\delta=\delta h_1+o(\delta)$, $t_\delta=\delta t_1+o(\delta)$ in strong fixed norms, has $t_1=h_1-1$ from the leading complex equation and $Ah_1=0$ from the projected next order. Hence $h_1=0,t_1=-1$. Under the explicitly additional regular expansion through the next order, comparison gives

\[
h_\delta=\delta^2h_2+O(\delta^3),\quad
t_\delta=-\delta+\delta^2(h_2-H/2)+O(\delta^3),
\]

\[
Ah_2=\tfrac13\Im(\overline a\Delta_\Sigma a)
=\tfrac13\operatorname{div}_\Sigma\Im(\overline a\nabla_\Sigma a).
\]

This is the complete third-order phase equation claimed in the packet. Its right side is fixed by the actual plane response. No solution $h_2$, range theorem, norm bound, or expansion of an existing exact direction has been established. A nonzero constant $h_2$ cannot solve it: its right side integrates to zero and the radiation form would force $h_2=0$. This does not rule out nonconstant solutions.

The scalar moment escape is independently consistent: with $J=\Im\int\overline a\Lambda_0a>0$, the pulled-back DtN estimate and collar expansion yield $\int b_\delta=\delta J+O(\delta^2)$, $M_\delta=\delta^2J+O(\delta^3)$. Constant outer speed $cM_\delta/\int b_\delta=c\delta+O(\delta^2)$ compensates exactly that moment, and no more.

For the finite **unit** straight-normal update, both new walls are graphs over the same reference $\Sigma$, because parallel walls have exactly the same pulled-back normals. Their signed graph difference is

\[
g_\delta=\delta+t_\delta-h_\delta=-\tfrac12H\delta^2+O(\delta^3).
\]

Uniform $C^1$ remainders as assumed in `UNIT_STEP_GEOMETRY_CHECK.md` keep each graph embedded and make $g_\delta<0$ everywhere for small $\delta$, since $H_{\min}>0$. Inclusion reverses; the proposed outer trace of the updated inner field is then inside solid and is illegal. This is a conditional finite-update failure, not a PDE exclusion. Fixed $0<\tau<1$ changes the gap to $(1-\tau)\delta-\tau H\delta^2/2+O(\delta^3)>0$. Thus the same proof specifically does **not** obstruct damping, irregular high-cost controls, or every distinct endpoint.

## 5. A's exact finite-box geometry and copied reproduction

For A's entire nine-parameter box, $|P_j|\le1$, $P_2\ge-1/2$, and $(\|P_2'\|,\|P_3'\|,\|P_4'\|)\le(3,6,10)$ give

\[
.825\le R_-\le12.3,\quad 2.3\le R_+-R_-\le5.5,
\quad |R_-'|\le29.7.
\]

Positive smooth radial walls are embeddings, bound balls, and have connected exteriors by radial escape. Both are SC and CB. Their nonzero $P_2$ coefficients force polynomial degree at least two. A displaced axial sphere would require $R(t)^2-2ctR(t)+c^2-b^2=0$; its degrees cannot cancel when $\deg R\ge2$. This excludes shifted spheres, not merely centered ones.

The radial gap alone is not mistaken for Euclidean distance. For surface directions $\omega,\eta$, set $s=|\omega-\eta|$, $r_-=R_-(\omega)$, $r_+=R_+(\eta)$. Then

\[
2.3\le |r_+-r_-|+29.7s,\quad
|r_-\omega-r_+\eta|^2=(r_+-r_-)^2+r_-r_+s^2,
\quad r_-r_+\ge .825(3.125).
\]

Cauchy–Schwarz gives the squared dimensionless lower bound

\[
\frac{43642500}{2830938000}>(3/25)^2.
\]

The exact positive cross-multiplication margin is **1798120500**. Thus the complete wall distance exceeds $.12/k$, not just on samples.

For the stored path, differentiating the actual product $a(1+\alpha P_2+\beta P_3+\eta P_4)$ bounds its radial speed by $2.05|\dot a|+6(|\dot\alpha|+|\dot\beta|+|\dot\eta|)$; the outer bound adds $\sum|\dot g_j|$. Normal speed is at most radial speed divided by $k$. The convex parameter box contains every segment between all 25 stored nodes. My separate parsing check confirms all stored `z` number tokens round-trip to the same canonical decimal strings used by the author's exact-arithmetic script; no hidden replacement of the declared decimal geometry by binary values is needed.

The exact integrated-speed upper bounds have common denominator $10^{26}$ and numerators

\[
698893191344822695500000000,\qquad
823207008814166206500000000.
\]

They are respectively less than $6.989/k$ and $8.233/k$ after rescaling. The final node has **seven** box-face coordinates, indices 2–8. The script proves finite geometry/cost safety, not a zero residual or an iteration theorem.

I created the fresh `R1/reproduction001/`, copied the code to `code/` and immutable optimization input to `logs/`, and ran only that copied exact-geometry script. Output did not exist beforehand. It exited 0 under Node v24.21.0. The bindings are:

| Object | SHA-256, same for packet and copy/output |
|---|---|
| `code/exact_geometry_cost.js` | `b8b1192ea921aedd794fa33e18ec2560c594b9927b0918dc4884fb47629d6206` |
| `logs/optimization_v1.json` | `47de178f89491d493455c4bf316440c0fc19d19cf363421d902fe6cc8d68a259` |
| `logs/exact_geometry_cost_v1.json` | `756494a5ac4835da803ccc30a202d78ff5c9b265115a1705d0ee09bf78c8a5f2` |

`RUN.log` and `BINDINGS.json` are preserved there. The output is byte-identical. `audit_checks.js` independently recomputes the decimal path arithmetic and reads the frozen numerical summaries without loading or executing any MFS solver.

### Numerical boundary

Inspection of `joint_mfs.js` and `joint_second_phase_v2.js` confirms fixed unit-plane forcing, coefficients fitted to $-p$, outgoing interior source ansatz, fresh inner solves, and derivatives at **fixed** outer points. The computed $q$ uses the outer normal 
$(\sqrt{1-t^2}+\zeta t,\ t-\zeta\sqrt{1-t^2})/\sqrt{1+\zeta^2}$, $\zeta=\sqrt{1-t^2}R_+'(t)/R_+(t)$, not a radial derivative. Both equations are retained at small sampled $q$. The real four-column projection and recovered normal correction implement the declared sampled joint problem.

Readback confirms the full step has parameter change $\Delta\eta=-1.9848063519$, outer displacement about $9.7838853913/k$, and sampled radial margin $-2.0765693962/k$. It fails the chosen box and still leaves predicted sampled RMS about .57338. At $1/16$, the stored recomputed residual array independently has RMS .9379236730446183 and maximum 1.3508423494105857. The code/log report a sampled remainder RMS .01354686556; this is not a continuum Taylor bound. The exactly legal 25-node polynomial path does not certify the different recovered outer normal graph.

Missing are: complete inner trace residual bounds; azimuthal quadrature/alias bounds; a rigorously bounded current exterior inverse into the required outer trace/derivative norms; finite-difference/roundoff bounds; all-angle $q$ or divisibility control; whole recovered-wall smoothness/reach; and uniform nonlinear and endpoint estimates. Stable resolution/flux digits and sampled minima do not supply any of these. The stored optical mismatch rises from about 336.38 to 390.66 while a sampled trace objective improves; this is a diagnostic, not an exact monotonicity theorem. **Every scattering number remains uncertified.** No enlarged optimization or MFS reproduction was run.

## 6. C's materials, common fluid, full response and antecedents

Before radial deformation, set $t=e\cdot\omega$, $D_\sigma^0=\{(r-R)^2<a^2(c-\sigma t)\}$, $0<c<1$, $R>a\sqrt{1+c}$. The materials really overlap: the open set

\[
|t|<c,\qquad (r-R)^2<a^2(c-|t|)
\]

lies in both. At $r=R,t=0$ the inequalities are strict. Their overlap is not merely contact of walls. On the other hand opposite missing caps show nonnesting. Their two boundary intersections are the circles $t=0,r=R\pm a\sqrt c$, not common open walls.

For the plus bowl, stereographic coordinates $t=(|y|^2-1)/(1+|y|^2)$, $h=(r-R)/a$, followed by $v=\sqrt{1-c}\,y$, $w=\sqrt{1+|y|^2}\,h$, turn the inequality into $|v|^2+w^2<1+c$. The inverse is smooth through the closed ball and $r>0$. Reflection gives the other bowl. Their individual exteriors connect through their missing caps. The positive angular radial factor is a global homeomorphism and a smooth diffeomorphism near the materials; no smoothness at the fluid origin is needed. This verifies finite SC/CB topology, including the corrugated family.

With scale $s(\omega)>0$, the **two** common-fluid components are exactly

\[
E=\{r>s(\omega)[R+a\sqrt{c+|t|}]\},\qquad
H=\{r<s(\omega)[R-a\sqrt{c+|t|}]\}.
\]

Equality of far fields identifies the fields only in $E$. For a contradiction using $U_1$, the safe domain is $V=\operatorname{int}(\mathbb R^3\setminus E)\setminus\overline{D_1}$, after relabeling to make it nonempty. It is a subset of the actual $G_1$ and includes the hidden chamber. Its boundary values of $U_1$ vanish either on its own wall or by limits from $E$ on an exposed opponent wall. Hidden-facing opponent wall pieces are interior to this comparison region when they lie in $G_1$, and receive no invented zero trace.

The seam issue is handled correctly: continuity to the bounded closure and zero boundary values allow truncations $\operatorname{sgn}(v)(|v|-\epsilon)_+$ with compact support in $V$. They converge in $H^1$, so the real/imaginary parts belong to $H_0^1(V)$. The subsequent zero extension is an energy device; no homogeneous PDE extension through material is claimed.

For common $C_N$ symmetry, the character projection is infinite rank, retaining every $m=\ell+jN$. The projected **actual** field has zero entire trace on the invariant $V$. Fourier Parseval on its $H^1$ zero extension gives

\[
\int_V|\nabla w|^2\ge\frac{q_\ell^2}{B^2}\int_V|w|^2,
\qquad q_\ell=\min_{j\in\mathbb Z}|\ell+jN|.
\]

The energy identity at $k^2$ forces $w=0$ if $q_\ell>kB$. Continuation occurs in $G_1$, where all rotated evaluations are legal. Nonaxial incidence has a nonzero character projection: its Bessel expansion contains $i^\ell J_\ell(k\beta\rho)$, nonzero for small positive $\rho$. At a suitable fixed transverse point, its magnitude stays positive along the axial line to infinity. It cannot be the negative of an outgoing $O(1/r)$ projection. This reconstructs the full stated finite-symmetry exclusion without removing tails or assuming individual modes solve the nonsymmetric problem.

For the explicit $N=12$ instance, $kB=(11/10)(4+\sqrt{3/2})<231/40<6$. The paired $m=6+12j$ source series gives $P_6p=-2\sum_{j\ge0}J_{6+12j}(1)<-3/71680$. The alternating-series estimate for $J_6(1)$ yields this exact constant. It bounds a derived **incident projection**, not the actual residual or far-field difference.

The first-harmonic source test also retains physical provenance: $q_j=P_jq$ is nonzero on every open wall patch by zero-Cauchy continuation of $P_jU$. For the stated real normal speeds, the products in `ATTEMPTS_AND_FAILURES.md` are

\[
P_6(h_{\cos}q)=\tfrac A2(e^{i\phi}q_5+e^{-i\phi}q_7),\quad
P_6(h_{\sin}q)=\tfrac A{2i}(e^{i\phi}q_5-e^{-i\phi}q_7).
\]

They cannot both vanish on a patch where $A\ne0$. This supplies a nonzero forced boundary channel, not a controlled useful response or a nonlinear inverse.

Provenance is correctly corrected: the character method and nonoutgoing source test already occur in T002 author B; continuous rotational scope occurs in C065 and Borges–Lai. The public proof's equality on the entire complement/raw-difference step is not justified for arbitrary hidden common fluid. I do **not** import that step. C's filled-envelope argument reconstructs the needed conclusion safely. Its nonnested scope extension remains a complete scoped supporting author proof, not a new accepted terminal mechanism.

For axial incidence, reflection of the actual negative-incidence response on one bowl yields the other bowl's positive-incidence response. With fixed algebraic cosine/sine components,

\[
f_+^{(+d)}-f_-^{(+d)}=2O_Jf_c+2iE_Jf_s,\qquad
\|f_+-f_-\|_2^2=4(\|O_Jf_c\|_2^2+\|E_Jf_s\|_2^2).
\]

The parity subspaces are orthogonal; the two actual channels cannot cancel by a free phase. No auxiliary source is used as a physical replacement. Inspection of the diagnostic code confirms its exposed target points $t>0,r=4+\sqrt{.5+t}$ lie in the plus bowl's true fluid, and its listed hidden points lie in $H$. Its sources lie strictly inside the parameter-ball contraction. The numerical response remains uncertified and is not needed for the exact contact exclusion below.

## 7. Complete C033 check and its application

The complete supplied C033 source has SHA-256 `afbfcebe167495aa63ee4085ff068ebca06c07c80f1a46dca0adef5070a7fe3c`. I checked all its proof, not its historical label. The assumptions are bounded one-sided smooth materials, connected individual exteriors, the same unit plane, all physical zero walls, outgoing scattered parts, and hypothetical equal full complex far fields. Assertion 3 applies only to exposed transverse intersection components.

The finite-order step is substantive and checks as follows. For the harmonic lift and the weighted quantities $H_y,I_y,J_y$, integration gives

\[
H_y'=(n+2)H_y/s+I_y/(2s),\quad
sI_y'=(n+2)I_y+8J_y+B_y.
\]

The signed boundary term $B_y$ has the stated plus sign. Choosing the interior center $y=Ar^2e_n$ makes $(x-y)\cdot\nu\ge0$ on the needed boundary portion. Thus $I_y/H_y$ is nondecreasing, by $I_y^2\le16H_yJ_y$. The shifted-center three-radius comparison yields a multiplicative loss $1+O(r)$ in successive dyadic log ratios. Its product is finite, giving a power lower bound at the boundary. Infinite flatness would contradict this. The argument is local, uses true-side derivatives and the four-dimensional harmonic lift, and requires no analytic wall.

The no-tangent-secondary-sheet argument uses the smooth integral divided difference on an accumulating **open** sign set, rather than division by a normal derivative or a cone assumption. Its flat jet would force a nonzero leading harmonic polynomial to have both zero value and normal derivative on a plane, impossible. Both parallel orientations are handled using the actual accessible common fluid. The clopen argument for shared components and the transverse local chart then make the remaining exposed intersection a compact union of circles.

At each transverse point, limits through $E$ identify all true boundary jets. The nonzero leading real harmonic polynomial vanishes on both tangent planes. Taking the highest power along their intersection leaves a nonzero planar homogeneous harmonic polynomial, whose two zero lines force a rational multiple of $\pi$. Continuity along a connected circle makes that angle constant. None of these steps equates fields in $H$ or asserts homogeneous continuation through solid.

For the bowls, the **outer** contact curve is exposed and transverse. Put $r_0=R+a\sqrt c$, assume the specified $s_t(0,\phi)=0$. Differentiating the actual defining functions gives normals proportional to

\[
\frac{2a\sqrt c}{s}\left(e_r-\frac{s_\phi}{s}e_\phi\right)
\ \pm\ \frac{a^2}{sr_0}e_t,
\qquad
\tan(\theta/2)=\frac{a}{2r_0\sqrt c\sqrt{1+(s_\phi/s)^2}}.
\]

The tangential $s_\phi$ term cannot be removed. A positive nonconstant periodic $s$ has a zero derivative at an extremum and a nonzero derivative elsewhere, so this angle varies. The original C12 factor and the recorded first-harmonic product are nonconstant; in the latter the order-12 coefficient remains .1. C033 therefore excludes these concrete pairs for every incident direction. The hidden-facing inner contact is not used.

For the un-corrugated axial pair,

\[
\tan(\theta/2)=\frac1{4\sqrt2+1},\qquad
\beta=2\cos\theta=\frac{480+8\sqrt2}{257},\qquad
257\beta^2-960\beta+896=0.
\]

The quadratic is primitive and irreducible, with discriminant $512$, between $22^2$ and $23^2$. If $\theta/\pi$ were rational, $\beta=z+z^{-1}$ for a root of unity, and the recurrence $S_{n+1}=XS_n-S_{n-1}$ makes it a root of a monic integer polynomial $S_q-2$. Gauss's lemma would force the primitive minimal polynomial's leading coefficient 257 to divide 1. Contradiction. This independently verifies the exact irrational-angle gate. It is a reuse of C033, not a new C099 exclusion theorem or an inference from floating axial data.

## 8. Errors, countertests and wording limits

No new uncorrected sign, topology, or logical error was found in the **selected boundary claims with their explicit corrections and hypotheses**. This does not certify every sentence or computation in all 152 files. The following distinctions must remain visible:

| Item | Precise finding |
|---|---|
| A `PROOF.md:13`, `P2(t)>==-1/2` | Literal malformed inequality. `PACKET01_ERRATA.md:4` explicitly supplies $P_2\ge-1/2$, which is what the proof actually uses. No silent edit was made. |
| Earlier six-active-controls wording | Exact readback gives seven endpoint box-face coordinates; the packet's errata already records the correction. |
| C `AXIAL_FINAL_ATTACK.md:5`, “Actual surviving geometry” | Incorrect if read as surviving all old exclusions. Its appended lines 89–93 and C033 correction expressly supersede that meaning. The axial pair is excluded, not merely numerically unresolved. |
| Earlier C novelty and “no numerical … performed” sentences | Chronological statements are superseded by the supplied scope corrections and final attempt annotation. The current claim cannot reuse those earlier sentences as its final status. |
| Public Borges–Lai proof, lines 308–316 | Equality in all common fluid and zero trace on a raw difference are unsupported without further geometry. They are not imported. The complete current filled-envelope proof is the actual support. |
| B injectivity / scalar escape | Neither proves that the actual third-order RHS is in range. Damping is an explicit countertest to extending the unit-step geometric failure to all steps. |
| Scalar phase tests at $q=0$ | The smooth-divisibility counterexample above refutes their sufficiency. No actual physical conormal is fabricated from it. |
| MFS sample agreement | Does not imply a continuum trace/error bound or a legal smooth recovered wall. Exact geometry and floating PDE diagnostics have separate evidence levels. |

Two clarifications are recommended to the lead, without changing frozen files:

1. `lead/SECOND_PHASE_MECHANISM.md:44` and the corresponding first-arrow wording should say **“for the selected strict-nested correction route”** before requiring a distinct positive-gap endpoint. Positive separation is not a proved necessary property of every original nonnested CB/SC competitor. The current text is safe only as the chosen route's boundary, not a reduction of the whole target to separated nesting.
2. `authors/C/AXIAL_FINAL_ATTACK.md:54` says each approximate scattered field solves Helmholtz outside its sources. This is correct for the **exact ring-potential ansatz**, whose integral is displayed there. It must not be read as exact PDE/axisymmetry certification of the implemented quadrature values. A finite azimuthal sum can instead be realized as a three-dimensional point-source field, but then it is only discretely rotational and its exact far field is not the continuous-ring $J_0$ expression used by the code. Azimuthally symmetrizing its meridian evaluations does not generally preserve Helmholtz. The code also numerically approximates $J_0$. Suggested wording: “The underlying exact ring ansatz solves Helmholtz; its saved quadrature evaluations and far-field evaluations carry unbounded-in-this-packet numerical error.” This is a numerical-semantics clarification, not a rejection of the exact ansatz or the already stated uncertified status.

The latter two points are not new carrying mathematics and do not change the researched-boundary outcome. I have not silently supplied a missing existence result, continuum estimate, or source-realization theorem.

## 9. Complete supporting candidates versus terminal contribution

The packet does contain complete supporting candidate texts. They are not erased by “no new terminal bridge”:

| Object | Audit classification and current limit |
|---|---|
| A geometry and exact path arithmetic | Independently supported finite-box facts and reproduced exact computation; no field certificate. |
| A nonlocal translation-average theorem | Complete scoped optical/real-divisibility argument; the mean-response obstruction is an antecedent of C089 A2. It is not a new realizable seed. |
| B scoped V1 A–D | Complete source-dependent optical/adjoint/chord and one-moment compensation arguments. C089 A2–A3 already carries the relevant optical obstruction. No joint range or endpoint follows. |
| B third-order and unit-step notes | Supported conditional derivations; the actual solution, strong remainder assumptions for a solution family, and endpoint remain unproved. |
| C-CN | Complete scoped nonnested finite-character exclusion reconstructed here; method duplicated from prior T002 B with an explicit comparison-domain extension. The concrete bowls also meet an old C033 exclusion. No general nonnested uniqueness is inferred. |
| A/C numerical diagnostics | Author research, all physical fields and errors uncertified. Recomputed statistics of stored arrays are not physical certification. |

C089 was read as provenance, including its explicit one-sided chord consequence and the fact that the average of two different actual far fields violates the optical identity. The earlier C069 arbitrary-compatible-RHS obstruction does not exclude the particular actual residual; it is not used that way. No current byte-bound service request, return, acceptance or rejection is present or claimed for these C099 candidates. Historical references to such statuses remain historical exposure. The user states that this stage has no service request, and I made none; I did not independently query external queues.

Thus this is not a concealed rejected complete terminal candidate, nor an accepted supporting theorem being silently promoted. Full mathematical support for a scoped fact, novelty/contribution, selection for submission, service acceptance, and archival completion remain separate.

## 10. Single first unsupported arrow and return state

**First unsupported arrow:** for a selected actual nonspherical pair in the current strict-nested route, establish attainable **complete** second-phase correction by joint real geometry, with useful whole-response error and nonlinear cost control sufficient to reach a smooth distinct positive-gap endpoint.

The finite A computation does not cross this arrow; B's scalar moment and injectivity do not cross it; C's excluded examples do not provide a replacement candidate. This route-local arrow is not asserted equivalent to the original all-class target. CB and SC both remain unresolved.

The finite audit is complete. All R1-owned execution requests have returned; there are no owned authors, reviewers, service requests or background processes pending. No Goal/Git/config/account/database/install/Device-B/Lean action, child spawn or model test was performed. Only `results/c018_topology/T004/reviews/R1/` was written. Root retains every Goal, archive and acceptance decision.

Reproduction: inspect `reproduction001/BINDINGS.json` and `RUN.log`. To repeat the exact geometry run, use another fresh review-owned directory with the same `code/` and `logs/` layout, copy the two bound inputs byte-for-byte, leave the output absent, and run the copied `exact_geometry_cost.js`. Do not execute the frozen packet or overwrite the already reproduced output. `ARITHMETIC_CHECKS.json` records my separate finite readback/counterchecks. No MFS rerun is needed or authorized by this report.
