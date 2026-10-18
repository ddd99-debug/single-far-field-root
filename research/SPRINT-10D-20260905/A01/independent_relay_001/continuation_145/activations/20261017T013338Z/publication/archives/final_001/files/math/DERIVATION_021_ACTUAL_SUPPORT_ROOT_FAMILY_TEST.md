# A complete support-root-family test and its precise nonlocal boundary

AUTHOR_RESEARCH, outside reviews001-003. This is one concrete test of
the proposed support-root-family connection. It does not impose new
hypotheses on T_QN or replace its arbitrary D by a ball. The ball below
is an admissible geometry on which the proposed connection can be
calculated exactly. Equality of the far fields remains a HYPOTHETICAL
input throughout; no such equality is asserted for this geometry.

## 1. A general cheap root fact, and what it does not say

For the actual coordinate support A=(r,alpha,beta) of009, r>0, and any
real tangent unit vector t=(t2,t3), put

    F_t(zeta)=P(A+zeta(e1+i t)).

Its constant coefficient is P(A)<0 and its linear coefficient has real
part 4r^3+2r>0. All its roots are finite and nonzero; its degree-four
leading coefficient is 1+t2^4+t3^4>0. Factoring the polynomial, with
multiplicities, gives

    F_t'(0)/F_t(0) = -sum_j 1/zeta_j.

Taking real parts shows sum_j Re(1/zeta_j)>0. Therefore at least one
root has Re zeta_j>0 for EVERY t. This strengthens mere finite-root
existence for this actual coordinate-support setting. It does not
select the root reached in009 or give any Q-zero field label at the
other roots. A right-half-plane root count is not that connection.

## 2. One fully legal fixed geometry

Take

    r=1/2, a=49/100, A=(r,a,a), epsilon=1/1000,
    D_epsilon=B_epsilon(A-epsilon e1).

This ball is smooth and is a legal CB geometry. Its closure lies in
[-1/2,1/2]^3, where P<=3(1/16+1/4)-1=-1/16. Hence it is strictly
compactly contained in K. Its largest absolute coordinate is r, attained
at the unique support point A with normal e1; the other coordinate
maxima are491/1000<r. Thus it meets the actual support selection in009,
without a conflicting corner or multiple support normal.

At the initial direction t0=(1,-1)/sqrt(2),009's geometric construction
selects the unique positive root of F_t0. We now rotate the REAL
direction t through its entire circle while preserving the source
contact A. Only CONDITIONAL on a hypothetical same-data pair are there
the common zero-wall fields used below. We test the resulting conditional
connection to other Q roots or to the middle/far branch of017; we do
not assert that this geometry realizes those common fields.

For all such t the exact polynomial is

    F_t(zeta)=c4 zeta^4+c3 zeta^3+c2 zeta^2+c1 zeta-d,

    c4=1+t2^4+t3^4,
    c3=2-4i a(t2^3+t3^3),
    c2=297/5000,
    c1=3/2+2i a(1+2a^2)(t2+t3),
    d=4600199/50000000.                                  (R1)

In particular 9/100<d<1/10, 3/2<=c4<=2, |c3|<4,
c2<3/50, Re c1=3/2 and |c1|<11/4. The last bound follows from
(t2+t3)^2<=2 and a<1/2: |c1|^2<27/4<121/16.

## 3. The selected root remains isolated during the WHOLE rotation

Put rho=1/8 and N_t(zeta)=c2 zeta^2+c3 zeta^3+c4 zeta^4.
On |zeta|<=rho,

    |N_t(zeta)| < 3/3200+1/128+1/2048
                 =473/51200 <1/100.                      (R2)

On |zeta|=rho the term c1 zeta has modulus at least3/16, whereas
|-d+N_t|<11/100<3/16. The homotopy
c1 zeta+s(-d+N_t), 0<=s<=1, has no zero on that circle. Its winding
number about0 is therefore unchanged from c1 zeta, namely one.
The argument principle proves that F_t has exactly ONE zero, counted
with multiplicity, in the disk. This proves both existence and
simplicity; no numerical root search is involved.

