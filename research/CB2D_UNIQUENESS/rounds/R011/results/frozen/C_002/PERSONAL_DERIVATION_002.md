# R011 C002 — complementary currents, their exact cancellation, and full-source tests

Date: 2026-10-19. Terminal verdict: **CHECKPOINT**.

Same C native author/challenger identity; not a new independent reviewer of C001
or a full-X0 verifier. RH_MODE=RETHLAS_ONLY. Requested gpt-6-astra/ultra;
actual backend weights UNKNOWN. Problem cb2d/CB2D-R001-20261016; fixed baseline
e09834271dda414b5171718e181b43a9f15e1150. Activation
CB2D-R011-20261019T112534Z-f3360c5e, T0=2026-10-19T11:25:34Z,
HARD_END=2026-10-19T17:25:34Z. This stage does not end the round.

All 001 files are preserved. Only results/R011_C contains new writes. No
nested model, denied-tool replay, direct memory write, external search, Git,
service, configuration, control, Goal, or verifier operation was performed.

## 1. Inputs, exact scope, and result

The original fixed k>0, d, coefficient-one p=exp(ik d·x), both original legal
materials, their complete actual q, full Hankel kernels, all phases, normal
zeros, resonance kernels, and physical domains remain unchanged. X0 is not
substituted for general X2, N2, M, or the original target.

New frozen inputs read completely:

- MAIN_001/PERSONAL_DERIVATION_001.md, 348 lines, 20531 bytes,
  SHA256 `0f8e0a60014d3b8a459b1303cd8139900ef9a4fbdfabadecb10f6f46088a7cd0`.
- B_001/PERSONAL_DERIVATION_001.md, 458 lines, 40511 bytes,
  SHA256 `47958dc5b428fa3336436183815da7a41e64720e02039b119a39a8fc143d7bfc`.

Their manifests, coverage and result files were also read completely. All 20
manifest-bound packet files were byte/hash checked. Checking a file's bytes
does not claim its text was read. The precise separation is in READ_LEDGER_002.
The paths recorded as original source locations in the manifests were not
followed outside this workspace.

C001 is reused in the same author context, with its unchanged derivation hash
`33a57356002a6ed6b358f2c2a1f25766bb21aaca791eda8a46ef50c66f06f794`.
Its read R001 chain supplies complete bounded Lipschitz Jordan cells and actual
weak solutions on them. The present current and source formulas are derived
below rather than inherited from the new packets' author status.

**Outcome.** The proposed complementary-current identity is correct. Its
capacity substitution cancels exactly to the imaginary drift equation. It
does not contradict B's strictly positive phase-average coefficient or main's
cut action. The regularized real-quotient pole survives as a singular scalar
weight on a smooth, nonzero combined current; Section 5 identifies its exact
coefficient. Two additional calculations were executed:

1. A denominator combining both complementary fields is genuinely bounded
   below by 1/2, but its smooth connection has the nonzero curvature (6.2).
   Thus removal of scalar zeros replaces the defect by a retained curvature,
   not by a closed phase one-form.
2. The full outgoing source response of B's specific regularized test is
   calculated in Section 7. Its complete wall Cauchy trace and all outgoing
   channels are zero because the test is clamped, while its explicit volume
   forcing is nonzero. The positive quotient terms are balanced inside that
   forcing. This is a computed failure diagnosis for this test family, not a
   replacement of physical Cauchy matching by moments.

These are D diagnostics only. No new physical S/I/T exclusion, complete branch,
independent acceptance, or whole-problem blueprint is supplied.

## 2. Separate the fields, phases, and domains before calculating

On a complete actual cell C⊂Q_j use V=U_j, s=V−p. In X0 these restrictions
come from the single glued V on O=G1∪G2. In general X2 use each U_j separately;
no equality in hidden common fluid is asserted. Alternatively, for strict N2
use the genuine annulus A=D+\overline(D-) and V=U− there. In either case
V=0 on the entire comparison boundary, with the actual normal derivative
\(Q_n=\partial_nV\). For a cell this is −q_j on its own-wall arcs and +q_ell
on the other wall's exposed arcs. For A it is −q− on the inner wall and +q+
on the outer wall. No unexposed other-wall interior trace is set to zero.

