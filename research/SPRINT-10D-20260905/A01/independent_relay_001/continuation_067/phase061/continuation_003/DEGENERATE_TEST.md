# Executed null-symbol test inside mechanism P

AUTHOR_RESEARCH, outside req1 and the proposed extension(E). This tests a specific repair of the phase-locked obstruction. It is not a physical counterexample, not a new fourth mechanism, and not a claimed stationary geometry.

## Proposed repair and scope of the hostile model

In db=lambda dtheta with lambda>0, the order-minus-one symbol vanishes when xi is parallel to dtheta. The tempting repair is to retain the Helmholtz k^2 correction to the DtN and conclude that it forces a negative direction in this null cone. That inference must also retain the transverse derivatives required to localize a real control.

Use a flat two-dimensional boundary chart (x,y), fluid t>0. This is an exact homogeneous HALFSPACE Helmholtz model, not a bounded original obstacle. Set 0<a<k, beta=sqrt(k^2-a^2). The local homogeneous field exp(i a x)sin(beta t)/beta has g=exp(i a x) on t=0. Its incident coefficient/radiation are not those of an original bounded obstacle; it is used only to test the local calculus inference. The full halfspace outgoing DtN symbol is

    lambda(xi)=i sqrt(k^2-|xi|^2), |xi|<k,
               -sqrt(|xi|^2-k^2), |xi|>k.

Let b=a x, so theta=a x and the phase-lock is positive. Define F_alpha=exp(i alpha x)sin(sqrt(k^2-alpha^2)t)/sqrt(k^2-alpha^2) and v_local=a partial_alpha F_alpha evaluated at alpha=-a. These are exact homogeneous local fields, and v_local|t=0=0, partial_t v_local|t=0=i a x exp(-i a x)=q. This is again only a local homogeneous field, not an original outgoing adjoint with a separated B source.

## Exact Fourier calculation

Write r(xi)=Re lambda(xi). In the evanescent high-frequency region it is -sqrt(|xi|^2-k^2). For the real part of the symmetric Hessian operator derived in P_E, M_b=a x gives [M_b,r(D)]=i a partial_xi_x r(D). With u=cos(a x), v=sin(a x), the exact two phase shifts give

    A_R(xi)=(a/2)[partial_xi_x r(xi-a e_x)
                     -partial_xi_x r(xi+a e_x)].             (D1)

The imaginary DtN symbol is compactly supported in frequency, so its kernel is smooth. Against chi(x,y)cos(Nx), chi real smooth compactly supported, its contribution (including multiplication by x) decreases faster than every power of N. This does not discard it from the original operator; it estimates it for this particular test.

For xi=(N+eta_x,eta_y) with fixed eta and N large,

    partial_xi_x^2 r(xi)
          =(k^2-eta_y^2)/(|xi|^2-k^2)^(3/2),
    A_R(xi)=a^2(eta_y^2-k^2)/N^3+O(N^-4(1+|eta|)^m).

The Schwartz decay of the Fourier transform of chi controls the omitted large-eta region and the compact propagating threshold. Plancherel and the two separated cosine carriers therefore give the complete quadratic asymptotic

    H(chi cos(Nx))
       =(a^2/(2N^3))[||partial_y chi||_L2^2-k^2||chi||_L2^2]
         +o(N^-3).                                         (D2)

Thus the negative k^2 contribution and the positive localization energy have the SAME order. If chi is supported in a strip of transverse width w<pi/k, the one-dimensional Dirichlet Poincare inequality, applied on each x-slice, makes the bracket strictly positive. A wide enough strip permits test envelopes with a negative bracket. No sign independent of the available region follows.

This exact calculation disproves the LOCAL inference that the first retained negative frequency term by itself makes this null-symbol packet descend. It does not refute a global physical descent theorem, establish a local minimum, or exclude other controls in the halfspace model. On an actual curved obstacle the amplitude, curvature and lower symbols contribute further terms; (D2) cannot simply be copied to that geometry.

## Consequence for the current physical mechanism

The promising null-symbol repair has been executed and stopped at a concrete competing term, not at absence of a ready theorem. To make it carrying for an actual whole-C residual adjoint would require the full variable-coefficient effective transverse form and a sign/geometry estimate forced by the physical fields. Neither the accepted first/second span theorem nor the positive unit incoming amplitude supplies that estimate. No uniform correction or attained matching has been obtained.
