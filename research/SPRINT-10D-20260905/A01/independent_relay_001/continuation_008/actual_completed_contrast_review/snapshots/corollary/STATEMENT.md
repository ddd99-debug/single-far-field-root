# No C2 radial-graph pair with second-order far-field agreement at the dipole base

Dependency tag: UNCONDITIONAL_FROM_THE_SPECIFIED_AUXILIARY_BASE_AND_COMPLETE_CARRYING_PROOFS.
Author-level complete corollary; no native-verifier status is a premise.

At wavenumber one let a<b be the first two positive zeros of j_1, let
Psi(theta)=theta_x+i theta_y, and let

    U_0(x)=j_1(|x|)Psi(x/|x|),
    v_epsilon(x)=(1-epsilon)U_0(x)+epsilon exp(ix_z).

The origin value of U_0 is its entire extension. There is no pair of
real paths rho_a,rho_b on a fixed interval about zero satisfying all
of the following:

1. rho_R(0,theta)=R for R=a,b, and epsilon -> rho_R(epsilon,.) is C^2
   into C^m(S^2;R) for every fixed nonnegative integer m.
2. For the genuine smooth radial obstacles
   D_R(epsilon)={rtheta:0<=r<rho_R(epsilon,theta)}, the total field
   U_R(epsilon)=v_epsilon+u_R^s(epsilon) solves (Delta+1)U_R=0 in
   their exteriors, vanishes on their entire boundaries, and u_R^s
   satisfies the outgoing Sommerfeld condition.
3. Writing u_R^s(r xhat)=e^(ir)u_R^infinity(xhat)/r+O(r^-2), the full
   complex far fields obey

       ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C^m)
                                     =o(epsilon^2)

   for every fixed m as real epsilon tends to zero.

For small epsilon, positivity, smooth one-sided boundaries, strict
nesting and connected individual exteriors follow from these radial
graphs and the fixed gap b-a. The first derivatives f_a,f_b are
arbitrary real smooth functions; they are not prescribed to be the
canonical velocities.

The proof constructs actual first and second Eulerian derivatives
using the fixed outer-sphere outgoing DtN problem, derives their
smooth far-field Taylor expansion, and uses full far-field equality
of each derivative to obtain common outgoing fields. The complete
all-mode homogeneous kernel then reduces every first-order solution
to W_p+c i h_1(r)Psi, c real. Its entire nonresonant m=1 second-order
coefficient sequence, and therefore N, are exactly independent of c.
Central second-order necessity forces N in E2. The complete actual
contrast theorem proves N not in E2 and supplies the contradiction.

For the interpolation above the first Eulerian field has incident
exp(ix_z)-U_0. The correct second-order real boundary coefficient is
h_R=g_R-f_R-f_R^2/R, where g_R is one half of the second radial-graph
derivative. These incident and Taylor normalizations are part of the
statement, not an identification with a coefficient-one plane problem.

This is a local impossibility of second-order far-field tangency near
the auxiliary dipole base. The plane coefficient is epsilon. The result
does not prove or refute unrestricted obstacle uniqueness for the fixed
coefficient-one plane, does not treat nonsmooth-in-parameter paths, and
does not assert exact data equality at nonzero epsilon or continuation
to epsilon=1. All frozen carrying sources remain unchanged.
