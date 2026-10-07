# Complete finite-order physical realization and exact function-space tests

All three groups of conclusions below are claimed with their explicitly specified auxiliary data and quantifiers. No previous verdict or original-goal conclusion is a premise.

# Exact statement: third order and every fixed finite-order curved incident jet

Let k=1, d=e_z, let a<b be the first two positive zeros of the
spherical Bessel function j_1, and put

    Psi(theta)=theta_x+i theta_y, t=theta_z,
    U_0(x)=j_1(|x|)Psi(x/|x|), p(x)=exp(ix_z),
    kappa_R=j_1'(R), tau=y_1(b)/y_1(a), R=a,b.

The origin value of U_0 is its entire extension. All perturbation
coefficients below are coefficients of epsilon^j, not raw derivatives.

Fix the canonical complete first-order construction W_p=p+V_p,
its real analytic real velocities f_R, and exactly the quadratic
construction g_R,v_2,Z=v_2+Z^s in
continuation_008/curved_incident_test/PROOF.md, including its zero
regular degree-one coefficient. Its full carrying first-order
proof, numerical certificate and analytic infinite-tail proof are
included as sources; no prior verification verdict is a hypothesis.
Write W=W_p-U_0. These fixed fields obey on both whole spheres

    W_R+kappa_R Psi f_R=0,
    Z_R+f_R W_R'+kappa_R Psi(g_R-f_R^2/R)=0.

The incident v_2 is holomorphic on all of C^3 and solves Helmholtz.
The prescribed fields have finite azimuthal support and the
factorial angular estimates stated in the complete carrying proofs.

The following conclusions hold.

1. **Exact third-order load and all shell resonances.** Define

       Q_R=f_R Z_R'+g_R W_R'+(f_R^2/2)W_R'',
       c_R=(8/R^2-1)/6,
       P_1(Q_b-tau Q_a)=delta_+ Psi+delta_- bar(Psi)+delta_0 t.

   Here P_1 is the complete orthogonal projection onto degree one.
   The exact moving-shell flux implies Im delta_+=0. The real map
   eta -> P_1(Psi eta) has real rank five, and the following global
   real polynomials resolve all three complex degree-one equations:

       eta_b=0,
       eta_a=1/(tau kappa_a) {
          delta_+ +(5/4)[delta_- bar(Psi)^2+bar(delta_-)Psi^2]
                   +(5/2)[delta_0 t bar(Psi)+bar(delta_0)t Psi] }.

   Put h_R=eta_R+2f_Rg_R/R-c_R f_R^3. There is a globally entire
   Helmholtz v_3 and one common outgoing T^s, smooth for every r>0,
   such that T=v_3+T^s has the whole traces

       T_R+Q_R+kappa_R Psi eta_R=0.

   The functions h_R are real-valued and real analytic. The frozen
   f,g,v_2,Z are unchanged. Under the cubic incident
   (1-epsilon)U_0+epsilon p+epsilon^2v_2+epsilon^3v_3,
   the cubic radial graphs R+epsilon f_R+epsilon^2g_R+epsilon^3h_R
   define genuine nested smooth obstacles for sufficiently small
   real epsilon, with scattered far-field difference O(epsilon^4)
   in every fixed C^m(S^2) norm.

2. **Realization at every fixed finite order.** Retain all choices
   in conclusion 1. For every fixed integer N>=3 there are further
   entire Helmholtz v_4,...,v_N and real-valued real analytic
   rho_(R,4),...,rho_(R,N), with rho_(R,1)=f_R,
   rho_(R,2)=g_R and rho_(R,3)=h_R, for which

       I_epsilon^(N)=(1-epsilon)U_0+epsilon p
                                      +sum_(j=2)^N epsilon^j v_j,
       r_R^(N)=R+sum_(j=1)^N epsilon^j rho_(R,j)

   give actual full complex scattered far-field difference
   O(epsilon^(N+1)) in every fixed C^m(S^2) norm. For some
   epsilon_N>0 both radial obstacles are positive, bounded,
   one-sided, smooth deformed balls, strictly nested, with
   connected individual exteriors whenever |epsilon|<epsilon_N.

   At each fixed order the common total coefficient has a
   spherical expansion sum(alpha_lm j_l+beta_lm y_l)Y_lm with
   finite azimuthal support and constants C,H satisfying

       |alpha_lm|<=C H^l, |beta_lm|<=C H^l/(l!)^2.

   Its incident part is sum(alpha_lm+i beta_lm)j_lY_lm, normally
   convergent on every compact subset of C^3. Its outgoing part
   is sum(-i beta_lm)h_lY_lm and extends smoothly to all r>0.
   The only shell resonance is l=1; the finite-step flux supplies
   its one missing real compatibility condition and the rank-five
   polynomial correction supplies the others.

