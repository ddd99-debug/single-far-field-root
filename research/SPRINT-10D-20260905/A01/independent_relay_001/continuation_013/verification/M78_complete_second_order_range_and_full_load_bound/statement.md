# Full second-order complex-dipole calculation: normalized scoped claim

problem_id=relay001/continuation_013_second_order.
RH_MODE=RETHLAS_ONLY. Author candidate; controller/root owns fresh independent
verification. Requested gpt-6-astra / ultra; effective backend UNVERIFIED.
No original fixed-plane endpoint theorem is asserted.

## Hypotheses and exact normalization

In dimensionless coordinates k=1,d=e_z let a and b be the unique roots of
sin r-r cos r in (4493/1000,4494/1000) and (7725/1000,7726/1000). Let
Psi(theta)=theta_x+i theta_y, t=theta_z, s2=1-t^2,
U0=j1(r)Psi, kappa_R=j1'(R), and h_l=j_l+i y_l. P_l is the Legendre
polynomial with P_l(1)=1.

Fix exactly the infinite first-order coefficients constructed by the complete
retained c006 proof, reproduced in PROOF.md. More explicitly, set
tau_l=h_l(b)/h_l(a), delta_l=tau_l-conj(tau_l),
e_j=tau_j-conj(tau_{j-2}), d_j*=j(j-1)/(2(2j+1)),
R_j=(-i)^j[j_j(b)-conj(tau_j)j_j(a)]/2, and
q_j=(R_{j-2}-R_j)/e_j. Let S be the unique bounded sequence on j>=2 satisfying

    [1+d_j*delta_j/e_j+d_{j-2}*delta_{j-2}/e_j]S_j
      -d_{j-2}*delta_{j-2}S_{j-2}/e_j
      -(1+d_j*)delta_j S_{j+2}/e_j=q_j,

where terms with S0,S1 are absent. Let Y0=Y1=0, Yj=Sj-Sj+2, and

    (B0Y)_j=-j(j-1)Y_j+2(2j+1)sum_{l>j,same parity}Y_l,
    X_l=conj((B0Y)_l)-(2l+1)i^l j_l(a),
    V=sum X_l h_l(r)/h_l(a)P_l
               +Psi^2 sum_{l>=2}Y_l h_l(r)/h_l(a)P_l''.

Existence, uniqueness, supergeometric decay, the exact finite certificate
and the infinite inverse norm <2000 are explicit proved dependencies, all
included with source and fresh arithmetic replay. Define Wp=plane+V and

    K_R=sum_{l>=2}h_l(R)Y_l P_l''/h_l(a),
    L_R=sum_{l>=2}h_l'(R)Y_l P_l''/h_l(a),
    P_R=sum_{l>=0}[(2l+1)i^l j_l'(R)+X_l h_l'(R)/h_l(a)]P_l,
    f_R=-(Psi K_R+conj(Psi)conj(K_R))/kappa_R.

The functions K_R,L_R,P_R are entire in t; f_R is real analytic and real.
All bars in complex t mean Schwarz reflection. On the real interval they
are ordinary conjugates. The functions P_R and polynomials P_l are distinct
symbols. The incident path is precisely
v_epsilon=(1-epsilon)U0+epsilon exp(i x_z), so W=Wp-U0.

Use r_R=R+epsilon f_R+epsilon^2 g_R/2+o(epsilon^2) and
U_epsilon=U0+epsilon W+epsilon^2 Z/2+o(epsilon^2). The unknown g_R are real
smooth functions on S2; Z is a common outgoing Helmholtz solution smooth on
r>=a. This is a second-order boundary-jet problem, with no assumption or
conclusion that a nonlinear equal-data path exists.

## Complete claimed conclusions

1. The entire second-order boundary equation is

       Z=F_R-kappa_R Psi gamma_R, gamma_R=g_R-2f_R-2f_R^2/R,
       F_R=(2/kappa_R)[conj(Psi)conj(K_R)P_R
                  +Psi(K_R P_R+s2 conj(K_R)L_R)+Psi^3 K_R L_R].

   It is sufficient to retain Z=conj(Psi)A_R+Psi B_R+Psi^3 C_R. Smooth real
   gamma exists exactly when

       Im B_R=d_R=(2/kappa_R)Im(K_R P_R+s2 conj(K_R)L_R),
       A_R-s2 conj(C_R)=D_R=(2/kappa_R)conj(K_R)[P_R-s2 conj(L_R)].

   The explicit real reconstruction is given in CORE_PROOF.md (4), without
   dividing by Psi at the poles. For the additive incident path the shift
   lacks -2f_R; thus the two paths have accelerations differing by 2f_R.

