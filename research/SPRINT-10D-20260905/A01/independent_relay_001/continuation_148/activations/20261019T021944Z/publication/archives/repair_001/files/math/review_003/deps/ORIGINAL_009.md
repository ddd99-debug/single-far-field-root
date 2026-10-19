# An actual Q approach to a single global support contact

AUTHOR_RESEARCH. This is a new actual open Q path, with a specified
physical field and root lift. Its contact endpoint is NOT yet a paid full
germ. It is not an exclusion of an original pair and does not inherit
review_001. No extra condition on D is imposed.

## Statement and hypotheses

Keep the fixed P, K, kappa, original unit plane and hypothetical equal-data
pair of the TASK. Let r=max{|v_j|: v in closure(D), j=1,2,3}. Then r>0.
Choose an attaining point A and a signed coordinate permutation so that

    A=(r,alpha,beta),     r>=alpha>=beta>=0,
    closure(D) subset {v_1<=r}.

This coordinate change preserves P exactly. The incident direction and
both full phases are transformed covariantly; they are not replaced.
Smoothness gives nu_D(A)=e1. Other points can attain v_1=r; no uniqueness
of the support point, strict convexity, or curvature condition is assumed.

There is an explicit continuous path Y in Q, starting at a real point of
Gamma_K, with the following properties up to a finite endpoint:

    Y=(x,alpha+i B t2,beta+i B t3),
    t2^2+t3^2=1, B>=0, x>r+B.

At the endpoint x=r+B, B>0. Throughout the open path all actual real
sources have their physical principal roots and full U+ and U- germs.
Both continued fields vanish on the local Q germ. At the endpoint the
only real source incidence, even for the whole material closure, is A.
The endpoint quartic is noncharacteristic and its restriction to the
support null leaf has nonzero derivative with positive real part.

The endpoint field germ itself is not included in this statement.

## 1. A source gap for the full supporting tube

In real orthonormal coordinates based at any global support point, write
z_n=nu.(Y-A), z_t for the two tangential coordinates. The open convex set

    T_A={Re z_n > |Im z_t|}

has no restrictions on Im z_n or Re z_t. For any real source v in the
supporting halfspace, set d=Re Y-v and I=Im Y. Then
d_n>=Re z_n>|I_t|. If q_v=(Y-v)^2 were nonpositive real, we would have
d.I=0 and |d|<=|I|. Orthogonality gives

    d_n^2 <= |d|^2 |I_t|^2/|I|^2 <= |I_t|^2,

when I!=0, a contradiction. For I=0, q_v=|d|^2>0 directly.
This inequality is also valid when I_t=0: orthogonality then forces
d_n=0 if I_n!=0. Thus q_v avoids the entire nonpositive real axis.
On every compact subset of T_A the compact actual source wall has a
uniform positive distance from that cut. The principal square root is
therefore holomorphic, with its real positive normalization unchanged.

The original full Green representation, or its already justified exterior
reduction U_sigma=p_sigma-S_sigma q_D^sigma, consequently defines the
actual holomorphic physical fields throughout T_A. This follows by
imaginary contraction to real fluid points and differentiation under the
compact source integral. It includes all source components and densities.
The same argument applies to the full two-layer representation if it is
retained. No replacement of the actual source field is made.

## 2. Explicit imaginary curve

If beta=0, take t=(0,1) in the (2,3) plane and let B increase from0 to
infinity. If alpha=beta>0, take t=(1,-1)/sqrt(2) and again increase B.
In both cases Im P(x,alpha+i B t2,beta+i B t3)=0 identically for real x.

For alpha>beta>0 define

    L(t)=alpha(1+2alpha^2)t2+beta(1+2beta^2)t3,
    C(t)=alpha t2^3+beta t3^3,
    theta0=-atan[alpha(1+2alpha^2)/(beta(1+2beta^2))],
    thetaInf=-atan[(alpha/beta)^(1/3)].

Then -pi/2<theta0<thetaInf<0. Let theta decrease continuously from
theta0 towards thetaInf-pi, set t=(cos theta,sin theta), and put

    B(theta)^2=L(t)/(2 C(t)),   B(theta)>=0.             (1)

On this open angular interval L and C are both negative. Indeed each
has exactly one zero modulo pi: the displayed theta0 and thetaInf,
respectively. Their signs immediately below theta0 are negative.
At theta0, L=0 and C<0; at thetaInf-pi, C tends to0 from below and
L has a negative nonzero limit. Thus B is continuous, starts at0, and
tends to infinity. Monotonicity of B is neither claimed nor needed.
The full exact imaginary part is

    Im P(x,alpha+i B t2,beta+i B t3)
      =2 B [L(t)-2 B^2 C(t)]=0.                        (2)

All three cases give a specified continuous unbounded imaginary curve.
The special cases are essential, not limits with divided zero coefficients.

## 3. The first support contact on Q

