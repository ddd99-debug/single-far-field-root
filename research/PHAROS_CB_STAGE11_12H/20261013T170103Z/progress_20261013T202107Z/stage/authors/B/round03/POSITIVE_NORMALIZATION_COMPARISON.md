# Full-geometry comparison after the cubic positive normalization

Stage11 B03. PHAROS. AUTHOR_UNVERIFIED. This is an internal continuation
of the complete operator-word/Green-reflection/cubic argument, not a
separately accepted premise. The combined whole body reproduces all
three proofs before this section.

The raw complete functional for arbitrary simple-zero denominator-three
geometry was expressed as C(n)=S(lambda)/E(lambda), lambda=(n+4)^2,
deg S<=33, with every coefficient of S explicitly specified by the
finite geometric operator words, both unique forced inverses and
the residue. The developing Green proof, with both moving walls,
gives the reflection used in this expression. Here

    E(lambda)=lambda^4(lambda-1)^8(lambda-4)^8(lambda-9)^8.

To include the complete nonlinear cubic reference for EVERY eta!=0,
use the fixed positive multiplier discovered in that calculation:

    M(lambda)=864(lambda-9)(lambda-1)/(311lambda-2664),
    J(n)=M(lambda)C(n)=864S(lambda)/F(lambda),
    F(lambda)=(311lambda-2664)F0(lambda),
    F0(lambda)=lambda^4(lambda-1)^7(lambda-4)^8(lambda-9)^7.
                                                               (1)

For all n>=2, lambda>=36, so M and F are strictly positive. In
particular the necessary zeros at two actual phase origins are
unchanged. All full curvature, variable-twist, wall and lower-state
coefficients remain in S; this change deletes none of them.

Set

    V(lambda)=S'(lambda)F(lambda)-S(lambda)F'(lambda),
    V(36+u)=sum_(a=0)^59 v_a u^a.                    (2)

The degree bound is 33+27-1=59. Every v_a is an explicit finite
polynomial convolution of the complete geometric coefficients of S.
Because J'=864V/F^2, the sixty inequalities

    epsilon v_a>=0 for ALL 0<=a<=59,
    epsilon v_0>0, epsilon in {1,-1},                (3)

are a checkable sufficient condition excluding two actual origins.
They are not asserted to follow from the original equal-data geometry.
This test differs from the raw derivative test: it uses a known positive
multiplier and controls the ENTIRE new derivative, with all terms.

For the complete cubic reference, fix real eta!=0 and the same k>0.
The internally evaluated formula gives

    C_ref=eta[-k^2(311lambda-2664)
                +9eta^2(116lambda^2-1041lambda+540-216k^4)]
                         /[864(lambda-9)(lambda-1)],
    V_ref=eta^3 Q(lambda)F0(lambda)^2/96,
    Q(lambda)=36076lambda^2-618048lambda+2605284+67176k^4.
                                                               (4)

The derivative identity follows by differentiating the whole quotient
in(1); its numerator is the diagonal of the full two-origin expression
in the cubic proof. At lambda=36+u,

    Q(36+u)=36076u^2+1979424u+27110052+67176k^4.      (5)

All three coefficients are positive. Define, for EVERY 0<=a<=54,

    b_a=[u^a]Q(36+u)(36+u)^8(35+u)^14(32+u)^16(27+u)^14.
                                                               (6)

They are all strictly positive, because each factor has strictly
positive coefficients across its full consecutive degree range.
Take epsilon=sign(eta). The reference derivative coefficients satisfy
epsilon v_a^ref=|eta|^3 b_a/96 for a<=54 and are zero for55<=a<=59.
Thus(3) contains the full eta!=0 cubic class, without restricting eta.

An explicit uniform dominance condition for the ACTUAL full geometry is

    theta=max_(0<=a<=54)
           |v_a-eta^3 b_a/96|/(|eta|^3 b_a/96)<1,
    epsilon v_a>=0 for EVERY a=55,56,57,58,59.       (7)

There is no unspecified coefficient or omitted remainder. In particular
the FIVE highest coefficients with zero reference margin retain their
separate signs. Condition(7) is not a full open neighborhood in the
space of arbitrary geometric jets. It implies

    epsilon dJ/dlambda
       >=(1-theta)9|eta|^3 Q(lambda)/(311lambda-2664)^2
                                                     (lambda>=36). (8)

For any distinct allowed origins n,m put u=(n+4)^2-36 and
v=(m+4)^2-36. Integration of(8), using the complete reference divided
difference already evaluated inside the whole argument, gives

    epsilon (J(n)-J(m))/(n-m)
      >=(1-theta)9|eta|^3(n+m+8)
          [36076uv+989712(u+v)+27110052+67176k^4]
           /[(311(n+4)^2-2664)(311(m+4)^2-2664)]>0.   (9)

This is an all-origin bound for the ENTIRE transformed source. It
does not need a maximum origin or assume a favorable slope for each
individual raw rational coefficient. The positive multiplier in(1)
preserves the exact physical condition C_n=C_m=0, so(9) contradicts
two actual origins whenever the complete coefficient tests(7) hold.

The remaining general physical arrow is unchanged in kind but now
concrete for two different references: prove that a surviving actual
geometry satisfies a complete test such as(7), or find another positive
normalization with a source-forced sign. Neither the reflection nor
these signs have yet passed the native gate. The general CB theorem
remains open, as do non-simple zeros and denominators other than three.
