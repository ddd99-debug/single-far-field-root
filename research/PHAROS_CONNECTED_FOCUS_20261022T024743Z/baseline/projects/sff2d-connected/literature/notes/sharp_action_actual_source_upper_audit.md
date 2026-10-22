# Sharp curvature-action UPPER control of the actual full current

2026-10-21 UTC (completed 2026-10-22 Asia/Shanghai), sub3.
Bounded primary-source/mechanism audit; **AUTHOR advice,
not a fact or a second W11 verification**. The corrected current allocation
is retained: max2 owns the sole W11 gate, max3 the general physical entrance,
and max the independent scalar Airy question. No actor, submission,
mathematical computation, allocation change, physical construction, or
outward publication was made.

**Verdict.** I did not find a fully applicable printed theorem giving
`W_action` for this complete coefficient-one plane current. Hargé–Lebeau's
actual Lemma 6 has the sharp Airy constant, but its complex spectral curve
and specially related weights prevent its direct substitution into W11.
The desired estimate is **unproved here, not shown impossible**. There is a
checkable mechanism beyond a formal creeping-mode prediction: the frozen
complex-normal Airy operator has a quantitative numerical-range gap with
exactly the proposed constant, and W11's exact weighted energy retains the
two curvature contributions that produce that constant. The missing step
is a uniform estimate for the full variable-coefficient conjugated
Dirichlet operator. Its precise bounded formulation is below.

The changed weight introduces no new source-limit problem into W11's
existing outgoing-layer attachment. Its full residual bounds remain
compatible with this weight. This is a conditional transfer of the source
argument currently **IN GATE**, not a claim that W11 or the sharp estimate
has already been accepted. Merely stating the new operator lemma is not
counted as mathematical progress.

## 1. Exact objects, family, and the one consumer

Use the finite-list family in accepted **51d952a7eaff5c6e**:

\[
 B=aRB_j+z,\qquad 1\le j\le m,\quad
 0<a_0\le a\le a_1^{\rm scale}<\infty,\quad
 R\in SO(2),\quad |z|\le Z_0.
\]

Each fixed reference boundary is a complete analytic embedded Jordan
curve of strictly positive curvature. The notation \(a_1^{\rm scale}\)
above is unrelated to the Airy zero below. Let \(s\) be arclength,
\(\kappa=1/\rho>0\), \(\nu\) the material-to-exterior normal, and
\(\alpha\in\mathbb S^1\) any incidence. All uniformity assertions below
refer to this finite list, compact similarities, and the full incidence
circle. They do not cover an arbitrary analytic shape class or the
general nonconvex geometries of the fixed PROBLEM.

The actual total field is
\[
 U=p+s_{\rm out},\quad p(x)=e^{iK\alpha\cdot x},\qquad
 (\Delta+K^2)U=0,\quad U|_{\partial B}=0,
 \qquad w=K^{-1}\partial_\nu U.
\]
The scattered part satisfies the two-dimensional outgoing condition.
The incident coefficient and phase are unchanged. The accepted input used
for the source attachment is precisely
\(\|\partial_\nu U\|_{L^2(\partial B)}\le CK\), from 51d(2).
Its cap lower bound is at the \(e^{-CK}\) scale, not the present action
scale. No other conclusion of 51d supplies the sharp upper estimate.

Let \(-a_1\) be the first negative zero of Ai, and put
\[
 \beta=\frac{\sqrt3}{2}a_1,\qquad
 \lambda=2^{-1/3}\beta,\qquad N=K^{1/3}.
\]
The illuminated arc is \(\{\alpha\cdot\nu\le0\}\). On the shadow arc,
\(S_+(s),S_-(s)\) are the integrals of \(\kappa^{2/3}\,ds\) along its
two paths from the actual tangencies. Define
\[
 \Gamma(s)=\lambda\min(S_+(s),S_-(s)),\qquad
 \Gamma=0\text{ on illumination}.
\]
The target is, for every fixed \(0<\eta<1\),
\[
 \int_{\partial B}e^{2(1-\eta)N\Gamma}|w|^2ds
       \le C_\eta K^{\mu_\eta}.                 \tag{WA}
\]
For \(\eta\ge1\), the accepted unweighted norm already suffices.
Constants and frequency thresholds may depend on \(\eta\) and the fixed
family, but not on \(K,B,\alpha\). In particular, \(\eta\) is not chosen
after \(K\).

