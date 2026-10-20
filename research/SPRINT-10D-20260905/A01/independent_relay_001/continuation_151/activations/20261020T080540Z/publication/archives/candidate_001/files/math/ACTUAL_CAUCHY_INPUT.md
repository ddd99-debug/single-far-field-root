# Actual Cauchy input and evaluated transfer

Status: reconstructed input and AUTHOR_RESEARCH derivations; no new independent acceptance.
The input is the original hypothetical same-data D/K pair, with only smooth D and every original genus, frequency and illumination.
Precisely, f(z)=z^4+z^2, P=sum_j f(z_j)-1, K={P<0} in R^3 and Q={P=0} in C^3.
D is nonempty bounded material-connected, has compact smooth connected embedded one-sided complete boundary and connected exterior, and Dbar is compactly contained in K.
Keep the original kappa>0, delta in S^2 and coefficient-one p_sigma=exp(sigma i kappa delta.z).
The negative field is U_minus(z)=conj(U_plus(conj z)), not a second measurement.
No convexity, analyticity, star-shape, center inclusion, spectral or nonresonance hypothesis on D is introduced.

## Real physical wall and plane compensation

Let Gamma_D=partial D, nu_D point into the physical exterior, and
gamma_sigma=partial_nu_D U_sigma|Gamma_D.
Write S_sigma and D_sigma for the single and double layer operators of the original physical distance root, positive at real exterior targets.
Then, on the original real exterior germ,

U_sigma-p_sigma=-D_sigma p_sigma-S_sigma gamma_sigma+S_sigma(partial_nu_D p_sigma),
D_sigma p_sigma-S_sigma(partial_nu_D p_sigma)=0,
U_sigma=p_sigma-S_sigma gamma_sigma.

The second identity is an exterior plane compensation identity. It is continued as an identity of actual germs, never replaced by a raw integral on another side.
The physical compatibility is
Tr S_sigma gamma_sigma=Tr p_sigma,
gamma_sigma=partial_nu_D p_sigma-Tr_ext partial_nu_D S_sigma gamma_sigma.
On the paid Q-zero germs S_sigma gamma_sigma=p_sigma with their actual continued labels.
Each fixed real smooth norm is finite; no factorial bound or analytic D boundary is an input.

## Complete artificial walls

Gamma_mu={P=-mu} in R^3, 0<=mu<=lambda_wall, bound the fixed sublevel bodies containing D.
Their outward normals and induced orientations are those of the real sublevels.
For every mu retain the pair (U_sigma|Gamma_mu,partial_nu_mu U_sigma|Gamma_mu).
Only Gamma_0 is a Q-zero wall. On Gamma_lambda the value term generally does not vanish.
For an original exterior target the full Green integral is

I_sigma(Gamma_mu)=integral_Gamma_mu [Phi_sigma partial_nu_mu U_sigma
  -U_sigma partial_nu_mu Phi_sigma] dS
=S_sigma gamma_sigma=p_sigma-U_sigma.

This follows from the real region between Gamma_D and Gamma_mu, with boundary Gamma_mu-Gamma_D, and the actual zero value on Gamma_D.
It is not an independent additional measurement and does not set either absolute period to zero.
The complete mu comparison and every subsequent source deformation must retain both terms.

## Three different root obligations

1. Physical source kernel q_D(Z,S)=(Z-S)^2, S in Gamma_D, and its actual layer sheets/cuts/jumps.
2. Carried kernel q_Y(v)=(Y-v)^2 and the original root R_mu^N through every comparison chain.
3. Polynomial P roots defining the target Y(B) and Q-zero germs.

Root reversal satisfies Phi_sigma(-R)=-Phi_-sigma(R). It cannot preserve the phase label silently.
Source points of the inner disk need not satisfy P=0.
Full-dimensional open field equality, not equal periods or values at centers, is required for all matches.

## Fixed history supplied by this input