Write

\[
 w=\bar pV=a+ib,\quad z=1-w=-\bar p s,\quad
 R=|w|^2=|V|^2,\quad S=|z|^2=|s|^2=1-2a+R.
\]

Use \(J_w=\Im(\bar w\nabla w)\), \(J_z=\Im(\bar z\nabla z)\) and the
physical currents \(j_V=\Im(\bar V\nabla V)\),
\(j_s=\Im(\bar s\nabla s)\). The rotation is
\(\mathsf J(x_1,x_2)=(-x_2,x_1)\). A positive boundary tangent is τ=J n.

Crucially, B's phases are
\(u=\Re(e^{-i\alpha}V), v=\Im(e^{-i\alpha}V)\) for **constant** α.
They satisfy Lu=Lv=0. They must not be replaced in B's Picone proof by a,b:
the latter satisfy instead

\[
 \Delta a-2kd\cdot\nabla b=0,\qquad
 \Delta b+2kd\cdot\nabla a=0. \tag{2.1}
\]

The full product formula behind this distinction is
\(L(ph)=p\Delta h+2ikp\,d\cdot\nabla h\). If Lh=0 it is still
\(p(2ikd\cdot\nabla h-k^2h)\), not zero.

## 3. The exact current bridge and the source it carries globally

**Statement.** On each actual fluid domain,

\[
 \boxed{j_V-j_s=D:=\nabla b+k(2a-1)d.} \tag{3.1}
\]

**Proof.** Direct expansion gives
\(J_z=J_w-\nabla b\), \(j_V=J_w+kRd\),
\(j_s=J_z+kSd\). Since R−S=2a−1, subtraction proves (3.1).
Its divergence is exactly the second equation of (2.1), since both physical
currents are divergence free in the fluid. Its curl is
\(2k\nabla a\times d\), generally nonzero. In particular D is not just a
gradient despite the first term in its displayed formula.

On the complete zero boundary w=0, z=1, hence

\[
 j_V=0,\quad
 j_s=kd-(\partial_nb)n,\quad
 D=(\partial_nb)n-kd,\quad
 \partial_nb=\Im(\bar pQ_n). \tag{3.2}
\]

These hold also at every q=0. No normal derivative is divided out.

### 3.1 Whole-graph source and the failed scattered-stream identification

In X0 retain main/C001's actual extensions
\(Z=W_1+W_2-W_*\), \(LZ=\Sigma\),
\(Z=p-\mathcal S\Sigma\). Z is zero on the support of the full original
wall distribution Σ. Define \(s_e=Z-p=-\mathcal S\Sigma\) on the whole
plane as a mathematical extension, not as a physical interior solution.
Distributional product differentiation gives

\[
 \operatorname{div}j_Z=\Im(\bar Z\Sigma)=0,
\quad
 \boxed{\operatorname{div}j_{s_e}=-\Im(\bar p\Sigma),\qquad
        \operatorname{div}D_e=+\Im(\bar p\Sigma).} \tag{3.3}
\]

The trace of s_e on every contributing source arc is −p. Its nonzero source
cannot be removed by noting that the two complementary zero sets are disjoint.
Integrating the source gives

\[
 -\Im\langle\Sigma,\bar p\rangle
       =\mathcal R:=\frac1{8\pi}\|F\|_{L^2(S^1)}^2>0. \tag{3.4}
\]

Thus main's global stream function for j_Z cannot also be used for j_s.
Already on each original exterior, a collar loop enclosing its wall has
\(\oint\mathsf Jj_s\cdot\tau=\mathcal R\), whereas the same period for
\(\mathsf JD\) is −Rcal. The periods cancel for j_V. On a simply connected
complete cell one may take local stream functions for both, but on a genuine
N2 annulus the nonzero scattered period prevents a single-valued scattered
stream. The fluxes on the two walls agree; they do not separately vanish.

This supplies an exact full-source obstruction to the tempting *connection*
“the total stream is globally single-valued, so the scattered stream can be
used on the same graph with the same constants.” Neither frozen author text
asserts that connection; it is rejected here before use.

