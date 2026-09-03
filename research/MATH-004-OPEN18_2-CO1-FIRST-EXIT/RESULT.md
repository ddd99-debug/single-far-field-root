# MATH-004 result

~~~text
TASK_ID = MATH-004-OPEN18-2-CO1-FIRST-EXIT
VERDICT = INPUT_INVALID
FINAL_OUTCOME = INPUT_INVALID
PRIMARY_MECHANISM = CO1-TRACE-PROVENANCE-DTN-TRANSFER
HOSTILE_COUNTERMECHANISM = MIXED-DN-SHELL-LEAKAGE
NEW_SCOPED_THEOREMS = NONE FOR OPEN-18.2
FIRST_NEW_UNPROVED_ARROW = LITERAL-QMINUS-PHYSICAL-ZERO-FIBER
OPEN18_2_STATUS = UNDECIDED
UA_GLOBAL_001_STATUS = UNCHANGED / OPEN
TERMINAL_UNIQUENESS = FALSE
TERMINAL_COUNTEREXAMPLE = FALSE
CERTIFICATE_STATUS = NOT_REQUIRED
~~~

## Decisive result

Issue #78 is internally inconsistent at the first PRE-N2 membership fork. Its
physical field is the coefficient-one field \(U_{D_-}\) for the inner obstacle,
and it then defines the outer-wall trace as the trace induced by that field.
Thus the literal issue datum is

\[
\widetilde q_{+,d}:=
\partial_{\nu_+}U_{D_-}|_{\Gamma_+}.
\]

The mandatory ROUND027 result instead defines

\[
q^+_{+,d}:=
\partial_{\nu_+}U_{D_+}|_{\Gamma_+},
\]

the coefficient-one physical Neumann trace for scattering by the **outer**
obstacle. Only \(q^+_{+,d}\) satisfies the historical residual identity

\[
S_\Omega q^+_{+,d}=U_{D_-}|_{\Gamma_+}
\]

and hence the unconditional equivalence

\[
q^+_{+,d}\in T_+E_k(\Omega)
\iff U_{D_-}|_{\Gamma_+}=0
\iff A_-=A_+.
\]

The two traces agree on the collision locus, but assuming that agreement in a
pre-collision test would assume the conclusion.

## Exact literal-trace identity

Let

\[
f:=U_{D_-}|_{\Gamma_+},
\]

and let

\[
\Lambda_+^+:H^{1/2}(\Gamma_+)
\longrightarrow H^{-1/2}(\Gamma_+)
\]

be the outgoing exterior Dirichlet-to-Neumann map, with derivative in the
obstacle normal \(\nu_+\). The outgoing field
\(U_{D_-}-U_{D_+}=u^s_{D_-}-u^s_{D_+}\) has boundary datum \(f\) on
\(\Gamma_+\), so

\[
\widetilde q_{+,d}-q^+_{+,d}=\Lambda_+^+f.
\]

Using the verified ROUND027 Schur identity for \(q^+_{+,d}\) gives

\[
\boxed{
S_\Omega\widetilde q_{+,d}
=(I+S_\Omega\Lambda_+^+)f.
}
\]

Therefore the issue's literal membership condition is

\[
\widetilde q_{+,d}\in T_+E_k(\Omega)=\ker S_\Omega
\iff
(I+S_\Omega\Lambda_+^+)f=0,
\]

which does not establish \(f=0\).

There is an independent local-PDE diagnosis. If literal membership holds,
choose \(\phi\in E_k(\Omega)\) with
\(T_+\phi=\widetilde q_{+,d}\) and put

\[
h:=U_{D_-}|_\Omega-\phi.
\]

Then

\[
(\Delta+k^2)h=0\quad\hbox{in }\Omega,
\qquad
h|_{\Gamma_-}=0,
\qquad
\partial_{\nu_+}h|_{\Gamma_+}=0.
\]

These are mixed Dirichlet--Neumann data, not zero Cauchy data. PRE-N2 does not
state a mixed-spectrum exclusion. Thus the asserted implication

\[
\widetilde q_{+,d}\in T_+E_k(\Omega)
\Longrightarrow f=0
\]

is not supplied by the stated hypotheses or by ROUND027. One sufficient added
hypothesis would be

\[
k^2\notin
\sigma_{DN}(\Omega;\Gamma_-\text{ Dirichlet},
\Gamma_+\text{ Neumann})
\]

Alternatively, one would need a new pair-by-pair theorem excluding the
physically induced remainder from the nonzero mixed trace space. Neither
route is present in Issue #78, and adding a spectral hypothesis would change
the authority-fixed problem. The route-only mixed mode does not disprove that
a future physical zero-fiber theorem could hold.

## Exact repair and scope

The minimal repair is to define

\[
q_{+,d}:=\partial_{\nu_+}U_{D_+}|_{\Gamma_+}.
\]

With that repair, the PRE-N2 membership fork is coherent and the first open
mathematical arrow returns to CO1-ANN-AFFINE-SEPARATOR. Because Issue #78
was declared the complete authority and no authority change was permitted,
this round does not silently apply that repair.

The underlying ROUND013 equation (18.2) is not refuted. No symmetry-neutral
pair was constructed or excluded, no separator was claimed, and no
collision-N2 fact was used before membership. The exact outcome is therefore
INPUT_INVALID, not a checkpoint, nonexistence theorem, or counterexample.

## Research record

- The merged G-001--G-004 bridge was used only as an already-completed bridge;
  it was not restarted or re-proved.
- ROUND013 fixed the strict-nested, symmetry-neutral, exact-\(m=2\) target.
- ROUND024--ROUND027 fixed the chronology, trace spaces, normals, Schur map,
  and historical \(D_+\)-trace residual identity.
- MATH-001--MATH-003 fixed the current, Herglotz, Gramian, and affine-separator
  no-go ledger.
- A primary-source 2024--2026 delta search found no result that repairs the
  literal trace fork or resolves OPEN-18.2.
- No numerical, symbolic, interval, or executable claim is made, so no
  certificate directory is present.

The full derivation, route triage, hostile countermechanism, PRE-N2 chronology,
prior-art delta, hostile audit, dependency graph, and machine-readable state
are the other nine files in this directory.
