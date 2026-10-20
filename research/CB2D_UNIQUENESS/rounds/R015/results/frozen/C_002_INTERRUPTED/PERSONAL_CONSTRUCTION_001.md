# C_001: two nonlinear mechanisms and an original-response endpoint bound

Terminal verdict: **CHECKPOINT**.

RH_MODE = RETHLAS_ONLY. MODE = TERMINAL_DUAL_TRACK. Original problem_id:
`cb2d/CB2D-R001-20261016`. Requested model/effort: gpt-6-astra/ultra;
backend weights UNKNOWN. Author C has read only this workspace's supplied
packet, specified historical bodies and the primary special-function pages
listed below. No current P/R work was received. The first substantial draft
was frozen at 2026-10-20T19:28:18.3091140Z, before any exchange, with receipt
`INITIAL_FREEZE_001.json`. This is not a claim of total historical blindness.

This stage does not stop R015. Its original hard end remains
2026-10-21T01:14:23Z. No Goal, Git, service, global configuration, memory/search
retry, nested role or whole-target verification was invoked.

## 1. Strongest result and its exact status

There is an explicit finite displacement between two **pairs** of legal
original-plane obstacles. Each pair consists of a radial obstacle and its
reflection across the incident axis. The displacement preserves a fixed
nonzero shape asymmetry. An author-side continuous-wall interval computation,
combined with the full exterior PDE estimate proved in section 4, gives

\[
 9.5289 < \|F_{D_0}-F_{SD_0}\|_{L^2(S^1)} <9.6659,
 \qquad
 0.3768 < \|F_{D_1}-F_{SD_1}\|_{L^2(S^1)} <3.4120.       \tag{1.1}
\]

In particular the actual original nonlinear discrepancy decreases by a
factor less than 0.359. These bounds concern the actual forward problems,
including their uncomputed outgoing modes, rather than only the fitted
finite representations. The estimate does not identify the representation
coefficients with actual normal sources.

The positive lower bound at the second endpoint also shows that it is
**not** an equal-data pair. There is no near-root, convergence theorem,
second zero wall, whole U/B proof or complete original branch. The present
evidence is an author computation and proof awaiting a targeted nonauthor
rebuild; no independent acceptance or service verification is claimed.

A genuinely different joint-source, nested-shell mechanism was also
calculated. Its recomputed two-wall residual decreased from about 0.848630
to 0.714356 in its specified trace norm, with a remaining outer-wall maximum
about 1.3944. It remains DISCOVERY and is not an actual obstacle response at
either nonzero trace. Its spectral motivation does not close the original
plane-wave compatibility.

## 2. Original physics and the off-root maps

Use y=k O^T x, where O e_1=d. Then p=e^{iy_1}, still with coefficient one.
All formulas below use k=1. Restore every material by x=k^{-1}Oy, and every
length/reach/separation by division by the original k. In the problem's
normalization, F_physical(theta)=F_normalized(O^T theta), so the L^2 far-field
norm in (1.1) is unchanged. This selects materials after the original k,d
have been fixed; it does not select a new incident wave.

For an actual material D, write U_D=p+s_D, with all of its Dirichlet wall
zero and s_D outgoing. Its physical normal source q_D=partial_nu U_D is
determined by that problem. For real normal speed h the Eulerian derivative
W satisfies LW=0, W=-h q_D on the complete wall, and W outgoing. It follows
that the actual two-field derivative is W_1^infinity-W_2^infinity.

For a separate trial wall Sigma outside D, the distinct map is
T(D,Sigma)=U_D|_Sigma. Its moving coefficient is b=partial_nuSigma U_D;
its derivative is W_h|_Sigma+g b. The actual outer obstacle coefficient is
instead q_Sigma=b-Lambda_out T. Indeed U_D-U_Sigma is the outgoing solution
with boundary value T, so its normal derivative is Lambda_out T. This proves
the relation without discarding the off-root term. Nothing below replaces
b by q_Sigma. Mechanism 1 uses two actual responses; mechanism 2 imposes two
full traces of an exact restricted representation and claims physical
identification only if both are zero.

