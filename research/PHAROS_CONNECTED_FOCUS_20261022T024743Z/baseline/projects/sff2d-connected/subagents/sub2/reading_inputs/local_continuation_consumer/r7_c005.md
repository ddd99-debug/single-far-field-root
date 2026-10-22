# R007 C — first exact-source factorization report 005

Terminal verdict: CHECKPOINT. Finding: AUDIT_FINDING_ONLY at the exact
reconstructed local scopes below. RH_MODE = AUDIT_RH.
Problem_id: cb2d/CB2D-R001-20261016. Same native C session.

## 1. Version binding, independence and challenge

All 53 entries of the two new frozen manifests were checked for SHA256 and
byte count before proof-body reading. The complete final bearing bodies are:

- MAIN_004/PERSONAL_DERIVATION_004.md, 33084 bytes,
  707a755834287d7b28b44f31a20f40581faa19319d5b7a2315df7847343fe75c.
- MAIN_004/CONFLUENCE_003.md, 13010 bytes,
  20dd01bc0bedb5f518efeca6e4562c90c816d9d67161828b649d50822d4634ee.
- B_SOURCE_CLASS_003/B003_ACTUAL_SOURCE_CLASS_TEST.md, 30823 bytes,
  e1b800c05e1d31de7f75836e4a1180452966b66c48de6b7e520c7259fa7f96e0.
  Its RESULT_003.md was read for the author's exact claimed scope.

B used an explicitly incomplete MAIN004 snapshot,
4e5050eae44080a6da54e15617ab87e8e914e437c65d785596d9318d730992e7,
frozen at its recorded 17:26:49.950335Z. This review uses the FINAL main
body named above. B's statements about its own input are not treated as
review of the final version. Main's final text still records B003 pending;
that is its historical version limit, not the current mathematical status.

The actual prior full readings of A001, final A002, B002 and A004, and the
bearing N2b source body, were reused after hash matching to C's own ledgers.
The exact N2b logs, jumps and derivative clauses and A002 cross-domain and
reflection clauses were reread. No newly bearing historical result is
imported through an author ledger or result tag. The 77 prior read paths
checked at entry were unchanged. My old anchored-K note is not an
independently accepted dependency of this report.

No later main/B response was read before this report was frozen.
This is not a whole-chain M/N2 review, neither of two required complete
candidate rebuilds, and not a whole-target verification.

The independent challenge was: does B's nonzero actual-source derivative
really remove the singular history inverse, once both phases, source
normalization and global reflection are imposed? Or does the proposed
regular coefficient live at a field-coordinate boundary absent from the
state domain? The calculation below confirms the factorization but locates
that exact domain issue. It also checks whether the source constraints
already supply a missing invariant or uniqueness estimate; none is found
in the supplied proofs.

## 2. Complete actual histories and notation

On one actual regular source collar of the original S set
z=b(t), tau=b_t, |tau|=1, g=phi(b), v=phi'(b),
X=(z,g), Y=(s,y)=(bar b,bar g).
Keep the original full inner density vector f=(q_-,bar q_-) and its
original source cut T. The distinct outer density q_+ is retained in its
own wall formulas and the genuine common-exterior comparison; it is
never set equal to q_-.

Use kappa=k^2/4, J(u)=sum_m(-kappa u)^m/(m!)^2.
The complete fixed-end histories are

 F_t(xi)=Xcal_0(xi)-(i/2)A_t(xi)+(i nu/2)B(xi),
 A_t(xi)=integral_t^T J((xi1-b(r))(xi2-bar b(r)))f(r)dr.       (1)

The actual period B=A_0 and Xcal_0 include the prescribed full source
data. If the arriving reference differs from the reference-zero lift by
imB/2, then nu=n+m, with BOTH integers fixed by transport. It is not a
choice of zero arriving sheet. On a fixed local source interval nu is
constant; a changed cut or lift requires changing its reference/arc data.

Each component satisfies the field PDE F_12=-kappa F, and at fixed
field variables

 partial_t F_t(xi)=(i/2)J((xi1-z)(xi2-s))f(t).
 F_t(X(t))=0,  L=DF_t(X)(1,v)=-if/(2tau).                    (2)

