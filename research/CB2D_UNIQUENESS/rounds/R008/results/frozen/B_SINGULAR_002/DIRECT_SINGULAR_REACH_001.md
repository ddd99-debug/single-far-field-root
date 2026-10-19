# R008 B 001 — direct singular-arrival test and exact local fold/cubic histories

RH_MODE = RETHLAS_ONLY. Author B. This is the second, materially different
mechanism after FEEDBACK_CALCULATION_001.md. It tests the singular arrivals
directly through their actual source phase, normal direction, and original
measure. Sections 1–2 use the original source. Sections 3–6 are explicitly
nonphysical tests of weaker local assumptions. They are not examples for the
original fixed-unit-plane scattering problem.

## 1. Actual phase normal speed at a flat singular arrival

### Statement and hypotheses

Use the same original regular collar, actual q, graph phi, and good factors
as in FEEDBACK_CALCULATION_001.md. Write

\[
 h(z)=\frac{U^\#_w(z,\phi(z))}{U_w(z,\phi(z))},\qquad
 r_q(t)=\frac{\bar q(t)}{q(t)}=e^{i\beta(t)},\qquad
 \Delta=qA(h-r_q).
\]

Here beta is a local smooth real phase lift on an interval where q is
nonzero. The two fields and h are on their actual arriving lift. Take a
nonisolated Delta-zero point with h' nonzero. Then

\[
 \tau\frac{h'}h=i\beta',\qquad
 \partial_{\nu}\log|h|=\beta'\ne0,\qquad \nu=-i\tau.       \tag{1}
\]

If the second derivative of Delta is also zero, the source curvature
\(\chi\), defined by \(\tau_t=i\chi\tau\), obeys

\[
 \chi=\beta'-\operatorname{Im}\!\left(\tau\frac{h''}{h'}\right),
 \qquad
 \frac{\beta''}{\beta'}=
       \operatorname{Re}\!\left(\tau\frac{h''}{h'}\right).    \tag{2}
\]

### Proof

A nonisolated zero of a smooth scalar function is flat: a first nonzero
Taylor coefficient would isolate it. Because qA is nonzero, the same holds
for h(b(t))-r_q(t). Consequently at the specified point
\(h_t=i\beta'h\). Since \(h_t=\tau h'\), the first identity in (1)
follows. The real part of \((-i\tau)h'/h\) is the exterior normal
derivative of log|h|, giving the second. Nonzero h' and tau imply beta'
nonzero. All of these derivatives are legitimate one-sided derivatives of
the original exterior holomorphic h, not an asserted continuation through
the source.

Differentiating h_t=i beta' h a second time at a point of second-order
agreement, or differentiating its logarithmic derivative at that point,
gives

\[
 \tau\frac{h''}{h'}+i\chi-i\beta'=\frac{\beta''}{\beta'}.
\]

Its real and imaginary parts are (2). This differentiation uses the second
jet agreement; it does not impose the identity on a neighboring interval.

### What this direct approach would have needed

Equation (1) is a genuine transverse normal direction for the level
\(|h|=1\). It does not contradict contact with the original source: the
level can meet the source from one side with exactly that normal speed.
It also does not make h-r_q a holomorphic function across the source or
make its zero set an arc. Formula (2) matches a curvature at flat contact;
it has no sign incompatible with a general smooth Jordan wall.

This is the first failed implication of the direct normal-speed approach:

> Nonzero exterior normal derivative of log|h| at all good singular
> arrivals forces that class to have zero original angular measure.

No such implication is proved. Sections 3–6 below actually test it under
the weaker local source assumptions, including the full J evolution.

## 2. The same original mu: exact phase pushforward and its limit

Let E be any measurable restriction of the original angular arrivals to
the specified singular source collar. Do not renormalize its measure.
Its source marginal is

\[
 \nu_E(B)=\mu\{\theta\in E:b(\theta)\in B\}.
\]

Let \(\omega_G^{z_0}\) be exterior harmonic measure of the original
source wall, evaluated at the same cover base coordinate. For a nonnegative
continuous wall function a, its bounded nonnegative harmonic extension H_a
pulls back to the original disk cover. Its full disk mean is H_a(z0).
At the source-face arrivals its limit is the given a, and all remaining
limits are nonnegative. Thus

\[
 \int a\,d\nu_E\le H_a(z_0),\qquad
 \nu_E\le\omega_G^{z_0}.                                    \tag{3}
\]

Positive measure approximation extends the first inequality to the second
as a measure inequality. On a local source interval I with q nonzero, the
phase map r_q is continuous, so for the restricted measures

\[
 (r_q)_*(\nu_E|_I)\le (r_q)_*(\omega_G^{z_0}|_I).             \tag{4}
\]

At a point of (1), beta' is nonzero on a smaller interval by continuity,
so beta is a genuine local real coordinate. Equation (4) then transfers
the original source marginal to this phase coordinate. It remains an
upper bound by a nonzero positive measure, not zero mass.

The discarded isolated Delta-zeros are countable in each source interval.
They are original-mu null: for a fixed source point b and a0 inside the
original material,
\(C+\log|(z-a_0)/(z-b)|\) can be made nonnegative harmonic in G,
finite at z0 and divergent at b. Fatou applied to its pullback makes the
set of arrivals over b null. Countable localization preserves that fact.
This repeats the short original-mu argument of A004 only for the measure
operation needed here. It neither assumes nor proves full good-sector
coverage.

R005 C is retained at its exact old same-source/same-S/original-mu scope:
a hypothetical strict nested equal-data pair forces positive Mixed mass.
The present calculation does not strengthen that to positive mass of E,
does not remove corners, and does not change S or mu. Its exact frozen
candidate and root scope were read; the nineteen-dependency historical
chain is not newly reaudited here.

## 3. A stronger local diagnostic: the full J history can realize both types

### Precise weak theorem being tested

Consider only the local Helmholtz equations, conjugate real-plane phases,
an actual local Dirichlet normal density, the complete local J history
evolution, characteristic source normalization, and a regular mixed zero
graph with q A B v h' nonzero. Do these conditions, with frozen multiplicity
two or three, exclude a singular source arc or positive harmonic measure
on such an arc of a local cap?

The answer to this **weaker local question** is no, as shown exactly below.
This is stronger than the older phase-only test and the unrelated polynomial
DAE diagnostic: the history integral and reflection are now included.
It is weaker than the original source problem in specific indispensable ways
listed in Section 6. No original density or incident field is replaced in
Sections 1–2 or in the first mechanism.

### Explicit parameters, without numerical search

For the same arbitrary fixed k>0 choose either (m,n)=(2,1) or (3,1), and set

\[
 \ell=\frac{\pi\sqrt{m^2-n^2}}k,\qquad
 a=\frac{m\pi}{\ell},\qquad \gamma=\frac{n\pi}{\ell}.
\]

Then a^2-gamma^2=k^2, a ell=m pi, and gamma ell=n pi. Let

\[
 H_+(r)=e^{\gamma r}+i e^{-\gamma r},\quad
 H_-(r)=e^{\gamma r}-i e^{-\gamma r},\quad f_\pm(r)=aH_\pm(r),
\]
\[
 x=(z+w)/2,\quad y=(z-w)/(2i),\qquad
 U_\pm(z,w)=\sin(ax)H_\pm(y).
\]

Both fields solve \(\partial_z\partial_w U+\kappa U=0\).
On the real plane U_- is the conjugate of U_+. On the straight source
\(b(t)=it\), take fluid Re z>0, tangent tau=i and normal +1.
The Dirichlet value is zero and the actual local normal densities are
\(q_{\rm loc}=f_+(t)\), \(\bar q_{\rm loc}=f_-(t)\).
These are normal derivatives of the displayed local solutions, not free
loads fitted to an original obstacle.

## 4. Exact integral, all endpoint terms, and source correlation

Define for each sign, with an entire integrand and any finite complex path,

\[
 \mathcal U_f(z,w)=\frac i2\int_{iw}^{-iz}
       J((z-ir)(w+ir))f(r)\,dr,\qquad
 F_{f,t}(z,w)=\frac i2\int_{iw}^{t}
       J((z-ir)(w+ir))f(r)\,dr.                              \tag{5}
\]

These are exact entire functions; no J-series truncation is used.
The integral is path-independent because its integrand is entire in r.

### Proof that the first integral is the displayed field

For K=J((z-ir)(w+ir)), one has K_zw=-kappa K. Differentiating the first
integral in z gives
\(f(-iz)/2+(i/2)\int K_z f\). Its w derivative has no extra endpoint
term: at the lower endpoint r=iw, K_z=J'(0)(w+ir)=0.
Thus \(\mathcal U_{f,zw}=-\kappa\mathcal U_f\).
At z=it,w=-it the endpoints coincide. Its value is zero and both first
derivatives are f(t)/2, giving the prescribed x-normal derivative f(t).

The displayed U_pm has the same analytic Cauchy data and equation. Their
difference has zero x-value and x-derivative at x=0. The recurrence
\(\partial_x^{j+2}u=-(\partial_y^2+k^2)\partial_x^j u\)
makes every x-derivative zero there; analyticity and connected identity
then give \(\mathcal U_f=U_\pm\). This proves the representation directly,
without citing a Cauchy theorem or importing an external Riemann formula.

### Full history and horizontal source trace

The same endpoint differentiation proves

\[
 F_{f,t,zw}=-\kappa F_{f,t},\qquad
 \partial_tF_{f,t}=\frac i2J((z-it)(w+it))f(t),
\]
\[
 F_{f,t}(z,-it)=0,\qquad (F_{f,t})_w(z,-it)=f(t)/2.           \tag{6}
\]

Also
\(F_{f,t}=U_f+(i/2)\int_{-iz}^{t}Jf\).
At a point with z=it, that added integral collapses, but its fixed-field
z derivative is -f(t)/2. Thus
\((F_{f,t})_z=U_{f,z}-f(t)/2\) there. The endpoint term is essential.

Put F=(F_+,F_-), C(eta)=overline(F(bar eta)) and let sigma exchange
field coordinates. Directly conjugating (5), including its orientation,
gives

\[
 F+\Pi C\circ\sigma=U.                                    \tag{7}
\]

Indeed the second summand is
\((i/2)\int_t^{-iz}Jf\), which completes the first integral in (5).
With dot=(1/i)d/dt, the two complete history equations in (1) of the first
file follow, with L=-f/2, K=f/2, Q=-1. Hence L=QK, |Q|=1, the actual
local characteristic normalization, and the reflected two-phase constraints
are all satisfied. This is a single local sheet and has no purported
original full-wall period.

## 5. Mixed graph, exact fold/cubic multiplicity, and cap mass

Let \(\phi(z)=2\ell-z\), v=-1. On this graph x=ell, so both U fields
vanish. At z=it,w=2ell-it, the other physical coordinate is y=t+i ell.
Since \(H_\pm(t+i\ell)=(-1)^nH_\pm(t)\), put
\(\sigma_0=(-1)^{m+n}\). The exact derivatives from (6) are

\[
 A=F_{+,w}=\frac{\sigma_0 q_{\rm loc}}2,\qquad
 B=\frac{\sigma_0\bar q_{\rm loc}}2,\qquad
 P=F_{+,z}=\frac{(\sigma_0-1)q_{\rm loc}}2.                 \tag{8}
\]

Consequently Delta=0 on the whole source interval, and

\[
 h=\frac{H_-}{H_+},\qquad
 \frac{dh}{dt}=\frac{4i\gamma}{H_+^2},\qquad
 h'=\frac{4\gamma}{H_+^2}\ne0,
 \qquad \rho=\phi(it)-\overline{it}=2\ell.                  \tag{9}
\]

All good factors are nonzero for real t. For a frozen endpoint t0, solve
the first frozen zero as w=psi(z) and set
\(R(z)=(F_--h(t_0)F_+)(z,\psi(z))\).
The general finite-type calculation can be checked directly: at Delta=0,
\(G_{ww}=Ah'/v\), \(G_{zw}=0\), and with Delta_t=0,
\(G_{zz}=h'P\). Thus

\[
 R''=-\frac{iPq_{\rm loc}h'}{2\tau Av}.
\]

For (m,n)=(2,1), sigma0=-1 and P=-q_loc; this is

\[
 R''=\frac{4a\gamma}{H_+(t_0)}\ne0.                        \tag{10}
\]

For (m,n)=(3,1), sigma0=1 and P is identically zero. The endpoint term
in P_t gives \(F_{+,zz}=i\kappa\rho q_{\rm loc}/(2\tau)\).
Differentiating the fixed-h0 combination, keeping the derivative of the
moving h before freezing it, gives
\(G_{zzz}=h'F_{+,zz}\). Since psi'=0 and the lower mixed terms vanish,

\[
 R''=0,\qquad
 R'''=\frac{4\kappa\ell a\gamma}{H_+(t_0)}\ne0.             \tag{11}
\]

Because A is nonzero, (z,F_+) are local coordinates. Equations (10) and
(11) therefore give isolated common frozen roots of multiplicity exactly
two and three, respectively. In both cases the moving root follows the
actual entire graph and the full J source evolution. This checks the
previously retained P=0 sector rather than assuming it negligible.

The actual local phase lift in this diagnostic satisfies

\[
 \beta'(t)=\frac{4\gamma}{|H_+(t)|^2}>0.
\]

Thus the nonzero normal-speed conclusion (1) is also realized. Choose the
cap \(\Omega=\{|z-it_0|<r,\ \operatorname{Re}z>0\}\), with r<ell,
on this graph. The entire diameter is singular; its other coordinate stays
strictly in Re w>0. At z*=it0+r/2, rotating the cap to an upper half disk
and applying its elementary Poisson map gives the diameter harmonic mass

\[
 \omega_\Omega^{z_*}(\text{diameter})
   =1-\frac4\pi\arctan(1/2)>0.                            \tag{12}
\]

This is the harmonic measure of an explicitly defined artificial local cap.
It is not the original mu, a conditioned version of mu, or a new measure
substituted into R005 C. It shows that even full local source correlations,
either finite type, and nonzero phase normal speed do not on their own
annihilate boundary mass.

## 6. Scope limitations and the surviving original-source interface

The diagnostic omits a compact Jordan wall, the prescribed coefficient-one
unit plane plus outgoing remainder, the two original closed walls, their
actual global periods and layer integers, their full source compatibility,
the original S and its original mu. In particular the explicit fields are
not original scattering solutions. No physical optimization, parameter
search, extra incident field, or candidate original counterexample is made.
The choices (2,1) and (3,1) are exact algebraic tests of two local types.

The first mechanism did not obtain the actual-source estimate (5) in
FEEDBACK_CALCULATION_001. The distinct direct approach obtained (1)–(4)
but no zero-mass implication. The exact histories (5)–(12) show why a proof
using only those weaker local facts cannot supply that implication. They
do not show that the complete original source cannot supply it.

On M: no positive-original-mu class is excluded. On general N2: no closure.
On X2: no new assertion, and all hidden fluid is retained. On the original
CB2D theorem: no complete blueprint. All four levels remain unproved by
this subround; the old C scope is unchanged.

Reproduce by checking the entire integral endpoints in (5), the derivative
-f/2 in (8), the two parity choices, and the frozen scalar derivatives
(10)–(11). The cap calculation is a separate elementary measure test.
These are analytic proofs; no numerical result or external theorem is used.
