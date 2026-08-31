本接管包以实际可用的 `PROJECT\_CHARTER\_single\_far\_field\_R000.md` 为终端契约，以 `ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md` 与 `ROUND027\_STATE.json` 为最新数学状态，并保持 `ROUND013` 的 `(18.2-UNDECIDED)` 为唯一项目级首个开放箭头。   



外球路线的 ROUND018 紧域定理和 ROUND019 边界条带定理已有实际主文件；但 `PAIR019\_FINAL\_MASTER.md` 及其 46 项 replay manifest 中的 41 项 payload 仍不可用，故相关缺口被显式保留。  



\## PROJECT\_CHARTER.md



```markdown

\# Project Charter



\## 1. Project



`3D Smooth Sound-Soft Obstacle Single-Far-Field Uniqueness`



This charter freezes the terminal mathematical problem. It does not promote

any theorem and does not incorporate chat summaries as proof evidence.



\---



\## 2. Ambient dimension and admissible obstacles



The ambient space is



\\\[

\\mathbb R^3.

\\]



Let \\(\\mathfrak A\\) denote the class of all bounded open sound-soft obstacles



\\\[

D\\subset\\mathbb R^3

\\]



such that



\\\[

\\partial D\\in C^\\infty

\\]



and



\\\[

X\_D:=\\mathbb R^3\\setminus\\overline D

\\]



is connected.



No connected-boundary, convexity, star-shapedness, analyticity, symmetry,

nesting, smallness, or finite-parameter assumption is part of the terminal

class.



A real-analytic obstacle is admissible only because it is a subclass of the

frozen \\(C^\\infty\\) class.



\---



\## 3. Direct scattering problem



Fix



\\\[

k\\in(0,\\infty),

\\qquad

d\\in\\mathbb S^2.

\\]



The incident field is the exact coefficient-one plane wave



\\\[

u^i(x)=e^{ikd\\cdot x}.

\\]



For \\(D\\in\\mathfrak A\\), let



\\\[

u\_D=u^i+u\_D^s

\\]



be the unique radiating total field satisfying



\\\[

(\\Delta+k^2)u\_D=0

\\qquad\\text{in }X\_D,

\\]



\\\[

u\_D=0

\\qquad\\text{on }\\partial D,

\\]



and the Sommerfeld radiation condition



\\\[

\\lim\_{r\\to\\infty}

r\\bigl(\\partial\_r u\_D^s-iku\_D^s\\bigr)=0

\\]



uniformly in \\(\\widehat x=x/|x|\\).



The complete complex far-field pattern is defined by



\\\[

u\_D^s(x)

=

\\frac{e^{ik|x|}}{|x|}

\\left(

u\_D^\\infty(\\widehat x;d,k)+O(|x|^{-1})

\\right),

\\qquad |x|\\to\\infty,

\\]



for every observation direction



\\\[

\\widehat x\\in\\mathbb S^2.

\\]



Only exact equality of these complex-valued functions is relevant.



\---



\## 4. Terminal conjecture



\### 4.1 Universal uniqueness statement



The terminal uniqueness conjecture is



\\\[

\\boxed{

\\begin{aligned}

\&\\forall k>0\\ \\forall d\\in\\mathbb S^2\\

\\forall D\_1,D\_2\\in\\mathfrak A,\\\\

\&\\left\[

u\_{D\_1}^\\infty(\\widehat x;d,k)

=

u\_{D\_2}^\\infty(\\widehat x;d,k)

\\quad

\\forall\\widehat x\\in\\mathbb S^2

\\right]

\\Longrightarrow

D\_1=D\_2.

\\end{aligned}}

\\tag{T-U}

\\]



The words “fix \\(k,d\\)” mean that the same \\(k\\) and the same \\(d\\) are used

for both obstacles. The theorem sought is universal in those fixed

parameters.



\### 4.2 Exact refutation statement



A terminal refutation consists of proving



\\\[

\\boxed{

\\begin{aligned}

\\exists\\,k>0,\\ \\exists\\,d\\in\\mathbb S^2,\\ 

\\exists\\,D\_1,D\_2\\in\\mathfrak A:\\quad

\&D\_1\\ne D\_2,\\\\

u\_{D\_1}^\\infty(\\widehat x;d,k)

=

u\_{D\_2}^\\infty(\\widehat x;d,k)

\\quad

\&\\forall\\widehat x\\in\\mathbb S^2.

\\end{aligned}}

\\tag{T-C}

\\]



The two obstacles must use the same exact coefficient-one incident field.

A single valid instance refutes the universal conjecture.



\---



\## 5. Allowed outcomes



Exactly the following outcome classes are recognized.



\### `TERMINAL\_UNIQUENESS`



A complete proof of `(T-U)` under exactly the frozen hypotheses.



\### `TERMINAL\_COUNTEREXAMPLE`



A complete construction satisfying `(T-C)`, including all PDE, radiation,

regularity, connected-exterior, geometry, and exact far-field requirements.



\### `THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE`



A scoped theorem, reduction, obstruction, local classification, validated

computation, or exact route failure. Such a result may enter the claim ledger

but does not resolve the terminal problem.



A statement is not terminal merely because it is difficult, new, audited, or

computer-assisted.



\---



\## 6. Frozen notation



\### 6.1 General geometry



\\\[

X\_D=\\mathbb R^3\\setminus\\overline D.

\\]



For two obstacles,



\\\[

G\_\\infty

=

\\operatorname{unb.comp}

\\bigl(X\_{D\_1}\\cap X\_{D\_2}\\bigr)

\\]



denotes the common unbounded exterior component.



\### 6.2 Strictly nested geometry



When a route assumes



\\\[

D\_-\\Subset D\_+,

\\]



write



\\\[

\\Gamma\_\\pm=\\partial D\_\\pm,

\\qquad

\\Omega=D\_+\\setminus\\overline{D\_-}.

\\]



The obstacle normals \\(\\nu\_\\pm\\) point from \\(D\_\\pm\\) into their physical

exteriors. The shell outward normal equals



\\\[

\-\\nu\_-\\quad\\text{on }\\Gamma\_-,

\\qquad

+\\nu\_+\\quad\\text{on }\\Gamma\_+.

\\]



The shell eigenspace is



\\\[

E\_k(\\Omega)

=

\\left\\{

\\phi\\in H\_0^1(\\Omega):

(-\\Delta-k^2)\\phi=0

\\text{ in }\\mathcal D'(\\Omega)

\\right\\}.

\\]



\### 6.3 Boundary integral notation



The outgoing fundamental solution is



\\\[

\\Phi\_k^+(x,y)=\\frac{e^{ik|x-y|}}{4\\pi|x-y|}.

\\]



For \\(\\beta\\in\\{-,+\\}\\),



\\\[

S\_\\beta\\rho(x)

=

\\int\_{\\Gamma\_\\beta}

\\Phi\_k^+(x,y)\\rho(y)\\,dS\_y.

\\]



For \\(\\alpha,\\beta\\in\\{-,+\\}\\),



\\\[

V\_{\\alpha\\beta}

=

\\gamma\_{\\Gamma\_\\alpha}S\_\\beta.

\\]



The cross-wall exterior Poisson operator is



\\\[

P\_{+-}:

H^{1/2}(\\Gamma\_-)\\longrightarrow C^\\infty(\\Gamma\_+).

\\]



The shell Schur operator is



\\\[

\\mathcal S\_\\Omega

=

V\_{++}-P\_{+-}V\_{-+}.

\\]



The outer physical coefficient-one Neumann trace is



\\\[

q\_{+,d}

=

\\partial\_{\\nu\_+}u\_{D\_+}(\\cdot,d;k)

\\big|\_{\\Gamma\_+}.

\\]



\### 6.4 PRE-N2 and collision-N2



`PRE-N2` means only



\\\[

D\_-\\Subset D\_+,

\\qquad

\\dim\_{\\mathbb C}E\_k(\\Omega)=2.

\\]



It does not assume equal far fields or a common physical total field.



`collision-N2` additionally assumes an exact coefficient-one collision.

Only then may one use



\\\[

E\_k(\\Omega)

=

\\operatorname{span}\_{\\mathbb C}\\{U,\\overline U\\}.

\\]



The coefficient-one atomic distance is



\\\[

\\delta\_{\\rm CO1}

=

\\operatorname{dist}\_{L^2(\\Gamma\_+)}

\\bigl(q\_{+,d},T\_+E\_k(\\Omega)\\bigr),

\\]



where



\\\[

T\_+\\phi=\\partial\_{\\nu\_+}\\phi|\_{\\Gamma\_+}.

\\]



\### 6.5 Far-field feature notation



For a fixed collision far-field column \\(A\\), define



\\\[

(Cf)(\\theta)=\\overline{f(-\\theta)}.

\\]



The feature defect is



\\\[

\\Delta\_A

=

\\|A\\|\_{L^2(\\mathbb S^2)}^4

\-

|\\langle A,CA\\rangle|^2.

\\]



These objects classify a collision only after the coefficient-one membership

gate has been passed.



\### 6.6 Width



For a bounded set \\(K\\),



\\\[

W\_d(K)

=

\\sup\_{x\\in K}d\\cdot x-\\inf\_{x\\in K}d\\cdot x.

\\]



\---



\## 7. Forbidden substitutions and scope changes



The following do not resolve the terminal problem unless a complete theorem

returns them to `(T-U)` or `(T-C)`.



1\. Replacing \\(e^{ikd\\cdot x}\\) by a Herglotz wave, standing wave, point

&#x20;  source, CGO field, finite plane-wave sum, or generalized distributional

&#x20;  incidence.



2\. Replacing the coefficient-one incidence by an arbitrary scalar or phase

&#x20;  without proving an exact invariance of the original comparison.



3\. Using more than one incident direction, more than one wavenumber,

&#x20;  near-field data, Cauchy data, active boundary data, or the full scattering

&#x20;  operator.



4\. Replacing complete complex data by phaseless, partial-aperture, averaged,

&#x20;  noisy, approximate, asymptotic, or finite-sample data.



5\. Presenting uniqueness for analytic, convex, star-shaped, polyhedral,

&#x20;  small, nested, symmetric, generic, or finite-dimensional obstacles as the

&#x20;  full \\(C^\\infty\\) theorem.



6\. Presenting a counterexample with a nonsmooth boundary, disconnected

&#x20;  exterior, source term, penetrable medium, impedance condition, or

&#x20;  sound-hard condition as a terminal counterexample.



7\. Treating a floating residual, finite grid, finite truncation, unvalidated

&#x20;  continuation, or candidate root as exact existence or nonexistence.



8\. Treating two axis points, a finite jet, a local cap, a meridian arc, a

&#x20;  local nodal germ, or an approximate closed surface as a valid obstacle.



9\. Evaluating an exterior CFIE layer potential on the interior side and

&#x20;  identifying it with the punctured-domain outgoing analytic continuation

&#x20;  without a separate proof.



10\. Treating a real or generalized non-scattering auxiliary field as the

&#x20;   physical coefficient-one total field.



11\. Using full collision-N2 assumptions to define a supposedly noncircular

&#x20;   collision detector.



12\. Applying the rank-one/rank-two feature fork before coefficient-one

&#x20;   membership has been established.



13\. Replacing a physical Neumann trace by an arbitrary member of a

&#x20;   single-layer-density coset.



14\. Enlarging or suppressing the hypotheses of a cited theorem, including

&#x20;   regularity, connectedness, spectral multiplicity, or parameter ranges.



15\. Renaming an equivalent restatement of the terminal problem as a new

&#x20;   proved reduction.



\---



\## 8. Evidence and promotion policy



Chat history, model memory, model confidence, agreement among agents, and

prose summaries are not proof evidence.



A claim may be marked `PROVED` only when an actually available artifact

contains:



\- the exact statement and hypotheses;

\- a complete derivation or a valid certificate;

\- all required sign, type, convergence, tail, and topology arguments;

\- a recorded audit appropriate to the claim.



A missing proof, source file, raw output, certificate, or audit must be

recorded as `MISSING`.



For validated numerics, promotion requires:



\- source code;

\- environment;

\- raw output;

\- reproducible command;

\- directed or interval enclosure;

\- complete infinite-tail control;

\- zero-gap coverage on the full claimed domain.



A final theorem or counterexample additionally requires a closed dependency

chain and independent expert review before public presentation as solved.



\---



\## 9. Canonical authority order



1\. `PROJECT\_CHARTER.md`;

2\. `CANONICAL\_STATE.md`;

3\. `CLAIM\_LEDGER.csv`;

4\. `workflow.json`;

5\. actually available round masters and their actual certificates;

6\. chat history only as an index to material requiring verification.



Later prose does not silently override an earlier scoped theorem. Any change

requires an explicit ledger row marked `PROMOTED`, `REFUTED`, `REVOKED`, or

`SUPERSEDED`.

```



