# Project Charter



## Project



`3D Smooth Sound-Soft Obstacle Single-Far-Field Uniqueness`



## Terminal target



Fix



\\\[

k>0,\\qquad d\\in\\mathbb S^2.

\\]



An admissible obstacle is a bounded open set



\\\[

D\\subset\\mathbb R^3

\\]



with \\(C^\\infty\\) boundary and connected exterior



\\\[

G\_D:=\\mathbb R^3\\setminus\\overline D.

\\]



The prescribed incident field is the exact coefficient-one plane wave



\\\[

u^i(x)=e^{ikx\\cdot d}.

\\]



For each admissible obstacle \\(D\\), let



\\\[

u\_D=u^i+u\_D^s

\\]



be the unique radiating solution of



\\\[

(\\Delta+k^2)u\_D^s=0

\\qquad\\text{in }G\_D,

\\]



\\\[

u\_D=0

\\qquad\\text{on }\\partial D,

\\]



together with the Sommerfeld radiation condition. Denote its complete

complex far-field pattern by



\\\[

u\_D^\\infty(\\widehat x;d,k),

\\qquad \\widehat x\\in\\mathbb S^2.

\\]



Resolve exactly one of the following two alternatives.



### A — Uniqueness theorem



Prove that for every pair of admissible obstacles \\(D\_1,D\_2\\),



\\\[

u\_{D\_1}^\\infty(\\widehat x;d,k)

=

u\_{D\_2}^\\infty(\\widehat x;d,k)

\\quad

\\text{for every }\\widehat x\\in\\mathbb S^2

\\]



implies



\\\[

D\_1=D\_2.

\\]



### B — Exact counterexample



Construct two distinct admissible obstacles



\\\[

D\_1\\neq D\_2

\\]



for the same fixed \\(k\\), the same fixed \\(d\\), and the same

coefficient-one plane wave, such that



\\\[

u\_{D\_1}^\\infty(\\widehat x;d,k)

=

u\_{D\_2}^\\infty(\\widehat x;d,k)

\\quad

\\text{for every }\\widehat x\\in\\mathbb S^2.

\\]



## Allowed terminal outcomes



\- \*\*A — Proof:\*\* a complete proof under exactly the hypotheses above.

\- \*\*B — Counterexample:\*\* an exact construction satisfying every hypothesis above.

\- \*\*C — Scoped checkpoint:\*\* allowed as an internal project state, but not a terminal solution.



## Frozen notation and hypotheses



| Object | Exact definition | May change? |

|---|---|---|

| Dimension | \\(\\mathbb R^3\\) | No |

| Wavenumber | One fixed \\(k>0\\) | No |

| Incident direction | One fixed \\(d\\in\\mathbb S^2\\) | No |

| Incident field | \\(u^i(x)=e^{ikx\\cdot d}\\) with coefficient exactly \\(1\\) | No |

| Boundary condition | Sound-soft: \\(u\_D=0\\) on \\(\\partial D\\) | No |

| Obstacle class | Bounded open sets with \\(C^\\infty\\) boundary and connected exterior | No |

| Measured data | Complete complex far-field for every observation direction | No |

| Number of incidences | Exactly one incident plane wave | No |



## Forbidden substitutions



The following do not solve the terminal problem:



1\. Replacing the prescribed plane wave by a Herglotz wave, standing wave,

&#x20;  point source, Gaussian beam, or complex linear combination of incidences.



2\. Changing the coefficient, phase, direction \\(d\\), or wavenumber \\(k\\)

&#x20;  between the two obstacles.



3\. Using several incident directions, several frequencies, near-field data,

&#x20;  boundary Cauchy data, or additional measurements.



4\. Replacing equality of the complete complex far-field by approximate

&#x20;  equality, small residuals, matching finitely many modes, or matching

&#x20;  phaseless data.



5\. Proving only local, generic, perturbative, convex, star-shaped,

&#x20;  real-analytic, symmetric, or finite-dimensional uniqueness and presenting

&#x20;  it as the stated global \\(C^\\infty\\) theorem.



6\. Constructing two nodal surfaces for an auxiliary incident field rather

&#x20;  than for the exact coefficient-one plane wave.



7\. Treating floating-point evidence, a finite grid, or an unvalidated

&#x20;  numerical root as an exact counterexample.



8\. Promoting a statement whose hypotheses, quantifiers, dependency chain,

&#x20;  or source theorem have not been explicitly checked.



## Evidence policy



| Claim type | Minimum admissible evidence |

|---|---|

| Literature theorem | Primary source, exact theorem statement, exact hypotheses, and explicit instantiation |

| Analytic lemma | Complete derivation with every nontrivial implication identified |

| Symbolic identity | Derivation and an independent symbolic check whenever feasible |

| Numerical root | Reproducible source code, raw output, and a rigorous enclosure when exact existence is claimed |

| Root exclusion | Complete parameter cover, rigorous error bounds, and validated tails |

| Formal result | Build log, no placeholder proofs, and an axiom audit |

| Promoted project theorem | Closed dependency chain and fresh nonauthor hostile audit |

| Terminal solution | Complete manuscript-level proof or exact certified counterexample, followed by expert review |



## Promotion rule



A claim \\(C\\) may enter the canonical state only if



\\\[

\\operatorname{Promote}(C)=1

\\]



after all of the following are verified:



\\\[

\\begin{aligned}

T(C)\&=\\text{the statement matches its claimed scope},\\\\

H(C)\&=\\text{all hypotheses and quantifiers are preserved},\\\\

D(C)\&=\\text{the dependency chain is closed},\\\\

E(C)\&=\\text{the cited or executable evidence exists},\\\\

A(C)\&=\\text{an independent hostile audit passes}.

\\end{aligned}

\\]



Agreement between language models is not evidence.



Chat history is not proof authority.



## Novelty policy



No novelty claim may be made until a dedicated primary-literature

subsumption audit has checked whether an existing theorem already implies

the exact scoped claim.



## Canonical-state authority



The authoritative project state consists only of:



1\. `control/PROJECT\_CHARTER.md`;

2\. `control/CANONICAL\_STATE.md`;

3\. `control/CLAIM\_LEDGER.csv`;

4\. `control/workflow.json`;

5\. actual proof, computation, certificate, and audit artifacts tracked by Git.



A chat summary may help locate evidence, but cannot replace it.
