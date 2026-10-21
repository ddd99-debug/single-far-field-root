# C156 physical equivalence — author derivation

RH_MODE=RETHLAS_ONLY; HISTORY_VISIBILITY=V2_FULL_HISTORY. This file has not
undergone independent verification. All objects below belong to the original
experiment. The signs and converse are supplied explicitly.

## 1. Statement and hypotheses

Let
\[
K=\{x\in\mathbb R^3:\textstyle\sum_j(x_j^4+x_j^2)<1\},\quad
D=\rho K,\quad 0<\rho<1,\quad \Omega=K\setminus\overline D,
\]
\[
\Gamma=\partial D,\quad\Sigma=\partial K,\quad
p(x)=e^{ikd\cdot x},\quad k>0,\quad d\in S^2.
\]
Put \(L=\Delta+k^2\). Use \(L\Phi_k=-\delta\) and
\(S_Aq(x)=\int_A\Phi_k(x-y)q(y)\,dS_y\).
The normals \(\nu_D,\nu_K\) point out of the respective obstacles.
The shell normal is \(-\nu_D\) on \(\Gamma\) and \(\nu_K\) on \(\Sigma\).
Let \(E=\ker(-\Delta_\Omega^{\rm Dir}-k^2)\), the complete complexification
of the real eigenspace, and
\(\mathcal H\phi=S_\Gamma\partial_{\nu_D}\phi|_D\).

**Proposition PE.** Equality of the complete complex far fields for the two
original coefficient-one plane-wave experiments is equivalent to
\(p|_D\in\mathcal H(E)\). The map \(\mathcal H\) is injective.

## 2. Physical foundation and jumps

Both boundaries are smooth, strictly convex and star-shaped: the defining
real polynomial has Hessian \(\operatorname{diag}(12x_j^2+2)>0\), its
gradient is nonzero on the boundary, and every ray has one positive root.
The shell and both exteriors are connected.

We use the fixed-obstacle exterior Dirichlet theorem at every real \(k>0\),
including interior resonances. Its complete carrying proof is
`data/c156.refs/c152_proof.md`, FIXED_PHYSICAL_FOUNDATION §§1–2, also embedded
in the repaired C155 proof. It constructs the solution by
\(\frac12+K_k-i\eta S_k\), uses the interior impedance identity for
injectivity, and retains all outgoing spherical modes in exterior uniqueness.
The exact same-normal single-layer jump is
\[
S^+q=S^-q,\qquad
\partial_\nu^+Sq-\partial_\nu^-Sq=-q.                 \tag{PE.1}
\]
Here plus is the exterior of the obstacle. No bare single-layer inverse is
used. Smooth data give smooth traces; shell Dirichlet eigenfunctions are
smooth up to both walls.

A homogeneous Helmholtz solution with zero value and normal traces on a
boundary patch extends by zero as a weak homogeneous solution across that
patch: both distributional interface terms vanish. Elliptic regularity and
interior analyticity then make it zero in a neighborhood. Analytic unique
continuation makes it zero on a connected domain. Interior analyticity follows
also by the harmonic lift \(e^{kt}u(x)\).

An entire solution outgoing outside a ball is zero. Its full-ball Green flux
has zero imaginary part, whereas the differentiated outgoing expansion gives
\(k\|u^\infty\|_2^2\); hence every outgoing spherical coefficient vanishes.
Unique continuation finishes the argument.

## 3. Actual inner source identity and forward implication

Let \(U_D=p+u_D^s\) be the actual total field and
\(\gamma=\partial_{\nu_D}U_D\). Extend \(U_D\) by zero into \(D\), writing
\(U_D^0\). Integration by parts with its zero Dirichlet trace gives
\[
L U_D^0=\gamma\delta_\Gamma.
\]
Thus \(U_D^0-p+S_\Gamma\gamma\) is a weak entire homogeneous solution,
outgoing outside a ball. The preceding uniqueness result gives
\[
S_\Gamma\gamma=p\text{ in }D,\qquad
U_D=p-S_\Gamma\gamma\text{ outside }\overline D.       \tag{PE.2}
\]
This identity includes the incident-wave compensation of both original
Green terms. Equivalently exterior Green gives
\(u_D^s=-D_\Gamma p-S_\Gamma\gamma+S_\Gamma\partial_\nu p\), and the entire
incident field has \(D_\Gamma p-S_\Gamma\partial_\nu p=0\) outside \(D\).