## 4. Execute the capacity substitution on the same actual domain

### 4.1 Complete cell: cancellation for every legitimate gradient test

Let H∈H1(C) have a legitimate trace (smooth tests suffice first). Since
div j_V=0 and its whole boundary flux is zero,
\(\int_C j_V\cdot\nabla H=0\). From (3.2),

\[
 \int_Cj_s\cdot\nabla H
       =k\int_Cd\cdot\nabla H-\int_{\partial C}H\partial_nb. \tag{4.1}
\]

The b equation, with a=b=0 on the boundary, gives

\[
 \int_C\nabla b\cdot\nabla H
    =\int_{\partial C}H\partial_nb-2k\int_Ca\,d\cdot\nabla H. \tag{4.2}
\]

Indeed −∫HΔb=2k∫H d·∇a=−2k∫a d·∇H, with the full zero trace of a.
Adding (4.1), (4.2), and \(k\int_C(2a-1)d\cdot\nabla H\) gives exactly
zero. The wall terms, both drift terms, and the constant plane term cancel.
There is no additional equation beyond (2.1). This is a calculation on the
same complete C, not a sum of unrelated sector identities.

For the exact C001 test, fix ε>0, t=S+ε² and
\(a_s=J_z/t=\nabla\varphi+\mathsf J\nabla\psi\).
Here Δψ=curl(a_s), ∂nψ=0, its mean is fixed, and φ has zero boundary trace
on the one-component cell boundary. All zeros of s are retained in curl(a_s).
Let H be t-harmonic. Equation (3.1) becomes the stronger pointwise bookkeeping

\[
 \boxed{j_V=t\nabla\varphi+t\mathsf J\nabla\psi+
                   \nabla b+kRd.} \tag{4.3}
\]

The gradient φ pairs to zero with t∇H, and hence

\[
 0=\int_Ct\mathsf J\nabla\psi\cdot\nabla H
             +\int_C\nabla b\cdot\nabla H
             +k\int_CRd\cdot\nabla H. \tag{4.4}
\]

Insert (4.2): this is precisely C001 (7.1), because S−1=R−2a.
It has not supplied a sign for its curl or volume term. Even the ordinary
gradient b cannot simply be dropped against this weighted harmonic test:
\(\int\nabla b\cdot\nabla H=\int b\nabla\log t\cdot\nabla H\),
obtained from b=0 and ΔH=−∇log(t)·∇H.

Discontinuous assignments 0 and 1 on adjacent corner arcs are not used.
Weak versions follow by approximation of legitimate H1 tests and the actual
bounded-gradient traces. No artificial vertex term or hidden wall disappears.

### 4.2 Genuine N2 annulus: the relative phase and radiation reappear

Keep the same annulus as C001, and let H=1 on Γ−, H=0 on Γ+, div(t∇H)=0.
Write Ccal=∫t|∇H|², Bcal=∫t d·∇H, Vcal=∫t J∇ψ·∇H.
The Hodge gradient has φ=0 on Γ+, φ=cε on Γ−; cε is real in the all-zero
regularization and is not assumed to be an integer multiple of 2π.

Equation (4.3), tested against H, gives

\[
 0=c_\epsilon\mathcal C+\mathcal V+
             \int_A\nabla b\cdot\nabla H+k\int_ARd\cdot\nabla H.
\]

Now (4.2) on A has
\(\int_{\partial A}H\partial_nb=\mathcal R\): on the inner wall n=−ν−,
so this is \(-\Im\int_{\Gamma_-}\bar p q_-\), not its negative.
Also ∫A d·∇H=0. Consequently the displayed equation is exactly

\[
 \boxed{\mathcal R+c_\epsilon\mathcal C+k\mathcal B+\mathcal V=0,} \tag{4.5}
\]

the old C001 identity. If s is zero-free on the entire closed annulus, its
positive lower bound pays the limit, ψ tends to zero, and cε tends to the
actual relative integer 2πm. Neither zero-freeness nor m=0 is inferred from
V=0 on the two walls. The complementary current does not change these debts.

### 4.3 Main's cut energy is not a gradient test on the uncut cell

