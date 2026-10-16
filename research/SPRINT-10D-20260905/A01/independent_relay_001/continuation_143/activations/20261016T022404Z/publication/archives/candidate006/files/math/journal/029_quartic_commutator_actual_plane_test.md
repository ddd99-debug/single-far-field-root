# Quartic commutator test with the original plane retained

AUTHOR_RESEARCH; CHECKPOINT. Written in the same C143 activation after the
07:09 predecessor screen. No packet006 or fresh review is requested.
T_Q1 and general CB remain UNRESOLVED. All earlier journal/frozen bytes remain
unchanged. This is a failed closing mechanism and an exact actual-field test,
not a new excluded competitor class.

## Predecessor boundary and hypotheses

HISTORY_C136_RESULT_032.md and COORDINATOR_FINITE_KERNEL_PREDECESSOR_033.md
were read completely. The finite full Dirichlet eigenspace, outgoing DtN
coupling, and fixed-plane source interface are predecessor work. The old
general-wall proof retains a double layer and a correlated remainder. Its
full sections8A-8D have not been provisioned/read/imported here. No confocal
boundary preservation is assumed for the quartic or an arbitrary D.

Here P=sum(y_i^2+y_i^4)-1, L=Delta+kappa^2, p=exp(i kappa delta.y),
|delta|=1. The actual reference total field u=p+s is smooth up to the real
quartic, zero there, and s is outgoing. Only the real smooth traces and the
actual far field F are needed below; no holomorphic quotient premise is used.

## 1. Boundary-tangent first-order operators do not close the PDE

Put P_i=2y_i+4y_i^3 and T_ij=P_i partial_j-P_j partial_i. Then

    T_ij P=0,
    [L,T_ij]=24(y_i partial_j-y_j partial_i)
                +24(y_i^2-y_j^2)partial_i partial_j.             (Q1)

Indeed Delta P_i=24y_i and partial_i P_i=2+12y_i^2; applying the
Leibniz rule gives both terms, including the mixed second derivative.
Although T_ij u has zero trace on the reference wall, it has the nonzero
volume forcing in(Q1). On an additional smooth zero wall of the same actual
field its trace is

    (T_ij u)|Gamma_D=(P_i nu_(D,j)-P_j nu_(D,i))gamma_D.          (Q2)

This term cannot be discarded. The original incident term is
i kappa(P_i delta_j-P_j delta_i)p, not a coefficient-one plane wave.

Conversely R_ij=y_i partial_j-y_j partial_i commutes with L but

    R_ij P=4y_i y_j(y_j^2-y_i^2),                               (Q3)

so it does not preserve the quartic zero boundary.

In fact no nonzero Euclidean Killing field V=a+B y, B skew, is tangent to
the entire real quartic. At the two axial points +/-rho e_i the tangency
equations give a_i=0. At a boundary point with only y_i=t,y_j=s nonzero,
t,s>0 and t!=s, the remaining equation is
4B_ij ts(t^2-s^2)=0, whence B_ij=0. Such points exist since t^2+t^4+s^2+s^4=1
has unequal positive solutions. Thus a=B=0. This excludes only a universal
first-order Euclidean symmetry mechanism, not higher operators or an
identity peculiar to the actual density.

## 2. Exact quartic multiplication ladder

Define C_1=[L,P] and C_(j+1)=[L,C_j]. Direct Leibniz differentiation gives

    C_1=2 sum_i P_i partial_i +6+12|y|^2,
    C_2=4 sum_i(2+12y_i^2)partial_i^2+96 y.grad+72,
    C_3=288 Delta+192 sum_i y_i partial_i^3,
    C_4=384 sum_i partial_i^4,
    C_5=0.                                                     (Q4)

The notation |y|^2 in this polynomial identity means sum y_i^2. These
identities hold on arbitrary smooth functions; no boundary equation was
used. For example [Delta,a(y_i)partial_i^2]=a''partial_i^2+2a'partial_i^3.
The three contributions to the Delta coefficient in C_3 are96 and192.

The terminal operator Q_4=sum_i partial_i^4 commutes with L. That algebraic
fact does NOT imply preservation of the actual boundary condition. Already

    (C_1 u)|Gamma_K=2 grad P.grad u=2 sqrt(chi) gamma_K          (Q5)

is not identically zero. If gamma_K vanished everywhere, the zero Cauchy
data and local uniqueness, followed by unique continuation, would make the
actual total field zero in its exterior, contradicting its incident wave.

## 3. A nonzero defect for the SAME actual reference field

Let c_delta=sum_i delta_i^4 and

    B_delta=Q_4-kappa^4 c_delta,
    v=B_delta u=B_delta s,
    m_delta(theta)=kappa^4(sum_i theta_i^4-c_delta).              (Q6)

