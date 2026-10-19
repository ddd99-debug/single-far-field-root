# R008 B 001 — singular scalar feedback on the actual source trace

RH_MODE = RETHLAS_ONLY. Role: singular finite-type author B. History visibility:
the current task and the explicitly listed frozen local inputs. Requested model
is gpt-6-astra/ultra; backend identity is UNKNOWN. This is author mathematics,
not an independent review. The round verdict is recorded in RESULT_001.md.

## 1. Statement, assumptions, and exact dependency boundary

Fix one of the actual regular mixed collars in R007 A004, with the original
source, original arriving lift, and the explicitly nonzero good factors
q A B v h'. No assertion that this collar carries all mixed mass is made.
Write

\[
 z=b(t),\quad \tau=b_t,\quad |\tau|=1,\quad
 g=\phi(b),\quad v=\phi',\quad X=(z,g),\quad
 Y=(s,y)=(\bar b,\bar g),\quad Q=\bar\tau/\tau,
 \quad\kappa=k^2/4.
\]

The complete histories, including the original planes, regular remainders,
full original arcs, and the actual fixed integer \(\nu\), are

\[
 F_t=\mathcal X_0-\frac i2 A_t+\frac{i\nu}{2}B_{\rm wall},\qquad
 A_t(\xi)=\int_t^T J((\xi_1-b(r))(\xi_2-\bar b(r)))f(r)\,dr,
 \quad f=(q,\bar q),
\]
\[
 J(u)=\sum_{m\ge0}\frac{(-\kappa u)^m}{(m!)^2},\qquad
 C_t(\eta)=\overline{F_t(\bar\eta)},\qquad
 L=DF_t(X)(1,v)=-\frac{i}{2\tau}f.
\]

Here C is coefficientwise reflection, not physical conjugation at a mixed
point. A dot means \(\tau^{-1}d/dt\), and does not presuppose holomorphic
dependence on the endpoint. The complete equations are

\[
 \dot F(\xi)=-J((\xi_1-z)(\xi_2-s))L,\qquad
 \dot C(\eta)=J((\eta_1-s)(\eta_2-z))\Pi L,\qquad
 F(X)=C(Y)=0.                                                    \tag{1}
\]

The fixed-field PDE is \(F_{12}=-\kappa F\), and likewise for C.
The fully read B003 and C005 bodies supply, on their specified one-sided
source trace, and with only the determined period subtracted,

\[
 K=\left(F-\frac{i\nu}{2}B_{\rm wall}\right)_2(\zeta,s)
   =-\frac{i}{2\bar\tau}f,\qquad L=QK.                         \tag{2}
\]

Equation (2) is used only as an actual trace identity. In particular no
variable complex evaluation of K across its source boundary is assumed.
All calculations below leave the distinct outer-wall density and its global
compatibility unchanged. They do not invert a layer operator or suppress a
resonant kernel, a hidden fluid component, an actual source return, or a period.

Fully read bearing originals: A004_SINGULAR_HISTORY_ATTACK (final),
PERSONAL_DERIVATION_004 (final), B003_ACTUAL_SOURCE_CLASS_TEST,
C_SOURCE_CLASS_005/FIRST_REPORT_005, B002 and its R1 first report, A004's
C_SINGULAR_004 first report, and MAIN005. Their exact bytes and scopes appear
in READ_LEDGER_001.json. MAIN005's jet hierarchy remains author work and is
not used as an independently accepted closure theorem.

## 2. Exact normal coefficient at every actual root

### Proposition

Use \(C_{1,2}(Y)\ne0\) to solve
\(C_1(a,\psi_C(a))=0\) in a fixed small field bidisk. Define

\[
 E(C;a)=C_2(a,\psi_C(a)),\quad
 j(C;a)=\frac{C_{2,2}}{C_{1,2}}(a,\psi_C(a)),\quad
 \delta=E_a(C;s),\quad S=E_{aa}(C;s),\quad
 \mathcal T=S-K_2j_a(C;s).
\]

Then, at every actual root in this scalar chart,

\[
 \boxed{\dot\delta=Q\{\mathcal T+\kappa(y-z)\delta\}.}       \tag{3}
\]