2. For I_R=int s2(K_R P_R+s2 conj(K_R)L_R)dt, exact annular flux conservation
   gives a^2 Im I_a=b^2 Im I_b. This is the entire l=1,m=1 compatibility.
   It fixes Re c1=-3Phi/(4pi), where Phi=2pi R^2 Im I_R, for the outgoing
   central coefficient c1 h1(r)Psi. Im c1 is free. No vanishing flux premise
   or finite-mode cancellation is used.

3. For arbitrary entire side data D_a,D_b the coupled side equations have
   a common outgoing solution with entire coefficient functions A_R,C_R.
   The exact angular matrix comes from
   s2 P_l'''=-(l-1)(l-2)P_l'+4 sum_{j<l,same parity}(2j+1)P_j'.
   Its tail-coordinate tridiagonal operator is the one above with
   d_j* replaced by (j-1)(j-2)/(4(2j+1)), j>=3. A NEW certified pair of
   64-dimensional blocks and the complete analytic tail prove its inverse
   norm is <2000. Every side mode and both polar divisibility conditions
   are satisfied. This does not reuse the first-order finite inverse as
   the inverse of a different operator.

4. Put

       d_{R,l}=(2l+1)/(2l(l+1)) int s2 d_R P_l' dt,
       T_l=y_l(a)j_l(b)-y_l(b)j_l(a), l>=2,
       c_l=[d_{a,l}j_l(b)-d_{b,l}j_l(a)]/T_l
             +i[y_l(a)d_{b,l}-y_l(b)d_{a,l}]/T_l,
       z_l=c_l h_l(a).

   All T_l are nonzero. The only annular resonant degree is l=1, proved by
   exact low-degree interval checks and a radial energy inequality for all
   l>=8. Full smooth second-order solvability for the fixed tangent is
   equivalent to sup_{l>=2} l^M |z_l|<infinity for EVERY integer M>=0.
   Neither this condition nor its negation is claimed for the actual load.

5. For the ACTUAL INFINITE load, |z_200|>10^320 and |c_200|>10^18. Every
   second-order solution consequently has
   ||g_a||_{L2(S2,domega/(4pi))}>10^319. These are proved by a 4096-bit Acb
   finite calculation combined with the explicit residual estimate for the
   whole infinite first-order inverse, weighted coefficient-tail bounds,
   errors for BOTH quadratic products and the physical incident residual,
   and the exact two-radius projection. All source, interval outputs and
   actual fresh replay stdout/stderr are retained. A single enormous finite
   coefficient is NOT a nonexistence proof.

6. For general auxiliary central data the preceding smooth range is proper
   and not closed among entire flux-compatible loads. The explicit entire
   pair d_a=0, d_b=sum_{l>=8}j_l(b)P_l', with side data zero, satisfies the
   low compatibility but forces Im c_l->1 and hence a nonsmooth trace.
   Every finite polynomial truncation of the same pair is smoothly
   realizable. Arbitrarily large finite central coefficients are likewise
   realizable for suitable polynomial data. These examples do not assert
   that such data equal the actual quadratic product.

## Dependency and endpoint boundary

PROOF.md contains the complete retained analytic first-order construction,
topology and resonance support, relevant exact executable source and
certificate data, then the complete new proof in CORE_PROOF.md. The old
radial V1 is superseded by staged V2 for comparison, not used as a premise.
No c011 collar, visible-contact M61, M77 torus realization, pending native
verifier or root hemisphere result is a premise.

The first open arrow is to determine rapid decrease or a proved infinite
subsequence violating it for this actual central sequence. Nonlinear
persistence and continuation to epsilon=1 remain later necessary work.
Under y=k Q^T x with Qe_z=d, physical radii/velocities/accelerations divide
by k, and far fields transform by F(hat_x)=F0(Q^T hat_x)/k. The fixed plane
has coefficient one only at epsilon=1. Neither unrestricted uniqueness nor
an exact distinct equal-data plane-wave pair is established.