Let D0 be a finite cut subdomain of C\{V=0} on which θ=arg V is single-valued,
as in main (3.1). Then

\[
 \int_{D_0}\frac{|j_V|^2}{|V|^2}
 =\int_{D_0}(j_s+D)\cdot\nabla\theta
 =\int_{\partial D_0}\theta j_s\cdot n
       +\int_{\partial D_0}\theta D\cdot n. \tag{4.6}
\]

Both artificial cut banks and every zero-set contour occur on the right.
On true zero walls the two vector currents cancel by (3.2); a limit of their
phase-weighted integrals still requires the stated contour control. Along a cut the phase
jump is the total-field jump; smoothness or nonvanishing of s does not set it
to zero. Under main's additional finite regular-vortex hypotheses, the two
cut actions add to
\(2\pi\sum n_\nu(\Psi_V(a_\nu)-c)\), with the same sign as main's formula.
For general zero sets the finite-domain identity (4.6), with all contours,
is the statement retained. No unproved limiting finite-vortex sum is imposed.

This explains the difference between (4.4)'s zero gradient pairing and the
strictly positive cut action. They use different admissible test classes.

## 5. Which term pays a total-field quotient pole?

Use B's original constant-phase u,v, not the gauge components a,b. Then
\(j_V=u\nabla v-v\nabla u\). For η>0 put

\[
 P_\eta=\nabla v-\frac{uv}{u^2+\eta^2}\nabla u.
\]

An exact algebraic decomposition is

\[
 \boxed{P_\eta=
   \frac{u}{u^2+\eta^2}\,[j_s+\nabla b+k(2a-1)d]
       +\frac{\eta^2}{u^2+\eta^2}\nabla v.} \tag{5.1}
\]

This retains the singular **scalar coefficient** even when s and its phase
are perfectly regular. On B's regular nodal patch u=0, |∇u|>0, v≠0,

\[
 j_s+D=j_V=-v\nabla u\ne0. \tag{5.2}
\]

For a smooth compact cutoff χ in that patch, changing variable t=u proves

\[
 \lim_{\eta\downarrow0}\eta\int_C\chi|P_\eta|^2
 =\frac\pi2\int_{u=0}\chi\frac{|j_s+D|^2}{|\nabla u|}\,ds
 =\frac\pi2\int_{u=0}\chi v^2|\nabla u|\,ds>0. \tag{5.3}
\]

Here the dominant squared coefficient is
\(u^2/(u^2+\eta^2)^2\); its scaled integral is π/2. The cross coefficient
has absolute t-integral bounded independently of η,
\(\int |t|\eta^2/(t^2+\eta^2)^2dt=1\), and the last squared coefficient
has integral O(η). Smooth bounded local factors therefore make both disappear
after multiplication by η. This derives the pole coefficient directly after
the complementary substitution, not by merely citing B's answer.

It agrees with B's positive right-hand defect, whose kernel is
\(\eta^2/(u^2+\eta^2)^2\) and has the same scaled integral π/2.
The independence argument and nodal-domain proof in B §5.4 establish that such
a patch occurs for every constant α in every actual cell. That theorem does
not itself require s≠0 on the patch. When s is nonzero there, (5.1)–(5.3) still
show exactly why its regularity does not help.

The phase-average coefficient has the equally exact substitution

\[
 \mathcal P_C:=\int_C\frac{|j_V|^2}{|V|}
 =\int_C\frac{|j_s+\nabla b+k(2a-1)d|^2}{|V|}>0. \tag{5.4}
\]

Its integrable meaning is the **grouped** numerator, bounded by
|V||∇V|². At V=0, s=−p is nonzero, and j_s and D cancel there. Splitting
(5.4) into three separate improper integrals need not be legal: for a zero
of order m≥2, their individual constant leading terms divided by |V| can
already be nonintegrable in two dimensions. A zero arc can give the same
problem. The retained cross term pays that cancellation. There is no positive
estimate obtained by discarding it.

### 5.1 Exact local pressure test of the pole-removal inference

Target claim: “if the complementary scattered field is nonzero near a regular
real-phase pole, the total-field quotient defect is removable.” This claim
does not mention the entire outgoing boundary graph, and it is false locally.

