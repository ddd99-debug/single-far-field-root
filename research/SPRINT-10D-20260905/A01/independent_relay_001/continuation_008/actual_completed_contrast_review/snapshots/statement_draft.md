# Actual second-order defect at the prescribed two-sphere first-order solution

Dependency status: UNCONDITIONAL_FROM_THE_PRESCRIBED_M33_MODEL_DATA,
using the complete carrying proofs listed below. This is an auxiliary
model theorem, not the unrestricted obstacle-uniqueness Goal.

Let a<b be the first two positive zeros of the spherical Bessel j_1 at
k=1, and put

    xi=a/b, beta=b^2/a, C=xi/[2b^2(1-xi^2)],
    A_a=C, A_b=Cxi,
    gamma_a=2bC/(1-xi^2), gamma_b=xi^3 gamma_a,
    chi_a^3=b^4/a, chi_b^3=b^3,
    kappa_R=sin(R)/R=cos(R), R=a,b.

Use the exact bounded first-order plane solution of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, with every fixed finite mode
convention retained. For all sufficiently large l define

    p_l=(-i)^l, d_l=l(l-1)/(2(2l+1)),
    nu_l=y_l(b)/y_l(a), e_l^0=nu_l-nu_(l-2),
    Delta_l=j_l(b)-nu_l j_l(a), v_l=-Delta_l/y_l(a),
    s_l^0=-(Delta_(l-2)+Delta_l)/(2e_l^0),
    (Q_v s)_l=[(1+2d_l)v_l+(1+2d_(l-2))v_(l-2)]s_l
               +2d_(l-2)v_(l-2)s_(l-2)+2(1+d_l)v_l s_(l+2),
    I_l=-[(Q_v s^0)_l+(v_(l-2)j_(l-2)(a)+v_lj_l(a))/2]/e_l^0,
    f_l^0=s_l^0+s_(l+2)^0,
    w_(a,l)^0=I_l+I_(l+2),
    w_(b,l)^0=nu_l w_(a,l)^0+v_l f_l^0,
    K_a^0=sum p_l f_l^0 P_l'',
    K_b^0=sum p_l nu_l f_l^0 P_l'',
    W_R^0=sum p_l w_(R,l)^0 P_l''.

These sums are entire, with their actual finite values as in the
standing/first-radiation definitions. Let N be the actual completed
second-order defect in SECOND_ORDER_RANGE_AUDIT.md for that precise
first-order solution. Let f#(t)=conjugate(f(conjugate(t))),
Ev f=(f(t)+f(-t))/2. The output V acts on completed products after
their P_l' expansion, with V(P_l')=nu_l P_l'; Pi removes l=1.

For every fixed 0<theta_1<theta_2<pi/2, uniformly for

    t=T exp(i(pi/2+theta)), theta_1<=theta<=theta_2,
    w=(i b^3t/4)^(1/3), arg(i b^3t/4)=-pi+theta,

the actual entire defect satisfies

    Ev N(t)=K_b^0(t)(W_b^0)#(t)/w
       *[1/(kappa_a a xi^4)-1/(kappa_b b xi^2)+O(1/w)].

The constant in brackets before its error is strictly negative. The
two exact carrier factors have uniform asymptotics

    K_b^0(t)=2i A_b b^3t exp(-ibt)[1+O(1/t)],
    (W_b^0)#(t)=-(gamma_b/(2sqrt(3)))w^3 exp(3w)[1+O(1/w)].

In particular

    log|Ev N(t)|=bT cos(theta)+3Re w+O(log T),

and N is not in E2, the class |N(t)|<=C exp(A(1+|t|)^(1/2)) on C.
Thus this prescribed first-order plane direction fails the necessary
central second-order outgoing range condition at this base.

The proof includes the full actual A5/A7 reduction, both Ev values and
their factor 1/2, the leading outer Q/plane cancellation and its first
nonzero inverse-cubic-root correction, all lower angular terms, and
the retained standing-times-E7 errors under the actual completed V.
It does not infer nonrange from finite coefficient samples or apply V
separately to the factors of a product.

The carrying texts are the full first-order construction, the full
second-order range audit, the triple-factorial decomposition, the
localized output representation, FIRST_BORN_ACTUAL_REDUCTION.md,
ACTUAL_BESSEL_SYMBOLS_v3.md, FIRST_ENDPOINT_COEFFICIENTS.md,
ANGULAR_SYMBOL_CLOSURE.md, IDEAL_CUBIC_SECTOR_WATSON.md, and
COMPLETED_SECTOR_TRANSFER.md. They are inputs as complete proofs, not
as prior verifier verdicts; exact source bindings accompany the freeze.

No conclusion is asserted about arbitrary nonlinear families outside
the complete range theorem's hypotheses, all possible first-order
branches, an actual obstacle pair, or unrestricted fixed-plane
sound-soft uniqueness. No B, native-verifier, installation, paid,
Git/GitHub, Goal, or publication action is part of this packet.