At the prospective support boundary x=r+B define

    H(B,t)=Re P(r+B,alpha+i B t2,beta+i B t3)
      =P(A)+(4r^3+2r)B
       +6[r^2-alpha^2 t2^2-beta^2 t3^2]B^2
       +4r B^3+(1+t2^4+t3^4)B^4.                     (3)

Here P(A)<0, r>0, and every coefficient after the constant is
nonnegative, with the linear coefficient strictly positive. Along the
continuous curve of section2, H begins negative and is positive for
large B. Stop at its first zero along that parameter curve. This is a
finite parameter before its unbounded end; B_*>0 there. Before that
first zero H<0. This definition does not assume differentiability of
a contact front or a monotone imaginary radius.

For each preceding parameter put

    S=1-alpha^4-alpha^2-beta^4-beta^2
       +B^2[1+6(alpha^2 t2^2+beta^2 t3^2)]
       -B^4(t2^4+t3^4),
    x=sqrt[(sqrt(1+4S)-1)/2].                          (4)

Equation(3) with H<=0 says
S>=(r+B)^4+(r+B)^2>0. Thus (4) is well defined and continuous, and
x>=r+B, with strict inequality before the endpoint. Equations(2),(4)
give P(Y)=0 exactly. At B=0, x>r and Y is a real Gamma_K point in the
physical fluid. The entire preceding path is in T_A by x-r>B.

The actual fields and both normal traces in full neighborhoods therefore
continue by the original fixed-source formula. The initial physical
Q zero propagates along this path by holomorphic identity on Q. To
justify the use of smooth Q charts everywhere, note the following bound.
Let I_j=B t_j, j=2,3, and N=grad P(Y). Then

    N1=2x+4x^3,
    |Im(N2,N3)| <= B(2+12r^2+4B^2),
    N1 >= 2(r+B)+4(r+B)^3
        > B(2+12r^2+4B^2).                            (5)

Hence Re(N.N)=|Re N|^2-|Im N|^2>0, in particular Q is smooth and
noncharacteristic throughout, including the endpoint. The same path
can be joined to the previous physical starting germ through the real
Gamma_K collar; no new illumination or independent branch is selected.

## 4. The exact endpoint and the unpaid step

At Y_*=(r+B_*,alpha+i B_*t2,beta+i B_*t3), any real v in closure(D)
has d1=r+B_*-v1>=B_*. If q_v is nonpositive real, then d.I=0 and
|d|<=B_*. Equality forces d=(B_*,0,0), so v=A and q_A=0.
Thus A is the ONLY incidence and all other sources avoid the root cut.
The complete incidence disk lies in {v1>=r}, touching that plane only
at A. Its radial normal is exactly nu_D(A)=e1.

For the fixed terminal t, write a=e1+i(0,t2,t3). The restriction
F(zeta)=P(A+zeta a) has the coefficients of (3) as its real coefficients,
while its imaginary part at real B is 2B[L-2B^2 C]. Consequently

    Re F'(B_*)=(4r^3+2r)
       +12[r^2-alpha^2t2^2-beta^2t3^2]B_*
       +12rB_*^2+4(1+t2^4+t3^4)B_*^3 >0.             (6)

This pays transversality of Q with the support null leaf, as well as
noncharacteristicity(5). It does NOT pay a full germ at the incident
endpoint. The source gap is not uniform as v approaches A and the
target approaches Y_*. There has been no evaluation of the singular
source integral there, removal of a density component, or assignment
of a new root sign.

The C143005 real Wick timelike mixed construction cannot simply be
invoked here: at general alpha,beta the fixed Wick slice of P is
complex-valued, rather than its proved real timelike wall. Inequality(5)
does not by itself supply that missing mixed problem or all its traces.
The first remaining step for this specific path is a full actual germ
at this single support contact, or another justified transport past it.

## Scope, dependencies, reproducibility

The path is a real new arrival construction up to its contact endpoint,
not a full contact crossing and not a new incident-period constraint.
It uses the actual original density and unit plane from the complete
C143002/C048 physical foundations, the fixed polynomial, compactness
and elementary algebra. It does not use C144008 or an external theorem.
Check (2) by expanding the two tangential quartics, (3) by substituting
x=r+B, (4) by solving x^4+x^2=S, and (5) componentwise from
Im(2(A_j+iI_j)+4(A_j+iI_j)^3)=I_j(2+12A_j^2-4I_j^2).

The coordinator's inner-representation countercheck remains decisive:
T_A and this source-gap path do not themselves exploit the full zero
wall of D. The same method can approach a support point of an inner
analytic representation surface for U_K. No contradiction follows
without an additional step that uses the actual D zero wall.

Correctness: author derivation only. Novelty: a specified physical Q
approach with one globally supported contact, replacing the earlier
arbitrary-contact direction-count inference. Actual state increment:
the open path, its full phase/root lift and its single-contact geometry
are paid. T_QN contribution: an entry construction, no pair exclusion.