Denote it zeta(t). Local implicit continuation and uniqueness in the
same fixed disk make it a single-valued real analytic periodic function
of the real direction. Its real part satisfies, using c1 zeta=d-N_t,

    Re zeta = [d Re c1-Re(N_t bar(c1))]/|c1|^2
       > (27/200-11/400)/(121/16)
       =43/3025 >1/100.                                  (R3)

Thus no part of this actual root path approaches Re zeta=0, no multiple
root is encountered, and a full turn returns to the ORIGINAL root.
At t0 it is the positive root selected by009, since F_t0 is real with
all its nonconstant coefficients positive and has only one positive
zero. The exact endpoint is not silently reselected later.

## 4. Conditional field transport under a hypothetical same-data pair

Every field and Q-zero assertion in this section assumes the hypothetical
same-data pair and its original common shell field. This section checks
the conditional field connection for the selected compact family; it
does not assert an available physical configuration. Write

    Y(t)=A+zeta(t)(e1+i t), N=grad P(Y(t)).

First, the full source contact and root gap remain controlled. For any
v=A-delta e1+w in closure(D), delta>=0 and w tangent, one has

    q_v(Y)=delta^2+|w|^2+2zeta(delta-i t.w).

If zeta=u+i v0, u>0, and Im q=0, then t.w=v0 delta/u, so

    Re q=delta^2+|w|^2+2(u^2+v0^2)delta/u >=0.

Equality holds only at v=A. Thus the closure of the same support tube
has no negative-axis source root, and its only endpoint incidence is
A, throughout this compact family. At A the source derivative in the
t direction has imaginary part -2 Re zeta, bounded away from0 by(R3).
Outside a fixed small source neighborhood compactness gives a uniform
root gap. The moving-zero and repeated source integration-by-parts
estimates of011-013 apply to the original full fields and both phases.

Second, the required Q geometry is uniformly nondegenerate. Simplicity
of the selected root gives N.(e1+i t)=F_t'(zeta)!=0. To check N.N,
write Y=X+iZ. We have |Z|=|zeta|<1/8, |X_j|<5/8 and
|X|>|A|-1/8>4/5-1/8=27/40. Componentwise,

    Re N_j=2X_j+4X_j^3-12X_j Z_j^2,
    Im N_j=(2+12X_j^2-4Z_j^2)Z_j.

Consequently

    |Re N| >= (2-12/64)|X| >783/640,
    |Im N| <= (2+12(25/64)+4/64)|Z| <27/32.

It follows that Re(N.N)>0 uniformly. These are exact inequalities,
not a floating-point check of the endpoint discriminant.

Here is the small extension of011 needed for the family, kept explicit
and AUTHOR-level. Its null endpoint coordinate is now a0=2zeta, which
can be complex, but Re a0>0. The proof of011 uses a0 in the real
boundary equation Re a Re b=(Im s)^2 only through its POSITIVE REAL
PART. In its graph construction the real implicit derivative is
Re a0>0. Its displayed V0,V1,V2 metric identities are algebraic in the
actual complex derivatives P_a,P_b,P_s and are unchanged. The inward
normal derivative of the tube defining function remains Re a0>0.
The complex Gaussian normal map and the analytic elliptic Dirichlet
estimate therefore apply with the same hypotheses P_a!=0 and N.N!=0.
The source proof uses -2 Re zeta instead of -2B, as just checked.
This is a checked application of those complete calculations, not an
extension of the verdict of review002 to a new statement.

To pay the ZERO label, let T denote the fixed physical support tube.
The subset of t for which the physical U_sigma vanishes on the local
Q component in T near Y(t) is nonempty by009. It is open because the
full endpoint germ identifies the next nearby endpoints with the same
physical T branch. It is also closed. At a limiting t, the implicit
Q graph and Re a0>0 give one connected local Q intersection with T.
Any sufficiently close already-paid endpoint supplies an open zero
subset of that intersection. Holomorphic identity gives zero on the
whole local component. The source regularity and elliptic slice just
checked then supply a full same-branch germ at the limiting endpoint.
Apply this open-and-closed argument on the real direction circle, to
both original phases separately. It pays the ENTIRE selected Q-root
family, including both full local Green traces and the coefficient-one
original planes. There is no same-complex-target conjugation.