\## CANONICAL\_STATE.md



````markdown

\# Canonical State



```text

TAKEOVER\_VERSION = TAKEOVER-001

CANONICAL\_ROUND = ROUND027

TERMINAL\_STATUS = THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE

TERMINAL\_UNIQUENESS = NOT\_PROVED

TERMINAL\_COUNTEREXAMPLE = NOT\_CONSTRUCTED

PAIR\_REQUIRED = false

FIRST\_OPEN\_ARROW\_ID = OPEN-18.2

````



This file records the strongest currently legal scoped results supported by

actually available files. It does not infer missing evidence from chat

memory.



\---



\## 1. Exactly one first open arrow



\### `OPEN-18.2`



Decide whether there exist



$$

D\_-\\Subset D\_+,

\\qquad

\\Gamma\_\\pm=\\partial D\_\\pm,

\\qquad

\\Omega=D\_+\\setminus\\overline{D\_-},

$$



and a field



$$

U=e^{ikd\\cdot x}+w^s

$$



such that



$$

k>0,

\\qquad

d\\in\\mathbb S^2,

$$



$$

D\_\\pm\\subset\\mathbb R^3

\\text{ are bounded }C^\\infty

\\text{ obstacles with connected exteriors},

$$



$$

(\\Delta+k^2)U=0

\\qquad

\\text{in }

\\mathbb R^3\\setminus\\overline{D\_-},

$$



$$

w^s

\\text{ is a classical Sommerfeld-outgoing field},

$$



$$

U|\_{\\Gamma\_-}=U|\_{\\Gamma\_+}=0,

$$



$$

\\dim\_{\\mathbb C}E\_k(\\Omega)=2,

$$



and the doublet is symmetry-neutral in the frozen ROUND013 sense.



Equivalently, for a fixed symmetry-neutral PRE-N2 pair, decide whether



$$

q\_{+,d}\\in T\_+E\_k(\\Omega)

$$



can occur.



This is one arrow in two equivalent representations. It is not a claim that

excluding \\(m=2\\) alone proves the full terminal uniqueness theorem.



\---



\## 2. Strongest legal general-geometry results



\### 2.1 Common exterior field



If two admissible obstacles have identical complete complex far fields for

the same \\(k,d\\) and coefficient-one plane wave, then their total fields

coincide in the common unbounded exterior component.



\*\*Status:\*\* `PROVED`.



\### 2.2 Discrepancy eigenspace



Every genuine bounded physical discrepancy component supplied by the

available solid-hull construction carries a nonzero element of \\(H\_0^1\\)

solving the Dirichlet eigenvalue equation at \\(k^2\\).



The real and imaginary parts of the physical total field are real-linearly

independent there. Consequently the real and complex Dirichlet multiplicity

is at least two.



\*\*Status:\*\* `PROVED`.



\### 2.3 Global active-product representation



The available solid-hull construction reduces arbitrary equal-far-field

geometry to finitely many active Dirichlet eigendomains and simultaneous

physical conormal matching conditions.



This is a representation theorem. It neither excludes nor realizes the

simultaneous active product.



\*\*Status:\*\* `PROVED\_SCOPED`.



\### 2.4 Visible tangent seam exclusion



Two distinct \\(C^\\infty\\) zero surfaces cannot have a same-tangent contact at

a point visible from the common physical side when a relatively open patch

of the second zero surface accumulates at that point.



Hidden seams, transverse seams, and point-sequence-only contacts are outside

this theorem.



\*\*Status:\*\* `PROVED\_SCOPED`.



\### 2.5 Half-wavelength theorem



The working manuscript proves the implication



$$

kW\_d(D\_1\\cup D\_2)\\le\\pi

\\quad\\Longrightarrow\\quad

D\_1=D\_2

$$



under its declared admissibility hypotheses. The safest directly stated

class in that manuscript is bounded real-analytic obstacles with connected

boundary and connected exterior.



Use for the full terminal \\(C^\\infty\\) class requires a separate exact

regularity-scope audit.



\*\*Status:\*\* `PROVED\_SCOPED\_MANUSCRIPT`.



\---



\## 3. Strongest legal strict-nested and N2 results



Assume



$$

D\_-\\Subset D\_+,

\\qquad

\\Omega=D\_+\\setminus\\overline{D\_-}.

$$



\### 3.1 Fixed-pair spectral restrictions



For a fixed nested pair, the set of incident directions producing a

collision is finite and satisfies the frozen bound



$$

|Z|\\le \\max\\{m-1,0\\},

\\qquad

m=\\dim\_{\\mathbb C}E\_k(\\Omega).

$$



A collision implies



$$

m\\ge2.

$$



If both \\(d\\) and \\(-d\\) are collision directions, then



$$

m\\ge4.

$$



The available volume gate is



$$

|\\Omega|>\\frac{8\\pi^4}{3k^3}

$$



when a collision exists.



\*\*Status:\*\* `PROVED\_SCOPED`.



\### 3.2 Collision-N2 compiler



Under an already established collision and



$$

m=2,

$$



the shell is connected and



$$

E\_{k,\\mathbb R}(\\Omega)

=

\\operatorname{span}\_{\\mathbb R}\\{\\Re U,\\Im U\\},

$$



$$

E\_k(\\Omega)

=

\\operatorname{span}\_{\\mathbb C}\\{U,\\overline U\\}.

$$



The two obstacle-normal trace maps are injective and the fixed-pair bad

direction set is



$$

Z=\\{d\\}.

$$



These conclusions may not be assumed at PRE-N2.



\*\*Status:\*\* `PROVED\_CONDITIONAL`.



\### 3.3 Generalized collision kernel



In collision-N2, the distributional collision kernel is generated by



$$

\\delta\_d

$$



and



$$

\\delta\_{-d}

\-\\frac{ik}{2\\pi}CA.

$$



The smooth tail is mandatory. The second generator is not a pure antipodal

plane wave.



\*\*Status:\*\* `PROVED\_CONDITIONAL`.



\### 3.4 Symmetry-protected doublets



The symmetry-protected N2 constructions explicitly treated in ROUND013

cannot match the coefficient-one plane-wave atom. The surviving candidate

class is symmetry-neutral accidental multiplicity two.



\*\*Status:\*\* `PROVED\_SCOPED`.



\---



\## 4. ROUND025 feature results



For a smooth strict-nested shell eigenfield with obstacle-normal traces

\\(q\_\\pm\\), the boundary Herglotz features satisfy



$$

\\mathcal A\_-q\_-=\\mathcal A\_+q\_+.

$$



The canonical nonlocal \\(j\_0\\) cross Gram equals the squared norm of this

common feature.



The shell DtN pole residue has rank



$$

\\dim E\_k(\\Omega),

$$



while its cross-wall blocks are finite-rank smoothing operators with zero

principal symbol.



The feature kernel is exactly the set of shell eigenfields extending to

Dirichlet eigenfunctions of \\(D\_+\\).



After a coefficient-one collision has been established in N2,



$$

\\operatorname{rank}J\\in\\{1,2\\}.

$$



Moreover,



$$

\\operatorname{rank}J=1

\\iff

CA=e^{i\\beta}A,

$$



and



$$

\\operatorname{rank}J=2

\\iff

\\Delta\_A>0.

$$



Abstract unitarity, reciprocity, and time reversal do not force rank

collapse.



\*\*Status:\*\* `PROVED\_CONDITIONAL`.



\---



\## 5. ROUND026 real-range and radiation results



For a smooth sound-soft obstacle with physical Neumann trace \\(q\\),



$$

\\mathcal A\_\\Gamma q=-4\\pi A,

$$



and the outgoing single-layer potential satisfies



$$

S\_\\Gamma q=p\_d

\\quad\\text{in }D,

\\qquad

S\_\\Gamma q=-u^s

\\quad\\text{in the exterior}.

$$



The fixed-phase relation is equivalent to a real single-layer range

condition:



$$

CA=e^{i\\beta}A

\\iff

e^{i\\beta/2}p\_d|\_\\Gamma

\\in

V\_\\Gamma\\bigl(H^{-1/2}(\\Gamma;\\mathbb R)\\bigr).

$$



On real densities,



$$

\\Re V\_\\Gamma

$$



is real symmetric elliptic Fredholm of order \\(-1\\), while



$$

\\Im V\_\\Gamma

$$



is smoothing and positive semidefinite. The real range is closed and has the

frozen Fredholm compatibility description.



For



$$

q=q\_R+iq\_I,

\\qquad

a\_0=\\|A\\|\_2^2,

\\qquad

c\_0=\\langle A,CA\\rangle,

$$



the radiation Gramian is



$$

\\mathcal R\_\\Gamma(q)

=

\\frac{k}{2}

\\begin{pmatrix}

a\_0+\\Re c\_0 \& \\Im c\_0\\\\

\\Im c\_0 \& a\_0-\\Re c\_0

\\end{pmatrix},

$$



with



$$

\\det\\mathcal R\_\\Gamma(q)

=

\\frac{k^2}{4}\\Delta\_A.

$$



The correct double-boundary normalization is



$$

\\partial\_{\\nu\_j}\\Phi\_R=2b\_j.

$$



\*\*Status:\*\* `PROVED`.



\---



\## 6. ROUND027 cross-wall and atomic results



\### 6.1 Cross-wall Poisson descent



For every finite \\(s\\),



$$

P\_{+-}:

H^{1/2}(\\Gamma\_-)\\to H^s(\\Gamma\_+)

$$



is bounded, and



$$

V\_{+-}=P\_{+-}V\_{--}.

$$



Furthermore,



$$

\\ker V\_{--}\\subset\\ker V\_{+-}.

$$



Thus the outer cross trace is independent of the chosen representative of

an inner single-layer density.



No interior nonresonance assumption is required.



\*\*Status:\*\* `PROVED`.



\### 6.2 Shell Schur trace isomorphism



The operator



$$

\\mathcal S\_\\Omega

=

V\_{++}-P\_{+-}V\_{-+}

$$



is elliptic Fredholm of order \\(-1\\) and index zero.



The outer trace map gives an isomorphism



$$

T\_+:

E\_k(\\Omega)

\\overset{\\cong}{\\longrightarrow}

\\ker\\mathcal S\_\\Omega.

$$



The isomorphism is per geometry. Its kernel dimension is not claimed stable

under arbitrary fixed-\\(k\\) perturbation.



\*\*Status:\*\* `PROVED`.



\### 6.3 Coefficient-one residual



For the physical outer Neumann trace \\(q\_{+,d}\\),



$$

\\mathcal S\_\\Omega q\_{+,d}

=

u\_{D\_-}(\\cdot,d;k)|\_{\\Gamma\_+},

$$



and



$$

G\_+\\mathcal S\_\\Omega q\_{+,d}

=

A\_--A\_+.

$$



Therefore, for a fixed strict-nested PRE-N2 pair,



$$

\\delta\_{\\rm CO1}

=

\\operatorname{dist}\_{L^2(\\Gamma\_+)}

\\bigl(q\_{+,d},T\_+E\_k(\\Omega)\\bigr)

$$



is basis independent and



$$

\\delta\_{\\rm CO1}=0

\\iff

\\text{the pair is an exact coefficient-one collision}.

$$



\*\*Status:\*\* `PROVED`.



\### 6.4 Feature transport



After identifying



$$

T\_+E\_k(\\Omega)=\\ker\\mathcal S\_\\Omega,

$$



the transported feature is



$$

J\\circ(T\_+|\_{E\_k})^{-1}

=

\\mathcal A\_+|\_{\\ker\\mathcal S\_\\Omega}.

$$



The literal composition \\(J\\circ T\_+\\) is not typed.



Before collision membership, the feature rank may be zero, one, or two.



\*\*Status:\*\* `PROVED`.



\### 6.5 Scoped explicit exclusions



If a PRE-N2 doublet lies entirely in a nontrivial

\\(SO(2)\_d\\)-representation sector, the explicit coefficient-one functional



$$

\\Lambda\_d(\\rho)

=

\\int\_{\\Gamma\_+}e^{-ikd\\cdot y}\\rho(y)\\,dS\_y

$$



separates the physical trace from \\(T\_+E\_k(\\Omega)\\).



For the concentric pair



$$

B\_{\\pi/k}\\Subset B\_{2\\pi/k},

$$



the atomic margin satisfies



$$

\\delta\_{\\rm CO1}^2

\\ge

\\frac{48\\pi^3}{4\\pi^2+1}.

$$



After the frozen unitary pullback, a sufficiently small

\\(C^{2,\\alpha}\\)-neighborhood retains a positive margin.



\*\*Status:\*\* `PROVED\_SCOPED`.



\### 6.6 Exact route no-go results



There is no universal geometry-independent sign or uniform coercivity

theorem for \\(\\mathcal S\_\\Omega\\) of the proposed type; the concentric-sphere

model gives



$$

\\mathcal S\_\\Omega 1

=

\-\\frac{\\sin t\\,e^{-it}}{k}.

$$



At an outer single-layer resonance,



$$

p\_+\\in V\_{++}\\ker\\mathcal S\_\\Omega

$$



implies only the coset statement



$$

q\_{\\rm physical}

\\in

\\ker\\mathcal S\_\\Omega+\\ker V\_{++}.

$$



It does not identify an arbitrary density with the physical Neumann trace.



\*\*Status:\*\* `PROVED\_NO\_GO`.



\---



\## 7. Frozen outer-sphere auxiliary route



This route is not the active project route.



\### 7.1 Threshold strip



Let \\(\\alpha\\) be the first positive zero of spherical \\(j\_1\\). On



$$

\[\\alpha,\\alpha+10^{-16}]

\\times

\[1/8,7/8],

$$



the two axial fields satisfy



$$

|B\_\\sigma(R,y)|>0.034,

\\qquad

\\sigma=\\pm1.

$$



\*\*Status:\*\* `PROVED\_SCOPED`.



\### 7.2 Central compact atlas



On



$$

C=\[\\alpha,81/10]\\times\[1/8,7/8],

$$



the available ROUND018 master certifies



$$

Z\_+^C=\\varnothing,

\\qquad

Z\_-^C=\\{(R\_\*,y\_\*)\\},

$$



where the negative-axis root is unique and regular. Hence the two

\\(R\\)-projections do not meet on \\(C\\).



\*\*Status:\*\* `PROVED\_SCOPED`.



\### 7.3 Positive boundary strip



The available ROUND019 finite-radius master certifies



$$

Z\_+^{\[\\alpha,81/10]\\times\[7/8,1)}

=

\\varnothing.

$$



The origin strip



$$

\[\\alpha,81/10]\\times(0,1/8)

$$



remains unresolved.



\*\*Status:\*\* `PROVED\_SCOPED\_WITH\_OPEN\_COMPLEMENT`.



\### 7.4 PAIR019 analytic checkpoint



The Borel–Laplace identities, Stokes decomposition, weighted

hypergeometric representations, and the stated all-mode \\(\\rho\_n\\) bound are

retained only in the precise scopes reproduced in the assimilated master.



`PAIR019\_FINAL\_MASTER.md` is missing, and 41 of the 46 replay-manifest

payloads were not supplied. The local `PAIR019\_STOKES\_DOUBLING` problem is a

route-local checkpoint, not the project first open arrow.



\*\*Status:\*\* `CHECKPOINT`.



\---



\## 8. Revoked claims



The following claims are not canonical.



1\. \\(b\_j=\\partial\_{\\nu\_j}\\Phi\_R\\).

&#x20;  Correct: \\(\\partial\_{\\nu\_j}\\Phi\_R=2b\_j\\).



2\. The inner diagonal real-range equation implies the outer cross-wall

&#x20;  coefficient-one trace.



3\. An unconditional inverse \\(V\_{--}^{-1}\\) exists at an inner Dirichlet

&#x20;  resonance.



4\. The original ROUND027 F0 quadratic form is correctly typed.



5\. The fixed-\\(k\\) dimension of \\(\\ker\\mathcal S\_\\Omega\\) is stable under

&#x20;  arbitrary smooth wall perturbations.



6\. Full collision-N2 can be used as the starting assumption for an atomic

&#x20;  collision detector.



7\. \\(J\\circ T\_+\\) is the transported feature map.



8\. PRE-N2 feature rank must be one or two.



9\. Positivity of the radiation Gramian implies a positive coefficient-one

&#x20;  atomic distance.



10\. An arbitrary resonant single-layer density is the physical Neumann

&#x20;   trace.



11\. The \\(t\_\*\\) arbitrary-density model is a coefficient-one

&#x20;   counterexample.



12\. Abstract unitarity, reciprocity, and time reversal force

&#x20;   \\(\\Delta\_A=0\\).



13\. A generalized Herglotz or standing-wave double nodal sheet is a true

&#x20;   plane-wave counterexample.



14\. A finite real jet or one vanishing cap determinant certifies a real

&#x20;   analytic cap.



15\. The interior evaluation of the same exterior CFIE potential equals the

&#x20;   outgoing punctured-ball continuation.



16\. Failure of the W3 regularity transfer proves physical nonexistence.



\---



\## 9. Failed or frozen route families



\### Frozen after exact failure



\* pure antipodal outgoing replacement of the mandatory atom-plus-tail

&#x20; channel;

\* abstract unitarity/reciprocity rank-collapse proof;

\* universal local cross-boundary finite-jet pairing;

\* universal Schur sign/coercivity;

\* W3 physical-transfer implication;

\* direct interior-CFIE substitution;

\* finite-jet cap certification;

\* Herglotz-to-plane-wave compact continuation.



\### Frozen auxiliary route



\* outer-sphere PA0/Stokes computation;

\* high-\\(R\\) and origin-strip paired-axis classification.



These records remain available but may not displace the current active

route without an explicit root adjudication.



\---



\## 10. Active route



```text

