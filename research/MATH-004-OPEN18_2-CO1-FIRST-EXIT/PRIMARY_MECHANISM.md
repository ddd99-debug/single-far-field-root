# Primary mechanism — trace provenance and exterior DtN transfer

## Mechanism card

~~~text
MECHANISM = CO1-TRACE-PROVENANCE-DTN-TRANSFER
ROLE = statement-validity / pre-collision first exit
STATUS = ACCEPTED AS AN EXACT ROUTE-LOCAL IDENTITY
OPEN18_2_STATUS = NOT DECIDED
SEPARATOR_STATUS = NOT CONSTRUCTED
~~~

## Theorem

Let \(D_-\Subset D_+\) have disjoint embedded smooth boundaries and connected
physical exteriors. Fix the authority's \(k>0\), \(d\in\mathbb S^2\), and
coefficient-one incident field \(p_d=e^{ikd\cdot x}\). Write

\[
U_\pm=U_{D_\pm}=p_d+u_\pm^s,
\qquad
f=U_-|_{\Gamma_+}.
\]

Let

\[
q^+=\partial_{\nu_+}U_+|_{\Gamma_+},
\qquad
\widetilde q=\partial_{\nu_+}U_-|_{\Gamma_+},
\]

where \(\nu_+\) points from \(D_+\) into \(D_+^e\), and let

\[
\Lambda_+^+:H^{1/2}(\Gamma_+)\to H^{-1/2}(\Gamma_+)
\]

be the outgoing exterior Dirichlet-to-Neumann map with the same normal. Then

\[
\boxed{\widetilde q=q^++\Lambda_+^+f.}
\tag{P.1}
\]

For the ROUND027 shell Schur map

\[
S_\Omega:H^{-1/2}(\Gamma_+)\to H^{1/2}(\Gamma_+),
\]

one consequently has

\[
\boxed{
S_\Omega\widetilde q
=(I+S_\Omega\Lambda_+^+)f.
}
\tag{P.2}
\]

In particular, if \(\dim_{\mathbb C}E_k(\Omega)=2\), then

\[
\boxed{
\widetilde q\in T_+E_k(\Omega)
\iff
(I+S_\Omega\Lambda_+^+)f=0.
}
\tag{P.3}
\]

The supplied assumptions and historical identities do not establish this as
equivalent to \(f=0\).

## Dependencies

The theorem uses only:

1. existence and uniqueness of the two coefficient-one sound-soft direct
   scattering fields at the already fixed \(k,d\);
2. exterior Dirichlet uniqueness for \(D_+\), which defines
   \(\Lambda_+^+\);
3. the historical ROUND027 identities
   \[
   S_\Omega q^+=f,\qquad
   T_+E_k(\Omega)=\ker S_\Omega;
   \]
4. linearity.

No collision, multiplicity-two basis, feature-rank conclusion, optical
theorem, Herglotz replacement, or Gramian positivity enters the proof.

## Proof

In \(D_+^e\), both total fields contain the same literal incident wave, so

\[
v:=U_--U_+=u_-^s-u_+^s
\]

is an outgoing Helmholtz field. Because \(U_+=0\) on \(\Gamma_+\),

\[
v|_{\Gamma_+}=U_-|_{\Gamma_+}=f.
\]

By definition of the exterior DtN map,

\[
\partial_{\nu_+}v|_{\Gamma_+}=\Lambda_+^+f.
\]

The left side is \(\widetilde q-q^+\), proving (P.1). Applying the bounded
operator \(S_\Omega\) and inserting the ROUND027 identity
\(S_\Omega q^+=f\) proves (P.2). Finally,
\(T_+E_k(\Omega)=\ker S_\Omega\) converts (P.2) to (P.3).

## First load-bearing consequence

Issue #78 writes the implication

\[
\widetilde q\in T_+E_k(\Omega)
\Longrightarrow
\text{collision}.
\]

By (P.3), the actual missing statement must be posed fiberwise. For every
admissible PRE-N2 pair, using that pair's own trace spaces and operators, it is

\[
(I+S_\Omega\Lambda_{D_+}^+)f_{D_-,D_+}=0
\Longrightarrow f_{D_-,D_+}=0,
\tag{P.4}
\]

where the conclusion means \(f_{D_-,D_+}=0\). This is a pairwise physical
zero-fiber property; it is not an injectivity claim on a single space shared
by varying geometries. Neither PRE-N2 nor MATH-003 equation (M.31) supplies
(P.4).

The local form of the obstruction is mixed-DN leakage: literal membership
produces a Helmholtz field that is Dirichlet on \(\Gamma_-\) and Neumann on
\(\Gamma_+\), not a field with zero Cauchy data on one wall.

## Why this is genuinely new and not equivalent renaming

ROUND027 contains \(q^+\), the physical trace for the outer obstacle, and
proves

\[
S_\Omega q^+=f.
\]

It does not compare \(q^+\) with the artificial-wall derivative of the inner
field, because that second trace was not its membership datum. The new content
of (P.1)--(P.3) is the exterior transfer term
\(\Lambda_+^+f\). Dropping this term is precisely the Issue #78 error.

Membership is the homogeneous equation in (P.3). The new operational arrow
(P.4) says that the distinguished coefficient-one residual must vanish in
each geometry's own fiber. It records the exact unsupplied converse and is not
claimed as a new checkpoint arrow. The genuinely new route-local content is
the transfer term in (P.1)--(P.3), which is absent from the historical
membership equation.

## Exit

The mechanism has a complete statement-level first exit: the issue's declared
unconditional fork is not the historical fork and is unsupported without a
new theorem or a sufficient added hypothesis. Since the issue is the complete
authority, the correct allowed outcome is INPUT_INVALID. This is not a
counterexample to the possible physical implication.

This mechanism does not construct the linear separator requested for a
repaired \(q^+\) problem. For that corrected problem, the historical first
open arrow remains CO1-ANN-AFFINE-SEPARATOR.