With the same fixed k and coordinates d=(1,0), take
\(p=e^{ikx}\), \(V=\sin(kx)+i\sin(ky)\), \(s=V-p\).
Both V and s satisfy Helmholtz. At \(x_0=(0,\pi/(2k))\),

\[
 u=0,\ v=1,\ \nabla u=kd,\ \nabla v=0,
 \quad s=i-1\ne0,\quad j_s=0,\quad D=-kd,\quad j_V=-kd.
\]

The entire leading pole is paid here by the retained D term. By continuity s
is nonzero on a neighborhood. This is an analytic local test of that exact
weakened lemma, not a physical original-data pair, a density search, or a
counterexample to X0. It has no claimed outgoing realization or double-wall
obstacle geometry.

## 6. A joint nonvanishing denominator: exact curvature, not a new phase

The two actual zero sets w=0 and w=1 are disjoint. Here one can derive a genuine
quantitative statement rather than assume one:

\[
 T=R+S=2|w-\tfrac12|^2+\tfrac12\ge\tfrac12.
\]

Try to avoid both scalar singularities simultaneously with

\[
 A=\frac{J_w+J_z}{T}
   =\frac{(2a-1)\nabla b-2b\nabla a}{T},
 \qquad j_V+j_s=T(A+kd). \tag{6.1}
\]

This is everywhere smooth in the actual fluid, including both zero sets.
Nevertheless direct differentiation gives

\[
 \boxed{\operatorname{curl}A
        =\frac{2\det(\nabla a,\nabla b)}{T^2}.} \tag{6.2}
\]

For verification set x=a−1/2, y=b. The numerator is
2(x∇y−y∇x), whose curl is 4 det(∇x,∇y). Subtracting the derivative of
T=2(x²+y²)+1/2 leaves exactly (6.2). Its sign is unrestricted. At w=0 the
denominator is 1, and the local field of §5.1 at the origin has
det(∇a,∇b)=k², hence curl A=2k². The scattered field is nonzero there.
Thus even the uniformly nonsingular joint expression is not generally a
gradient of a real phase.

On a complete cell its tangential trace is zero, so its total curl integral
is zero, not its pointwise curl. Decompose A=∇φ+J∇ψ using the mean-zero
Neumann problem Δψ=curl A and φ=0 on the boundary. For any legitimate
T-harmonic H, the same full boundary calculation now gives

\[
 -\int_{\partial C}H\partial_nb
     =k\int_C(T-1)d\cdot\nabla H
             +\int_CT\mathsf J\nabla\psi\cdot\nabla H. \tag{6.3}
\]

This construction requires no regularization or inverse Helmholtz operator.
It has replaced the scalar-zero curl by the explicit smooth curvature (6.2).
On an annulus the analogous potential difference is a real number, not an
integer: A is not a scalar argument one-form. Under global zero extension its
weighted current still has
\(\operatorname{div}[T(A+kd)]=-\Im(\bar p\Sigma)\), preserving the entire
radiation source. No curvature positivity is supplied by B's positive
\(\mathcal P_C\) or main's nonholomorphic Hopf degree. This joint attempt
therefore yields a controlled denominator but not the missing sign.

## 7. Different full-source attack: the entire outgoing response of the pole test

The preceding capacity interface is the drift equation in disguise. We now
test the **complete complex outgoing source representation**, rather than its
current flux, against the specific actual regularized quotient test. This
does not introduce a physical illumination or a freely chosen actual density.

Fix η>0 and the same actual u,v on a complete cell C, or on the genuine N2
annulus. Define

\[
 h_\eta=\frac{uv^2}{u^2+\eta^2}.
\]

Because u=v=0 on the whole boundary, hη and its full first gradient have
zero traces there. No q≠0 assumption is needed. Extend hη by zero outside
the comparison domain, calling the extension \(\widetilde h_\eta\).
It is compactly supported and has zero Cauchy data; weak integration by parts
gives no surface delta or derivative delta. The bounded actual derivatives
and finite Lipschitz corners suffice; the normal trace is zero also at every
normal zero and the shrinking corner contour terms vanish.