ACTIVE\_ROUTE =

SYMMETRY\_NEUTRAL\_PRE\_N2\_ATOMIC\_TRACE\_MEMBERSHIP

```



Work with a strict-nested pair satisfying only



$$

\\dim\_{\\mathbb C}E\_k(\\Omega)=2.

$$



Do not assume a collision.



The active mathematical decision is



$$

q\_{+,d}\\in T\_+E\_k(\\Omega)

\\quad\\text{or}\\quad

q\_{+,d}\\notin T\_+E\_k(\\Omega).

$$



The permitted next theorem must do one of the following:



1\. derive an explicit symmetry-neutral functional or positive margin proving

&#x20;  nonmembership on a rigorously stated class; or



2\. construct an exact symmetry-neutral accidental-doublet pair satisfying

&#x20;  the zero-membership equation and all original coefficient-one scattering

&#x20;  requirements.



Only after zero membership is established may the feature rank-one/rank-two

fork be used.



\---



\## 11. Next allowed action



```text

NEXT\_ALLOWED\_ACTION =

Work only on a symmetry-neutral PRE-N2 spectral doublet and prove an

explicit positive atomic margin or exact zero membership for

q\_(+,d) in T\_+E\_k(Omega). Apply the rank-one/rank-two fork only after

that membership gate.

```



```text

PAIR\_REQUIRED = false

NUMERICAL\_SEED\_SEARCH = NOT\_AUTHORIZED

NEW\_ROUTE\_FAMILY = NOT\_AUTHORIZED\_WITHOUT\_ROOT\_ADJUDICATION

```



````



\## CLAIM\_LEDGER.csv



```csv

"claim\_id","kind","exact\_statement","hypotheses","dependencies","status","evidence\_path","audit\_status"

"T-001","TERMINAL\_TARGET","For every k>0, d in S^2 and D1,D2 in the admissible bounded C-infinity sound-soft connected-exterior class, equality of the complete complex far-field columns for the same coefficient-one plane wave implies D1=D2.","Exact coefficient-one incidence; one fixed k and d for the comparison; all observation directions; exact complex data.","PROJECT\_CHARTER","TERMINAL\_OPEN","PROJECT\_CHARTER\_single\_far\_field\_R000.md","CHARTER\_ONLY"

"T-002","TERMINAL\_TARGET","A terminal refutation is one exact k>0, d in S^2 and two distinct admissible obstacles with identical complete complex far fields for the same coefficient-one plane wave.","Both obstacles C-infinity; bounded; sound-soft; connected exteriors; classical outgoing fields.","PROJECT\_CHARTER","TERMINAL\_OPEN","PROJECT\_CHARTER\_single\_far\_field\_R000.md","CHARTER\_ONLY"

"G-001","THEOREM","Equal complete far fields imply equality of the two total fields in the common unbounded exterior component.","Same k,d and coefficient-one plane wave; admissible obstacles; exact full complex far fields.","T-001","PROVED","ROUND009\_MULTIAGENT\_CAMPAIGN\_MASTER\_CN.md","INTERNAL\_MULTIAGENT\_AUDITED"

"G-002","THEOREM","A genuine bounded physical discrepancy component carries a nonzero H\_0^1 Dirichlet eigenfunction at eigenvalue k^2.","Hypotheses of G-001; component defined on a valid physical side of the solid-hull construction.","G-001","PROVED","ROUND009\_MULTIAGENT\_CAMPAIGN\_MASTER\_CN.md","INTERNAL\_MULTIAGENT\_AUDITED"

"G-003","THEOREM","The real and imaginary parts of the physical total field are real-linearly independent on a discrepancy component.","Hypotheses of G-002; connected physical exterior; coefficient-one plane-wave asymptotics.","G-002","PROVED","ROUND009\_MULTIAGENT\_CAMPAIGN\_MASTER\_CN.md","INTERNAL\_MULTIAGENT\_AUDITED"

"G-004","THEOREM","Every physical discrepancy component has real and complex Dirichlet multiplicity at least two at k^2.","Hypotheses of G-003.","G-003","PROVED","ROUND009\_MULTIAGENT\_CAMPAIGN\_MASTER\_CN.md","INTERNAL\_MULTIAGENT\_AUDITED"

"G-005","THEOREM","The solid-hull active-product construction reduces equal-far-field geometry to finitely many active eigendomains with simultaneous physical conormal matching.","Admissible C-infinity obstacles with connected exteriors; exact far-field equality.","G-001;G-002","PROVED\_SCOPED","ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md","MULTIAGENT\_AND\_HOSTILE\_AUDIT\_IN\_MASTER"

"G-006","THEOREM","A visible same-tangent contact of two distinct C-infinity zero surfaces is impossible when a relatively open patch of the second surface lies on the physical side and accumulates at the contact point.","One-sided smooth Helmholtz field; relatively open zero patch; same tangent plane; visible physical side.","G-001","PROVED\_SCOPED","ROUND010\_DEPTH\_EPOCH\_2\_MASTER\_CN.md","TWO\_PROOFS\_TWO\_NONAUTHOR\_AUDITS"

"G-007","THEOREM","Under the working manuscript admissibility assumptions, equal far fields and k W\_d(D1 union D2)<=pi imply D1=D2.","At least the manuscript's declared real-analytic connected-boundary connected-exterior class; same k,d; coefficient-one incidence.","G-004","PROVED\_SCOPED","one-plane-wave-half-wavelength-slab(1).pdf","WORKING\_MANUSCRIPT;EXTERNAL\_REVIEW\_MISSING"

"N-001","THEOREM","For a fixed strict-nested pair, collision is equivalent to the physical outer Neumann trace belonging to the outer trace space of the shell Dirichlet eigenspace.","D\_- compactly contained in D\_+; smooth boundaries; connected physical exteriors.","G-001","PROVED\_SCOPED","ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md","INTERNAL\_HOSTILE\_AUDIT"

"N-002","THEOREM","For a fixed strict-nested pair, the collision-direction set satisfies |Z|<=max(m-1,0).","D\_- compactly contained in D\_+; m=dim\_C E\_k(Omega); smooth connected-exterior pair.","N-001","PROVED\_SCOPED","ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md","INTERNAL\_HOSTILE\_AUDIT"

"N-003","THEOREM","A strict-nested coefficient-one collision implies m>=2.","Hypotheses of N-001.","N-001","PROVED","ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md","INTERNAL\_HOSTILE\_AUDIT"

"N-004","THEOREM","If both d and -d are collision directions for the same strict-nested pair, then m>=4.","Hypotheses of N-002.","N-002","PROVED\_SCOPED","ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md","INTERNAL\_HOSTILE\_AUDIT"

