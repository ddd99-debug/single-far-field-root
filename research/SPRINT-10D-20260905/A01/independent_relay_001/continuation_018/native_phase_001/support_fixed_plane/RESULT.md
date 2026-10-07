# Fixed-plane and complete source-sheet compatibility audit

Terminal verdict: `CHECKPOINT`.

RH_MODE=RETHLAS_ONLY. Required model gpt-6-astra/ultra; effective backend identity UNVERIFIED. This is bounded author-side support, not independent final verification. No verifier was called. The original alternatives remain unresolved.

## Task, exposure, and hypotheses

The input is `data/c018_original/C018_NATIVE_LEAD_001.md`. Its fixed real k>0 and fixed unit direction d are retained, as is the incident coefficient one. Each D_j is a bounded open subset of R^3 with C-infinity boundary and connected exterior G_j=R^3\closure(D_j). Neither obstacle nor boundary is assumed connected. This note places no further geometric or spectral restriction on them.

The support agent read the exact input, local AGENTS.md, explicit bounded support packet, and three local skills, then saved its own INITIAL_JUDGMENT.md. It never read staged_comparison/B or root reference notes. A later root message disclosed the lead's developing two-sphere continuation argument; no claim below depends on that argument. The support's work is limited to the plane/source-sheet system and its hostile tests.