R014 C001 and C002 were read in full, including the C002 correction of the
missing plus sign in C001 (6.12), and the opposite solvability outcomes for
the two off-root maps. Their small-radius trial and the later 2/6 linear
exclusion are not restarted. MAIN005 is not a carrying dependency.

## 3. Mechanism 1: reflection matching with fixed positive distinctness

### 3.1 Exact nonlinear equation

Let S(x_1,x_2)=(x_1,-x_2). Since p(Sx)=p(x), the reflected actual solution
is U_SD(x)=U_D(Sx). This follows by checking the PDE, complete reflected wall,
and outgoing condition, then applying forward uniqueness. Thus

\[
 E(D)(t)=F_D(t)-F_D(-t),\qquad
 F_{SD}(t)=F_D(-t).                                    \tag{3.1}
\]

Both fields are actual original responses. The symmetry avoids an
unnecessary duplicate forward solve; it does not declare two off-root
fields equal. The exact equation E(D)=0 includes both real phases and all
observation directions.

Use radial walls X(t)=r(t)(cos t,sin t), with

\[
 r(t)=3.5+0.35\sin(3t)+\sum_{j=1}^{9}x_j\phi_j(t),
\quad \sum_j|x_j|\le0.7,                               \tag{3.2}
\]

where the ordered basis is
(cos t,cos 2t,cos 3t,cos 4t,cos 5t,sin t,sin 2t,sin 4t,sin 5t).
All coefficients are real. A radial velocity delta r has physical normal
velocity h=delta r*r/sqrt(r^2+r'^2); therefore the exact derivative of
(3.1) uses W=-h q_D, including any zeros of q_D, without division.

The initial coefficients are all zero. The final exact coefficients are

\[
 x_*=(0,-0.03453091,0,0,0,0.13648243,0.28012191,
                         0.19824588,0.05061887).         \tag{3.3}
\]

These terminating decimals are **exact rationals**. Their absolute sum is
exactly 0.7. The final geometry in (1.1) is (3.3), not an unspecified
floating optimizer state.

### 3.2 Geometry, source protection and a reach proof

For every coefficient vector in (3.2), 2.45<=r<=4.55. Each material is the
bounded interior of a real analytic embedded Jordan curve, contains the
compact core cl(B_2.4) with wall distance at least 0.05, and has connected
exterior. The two members are nonnested: their radial
difference is odd under t -> -t, nonzero, and changes sign. The union and
intersection are radial sets, so their common fluid has no bounded hidden
component in this deliberately chosen family. No such simplification is
assumed for the original general problem.

Here are explicit geometry estimates, used rather than merely reporting
sampled curvature. Suppose m<=r<=R, |r'|<=L, |r''|<=K. Put
B=R+2L+K. For the shortest angular difference delta in [0,pi],

\[
 |X(t)-X(s)|\ge2m\sin(delta/2)\ge2m\,delta/\pi,
\quad
 |(X(s)-X(t))\cdot\nu(t)|\le B\,delta^2/2.              \tag{3.4}
\]

The second estimate is Taylor's integral formula, since X'(t) is tangent
and |X''|<=B. Consequently, with rho=4m^2/(pi^2 B), for |z|<rho,

\[
 |X(t)+z\nu(t)-X(s)|^2
 \ge z^2+(1-|z|/\rho)|X(t)-X(s)|^2>z^2\quad(s\ne t).
\]

Every point within distance rho of the compact curve has a closest point,
and the joining vector is normal. The displayed strict inequality makes
that closest point unique. Thus reach(Gamma)>=rho, with a complete proof
of the nonlocal part of the tubular estimate.

For distinctness, r(t)-r(-t) has fixed third sine coefficient 0.7. Its
normalized L^2 norm is at least sqrt(2)*0.35, hence its positive maximum
is at least that number. If the Hausdorff distance delta between the two
closed materials is below m/2, a point on one radial wall is within delta
of a point of the other closed material, and their polar-angle difference
is at most pi*delta/m. The radial Lipschitz bound then yields

\[
 d_H(\overline D,\overline{SD})
 \ge \min\{m/2,\sqrt2(0.35)/(1+\pi L/m)\}.              \tag{3.5}
\]

At (3.3), L<=2.86186594, K<=8.98249954. The interval output proves
reach>0.1263 and d_H>0.1059. For the entire straight interpolation from
zero to (3.3), these same weaker bounds and compact cl(B_2.4) core remain valid.
Thus the displacement does not approach a diagonal, remove material,
expose a source, escape support, or break a neck.

### 3.3 What was actually calculated

For each geometry, discovery recomputed a complex least-squares solution
of the original boundary condition using

\[
 V_c(r,t)=e^{ir\cos t}+
 \sum_{n=-M}^{M}c_n\frac{H_{|n|}^{(1)}(r)}{H_{|n|}^{(1)}(3.5)}e^{int}.
                                                               \tag{3.6}
\]

The origin is strictly inside both materials. For any given c, (3.6) is
an exact outgoing source class outside that core. In its use as an
approximation to U_D, the missing actual modes are an error, not zero by
assertion. Section 4 bounds that entire error using its complete wall
defect.

Write a_n=c_n/H_|n|(3.5). Its exact full far field is

\[
 F_c(t)=-4i\sum_{n=-M}^{M}a_n e^{-i|n|\pi/2}e^{int},
\quad
 \|F_c-F_c\circ S\|_2^2=32\pi\sum_{n=-M}^{M}|a_n-a_{-n}|^2. \tag{3.7}
\]

No finite observation grid is used in this far-field norm. The original
plane wave in (3.6) is evaluated as exp(i r cos t), never angularly
truncated. Complex columns are normalized and fitted by twice
reorthogonalized complex Gram-Schmidt. The source coefficients are
representation variables, not free actual q_D.

At M=18, 192 boundary nodes, 22 accepted real projected steps reduced the
recomputed discrepancy 9.5973936377 -> 1.8940692029. Every accepted step
records E_new, E+J delta, and E_new-E-J delta in the **same complete finite
far-field norm**, with finite-difference J. For instance step 0 has
eta=0.9441647114 and beta=0.0018862354; step 12 has eta=0.8362411853 and
beta=0.0072603447. Some other accepted steps have eta+beta>=1 despite
decrease of the recomputed residual; no contraction claim is made for
those steps. All derivative/remainder numbers at this stage are DISCOVERY,
not bounds for the true shape derivative.

Refitting the unchanged final floating geometry at M=18,26,34 produced
full finite far-field discrepancies 1.89406920, 1.89441521, 1.89443719.
Off-grid 2048-point boundary RMS defects were respectively 0.00249493,
0.000621610, 0.000171324. These refinements diagnose the finite fit; they
are not themselves a tail certificate. For (1.1) both rational geometries
were refitted at M=26, and all c components rounded to exact 15-place
decimals in `endpoint_exact_decimal_input_001.json`. The subsequent proof
works with those rational coefficients, whatever the fitting error.

## 4. Complete exterior-response error estimate and interval calculation

### 4.1 Statement of the PDE estimate

Let D be a smooth strictly star-shaped material, nu its material-to-fluid
normal, a=x dot nu>=a_min>0, |x|<=R on its wall. Let w be the outgoing
Helmholtz solution in G_D with complete trace f, and q=partial_nu w.
Use k=1 and the original full two-dimensional normalization. If
f_0=||f||_L2(Gamma), f_1=||partial_tau f||_L2(Gamma), set

\[
 B=\sqrt R\,f_1,
\quad C=\frac{R f_1+(1/2+R)f_0}{\sqrt{a_{min}}},
\quad Q=\frac{C+\sqrt{C^2+B^2}}{\sqrt{a_{min}}}.
\]

Then

\[
 \|q\|_2\le Q,
 \qquad \|F_w\|_2\le\sqrt{8\pi f_0 Q}.                \tag{4.1}
\]

This is an estimate in the ordinary original far-field norm. It uses no
inverse analytic continuation or inverse smoothing norm, no interior
Dirichlet inverse, and no assumed nonresonance.

### 4.2 Proof, including signs and the radiation constant

For alpha=1/2 put

\[
 J=2\Re[(x\cdot\nabla\bar w+\alpha\bar w)\nabla w]
       -x(|\nabla w|^2-|w|^2)
       -2|x|\Im(\bar w\nabla w).
\]

Product differentiation and Delta w=-w give

\[
 \operatorname{div}J
 =|\nabla w-i e_r w|^2\ge0.                           \tag{4.2}
\]

For clarity, the first two terms have divergence
(2-d+2alpha)|grad w|^2+(d-2alpha)|w|^2, which is their sum in d=2.
The last term has divergence -2 Im(bar w partial_r w), since the phase
current has zero divergence. This checks (4.2) directly.

On a large circle,

\[
 J\cdot e_r=r|\partial_r w-iw|^2-r|\nabla_Tw|^2
                       +\Re(\bar w\partial_r w).
\]

Its integral tends to zero by the complete outgoing Hankel asymptotic.
Applying the divergence theorem between Gamma and that circle, whose
inner normal is -nu, gives integral_Gamma J dot nu<=0. Write b=x dot tau.
Its boundary expression is

\[
 a|q|^2-a|f_\tau|^2+a|f|^2
 +2\Re[(b\bar f_\tau+(1/2+i|x|)\bar f)q].             \tag{4.3}
\]

With A=||sqrt(a)q||, dropping the favorable +a|f|^2 and using
a<=R, |b|<=R yields A^2<=B^2+2CA. Hence
A<=C+sqrt(C^2+B^2), giving the first estimate in (4.1).

The imaginary part of Green's identity gives

\[
 \Im\int_\Gamma\bar f q\,ds
 =\lim_{r\to\infty}\Im\int_{C_r}\bar w\partial_rw\,ds
 =\frac1{8\pi}\int_{S^1}|F_w|^2\,dt.                 \tag{4.4}
\]

The factor follows from |e^{i pi/4}/sqrt(8 pi k)|^2*k=1/(8 pi),
with arclength r dt. Cauchy-Schwarz proves the second bound. The same
identities hold by smooth approximation for the stated H^1 wall traces;
only smooth traces are needed here.

Forward existence/uniqueness has its original, full scope. One construction
uses w=(D-i eta S)mu, eta>0, with smooth-boundary trace operator
I/2+K-i eta S. Its weakly singular remainder is compact, so it is Fredholm
of index zero. A homogeneous solution has zero exterior trace; (4.4) and
outgoing circle Fourier expansion force zero far field and zero exterior
field. The jump relations then give interior trace -mu and interior
normal derivative i eta times that trace. The interior imaginary Green
identity forces that trace to vanish, hence mu=0. Invertibility follows.
This argument, also supplied in R014 C001 section 3, retains interior
resonances instead of dropping their kernels. The argument applies to
these entire smooth Jordan walls, not only circles.

### 4.3 Application to the actual forward solution

For each rational geometry, take w=V_c-U_D. It is outgoing and homogeneous
in the actual exterior, and its complete wall trace is f=V_c|_Gamma.
Therefore (4.1) bounds every difference between the finite representation
and the actual original field, including all missing actual source modes.
No assumption that the finite Rayleigh series converges to the actual
solution on the whole wall is necessary for this a posteriori bound.

The reflected field has the same error norm. Consequently

\[
 \left|\|F_D-F_{SD}\|_2-\|F_c-F_c\circ S\|_2\right|
       \le2\sqrt{8\pi f_0Q}.                           \tag{4.5}
\]

For a radial wall, a=r^2/sqrt(r^2+r'^2), so the exact coefficient bounds
give a_min=m^2/sqrt(R^2+L^2). This proves the estimate used by the code.
The q bounded in (4.1) is the **error field's** normal derivative, not an
assigned original physical source.

### 4.4 Whole-wall enclosure, not sampled zero testing

`endpoint_certificate_001.js` implements outward binary64 interval
arithmetic by adjacent representable-number operations on every basic
arithmetic bound. Square-root guesses are checked by outward squared
inequalities. It does not use library trigonometric, logarithmic or Bessel
values as numerical certificate premises. Integer range selection in
argument reduction has its final interval checked.

Pi is enclosed by Machin's identity, 16 arctan(1/5)-4 arctan(1/239), with
32 alternating terms and a next-term remainder. Logarithms use the
convergent atanh series after powers-of-two reduction. Euler's constant
is enclosed by the elementary integral bounds

    H_N - log N - 1/N < gamma < H_N - log N, N=1000000.

Their somewhat broad interval is deliberately retained. It is not
replaced by the floating constant used for discovery. Sin/cos use 32
Taylor terms after reduction to an interval contained in [-3.15,3.15].

The integer-order J_n and Y_n defining series are evaluated directly,
including the finite negative-power part of Y_n and both logarithmic and
digamma terms. The J series uses 48 terms and a geometric bound for the
next term. In all evaluated domains r<4.56 and n<=27, the next-term ratio
is below 0.003. The Y regular tail is bounded by 400 times the J tail;
this follows by H_j<=j and summing (constant+2j)*0.003^j for the successive
tail terms. No large-order asymptotic or unverified special-function
library is used in this certificate.

The series are the defining identities checked on NIST DLMF:
paper_id=NIST-DLMF; formula_id=10.2.2 and 10.8.1; arXiv_id=not applicable.
For n>=0,

\[
 J_n(z)=\sum_{j\ge0}\frac{(-1)^j(z/2)^{n+2j}}{j!(n+j)!},
\]
\[
 Y_n(z)=-\frac{(z/2)^{-n}}\pi\sum_{j=0}^{n-1}
 \frac{(n-j-1)!}{j!}(z^2/4)^j+
 \frac2\pi\log(z/2)J_n(z)
 -\frac{(z/2)^n}\pi\sum_{j\ge0}
 \frac{[H_j+H_{n+j}-2\gamma](-z^2/4)^j}{j!(n+j)!}.
\]

The empty finite sum at n=0 is retained as empty. These real-positive
arguments avoid every branch cut. Sources:
[DLMF 10.2](https://dlmf.nist.gov/10.2),
[DLMF 10.8](https://dlmf.nist.gov/10.8),
[Wronskians](https://dlmf.nist.gov/10.5). H_n=J_n+iY_n has no real-positive
zero because J_n Y_n'-J_n'Y_n=2/(pi r). This also checks the denominators.

Partition the entire parameter circle into N=16384 cells of half-width
h=pi/N. On each cell the program encloses f and f' at its center, and a
whole-cell upper bound M_2 for |f''|. The latter is obtained by the exact
chain rule and the Bessel ODE, not a finite difference. For one source term,

\[
 (H_n(r)e^{int})''=e^{int}
 [H_n''r'^2+H_n'r''+2inH_n'r'-n^2H_n],
\]

and |H_n''|<=|H_n'|/r+(1+n^2/r^2)|H_n|. With x=r cos t, the plane term
has |(e^{ix})''|<=|x''|+|x'|^2. Local radial intervals follow from the
center values and the global L,K bounds. Thus on the **entire cell**,

\[
 |f|\le |f(t_c)|+h|f'(t_c)|+h^2M_2/2=:b_0,
 \qquad |f'|\le |f'(t_c)|+hM_2=:b_1.                   \tag{4.6}
\]

Summing 2h*v_max*b_0^2 bounds integral |f|^2 ds. Summing
2h*b_1^2/r_min bounds integral |partial_tau f|^2 ds, since ds=v dt and
v>=r. This accounts for every point of every wall and for interpolation
and rounding errors. Formula (3.7) encloses the full far-field norm
without angular quadrature.

The final outward output is:

| Quantity | Initial geometry | Exact rational endpoint |
|---|---:|---:|
| ||f||_L2(Gamma) upper | 0.000245530 | 0.003340202 |
| ||partial_tau f||_L2(Gamma) upper | 0.053311572 | 0.792002188 |
| One actual forward far-field error upper | 0.034170032 | 0.758703523 |
| Finite reflection norm interval | [9.59728490, 9.59749184] | [1.89426920, 1.89456121] |
| Actual reflection norm interval | [9.52894484, 9.66583190] | [0.37686216, 3.41196825] |

The table is rounded outward from the JSON. In particular (1.1) follows.
This certifies an endpoint comparison, **not** each intermediate physical
Newton prediction or a uniform true eta/beta contraction. The first
4096-cell source/output is preserved with `_pre_audit` suffix. A self-audit
found compound upper-bound expressions needing explicit outward operations;
the corrected source was then run on 16384 cells. The preliminary output
is noncarrying. No independent checker has yet accepted either the PDE
identity or the implementation.

## 5. Mechanism 2: a spectrally motivated nested shell

### 5.1 Why this seed, and what its spectral condition does not imply

An actual strictly nested equal-data pair would supply a nonzero complex
Dirichlet solution in the annulus between the walls. Its real and imaginary
parts must be real-linearly independent. Otherwise one nontrivial real
combination vanishes in that open annulus, hence in the smaller material's
connected exterior by unique continuation. On a distant vertical line with
a suitable fixed x_1, the same combination of cos x_1,sin x_1 is nonzero
constant, while the scattered field decays. This is a contradiction.
Thus eigenvalue 1 of such an annulus must have real multiplicity at least
two. This is a necessary condition, not a sufficiency theorem.

Choose a=j_{1,1}, b=j_{1,2}, the first two positive zeros of J_1. The
diagnostic shell functions J_1(r)cos t and J_1(r)sin t supply that double
eigenvalue exactly. They are **not** auxiliary physical incidence or a
replacement for p. Discovery used a=3.831705970207512,
b=7.015586669815621 from fixed brackets [3,4] and [7,8]. This is a
spectral selection, not an unguided radius scan. The numeric root values
are discovery approximations to the stated exact radii.

Let r_1=a+h_1, r_2=b+h_2. Each h_j has modes cos/sin(n t), n=1,...,4,
with absolute coefficient sum <=0.65 and zero mean. The radial gap is
at least b-a-1.3, approximately 1.88388, with common protected core and
fixed finite support. Each endpoint is analytic and has positive reach
by the proof in (3.4); no thin connector or disappearing material is used.

### 5.2 Exact restricted source class and complete equation

Use

\[
 V_c=e^{ir\cos t}+\sum_{n=-M}^{M}
             c_n H_{|n|}(r)H_{|n|}(a)^{-1}e^{int},
\quad E_j(t)=V_c(r_j(t),t).                            \tag{5.1}
\]

For each chosen M this defines an exact finite outgoing source class,
with singular set {0}. All unlisted outgoing coefficients are exactly
zero by that definition. The incident plane retains all of its angular
content. The equation is E_1=E_2=0 in the full complex trace space.
At an exact root, exterior uniqueness identifies V_c with the actual
original field of each material; consequently the common finite source
coefficients would have a physical realization. Off a root no such
identification is made, and no free q is introduced.

The output norm is
\[
 \|(E_1,E_2)\|_Y^2=(2\pi)^{-1}
                  \int_0^{2\pi}(|E_1|^2+|E_2|^2)\,dt. \tag{5.2}
\]
The finite fit eliminates c by least squares at each new pair of real
graphs. This is an algorithm for discovery, not a bounded full-space
range/compatibility splitting and not a proof that its remaining
compatibility is finite-dimensional.

### 5.3 Actual nonlinear calculation and obstruction

At M=16, 128 nodes on each wall, 22 real projected steps recomputed both
traces after every update. The norm fell from 0.8486298537 to 0.7143557632.
The final nonzero shape coefficients, in the above mode order, were

    h_1: -0.1638064613 cos(2t) +0.4032040347 cos(3t)
                                    +0.0829895039 cos(4t),
    h_2:  0.65 cos(3t).

Both coefficient budgets became active. The same exact finite field
evaluated on 2048 shifted points gave norm 0.7143557632, with inner and
outer RMS defects 0.1879522706 and 0.6891865497; maxima 0.3408331 and
1.3944042. Refitting at the unchanged geometry with M=24 and M=32 gave
0.7142957506 and 0.7142954360. Enlarging the source class at this geometry
therefore did not remove the observed residual. This is a discovery
observation, not a whole-class lower bound or rigorous nonexistence proof.

The spectral multiplicity was real information but did not supply the
original incoming-plane compatibility. The failure is not repaired by
calling the finite least-squares fit a range solve, by dropping the second
trace, or by identifying a spectral shell eigenfunction with p+s. No
further certification of this large-residual shell is justified here.

## 6. Failures, scope and reproducibility

The false implication exposed by mechanism 2 is that a double shell
eigenvalue, followed by a finite outgoing fit, automatically supplies two
complete original zero walls. The remaining wall values in section 5
are substantial. The first false implication at the end of mechanism 1
would be to call its reduced discrepancy an equal-data pair: (1.1) has a
strict positive lower bound. Neither fact proves general uniqueness.

The following distinctions remain explicit:

- The reflection exploration initially truncated an approximation of an
  actual field. Its later endpoint bound pays the entire actual response
  error through (4.1), not by setting the tail to zero.
- The shell exploration defines a finite exact source class. Its entire
  plane wave remains present, but its continuous trace quadrature and
  roundoff are not certified. No physical root follows.
- Discovery eta/beta values concern the same finite far-field or sampled
  trace norm used by that probe. The original-response endpoint inequality
  is a separate complete PDE bound; it is not an exact-Newton claim.
- Normal zeros, all outgoing channels and resonances are not removed.
  Hidden fluid is absent by the explicit radial geometry of these selected
  families, not by an assertion about every pair of Jordan materials.
- No finite-fiber argument, fixed 2/6 exclusion, MAIN005 nonlinear claim,
  previous audit label, 3D transfer, or extra physical incidence carries
  the new inequalities.

Reproduce, from this C workspace, using ordinary Node:

```powershell
node results/R015_C/nonlinear_probe_001.js
node results/R015_C/endpoint_prep_001.js
node results/R015_C/endpoint_certificate_001.js 16384
```

The first command reproduces both discovery probes and their raw numerical
states; the second fixes the rational endpoint inputs; the third proves
the stated interval inequalities subject to reconstruction of its code
and the analytic estimate. Do not rerun into a frozen evidence directory
without making a separate copy of the stage output directory. No Python,
WSL, package installation, model call or external service is required.
`CHECKSUMS_001.json` binds the carrying source, exact input, full output and
raw logs. `READ_LEDGER_001.json` records actual reading scope.

Initial Python aliases did not execute; `py` was absent. A WSL execution
attempt returned `Wsl/Service/CreateInstance/E_ACCESSDENIED`; it was not
retried or elevated. Node subsequently ran the self-contained local
calculations in the existing ordinary workspace permission mode. This
does not claim that automatic approval review issued that WSL error.

## 7. Go/no-go and one first open arrow

**Go:** one targeted R-side reconstruction of (4.2)--(4.6), the interval
remainder bounds and the physical normalization. The concrete payoff is
the original-response inequality (1.1), not a terminal verification.
P need not be redirected from its independent general-branch research.

**No-go:** whole-root certification of either present endpoint. The
reflection endpoint is rigorously separated from zero by the author
bound; the shell still has a large whole-wall defect. No additional
certification of the old 2/6 seed or arbitrary radius scan is proposed.

An executable next numerical step is supplied by
`next_reflection_step_001.js`: start from (3.3), recompute the M=26 original
boundary fit, take one bounded projected real shape step while retaining
the fixed sin(3t) coefficient, and evaluate the new full finite far field.
It writes only `next_step_*` files and is **not executed in this stage**.
A useful new endpoint must then pass the same whole-wall/PDE estimate;
a merely favorable linear prediction does not authorize promotion.

**Single first open arrow:** continue the protected finite nonlinear
decrease to an actual non-diagonal zero of the complete original map,
with all forward errors and cumulative geometry controlled. No such
continuation or root follows from this one finite displacement.

U: not established. B: not established. N: not established. P: no complete
general branch. D: the explicit original-response finite-displacement
inequality (author-side proof/computation) and the separate shell discovery
failure. General N2/X2/X0/M and original CB2D remain open, with no canonical
claim-state promotion. The stage ends here; the round remains active under
the coordinator's original clock.
