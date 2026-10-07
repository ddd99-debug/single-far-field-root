# Actual attack on the remaining deformed inverse

Status: author research analysis after submission of req4, not included in that immutable verification request. No result here is promoted by its future verdict. The calculations below explain the first unproved step; they do not show that the actual LOG operator fails.

## 1. What the direct Neumann attempt would need

Let I be LOG's complete base interpolator and B_t its pullback to the actual logarithmic walls. The attempted equation is (identity+(B_t-identity))F=H, supplemented by the real finite resonance controls. For every fixed F and every fixed complex compact, B_tF tends to F. A Neumann-series proof, however, must control all iterates at one common nonzero parameter while retaining every entire seminorm.

The available estimate genuinely loses complex radius. On |z_j|<=M put G_M(t)=max_R sup|g_R(t,z)|. The composed radii obey

    R exp(-G_M(t)) <= |rho_R(t,z)| <= R exp(G_M(t)).

The centered outgoing bound of LOG Section 1 consequently evaluates its coefficient seminorm at a weight proportional to C_M exp(G_M(t))/a; the entire incident part is evaluated on a spatial compact of size at most C M b exp(G_M(t)). Thus the bound on the M-th output compact uses larger input compacts/weights. Although G_M(t) tends to zero for each fixed M, no bound uniform in all M follows from the actual nonconstant entire angular functions. Repeating this estimate in a Neumann series sends the input compact through an iterated enlargement. It does not provide a convergent inverse in the global entire topology.

This is the exact first unproved analytic line in that attempt, not evidence of divergence of the actual inverse. The complete countertest C_t f(z)=f(z+t z²) in LOG shows that compactwise near-identity and formal entire inverse coefficients are insufficient in general.

## 2. A concrete PDE-coordinate countertest to a possible shortcut

One might hope that nonvanishing complex radius makes the wall globally noncharacteristic for Helmholtz and hence permits a global Cauchy argument. The following exact algebraic implication is false.

Take the genuine positive real radial graph rho(theta)=R exp(t mu), where R>0 and t is any nonzero real number. On the complex radial cover r²=x.dot.x!=0 use the local defining function F=log(r/R)-t mu, mu=x_z/r. Direct differentiation in the complex bilinear Euclidean metric gives

    grad F=r^-1[(1+t mu)theta-t e_z],
    grad F.dot.grad F=r^-2[1+t²(1-mu²)].                 (1)

For real theta this quantity is positive. On the complex angular quadric theta.dot.theta=1 take

    theta_x=i/t, theta_y=0, theta_z=sqrt(1+t^-2).

Then theta.dot.theta=1, the radius R exp(t theta_z) is finite and nonzero, grad F is nonzero, but its bilinear square is zero. The wall has a complex characteristic point for the Helmholtz principal symbol despite its nonvanishing complex radius and perfectly admissible real graph. A local logarithm suffices for the defining function; its derivative and the conclusion have no branch ambiguity.

Equation (1) is an exact physical-coordinate calculation. It does not assert that the specific LOG graphs have these same points, that their actual residual fails a compatibility condition, or that their common trial field becomes singular. It only rules out replacing a global deformed-operator proof by the blanket assertion that nonzero radius implies global noncharacteristicity. No external PDE existence theorem is applied.

## 3. Remaining scope

LOG has already proved actual complete high-mode membership in the base entire-plus-outgoing range. Repeating that test would not solve this new problem. A successful next step must establish and use an inverse or a different exact correction on the ACTUAL deformed walls, including the finite resonance equations, with global entire control at a nonzero parameter. This remains the first open physical arrow. The subsequent fixed coefficient-one-plane endpoint is still required by the original task.

Reproducibility: differentiate the displayed F using grad r=theta and grad mu=(e_z-mu theta)/r, then substitute the displayed theta. All formulas are exact; no numerical package or cutoff is used.