Coordinates x=(x',z) are an orthonormal coordinate notation. They do not change the prescribed physical k,d. Choose h strictly above both obstacle closures. Write p(x)=exp(ik x·d), and Phi_k(x)=exp(ik|x|)/(4 pi |x|), so (Delta+k^2)Phi_k=-delta_0. Normals nu_j point out of D_j and into G_j.

## 1. Complete source sheets without interior resonance ambiguity

### Statement

Let U_j=p+u_j^s be the physical solution and q_j=partial_{nu_j}U_j on the entire Gamma_j=boundary(D_j), with the derivative taken from the exterior. Define

S_j q(x)= integral_{Gamma_j} Phi_k(x-y) q(y) dS_y.

The zero extension of the total field satisfies

\[
\widetilde U_j(x)=
\begin{cases}U_j(x),&x\in G_j,\\0,&x\in\overline D_j,
\end{cases}
\qquad
(\Delta+k^2)\widetilde U_j=q_j\delta_{\Gamma_j},
\tag{1}
\]

and globally

\[
\boxed{\widetilde U_j=p-S_jq_j.}\tag{2}
\]

In particular,

\[
\boxed{S_jq_j=p\quad\hbox{throughout }D_j.}\tag{3}
\]

Conversely, a smooth density q_j on the whole Gamma_j satisfying (3) produces the physical exterior solution p-S_jq_j, and q_j is its actual exterior normal derivative. This is valid also when k^2 is an interior Dirichlet eigenvalue.

### Proof and dependencies

Smooth-boundary regularity for the physical Dirichlet problem gives the smooth exterior normal trace q_j. For a compactly supported test function phi, Green's identity in G_j gives

\[
\langle(\Delta+k^2)\widetilde U_j,\phi\rangle
=\int_{G_j}U_j(\Delta+k^2)\phi
=\int_{\Gamma_j}q_j\phi.
\]

Here the exterior domain's inner boundary normal is -nu_j and U_j=0, which fixes the sign. Since (Delta+k^2)S_jq_j=-q_j delta_{Gamma_j}, the distribution H=U_tilde_j-p+S_jq_j solves the homogeneous Helmholtz equation on all of R^3 and is outgoing outside a ball. It is zero: by elliptic regularity it is an entire smooth solution; the imaginary part of Green's identity on each centered ball gives zero outward flux; the outgoing spherical expansion makes the limiting flux k times the squared far-field norm; hence every outgoing spherical coefficient vanishes. Continuation then gives H=0. This proves (2), and (3) follows inside the obstacle.

Conversely, (3) and continuity of a smooth single-layer potential give zero total trace on Gamma_j. The field p-S_jq_j solves Helmholtz in G_j and its scattered part is outgoing. Uniqueness of the exterior sound-soft problem identifies it with U_j. One can establish this uniqueness by the same imaginary-flux and spherical-expansion argument for the difference of two solutions, followed by continuation in the connected exterior. Its global zero extension is p-S_jq_j by (3). Comparing its distributional source in (1) gives the physical normal derivative q_j, without assuming invertibility of an interior boundary integral operator.

The continuation invoked here is the usual local uniqueness for solutions of the constant-coefficient Helmholtz equation on a connected open set: such solutions are real analytic, so vanishing on an open subset propagates through the connected set. No special smoothness, connectedness, or regularity of the boundary of D_1 union D_2 is used.

### Exact hostile test: boundary-only density uniqueness is false

At the fixed k, take the admissible analytic ball B_a with a=pi/k. The regular radial function phi(x)=j_0(k|x|)=sin(k|x|)/(k|x|) has zero boundary trace and normal derivative

q_e=partial_r phi(a)=-1/a.

Direct spherical integration gives

\[
S_{\partial B_a}1(x)=
\begin{cases}
a e^{ika}j_0(k|x|),&|x|<a,\\
a^2j_0(ka)e^{ik|x|}/|x|,&|x|>a.
\end{cases}
\]

Thus S q_e=phi inside B_a and S q_e=0 outside, including every plane above it. Adding c q_e to the genuine physical density preserves the boundary trace equation S q=p on the sphere and preserves the entire physical exterior field. It does not preserve (3) unless c=0. Consequently, identifying an arbitrary boundary-integral density with the physical derivative from a trace equation alone is false at allowed eigenfrequencies. The repair is exactly (3), not an excluded-eigenvalue hypothesis.

This uses an actual whole smooth sphere and an exact nonradiating sheet, but it does not give two distinct obstacles. The added densities are not the physical normal derivative for the unchanged obstacle.

## 2. The exact two-obstacle compatibility system

### Statement

For the two admissible obstacles the following are equivalent:

1. Their prescribed coefficient-one plane-wave physical scattered fields have identical full complex far fields.
2. There are smooth full-boundary densities q_1,q_2 such that

\[
\boxed{
\begin{aligned}
S_1q_1&=p&&\text{throughout }D_1,\\
S_2q_2&=p&&\text{throughout }D_2,\\
S_1q_1(x',h)&=S_2q_2(x',h)&&\text{for every }x'\in\mathbb R^2.
\end{aligned}}\tag{4}
\]

The densities in (4) are necessarily the physical normal derivatives. Thus (4) is an exact geometric/PDE realization system, not a surrogate incidence problem. It can be used either to prove impossibility for D_1!=D_2 or to construct a counterpair. Merely restating it does neither.

### Proof

Far-field equality makes the difference of the outgoing scattered fields zero outside a ball by its spherical expansion, and then on the unbounded component G_infty of R^3\(closure(D_1) union closure(D_2)) by continuation. The upper plane is contained in G_infty. Section 1 gives (4).

Conversely, the first two equations give the correct physical fields. The last equation makes the outgoing difference zero in the upper half-space by the exact compact-source Fourier representation in Section 3. Its far-field difference vanishes on the open upper hemisphere. The far field of a compact smooth sheet is the restriction of its entire Fourier transform to the real sphere, so it is real analytic there. It consequently vanishes on the entire connected sphere. Equivalently, continuation from the upper half-space to the exterior of a ball yields the same conclusion.

### Hidden and disconnected common-exterior regions

Let K=R^3\G_infty, the filled union that includes every bounded component of the common exterior. The difference

\[
w=\widetilde U_1-\widetilde U_2=-S_1q_1+S_2q_2
\]

has compact support contained in K when (4) holds, and

\[
(\Delta+k^2)w=q_1\delta_{\Gamma_1}-q_2\delta_{\Gamma_2}.\tag{5}
\]

Away from the boundaries it has the exact piecewise values

\[
w=
\begin{cases}
0,&D_1\cap D_2,\\
U_1,&D_2\cap G_1,\\
-U_2,&D_1\cap G_2,\\
U_1-U_2,&G_1\cap G_2.
\end{cases}
\]

The last expression is known to vanish on G_infty. Equality there does not by itself continue to a bounded component of G_1 cap G_2, because that component is disconnected from G_infty in the common domain of definition. Therefore it is unjustified to replace K by closure(D_1 triangle D_2), or to postulate a single already-agreed field throughout the exterior of the intersection. Formula (4) avoids this topological error entirely.

## 3. What a fixed plane actually says

Use the nonunitary Fourier convention

\[
\widehat f(\xi)=\int_{\mathbb R^2}e^{-i\xi\cdot x'}f(x')\,dx',
\qquad
f=(2\pi)^{-2}\int e^{i\xi\cdot x'}\widehat f(\xi)\,d\xi.
\]

Define beta(xi)=sqrt(k^2-|xi|^2) for |xi|<k and beta=i sqrt(|xi|^2-k^2) for |xi|>k. The branch has nonnegative real and imaginary parts. The grazing circle is understood by the limiting-absorption/distributional boundary value.

Taking the tangential Fourier transform of (Delta+k^2)Phi_k=-delta_0 gives

(partial_z^2+beta^2) Phi_hat=-delta_0(z).

The outgoing/decaying solution has the form A exp(i beta |z|). Its derivative jump is 2i beta A=-1, so A=i/(2 beta). Therefore, for a smooth sheet wholly below h,

\[
\widehat{S_jq_j}(\xi,h)
=\frac{i e^{i\beta h}}{2\beta}\,A_j(\xi,\beta),
\quad
A_j(\xi,\beta)=\int_{\Gamma_j}q_j(y)e^{-i\xi\cdot y'-i\beta y_3}\,dS_y.
\tag{6}
\]

The factor is nonzero off the grazing circle. The last equation of (4) is exactly

\[
A_1(\xi,\beta(\xi))=A_2(\xi,\beta(\xi)),\qquad |\xi|\ne k.\tag{7}
\]

For |xi|<k these are upper-hemisphere radiating Fourier moments. For |xi|>k they are exponentially weighted moments of the same complete sheets. Because the sheets are compact and radiating, equality of the propagating part already implies full far-field equality by real analyticity, hence also the evanescent equality. Evanescent equality is indispensable for reproducing the full near-plane trace, but it is not independent data beyond exact far-field equality in this compact-source class.

For the scattered trace f=u^s|_{z=h},

\[
\widehat{u^s}(\xi,z)=e^{i\beta(z-h)}\widehat f(\xi),
\qquad
\partial_z u^s|_{z=h}=\Lambda_h f,
\qquad
\widehat{\Lambda_h f}=i\beta\widehat f.\tag{8}
\]

This formula fixes every normal derivative in the upper source-free half-space. Downward continuation multiplies an evanescent frequency by exp(alpha times downward distance). It is valid only while the represented continuation remains a Helmholtz solution; it cannot silently pass through either source sheet and retain the same homogeneous equation.

### Coefficient-one incidence and the affine total-field condition

Write d=(d',d_3). Since beta(k d')=k|d_3|,

\[
\partial_z U-\Lambda_h(U|_{z=h})
=ik(d_3-|d_3|)p|_{z=h}.\tag{9}
\]

This is interpreted distributionally for the plane wave. For a plane oriented with upward normal d, d_3=1 and the right side is zero: the prescribed incident wave itself is upward-propagating in that half-space. For an upstream orientation d_3=-1, the right side is -2ikp. Thus a homogeneous upper-half-space DtN condition alone does not encode the coefficient-one plane-wave-plus-Sommerfeld class. The prescribed incident field and global scattered-field radiation must remain explicit.

### Functional-space caveat

A generic compact 3D radiating field has size O(1/|x'|) on an infinite 2D plane, with a nonzero leading coefficient at grazing directions. Its trace therefore need not belong to L2(R^2), let alone H^(1/2)(R^2). This also appears in (6): 1/beta has a square-root singularity at |xi|=k, whose square has a logarithmic divergence when A_j is nonzero there.

For instance, a point source at the origin has |Phi_k(x',h)|^2=1/[16 pi^2(|x'|^2+h^2)], whose integral over the plane diverges. Physical obstacle traces need separate justification before they are inserted into an unweighted H^(1/2) half-space variational theorem. Equations (6)-(8) are instead derived directly for compact sheets as distributions; their beta-weighted quadratic flux integrals are integrable at grazing. Equivalently one can use spectral cutoffs away from grazing and pass to the weighted limit. An unweighted norm must not be introduced in that limiting step.

## 4. Signs, exact null tests, and loss of coercivity

For traces in H^(1/2), Plancherel gives

\[
Q(f):=\int_{\mathbb R^2}\overline f\Lambda_h f
=-\frac1{(2\pi)^2}\int_{|\xi|>k}\alpha|\widehat f|^2
+\frac{i}{(2\pi)^2}\int_{|\xi|<k}\beta|\widehat f|^2,
\quad \alpha=\sqrt{|\xi|^2-k^2}.\tag{10}
\]

The same displayed spectral expression is meaningful as a weighted form for the compact-sheet traces of Section 3. It should not be confused with a justified ordinary L2 inner product when the trace is not in L2.

Thus Re Q<=0 and Im Q>=0. Propagating frequencies give the imaginary flux; evanescent frequencies give the negative real term and no imaginary flux.

### Purely evanescent half-space test, with its exact scope

Take a nonzero smooth Fourier amplitude A supported in 2k<|xi|<3k and let

v(x',z)=(2pi)^(-2) integral exp(i xi·x'-alpha(z-h)) A(xi) dxi.

This is an exact smooth upward-decaying Helmholtz field with nonzero trace and Im Q=0. It refutes strict positivity on all outgoing half-space traces. It is not an exterior field of a compact source below the plane: otherwise its zero upper-hemisphere far field, followed by analyticity and exterior uniqueness, would make it zero. The compact-source restriction therefore repairs that qualitative test, but not a uniform coercive estimate.

### Exact compact-source test: the factorial flux ratio

For every integer m>=1 consider the genuine radiating field

\[
v_m(x)=\partial_z^m\Phi_k(x),\qquad x\ne0.
\]

Its distributional source is supported at the single point 0. Each v_m is smooth on and above the fixed plane h>0 and satisfies the full 3D Sommerfeld condition away from that compact source. Its Fourier trace is

\[
\widehat f_m(\xi)=\frac{i^{m+1}}2\beta^{m-1}e^{i\beta h}.
\]

Here m>=1 removes the problematic grazing singularity, and f_m belongs to every finite-order Sobolev space. In polar coordinates rho=|xi|, the substitutions rho d rho=-beta d beta for rho<k and rho d rho=alpha d alpha for rho>k give

\[
P_m:=\operatorname{Im}Q(f_m)
=\frac1{8\pi}\int_0^k\beta^{2m}\,d\beta
=\frac{k^{2m+1}}{8\pi(2m+1)},
\]

\[
E_m:=-\operatorname{Re}Q(f_m)
=\frac1{8\pi}\int_0^\infty\alpha^{2m}e^{-2h\alpha}\,d\alpha
=\frac{(2m)!}{8\pi(2h)^{2m+1}}.
\]

The last integral follows by 2m integrations by parts. Consequently

\[
\boxed{\frac{P_m}{E_m}=\frac{(2kh)^{2m+1}}{(2m+1)!}\longrightarrow0.}\tag{11}
\]

The ratio of successive terms is (2kh)^2/[(2m+2)(2m+3)], proving the limit for every fixed k,h. Hence there is no positive constant c(k,h) such that P(f)>=c(k,h) E(f) for all such compact-source radiating traces. Normalizing E_m to one gives an explicit unit-evanescent-energy sequence with propagating flux tending to zero.

These are exact whole fields, not truncated Fourier equations or numerical residuals. They are nevertheless auxiliary compact-source fields, not the physical scattered solutions of two sound-soft obstacles under p. The test prevents importing a class-wide compact-source coercivity claim; it does not refute a future inequality proved using the specific coupled interior constraints (3).

### What the signs do and do not add to (4)

For the difference of the two physical fields satisfying (4), f=0, so both sides of (10) are already zero. The plane identity gives no additional contradiction. For a nonzero compact-source exterior trace, zero propagating flux does force zero exterior field via analyticity, but this is another form of exterior uniqueness. It does not force its source sheet to vanish: the exact eigenmode sheet in Section 1 already has zero exterior field and a nonzero sheet.

Thus the concrete invalid steps are: treating a generic physical plane trace as unweighted H^(1/2); treating Im Q as a coercive norm on compact-source near fields; identifying boundary-equation densities with actual physical derivatives at resonances; or continuing equality through a bounded hidden common-exterior component without a common path. Repairs of all four leave system (4), not obstacle equality.

## 5. Primary-source grounding and applicability

Actual native search_arxiv_theorems calls were made for the plane DtN claim, the physical source-sheet claim, and the factorial flux test. Their raw responses are preserved in native events/proof_steps and copied to search_logs.json. No returned theorem directly established the desired claims; elastic, medium, shape-derivative, and layered-media results were not imported.

The useful public primary paper was downloaded into this owned workspace and text-extracted with the installed pdftotext executable:

- paper_id: Chandler-Wilde-Monk-2005-SIMA37.
- Authors: S. N. Chandler-Wilde and P. Monk.
- Title: Existence, Uniqueness, and Variational Methods for Scattering by Unbounded Rough Surfaces.
- Journal: SIAM Journal on Mathematical Analysis 37(2), 598-618 (2005).
- DOI: 10.1137/040615523. arXiv id: none identified.
- Primary PDF: https://www.personal.rdg.ac.uk/~sms03snc/Monk1_as_published_11-61552.pdf.
- Local PDF/text: downloads/CW_Monk_2005.pdf and downloads/CW_Monk_2005.txt.

Relevant complete cited operator statement: for a horizontal plane Gamma_H in dimension n=2 or 3 and phi in H^(1/2)(Gamma_H), their T=F^(-1) M_z F uses z(xi)=-i sqrt(k^2-|xi|^2) for |xi|<=k and z(xi)=sqrt(|xi|^2-k^2) for |xi|>k. It maps H^(1/2) boundedly to H^(-1/2); on the upward angular-spectrum solution it equals minus partial_{x_n}. Their Lemma 3.2 states that integral phi T psi = integral psi T phi for all phi,psi in H^(1/2), and Re integral conjugate(phi) T phi >=0. Their proof evaluates the multiplier pairing as the positive evanescent integral minus i times the positive propagating integral. Equations (2.7), (2.9), (2.12), (2.15), (2.16), (2.20), the full Lemma 2.2 proof, and Lemma 3.2 proof were read in the extracted text. Here Lambda=-T and the Fourier normalization has been adjusted explicitly.

Their D denotes the acoustic domain above an unbounded rough surface, rather than our bounded obstacle. Their principal variational theory assumes finite strip Sobolev energy and is not an inverse uniqueness theorem. Its whole-domain geometry and H^(1/2) trace hypotheses cannot be transferred to arbitrary compact-obstacle total fields. The multiplier proof, reproduced above, is the relevant portable part; direct compact-source Fourier derivation handles our wider trace class. Their global rough-surface existence or coercivity conclusions are not used.

## 6. Reproducibility, scope, and the one first open arrow

Run the installed interpreter, without installing anything:

`C:/Users/dell/src/Rethlas/agents/generation/.venv-win/Scripts/python.exe results/c018_original/C018_NATIVE_LEAD_001/support_fixed_plane/exact_checks.py`

The script uses exact rational arithmetic for the factorial ratios, verifies the recurrence for 87 fixed rational-kh/m cases, and writes exact_checks_output.json. It is a reproducibility check of the explicit formulas, not the proof of their applicability and not a numerical certificate for obstacles. The derivations above supply that applicability within the stated auxiliary classes. Every source and task-controlled output is inside this workspace. No packages, branches, settings, services, Device B resources, goals, or verifier state were modified.

**First open arrow:** for two admissible smooth obstacles and their actual densities satisfying the two full interior plane-wave cancellation equations in (4), prove that a nonradiating sheet difference forces D_1=D_2, or construct a distinct pair satisfying those same equations exactly.

The fixed-plane reformulation and hostile tests do not resolve this physical implication. A concrete next test is to impose the full interior cancellation on any proposed nonradiating-sheet perturbation and check it pointwise on both complete obstacle interiors; the spherical eigenmode gauge fails that test by the explicit residual c j_0(kr). Any quantitative plane estimate must be re-derived with these physical constraints and cannot be inferred from outgoing compact-source coercivity.