3. **Endpoint-preserving finite polynomial.** For each fixed N the
   same graphs still have O(epsilon^(N+1)) far-field difference for

       I_epsilon^(N,end)=I_epsilon^(N)
                              -epsilon^(N+1)sum_(j=2)^N v_j.

   This incident polynomial is exactly p at epsilon=1. Only its
   algebraic incident value is asserted at that endpoint.

All constants, allowable small-epsilon intervals, and finite
azimuthal bands may depend on N. No uniform control as N tends to
infinity, common globally entire norm for the coefficient sequence,
convergence of a shape or incident series, or graph control at
epsilon=1 is asserted. The endpoint-preserving polynomials for
different N are not asserted to be one fixed analytic incident path.
Entire incident fields here are not claimed to have finite-measure
Herglotz representations or bounded real-space growth.

No exact equality of far fields at a nonzero perturbation, fixed
coefficient-one plane pair, or resolution of the original uniqueness
Goal is asserted. The frozen linear-incident-path obstruction is
unchanged. The direct third-order proof is PROOF.md; the complete
finite-order extension and actual boundary-residual error argument
are FINITE_ORDER_REALIZATION.md. The exact source bytes and their
roles are bound separately. No native verdict is used as a premise.


# Canonical complex-radius poles and failure of fixed entire function spaces

Dependency tag: UNCONDITIONAL_FROM_THE_SPECIFIED_CANONICAL_FIRST_ORDER_CONSTRUCTION_AND_ITS_COMPLETE_CARRYING_PROOF.

Set k=1. Let a<b be the first two positive zeros of j_1, and use the exact complete canonical coefficients Y_l and real first velocities f_a,f_b of `COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md`. For R=a,b write

    kappa_R=j_1'(R), h_l=j_l+i y_l,
    T_a,l=1, T_b,l=h_l(b)/h_l(a),
    K_R(t)=sum_(l>=2) T_R,l Y_l P_l''(t).

