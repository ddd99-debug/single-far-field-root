# Exact centered range identity (correction and refinement)

Append-only refinement to FULL_RANGE_AFTER_CENTERING_DRAFT01.md §3. The general adjoint formula R3 is correct, but at an exact state it has an additional constraint supplied by the actual translation identity; it is not a freely enlarged annihilator at the plane endpoint.

Write a0=e3·nu_A, b0=e3·nu_B for translation velocities (these are distinct from the field normals a,b used in the range draft), ell(a0)=1, epsilon=1-t and R=(partial_3-i)q0. At a zero-control exact affine state,

    L(a0,b0)=epsilon M R.

For any real velocity pair define s=ell(h), h0=h-s a0, t0=t-s b0. Then h0 is centered and

    L(h,t)=L(h0,t0)+epsilon s M R.                     (A1)

This uses the whole physical operator and real normal velocities; no projection, Fredholm assumption, inverse or q division is needed. Analytic membership is preserved wherever the actual translation velocities and ell are bounded in the declared analytic spaces.

Consequences:

* For epsilon>0 the range of L on all velocities equals the range of the centered operator with one real incident-response column M R added. This is an exact range identity, not a uniform inverse estimate.
* At epsilon=0 the range of L already equals its centered range: subtracting a true kernel direction leaves the output unchanged. Thus centering removes the known redundant input without adding a range direction. Any missing compatibility remains.
* Pairing A1 with a centered annihilator psi satisfying R3 gives rho=epsilon(psi,M R)_R. In particular rho=0 at the plane endpoint. If the extra control column M R is annihilated, rho=0 for all epsilon. This refines the statement that centering can change the annihilator: at this endpoint it does not, and before it the change is explicitly controlled by the actual source column.

There is no contradiction with the conditional Fredholm count: a kernel direction removed at the endpoint does not enlarge the range. No fixed cokernel dimension or surjectivity has been inferred.

## Nonlinear source-center alternative and a distinction of coefficients

The eta in a bordered linear correction is an incident-control INCREMENT. Summing such increments does not prove that the nonlinear coefficient eta(t) of C4 vanishes at t=1. Conversely, a possibly large derivative of an exact source-center coordinate is not itself a nonzero final incident coefficient.

For a real center coordinate z the exact centered background is

    g_center(t,z)=epsilon e^(-iz)q0(x+z e3)+t p.

For each fixed complex ball and all fixed spatial derivatives, the finite regular-mode formula gives a uniform bound

    sup_{|x|<=M} |partial_x^alpha q0(x+z e3)| <= C_(M,alpha)/(1+|z|)

for large real |z|, and a finite uniform bound for all real z. To verify it directly, choose the analytic branch r_z=sqrt((x+z e3)·(x+z e3)) near sign(z)z for |z|>4M. Then |r_z|>=|z|/2, |Im r_z|<=C M, and (x3+z)/r_z stays in a fixed compact set. The finite sin/cos inverse-power formulas for j0 and j3 give O(1/|z|); Cauchy bounds on a slightly larger fixed ball give every fixed derivative. Multiplication by exp(-iz) has modulus one for real z. The source's complete coefficient bound on a larger imaginary sphere then yields an X_L bound of the same order for any fixed L.

Therefore epsilon e^(-iz(t))q0(x+z(t)e3) tends to zero in every fixed X_L as t tends to one for ANY real z(t), including unbounded z(t). No growth restriction on z is needed for this particular finite-mode auxiliary background. The same statement holds for the translated finite Q controls provided their coefficients tend to zero (bounded coefficients alone do not make their translated contribution vanish when z remains bounded).

This is a genuine source-norm fact about an explicit full-equation alternative; it is not a geometry estimate. An unbounded common drift may be removed while keeping the centered input convergent to p. Whether the remaining centered shapes have a positive separation, fixed analytic width and bounded real inverse is still unproved. No walls have been constructed for this source-center family beyond the old local region.

The first open arrow after this refinement is the actual centered geometric range/cost and compactness, not source-norm divergence caused merely by translation of q0.