For every mu in [0,lambda_wall], the whole initial D_mu,in is the cap/rim/inner planar part of the N-connected parameter sphere, including both modified strips, bounded by rho=L/2.
Its prescribed boundary and full history are F^tr_mu,B=v_mu^N+Y(B)-Y(b), B in I=[b,b+2R_g].
Its complete compact image is K_in^tr.
Known complete-Xi transport is only [b,b+s_tr] with s_tr=min(s0,mu_src/(4M1)); B/O alone has full-I transport.
Full references: SRC_003 lines331–459,1280–1994 and SRC_004 lines2424–2980,3604–3867.
The complete load-bearing text has been read and reconstructed; READ_SCOPE.json records exact ranges and the duplicate-text correspondence.

## Actual interior compatibility, with its branch limitation

The exterior Green identity for the actual scattered field, evaluated at a real point inside D, has no evaluation pole. Together with

    D_sigma p_sigma-S_sigma partial_nu p_sigma=-p_sigma in D

it gives S_sigma gamma_sigma=p_sigma in D, without an interior spectral inverse.
The interior germ is therefore the entire p_sigma germ. It is a different evaluation branch from the exterior S_sigma gamma_sigma=p_sigma-U_sigma.

The simplified total evaluation p-S gamma is zero inside D.
The COMPLETE scattered Cauchy evaluation -D p-S gamma+S partial_nu p is zero there, so adding its incident plane gives p, not zero.
The two candidate total evaluations differ by the retained plane compensation.
Neither supplies the required exterior U germ.

For every artificial wall define its complete Cauchy evaluation C_sigma,mu by the integral above.
On its real interior C_sigma,mu=p_sigma; on its real exterior C_sigma,mu=p_sigma-U_sigma.
Its two analytic germs across a physical fluid collar differ by U_sigma on a full complex open set, including all derivative traces.
For mu_1<mu_2, C_sigma,mu_1-C_sigma,mu_2 equals U in the real intervening shell and zero in the other two real regions.

## What was tested on the fixed inner disk

At its unchanged boundary point xi=L/2, eta=0, B=b, both artificial wall evaluations have their exterior roots. Their difference is zero on an open ball; the required U ambient germ is nonzero.
The corrected mixed-branch formula

    U_sigma=p_sigma-[C_sigma,mu]_ext

matches that ball, but requires continuation of the actual exterior Cauchy germ over the unproved full compact source history.
At each untouched real rim endpoint of D_mu,in the raw wall kernel has an actual self-contact. The old fluid collar crosses it with the jump U, not by replacing that jump with the interior plane branch.

Complete proofs, signs, root-domain index, boundary tests and all-mu periods are in
memory/c151/proof_steps/0004_actual_two_sided_transfer.md and 0005_fixed_rim_and_scope.md.
No new exterior field domain or analytic radius was obtained.

## Completed initial cycle test and corrected soft level

The real-rim jump has a complete representative
Gamma_{mu-epsilon}-Gamma_{mu+epsilon}, with period U_sigma and both
Green terms. The full old soft-shell atlas supplies closed cycles
F_tau(Gamma_{-epsilon})-F_tau(Gamma_{lambda+epsilon}) with that period
near every original F_tau(W) point. Separate fixed affine spheres
cover every N-modified and planar remainder in existing field charts.
These are field-representing cycles, not replacements for Xi.

The actual full smoothing depends on d=|X*-X|, not only h.
Its Jacobian is J=I+i t(grad theta)^T, and the local source level is
P composed with F_tau^{-1}. The AUTHOR modulus estimate on the right
cap is |n_tau.n_tau|>=(n_h^2+n_eta^2)/(2 sqrt(2)).
The withdrawn axial real-part bound is not used on the full cap.

These constructions and local estimates are frozen for fresh review.
They pay initial periods and open matches only. The full future source
family, its chart transitions and accumulated old-atlas budget remain
unpaid. See proof_steps/0006--0008.
