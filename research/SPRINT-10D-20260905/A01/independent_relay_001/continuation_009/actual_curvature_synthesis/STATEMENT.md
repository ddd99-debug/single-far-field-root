# The actual M47 incident curvature is not tempered

Device A; requested GPT-6 Astra / ultra; contract
A_INDEPENDENT_RELAY_V1_20260908. This is a proved logical corollary of the
specified complete mathematical proofs, not a new native-verifier response.

Fix k=1 and d=e_z. Let a<b be the first two positive zeros of j_1,
Psi(theta)=theta_x+i theta_y, U0(x)=j_1(|x|)Psi(x/|x|), and p(x)=exp(ix_z).
Use the exact canonical W_p=p+V_p and real analytic velocities f_a,f_b of
COMPLEX_L1_FIRST_ORDER_CONSTRUCTION.md, with the same coefficient-one
additive plane direction and outgoing convention h_l=j_l+i y_l. Put
kappa_R=j_1'(R), Q_R=f_R partial_r W_p(R), and
tau_1=y_1(b)/y_1(a). Let P_1 denote the orthogonal degree-one projection
on the real unit sphere, and define delta_+,delta_- by

    P_1(Q_b-tau_1 Q_a)=delta_+ Psi+delta_- bar(Psi).

The exact shell flux makes delta_+ real. Set

    h_b=0,
    h_a=delta_+/(tau_1 kappa_a)
        +5[delta_- bar(Psi)^2+bar(delta_-)Psi^2]/(4tau_1 kappa_a),
    F_R=-Q_R-kappa_R Psi h_R,
    g_R=h_R+f_R+f_R^2/R.

Choose the same orthonormal complex spherical harmonics as in M47, and
write F_(R,lm) for the full coefficients of F_R. For l!=1 set

    Delta_l=j_l(a)y_l(b)-j_l(b)y_l(a),
    alpha_lm=[F_(a,lm)y_l(b)-F_(b,lm)y_l(a)]/Delta_l,
    beta_lm=[j_l(a)F_(b,lm)-j_l(b)F_(a,lm)]/Delta_l.

At l=1 set alpha_1m=0 and beta_1m=F_(a,1m)/y_1(a). Define the exact
M47 entire field

    v2_star(x)=sum_(l,m)(alpha_lm+i beta_lm)j_l(|x|)Y_lm(x/|x|),

using the regular extension at the origin. All determinants and the complete
global convergence are as proved in the supplied M47 construction; no finite
truncation defines v2_star.

Then the following conclusions hold.

1. There is no complex distribution mu on the real unit sphere for which
   v2_star(x)=<mu(omega),exp(i omega dot x)> for all real x.
2. v2_star, viewed as a global smooth function on R^3, is not tempered.
3. There do not exist finite constants C and M>=0 with
   |v2_star(x)|<=C(1+|x|)^M for every real x. In particular it has no finite
   complex measure or L2-density real-direction Herglotz representation.

The exact M51 dyadic construction applied to this particular v2_star still
gives a common incident path I_epsilon, smooth into C-infinity_loc(R^3),
with every value distribution-Herglotz and

    I_epsilon=(1-epsilon)U0+epsilon p+epsilon^2 v2_star
                  + a remainder flat in all fixed local seminorms.

On the unchanged M47 graph pair R+epsilon f_R+epsilon^2 g_R it preserves
actual O(epsilon^3) full complex scattered far-field agreement in every fixed
observation C^m norm. Its representing density path cannot be twice
differentiable at zero in strong D'(S^2), and the densities of its normalized
second correction have no one common finite-order distribution bound.
Precisely, for epsilon!=0 set

    V_epsilon=[I_epsilon-(1-epsilon)U0-epsilon p]/epsilon^2.

There are no fixed C,M and epsilon0>0 such that the unique representing
densities lambda_epsilon of these V_epsilon obey
|<lambda_epsilon,phi>|<=C||phi||_(C^M(S^2)) for all smooth phi and all
0<|epsilon|<epsilon0. This is a statement about the normalized correction,
not a growth-rate assertion about the unnormalized incidence densities.

No particular real ray of growth for v2_star is asserted. No nonzero-parameter
exact same-data pair, graph continuation to epsilon=1, or original fixed
coefficient-one plane-wave uniqueness or counterexample is claimed. M53 is
not a premise of this statement.