Let C_t(eta)=overline(F_t(bar eta1,bar eta2)), and let Pi swap the two
phase components. A dot denotes tau^{-1}d/dt on the actual source trace.
Thus the exact two history equations are

 dot F(xi)=-J((xi1-z)(xi2-Y1))L,
 dot C(eta)=+J((eta1-Y1)(eta2-z))Pi L.                       (3)

This coefficientwise reflection is not physical # at a mixed point.
Before any holomorphic evolution is constructed, dot is just the
displayed derivative along the smooth real source.

In main's notation P=F_1,1(X), A=F_1,2(X), B_m=F_2,2(X), h=B_m/A,
Delta=q B_m-bar q A and V=L2-hL1=P_barq-hP.
To avoid a collision with the full-wall vector B, I write B_m for main's
scalar B. Similarly rho=g-bar b is the nonzero geometric gap, while
m_mis=bar q-hq=-Delta/A is the phase mismatch. They are different quantities.

Main's finite-type statements require the explicit good factors
q A B_m v h' !=0. B's scalar factorization needs q!=0 and the specified
nonzero implicit derivative A, equivalently C_1,2(Y)=bar A!=0, as well as
the actual regular graph/domain hypotheses. It does not divide by P.

## 3. Scalar source equation, fold and actual critical speed

Since C_1,2 is nonzero on a fixed smaller reflected bidisk, solve

 C_1(s0,psi_C(s0))=0,
 E(C;s0)=C_2(s0,psi_C(s0)),  j(C;s0)=C_2,2/C_1,2.

Here s0 is a free FIELD coordinate, not the moving endpoint Y1.
These functions depend holomorphically on the nearby bounded analytic
history C by the parameter-dependent implicit contraction and interior
Cauchy estimates. Set
J_s0=J((s0-Y1)(psi_C(s0)-z)).

At fixed s0, differentiating the first implicit equation using (3) yields

 dot psi_C(s0)=-J_s0 L2/C_1,2,
 dot E(C;s0)=J_s0[L1-j(C;s0)L2].                            (4)

Every regular/reference/remote-arc/period term remains in C, its implicit
root, j and L. Only the explicit state derivative is a J kernel.

At the actual root E(C;Y1)=0, define

 delta=E_s(Y1)=C_2,1-j C_1,1,
 theta=1-hj,  N=jL2-L1=jV-theta L1.

Then

 delta dot Y1=N.                                           (5)

On the actual trace j=bar h and delta=bar V, since the field derivatives
of C are the coefficientwise conjugates of those of F at X.
Also V=iDelta/(2tau A), so
delta=-i bar Delta/(2bar tau bar A). At a good Delta-zero point
V=delta=theta=0. Those equalities alone do not prove a holomorphic
division of N by delta near that state.

