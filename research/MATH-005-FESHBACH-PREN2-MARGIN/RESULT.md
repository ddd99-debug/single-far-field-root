# MATH-005 result

~~~text
TASK_ID = MATH-005-FESHBACH-SYMMETRY-NEUTRAL-PREN2
VERDICT = PROVED
FINAL_OUTCOME = NEW_SYMMETRY_NEUTRAL_PREN2_NONCOLLISION_FAMILY
PRIMARY_MECHANISM = SYMMETRY-BREAKING-FESHBACH-DOUBLE-EIGENVALUE
CORRECTED_QPLUS_GATE = PASS
BASE_TOROIDAL_M2_GATE = PASS
HADAMARD_MATRIX_FORMULA_GATE = PASS
THREE_CONTROL_SURJECTIVITY_GATE = PASS
FREE_SYMMETRY_BREAKING_MODE_GATE = PASS
ANALYTIC_IFT_GATE = PASS
EXACT_K2_DOUBLE_EIGENVALUE_GATE = PASS
NO_THIRD_EIGENVALUE_GATE = PASS
STRICT_NESTING_AND_EXTERIOR_GATE = PASS
SYMMETRY_NEUTRALITY_GATE = PASS / TRIVIAL COMMON STABILIZER
PHYSICAL_QPLUS_CONTINUITY_GATE = PASS
TRACE_SPACE_PROJECTOR_CONTINUITY_GATE = PASS
POSITIVE_CO1_MARGIN_GATE = PASS
NEW_SCOPED_THEOREMS = EXACT LOCAL SYMMETRY-NEUTRAL PRE-N2 NONCOLLISION FAMILY
FIRST_NEW_UNPROVED_ARROW = NONE WITHIN THE SCOPED THEOREM
OPEN18_2_STATUS = UNDECIDED GLOBALLY / NEW LOCAL NONCOLLISION FAMILY PROVED
UA_GLOBAL_001_STATUS = UNCHANGED / OPEN
TERMINAL_UNIQUENESS = FALSE
TERMINAL_COUNTEREXAMPLE = FALSE
CERTIFICATE_STATUS = NOT_REQUIRED / NO EXECUTABLE CLAIM
~~~

## Decisive theorem

Fix \(k>0\) and \(d\in{\mathbb S}^2\).  There are
\(\epsilon,c>0\) and a nonconstant real-analytic family of strict-nested
real-analytic solid-torus pairs

\[
 (D_-^0,D_+(t)),\qquad |t|<\epsilon,\qquad D_+(0)=D_+^0,
\]

such that, for every \(0<|t|<\epsilon\):

\[
 \dim_{\mathbb C}
 \ker(-\Delta^D_{D_+(t)\setminus\overline{D_-^0}}-k^2)=2
\]

exactly, \(k^2\) is isolated, the common Euclidean stabilizer of the pair is
trivial, both physical exteriors are connected, and

\[
 \operatorname{dist}_{L^2(\Gamma_+(t))}
 \bigl(q^+_{+,d}(t),T_+E_k(\Omega_t)\bigr)\ge c.
\]

The datum here is the physical Neumann trace for scattering by the outer
obstacle under the same coefficient-one plane wave \(e^{ikd\cdot x}\).
The corrected pre-collision bridge therefore makes every nonzero member a
PRE-N2 noncollision pair.

## Mechanism in one line

The controls \(1,\cos(2n\theta),\sin(2n\theta)\) map isomorphically to the
three entries of the exact symmetric Riesz-cluster matrix, while

\[
 (2+\sin\alpha)\cos\theta+\sin((2n+1)\theta)
\]

is invisible to its first derivative and breaks every symmetry left by the
fixed inner torus.  Analytic implicit closure enforces \(M=k^2I_2\), not
merely preservation of a two-point spectral cluster.

## Scope

This result constructs a new local family outside the collision locus.  It
does not exclude membership for every symmetry-neutral PRE-N2 pair, so
OPEN-18.2 and UA-GLOBAL-001 remain open.  It does not invoke the
collision-N2 compiler, re-prove G-001--G-004, or make a numerical,
symbolic, or interval claim.