Similarity covariance is exact: \(ds\) scales by \(a\), curvature by
\(a^{-1}\), and the action by \(a^{1/3}\). Thus \(K^{1/3}\Gamma_B\)
becomes \((aK)^{1/3}\Gamma_{B_j}\). The normalized current becomes the
reference current at frequency \(aK\), incidence \(R^{-1}\alpha\), times
the unit-modulus factor \(e^{iK\alpha\cdot z}\). No extra plane amplitude
or remote-source normalization is needed.

The consumer is W12, **GM952f6762fe407e30**, §§1–2, 4, 8–9, at AUTHOR
level. On the one sequence of accepted **459d8bd60c5aab79**, its formal
action geometry says that for \(T<t_c(r_+)\), a fixed \(\eta>0\) can be
chosen so that
\[
 (1-\eta)\Gamma_{K,j}-T d\cdot Y_j
       \ge c_T\ell_j-O(E_K^2),\qquad c_T>0.       \tag{C}
\]
Here the geometry and the exact sequence must remain those of 459d;
W12's action inequality itself is not an accepted input. Conditional on
that inequality and the relevant source gates, (WA) bounds the part
\(\ell_j>D\log K/N\) of W12's scaled absolute pressure tail by
\[
 C_{T,Z,\eta}K^{\mu_\eta+4/3-2c_TD}e^{O(NE_K^2)}.
\]
Choose \(D\) once, then a sufficiently high fixed algebraic expansion
order on the remaining logarithmic strip, as in W12 §4. This is why a
finite polynomial loss is enough for tightness (T) on every compact
\([t_0,T]\subset(0,t_c(r_+))\). The upper bound alone, applied directly
at \(R/N\), would leave an uncontrolled power of \(K\); the logarithmic
matching is essential.

This use does not resolve the scalar middle-interval sign of J, CAP_N,
global-shadow phase separation, supercritical signed differences,
all-angle positivity, or S_W. Accepted **a857c2f17dbf9392** remains at its
stated sub-Airy range, with a fixed exponent loss. Nothing here upgrades
that accepted statement.

## 2. Hargé–Lebeau: the exact primary input and its restrictions

