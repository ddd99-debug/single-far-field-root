# C153 actual pointwise source to complete physical exclusion

AUTHOR_RESEARCH. This is a complete candidate derivation for review.
The C152 conditional phase contradiction is reused; the new carrying
step is the original-source instantiation in SOURCE_INPUT_GATE.md.
The coordinator supplied source recovery, convention diagnostics and an
independent author derivation; neither contributor is a nonauthor verifier.

## 1. Fixed geometry and a nonstationary phase patch

Use exactly the fixed objects in STATEMENT.md. The geometry proof in the
source certificate establishes positive curvature and the smooth inverse
Gauss map of \(K\). Since \(0\in K\), its support function
\(h_K(n)=\max_{\overline K}n\cdot x\) is positive for every unit \(n\).
For \(\theta\ne\delta\), set
\[
 n_\delta(\theta)={\theta-\delta\over|\theta-\delta|},\quad
 y(\theta)=\nu_K^{-1}(n_\delta(\theta)),\quad
 \phi(\theta)=(\delta-\theta)\cdot y(\theta)
             =-|\theta-\delta|h_K(n_\delta(\theta)).
\]
This is smooth on the punctured sphere. It tends to 0 at \(\theta=\delta\)
because the support function is bounded on the compact sphere, while
\(\phi(-\delta)=-2h_K(-\delta)<0\).
The punctured sphere is connected and path connected, so \(\phi\) is not
constant. If its differential vanished everywhere, composition with
every smooth path would be constant, a contradiction. Choose a coordinate
neighborhood \(V\), relatively compact in the punctured sphere, with
\(|\nabla_{S^2}\phi|\ge v_0>0\). Choose
\(\chi\in C_c^\infty(V)\), \(\chi\ge0\), with \(\int\chi\,dS=1\).
These choices depend on the fixed \(\delta\), which remains unchanged.

## 2. The actual, unfiltered input and its precise use

The complete external theorem consumed is (M) in SOURCE_INPUT_GATE.md:
Majda-PNAS-1976, DOI 10.1073/pnas.73.5.1377, Theorem 1, p.1377,
arXiv id not applicable. Its definitions, hypotheses, statement and
instantiation are included in the full proof field, not just cited by name.
The exact boundary identification and conjugated convention prove
\[
 A_K(\theta;k,\delta)=a(\theta)e^{ik\phi(\theta)}+r(k,\theta),
 \qquad
 a(\theta)=\mathcal K(y(\theta))^{-1/2}
               \overline{R_D^M(-\theta,-\delta)}\ne0,
 \qquad r(k,\theta)\longrightarrow0                         \tag{1}
\]
for every fixed \(\theta\ne\delta\). The original theorem gives
\(O_{\theta,\delta}(k^{-1})\), but all arguments below use only (1).
There is no supremum over \(\theta\), derivative of \(r\), or integral of
the error in this proof. In particular (1) is not asserted as a uniform
angular estimate or as a local L2 estimate.

## 3. Exact physical scaling and the complete-shell necessary condition

Scaling \(x=\rho z\) and applying outgoing Dirichlet uniqueness gives
\[
 U_{\rho K}(x;k,\delta)=U_K(x/\rho;\rho k,\delta),
 \qquad
 A_{\rho K}(\theta;k,\delta)=\rho A_K(\theta;\rho k,\delta).   \tag{2}
\]
The incident wave on the right is exactly
\(e^{i\rho k\delta\cdot(x/\rho)}=e^{ik\delta\cdot x}\).
The factor \(\rho\) comes from the three-dimensional \(1/r\) amplitude.
No measurement at a second frequency is assumed; (2) is an identity of
the original physical family. An isolated collision is not iterated.

The full C152 trace/gluing proof gives
\[
 A_{\rho K}=A_K
 \quad\Longleftrightarrow\quad g_K\in T_\rho E_{\rho,k}.       \tag{3}
\]
At a collision the restriction of the actual \(U_{\rho K}\) to the
shell is a nonzero Dirichlet eigenfunction. If it were zero, analytic
unique continuation on the connected exterior of \(\rho K\) would make
the total field zero there, contradicting its coefficient-one incident
wave and outgoing scattered part at infinity. Thus \(E_{\rho,k}\ne0\).