Set \(D_\eta=u^2+\eta^2\). The entire volume source is

\[
\begin{aligned}
 f_\eta:=Lh_\eta={}&
 \frac{2u}{D_\eta}|\nabla v|^2
 +\frac{4v(\eta^2-u^2)}{D_\eta^2}\nabla u\cdot\nabla v\\
 &+\frac{2uv^2(u^2-3\eta^2)}{D_\eta^3}|\nabla u|^2
 -\frac{2k^2\eta^2uv^2}{D_\eta^2}. \tag{7.1}
\end{aligned}
\]

For example h_u=v²(η²−u²)/Dη²,
h_uu=2uv²(u²−3η²)/Dη³, h_uv=2v(η²−u²)/Dη², h_vv=2u/Dη.
Using Δu=−k²u and Δv=−k²v supplies the final term. Thus
\(L\widetilde h_\eta=1_Cf_\eta\), with the corresponding annular version.
The source is nonzero: hη is nonzero on some actual open set, and a nonzero
compactly supported globally homogeneous Helmholtz field is impossible.
There is no sign on fη; its mixed and zeroth-order terms are essential.

Let S_vol denote convolution with the **full** Φ=(i/4)H0^(1), LΦ=−δ.
Global outgoing uniqueness or direct Green representation gives

\[
 \boxed{\mathcal S_{\rm vol}(1_Cf_\eta)=-\widetilde h_\eta.} \tag{7.2}
\]

Consequently its full outgoing field and its full Cauchy data vanish outside
the support, including every enclosing physical circle. Every outgoing channel
vanishes at once; this is an exact compact-potential identity, not a finite
projection or a finite-mode impossibility argument.

For X0 and for the genuine N2 annulus, \(\widetilde h_\eta\) and its gradient
vanish on **both entire original walls**. In X0 a cell C⊂Q_j lies inside the
other material away from its exposed boundary; an interior point of C on the
other wall would have a common-fluid collar in E, contradicting C∩cl(E)=∅.
Thus no hidden other-wall interior term is being overlooked in this X0 use.
Full-kernel reciprocity now gives, separately for each original actual q_j,

\[
 \int_C f_\eta\,\mathcal S_jq_j
       =\int_{\Gamma_j}q_j\,\mathcal S_{\rm vol}f_\eta
       =-\int_{\Gamma_j}q_j\widetilde h_\eta=0,
 \qquad \int_Cf_\eta p=0. \tag{7.3}
\]

The full regular part and the logarithmic part of Φ are both in (7.2)–(7.3).
For fixed η the bounded compact volume density makes the logarithmic pairings
integrable. No invented modulus-square source is being used.

In general X2 the other wall may pass through C. Then the second equality in
(7.3) is still valid, but its last value is the retained term
\(-\int_{\Gamma_\ell\cap C}q_\ell h_\eta\), not zero. The own-field pairing
remains zero. This is the precise scope limitation; no hidden-field equality
is imported.

### 7.1 Locate the positive terms inside the zero outgoing response

The weak equation tested by hη is

\[
 \int_C\frac{(\eta^2-u^2)v^2}{D_\eta^2}|\nabla u|^2
       +\frac{2uv}{D_\eta}\nabla u\cdot\nabla v
       =k^2\int_C\frac{u^2v^2}{D_\eta}. \tag{7.4}
\]

Subtract it from the v energy identity. The computed result is exactly

\[
 \int_C|P_\eta|^2
   =\int_C\frac{\eta^2v^2|\nabla u|^2}{D_\eta^2}
           +k^2\int_C\frac{\eta^2v^2}{D_\eta}. \tag{7.5}
\]

Thus the positive pole term and its positive-frequency companion occur with
the mixed derivative terms of the nonzero source (7.1); full outgoing
vanishing (7.2) is consistent with them. The exterior response cannot be
reinterpreted as zero for each positive summand separately. This is the
computed cancellation, not the phrase “need source exclusion.”

If one instead multiplies this test by the original p, it remains compact and
clamped but has the full source

\[
 L(p\widetilde h_\eta)
   =p\,[1_Cf_\eta+2ikd\cdot\nabla\widetilde h_\eta
                            -k^2\widetilde h_\eta]. \tag{7.6}
\]

