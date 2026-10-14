# MAIN04 — full exterior test, extension cost, and its source-specific commutator

2026-10-14. AUTHOR_UNVERIFIED main derivation. This examines A round01
WHOLE_NEARFIELD_PAIRING section10 on each ORIGINAL own exterior. It is
not an additional measured incident field, an opposite sign estimate,
or a new accepted fact. The outgoing maps and complete source identities
are used only at the scope of accepted edce6d1507222d53.

Fix one original wall Gamma, material-outward normal nu, and its actual
q=partial_nu U, U=p+s. Put delta=d.nu and h=delta q. The actual outgoing
field v=(partial_d-ik)U has trace h and conormal

 Lambda h=d_T.grad_Gamma q-H delta q-ik q.                (1)

Here Lambda is the WHOLE outgoing exterior Dirichlet-to-Neumann map;
its construction uses the connected own exterior, no interior inverse.
For a real smooth compact ambient multiplier z, A's test is

 Z=-K(z h),   Y=z v-K(z h),
 LY=[L,z]v,   Y|Gamma=0,   L=Delta+k².                   (2)

Thus the complete normal response of the zero-trace correction is

 partial_nu Y=(partial_nu z)h+z Lambda h-Lambda(zh)
             =(partial_nu z)h-[Lambda,z]h.              (3)

This is exact for the smooth fixed loads in this test, including zeros
of delta or q. No quotient by either is taken. For f real smooth on the
whole wall (A uses f=chi_epsilon c I_R), the actual pairing is

 int_Gamma f conjugate(q) partial_nu Y
   =int f(partial_nu z)delta |q|²
                       -<fq,[Lambda,z](delta q)>.       (4)

The convention in angle brackets is conjugate-linear first. All wall
integrals are complete, with the specified multipliers allowed to vanish.
The term (partial_nu z)h changes if the off-wall extension of z changes.
The PHYSICAL test Z, whose boundary datum is fixed, does not change.
Indeed

 partial_nu Z=-(partial_nu z)h-z Lambda h+partial_nu Y
             =-Lambda(zh).                            (5)

Therefore (4) alone is extension dependent; the comparison with the
original source must retain (5). Its extension-independent unresolved
piece is the same-field commutator [Lambda,z](delta q). Equation(1)
pays Lambda on the SINGLE actual input delta q. It does not pay its
value on z delta q for nonconstant z.

## Exact skew comparison, keeping the outgoing imaginary part

Define the extension-independent skew response for real f,z by

 T(f,z)=<fq,Lambda(z delta q)>-<zq,Lambda(f delta q)>.

Let R=(Lambda+Lambda*)/2 and I=(Lambda-Lambda*)/(2i), in smooth boundary
duality. These symbols mean the actual Hermitian and anti-Hermitian
parts; R is not assumed positive. Hermitian symmetry and real
multiplication give the exact equality

 Re T(f,z)=Re <fq,[R,delta](zq)>
                          -Im <fq,{I,delta}(zq)>,       (6)
 {I,delta}=I delta+delta I.

For the R term, move R from the second bracket to its first entry,
then take real parts: the subtraction is R delta-delta R.
For the I term, complex conjugation reverses the sign of its imaginary
part, so the corresponding combination is a SUM, not a commutator.
This directly checks every sign in(6). The common fz Lambda(delta q)
term cancels if one forms the analogous skew of(3); its local normal-
derivative terms still have to be retained before using(5).

The outgoing energy identity supplies exactly

 <g,Ih>=k/(16pi²) int_S² conjugate(F[K g]) F[K h],       (7)

first for equal inputs and then by complex polarization. FF4 is used.
Thus I is positive on a diagonal input, but the second term of(6)
is the imaginary part of a CROSS correlation with the full variable
factor delta. It has no sign from(7). The first term retains [R,delta],
which also has no sign here. Even replacing delta by a constant would
only delete that first commutator; it would not sign the remaining
skew correlation. No such replacement is made on the original wall.

## Relation to N and the concrete next question

N's transverse source test retains a complete operator
Lambda[(X.nu)r]-X_T.grad r+H(X.nu)r. A's fixed-source multiplication
retains [Lambda,z](delta q) after the exact extension cancellation.
Both involve the ACTUAL full map at a newly weighted original source.
The established single incident column gives neither response for free.
This is an interface comparison, not a claim the two remainders are the
same object or that a source-specific bound is impossible.

For A's existing continuation the precise task is to evaluate the
particular combinations in(4)--(6) with f=chi_epsilon c I_R and
z=chi_epsilon c J_nm on BOTH original walls, retaining the full two
own-fluid responses and the parity-dependent sum source already present
in A's section8. A positivity argument must control both terms in(6),
not just the diagonal radiation power(7). No estimate of them has been
proved in this main note. General N/X/CB/SC remain OPEN.