For completeness the bound needed here retains the full radial weight.
For \(u\in C_c^\infty(\Omega_\rho)\), at each angular direction \(\omega\)
write the radial interval as
\((\rho R(\omega),R(\omega))\) and put \(v(r)=r u(r\omega)\).
Its endpoint values vanish and integration by parts gives
\[
 \int r^2|\partial_r u|^2\,dr=\int|v'|^2\,dr,\qquad
 \int r^2|u|^2\,dr=\int|v|^2\,dr .
\]
The one-dimensional Dirichlet Poincare inequality, followed by angular
integration and density in \(H_0^1\), gives
\[
 \lambda_1(\Omega_\rho)\ge
 {\pi^2\over(1-\rho)^2R_{\max}^2},\qquad
 R_{\max}^2={\sqrt{21}-3\over2}.
\]
Since every eigenvalue is at least the first one, every collision obeys
\[
 q=k(1-\rho)\ge q_0:={\pi\over R_{\max}}>0.                  \tag{4}
\]
No eigenvalue branch, eigenfunction selection or simplicity premise enters.
Nonresonant pairs are already excluded by (3).

C152's actual small-radius theorem, with its full carrying proof included,
excludes every \(k>0\) and \(0<\rho\le\rho_0\), where
\[
 r_*^2={\sqrt5-1\over2},\qquad \rho_0={\sqrt2\over5r_*}>0.     \tag{5}
\]
It uses the actual source and original plane, not the high-frequency input.

## 4. No collision sequence can escape to infinite frequency

Suppose contrary to the desired assertion that there are collisions
\((\rho_j,k_j)\) with \(k_j\to+\infty\). By (5), \(\rho_j>\rho_0\);
hence also \(\rho_j k_j\to+\infty\).
Equations (1) and (2) apply to this same fixed \(K,\delta\) at both
frequency arguments. At one fixed \(\theta_b\ne\delta\), exact equality
and the reverse triangle inequality imply
\[
 (1-\rho_j)|a(\theta_b)|
 \le |r(k_j,\theta_b)|
      +\rho_j|r(\rho_j k_j,\theta_b)|\longrightarrow0.
                                                                  \tag{6}
\]
Since \(a(\theta_b)\ne0\), it follows that \(\rho_j\to1\).
Set \(q_j=k_j(1-\rho_j)\), so \(q_j\ge q_0\) by (4).
For each fixed \(\theta\in V\), divide the exact collision equality by
\(a(\theta)e^{ik_j\phi(\theta)}\). It yields
\[
 \left|1-\rho_j e^{-iq_j\phi(\theta)}\right|
 \le {\,|r(k_j,\theta)|+
             \rho_j|r(\rho_j k_j,\theta)|\,\over|a(\theta)|}
 \longrightarrow0,
 \qquad
 e^{-iq_j\phi(\theta)}\longrightarrow1.                      \tag{7}
\]
Every fixed angle has the same sequence \(q_j\); it is obtained from the
physical collision parameters, without angle-dependent subsequence choices.

If \(q_j\) has a bounded subsequence, pass to a further subsequence
\(q_j\to q_*\ge q_0\). For every \(\theta\in V\), (7) implies
\(e^{-iq_*\phi(\theta)}=1\).
Differentiating this identity of smooth functions on \(V\) gives
\(-iq_*e^{-iq_*\phi}\,d\phi=0\), contradicting \(q_*>0\) and
\(d\phi\ne0\) on \(V\). No differentiation of a remainder was used.

If no bounded subsequence exists, then \(q_j\to+\infty\); it would also
suffice to choose a subsequence tending to infinity whenever it is
unbounded. Apply dominated convergence only to
\(\chi e^{-iq_j\phi}\). Its modulus is the fixed integrable \(\chi\).
Equation (7) gives
\[
 \int_{S^2}\chi e^{-iq_j\phi}\,dS\longrightarrow1.            \tag{8}
\]
On a neighborhood of \(\operatorname{supp}\chi\), set
\(X=\nabla\phi/|\nabla\phi|^2\); thus \(X\phi=1\).
The vector field \(\chi X\), extended by zero, is smooth and has compact
support in \(V\). Integration of its divergence on the sphere yields
\[
 \int\chi e^{-iq\phi}\,dS
 ={1\over iq}\int\operatorname{div}_{S^2}(\chi X)e^{-iq\phi}\,dS,
 \qquad
 \left|\int\chi e^{-iq\phi}\,dS\right|
 \le {\|\operatorname{div}_{S^2}(\chi X)\|_{L^1}\over q}.     \tag{9}
\]
There is no boundary term. At \(q=q_j\to\infty\), (9) contradicts (8).
The two alternatives exhaust all positive sequences. Therefore the
set of collision frequencies is bounded above.

Choose \(H(\delta)>0\) strictly greater than any such upper bound
(choose any positive \(H\) if the set is empty). Then no \(0<\rho<1\)
collides at any \(k\ge H(\delta)\). This proves claim 2 using only
pointwise errors. It gives an existence threshold, not a computed number.
Small radii, nonresonant radii, and all remaining resonant radii have
all been covered; no modes or multiplicities have been removed.

## 5. Exact annihilator and strict physical pairing for every full block

