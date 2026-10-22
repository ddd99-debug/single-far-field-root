# B003 — actual source normalization and the singular history quotient

Problem: `cb2d/CB2D-R001-20261016`. Role: native B, AUTHOR investigation.
RH_MODE: `RETHLAS_ONLY`. History visibility: the supplied task, unchanged
same-session bearing originals, native memory, and the supplied frozen inbox.
Terminal verdict: **CHECKPOINT**. New statements below are author work awaiting
a different reviewer. They are not covered by the R1 review of B002.

The fixed HARD_END is `2026-10-18T21:21:40.818543Z`. This bounded stage does not
reset that clock, finish the round, or start a further stage.

## 1. Result and exact stopping point

The actual source supplies an exact factorization on its one-sided physical
trace. In the notation defined below, at every qualified actual mixed point,

\[
 K=-\frac{i}{2\bar\tau}(q,\bar q)^T,\qquad
 L=K\frac{\bar\tau}{\tau},\qquad
 N=\delta\frac{L_1}{K_1}.                                      \tag{1.1}
\]

Here the original arriving integer has been retained: the zero characteristic
trace belongs to \(\widehat F=F-i\nu B/2\), not in general to \(F\).
The two-component reflection identity is exact on compatible refined lifts,
but its derivative cancels identically in the two history equations, even
before a root velocity has been chosen. It therefore contributes no further
evolution equation there.

