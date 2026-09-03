# PRE-N2 membership audit

## Frozen geometry and typing

\[
\overline{D_-}\Subset D_+,\qquad
\Omega=D_+\setminus\overline{D_-},\qquad
\dim_{\mathbb C}E_k(\Omega)=2.
\]

Normals and trace spaces are

\[
n_\Omega=-\nu_-\text{ on }\Gamma_-,
\qquad
n_\Omega=\nu_+\text{ on }\Gamma_+,
\]

\[
T_+:E_k(\Omega)\to H^{-1/2}(\Gamma_+),
\qquad
T_+\phi=\partial_{\nu_+}\phi|_{\Gamma_+},
\]

and ROUND027 gives

\[
K:=T_+E_k(\Omega)=\ker S_\Omega,
\qquad
\dim_{\mathbb C}K=2.
\tag{A.1}
\]

Equation (A.1) is valid before collision. No basis of \(K\) is assigned a
physical interpretation at this stage.

## Two outer-wall traces that must not be conflated

| symbol | definition | provenance | pre-collision residual identity |
|---|---|---|---|
| \(q^+\) | \(\partial_{\nu_+}U_{D_+}|_{\Gamma_+}\) | physical trace for the outer obstacle | \(S_\Omega q^+=U_{D_-}|_{\Gamma_+}\) |
| \(\widetilde q\) | \(\partial_{\nu_+}U_{D_-}|_{\Gamma_+}\) | derivative of the inner-obstacle field on an artificial outer wall | \(S_\Omega\widetilde q=(I+S_\Omega\Lambda_+^+)U_{D_-}|_{\Gamma_+}\) |

The first row is ROUND027 equations (6.1)--(6.3). The second row is the
route-local identity proved in this round. At a collision the residual
vanishes and the two traces agree; before collision they are different
objects.

## Correct historical fork

For \(q^+\), and with no collision assumed,

\[
q^+\in K
\iff S_\Omega q^+=0
\iff U_{D_-}|_{\Gamma_+}=0
\iff A_-=A_+.
\tag{A.2}
\]

The first equivalence uses (A.1); the second uses the exact ROUND027 residual;
the third uses exterior Dirichlet uniqueness. Thus a positive membership test
for \(q^+\) permits promotion to collision, after which the collision-N2
compiler may be invoked.

## Literal Issue #78 fork

The issue assigns the \(D_-\) provenance, so its literal fork is instead

\[
\widetilde q\in K
\iff
(I+S_\Omega\Lambda_+^+)f=0,
\qquad
f=U_{D_-}|_{\Gamma_+}.
\tag{A.3}
\]

If (A.3) holds, then for the unique
\(\phi=(T_+|_E)^{-1}\widetilde q\),

\[
h=U_{D_-}|_\Omega-\phi
\]

satisfies

\[
(\Delta+k^2)h=0,\qquad
h|_{\Gamma_-}=0,\qquad
\partial_{\nu_+}h|_{\Gamma_+}=0,\qquad
h|_{\Gamma_+}=f.
\tag{A.4}
\]

PRE-N2 specifies the Dirichlet--Dirichlet eigenspace \(E\); it contains no
hypothesis excluding the mixed Dirichlet--Neumann remainder in (A.4).
Consequently the supplied history does not identify (A.3) with the collision
detector (A.2).

## Chronology firewall

| statement | available at PRE-N2? | used in this round? |
|---|---:|---:|
| \(P_{+-}\), \(S_\Omega\), and \(K=\ker S_\Omega\) | yes | yes |
| \(\dim_{\mathbb C}E=2\) and \(\dim_{\mathbb C}K=2\) | yes | yes |
| both single-obstacle physical fields \(U_\pm\) | yes | yes |
| \(S_\Omega q^+=U_-|_{\Gamma_+}\) | yes | yes |
| equality \(q^+=\widetilde q\) | only after residual zero | no |
| \(E=\operatorname{span}_{\mathbb C}\{U,\bar U\}\) | collision-N2 only | no |
| \(Z=\{d\}\) | collision-N2 only | no |
| feature rank restricted to one or two | collision-N2 only | no |
| common far field \(A\ne0\) | collision only | no |
| rank-one/rank-two feature compiler | collision-N2 only | no |
| collision-conditioned atomic Gramian | collision only as a zero identity | no |

The logical sequence retained throughout is

\[
\mathrm{PRE\!-\!N2}
\longrightarrow
\text{correctly sourced membership}
\longrightarrow
\text{collision}
\longrightarrow
\text{collision-N2 consequences}.
\]

## Coefficient-one and data gates

- \(k\) and \(d\) are never varied or re-chosen.
- The incident field is always the literal
  \(p_d=e^{ikd\cdot x}\) with coefficient one.
- No Herglotz wave, finite plane-wave sum, point source, or arbitrary boundary
  datum is substituted for the physical incident field.
- The Herglotz language in historical feature maps is used only to identify a
  forbidden substitution, not to construct a field here.
- The exact mixed-DN shell function in CONSTRUCTION_OR_COUNTERMODEL.md is
  labeled route-only and is not promoted to a physical scattering field.

## Separator gate

No functional \(\ell\) with

\[
\ell(K)=0,\qquad \ell(q^+)\ne0
\]

is constructed. The orthogonal residual
\((I-\Pi_K)q^+\) is not invoked to build its own separator. No positive
Gramian is described as a linear functional. MATH-003's incoming
adjoint-kernel sample at \(-d\) remains an exact equivalence, not a proved
nonvanishing theorem.

For the malformed literal trace, the first necessary new arrow must be stated
fiberwise:

\[
\text{for every admissible PRE-N2 pair,}\qquad
(I+S_\Omega\Lambda_{D_+}^+)f_{D_-,D_+}=0
\Longrightarrow f_{D_-,D_+}=0.
\tag{A.5}
\]

Equation (A.5) is not a separator and is not proved. It is the precise
pairwise physical zero-remainder statement omitted from the issue; the
operators and trace space vary with the pair.

## Symmetry and terminal scope

Nothing in the input defect depends on symmetry, so it occurs before a
symmetry-neutral mechanism can be selected for the corrected target.
ROUND013's symmetry-neutral class is preserved and not reduced to “not a
sphere.”

The result does not establish strict-nested nonexistence, a terminal
counterexample, UA-GLOBAL-001, or global uniqueness. OPEN-18.2 remains
undecided after the issue packet is repaired.
