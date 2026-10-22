Fix k>0 and d in the unit circle S^1 in R^2, and let e be the counterclockwise quarter-turn of d. For theta in R define

    n(theta)=-cos(theta)d+sin(theta)e,
    t(theta)=sin(theta)d+cos(theta)e,
    h(theta)=1+(89/24)cos(theta)^4-(81/40)cos(theta)^6,
    p(theta)=-(5/3)sin(2theta)+(28/15)sin(4theta)+(9/5)sin(6theta),
    epsilon=1/1000, H_+=1+epsilon h, H_-=1+delta p,
    X_j=H_j n+H_j' t, rho_j=H_j+H_j'', j in {+,-},

where delta is any fixed real number with 0<delta<min(1/192,3epsilon/32), and a prime is differentiation in theta. Let B_j be the bounded open interior of the analytic strictly convex curve X_j. Set r_+=1+epsilon, r_-=1, and H_0=161epsilon/60.

Select once any sequence supplied by fact_id 459d8bd60c5aab79 for these fixed data. More explicitly, for all integers m above a fixed threshold it consists of K_m>0, s_m>0 and real phi_m,psi_m, with L_m=K_m/k, a fixed C_*>0, and

    |K_m-pi m/H_0|<=C_* log(2+pi m/H_0),
    |s_m-1|+|phi_m|+|psi_m|<=C_* E_m,
    E_m=log(2+K_m)/K_m,
    A_{m,-}=L_m R_{psi_m}B_-,
    A_{m,+}=L_m s_m R_{phi_m}B_+,
    closure(A_{m,-}) contained in A_{m,+}.

Here R_omega is counterclockwise spatial rotation through omega. The sequence is selected independently of all weight and cone parameters below. No continuity of the selection is required.

For each body A_{m,j} let U_{m,j}(x)=exp(ik d.x)+s_{m,j}(x) be its actual sound-soft total field: (Delta+k^2)U_{m,j}=0 on the complete exterior, U_{m,j}=0 on the complete boundary, and s_{m,j} satisfies the outgoing two-dimensional Sommerfeld condition. The incident coefficient is one in every problem. Let nu_{m,j} point from material into its exterior, and put

    q_{m,j}=partial_{nu_{m,j}}U_{m,j},
    Q_{m,j}=(Re q_{m,j},Im q_{m,j})^T,
    P_{m,j}(tau,a)=integral_{boundary A_{m,j}}
              exp(2tau a.x)(a.nu_{m,j}) Q_{m,j}Q_{m,j}^T ds,
    Pi_{m,j}(sigma,a)=P_{m,j}(sigma/L_m,a)/(k^2 L_m),

for tau,sigma>=0 and a in S^1, with positive arclength ds. The selected sequence has the exact balance P_{m,+}(0,a)=P_{m,-}(0,a) for every a. In the far-field convention

    F_{m,j}(omega)=lim_{R->infinity} sqrt(R)exp(-ikR)s_{m,j}(R omega),
    M_{m,j}=integral_{S^1}(d-omega)|F_{m,j}(omega)|^2 domega,

this is equivalent to the same four real observables

    F_{m,+}(-d)=F_{m,-}(-d), M_{m,+}=M_{m,-}.

For r>0 and z in R define

    F_r(z)=z sinh(2rz)/(2r^2)-3cosh(2rz)/(4r^3).

For every fixed eta in (0,1/3) and every fixed finite Z>=0, set

    a_{sigma,z}=sqrt(1-z^2/sigma^2)d+(z/sigma)e

when sigma>=2Z+1 and |z|<=Z. For every sequence S_m->infinity the following convergence holds in the real matrix operator norm, uniformly on each nonempty indicated interval:

    max_{j in {+,-}} sup_{S_m<=sigma<=K_m^(1/3-eta), |z|<=Z}
       ||sigma^4 Pi_{m,j}(sigma,a_{sigma,z})-2F_{r_j}(z) I_2|| -> 0.

An empty interval makes no assertion. Moreover there are fixed constants S_*>=2Z+1 and K_*>0, depending only on the fixed data, C_*, eta and Z, such that for every member with K_m>=K_*, every S_*<=sigma<=K_m^(1/3-eta), and every |z|<=Z,

    P_{m,+}(sigma/L_m,a_{sigma,z})-P_{m,-}(sigma/L_m,a_{sigma,z})
       >= c_epsilon k^2 L_m sigma^(-4) I_2,
    c_epsilon=(11/16)epsilon/(1+epsilon)^4>0.

Here I_2 is the real 2 by 2 identity, and B>=C means b^T(B-C)b>=0 for every real column vector b. These are complete signed boundary matrices for the independently solved physical currents. The conclusion concerns this same selected balanced sequence, a cone of width O(1/sigma) about d, and a fixed positive exponent loss eta. It asserts neither an estimate at eta=0 nor an estimate for all directions or all weights, and it does not assert equality of complete far fields.
