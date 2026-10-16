# The original plane charge in the Fourier equation of the actual quotient

AUTHOR_RESEARCH. This is an exact obstruction to treating010's quotient as a source-free007 input. It is not an obstruction to all stronger quotient methods and does not prove T_QN.

## Complete equation

Use the Fourier convention hat(f)(xi)=integral exp(-i xi.x) f(x) dx. Write F=hat(f), mu=q_D delta_GammaD, xi_0=kappa delta, and

    A=sum_i partial_xi_i^4-Delta_xi-1.

The actual real identity V_D=P f and the outgoing representation V_D=p-Phi_+*mu give, as tempered distributions,

    A F=(2 pi)^3 delta_xi0
              -hat(mu)/( |xi|^2-kappa^2-i0 ).          (B1)

The sign is fixed by L Phi_+=-delta: the outgoing multiplier of Phi_+ is (|xi|^2-kappa^2-i0)^-1. Consequently

    (|xi|^2-kappa^2) A F=-hat(mu).                     (B2)

Multiplication in (B2) kills the original plane delta. Thus (B2) ALONE loses the incident-plane condition and its outgoing prescription; it cannot replace (B1). The complete singular term is

    -PV[hat(mu)/( |xi|^2-kappa^2 )]
       -i pi hat(mu) delta(|xi|^2-kappa^2).            (B3)

All angular components of the actual source remain. There is no shell eigenvalue inverse and no resonance kernel is discarded.

## The actual quotient's regularity

The real quotient is bounded on compact sets, and at infinity

    f(x)=[exp(i kappa delta.x)+O(r^-1)]/P(x).

Since P is comparable to r^4 uniformly in real directions and the original incident coefficient is one,

    F belongs to H^s(R^3) for every s<5/2,
    F does not belong to H^(5/2)(R^3).                (B4)

Here the Sobolev norm is in the xi variable. By Plancherel this assertion is exactly the convergence of integral (1+|x|^2)^s |f(x)|^2 dx. Its radial tail is comparable to integral r^(2s-6) dr. The O(r^-1) scattered correction cannot cancel the plane's absolute magnitude at large real r. This argument uses the actual fixed incident field, not a model source.

The failure is also local at xi_0 at the integer regularity relevant to a source-free dilation argument:

    F is not H^3 in any neighborhood of xi_0.          (B5)

To see this without guessing a local fundamental solution, localize (B1) near xi_0. The smooth compact-wall density makes hat(mu) smooth. Since kappa>0, |xi|^2-kappa^2 is a smooth coordinate there. A localized PV(1/s) term is H^-1: write it as the derivative of the locally L^2 function log|s|, with smooth cutoff errors. A smooth surface delta is also H^-1, either as the derivative of a bounded step or by the ordinary local trace estimate. Thus the localized expression (B3) is H^-1. If F were H^3 locally, the constant-coefficient order-four operator A would give A F in H^-1 locally. Equation (B1) would then force a point delta in three dimensions to be H^-1. This is false: smooth test functions of radius epsilon, amplitude epsilon^-1/2, have bounded H^1 norm and unbounded value at the center. The fixed coefficient (2 pi)^3 cannot be removed by the surface source term.

Full sharp replaces the plane delta by delta_(-xi_0), the source by the transform of bar(mu), and the outgoing -i0 prescription by +i0 before any re-expression as outgoing plus a J field. Both plane charges persist separately. No same-point conjugation on a complex slice is used.

## What is and is not concluded

The finite real energy from010 does not create compact frequency support or a homogeneous equation A F=0. The explicit plane point source and the original wall resolvent forcing prevent the source-free Fourier argument used by007 from being applied to this actual quotient. This is an exact route obstruction, not an assertion that a source-aware multiplier cannot work.

The first unproved arrow for a strengthened quotient route is a source-aware estimate using (B1), the fact f=0 in D and P<0 there, and the complete real/complex two-wall data, without dropping either forcing term. No estimate for the common smooth correction or paid successor has yet been derived from these constraints.

## Dependencies and reproduction

Use010's actual quotient and real decay, the original outgoing Green representation already read in packet002, the distributional Fourier transform, and the elementary H^-1 tests just given. No stronger bounded-entire theorem, spectral assumption, floating-point computation, or external theorem is imported. Verify (B2) by multiplying (B1), keeping track of the information it deletes.
