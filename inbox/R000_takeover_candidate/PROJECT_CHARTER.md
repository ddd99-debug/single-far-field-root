# Project Charter



## 1. Project



`3D Smooth Sound-Soft Obstacle Single-Far-Field Uniqueness`



This charter freezes the terminal mathematical problem. It does not promote

any theorem and does not incorporate chat summaries as proof evidence.



\---



## 2. Ambient dimension and admissible obstacles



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

X_D:=\\mathbb R^3\\setminus\\overline D

\\]



is connected.



No connected-boundary, convexity, star-shapedness, analyticity, symmetry,

nesting, smallness, or finite-parameter assumption is part of the terminal

class.



A real-analytic obstacle is admissible only because it is a subclass of the

frozen \\(C^\\infty\\) class.



\---



## 3. Direct scattering problem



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

u_D=u^i+u_D^s

\\]



be the unique radiating total field satisfying



\\\[

(\\Delta+k^2)u_D=0

\\qquad\\text{in }X_D,

\\]



\\\[

u_D=0

\\qquad\\text{on }\\partial D,

\\]



and the Sommerfeld radiation condition



\\\[

\\lim_{r\\to\\infty}

r\\bigl(\\partial_r u_D^s-iku_D^s\\bigr)=0

\\]



uniformly in \\(\\widehat x=x/|x|\\).



The complete complex far-field pattern is defined by



\\\[

u_D^s(x)

=

\\frac{e^{ik|x|}}{|x|}

\\left(

u_D^\\infty(\\widehat x;d,k)+O(|x|^{-1})

\\right),

\\qquad |x|\\to\\infty,

\\]



for every observation direction



\\\[

\\widehat x\\in\\mathbb S^2.

\\]



Only exact equality of these complex-valued functions is relevant.



\---



## 4. Terminal conjecture



### 4.1 Universal uniqueness statement



The terminal uniqueness conjecture is



\\\[

\\boxed{

\\begin{aligned}

\&\\forall k>0\\ \\forall d\\in\\mathbb S^2\\

\\forall D_1,D_2\\in\\mathfrak A,\\\\

\&\\left\[

u_{D_1}^\\infty(\\widehat x;d,k)

=

u_{D_2}^\\infty(\\widehat x;d,k)

\\quad

\\forall\\widehat x\\in\\mathbb S^2

\\right]

\\Longrightarrow

D_1=D_2.

\\end{aligned}}

\\tag{T-U}

\\]



The words “fix \\(k,d\\)” mean that the same \\(k\\) and the same \\(d\\) are used

for both obstacles. The theorem sought is universal in those fixed

parameters.



### 4.2 Exact refutation statement



A terminal refutation consists of proving



\\\[

\\boxed{

\\begin{aligned}

\\exists\\,k>0,\\ \\exists\\,d\\in\\mathbb S^2,\\ 

\\exists\\,D_1,D_2\\in\\mathfrak A:\\quad

\&D_1\\ne D_2,\\\\

u_{D_1}^\\infty(\\widehat x;d,k)

=

u_{D_2}^\\infty(\\widehat x;d,k)

\\quad

\&\\forall\\widehat x\\in\\mathbb S^2.

\\end{aligned}}

\\tag{T-C}

\\]



The two obstacles must use the same exact coefficient-one incident field.

A single valid instance refutes the universal conjecture.



\---



## 5. Allowed outcomes



Exactly the following outcome classes are recognized.



### `TERMINAL_UNIQUENESS`



A complete proof of `(T-U)` under exactly the frozen hypotheses.



### `TERMINAL_COUNTEREXAMPLE`



A complete construction satisfying `(T-C)`, including all PDE, radiation,

regularity, connected-exterior, geometry, and exact far-field requirements.



### `THEORY_CHECKPOINT_NOT_GOAL_COMPLETE`



A scoped theorem, reduction, obstruction, local classification, validated

computation, or exact route failure. Such a result may enter the claim ledger

but does not resolve the terminal problem.



A statement is not terminal merely because it is difficult, new, audited, or

computer-assisted.



\---



## 6. Frozen notation



### 6.1 General geometry



\\\[

X_D=\\mathbb R^3\\setminus\\overline D.

\\]



For two obstacles,



\\\[

G_\\infty

=

\\operatorname{unb.comp}

\\bigl(X_{D_1}\\cap X_{D_2}\\bigr)

\\]



denotes the common unbounded exterior component.



### 6.2 Strictly nested geometry



When a route assumes



\\\[

D_-\\Subset D_+,

\\]



write



\\\[

\\Gamma_\\pm=\\partial D_\\pm,

\\qquad

\\Omega=D_+\\setminus\\overline{D_-}.

\\]



The obstacle normals \\(\\nu_\\pm\\) point from \\(D_\\pm\\) into their physical

exteriors. The shell outward normal equals



\\\[

\-\\nu_-\\quad\\text{on }\\Gamma_-,

\\qquad

+\\nu_+\\quad\\text{on }\\Gamma_+.

\\]



The shell eigenspace is



\\\[

E_k(\\Omega)

=

\\left\\{

\\phi\\in H_0^1(\\Omega):

(-\\Delta-k^2)\\phi=0

\\text{ in }\\mathcal D'(\\Omega)

\\right\\}.

\\]



### 6.3 Boundary integral notation