If the far fields coincide, all-mode Rellich and connected exterior
continuation give \(U_D=U_K\) outside \(K\). Since \(U_D\) is defined across
\(\Sigma\), its trace on that wall is zero. Therefore
\(\phi=U_D|_\Omega\in E\), with inner normal derivative \(\gamma\), and
(PE.2) gives \(\mathcal H\phi=p|_D\).

## 4. Converse: complete Cauchy matching, shell continuation and radiation

Suppose \(\phi\in E\) and \(S_\Gamma q=p\) in \(D\), where
\(q=\partial_{\nu_D}\phi\). Define \(U=p-S_\Gamma q\) outside \(D\).
Its scattered part is outgoing and it solves the original Helmholtz equation.
Continuity of the layer gives \(U|_\Gamma=0\). On the same fixed normal,
(PE.1) gives
\[
\partial_{\nu_D}^+U
=\partial_{\nu_D}p-(\partial_{\nu_D}^-S_\Gamma q-q)=q. \tag{PE.3}
\]
Thus \(U-\phi\) has **both** zero Cauchy traces on \(\Gamma\).
Weak zero extension across an inner-wall patch and unique continuation on
the full connected shell give \(U=\phi\) throughout \(\Omega\).
In particular \(U|_\Sigma=0\). The exterior Dirichlet uniqueness theorem
identifies \(U\) with \(U_D\), and its restriction outside \(K\) with \(U_K\).
The incident wave, frequency, direction, coefficient and radiation condition
are identical. This proves the reverse implication for the full far field.

## 5. Paired layers, complete data and injectivity

Set \(q_\Gamma=\partial_{\nu_D}\phi\),
\(q_\Sigma=\partial_{\nu_K}\phi\), and extend \(\phi\) by zero outside
\(\Omega\). The same distributional calculation yields
\[
L\phi^0=q_\Gamma\delta_\Gamma-q_\Sigma\delta_\Sigma.
\]
Consequently the entire outgoing solution
\(S_\Gamma q_\Gamma-S_\Sigma q_\Sigma+\phi^0\) is zero, so
\[
S_\Gamma q_\Gamma-S_\Sigma q_\Sigma=
\begin{cases}0&x\in D,\\-\phi(x)&x\in\Omega,\\0&x\notin\overline K.
\end{cases}                                                       \tag{PE.4}
\]
The full bounded-domain Green formula has both value and derivative terms
on both walls. Its value terms vanish because \(\phi\) has zero traces;
there are no open source surfaces, end caps, omitted side surfaces or chosen
complex branches in this real closed-surface calculation.

In particular the interior germ \(\mathcal H\phi\) continues through real
\(K\) as \(S_\Sigma q_\Sigma\). This is an identity for **every** \(\phi\in E\),
not a new continuation domain or a plane-specific contradiction.

If \(\mathcal H\phi=0\), the inner layer is zero in \(D\), hence has zero
boundary value. Exterior outgoing uniqueness makes that layer zero outside
\(D\); its normal jump then gives \(q_\Gamma=0\). Shell Cauchy uniqueness
gives \(\phi=0\). This proves injectivity without removing any resonance.

## 6. Scope, first unproved line and reproduction

PE proves an equivalence and injectivity. It does not prove nonmembership.
No complex defect \(J\) is constructed. Reproduce by the displayed
distributional identities, the same-normal jump, and shell Cauchy gluing.
The first open arrow for A156 remains a strictly nonzero actual forcing
residual at a surviving complete block, not any step of this interface.