Its full single-layer volume potential is likewise −p hη. This does not license
dropping either volume correction. Compact support and the zero Cauchy trace
explain the cancellation without any resonance-kernel deletion.

**Outcome of this different source test.** This specific family is already
in the exact null-response class formed by applying L to compactly supported
fields with zero complete wall Cauchy traces, with its actual nonzero forcing
calculated. It cannot yield a new
constraint by adding more complete outgoing pairings of the same family.
This is not a claim that all uses of the full outgoing Cauchy graph are
automatic, or that no other research input can exist.

## 8. Cross-challenge findings and limits of reconstruction

The separate CROSS_CHALLENGE_002 records exact source line ranges. In brief:

- B's real Picone identity, nodal-domain restriction argument, and phase-average
  coefficient were checked as targeted author-to-author connections. No sign
  error was found in the formulas used here. Its scalar nonextension example
  cannot be promoted to actual two-phase nonextension.
- Main's positive cut action has the stated boundary orientation. Its Hopf
  differential obeys Q_barz=−(k²/4)∂z|V|². The normal-zero indent and cell
  corner signs in the displayed degree budgets agree with the leading
  homogeneous jets. Negative indices remain permissible. No positivity theorem
  for that nonholomorphic map is supplied by (5.4).
- The dangerous new connections are the replacement of constant phase by the
  spatial incident gauge, the global scattered-stream identification, deletion
  of cut banks, and deletion of the pole weight or joint curvature. Each was
  tested above; none is a permissible shortcut.

This is a participating author's scoped challenge, not a new independent
acceptance of either full manuscript or of C001/C002.

## 9. First unpaid arrow, next decision, and status

The single first unpaid arrow for this attempted interface is:

> From the original complete outgoing two-wall Cauchy graph, derive a relation
> incompatible with the actual non-gradient pairing
> \(\mathcal P_C=\int_C j_V\cdot(j_V/|V|)>0\) on at least one complete X0
> cell. The tested gradient/capacity pairings vanish by (4.1)–(4.4); replacing
> them by total phase introduces exactly (4.6)'s cut action and (5.3)'s pole;
> the specific full-source tests (7.1)–(7.6) have zero exterior response with
> these terms retained.

**One next decision:** hand this computed cancellation and the three rejected
connections to the ongoing author confluence; retire repetition of this
complementary-current plus clamped-test family as an exclusion mechanism.
Reopen it only for a concrete actual-data estimate on its retained curvature,
drift, or non-gradient cut pairing, not for another copy of the identity.
This is a route decision, not termination of R011 or of the original problem.

| Target | Status after C002 |
|---|---|
| X0 | UNPROVED; no complete candidate |
| General X2 | UNPROVED; hidden-wall term in (7.3) retained |
| Strict N2 | UNPROVED; full relative phase, curl and radiation remain in (4.5) |
| M | UNPROVED; not altered or replaced |
| Original CB2D | UNPROVED; no whole-original blueprint |

New T=0, S=0, I=0. D consists of the explicitly executed substitutions,
pole coefficient, joint curvature, and full-source null-response calculation.
File additions, familiar Green identities, and ordinary standard corollaries
are not counted as new source estimates. No fresh complete branch exists;
the requirement for two new nonauthor full-chain reconstructions is untriggered
and remains unchanged.

## 10. Reproduction and evidence boundary

Reproduce in order: expand both currents; check the two distributional sources
in (3.3); keep the inner-annulus normal sign in (4.5); integrate the total-phase
test only on its cut domain; verify the two scalar kernels in (5.3); differentiate
the joint connection; differentiate hη twice for (7.1); check its zero value
and gradient on every actual boundary; and apply the full fundamental solution
to L hη before taking any far field. All displayed mathematics is analytic;
no numerical certificate or model consensus is an input.

READ_LEDGER_002 distinguishes complete reading from full-manifest byte checks
and prior own-context reuse. Ordinary files are the only persistence claimed.
No independent review, formal proof, native-memory success, Git publication,
service receipt, Goal change, or round termination is inferred from them.