Formula (1.1) is a source-specific factorization of the actual trace, not a
regular division on a complex state space. Its denominator is nonzero when
\(q\ne0\), but it is evaluated at the physical source boundary of the global
history. The fixed bidisk used in B002 does not include that boundary point in
the required field coordinate. Eliminating this boundary evaluation introduces
\((\phi^c)'(Y_1)\), which is known only on the conjugate exterior; the desired
Schwarz lift sends the exterior base into the conjugate interior. Thus the
attempt encounters the unproved continuation it was meant to establish.

**First unpaid implication:** the actual global-source constraints must make
the source derivative \(K_1\) a controlled holomorphic state datum on a local
invariant family through the singular point (or supply the corresponding
source-specific uniqueness estimate). Neither the one-sided identity nor
the correlated reflection establishes this. This is a missing implication,
not a refutation of its possible truth for the original source.

## 2. Inputs, status, and novelty boundary

The following full proof bodies were read in this stage, with their supplied
hashes checked. No path recorded as an external provenance location was read.

| Object | SHA256 | Status used here |
|---|---|---|
| A004 singular history attack | `1c4d4e8fa677ae4e8decdb038cd683f39c0deb24a92dca6572db6d340cc28633` | Author derivations; no C verdict supplied |
| R1 B continuation report 003 | `5212ac0afebc8c29d07b9691478529676409fb36e4458d7863d34e5ded11bc4b` | Actual scoped reconstruction of B002, AUDIT_FINDING_ONLY |
| MAIN003 personal derivation | `8e797e56cb19e20ca933830e6c744e1fad11ceec14feabe84111616c90c84279` | Executed author whole-source connector/period/plane attack |
| MAIN004 working snapshot | `4e5050eae44080a6da54e15617ab87e8e914e437c65d785596d9318d730992e7` | INCOMPLETE, unreviewed author snapshot, frozen 17:26:49.950335Z |

The bearing sections of the later supplied A002 have hash
`113a00defc0448d26a53adb886920ccb07e11fb729041dff775f4d5c92066a21`.
Its cross extension, splitting, and reflection are reconstructed below from
the complete original fixed-cut source. This does not retrospectively change
B002's old frozen input or its hash. B002 itself remains byte-identical at
`8aced93273301cb983a9c1fe43b99ee5e7529a8e4740601ff63ef74068e229cb`.

The unchanged R002 N2b fixed-end proof was read in full. The R005 symbol and
phase proofs, R006 ratio/forcing proof, B001 and B002 were already read in this
same session and are reused only after hash comparison. Those works already
pay the principal determinant, physical density conjugacy, smooth source
derivatives, and the failure of the bare rank-one inverse. B002's conditional
continuation when \(\Delta\ne0\) now has the supplied R1 scoped reconstruction.
It is not a whole-target or a new B003 review.

The new calculation here is the fully sheet-corrected *horizontal physical
source trace*, its relation to coefficientwise reflection, and the restricted
numerator computation (7.5). No principal determinant or smooth ODE is being
renamed as a new regularity theorem. MAIN003's entire transition and full
connector do not disappear; their affine cancellation was already executed
there. Its actual-density Volterra inverse is not new information here.

## 3. Exact original objects and domains

Let \(D=D_-\), \(G=\mathbb C\setminus\overline D\),
\(\Gamma=\partial D\), and let \(b:[0,T]\to\Gamma\) be the original positive
arclength parametrization with fixed cut \(b(0)=b(T)=a_*\). Write
\(\tau=b'\), so \(|\tau|=1\). The original normal is \(-i\tau\).
The argument uses an interval away from the cut; endpoint changes are recorded
by the actual integer transport. A star on a domain denotes complex
conjugation of that domain. It is not the field operation \(\#\).

The original fixed plane has coefficient one,
\(p(z,w)=\exp(\lambda z+\eta w)\), \(\lambda\eta=-\kappa\),
\(\kappa=k^2/4\). Its companion is \(p^{-1}\). The two vector components use
the actual densities \(f_1=q_-\), \(f_2=\overline{q_-}\), the entire regular
parts \(E,E^c\), and the same actual source logarithms. In particular
\(E^c=E-iJ/2\); no regular term is dropped. Define

\[
 J(v)=\sum_{m\ge0}\frac{(-\kappa v)^m}{(m!)^2},\quad
 A_t(z,w)=\int_t^T J((z-b(u))(w-\bar b(u))) f(u)\,du,\quad
 B(z,w)=A_0(z,w),                                               \tag{3.1}
\]

where \(f=(q_-,\bar q_-)^T\). These are full partial arcs and the whole wall,
not local substitutes. The two other actual densities \(q_+,\bar q_+\) occur
in the corresponding complete outer-wall formulas; they are not identified
with these inner-wall densities. The common exterior field and its two-wall
entire transition remain the ones determined by those distinct full sources.

For either component the complete source is

\[
 U_f^{\sigma\rho}(z,w)=p_f(z,w)-\int_0^T E_f(t_u)f(u)\,du
 +\frac1{4\pi}\int_0^T J(t_u)
       [\ell_z^\sigma(u;z)+\ell_w^\rho(u;w)]f(u)\,du,             \tag{3.2}
\]

with \(t_u=(z-b(u))(w-\bar b(u))\) and unchanged fixed-end logarithms

\[
\ell_z(u;z)=\log(z-a_*)+\int_0^u\frac{b'(v)}{b(v)-z}\,dv,\quad
\ell_w(u;w)=\log(w-\bar a_*)+\int_0^u
                   \frac{\bar b'(v)}{\bar b(v)-w}\,dv.            \tag{3.3}
\]

The original realization \(S_-q_-=p\) gives \(U^{ii}=0\) on
\(D\times D^*\) for both components. This follows from the physical interior
identity by the holomorphic uniqueness argument on the totally real diagonal
in N2b. It does **not** identify an exterior continuation with an interior
zero branch. The source jumps on compatible cut charts are

\[
 [U]_{z:e-i}(b(t),w)=-\tfrac i2 A_t(b(t),w),\qquad
 [U]_{w:e-i}(z,\bar b(u))=+\tfrac i2 A_u(z,\bar b(u)).             \tag{3.4}
\]

Let \(\mathcal X\) be the entire-in-\(z\) extension of \(U^{ie}\) and
\(\mathcal Y\) the entire-in-\(w\) extension of \(U^{ei}\), on compatible
individual logarithmic covers. Thus their domains are
\(\mathbb C\times\widetilde G^*\) and
\(\widetilde G\times\mathbb C\), respectively. On a matched refinement of
the exterior product write

\[
 U_0=\mathcal X_0+\mathcal Y_0.                                 \tag{3.5}
\]

The subscript zero fixes the reference lift, including its physical starting
normalization. It does not declare an actual arriving sheet to be zero.

For clarity about all periods, a change of refined lifts by integers
\((a,b)\) changes \((\mathcal X,\mathcal Y)\) by
\((iaB/2,ibB/2)\) and \(U\) by \(i(a+b)B/2\). A change with total zero
changes the two components oppositely. Coefficientwise conjugation and
exchanged paths change these integers to their negatives.

On the actual fixed integer layer the moving source reference is

\[
 F_t=\mathcal X_0-\tfrac i2 A_t+\tfrac{i\nu}{2}B.                \tag{3.6}
\]

If its supplied chart was \(\mathcal X_{\rm arr}-iA_t/2+inB/2\), and the
specified transport compares \(\mathcal X_{\rm arr}\) with \(\mathcal X_0\)
by \(imB/2\), then \(\nu=n+m\). Both \(n\) and \(m\) are fixed by the
actual lifts, not chosen to make a value vanish. In the original matching
chart \(m=0\). All subsequent formulas keep \(\nu\); a cut crossing changes
the arc and the appropriate integer together. We never replace the arriving
equation \(F_t(X(t))=0\) by a normalized equation.

The actual exterior graph and its reflected boundary point are

\[
 X(t)=(z,g)=(b(t),\phi(b(t))),\qquad
 Y(t)=(s,y)=(\bar b(t),\overline{\phi(b(t))}).                    \tag{3.7}
\]

Here \(g\in G^*\) at a mixed point and \(y\in G\). The graph is holomorphic
on its actual exterior collar with the regular boundary traces in the
qualification under consideration; it is not assumed to extend through the
wall. Let \(v=\phi'(z)\), \(L=DF_t(X)(1,v)^T\), and use a dot for
\(\tau^{-1}d/dt\) along the actual trace. Field derivatives of \(F_t\) are
taken with its endpoint held fixed. These conventions are essential.

## 4. Reconstruction of the characteristic extension and its physical trace

### Statement and hypotheses

Under the complete original interior zero identity, fixed-cut source (3.2),
and original smooth source and density, the extensions in (3.5) exist. Their
one-sided source traces are locally uniform in the other entire coordinate.
For all finite \(\zeta\in\mathbb C\) and source parameters \(u,t\) in a
compatible cut interval,

\[
 F_t(\zeta,\bar b(u))\big|_{G^*}
 =\frac i2\int_u^t J((\zeta-b(r))(\bar b(u)-\bar b(r)))f(r)\,dr
       +\frac{i\nu}{2}B(\zeta,\bar b(u)).                       \tag{4.1}
\]

An integral with reversed endpoints has its signed meaning. Formula (4.1)
retains the two full arcs \(A_u-A_t\), rather than discarding their histories.

### Proof, including the domain step

Split (3.2) as \(\mathrm{Core}_f+Z_f^\sigma+W_f^\rho\), where Core is
the plane minus the full regular \(E_f\) integral, \(Z\) the full \(\ell_z\)
integral, and \(W\) the full \(\ell_w\) integral. Core is entire,
\(Z^i\) is holomorphic on \(D\times\mathbb C\), and \(W^i\) on
\(\mathbb C\times D^*\). The zero identity gives
\(\mathrm{Core}+Z^i=-W^i\) on their overlap. These expressions glue to a
function \(T_f\) on their union.

Choose interior centers and a common radius \(r>0\). If \(a_{mn}\) are the
common Taylor coefficients, Cauchy's formula on the polydisks of radii
\((r,R)\) and \((R,r)\) gives

\[
 |a_{mn}|\le\min(M_1(R)r^{-m}R^{-n},M_2(R)R^{-m}r^{-n})
 \le\sqrt{M_1(R)M_2(R)}(rR)^{-(m+n)/2}.                          \tag{4.2}
\]

For each finite desired radius choose \(R\) larger than its square divided
by \(r\). The Taylor series converges on that polydisk, giving entire \(T_f\).
Identity on the original connected sets then yields

\[
 \mathcal X_f=T_f+W_f^e,\qquad
 \mathcal Y_f=\mathrm{Core}_f+Z_f^e-T_f.                          \tag{4.3}
\]

This proves both the extension and the exact splitting (3.5). The original
regular parts and plane survive in Core and \(T_f\). The integer increments
follow directly from (3.3); no sourcewise mode expansion or spectral inverse
has been made.

The \(w\)-log integral in \(W^e\), with its smooth density and entire kernel,
has the usual one-sided logarithmic trace on the original smooth curve.
This can be checked in a local source coordinate by separating the Taylor
value of the density/kernel: the remaining difference removes the Cauchy
singularity after differentiation. Iterating this subtraction gives the
finite smooth derivative traces used below. Bounds are uniform for
\(\zeta\) on compact sets because the kernel and its derivatives are entire
and the source interval is compact. The cut endpoint has a fixed local
exterior lift; the two descriptions differ by the displayed entire period.
This is precisely the direct trace argument in N2b, now applied to (4.3).

For \(\zeta\in D\), (3.4) and \(U^{ii}=0\) give
\(\mathcal X_0(\zeta,\bar b(u))=iA_u(\zeta,\bar b(u))/2\).
The trace of (4.3) is entire in \(\zeta\), by local uniform convergence
(equivalently by Cauchy's formula on compact \(\zeta\)-circles).
The identity theorem therefore gives this equality for every finite
\(\zeta\). Substitution in (3.6) proves (4.1).

### Exact diagonal normalization and transverse derivative

Define only for algebraic bookkeeping

\[
 \widehat F_t=F_t-\tfrac{i\nu}{2}B.
\]

Putting \(u=t\) in (4.1) gives
\(\widehat F_t(\zeta,s)=0\) as a one-sided trace. With the endpoint \(t\)
held fixed, differentiating (4.1) in \(u\) at \(u=t\) gives

\[
 \widehat F_{t,1}(\zeta,s)=0,\qquad
 K(t):=\widehat F_{t,2}(\zeta,s)
       =-\frac{i}{2\bar\tau(t)}f(t).                            \tag{4.4}
\]

The integral derivative at its collapsed endpoints is \(-f(t)\), since
\(J(0)=1\). There is no residual integral at that endpoint; away from it,
the complete integral in (4.1) remains. The vector \(K\) is independent of
\(\zeta\). For the uncorrected history the corresponding traces are
\(F_t=i\nu B/2\), \(F_{t,1}=i\nu B_1/2\), and
\(F_{t,2}=K+i\nu B_2/2\). These extra terms cannot be dropped.

Scope: (4.4) is a source-face trace, not holomorphy on a bidisk around
\((\zeta,s)\). It does not extend either original exterior field into its
interior zero integral. The result is valid componentwise for the two
distinct full-wall sources with their own actual cuts and densities.

## 5. Coefficientwise reflection, with the periods and overlap paid

Let \(\Pi(a,b)^T=(b,a)^T\), let \(\sigma(\eta_1,\eta_2)=(\eta_2,\eta_1)\),
and set

\[
 C_t(\eta)=\overline{F_t(\bar\eta_1,\bar\eta_2)}.                \tag{5.1}
\]

Conjugation here is coefficientwise; it is not field \(\#\) at the same
mixed point. Conjugating (3.2) exchanges its two coordinate sides after
\(\sigma\), changes \(p\) to \(p^{-1}\), changes \(E\) to \(E^c\), and
changes the density to its actual conjugate. The initial source logs were
chosen by conjugation and the continued coordinate paths must be reflected
and exchanged. Consequently, on those matched refinements,

\[
 \overline{\mathcal X_0(\bar\eta)}=\Pi\mathcal Y_0(\sigma\eta),\quad
 \overline{A_t(\bar\eta)}=\Pi A_t(\sigma\eta),\quad
 \overline{B(\bar\eta)}=\Pi B(\sigma\eta).                       \tag{5.2}
\]

The first equality holds on the original mixed domains by (3.2), and on
their entire-coordinate extensions by uniqueness. The other two follow
directly from the real coefficients of \(J\). Thus

\[
 C_t(\eta)=\Pi[\mathcal Y_0(\sigma\eta)
                      +\tfrac i2A_t(\sigma\eta)
                      -\tfrac{i\nu}{2}B(\sigma\eta)]
          =\Pi[U_0(\sigma\eta)-F_t(\sigma\eta)].                 \tag{5.3}
\]

The last expression initially has the genuine overlap
\(\eta_1\in\widetilde G^*\), \(\eta_2\in\widetilde G\), with compatible
refined paths. The first expression is holomorphic on
\(\mathbb C\times\widetilde G\), so extends that *difference* in the first
coordinate. Neither summand \(U_0\) or \(F_t\) is thereby extended separately
across its \(w\)-source face. In particular one cannot substitute an interior
zero value for \(U_0\) on the right of (5.3).

If the full field in the chosen comparison is the actual lift
\(U_\ell=U_0+i\ell B/2\), (5.3) reads exactly

\[
 C_t=\Pi[U_\ell-F_t-\tfrac{i\ell}{2}B]\circ\sigma.              \tag{5.4}
\]

In particular with \(\ell=\nu\) the correction is \(-i\nu B/2\).
The naive formula \(C_t=\Pi(U_\nu-F_t)\circ\sigma\) is wrong in general.
Changing the refinement transports all integers in (5.2)-(5.4), including
their reflected signs; the identity has not selected a convenient sheet.

## 6. Test of invariance: the correlated reflection gives an exact cancellation

Endpoint differentiation of (3.6), at fixed field variables, and subsequent
differentiation of \(F_t(X(t))=0\), give respectively

\[
 \partial_tF_t(\xi)=\tfrac i2J((\xi_1-z)(\xi_2-s))f(t),\qquad
 L=-\frac{i}{2\tau}f(t).                                       \tag{6.1}
\]

Conjugating with the same real endpoint, then dividing by \(\tau\), gives
the exact complete history evolution

\[
 \dot F(\xi)=-J((\xi_1-z)(\xi_2-Y_1))L,\qquad
 \dot C(\eta)=+J((\eta_1-Y_1)(\eta_2-z))\Pi L,\qquad
 DC(Y)\dot Y=-\Pi L.                                          \tag{6.2}
\]

The last equation is differentiation of the actual reflected zero. No
conjugation of the nonphysical kernel at \(X\) was substituted in this
derivation. In particular the earlier nonzero \(K-\bar K\) remainder has
not been asserted to vanish. Fixed \(n\) and reference terms remain in
\(F,C,DF,DC\); only their endpoint derivatives are zero.

On the true common exterior overlap define

\[
 \mathcal H(\xi)=F(\xi)+\Pi C(\sigma\xi)-U_0(\xi).
\]

The first two equations of (6.2), with the full source \(U_0\) fixed, give

\[
 \dot{\mathcal H}(\xi)
 =-J((\xi_1-z)(\xi_2-Y_1))L
  +J((\xi_2-Y_1)(\xi_1-z))L=0.                                \tag{6.3}
\]

This holds independently of \(\dot Y\), \(\delta\), and the rank of
\(DC(Y)\). Thus the affine reflection constraint is invariant, but it
does not determine the undetermined kernel velocity at a singular root.
The fixed entire periods have opposite signs and cancel as well. This is
an exact test on the complete actual source, not an abstract choice of
unrestricted densities.

Differentiating the *moving* source normalization from (4.4), for fixed
\(\zeta\), gives a different identity:

\[
 0=\dot{\widehat F}(\zeta,s)+K\dot s=-L+K\dot s,
 \qquad \dot s=\bar\tau/\tau.                                 \tag{6.4}
\]

Indeed the kernel in (6.2) is exactly one when \(\xi_2=s=Y_1\).
This proves the first two identities in (1.1) with all physical correlations
retained. Its velocity is the original source tangent, not a newly selected
solution of a DAE.

## 7. The restricted numerator and tangent, derived from these source constraints

Use a qualified good collar with \(q\ne0\), \(A=F_{1,2}(X)\ne0\), and
\(C_{1,2}(Y)\ne0\). In the main's reduction set

\[
 h=\frac{F_{2,2}(X)}{F_{1,2}(X)},\quad
 j=\frac{C_{2,2}(Y)}{C_{1,2}(Y)},\quad
 \delta=C_{2,1}(Y)-jC_{1,1}(Y),\quad
 V=L_2-hL_1,\quad \theta=1-hj.                                 \tag{7.1}
\]

Solving the first component \(C_1(s,\psi_C(s))=0\) and setting
\(E(C;s)=C_2(s,\psi_C(s))\) gives \(E_s(Y_1)=\delta\).
The chain rule in (6.2) gives
\(\dot E(C;s)=J_s(L_1-j(s)L_2)\); at the actual root it follows that

\[
 \delta\dot Y_1=jL_2-L_1=jV-\theta L_1=:N.                     \tag{7.2}
\]

These equations reproduce the supplied MAIN004 calculation; they are not
accepted solely because that incomplete snapshot states them.

To test the extra source information without dividing by \(\delta\), put
\(\widetilde U=U_0-i\nu B/2=U_{-\nu}\) on the reflected comparison lift.
Equations (5.3) and (4.4) give

\[
 C=\Pi(\widetilde U-\widehat F)\circ\sigma.                      \tag{7.3}
\]

This equality and the following derivatives at \(Y=(s,y)\) are first
one-sided limits from the true overlap. Their left sides already have
analytic germs there because \(C\) is holomorphic on
\(\mathbb C\times\widetilde G\). The reflected actual graph is
\(z=\phi^c(w):=\overline{\phi(\bar w)}\) on \(G^*\), with boundary
value \(y=\phi^c(s)\). It is a zero graph of \(\widetilde U\), with the
opposite actual sheet. Consequently
\(\widetilde U_w(y,s)=-v_c\widetilde U_z(y,s)\), where
\(v_c=(\phi^c)'(s)=\bar v\) is its one-sided boundary derivative.

Let \(R=\Pi\widetilde U_z(y,s)\). Differentiating (7.3) and using (4.4)
now yields the full source-restricted columns

\[
 DC(Y)e_2=R,\qquad DC(Y)e_1=-v_cR-\Pi K.                        \tag{7.4}
\]

Since \(j=R_2/R_1\), subtraction cancels the reflected graph derivative:

\[
 \boxed{\delta=jK_2-K_1,\qquad
 N=jL_2-L_1=\delta\,\frac{L_1}{K_1}.}                          \tag{7.5}
\]

The last equality uses (6.4); \(K_1\ne0\) follows from actual \(q\ne0\).
This is the promised restricted-numerator calculation. It is valid at
\(\delta=0\) without taking a singular quotient or assuming an interval of
singular points. It applies in both the frozen quadratic sector \(P\ne0\)
and the cubic sector \(P=0\) whenever the displayed good-collar hypotheses
hold. It does not use a derivative of \(\Delta=0\) off its actual set.

As a check using the original conjugacy, at the actual point
\(j=\bar h\), \(K_2/K_1=\bar q/q\), and
\(L_2/L_1=\bar q/q\). Thus (7.5) agrees with
\(\delta=\bar V\) and \(\dot Y_1=\bar\tau/\tau\) in the snapshot's
normalization. At a good singular point \(\Delta=0\),
\(h=\bar q/q\), \(|h|=1\), \(V=\delta=\theta=0\), as required.

It follows on the actual trace that \(|N|=|\delta|\). This is the value
identity \(|\bar\tau/\tau|=1\), not an estimate for two nearby histories.
It cannot be used as a Lipschitz estimate for state differences or for the
fold discriminant away from the actual trace.

## 8. Why this does not yet give a regular lift of the actual source family

### 8.1. The boundary evaluation is exactly where the new denominator lives

In B002 the fixed history bidisk for \(F\) is centered at the mixed point
\((b,g)\), with its \(w\)-disk strictly inside \(G^*\). Its reflected
bidisk for \(C\) is centered at \((s,y)\), with its second disk strictly
inside \(G\). Cauchy derivative evaluation on these disks is bounded.
They are the spaces used by the supplied R1 reconstruction.

By contrast \(K=\widehat F_w(\zeta,s)|_{G^*}\) has second field coordinate
\(s\in\partial G^*\). Even retaining the entire first coordinate and the
whole exterior history does not put a complex neighborhood of that point
in its second-coordinate domain. A norm that includes smooth boundary
traces may define the evaluation at a *fixed* source point; it still does
not define holomorphic evaluation at an arbitrary nearby complex \(Y_1\)
on both sides of the source boundary.

The attempted quotient would be
\(Q=L_1/K_1\). Its formal state differential is

\[
 dQ=\frac{K_1\,dL_1-L_1\,dK_1}{K_1^2}.                        \tag{8.1}
\]

The known nonzero denominator removes no difficulty in \(dK_1\).
The global source identities have not constructed an invariant analytic
state manifold on which that differential is controlled. Merely calling
the set of actual histories such a manifold would assume the result:
its only presently given parameter is the original smooth boundary
parameter. No other density or physical experiment is introduced here.

### 8.2. Eliminating the boundary evaluation exposes the missing reflected coordinate

The columns (7.4) give a formula using local \(C\) derivatives:

\[
 K_1=-C_{2,1}(Y)-v_c(Y_1)C_{2,2}(Y),\qquad
 K_2=-C_{1,1}(Y)-v_c(Y_1)C_{1,2}(Y).                            \tag{8.2}
\]

All the \(C\) evaluations are holomorphic on the good reflected bidisk.
The remaining coefficient is \(v_c=(\phi^c)'\), known on the conjugate
exterior and smoothly on its boundary. Formula (8.2) is therefore a
genuine alternative only if its evaluation at the variable \(Y_1\) has
already been paid.

For the desired lift with \(Y_1(b(t))=\bar b(t)\), its boundary derivative
is \(Y_1'(b)=\bar\tau/\tau\ne0\). The induced antiholomorphic reflection
\(r(z)=\overline{Y_1(z)}\) fixes the wall and reverses its two sides. This
is seen directly on a normal displacement: multiplication by
\(\bar\tau/\tau\) followed by conjugation fixes the tangent and negates
the normal. Hence for exterior base points sufficiently close to the wall,
\(Y_1(z)\) lies in the conjugate **interior**. The coefficient
\((\phi^c)'(Y_1(z))\) in (8.2) then lies outside its presently known
domain. Assuming it extends first is the graph-continuation premise this
calculation was intended to prove. Boundary smoothness does not pay that
extension. Taking the opposite base side would instead require \(\phi\)
there in \(L\), and makes the same unpaid assumption.

This domain obstruction concerns the actual constrained source, not a
counterexample made from unrelated histories. It explains why (7.5)
has not converted the singular state equation into the regular B002 one.

There is also an exact algebraic check on trying to remove this coefficient
by treating both reflected coordinates as unknowns. Along the actual curve
\(\dot Y_2=v_c\dot Y_1\). Substituting this into the first formula in (8.2)
and then into \(L_1=K_1\dot Y_1\) gives only

\[
 C_{2,1}(Y)\dot Y_1+C_{2,2}(Y)\dot Y_2=-L_1,
\]

which is the second component of the already imposed equation (6.2).
Thus this elimination does not add an independent velocity equation at
rank one. Treating the known original smooth \(K(t)\) as a prescribed real
coefficient gives smooth trace evolution; no analytic coefficient bound
in the complex base variable follows from doing so.

### 8.3. Adding the source derivative as a state variable does not close the system

One can declare \(K\) to be an extra variable and set \(Q=L_1/K_1\).
To check whether this actually repairs the evolution, differentiate its
source definition. Every component of \(\widehat F\) solves
\(\widehat F_{12}=-\kappa\widehat F\). From (4.4),

\[
 \widehat F_{22}(\zeta,s)
   =H_2-\kappa K(\zeta-z),\qquad H_2=\widehat F_{22}(z,s)|_{G^*}.
\]

At fixed fields (6.2) gives
\(\dot{\widehat F}_2(\zeta,s)=\kappa(\zeta-z)L\), because
\(J'(0)=-\kappa\). Therefore

\[
 \dot K=\kappa(\zeta-z)L+
       [H_2-\kappa K(\zeta-z)]\dot s=H_2\dot s.                 \tag{8.3}
\]

The cancellation uses exactly \(L=K\dot s\). It transfers the missing
source datum to the next transverse derivative \(H_2\); it does not supply
that derivative as a controlled holomorphic functional. Repeating this
operation gives further one-sided source jets without a proved analytic
jet bound or closure. No finite closure or convergent infinite-state
analytic estimate is established by the current identities.

This is the horizontal source counterpart of the preserved vertical trace
and full Green identities already examined by A004/MAIN003. Equation (8.3)
shows the cancellation rather than advertising it as an independent source
exclusion. The known fixed-geometry Volterra reconstruction recovers the
same actual \(q\) from its characteristic boundary datum; it supplies
neither the missing domain for that datum nor the needed state estimate.

### 8.4. What the calculation changes, and what it does not claim

The previous unrestricted local history inverse fails at \(\det DC=0\).
This test locates an actual-source denominator \(K_1\ne0\) which would
remove that algebraic singularity **if its functional domain and evolution
were paid**. Thus a future attempt should address that concrete source
functional, or a comparably explicit estimate, rather than infer a new
constraint from reflection alone. The source identity is stronger than
an arbitrary local history, but its strength is presently one-sided.

No nonphysical DAE example is used to declare this source family incapable
of regularizing the division. Conversely, the smooth actual quotient
\(\bar\tau/\tau\) is not promoted to a holomorphic state quotient.
The fold relation \(\mathcal D=\mathrm{unit}\,\delta^2\), its pointwise
tangent drift, and the cubic tangency in the supplied snapshot remain
consistent with the calculation, but acquire no new neighborhood estimate
from it. This is the specific checked reason to stop this bounded attack.

## 9. Degenerate sectors, original measure, and global debt

The algebraic trace statements (4.1)-(6.4) do not require \(\Delta\ne0\).
The scalar reduction (7.1)-(7.5) requires the stated nonzero denominators;
no mass claim is made where they fail. In particular:

* The good singular sector includes both the frozen quadratic \(P\ne0\)
  and cubic \(P=0\) types from A004. The new factorization does not exclude
  either type and does not require a singular arc.
* Points with \(q=0\), a missing good derivative, failed graph qualification,
  or other excluded denominator remain assigned to their original objects
  and earlier qualified localization debts. They are not discarded here.
* B002's \(\Delta\ne0\) continuation is retained with the new supplied R1
  scoped reconstruction. Rank-real degeneracy is not silently equated with
  \(\Delta=0\). No additional original-measure nullity follows from B003.

Under hypothetical N2, R005 C retains only its audited implication for the
same actual source, same normalized surface \(S\), and original disk angular
measure \(\mu\): \(\mu(\mathrm{Mixed})>0\). Neither a positive-measure arc,
a conditioned disk mean, a proper projection, nor a finite global degree
is inferred. The full proof and same-\(S\)/same-\(\mu\) localization bodies
were read earlier in this unchanged session and remain hash-bound.

Even a successful future local lift would leave the separate global
implication from continuation of qualified arrivals to exclusion of this
positive original-\(\mu\) witness. Artificial exits, endpoint changes and
joint-versus-marginal control are not paid by a local regular quotient.
The original nonanalytic inner geometry, complete outer wall, annular
resonance kernels, and hidden fluid all remain. Equal-data optical and
radiation quantities remain equal; no positive difference is introduced.
The earlier forcing \(-h'U_w\) and \(L(ph)=4\eta p h'\) is unchanged,
including its ambient volume terms. M, N2, X2 and CB2D remain open.

## 10. Reproduction and handoff

The calculations require no numerical certificate and use no new imported
external theorem. The single bounded theorem-search query is retained as
provenance; its results were not used. In particular a theorem requiring
analytic boundary, an elliptic deformation with an already available
neighborhood, or a Robin-function asymptotic does not supply (8.1).

To reproduce: check the supplied manifests and the read ledger; insert the
unchanged N2b logs in (3.2); use (4.2) for the entire-coordinate extension;
take the one-sided trace before setting \(u=t\); carry the integers through
(5.2); differentiate at fixed field variables in (6.1); then compute the
two columns in (7.4). The two decisive cancellations are (6.3) and (8.3).
Finally inspect the domains in (8.2), not merely its algebraic denominator.
`finalize_003.ps1` checks input bindings and prior-output preservation and
writes this stage's ledger and checksums; it is not mathematical verification.

The exact handoff to the original main is (7.5), with (8.2) and (8.3) as the
first domain/evolution obstruction. The main's live work is not assessed
beyond the supplied incomplete snapshot. No C A004 review was supplied or
inherited. New B003 claims require a different reviewer. There is no mature
full M/N2 candidate and no whole-problem verifier submission.
