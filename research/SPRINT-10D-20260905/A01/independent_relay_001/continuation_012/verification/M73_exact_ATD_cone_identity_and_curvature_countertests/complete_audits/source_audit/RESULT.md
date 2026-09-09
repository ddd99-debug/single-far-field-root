# Independent primary-source audit

RH_MODE = AUDIT_RH.
Allowed visibility: only the root's bounded task packet and freshly retrieved primary literature; no prior verifier reports or repository history were read.
Role: independent source auditor, gpt-6-astra / ultra as required.
Terminal verdict for integrity of the audited source formulas: AUDIT_FAILED.

This is a completed source-comparison lane. It neither adjudicates the submitted proof nor supplies a physical scattering counterexample.

## Source and retrieval

Primary source: Huaian Diao, Hongyu Liu, Longyue Tao, arXiv:2604.12835v1.
- Landing page: https://arxiv.org/abs/2604.12835v1
- Exact PDF: https://arxiv.org/pdf/2604.12835v1
- Downloaded PDF SHA256: A881BCF9218ACE4BD24A802480F54FE84BA36E1557AD0EB30406A8DF181751E6.
- PDF pages and printed pages agree; 61 pages.

The required theorem search was run before web fallback. It returned unrelated statements, not a match to this paper. Web access found the actual primary PDF. This retrieval failure is not evidence that the cited formulas do not exist. Exact queries and raw responses are in retrieval_log.json.

Original PDF equations were visually inspected after Poppler rendering, independently of pdftotext extraction. Inspected pages: 2, 17, 20, 38-47, 57-59. Page 58 was rendered at 1800 pixels on its longest side; other inspected pages at 1600 pixels. The prime in the disputed derivative is visually unambiguous.

## Requested claim checks in source order

### Geometry: (6.7), (6.19)-(6.24)

Source pages 40 and 43-44 permit phi0=pi/2, psi1=acos(-1/sqrt(3)), psi2=5pi/4:
- psi1 lies strictly between pi/2 and pi.
- psi2 lies strictly between phi0+pi/2=pi and 3pi/2.
- Substitution in (6.21) gives d=-(1,1,1)/sqrt(3) and d_perp=(1,-1,0)/sqrt(2).
- The faces from (6.19) are the positive coordinate quadrants x3=0, x2=0, x1=0.
- The normals from (6.20) are -e3, -e2, -e1.

For every unit direction xhat in the closed positive orthant,
-d dot xhat=(xhat1+xhat2+xhat3)/sqrt(3) >= 1/sqrt(3).
Thus any fixed alpha' in (0,1/sqrt(3)) works for this chosen direction.

With theta=sqrt(1+k^2/tau^2), the CGO vector is
rho=(-tau/sqrt(3)+i tau theta/sqrt(2), -tau/sqrt(3)-i tau theta/sqrt(2), -tau/sqrt(3)).
It has rho dot rho=-k^2. The displayed A,B,C,Z normal factors match these choices.

### Coefficients: (6.25)-(6.26)

Write a=f(0), P=b1*x1+b2*x2+b3*x3. Directly converting the displayed degree-one spherical formula into Cartesian coordinates gives
b3=(4 pi i k/3)*sqrt(3/(4 pi))*a_1^0,
b1=(4 pi i k/3)*sqrt(3/(8 pi))*(a_1^{-1}-a_1^1),
b2=(4 pi k/3)*sqrt(3/(8 pi))*(a_1^{-1}+a_1^1).

The task's field
f(x)=cos(k*x3)+sin(k*x3)/k+sin(k*x1)/k
satisfies the Helmholtz equation exactly, f(0)=1, and its linear term is P=x1+x3. These identities follow by differentiating each sine or cosine, and by their Taylor expansions at zero.

Solving the three displayed linear coefficient equations and (6.25) gives precisely
a_0^0=1/(2 sqrt(pi)),
a_1^0=-i sqrt(3)/(2 k sqrt(pi)),
a_1^1=i sqrt(3)/(2 k sqrt(2 pi)),
a_1^{-1}=-i sqrt(3)/(2 k sqrt(2 pi)).

The source's formula (6.41) on page 47 contains absolute-value bars around the first COMBINATION, not merely around its individual coefficients:
|a_1^0+sqrt(3)*i*eta(0)*a_0^0/k|+|a_1^1|+|a_1^{-1}|.
For eta=1 the first term is zero and the total is sqrt(3)/(k sqrt(2 pi)), as claimed in the packet.

