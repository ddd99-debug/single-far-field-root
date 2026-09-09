# Complete proof of the actual-curvature corollary

This proof combines mathematical statements with their complete carrying
proofs. A `correct` label is not a premise. The exact source hashes, including
the complete public M47/M50/M51 proof packets, are in SOURCE_BINDING.json.

## 1. The M47 object meets the actual physical hypotheses of M50

The full M47 construction proves the field v2_star in STATEMENT.md is a
globally holomorphic solution of (Delta+1)v=0. Its regular coefficients are
geometrically bounded, and its complete outgoing companion is

    Z^s=sum_(l,m)(-i beta_lm)h_l(r)Y_lm(theta).

Thus Z=v2_star+Z^s=sum(alpha_lm j_l+beta_lm y_l)Y_lm. The sign follows
from (alpha+i beta)j-i beta(j+i y)=alpha j+beta y. Its whole traces are
F_a,F_b, including all resonant degree-one conditions and both poles.

The actual common incident path in that construction is the polynomial

    I_poly(epsilon)=(1-epsilon)U0+epsilon p+epsilon^2 v2_star.

It is C-infinity in epsilon in every local spatial C^m norm. Its epsilon
and epsilon^2 coefficients are p-U0 and v2_star, respectively; equivalently
I_poly''(0)=2v2_star. The convention in M50 is also the coefficient of
epsilon^2, not the unscaled second derivative. There is no factor-two change
in the hypothesis being applied.

The M47 shapes are the actual radial graphs

    rho_R(epsilon)=R+epsilon f_R+epsilon^2 g_R, R=a,b.

Their coefficients are real analytic and real-valued. On one sufficiently
small real parameter interval both radii remain positive and the two graphs
remain strictly separated, since b-a>0. The enclosed domains are bounded
smooth deformed balls with connected individual exteriors. These exact
polynomial graph paths are C^2 in every required spatial C^m norm.

The first total Eulerian coefficient is W=W_p-U0, while the additive first
field used to define the defect is W^+=W_p. Because U0 vanishes on both
spheres, the first trace is -kappa_R Psi f_R in either convention. At a
j_1 zero, U0''(R)=-2kappa_R Psi/R. The second boundary equation is therefore

    Z+f_R partial_r(W_p-U0)+kappa_R Psi(g_R-f_R^2/R)=0,

or, using g_R=h_R+f_R+f_R^2/R,

    Z^s+v2_star+Q_R+kappa_R Psi h_R=0.

These are exactly M50's whole boundary equations, with its canonical
first choice c=0. M50 allows every compatible real smooth first velocity;
the canonical M47 one is included. No first-velocity perturbation or
unproved identification of two different canonical solutions is needed.

Crucially, M47 does not stop at these formal equations. Its full fixed-domain
inverse, collar regularity, outgoing uniqueness, and fixed-sphere far-field
proof identify them with the true coefficients of the actual physical
scattering problems. Hence, for each fixed m,

    ||u_a^infinity(epsilon)-u_b^infinity(epsilon)||_(C^m)
        <= C_m |epsilon|^3

for sufficiently small epsilon. In particular the difference is
o(epsilon^2) in the C(S^2) observation norm required by M50.

## 2. Contradiction if this particular curvature is distribution-Herglotz

Assume there is a fixed complex distribution mu on the real unit sphere
such that v2_star(x)=<mu,exp(i omega dot x)>. All hypotheses of M50's actual
local nonexistence theorem now hold for the exact M47 polynomial path and
graph pair described above. That theorem rules out their actual
o(epsilon^2) far-field agreement, a contradiction.

For clarity, the underlying quantitative contradiction can be stated
without using a theorem label. Let q_R,l be the imaginary coefficient of
the same Q_R=f_R W_p'(R) in the positive basis Psi P_l', and put

    tau_l=h_l(b)/h_l(a), sigma_l=Im tau_l,
    n_l=Re(tau_l)q_a,l-q_b,l,
    N(t)=sum_(l>=2)n_l P_l'(t).

This is exactly the canonical N of the physical-ray proof. The symbols
alpha_lm,beta_lm in M47 are full orthonormal-basis radial coefficients;
they are not the scalar A_l of M50's positive central basis. To avoid any
name collision, define the latter only by the actual m=1 projection

    v2_star^(1)(r,theta)=Psi sum_(l>=1) A_l j_l(r)P_l'(t).

If Y_l1=Psi P_l'/sqrt(N_l), N_l=4pi l(l+1)/(2l+1), then
A_l=(alpha_l1+i beta_l1)/sqrt(N_l). This is a basis conversion of the
same field. Other azimuthal components are retained in M47; they cannot
cancel the necessary central imaginary equations.