"N-005","THEOREM","A strict-nested collision implies |Omega|>8 pi^4/(3 k^3).","Hypotheses of N-001; smooth strict nesting.","N-003","PROVED\_SCOPED","ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md","PASS\_AFTER\_SCOPE\_REPAIR"

"N2-001","THEOREM","Under an already established collision with m=2, Omega is connected.","Strict-nested exact coefficient-one collision; dim\_C E\_k(Omega)=2.","N-001;N-003","PROVED\_CONDITIONAL","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md","MULTIPLE\_NONAUTHOR\_AUDITS"

"N2-002","THEOREM","Under collision-N2, E\_(k,R)(Omega)=span\_R{Re U,Im U}.","Hypotheses of N2-001.","N2-001","PROVED\_CONDITIONAL","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md","MULTIPLE\_NONAUTHOR\_AUDITS"

"N2-003","THEOREM","Under collision-N2, E\_k(Omega)=span\_C{U,conjugate(U)}.","Hypotheses of N2-001.","N2-001;N2-002","PROVED\_CONDITIONAL","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md","MULTIPLE\_NONAUTHOR\_AUDITS"

"N2-004","THEOREM","Under collision-N2, the fixed-pair bad-direction set is Z={d}.","Hypotheses of N2-001.","N2-003","PROVED\_CONDITIONAL","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md","MULTIPLE\_NONAUTHOR\_AUDITS"

"N2-005","THEOREM","Under collision-N2, both obstacle-normal trace maps on E\_k(Omega) are injective.","Hypotheses of N2-001; boundary Cauchy uniqueness.","N2-001","PROVED\_CONDITIONAL","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md","MULTIPLE\_NONAUTHOR\_AUDITS"

"N2-006","THEOREM","Under collision-N2, the distributional collision kernel is generated by delta\_d and delta\_-d-(ik/(2pi)) C A.","Hypotheses of N2-001; frozen far-field normalization; distributional rigging.","N2-003;N2-005","PROVED\_CONDITIONAL","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md;ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","HOSTILE\_SIGN\_AND\_SCOPE\_AUDITS"

"N2-007","THEOREM","The symmetry-protected N2 construction classes explicitly treated in ROUND013 cannot match the coefficient-one plane-wave atom.","Exact symmetry classes and hypotheses stated in ROUND013.","N2-006","PROVED\_SCOPED","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md","CONSTRUCTION\_CROSS\_AUDIT"

"OPEN-18.2","FIRST\_OPEN\_ARROW","Decide existence or nonexistence of a symmetry-neutral strict-nested coefficient-one collision with classical outgoing scattered field and complex shell multiplicity exactly two.","D\_- compactly contained in D\_+; C-infinity or analytic embedded boundaries; both exteriors connected; exact coefficient-one plane wave; m=2.","N2-001","OPEN\_FIRST","ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md;ROUND027\_STATE.json","FROZEN\_UNRESOLVED"

"F25-001","THEOREM","For every shell Dirichlet eigenfield, the two obstacle-normal Herglotz features are equal.","Smooth strict-nested shell; exact normal conventions.","N-001","PROVED\_SCOPED","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-002","THEOREM","The canonical nonlocal j\_0 cross Gram equals the squared norm of the common Herglotz feature.","Hypotheses of F25-001; frozen 4pi normalization.","F25-001","PROVED\_SCOPED","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-003","THEOREM","Every universal local finite-jet cross-boundary bilinear density natural under independent reparametrizations is zero unless additional cross-boundary structure is supplied.","Independent boundary reparametrization naturality; finite local jets.","NONE","PROVED\_NO\_GO","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-004","THEOREM","The shell DtN pole residue at k^2 has rank dim\_C E\_k(Omega).","Smooth strict-nested shell; meromorphic DtN realization; exact normal dictionary.","N-001","PROVED\_SCOPED","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-005","THEOREM","The cross-wall blocks of the shell DtN pole residue are finite-rank smoothing operators with zero principal symbol.","Separated C-infinity boundaries.","F25-004","PROVED\_SCOPED","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-006","THEOREM","The feature kernel equals the shell eigenfields extending to H\_0^1(D\_+) Dirichlet eigenfunctions.","Smooth strict nesting; connected exterior of D\_+; connected shell in the N2 use.","F25-001","PROVED\_SCOPED","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","TWO\_INDEPENDENT\_PROOFS"

"F25-007","THEOREM","After coefficient-one collision membership is established in N2, rank J is one or two.","Collision-N2.","N2-001;F25-006","PROVED\_CONDITIONAL","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-008","THEOREM","In collision-N2, rank J=1 iff C A=exp(i beta) A.","Hypotheses of F25-007.","F25-007","PROVED\_CONDITIONAL","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"F25-009","THEOREM","In collision-N2, rank J=2 iff Delta\_A=||A||^4-|<A,C A>|^2>0.","Hypotheses of F25-007.","F25-007","PROVED\_CONDITIONAL","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","FIFTH\_AGENT\_TWO\_PASS\_AUDIT"

"R26-001","THEOREM","For a physical sound-soft obstacle, A\_Gamma q=-4pi A.","Smooth obstacle; physical coefficient-one total field; frozen far-field normalization.","T-001","PROVED","ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","TWO\_PASS\_HOSTILE\_AUDIT"

"R26-002","THEOREM","For the physical Neumann trace q, S\_Gamma q=p\_d in D and S\_Gamma q=-u^s in the exterior.","Smooth obstacle; outgoing single layer; obstacle normal convention.","R26-001","PROVED","ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","TWO\_PASS\_HOSTILE\_AUDIT"

"R26-003","THEOREM","C A=exp(i beta)A iff exp(i beta/2)p\_d|Gamma belongs to V\_Gamma(H^(-1/2)(Gamma;R)).","Smooth sound-soft obstacle; physical far field A.","R26-001;R26-002","PROVED","ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","TWO\_INDEPENDENT\_PROOFS"

"R26-004","THEOREM","On real densities, Re V is real symmetric elliptic Fredholm of order -1 and Im V is smoothing positive semidefinite.","C-infinity compact boundary; outgoing Helmholtz single layer.","NONE","PROVED\_SCOPED","ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","TWO\_PASS\_HOSTILE\_AUDIT"

"R26-005","THEOREM","The physical two-dimensional radiation Gramian has determinant k^2 Delta\_A/4.","Physical q=q\_R+i q\_I; frozen pairings and far-field normalization.","R26-001;R26-004","PROVED","ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","CONSTANTS\_RECOMPUTED\_IN\_AUDIT"

"R26-006","THEOREM","The real double-boundary eigenfunction satisfies partial\_nu\_j Phi\_R=2 b\_j.","Collision-N2 rank-one notation of ROUND026.","F25-008","PROVED\_CONDITIONAL","ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","FACTOR\_TWO\_REPAIR\_AUDITED"

"R27-001","THEOREM","P\_(+-):H^(1/2)(Gamma\_-)->H^s(Gamma\_+) is bounded for every finite s.","Strictly separated C-infinity boundaries; exterior Dirichlet uniqueness.","NONE","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-002","THEOREM","V\_(+-)=P\_(+-)V\_(--).","Hypotheses of R27-001; quotient formula interpreted only on Ran V\_(--).","R27-001","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-003","THEOREM","ker V\_(--) is contained in ker V\_(+-).","Hypotheses of R27-001; no interior nonresonance assumption.","R27-001","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-004","THEOREM","S\_Omega=V\_(++)-P\_(+-)V\_(-+) is elliptic Fredholm of order -1 and index zero.","Strictly nested C-infinity boundaries.","R27-001;R27-002","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-005","THEOREM","T\_+:E\_k(Omega)->ker S\_Omega is an isomorphism.","Hypotheses of R27-004; exact obstacle and shell normal conventions.","R27-004","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","FORWARD\_AND\_REVERSE\_PROOFS\_AUDITED"

"R27-006","THEOREM","S\_Omega q\_(+,d)=u\_(D\_-)|Gamma\_+.","Strict-nested pair; q\_(+,d) is the physical outer coefficient-one Neumann trace.","R27-002;R27-004","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-007","THEOREM","G\_+ S\_Omega q\_(+,d)=A\_--A\_+.","Hypotheses of R27-006; frozen far-field normalization.","R27-006","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-008","THEOREM","delta\_CO1=dist\_L2(q\_(+,d),ker S\_Omega) is basis independent and has the nonorthogonal Gram-determinant formula.","PRE-N2 pair; L2 realization on Gamma\_+.","R27-005","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","ROUND027\_EMBEDDED\_TWO\_PASS\_HOSTILE\_AUDIT"

"R27-009","THEOREM","For a strict-nested PRE-N2 pair, delta\_CO1=0 iff an exact coefficient-one collision occurs.","PRE-N2 only; no collision assumed in advance.","R27-005;R27-006;R27-008","PROVED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","NONCIRCULARITY\_REPAIR\_AUDITED"

"R27-010","THEOREM","The transported feature is J composed with (T\_+|E)^(-1), equal to A\_+ restricted to ker S\_Omega.","Smooth strict nesting; trace isomorphism R27-005.","R27-005;F25-001","PROVED\_SCOPED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","TYPE\_AUDIT\_PASS"

"R27-011","THEOREM","Before coefficient-one membership, PRE-N2 feature rank may be zero.","PRE-N2; no collision assumption.","R27-010","PROVED\_SCOPE\_CORRECTION","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","TYPE\_AND\_SCOPE\_AUDIT\_PASS"

"R27-012","THEOREM","The explicit functional Lambda\_d annihilates nontrivial SO(2)\_d trace sectors and is nonzero on the physical coefficient-one trace.","SO(2)\_d-invariant strict-nested geometry; PRE-N2 eigenspace entirely in nontrivial representation sectors.","R27-005","PROVED\_SCOPED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","EXPLICIT\_SEPARATOR\_RECOMPUTED"

"R27-013","THEOREM","For B\_(pi/k) compactly contained in B\_(2pi/k), delta\_CO1^2>=48 pi^3/(4 pi^2+1).","Concentric spherical pair with the stated radii.","R27-008","PROVED\_SCOPED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","EXACT\_MODAL\_AUDIT\_PASS"

"R27-014","THEOREM","A sufficiently small C^(2,alpha) neighborhood of the spherical pair retains a positive atomic margin after the frozen unitary pullback.","Perturbations in the exact neighborhood and pullback topology stated in ROUND027.","R27-013","PROVED\_SCOPED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","LOCAL\_CONTINUITY\_AUDIT\_PASS"

"R27-015","THEOREM","At an outer single-layer resonance, p\_+ in V\_(++)ker S\_Omega implies only q\_physical in ker S\_Omega plus ker V\_(++).","Smooth strict nesting; outer resonance; physical trace distinguished from arbitrary density.","R27-005","PROVED\_SCOPED","ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md","PHYSICAL\_DENSITY\_FIREWALL\_PASS"

"OS-017","THEOREM","For sigma=+/-1 and (R,y) in \[alpha,alpha+10^(-16)]x\[1/8,7/8], |B\_sigma(R,y)|>0.034.","k=1; d=e\_3; alpha first positive zero of spherical j\_1; punctured-ball outgoing continuation.","NONE","PROVED\_SCOPED","ROUND017\_ASSIMILATED\_A1\_MASTER\_CN.md","TWO\_IMPLEMENTATIONS\_AND\_TWO\_NONAUTHOR\_AUDITS"

"OS-018","THEOREM","On C=\[alpha,81/10]x\[1/8,7/8], Z\_+ is empty and Z\_- is one unique regular root.","Outer sound-soft sphere; k=1; d=e\_3; exact B\_sigma of ROUND018.","OS-017","PROVED\_SCOPED","ROUND018\_ASSIMILATED\_PAIR\_CORE\_AUDITED\_CN.md","P0\_CORE\_REEXECUTION\_AND\_TWO\_NONAUTHOR\_AUDITS"

"OS-019","THEOREM","On \[alpha,81/10]x\[7/8,1), the positive-axis zero set is empty.","Outer sound-soft sphere; exact divided boundary factor and ROUND019 certification.","OS-018","PROVED\_SCOPED","ROUND019\_FINITE\_RADIUS\_PA0\_MASTER\_CN.md","HOSTILE\_NONAUTHOR\_AUDIT\_PASS"