The equality v=B_delta s uses exactly the original p: B_delta p=0.
Constant-coefficient differentiation preserves the Helmholtz equation and
the differentiated outgoing radiation expansion. Consequently v is outgoing
and its far field is

    F_v(theta)=m_delta(theta) F(theta).                         (Q7)

The actual F is real analytic on S^2, from the integral of the compact real
source gamma_K against exp(-i kappa theta.y). It is not identically zero:
otherwise Rellich would give s=0, whereas the nonvanishing plane p cannot
have the zero boundary trace required of u. The polynomial sum theta_i^4
is not constant on S^2 (its axial and diagonal values are1 and1/3).
Thus m_delta is nonzero on a nonempty open subset, and analytic uniqueness
implies m_delta F is not identically zero for EVERY real unit delta.

If f_K=(B_delta u)|Gamma_K were zero, outgoing Dirichlet uniqueness for the
actual smooth exterior would imply v=0, contradicting(Q7). Therefore

    f_K is not identically zero, for every kappa>0 and delta.   (Q8)

This is an actual-field countertest of the proposed boundary-preserving
commutator ladder. It is not a counterexample to inverse uniqueness. The
same argument works for other nonconstant constant-coefficient symbols;
the quartic input is the explicit ladder(Q4), not a new general principle.

For completeness the trace can be written without asserting holomorphic
regularity. Smooth real one-sided division gives u=P A in the exterior
collar, with A smooth up to Gamma_K. Then

    f_K=72 A+96 y.grad A
          +6 sum_i(2+12y_i^2)partial_i^2 A
          +4 sum_i P_i partial_i^3 A, on Gamma_K.              (Q9)

These are one-sided smooth jets, fixed by the actual outgoing problem.
There is no claim that(Q9) closes a tangential equation for A_0. In
particular Q8 prevents replacing its right side by zero.

## 4. Full-wall pairing and the retained second-wall term

The signs can be calibrated directly on a large real sphere. For ANY
smooth sound-soft obstacle with actual total field u=p+s, gamma=partial_nu u,
and the outgoing v=B_delta u with trace f, Green's identity gives

    integral_Gamma conjugate(gamma) f
       =4 pi F_v(delta)-2i kappa integral_S2 conjugate(F) F_v
       =-2i kappa integral_S2 m_delta(theta)|F(theta)|^2.       (Q10)

Normals on Gamma point material-to-fluid. To check the sign, the outer
Wronskian of conjugate(u),v is minus the left side. Its plane contribution
is -4pi F_v(delta) and its scattered contribution is
2i kappa integral conjugate(F)F_v. Also m_delta(delta)=0. This derivation
retains the actual outgoing/incoming pairing; replacing v by its value
trace alone in a source representation would lose its normal source.

For axial delta the integrand m_delta is strictly negative off the six
axes, so the right side is nonzero. For diagonal delta it is strictly
positive off the eight diagonals, again nonzero. At other delta its sign
need not be fixed. Q8 remains valid even when the particular pairing Q10
vanishes. No implication from one zero integral to f=0 is made.

For an equal-data D, Q10 gives equality of the two full-wall pairings on
Gamma_K and Gamma_D. It does NOT give f_D=0. On D the fourth-order trace
contains its actual geometry and normal/tangential jets; the sound-soft
condition alone supplies no such fourth-order preservation. The equality
is an automatic actual-field Green identity, not a new exclusion. This is
the concrete retained boundary term that blocks finite-eigenspace closure.

## First unsupported arrow and route status

The tempting step "the polynomial ladder terminates in a commuting
operator, hence it preserves the two actual zero walls" is FALSE already
on the reference wall, by Q7-Q8. Keeping Q9/Q10 leaves a nonzero correlated
boundary defect, rather than an invariant finite eigenfield space.

The old finite-kernel/DtN interface is not counted anew. No C136 theorem or
confocal operator is imported. No higher-order classification or T_Q1
conclusion follows. The active main first open arrow remains the actual
post-first-contact zero-wall germ -> a paid later branch/source law giving
its own original-plane two-phase far estimate. A different substantive
input on the actual relative data is needed; renaming this defect as a
projection norm would not supply one.

## Dependencies, scope and reproduction

All algebra above is displayed and can be checked by the Leibniz rule.
No numerical or geometry search is used. The analytic physical inputs are
the actual smooth exterior problem, differentiated outgoing expansion,
Rellich/unique continuation and all-k outgoing uniqueness already carried
by the read C048 Appendix F; no interior spectral nonresonance is assumed.
The entire far-source formula is the same one used in accepted packets001
and002. The argument does not use analytic continuation of gamma_K, an
analytic D, nesting, or accessibility of a hidden wall. It neither extends
005 nor pays its later glancing footprint.

The targeted public screen of Albicker--Griesmaier's 2020 primary-source
abstract concerned a far-field OPERATOR for plane-wave superpositions.
Its full proof was not read or imported; no one-column conclusion is taken
from that screen. It contributes no carrying premise here.