Let Q={theta in C^3:theta_x^2+theta_y^2+theta_z^2=1}, with complex bilinear squares, and define Psi=theta_x+i theta_y, Psi_minus=theta_x-i theta_y. The holomorphic extension of the canonical velocity is

    f_R(theta)=-[Psi K_R(theta_z)+Psi_minus K_R#(theta_z)]/kappa_R,
    K_R#(t)=overline(K_R(overline(t))).

Each K_R is nonzero entire. Each f_R is holomorphic on Q, has finite exponential type in ||theta||, and restricts to the real analytic real first velocity on S^2.

**1. Additive-radius obstruction.** For every R=a,b, every sufficiently small nonzero real epsilon, every complex lambda!=0, and every entire Helmholtz field v extending holomorphically to C^3, the genuine real boundary residual

    theta -> v((R+epsilon f_R(theta))theta)
                  +lambda h_0(R+epsilon f_R(theta)),
    h_0(r)=-i exp(ir)/r,

has no holomorphic extension to all Q. The real radius is positive for small epsilon. The monopole lambda h_0 is outgoing at k=1 and is smooth on r>=a, with a finite spherical expansion; it can be arbitrarily small in an outgoing A2 coefficient space.

Explicitly choose real t_0 in (-1,1) with K=K_R(t_0)!=0 and s_0^2=1-t_0^2. The holomorphic curve

    theta(z)=((z+s_0^2/z)/2,(z-s_0^2/z)/(2i),t_0), z in C*,

lies in Q and contains the real latitude |z|=s_0. The complex radius vanishes at the nonzero roots of

    K z^2-(R kappa_R/epsilon)z+s_0^2 bar(K)=0.

Every such zero produces a genuine pole, of its multiplicity, in the outgoing term. An entire incident term is holomorphic there and cannot cancel that pole. Equality on the real latitude and the one-variable identity theorem rule out a different entire angular extension.

It follows that the full nonlinear whole-boundary map cannot take values in O(Q) on any open product neighborhood containing the continuous canonical shape direction and an independently variable outgoing monopole direction at the base (v,outgoing)=(U_0,0). In particular a fixed A1 or finite-exponential-type target cannot give that proposed formulation a nonlinear right inverse.

**2. Nonvanishing exponential-radius test.** With the same canonical first velocity, put

    rho_R,epsilon(theta)=R exp(epsilon f_R(theta)/R).

For every real epsilon this radius is positive on S^2 and nonzero holomorphic on Q. For every epsilon!=0 the trace h_0(rho_R,epsilon) is holomorphic on Q but satisfies no bound

    |F(theta)|<=C exp(A(1+||theta||)^p)

with finite C,A and 0<p<infinity. Thus log-radius coordinates remove the complex-zero obstruction but do not close any finite-order/type target containing the canonical input direction. They are not shown to fail in the all-growth space O(Q).

**3. Exact Banach Taylor-radius test.** For arbitrary fixed R>0, A>0 and 0<p<infinity, let

    X_(A,p)={F entire: sup_(t in C)|F(t)|exp(-A|t|^p)<infinity}.

The Taylor series in epsilon of h_0(R+epsilon t) has coefficients a_n t^n with

    a_n=-i exp(iR)(-1)^n R^(-n-1)sum_(j=0)^n(-iR)^j/j!,
    limsup_n ||a_n t^n||_(A,p)^(1/n)=infinity.

Every coefficient is an entire polynomial, but the parameter series has zero convergence radius in each fixed X_(A,p). This last example uses the explicitly stated zonal direction f=t; it is not substituted for the canonical direction in conclusions 1 and 2.

These are counterexamples to specific open product-domain and fixed-growth function-space formulations. They do not rule out a correlated exact solution manifold, a different parametrization with a suitable all-growth analytic scale, or any other convergence method. They do not construct an original fixed-plane equal-data pair, prove nonlinear continuation, or resolve the original uniqueness Goal.


# Additional exact claim: normalized linear scale and analytic-shell counterexample

Use the same fixed a<b, D_l=(2l-1)!!, E_l=(2l+1)!! and the full orthonormal spherical-harmonic j/y interpolation for compatible traces P_1F_b=tau P_1F_a. For every sufficiently large l its exact coefficients satisfy

    |alpha_lm|/E_l <= C[b^(-l)|F_b,lm|+(a/b^2)^l|F_a,lm|],
    |beta_lm|D_l <= C[a^l|F_a,lm|+(a^2/b)^l|F_b,lm|].

All nonresonant finite degrees and the chosen compatible degree-one solution supply only finite-dimensional bounded terms. With p_T(F)=sup_lm T^l |F_lm| this gives the corresponding seminorm estimates with T/b, Ta/b^2, Ta and Ta^2/b, respectively, up to those finite-dimensional terms. Thus if both full trace sequences are supergeometric (p_T finite for every T>0), the interpolation admits a globally holomorphic C3 incident field with coefficients alpha+i beta, and an outgoing field with coefficients -i beta, holomorphic on the entire radial product C* times Q and smoothly outgoing on every real r>0. No fixed finite azimuthal support is assumed for this linear conclusion. This is continuity of a properly normalized linear interpolation, not a nonlinear Frechet inverse theorem.

In contrast, for every fixed 0<eta<1 the real analytic compatible traces F_a=0 and F_b(t)=(1-2eta t+eta^2)^(-1/2)-eta t, on the positive real branch near [-1,1], have no globally entire-incident plus outgoing realization of their shell solution. All their degree-one coefficients vanish. In the unnormalized zonal Legendre basis, alpha_l/E_l=(eta/b)^l(1+O(1/l)) for l>=2, with alpha_l eventually positive and beta_l real. At any fixed real r>b/eta the required incident harmonic coefficients do not tend to zero, contradicting even continuity on that sphere. Free degree-one modes do not change this obstruction. The complete derivation is LINEAR_SCALE_DIAGNOSTIC.md. This is a countertest for prescribed analytic shell traces, not a pair of original sound-soft boundaries.