"OS-PAIR019","ROUTE\_CHECKPOINT","PAIR019\_STOKES\_DOUBLING remains an unproved local positive-axis collar estimate and is not the project first open arrow.","R in the certified interval I\_(R\_\*); t tending to zero; exact weighted Stokes quantities.","OS-018;OS-019","CHECKPOINT","ROUND019\_ASSIMILATED\_PAIR019\_FINAL\_CN(1)(1).md;PAIR019\_FINAL\_MASTER.md=MISSING","41\_OF\_46\_REPLAY\_PAYLOADS\_MISSING"

"X-001","REFUTED\_CLAIM","A finite or heat-kernel Herglotz double nodal sheet is a coefficient-one plane-wave counterexample.","Generalized Herglotz incidence substituted for delta\_d.","NONE","REFUTED","ROUND005;ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md","EXACT\_ENDPOINT\_AND\_SELFCONSISTENCY\_FAILURE"

"X-002","REFUTED\_CLAIM","The interior trace of the same exterior CFIE layer potential equals the punctured-ball outgoing modal continuation.","Exterior combined-field representation evaluated from the interior.","NONE","REFUTED","PAIR016\_PAIRED\_AXIS\_MASTER.md","EXACT\_TRACE\_JUMP\_MISMATCH"

"X-003","REFUTED\_CLAIM","A finite real jet or J\_axis=0 certifies a real analytic cap.","Axisymmetric analytic Helmholtz germ.","NONE","REFUTED","ROUND015\_ASSIMILATED\_OS2\_MASTER\_CN.md;PAIR015\_GLOBAL\_AXIS\_GERM\_MASTER.md","EXACT\_LOCAL\_COUNTERMODELS"

"X-004","REFUTED\_CLAIM","Unitarity, reciprocity and time reversal force |<A,C A>|=||A||^2.","Abstract one-column scattering algebra.","NONE","REFUTED","ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md","EXACT\_TWO\_DIMENSIONAL\_COUNTERMODEL"

"X-005","REFUTED\_CLAIM","The spherical W3 mapping-regularity obstruction implies nonexistence of a coefficient-one collision.","General physical geometry inferred from spherical ambient directions.","NONE","REFUTED","ROUND024\_PHYSICAL\_PHASE\_CROSSING\_W3\_TRANSFER\_MASTER.md","ACTUAL\_TANGENT\_FAILURE"

"X-006","REVOKED\_CLAIM","b\_j=partial\_nu\_j Phi\_R.","ROUND026 rank-one gluing notation.","NONE","REVOKED","ROUND026\_STATE.json","CORRECT\_VALUE\_IS\_PARTIAL\_NU\_PHI\_R\_EQUALS\_2\_B\_J"

"X-007","REVOKED\_CLAIM","The inner diagonal real-range equation implies the outer cross-wall coefficient-one trace.","Strict-nested rank-one real-range equations.","R26-003","REVOKED","ROUND026\_STATE.json","OFF\_DIAGONAL\_SELFCONSISTENCY\_UNPROVED"

"X-008","REVOKED\_CLAIM","P\_(+-) may be defined using an unconditional inverse of V\_(--) at inner Dirichlet resonance.","Inner resonance.","NONE","REVOKED","ROUND027\_STATE.json","QUOTIENT\_ONLY\_ON\_RAN\_V\_MINUS\_MINUS"

"X-009","REVOKED\_CLAIM","The original ROUND027 F0 Sobolev quadratic form is well typed.","Frozen Sobolev duality convention.","NONE","REVOKED","ROUND027\_STATE.json","CORRECTED\_IM\_H\_LAMBDA\_IDENTITY\_REQUIRED"

"X-010","REVOKED\_CLAIM","The fixed-k dimension of ker S\_Omega is stable under arbitrary smooth wall perturbations.","Smooth wall perturbation at fixed k.","NONE","REVOKED","ROUND027\_STATE.json","ONLY\_FREDHOLM\_INDEX\_AND\_PER\_GEOMETRY\_ISOMORPHISM\_STABLE"

"X-011","REVOKED\_CLAIM","Full collision-N2 may be assumed before delta\_CO1 is used as a collision detector.","Collision-N2 compiler.","NONE","REVOKED","ROUND027\_STATE.json","CIRCULAR;DETECTOR\_MOVED\_TO\_PRE\_N2"

"X-012","REVOKED\_CLAIM","J composed with T\_+ is the transported feature map.","Shell eigenspace and boundary trace spaces.","NONE","REVOKED","ROUND027\_STATE.json","ILL\_TYPED"

"X-013","REVOKED\_CLAIM","PRE-N2 feature rank is necessarily one or two.","PRE-N2 without collision membership.","NONE","REVOKED","ROUND027\_STATE.json","RANK\_ZERO\_PERMITTED"

"X-014","REVOKED\_CLAIM","Positive radiation Gramian on a rank-two trace plane implies a positive coefficient-one atomic distance.","Collision feature data compared with PRE-N2 physical membership.","R26-005","REVOKED","ROUND027\_STATE.json","NO\_SUCH\_IMPLICATION"

"X-015","REVOKED\_CLAIM","At outer resonance, an arbitrary density solving p\_+ in V\_(++)ker S\_Omega is the physical Neumann trace.","Outer single-layer resonance.","NONE","REVOKED","ROUND027\_STATE.json","ONLY\_COSET\_STATEMENT"

"X-016","REVOKED\_CLAIM","The t\_\* arbitrary-density PDE model is a coefficient-one scattering counterexample.","Arbitrary boundary density rather than physical p\_d datum.","NONE","REVOKED","ROUND027\_STATE.json","PHYSICAL\_DENSITY\_FIREWALL"

````



\## workflow.json