Write a_l=Im A_l and I_R=Im_# sum A_l j_l(R)P_l'. For the complete smooth
outgoing trace coefficients z_l of Z^s, the exact central equations give

    sigma_l Re z_l=n_l+y_l(a)sigma_l a_l, l>=2,
    N+Rop I_a-I_b in E2,
    Rop(P_l')=Re(tau_l)P_l'.

The identity Re(tau_l)j_l(a)-j_l(b)=y_l(a)sigma_l is exact, without a
standing approximation or division by y_l(a). Degree one changes no
incident trace, because j_1(a)=j_1(b)=0. Smoothness of Z^s and the full
sigma_l factorial bound give the E2 estimate exp(C sqrt(1+|t|)).

The assumed fixed distribution has some finite order M. The complete
M50 rotation-projection proof at theta_T=(sqrt(1+T^2),0,iT) gives

    |I_b(+-iT)| <= C(1+T)^M exp(bT)/sqrt(1+T^2).

The exact completed inner multiplier is bounded by
C(1+T)^(M+1)exp(cT), c=3a^2/(2b)<b. Combining these with the E2 term
and both signs of T yields

    |Ev N(iT)| <= C'(1+T)^(M-1)exp(bT), T>=1.

The full physical-ray two-root proof concerns precisely this actual N,
with completed products, all coefficients, and the same positive basis.
It establishes, with fixed C_*!=0,

    |Ev N(iT_n)| >= (|C_*|/2)r_n^5 exp(bT_n+3r_n/2),
    r_n=4pi(n-1/3)/(3sqrt(3)), T_n=4r_n^3/b^3,

for every sufficiently large n. The nonzero constant uses

    xi=a/b, C0=xi/[2b^2(1-xi^2)], A_b=C0 xi,
    gamma_a=2bC0/(1-xi^2), gamma_b=xi^3 gamma_a,
    B_*=1/(kappa_a a xi^4)-1/(kappa_b b xi^2)<0,
    C_*=8 A_b gamma_b B_*/sqrt(3).

Here kappa_a<0<kappa_b. The proof retains both tying roots and chooses
the explicit sequence where their cosine is exactly one; it asserts no
lower bound at every large T. Dividing the upper and lower bounds by
exp(bT_n) would bound r_n^5 exp(3r_n/2) by a fixed power of r_n. This is
impossible. Thus this particular v2_star has no real-sphere distribution
representation.

## 3. Temperedness and polynomial growth

The complete Fourier argument in M51 proves, for fixed k>0, that a global
smooth Helmholtz field is tempered exactly when it is the extension of a
distribution on the real sphere. It proves the needed absence of normal
derivatives by defining-function division, not merely support containment.
Applying this equivalence at k=1 to v2_star proves it is not tempered.

If a global polynomial pointwise bound existed, v2_star would define a
tempered distribution by integration against Schwartz tests. This would
contradict the preceding conclusion. Noninteger finite exponents are covered
by increasing them to an integer. Finite complex measures and L2 sphere
densities are distributions, so their representations are also excluded.
This argument does not identify a particular real ray or numerical growth
rate for v2_star.

## 4. Compatibility with pointwise Herglotz-valued paths

M47 supplies the geometric coefficient bound that makes v2_star a
C-infinity-local limit of finite regular spherical waves. M51's explicit
dyadic construction therefore applies to this same field, U0 and p. It
gives a smooth local-field path I with every value distribution-Herglotz,
the same first two field coefficients as I_poly, and a flat local
difference from I_poly.

The uniform actual exterior solution operators and fixed-sphere far-field
map carry that flat difference to a flat difference in each scattered
far field. Thus the actual O(epsilon^3) agreement on the same M47 graphs
persists. This does not contradict Section 2: I''(0)/2=v2_star is not
distribution-Herglotz, so I fails M50's explicit second-coefficient
hypothesis even though its individual values belong to that class.

The now-established nonmembership also activates M51's exact topology
conclusion for the actual correction: no representing density curve can
be C^2 at zero in the strong distribution topology, and the normalized
second-correction densities cannot satisfy one uniform finite-order bound.
Continuity of the Herglotz map from strong D' to local smooth fields would
otherwise represent 2v2_star; alternatively a bounded-density subsequence
would represent v2_star. Both contradict Section 2.

No M53 assertion is used. Whether a separate candidate improves the
parameter regularity of a pointwise Herglotz-valued local-field path does
not by itself supply strong distribution differentiability. No conclusion
about that candidate or its current verification state is needed here.

The original target keeps one coefficient-one real plane wave fixed. Every
physical path in this corollary varies the incidence near the auxiliary
dipole base. The proven finite-order agreement is therefore neither an
original counterexample nor a proof of the original uniqueness conjecture.
