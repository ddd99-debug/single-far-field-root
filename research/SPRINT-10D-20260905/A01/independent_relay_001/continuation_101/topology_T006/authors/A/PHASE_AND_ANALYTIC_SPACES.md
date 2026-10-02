# Complete phase elimination and correct analytic dual

## Exact physical operator

At an actual nested state U=g+P_A[-g|A], Mg=0, let a=partial_nuA U and b=partial_nuB U, using outward MATERIAL normals. The full shape derivative is L(h_A,h_B)=-E(a h_A)+b h_B for REAL normal velocities. Both normal traces belong to this same inner solution. No field is extended through material and no finite angular cutoff is taken.

For the declared barycenter ell(h_A)=|A|^-1 integral_boundaryA (x3-z(A))h_A dS, ell(T_A)=1 for T_A=e3 dot nu_A. Centered geometry means ell(h_A)=0. The coupled equation uses s=epsilon dot z, not a freely assigned nonzero endpoint source.

## Analytic widths and exact outer phase condition

Within an actual common meridian chart Phi and modulus Q, use normalized zonal harmonics and

    ||f||_(tau,p)^2=sum_l exp(2tau l)(l+1)^(2p)|f_l|^2,
    p=1/4, input width sigma>0, output T=sigma+log(1/Q).

All physical traces and normal velocities are pulled back by the actual embeddings X_Q,X_1. The old full propagation is

    E=M_1^(-1/2) Q^N K_(Phi,Q) Q^(1/2) M_Q^(1/2).

The meridian factors M_r and the normal factors r sqrt(J_r) are geometric Jacobian factors, not mismatch maps. The old K inverse is uniformly bounded only in its proved small twelve-derivative neighborhood. A changed Q requires shifted-row denominators D_n(Q)=(Q/Qbar)^(n+1)D_n(u); there is no uniform comparison of Q^n and Qbar^n in an unnormalized fixed exponential space.

Phase-normalize ca=exp(-i chi)a, cb=exp(-i chi)b and define coefficient reflection #,

    Rf=(zeta f#-bar(zeta)f)/(zeta-bar(zeta)),
    Sf=(f-f#)/(zeta-bar(zeta)),
    b_R=R cb, b_S=S cb, J_b f=Sf-(b_S/b_R)Rf.

These formulas are used only where b_R is nonzero on the FULL required complex ellipse, with bounded reciprocal and all required multiplier bounds. At the seed b_R=alpha. Nonzero real normal values alone do not establish this complex condition on a moved chart.

For a normalized forcing e' and the normalized source columns collected as C, the full equation is

    -E(ca h_A)+cb h_B+C=e'.

Putting F=e'-C, exact real outer elimination requires

    J_b[F+E(ca h_A)]=0,
    h_B=R[F+E(ca h_A)]/b_R.                                (P1)

This fixes the sign. In the old positive-inner reduced convention A_*=(v alpha/gamma)J_b E(ca .), (P1) reads A_*h_A=-(v alpha/gamma)J_b F. The two conventions must not be mixed.

The full complex divisibility condition is cb# v=cb v# for v=F+E(ca h_A). Where b_R is bounded away from zero, the displayed reconstruction cancels every individual complex zero of cb. Outside that condition, the reflection equality alone does not prove holomorphic quotient divisibility at a common zero of cb and cb#. Those zero obligations remain. Retaining only nonconstant phase rows leaves the old scalar flux obligation; the nonzero flux coefficient has only local control in the read proof.

## Analytic duals

These are weighted analytic spaces, not unweighted physical L2. Let J_X,J_Y be the actual norm isometries: geometry pullbacks followed by the harmonic weights, with the centered subspace and real structure retained. The correct adjoint is obtained from the conjugated real operator

    B_hat=J_Y B J_X^-1,
    B*=J_X^-1 B_hat* J_Y,

with the Euclidean scalar factors for parameter columns included. In physical surface pairing the output representative additionally contains the pullback Jacobian and analytic Riesz weight. Thus the weighted source-direction witness used in SOURCE_SPECIFIC_ESTIMATE cannot be inserted as an unchanged physical L2 radiating-adjoint density. No such actual radiating reconstruction is claimed here.

The old corrected higher estimate is A_tau^(r+1/4) -> A_tau^(r-3/4), used for r=0,4 with differentiated inputs. It is NOT a bound on an r-times differentiated product by the undifferentiated input norm. Normal multipliers require these higher input spaces and the actual normal/Jacobian formulas.

## Scope

The old local inverse, flux closure and conformal realization are not extended by this reconstruction. The full actual normal field changes with geometry and source. In particular source asymptotics alone supply no lower bound for b_R, no remaining inverse block, and no new nonlinear path beyond the old chart.