```json

{

&#x20; "schema": "single-far-field-canonical-workflow-v1",

&#x20; "takeover\_version": "TAKEOVER-001",

&#x20; "canonical\_round": "ROUND027",

&#x20; "canonical\_round\_evidence": \[

&#x20;   "ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md",

&#x20;   "ROUND027\_STATE.json"

&#x20; ],

&#x20; "terminal\_status": {

&#x20;   "label": "THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE",

&#x20;   "uniqueness\_proved": false,

&#x20;   "counterexample\_constructed": false,

&#x20;   "pair\_required": false

&#x20; },

&#x20; "terminal\_target": {

&#x20;   "dimension": 3,

&#x20;   "wavenumber": "k>0",

&#x20;   "incident\_direction": "d in S^2",

&#x20;   "incidence": "exact coefficient-one plane wave exp(i k d.x)",

&#x20;   "obstacle\_class": "bounded open C-infinity sound-soft obstacles with connected exterior",

&#x20;   "data": "complete complex far-field pattern for every observation direction at the same fixed k and d",

&#x20;   "success\_A": "prove universal injectivity on the frozen obstacle class",

&#x20;   "success\_B": "construct one exact pair of distinct admissible obstacles with identical data"

&#x20; },

&#x20; "first\_open\_arrow": {

&#x20;   "id": "OPEN-18.2",

&#x20;   "source": "ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md",

&#x20;   "statement": "Decide existence or nonexistence of a symmetry-neutral strict-nested coefficient-one collision with classical outgoing scattered field and complex shell Dirichlet multiplicity exactly two.",

&#x20;   "active\_equivalent\_form": "For a fixed symmetry-neutral PRE-N2 pair, decide whether q\_(+,d) belongs to T\_+ E\_k(Omega).",

&#x20;   "scope\_warning": "This is the first active minimal-multiplicity gate. Its exclusion alone is not silently promoted to the full terminal uniqueness theorem."

&#x20; },

&#x20; "active\_route": {

&#x20;   "id": "SYMMETRY\_NEUTRAL\_PRE\_N2\_ATOMIC\_TRACE\_MEMBERSHIP",

&#x20;   "starting\_hypotheses": \[

&#x20;     "D\_- is compactly contained in D\_+",

&#x20;     "both boundaries are C-infinity",

&#x20;     "both physical exteriors are connected",

&#x20;     "dim\_C E\_k(Omega)=2",

&#x20;     "no collision is assumed"

&#x20;   ],

&#x20;   "proved\_compiler": \[

&#x20;     "P\_(+-) is the cross-wall exterior Poisson operator",

&#x20;     "S\_Omega=V\_(++)-P\_(+-)V\_(-+) is elliptic Fredholm of order -1 and index zero",

&#x20;     "T\_+:E\_k(Omega)->ker S\_Omega is an isomorphism",

&#x20;     "S\_Omega q\_(+,d)=u\_(D\_-)|Gamma\_+",

&#x20;     "delta\_CO1=dist\_L2(q\_(+,d),T\_+E\_k(Omega))",

&#x20;     "delta\_CO1=0 exactly at an exact coefficient-one collision"

&#x20;   ],

&#x20;   "decision\_required": \[

&#x20;     "prove an explicit positive atomic margin for the symmetry-neutral PRE-N2 class",

&#x20;     "or construct an exact zero-membership pair satisfying the original scattering problem"

&#x20;   ],

&#x20;   "downstream\_gate": "Apply the rank-one versus rank-two feature classification only after zero membership is proved."

&#x20; },

&#x20; "promoted\_claim\_ids": \[

&#x20;   "G-001",

&#x20;   "G-002",

&#x20;   "G-003",

&#x20;   "G-004",

&#x20;   "G-005",

&#x20;   "G-006",

&#x20;   "G-007",

&#x20;   "N-001",

&#x20;   "N-002",

&#x20;   "N-003",

&#x20;   "N-004",

&#x20;   "N-005",

&#x20;   "N2-001",

&#x20;   "N2-002",

&#x20;   "N2-003",

&#x20;   "N2-004",

&#x20;   "N2-005",

&#x20;   "N2-006",

&#x20;   "N2-007",

&#x20;   "F25-001",

&#x20;   "F25-002",

&#x20;   "F25-003",

&#x20;   "F25-004",

&#x20;   "F25-005",

&#x20;   "F25-006",

&#x20;   "F25-007",

&#x20;   "F25-008",

&#x20;   "F25-009",

&#x20;   "R26-001",

&#x20;   "R26-002",

&#x20;   "R26-003",

&#x20;   "R26-004",

&#x20;   "R26-005",

&#x20;   "R26-006",

&#x20;   "R27-001",

&#x20;   "R27-002",

&#x20;   "R27-003",

&#x20;   "R27-004",

&#x20;   "R27-005",

&#x20;   "R27-006",

&#x20;   "R27-007",

&#x20;   "R27-008",

&#x20;   "R27-009",

&#x20;   "R27-010",

&#x20;   "R27-011",

&#x20;   "R27-012",

&#x20;   "R27-013",

&#x20;   "R27-014",

&#x20;   "R27-015",

&#x20;   "OS-017",

&#x20;   "OS-018",

&#x20;   "OS-019"

&#x20; ],

&#x20; "refuted\_claim\_ids": \[

&#x20;   "X-001",

&#x20;   "X-002",

&#x20;   "X-003",

&#x20;   "X-004",

&#x20;   "X-005"

&#x20; ],

&#x20; "revoked\_claim\_ids": \[

&#x20;   "X-006",

&#x20;   "X-007",

&#x20;   "X-008",

&#x20;   "X-009",

&#x20;   "X-010",

&#x20;   "X-011",

&#x20;   "X-012",

&#x20;   "X-013",

&#x20;   "X-014",

&#x20;   "X-015",

&#x20;   "X-016"

&#x20; ],

&#x20; "checkpoint\_claim\_ids": \[

&#x20;   "OS-PAIR019"

&#x20; ],

&#x20; "next\_allowed\_actions": \[

&#x20;   {

&#x20;     "priority": 1,

&#x20;     "action": "Fix a rigorously specified symmetry-neutral PRE-N2 spectral doublet and derive an explicit coefficient-one separator or positive lower bound for delta\_CO1."

&#x20;   },

&#x20;   {

&#x20;     "priority": 2,

&#x20;     "action": "Alternatively, construct an exact symmetry-neutral accidental-doublet family and solve S\_Omega q\_(+,d)=0 with the physical coefficient-one Neumann trace."

&#x20;   },

&#x20;   {

&#x20;     "priority": 3,

&#x20;     "action": "After exact zero membership only, apply the collision-N2 compiler and classify feature rank one or two."

&#x20;   }

&#x20; ],

&#x20; "forbidden\_next\_actions": \[

&#x20;   "Do not assume full collision-N2 before testing delta\_CO1.",

&#x20;   "Do not start a numerical seed search without a fixed exact candidate and a root adjudication.",

&#x20;   "Do not create a Pair request at the current state.",

&#x20;   "Do not reopen the outer-sphere PA0 atlas as the main route.",

&#x20;   "Do not replace the physical plane wave by Herglotz or generalized incidence.",

&#x20;   "Do not infer atomic nonmembership from positive radiation-Gramian determinant.",

&#x20;   "Do not identify arbitrary single-layer densities with the physical Neumann trace.",

&#x20;   "Do not introduce a second project-level first open arrow."

&#x20; ],

&#x20; "frozen\_auxiliary\_routes": \[

&#x20;   {

&#x20;     "route": "OUTER\_SPHERE\_PA0",

&#x20;     "status": "FROZEN\_AUXILIARY\_CHECKPOINT",

&#x20;     "strongest\_result": "Central compact paired-axis emptiness on \[alpha,81/10]x\[1/8,7/8] and positive boundary-strip emptiness.",

&#x20;     "remaining\_scope": "origin strip, large radius, same-radius global pairing, caps and closed-surface realization"

&#x20;   },

&#x20;   {

&#x20;     "route": "PAIR019\_STOKES",

&#x20;     "status": "CHECKPOINT\_MISSING\_FULL\_REPLAY",

&#x20;     "strongest\_result": "Scoped Borel-Laplace, Stokes and all-mode rho identities",

&#x20;     "remaining\_scope": "uniform directional Stokes doubling and compact transition cover"

&#x20;   },

&#x20;   {

&#x20;     "route": "W3\_PHYSICAL\_TRANSFER",

&#x20;     "status": "REFUTED\_AS\_UNIVERSAL\_TRANSFER\_RULE"

&#x20;   },

&#x20;   {

&#x20;     "route": "HERGLOTZ\_ENDPOINT\_CONTINUATION",

&#x20;     "status": "REFUTED\_AS\_TRUE\_PLANE\_WAVE\_SUBSTITUTION"

&#x20;   }

&#x20; ],

&#x20; "source\_inventory": {

&#x20;   "present\_and\_used": \[

&#x20;     "PROJECT\_CHARTER\_single\_far\_field\_R000.md",

&#x20;     "ROUND009\_MULTIAGENT\_CAMPAIGN\_MASTER\_CN.md",

&#x20;     "ROUND010\_DEPTH\_EPOCH\_2\_MASTER\_CN.md",

&#x20;     "ROUND012\_ASSIMILATED\_TERMINAL\_MASTER\_CN.md",

&#x20;     "ROUND013\_MINIMAL\_MULTIPLICITY\_MASTER\_CN.md",

&#x20;     "ROUND017\_ASSIMILATED\_A1\_MASTER\_CN.md",

&#x20;     "ROUND018\_ASSIMILATED\_PAIR\_CORE\_AUDITED\_CN.md",

&#x20;     "ROUND019\_FINITE\_RADIUS\_PA0\_MASTER\_CN.md",

&#x20;     "ROUND019\_ASSIMILATED\_PAIR019\_FINAL\_CN(1)(1).md",

&#x20;     "ROUND025\_CANONICAL\_CROSS\_RESIDUE\_HERGLOTZ\_N2\_MASTER.md",

&#x20;     "ROUND025\_STATE.json",

&#x20;     "ROUND026\_REAL\_SINGLE\_LAYER\_RADIATION\_GRAMIAN\_MASTER.md",

&#x20;     "ROUND026\_STATE.json",

&#x20;     "ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md",

&#x20;     "ROUND027\_STATE.json",

&#x20;     "one-plane-wave-half-wavelength-slab(1).pdf"

&#x20;   ],

&#x20;   "explicitly\_missing": \[

&#x20;     "PAIR019\_FINAL\_MASTER.md",

&#x20;     "41 of the 46 payloads listed in PAIR019\_REPLAY\_MANIFEST.json",

&#x20;     "standalone ROUND027 first-agent reports and standalone hostile-audit report files"

&#x20;   ]

&#x20; },

&#x20; "takeover\_gaps": \[

&#x20;   {

&#x20;     "gap\_id": "TG-001",

&#x20;     "object": "PAIR019\_FINAL\_MASTER.md",

&#x20;     "status": "MISSING",

&#x20;     "consequence": "PAIR019 cannot be represented as a complete portable final-master certificate.",

&#x20;     "evidence\_needed": "The exact final-master bytes with a verified SHA-256."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-002",

&#x20;     "object": "PAIR019 replay payloads",

&#x20;     "status": "MISSING\_41\_OF\_46",

&#x20;     "consequence": "The historical 46/46 replay claim, postfreeze verifier lineage, directory counts and four status-file existence claims are not canonical evidence.",

&#x20;     "evidence\_needed": "All 41 missing payloads, exact byte counts, SHA-256 values and a fresh manifest replay."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-003",

&#x20;     "object": "ROUND027 standalone agent and audit artifacts",

&#x20;     "status": "NOT\_LOCATED\_AS\_STANDALONE\_FILES",

&#x20;     "consequence": "ROUND027 mathematical claims rely on the derivations and audit records embedded in its master; an independent file-by-file replay is not presently portable.",

&#x20;     "evidence\_needed": "The four frozen first reports, the fifth-agent audit report, their hashes and an artifact manifest."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-004",

&#x20;     "object": "Half-wavelength theorem regularity scope",

&#x20;     "status": "SCOPE\_AMBIGUITY",

&#x20;     "consequence": "The working manuscript explicitly supports at least a real-analytic connected-boundary class, while later project summaries sometimes state the theorem for the full C-infinity class.",

&#x20;     "evidence\_needed": "A line-by-line proof audit establishing the exact weakest boundary and topology hypotheses."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-005",

&#x20;     "object": "Half-wavelength theorem external status",

&#x20;     "status": "WORKING\_MANUSCRIPT\_ONLY",

&#x20;     "consequence": "No external publication metadata or peer-review report is available in the takeover evidence.",

&#x20;     "evidence\_needed": "Independent expert reports or a published/refereed version."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-006",

&#x20;     "object": "Symmetry-neutral PRE-N2 candidate",

&#x20;     "status": "NONE\_FIXED",

&#x20;     "consequence": "No exact accidental-doublet geometry is currently designated for the active atomic-membership test.",

&#x20;     "evidence\_needed": "A fully specified C-infinity or analytic strict-nested pair with a proved two-dimensional shell eigenspace and no nontrivial protecting representation."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-007",

&#x20;     "object": "Universal symmetry-neutral atomic separator",

&#x20;     "status": "UNPROVED",

&#x20;     "consequence": "The active route does not yet exclude the general symmetry-neutral PRE-N2 class.",

&#x20;     "evidence\_needed": "An explicit typed functional or quantitative lower bound that annihilates T\_+E\_k(Omega) and is nonzero on q\_(+,d), with all hypotheses proved."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-008",

&#x20;     "object": "Exact coefficient-one zero-membership construction",

&#x20;     "status": "ABSENT",

&#x20;     "consequence": "No terminal counterexample has been constructed.",

&#x20;     "evidence\_needed": "Two explicit admissible obstacles, the exact physical field, classical outgoing verification, both zero traces, connected exteriors and exact equality of complete complex far fields."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-009",

&#x20;     "object": "Formal verification",

&#x20;     "status": "ABSENT",

&#x20;     "consequence": "No Lean, Isabelle or equivalent kernel-checked formalization is claimed for the project-level theorem chain.",

&#x20;     "evidence\_needed": "Buildable formal sources, no placeholders and an axiom/dependency audit."

&#x20;   },

&#x20;   {

&#x20;     "gap\_id": "TG-010",

&#x20;     "object": "Repository materialization",

&#x20;     "status": "PENDING",

&#x20;     "consequence": "This takeover response supplies canonical file bodies, but no repository commit or hash manifest is created by the response itself.",

&#x20;     "evidence\_needed": "Write the seven files byte-for-byte, normalize line endings, compute hashes and commit them."

&#x20;   }

&#x20; ]

}

```



\## DEPENDENCY\_GRAPH.mmd



```mermaid

flowchart TD

&#x20;   T\["TERMINAL TARGET<br/>universal uniqueness OR exact counterexample"]:::open



&#x20;   FF\["Exact same full complex far-field column<br/>same k,d and coefficient-one plane wave"]:::assumption

&#x20;   REL\["Common total field in the<br/>common unbounded exterior"]:::proved

&#x20;   ACT\["Solid-hull active domains<br/>H\_0^1 Dirichlet eigenfields"]:::proved

&#x20;   M2\["Every active component has<br/>real/complex multiplicity at least 2"]:::proved



&#x20;   BR{"Multiplicity and geometry branch"}:::checkpoint

&#x20;   PRE\["Strict-nested PRE-N2<br/>dim\_C E\_k(Omega)=2<br/>no collision assumed"]:::checkpoint

&#x20;   HIGH\["Higher multiplicity or<br/>non-strict/non-nested active products"]:::deferred



&#x20;   P\["Cross-wall Poisson descent<br/>V\_+- = P\_+- V\_--"]:::proved

&#x20;   S\["Shell Schur theorem<br/>ker S\_Omega = T\_+ E\_k(Omega)"]:::proved

&#x20;   D\["Atomic detector<br/>delta\_CO1 = dist(q\_+,d,T\_+E\_k)"]:::proved



&#x20;   O\["OPEN-18.2<br/>symmetry-neutral membership<br/>q\_+,d in T\_+E\_k(Omega)?"]:::open



&#x20;   POS\["delta\_CO1 > 0<br/>the specified PRE-N2 pair is excluded"]:::checkpoint

&#x20;   ZERO\["delta\_CO1 = 0<br/>exact coefficient-one collision"]:::checkpoint



&#x20;   N2\["Collision-N2 compiler<br/>E=span\_C{U,conjugate U}<br/>Z={d}"]:::proved

&#x20;   RF{"Feature rank after membership"}:::checkpoint

&#x20;   R1\["rank J=1<br/>C A = exp(i beta) A"]:::proved

&#x20;   R2\["rank J=2<br/>Delta\_A > 0"]:::proved



&#x20;   CE\["TERMINAL COUNTEREXAMPLE<br/>after all admissibility checks"]:::open

&#x20;   UNI\["TERMINAL UNIQUENESS<br/>requires exclusion of every admissible branch"]:::open



&#x20;   W\["Half-wavelength scoped exclusion"]:::proved

&#x20;   SO2\["Nontrivial SO(2)\_d sectors excluded"]:::proved

&#x20;   SPH\["Concentric spherical pair and<br/>local neighborhood have positive margin"]:::proved



&#x20;   OS\["Outer-sphere PA0/Stokes route"]:::checkpoint

&#x20;   OSG\["Global paired-axis/cap/closed-surface decision"]:::deferred



&#x20;   FF --> REL

&#x20;   REL --> ACT

&#x20;   ACT --> M2

&#x20;   M2 --> BR



&#x20;   BR -->|"strict-nested multiplicity 2 branch"| PRE

&#x20;   BR -->|"other branches"| HIGH



&#x20;   PRE --> P

&#x20;   P --> S

&#x20;   S --> D

&#x20;   D --> O



&#x20;   O -->|"nonmembership proved"| POS

&#x20;   O -->|"zero membership constructed"| ZERO



&#x20;   ZERO --> N2

&#x20;   N2 --> RF

&#x20;   RF --> R1

&#x20;   RF --> R2

&#x20;   R1 --> CE

&#x20;   R2 --> CE



&#x20;   POS -->|"only after all PRE-N2 candidates are covered"| UNI

&#x20;   HIGH --> UNI



&#x20;   M2 --> W

&#x20;   W -->|"narrow directional width"| POS

&#x20;   PRE --> SO2

&#x20;   SO2 --> POS

&#x20;   PRE --> SPH

&#x20;   SPH --> POS



&#x20;   OS --> OSG

&#x20;   OSG -->|"exact admissible inner zero surface"| CE



&#x20;   CE --> T

&#x20;   UNI --> T



&#x20;   classDef proved fill:#d5f5e3,stroke:#1e8449,stroke-width:2px;

&#x20;   classDef open fill:#fadbd8,stroke:#922b21,stroke-width:3px;

&#x20;   classDef checkpoint fill:#fcf3cf,stroke:#9a7d0a,stroke-width:2px;

&#x20;   classDef deferred fill:#e8daef,stroke:#6c3483,stroke-width:2px;

&#x20;   classDef assumption fill:#d6eaf8,stroke:#21618c,stroke-width:2px;

```