The outgoing fundamental solution is



\\\[

\\Phi_k^+(x,y)=\\frac{e^{ik|x-y|}}{4\\pi|x-y|}.

\\]



For \\(\\beta\\in\\{-,+\\}\\),



\\\[

S_\\beta\\rho(x)

=

\\int_{\\Gamma_\\beta}

\\Phi_k^+(x,y)\\rho(y)\\,dS_y.

\\]



For \\(\\alpha,\\beta\\in\\{-,+\\}\\),



\\\[

V_{\\alpha\\beta}

=

\\gamma_{\\Gamma_\\alpha}S_\\beta.

\\]



The cross-wall exterior Poisson operator is



\\\[

P_{+-}:

H^{1/2}(\\Gamma_-)\\longrightarrow C^\\infty(\\Gamma_+).

\\]



The shell Schur operator is



\\\[

\\mathcal S_\\Omega

=

V_{++}-P_{+-}V_{-+}.

\\]



The outer physical coefficient-one Neumann trace is



\\\[

q_{+,d}

=

\\partial_{\\nu_+}u_{D_+}(\\cdot,d;k)

\\big|_{\\Gamma_+}.

\\]



### 6.4 PRE-N2 and collision-N2



`PRE-N2` means only



\\\[

D_-\\Subset D_+,

\\qquad

\\dim_{\\mathbb C}E_k(\\Omega)=2.

\\]



It does not assume equal far fields or a common physical total field.



`collision-N2` additionally assumes an exact coefficient-one collision.

Only then may one use



\\\[

E_k(\\Omega)

=

\\operatorname{span}_{\\mathbb C}\\{U,\\overline U\\}.

\\]



The coefficient-one atomic distance is



\\\[

\\delta_{\\rm CO1}

=

\\operatorname{dist}_{L^2(\\Gamma_+)}

\\bigl(q_{+,d},T_+E_k(\\Omega)\\bigr),

\\]



where



\\\[

T_+\\phi=\\partial_{\\nu_+}\\phi|_{\\Gamma_+}.

\\]



### 6.5 Far-field feature notation



For a fixed collision far-field column \\(A\\), define



\\\[

(Cf)(\\theta)=\\overline{f(-\\theta)}.

\\]



The feature defect is



\\\[

\\Delta_A

=

\\|A\\|_{L^2(\\mathbb S^2)}^4

\-

|\\langle A,CA\\rangle|^2.

\\]



These objects classify a collision only after the coefficient-one membership

gate has been passed.



### 6.6 Width



For a bounded set \\(K\\),



\\\[

W_d(K)

=

\\sup_{x\\in K}d\\cdot x-\\inf_{x\\in K}d\\cdot x.

\\]



\---



## 7. Forbidden substitutions and scope changes



The following do not resolve the terminal problem unless a complete theorem

returns them to `(T-U)` or `(T-C)`.



1. Replacing \\(e^{ikd\\cdot x}\\) by a Herglotz wave, standing wave, point

   source, CGO field, finite plane-wave sum, or generalized distributional

   incidence.



2. Replacing the coefficient-one incidence by an arbitrary scalar or phase

   without proving an exact invariance of the original comparison.



3. Using more than one incident direction, more than one wavenumber,

   near-field data, Cauchy data, active boundary data, or the full scattering

   operator.



4. Replacing complete complex data by phaseless, partial-aperture, averaged,

   noisy, approximate, asymptotic, or finite-sample data.



5. Presenting uniqueness for analytic, convex, star-shaped, polyhedral,

   small, nested, symmetric, generic, or finite-dimensional obstacles as the

   full \\(C^\\infty\\) theorem.



6. Presenting a counterexample with a nonsmooth boundary, disconnected

   exterior, source term, penetrable medium, impedance condition, or

   sound-hard condition as a terminal counterexample.



7. Treating a floating residual, finite grid, finite truncation, unvalidated

   continuation, or candidate root as exact existence or nonexistence.



8. Treating two axis points, a finite jet, a local cap, a meridian arc, a

   local nodal germ, or an approximate closed surface as a valid obstacle.



9. Evaluating an exterior CFIE layer potential on the interior side and

   identifying it with the punctured-domain outgoing analytic continuation

   without a separate proof.



10. Treating a real or generalized non-scattering auxiliary field as the

    physical coefficient-one total field.



11. Using full collision-N2 assumptions to define a supposedly noncircular

    collision detector.



12. Applying the rank-one/rank-two feature fork before coefficient-one

    membership has been established.



13. Replacing a physical Neumann trace by an arbitrary member of a

    single-layer-density coset.



14. Enlarging or suppressing the hypotheses of a cited theorem, including

    regularity, connectedness, spectral multiplicity, or parameter ranges.



15. Renaming an equivalent restatement of the terminal problem as a new

    proved reduction.



\---



## 8. Evidence and promotion policy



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



## 9. Canonical authority order



1. `PROJECT_CHARTER.md`;

2. `CANONICAL_STATE.md`;

3. `CLAIM_LEDGER.csv`;

4. `workflow.json`;

5. actually available round masters and their actual certificates;

6. chat history only as an index to material requiring verification.



Later prose does not silently override an earlier scoped theorem. Any change

requires an explicit ledger row marked `PROMOTED`, `REFUTED`, `REVOKED`, or

`SUPERSEDED`.