At a flat good singular point with P!=0, the earlier reconstructed jets
give the nonzero frozen second derivative

 S=E_ss(Y1)=overline(-i P q h'/(2tau A v)) !=0.               (6)

Let c(C) solve E_s(C;c)=0, and Dcal(C)=E(C;c(C)).
The implicit theorem supplies c holomorphically in C, without requiring
actual histories to be holomorphic in the endpoint. Along the actual
source variation,

 dot Dcal=J_c[L1-j(c)L2],  dot c=-dot E_s(c)/E_ss(c).         (7)

The dc term in the first identity vanishes because E_s(c)=0.
At the singular root c=Y1 the bracket in (7) is zero, with J_c=1.

To compute the speed independently set
R=C_1,2=bar A, Pc=C_1,1=bar P and
Tj=C_2,22-jC_1,22=overline(Ah'/v).
At the root C_1=C_2=0, so their mixed derivatives vanish.
Along the first zero curve psi_s=-Pc/R, and therefore

 j_s=-Pc Tj/R^2,
 dot E_s=-L2 j_s=L2 Pc Tj/R^2.                              (8)

The differentiated J term in (4) vanishes at this point because its
multiplier L1-jL2 is zero; J has not been replaced by 1 nearby.
Insert L2=-i bar q/(2tau) and (6). The ratio in (7) gives

 dot c=bar tau/tau=dot Y1.                                 (9)

The sign is positive. Thus the fold center has the actual first velocity
at the stated flat singular point. This is tangency at that point,
not invariance of a critical stratum on a neighboring interval.

For nearby C, Taylor integration at its simple critical point gives

 E(C;s0)=Dcal(C)+(s0-c)^2 u(C,s0),
 u(C,c)=E_ss(C;c)/2 !=0.

On the LOCAL incidence E(C;Y1)=0 put a=Y1-c. Then

 Dcal=-a^2 u(C,Y1),
 delta=a[2u+a u_s],
 Dcal=delta^2 U(C,Y1),  U=-u/(2u+a u_s)^2.                 (10)

Shrink the history/root neighborhood so 2u+a u_s is nonzero.
U is a nonzero holomorphic unit, with U0=-1/(2S).
This is an exact factorization on that local incidence, not an identity
asserted on unrelated states with arbitrary Y1.

Along an actual differentiable path, (10) gives

 dot Dcal=2U delta dot delta+(dot U)delta^2.                 (11)

It does not give |dot Dcal|<=C|Dcal| through a singular point:
when delta!=0, the logarithmic derivative still contains
2 dot delta/delta. A flat zero in a smooth real trace gives no such
bound. In particular holomorphic dependence of E and c on C has not
established holomorphic dependence of the actual C(t) in a complex
endpoint coordinate.

## 4. Cubic sector and coefficient velocities

Retain the pointwise assumptions

 Delta=Delta_t=Delta_tt=0,  P=P_t=0,

and the same nonzero good factors. The fixed-h0 cubic calculation gives,
at the reflected root,

 Pc=0, psi_s=0, E_s=E_ss=0,
 Sc=C_1,11=overline(i kappa rho q/(2tau))!=0,
 E_sss=bar h' Sc !=0.                                     (12)

Neither rho nor its source contribution has been removed.
The mixed-derivative identity yields
C_2,211-jC_1,211=-kappa(C_2,1-jC_1,1)=0 there.
Since psi_ss=-Sc/R and j_s=0,

 j_ss=-Sc Tj/R^2,
 dot E=dot E_s=0,
 dot E_ss=L2 Sc Tj/R^2.                                   (13)

Terms differentiating J multiply the already zero bracket or j_s at
this point. They remain in the full nearby equation (4).

The three local roots, counted with multiplicity on a separated contour,
give a monic cubic with holomorphic Banach-state coefficients by contour
power sums and Newton identities. Divide E by that polynomial: matching
zero multiplicities remove its apparent poles, giving a locally
nonvanishing holomorphic factor u. Center by the mean of the three roots:

 E(C;s0)=u(C,s0){(s0-c(C))^3+a(C)(s0-c(C))+b(C)}.

At the central triple root a=b=0. Differentiate this expression at fixed
s0. Evaluation at the root gives dot b=0; one field derivative then gives
dot a=0. Two field derivatives give
dot E_ss=-6u0 dot c, while E_sss=6u0. Hence

 dot c=-dot E_ss/E_sss
       =-L2/(R bar v)=bar tau/tau.                         (14)

The final equality uses P=0, L1=vA=-iq/(2tau), and
L2=-(bar tau/tau)overline(L1), not a same-point mixed-field conjugacy.

For y0=Y1-c the actual incidence and its derivative are

 y0^3+a y0+b=0,
 (3y0^2+a)(dot Y1-dot c)+(dot a)y0+dot b=0.                 (15)

The vanishing initial coefficient velocities and matching center speed
do not establish divisibility by 3y0^2+a on a nearby constrained history
family. The triple sector has therefore been checked, not discarded.
No division by P, assertion of null P-zero mass, or global finite degree
is used.

## 5. Original-source domain before boundary normalization

The exact N2b source is, for each phase,

 U_f=Core_f+Z_f+W_f,
 Core_f=p_f-integral E_f((z-b)(w-bar b))f,
 Z_f=(1/(4pi))integral J ell_z f,
 W_f=(1/(4pi))integral J ell_w f.

The fixed source logs are
ell_z(r;z)=log(z-a*)+integral_0^r b'(u)/(b(u)-z)du,
and its conjugate-coordinate counterpart ell_w.
In the interior source parameter their increments are +2pi i and
-2pi i, respectively; these endpoint changes cannot be erased.
The companion uses p^{-1}, bar q and the COMPLETE E^c=E-iJ/2.

Core is entire, Z^i is holomorphic on D x C, and W^i on C x D*.
The ACTUAL U^ii=0 gives Core+Z^i=-W^i on D x D*.
Choose interior centers and a closed radius r. For every finite R,
the common Taylor coefficients satisfy

 |a_mn|<=min(M1 r^{-m}R^{-n},M2 R^{-m}r^{-n})
       <=sqrt(M1M2)(rR)^{-(m+n)/2}.

Choosing sqrt(rR) larger than any desired compact radius proves an
entire extension T. Connected-domain uniqueness identifies it with
both original expressions. Thus

 Xcal_0=T+W^e on C x exterior w cover,
 Ycal_0=Core+Z^e-T on exterior z cover x C,
 U0=Xcal_0+Ycal_0                                         (16)

on matching refined lifts. This extends these SOURCE components, not
the total physical field across its wall and not the surface S.

At u away from the source cut the full w jump gives, first for zeta in D,

 Xcal_0(zeta,bar b(u))|G*=(i/2)A_u(zeta,bar b(u)).

The logarithmic source trace and its finite smooth derivatives are
locally uniform for zeta in compact sets. This follows by subtracting
the source Taylor values in the Cauchy part, retaining the logarithmic
remainder; the kernel is entire in zeta. Consequently the trace is
entire in zeta. The identity theorem extends the displayed equality
to every finite zeta, BEFORE any physical normalization is used.

Substituting (1) proves the exact one-sided characteristic trace

 F_t(zeta,bar b(u))|G*
   =(i/2)integral_u^t
       J((zeta-b(r))(bar b(u)-bar b(r)))f(r)dr
          +(i nu/2)B(zeta,bar b(u)).                        (17)

This is the complete A_u-A_t difference with oriented endpoints.
Regular E/E^c and the original planes were retained in obtaining (16);
they were not removed as arbitrary functions. The identity is true
componentwise for either actual wall, using its own density, cut and lifts.

## 6. Corrected characteristic trace and physical derivative

Define only for normalization bookkeeping
hat F_t=F_t-i nu B/2. At u=t, (17) gives

 hat F_t(zeta,s)|G*=0,
 hat F_t,1(zeta,s)|G*=0.

Differentiate (17) in u with t and zeta fixed. The integral at u=t has
only its lower-end derivative -f(t), since its J argument is zero.
As d bar b/du=bar tau,

 K:=hat F_t,2(zeta,s)|G*=-if(t)/(2bar tau).                  (18)

It is independent of zeta. This is a one-sided source derivative,
not a bidisk evaluation across w=s. For the unnormalized F, the
corresponding three traces are
i nu B/2, i nu B_1/2 and K+i nu B_2/2.
In particular the actual mixed zero F_t(X)=0 has NOT been replaced by
hat F_t(X)=0; the latter generally is false.

Differentiating the moving normalization hat F_t(zeta,s(t))=0 with
the dot convention and using the full state equation gives

 0=-L+K dot s,  dot s=bar tau/tau,
 L=K bar tau/tau.                                         (19)

The kernel is 1 on this ENTIRE horizontal slice because its second
factor is zero. This explains the cancellation without deleting any
off-slice history.

K1=-iq/(2bar tau) is nonzero exactly when q!=0. K2 is not in general
the ordinary conjugate of K1: both components have the SAME bar tau
in the denominator. The original physical density conjugacy is fully
consistent with (18)-(19).

## 7. Reflection with both phase and deck corrections

Let sigma exchange the two field coordinates. On conjugacy-compatible
initial logs and reflected/exchanged coordinate paths, the complete
source and its entire-coordinate continuations obey

 overline(Xcal_0(bar eta))=Pi Ycal_0(sigma eta),
 overline(A_t(bar eta))=Pi A_t(sigma eta),
 overline(B(bar eta))=Pi B(sigma eta).

This uses p to p^{-1}, E to the full E^c and actual q to bar q.
It yields

 C_t=Pi[Ycal_0+iA_t/2-i nu B/2] o sigma
    =Pi[U0-F_t] o sigma.                                  (20)

The second expression first has the genuine refined overlap
eta1 in G*, eta2 in G. The first is holomorphic on C x exterior G.
It extends their DIFFERENCE in eta1, not the two summands separately
across the w-source wall of U0 or F.

If U_ell=U0+i ell B/2 is the actual comparison lift, the exact formula is

 C_t=Pi[U_ell-F_t-i ell B/2] o sigma.                       (21)

The omitted -i ell B/2 would be an error for a general actual lift.
All refined component period changes must be transported through this
identity with their conjugated signs and exchanged coordinate labels.
None of these identities chooses the arriving n or comparison m.
They are local on matching charts/paths and then continued consistently;
independently changed unmatched lifts require their explicit entire
correction.

On the true overlap define H=F+Pi C o sigma-U0.
For any histories obeying the two state equations (3) there,

 dot H=-J((xi1-z)(xi2-Y1))L
             +J((xi2-Y1)(xi1-z))L=0.                      (22)

The product inside J is the same. Fixed entire periods cancel as well.
This calculation is independent of dot Y, delta and rank DC.
Thus the affine reflection constraint is preserved by the two existing
history equations and supplies no independent singular root velocity.
The statement concerns the derivative of that constraint; it does not
assert that arbitrary local histories are physically realizable.

## 8. Exact restricted numerator factorization

Set Utilde=U0-i nu B/2=U_{-nu} on the reflected comparison lift.
Equations (20) and the definition of hat F give

 C=Pi(Utilde-hat F) o sigma.                               (23)

The actual exterior graph U_nu(z,phi(z))=0 reflects to
Utilde(phi^c(w),w)=0 on the conjugate exterior, with
phi^c(w)=overline(phi(bar w)).
On its boundary y=phi^c(s) and
v_c=(phi^c)'(s)=bar v. This is a genuine one-sided exterior graph
identity with the opposite actual sheet, not a physical zero imposed
at a mixed point.

Take one-sided derivative limits from the overlap in (23).
The left side has an analytic germ at Y, because C is entire in eta1
and its eta2-coordinate y is strictly exterior. Define
R=Pi Utilde_z(y,s).
The full normalization (18), together with
Utilde_w=-v_c Utilde_z on that reflected graph, gives

 DC(Y)e2=R,
 DC(Y)e1=-v_c R-Pi K.                                     (24)

Thus j=R2/R1 and

 delta=C_2,1-jC_1,1=jK2-K1,
 N=jL2-L1=(jK2-K1)dot s
          =delta L1/K1,     q!=0.                         (25)

This proves the sign and factor exactly. On the actual trace
L1/K1=bar tau/tau and hence |N|=|delta|.
It holds also at delta=0, without dividing by delta or assuming an
interval of Delta-zero points. It covers both qualified frozen P!=0
and P=0 types. The implicit scalar chart and q!=0 qualifications are
essential; when q=0 (18)-(24) retain their trace meaning but the last
division is not available.

This is real additional source information relative to arbitrary local
H-infinity histories. Nevertheless |N|=|delta| is a value identity on
one actual smooth trace. It is not a Lipschitz bound between nearby
histories, not a fold-discriminant Gronwall estimate, and not an
original-mu estimate.

## 9. Challenge to the claimed failure: exact unpaid line

The proposed regular replacement would set dot Y1=L1/K1 at a singular
actual state and solve a holomorphic Banach-state ODE nearby.

The original mixed F bidisk is centered at (b,g), with its second
coordinate disk strictly inside G*. Its reflected C bidisk is centered
at (s,y), with its second coordinate strictly inside G. Interior
derivative evaluations there are bounded by Cauchy estimates.

In contrast, K1 is the trace hat F_2(zeta,s) with s on partial G*.
Entire continuation in zeta does not extend the second field coordinate.
Even the whole known exterior history supplies only a one-sided trace.
It does not define evaluation at arbitrary complex Y1 near s on BOTH
sides, with analytic and locally Lipschitz dependence on the state.
A smooth-boundary norm can bound a fixed-point trace functional without
providing that missing variable complex evaluation.

This is the FIRST unpaid line of the suggested regular lift:

  Replace the actual one-sided K1(t) by a controlled holomorphic
  function K1(state,Y1) on a neighborhood invariant under the full
  history evolution, and use its reciprocal in the boundary-initial ODE.

The nonzero actual value alone does not pay that line. The formal
differential (K1 dL1-L1 dK1)/K1^2 still contains the unconstructed dK1.

I checked whether the supplied reflection eliminates this problem.
From (24),

 K1=-C_2,1(Y)-v_c(Y1)C_2,2(Y),
 K2=-C_1,1(Y)-v_c(Y1)C_1,2(Y).                             (26)

The C evaluations are legitimate interior ones. The remaining
v_c=(phi^c)' is known only on G* and its smooth boundary.
If the desired Schwarz lift existed with Y1(b)=bar b and derivative
bar tau/tau, then z->overline(Y1(z)) would fix the tangent and reverse
the normal at the wall. Exterior base points would map to the physical
interior; Y1(z) would be in the CONJUGATE INTERIOR. That is precisely
outside the currently known domain of phi^c. Assuming v_c there first
would assume the graph continuation being sought.

Nor does treating Y2 as an independent unknown solve the missing input.
Using dot Y2=v_c dot Y1 in the first equation of (26), followed by
L1=K1 dot Y1, gives

 C_2,1 dot Y1+C_2,2 dot Y2=-L1,

exactly the second component of DC(Y)dot Y=-Pi L.
No extra velocity equation survives. Likewise (22) shows that full
correlated reflection contributes no extra equation.

Finally, adding K as a state moves the missing datum to the next trace.
From the field PDE and (18),

 hat F_22(zeta,s)=H2-kappa K(zeta-z),
 H2=hat F_22(z,s)|G*.

At fixed fields, the second-coordinate derivative of dot hat F from
(3) is +kappa(zeta-z)L on this slice. Hence

 dot K=kappa(zeta-z)L+
             [H2-kappa K(zeta-z)]dot s=H2 dot s.           (27)

The cancellation uses the exact (19). H2 is another one-sided source
jet, not a controlled holomorphic functional on the old local state
ball. Further differentiation supplies further such jets, but the
packets give neither a finite closure nor a convergent analytic jet
norm with a uniqueness bound. Fixed-geometry backwards Volterra
recovery of the SAME q from the SAME trace does not extend the trace
through its transverse boundary.

Thus no supplied source constraint already pays the missing analytic
state dependence or a difference estimate through noninterval singular
sets. This is a verified limitation of the proposed inference, NOT a
proof that such a source-specific theorem is impossible. No new repair
theorem or independently accepted C strengthening is supplied here.

## 10. Cap Poisson diagnostic and exact measure scope

Assume a particular local germ has LEGITIMATELY continued. Its paid
Schwarz coordinate can identify a smaller continued chart with the
disk |zeta|<R and the old exterior piece with its upper half disk.
This assumption is local to that germ, not a global filling.

Let Sigma be the diameter and A_up the upper semicircle.
For continuous real f on the full circle, its disk Poisson extension
H_f restricted to the half disk solves the Dirichlet problem with
data H_f on Sigma and f on A_up. Uniqueness gives, for x inside the
upper half disk,

 H_f(x)=integral_Sigma H_f(y)domega_half^x(y)
                          +integral_Aup f(y)domega_half^x(y).

Substitute the disk Poisson formula at y and use finite positive
integration. Equality for continuous f gives the measure identity

 omega_disk^x=integral_Sigma omega_disk^y domega_half^x(y)
                          +omega_half^x restricted to A_up.      (28)

The map w=(R+zeta)/(R-zeta) takes the upper half disk to the first
quadrant, with Sigma on the positive real axis and A_up on the
positive imaginary axis. Squaring gives the upper half-plane.
The harmonic measure of its positive real half-axis is
1-arg(w^2)/pi. Therefore

 omega_half^x(Sigma)=1-(2/pi)arg((R+x)/(R-x)),               (29)

strictly between zero and one for x in that open half disk.
At the two corners the boundary formulas are understood by their
limits; they do not affect this interior measure identity.

If nu is a finite unnormalized submeasure of ORIGINAL arrivals
pushed to this specified diameter chart, define
nu_exit(Bset)=integral_Sigma omega_disk^y(Bset)dnu(y).
Each kernel has total mass one, so nu_exit(full circle)=nu(Sigma).
This is an elementary positive pushforward preserving total mass.
It neither asserts a new estimate for actual physical arrivals nor
identifies nu_exit with an unconstructed global continued-S stopping
distribution. There is no conditioned-mu disk mean and no assertion
that every original arrival belongs to this chart.

The continued complete source expression still is
Xcal_f-iA_f(t(z);z,w)/2+in B_f/2.
Comparing two endpoints retains
A_f(t1)-A_f(t2)=integral_t1^t2 J f, and actual full turns contribute
their actual periods for both phases. Outside an already paid
analytic source arc t(z) has not been defined through the boundary.
The historical open-path balance retains the two primitive endpoints
and the actual log increment. No integrability or summability over
returns, other source faces, corners, nonregular or infinity/sheet
exits is supplied by (28).

Thus the diagnostic correctly rejects "legal local crossing annuls
the original incoming submeasure" as an inference. It does not prove
a general global measure comparison, a physical counterexample, or
an impossibility theorem for every future exclusion route.

## 11. Findings, status and reproduction boundary

No unsupported line was found in the scoped local statements actually
claimed and reconstructed above:
the scalar source evolution; fold critical drift and incidence unit;
cubic coefficient/center velocities with the retained P=0 hypotheses;
the complete characteristic trace, physical derivative, corrected
reflection and exact actual-trace numerator factorization; the
invariance/next-jet cancellations; and the elementary cap diagnostic.

The first unpaid step is Section 9's specific variable boundary
evaluation/analytic-family statement, as the authors acknowledge.
It is not supplied merely by the new nonzero actual denominator.
Pointwise tangency is not invariant evolution, and finite type or
smooth actual quotient does not provide analytic state division.

Corners: no new exclusion; all retained.
Regular nonsingular mixed contacts: earlier qualified B002 local
continuation retained, without original-mu nullity.
Regular singular contacts: earlier qualified finite-type/open-arc
results retained; new trace factorization covers its stated scalar
chart but excludes no singular arrival class.
Original mixed mass: no new exclusion. R005 C remains inherited only
at its same-source/same-S/ORIGINAL-mu conditional positive-mass scope.
M: OPEN. General N2: OPEN. X2: OPEN. Original CB2D: OPEN.
The different actual q_-/q_+, both full walls, every original
E/E^c/J/log term, actual cut and integer, full resonance kernels,
signed circulation and hidden fluid remain.
The forcing -h'U_w and L(ph)=4 eta p h' with its ambient volume terms
has not been changed.

Exactly one first open arrow toward the original target remains:
the complete original two-wall fixed-source system excludes its
same-S positive-original-mu mixed witness with all source and end data.
Even a future complete local singular lift would still need that
global exclusion connection.

Reproduce by checking the exact final main and B hashes, then derive
(4) at fixed scalar field coordinate, (10) on incidence, and (13)-(14)
before any regular-lift claim. For B first prove (16)-(17) on genuine
domains, subtract only the determined period, then differentiate for
(18). Carry actual lifts through (20)-(23), take the one-sided columns
(24), and test the domain of (26) rather than only its algebra.
The full proof bodies, not their tags, are the inputs.

No numerical certificate, new physical illumination, density matching,
counterexample search, outside-workspace read, nested model, Goal,
service, Git action, whole-target verifier or Lean call was performed.
Native theorem retrieval was diagnostic and no returned external
theorem was imported. The separate updated route decision will be
written only after this first report and its SHA256 are frozen.