### Exact comparison of (6.37) with the all-outward flux

Hypotheses for this independent calculation: constant eta; k>0; P=b dot x a linear polynomial; C the infinite positive orthant; v=exp(rho dot x), rho dot rho=-k^2, Re rho_j<0; all normals outward. These ensure absolute convergence and vanishing of polynomial-weighted cap terms at infinity.

The divergence identity
div(P grad v-v grad P)=P Delta v-v Delta P=-k^2 P v
gives
sum_{j=1}^3 int_{S_tilde_j}(P partial_nu v-v partial_nu P)
=-k^2 int_C P v.
Adding back the omitted derivative term on S_tilde_1, where partial_nu P=-b3, proves exactly
F(tau)=(eta*a-b3) int_{S_tilde_1}v-k^2 int_C P v.
This is the quantity DEFINED by printed (6.37), not an alternative surrogate.

Set lambda_j=-rho_j. Direct product integration yields
int_{S_tilde_1}v=1/(lambda1*lambda2),
int_C P v=
b1/(lambda1^2*lambda2*lambda3)
+b2/(lambda1*lambda2^2*lambda3)
+b3/(lambda1*lambda2*lambda3^2).
For the task's witness eta*a=b3=1, so F=-k^2 int_C(x1+x3)v=O(tau^-4) and tau^2 F tends to zero. This conclusion holds for any fixed admissible direction with uniform exponential decay on the chosen cone.

Thus the proposed local non-degeneracy inference attached to (6.41) does not follow from the actual boundary quantity (6.37): the tangential degree-one coefficients cancel from its tau^-2 term. The task's witness gives an exact local contradiction to that algebraic inference.

### Appendix B, full remainder and tail comparison

Source pages 57-59 describe the sound-soft and sound-hard continuation. Page 58 (B.2) visibly prints u0 partial_nu u' in the second anchored integral: the derivative is of the primed field.

Set f=u', v=u0, f=P_N+delta on the bounded cone C_h. Let H be the union of its three finite planar faces, T=S2 union S3, and K=S4 its spherical cap. Use outward normals everywhere, including the inherited face normals on the infinite tails. Define
A_tilde=sum_{j=1}^3 int_{S_tilde_j}P_N partial_nu v
        -sum_{j=2}^3 int_{S_tilde_j}v partial_nu P_N.