Thus, CONDITIONAL on that hypothetical pair, the selected family carries
the complete same-Q transmission just described. Every such germ is
identified with the physical branch on its T overlap. It does not change
the field label. No actually realized common zero family is asserted.

## 5. Other reached ambient germs still do not acquire Q zero

At the ORIGINAL direction t0, the exact polynomial is

    F_t0(zeta)=3zeta^4/2+2zeta^3+(297/5000)zeta^2
                              +3zeta/2-d.                (R4)

It has one positive root b with 0<b<1/16: F(0)<0, F(1/16)>0,
and F'(x)>0 for x>=0. It has exactly one negative real root n, with
-2<n<-3/2. To see uniqueness, on [-1,0] its derivative is
6x^2(x+1)+2c2x+3/2>0. On (-infinity,-1], F''=18x^2+12x+2c2>0,
so F' increases through zero once; F(-1)<0. The left tail starts
positive and hence crosses zero exactly once. Direct rational bounds
give F(-2)>0 and F(-3/2)<0.

The other two roots z,bar(z) are nonreal. Their real part satisfies

    2 Re z=-4/3-b-n > -4/3-1/16+3/2=5/48,

so BOTH lie in Re z>0. They lie OUTSIDE |zeta|<1/8, because section3
counts exactly one zero in that disk and none on its boundary.

Under the SAME hypothetical-pair assumption, seeded support-leaf
continuation007 supplies full ambient germs at these two points: join b
to either root by a compact path in
Re zeta>0 on the same support leaf. This preserves the physical source
label from its original overlap, but it does NOT preserve Q zero along
that leaf, which meets Q at isolated roots.

The now fully paid real-direction family cannot repair that missing
zero value. It remains in |zeta|<1/8 for its entire circle and returns
to b, so it reaches neither of the other roots at t0. Even repeated
turns have the same isolated-root label. There is no field-label
monodromy hidden in this rotation. No value of U at those other roots
has been set to zero. This failure to obtain their zero labels does NOT
prove that the actual field values there are nonzero.

## 6. Mechanism boundary, not a new target theorem

This exact test distinguishes the unconditional geometric fact of three
right-half-plane Q roots from two CONDITIONAL field conclusions: full
ambient germs at all three and Q-zero transport on the selected root
family. The geometric root isolation prevents this selected rotation
from reaching the other two roots at t0; no zero label at those other
roots follows. It does not establish their field values to be nonzero
or rule out another Q-contained path.

The family also stays in a fixed bounded target set, while017's chosen
middle bridge leads to a non-null far end. No path from this bounded
family to that end has been constructed. The original full same-label
physical return can be used from the family's physical overlaps, but
it restores the old radiation identity and adds no incoming constraint.

This calculation does NOT prove that some other Q path cannot make the
join. It gives no counterexample to T_QN and does not exclude even this
ball as an original pair. The coordinator reports that the archived
C139 B_all scope already covers a ball against any CB competitor; its
proof has not been reopened or imported here. This test claims no new
physical exclusion within that scope. The general arbitrary-D root-family problem
is not replaced by the special test. For the two global attempts now
tested, the unproved mechanism is the same: a nonlocal Q-contained
connection of the normalized ambient field, or a new independent
constraint on its common homogeneous correction. Neither017's finite
source cloud nor020's complete reference current supplies that input.

## Dependencies and reproduction

The actual physical/source/shell foundations and original phases;
009's support selection and initial real positive root; the full
011-013 endpoint calculations, with the explicit complex-a0 check in
section4; coordinator007's full seeded compact-leaf proof ONLY for the
last ambient-germ statement. All of this new application is AUTHOR_RESEARCH.
No fourth review is requested and no earlier acceptance is inherited.

The auxiliary check_support_family_021.ps1 uses BigInteger cross-products
to check only the displayed rational constants and sign bounds. The
root isolation, source gap, analytic propagation, and scope boundary
are proved in the text above. No scattering computation, optimization,
floating-point root search or parameter sweep is used.

The equivalent Python fraction script is retained, but its attempted
execution returned exit1 with no output from the WindowsApps alias.
That is an operational failure, not a failed mathematical check; the
actual arithmetic log is from the PowerShell script.
