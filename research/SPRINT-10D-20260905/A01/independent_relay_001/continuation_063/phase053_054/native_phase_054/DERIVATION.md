# Real nodal charts and the full physical residual

AUTHOR_RESEARCH only; no new accepted theorem. The classical differentiability and outgoing solvability statements are not claimed to have been proved anew here. All physical statements below are conditional on the actual fields and regularity explicitly stated. Numerical code implements finite response derivatives, not a certified shape derivative of U_D.

## 1. Precise original payoff

Fix an admissible D=A union C with A strictly inside a smooth bounded B and C separated from closure B. Suppose the ACTUAL total unit-plane field U_D vanishes on the WHOLE boundary of B. Then its restriction outside B union C solves that obstacle's outgoing Dirichlet problem with the same unit incident wave. Exterior uniqueness identifies the scattered fields there, and the complete complex far fields agree. All old components C and their sources remain. This is only a direct conditional construction criterion; neither the hypothesis nor arbitrary-competitor reduction is supplied.

For the explored axisymmetric radial class write the whole target as x=rho(mu) omega, mu=omega dot e3. If rho is smooth on[-1,1], positive, has positive gap from A and remains separated from C, its revolution is a smooth one-sided boundary at both axes too. These checks are required on the whole interval. A collection of radii at nodes is not that boundary.

## 2. Eliminating ONE real equation without changing incidence

Let U_lambda be a differentiable family of actual unit-plane solutions, and choose a prescribed real phase chart theta(mu), independent of lambda. Multiplying a boundary equation by zeta=exp(-i theta) does NOT multiply or replace the physical field; it only selects two real equations equivalent to U=0.

Put f(lambda,r,mu)=Re(zeta U_lambda(r,mu)), g=Im(zeta U_lambda). Suppose a full smooth branch r=rho_lambda(mu) satisfies f=0 and a=Re(zeta partial_r U_lambda) stays nonzero on the complete parameter/meridian set under use. The implicit-function differentiation at a fixed meridian gives

    dot rho=-Re(zeta w)/a,
    dot g=Im(zeta w)-[Im(zeta partial_r U)/a] Re(zeta w)
         =Im(w conjugate(partial_r U))/a.                    (1)

Here w is the Eulerian derivative of the SAME complete exterior field, evaluated at the target. It is not a freely chosen interior Helmholtz load. The identity follows by differentiating f=0 and the composed g, then expanding the two real components of zeta w and zeta partial_r U. The parallel correction has been eliminated, but the real FUNCTION in(1) still has to cancel g throughout the whole wall. It is not a finite compatibility coordinate or a surjectivity assertion.

At an exact radial zero wall, partial_r U=(omega dot nu) partial_nu U. Star-shapedness makes omega dot nu positive, but partial_nu U can have critical zeros. No division in(1) is justified there. Even away from critical zeros a chosen constant theta can lose a while U_r remains nonzero. Chart failure does not exclude a physical wall.

If theta also depends on lambda, retain the extra term. Since dot f=Re(zeta w)+a dot rho+dot theta g on f=0,

    dot g=Im(w conjugate(U_r))/a
          -[Im(zeta U_r)/a] dot theta g.                    (2)

The last term vanishes at a COMPLETE zero, but need not vanish at the finite trial. Recomputing the chart while dropping it would be a false derivative at nonzero residual. The first grid test fixes theta from the seed; the repair instead differentiates both real and imaginary traces directly, so it makes neither division nor this omission.

## 3. Actual old-wall response and trial sources

At an actual old Dirichlet wall with real velocity X, the differentiated total trace gives w=-(X dot nu) partial_nu U, on EVERY old component. The incident field is fixed; w is outgoing. Thus a change of the common outside body generally changes w on the target and on the whole inner boundary through the same exterior problem. The finite response solve retains both blocks and moves the old source positions and the unit-plane boundary values at each perturbation.

For a trial V with old trace g_old not exactly zero, the material trace derivative is w+X dot grad V; decomposing X gives w+(X dot nu)partial_nu V+X_T dot grad_Gamma g_old. The tangential term cannot be erased by pretending the finite fit is already Dirichlet. With obstacle normal nu and exterior G, zero extension gives, distributionally,

    (Delta+k^2)(1_G V)=partial_nu V delta_Gamma
                         +div(g_old nu delta_Gamma).        (3)

The product rule verifies (3): grad(1_G)=nu delta_Gamma, and the two cross terms reorganize into the displayed normal layer and divergence. If a wall moves with h=X dot nu, d(1_G V)/dt=1_G w-h g_old delta_Gamma; applying Delta+k^2 retains the additional moving trace source. These formulas sum over all old components. Neither small sampled g_old nor a real target projection deletes a layer.

## 4. Hostile exact check of the elimination, not a counterpair

Take the original pure unit plane U=exp(i r mu), with no scattered response. For mu nonzero, f=cos(r mu-theta) has regular roots, but at every such root g=plus or minus1. Thus solving the real nodal equation, even exactly, does not make its complementary equation small. At mu=0, f is constant: for generic theta no root exists, and for theta=pi/2 it vanishes identically with a=0. This simple exact field tests the chart's logic; it supplies no nonempty obstacle, second zero wall or counterpair. The plane and outgoing normalization have not been changed.

For the actual finite old-response test, all36 constant phases and the seed-normal variable chart lacked at least one detected radial root in the tested region. Therefore the premise of a complete branch required for(1) was not produced. Sign-change enumeration misses tangent roots, and a bounded grid is not a no-wall theorem.

## 5. Downstream repair actually implemented

The target radius in coupled_peak.py is the exact initial exponential radial expression plus a real degree24 Chebyshev polynomial. Old geometry has10 real controls; at every central perturbation ONE outgoing finite response is refitted to BOTH old component blocks. All65 target complex values are retained. Peak-focused weights are frozen only within a linearized trial, while each candidate is evaluated afresh on65 fit and129 independent target nodes. Every old residual is retained. Geometry bounds use explicit polynomial derivative estimates and grids but floating arithmetic; they are NOT interval certificates. The shell mass is an actual field quadrature of the trial, with a retained0.7 baseline floor, not a prescribed auxiliary eigenmode.

These are35 real variables, not independent closed and radiating modal coefficients. A step must decrease both sampled target maxima and pass old-residual, mass and geometry guards. Actual raw run results determine whether any step does so. No nonlinear inverse, full trace norm, smooth compact limit or exact pair follows from such a step.

## 6. Scaling if an exact pair were ever constructed

For a normalized exact k=1,d=e3 pair choose an orthogonal O with O e3=d, set D_j^*=k^-1 O D_j and U_j^*(x)=U_j(k O^T x). Then (Delta_x+k^2)U_j^*=0, the incident term is exactly exp(ik x dot d), and the scattered term is outgoing. If the normalized far field is F_j, the transformed far field is k^-1 F_j(O^T hat x). Equality, unit coefficient, smooth one-sided geometry, distinctness, connected exteriors and all components are preserved. This is conditional bookkeeping, not a construction.

First unresolved physical implication remains the exact second whole zero trace of an ACTUAL same-plane outgoing solution with all old components enforced. The finite trial has not been identified with that solution. No fresh mathematical acceptance attaches to this note.