Fix any \(k\ge H(\delta)\) and \(0<\rho<1\). Write
\[
 f=U_{\rho K}|_{\partial K},\qquad
 \widetilde q=\partial_{\nu_K}U_{\rho K}|_{\partial K},\qquad
 \ell(h)=\int_{\partial K}\overline f\,h\,dS .
\]
For \(w\) in the entire \(E_{\rho,k}\), apply Green's second identity
in the shell to \(w\) and \(\overline{U_{\rho K}}\). On the inner wall
both values vanish; on the outer wall \(w=0\) and the shell normal is
\(\nu_K\). Thus
\[
 \int_{\partial K}\overline f\,T_\rho w\,dS=0.               \tag{10}
\]
The shell energy identity for \(U_{\rho K}\) also has real volume terms
and zero inner-wall contribution, so
\[
 \operatorname{Im}\int_{\partial K}\overline f\,\widetilde q\,dS=0.
                                                                  \tag{11}
\]
Outside \(K\), \(v=U_{\rho K}-U_K\) is outgoing because the incident
waves cancel exactly. It has trace \(f\), derivative
\(\widetilde q-g_K\), and full far field \(A_{\rho K}-A_K\).
On the inner boundary of a truncated exterior the region's normal is
\(-\nu_K\). Taking the imaginary part of its energy identity and then
the outgoing far-field limit gives
\[
 \operatorname{Im}\int_{\partial K}
       \overline f\,(\widetilde q-g_K)\,dS
     =k\|A_{\rho K}-A_K\|_{L^2(S^2)}^2 .                    \tag{12}
\]
Subtracting (12) from (11) proves the claimed negative-sign identity.
Its strictness now follows from section 4: the full far fields are
unequal. They are smooth on \(S^2\), so inequality as full patterns
implies a strictly positive squared \(L^2\) norm. This is the new
independent reason for strictness; nonpositivity alone was not used
as a proof of noncollision.

In particular \(f\ne0\). For any \(h\in T_\rho E_{\rho,k}\), (10) and
Cauchy–Schwarz imply
\[
 k\|A_{\rho K}-A_K\|_2^2
 =|\operatorname{Im}\ell(g_K-h)|
 \le \|f\|_2\,\|g_K-h\|_2 .
\]
Taking the infimum proves claim 3's per-pair distance bound.
The eigenspace is finite-dimensional and all its traces are smooth;
the infimum is over the whole space, with no spectral truncation.
There is no assertion of a uniform upper bound for \(\|f\|_2\) or
of a uniform positive gap as \(\rho\to1\).

## 6. All-positive-frequency finiteness at the fixed original direction

The C152 low-frequency result excludes all collisions with
\[
 0<k\le k_L,\qquad k_L=\sqrt{19c_\square},\quad
 c_\square={\pi^2\over4r_*^2}.
\]
Its complete doubled-orbit and cube-sector proof is part of the old
carrying bodies in the full proof field. The new section 4 excludes
all \(k\ge H(\delta)\). Therefore every collision lies in the compact
positive band
\[
 [\,k_L/2,\ \max\{H(\delta),k_L\}+1\,].
\]
C152's fixed-\(\delta\) compact-band finiteness theorem applies to
**all** collision pairs in that band, with every shell multiplicity.
Its complete proof via analytic clusters, positive Hadamard form,
small-radius exclusion and nonidentical actual residual is supplied
in the same proof field. The set in claim 4 is consequently finite.
If \(H\le k_L\) it is already empty, consistently with the argument.

## 7. Dependency boundary, novelty and remaining mathematical arrow

The only new external carrying input is the original theorem (M).
There is no unpaid approximate-to-physical estimate between it and (1):
the outgoing boundary problem and far-field limit identify the actual
objects exactly. This is a theorem citation with checked hypotheses,
not a claim that this author reproved Majda's glancing analysis.

The phase-sequence contradiction and weak \(o(1)\) exit are reused from
the supplied C152 author/coordinator notes. The classical GO theorem
and analytic isolation principle are not new. Source recovery and its
correct physical instantiation remove the previously open input.

No mathematical step is intentionally left open within the four scoped
claims, conditional only on the explicitly cited classical theorem
as an ordinary external dependency. Independent review is still required.
For the stronger original problem the first remaining arrow is:
decide whether any intermediate-frequency isolated actual collision exists
(equivalently prove its absence, or produce an exact physical match).
Neither finiteness nor this non-effective high-frequency threshold
decides that question. General \(T_{QN}\)/CB remains unresolved.

Reproduction requires checking the original source scan and convention
table, the elementary geometry and identities (1)–(12), and the complete
C152 carrying bodies. No numerical scattering, parameter scan, finite-mode
approximation, new illumination, model consensus or formal proof is used.
