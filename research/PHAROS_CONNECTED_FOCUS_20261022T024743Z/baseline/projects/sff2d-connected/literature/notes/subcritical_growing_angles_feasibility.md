# Subcritical growing-angle comparison on the selected physical sequence

2026-10-21 UTC. sub1; bounded feasibility screen, **advisory and unverified**.
Assignment: `tasks/helper_subcritical_growing_angles_20261021.md`.
All previous reports, including `compact_same_sequence_full_audit.md`, are
preserved. No computation, submission, actor launch, shared-store mutation,
worker-memory access, or physical equal-far-field construction was performed.

**Finding.** An all-direction comparison probe survives on every fixed
interval \(I=[t_0,T]\Subset(0,t_c(r_+))\). It does not require a shadow-cap
lower bound or a global two-path lower formula. The new work is a complete,
uniform two-tangency expansion on a fixed forward sector, with an error
measured relative to the larger actual tangency exponential and

\[
 N^{-4}+|a\cdot e|N^{-3}.
\]

This scale accommodates both bounded and growing transverse parameters.
Fixed transverse neighborhoods and backward illuminated caps can cover the
remaining directions with genuine overlaps. At the final 17:37 UTC
readback, the sharp actual upper bound was found accepted as
**16c7be934476f547**; its complete statement was then fetched. This updates
the assignment's pending status. The uniform expansion below
is a proposed estimate to prove, **not** a consequence already stated in a
native fact. Thus this report does not register an all-direction theorem.

## 1. Exact source scope and what is already paid

Keep \(\epsilon=1/1000\), and fix \(0<\delta\le\epsilon/40000\) before
selecting the sequence. Use exactly the reference supports

\[
 H_+=1+\epsilon[1+(89/24)\cos^4\theta-(81/40)\cos^6\theta],\qquad
 H_-=1+\delta[-(5/3)\sin2\theta+(28/15)\sin4\theta+(9/5)\sin6\theta].
\]