\## HUMAN\_CONTROL\_PANEL.md



````markdown

\# Human Control Panel



\## 1. Problem in plain language



A single experiment is performed:



\- one positive frequency \\(k\\);

\- one incident direction \\(d\\);

\- one exact plane wave \\(e^{ikd\\cdot x}\\);

\- all observation directions;

\- the complete complex far field.



The question is whether that one far-field pattern determines every bounded

three-dimensional \\(C^\\infty\\) sound-soft obstacle with connected exterior.



The project has not proved that it does, and has not constructed two

different admissible obstacles for which it does not.



```text

TERMINAL\_STATUS = OPEN

CANONICAL\_ROUND = ROUND027

````



\---



\## 2. What is actually proved



\### General geometry



Equal far fields force the two physical fields to agree in their common

unbounded exterior.



Any genuine bounded discrepancy region carries a nonzero Dirichlet

eigenfield at \\(k^2\\). The real and imaginary parts are independent, so the

eigenvalue has multiplicity at least two.



The arbitrary geometry can be organized into finitely many active

eigendomains with simultaneous conormal matching.



A visible same-tangent ownership seam is excluded under its exact local

hypotheses.



A half-wavelength directional-width theorem is available in the exact

admissibility class of its working manuscript.



\### Strict nesting and multiplicity two



For an exact strict-nested collision with shell multiplicity two, the shell

eigenspace is generated by \\(U\\) and \\(\\overline U\\), the shell is connected,

and the only collision direction for that fixed pair is \\(d\\).



The generalized time-reversal channel necessarily contains a smooth tail.

It is not a second pure plane wave.



\### Current boundary-operator compiler



For a strict-nested pair, the shell Schur operator satisfies



$$

\\ker\\mathcal S\_\\Omega=T\_+E\_k(\\Omega).

$$



For the physical outer Neumann trace,



$$

\\mathcal S\_\\Omega q\_{+,d}

=

u\_{D\_-}|\_{\\Gamma\_+}.

$$



Therefore



$$

\\delta\_{\\rm CO1}

=

\\operatorname{dist}

\\bigl(q\_{+,d},T\_+E\_k(\\Omega)\\bigr)

$$



vanishes exactly when the pair is an exact coefficient-one collision.



This detector is defined before collision is assumed.



\---



\## 3. What is not proved



The project has not proved



$$

\\delta\_{\\rm CO1}>0

$$



for every symmetry-neutral PRE-N2 pair.



The project has not produced an exact symmetry-neutral pair with



$$

\\delta\_{\\rm CO1}=0.

$$



The rank-one/rank-two feature analysis does not decide this membership

question.



The following do not solve it:



\* positive radiation Gramian;

\* abstract unitarity or reciprocity;

\* a generalized Herglotz non-scattering channel;

\* two local nodal walls;

\* an arbitrary resonant boundary density;

\* a finite numerical residual;

\* the outer-sphere compact atlas alone.



\---



\## 4. The one active first arrow



```text

OPEN-18.2

```



Decide whether a symmetry-neutral strict-nested coefficient-one collision

with complex shell multiplicity exactly two exists.



In the active boundary formulation:



$$

q\_{+,d}\\in T\_+E\_k(\\Omega)\\ ?

$$



There is only one project-level first arrow. The outer-sphere Stokes problem

and other route-local blockers are not promoted to this status.



\---



\## 5. Why the next round matters



Multiplicity two is the minimal spectral configuration compatible with a

collision.



A positive result,



$$

q\_{+,d}\\in T\_+E\_k(\\Omega),

$$



together with an explicit admissible pair, would directly provide a terminal

counterexample.



A negative theorem covering every symmetry-neutral PRE-N2 candidate would

kill the minimal-multiplicity strict-nested branch and determine what higher

multiplicity or non-nested branch must be attacked next.



Merely reformulating the membership condition again is not progress.



\---



\## 6. Authorized next action



Work only with a rigorously specified symmetry-neutral PRE-N2 spectral

doublet:



$$

D\_-\\Subset D\_+,

\\qquad

\\dim\_{\\mathbb C}E\_k(\\Omega)=2,

$$



without assuming equal far fields.



Produce exactly one of:



1\. an explicit typed functional \\(\\Lambda\\) satisfying



&#x20;  $$

&#x20;  \\Lambda(T\_+E\_k(\\Omega))=0,

&#x20;  \\qquad

&#x20;  \\Lambda(q\_{+,d})\\ne0;

&#x20;  $$



2\. a quantitative lower bound



&#x20;  $$

&#x20;  \\delta\_{\\rm CO1}\\ge c>0

&#x20;  $$



&#x20;  on a precisely defined symmetry-neutral class;



3\. an exact construction with



&#x20;  $$

&#x20;  \\mathcal S\_\\Omega q\_{+,d}=0

&#x20;  $$



&#x20;  and all original coefficient-one scattering and obstacle requirements.



Only outcome 3 can directly activate the rank-one/rank-two collision

compiler.



\---



\## 7. Success conditions



\### Terminal uniqueness success



A closed proof for every admissible \\(D\_1,D\_2\\), not merely for PRE-N2,

strict nesting, analytic obstacles, or a neighborhood of a model pair.



\### Terminal counterexample success



Two explicit distinct admissible obstacles, with:



\* the same \\(k,d\\);

\* the exact incident field \\(e^{ikd\\cdot x}\\);

\* classical outgoing scattered field;

\* zero Dirichlet trace on each boundary;

\* connected exteriors;

\* exact equality of complete complex far fields.



\### Current-route positive success



An exact symmetry-neutral PRE-N2 pair satisfying



$$

q\_{+,d}\\in T\_+E\_k(\\Omega).

$$



\### Current-route negative success



A theorem proving



$$

q\_{+,d}\\notin T\_+E\_k(\\Omega)

$$



for the entire stated symmetry-neutral PRE-N2 class.



\---



\## 8. Route-killing conditions



A proposed separator route is killed if an exact PDE model satisfies all its

hypotheses but makes the proposed separator vanish.



A proposed coercivity route is killed if an exact shell model exhibits the

opposite sign or zero.



A proposed density route is killed if it proves only



$$

q\_{\\rm physical}

\\in

\\ker\\mathcal S\_\\Omega+\\ker V\_{++}

$$



rather than physical membership in \\(\\ker\\mathcal S\_\\Omega\\).



A numerical route is killed for promotion if it lacks:



\* a fixed exact candidate;

\* full continuous tails;

\* interval existence or exclusion;

\* geometry margins;

\* physical-field reconstruction;

\* exact coefficient-one data.



Killing one route does not prove the terminal conjecture false or true.



\---



\## 9. Operational controls



```text

PAIR = OFF

BIN = OFF UNTIL A FINITE CERTIFICATION PROBLEM EXISTS

DONGYUE = OFF UNTIL A FINITE CERTIFICATION PROBLEM EXISTS

NUMERICAL\_SEED\_SEARCH = FORBIDDEN

OUTER\_SPHERE\_REOPEN = FORBIDDEN AS MAIN ROUTE

FEATURE\_RANK\_FORK = GATED AFTER MEMBERSHIP

```



Chat summaries may locate files but may not promote claims.



\---



\## 10. Control flow



```mermaid

flowchart TD

&#x20;   A\["Choose a precise symmetry-neutral PRE-N2 pair or class"] --> B\["Prove dim\_C E\_k(Omega)=2 without assuming collision"]

&#x20;   B --> C\["Construct T\_+E\_k(Omega)=ker S\_Omega"]

&#x20;   C --> D\["Compute or estimate delta\_CO1"]



&#x20;   D --> E{"Certified decision?"}

&#x20;   E -->|"delta\_CO1 > 0"| F\["Exclude the specified pair/class"]

&#x20;   E -->|"delta\_CO1 = 0"| G\["Exact coefficient-one collision"]

&#x20;   E -->|"no"| H\["CHECKPOINT only"]



&#x20;   G --> I\["Apply collision-N2 compiler"]

&#x20;   I --> J{"feature rank"}

&#x20;   J -->|"1"| K\["fixed-phase real extension branch"]

&#x20;   J -->|"2"| L\["positive feature-defect branch"]



&#x20;   K --> M\["Verify full admissible counterexample"]

&#x20;   L --> M



&#x20;   F --> N\["Decide next uncovered multiplicity/geometry branch"]

&#x20;   M --> O\["TERMINAL\_COUNTEREXAMPLE"]

```



````



\## TAKEOVER\_AUDIT.md



```markdown

\# Takeover Audit



```text

AUDIT\_ID = TAKEOVER-001

AUDIT\_SCOPE = ACTUALLY\_AVAILABLE\_PROJECT FILES

MATHEMATICS\_ADVANCED = false

CANONICAL\_ROUND = ROUND027

TERMINAL\_STATUS = THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE

FIRST\_OPEN\_ARROW = OPEN-18.2

````



\---



\## 1. Evidence rule



Chat memory and conversation summaries were treated only as search indices.



No claim was promoted because:



\* a prior assistant sounded confident;

\* several agents agreed;

\* a summary said a file had been saved;

\* a hash was quoted without the corresponding file;

\* a numerical computation was described without its certificate.



The canonical state uses only actual files located in the available project

library.



\---



\## 2. Primary authority selection



\### 2.1 Terminal charter



Available source:



```text

PROJECT\_CHARTER\_single\_far\_field\_R000.md

```



Its terminal target, admissible class, forbidden substitutions, and evidence

policy were carried into `PROJECT\_CHARTER.md`.



The requested canonical filename did not previously exist under that exact

name. This takeover creates the canonical body but does not claim a

repository commit.



\### 2.2 Latest mathematical round



The latest actually available complete round pair is:



```text

ROUND027\_CROSS\_WALL\_POISSON\_SCHUR\_ATOMIC\_SEPARATOR\_MASTER.md

ROUND027\_STATE.json

```



Therefore `canonical\_round=ROUND027`.



The immediately preceding chat message mentioning only ROUND026 is not used

to roll the project state backwards.



\### 2.3 Project first arrow



Available sources consistently preserve:



```text

ROUND013 equation (18.2-UNDECIDED)

