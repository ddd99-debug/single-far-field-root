# V2: growing inverse-falling-factorial truncation

TERMINAL_VERDICT=CHECKPOINT
STATUS=AUDIT_FINDING_ONLY / AUTHOR_MATHEMATICAL_CANDIDATE

The complete V1 statement/proof and actual failed numerical attempt are
preserved byte-for-byte under ../v1_frozen/. This is an additional new author
claim, not an assertion that V1 already stated a growing-order theorem.
No native/helper/fresh/Lean call accompanies it.

Use all V1 definitions, in particular T>=1, Z=B^2/4, C=2+T^2,

    S=max{16(1+Z),4 exp(C/2)sqrt(1+Z),8(C+4)},
    s=Re nu>=S+1/2, |Im nu|<=T s, u=s-1/2,
    m(u)=floor(u/2), K0=exp(C)(1+Z).

For any integer 1<=q<=m(u), define the FINITE RATIONAL sum

    P_q(nu,z)=sum_(k=0)^(q-1) z^k/[k! product_(j=1)^k(nu-j)].

For either complete normalized W=G or W=K from V1, and all r in [A,B],

    |W(nu,r)-P_q(nu,z)| <= B_q(u)+L(u)+D(u),              (V2.1)

where all three terms are explicit:

    B_q(u)=exp(2Z/u)(2Z/u)^q/q!,
    L(u)=exp(4Z)(2Z/u)^m(u)/m(u)!,
    D(u)=6 pi exp[Z/(u+1)+C] u [K0/u^2]^u.

This includes integer nu. The quantifier allows q to grow with the evaluation
point, but the maximum-modulus proof holds q fixed on each disk. The full
finite sum has no poles in that disk: its only possible poles are integers
1 through q-1, far below the disk center. No coefficient-level pole estimate
is substituted for the already-cancelled W.

In particular put

    U=max{S,16,(8eZ)^2,32Z,K0}.

For u>=U and q=m(u),

    |W-P_m| <= 3 exp[-(u/2)log u].                        (V2.2)

The thresholds are deliberately conservative and depend only on B,T.
This is an inverse-falling-factorial rational expansion. It is not called an
inverse-power Gevrey theorem, and no such rearrangement is inferred.

For J an independent immediate statement holds: Re nu>=0,
tau=Z/|nu+1|, and any integer q>=1 imply

    |F(nu,r)-sum_(k<q)(-z)^k/[k!(nu+1)_k]|
        <=exp(tau) tau^q/q!.                             (V2.3)

There is no artificial fixed-q restriction in (V2.3).

The lemma is still only about Bessel functions of fixed positive argument.
No actual forced-sequence interpolation, other denominator zero exclusion,
mixed-angular continuation, actual signed-sum lower bound or QTAIL conclusion
is asserted.
