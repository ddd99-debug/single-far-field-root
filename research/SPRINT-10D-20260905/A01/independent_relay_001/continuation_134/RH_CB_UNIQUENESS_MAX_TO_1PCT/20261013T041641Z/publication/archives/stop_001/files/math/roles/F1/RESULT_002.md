# F1 author continuation result 002

Terminal verdict: CHECKPOINT

Same J-U001; requested gpt-6-astra / ultra; backend/effective configuration
UNKNOWN. Independent AUTHOR, no descendants. FRESH_NOT_SUBMITTED;
NOT_FORMALIZED. N/X/CB/SC remain OPEN.

## Concrete mixed-generator outcome

For transverse T=a.grad and axial R=(d cross x).grad, write c=d cross a.
On each ACTUAL whole wall set alpha=a.nu, beta=(d cross x).nu,
t=a-alpha nu, r=(d cross x)-beta nu, and
J=Im(conjugate(q)grad_Gamma q). The full mixed Green form is

    H_Gamma(TU,RU)=Xi/2-i Pi_c/4,
    Xi=integral (alpha r+beta t).J,
    Pi_c=integral (c.nu)|q|^2.

Both are determined by the same original full F, with exact FF4 constants
in DERIVATION_006_MIXED_GENERATOR_FIRST.md.
The second-order word identity is

    H_Gamma(U,TRU)=-H_Gamma(TU,RU).

Curvature and amplitude-derivative terms cancel by closed-wall integration;
the phase-current moment Xi remains. The commutator part is only force:

    H_Gamma(U,(TR-RT)U)=i Pi_c/2.

For the Green form BETWEEN TRU and RTU, complete second-normal/tangential
source jets are given in DERIVATION_008_SECOND_WORD_GREEN_FORM.md.
The commutator norm combination reduces exactly to the already available
transverse translation radiation form. The other entries retain the
explicit jets; no moment recovery is asserted.

## Connection to the SAME C1 obstruction

C1 requires control of G=integral A and ultimately its nonlinear pressure
B_C1(y)=-4pi rho(y)-2 integral A(x):K(x-y)dx.
Xi is a weighted phase-current moment, not the symmetric pressure moment

    M_il=integral x_l dm_i=-2 G_il.

A direct symmetric affine multiplier Y=Cx reaches precisely

    integral (Cx).dm=-2 C:G,

because [Delta+k^2,Y.grad]U=2 C:Hess(U).
The missing G is an unpaid bulk term. Even C d=0 only annihilates p; it
does not remove this commutator or make Y.grad s a homogeneous 1/r
radiation field.

Full Kp and partial_nu Kp corrections for nonannihilating generators are
recorded in DERIVATION_007_SAME_SYMMETRIC_MOMENT.md. Their removal is not
permitted and would manufacture a source identity.

## First open arrow — exactly one

Obtain an independent ACTUAL two-wall relation eliminating or restricting
the remaining phase/higher-jet quantities so as to recover or constrain
the SAME symmetric tensor G (and the C1 nonlinear pressure).

The tested Green identities do not supply this arrow. This is not a
disproof of all higher-order or geometry-sensitive approaches.

## Evidence, limitations and reproducibility

New complete derivations: 006 (mixed word and sources), 007 (C1 comparison
and incident corrections), 008 (two second-order words).
Full C1 source/intensity derivations and B1's radiation-matrix derivation
were read; their exact bytes are bound in ROLE_REGISTRY_002.json.
B29 itself was not imported through a verdict or an unread proof.

All work stays on each own fluid and the common enclosing sphere.
No hidden equality, new geometry, physical construction, free Cauchy datum,
finite mode truncation or additional physical measurement was introduced.
No further abstract unitary countertest was performed.
No independent verification, service submission, formalization, descendants
or pending owned requests occurred.

Reproduce by checking the Killing Cauchy recurrence (6.3), closed-wall
integration leading to (6.5)-(6.7), full incident expansion (7.4),
affine commutator (7.5), and complete source substitution (8.1)-(8.4).
These are exact author derivations, not numerical claims.