```



as the unique project-level first open arrow.



No route-local analytic blocker is permitted to replace it.



\---



\## 3. Material inconsistency ledger



\### TKO-001 — ROUND026 versus ROUND027 current state



\*\*Prior-summary inconsistency:\*\* the visible conversation stopped at a

ROUND026 handoff, while actual project files contain a completed ROUND027

master and state.



\*\*Decision:\*\* use ROUND027 because its files are actually available.



\*\*Effect:\*\* the active gate is PRE-N2 atomic trace membership, not the older

double-real-range wording.



\---



\### TKO-002 — full collision-N2 used as a collision detector



\*\*Rejected setup:\*\*



$$

E\_k(\\Omega)

=

\\operatorname{span}\_{\\mathbb C}\\{U,\\overline U\\}

$$



was assumed before testing whether \\(U\\) is a collision field.



Under that assumption,



$$

q\_{+,d}=T\_+U\\in T\_+E\_k(\\Omega)

$$



is already true.



\*\*Repair:\*\* define the detector on PRE-N2:



$$

D\_-\\Subset D\_+,

\\qquad

\\dim\_{\\mathbb C}E\_k(\\Omega)=2,

$$



without assuming a collision.



\*\*Status:\*\* repaired in ROUND027.



\---



\### TKO-003 — feature-rank timing



\*\*Revoked claim:\*\* PRE-N2 feature rank must be one or two.



\*\*Correct scope:\*\* rank one or two is a collision-N2 conclusion after the

coefficient-one membership gate. Before membership, rank zero is possible.



\---



\### TKO-004 — ill-typed transported feature



\*\*Revoked expression:\*\*



$$

J\\circ T\_+.

$$



The domains do not match.



\*\*Correct expression:\*\*



$$

J\\circ(T\_+|\_{E\_k})^{-1}

=

\\mathcal A\_+|\_{\\ker\\mathcal S\_\\Omega}.

$$



\---



\### TKO-005 — ROUND027 F0 pairing



\*\*First literal false line:\*\* the original F0 quadratic form placed the

Sobolev pairing in the wrong order and did not type

\\(\\operatorname{Im}\\Lambda\_+^+\\).



\*\*Correct identity:\*\*



$$

{}\_{H^{-1/2}}

\\left\\langle

\\operatorname{Im}\_H\\Lambda\_+^+h,h

\\right\\rangle\_{H^{1/2}}

=

k\\|G\_+h\\|\_{L^2(\\mathbb S^2)}^2.

$$



\*\*Status:\*\* repaired before final ROUND027 promotion.



\---



\### TKO-006 — unconditional \\(V\_{--}^{-1}\\)



\*\*Revoked claim:\*\* the cross-wall Poisson map may be represented by an

unconditional inverse of \\(V\_{--}\\).



At an inner Dirichlet resonance, this inverse does not exist.



\*\*Correct statement:\*\*



$$

P\_{+-}(V\_{--}\\rho)=V\_{+-}\\rho

$$



is a quotient formula on \\(\\operatorname{Ran}V\_{--}\\), and is well defined

because



$$

\\ker V\_{--}\\subset\\ker V\_{+-}.

$$



\---



\### TKO-007 — fixed-\\(k\\) kernel-dimension stability



\*\*Revoked claim:\*\* \\(\\dim\\ker\\mathcal S\_\\Omega\\) is stable under arbitrary

smooth wall perturbation at fixed \\(k\\).



\*\*Correct statement:\*\* ellipticity and Fredholm index are stable; the

per-geometry trace isomorphism is valid. The fixed-\\(k\\) kernel dimension may

change at spectral crossings.



\---



\### TKO-008 — positive radiation Gramian as atomic separator



\*\*Revoked implication:\*\*



$$

\\mathcal R\_\\Gamma(q)>0

\\Longrightarrow

\\delta\_{\\rm CO1}>0.

$$



The two objects answer different questions:



\* the radiation Gramian classifies the feature rank after collision;

\* \\(\\delta\_{\\rm CO1}\\) tests physical coefficient-one membership before

&#x20; collision.



No general implication was proved.



\---



\### TKO-009 — physical density versus density coset



At an outer single-layer resonance,



$$

p\_+\\in V\_{++}\\ker\\mathcal S\_\\Omega

$$



does not imply that an arbitrary realizing density is the physical Neumann

trace.



The legal conclusion is only



$$

q\_{\\rm physical}

\\in

\\ker\\mathcal S\_\\Omega+\\ker V\_{++}.

$$



The specialized coefficient-one membership remains open.



\---



\### TKO-010 — \\(t\_\*\\) model



The exact \\(t\_\*\\) shell model refutes an arbitrary-density compiler.



Its datum is not the prescribed plane-wave trace, so it is not a

coefficient-one scattering counterexample.



\*\*Status:\*\* terminal promotion revoked.



\---



\### TKO-011 — ROUND026 factor two



\*\*Revoked formula:\*\*



$$

b\_j=\\partial\_{\\nu\_j}\\Phi\_R.

$$



\*\*Correct formula:\*\*



$$

\\partial\_{\\nu\_j}\\Phi\_R=2b\_j.

$$



\---



\### TKO-012 — diagonal real range versus cross-wall self-consistency



The inner equation



$$

V\_{--}a\_-

=

e^{i\\beta/2}p\_d|\_{\\Gamma\_-}

$$



does not imply



$$

V\_{+-}a\_-

=

e^{i\\beta/2}p\_d|\_{\\Gamma\_+}.

$$



The second equation is the coefficient-one cross-wall condition. It is not

a tunable phase equation, because representative ambiguity lies in

\\(\\ker V\_{--}\\subset\\ker V\_{+-}\\).



\---



\### TKO-013 — abstract rank-collapse promotion



The implication



$$

\\text{unitarity + reciprocity + time reversal}

\\Longrightarrow

|\\langle A,CA\\rangle|=\\|A\\|^2

$$



is false.



ROUND025 contains an exact finite-dimensional symmetric-unitary model with



$$

\\Delta\_A>0.

$$



The model is not an obstacle counterexample; it only kills the abstract

proof route.



\---



\### TKO-014 — generalized incidence substituted for the plane wave



The heat-kernel Herglotz construction gives exact nested nodal surfaces for

a generalized incident field.



It does not supply the required incidence



$$

e^{ikd\\cdot x}.

$$



Its \\(s\\uparrow1\\) endpoint lacks the required compactness, and the

atom-plus-tail field of ROUND026 is not the physical coefficient-one field.



\*\*Status:\*\* generalized-incidence terminal promotion revoked.



\---



\### TKO-015 — exterior CFIE evaluated inside



The interior trace of the same exterior combined-field layer potential has

a nonzero density jump and does not retain the sound-soft zero trace of the

punctured-ball outgoing modal continuation.



\*\*Status:\*\* exact substitution refuted.



\---



\### TKO-016 — finite jet as cap certificate



The conditions



$$

J\_{\\rm axis}=0

$$



or finitely many real Taylor coefficients do not prove a real analytic cap.



Exact local Helmholtz countermodels show that the first nonreal coefficient

may occur arbitrarily late.



A positive cap requires an all-orders real branch or an exact real analytic

linear factor.



\---



\### TKO-017 — W3 obstruction promoted to physical nonexistence



The spherical ambient high-mode directions used in the W3 calculation were

not actual collision tangents.



Therefore failure of the proposed tame regularity transfer does not imply

that a coefficient-one collision does not exist.



\*\*Status:\*\* universal physical-transfer rule refuted.



\---



\### TKO-018 — half-wavelength theorem scope



The working manuscript states the theorem for its class of “admissible”

obstacles and explicitly says that this may be taken to mean bounded

real-analytic domains with connected boundary and connected exterior.



Later summaries sometimes state it directly for all terminal \\(C^\\infty\\)

obstacles.



\*\*Decision:\*\* retain the conservative manuscript scope.



\*\*Evidence needed for broader use:\*\* a complete regularity audit showing that

every step, including boundary continuation and zero-extension, holds for

the exact terminal class, including any permitted multiple components.



\---



\### TKO-019 — ROUND018 evidence



The standalone file



```text

ROUND018\_ASSIMILATED\_PAIR\_CORE\_AUDITED\_CN.md

```



is actually available.



It directly records the central compact theorem and its internal

certificate-core re-audit.



\*\*Decision:\*\* promote the compact theorem in its exact domain.



The separate core ZIP reported by SHA-256 was not independently located in

the takeover search. Hence a fresh external replay remains less portable

than the master itself.



\---



\### TKO-020 — ROUND019 finite-radius evidence



The standalone file



```text

ROUND019\_FINITE\_RADIUS\_PA0\_MASTER\_CN.md

```



is actually available.



Its positive boundary-strip theorem is retained in its exact finite-radius

scope.



The origin strip and global PA0 remain open.



\---



\### TKO-021 — PAIR019 final-master and replay gap



The file



```text

PAIR019\_FINAL\_MASTER.md

```



is absent.



The assimilated audit states that only five of the 46 replay-manifest

payloads were available and 41 were missing.



The following historical statements are therefore not canonical evidence:



\* `46/46 replay PASS`;

\* postfreeze `RETHLAS\_LOCAL\_323=correct` lineage;

\* `RESUM019\_\*=3/REGGE019\_\*=0` directory facts;

\* existence of the four unresolved-status payload files.



The scoped identities independently reconstructed in the assimilated master

remain checkpoints.



\---



\### TKO-022 — route-local Stokes blocker versus project arrow



`PAIR019\_STOKES\_DOUBLING` is the first local analytic blocker of the

PAIR019 outer-sphere route.



It is not the project-level first open arrow and cannot replace

`OPEN-18.2`.



\---



\### TKO-023 — chat claims that artifacts were saved



Statements such as “all files are in Library” or “two audits passed” were

not accepted unless the corresponding file was located.



Where only an assimilated master was available, the audit status is recorded

as embedded rather than as a standalone replay package.



\---



\### TKO-024 — terminal status



No available file contains:



\* a proof of universal uniqueness for the terminal obstacle class; or

\* two distinct admissible obstacles forming an exact coefficient-one

&#x20; counterexample.



Any prior language suggesting that the terminal problem was essentially

solved is revoked.



\---



\## 4. Missing evidence inventory



| Gap                                  | Present evidence                               | Missing evidence                                            | Consequence                                             |

| ------------------------------------ | ---------------------------------------------- | ----------------------------------------------------------- | ------------------------------------------------------- |

| PAIR019 final package                | assimilated master and five supplied artifacts | `PAIR019\_FINAL\_MASTER.md` and 41 replay payloads            | no complete PAIR019 replay                              |

| ROUND027 portable replay             | final master and state                         | standalone four author reports, fifth-agent audit, manifest | audit is embedded rather than file-separated            |

| ROUND018 machine portability         | assimilated master                             | separately located core ZIP and full registry workspace     | theorem retained; independent replay not fully portable |

| half-wavelength exact terminal scope | working manuscript                             | exact weakest-regularity audit                              | use conservative scoped class                           |

| half-wavelength external status      | working manuscript                             | expert or peer-review record                                | no external-certification claim                         |

| active PRE-N2 target                 | abstract compiler                              | fixed exact symmetry-neutral accidental doublet             | no candidate-specific attack yet                        |

| atomic separator                     | scoped SO(2) and spherical cases               | general symmetry-neutral separator                          | `OPEN-18.2` remains open                                |

| exact collision                      | none                                           | exact zero-membership pair                                  | no counterexample                                       |

| formal proof                         | none                                           | buildable formalization and axiom audit                     | no formal-verification claim                            |

| repository persistence               | seven response blocks                          | hashes, manifest and git commit                             | package not yet byte-frozen                             |



\---



\## 5. Evidence required to reinstate revoked claims



\### 5.1 Broader half-wavelength theorem



Required:



1\. exact obstacle class;

2\. proof of every trace and zero-extension step for that class;

3\. treatment of multiple boundary components;

4\. independent hostile audit.



\### 5.2 Full PAIR019 replay



Required:



1\. `PAIR019\_FINAL\_MASTER.md`;

2\. all 41 missing payloads;

3\. exact bytes and SHA-256 values;

4\. environment record;

5\. fresh replay output;

6\. two independent audits of the replayed theorem chain.



\### 5.3 ROUND027 independent portability



Required:



1\. the four frozen first-agent reports;

2\. the fifth-agent two-pass audit;

3\. exact hashes;

4\. an artifact manifest;

5\. confirmation that the final master contains all accepted repairs.



\### 5.4 General symmetry-neutral exclusion



Required:



$$

\\Lambda(T\_+E\_k(\\Omega))=0,

\\qquad

\\Lambda(q\_{+,d})\\ne0,

$$



or



$$

\\delta\_{\\rm CO1}\\ge c>0,

$$



with:



\* a precisely quantified symmetry-neutral class;

\* no collision assumed in advance;

\* complete Sobolev typing;

\* no abstract Hahn–Banach separator;

\* no replacement of the physical trace by an arbitrary density;

\* a countermodel audit.



\### 5.5 Terminal counterexample



Required:



1\. explicit \\(k,d,D\_-,D\_+\\);

2\. \\(D\_\\pm\\) bounded and \\(C^\\infty\\) or analytic;

3\. connected exteriors;

4\. exact coefficient-one physical field;

5\. classical outgoing scattered part;

6\. zero trace on both boundaries;

7\. exact complete complex far-field equality;

8\. no hidden source or continuation singularity in either physical exterior;

9\. closed independent audit.



\### 5.6 Terminal uniqueness



Required:



1\. coverage of every admissible pair, not only strict nesting or N2;

2\. closure of higher multiplicity and non-nested active products;

3\. no generic, size, symmetry, or analyticity restriction unless removed;

4\. a closed dependency graph from far-field equality to \\(D\_1=D\_2\\);

5\. independent expert review.



\---



\## 6. Final takeover decision



```text

CANONICAL\_ROUND = ROUND027



TERMINAL\_STATUS =

THEORY\_CHECKPOINT\_NOT\_GOAL\_COMPLETE



FIRST\_OPEN\_ARROW =

OPEN-18.2



ACTIVE\_ROUTE =

SYMMETRY\_NEUTRAL\_PRE\_N2\_ATOMIC\_TRACE\_MEMBERSHIP



NEXT\_ALLOWED\_ACTION =

PROVE A POSITIVE ATOMIC MARGIN OR EXACT ZERO MEMBERSHIP FOR

q\_(+,d) IN T\_+ E\_k(Omega)



PAIR\_REQUIRED = false



TERMINAL\_UNIQUENESS = NOT\_PROVED



TERMINAL\_COUNTEREXAMPLE = NOT\_CONSTRUCTED

```



```

```