Assume f and v solve the same Helmholtz equation and are sufficiently regular for Green's identity. The exact finite identity is
sum_H(f partial_nu v-v partial_nu f)
=int_K(v partial_nu f-f partial_nu v).
Substitute f=P_N+delta, isolate A on finite faces, and add the polynomial tails. The result is
A_tilde=int_{S1}v partial_nu f+G,
where
G=
-int_H delta partial_nu v
+sum_{j=1}^3 int_{S_j'}P_N partial_nu v
-sum_{j=2}^3 int_{S_j'}v partial_nu P_N
+int_T v partial_nu delta
+int_K(v partial_nu f-f partial_nu v).

Every term in this G matches the source's (B.2), including the domains and signs:

| Component | Printed (B.2) | Exact Green rearrangement |
|---|---|---|
| finite remainder flux | negative, all three faces | matches |
| polynomial flux tails | positive, all three tails | matches |
| polynomial derivative tails | negative, tails 2 and 3 | matches |
| finite derivative remainder | positive, faces 2 and 3 | matches |
| spherical cap | v partial_nu f-f partial_nu v | matches |

Only the anchored term differs. The source prints
int_{S1}[(f-u)partial_nu v-v partial_nu f].
For u=0 on S1, printed RHS minus exact RHS is
int_{S1}[f partial_nu v-2v partial_nu f].
There is no general Helmholtz/Dirichlet identity setting this expression to zero.

Consequently, the packet's requested correction, replacing the ENTIRE printed anchor by +int_{S1}v partial_nu u', is exactly correct for the printed left-hand side and the unchanged G. Flipping only the sign of the derivative would leave an erroneous extra (u'-u)partial_nu v term.

(B.1) has the same left-hand side and G. Its anchor v partial_nu(f-u) equals v partial_nu f when partial_nu u=0, so it agrees with the exact identity. The corresponding two-dimensional checks give the same outcome: (B.3) has the consistent sound-hard anchor, while (B.4) repeats the sound-soft anchor defect.

The first false implication in the requested Appendix B comparison is the claimed all-outward Green rearrangement into the printed anchored terms of (B.2). The rest of its displayed decomposition is not the source of the discrepancy.

## Scope and normal conventions

On page 39, the paper explicitly declares nu to be exterior to the test domain Ph for the ensuing local calculations; (6.20) makes this concrete. In contrast, its scattering boundary condition (1.4), page 2, uses the exterior normal to the obstacle D. On an anchored obstacle face of an exterior test domain, these normals are opposite.

Dirichlet data and zero Neumann data are invariant under this flip, so this distinction cannot repair (B.2). General Robin data are not invariant: physical partial_nuD u+eta*u=0 converts to partial_nuPh u-eta*u=0. Keeping track of this conversion is essential when discussing physical scattering.

The local field f and the independent Green reconstruction establish algebraic facts. Neither provides admissible obstacles, corresponding impedances, a prescribed single incident wave, and radiating scattered fields. Propositions 6.1 and 6.3 explicitly invoke the scattering solutions of (1.4), and the setup on pages 38-39 additionally uses u'(0) != 0. A claim that the full inverse-scattering theorem is refuted would require substantially more evidence. No such promotion is made here.

## Additional independently detected source defects

These findings are ancillary source-audit observations; the requested local witness does not rely on them.

1. Equation (6.29), page 44, prints the wrong sign for f4 relative to (6.20) and (6.26). Let K0=(4*pi*k/3)*sqrt(3/(8*pi)). The Cartesian formula above yields partial_nu2 P=-K0*(a_1^{-1}+a_1^1), but printed f4 has a plus sign. Printed f5 agrees with nu3. In the requested witness a_1^{-1}+a_1^1=0, so this defect contributes zero there.

2. The step after (6.40), page 46, infers |F(tau)| >= |C_A|/tau^2 with the SAME asymptotic coefficient merely from F=C_A/tau^2+O(tau^-3). This inference is invalid; for nonzero C_A the standard conclusion has any fixed factor below one, for example |C_A|/(2*tau^2), after increasing tau0. One can see the same-coefficient problem directly in the local degree-zero data a=1,P=0,eta=1 and the chosen phase: tau^2 F=1/(5/6+k^2/(2*tau^2))<6/5=lim tau^2 F.

3. Equation (6.7)'s entire open angular rectangle does not have one positive uniform alpha' as quantified by (3.18): take psi1 tending to pi/2 and xhat=e3. This does not invalidate the specific chosen direction, for which an explicit alpha' was proved above. Restricting to a compact interior set of directions repairs this uniformity issue.

4. Equation (3.2), page 17, defines vanishing order as max{N>=0: lim r^-N average_Br|u|=0}. For f(0)!=0 its defining set is empty; for ordinary leading degree m>=1 it returns m-1. The paper's later explicit nonzero-value setup uses the usual order-zero meaning, which is not equivalent to this literal formula. State f(0)!=0 directly; do not assert that this witness satisfies literal (3.2) without a correction.

5. The Robin signs in (6.4) are those obtained with partial_nuPh u=-eta*u. The convention in (1.4), together with the exterior test geometry, instead gives partial_nuPh u=+eta*u. Substitution into the all-outward identity reverses all three eta terms in (6.4). This source convention defect does not change what the functional (6.37) algebraically defines.

## Dependencies, limitations, and reproducibility

Dependencies: the immutable primary PDF for source matching; elementary differentiation, Taylor expansion, complex exponential integration, and the divergence theorem for the independent calculations. No numerical agreement or model consensus is used as proof. No runtime was installed, altered, or replaced.

Reproduce the visual evidence using installed Poppler:
pdftotext -layout 2604.12835v1.pdf 2604.12835v1.txt
pdftoppm -f 58 -l 59 -scale-to 1800 -png 2604.12835v1.pdf page
pdftoppm -f 38 -l 47 -scale-to 1600 -png 2604.12835v1.pdf page

The exact derivations above are sufficient to reproduce all mathematical comparisons without a numerical program. retrieval_log.json preserves raw theorem-search and web responses. CHECKSUMS.sha256 covers the report, raw retrieval log, PDF, extracted text, state delta, dependency graph, and saved renders.

Exactly one first open arrow remains for any attempted GLOBAL promotion:
the established local algebraic defect -> an admissible physical scattering-pair counterexample or a repaired full theorem proof.