Thierry Hargé and Gilles Lebeau, *Diffraction par un convexe*,
Inventiones Mathematicae **118** (1994), 161–196,
[DOI 10.1007/BF01231531](https://doi.org/10.1007/BF01231531).
Version used: the published French article in the saved
[GDZ scan](../papers/harge-lebeau-1994-gdz.pdf), not the 1993 preprint.
The saved `.txt` contains the cover/terms, not usable mathematical text;
the passages below were read from page images.

### Domain and operator

The paper assumes a bounded smooth strictly convex obstacle in
\(\mathbb R^n\), with all principal curvatures positive; dimension two is
included. Its curvature symbol \(\widetilde\rho\) denotes the *least
curvature*, hence equals our \(\kappa\) in dimension two, not our radius
\(\rho\).

In §3, pp.168–169, the operator is \(P=\Delta+Q_1\), with a specified
Euclidean normal-coordinate principal symbol. Its coefficients are
smooth tangentially and holomorphic in normal distance on a neighborhood
of a fixed collar. The deformation of §3.2, p.173, (26), is fixed and
equals \(l'=e^{-i\pi/3}l\) near zero; its derivative stays in a strictly
lower complex sector, with the positivity conditions in (26). The
Dirichlet realization \(P_\Sigma^D\) is on the finite cylinder
\([0,l_0]\times\partial\theta\), with zero traces at **both** ends and
real measure \(dl\,d\sigma(y)\). It is not the full outgoing exterior
real-frequency operator.

### Lemma 6, p.176, equations (37)–(38)

To avoid confusing its spectral parameter with our action constant, write
it as \(\Lambda\), and write the paper's first Airy-zero modulus as
\(a_1\). Let \(\psi_0\) be real Lipschitz with \(|d\psi_0|\le1\) a.e.,
let \(G\in C^2(\mathbb R;\mathbb R)\), and put
\[
 \psi_1=G(\psi_0),\qquad
 \psi=\psi_0+e^{-i\theta/3}h^{2/3}\psi_1,
 \qquad \phi=e^{i\theta/2}\psi/h.
\]
For fixed \(0<\nu<1/3\), the lemma supplies \(c_0,E_0>0\), and for
each \(E\ge E_0\), positive \(h(E),D(E)\), such that if
\[
 \begin{split}
 G'(\psi_0)|d\psi_0|^2
  &\le a_1 2^{-1/3}\widetilde\rho^{2/3}
           +c_0E(1-|d\psi_0|^2)\quad\text{a.e.},\tag{HL37}\\
 |\Lambda|&=h^{-2}+h^{-(2-\nu)},\qquad
 \arg\Lambda=\theta=\pi-2Eh^{2/3},
 \end{split}
\]
then, for \(0<h\le h(E)\),
\[
 \|e^\phi(\Lambda-P_\Sigma^D)^{-1}g\|_2
 \le D(E)|\Lambda|^{-2/3+\nu/2}\|e^\phi g\|_2.
                                                        \tag{HL38}
\]
The modulus in the spectral power records the real norm bound. These
are fixed-weight, fixed-operator constants; the proof explicitly tracks
the multiplier and its first derivatives. It is not a statement uniform
over arbitrary \(h\)-dependent choices of \(G\).

### What in its proof actually preserves the constant

The Airy inequality in §2.2, p.166, (7), uses the first zero with a small
loss: for \(b\le a^2(a_1-h)\), the form with potential
\(h^{-2}(a^3l-bh^{2/3})\) is nonnegative on its specified interval
of length \(\asymp h^{2/3}|\log h|^{2/3}/a\), with a zero trace at
zero. This is quantitative ground-state information, not merely absence
of an Airy pole.

In Lemma 6 the multiplier is
\[
 m=1+2l'\widetilde\rho-e^{-i\theta/3}h^{2/3}\sigma,
 \qquad \sigma=(1+2l'\widetilde\rho)G'(\psi_0).
\]
The relation \(\psi_1=G(\psi_0)\) cancels a leading cross term in (47).
Positivity of the imaginary tangential metric gives the square completion
(48). Equations (49)–(51) then reduce the remaining normal form to the
Airy inequality; \(E\) is chosen large enough, and only subsequently
\(h\) small enough, to control the remainders. The retained coercivity is
of order \(h^{-4/3+\nu}\). These steps, especially the multiplier
cancellation and the dependence on its derivatives, are indispensable.

For a unit-speed local \(\psi_0\), (HL37) allows the action derivative
\(a_1 2^{-1/3}\kappa^{2/3}\) in \(\psi_1\). The real part of its
contribution to \(\phi\) is multiplied by
\(\cos(\theta/6)\to\sqrt3/2\), giving **exactly**
\(\lambda\kappa^{2/3}\). This confirms the constant at the level of a
genuine weighted energy argument.

### Why it does not already prove (WA)

1. **The spectral curve is different.** After matching the real part to
   \(-K^2\), the imaginary displacement is of order \(EK^{4/3}\).
   The bound (HL38) is of size \(K^{-4/3+\nu}\); the direct resolvent
   perturbation product is of order \(EK^\nu\), not a small quantity.
   One cannot simply set \(E=0\): the lemma requires \(E\ge E_0\), and
   its proof uses the associated positive terms. Its additional radial
   shift must also be accounted for when identifying \(K\).
2. **Its weight is not just the action weight.** For fixed weights,
   \[
   \Re\phi=h^{-1/3}\bigl(E\psi_0+
                   \cos(\pi/6)\psi_1+o(1)\bigr).
   \]
   The \(E\psi_0\) contribution is matched to the displaced spectral
   curve in the time-domain proof. It cannot be silently removed at
   real frequency. The two terms also obey the special functional
   relation above; a global two-path tent is not automatically such a
   pair for variable curvature.
3. **Uniform smoothing is not supplied by the statement.** If weights
   depending on \(K\) are inserted into (HL38), the bounds involving
   \(G''\), \(m\), and \(dm\) have to be tracked. Citing the fixed-G
   statement does not do this, even though some scaled derivative errors
   may in fact be small.
4. **The source is different.** Neither Lemma 6 nor the resulting
   time-domain Neumann kernel is the coefficient-one incident plane's
   complete normal current. A source attachment remains necessary.

Lemma 5, pp.174–176, has the sharp unweighted cubic spectral region,
with coefficient \(a_1\cos(\pi/6)(2\kappa_{\min})^{2/3}\) and a strict
inequality in its constant. It does not supply the variable tangential
action estimate. Lemma 3, pp.171–173, permits a more general pair of
weights but works in a sector bounded away from \(\arg\Lambda=\pi\).
Neither eliminates the preceding real-frequency issue.

Theorems 1–2, pp.162–163, concern the causal wave Dirichlet-to-Neumann
kernel and Gevrey rates. In the proof on pp.192–193, the points are fixed,
an action loss \(\varepsilon\) is chosen, and then \(M(\varepsilon)\)
and \(E\) are chosen. The final time-kernel estimates do not assert (WA)
uniformly down to its moving glancing interface. Proposition 1, p.180,
has an explicit curvature-action bound for an exterior Green kernel in
fixed sectors away from the negative spectral axis; it likewise does not
give the required real-frequency plane-current theorem.

The previously read DGS07 upper-bound consequence of ZF is retained as an
affirmative upper result. Its displayed unspecified decay constant is not
an identification of the sharp variable-curvature weight (WA). Conversely,
the earlier unpaid *complex two-path remainder* transfer must not be used
to deny that published upper result. No new access to the cited remote-source
appendix is claimed here.

## 3. The sharp condition for W11's actual operator

Use the notation of adopted W11, **GM578a07fe9dbc4740**, §§1–3:
\[
 \omega=e^{i\pi/3},\quad A=1+\omega\kappa(s)t,\qquad
 P_K=-\omega^{-2}A^{-1}\partial_t(A\partial_t)
       -A^{-1}\partial_s(A^{-1}\partial_s)-K^2.          \tag{P}
\]
The domain is the periodic cylinder \(C_b\), with
\(\mathcal D=H^2(C_b)\cap H^1_0(C_b)\); the zero traces are at
\(t=0,b\). Here \(H^1_0\) imposes no artificial cut in the periodic
arclength direction. Norms use real \(ds\,dt\).

For a real smooth weight \(\Phi(s)\), set
\[
 Q_{K,\Phi}=e^\Phi P_Ke^{-\Phi}
 =P_K+2A^{-2}\Phi'\partial_s
       +A^{-1}\partial_s(A^{-1}\Phi')-A^{-2}(\Phi')^2.
                                                        \tag{Q}
\]
The term \(2\Phi'\partial_s\) has size \(K^{4/3}\) on tangential
frequencies \(\pm K\). It has the same order as the normal Airy
coercivity. Increasing W11's small \(\gamma\) to \(\lambda\) is not
a lower-order perturbation, regardless of how large \(K\) becomes.

### A useful exact identity for the changed weight

Directly integrating (Q) once in \(s\) gives, for \(v\in\mathcal D\),
\[
 \begin{split}
 -\Im\int A Q_{K,\Phi}v\,\bar v
 ={}&\frac{\sqrt3}{2}\int\left[
 (1+\kappa t)|v_t|^2+
 \frac{\kappa t}{|A|^2}|v_s|^2+
 K^2\kappa t|v|^2-
 \frac{\kappa t}{|A|^2}(\Phi')^2|v|^2\right]\\
 &-2\int\Re(A^{-1})\Phi'\Im(v_s\bar v).
 \end{split}                                            \tag{E}
\]
All integrals are over \(C_b\). The cancellation follows from combining
\(2A^{-1}\Phi'v_s\bar v\) with
\(\partial_s(A^{-1}\Phi')|v|^2\). In particular, **no \(\Phi''\)**
remains in this exact imaginary quadratic form. Curvature derivatives
have not been deleted: the divergence form performs their cancellation.
They will still occur in localization and higher regularity estimates.

At \(|D_s|\simeq K\), the two positive curvature terms in (E) give
\(2\kappa K^2t\), to leading order. Discarding the tangential one, as
is permissible for W11's small-rate estimate, loses a factor relevant
to the sharp constant. Replacing the elementary constant in W11's
Airy inequality by \(a_1\) alone does not restore that missing factor.

### Frozen normal operator: spectral AND norm information

Freeze \(\kappa>0\), put \(t=K^{-2/3}y\), write the tangential
frequency as \(\xi=\epsilon K+N\zeta\), \(\epsilon\in\{+1,-1\}\),
and set \(a=\Phi'/N\). The leading operator after division by
\(K^{4/3}\) is
\[
 \mathcal M_{\kappa,\epsilon}(\zeta,a)
   =e^{-2\pi i/3}\mathcal H_\kappa
           +2\epsilon\zeta+2i\epsilon a,
 \qquad \mathcal H_\kappa=-\partial_y^2+2\kappa y.       \tag{M}
\]
On \(L^2(0,\infty)\), impose Dirichlet at zero and the domain
\(H^2\cap H^1_0\) with \(yv\in L^2\). The rotated normal choice is
the outgoing one. \(\mathcal H_\kappa\) is self-adjoint with lowest
eigenvalue \(a_1(2\kappa)^{2/3}\). Therefore, if
\[
 |a|\le(1-\eta)\lambda\kappa^{2/3},                   \tag{S}
\]
then for every real \(\zeta\) and either orientation,
\[
 \begin{split}
 -\Im\langle\mathcal M v,v\rangle
 &\ge 2\eta\lambda\kappa^{2/3}\|v\|^2,\\
 \|\mathcal M^{-1}\|_{2\to2}
 &\le (2\eta\lambda\kappa^{2/3})^{-1}.                \tag{G}
 \end{split}
\]
The identity of constants is
\((\sqrt3/2)a_1(2\kappa)^{2/3}=2\lambda\kappa^{2/3}\).
The same lower bound holds for a finite rescaled normal interval with
an additional Dirichlet end, by the Dirichlet form inequality.

The derivation of (M) as a leading expansion initially keeps the scaled
detuning \(\zeta\) bounded. Its displayed norm estimate is then a property
of that model for every real \(\zeta\). This does not make all omitted
terms uniformly small for arbitrarily growing detuning. In a wider
\(|\xi/K-\epsilon|<\delta\) band, retain the full real tangential
detuning and use (E) and relative potential estimates; do not discard
\(N^2\zeta^2\) as a uniformly lower-order term.

This is more than locating the first Airy pole: \(\mathcal M\) is a
scalar complex multiple of a self-adjoint operator plus a scalar, so
(G) is an actual resolvent-norm bound. It does not hide exponential
pseudospectral growth. The full operator (Q) is not normal, and its
resolvent norm still has to be proved; the location of its eigenvalues
alone would not suffice.

At \(a=\lambda\kappa^{2/3}\) and the unfavorable orientation, the
first Airy eigenvalue can be cancelled by a real choice of \(\zeta\).
Thus this coercive model needs the fixed \(\eta\) gap. This observation
does not prove failure of a physical-current upper bound at the endpoint;
it identifies the limit of this particular uniform inverse argument.

## 4. Path-switch/glancing smoothing and the error budget

Smooth in **action arclength**, not ordinary arclength. Define a periodic
coordinate \(x\) by \(dx/ds=\kappa^{2/3}(s)\). In that coordinate let
\(g(x)\) be distance to the illuminated arc: zero there, and the minimum
of the two shadow distances elsewhere. It is a periodic 1-Lipschitz tent,
and \(\Gamma=\lambda g\). Let \(g_N\) be convolution with a fixed
nonnegative periodic mollifier at scale \(N^{-1}\). Then
\[
 |g_N-g|\le C/N,\qquad |g_N'|\le1,\qquad
 |g_N^{(j)}|\le C_jN^{j-1}\quad(j\ge2).
\]
For
\[
 \Phi_{K,\eta}(s)=(1-\eta)\lambda N g_N(x(s)),          \tag{W}
\]
one has
\[
 |\Phi_{K,\eta}-(1-\eta)N\Gamma|\le C_\eta,
 \quad |\Phi'_{K,\eta}|\le(1-\eta)\lambda N\kappa^{2/3},
 \quad |\Phi''_{K,\eta}|\le C_\eta N^2.                \tag{Wb}
\]
All higher fixed derivatives have the corresponding \(O(N^j)\) bound.
The common curvature and length bounds give uniform constants as the
incidence and similarity parameters move. Both glancing corners and the
action-path switch are handled together; no assertion of smoothness of
the unsmoothed minimum is made. Smoothing changes the exponential norm
only by a fixed multiplicative constant. Ordinary arclength convolution
would require an extra check of the curvature-dependent slope bound;
the action coordinate gives it directly.

The following is an error budget for a proposed proof, **not a completed
global estimate**:

| Term or region | Scale/control needed against the gap \(c\eta K^{4/3}\) |
| --- | --- |
| Principal weighted drift \(2\Phi'\partial_s\) | Order \(K^{4/3}\); it must be included in (E)/(M), not absorbed as a small perturbation. |
| \((\Phi')^2\), \(\Phi''\) in (Q) | Coefficients \(O(K^{2/3})\); the latter cancels in (E). Both are lower order for the inverse/regularity estimates. |
| Metric Taylor errors in a collar of fixed width \(b\) | Relative form errors \(O(b)\) against normal energy and the positive \(tK^2\) and \(t|D_s|^2\) terms. Choose \(b=b_\eta\) small first. A coefficient bound alone is not an operator-norm proof. |
| Curvature variation on a fixed tangential chart of width \(\delta\) | Relative \(O(\delta)\) errors; choose \(\delta=\delta_\eta\) small first. Preserve both curvature terms. |
| Frequencies \(|\xi/K-\epsilon|<\delta\) | Replacing \(D_s\) by \(\epsilon K\) in the leading form costs \(O(\delta K^{4/3})\), together with relative potential errors. The uniform Airy bound then has a reserved part of the \(\eta\) gap. |
| Fixed spatial partitions | Tangential commutators have characteristic size \(O_\eta(K)\), below \(K^{4/3}\), once the accompanying derivative bounds are established. |
| Rapid slope change at a smoothed cusp | For \(a(s)=\Phi'/N\), \(a'=O(N)\). Commutation with a smooth cutoff in \(D_s/K\) has scale \(K^{-1}a'=O(K^{-2/3})\); applied to the principal weighted drift this gives \(O(K^{2/3})\). Finite higher derivatives obey the same scaled hierarchy. A rigorous operator bound, not just this symbol count, is required. |
| Tangential frequencies separated from \(\pm K\), and high normal frequencies | Need a uniform parameter-elliptic Dirichlet estimate for the exact complex coefficients and conjugation. A model estimate only on the characteristic band does not control arbitrary forcing. |

In particular, cutting the *solution* into pieces of tangential width
\(N^{-1}\) would create a commutator of size \(NK=K^{4/3}\), which is
not automatically paid by a fixed small \(\eta\). Keep the weight
smooth on that scale, but use fixed geometric charts and keep its varying
slope in the form. This distinction matters at both glancing and the
path switch. The two propagation orientations must remain present.

A plausible order of choices is: fix \(\eta\); reserve portions of the
model gap; choose \(b_\eta,\delta_\eta\); establish the complementary
elliptic and localization estimates; then take \(K\ge K_\eta\) to absorb
the lower powers. No condition requires \(\eta\) to shrink with \(K\).

## 5. The bounded missing lemma

**Candidate only — sharp real-frequency collar inverse.** For the family
in §1 and the explicit weights (W), does there exist a fixed
\(b_\eta>0\), \(K_\eta\), and \(C_\eta\), uniform over that family and
incidence, such that the exact operator (Q) on \(\mathcal D\) satisfies
\[
 \|v\|_2\le C_\eta K^{-4/3}\|Q_{K,\Phi_{K,\eta}}v\|_2
       \quad(K\ge K_\eta)?                              \tag{L}
\]
The proposed proof is the numerical-range Airy bound (G), implemented
through the exact form (E), both tangential characteristic bands, and the
complementary parameter-elliptic estimate, with the errors in §4 paid.
The first unpaid arrow is precisely that **uniform localization and
gluing for the full operator**, including its boundary domain. A pole
calculation, formal first-mode approximation, or analyticity statement
is not a replacement.

The inverse exists for each fixed \(K\) once the unweighted W11 inverse
is available: smooth multiplication by \(e^\Phi\) preserves the
Dirichlet domain and gives an exact similarity. This observation proves
neither (L) nor any uniform polynomial bound. Alternatively, a proof
independent of W11 must include the corresponding Fredholm/domain or
adjoint argument for surjectivity.

If (L) holds, fixed-coefficient elliptic regularity for the differential
part of (P), with the added first-order \(O(N)\) and zeroth-order
\(O(N^2)\) terms absorbed by interpolation, gives
\[
 \|Q_{K,\Phi}^{-1}f\|_{H^2}\le C_\eta K^{2/3}\|f\|_2.\tag{L2}
\]
For the consumer, even a weaker uniform *finite polynomial* inverse
bound, with polynomial trace regularity, would suffice. Failure to obtain
the displayed optimal Airy power by one localization scheme would not
refute (WA). This is a bounded operator problem on a fixed finite collar,
not another request to construct or normalize a two-path physical field.

## 6. Attachment to the ACTUAL complete source

This section checks what changes with the weight; it does not rerun the
W11 gate. Adopted W11 §§1–3 already use the complete representation
\[
 s_c(X(s)+\omega t\nu(s))
  =-\int_{\partial B}\frac{i}{4}
     H_0^{(1)}\!\left(K\sqrt{(X(s)+\omega t\nu(s)-y)^2}\right)
          q(y)\,ds_y,\qquad q=\partial_\nu U.           \tag{A}
\]
The branch is continued from the real exterior and has positive imaginary
square root. Global convexity places the radicand in the upper half-plane.
The complete \(q\), not an independently selected mode or density,
appears in (A). Its accepted \(L^2\) bound yields fixed-positive-depth
decay polynomial times \(e^{-cK}\).

The adopted source proof has sectorial \(H^2\) membership at each fixed
\(K\), the actual exterior zero trace, and
\(\partial_t(p_c+s_c)|_{t=0}=\omega q\). These are the domain and trace
facts needed to apply the inverse; a formal outgoing Airy function alone
would not provide them. W11's sectorial attachment remains subject to its
one current gate. The new weight is smooth and independent of \(t\), so
it neither changes the jump side nor creates an extra normal-trace term.

Using W11's cutoffs, write its actual collar field and exact residual as
\[
 U_c=\zeta(t)s_c+
       [(1-\chi_N(s))\eta_0(t)+\chi_N(s)\eta_1(t)]p_c,
 \qquad P_KU_c=f_K=[P_K,\zeta]s_c+[P_K,\eta_{\rm cut}]p_c,
\]
where \(\eta_{\rm cut}\) is the bracketed plane cutoff, distinct from
the fixed loss parameter \(\eta\).
It has zero traces at both cylinder ends and derivative \(\omega q\)
at zero. The same four exhaustive residual classes behave as follows
under (W):

| Complete residual class | Bound with the sharp action weight |
| --- | --- |
| Scattered-layer cutoff at fixed positive depth | \(e^{\sup\Phi}\le e^{CN}\), dominated by the exact layer's \(e^{-cK}\). |
| Normal derivatives of \(\eta_0(Kt)\) | Supported in \(t=O(K^{-1})\), on illumination or \(\ell\le2/N\); the weight is bounded there. Weighted \(L^2\) cost \(O(K^{3/2})\). |
| Tangential derivatives of \(\chi_N\) | Supported in two shadow strips of length \(O(N^{-1})\); again the weight is bounded. Weighted \(L^2\) cost \(O(K^{7/6})\). |
| Normal derivatives of \(\eta_1\) on shadow | At fixed positive depth, the exact plane has modulus \(\exp[-cK(\alpha\cdot\nu)]\), with \(\alpha\cdot\nu\ge c\ell\). Since \(\Gamma\le C\ell\) and \(\ell\ge1/N\) here, the weighted term is polynomial times \(e^{-cK^{2/3}+O(1)}\). |

Thus the same full-source construction has
\(\|e^\Phi f_K\|_2\le C_\eta K^{3/2}\), conditional on the adopted
attachment. No truncation of a creeping expansion or limiting passage
from a distant Green source has entered. A narrower fixed collar
\(b_\eta\) changes constants and thresholds, not these powers.

If (L2) is established, apply it to \(e^\Phi U_c\), take the normal
trace, divide by \(K\), and use (Wb). The result is
\[
 \int e^{2(1-\eta)N\Gamma}|w|^2ds
          \le C_\eta K^{7/3}.                           \tag{Transfer}
\]
This is the exact conditional source arrow. The exponent \(7/3\) is a
convenient consequence of the stronger candidate (L); it is not asserted
as a proved sharp-weight norm, nor is that polynomial exponent necessary
for W12.

## 7. What is genuinely resolved by this audit, and what is not

The primary-source question has a definite answer: Lemma 6's sharp
constant is real quantitative information, but its hypotheses are not
those of (WA). The spectral displacement cannot be removed by the
naive small-resolvent-perturbation argument. The new checks identify the
two curvature terms needed for the constant, an exact weighted form with
no weight Hessian, the normal-model resolvent-norm gap, and an
action-coordinate smoothing with the correct pointwise slope. These are
mechanism checks, not acceptance of a global estimate.

The one warranted next proof question is (L), or a polynomial version
strong enough for the same trace transfer, on the exact W11 cylinder.
The task is to pay the localization/complement estimates while retaining
the fixed \(\eta\) margin. It does not require repeating W11's existing
source verification, the scalar J investigation, or the formal geometry
of W12. No new assignment is issued by this note.

The global-shadow lower/phase obstruction remains independent and
visible: even an affirmative (WA) only controls \(|w|^2\) from above.
It does not prevent a small or cancelling two-path current, or control
the smallest real two-phase cap Gram eigenvalue. ZF83/84 and BB72/BK74
retain their earlier normalization/source-limit qualifications; no
unread theorem has been upgraded and no three-dimensional formula has
been imported. R017's complete signed pressure and C093–C095's
same-plane joint-feedback roles are unchanged.

## 8. Reading and provenance ledger

| Item | Actual reading in this bounded continuation |
| --- | --- |
| Fixed context | Project `PROBLEM.md`; current `expert_guidance/GUIDANCE.md`; current operator reporting preferences. No worker-local memory. |
| Native inputs | Fresh MCP `fact_get` statements, without proofs, of 51d952a7eaff5c6e, 459d8bd60c5aab79, a857c2f17dbf9392. No new correctness review. |
| W12 | Fetched GM952f6762fe407e30; read local §§1–2, 4, 8–9, including the exact (T), (WA), action geometry and its AUTHOR status. No independent scalar-sign investigation. |
| W11 | Fetched GM578a07fe9dbc4740; read adopted proof §§1–3, through the full residual and trace transfer (lines 1–322), only to identify the operator and changed-weight interface. Read the entire prior `w11_actual_source_bridge_audit.md`. No second gate. |
| HL94 primary | Visually read printed pp.161–181 and 191–196. In particular: Airy inequality p.166; operator/domain and weighted identity pp.168–169; Lemma 3 pp.171–173; contour (26) p.173; Lemmas 4–6 and the complete Lemma 6 proof pp.174–179; Proposition 1 pp.180–181; application of Lemma 6 pp.192–193. Pages 182–190 were not read in this continuation; no claim of a complete-paper read. |
| HL94 document handling | Reused saved PDF and existing page images; rendered only missing pp.169–173. The `.txt` has no mathematical body. These were document-viewing operations, not mathematical computation. |
| Previous source notes | Read the relevant HL section of `logarithmic_glancing_primary_source_audit.md`; reread outgoing-root/action normalization and source-limit/phase qualifications in `creeping_constants_normalization_audit.md` and `two_phase_creeping_source_audit.md`. The ZF/BB/BK primary reading recorded there is inherited, not claimed freshly repeated. |
| Version check | A bounded exact-title/author/correction web search confirmed the 1994 published identity and revealed no correction in the returned sources. Current direct web opens of the catalogue/DOI failed; the saved primary scan supplied the mathematics. This is not an exhaustive assertion that no erratum exists. |
| Deliberately not repeated | The global pressure coverage map, DGS Appendix A.2 access search, physical counterexample construction, allocation, native verification, and outward publication. |

The first MCP calls with an explicit project argument returned an error;
the project-pinned calls without that argument succeeded. The entries and
fact statements cited above are the successful native readbacks, not an
inference from the failed calls.

SHA-256 bindings of the local objects inspected:

```text
6eff99f5f7fbf05ae16b8f15f378cf6af233d78976955d4943e9b080011cad86  harge-lebeau-1994-gdz.pdf
bcbcbfa63d5392a289c3ea7c40523b33c0029631d8bd5d1da0e061024dad8d85  workers/max2/drafts/W11_adopted_proof.md
2711001bccf6865fef6ac634d7c393408f1539910b469f742254afddcd158be9  workers/max/drafts/W12_exact_Fock_profile_and_pole_barrier.md
```