This holds off the singular set as well as on it. It does not assume an open
singular arc or divide by \(\delta\) or P. Thus it keeps the cubic sector.

### Proof

Differentiate the first zero equation at fixed scalar field coordinate a.
With \(J_a^*=J((a-s)(\psi_C(a)-z))\), equation (1) gives

\[
 \dot\psi_C(a)=-J_a^*\frac{L_2}{C_{1,2}},\qquad
 \dot E(C;a)=J_a^*\{L_1-j(C;a)L_2\}.                        \tag{4}
\]

At a=s, \(J_s^*=1\) and
\(\partial_aJ_a^*|_{s}=-\kappa(y-z)\). Differentiating E(C;s)=0
and using \(\dot s=Q\) gives
\(L_1-j(C;s)L_2=-Q\delta\). Therefore

\[
 \dot E_a(C;s)=\kappa(y-z)Q\delta-L_2j_a(C;s).
\]

The total derivative of \(\delta=E_a(C;s)\) has the extra term
\(Q E_{aa}(C;s)\). Insert \(L_2=QK_2\) from (2). This proves (3).
In particular the \(\kappa(y-z)\) term comes from the full J kernel and
has not been replaced by zero.

### Independent sign check using the unreflected histories

Set \(P=F_{1,1}(X)\), \(A=F_{1,2}(X)\),
\(h=F_{2,2}(X)/A\), \(V=L_2-hL_1\), and \(\rho=g-s\).
At every moving root the PDE and complete endpoint derivative yield

\[
 F_{2,22}-hF_{1,22}=Ah'/v,\qquad
 F_{2,11}-hF_{1,11}=h'P+\dot V-\kappa\rho V.
\]

The scalar restriction of the first frozen zero consequently has second
derivative