Write \(n=-\cos\theta\,d+\sin\theta\,e\),
\(T=\sin\theta\,d+\cos\theta\,e\), \(X_j=H_jn+H_j'T\),
\(\rho_j=H_j+H_j''\). Choose once the whole exact balanced sequence of
**459d8bd60c5aab79**. Its rescaled walls are

\[
 Y_+=s_KR_{\phi_K}X_+(\theta+\phi_K),\quad
 Y_-=R_{\psi_K}X_-(\theta+\psi_K),\quad
 K=K_m,\quad L=K/k,\quad N=K^{1/3},\quad E=\log(2+K)/K.
\]

Here \(B_j\) is the bounded interior of \(X_j\), and the physical
obstacles are \(A_+=Ls_KR_{\phi_K}B_+\) and \(A_-=LR_{\psi_K}B_-\).

The parameters \(s_K-1,\phi_K,\psi_K\) are \(O(E)\), and
\(Y_j'=\rho_{K,j}T\). Set \(r_+=1+\epsilon,r_-=1\). The fields are the
independently solved complete exterior fields for the same original
coefficient-one plane \(e^{ikd\cdot x}\). Define

\(q_j=\partial_{\nu_j}U_j\), with the material-to-fluid normal, and
\(Q(v)=(\Re v,\Im v)^T\) for a complex number \(v\). The physical matrix is

\[
 P_j(\tau,a)=\int_{\partial A_j}e^{2\tau a\cdot x}(a\cdot\nu_j)
                      Q(q_j)Q(q_j)^Tds.
\]

Use the normalized quantities

\[
 w_j(\theta)=q_j(LY_j(\theta))/k,\quad W_j=(\Re w_j,\Im w_j)^T,\quad
 \Pi_j(\sigma,a)=\int e^{2\sigma a\cdot Y_j}(a\cdot n)W_jW_j^Tds_Y,
 \qquad \Delta\Pi=\Pi_+-\Pi_-.
\]

Thus \(\Delta P=k^2L\Delta\Pi\). No source phase is chosen anew.

| Input | Genuinely available content | Limit of that content |
|---|---|---|
| 459d8bd60c5aab79 | One sequence before all later thresholds; exact zero rows; finite-jet \(O(E)\) control; \(d\cdot Y_+(\theta_\pm)=O(E^3)\), \(d\cdot Y_-(\theta_\pm)=O(E^2)\); vertical and radius gaps \(\epsilon+O(E)\); actual complex glancing transfer and local two-real-phase Gram. | The local Gram omits \(a\cdot n\). It is not complete signed pressure. |
| 4a6b18fc73ef4082 | Exact actual Airy normalization, original-phase averaging, arbitrarily high fixed-order current expansion, logarithmic glancing strips, complete-source tightness interface, and actual-geometry action comparison. Relevant proof portions: §§2.1, 2.4, 3–4, 8–9. | Its complete limiting statement fixes finite \(Z\). The action estimate by itself is geometric. |
| afc7bf50e4a69c17 | Strict radius monotonicity of the full signed scalar profile for every real \(z\), with an explicit uniform margin; actual bounded-\(Z\) comparison wherever tightness holds. | No growing-\(Z\) actual conclusion. |
| 0cd40f0fda527b7d | Complete actual-current bound \(\int e^{2\gamma N\ell_j}\lvert w_j\rvert^2ds_Y\le CK^{7/3}\), for some fixed \(\gamma>0\), on the required compact similarity class. | No identification of \(\gamma\) with the sharp action rate. |
| 51d952a7eaff5c6e | Uniform complete-wall norm \(\int\lvert w_j\rvert^2ds_Y\le M\); proof §1 gives uniform actual illuminated GO and bounded current on the finite-reference similarity class. | Its stated arbitrary-cap lower bound loses \(e^{-CK}\); that lower bound does not handle the present scale. |

The additional source input, initially conditional as GM
**a0b22cfba2c22004** and now accepted as **16c7be934476f547**, is the
following complete estimate, not a scalar Airy statement:

\[
 \boxed{\displaystyle
 \int_{\partial B}e^{2(1-\eta)N\Gamma_{B,\alpha}}
       |K^{-1}\partial_\nu U_{B,K,\alpha}|^2ds
       \le C_\eta K^{7/3},\qquad K\ge K_\eta.}                 \tag{WA}
\]

Here \(B\) ranges over a finite list of complete real-analytic strictly
convex Jordan obstacles and their compact scales, rotations, and bounded
translations; the constants are uniform in that family and all incident
directions \(\alpha\). The field is the actual outgoing unit-plane total
field. For every **fixed** \(\eta\in(0,1)\), the constants are independent
of \(K\). Let \(a_1>0\) be the smallest number with
\(\operatorname{Ai}(-a_1)=0\), for the standard Airy function. With
\(\beta=\sqrt3a_1/2\), \(\lambda=\beta/2^{1/3}\),

\[
 \Gamma_{B,\alpha}=\lambda\min\left\{\int_{\text{path 1}}\kappa^{2/3}ds,
                         \int_{\text{path 2}}\kappa^{2/3}ds\right\}
\]

on shadow and is zero on illumination. Both actual paths are retained.
Physical scaling identifies its normalized current with \(w_j=q_j/k\).
The accepted theorem also contains the same-sequence bounded-\(Z\) tightness
consumer; that clause is retained, not silently enlarged here.

Native `fact_get(a0b22cfba2c22004)` returned **unknown fact_id**. This is
not evidence that the candidate is absent: `gm_get` succeeded and returned
the complete adopted payload, with status `unverified`. Its full statement
was read. A final native fact search located the distinct accepted
**16c7be934476f547**. Its full statement supplies exactly (WA) and the
bounded-\(Z\) tightness consumer, with predecessors 0cd, 51d, 459d and 4a.
Thus the failed lookup of a GM identifier is not evidence of nonacceptance.
No verification call or independent review of that accepted proof was
performed by this helper.

## 2. Sector decomposition and exact normalizations

Put \(c=a\cdot d\), \(s=a\cdot e\), \(z=tNs\), and let
\(\theta_\pm=\pm\pi/2\). For either body define the **actual** heights

\[
 b_{j,\pm}(a)=a\cdot Y_j(\theta_\pm),\quad
 E_{j,\pm}=e^{2tNb_{j,\pm}},\quad
 b_j=b_{j,\operatorname{sgn}s},\quad E_j=e^{2tNb_j}.
\]

At \(s=0\), take the plus sign; the two exponentials have ratio \(1+o(1)\).
Keeping both \(E_{j,\pm}\) avoids even this harmless tie convention.

For sufficiently large members there is a common support gap \(g>0\),
for example \(g=\epsilon/4\): use \(h\ge1\), \(|p|\le16/3\), and the
\(O(E)\) support transfer. Let \(0<\rho_*\le\rho_{K,j}\le\rho^*<\infty\)
be fixed family bounds. Choose a small fixed \(\kappa>0\), before \(K\),
so that \(\kappa\le\sqrt\epsilon/16\), \(\kappa\le1/16\), and
\(4\rho^*\kappa^2\le\rho_*/4\). Shrinking it further is harmless.

| Sector | Range | Useful normalization / mechanism |
|---|---|---|
| Forward central | \(c\ge\kappa,\ \lvert z\rvert\le2Z_*\) | \(N^{-4}\); accepted signed profile and its radius margin, with tightness now supplied by 16c7. |
| Forward growing | \(c\ge\kappa,\ \lvert z\rvert\ge Z_*\) | \(E_+(N^{-4}+\lvert s\rvert N^{-3})\); larger outer tangency exponential. |
| Transverse | \(\lvert c\rvert\le2\kappa\) | \(E_+N^{-3}\); actual outer glancing Gram and geometric height separation. |
| Backward | \(c\le-\kappa\) | \(e^{2tN(h_{K,+}(a)-r)}\); a fixed exposed illuminated cap. |

Here \(Z_*\) is a fixed constant chosen after \(I,\kappa\) and coefficient
bounds. The central/growing overlap is \(Z_*\le|z|\le2Z_*\), not a
moving threshold. The forward/transverse overlap is
\(\kappa\le c\le2\kappa\); the backward/transverse overlap is
\(-2\kappa\le c\le-\kappa\). These cover every direction, including
sequences \(c\to0\). No endpoint estimate is extended by setting
\(\kappa=\kappa(K)\to0\).

## 3. Why the complete shadow upper bound has the right angular scope

This section uses the complete actual estimate now supplied by 16c7,

\[
 \int e^{2(1-\eta)N\Gamma_{K,j}}|w_j|^2ds_Y\le C_\eta K^{7/3}
 \quad(j=+,-),                                                \tag{WA-j}
\]

with one fixed \(\eta>0\) satisfying \(1-\eta>T/t_c(r_+)\).
The action geometry in 4a, §9, gives

\[
 d\cdot Y_j\le\frac{\Gamma_{K,j}}{t_c(r_+)-O(E)}+O(E^2),
 \qquad \Gamma_{K,j}\ge c_0\ell_j.
\]

For \(c\ge0\), the favored tangency is an exact extremum of the
transverse projection, so

\[
 s\,e\cdot(Y_j-Y_j(\theta_{\operatorname{sgn}s}))\le0.
\]

Together with \(d\cdot Y_j(\theta_\pm)=O(E^2)\), this gives the
uniform normalized defect

\[
 (1-\eta)\Gamma_{K,j}-t(a\cdot Y_j-b_j)
       \ge c_I\ell_j-C E^2,\qquad c_I>0.                     \tag{D}
\]

There is no factor \(e^{C|z|}\) on the wrong side of \(D\). This is the
useful improvement over applying a fixed-\(Z\) error bound verbatim.
It uses the smaller of the two actions and bounds the **complete** source;
it does not select a physical creeping path.

For the part \(\ell_j>D\log K/N\), (WA-j) and \(D\) give

\[
 E_j^{-1}N^4\int e^{2tNa\cdot Y_j}|a\cdot n|\,|w_j|^2ds_Y
 \le C_\eta e^{CNE^2}K^{11/3-2c_ID}.                        \tag{Tail}
\]

Choose \(D\) so that the displayed power is negative with a fixed margin.
This is uniform in all forward directions and is strong enough even for
the smallest normalization \(E_jN^{-4}\). Since \(NE^2\to0\), actual
root perturbations do not spend the exponential margin.

The intermediate strip \(R\le N\ell_j\le D\log K\) still needs the
actual logarithmic glancing expansion. (WA-j) alone does not control it
relative to \(N^{-4}\). Choose the finite source expansion order **after**
\(D\); the weight on this strip costs only a fixed power of \(K\).
4a §§2.4, 4 supply precisely this order-of-choices mechanism, including
the squared-error and complex-square transfers. Its angular version must
be written out in the new probe.

## 4. The first new estimate: a uniform complete two-tangency expansion

Let \(b_r=(r/2)^{1/3}\), \(p_r(u)=u r/b_r\), and use the exact \(J\) of
4a/afc. Thus \(J(p)=\int_{\mathbb R}e^{-2pu}|F(u)|^2du\),
\(F=\Psi/a_0\), with the native outgoing Airy contour and normalization.
For \(t\in I,c\in[\kappa,1]\), both \(p_{r_j}(tc)\) stay in a fixed
compact subset of \((0,\beta)\).

The concrete missing estimate to establish, as an intermediate step of
the one probe below, is

\[
\begin{split}
 \Pi_j(tN,a)={}&\left[
  \frac{4s}{N^3}J(p_{r_j}(tc))(E_{j,+}-E_{j,-})\right.\\
 &\left.\quad+\frac{2c}{b_{r_j}N^4}J'(p_{r_j}(tc))
                                      (E_{j,+}+E_{j,-})\right]I_2
       +\mathcal R_j,\\
 \sup_{t\in I,\ c\ge\kappa}
 \frac{\|\mathcal R_j\|}
 {(E_{j,+}+E_{j,-})(N^{-4}+|s|N^{-3})}&\longrightarrow0.
                                                               \tag{E}
\end{split}
\]

**(E) is not being quoted as proved.** It is stronger in angular scope
than the accepted complete-source limit. There is, however, a direct
route from the paid actual source machinery and (WA-j) to (E):

- At the upper/lower endpoint use \(\theta=\theta_\pm\pm u/N\),
  with \(u>0\) on shadow. Keep \(E_{j,\pm}\) exactly. On fixed \(u\)
  intervals the normal factor is \(\pm s+cu/N+O(|s|u^2/N^2+|u|^3/N^3)\).
  The remaining weight tends to \(e^{2tc r_j u}\). The current is
  \(N^{-1}e^{iKd\cdot Y_j}A_{r_j}(u)\), at leading order, where
  \(A_r(u)=-2iF(-b_ru)/b_r\).
- The accepted normalization gives
  \(\int e^{2tc r u}|A_r|^2du=8J(p_r(tc))/r\) and
  \(\int u e^{2tc r u}|A_r|^2du=2J'(p_r(tc))/b_r^4\).
  Including \(ds_Y=r\,du/N\) and the factor \(1/2\) from real-phase
  averaging gives exactly the two coefficients in (E).
- The original complex-square phase has derivative
  \(2K\rho_{K,j}\cos(u/N)/N\), of order \(N^2\), on each logarithmic
  chart. The same finite derivative bounds permit integration by parts.
  This controls \(\chi(\Pi_j)\), not just its trace. The two endpoint
  phases are treated separately and neither is reset.
- Root and chart errors on a logarithmic strip have sizes bounded by
  fixed powers of \(\log K\) times \(E+N^{-1}+NE^2\), after the indicated
  normalization. The extra angular quadratic weight term is
  \(O(|s|u^2/N)\), uniformly small there. Arbitrarily high fixed-order
  source remainders absorb the remaining fixed polynomial losses.
- On illumination, for \(c\ge\kappa\), the projection drops from the
  larger tangency height at a rate bounded below by a fixed multiple of
  \(\kappa\) times distance to the nearer endpoint, up to \(O(E^2)\).
  The bound \( |V-V_{GO}|\le C[K^{-1}+N^{-1}(1+N\ell_g)^{-2}]\)
  from 4a (16) gives integrable polynomial-times-exponential tails
  relative to \(E_j(N^{-4}+|s|N^{-3})\). The compact illuminated part
  is exponentially small in this normalization.
- The deep shadow is bounded absolutely by (Tail). The intermediate
  shadow uses the strict margin \(p_{r_j}(tc)<\beta\), the actual
  logarithmic expansion, and then \(R\to\infty\). Both real matrix
  encodings are controlled by the same positive error measure.

The last two items concern the complete wall, including the other
tangency and every negative signed arc. An unsigned local Gram cannot
replace them. The useful error inequality is

\[
 \|Q(w)Q(w)^T-Q(v)Q(v)^T\|\le |w-v|(|w|+|v|),
\]

integrated against the normalized measure
\(e^{2tNa\cdot Y_j}|a\cdot n|ds_Y\). Equivalently one must carry

\[
 \lambda_{\min}(B)=\tfrac12(\operatorname{tr}B-|\chi(B)|),\qquad
 \chi(B)=B_{11}-B_{22}+2iB_{12}.
\]

## 5. Quantitative forward overlap and dominance

The actual tangency jets give, uniformly throughout this sector,

\[
 b_+-b_-\ge(\epsilon/2)|s|-CE^2,
 \quad E_-/E_+\le2e^{-\epsilon|z|},\quad
 E_{j,\mathrm{unfav}}/E_j\le2e^{-2|z|}                       \tag{G}
\]

for sufficiently large \(K\). The constants 2 allow the uniformly small
longitudinal perturbation. Even at the largest allowed \(z=O(N)\),
\(E|z|=O(NE)\to0\). These are actual-height comparisons on the selected
sequence, not comparisons of unperturbed phases.

On the compact \(p\)-range in §4, \(J\) has a positive lower bound and
(J,|J'|) have finite upper bounds. The (J') coefficient may have
either sign. Its size relative to the favored \(4|s|J/N^3\) term is
bounded by \(C_{I,\kappa}/|z|\). Thus choose \(Z_*\) once so that

\[
 C_{I,\kappa}/Z_*,\qquad
 C_{I,\kappa}e^{-\epsilon Z_*},\qquad
 C_{I,\kappa}e^{-2Z_*}
\]

are all smaller than reserved fractions of that positive coefficient.
The three costs are respectively the signed first moment, the complete
inner matrix, and the adverse endpoint. After (E) is proved, its uniform
remainder consumes another reserved fraction. This would yield

\[
 \Delta\Pi(tN,a)\succeq c_{I,\kappa}\,E_+|s|N^{-3}I_2
 \quad(c\ge\kappa, |z|\ge Z_*).                            \tag{F}
\]

This is the required dominance **after** dividing by the outer
exponential; it is not an argument comparing two separately divergent
lower bounds. In particular, all negative outer pieces and the entire
inner source have been assigned a normalized cost.

For \(|z|\le2Z_*\), the scalar limit in afc gives
\(H_{r_+}-H_1\ge\epsilon m_I>0\). Its bounded-\(Z\) actual consumer,
under the complete estimate (WA-j), gives

\[
 \Delta\Pi\succeq(\epsilon m_I/2)N^{-4}I_2.
\]

The same \(K\)-threshold can be increased to serve both bounds, including
their fixed overlap. There is no use of \(Z=Z(K)\) in afc. For \(|z|\ge
Z_*\), \(F\) also implies a fixed positive multiple of \(N^{-4}\), since
\(E_+\ge e^{-CNE^2}\) and \(|s|N=|z|/t\ge Z_*/T\).

## 6. Transverse and backward sectors without a new shadow lower bound

**Transverse.** For \(|c|\le2\kappa\), the favored outer tangency has
\(a\cdot n=|s|\) bounded below. The chosen small \(\kappa\), the vertical
gap, and support convergence ensure fixed \(g_0>0\) such that its height
exceeds both the complete inner support and the highest outer point with
\(a\cdot n\le0\) by \(g_0\). For the latter comparison use
\(h_{K,+}(a)-\max_{a\cdot n\le0}a\cdot Y_+\ge\rho_*\), and the
bound \(h_{K,+}(a)-b_+\le\rho^*(1-|s|)\le4\rho^*\kappa^2\).
For the former use \(b_+\ge(1+\epsilon)|s|-CE\) and
\(h_{K,-}(a)\le1+(16/3)\delta+CE\).

On a fixed scaled glancing arc, the unweighted actual Gram of 459d is
at least \(cN^{-3}I_2\). The variation of \(tNa\cdot Y_+\) across it is
bounded uniformly for \(t\le T\). Keeping this positive arc and using
the complete-wall bound of 51d for both adverse terms gives the proposed
application

\[
 E_+^{-1}\Delta\Pi\succeq
       [c_TN^{-3}-2M e^{-2tNg_0}]I_2.                       \tag{Tr}
\]

It is positive uniformly for \(t\ge t_0\). This is the explicit signed
use of the Gram, with the extra height and normal inequalities paid.
It remains valid as \(c\to0\) from either side. It needs no divergent
small-(tc) limit of \(J(p_r(tc))\).

**Backward, including \(a=-d\).** Choose the fixed cap depth

\[
 r=\min\{g/4,\rho_*/16,\rho_*\kappa^2/128\}>0.
\]

If \(c\le-\kappa\), the outer support cap of depth \(r\) has
\(d\cdot n\le-\kappa/2\) and \(a\cdot n>1/2\). Indeed its normals
satisfy \(|n-a|\le\sqrt{2r/\rho_*}\le\kappa/8\). On this whole cap
the actual GO expansion is uniform:

\[
 w_+=e^{iKd\cdot Y_+}[2i,d\cdot n+O_\kappa(K^{-1})].
\]

A smooth cutoff in the cap gives a trace bounded below independently
of (a,K). Its leading complex-square integral is \(O(K^{-1/2})\)
uniformly, by a second-derivative oscillatory estimate in arclength:
\((d\cdot Y_+)''=-\kappa_{\rm curv}d\cdot n\) is bounded away from
zero on this cap. This expressly includes the stationary first derivative
at \(a=-d\). The actual-current error contributes \(O(K^{-1})\).
Consequently a uniform cap Gram \(\succeq c_{\kappa,r}I_2\) is a
bounded application of the paid source expansion, still to be included
in the worker argument.

Both adverse pieces lie below \(h_{K,+}(a)-4r\), by the support gap and
the radius bound. The resulting complete signed comparison is

\[
 e^{-2tN(h_{K,+}(a)-r)}\Delta\Pi
 \succeq[\tfrac12c_{\kappa,r}-2M e^{-6tNr}]I_2.             \tag{B}
\]

This pays the real-phase minimum and all remaining actual wall pieces.
It uses a fixed cap, so a uniform shrinking-cap Laplace asymptotic of the
whole current is unnecessary for this bounded comparison. If one instead
normalizes by the exact peak \(e^{2tNh_{K,+}(a)}\), the lower bound loses
\(e^{-2tNr}\), while the adverse bound loses \(e^{-8tNr}\); their overlap
is still explicit. No unweighted GO error is multiplied by an uncontrolled
shadow exponential.

## 7. One worker-ready candidate statement

The following is the **only proposed general statement**. It is an
unverified probe; (E), (Tr), and (B) above are its internal
estimate obligations, not separately proposed facts. Native inputs are
459d, 4a, afc, 0cd and 51d at the scopes in §1. Its explicit source
hypothesis is now supplied by accepted 16c7. Acceptance of that input
does not establish the new conclusion.

> **Candidate: uniform angular positivity below the outer threshold.**
> Fix \(k>0\), \(d\in\mathbb S^1\), \(\epsilon=1/1000\), and
> \(0<\delta\le\epsilon/40000\). Let \(B_\pm,Y_{K,\pm},A_{K,\pm}\),
> \(K=K_m,L=K/k,N=K^{1/3}\), \(r_+=1+\epsilon\), the actual unit-plane
> fields \(U_j\), normalized currents \(w_j\), and \(P_j\) be as in §1,
> with one complete balanced
> sequence selected before all parameters below. Let
> \(0<t_0\le T<t_c(r_+)=\lambda r_+^{-2/3}\). Suppose there are fixed
> \(\eta\in(0,1)\), \(C_\eta,K_\eta>0\), with
> \(1-\eta>T/t_c(r_+)\), such that, for both \(j=+,-\) and every sequence
> member \(K\ge K_\eta\),
> \[
> \int_{\partial Y_{K,j}}e^{2(1-\eta)N\Gamma_{K,j}}
>              |w_j|^2ds_Y\le C_\eta K^{7/3}.
> \]
> Here \(\Gamma_{K,j}\) is zero on illumination and is \(\lambda\) times
> the smaller of the two actual shadow integrals
> \(\int\rho_{K,j}^{-2/3}ds_Y\), and \(\lambda=\beta/2^{1/3}\) uses
> the first Airy zero normalization in §1. Then there exist
> \(c_I>0,K_I>0\), depending on the fixed geometry, interval, sequence
> bounds and source constants, but independent of \(m,t,a\), such that
> \[
> P_+(tN/L,a)-P_-(tN/L,a)
>       \succeq c_I k^2L N^{-4}I_2
> \quad(K_m\ge K_I, t\in[t_0,T], a\in\mathbb S^1).
> \]

A singleton interval is contained in a slightly larger compact subcritical
interval for the estimate construction. The sequence itself is never
reselected. The accepted (WA) theorem's fixed-\(\eta\) quantifier supplies
the displayed source hypothesis for every such \(I\).

## 8. Remaining debts, scope, and historical continuity

1. **Source status:** the final native readback of 16c7 pays the sharp
   estimate and its bounded-\(Z\) consumer. The initial failed fact-id
   lookup is recorded, not treated as a failed tool connection or a
   mathematical rejection. With only the earlier 0cd input,
   the same architecture can instead use
   \(\int e^{2\gamma N\ell_j}|w_j|^2ds_Y\le CK^{7/3}\) when \(T<\gamma\);
   this still requires the new uniform angular argument.
2. **First new mathematical estimate:** (E), including its normalized
   complete-wall remainder and \(\chi\)-bound. No existing fixed-\(Z\)
   statement is being promoted to it. The precise angular tail budget
   (Tail) and finite-order logarithmic matching make it executable.
3. **Remaining applications:** fixed transverse height separation and
   fixed illuminated-cap phase averaging must be included in the same
   complete proof. At a stationary backward phase, first-derivative
   integration by parts alone would be invalid.
4. **Overlap:** choose geometry and sequence first, then \(I,\eta,\kappa\),
   logarithmic cutoff and source order, coefficient bounds and \(Z_*\),
   and finally one maximum \(K_I\) for all four sectors. No threshold may
   depend on the direction being tested. A larger required fixed cutoff
   can be accommodated before taking that maximum.
5. **Not covered:** \(t\downarrow0\), \(t\uparrow t_c(r_+)\), growing \(t\),
   the supercritical interval, and all weights for a single finite pair.
   Neither the unverified compact candidate nor 0535's \(S\)-dependent
   geometry is used. The explicit small \(\delta\) here pays elementary
   support margins; it is not a new numerical certificate or a claim
   about the compact-weight tensor.

The distinction in [pressure_global_coverage_audit.md](pressure_global_coverage_audit.md),
§§2–4, remains essential: a general shadow cap theorem concerns a different
consumer. Here strict subcritical action makes the **complete** shadow
away from logarithmic endpoint strips an error, uniformly after the
correct normalization. Therefore CAP_N and a global two-path lower bound
are not prerequisites. Once that strict margin is lost, this screen gives
no replacement for the independent cap/phase problem identified there.

The high-confidence historical baselines remain those precisely mapped in
[planar_positive_history_coverage.md](planar_positive_history_coverage.md)
(R017 row and the L11–L12 linkage) and
[c093_c095_positive_interfaces.md](c093_c095_positive_interfaces.md)
(the W interface and joint strict-margin mechanism). R017 requires the
complete signed pressure and physical source compensation. C093–C095
motivates choosing one actual response/geometry before every later
threshold and preserving a strict margin through full source transfer.
The present argument reuses those architectural lessons and the native
two-dimensional source inputs; it imports no three-dimensional theorem,
additional incidence, measured datum, or equal-far-field construction.

This probe is separate from max's bounded-\(z\) outer-critical crossing,
max3's exact-action polynomial extension, sub3's BULK defect question,
sub2's global source review, and max2's sharp-action acceptance task. It requests no
new actor or submission. The main problem and the all-weight auxiliary
pressure question both remain open.

## Reading record

- Read the fixed problem, current guidance, assigned task, and current
  operator language preferences. Historical OPERATOR output was partly
  truncated; no legacy stage instruction was used.
- Read the old coverage audit §§1–3 through the growing-\(z\) coverage row
  and all relevant §4 cap-versus-pressure/transfer distinctions; those
  passages were reread in bounded outputs after an initial long output
  truncated. Read the C093–C095 interface map, and the planar map's
  introductory scope/table including R017; no historical corpus reproof.
- Native no-project-argument reads: full statements of 459d, 4a, afc,
  0cd and 51d; targeted proof portions of 4a listed above and 51d
  §§1–2, 5–6. No claim to have reread their entire proofs.
- Read max2's exact whole-gate assignment and the frozen adopted WA
  statement; successful GM read of a0b22 supplied its complete candidate
  statement and unverified metadata. Its long proof/audit was not
  re-reviewed in this screen. The final native fact search then found
  16c7be934476f547, whose complete accepted statement was read and used
  to update all source-status conclusions. No shadow source fact was
  assumed missing because a GM identifier was not a fact identifier.
- Applied the statement-writing skill only to the final candidate's
  hypotheses, quantifiers, and conclusion. No candidate here has passed
  a gate, and no previous report was edited.
