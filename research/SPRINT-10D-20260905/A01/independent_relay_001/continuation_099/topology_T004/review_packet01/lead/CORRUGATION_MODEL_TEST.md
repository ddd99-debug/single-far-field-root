# Second-order corrugation: exact local model and actual gap

Status: toy mechanism test, NOT a bounded physical obstacle, terminal result, or an authorized substitute for the original target. No matched pair is inferred. It tests the proposed claim that arbitrarily rapid real boundary corrugations create an inexpensive independent complex low-frequency load through a quadratic effect.

For the flat half-space y>0 take k>0, real alpha with |alpha|<k, beta=sqrt(k^2-alpha^2), and U(x,y)=2i exp(i alpha x) sin(beta y). This solves Helmholtz with zero flat wall and q=partial_y U(x,0)=q0 exp(i alpha x), q0=2i beta. It is a plane plus reflected plane model, not the Sommerfeld scattered field of a bounded material. That missing global hypothesis prevents promotion to CB/SC.

Move the wall to y=t h(x), h=A cos(Nx), N>k+|alpha|. The Eulerian first derivative has the exact decaying continuation

    w(x,y)=-(A q0/2)[exp(i(alpha+N)x-gamma_plus y)
                        +exp(i(alpha-N)x-gamma_minus y)],
    gamma_plus/minus=sqrt((alpha+/-N)^2-k^2)>0.

Differentiating the complete real zero-wall equation twice gives

    z(x,0)=-2h partial_y w(x,0)-h^2 partial_yy U(x,0)
          =-2h partial_y w(x,0),

since partial_yy U(x,0)=0. The coefficient at the original tangential frequency alpha is EXACTLY

    z_low(x,0)=-(A^2/2)(gamma_plus+gamma_minus) q(x).       (1)

It is a REAL multiple of the original q. Thus the mean quadratic boundary load is precisely a real effective wall displacement, already an available control direction; it is not an independently phased complex load. The two other quadratic frequencies alpha+/-2N remain and cannot be deleted from the complete response.

For N>=2(k+|alpha|), gamma_plus+gamma_minus is at most2(N+|alpha|). The C2 size of the real corrugation is at least |A|N^2, so under ||h||_C2<=epsilon,

    |z_low/q| <= epsilon^2(N+|alpha|)/N^4
               <= (3/2)epsilon^2/N^3.                  (2)

To make its size delta independent of N would instead require C2 cost at least a constant times sqrt(delta)N^(3/2). It cannot be a free high-frequency control while keeping a fixed smooth geometric neighborhood. This is an exact model estimate, not a claimed tame inverse bound for actual curved walls.

For an ACTUAL finite smooth inner material, the analogous exact second Eulerian boundary derivative for the straight normal graph t h is

    z|Gamma_-=-2h partial_nu w+H h^2 q_-,                (3)

where H=div_Gamma nu and w=P_-[-h q_-]. Indeed the PDE on a zero wall gives partial_nunu U=-H q_-, with all tangential trace derivatives zero. Formula(3) remains a complete physical forward boundary value; it does not permit choosing its complex coefficients freely. The actual outer second derivative must propagate z and retain the mixed inner/outer motion terms. This standard Hessian identity is preparation, not the new result being sought.

The unproved migration is a quantitative source-dependent estimate for the phase-perpendicular part of the full curved-wall response, including the curvature/subprincipal terms, outgoing return, nonlinear remainder and cumulative norm costs. Neither the flat model nor the separated-wall principal symbol supplies that estimate. This is preserved as a rejected cheap-rectification premise and a possible bounded hostile test of the concrete authors' designs, not a general obstruction to analytic/weighted correction.