\[
 \frac{h'PL_1}{Av}+\dot V-\kappa\rho V.
\]

Reflecting gives
\(S=\overline{h'PL_1/(Av)+\dot V-\kappa\rho V}\).
At the reflected root,
\(j_a=-\bar P\,\bar h'/(\bar A\bar v)\) and
\(K_2=-\bar L_1\), so
\(K_2j_a=\overline{h'PL_1/(Av)}\).
Finally \(\delta=\bar V\) and
\(\overline{\dot V}=Q^{-1}\dot\delta\), which reproduces (3).
This check distinguishes field differentiation, endpoint differentiation,
and conjugation of the common tangent denominator.

## 3. A sufficient actual-source estimate, with its unpaid premise exposed

### Conditional local conclusion

Suppose on a whole actual neighboring source interval that

\[
 |\mathcal T(t)|\le C|\delta(t)|.                            \tag{5}
\]

All other factors are smooth and bounded after a local shrink. Since
\(|Q|=|\tau|=1\), (3) implies
\(|d\delta/dt|\le C_1|\delta|\). Integrating in each direction from a
zero of \(\delta\) and iterating the integral inequality proves
\(\delta\equiv0\) on a smaller whole interval. This proof is ordinary
real-parameter uniqueness on the actual trace; it requires no holomorphic
state-space inverse for arbitrary sources.

In the fold sector P(t0) nonzero, this produces precisely the open-arc
premise used in A004, hence its qualified wall and graph continuation.
In the cubic sector it supplies only the open Delta-zero premise. To use
A004's P-identically-zero version one still needs to establish that additional
interval condition, for example by an independently proved bound
\(|P_t|\le C|P|\). A single flat P-zero does not supply it.

### First unproved line of this mechanism

The original complete source has not been shown to imply (5). At every
nonisolated smooth Delta-zero, all derivatives of Delta, hence of delta,
vanish, and (3) gives \(\mathcal T=0\) there. This is a statement on the
singular set. It gives no estimate of \(\mathcal T/\delta\) on its
complement, where (3) reads

\[
 \frac{\mathcal T}{\delta}
  =Q^{-1}\frac{\dot\delta}{\delta}-\kappa(y-z).               \tag{6}
\]

Thus the nonlinear feedback has been tested on neighboring actual traces,
not only at a frozen point. Its normal coefficient retains the derivative
whose control is needed. No claim is made that (5), or a different adequate
actual-source estimate, is impossible.

For the existing fold critical value \(\mathcal D\), the exact local
incidence formula \(\mathcal D=\delta^2 U\), U a nonzero holomorphic unit,
still gives \(\dot{\mathcal D}/\mathcal D=2\dot\delta/\delta+\dot U/U\).
Equation (3) identifies the full-source coefficient required to control
this ratio; it does not assume that U or the endpoint history is already
holomorphic in an exterior neighborhood.

## 4. Actual test of a stronger finite-root feedback proposal

This subsection is a **weak-assumption state-space diagnostic**. It is not
a perturbation through original scattering sources and it is not a necessary
route to singular uniqueness. It tests whether finite frozen multiplicity
alone supplies an order-m gain in the full J-valued vector field.

Freeze an actual good m-fold root, m=2 or 3. Keep the actual F and L fixed.
For small complex epsilon put

\[
 Y_\epsilon=(s+\epsilon,\psi_C(s+\epsilon)),\qquad
 R_\epsilon(\eta)=J((\eta_1-Y_{\epsilon,1})
                         (\eta_2-Y_{\epsilon,2})),
\]
\[
 C_{\epsilon,1}=C_1,\qquad
 C_{\epsilon,2}=C_2-E(C;s+\epsilon)R_\epsilon.
\]

Both components still solve the field Helmholtz equation, and
\(C_\epsilon(Y_\epsilon)=0\) exactly. Finite multiplicity gives
\(\|C_\epsilon-C\|=O(|\epsilon|^m)\) on a fixed bidisk.
The complete C-history vector field, however, changes at the fixed interior
evaluation \(\eta=(s,y)\) by

\[
 [J(-\epsilon(y-z))-1]\Pi L
  =\kappa\epsilon(y-z)\Pi L+O(\epsilon^2).                  \tag{7}
\]

Here \(y-z=\bar\rho\ne0\) and \(L\ne0\), so the linear coefficient
does not vanish. Thus an order-m small change in the incidence histories
can cause an order-one-in-epsilon change in their full source evolution.
A uniform estimate of that evolution by \(\|C_\epsilon-C\|\) cannot
follow just from this local finite correspondence and the full J formula.

The deliberately missing condition is exact global-source correlation:
\(C_\epsilon\) need not be the coefficientwise conjugate of the fixed F,
and is not the history of another original obstacle. Accordingly (7) does
not disprove (5) on the actual family. It locates why a broader analytic
incidence-space inverse is not automatically obtained and why the narrower
actual-source route of Section 3 is the relevant unpaid alternative.

For comparison, even a proposed majorant
\(e(t)^m\le C\int_0^t(t-r)^a e(r)\,dr\), with fixed a nonnegative,
would not rule out a smooth flat departure. For
\(e(t)=\exp(-1/t)\), t>0, extend by zero for t<=0. On
\([t-t^2,t-t^2/2]\), for sufficiently small t, e(r) is at least a fixed
positive multiple of e(t), and \((t-r)^a\ge(t^2/2)^a\).
The integral is therefore at least \(c t^{2a+2}e(t)\), whereas
\(e(t)^m/(t^{2a+2}e(t))\to0\) for m>1. This is a scalar-majorant
diagnostic only, not a realization by the original source.

## 5. Scope, reproduction, and next distinct mechanism

Equations (3) and the conditional implication (5) are author-level local
results. They apply under the full actual collar hypotheses and do not
promote any excluded-factor or global coverage statement. The finite type
2/3 facts are used only at their exact A004 scope. No successive source jet
H_m has been adjoined.

Reproduce (3) by first differentiating (4) at a fixed field coordinate and
only then evaluating at the moving root. Reproduce (7) by exact scalar
deflation and the first derivative J'(0)=-kappa. The proofs are analytic;
there is no numerical certificate. No external theorem is imported.

The first route stops at (5), not at a supposed impossibility result.
The materially different direct singular-arrival calculation, including
actual phase normal speed, original-mu domination, and exact local fold/cubic
J-history tests, is saved separately in DIRECT_SINGULAR_REACH_001.md.
