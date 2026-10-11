# A signed actual-field gauge for the next N source test

Main exposed derivation and finite question,2026-10-11T11:54UTC.
UNVERIFIED. Same actual strict-N pair, complete physical fields, fixed
unit plane, and accepted ccec/9777 notation. No new physical source,
data, geometry, or equal-data path is introduced.

The completed N11 calculation shows why an absolute Rellich-volume
estimate discards indispensable cancellation. C043 phase031's carrying
proof instead uses a nonvanishing reference gauge p and keeps the actual
compact mask/source; phase032 retains the nonfree K source. A possible
analogue here must use the ACTUAL U and retain all of its zeros. It cannot
pretend U is a positive ground state or p on the original shell.

On an open set where U!=0 let v=v_h be the same outgoing real-shape
response, f=v/U=a+ib, A=|U| and J=Im(conj(U) grad U). The actual equations
LU=Lv=0 imply

       div(U^2 grad f)=0,
       div(A^2 grad f)+2i J.grad f=0,   div J=0.             (1)

For example U^2 grad(v/U)=U grad v-v grad U; its divergence is
U Delta v-v Delta U=0. Dividing by U^2 and multiplying by A^2 gives
the second identity, since grad U/U=grad log A+i J/A^2.

For a real smooth cutoff psi and a smooth subdomain O away from U's
zero set, integrate(1) against psi^2 conj(f), taking real parts:

 integral_O psi^2 A^2 |grad f|^2
   = Re integral_boundary(O) psi^2 A^2 conj(f) partial_n f
     -2 Re integral_O psi A^2 conj(f) grad f.grad psi
     +2 integral_O psi^2 J.(b grad a-a grad b).             (2)

The signs follow from Re[2i conj(f) grad f]
=2(b grad a-a grad b). The current term is explicit and signed;
it is not nonnegative and has not been bounded by the left side.
No use of a local phase branch is needed for(1)--(2).

For the original N question, v_h=-integral_Gamma- h q P. The trace
v_h on Gamma- is -h q, and on Gamma+ it is the actual phase-compatible
w_h=r0 c_h. At a noncritical wall point U=n r+O(n^2), the quotient
therefore has a real leading 1/n coefficient, but its remaining normal
phase is not zero; N11 computes that missing source explicitly. The
1/n singularity produces boundary counterterms in(2). At critical
divisors, r may vanish and the quotient can be more singular. Interior
nodal sets of U are also present. None may be discarded.

The concrete next test is to derive a regularized form of(2) on the
FULL shell, with cutoffs near both original walls and |U|=0, keeping
their signed fluxes and the actual qP representation. Determine whether
the boundary phase equation controls any real divisor moment after
these counterterms are combined; otherwise identify the exact surviving
source/current term. Check the actual common translations before claiming
an estimate. Formula(2) alone is an algebraic identity, not a producer.
The original-pair exclusion consumer remains separate even if a bound
on tangent controls succeeds. No source-free extension across a zero
wall or positive-capacity set, no new component/tube, and no path
integration or second-matching construction is authorized.
